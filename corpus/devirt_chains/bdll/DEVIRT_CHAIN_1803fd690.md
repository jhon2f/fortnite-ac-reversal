# Devirtualized pseudocode — chain bdll_1803fd690

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fd690` |
| seed | `0xc166f92749cca286` |
| insns_emulated | `4000` |
| expected_insns | `7069` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1810e5ead` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3506 |
| raw mem_writes | 2707 |
| stmts after lifting | 6213 |
| constant-only writes before fold | 5222 |
| constant-only writes after fold  | 5222 |
| byte-stores coalesced | 319 |
| stmts killed by DCE | 3711 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5
   rdx = 0xce4dd63b9f8521b9
   r12 = 0x9ea013daf0ab38f6
   r13 = 0xa8e4a673ba081df8
   rsp = 0x7fff001fe990
   rip = 0x1810e5eb1
```

## CSE common sub-expressions

```
    t1 = (v3636 * v3438)
    t2 = (v3638 - v3308)
    t3 = (v3642 + v3628)
    t4 = (v3658 + v3650)
    t5 = (v3752 - v3529)
    t6 = (v3754 + v3775)
    t7 = (v3795 - v3529)
    t8 = (v3775 + v3797)
    t9 = (v3816 - v3791)
   t10 = (v3717 - v3529)
   t11 = (v3872 - v3732)
   t12 = (v3880 - v3791)
   t13 = (v3888 - v3832)
   t14 = (v3904 + v3896)
   t15 = (v3732 + v3529)
   t16 = (v3914 + v3791)
   t17 = (v3922 + v3832)
   t18 = (v20665 >> 0x22)
   t19 = (0x2 + v20663)
   t20 = (v20674 & v20676)
   t21 = zext<?>(v20693)
   t22 = zext<?>(v20696)
   t23 = (v20697 << 0x22)
   t24 = (v20737 | v20678)
   t25 = (v20751 - v20744)
   t26 = (v20767 - v20744)
   t27 = (v20744 + v20763)
   t28 = (v20769 - v20763)
   t29 = (v20812 + v20820)
   t30 = (v20812 + v20828)
   t31 = (v20830 - v20824)
   t32 = (v20803 + v20846)
   t33 = (v20848 + v20824)
   t34 = (v20856 + v20864)
   t35 = (v21019 + 0x1e)
   t36 = (v21021 & v21029)
   t37 = zext<?>(v21046)
   t38 = (v21047 << 0x22)
   t39 = (v21055 | v21031)
   t40 = (v21071 - v21062)
   t41 = (v21087 - v21062)
   t42 = (v21062 + v21081)
   t43 = (v21089 - v21081)
   t44 = (v20820 + v21134)
   t45 = (v21134 + v20828)
   t46 = (v21150 - v21158)
   t47 = (v21125 + v20846)
   t48 = (v21170 + v21158)
   t49 = (v21178 + v21186)
   t50 = extract<63:56>(v2059)
   t51 = extract<55:48>(v2059)
   t52 = extract<47:40>(v2059)
   t53 = extract<39:32>(v2059)
   t54 = extract<31:24>(v2059)
   t55 = extract<23:16>(v2059)
   t56 = extract<15:8>(v2059)
   t57 = extract<63:56>(v2050)
   t58 = extract<55:48>(v2050)
   t59 = extract<47:40>(v2050)
   t60 = extract<39:32>(v2050)
   t61 = extract<31:24>(v2050)
   t62 = extract<23:16>(v2050)
   t63 = extract<15:8>(v2050)
   t64 = extract<63:56>(v2056)
   t65 = extract<55:48>(v2056)
   t66 = extract<47:40>(v2056)
   t67 = extract<39:32>(v2056)
   t68 = extract<31:24>(v2056)
   t69 = extract<23:16>(v2056)
   t70 = extract<15:8>(v2056)
   t71 = extract<63:56>(v2048)
   t72 = extract<55:48>(v2048)
   t73 = extract<47:40>(v2048)
   t74 = extract<39:32>(v2048)
   t75 = extract<31:24>(v2048)
   t76 = extract<23:16>(v2048)
   t77 = extract<15:8>(v2048)
   t78 = extract<63:56>(v2049)
   t79 = extract<55:48>(v2049)
   t80 = extract<47:40>(v2049)
   t81 = extract<39:32>(v2049)
   t82 = extract<31:24>(v2049)
   t83 = extract<23:16>(v2049)
   t84 = extract<15:8>(v2049)
   t85 = extract<63:56>(v2055)
   t86 = extract<55:48>(v2055)
   t87 = extract<47:40>(v2055)
   t88 = extract<39:32>(v2055)
   t89 = extract<31:24>(v2055)
   t90 = extract<23:16>(v2055)
   t91 = extract<15:8>(v2055)
   t92 = extract<63:56>(v2054)
   t93 = extract<55:48>(v2054)
   t94 = extract<47:40>(v2054)
   t95 = extract<39:32>(v2054)
   t96 = extract<31:24>(v2054)
   t97 = extract<23:16>(v2054)
   t98 = extract<15:8>(v2054)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2247)
  t107 = extract<55:48>(v2247)
  t108 = extract<47:40>(v2247)
  t109 = extract<39:32>(v2247)
  t110 = extract<31:24>(v2247)
  t111 = extract<23:16>(v2247)
  t112 = extract<15:8>(v2247)
  t113 = extract<63:56>(v2058)
  t114 = extract<55:48>(v2058)
  t115 = extract<47:40>(v2058)
  t116 = extract<39:32>(v2058)
  t117 = extract<31:24>(v2058)
  t118 = extract<23:16>(v2058)
  t119 = extract<15:8>(v2058)
  t120 = extract<63:56>(v2053)
  t121 = extract<55:48>(v2053)
  t122 = extract<47:40>(v2053)
  t123 = extract<39:32>(v2053)
  t124 = extract<31:24>(v2053)
  t125 = extract<23:16>(v2053)
  t126 = extract<15:8>(v2053)
  t127 = extract<63:56>(v2057)
  t128 = extract<55:48>(v2057)
  t129 = extract<47:40>(v2057)
  t130 = extract<39:32>(v2057)
  t131 = extract<31:24>(v2057)
  t132 = extract<23:16>(v2057)
  t133 = extract<15:8>(v2057)
  t134 = extract<63:56>(v3373)
  t135 = extract<55:48>(v3373)
  t136 = extract<47:40>(v3373)
  t137 = extract<39:32>(v3373)
  t138 = extract<31:24>(v3373)
  t139 = extract<23:16>(v3373)
  t140 = extract<15:8>(v3373)
  t141 = extract<63:56>(v3412)
  t142 = extract<55:48>(v3412)
  t143 = extract<47:40>(v3412)
  t144 = extract<39:32>(v3412)
  t145 = extract<31:24>(v3412)
  t146 = extract<23:16>(v3412)
  t147 = extract<15:8>(v3412)
  t148 = extract<63:56>(v3438)
  t149 = extract<55:48>(v3438)
  t150 = extract<47:40>(v3438)
  t151 = extract<39:32>(v3438)
  t152 = extract<31:24>(v3438)
  t153 = extract<23:16>(v3438)
  t154 = extract<15:8>(v3438)
  t155 = extract<63:56>(v3451)
  t156 = extract<55:48>(v3451)
  t157 = extract<47:40>(v3451)
  t158 = extract<39:32>(v3451)
  t159 = extract<31:24>(v3451)
  t160 = extract<23:16>(v3451)
  t161 = extract<15:8>(v3451)
  t162 = extract<63:56>(v3464)
  t163 = extract<55:48>(v3464)
  t164 = extract<47:40>(v3464)
  t165 = extract<39:32>(v3464)
  t166 = extract<31:24>(v3464)
  t167 = extract<23:16>(v3464)
  t168 = extract<15:8>(v3464)
  t169 = extract<63:56>(v3477)
  t170 = extract<55:48>(v3477)
  t171 = extract<47:40>(v3477)
  t172 = extract<39:32>(v3477)
  t173 = extract<31:24>(v3477)
  t174 = extract<23:16>(v3477)
  t175 = extract<15:8>(v3477)
  t176 = extract<63:56>(v3503)
  t177 = extract<55:48>(v3503)
  t178 = extract<47:40>(v3503)
  t179 = extract<39:32>(v3503)
  t180 = extract<31:24>(v3503)
  t181 = extract<23:16>(v3503)
  t182 = extract<15:8>(v3503)
  t183 = extract<63:56>(v3516)
  t184 = extract<55:48>(v3516)
  t185 = extract<47:40>(v3516)
  t186 = extract<39:32>(v3516)
  t187 = extract<31:24>(v3516)
  t188 = extract<23:16>(v3516)
  t189 = extract<15:8>(v3516)
  t190 = extract<63:56>(v3754)
  t191 = extract<55:48>(v3754)
  t192 = extract<47:40>(v3754)
  t193 = extract<39:32>(v3754)
  t194 = extract<31:24>(v3754)
  t195 = extract<23:16>(v3754)
  t196 = extract<15:8>(v3754)
  t197 = extract<63:56>(v3797)
  t198 = extract<55:48>(v3797)
  t199 = extract<47:40>(v3797)
  t200 = extract<39:32>(v3797)
  t201 = extract<31:24>(v3797)
  t202 = extract<23:16>(v3797)
  t203 = extract<15:8>(v3797)
  t204 = extract<63:56>(v3529)
  t205 = extract<55:48>(v3529)
  t206 = extract<47:40>(v3529)
  t207 = extract<39:32>(v3529)
  t208 = extract<31:24>(v3529)
  t209 = extract<23:16>(v3529)
  t210 = extract<15:8>(v3529)
  t211 = extract<63:56>(v3942)
  t212 = extract<55:48>(v3942)
  t213 = extract<47:40>(v3942)
  t214 = extract<39:32>(v3942)
  t215 = extract<31:24>(v3942)
  t216 = extract<23:16>(v3942)
  t217 = extract<15:8>(v3942)
  t218 = (v20678 - 0x2)
  t219 = extract<31:0>(v20667)
  t220 = (v20693 + zext<?>(v20687))
  t221 = (v21031 - 0x1e)
  t222 = (extract<31:0>(v20667) + zext<?>(v21040))
  t223 = extract<63:56>(v21192)
  t224 = extract<55:48>(v21192)
  t225 = extract<47:40>(v21192)
  t226 = extract<39:32>(v21192)
  t227 = extract<31:24>(v21192)
  t228 = extract<23:16>(v21192)
  t229 = extract<15:8>(v21192)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180024bac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810e2482: mov rbp, rsp
    rbp = v2770;

    // 0x1810e2485: sub rsp, 0x4a0
    rsp = 0x7fff001fe990;

    // 0x1810e248c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1810e2499: lea rcx, [rdx + rax]
    rcx = v2794;

    // 0x1810e249d: mov rsi, rdx
    rsi = v2792;

    // 0x1810e24a0: mov rbx, rdx
    rbx = v2792;

    // 0x1810e24c7: or rax, rcx
    rax = v2822;

    // 0x1810e24de: mov rdi, rbx
    rdi = v2800;

    // 0x1810e24e1: xor rdi, rsi
    rdi = v2871;

    // 0x1810e24e8: mov rcx, rdi
    rcx = v2882;

    // 0x1810e24ef: mov r11, rdi
    r11 = v2882;

    // 0x1810e2503: mov r9, rbx
    r9 = v2800;

    // 0x1810e2506: xor r9, r8
    r9 = v2911;

    // 0x1810e250d: mov rcx, r9
    rcx = v2922;

    // 0x1810e2514: mov r10, r9
    r10 = v2922;

    // 0x1810e2551: mov r10, rbx
    r10 = v2800;

    // 0x1810e2554: mov rdi, rbx
    rdi = v2800;

    // 0x1810e2557: xor rdi, rsi
    rdi = v2996;

    // 0x1810e255e: mov rcx, rdi
    rcx = v3009;

    // 0x1810e2565: mov r8, rdi
    r8 = v3009;

    // 0x1810e25a3: mov rdi, r10
    rdi = v2998;

    // 0x1810e25a6: xor rdi, rsi
    rdi = v3090;

    // 0x1810e25ad: mov rcx, rdi
    rcx = v3101;

    // 0x1810e25b4: mov r8, rdi
    r8 = v3101;

    // 0x1810e25e8: imul rdx, rsi
    rdx = v2863;

    // 0x1810e25ec: mov r15, rsi
    r15 = v3171;

    // 0x1810e25fd: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1810e266a: mov rcx, r11
    rcx = v3308;

    // 0x1810e2676: or r8, rdi
    r8 = v3295;

    // 0x1810e2679: imul rcx, r8
    rcx = v3328;

    // 0x1810e267d: mov r13, r8
    r13 = v3336;

    // 0x1810e2687: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1810e2692: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1810e26b6: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1810e26c2: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1810e26ce: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x1810e26da: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1810e26e9: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1810e26f8: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1810e2707: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1810e2716: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1810e2725: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1810e2734: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1810e278c: mov rdx, rcx
    rdx = v3598;

    // 0x1810e27b1: add rcx, rax
    rcx = v3621;

    // 0x1810e27be: imul rax, r9
    rax = t1;

    // 0x1810e27c2: sub rax, r11
    rax = t2;

    // 0x1810e27c5: add rax, rcx
    rax = t3;

    // 0x1810e27d2: add rcx, rax
    rcx = t4;

    // 0x1810e27d9: mov r9, rdx
    r9 = v3600;

    // 0x1810e280a: mov rdx, rcx
    rdx = v3709;

    // 0x1810e2821: mov r12, rsi
    r12 = v3206;

    // 0x1810e2832: sub rcx, r8
    rcx = t5;

    // 0x1810e2849: add rcx, rax
    rcx = t6;

    // 0x1810e284c: imul rcx, r15
    rcx = v3783;

    // 0x1810e2850: mov rsi, r11
    rsi = v3308;

    // 0x1810e2853: sub rsi, r8
    rsi = t7;

    // 0x1810e285d: add rax, rsi
    rax = t8;

    // 0x1810e2860: sub rax, rcx
    rax = t9;

    // 0x1810e2863: imul rax, r13
    rax = v3824;

    // 0x1810e287c: sub rdx, r8
    rdx = t10;

    // 0x1810e2886: add rdx, rsi
    rdx = v3853;

    // 0x1810e2889: sub rdx, rbx
    rdx = t11;

    // 0x1810e288c: sub rdx, rcx
    rdx = t12;

    // 0x1810e288f: sub rdx, rax
    rdx = t13;

    // 0x1810e289c: add rsi, rdx
    rsi = t14;

    // 0x1810e289f: add rbx, r8
    rbx = t15;

    // 0x1810e28a2: add rbx, rcx
    rbx = t16;

    // 0x1810e28a5: add rbx, rax
    rbx = t17;

    // 0x1810e28ac: add rbx, rsi
    rbx = v3930;

    // 0x1810e28e4: mov rsi, rax
    rsi = v3990;

    // 0x1810e2914: mov rax, rsi
    rax = v4012;

    // 0x1810e2940: mov rdx, rax
    rdx = v4086;

    // 0x1810e2a36: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4133;

    // 0x1810e2a4d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4239;

    // 0x1810e2a96: mov r11, qword ptr [rbp - 0x18]
    r11 = v4034;

    // 0x1810e2b2e: mov r9, rax
    r9 = v4910;

    // 0x1810e2b31: xor r9, r8
    r9 = v4917;

    // 0x1810e2b38: mov rcx, r9
    rcx = v4928;

    // 0x1810e2b3f: mov rdi, r9
    rdi = v4928;

    // 0x1810e2b53: mov r11, rax
    r11 = v4910;

    // 0x1810e2b56: xor r11, r10
    r11 = v4957;

    // 0x1810e2b5d: mov rcx, r11
    rcx = v4968;

    // 0x1810e2b64: mov rsi, r11
    rsi = v4968;

    // 0x1810e2b96: mov r9, rax
    r9 = v4910;

    // 0x1810e2b99: xor r9, rdi
    r9 = v5035;

    // 0x1810e2ba0: mov rcx, r9
    rcx = v5046;

    // 0x1810e2ba7: mov r10, r9
    r10 = v5046;

    // 0x1810e2bae: shr r10, cl
    r10 = v5061;

    // 0x1810e2bd5: xor rax, r8
    rax = v5109;

    // 0x1810e2bdc: mov rcx, rax
    rcx = v5118;

    // 0x1810e2be3: mov r9, rax
    r9 = v5118;

    // 0x1810e2bea: shr r9, cl
    r9 = v5133;

    // 0x1810e2c1c: mov r9, qword ptr [rbp - 0x280]
    r9 = v3570;

    // 0x1810e2c29: mov r10, qword ptr [rbp - 0x88]
    r10 = v4086;

    // 0x1810e2c79: mov rax, qword ptr [rbp - 0xf0]
    rax = v3206;

    // 0x1810e2c85: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4271;

    // 0x1810e2cb0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4062;

    // 0x1810e2cce: mov rsi, r9
    rsi = v5222;

    // 0x1810e2cd8: mov r9, rdi
    r9 = v5441;

    // 0x1810e2ce5: mov rax, r10
    rax = v5233;

    // 0x1810e2d09: mov rdx, rsi
    rdx = v5488;

    // 0x1810e2d0c: mov r15, rsi
    r15 = v5488;

    // 0x1810e2d1a: mov rsi, rax
    rsi = v5521;

    // 0x1810e2d1d: mov r14, rax
    r14 = v5521;

    // 0x1810e2d73: mov rax, r9
    rax = v5501;

    // 0x1810e2d81: mov rax, r9
    rax = v5501;

    // 0x1810e2d8f: mov rax, r14
    rax = v5591;

    // 0x1810e2d9d: mov r14, r15
    r14 = v5569;

    // 0x1810e2ed4: mov r11, r10
    r11 = v6254;

    // 0x1810e2ed7: xor r11, rax
    r11 = v6261;

    // 0x1810e2ede: mov rcx, r11
    rcx = v6272;

    // 0x1810e2ee5: mov rbx, r11
    rbx = v6272;

    // 0x1810e2ef9: mov r8, r10
    r8 = v6254;

    // 0x1810e2efc: xor r8, rax
    r8 = v6301;

    // 0x1810e2f03: mov rcx, r8
    rcx = v6312;

    // 0x1810e2f0a: mov rdx, r8
    rdx = v6312;

    // 0x1810e2f1e: mov rdi, r10
    rdi = v6254;

    // 0x1810e2f21: xor rdi, r13
    rdi = v6341;

    // 0x1810e2f28: mov rcx, rdi
    rcx = v6352;

    // 0x1810e2f2f: mov rsi, rdi
    rsi = v6352;

    // 0x1810e2f43: xor r10, r12
    r10 = v6381;

    // 0x1810e2f4a: mov rcx, r10
    rcx = v6390;

    // 0x1810e2f51: mov rax, r10
    rax = v6390;

    // 0x1810e2f5e: mov r14, qword ptr [rbp - 0x128]
    r14 = v5571;

    // 0x1810e2fd3: mov r13, qword ptr [rbp - 0x20]
    r13 = v4291;

    // 0x1810e2fe1: mov rsi, r14
    rsi = v6428;

    // 0x1810e301b: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5691;

    // 0x1810e302a: mov r12, r14
    r12 = v6428;

    // 0x1810e305f: mov r10, rax
    r10 = v6743;

    // 0x1810e3062: xor r10, rsi
    r10 = v6750;

    // 0x1810e3069: mov rcx, r10
    rcx = v6761;

    // 0x1810e3070: mov rdi, r10
    rdi = v6761;

    // 0x1810e308b: mov r11, rax
    r11 = v6743;

    // 0x1810e308e: xor r11, r10
    r11 = v6801;

    // 0x1810e3095: mov rcx, r11
    rcx = v6812;

    // 0x1810e309c: mov rsi, r11
    rsi = v6812;

    // 0x1810e30ba: mov rbx, rax
    rbx = v6743;

    // 0x1810e30bd: xor rbx, r11
    rbx = v6859;

    // 0x1810e30c4: mov rcx, rbx
    rcx = v6870;

    // 0x1810e30cb: mov r10, rbx
    r10 = v6870;

    // 0x1810e30f6: xor rax, rdi
    rax = v6926;

    // 0x1810e30fd: mov rcx, rax
    rcx = v6935;

    // 0x1810e3104: mov r11, rax
    r11 = v6935;

    // 0x1810e3145: mov r14, r13
    r14 = v6545;

    // 0x1810e3159: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3206;

    // 0x1810e3180: mov rax, qword ptr [rbp - 0x188]
    rax = v5650;

    // 0x1810e318e: mov rdi, rax
    rdi = v7133;

    // 0x1810e31b7: mov r10, qword ptr [rbp - 0x268]
    r10 = v4014;

    // 0x1810e31f1: mov r10, qword ptr [rbp - 0x130]
    r10 = v4239;

    // 0x1810e3222: mov r10, qword ptr [rbp - 0x180]
    r10 = v6131;

    // 0x1810e3282: mov r11, qword ptr [rbp - 0x280]
    r11 = v3570;

    // 0x1810e328c: mov r10, qword ptr [rbp - 0x88]
    r10 = v4086;

    // 0x1810e329f: mov r9, r14
    r9 = v7027;

    // 0x1810e32f4: mov r9, r11
    r9 = v7512;

    // 0x1810e32f7: mov rax, r11
    rax = v7512;

    // 0x1810e32fe: mov rdx, r10
    rdx = v7516;

    // 0x1810e3301: mov rcx, r10
    rcx = v7516;

    // 0x1810e3310: mov r10, rcx
    r10 = v7751;

    // 0x1810e331c: mov rdi, r9
    rdi = v7725;

    // 0x1810e332a: mov r14, rdx
    r14 = v7736;

    // 0x1810e332d: mov rax, rdx
    rax = v7736;

    // 0x1810e334a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4062;

    // 0x1810e334e: mov rcx, rdi
    rcx = v7847;

    // 0x1810e3387: mov r10, r11
    r10 = v7902;

    // 0x1810e3390: mov rdx, rdi
    rdx = v7847;

    // 0x1810e339b: mov rdx, rdi
    rdx = v7847;

    // 0x1810e339e: mov r14, rdi
    r14 = v7847;

    // 0x1810e33ac: mov r11, rax
    r11 = v7795;

    // 0x1810e33b3: mov rdi, r9
    rdi = v7725;

    // 0x1810e33b6: mov r15, r9
    r15 = v7725;

    // 0x1810e33c9: mov r9, rdi
    r9 = v8009;

    // 0x1810e33cf: mov rdi, r14
    rdi = v7960;

    // 0x1810e33e8: mov rcx, r9
    rcx = v8018;

    // 0x1810e3453: mov rcx, r10
    rcx = v7925;

    // 0x1810e355e: mov r9, r8
    r9 = v8620;

    // 0x1810e3561: xor r9, rax
    r9 = v8627;

    // 0x1810e3568: mov rcx, r9
    rcx = v8638;

    // 0x1810e356f: mov r14, r9
    r14 = v8638;

    // 0x1810e3583: mov r12, r8
    r12 = v8620;

    // 0x1810e3586: xor r12, r15
    r12 = v8667;

    // 0x1810e358d: mov rcx, r12
    rcx = v8678;

    // 0x1810e3594: mov r13, r12
    r13 = v8678;

    // 0x1810e35a8: mov rdi, r8
    rdi = v8620;

    // 0x1810e35ab: xor rdi, r10
    rdi = v8707;

    // 0x1810e35b2: mov rcx, rdi
    rcx = v8718;

    // 0x1810e35b9: mov rdx, rdi
    rdx = v8718;

    // 0x1810e35c3: mov r11, qword ptr [rbp - 0x120]
    r11 = v7775;

    // 0x1810e35e5: xor r8, rbx
    r8 = v8786;

    // 0x1810e35ec: mov rcx, r8
    rcx = v8795;

    // 0x1810e35f3: mov rsi, r8
    rsi = v8795;

    // 0x1810e36b9: mov rax, qword ptr [rbp - 0x30]
    rax = v8047;

    // 0x1810e3701: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4086;

    // 0x1810e3708: mov rax, rsi
    rax = v9210;

    // 0x1810e370f: mov r13, qword ptr [rbp - 0x280]
    r13 = v3570;

    // 0x1810e3716: mov rcx, r13
    rcx = v9221;

    // 0x1810e372f: mov r14, qword ptr [rbp - 0x38]
    r14 = v4062;

    // 0x1810e3733: mov rax, r14
    rax = v9264;

    // 0x1810e374b: mov rdx, r14
    rdx = v9264;

    // 0x1810e3759: mov r12, rsi
    r12 = v9210;

    // 0x1810e3760: mov r9, r13
    r9 = v9221;

    // 0x1810e378b: mov rax, rsi
    rax = v9210;

    // 0x1810e37d3: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3557;

    // 0x1810e37da: mov rbx, rdx
    rbx = v9514;

    // 0x1810e37dd: mov rdi, r13
    rdi = v9221;

    // 0x1810e37e5: mov rax, r14
    rax = v9264;

    // 0x1810e37ed: mov rcx, rax
    rcx = v9527;

    // 0x1810e37f0: mov rsi, rax
    rsi = v9527;

    // 0x1810e3805: mov rcx, r14
    rcx = v9529;

    // 0x1810e3819: mov rax, qword ptr [rbp - 0x20]
    rax = v4291;

    // 0x1810e383d: mov rax, rdx
    rax = v9514;

    // 0x1810e3899: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v9391;

    // 0x1810e38ed: mov r8, qword ptr [rbp - 0x258]
    r8 = v9245;

    // 0x1810e3983: mov r8, rdx
    r8 = v10148;

    // 0x1810e3986: xor r8, rax
    r8 = v10155;

    // 0x1810e398d: mov rcx, r8
    rcx = v10166;

    // 0x1810e3994: mov rdi, r8
    rdi = v10166;

    // 0x1810e39a8: mov rbx, rdx
    rbx = v10148;

    // 0x1810e39ab: xor rbx, r11
    rbx = v10195;

    // 0x1810e39b2: mov rcx, rbx
    rcx = v10206;

    // 0x1810e39b9: mov r9, rbx
    r9 = v10206;

    // 0x1810e39cd: mov rsi, rdx
    rsi = v10148;

    // 0x1810e39d0: xor rsi, r13
    rsi = v10235;

    // 0x1810e39d7: mov rcx, rsi
    rcx = v10246;

    // 0x1810e39de: mov rax, rsi
    rax = v10246;

    // 0x1810e39f8: xor rdx, r10
    rdx = v10289;

    // 0x1810e39ff: mov rcx, rdx
    rcx = v10298;

    // 0x1810e3a06: mov r14, rdx
    r14 = v10298;

    // 0x1810e3a10: mov r12, qword ptr [rbp - 0x60]
    r12 = v9520;

    // 0x1810e3abc: mov rsi, qword ptr [rbp - 0x250]
    rsi = v9482;

    // 0x1810e3aeb: mov rdx, rsi
    rdx = v10609;

    // 0x1810e3aee: xor rdx, rax
    rdx = v10616;

    // 0x1810e3af5: mov rcx, rdx
    rcx = v10627;

    // 0x1810e3afc: mov rdi, rdx
    rdi = v10627;

    // 0x1810e3b10: mov rbx, rsi
    rbx = v10609;

    // 0x1810e3b13: xor rbx, r9
    rbx = v10656;

    // 0x1810e3b1a: mov rcx, rbx
    rcx = v10667;

    // 0x1810e3b21: mov r8, rbx
    r8 = v10667;

    // 0x1810e3b35: mov r15, rsi
    r15 = v10609;

    // 0x1810e3b38: xor r15, r14
    r15 = v10696;

    // 0x1810e3b3f: mov rcx, r15
    rcx = v10707;

    // 0x1810e3b46: mov r12, r15
    r12 = v10707;

    // 0x1810e3b5a: xor rsi, r13
    rsi = v10736;

    // 0x1810e3b61: mov rcx, rsi
    rcx = v10745;

    // 0x1810e3b68: mov rax, rsi
    rax = v10745;

    // 0x1810e3bd8: mov r9, qword ptr [rbp - 0x20]
    r9 = v4291;

    // 0x1810e3bf0: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3206;

    // 0x1810e3c01: mov r12, qword ptr [rbp - 0x60]
    r12 = v10329;

    // 0x1810e3c0a: mov rsi, qword ptr [rbp - 0x218]
    rsi = v8331;

    // 0x1810e3c3f: mov rsi, qword ptr [rbp - 0x258]
    rsi = v10055;

    // 0x1810e3c6a: mov r8, qword ptr [rbp - 0x260]
    r8 = v7751;

    // 0x1810e3c96: mov rdi, qword ptr [rbp - 0x190]
    rdi = v8525;

    // 0x1810e3cc5: mov rsi, qword ptr [rbp - 0x158]
    rsi = v9443;

    // 0x1810e3d06: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4086;

    // 0x1810e3d2f: mov r10, r9
    r10 = v10895;

    // 0x1810e3d54: mov rsi, rdi
    rsi = v11162;

    // 0x1810e3d74: mov r8, qword ptr [rbp - 0x120]
    r8 = v8749;

    // 0x1810e3d92: mov r11, qword ptr [rbp - 0x110]
    r11 = v9051;

    // 0x1810e3db6: mov rax, r11
    rax = v11661;

    // 0x1810e3dea: mov rcx, qword ptr [rbp - 0x150]
    rcx = v9101;

    // 0x1810e3e35: mov r9, qword ptr [rbp - 0x168]
    r9 = v3557;

    // 0x1810e3e59: mov rcx, qword ptr [rbp - 0x278]
    rcx = v3544;

    // 0x1810e3e8e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4062;

    // 0x1810e3e92: mov rax, rdx
    rax = v12010;

    // 0x1810e3ec9: mov rax, r9
    rax = v11874;

    // 0x1810e3f03: mov r11, r9
    r11 = v11874;

    // 0x1810e3f23: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4066;

    // 0x1810e3f56: mov r12, qword ptr [rbp - 0x118]
    r12 = v4375;

    // 0x1810e3faa: mov rax, qword ptr [rbp - 0x78]
    rax = v12143;

    // 0x1810e3fdf: mov rax, rdx
    rax = v12358;

    // 0x1810e4030: mov rdx, r12
    rdx = v12473;

    // 0x1810e40a6: mov rdx, rdi
    rdx = v12795;

    // 0x1810e40a9: xor rdx, rax
    rdx = v12802;

    // 0x1810e40b0: mov rcx, rdx
    rcx = v12813;

    // 0x1810e40b7: mov r8, rdx
    r8 = v12813;

    // 0x1810e40cb: mov r11, rdi
    r11 = v12795;

    // 0x1810e40ce: xor r11, r10
    r11 = v12842;

    // 0x1810e40d5: mov rcx, r11
    rcx = v12853;

    // 0x1810e40dc: mov r9, r11
    r9 = v12853;

    // 0x1810e40f0: mov r12, rdi
    r12 = v12795;

    // 0x1810e40f3: xor r12, r15
    r12 = v12882;

    // 0x1810e40fa: mov rcx, r12
    rcx = v12893;

    // 0x1810e4101: mov r13, r12
    r13 = v12893;

    // 0x1810e412e: xor rdi, rbx
    rdi = v12961;

    // 0x1810e4135: mov rcx, rdi
    rcx = v12970;

    // 0x1810e413c: mov rax, rdi
    rax = v12970;

    // 0x1810e4200: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3557;

    // 0x1810e420c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5445;

    // 0x1810e4218: mov rdx, rcx
    rdx = v13271;

    // 0x1810e4234: mov rdx, rsi
    rdx = v13256;

    // 0x1810e423b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5503;

    // 0x1810e4264: mov rax, rdx
    rax = v13326;

    // 0x1810e4267: mov r11, rdx
    r11 = v13326;

    // 0x1810e4274: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5725;

    // 0x1810e4285: mov rbx, rsi
    rbx = v13335;

    // 0x1810e42bd: mov rdx, r11
    rdx = v13385;

    // 0x1810e42ec: mov r11, qword ptr [rbp - 0x210]
    r11 = v5745;

    // 0x1810e432a: mov rdi, qword ptr [rbp - 0x2a0]
    rdi = v13370;

    // 0x1810e4339: mov r13, qword ptr [rbp - 0x178]
    r13 = v13282;

    // 0x1810e4410: mov r11, rax
    r11 = v14044;

    // 0x1810e4413: xor r11, rcx
    r11 = v14051;

    // 0x1810e441a: mov rcx, r11
    rcx = v14062;

    // 0x1810e4421: mov r8, r11
    r8 = v14062;

    // 0x1810e4435: mov rbx, rax
    rbx = v14044;

    // 0x1810e4438: xor rbx, r13
    rbx = v14091;

    // 0x1810e443f: mov rcx, rbx
    rcx = v14102;

    // 0x1810e4446: mov r12, rbx
    r12 = v14102;

    // 0x1810e445a: mov rsi, rax
    rsi = v14044;

    // 0x1810e445d: xor rsi, r10
    rsi = v14131;

    // 0x1810e4464: mov rcx, rsi
    rcx = v14142;

    // 0x1810e446b: mov rdx, rsi
    rdx = v14142;

    // 0x1810e4472: shr rdx, cl
    rdx = v14157;

    // 0x1810e4475: mov r15, qword ptr [rbp - 0x78]
    r15 = v13387;

    // 0x1810e449a: xor rax, rdi
    rax = v14210;

    // 0x1810e44a1: mov rcx, rax
    rcx = v14219;

    // 0x1810e44a8: mov r14, rax
    r14 = v14219;

    // 0x1810e4545: mov r9, qword ptr [rbp - 0x228]
    r9 = v13493;

    // 0x1810e45bd: mov rdx, rdi
    rdx = v14596;

    // 0x1810e45c0: xor rdx, rax
    rdx = v14603;

    // 0x1810e45c7: mov rcx, rdx
    rcx = v14614;

    // 0x1810e45ce: mov r11, rdx
    r11 = v14614;

    // 0x1810e45e2: mov rbx, rdi
    rbx = v14596;

    // 0x1810e45e5: xor rbx, rsi
    rbx = v14643;

    // 0x1810e45ec: mov rcx, rbx
    rcx = v14654;

    // 0x1810e45f3: mov r9, rbx
    r9 = v14654;

    // 0x1810e4607: mov r15, rdi
    r15 = v14596;

    // 0x1810e460a: xor r15, r14
    r15 = v14683;

    // 0x1810e4611: mov rcx, r15
    rcx = v14694;

    // 0x1810e4618: mov r12, r15
    r12 = v14694;

    // 0x1810e462c: xor rdi, r13
    rdi = v14723;

    // 0x1810e4633: mov rcx, rdi
    rcx = v14732;

    // 0x1810e463a: mov rax, rdi
    rax = v14732;

    // 0x1810e46aa: mov r14, qword ptr [rbp - 0xc0]
    r14 = v11958;

    // 0x1810e46c5: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3206;

    // 0x1810e46d9: mov r15, qword ptr [rbp - 0x78]
    r15 = v14173;

    // 0x1810e46ec: mov rax, qword ptr [rbp - 0x148]
    rax = v13452;

    // 0x1810e46fa: mov rdx, rax
    rdx = v14979;

    // 0x1810e4720: mov rdi, qword ptr [rbp - 0x250]
    rdi = v12123;

    // 0x1810e4759: mov rdi, qword ptr [rbp - 0x138]
    rdi = v12500;

    // 0x1810e478c: mov rdi, qword ptr [rbp - 0x178]
    rdi = v13943;

    // 0x1810e47e9: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3557;

    // 0x1810e47fe: mov rdi, r14
    rdi = v14880;

    // 0x1810e4836: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v13237;

    // 0x1810e4850: mov rax, rsi
    rax = v15537;

    // 0x1810e486c: mov rsi, qword ptr [rbp - 0x150]
    rsi = v9101;

    // 0x1810e48cf: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v13169;

    // 0x1810e4931: mov rdi, qword ptr [rbp - 0x278]
    rdi = v3544;

    // 0x1810e4985: mov rcx, qword ptr [rbp - 0x210]
    rcx = v14461;

    // 0x1810e4a05: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3557;

    // 0x1810e4a0c: mov rcx, rsi
    rcx = v16196;

    // 0x1810e4a13: mov rdx, qword ptr [rbp - 0x270]
    rdx = v7851;

    // 0x1810e4a48: mov r15, rsi
    r15 = v16196;

    // 0x1810e4a4b: mov rdx, rsi
    rdx = v16196;

    // 0x1810e4a52: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8029;

    // 0x1810e4a79: mov rdi, rcx
    rdi = v16293;

    // 0x1810e4ab8: mov rbx, rdx
    rbx = v16284;

    // 0x1810e4abb: mov rax, rdx
    rax = v16284;

    // 0x1810e4acb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7940;

    // 0x1810e4ad7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v11958;

    // 0x1810e4b25: mov rdi, qword ptr [rbp - 0x200]
    rdi = v7962;

    // 0x1810e4b56: mov rdx, qword ptr [rbp - 0x328]
    rdx = v16321;

    // 0x1810e4b65: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v16263;

    // 0x1810e4b8f: mov rax, qword ptr [rbp - 0x208]
    rax = v16358;

    // 0x1810e4c47: mov r9, rsi
    r9 = v17039;

    // 0x1810e4c4a: xor r9, rax
    r9 = v17046;

    // 0x1810e4c51: mov rcx, r9
    rcx = v17057;

    // 0x1810e4c58: mov rdi, r9
    rdi = v17057;

    // 0x1810e4c6c: mov rdx, rsi
    rdx = v17039;

    // 0x1810e4c6f: xor rdx, r8
    rdx = v17086;

    // 0x1810e4c76: mov rcx, rdx
    rcx = v17097;

    // 0x1810e4c7d: mov r11, rdx
    r11 = v17097;

    // 0x1810e4c91: mov r15, rsi
    r15 = v17039;

    // 0x1810e4c94: xor r15, r14
    r15 = v17126;

    // 0x1810e4c9b: mov rcx, r15
    rcx = v17137;

    // 0x1810e4ca2: mov r12, r15
    r12 = v17137;

    // 0x1810e4cb6: xor rsi, r13
    rsi = v17166;

    // 0x1810e4cbd: mov rcx, rsi
    rcx = v17175;

    // 0x1810e4cc4: mov rax, rsi
    rax = v17175;

    // 0x1810e4cce: mov rcx, qword ptr [rbp - 0x110]
    rcx = v16436;

    // 0x1810e4d6b: mov rdx, qword ptr [rbp - 0x160]
    rdx = v16403;

    // 0x1810e4dbd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3557;

    // 0x1810e4dc4: mov rcx, rdx
    rcx = v17547;

    // 0x1810e4dcb: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v9268;

    // 0x1810e4dfb: mov r12, rdx
    r12 = v17547;

    // 0x1810e4dfe: mov rdi, rdx
    rdi = v17547;

    // 0x1810e4e05: mov r13, qword ptr [rbp - 0x240]
    r13 = v9311;

    // 0x1810e4e36: mov r10, rdx
    r10 = v17547;

    // 0x1810e4e47: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9540;

    // 0x1810e4ec0: mov rsi, qword ptr [rbp - 0x298]
    rsi = v9622;

    // 0x1810e4efe: mov r13, qword ptr [rbp - 0x2f8]
    r13 = v17669;

    // 0x1810e4f0e: mov r15, qword ptr [rbp - 0x2e0]
    r15 = v17573;

    // 0x1810e4f82: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9540;

    // 0x1810e5005: mov rdi, rax
    rdi = v18405;

    // 0x1810e5008: xor rdi, rdx
    rdi = v18412;

    // 0x1810e500f: mov rcx, rdi
    rcx = v18423;

    // 0x1810e5016: mov r8, rdi
    r8 = v18423;

    // 0x1810e502a: mov r11, rax
    r11 = v18405;

    // 0x1810e502d: xor r11, r10
    r11 = v18452;

    // 0x1810e5034: mov rcx, r11
    rcx = v18463;

    // 0x1810e503b: mov r9, r11
    r9 = v18463;

    // 0x1810e504f: mov r14, rax
    r14 = v18405;

    // 0x1810e5052: xor r14, rsi
    r14 = v18492;

    // 0x1810e5059: mov rcx, r14
    rcx = v18503;

    // 0x1810e5060: mov r12, r14
    r12 = v18503;

    // 0x1810e5074: xor rax, r15
    rax = v18532;

    // 0x1810e507b: mov rcx, rax
    rcx = v18541;

    // 0x1810e5082: mov r13, rax
    r13 = v18541;

    // 0x1810e50e5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v18227;

    // 0x1810e50f4: mov rdx, rcx
    rdx = v18687;

    // 0x1810e5104: mov rdi, qword ptr [rbp - 0x2e8]
    rdi = v17783;

    // 0x1810e5133: mov rdi, rax
    rdi = v18782;

    // 0x1810e5136: xor rdi, rdx
    rdi = v18789;

    // 0x1810e513d: mov rcx, rdi
    rcx = v18800;

    // 0x1810e5144: mov r8, rdi
    r8 = v18800;

    // 0x1810e5158: mov r11, rax
    r11 = v18782;

    // 0x1810e515b: xor r11, r10
    r11 = v18829;

    // 0x1810e5162: mov rcx, r11
    rcx = v18840;

    // 0x1810e5169: mov r9, r11
    r9 = v18840;

    // 0x1810e517d: mov r14, rax
    r14 = v18782;

    // 0x1810e5180: xor r14, rbx
    r14 = v18869;

    // 0x1810e5187: mov rcx, r14
    rcx = v18880;

    // 0x1810e518e: mov r12, r14
    r12 = v18880;

    // 0x1810e51a2: xor rax, r15
    rax = v18909;

    // 0x1810e51a9: mov rcx, rax
    rcx = v18918;

    // 0x1810e51b0: mov r13, rax
    r13 = v18918;

    // 0x1810e5219: mov r11, qword ptr [rbp - 0xc0]
    r11 = v11958;

    // 0x1810e5236: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3206;

    // 0x1810e524a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v18227;

    // 0x1810e5257: mov rdx, qword ptr [rbp - 0x208]
    rdx = v16358;

    // 0x1810e5291: mov r8, qword ptr [rbp - 0x240]
    r8 = v18304;

    // 0x1810e52b8: mov r13, qword ptr [rbp - 0x270]
    r13 = v16213;

    // 0x1810e5356: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3557;

    // 0x1810e536e: mov r8, r11
    r8 = v19064;

    // 0x1810e53a7: mov rsi, qword ptr [rbp - 0x308]
    rsi = v17466;

    // 0x1810e53c1: mov rax, rsi
    rax = v19706;

    // 0x1810e53dd: mov rax, qword ptr [rbp - 0x210]
    rax = v14461;

    // 0x1810e5468: mov rax, qword ptr [rbp - 0x278]
    rax = v3544;

    // 0x1810e5476: mov rax, qword ptr [rbp - 0x38]
    rax = v16162;

    // 0x1810e5584: mov rdi, qword ptr [rbp - 0x38]
    rdi = v19973;

    // 0x1810e5598: mov r8, rdi
    r8 = v20360;

    // 0x1810e55a9: mov rdi, qword ptr [rbp - 0x278]
    rdi = v3544;

    // 0x1810e55b0: mov r8, rdi
    r8 = v20392;

    // 0x1810e55c4: mov r8, rdi
    r8 = v20392;

    // 0x1810e5654: mov rcx, qword ptr [rbp - 0x338]
    rcx = v3477;

    // 0x1810e565b: mov rax, rcx
    rax = v20663;

    // 0x1810e565e: shr rax, 0x22
    rax = t18;

    // 0x1810e5662: lea rsi, [rcx + 2]
    rsi = t19;

    // 0x1810e5670: and rsi, r11
    rsi = t20;

    // 0x1810e5677: mov edx, eax
    rdx = t21;

    // 0x1810e5679: adc edx, 0
    rdx = t22;

    // 0x1810e567c: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3206;

    // 0x1810e569a: mov r8, qword ptr [rbp - 0x2a8]
    r8 = v3942;

    // 0x1810e56a5: shl rdx, 0x22
    rdx = t23;

    // 0x1810e56a9: or rdx, rsi
    rdx = t24;

    // 0x1810e56b3: sub rsi, rdx
    rsi = t25;

    // 0x1810e56b6: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3171;

    // 0x1810e56bd: imul rsi, r15
    rsi = v20753;

    // 0x1810e56c8: sub rdi, rdx
    rdi = t26;

    // 0x1810e56cb: add rdx, rsi
    rdx = t27;

    // 0x1810e56ce: sub rdi, rsi
    rdi = t28;

    // 0x1810e56d1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3336;

    // 0x1810e56d8: imul rdi, rcx
    rdi = v20785;

    // 0x1810e56fa: mov r11, qword ptr [rbp - 0x248]
    r11 = v3754;

    // 0x1810e5701: lea rdi, [rdx + r11]
    rdi = t29;

    // 0x1810e5705: imul rdi, r15
    rdi = v20822;

    // 0x1810e5709: mov r13, qword ptr [rbp - 0x2b8]
    r13 = v3797;

    // 0x1810e5710: add rdx, r13
    rdx = t30;

    // 0x1810e5713: sub rdx, rdi
    rdx = t31;

    // 0x1810e5716: mov r14, qword ptr [rbp - 0x2c8]
    r14 = v3529;

    // 0x1810e571d: add rsi, r14
    rsi = t32;

    // 0x1810e5720: add rsi, rdi
    rsi = t33;

    // 0x1810e5723: imul rdx, rcx
    rdx = v20838;

    // 0x1810e5727: add rsi, rdx
    rsi = t34;

    // 0x1810e572a: mov rcx, rbx
    rcx = v20799;

    // 0x1810e5781: mov rsi, qword ptr [rbp - 0x338]
    rsi = v3477;

    // 0x1810e5788: add rsi, 0x1e
    rsi = t35;

    // 0x1810e5796: and rsi, rcx
    rsi = t36;

    // 0x1810e579d: adc eax, 0
    rax = t37;

    // 0x1810e57a0: shl rax, 0x22
    rax = t38;

    // 0x1810e57a4: or rax, rsi
    rax = t39;

    // 0x1810e57ae: mov rsi, r8
    rsi = v21069;

    // 0x1810e57b1: sub rsi, rax
    rsi = t40;

    // 0x1810e57b4: imul rsi, r15
    rsi = v21073;

    // 0x1810e57bf: mov rdi, r9
    rdi = v21085;

    // 0x1810e57c2: sub rdi, rax
    rdi = t41;

    // 0x1810e57c5: add rax, rsi
    rax = t42;

    // 0x1810e57c8: sub rdi, rsi
    rdi = t43;

    // 0x1810e57cb: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3336;

    // 0x1810e57d2: imul rdi, rbx
    rdi = v21105;

    // 0x1810e57e4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3206;

    // 0x1810e57fb: add r11, rsi
    r11 = t44;

    // 0x1810e57fe: add rsi, r13
    rsi = t45;

    // 0x1810e5801: imul r11, r15
    r11 = v21142;

    // 0x1810e5805: sub rsi, r11
    rsi = t46;

    // 0x1810e5808: add rcx, r14
    rcx = t47;

    // 0x1810e580b: add rcx, r11
    rcx = t48;

    // 0x1810e580e: imul rsi, rbx
    rsi = v21162;

    // 0x1810e5812: mov r11, rbx
    r11 = v21113;

    // 0x1810e5815: add rcx, rsi
    rcx = t49;

    // 0x1810e5862: mov rdi, rdx
    rdi = v21123;

    // 0x1810e5868: mov r10, r8
    r10 = v21069;

    // 0x1810e586b: mov r8, qword ptr [rbp - 0x2d0]
    r8 = v3490;

    // 0x1810e5886: imul rcx, r15
    rcx = v21383;

    // 0x1810e588a: mov r14, r9
    r14 = v21085;

    // 0x1810e589c: imul rax, r11
    rax = v21407;

    // 0x1810e58a0: mov r12, r11
    r12 = v21190;

    // 0x1810e58f9: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3838;

    // 0x1810e5900: mov r11, r9
    r11 = v21547;

    // 0x1810e5903: xor r11, rax
    r11 = v21545;

    // 0x1810e590a: mov rcx, r11
    rcx = v21558;

    // 0x1810e5911: mov rsi, r11
    rsi = v21558;

    // 0x1810e5925: xor r9, rax
    r9 = v21587;

    // 0x1810e592c: mov rcx, r9
    rcx = v21596;

    // 0x1810e5933: mov rbx, r9
    rbx = v21596;

    // 0x1810e5961: imul r10, r15
    r10 = v21655;

    // 0x1810e596f: imul r14, r12
    r14 = v21686;

    // 0x1810e5991: mov rax, r8
    rax = v21363;

    // 0x1810e59a2: mov rcx, rdx
    rcx = v21728;

    // 0x1810e59c6: mov rax, qword ptr [rbp - 0x10]
    rax = v21532;

    // 0x1810e59ca: imul r8, rax
    r8 = v21748;

    // 0x1810e5a06: mov r8, rdx
    r8 = v21728;

    // 0x1810e5a19: imul r15, rax
    r15 = v21853;

    // 0x1810e5a30: mov r8, rdx
    r8 = v21728;

    // 0x1810e5a43: mov r8, rax
    r8 = v21769;

    // 0x1810e5a46: imul r15, rax
    r15 = v21902;

    // 0x1810e5a5d: mov r15, rdx
    r15 = v21728;

    // 0x1810e5a70: imul rax, r8
    rax = v21953;

    // 0x1810e5a97: imul rax, r8
    rax = v22000;

    // 0x1810e5acf: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3709;

    // 0x1810e5b08: mov r9, rbx
    r9 = v22109;

    // 0x1810e5b39: mov rcx, rax
    rcx = v22065;

    // 0x1810e5b43: sub rcx, rdi
    rcx = v22178;

    // 0x1810e5b4d: add rdi, rdx
    rdi = v22047;

    // 0x1810e5b71: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3838;

    // 0x1810e5b78: mov rdx, r13
    rdx = v22252;

    // 0x1810e5b7b: xor rdx, rsi
    rdx = v22250;

    // 0x1810e5b82: mov rcx, rdx
    rcx = v22263;

    // 0x1810e5b89: mov rax, rdx
    rax = v22263;

    // 0x1810e5bc0: mov rdx, r13
    rdx = v22252;

    // 0x1810e5bc3: xor rdx, rax
    rdx = v22347;

    // 0x1810e5bca: mov rcx, rdx
    rcx = v22358;

    // 0x1810e5bd1: mov rsi, rdx
    rsi = v22358;

    // 0x1810e5be5: mov r13, qword ptr [rbp - 0x2a8]
    r13 = v21332;

    // 0x1810e5bec: mov rbx, qword ptr [rbp - 0x38]
    rbx = v21192;

    // 0x1810e5bfd: movsd xmm1, qword ptr [rbp - 0x2b0]
    zmm1 = 0x0;

    // 0x1810e5c05: movlhps xmm0, xmm1
    zmm0 = 0x4d6ccd59f8b6ce18;

    // 0x1810e5c12: mov rbx, qword ptr [rbp - 0x48]
    rbx = v21437;

    // 0x1810e5c1e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v21694;

    // 0x1810e5c33: mov rbx, qword ptr [rbp - 0x70]
    rbx = v21783;

    // 0x1810e5c37: mov r13, qword ptr [rbp - 0xf8]
    r13 = v21813;

    // 0x1810e5c6e: mov rax, qword ptr [rax + r14]
    rax = v22454;

    // 0x1810e5c83: mov rax, qword ptr [rax + r12]
    rax = v22454;

    // 0x1810e5c95: mov rax, qword ptr [rax + r10]
    rax = v22454;

    // 0x1810e5ca8: mov rcx, qword ptr [rbp - 0x248]
    rcx = v21636;

    // 0x1810e5cd5: add r8, qword ptr [rbp - 0xa8]
    r8 = v22197;

    // 0x1810e5ce4: mov rcx, qword ptr [r8 + rdi]
    rcx = v22454;

    // 0x1810e5cef: mov rax, rcx
    rax = v22630;

    // 0x1810e5d18: mov r14, qword ptr [rbp - 0x340]
    r14 = v2998;

    // 0x1810e5d1f: mov r9, r14
    r9 = v22681;

    // 0x1810e5d22: xor r9, rcx
    r9 = v22679;

    // 0x1810e5d29: mov rcx, r9
    rcx = v22692;

    // 0x1810e5d30: mov r8, r9
    r8 = v22692;

    // 0x1810e5d37: shr r8, cl
    r8 = v22707;

    // 0x1810e5d44: mov r11, r14
    r11 = v22681;

    // 0x1810e5d47: xor r11, rcx
    r11 = v22721;

    // 0x1810e5d4a: imul r11, rcx
    r11 = 0x7830343883ce5361;

    // 0x1810e5d4e: mov rcx, r11
    rcx = v22732;

    // 0x1810e5d55: mov rdx, r11
    rdx = v22732;

    // 0x1810e5d69: mov rsi, r14
    rsi = v22681;

    // 0x1810e5d6c: xor rsi, rcx
    rsi = v22761;

    // 0x1810e5d73: mov rcx, rsi
    rcx = v22772;

    // 0x1810e5d7a: mov rbx, rsi
    rbx = v22772;

    // 0x1810e5d84: movabs r15, 0xb4ad456e5bb3ad17
    r15 = 0xb4ad456e5bb3ad17;

    // 0x1810e5d8e: mov rdi, r14
    rdi = v22681;

    // 0x1810e5d91: xor rdi, r15
    rdi = v22801;

    // 0x1810e5d98: mov rcx, rdi
    rcx = v22812;

    // 0x1810e5d9f: mov r13, rdi
    r13 = v22812;

    // 0x1810e5dbe: add r10, qword ptr [rbp - 0x58]
    r10 = v22178;

    // 0x1810e5de0: imul rdx, rax
    rdx = 0xce4dd63b9f8521b9;

    // 0x1810e5e0c: xor r13, rdx
    r13 = 0xa8e4a673ba081df8;

    // 0x1810e5e1c: imul r10, qword ptr [rbp - 0x198]
    r10 = 0x0;

    // 0x1810e5e3f: add r12, r8
    r12 = 0x9ea013daf0ab38f6;

    // 0x1810e5e47: sete al
    rax = 0x0;

    // 0x1810e5e54: mov r8, r14
    r8 = v22681;

    // 0x1810e5e57: xor r8, rsi
    r8 = v23019;

    // 0x1810e5e5e: mov rcx, r8
    rcx = v23030;

    // 0x1810e5e65: mov r9, r8
    r9 = v23030;

    // 0x1810e5e88: sete bl
    rbx = 0x0;

    // 0x1810e5e8b: movabs r8, 0x66e32cc71ceee9db
    r8 = 0x66e32cc71ceee9db;

    // 0x1810e5e95: mov rdi, qword ptr [rbp - 0x20]
    rdi = v20876;

    // 0x1810e5e99: mov r9, rdi
    r9 = v23098;

    // 0x1810e5e9c: xor r9, r8
    r9 = v23096;

    // 0x1810e5e9f: imul r9, r8
    r9 = 0x5d79fc9990d46159;

    // 0x1810e5ea3: mov rcx, r9
    rcx = v23109;

    // 0x1810e5ea6: shr rcx, 0x3c
    rcx = 0x5;

    // 0x1810e5eaa: mov rsi, r9
    rsi = v23109;

    // 0x1810e5ead: shr rsi, 0x20
    rsi = 0x5d79fc99;

    // 0x1803fd698: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1803fd69d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t50;
    *(uint8_t*)0x7fff001fee4e = t51;
    *(uint8_t*)0x7fff001fee4d = t52;
    *(uint8_t*)0x7fff001fee4c = t53;
    *(uint8_t*)0x7fff001fee4b = t54;
    *(uint8_t*)0x7fff001fee4a = t55;
    *(uint8_t*)0x7fff001fee49 = t56;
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
    *(uint8_t*)0x7fff001fee7f = t57;
    *(uint8_t*)0x7fff001fee7e = t58;
    *(uint8_t*)0x7fff001fee7d = t59;
    *(uint8_t*)0x7fff001fee7c = t60;
    *(uint8_t*)0x7fff001fee7b = t61;
    *(uint8_t*)0x7fff001fee7a = t62;
    *(uint8_t*)0x7fff001fee79 = t63;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t64;
    *(uint8_t*)0x7fff001fee26 = t65;
    *(uint8_t*)0x7fff001fee25 = t66;
    *(uint8_t*)0x7fff001fee24 = t67;
    *(uint8_t*)0x7fff001fee23 = t68;
    *(uint8_t*)0x7fff001fee22 = t69;
    *(uint8_t*)0x7fff001fee21 = t70;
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
    *(uint8_t*)0x7fff001feebf = t71;
    *(uint8_t*)0x7fff001feebe = t72;
    *(uint8_t*)0x7fff001feebd = t73;
    *(uint8_t*)0x7fff001feebc = t74;
    *(uint8_t*)0x7fff001feebb = t75;
    *(uint8_t*)0x7fff001feeba = t76;
    *(uint8_t*)0x7fff001feeb9 = t77;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t78;
    *(uint8_t*)0x7fff001feec6 = t79;
    *(uint8_t*)0x7fff001feec5 = t80;
    *(uint8_t*)0x7fff001feec4 = t81;
    *(uint8_t*)0x7fff001feec3 = t82;
    *(uint8_t*)0x7fff001feec2 = t83;
    *(uint8_t*)0x7fff001feec1 = t84;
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
    *(uint8_t*)0x7fff001feee7 = t85;
    *(uint8_t*)0x7fff001feee6 = t86;
    *(uint8_t*)0x7fff001feee5 = t87;
    *(uint8_t*)0x7fff001feee4 = t88;
    *(uint8_t*)0x7fff001feee3 = t89;
    *(uint8_t*)0x7fff001feee2 = t90;
    *(uint8_t*)0x7fff001feee1 = t91;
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
    *(uint8_t*)0x7fff001feeff = t92;
    *(uint8_t*)0x7fff001feefe = t93;
    *(uint8_t*)0x7fff001feefd = t94;
    *(uint8_t*)0x7fff001feefc = t95;
    *(uint8_t*)0x7fff001feefb = t96;
    *(uint8_t*)0x7fff001feefa = t97;
    *(uint8_t*)0x7fff001feef9 = t98;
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
    *(uint8_t*)0x7fff001fef0f = t99;
    *(uint8_t*)0x7fff001fef0e = t100;
    *(uint8_t*)0x7fff001fef0d = t101;
    *(uint8_t*)0x7fff001fef0c = t102;
    *(uint8_t*)0x7fff001fef0b = t103;
    *(uint8_t*)0x7fff001fef0a = t104;
    *(uint8_t*)0x7fff001fef09 = t105;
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
    *(uint8_t*)0x7fff001fef37 = t106;
    *(uint8_t*)0x7fff001fef36 = t107;
    *(uint8_t*)0x7fff001fef35 = t108;
    *(uint8_t*)0x7fff001fef34 = t109;
    *(uint8_t*)0x7fff001fef33 = t110;
    *(uint8_t*)0x7fff001fef32 = t111;
    *(uint8_t*)0x7fff001fef31 = t112;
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
    *(uint8_t*)0x7fff001fef67 = t113;
    *(uint8_t*)0x7fff001fef66 = t114;
    *(uint8_t*)0x7fff001fef65 = t115;
    *(uint8_t*)0x7fff001fef64 = t116;
    *(uint8_t*)0x7fff001fef63 = t117;
    *(uint8_t*)0x7fff001fef62 = t118;
    *(uint8_t*)0x7fff001fef61 = t119;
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
    *(uint8_t*)0x7fff001fef7f = t120;
    *(uint8_t*)0x7fff001fef7e = t121;
    *(uint8_t*)0x7fff001fef7d = t122;
    *(uint8_t*)0x7fff001fef7c = t123;
    *(uint8_t*)0x7fff001fef7b = t124;
    *(uint8_t*)0x7fff001fef7a = t125;
    *(uint8_t*)0x7fff001fef79 = t126;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t127;
    *(uint8_t*)0x7fff001fefbe = t128;
    *(uint8_t*)0x7fff001fefbd = t129;
    *(uint8_t*)0x7fff001fefbc = t130;
    *(uint8_t*)0x7fff001fefbb = t131;
    *(uint8_t*)0x7fff001fefba = t132;
    *(uint8_t*)0x7fff001fefb9 = t133;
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

    // 0x1803fd6a7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180024bbd: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xcd;
    *(uint8_t*)0x7fff001fee46 = 0xb4;
    *(uint8_t*)0x7fff001fee45 = 0xd2;
    *(uint8_t*)0x7fff001fee44 = 0x6f;
    *(uint8_t*)0x7fff001fee43 = 0x97;
    *(uint8_t*)0x7fff001fee42 = 0x4c;
    *(uint8_t*)0x7fff001fee41 = 0x6f;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180024bce: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9;
    *(uint8_t*)0x7fff001fefde = 0xec;
    *(uint8_t*)0x7fff001fefdd = 0x89;
    *(uint8_t*)0x7fff001fefdc = 0x90;
    *(uint8_t*)0x7fff001fefdb = 0xd1;
    *(uint8_t*)0x7fff001fefda = 0xbd;
    *(uint8_t*)0x7fff001fefd9 = 0x73;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810e2481: push rbp
    *(uint8_t*)0x7fff001fee37 = t127;
    *(uint8_t*)0x7fff001fee36 = t128;
    *(uint8_t*)0x7fff001fee35 = t129;
    *(uint8_t*)0x7fff001fee34 = t130;
    *(uint8_t*)0x7fff001fee33 = t131;
    *(uint8_t*)0x7fff001fee32 = t132;
    *(uint8_t*)0x7fff001fee31 = t133;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810e24a7: mov qword ptr [rbp - 0x480], rsi
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v2802;

    // 0x1810e24bb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2539: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2540: mov byte ptr [rbp - 0x98], r9b
    *(uint8_t*)0x7fff001fed98 = 0x1;

    // 0x1810e2576: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = 0xed;
    *(uint8_t*)0x7fff001fec4e = 0x14;
    *(uint8_t*)0x7fff001fec4d = 0x9b;
    *(uint8_t*)0x7fff001fec4c = 0x21;
    *(uint8_t*)0x7fff001fec4b = 0xd;
    *(uint8_t*)0x7fff001fec4a = 0xc3;
    *(uint8_t*)0x7fff001fec49 = 0x61;
    *(uint64_t*)0x7fff001fec48 = v2958;

    // 0x1810e258a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2590: mov byte ptr [rbp - 0x99], bl
    *(uint8_t*)0x7fff001fed97 = 0x1;

    // 0x1810e25d2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e25dd: mov dword ptr [rbp - 0x380], ecx
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint8_t*)0x7fff001feab0 = 0x1;
    *(uint32_t*)0x7fff001feab0 = 0x1;

    // 0x1810e25ef: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3171;

    // 0x1810e25f6: mov qword ptr [rbp - 0x460], r12
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x7f;
    *(uint8_t*)0x7fff001fe9d4 = 0xff;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x1f;
    *(uint8_t*)0x7fff001fe9d1 = 0xee;
    *(uint64_t*)0x7fff001fe9d0 = v2673;

    // 0x1810e260f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9e2130a0fcfe9e19;

    // 0x1810e2612: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1810e2622: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9e2130a0fcfe9e1a;

    // 0x1810e2629: mov qword ptr [rbp - 0x2d8], rdi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v3239;

    // 0x1810e263c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xea44ea118996ac08;

    // 0x1810e2642: mov dword ptr [rbp - 0x19c], ebx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1810e2655: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xea44ea118996ac07;

    // 0x1810e265c: mov qword ptr [rbp - 0x3c8], r8
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v3295;

    // 0x1810e2680: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v3336;

    // 0x1810e268b: mov qword ptr [rbp - 0x3d0], rdx
    *(uint8_t*)0x7fff001fea67 = 0xcd;
    *(uint8_t*)0x7fff001fea66 = 0xb4;
    *(uint8_t*)0x7fff001fea65 = 0xd2;
    *(uint8_t*)0x7fff001fea64 = 0x6f;
    *(uint8_t*)0x7fff001fea63 = 0x97;
    *(uint8_t*)0x7fff001fea62 = 0x4c;
    *(uint8_t*)0x7fff001fea61 = 0x6f;
    *(uint64_t*)0x7fff001fea60 = v3360;

    // 0x1810e2697: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = t134;
    *(uint8_t*)0x7fff001feaee = t135;
    *(uint8_t*)0x7fff001feaed = t136;
    *(uint8_t*)0x7fff001feaec = t137;
    *(uint8_t*)0x7fff001feaeb = t138;
    *(uint8_t*)0x7fff001feaea = t139;
    *(uint8_t*)0x7fff001feae9 = t140;
    *(uint64_t*)0x7fff001feae8 = v3373;

    // 0x1810e26a3: mov qword ptr [rbp - 0x458], rdx
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v3386;

    // 0x1810e26af: mov qword ptr [rbp - 0x450], rdx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v3399;

    // 0x1810e26bb: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea77 = t141;
    *(uint8_t*)0x7fff001fea76 = t142;
    *(uint8_t*)0x7fff001fea75 = t143;
    *(uint8_t*)0x7fff001fea74 = t144;
    *(uint8_t*)0x7fff001fea73 = t145;
    *(uint8_t*)0x7fff001fea72 = t146;
    *(uint8_t*)0x7fff001fea71 = t147;
    *(uint64_t*)0x7fff001fea70 = v3412;

    // 0x1810e26c7: mov qword ptr [rbp - 0x498], rdx
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x1;
    *(uint8_t*)0x7fff001fe99b = 0x7f;
    *(uint8_t*)0x7fff001fe99a = 0xff;
    *(uint8_t*)0x7fff001fe999 = 0xb6;
    *(uint64_t*)0x7fff001fe998 = v3425;

    // 0x1810e26d3: mov qword ptr [rbp - 0x468], r9
    *(uint8_t*)0x7fff001fe9cf = t148;
    *(uint8_t*)0x7fff001fe9ce = t149;
    *(uint8_t*)0x7fff001fe9cd = t150;
    *(uint8_t*)0x7fff001fe9cc = t151;
    *(uint8_t*)0x7fff001fe9cb = t152;
    *(uint8_t*)0x7fff001fe9ca = t153;
    *(uint8_t*)0x7fff001fe9c9 = t154;
    *(uint64_t*)0x7fff001fe9c8 = v3438;

    // 0x1810e26e2: mov qword ptr [rbp - 0x478], rdx
    *(uint8_t*)0x7fff001fe9bf = t155;
    *(uint8_t*)0x7fff001fe9be = t156;
    *(uint8_t*)0x7fff001fe9bd = t157;
    *(uint8_t*)0x7fff001fe9bc = t158;
    *(uint8_t*)0x7fff001fe9bb = t159;
    *(uint8_t*)0x7fff001fe9ba = t160;
    *(uint8_t*)0x7fff001fe9b9 = t161;
    *(uint64_t*)0x7fff001fe9b8 = v3451;

    // 0x1810e26f1: mov qword ptr [rbp - 0x470], rdx
    *(uint8_t*)0x7fff001fe9c7 = t162;
    *(uint8_t*)0x7fff001fe9c6 = t163;
    *(uint8_t*)0x7fff001fe9c5 = t164;
    *(uint8_t*)0x7fff001fe9c4 = t165;
    *(uint8_t*)0x7fff001fe9c3 = t166;
    *(uint8_t*)0x7fff001fe9c2 = t167;
    *(uint8_t*)0x7fff001fe9c1 = t168;
    *(uint64_t*)0x7fff001fe9c0 = v3464;

    // 0x1810e2700: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = t169;
    *(uint8_t*)0x7fff001feafe = t170;
    *(uint8_t*)0x7fff001feafd = t171;
    *(uint8_t*)0x7fff001feafc = t172;
    *(uint8_t*)0x7fff001feafb = t173;
    *(uint8_t*)0x7fff001feafa = t174;
    *(uint8_t*)0x7fff001feaf9 = t175;
    *(uint64_t*)0x7fff001feaf8 = v3477;

    // 0x1810e270f: mov qword ptr [rbp - 0x2d0], rbx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x7f;
    *(uint8_t*)0x7fff001feb64 = 0xff;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x1f;
    *(uint8_t*)0x7fff001feb61 = 0xf0;
    *(uint64_t*)0x7fff001feb60 = v3490;

    // 0x1810e271e: mov qword ptr [rbp - 0x488], rdx
    *(uint8_t*)0x7fff001fe9af = t176;
    *(uint8_t*)0x7fff001fe9ae = t177;
    *(uint8_t*)0x7fff001fe9ad = t178;
    *(uint8_t*)0x7fff001fe9ac = t179;
    *(uint8_t*)0x7fff001fe9ab = t180;
    *(uint8_t*)0x7fff001fe9aa = t181;
    *(uint8_t*)0x7fff001fe9a9 = t182;
    *(uint64_t*)0x7fff001fe9a8 = v3503;

    // 0x1810e272d: mov qword ptr [rbp - 0x490], rdx
    *(uint8_t*)0x7fff001fe9a7 = t183;
    *(uint8_t*)0x7fff001fe9a6 = t184;
    *(uint8_t*)0x7fff001fe9a5 = t185;
    *(uint8_t*)0x7fff001fe9a4 = t186;
    *(uint8_t*)0x7fff001fe9a3 = t187;
    *(uint8_t*)0x7fff001fe9a2 = t188;
    *(uint8_t*)0x7fff001fe9a1 = t189;
    *(uint64_t*)0x7fff001fe9a0 = v3516;

    // 0x1810e2744: mov qword ptr [rbp - 0x3b8], rdx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v3531;

    // 0x1810e2753: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3544;

    // 0x1810e2762: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3557;

    // 0x1810e2774: mov dword ptr [rbp - 0x2b0], eax
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x1810e2786: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x21e34e5cbe2532b2;

    // 0x1810e2799: mov qword ptr [rbp - 0x340], r10
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v2998;

    // 0x1810e27dc: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3600;

    // 0x1810e280d: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x4a;
    *(uint8_t*)0x7fff001fecc6 = 0x6a;
    *(uint8_t*)0x7fff001fecc5 = 0x40;
    *(uint8_t*)0x7fff001fecc4 = 0x9d;
    *(uint8_t*)0x7fff001fecc3 = 0x4f;
    *(uint8_t*)0x7fff001fecc2 = 0x58;
    *(uint8_t*)0x7fff001fecc1 = 0x79;
    *(uint64_t*)0x7fff001fecc0 = v3709;

    // 0x1810e2824: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x9;
    *(uint8_t*)0x7fff001fed46 = 0xec;
    *(uint8_t*)0x7fff001fed45 = 0x89;
    *(uint8_t*)0x7fff001fed44 = 0x90;
    *(uint8_t*)0x7fff001fed43 = 0xd1;
    *(uint8_t*)0x7fff001fed42 = 0xbd;
    *(uint8_t*)0x7fff001fed41 = 0x73;
    *(uint64_t*)0x7fff001fed40 = v3206;

    // 0x1810e2835: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t190;
    *(uint8_t*)0x7fff001febee = t191;
    *(uint8_t*)0x7fff001febed = t192;
    *(uint8_t*)0x7fff001febec = t193;
    *(uint8_t*)0x7fff001febeb = t194;
    *(uint8_t*)0x7fff001febea = t195;
    *(uint8_t*)0x7fff001febe9 = t196;
    *(uint64_t*)0x7fff001febe8 = v3754;

    // 0x1810e2856: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = t197;
    *(uint8_t*)0x7fff001feb7e = t198;
    *(uint8_t*)0x7fff001feb7d = t199;
    *(uint8_t*)0x7fff001feb7c = t200;
    *(uint8_t*)0x7fff001feb7b = t201;
    *(uint8_t*)0x7fff001feb7a = t202;
    *(uint8_t*)0x7fff001feb79 = t203;
    *(uint64_t*)0x7fff001feb78 = v3797;

    // 0x1810e2875: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3838;

    // 0x1810e287f: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = t204;
    *(uint8_t*)0x7fff001feb6e = t205;
    *(uint8_t*)0x7fff001feb6d = t206;
    *(uint8_t*)0x7fff001feb6c = t207;
    *(uint8_t*)0x7fff001feb6b = t208;
    *(uint8_t*)0x7fff001feb6a = t209;
    *(uint8_t*)0x7fff001feb69 = t210;
    *(uint64_t*)0x7fff001feb68 = v3529;

    // 0x1810e28af: mov qword ptr [rbp - 0x2a8], rbx
    *(uint8_t*)0x7fff001feb8f = t211;
    *(uint8_t*)0x7fff001feb8e = t212;
    *(uint8_t*)0x7fff001feb8d = t213;
    *(uint8_t*)0x7fff001feb8c = t214;
    *(uint8_t*)0x7fff001feb8b = t215;
    *(uint8_t*)0x7fff001feb8a = t216;
    *(uint8_t*)0x7fff001feb89 = t217;
    *(uint64_t*)0x7fff001feb88 = v3942;

    // 0x1810e28c4: mov dword ptr [rbp - 0x208], eax
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1810e28d9: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1810e28ea: mov qword ptr [rbp - 0x268], r8
    *(uint64_t*)0x7fff001febc8 = v4014;

    // 0x1810e28f6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4034;

    // 0x1810e290a: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v4066;

    // 0x1810e2928: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e292e: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2937: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4133;

    // 0x1810e2943: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4086;

    // 0x1810e294d: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1810e2950: mov qword ptr [rbp - 0x280], r14
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3570;

    // 0x1810e297d: mov qword ptr [rbp - 0x130], r11
    *(uint64_t*)0x7fff001fed00 = v4239;

    // 0x1810e2987: mov byte ptr [rbp - 0x4a], al
    *(uint8_t*)0x7fff001fede6 = 0x0;

    // 0x1810e2993: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4271;

    // 0x1810e299b: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4291;

    // 0x1810e29af: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4062;

    // 0x1810e29b9: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1810e29cd: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4375;

    // 0x1810e29e2: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1810e29ec: cmp r10b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e29f6: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2a11: cmp r13b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2a1c: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2a47: cmp dil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2a5a: test r14b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2a72: cmp r14b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2a7e: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2aa6: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e2ab0: cmp dil, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1810e2abf: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1810e2ad6: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v4793;

    // 0x1810e2ae1: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4806;

    // 0x1810e2af4: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4840;

    // 0x1810e2b0b: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x1810e2c46: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1810e2c50: mov dword ptr [rbp - 0xd8], r14d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1810e2c72: mov byte ptr [rbp - 0x90], sil
    *(uint8_t*)0x7fff001feda0 = 0x0;

    // 0x1810e2cb9: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5445;

    // 0x1810e2cde: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5503;

    // 0x1810e2cf5: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2cfb: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2d13: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v5571;

    // 0x1810e2d24: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5593;

    // 0x1810e2d47: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v5650;

    // 0x1810e2d63: mov qword ptr [rbp - 0x190], r13
    *(uint64_t*)0x7fff001feca0 = v5691;

    // 0x1810e2d7a: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v5725;

    // 0x1810e2d88: mov qword ptr [rbp - 0x210], rax
    *(uint64_t*)0x7fff001fec20 = v5745;

    // 0x1810e2daf: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2db9: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2dd4: cmp r12b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2de0: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2dff: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2e09: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2e20: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2e2c: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2e3d: cmp byte ptr [rbp - 0x60], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1810e2e47: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2e57: cmp sil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2e68: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e2e6f: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6131;

    // 0x1810e2e79: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v6144;

    // 0x1810e2e95: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6184;

    // 0x1810e2eae: mov dword ptr [rbp - 0x378], eax
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint32_t*)0x7fff001feab8 = 0x0;

    // 0x1810e3040: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1810e314c: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1810e316d: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6691;

    // 0x1810e3191: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7133;

    // 0x1810e31a9: mov byte ptr [rbp - 0x95], r15b
    *(uint8_t*)0x7fff001fed9b = 0x0;

    // 0x1810e31c2: mov qword ptr [rbp - 0x268], r10
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v7208;

    // 0x1810e31ff: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7275;

    // 0x1810e3252: cmp dil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3261: cmp bl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3267: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e3272: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3299: mov dword ptr [rbp - 0x37c], edi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint32_t*)0x7fff001feab4 = 0x0;

    // 0x1810e3313: mov qword ptr [rbp - 0x260], rcx
    *(uint64_t*)0x7fff001febd0 = v7751;

    // 0x1810e3323: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v7775;

    // 0x1810e3334: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v7797;

    // 0x1810e3355: mov qword ptr [rbp - 0x270], rcx
    *(uint64_t*)0x7fff001febc0 = v7851;

    // 0x1810e3367: mov dword ptr [rbp - 0xc0], ebx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1810e3381: mov byte ptr [rbp - 0x3c], dl
    *(uint8_t*)0x7fff001fedf4 = 0x0;

    // 0x1810e3397: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v7940;

    // 0x1810e33a5: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v7962;

    // 0x1810e33d6: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v8029;

    // 0x1810e33e1: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e33eb: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v8018;

    // 0x1810e3400: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e340a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8047;

    // 0x1810e340e: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e342a: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3434: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e345d: cmp r10b, byte ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e346f: mov byte ptr [rbp - 0x97], r8b
    *(uint8_t*)0x7fff001fed99 = 0x0;

    // 0x1810e3476: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e3481: cmp r8b, dl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1810e348d: cmp r8b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3497: mov qword ptr [rbp - 0x218], rax
    *(uint64_t*)0x7fff001fec18 = v8331;

    // 0x1810e34a4: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e34bc: mov byte ptr [rbp - 0x96], r10b
    *(uint8_t*)0x7fff001fed9a = 0x0;

    // 0x1810e34ce: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1810e34d8: cmp r10b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e34e5: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e34fd: mov dword ptr [rbp - 0x36c], edi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0x0;

    // 0x1810e3507: mov dword ptr [rbp - 0x370], esi
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x1810e3511: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v8525;

    // 0x1810e3528: mov dword ptr [rbp - 0x374], ecx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint32_t*)0x7fff001feabc = 0x0;

    // 0x1810e3668: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8749;

    // 0x1810e369b: mov byte ptr [rbp - 0x64], cl
    *(uint8_t*)0x7fff001fedcc = 0x0;

    // 0x1810e36a9: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v9051;

    // 0x1810e36b3: cmp al, byte ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e36c3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9082;

    // 0x1810e36cd: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9101;

    // 0x1810e36ee: mov qword ptr [rbp - 0x3a8], rdx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v9129;

    // 0x1810e3728: mov qword ptr [rbp - 0x258], rdx
    *(uint64_t*)0x7fff001febd8 = v9245;

    // 0x1810e373a: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v9268;

    // 0x1810e3752: mov qword ptr [rbp - 0x240], rdx
    *(uint64_t*)0x7fff001febf0 = v9311;

    // 0x1810e376d: mov qword ptr [rbp - 0x1e0], rdi
    *(uint64_t*)0x7fff001fec50 = v9349;

    // 0x1810e3774: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e377a: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e377e: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1810e3784: mov qword ptr [rbp - 0x2c0], rdx
    *(uint64_t*)0x7fff001feb70 = v9391;

    // 0x1810e37ad: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v9443;

    // 0x1810e37c1: mov qword ptr [rbp - 0x250], rax
    *(uint64_t*)0x7fff001febe0 = v9482;

    // 0x1810e37f7: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v9540;

    // 0x1810e37fe: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v9520;

    // 0x1810e3808: mov qword ptr [rbp - 0x238], r14
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint64_t*)0x7fff001febf8 = v9529;

    // 0x1810e3830: mov qword ptr [rbp - 0x298], rsi
    *(uint64_t*)0x7fff001feb98 = v9622;

    // 0x1810e384f: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3859: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3874: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e387e: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e38a8: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e38ad: mov byte ptr [rbp - 0x93], al
    *(uint8_t*)0x7fff001fed9d = 0x0;

    // 0x1810e38b9: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e38cb: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e38d0: mov byte ptr [rbp - 0x94], al
    *(uint8_t*)0x7fff001fed9c = 0x0;

    // 0x1810e38df: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e38fa: cmp al, byte ptr [rbp - 5]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e3904: cmp r15b, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1810e3913: cmp dil, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1810e392b: mov dword ptr [rbp - 0x360], ecx
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x1810e3935: mov dword ptr [rbp - 0x364], eax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x1810e393f: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10055;

    // 0x1810e3952: mov dword ptr [rbp - 0x368], eax
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0x0;

    // 0x1810e3a97: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10329;

    // 0x1810e3ab6: mov byte ptr [rbp - 0x49], dl
    *(uint8_t*)0x7fff001fede7 = 0x0;

    // 0x1810e3be3: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1810e3c15: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v10978;

    // 0x1810e3c78: mov qword ptr [rbp - 0x260], r8
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v11117;

    // 0x1810e3cb1: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e3cba: cmp bl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1810e3cd5: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11263;

    // 0x1810e3cfd: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1810e3d18: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11392;

    // 0x1810e3dfa: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v11757;

    // 0x1810e3e74: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11958;

    // 0x1810e3e7e: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v11980;

    // 0x1810e3e99: mov qword ptr [rbp - 0x290], rax
    *(uint64_t*)0x7fff001feba0 = v12014;

    // 0x1810e3eb0: mov dword ptr [rbp - 0x8c], r8d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1810e3ec3: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1810e3ee4: mov qword ptr [rbp - 0x250], rdx
    *(uint64_t*)0x7fff001febe0 = v12123;

    // 0x1810e3eef: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v12143;

    // 0x1810e3f1d: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3f33: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1810e3f3d: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3f48: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3f6b: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3f76: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3f93: cmp r13b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3fbd: cmp r11b, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e3fcb: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1810e3fd8: cmp r15b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e3fe5: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v12500;

    // 0x1810e3ff1: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4014: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1810e401e: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4029: mov qword ptr [rbp - 0x430], r11
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v12612;

    // 0x1810e4038: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4052: mov dword ptr [rbp - 0x35c], edx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x1810e405c: mov dword ptr [rbp - 0x238], eax
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x1810e4072: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v12730;

    // 0x1810e41b2: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1810e41d1: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v13169;

    // 0x1810e41f9: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13237;

    // 0x1810e4220: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v13282;

    // 0x1810e4248: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e424e: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e425d: mov qword ptr [rbp - 0x2a0], r9
    *(uint64_t*)0x7fff001feb90 = v13370;

    // 0x1810e426e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13387;

    // 0x1810e4293: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v13452;

    // 0x1810e42ad: mov qword ptr [rbp - 0x228], rsi
    *(uint64_t*)0x7fff001fec08 = v13493;

    // 0x1810e42d5: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e42df: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4301: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e430c: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4346: cmp al, byte ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e4352: cmp bl, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1810e435d: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4366: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4386: cmp bl, sil
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1810e4390: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e439c: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e43b3: mov dword ptr [rbp - 0x358], edx
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x1810e43bc: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v13930;

    // 0x1810e43c7: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13943;

    // 0x1810e43de: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v13981;

    // 0x1810e4520: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14173;

    // 0x1810e453c: mov byte ptr [rbp - 6], dl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1810e4561: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v14461;

    // 0x1810e4583: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v14489;

    // 0x1810e46b8: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1810e46fd: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14979;

    // 0x1810e472e: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v15052;

    // 0x1810e4767: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v15119;

    // 0x1810e47ba: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e47c7: cmp bl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e47cd: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e47d8: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e47f8: mov dword ptr [rbp - 0x13c], edx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x1810e487c: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v15590;

    // 0x1810e4923: mov dword ptr [rbp - 0x1c8], edi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1810e4942: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1810e4957: cmp word ptr [rbp - 0x208], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4964: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1810e4973: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e497c: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1810e49e5: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1810e49ed: mov dword ptr [rbp - 0x1b8], edx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1810e49f7: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v16162;

    // 0x1810e49ff: mov dword ptr [rbp - 0x1d0], ecx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1810e4a21: mov qword ptr [rbp - 0x270], rdx
    *(uint64_t*)0x7fff001febc0 = v16213;

    // 0x1810e4a31: mov dword ptr [rbp - 0x318], edi
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x1810e4a41: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16263;

    // 0x1810e4a66: cmp r14b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4a6d: mov qword ptr [rbp - 0x328], rsi
    *(uint64_t*)0x7fff001feb08 = v16321;

    // 0x1810e4a74: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4a89: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v16358;

    // 0x1810e4a92: mov byte ptr [rbp - 0x8c], al
    *(uint8_t*)0x7fff001feda4 = 0x0;

    // 0x1810e4aa9: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v16403;

    // 0x1810e4ac2: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v16436;

    // 0x1810e4afd: cmp r9b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4b0e: cmp r15b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4b18: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4b3a: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4b43: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4b71: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e4b7d: cmp al, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1810e4b89: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4b98: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4bb3: cmp cl, dl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1810e4bbb: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4bc7: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4be9: mov dword ptr [rbp - 0x354], ecx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x1810e4bf3: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v16931;

    // 0x1810e4c01: mov dword ptr [rbp - 0xcc], edx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1810e4c15: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v16976;

    // 0x1810e4d51: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17206;

    // 0x1810e4d8f: mov byte ptr [rbp - 0x220], sil
    *(uint8_t*)0x7fff001fec10 = 0x0;

    // 0x1810e4d99: mov qword ptr [rbp - 0x308], r8
    *(uint64_t*)0x7fff001feb28 = v17466;

    // 0x1810e4dba: mov byte ptr [rbp - 0x21], al
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x1810e4de1: mov qword ptr [rbp - 0x2e0], r8
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v17573;

    // 0x1810e4e12: mov qword ptr [rbp - 0x2f0], r8
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v17639;

    // 0x1810e4e19: cmp bl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4e26: mov qword ptr [rbp - 0x2f8], rsi
    *(uint64_t*)0x7fff001feb38 = v17669;

    // 0x1810e4e2d: cmp r14b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4e3d: mov qword ptr [rbp - 0x300], r10
    *(uint64_t*)0x7fff001feb30 = v17702;

    // 0x1810e4e78: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v17783;

    // 0x1810e4e98: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4ea9: cmp r12b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4eb3: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4ed5: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4ede: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4f1b: cmp al, byte ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810e4f28: cmp cl, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1810e4f33: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4f3c: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4f5c: cmp bl, dil
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1810e4f66: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4f72: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e4f8f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18227;

    // 0x1810e4fa7: mov dword ptr [rbp - 0x2f0], edx
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x1810e4fb1: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v18291;

    // 0x1810e4fbc: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v18304;

    // 0x1810e4fd3: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v18342;

    // 0x1810e5264: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v19142;

    // 0x1810e52c6: mov qword ptr [rbp - 0x270], r13
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v19279;

    // 0x1810e52f8: cmp dl, 1
    *(bytes<0>*)<sym> = 0x1e;

    // 0x1810e5306: cmp cl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e530c: test al, 0x1f
    *(bytes<0>*)<sym> = 0x1f;

    // 0x1810e5347: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e5367: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v19544;

    // 0x1810e547d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v19973;

    // 0x1810e5489: cmp word ptr [rbp - 0x1d8], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e54a6: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e54b6: mov dword ptr [rbp - 0x30], r12d
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1810e54c3: cmp word ptr [rbp - 0x1b8], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e54dc: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e552c: mov byte ptr [rbp - 0x1d8], al
    *(uint8_t*)0x7fff001fec58 = 0x0;

    // 0x1810e55a6: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1810e55cb: cmp word ptr [rbp - 0x1d0], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e55e9: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e55f8: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e560a: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e5673: cmp rsi, 2
    *(bytes<0>*)<sym> = t218;

    // 0x1810e5677: mov edx, eax
    *(bytes<0>*)<sym> = t219;

    // 0x1810e5679: adc edx, 0
    *(bytes<0>*)<sym> = t220;

    // 0x1810e56a1: mov dword ptr [rdi + r8], ebx
    *(uint32_t*)0x7fff001fea90 = 0x0;

    // 0x1810e5732: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20876;

    // 0x1810e5757: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xc8;

    // 0x1810e5762: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e5799: cmp rsi, 0x1e
    *(bytes<0>*)<sym> = t221;

    // 0x1810e579d: adc eax, 0
    *(bytes<0>*)<sym> = t222;

    // 0x1810e5818: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t223;
    *(uint8_t*)0x7fff001fedfe = t224;
    *(uint8_t*)0x7fff001fedfd = t225;
    *(uint8_t*)0x7fff001fedfc = t226;
    *(uint8_t*)0x7fff001fedfb = t227;
    *(uint8_t*)0x7fff001fedfa = t228;
    *(uint8_t*)0x7fff001fedf9 = t229;
    *(uint64_t*)0x7fff001fedf8 = v21192;

    // 0x1810e583c: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e5844: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810e5851: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0xc8;
    *(uint64_t*)0x7fff001feb88 = v21332;

    // 0x1810e58a6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xa7;
    *(uint8_t*)0x7fff001fedee = 0x5c;
    *(uint8_t*)0x7fff001feded = 0xc3;
    *(uint8_t*)0x7fff001fedec = 0xb;
    *(uint8_t*)0x7fff001fedeb = 0x39;
    *(uint8_t*)0x7fff001fedea = 0x42;
    *(uint8_t*)0x7fff001fede9 = 0x90;
    *(uint64_t*)0x7fff001fede8 = v21437;

    // 0x1810e58b7: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x4e;
    *(uint8_t*)0x7fff001fec0e = 0xf7;
    *(uint8_t*)0x7fff001fec0d = 0x86;
    *(uint8_t*)0x7fff001fec0c = 0x34;
    *(uint8_t*)0x7fff001fec0b = 0xbf;
    *(uint8_t*)0x7fff001fec0a = 0x4d;
    *(uint8_t*)0x7fff001fec09 = 0x68;
    *(uint64_t*)0x7fff001fec08 = v21458;

    // 0x1810e58cd: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x4d;
    *(uint8_t*)0x7fff001feb7e = 0x6c;
    *(uint8_t*)0x7fff001feb7d = 0xcd;
    *(uint8_t*)0x7fff001feb7c = 0x59;
    *(uint8_t*)0x7fff001feb7b = 0xf8;
    *(uint8_t*)0x7fff001feb7a = 0xb6;
    *(uint8_t*)0x7fff001feb79 = 0xce;
    *(uint64_t*)0x7fff001feb78 = v21485;

    // 0x1810e58d8: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v21504;

    // 0x1810e58eb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21532;

    // 0x1810e5957: mov qword ptr [rbp - 0x248], rax
    *(uint64_t*)0x7fff001febe8 = v21636;

    // 0x1810e5965: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v21663;

    // 0x1810e5973: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v21694;

    // 0x1810e59d4: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x43;
    *(uint8_t*)0x7fff001fedc6 = 0x31;
    *(uint8_t*)0x7fff001fedc5 = 0x49;
    *(uint8_t*)0x7fff001fedc4 = 0x59;
    *(uint8_t*)0x7fff001fedc3 = 0xe1;
    *(uint8_t*)0x7fff001fedc2 = 0x80;
    *(uint8_t*)0x7fff001fedc1 = 0x2f;
    *(uint64_t*)0x7fff001fedc0 = v21783;

    // 0x1810e59f2: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xda;
    *(uint8_t*)0x7fff001fed3e = 0x92;
    *(uint8_t*)0x7fff001fed3d = 0xe4;
    *(uint8_t*)0x7fff001fed3c = 0x96;
    *(uint8_t*)0x7fff001fed3b = 0xb7;
    *(uint8_t*)0x7fff001fed3a = 0x4a;
    *(uint8_t*)0x7fff001fed39 = 0x8;
    *(uint64_t*)0x7fff001fed38 = v21813;

    // 0x1810e5b12: mov qword ptr [rbp - 0x308], r13
    *(uint8_t*)0x7fff001feb2f = 0x26;
    *(uint8_t*)0x7fff001feb2e = 0x72;
    *(uint8_t*)0x7fff001feb2d = 0x97;
    *(uint8_t*)0x7fff001feb2c = 0xae;
    *(uint8_t*)0x7fff001feb2b = 0x1d;
    *(uint8_t*)0x7fff001feb2a = 0xaa;
    *(uint8_t*)0x7fff001feb29 = 0xbd;
    *(uint64_t*)0x7fff001feb28 = v22115;

    // 0x1810e5b26: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0xbd;
    *(uint8_t*)0x7fff001feb26 = 0x63;
    *(uint8_t*)0x7fff001feb25 = 0x6e;
    *(uint8_t*)0x7fff001feb24 = 0x6c;
    *(uint8_t*)0x7fff001feb23 = 0xb9;
    *(uint8_t*)0x7fff001feb22 = 0x59;
    *(uint8_t*)0x7fff001feb21 = 0x7e;
    *(uint64_t*)0x7fff001feb20 = v22136;

    // 0x1810e5b2d: add qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint64_t*)0x7fff001fee18 = 0x7fff001feaa0;

    // 0x1810e5b3f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22178;

    // 0x1810e5b46: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22197;

    // 0x1810e5b60: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcca3adcf211fb39;

    // 0x1810e5b9d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x68;
    *(uint8_t*)0x7fff001fee06 = 0xe9;
    *(uint8_t*)0x7fff001fee05 = 0x6b;
    *(uint8_t*)0x7fff001fee04 = 0x4e;
    *(uint8_t*)0x7fff001fee03 = 0x44;
    *(uint8_t*)0x7fff001fee02 = 0xce;
    *(uint8_t*)0x7fff001fee01 = 0xb2;
    *(uint64_t*)0x7fff001fee00 = v22109;

    // 0x1810e5bad: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe65c7e6f1f0a0e9b;

    // 0x1810e5bf0: mov word ptr [rcx + rbx], r13w
    *(uint16_t*)0x7fff001fea90 = 0xc8c8;

    // 0x1810e5c25: movups xmmword ptr [rbx + rcx], xmm0
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint8_t*)0x7fff001fea98 = 0x0;
    *(uint128_t*)0x7fff001fea90 = 0x4d6ccd59f8b6ce18;

    // 0x1810e5c3e: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001fea97 = 0xda;
    *(uint8_t*)0x7fff001fea96 = 0x92;
    *(uint8_t*)0x7fff001fea95 = 0xe4;
    *(uint8_t*)0x7fff001fea94 = 0x96;
    *(uint8_t*)0x7fff001fea93 = 0xb7;
    *(uint8_t*)0x7fff001fea92 = 0x4a;
    *(uint8_t*)0x7fff001fea91 = 0x8;
    *(uint64_t*)0x7fff001fea90 = v22454;

    // 0x1810e5c48: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1810e5c61: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf84f1bb8994b567b;

    // 0x1810e5c72: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0xda;
    *(uint8_t*)0x7fff001feb16 = 0x92;
    *(uint8_t*)0x7fff001feb15 = 0xe4;
    *(uint8_t*)0x7fff001feb14 = 0x96;
    *(uint8_t*)0x7fff001feb13 = 0xb7;
    *(uint8_t*)0x7fff001feb12 = 0x4a;
    *(uint8_t*)0x7fff001feb11 = 0x8;
    *(uint64_t*)0x7fff001feb10 = v22520;

    // 0x1810e5c87: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xda;
    *(uint8_t*)0x7fff001fedfe = 0x92;
    *(uint8_t*)0x7fff001fedfd = 0xe4;
    *(uint8_t*)0x7fff001fedfc = 0x96;
    *(uint8_t*)0x7fff001fedfb = 0xb7;
    *(uint8_t*)0x7fff001fedfa = 0x4a;
    *(uint8_t*)0x7fff001fedf9 = 0x8;
    *(uint64_t*)0x7fff001fedf8 = v22535;

    // 0x1810e5c99: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0xda;
    *(uint8_t*)0x7fff001feba6 = 0x92;
    *(uint8_t*)0x7fff001feba5 = 0xe4;
    *(uint8_t*)0x7fff001feba4 = 0x96;
    *(uint8_t*)0x7fff001feba3 = 0xb7;
    *(uint8_t*)0x7fff001feba2 = 0x4a;
    *(uint8_t*)0x7fff001feba1 = 0x8;
    *(uint64_t*)0x7fff001feba0 = v22550;

    // 0x1810e5ca5: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1810e5cc4: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x1d;
    *(uint8_t*)0x7fff001febee = 0x2f;
    *(uint8_t*)0x7fff001febed = 0x76;
    *(uint8_t*)0x7fff001febec = 0x29;
    *(uint8_t*)0x7fff001febeb = 0xfd;
    *(uint8_t*)0x7fff001febea = 0xf0;
    *(uint8_t*)0x7fff001febe9 = 0x8a;
    *(uint64_t*)0x7fff001febe8 = v22586;

    // 0x1810e5ce8: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0xda;
    *(uint8_t*)0x7fff001feb06 = 0x92;
    *(uint8_t*)0x7fff001feb05 = 0xe4;
    *(uint8_t*)0x7fff001feb04 = 0x96;
    *(uint8_t*)0x7fff001feb03 = 0xb7;
    *(uint8_t*)0x7fff001feb02 = 0x4a;
    *(uint8_t*)0x7fff001feb01 = 0x8;
    *(uint64_t*)0x7fff001feb00 = v22630;

    // 0x1810e5d07: cmp r10, 8
    *(bytes<0>*)<sym> = 0x16b74a0892;

    // 0x1810e5e24: mov qword ptr [rbp - 0x400], r10
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v22960;

    // 0x1810e5e2e: mov qword ptr [rbp - 0x318], r8
    *(uint8_t*)0x7fff001feb1f = 0xf;
    *(uint8_t*)0x7fff001feb1e = 0x25;
    *(uint8_t*)0x7fff001feb1d = 0x29;
    *(uint8_t*)0x7fff001feb1c = 0x4;
    *(uint8_t*)0x7fff001feb1b = 0x13;
    *(uint8_t*)0x7fff001feb1a = 0xaa;
    *(uint8_t*)0x7fff001feb19 = 0x31;
    *(uint64_t*)0x7fff001feb18 = v22975;

    // 0x1810e5e85: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x639164e3a9ae753;
```
