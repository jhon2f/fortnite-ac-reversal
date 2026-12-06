# Devirtualized pseudocode — chain driver_140465031

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140465031` |
| seed | `0xecdfbf0ff3090b7d` |
| insns_emulated | `4000` |
| expected_insns | `1129` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b434bb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1034 |
| raw mem_writes | 6935 |
| stmts after lifting | 7969 |
| constant-only writes before fold | 7339 |
| constant-only writes after fold  | 7339 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 6546 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x0
   rdx = 0x7fff001ff050
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b434bd
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v4304 + v4285)
    t3 = (v6585 - v6558)
    t4 = (v6597 + v6558)
    t5 = (v6614 - v6601)
    t6 = (v6597 + v6624)
    t7 = (v6587 - v6639)
    t8 = (v6601 + v6624)
    t9 = (v7168 - v6601)
   t10 = (v7190 - v6624)
   t11 = (v7510 + v4390)
   t12 = (v7746 - v4367)
   t13 = (v7748 + v7756)
   t14 = (v7781 + v7768)
   t15 = (v7774 - v7783)
   t16 = (v7799 + v7791)
   t17 = (v7758 - v7768)
   t18 = (v7813 - v7809)
   t19 = (v8178 - v7809)
   t20 = (v8180 - v7768)
   t21 = (v8188 + v8171)
   t22 = (v7768 + v4390)
   t23 = (v8204 + v7809)
   t24 = extract<63:56>(v2048)
   t25 = extract<55:48>(v2048)
   t26 = extract<47:40>(v2048)
   t27 = extract<39:32>(v2048)
   t28 = extract<31:24>(v2048)
   t29 = extract<23:16>(v2048)
   t30 = extract<15:8>(v2048)
   t31 = extract<63:56>(v2050)
   t32 = extract<55:48>(v2050)
   t33 = extract<47:40>(v2050)
   t34 = extract<39:32>(v2050)
   t35 = extract<31:24>(v2050)
   t36 = extract<23:16>(v2050)
   t37 = extract<15:8>(v2050)
   t38 = extract<63:56>(v2054)
   t39 = extract<55:48>(v2054)
   t40 = extract<47:40>(v2054)
   t41 = extract<39:32>(v2054)
   t42 = extract<31:24>(v2054)
   t43 = extract<23:16>(v2054)
   t44 = extract<15:8>(v2054)
   t45 = extract<63:56>(v2058)
   t46 = extract<55:48>(v2058)
   t47 = extract<47:40>(v2058)
   t48 = extract<39:32>(v2058)
   t49 = extract<31:24>(v2058)
   t50 = extract<23:16>(v2058)
   t51 = extract<15:8>(v2058)
   t52 = extract<63:56>(v2056)
   t53 = extract<55:48>(v2056)
   t54 = extract<47:40>(v2056)
   t55 = extract<39:32>(v2056)
   t56 = extract<31:24>(v2056)
   t57 = extract<23:16>(v2056)
   t58 = extract<15:8>(v2056)
   t59 = extract<63:56>(v2051)
   t60 = extract<55:48>(v2051)
   t61 = extract<47:40>(v2051)
   t62 = extract<39:32>(v2051)
   t63 = extract<31:24>(v2051)
   t64 = extract<23:16>(v2051)
   t65 = extract<15:8>(v2051)
   t66 = extract<63:56>(v2053)
   t67 = extract<55:48>(v2053)
   t68 = extract<47:40>(v2053)
   t69 = extract<39:32>(v2053)
   t70 = extract<31:24>(v2053)
   t71 = extract<23:16>(v2053)
   t72 = extract<15:8>(v2053)
   t73 = extract<63:56>(v2055)
   t74 = extract<55:48>(v2055)
   t75 = extract<47:40>(v2055)
   t76 = extract<39:32>(v2055)
   t77 = extract<31:24>(v2055)
   t78 = extract<23:16>(v2055)
   t79 = extract<15:8>(v2055)
   t80 = extract<63:56>(v2057)
   t81 = extract<55:48>(v2057)
   t82 = extract<47:40>(v2057)
   t83 = extract<39:32>(v2057)
   t84 = extract<31:24>(v2057)
   t85 = extract<23:16>(v2057)
   t86 = extract<15:8>(v2057)
   t87 = extract<63:56>(v2403)
   t88 = extract<55:48>(v2403)
   t89 = extract<47:40>(v2403)
   t90 = extract<39:32>(v2403)
   t91 = extract<31:24>(v2403)
   t92 = extract<23:16>(v2403)
   t93 = extract<15:8>(v2403)
   t94 = extract<63:56>(v2059)
   t95 = extract<55:48>(v2059)
   t96 = extract<47:40>(v2059)
   t97 = extract<39:32>(v2059)
   t98 = extract<31:24>(v2059)
   t99 = extract<23:16>(v2059)
  t100 = extract<15:8>(v2059)
  t101 = extract<63:56>(v2049)
  t102 = extract<55:48>(v2049)
  t103 = extract<47:40>(v2049)
  t104 = extract<39:32>(v2049)
  t105 = extract<31:24>(v2049)
  t106 = extract<23:16>(v2049)
  t107 = extract<15:8>(v2049)
  t108 = extract<63:56>(v4306)
  t109 = extract<55:48>(v4306)
  t110 = extract<47:40>(v4306)
  t111 = extract<39:32>(v4306)
  t112 = extract<31:24>(v4306)
  t113 = extract<23:16>(v4306)
  t114 = extract<15:8>(v4306)
  t115 = extract<63:56>(v4325)
  t116 = extract<55:48>(v4325)
  t117 = extract<47:40>(v4325)
  t118 = extract<39:32>(v4325)
  t119 = extract<31:24>(v4325)
  t120 = extract<23:16>(v4325)
  t121 = extract<15:8>(v4325)
  t122 = extract<63:56>(v5042)
  t123 = extract<55:48>(v5042)
  t124 = extract<47:40>(v5042)
  t125 = extract<39:32>(v5042)
  t126 = extract<31:24>(v5042)
  t127 = extract<23:16>(v5042)
  t128 = extract<15:8>(v5042)
  t129 = extract<63:56>(v5055)
  t130 = extract<55:48>(v5055)
  t131 = extract<47:40>(v5055)
  t132 = extract<39:32>(v5055)
  t133 = extract<31:24>(v5055)
  t134 = extract<23:16>(v5055)
  t135 = extract<15:8>(v5055)
  t136 = extract<63:56>(v5094)
  t137 = extract<55:48>(v5094)
  t138 = extract<47:40>(v5094)
  t139 = extract<39:32>(v5094)
  t140 = extract<31:24>(v5094)
  t141 = extract<23:16>(v5094)
  t142 = extract<15:8>(v5094)
  t143 = extract<63:56>(v6491)
  t144 = extract<55:48>(v6491)
  t145 = extract<47:40>(v6491)
  t146 = extract<39:32>(v6491)
  t147 = extract<31:24>(v6491)
  t148 = extract<23:16>(v6491)
  t149 = extract<15:8>(v6491)
  t150 = extract<63:56>(v6601)
  t151 = extract<55:48>(v6601)
  t152 = extract<47:40>(v6601)
  t153 = extract<39:32>(v6601)
  t154 = extract<31:24>(v6601)
  t155 = extract<23:16>(v6601)
  t156 = extract<15:8>(v6601)
  t157 = extract<63:56>(v6624)
  t158 = extract<55:48>(v6624)
  t159 = extract<47:40>(v6624)
  t160 = extract<39:32>(v6624)
  t161 = extract<31:24>(v6624)
  t162 = extract<23:16>(v6624)
  t163 = extract<15:8>(v6624)
  t164 = extract<63:56>(v6647)
  t165 = extract<55:48>(v6647)
  t166 = extract<47:40>(v6647)
  t167 = extract<39:32>(v6647)
  t168 = extract<31:24>(v6647)
  t169 = extract<23:16>(v6647)
  t170 = extract<15:8>(v6647)
  t171 = extract<63:56>(v7248)
  t172 = extract<55:48>(v7248)
  t173 = extract<47:40>(v7248)
  t174 = extract<39:32>(v7248)
  t175 = extract<31:24>(v7248)
  t176 = extract<23:16>(v7248)
  t177 = extract<15:8>(v7248)
  t178 = extract<63:56>(v8022)
  t179 = extract<55:48>(v8022)
  t180 = extract<47:40>(v8022)
  t181 = extract<39:32>(v8022)
  t182 = extract<31:24>(v8022)
  t183 = extract<23:16>(v8022)
  t184 = extract<15:8>(v8022)
  t185 = extract<63:56>(v7516)
  t186 = extract<55:48>(v7516)
  t187 = extract<47:40>(v7516)
  t188 = extract<39:32>(v7516)
  t189 = extract<31:24>(v7516)
  t190 = extract<23:16>(v7516)
  t191 = extract<15:8>(v7516)
  t192 = extract<63:56>(v8083)
  t193 = extract<55:48>(v8083)
  t194 = extract<47:40>(v8083)
  t195 = extract<39:32>(v8083)
  t196 = extract<31:24>(v8083)
  t197 = extract<23:16>(v8083)
  t198 = extract<15:8>(v8083)
  t199 = extract<63:56>(v8272)
  t200 = extract<55:48>(v8272)
  t201 = extract<47:40>(v8272)
  t202 = extract<39:32>(v8272)
  t203 = extract<31:24>(v8272)
  t204 = extract<23:16>(v8272)
  t205 = extract<15:8>(v8272)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401cab0a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c0f744: mov rbp, rsp
    rbp = v2770;

    // 0x140c0f74e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140c0f786: mov rax, rdx
    rax = v2834;

    // 0x140c0f790: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140c0f7b9: imul rdx, rax
    rdx = v2882;

    // 0x140c0f81c: mov r14, rdx
    r14 = v3011;

    // 0x140c0f829: mov rdx, rax
    rdx = v3009;

    // 0x140c0f833: mov rcx, rdx
    rcx = v3026;

    // 0x140c0f83a: mov r11, rdx
    r11 = v3026;

    // 0x140c0f841: shr r11, cl
    r11 = v3041;

    // 0x140c0f851: mov r8, rax
    r8 = v3009;

    // 0x140c0f85b: mov rcx, r8
    rcx = v3073;

    // 0x140c0f862: mov rdx, r8
    rdx = v3073;

    // 0x140c0f881: mov r8, rax
    r8 = v3009;

    // 0x140c0f884: mov r9, rax
    r9 = v3009;

    // 0x140c0f895: mov rcx, r8
    rcx = v3141;

    // 0x140c0f89c: mov rsi, r8
    rsi = v3141;

    // 0x140c0f8ba: mov rcx, r9
    rcx = v3186;

    // 0x140c0f8c1: mov r10, r9
    r10 = v3186;

    // 0x140c0f91e: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140c0f930: mov rsi, r11
    rsi = v3323;

    // 0x140c0f933: xor rsi, rdx
    rsi = v3325;

    // 0x140c0f93a: mov rcx, rsi
    rcx = v3336;

    // 0x140c0f941: mov r8, rsi
    r8 = v3336;

    // 0x140c0f95c: mov rsi, r11
    rsi = v3323;

    // 0x140c0f95f: xor rsi, rdx
    rsi = v3376;

    // 0x140c0f966: mov rcx, rsi
    rcx = v3387;

    // 0x140c0f96d: mov rdi, rsi
    rdi = v3387;

    // 0x140c0f9b3: mov rsi, r11
    rsi = v3323;

    // 0x140c0f9b6: xor rsi, rdx
    rsi = v3482;

    // 0x140c0f9bd: mov rcx, rsi
    rcx = v3493;

    // 0x140c0f9c4: mov rdi, rsi
    rdi = v3493;

    // 0x140c0f9f9: mov rsi, r11
    rsi = v3323;

    // 0x140c0f9fc: xor rsi, rdx
    rsi = v3567;

    // 0x140c0fa03: mov rcx, rsi
    rcx = v3578;

    // 0x140c0fa0a: mov rdi, rsi
    rdi = v3578;

    // 0x140c0fa48: mov r9, r11
    r9 = v3323;

    // 0x140c0fa4b: xor r9, rdi
    r9 = v3667;

    // 0x140c0fa52: mov rcx, r9
    rcx = v3678;

    // 0x140c0fa59: mov rsi, r9
    rsi = v3678;

    // 0x140c0fa74: mov r12, r11
    r12 = v3323;

    // 0x140c0fa77: xor r12, r14
    r12 = v3707;

    // 0x140c0fa7e: mov rcx, r12
    rcx = v3729;

    // 0x140c0fa85: mov r8, r12
    r8 = v3729;

    // 0x140c0faa2: mov r12, rcx
    r12 = v3782;

    // 0x140c0faac: mov rax, qword ptr [rbp - 0xa8]
    rax = v2979;

    // 0x140c0fac6: sete bl
    rbx = t1;

    // 0x140c0fad6: mov rsi, r11
    rsi = v3323;

    // 0x140c0fad9: xor rsi, rdx
    rsi = v3836;

    // 0x140c0fae0: mov rcx, rsi
    rcx = v3847;

    // 0x140c0fae7: mov rdi, rsi
    rdi = v3847;

    // 0x140c0fb24: mov rsi, r11
    rsi = v3323;

    // 0x140c0fb27: xor rsi, rdx
    rsi = v3933;

    // 0x140c0fb2e: mov rcx, rsi
    rcx = v3944;

    // 0x140c0fb35: mov rdi, rsi
    rdi = v3944;

    // 0x140c0fb46: and bl, r9b
    rbx = t1;

    // 0x140c0fb49: and bl, al
    rbx = t1;

    // 0x140c0fb4b: mov r9, rax
    r9 = v3804;

    // 0x140c0fb86: or rcx, rsi
    rcx = v4064;

    // 0x140c0fb89: mov rax, rcx
    rax = v4077;

    // 0x140c0fb93: mov bl, byte ptr [rbp - 0x20]
    rbx = t1;

    // 0x140c0fbab: mov rsi, rax
    rsi = v4084;

    // 0x140c0fbae: or rsi, rdx
    rsi = v4129;

    // 0x140c0fbbb: or rax, r12
    rax = v3789;

    // 0x140c0fbbe: or rax, rsi
    rax = v4144;

    // 0x140c0fbcf: imul rcx, rax
    rcx = v4189;

    // 0x140c0fbe0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x140c0fbe7: mov rdi, qword ptr [r10 + 0xa8]
    rdi = v2315;

    // 0x140c0fc05: mov rcx, rbx
    rcx = v4211;

    // 0x140c0fc18: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2834;

    // 0x140c0fc1f: imul rdx, rcx
    rdx = v4240;

    // 0x140c0fc2d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2943;

    // 0x140c0fc31: mov rdx, r8
    rdx = v4281;

    // 0x140c0fc3e: mov rsi, qword ptr [r10 + 0xf8]
    rsi = v2053;

    // 0x140c0fc45: add rsi, rdx
    rsi = t2;

    // 0x140c0fc4f: imul rax, qword ptr [r10 + 0x120]
    rax = v2057;

    // 0x140c0fc61: imul r8, rcx
    r8 = v4340;

    // 0x140c0fc69: mov r10, rcx
    r10 = v4248;

    // 0x140c0fc6c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2923;

    // 0x140c0fc76: mov r8, rdi
    r8 = v4207;

    // 0x140c0fcc1: mov rdx, rbx
    rdx = v4211;

    // 0x140c0fcd4: mov rdi, r9
    rdi = v3998;

    // 0x140c0fceb: add rax, rsi
    rax = v4489;

    // 0x140c0fcff: mov rax, rbx
    rax = v4211;

    // 0x140c0fd12: imul rsi, r10
    rsi = v4548;

    // 0x140c0fd36: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3013;

    // 0x140c0fd3d: imul rcx, r9
    rcx = v4587;

    // 0x140c0fd4e: mov r13, r15
    r13 = v2792;

    // 0x140c0fd72: add rsi, rdx
    rsi = v4657;

    // 0x140c0fd81: mov rsi, r11
    rsi = v3323;

    // 0x140c0fd87: mov rax, r11
    rax = v3323;

    // 0x140c0fd98: mov rdi, rdx
    rdi = v4715;

    // 0x140c0fda6: add rdi, r12
    rdi = v4728;

    // 0x140c0fdb0: mov rcx, r14
    rcx = v4740;

    // 0x140c0fdb7: add rcx, rdi
    rcx = v4732;

    // 0x140c0fdd4: mov r8, rcx
    r8 = v4753;

    // 0x140c0fdda: add r8, r8
    r8 = v4781;

    // 0x140c0fddd: add rcx, r10
    rcx = v4777;

    // 0x140c0fde0: mov r15, rcx
    r15 = v4796;

    // 0x140c0fde3: sub rcx, r8
    rcx = v4796;

    // 0x140c0fe13: mov r13, r11
    r13 = v3323;

    // 0x140c0fe3b: mov rsi, rbx
    rsi = v4770;

    // 0x140c0fe76: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140c0fe7d: mov rdi, qword ptr [rax]
    rdi = v2710;

    // 0x140c0fe87: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x140c0fe8f: mov rdi, qword ptr [rax + 0x100]
    rdi = v2055;

    // 0x140c0feb6: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x140c0fece: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2902;

    // 0x140c0feed: mov rax, qword ptr [rbp - 0xf0]
    rax = v2849;

    // 0x140c0fef7: mov rcx, rsi
    rcx = v5136;

    // 0x140c0ff14: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x140c0ff1e: imul rdx, r9
    rdx = v5176;

    // 0x140c0ff42: mov r8, rax
    r8 = v5235;

    // 0x140c0ff4f: mov rdx, r11
    rdx = v3323;

    // 0x140c0ff52: xor rdx, rax
    rdx = v5245;

    // 0x140c0ff59: mov rcx, rdx
    rcx = v5256;

    // 0x140c0ff60: mov r9, rdx
    r9 = v5256;

    // 0x140c0ff72: add r8, rsi
    r8 = v5243;

    // 0x140c0ff8d: mov rsi, r11
    rsi = v3323;

    // 0x140c0ff90: xor rsi, rdx
    rsi = v5319;

    // 0x140c0ff97: mov rcx, rsi
    rcx = v5330;

    // 0x140c0ff9e: mov r10, rsi
    r10 = v5330;

    // 0x140c0ffb2: mov rdi, r11
    rdi = v3323;

    // 0x140c0ffb5: xor rdi, rax
    rdi = v5359;

    // 0x140c0ffbc: mov rcx, rdi
    rcx = v5370;

    // 0x140c0ffc3: mov r8, rdi
    r8 = v5370;

    // 0x140c0fff5: mov rsi, r11
    rsi = v3323;

    // 0x140c0fff8: xor rsi, rax
    rsi = v5437;

    // 0x140c0ffff: mov rcx, rsi
    rcx = v5448;

    // 0x140c10006: mov rdi, rsi
    rdi = v5448;

    // 0x140c10027: mov rcx, r10
    rcx = v5406;

    // 0x140c10046: mov rax, qword ptr [rbp - 0xb0]
    rax = v4390;

    // 0x140c1004d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4348;

    // 0x140c10063: mov rdx, r11
    rdx = v3323;

    // 0x140c10066: xor rdx, rax
    rdx = v5573;

    // 0x140c1006d: mov rcx, rdx
    rcx = v5584;

    // 0x140c10074: mov rsi, rdx
    rsi = v5584;

    // 0x140c10088: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4262;

    // 0x140c100bb: mov r12, qword ptr [rbp - 0x98]
    r12 = v3009;

    // 0x140c100c2: mov rdx, r12
    rdx = v5665;

    // 0x140c100cc: mov rcx, rdx
    rcx = v5676;

    // 0x140c100d3: mov rsi, rdx
    rsi = v5676;

    // 0x140c100f6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2834;

    // 0x140c1010c: sub rcx, r10
    rcx = v5767;

    // 0x140c10116: imul rcx, rax
    rcx = v5769;

    // 0x140c1011a: add rcx, r10
    rcx = v5790;

    // 0x140c1011d: mov rax, rsi
    rax = v5734;

    // 0x140c10146: add rsi, rcx
    rsi = v5794;

    // 0x140c1015a: mov rdx, r11
    rdx = v3323;

    // 0x140c1015d: xor rdx, rax
    rdx = v5870;

    // 0x140c10164: mov rcx, rdx
    rcx = v5892;

    // 0x140c1016b: mov rdi, rdx
    rdi = v5892;

    // 0x140c10191: mov rax, qword ptr [rbp - 0x20]
    rax = v4129;

    // 0x140c10195: imul rdx, rax
    rdx = v5952;

    // 0x140c101a9: xor r11, rax
    r11 = v5982;

    // 0x140c101b0: mov rcx, r11
    rcx = v5991;

    // 0x140c101b7: mov r9, r11
    r9 = v5991;

    // 0x140c101dd: mov r13, qword ptr [rbp - 0x50]
    r13 = v3782;

    // 0x140c101e5: lea rax, [rdx + rcx]
    rax = v5962;

    // 0x140c101ec: mov rdi, r9
    rdi = v6041;

    // 0x140c101f5: sub rdi, rcx
    rdi = v6085;

    // 0x140c1020d: sub rdi, rcx
    rdi = v6093;

    // 0x140c10224: add rax, rcx
    rax = v6133;

    // 0x140c10239: add rcx, rdx
    rcx = v6151;

    // 0x140c10268: mov r8, r12
    r8 = v5665;

    // 0x140c1026f: mov rsi, r12
    rsi = v5665;

    // 0x140c102af: mov r11, r12
    r11 = v5665;

    // 0x140c102b6: mov r14, r12
    r14 = v5665;

    // 0x140c10306: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4508;

    // 0x140c1030a: mov r9, qword ptr [rbp - 0x28]
    r9 = v5055;

    // 0x140c10338: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5840;

    // 0x140c1033c: or rdx, qword ptr [rbp - 0x40]
    rdx = v5777;

    // 0x140c10344: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5042;

    // 0x140c10348: sub rdi, r8
    rdi = t3;

    // 0x140c1034b: mov rax, rdi
    rax = v6587;

    // 0x140c1034e: imul rax, rdx
    rax = v6595;

    // 0x140c10352: lea rcx, [rax + r8]
    rcx = t4;

    // 0x140c1035d: mov rdx, r9
    rdx = v6491;

    // 0x140c10360: sub rdx, rcx
    rdx = t5;

    // 0x140c10363: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6616;

    // 0x140c1036c: add rax, rdx
    rax = t6;

    // 0x140c1036f: sub rdi, rax
    rdi = t7;

    // 0x140c1037a: lea r9, [rcx + rdx]
    r9 = t8;

    // 0x140c1037e: add r9, rdi
    r9 = v6670;

    // 0x140c10386: mov rcx, r12
    rcx = v5665;

    // 0x140c103ab: mov r13, r12
    r13 = v5665;

    // 0x140c103ba: mov rdx, r12
    rdx = v5665;

    // 0x140c104ba: sub r10, qword ptr [rbp - 0xf8]
    r10 = t9;

    // 0x140c104c5: add r10, r15
    r10 = v7175;

    // 0x140c104c8: sub r10, qword ptr [rbp - 0x28]
    r10 = t10;

    // 0x140c104cc: sub r10, rdi
    r10 = v7198;

    // 0x140c104cf: mov rax, qword ptr [rbp - 0x18]
    rax = v6647;

    // 0x140c104d3: sub rax, rdi
    rax = v7214;

    // 0x140c104de: add r9, r10
    r9 = v6672;

    // 0x140c104e1: sub rax, r10
    rax = v7216;

    // 0x140c104e9: add rax, r9
    rax = v7228;

    // 0x140c104f0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6567;

    // 0x140c104f4: mov rbx, rsi
    rbx = v7267;

    // 0x140c104f7: mov r9, qword ptr [rbp - 0x50]
    r9 = v3782;

    // 0x140c104fb: or rbx, r9
    rbx = v7269;

    // 0x140c10505: mov rax, qword ptr [rbp - 0x98]
    rax = v3009;

    // 0x140c1050f: imul rax, rbx
    rax = v7289;

    // 0x140c10524: imul rax, qword ptr [rbp - 0x80]
    rax = v7320;

    // 0x140c10536: imul rcx, qword ptr [rbp - 0x138]
    rcx = v4375;

    // 0x140c1054c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x140c1055d: mov rax, qword ptr [rbp - 0x110]
    rax = v3323;

    // 0x140c10579: imul r10, rsi
    r10 = v7380;

    // 0x140c10580: mov rsi, r8
    rsi = v7386;

    // 0x140c10586: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5136;

    // 0x140c1058d: add rdi, rsi
    rdi = v7404;

    // 0x140c10590: add rdx, rsi
    rdx = v7396;

    // 0x140c10596: mov rax, rdi
    rax = v7406;

    // 0x140c10599: imul rax, qword ptr [rbp - 0x20]
    rax = v7430;

    // 0x140c105a8: sub r8, rdx
    r8 = v7448;

    // 0x140c105b9: add r10, rdx
    r10 = v7476;

    // 0x140c105c9: add r15, r8
    r15 = v7494;

    // 0x140c105cc: imul rbx, qword ptr [rbp - 0x160]
    rbx = v4306;

    // 0x140c105d9: add rbx, qword ptr [rbp - 0xb0]
    rbx = t11;

    // 0x140c105e5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5081;

    // 0x140c105ec: sub rsi, r11
    rsi = v7526;

    // 0x140c105f4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5068;

    // 0x140c105fb: sbb rdi, r10
    rdi = v7538;

    // 0x140c10607: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3013;

    // 0x140c10628: mov r9, qword ptr [rbp - 0x88]
    r9 = v2834;

    // 0x140c10632: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2979;

    // 0x140c10661: mov r9, r14
    r9 = v7353;

    // 0x140c1066c: mov rax, rcx
    rax = v7674;

    // 0x140c10672: mov r14, rax
    r14 = v7683;

    // 0x140c10679: add rdi, rdx
    rdi = v7684;

    // 0x140c1067c: add r14, r11
    r14 = v7524;

    // 0x140c10693: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4669;

    // 0x140c1069a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5289;

    // 0x140c106a5: mov r11, qword ptr [rbp - 0x140]
    r11 = v5094;

    // 0x140c106ac: sub r11, qword ptr [rbp - 0x170]
    r11 = t12;

    // 0x140c106bd: add r11, rax
    r11 = t13;

    // 0x140c106c0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6567;

    // 0x140c106c4: imul rdx, r11
    rdx = v7758;

    // 0x140c106d5: mov rax, qword ptr [rbp - 0xe8]
    rax = v2923;

    // 0x140c106dc: add rax, rdx
    rax = t14;

    // 0x140c106df: sub rcx, rax
    rcx = t15;

    // 0x140c106ec: add rdi, rcx
    rdi = t16;

    // 0x140c106ef: imul rdi, qword ptr [rbp - 0x20]
    rdi = v7801;

    // 0x140c106f4: sub r11, rdx
    r11 = t17;

    // 0x140c106f7: sub r11, rdi
    r11 = t18;

    // 0x140c10715: mov r8, r11
    r8 = v7821;

    // 0x140c1071d: mov rax, r9
    rax = v7658;

    // 0x140c10728: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3009;

    // 0x140c1072f: mov r10, rcx
    r10 = v7897;

    // 0x140c10740: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6771;

    // 0x140c10751: mov r9, rsi
    r9 = v7934;

    // 0x140c1077b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x140c10782: mov r13, qword ptr [rbp - 0x118]
    r13 = v6163;

    // 0x140c1078c: mov rax, qword ptr [rbp - 0x18]
    rax = v7248;

    // 0x140c10794: mov rax, qword ptr [rbp - 0x28]
    rax = v7301;

    // 0x140c1079c: mov rax, qword ptr [rbp - 0x80]
    rax = v7336;

    // 0x140c107b5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4325;

    // 0x140c107ca: mov rax, qword ptr [rbp - 0x90]
    rax = v7710;

    // 0x140c107d8: mov rbx, rcx
    rbx = v8007;

    // 0x140c107fe: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7878;

    // 0x140c10805: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4285;

    // 0x140c1080c: sub rcx, rdi
    rcx = t19;

    // 0x140c1080f: sub rcx, rdx
    rcx = t20;

    // 0x140c10812: add rcx, r12
    rcx = t21;

    // 0x140c10815: add rdx, qword ptr [rbp - 0xb0]
    rdx = t22;

    // 0x140c1081c: add rdx, rdi
    rdx = t23;

    // 0x140c1081f: sub rcx, r8
    rcx = v8196;

    // 0x140c10822: sub r11, r8
    r11 = v7821;

    // 0x140c10825: add rdx, r8
    rdx = v8212;

    // 0x140c10828: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4064;

    // 0x140c10833: sub r11, rcx
    r11 = v8228;

    // 0x140c10836: add rdx, rcx
    rdx = v8236;

    // 0x140c10839: mov r10, qword ptr [rbp - 0x30]
    r10 = v4046;

    // 0x140c10841: add rdx, r11
    rdx = v8258;

    // 0x140c10855: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5506;

    // 0x140c1085f: imul rax, qword ptr [rbp - 0x40]
    rax = v8295;

    // 0x140c10867: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5734;

    // 0x140c10880: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5932;

    // 0x140c10887: sub rdx, rcx
    rdx = v8341;

    // 0x140c1088a: mov rsi, rdx
    rsi = v8349;

    // 0x140c1089a: mov r11, qword ptr [rbp - 0x50]
    r11 = v3782;

    // 0x140c108a2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6041;

    // 0x140c108a9: sub rsi, rcx
    rsi = v8377;

    // 0x140c108ac: sub rsi, rdx
    rsi = v8385;

    // 0x140c108af: mov r8, rsi
    r8 = v8393;

    // 0x140c108c6: add rax, rcx
    rax = v8413;

    // 0x140c108c9: add rax, rdx
    rax = v8421;

    // 0x140c108dd: add rcx, rsi
    rcx = v8439;

    // 0x140c108f1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5705;

    // 0x140c10911: add rcx, rdx
    rcx = v8484;

    // 0x140c10914: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8486;

    // 0x140c10929: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8508;

    // 0x140c10942: sub rdx, rdi
    rdx = v8520;

    // 0x140c10956: sub rdx, r8
    rdx = v8542;

    // 0x140c1096a: add rax, qword ptr [rbp - 0xf0]
    rax = v2849;

    // 0x140c10977: add rax, rdi
    rax = v8602;

    // 0x140c1097a: add rax, r8
    rax = v8610;

    // 0x140c1097d: add rax, r9
    rax = v8618;

    // 0x140c10990: mov r12, rbx
    r12 = v8120;

    // 0x140c1099a: pop rbp
    rbp = v2057;

    // 0x14044606a: mov rsp, r12
    rsp = v8652;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8022;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8035;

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
    rax = v7502;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7516;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8083;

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
    rdx = v8272;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044607a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t24;
    *(uint8_t*)0x7fff001fee4e = t25;
    *(uint8_t*)0x7fff001fee4d = t26;
    *(uint8_t*)0x7fff001fee4c = t27;
    *(uint8_t*)0x7fff001fee4b = t28;
    *(uint8_t*)0x7fff001fee4a = t29;
    *(uint8_t*)0x7fff001fee49 = t30;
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
    *(uint8_t*)0x7fff001fee77 = t31;
    *(uint8_t*)0x7fff001fee76 = t32;
    *(uint8_t*)0x7fff001fee75 = t33;
    *(uint8_t*)0x7fff001fee74 = t34;
    *(uint8_t*)0x7fff001fee73 = t35;
    *(uint8_t*)0x7fff001fee72 = t36;
    *(uint8_t*)0x7fff001fee71 = t37;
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
    *(uint8_t*)0x7fff001fee97 = t38;
    *(uint8_t*)0x7fff001fee96 = t39;
    *(uint8_t*)0x7fff001fee95 = t40;
    *(uint8_t*)0x7fff001fee94 = t41;
    *(uint8_t*)0x7fff001fee93 = t42;
    *(uint8_t*)0x7fff001fee92 = t43;
    *(uint8_t*)0x7fff001fee91 = t44;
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
    *(uint8_t*)0x7fff001feecf = t45;
    *(uint8_t*)0x7fff001feece = t46;
    *(uint8_t*)0x7fff001feecd = t47;
    *(uint8_t*)0x7fff001feecc = t48;
    *(uint8_t*)0x7fff001feecb = t49;
    *(uint8_t*)0x7fff001feeca = t50;
    *(uint8_t*)0x7fff001feec9 = t51;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t52;
    *(uint8_t*)0x7fff001fee26 = t53;
    *(uint8_t*)0x7fff001fee25 = t54;
    *(uint8_t*)0x7fff001fee24 = t55;
    *(uint8_t*)0x7fff001fee23 = t56;
    *(uint8_t*)0x7fff001fee22 = t57;
    *(uint8_t*)0x7fff001fee21 = t58;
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
    *(uint8_t*)0x7fff001fef2f = t59;
    *(uint8_t*)0x7fff001fef2e = t60;
    *(uint8_t*)0x7fff001fef2d = t61;
    *(uint8_t*)0x7fff001fef2c = t62;
    *(uint8_t*)0x7fff001fef2b = t63;
    *(uint8_t*)0x7fff001fef2a = t64;
    *(uint8_t*)0x7fff001fef29 = t65;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t66;
    *(uint8_t*)0x7fff001fef3e = t67;
    *(uint8_t*)0x7fff001fef3d = t68;
    *(uint8_t*)0x7fff001fef3c = t69;
    *(uint8_t*)0x7fff001fef3b = t70;
    *(uint8_t*)0x7fff001fef3a = t71;
    *(uint8_t*)0x7fff001fef39 = t72;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t73;
    *(uint8_t*)0x7fff001fef46 = t74;
    *(uint8_t*)0x7fff001fef45 = t75;
    *(uint8_t*)0x7fff001fef44 = t76;
    *(uint8_t*)0x7fff001fef43 = t77;
    *(uint8_t*)0x7fff001fef42 = t78;
    *(uint8_t*)0x7fff001fef41 = t79;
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
    *(uint8_t*)0x7fff001fef67 = t80;
    *(uint8_t*)0x7fff001fef66 = t81;
    *(uint8_t*)0x7fff001fef65 = t82;
    *(uint8_t*)0x7fff001fef64 = t83;
    *(uint8_t*)0x7fff001fef63 = t84;
    *(uint8_t*)0x7fff001fef62 = t85;
    *(uint8_t*)0x7fff001fef61 = t86;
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
    *(uint8_t*)0x7fff001fef97 = t87;
    *(uint8_t*)0x7fff001fef96 = t88;
    *(uint8_t*)0x7fff001fef95 = t89;
    *(uint8_t*)0x7fff001fef94 = t90;
    *(uint8_t*)0x7fff001fef93 = t91;
    *(uint8_t*)0x7fff001fef92 = t92;
    *(uint8_t*)0x7fff001fef91 = t93;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t94;
    *(uint8_t*)0x7fff001fef9e = t95;
    *(uint8_t*)0x7fff001fef9d = t96;
    *(uint8_t*)0x7fff001fef9c = t97;
    *(uint8_t*)0x7fff001fef9b = t98;
    *(uint8_t*)0x7fff001fef9a = t99;
    *(uint8_t*)0x7fff001fef99 = t100;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t101;
    *(uint8_t*)0x7fff001fefb6 = t102;
    *(uint8_t*)0x7fff001fefb5 = t103;
    *(uint8_t*)0x7fff001fefb4 = t104;
    *(uint8_t*)0x7fff001fefb3 = t105;
    *(uint8_t*)0x7fff001fefb2 = t106;
    *(uint8_t*)0x7fff001fefb1 = t107;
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

    // 0x140465048: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401cab1b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401cab2c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c0f743: push rbp
    *(uint8_t*)0x7fff001fee37 = t80;
    *(uint8_t*)0x7fff001fee36 = t81;
    *(uint8_t*)0x7fff001fee35 = t82;
    *(uint8_t*)0x7fff001fee34 = t83;
    *(uint8_t*)0x7fff001fee33 = t84;
    *(uint8_t*)0x7fff001fee32 = t85;
    *(uint8_t*)0x7fff001fee31 = t86;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c0f76d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa254e5502a5ebccf;

    // 0x140c0f780: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa254e5502a5ebcd0;

    // 0x140c0f789: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2834;

    // 0x140c0f798: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v2849;

    // 0x140c0f7c3: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2902;

    // 0x140c0f7d4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x1c;
    *(uint8_t*)0x7fff001fed4e = 0x4d;
    *(uint8_t*)0x7fff001fed4d = 0x1f;
    *(uint8_t*)0x7fff001fed4c = 0x6d;
    *(uint8_t*)0x7fff001fed4b = 0x21;
    *(uint8_t*)0x7fff001fed4a = 0x9;
    *(uint8_t*)0x7fff001fed49 = 0x5a;
    *(uint64_t*)0x7fff001fed48 = v2923;

    // 0x140c0f7e8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x140c0f7f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xea99677cf2f252fc;

    // 0x140c0f7fe: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2979;

    // 0x140c0f811: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7efdb8b322e0b116;

    // 0x140c0f887: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3009;

    // 0x140c0f8d6: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3102;

    // 0x140c0f8f0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3264;

    // 0x140c0f8f4: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140c0f905: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140c0f916: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3301;

    // 0x140c0f91a: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140c0f981: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3013;

    // 0x140c0f99a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2009b84f90cd8ea;

    // 0x140c0f9a3: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140c0f9d8: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3372;

    // 0x140c0f9e6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x285b7e50ae8d1f22;

    // 0x140c0f9ec: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140c0fa32: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfbd3e3d74a19c1a2;

    // 0x140c0fa38: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140c0fa6d: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140c0faa5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3782;

    // 0x140c0fac3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9e5741f061dab9de;

    // 0x140c0fac9: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140c0fafb: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3776;

    // 0x140c0fb0b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2c8f7ac850ad5f7e;

    // 0x140c0fb14: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140c0fb5d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xd530d634b7f40c5d;

    // 0x140c0fb63: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140c0fb77: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4046;

    // 0x140c0fb7f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4064;

    // 0x140c0fb8c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4077;

    // 0x140c0fba7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4129;

    // 0x140c0fbb1: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4144;

    // 0x140c0fbc1: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4171;

    // 0x140c0fc29: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4262;

    // 0x140c0fc37: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xa3;
    *(uint8_t*)0x7fff001fecb6 = 0x90;
    *(uint8_t*)0x7fff001fecb5 = 0x68;
    *(uint8_t*)0x7fff001fecb4 = 0xed;
    *(uint8_t*)0x7fff001fecb3 = 0xf8;
    *(uint8_t*)0x7fff001fecb2 = 0x95;
    *(uint8_t*)0x7fff001fecb1 = 0xd9;
    *(uint64_t*)0x7fff001fecb0 = v4285;

    // 0x140c0fc48: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t108;
    *(uint8_t*)0x7fff001fecd6 = t109;
    *(uint8_t*)0x7fff001fecd5 = t110;
    *(uint8_t*)0x7fff001fecd4 = t111;
    *(uint8_t*)0x7fff001fecd3 = t112;
    *(uint8_t*)0x7fff001fecd2 = t113;
    *(uint8_t*)0x7fff001fecd1 = t114;
    *(uint64_t*)0x7fff001fecd0 = v4306;

    // 0x140c0fc57: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t115;
    *(uint8_t*)0x7fff001fecbe = t116;
    *(uint8_t*)0x7fff001fecbd = t117;
    *(uint8_t*)0x7fff001fecbc = t118;
    *(uint8_t*)0x7fff001fecbb = t119;
    *(uint8_t*)0x7fff001fecba = t120;
    *(uint8_t*)0x7fff001fecb9 = t121;
    *(uint64_t*)0x7fff001fecb8 = v4325;

    // 0x140c0fc65: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4348;

    // 0x140c0fc79: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x1c;
    *(uint8_t*)0x7fff001fecc6 = 0x4d;
    *(uint8_t*)0x7fff001fecc5 = 0x9f;
    *(uint8_t*)0x7fff001fecc4 = 0x6c;
    *(uint8_t*)0x7fff001fecc3 = 0x21;
    *(uint8_t*)0x7fff001fecc2 = 0x29;
    *(uint8_t*)0x7fff001fecc1 = 0x4a;
    *(uint64_t*)0x7fff001fecc0 = v4367;

    // 0x140c0fc8d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x5c;
    *(uint8_t*)0x7fff001fed86 = 0x6f;
    *(uint8_t*)0x7fff001fed85 = 0x97;
    *(uint8_t*)0x7fff001fed84 = 0x12;
    *(uint8_t*)0x7fff001fed83 = 0x7;
    *(uint8_t*)0x7fff001fed82 = 0x6a;
    *(uint8_t*)0x7fff001fed81 = 0x26;
    *(uint64_t*)0x7fff001fed80 = v4390;

    // 0x140c0fca1: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x7581eb4f;

    // 0x140c0fcbb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7efdb8b322e0b115;

    // 0x140c0fce4: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v4375;

    // 0x140c0fcee: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xfe;
    *(uint8_t*)0x7fff001fedde = 0x7;
    *(uint8_t*)0x7fff001feddd = 0x3a;
    *(uint8_t*)0x7fff001feddc = 0xe;
    *(uint64_t*)0x7fff001fedd8 = v4508;

    // 0x140c0fd51: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140c0fd75: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x79;
    *(uint8_t*)0x7fff001fecde = 0xa4;
    *(uint8_t*)0x7fff001fecdd = 0xae;
    *(uint8_t*)0x7fff001fecdc = 0xd4;
    *(uint8_t*)0x7fff001fecdb = 0xfe;
    *(uint8_t*)0x7fff001fecda = 0x87;
    *(uint8_t*)0x7fff001fecd9 = 0x7e;
    *(uint64_t*)0x7fff001fecd8 = v4669;

    // 0x140c0fe06: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0fe44: cmp r12, rdi
    *(bytes<0>*)<sym> = v4728;

    // 0x140c0fe4a: cmp rbx, rdi
    *(bytes<0>*)<sym> = v4770;

    // 0x140c0fe71: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0fe80: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x49;
    *(uint8_t*)0x7fff001fed5e = 0x51;
    *(uint8_t*)0x7fff001fed5d = 0xfc;
    *(uint8_t*)0x7fff001fed5c = 0x91;
    *(uint8_t*)0x7fff001fed5b = 0x7e;
    *(uint8_t*)0x7fff001fed5a = 0xa8;
    *(uint8_t*)0x7fff001fed59 = 0xaa;
    *(uint64_t*)0x7fff001fed58 = v5029;

    // 0x140c0fe8b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t122;
    *(uint8_t*)0x7fff001fee1e = t123;
    *(uint8_t*)0x7fff001fee1d = t124;
    *(uint8_t*)0x7fff001fee1c = t125;
    *(uint8_t*)0x7fff001fee1b = t126;
    *(uint8_t*)0x7fff001fee1a = t127;
    *(uint8_t*)0x7fff001fee19 = t128;
    *(uint64_t*)0x7fff001fee18 = v5042;

    // 0x140c0fe96: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t129;
    *(uint8_t*)0x7fff001fee0e = t130;
    *(uint8_t*)0x7fff001fee0d = t131;
    *(uint8_t*)0x7fff001fee0c = t132;
    *(uint8_t*)0x7fff001fee0b = t133;
    *(uint8_t*)0x7fff001fee0a = t134;
    *(uint8_t*)0x7fff001fee09 = t135;
    *(uint64_t*)0x7fff001fee08 = v5055;

    // 0x140c0fea1: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5068;

    // 0x140c0feaf: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5081;

    // 0x140c0febd: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t136;
    *(uint8_t*)0x7fff001fecf6 = t137;
    *(uint8_t*)0x7fff001fecf5 = t138;
    *(uint8_t*)0x7fff001fecf4 = t139;
    *(uint8_t*)0x7fff001fecf3 = t140;
    *(uint8_t*)0x7fff001fecf2 = t141;
    *(uint8_t*)0x7fff001fecf1 = t142;
    *(uint64_t*)0x7fff001fecf0 = v5094;

    // 0x140c0fee6: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xb7;
    *(uint8_t*)0x7fff001fed16 = 0x50;
    *(uint8_t*)0x7fff001fed15 = 0x25;
    *(uint8_t*)0x7fff001fed14 = 0xaa;
    *(uint8_t*)0x7fff001fed13 = 0x16;
    *(uint8_t*)0x7fff001fed12 = 0xb4;
    *(uint8_t*)0x7fff001fed11 = 0x1e;
    *(uint64_t*)0x7fff001fed10 = v5136;

    // 0x140c0ff75: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xb7;
    *(uint8_t*)0x7fff001fed06 = 0x50;
    *(uint8_t*)0x7fff001fed05 = 0x25;
    *(uint8_t*)0x7fff001fed04 = 0xaa;
    *(uint8_t*)0x7fff001fed03 = 0x16;
    *(uint8_t*)0x7fff001fed02 = 0xb4;
    *(uint8_t*)0x7fff001fed01 = 0x1e;
    *(uint64_t*)0x7fff001fed00 = v5289;

    // 0x140c1002d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x13;
    *(uint8_t*)0x7fff001fecee = 0xa3;
    *(uint8_t*)0x7fff001feced = 0xf1;
    *(uint8_t*)0x7fff001fecec = 0xb4;
    *(uint8_t*)0x7fff001feceb = 0x3f;
    *(uint8_t*)0x7fff001fecea = 0x2b;
    *(uint8_t*)0x7fff001fece9 = 0xde;
    *(uint64_t*)0x7fff001fece8 = v5506;

    // 0x140c10051: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x140c10090: mov dword ptr [rcx + rdi], r15d
    *(uint8_t*)0x7fff001feca3 = 0x75;
    *(uint8_t*)0x7fff001feca2 = 0x81;
    *(uint8_t*)0x7fff001feca1 = 0xeb;
    *(uint32_t*)0x7fff001feca0 = 0x7581eb4f;

    // 0x140c100aa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x180ccdfc7e62a746;

    // 0x140c100df: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5705;

    // 0x140c100ee: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x5;
    *(uint8_t*)0x7fff001fedc6 = 0xe6;
    *(uint8_t*)0x7fff001fedc5 = 0x8e;
    *(uint8_t*)0x7fff001fedc4 = 0x4a;
    *(uint8_t*)0x7fff001fedc3 = 0xb4;
    *(uint8_t*)0x7fff001fedc2 = 0xcb;
    *(uint8_t*)0x7fff001fedc1 = 0xed;
    *(uint64_t*)0x7fff001fedc0 = v5734;

    // 0x140c10112: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5777;

    // 0x140c1013e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5840;

    // 0x140c10153: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3323;

    // 0x140c10180: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x9e;
    *(uint8_t*)0x7fff001fedce = 0xfa;
    *(uint8_t*)0x7fff001fedcd = 0x6e;
    *(uint8_t*)0x7fff001fedcc = 0x20;
    *(uint8_t*)0x7fff001fedcb = 0xb4;
    *(uint8_t*)0x7fff001fedca = 0x62;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v5932;

    // 0x140c101d9: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x20;
    *(uint8_t*)0x7fff001fedd6 = 0xba;
    *(uint8_t*)0x7fff001fedd5 = 0x71;
    *(uint8_t*)0x7fff001fedd4 = 0x30;
    *(uint8_t*)0x7fff001fedd3 = 0xa2;
    *(uint8_t*)0x7fff001fedd2 = 0x73;
    *(uint8_t*)0x7fff001fedd1 = 0x5c;
    *(uint64_t*)0x7fff001fedd0 = v6041;

    // 0x140c1023c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xbf;
    *(uint8_t*)0x7fff001fed1e = 0x2e;
    *(uint8_t*)0x7fff001fed1d = 0x7e;
    *(uint8_t*)0x7fff001fed1c = 0xc;
    *(uint8_t*)0x7fff001fed1b = 0xe7;
    *(uint8_t*)0x7fff001fed1a = 0xc8;
    *(uint8_t*)0x7fff001fed19 = 0xf9;
    *(uint64_t*)0x7fff001fed18 = v6163;

    // 0x140c1027e: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x140c10286: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c102c7: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x300000;

    // 0x140c102d1: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x140c102e8: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c102f5: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c1030e: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff04f = t143;
    *(uint8_t*)0x7fff001ff04e = t144;
    *(uint8_t*)0x7fff001ff04d = t145;
    *(uint8_t*)0x7fff001ff04c = t146;
    *(uint8_t*)0x7fff001ff04b = t147;
    *(uint8_t*)0x7fff001ff04a = t148;
    *(uint8_t*)0x7fff001ff049 = t149;
    *(uint64_t*)0x7fff001ff048 = v6491;

    // 0x140c10340: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6567;

    // 0x140c10356: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t150;
    *(uint8_t*)0x7fff001fed3e = t151;
    *(uint8_t*)0x7fff001fed3d = t152;
    *(uint8_t*)0x7fff001fed3c = t153;
    *(uint8_t*)0x7fff001fed3b = t154;
    *(uint8_t*)0x7fff001fed3a = t155;
    *(uint8_t*)0x7fff001fed39 = t156;
    *(uint64_t*)0x7fff001fed38 = v6601;

    // 0x140c10368: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t157;
    *(uint8_t*)0x7fff001fee0e = t158;
    *(uint8_t*)0x7fff001fee0d = t159;
    *(uint8_t*)0x7fff001fee0c = t160;
    *(uint8_t*)0x7fff001fee0b = t161;
    *(uint8_t*)0x7fff001fee0a = t162;
    *(uint8_t*)0x7fff001fee09 = t163;
    *(uint64_t*)0x7fff001fee08 = v6624;

    // 0x140c10372: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t164;
    *(uint8_t*)0x7fff001fee1e = t165;
    *(uint8_t*)0x7fff001fee1d = t166;
    *(uint8_t*)0x7fff001fee1c = t167;
    *(uint8_t*)0x7fff001fee1b = t168;
    *(uint8_t*)0x7fff001fee1a = t169;
    *(uint8_t*)0x7fff001fee19 = t170;
    *(uint64_t*)0x7fff001fee18 = v6647;

    // 0x140c103b7: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0xc;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0xc0000;

    // 0x140c103c7: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x10;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6771;

    // 0x140c103d2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x66f00c5;

    // 0x140c103f4: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfe6f04c5;

    // 0x140c103fd: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x140c10404: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c10407: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x6;
    *(uint8_t*)0x7fff001fed32 = 0x6f;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v6730;

    // 0x140c1041f: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140c10437: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x6;
    *(uint8_t*)0x7fff001fed72 = 0xb7;
    *(uint8_t*)0x7fff001fed71 = 0x4f;
    *(uint8_t*)0x7fff001fed70 = 0xb5;
    *(uint32_t*)0x7fff001fed70 = 0x6b74fb5;

    // 0x140c10475: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x6b74fb6;

    // 0x140c1047e: cmp esi, 0x144b04b
    *(bytes<0>*)<sym> = 0x6b74fb6;

    // 0x140c10490: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xf9488000;

    // 0x140c1049c: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x1488000;

    // 0x140c104ec: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t171;
    *(uint8_t*)0x7fff001fee1e = t172;
    *(uint8_t*)0x7fff001fee1d = t173;
    *(uint8_t*)0x7fff001fee1c = t174;
    *(uint8_t*)0x7fff001fee1b = t175;
    *(uint8_t*)0x7fff001fee1a = t176;
    *(uint8_t*)0x7fff001fee19 = t177;
    *(uint64_t*)0x7fff001fee18 = v7248;

    // 0x140c10516: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v7301;

    // 0x140c1053e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v7336;

    // 0x140c10682: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7710;

    // 0x140c106a1: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v7733;

    // 0x140c10724: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xe3;
    *(uint8_t*)0x7fff001fedee = 0x8d;
    *(uint8_t*)0x7fff001feded = 0xf5;
    *(uint8_t*)0x7fff001fedec = 0x20;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0x29;
    *(uint8_t*)0x7fff001fede9 = 0xa3;
    *(uint64_t*)0x7fff001fede8 = v7878;

    // 0x140c10756: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7f00000;

    // 0x140c10766: cmp dword ptr [rbp - 0xc0], r13d
    *(bytes<0>*)<sym> = 0xfff00000;

    // 0x140c10777: cmp r13d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x6bb4fb5;

    // 0x140c10789: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = 0xbf;
    *(uint8_t*)0x7fff001fee46 = 0x2e;
    *(uint8_t*)0x7fff001fee45 = 0x7e;
    *(uint8_t*)0x7fff001fee44 = 0xc;
    *(uint8_t*)0x7fff001fee43 = 0xe7;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0xf9;
    *(uint64_t*)0x7fff001fee40 = v8009;

    // 0x140c10790: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
    *(uint64_t*)0x7fff001fee48 = v8022;

    // 0x140c10798: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8035;

    // 0x140c107a0: mov qword ptr [rcx + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8048;

    // 0x140c107a7: mov qword ptr [rcx + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0xb7;
    *(uint8_t*)0x7fff001fef36 = 0x50;
    *(uint8_t*)0x7fff001fef35 = 0x25;
    *(uint8_t*)0x7fff001fef34 = 0xaa;
    *(uint8_t*)0x7fff001fef33 = 0x16;
    *(uint8_t*)0x7fff001fef32 = 0xb4;
    *(uint8_t*)0x7fff001fef31 = 0x1e;
    *(uint64_t*)0x7fff001fef30 = v7502;

    // 0x140c107ae: mov qword ptr [rcx + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t185;
    *(uint8_t*)0x7fff001fef3e = t186;
    *(uint8_t*)0x7fff001fef3d = t187;
    *(uint8_t*)0x7fff001fef3c = t188;
    *(uint8_t*)0x7fff001fef3b = t189;
    *(uint8_t*)0x7fff001fef3a = t190;
    *(uint8_t*)0x7fff001fef39 = t191;
    *(uint64_t*)0x7fff001fef38 = v7516;

    // 0x140c107bc: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
    *(uint64_t*)0x7fff001fef60 = v8083;

    // 0x140c107c3: mov qword ptr [rcx + 0x160], r14
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7702;

    // 0x140c107d1: mov qword ptr [rcx + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8107;

    // 0x140c10844: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t199;
    *(uint8_t*)0x7fff001fefb6 = t200;
    *(uint8_t*)0x7fff001fefb5 = t201;
    *(uint8_t*)0x7fff001fefb4 = t202;
    *(uint8_t*)0x7fff001fefb3 = t203;
    *(uint8_t*)0x7fff001fefb2 = t204;
    *(uint8_t*)0x7fff001fefb1 = t205;
    *(uint64_t*)0x7fff001fefb0 = v8272;

    // 0x140c108e0: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x3b;
    *(uint8_t*)0x7fff001fefde = 0x80;
    *(uint8_t*)0x7fff001fefdd = 0x28;
    *(uint8_t*)0x7fff001fefdc = 0xa0;
    *(uint8_t*)0x7fff001fefdb = 0x63;
    *(uint8_t*)0x7fff001fefda = 0x82;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint64_t*)0x7fff001fefd8 = v8451;

    // 0x14044606d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x140446072;

    // 0x14044607a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x14044607e;

    // 0xb75025aa16b434bb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = 0x4a;
```
