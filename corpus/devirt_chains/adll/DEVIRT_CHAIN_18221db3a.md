# Devirtualized pseudocode — chain adll_18221db3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221db3a` |
| seed | `0xfe8698c31129268a` |
| insns_emulated | `970` |
| expected_insns | `879` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 862 |
| raw mem_writes | 1157 |
| stmts after lifting | 2019 |
| constant-only writes before fold | 1339 |
| constant-only writes after fold  | 1339 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 647 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x552a5b00adf1f3dc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2911 - v2907)
    t2 = (v3219 - v2818)
    t3 = (v2909 - v3704)
    t4 = (v3706 - v3733)
    t5 = (v3748 + v3740)
    t6 = (v3733 + v3704)
    t7 = (v5642 - v5640)
    t8 = (v5644 - v5633)
    t9 = (v5662 + v5660)
   t10 = (v5825 - v5801)
   t11 = (v5841 + v5833)
   t12 = (v5664 - v5801)
   t13 = (v5801 + v5851)
   t14 = (v5899 + v5891)
   t15 = (v5956 - v5954)
   t16 = (v5958 - v5947)
   t17 = (v5974 + v5966)
   t18 = (v6048 - v6050)
   t19 = (v6004 - v6060)
   t20 = (v5976 - v6060)
   t21 = (v6060 + v6022)
   t22 = (v6128 - v5727)
   t23 = (v6210 - v6050)
   t24 = (v6353 + v6064)
   t25 = (v6575 - v6567)
   t26 = (v6577 + v6587)
   t27 = (v6607 - v6599)
   t28 = (v6831 - v6599)
   t29 = extract<63:56>(v2056)
   t30 = extract<55:48>(v2056)
   t31 = extract<47:40>(v2056)
   t32 = extract<39:32>(v2056)
   t33 = extract<31:24>(v2056)
   t34 = extract<23:16>(v2056)
   t35 = extract<15:8>(v2056)
   t36 = extract<63:56>(v2055)
   t37 = extract<55:48>(v2055)
   t38 = extract<47:40>(v2055)
   t39 = extract<39:32>(v2055)
   t40 = extract<31:24>(v2055)
   t41 = extract<23:16>(v2055)
   t42 = extract<15:8>(v2055)
   t43 = extract<63:56>(v2049)
   t44 = extract<55:48>(v2049)
   t45 = extract<47:40>(v2049)
   t46 = extract<39:32>(v2049)
   t47 = extract<31:24>(v2049)
   t48 = extract<23:16>(v2049)
   t49 = extract<15:8>(v2049)
   t50 = extract<63:56>(v2053)
   t51 = extract<55:48>(v2053)
   t52 = extract<47:40>(v2053)
   t53 = extract<39:32>(v2053)
   t54 = extract<31:24>(v2053)
   t55 = extract<23:16>(v2053)
   t56 = extract<15:8>(v2053)
   t57 = extract<63:56>(v2054)
   t58 = extract<55:48>(v2054)
   t59 = extract<47:40>(v2054)
   t60 = extract<39:32>(v2054)
   t61 = extract<31:24>(v2054)
   t62 = extract<23:16>(v2054)
   t63 = extract<15:8>(v2054)
   t64 = extract<63:56>(v2050)
   t65 = extract<55:48>(v2050)
   t66 = extract<47:40>(v2050)
   t67 = extract<39:32>(v2050)
   t68 = extract<31:24>(v2050)
   t69 = extract<23:16>(v2050)
   t70 = extract<15:8>(v2050)
   t71 = extract<63:56>(v2059)
   t72 = extract<55:48>(v2059)
   t73 = extract<47:40>(v2059)
   t74 = extract<39:32>(v2059)
   t75 = extract<31:24>(v2059)
   t76 = extract<23:16>(v2059)
   t77 = extract<15:8>(v2059)
   t78 = extract<63:56>(v2058)
   t79 = extract<55:48>(v2058)
   t80 = extract<47:40>(v2058)
   t81 = extract<39:32>(v2058)
   t82 = extract<31:24>(v2058)
   t83 = extract<23:16>(v2058)
   t84 = extract<15:8>(v2058)
   t85 = extract<63:56>(v2057)
   t86 = extract<55:48>(v2057)
   t87 = extract<47:40>(v2057)
   t88 = extract<39:32>(v2057)
   t89 = extract<31:24>(v2057)
   t90 = extract<23:16>(v2057)
   t91 = extract<15:8>(v2057)
   t92 = extract<63:56>(v2048)
   t93 = extract<55:48>(v2048)
   t94 = extract<47:40>(v2048)
   t95 = extract<39:32>(v2048)
   t96 = extract<31:24>(v2048)
   t97 = extract<23:16>(v2048)
   t98 = extract<15:8>(v2048)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2833)
  t107 = extract<55:48>(v2833)
  t108 = extract<47:40>(v2833)
  t109 = extract<39:32>(v2833)
  t110 = extract<31:24>(v2833)
  t111 = extract<23:16>(v2833)
  t112 = extract<15:8>(v2833)
  t113 = extract<63:56>(v2846)
  t114 = extract<55:48>(v2846)
  t115 = extract<47:40>(v2846)
  t116 = extract<39:32>(v2846)
  t117 = extract<31:24>(v2846)
  t118 = extract<23:16>(v2846)
  t119 = extract<15:8>(v2846)
  t120 = extract<63:56>(v2859)
  t121 = extract<55:48>(v2859)
  t122 = extract<47:40>(v2859)
  t123 = extract<39:32>(v2859)
  t124 = extract<31:24>(v2859)
  t125 = extract<23:16>(v2859)
  t126 = extract<15:8>(v2859)
  t127 = extract<63:56>(v2907)
  t128 = extract<55:48>(v2907)
  t129 = extract<47:40>(v2907)
  t130 = extract<39:32>(v2907)
  t131 = extract<31:24>(v2907)
  t132 = extract<23:16>(v2907)
  t133 = extract<15:8>(v2907)
  t134 = extract<63:56>(v2936)
  t135 = extract<55:48>(v2936)
  t136 = extract<47:40>(v2936)
  t137 = extract<39:32>(v2936)
  t138 = extract<31:24>(v2936)
  t139 = extract<23:16>(v2936)
  t140 = extract<15:8>(v2936)
  t141 = extract<63:56>(v2949)
  t142 = extract<55:48>(v2949)
  t143 = extract<47:40>(v2949)
  t144 = extract<39:32>(v2949)
  t145 = extract<31:24>(v2949)
  t146 = extract<23:16>(v2949)
  t147 = extract<15:8>(v2949)
  t148 = extract<63:56>(v2962)
  t149 = extract<55:48>(v2962)
  t150 = extract<47:40>(v2962)
  t151 = extract<39:32>(v2962)
  t152 = extract<31:24>(v2962)
  t153 = extract<23:16>(v2962)
  t154 = extract<15:8>(v2962)
  t155 = extract<63:56>(v2975)
  t156 = extract<55:48>(v2975)
  t157 = extract<47:40>(v2975)
  t158 = extract<39:32>(v2975)
  t159 = extract<31:24>(v2975)
  t160 = extract<23:16>(v2975)
  t161 = extract<15:8>(v2975)
  t162 = extract<63:56>(v3001)
  t163 = extract<55:48>(v3001)
  t164 = extract<47:40>(v3001)
  t165 = extract<39:32>(v3001)
  t166 = extract<31:24>(v3001)
  t167 = extract<23:16>(v3001)
  t168 = extract<15:8>(v3001)
  t169 = extract<63:56>(v3014)
  t170 = extract<55:48>(v3014)
  t171 = extract<47:40>(v3014)
  t172 = extract<39:32>(v3014)
  t173 = extract<31:24>(v3014)
  t174 = extract<23:16>(v3014)
  t175 = extract<15:8>(v3014)
  t176 = extract<63:56>(v2818)
  t177 = extract<55:48>(v2818)
  t178 = extract<47:40>(v2818)
  t179 = extract<39:32>(v2818)
  t180 = extract<31:24>(v2818)
  t181 = extract<23:16>(v2818)
  t182 = extract<15:8>(v2818)
  t183 = extract<63:56>(v3770)
  t184 = extract<55:48>(v3770)
  t185 = extract<47:40>(v3770)
  t186 = extract<39:32>(v3770)
  t187 = extract<31:24>(v3770)
  t188 = extract<23:16>(v3770)
  t189 = extract<15:8>(v3770)
  t190 = extract<63:56>(v5913)
  t191 = extract<55:48>(v5913)
  t192 = extract<47:40>(v5913)
  t193 = extract<39:32>(v5913)
  t194 = extract<31:24>(v5913)
  t195 = extract<23:16>(v5913)
  t196 = extract<15:8>(v5913)
  t197 = extract<63:56>(v6064)
  t198 = extract<55:48>(v6064)
  t199 = extract<47:40>(v6064)
  t200 = extract<39:32>(v6064)
  t201 = extract<31:24>(v6064)
  t202 = extract<23:16>(v6064)
  t203 = extract<15:8>(v6064)
  t204 = extract<63:56>(v6083)
  t205 = extract<55:48>(v6083)
  t206 = extract<47:40>(v6083)
  t207 = extract<39:32>(v6083)
  t208 = extract<31:24>(v6083)
  t209 = extract<23:16>(v6083)
  t210 = extract<15:8>(v6083)
  t211 = extract<63:56>(v6130)
  t212 = extract<55:48>(v6130)
  t213 = extract<47:40>(v6130)
  t214 = extract<39:32>(v6130)
  t215 = extract<31:24>(v6130)
  t216 = extract<23:16>(v6130)
  t217 = extract<15:8>(v6130)
  t218 = extract<63:56>(v6389)
  t219 = extract<55:48>(v6389)
  t220 = extract<47:40>(v6389)
  t221 = extract<39:32>(v6389)
  t222 = extract<31:24>(v6389)
  t223 = extract<23:16>(v6389)
  t224 = extract<15:8>(v6389)
  t225 = extract<63:56>(v7302)
  t226 = extract<55:48>(v7302)
  t227 = extract<47:40>(v7302)
  t228 = extract<39:32>(v7302)
  t229 = extract<31:24>(v7302)
  t230 = extract<23:16>(v7302)
  t231 = extract<15:8>(v7302)
  t232 = extract<63:56>(v7292)
  t233 = extract<55:48>(v7292)
  t234 = extract<47:40>(v7292)
  t235 = extract<39:32>(v7292)
  t236 = extract<31:24>(v7292)
  t237 = extract<23:16>(v7292)
  t238 = extract<15:8>(v7292)
  t239 = extract<63:56>(v7258)
  t240 = extract<55:48>(v7258)
  t241 = extract<47:40>(v7258)
  t242 = extract<39:32>(v7258)
  t243 = extract<31:24>(v7258)
  t244 = extract<23:16>(v7258)
  t245 = extract<15:8>(v7258)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822b0b69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822b784b: mov rbp, rsp
    rbp = v2770;

    // 0x1822b7855: mov r9, r12
    r9 = v2673;

    // 0x1822b785c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822b7867: mov r15, qword ptr [r12 + 8]
    r15 = v2056;

    // 0x1822b7878: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822b7884: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822b7890: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x1822b7899: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1822b78c6: mov rdi, qword ptr [r9 + 0x50]
    rdi = v2054;

    // 0x1822b78d1: mov rdx, rcx
    rdx = v2909;

    // 0x1822b78d4: sub rdx, rdi
    rdx = t1;

    // 0x1822b78df: mov rsi, qword ptr [r9 + 0x68]
    rsi = v2050;

    // 0x1822b78ea: mov rax, qword ptr [r9 + 0xd8]
    rax = v2059;

    // 0x1822b78f5: mov rsi, qword ptr [r9 + 0x118]
    rsi = v2058;

    // 0x1822b7903: mov rax, qword ptr [r9 + 0x130]
    rax = v2057;

    // 0x1822b790e: mov rax, qword ptr [r9 + 0x148]
    rax = v2484;

    // 0x1822b7919: mov rsi, qword ptr [r9 + 0x160]
    rsi = v2048;

    // 0x1822b7927: mov rsi, qword ptr [r9 + 0x168]
    rsi = v2051;

    // 0x1822b7935: mov r14, qword ptr [r9 + 0x188]
    r14 = v2598;

    // 0x1822b7943: mov r11, qword ptr [r9 + 0x190]
    r11 = v2652;

    // 0x1822b795c: mov r9, rdx
    r9 = v3042;

    // 0x1822b7976: or rsi, r9
    rsi = v3057;

    // 0x1822b7998: or rdi, rdx
    rdi = v3144;

    // 0x1822b79b8: mov rdx, rcx
    rdx = v2909;

    // 0x1822b79c6: mov rdx, rcx
    rdx = v2909;

    // 0x1822b79cd: sub rdx, r15
    rdx = t2;

    // 0x1822b7a0d: mov rsi, rcx
    rsi = v2909;

    // 0x1822b7a13: mov rdx, rsi
    rdx = v3307;

    // 0x1822b7a2d: mov r15, r11
    r15 = v3040;

    // 0x1822b7a30: add r9, rdi
    r9 = v3339;

    // 0x1822b7a7e: mov rax, rdx
    rax = v3415;

    // 0x1822b7ab2: add rdi, r10
    rdi = v3359;

    // 0x1822b7b06: sub r9, r10
    r9 = v3562;

    // 0x1822b7b20: add rdi, r10
    rdi = v3599;

    // 0x1822b7b27: mov r13, rdx
    r13 = v3538;

    // 0x1822b7b2e: add rdi, r11
    rdi = v3607;

    // 0x1822b7b3e: mov r10, r14
    r10 = v3027;

    // 0x1822b7b62: add r10, r11
    r10 = v3671;

    // 0x1822b7b73: mov rax, qword ptr [rbp - 8]
    rax = v2859;

    // 0x1822b7b77: sub rcx, rax
    rcx = t3;

    // 0x1822b7b7a: mov rdx, r12
    rdx = v2905;

    // 0x1822b7b92: sub rcx, rdx
    rcx = t4;

    // 0x1822b7b9f: add rdi, rcx
    rdi = t5;

    // 0x1822b7ba6: add rdx, rax
    rdx = t6;

    // 0x1822b7ba9: add rdx, rdi
    rdx = v3762;

    // 0x1822b7bd3: imul rsi, rcx
    rsi = v3808;

    // 0x1822b7beb: mov r13, qword ptr [rbp - 0x88]
    r13 = v2820;

    // 0x1822b7bf2: mov r10, r13
    r10 = v3858;

    // 0x1822b7bfc: mov rcx, r10
    rcx = v3869;

    // 0x1822b7c03: mov rdi, r10
    rdi = v3869;

    // 0x1822b7c17: mov rbx, r13
    rbx = v3858;

    // 0x1822b7c21: mov rcx, rbx
    rcx = v3909;

    // 0x1822b7c28: mov r14, rbx
    r14 = v3909;

    // 0x1822b7c5a: mov r11, r13
    r11 = v3858;

    // 0x1822b7c64: mov rcx, r11
    rcx = v3988;

    // 0x1822b7c6b: mov rbx, r11
    rbx = v3988;

    // 0x1822b7c96: mov rbx, r13
    rbx = v3858;

    // 0x1822b7ca0: mov rcx, rbx
    rcx = v4055;

    // 0x1822b7ca7: mov r14, rbx
    r14 = v4055;

    // 0x1822b7cda: mov r11, r13
    r11 = v3858;

    // 0x1822b7ce4: mov rcx, r11
    rcx = v4138;

    // 0x1822b7ceb: mov r14, r11
    r14 = v4138;

    // 0x1822b7d27: mov r11, r13
    r11 = v3858;

    // 0x1822b7d31: mov rcx, r11
    rcx = v4228;

    // 0x1822b7d38: mov r10, r11
    r10 = v4228;

    // 0x1822b7d4c: mov r14, r13
    r14 = v3858;

    // 0x1822b7d56: mov rcx, r14
    rcx = v4268;

    // 0x1822b7d5d: mov r15, r14
    r15 = v4268;

    // 0x1822b7d85: mov r9, rcx
    r9 = v4328;

    // 0x1822b7d96: mov r11, r13
    r11 = v3858;

    // 0x1822b7da0: mov rcx, r11
    rcx = v4359;

    // 0x1822b7da7: mov rbx, r11
    rbx = v4359;

    // 0x1822b7dc8: mov rdi, rcx
    rdi = v4408;

    // 0x1822b7dd9: mov rbx, r13
    rbx = v3858;

    // 0x1822b7de3: mov rcx, rbx
    rcx = v4439;

    // 0x1822b7dea: mov r15, rbx
    r15 = v4439;

    // 0x1822b7e0b: mov rdx, rcx
    rdx = v4488;

    // 0x1822b7e19: mov r14, r8
    r14 = v2872;

    // 0x1822b7e33: sub r11, rsi
    r11 = v4534;

    // 0x1822b7e3a: mov rcx, rdi
    rcx = v4415;

    // 0x1822b7e48: mov rdx, rax
    rdx = v4571;

    // 0x1822b7e55: mov r15, r13
    r15 = v3858;

    // 0x1822b7e5f: mov rcx, r15
    rcx = v4586;

    // 0x1822b7e66: mov rax, r15
    rax = v4586;

    // 0x1822b7e8b: add r11, rsi
    r11 = v4508;

    // 0x1822b7e8e: mov rcx, rax
    rcx = v4644;

    // 0x1822b7e91: sub rcx, r11
    rcx = v4670;

    // 0x1822b7ea5: add r9, r11
    r9 = v4662;

    // 0x1822b7eb2: mov r8, r13
    r8 = v3858;

    // 0x1822b7eb5: mov rsi, r13
    rsi = v3858;

    // 0x1822b7ebf: mov rcx, rsi
    rcx = v4715;

    // 0x1822b7ec6: mov r10, rsi
    r10 = v4715;

    // 0x1822b7edd: mov r15, r13
    r15 = v3858;

    // 0x1822b7ee7: mov rcx, r15
    rcx = v4762;

    // 0x1822b7eee: mov rsi, r15
    rsi = v4762;

    // 0x1822b7f10: mov rbx, r13
    rbx = v3858;

    // 0x1822b7f1a: mov rcx, rbx
    rcx = v4824;

    // 0x1822b7f21: mov r15, rbx
    r15 = v4824;

    // 0x1822b7f5c: mov rbx, r13
    rbx = v3858;

    // 0x1822b7f66: mov rcx, rbx
    rcx = v4907;

    // 0x1822b7f6d: mov r15, rbx
    r15 = v4907;

    // 0x1822b7f8e: mov r15, qword ptr [rbp - 0x28]
    r15 = v3469;

    // 0x1822b7f98: mov r13, r14
    r13 = v4512;

    // 0x1822b7fa5: sub r11, r9
    r11 = v4976;

    // 0x1822b7fc4: mov r14, rcx
    r14 = v5014;

    // 0x1822b7fd5: mov rbx, r8
    rbx = v4704;

    // 0x1822b7fdf: mov rcx, rbx
    rcx = v5045;

    // 0x1822b7fe6: mov r10, rbx
    r10 = v5045;

    // 0x1822b7ffa: sub r10, r9
    r10 = v5085;

    // 0x1822b7ffd: sub r10, r11
    r10 = v5092;

    // 0x1822b800a: mov r15, r8
    r15 = v4704;

    // 0x1822b8014: mov rcx, r15
    rcx = v5119;

    // 0x1822b801b: mov rsi, r15
    rsi = v5119;

    // 0x1822b8043: mov r15, r8
    r15 = v4704;

    // 0x1822b804d: mov rcx, r15
    rcx = v5180;

    // 0x1822b8054: mov r10, r15
    r10 = v5180;

    // 0x1822b805b: shr r10, cl
    r10 = v5195;

    // 0x1822b8072: mov r15, r8
    r15 = v4704;

    // 0x1822b807c: mov rcx, r15
    rcx = v5238;

    // 0x1822b8083: mov r12, r15
    r12 = v5238;

    // 0x1822b80be: mov r15, r8
    r15 = v4704;

    // 0x1822b80c8: mov rcx, r15
    rcx = v5321;

    // 0x1822b80cf: mov r12, r15
    r12 = v5321;

    // 0x1822b80f4: mov r14, r13
    r14 = v4974;

    // 0x1822b80fa: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3538;

    // 0x1822b8104: add r15, r9
    r15 = v4694;

    // 0x1822b8111: sub r12, r15
    r12 = v5404;

    // 0x1822b8138: mov rcx, r8
    rcx = v5456;

    // 0x1822b813f: mov rbx, r8
    rbx = v5456;

    // 0x1822b814b: mov rdx, rax
    rdx = v5485;

    // 0x1822b815c: mov rcx, rbx
    rcx = v5505;

    // 0x1822b815f: sub rcx, r9
    rcx = v5523;

    // 0x1822b8162: sub rcx, r11
    rcx = v5525;

    // 0x1822b8165: sub rcx, rdi
    rcx = v5533;

    // 0x1822b8168: sub rcx, r12
    rcx = v5541;

    // 0x1822b8178: add r15, qword ptr [rbp - 0xa8]
    r15 = v2805;

    // 0x1822b817f: add r15, r12
    r15 = v5567;

    // 0x1822b8193: mov r13, rdx
    r13 = v5492;

    // 0x1822b819d: add rcx, rax
    rcx = v5585;

    // 0x1822b81a0: mov r15, rcx
    r15 = v5610;

    // 0x1822b81b7: mov r11, qword ptr [rbp - 0x70]
    r11 = v2988;

    // 0x1822b81bb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2818;

    // 0x1822b81bf: sub rcx, r11
    rcx = t7;

    // 0x1822b81c2: sub rcx, rax
    rcx = t8;

    // 0x1822b81c5: mov rdx, rcx
    rdx = v5652;

    // 0x1822b81d2: add rcx, rdx
    rcx = t9;

    // 0x1822b81d5: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4488;

    // 0x1822b81e3: mov r12, r14
    r12 = v5381;

    // 0x1822b81e8: mov r8, qword ptr [rbp - 0x28]
    r8 = v5014;

    // 0x1822b81ec: or r8, qword ptr [rbp - 0x90]
    r8 = v4986;

    // 0x1822b8200: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3716;

    // 0x1822b8204: mov rdi, qword ptr [rbp - 8]
    rdi = v2859;

    // 0x1822b8208: mov rsi, qword ptr [rsi + rdi]
    rsi = v3266;

    // 0x1822b821a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3770;

    // 0x1822b8230: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3837;

    // 0x1822b8249: or r10, r8
    r10 = v5790;

    // 0x1822b824c: mov rdx, r10
    rdx = v5792;

    // 0x1822b824f: imul rdx, rcx
    rdx = v5664;

    // 0x1822b8267: sub rdi, rdx
    rdi = t10;

    // 0x1822b8274: add r9, rdi
    r9 = t11;

    // 0x1822b827a: mov rsi, r11
    rsi = v5640;

    // 0x1822b827d: mov r11, qword ptr [rbp - 0x80]
    r11 = v5414;

    // 0x1822b8285: sub rcx, rdx
    rcx = t12;

    // 0x1822b8288: sub rcx, r9
    rcx = v5867;

    // 0x1822b828b: add rdx, rax
    rdx = t13;

    // 0x1822b828e: add rdx, r9
    rdx = v5883;

    // 0x1822b829b: add rdi, rdx
    rdi = t14;

    // 0x1822b82a2: add rdi, rcx
    rdi = v5901;

    // 0x1822b82a5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x1822b82bd: mov rdx, rsi
    rdx = v5859;

    // 0x1822b82c0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2907;

    // 0x1822b82c4: sub rsi, rdx
    rsi = t15;

    // 0x1822b82c7: sub rsi, rcx
    rsi = t16;

    // 0x1822b82d4: add rdi, rsi
    rdi = t17;

    // 0x1822b830f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2949;

    // 0x1822b8313: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2820;

    // 0x1822b831a: sub rcx, rdx
    rcx = t18;

    // 0x1822b831d: imul r10, rdi
    r10 = v5976;

    // 0x1822b8321: sub rsi, r10
    rsi = t19;

    // 0x1822b8328: sub rdi, r10
    rdi = t20;

    // 0x1822b832f: add r10, r15
    r10 = t21;

    // 0x1822b8332: sub r15, r14
    r15 = v6022;

    // 0x1822b8335: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4516;

    // 0x1822b8344: mov rax, qword ptr [rbp - 0x78]
    rax = v2975;

    // 0x1822b8348: sub rax, qword ptr [rbp - 8]
    rax = t22;

    // 0x1822b8358: mov r12, r11
    r12 = v5861;

    // 0x1822b835b: mov rbx, r11
    rbx = v5861;

    // 0x1822b835e: or rbx, r13
    rbx = v6118;

    // 0x1822b837d: add rax, rsi
    rax = v6181;

    // 0x1822b838c: mov r11, qword ptr [rbp - 0x100]
    r11 = v2846;

    // 0x1822b8393: sub r11, rdx
    r11 = t23;

    // 0x1822b8396: add rdx, r13
    rdx = v6050;

    // 0x1822b8399: sub r11, r13
    r11 = v6212;

    // 0x1822b839c: mov rax, r11
    rax = v6228;

    // 0x1822b839f: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4615;

    // 0x1822b83aa: add r13, rax
    r13 = v6240;

    // 0x1822b83ad: sub rcx, r13
    rcx = v6052;

    // 0x1822b83b3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5689;

    // 0x1822b83bb: add rax, r13
    rax = v6270;

    // 0x1822b83be: sub rcx, r13
    rcx = v6252;

    // 0x1822b83c1: add rdx, rax
    rdx = v6220;

    // 0x1822b83c4: sub r11, rax
    r11 = v6228;

    // 0x1822b83cb: add rdx, rcx
    rdx = v6290;

    // 0x1822b83ce: sub r11, rcx
    r11 = v6298;

    // 0x1822b83d1: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5492;

    // 0x1822b83dc: add r11, rdx
    r11 = v6310;

    // 0x1822b83df: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x1822b83f1: add rax, qword ptr [rbp - 0x30]
    rax = t24;

    // 0x1822b83f9: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6083;

    // 0x1822b83fd: sub rdx, rax
    rdx = v6367;

    // 0x1822b8400: add r10, rax
    r10 = v6102;

    // 0x1822b8407: add r10, rdx
    r10 = v6377;

    // 0x1822b840e: mov rdx, rcx
    rdx = v6340;

    // 0x1822b8411: add r15, qword ptr [rbp - 0x38]
    r15 = v5744;

    // 0x1822b8415: mov rax, qword ptr [rbp - 0x70]
    rax = v2988;

    // 0x1822b8419: sub rax, r15
    rax = v6418;

    // 0x1822b8420: mov r10, qword ptr [rbp - 0x108]
    r10 = v2936;

    // 0x1822b8427: sub r10, r15
    r10 = v6436;

    // 0x1822b842a: mov rcx, r10
    rcx = v6438;

    // 0x1822b842d: mov r11, r9
    r11 = v6238;

    // 0x1822b8434: mov r9, qword ptr [rbp - 0x110]
    r9 = v2962;

    // 0x1822b843b: sub r9, r15
    r9 = v6454;

    // 0x1822b843e: sub r9, rcx
    r9 = v6456;

    // 0x1822b8445: sub rax, rcx
    rax = v6428;

    // 0x1822b8448: add rcx, r9
    rcx = v6472;

    // 0x1822b844b: sub rax, r9
    rax = v6476;

    // 0x1822b845f: sub r10, rcx
    r10 = v6438;

    // 0x1822b8466: add rax, r9
    rax = v6520;

    // 0x1822b8469: sub r10, r9
    r10 = v6512;

    // 0x1822b8470: mov r12, r14
    r12 = v6326;

    // 0x1822b8473: add r10, rax
    r10 = v6524;

    // 0x1822b847a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3395;

    // 0x1822b8481: add rcx, r8
    rcx = v6565;

    // 0x1822b8484: mov r14, qword ptr [rbp - 0x120]
    r14 = v3001;

    // 0x1822b848b: sub r14, rcx
    r14 = t25;

    // 0x1822b848e: mov rdx, rcx
    rdx = v6567;

    // 0x1822b849b: add r14, rcx
    r14 = t26;

    // 0x1822b849e: mov rax, qword ptr [rbp - 8]
    rax = v5727;

    // 0x1822b84a2: add rax, qword ptr [rbp - 0x10]
    rax = v6597;

    // 0x1822b84a6: mov r13, qword ptr [rbp - 0x128]
    r13 = v3014;

    // 0x1822b84ad: sub r13, rax
    r13 = t27;

    // 0x1822b84b0: mov rdi, r13
    rdi = v6609;

    // 0x1822b84b3: mov r9, r11
    r9 = v6448;

    // 0x1822b84ba: or rbx, r11
    rbx = v6448;

    // 0x1822b84bd: sub rsi, qword ptr [rbp - 0x18]
    rsi = v6177;

    // 0x1822b84cb: add r15, rsi
    r15 = v6640;

    // 0x1822b84d6: mov r11, qword ptr [rbp - 0x58]
    r11 = v5761;

    // 0x1822b84dd: sub r11, r9
    r11 = v6660;

    // 0x1822b84e0: mov r10, r11
    r10 = v6668;

    // 0x1822b84e6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2988;

    // 0x1822b84f1: mov r11, qword ptr [rbp - 0x20]
    r11 = v5689;

    // 0x1822b84f9: sub rcx, r9
    rcx = v6696;

    // 0x1822b84fc: sub rcx, r10
    rcx = v6710;

    // 0x1822b84ff: mov rdx, r10
    rdx = v6706;

    // 0x1822b8502: mov r10, rcx
    r10 = v6718;

    // 0x1822b8512: add r8, qword ptr [rbp - 0xf0]
    r8 = v3415;

    // 0x1822b8519: mov r10, r14
    r10 = v6589;

    // 0x1822b851c: sub r10, r9
    r10 = v6748;

    // 0x1822b851f: add r8, r9
    r8 = v6740;

    // 0x1822b8522: sub r10, rdx
    r10 = v6750;

    // 0x1822b8525: add r8, rdx
    r8 = v6758;

    // 0x1822b8528: mov r14, qword ptr [rbp - 0x80]
    r14 = v5414;

    // 0x1822b8530: sub r10, rcx
    r10 = v6766;

    // 0x1822b8533: add r8, rcx
    r8 = v6774;

    // 0x1822b853a: mov rdx, r12
    rdx = v6544;

    // 0x1822b853d: add r8, r10
    r8 = v6796;

    // 0x1822b8540: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x1822b854c: mov r8, qword ptr [rbp - 0x130]
    r8 = v2833;

    // 0x1822b8553: sub r8, rax
    r8 = t28;

    // 0x1822b8556: sub r8, rdi
    r8 = v6833;

    // 0x1822b8561: add rdi, qword ptr [rbp - 0x10]
    rdi = v6149;

    // 0x1822b8565: mov r9, qword ptr [rbp - 0x78]
    r9 = v6130;

    // 0x1822b8569: sub r9, rdi
    r9 = v6863;

    // 0x1822b856c: sub r9, r8
    r9 = v6865;

    // 0x1822b856f: add rax, rcx
    rax = v6599;

    // 0x1822b8572: mov rdi, r13
    rdi = v6609;

    // 0x1822b8575: sub rdi, rcx
    rdi = v6889;

    // 0x1822b857c: add rax, r9
    rax = v6881;

    // 0x1822b857f: sub rdi, r9
    rdi = v6891;

    // 0x1822b8586: add rdi, rax
    rdi = v6903;

    // 0x1822b8591: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3027;

    // 0x1822b85ac: or rbx, r11
    rbx = v6704;

    // 0x1822b85af: or rbx, rdx
    rbx = v6808;

    // 0x1822b85b2: mov r10, rdx
    r10 = v6808;

    // 0x1822b85b9: add rbx, qword ptr [rbp - 0x118]
    rbx = v3266;

    // 0x1822b85c8: mov rax, qword ptr [rbp - 0xd8]
    rax = v4644;

    // 0x1822b85cf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5505;

    // 0x1822b85fb: add rdx, rcx
    rdx = v7033;

    // 0x1822b8618: sub rsi, r15
    rsi = v6632;

    // 0x1822b8625: add rdx, rsi
    rdx = v7078;

    // 0x1822b8630: sub rsi, rdx
    rsi = v7070;

    // 0x1822b863d: add rdi, rsi
    rdi = v7100;

    // 0x1822b8645: sub rsi, rdi
    rsi = v7092;

    // 0x1822b8652: add r8, rsi
    r8 = v7122;

    // 0x1822b8659: sub rsi, r8
    rsi = v7114;

    // 0x1822b8666: add r9, rsi
    r9 = v7144;

    // 0x1822b866d: add rcx, qword ptr [rbp - 0xe0]
    rcx = v3347;

    // 0x1822b8674: add rcx, qword ptr [rbp - 0x18]
    rcx = v7158;

    // 0x1822b8678: add rcx, r15
    rcx = v7166;

    // 0x1822b867b: add rcx, rdx
    rcx = v7174;

    // 0x1822b867e: add rcx, rdi
    rcx = v7182;

    // 0x1822b8681: add rcx, r8
    rcx = v7190;

    // 0x1822b8684: add rcx, r9
    rcx = v7198;

    // 0x1822b86a2: pop rbp
    rbp = v2057;

    // 0x182223256: mov rsp, r12
    rsp = v6818;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v5913;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6332;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6389;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6546;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6810;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6923;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6982;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7312;

    // 0x18005c632: mov rsi, rdx
    rsi = v7266;

    // 0x18005c639: mov rax, rsi
    rax = v7378;

    // 0x18005c640: mov rcx, rsi
    rcx = v7378;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7433;

    // 0x18005c697: mov rax, r11
    rax = v7463;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x552a5b00adf1f3dc;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t29;
    *(uint8_t*)0x7fff001fee4e = t30;
    *(uint8_t*)0x7fff001fee4d = t31;
    *(uint8_t*)0x7fff001fee4c = t32;
    *(uint8_t*)0x7fff001fee4b = t33;
    *(uint8_t*)0x7fff001fee4a = t34;
    *(uint8_t*)0x7fff001fee49 = t35;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t36;
    *(uint8_t*)0x7fff001fee6e = t37;
    *(uint8_t*)0x7fff001fee6d = t38;
    *(uint8_t*)0x7fff001fee6c = t39;
    *(uint8_t*)0x7fff001fee6b = t40;
    *(uint8_t*)0x7fff001fee6a = t41;
    *(uint8_t*)0x7fff001fee69 = t42;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t43;
    *(uint8_t*)0x7fff001fee76 = t44;
    *(uint8_t*)0x7fff001fee75 = t45;
    *(uint8_t*)0x7fff001fee74 = t46;
    *(uint8_t*)0x7fff001fee73 = t47;
    *(uint8_t*)0x7fff001fee72 = t48;
    *(uint8_t*)0x7fff001fee71 = t49;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t50;
    *(uint8_t*)0x7fff001fee7e = t51;
    *(uint8_t*)0x7fff001fee7d = t52;
    *(uint8_t*)0x7fff001fee7c = t53;
    *(uint8_t*)0x7fff001fee7b = t54;
    *(uint8_t*)0x7fff001fee7a = t55;
    *(uint8_t*)0x7fff001fee79 = t56;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t57;
    *(uint8_t*)0x7fff001fee96 = t58;
    *(uint8_t*)0x7fff001fee95 = t59;
    *(uint8_t*)0x7fff001fee94 = t60;
    *(uint8_t*)0x7fff001fee93 = t61;
    *(uint8_t*)0x7fff001fee92 = t62;
    *(uint8_t*)0x7fff001fee91 = t63;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t64;
    *(uint8_t*)0x7fff001feeae = t65;
    *(uint8_t*)0x7fff001feead = t66;
    *(uint8_t*)0x7fff001feeac = t67;
    *(uint8_t*)0x7fff001feeab = t68;
    *(uint8_t*)0x7fff001feeaa = t69;
    *(uint8_t*)0x7fff001feea9 = t70;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t71;
    *(uint8_t*)0x7fff001fef1e = t72;
    *(uint8_t*)0x7fff001fef1d = t73;
    *(uint8_t*)0x7fff001fef1c = t74;
    *(uint8_t*)0x7fff001fef1b = t75;
    *(uint8_t*)0x7fff001fef1a = t76;
    *(uint8_t*)0x7fff001fef19 = t77;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t78;
    *(uint8_t*)0x7fff001fef5e = t79;
    *(uint8_t*)0x7fff001fef5d = t80;
    *(uint8_t*)0x7fff001fef5c = t81;
    *(uint8_t*)0x7fff001fef5b = t82;
    *(uint8_t*)0x7fff001fef5a = t83;
    *(uint8_t*)0x7fff001fef59 = t84;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t85;
    *(uint8_t*)0x7fff001fef76 = t86;
    *(uint8_t*)0x7fff001fef75 = t87;
    *(uint8_t*)0x7fff001fef74 = t88;
    *(uint8_t*)0x7fff001fef73 = t89;
    *(uint8_t*)0x7fff001fef72 = t90;
    *(uint8_t*)0x7fff001fef71 = t91;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t92;
    *(uint8_t*)0x7fff001fefa6 = t93;
    *(uint8_t*)0x7fff001fefa5 = t94;
    *(uint8_t*)0x7fff001fefa4 = t95;
    *(uint8_t*)0x7fff001fefa3 = t96;
    *(uint8_t*)0x7fff001fefa2 = t97;
    *(uint8_t*)0x7fff001fefa1 = t98;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t99;
    *(uint8_t*)0x7fff001fefae = t100;
    *(uint8_t*)0x7fff001fefad = t101;
    *(uint8_t*)0x7fff001fefac = t102;
    *(uint8_t*)0x7fff001fefab = t103;
    *(uint8_t*)0x7fff001fefaa = t104;
    *(uint8_t*)0x7fff001fefa9 = t105;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t29;
    *(uint8_t*)0x7fff001fee26 = t30;
    *(uint8_t*)0x7fff001fee25 = t31;
    *(uint8_t*)0x7fff001fee24 = t32;
    *(uint8_t*)0x7fff001fee23 = t33;
    *(uint8_t*)0x7fff001fee22 = t34;
    *(uint8_t*)0x7fff001fee21 = t35;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221db51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822b0b7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822b0b8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822b784a: push rbp
    *(uint8_t*)0x7fff001fee37 = t85;
    *(uint8_t*)0x7fff001fee36 = t86;
    *(uint8_t*)0x7fff001fee35 = t87;
    *(uint8_t*)0x7fff001fee34 = t88;
    *(uint8_t*)0x7fff001fee33 = t89;
    *(uint8_t*)0x7fff001fee32 = t90;
    *(uint8_t*)0x7fff001fee31 = t91;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822b7858: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1822b7860: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x95;
    *(uint8_t*)0x7fff001fed8e = 0x29;
    *(uint8_t*)0x7fff001fed8d = 0x17;
    *(uint8_t*)0x7fff001fed8c = 0x4e;
    *(uint8_t*)0x7fff001fed8b = 0xee;
    *(uint8_t*)0x7fff001fed8a = 0x6b;
    *(uint8_t*)0x7fff001fed89 = 0x9e;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1822b7871: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v2820;

    // 0x1822b787d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t106;
    *(uint8_t*)0x7fff001fed06 = t107;
    *(uint8_t*)0x7fff001fed05 = t108;
    *(uint8_t*)0x7fff001fed04 = t109;
    *(uint8_t*)0x7fff001fed03 = t110;
    *(uint8_t*)0x7fff001fed02 = t111;
    *(uint8_t*)0x7fff001fed01 = t112;
    *(uint64_t*)0x7fff001fed00 = v2833;

    // 0x1822b7889: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t113;
    *(uint8_t*)0x7fff001fed36 = t114;
    *(uint8_t*)0x7fff001fed35 = t115;
    *(uint8_t*)0x7fff001fed34 = t116;
    *(uint8_t*)0x7fff001fed33 = t117;
    *(uint8_t*)0x7fff001fed32 = t118;
    *(uint8_t*)0x7fff001fed31 = t119;
    *(uint64_t*)0x7fff001fed30 = v2846;

    // 0x1822b7895: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t120;
    *(uint8_t*)0x7fff001fee2e = t121;
    *(uint8_t*)0x7fff001fee2d = t122;
    *(uint8_t*)0x7fff001fee2c = t123;
    *(uint8_t*)0x7fff001fee2b = t124;
    *(uint8_t*)0x7fff001fee2a = t125;
    *(uint8_t*)0x7fff001fee29 = t126;
    *(uint64_t*)0x7fff001fee28 = v2859;

    // 0x1822b78ab: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeea971a5f5def47d;

    // 0x1822b78bf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xeea971a5f5def47e;

    // 0x1822b78d7: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t127;
    *(uint8_t*)0x7fff001fee26 = t128;
    *(uint8_t*)0x7fff001fee25 = t129;
    *(uint8_t*)0x7fff001fee24 = t130;
    *(uint8_t*)0x7fff001fee23 = t131;
    *(uint8_t*)0x7fff001fee22 = t132;
    *(uint8_t*)0x7fff001fee21 = t133;
    *(uint64_t*)0x7fff001fee20 = v2907;

    // 0x1822b78e3: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t134;
    *(uint8_t*)0x7fff001fed2e = t135;
    *(uint8_t*)0x7fff001fed2d = t136;
    *(uint8_t*)0x7fff001fed2c = t137;
    *(uint8_t*)0x7fff001fed2b = t138;
    *(uint8_t*)0x7fff001fed2a = t139;
    *(uint8_t*)0x7fff001fed29 = t140;
    *(uint64_t*)0x7fff001fed28 = v2936;

    // 0x1822b78f1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t141;
    *(uint8_t*)0x7fff001fee1e = t142;
    *(uint8_t*)0x7fff001fee1d = t143;
    *(uint8_t*)0x7fff001fee1c = t144;
    *(uint8_t*)0x7fff001fee1b = t145;
    *(uint8_t*)0x7fff001fee1a = t146;
    *(uint8_t*)0x7fff001fee19 = t147;
    *(uint64_t*)0x7fff001fee18 = v2949;

    // 0x1822b78fc: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t148;
    *(uint8_t*)0x7fff001fed26 = t149;
    *(uint8_t*)0x7fff001fed25 = t150;
    *(uint8_t*)0x7fff001fed24 = t151;
    *(uint8_t*)0x7fff001fed23 = t152;
    *(uint8_t*)0x7fff001fed22 = t153;
    *(uint8_t*)0x7fff001fed21 = t154;
    *(uint64_t*)0x7fff001fed20 = v2962;

    // 0x1822b790a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t155;
    *(uint8_t*)0x7fff001fedbe = t156;
    *(uint8_t*)0x7fff001fedbd = t157;
    *(uint8_t*)0x7fff001fedbc = t158;
    *(uint8_t*)0x7fff001fedbb = t159;
    *(uint8_t*)0x7fff001fedba = t160;
    *(uint8_t*)0x7fff001fedb9 = t161;
    *(uint64_t*)0x7fff001fedb8 = v2975;

    // 0x1822b7915: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2988;

    // 0x1822b7920: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t162;
    *(uint8_t*)0x7fff001fed16 = t163;
    *(uint8_t*)0x7fff001fed15 = t164;
    *(uint8_t*)0x7fff001fed14 = t165;
    *(uint8_t*)0x7fff001fed13 = t166;
    *(uint8_t*)0x7fff001fed12 = t167;
    *(uint8_t*)0x7fff001fed11 = t168;
    *(uint64_t*)0x7fff001fed10 = v3001;

    // 0x1822b792e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t169;
    *(uint8_t*)0x7fff001fed0e = t170;
    *(uint8_t*)0x7fff001fed0d = t171;
    *(uint8_t*)0x7fff001fed0c = t172;
    *(uint8_t*)0x7fff001fed0b = t173;
    *(uint8_t*)0x7fff001fed0a = t174;
    *(uint8_t*)0x7fff001fed09 = t175;
    *(uint64_t*)0x7fff001fed08 = v3014;

    // 0x1822b793c: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3027;

    // 0x1822b7969: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822b797d: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822b79c2: mov qword ptr [rdx + rdi], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3186;

    // 0x1822b79c9: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t176;
    *(uint8_t*)0x7fff001fee16 = t177;
    *(uint8_t*)0x7fff001fee15 = t178;
    *(uint8_t*)0x7fff001fee14 = t179;
    *(uint8_t*)0x7fff001fee13 = t180;
    *(uint8_t*)0x7fff001fee12 = t181;
    *(uint8_t*)0x7fff001fee11 = t182;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x1822b79e1: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xc5;
    *(uint8_t*)0x7fff001fed3e = 0x31;
    *(uint8_t*)0x7fff001fed3d = 0x95;
    *(uint8_t*)0x7fff001fed3c = 0xc2;
    *(uint8_t*)0x7fff001fed3b = 0xe6;
    *(uint8_t*)0x7fff001fed3a = 0x85;
    *(uint8_t*)0x7fff001fed39 = 0xc0;
    *(uint64_t*)0x7fff001fed38 = v3246;

    // 0x1822b79f5: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x97;
    *(uint8_t*)0x7fff001fed1e = 0x76;
    *(uint8_t*)0x7fff001fed1d = 0x73;
    *(uint8_t*)0x7fff001fed1c = 0x3;
    *(uint8_t*)0x7fff001fed1b = 0xf8;
    *(uint8_t*)0x7fff001fed1a = 0xb6;
    *(uint8_t*)0x7fff001fed19 = 0x76;
    *(uint64_t*)0x7fff001fed18 = v3266;

    // 0x1822b79fc: mov qword ptr [rdx + r15], rsi
    *(uint8_t*)0x7 = 0x97;
    *(uint8_t*)0x6 = 0x76;
    *(uint8_t*)0x5 = 0x73;
    *(uint8_t*)0x4 = 0x3;
    *(uint8_t*)0x3 = 0xf8;
    *(uint8_t*)0x2 = 0xb6;
    *(uint8_t*)0x1 = 0x76;
    *(uint64_t*)0x0 = v3266;

    // 0x1822b7a6a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x57;
    *(uint8_t*)0x7fff001fed96 = 0xb3;
    *(uint8_t*)0x7fff001fed95 = 0x48;
    *(uint8_t*)0x7fff001fed94 = 0x58;
    *(uint8_t*)0x7fff001fed93 = 0x48;
    *(uint8_t*)0x7fff001fed92 = 0x37;
    *(uint8_t*)0x7fff001fed91 = 0x87;
    *(uint64_t*)0x7fff001fed90 = v3395;

    // 0x1822b7a81: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x49;
    *(uint8_t*)0x7fff001fed42 = 0xfb;
    *(uint8_t*)0x7fff001fed41 = 0xaf;
    *(uint64_t*)0x7fff001fed40 = v3415;

    // 0x1822b7a96: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xd086b017a9f740d3;

    // 0x1822b7aa8: cmp r8, r11
    *(bytes<0>*)<sym> = 0xd086b017a9f740d4;

    // 0x1822b7aae: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3469;

    // 0x1822b7ae2: cmp r8, r11
    *(bytes<0>*)<sym> = 0xa3e6c090e88dab90;

    // 0x1822b7af2: mov qword ptr [r11 + r9], rax
    *(uint8_t*)0x1821d35d7 = 0x0;
    *(uint8_t*)0x1821d35d6 = 0x0;
    *(uint8_t*)0x1821d35d5 = 0x0;
    *(uint8_t*)0x1821d35d4 = 0x0;
    *(uint8_t*)0x1821d35d3 = 0x49;
    *(uint8_t*)0x1821d35d2 = 0xfb;
    *(uint8_t*)0x1821d35d1 = 0xaf;
    *(uint64_t*)0x1821d35d0 = v3423;

    // 0x1822b7b16: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xbd;
    *(uint64_t*)0x7fff001fed50 = v3347;

    // 0x1822b7b2a: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3538;

    // 0x1822b7b6f: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x1821d35df = 0x0;
    *(uint8_t*)0x1821d35de = 0x0;
    *(uint8_t*)0x1821d35dd = 0x0;
    *(uint8_t*)0x1821d35dc = 0x0;
    *(uint8_t*)0x1821d35db = 0x1f;
    *(uint8_t*)0x1821d35da = 0x18;
    *(uint8_t*)0x1821d35d9 = 0x33;
    *(uint64_t*)0x1821d35d8 = v3683;

    // 0x1822b7b81: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3716;

    // 0x1822b7bac: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t183;
    *(uint8_t*)0x7fff001fede6 = t184;
    *(uint8_t*)0x7fff001fede5 = t185;
    *(uint8_t*)0x7fff001fede4 = t186;
    *(uint8_t*)0x7fff001fede3 = t187;
    *(uint8_t*)0x7fff001fede2 = t188;
    *(uint8_t*)0x7fff001fede1 = t189;
    *(uint64_t*)0x7fff001fede0 = v3770;

    // 0x1822b7bdd: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3837;

    // 0x1822b7d09: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc58de126a0274d6e;

    // 0x1822b7d16: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4199;

    // 0x1822b7d88: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4328;

    // 0x1822b7dcb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4408;

    // 0x1822b7e0e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xc;
    *(uint8_t*)0x7fff001fed7e = 0xb2;
    *(uint8_t*)0x7fff001fed7d = 0x6a;
    *(uint8_t*)0x7fff001fed7c = 0x2a;
    *(uint8_t*)0x7fff001fed7b = 0xa8;
    *(uint8_t*)0x7fff001fed7a = 0xd0;
    *(uint8_t*)0x7fff001fed79 = 0x40;
    *(uint64_t*)0x7fff001fed78 = v4488;

    // 0x1822b7e22: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4516;

    // 0x1822b7e73: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4615;

    // 0x1822b7e84: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x48;
    *(uint8_t*)0x7fff001fed5e = 0x46;
    *(uint8_t*)0x7fff001fed5d = 0x65;
    *(uint8_t*)0x7fff001fed5c = 0x13;
    *(uint8_t*)0x7fff001fed5b = 0x2b;
    *(uint8_t*)0x7fff001fed5a = 0x42;
    *(uint8_t*)0x7fff001fed59 = 0xd2;
    *(uint64_t*)0x7fff001fed58 = v4644;

    // 0x1822b7fab: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4986;

    // 0x1822b7fc7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5014;

    // 0x1822b8117: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5414;

    // 0x1822b8158: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x8e;
    *(uint8_t*)0x7fff001fedf6 = 0x2d;
    *(uint8_t*)0x7fff001fedf5 = 0xe5;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0xed;
    *(uint8_t*)0x7fff001fedf2 = 0xa4;
    *(uint8_t*)0x7fff001fedf1 = 0x2c;
    *(uint64_t*)0x7fff001fedf0 = v5505;

    // 0x1822b8196: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5492;

    // 0x1822b81a3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x65;
    *(uint8_t*)0x7fff001fed76 = 0x1d;
    *(uint8_t*)0x7fff001fed75 = 0x58;
    *(uint8_t*)0x7fff001fed74 = 0x4b;
    *(uint8_t*)0x7fff001fed73 = 0x75;
    *(uint8_t*)0x7fff001fed72 = 0x1b;
    *(uint8_t*)0x7fff001fed71 = 0xe8;
    *(uint64_t*)0x7fff001fed70 = v5610;

    // 0x1822b81f3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5689;

    // 0x1822b820c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x97;
    *(uint8_t*)0x7fff001fee2e = 0x76;
    *(uint8_t*)0x7fff001fee2d = 0x73;
    *(uint8_t*)0x7fff001fee2c = 0x3;
    *(uint8_t*)0x7fff001fee2b = 0xf8;
    *(uint8_t*)0x7fff001fee2a = 0xb6;
    *(uint8_t*)0x7fff001fee29 = 0x76;
    *(uint64_t*)0x7fff001fee28 = v5727;

    // 0x1822b8222: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5744;

    // 0x1822b8237: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5761;

    // 0x1822b8260: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x3;
    *(uint8_t*)0x7fff001fedd6 = 0x8a;
    *(uint8_t*)0x7fff001fedd5 = 0xcc;
    *(uint8_t*)0x7fff001fedd4 = 0xaa;
    *(uint8_t*)0x7fff001fedd3 = 0x38;
    *(uint8_t*)0x7fff001fedd2 = 0x8b;
    *(uint8_t*)0x7fff001fedd1 = 0x34;
    *(uint64_t*)0x7fff001fedd0 = v5807;

    // 0x1822b82a9: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = 0x65;
    *(uint8_t*)0x7fff001fee46 = 0x1d;
    *(uint8_t*)0x7fff001fee45 = 0x58;
    *(uint8_t*)0x7fff001fee44 = 0x4b;
    *(uint8_t*)0x7fff001fee43 = 0x75;
    *(uint8_t*)0x7fff001fee42 = 0x1b;
    *(uint8_t*)0x7fff001fee41 = 0xe8;
    *(uint64_t*)0x7fff001fee40 = v5618;

    // 0x1822b82ac: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
    *(uint64_t*)0x7fff001fee48 = v5913;

    // 0x1822b82e4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x1d;
    *(uint8_t*)0x7fff001fede6 = 0x77;
    *(uint8_t*)0x7fff001fede5 = 0xbd;
    *(uint8_t*)0x7fff001fede4 = 0xd;
    *(uint8_t*)0x7fff001fede3 = 0xef;
    *(uint8_t*)0x7fff001fede2 = 0xb2;
    *(uint8_t*)0x7fff001fede1 = 0xad;
    *(uint64_t*)0x7fff001fede0 = v5986;

    // 0x1822b8324: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t197;
    *(uint8_t*)0x7fff001fee06 = t198;
    *(uint8_t*)0x7fff001fee05 = t199;
    *(uint8_t*)0x7fff001fee04 = t200;
    *(uint8_t*)0x7fff001fee03 = t201;
    *(uint8_t*)0x7fff001fee02 = t202;
    *(uint8_t*)0x7fff001fee01 = t203;
    *(uint64_t*)0x7fff001fee00 = v6064;

    // 0x1822b832b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t204;
    *(uint8_t*)0x7fff001fedee = t205;
    *(uint8_t*)0x7fff001feded = t206;
    *(uint8_t*)0x7fff001fedec = t207;
    *(uint8_t*)0x7fff001fedeb = t208;
    *(uint8_t*)0x7fff001fedea = t209;
    *(uint8_t*)0x7fff001fede9 = t210;
    *(uint64_t*)0x7fff001fede8 = v6083;

    // 0x1822b834c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t211;
    *(uint8_t*)0x7fff001fedbe = t212;
    *(uint8_t*)0x7fff001fedbd = t213;
    *(uint8_t*)0x7fff001fedbc = t214;
    *(uint8_t*)0x7fff001fedbb = t215;
    *(uint8_t*)0x7fff001fedba = t216;
    *(uint8_t*)0x7fff001fedb9 = t217;
    *(uint64_t*)0x7fff001fedb8 = v6130;

    // 0x1822b8354: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6149;

    // 0x1822b8384: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6191;

    // 0x1822b83e3: mov qword ptr [rcx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6332;

    // 0x1822b840a: mov qword ptr [rcx + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t218;
    *(uint8_t*)0x7fff001fee96 = t219;
    *(uint8_t*)0x7fff001fee95 = t220;
    *(uint8_t*)0x7fff001fee94 = t221;
    *(uint8_t*)0x7fff001fee93 = t222;
    *(uint8_t*)0x7fff001fee92 = t223;
    *(uint8_t*)0x7fff001fee91 = t224;
    *(uint64_t*)0x7fff001fee90 = v6389;

    // 0x1822b8476: mov qword ptr [rdx + 0x68], r10
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6546;

    // 0x1822b8544: mov qword ptr [r12 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x49;
    *(uint8_t*)0x7fff001fefa2 = 0xfb;
    *(uint8_t*)0x7fff001fefa1 = 0xaf;
    *(uint64_t*)0x7fff001fefa0 = v6810;

    // 0x1822b8589: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x97;
    *(uint8_t*)0x7fff001fefae = 0x76;
    *(uint8_t*)0x7fff001fefad = 0x73;
    *(uint8_t*)0x7fff001fefac = 0x3;
    *(uint8_t*)0x7fff001fefab = 0xf8;
    *(uint8_t*)0x7fff001fefaa = 0xb6;
    *(uint8_t*)0x7fff001fefa9 = 0x76;
    *(uint64_t*)0x7fff001fefa8 = v6923;

    // 0x1822b85c0: mov qword ptr [r12 + 0x188], rbx
    *(uint8_t*)0x7fff001fefcf = 0x97;
    *(uint8_t*)0x7fff001fefce = 0x76;
    *(uint8_t*)0x7fff001fefcd = 0x73;
    *(uint8_t*)0x7fff001fefcc = 0x3;
    *(uint8_t*)0x7fff001fefcb = 0xf8;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x76;
    *(uint64_t*)0x7fff001fefc8 = v6982;

    // 0x1822b85fe: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9;
    *(uint8_t*)0x7fff001fefde = 0xa1;
    *(uint8_t*)0x7fff001fefdd = 0x97;
    *(uint8_t*)0x7fff001fefdc = 0x7b;
    *(uint8_t*)0x7fff001fefdb = 0xb2;
    *(uint8_t*)0x7fff001fefda = 0x49;
    *(uint8_t*)0x7fff001fefd9 = 0x95;
    *(uint64_t*)0x7fff001fefd8 = v7045;

    // 0x182223259: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x18222325e;

    // 0x182223266: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x18222326b;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t225;
    *(uint8_t*)0x7fff001feff6 = t226;
    *(uint8_t*)0x7fff001feff5 = t227;
    *(uint8_t*)0x7fff001feff4 = t228;
    *(uint8_t*)0x7fff001feff3 = t229;
    *(uint8_t*)0x7fff001feff2 = t230;
    *(uint8_t*)0x7fff001feff1 = t231;
    *(uint64_t*)0x7fff001feff0 = v7302;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t232;
    *(uint8_t*)0x7fff001fefee = t233;
    *(uint8_t*)0x7fff001fefed = t234;
    *(uint8_t*)0x7fff001fefec = t235;
    *(uint8_t*)0x7fff001fefeb = t236;
    *(uint8_t*)0x7fff001fefea = t237;
    *(uint8_t*)0x7fff001fefe9 = t238;
    *(uint64_t*)0x7fff001fefe8 = v7292;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t239;
    *(uint8_t*)0x7fff001fefe6 = t240;
    *(uint8_t*)0x7fff001fefe5 = t241;
    *(uint8_t*)0x7fff001fefe4 = t242;
    *(uint8_t*)0x7fff001fefe3 = t243;
    *(uint8_t*)0x7fff001fefe2 = t244;
    *(uint8_t*)0x7fff001fefe1 = t245;
    *(uint64_t*)0x7fff001fefe0 = v7258;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7314;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x83404000d0944635;
```
