# Devirtualized pseudocode — chain adll_182222744

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182222744` |
| seed | `0x2f6b07a07d74b08a` |
| insns_emulated | `920` |
| expected_insns | `829` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 816 |
| raw mem_writes | 1082 |
| stmts after lifting | 1898 |
| constant-only writes before fold | 1291 |
| constant-only writes after fold  | 1291 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x870fb3dad91b051e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2852 - v2846)
    t2 = (v3217 - v2805)
    t3 = (v2850 - v2904)
    t4 = (v3648 - v3664)
    t5 = (v3679 + v3671)
    t6 = (v3664 + v2904)
    t7 = (v5666 - v5685)
    t8 = (v5695 + v5687)
    t9 = (v5770 - v5772)
   t10 = concat(extract<63:8>(v5744), 0x1)
   t11 = (v5878 - v5772)
   t12 = (v5980 - v5982)
   t13 = (v6299 - v6301)
   t14 = (v6303 + v6311)
   t15 = (v6521 - v6523)
   t16 = (v6545 - v6537)
   t17 = (v6575 - v6537)
   t18 = extract<63:56>(v2056)
   t19 = extract<55:48>(v2056)
   t20 = extract<47:40>(v2056)
   t21 = extract<39:32>(v2056)
   t22 = extract<31:24>(v2056)
   t23 = extract<23:16>(v2056)
   t24 = extract<15:8>(v2056)
   t25 = extract<63:56>(v2055)
   t26 = extract<55:48>(v2055)
   t27 = extract<47:40>(v2055)
   t28 = extract<39:32>(v2055)
   t29 = extract<31:24>(v2055)
   t30 = extract<23:16>(v2055)
   t31 = extract<15:8>(v2055)
   t32 = extract<63:56>(v2049)
   t33 = extract<55:48>(v2049)
   t34 = extract<47:40>(v2049)
   t35 = extract<39:32>(v2049)
   t36 = extract<31:24>(v2049)
   t37 = extract<23:16>(v2049)
   t38 = extract<15:8>(v2049)
   t39 = extract<63:56>(v2053)
   t40 = extract<55:48>(v2053)
   t41 = extract<47:40>(v2053)
   t42 = extract<39:32>(v2053)
   t43 = extract<31:24>(v2053)
   t44 = extract<23:16>(v2053)
   t45 = extract<15:8>(v2053)
   t46 = extract<63:56>(v2054)
   t47 = extract<55:48>(v2054)
   t48 = extract<47:40>(v2054)
   t49 = extract<39:32>(v2054)
   t50 = extract<31:24>(v2054)
   t51 = extract<23:16>(v2054)
   t52 = extract<15:8>(v2054)
   t53 = extract<63:56>(v2050)
   t54 = extract<55:48>(v2050)
   t55 = extract<47:40>(v2050)
   t56 = extract<39:32>(v2050)
   t57 = extract<31:24>(v2050)
   t58 = extract<23:16>(v2050)
   t59 = extract<15:8>(v2050)
   t60 = extract<63:56>(v2059)
   t61 = extract<55:48>(v2059)
   t62 = extract<47:40>(v2059)
   t63 = extract<39:32>(v2059)
   t64 = extract<31:24>(v2059)
   t65 = extract<23:16>(v2059)
   t66 = extract<15:8>(v2059)
   t67 = extract<63:56>(v2058)
   t68 = extract<55:48>(v2058)
   t69 = extract<47:40>(v2058)
   t70 = extract<39:32>(v2058)
   t71 = extract<31:24>(v2058)
   t72 = extract<23:16>(v2058)
   t73 = extract<15:8>(v2058)
   t74 = extract<63:56>(v2057)
   t75 = extract<55:48>(v2057)
   t76 = extract<47:40>(v2057)
   t77 = extract<39:32>(v2057)
   t78 = extract<31:24>(v2057)
   t79 = extract<23:16>(v2057)
   t80 = extract<15:8>(v2057)
   t81 = extract<63:56>(v2048)
   t82 = extract<55:48>(v2048)
   t83 = extract<47:40>(v2048)
   t84 = extract<39:32>(v2048)
   t85 = extract<31:24>(v2048)
   t86 = extract<23:16>(v2048)
   t87 = extract<15:8>(v2048)
   t88 = extract<63:56>(v2051)
   t89 = extract<55:48>(v2051)
   t90 = extract<47:40>(v2051)
   t91 = extract<39:32>(v2051)
   t92 = extract<31:24>(v2051)
   t93 = extract<23:16>(v2051)
   t94 = extract<15:8>(v2051)
   t95 = extract<63:56>(v2820)
   t96 = extract<55:48>(v2820)
   t97 = extract<47:40>(v2820)
   t98 = extract<39:32>(v2820)
   t99 = extract<31:24>(v2820)
  t100 = extract<23:16>(v2820)
  t101 = extract<15:8>(v2820)
  t102 = extract<63:56>(v2833)
  t103 = extract<55:48>(v2833)
  t104 = extract<47:40>(v2833)
  t105 = extract<39:32>(v2833)
  t106 = extract<31:24>(v2833)
  t107 = extract<23:16>(v2833)
  t108 = extract<15:8>(v2833)
  t109 = extract<63:56>(v2846)
  t110 = extract<55:48>(v2846)
  t111 = extract<47:40>(v2846)
  t112 = extract<39:32>(v2846)
  t113 = extract<31:24>(v2846)
  t114 = extract<23:16>(v2846)
  t115 = extract<15:8>(v2846)
  t116 = extract<63:56>(v2912)
  t117 = extract<55:48>(v2912)
  t118 = extract<47:40>(v2912)
  t119 = extract<39:32>(v2912)
  t120 = extract<31:24>(v2912)
  t121 = extract<23:16>(v2912)
  t122 = extract<15:8>(v2912)
  t123 = extract<63:56>(v2925)
  t124 = extract<55:48>(v2925)
  t125 = extract<47:40>(v2925)
  t126 = extract<39:32>(v2925)
  t127 = extract<31:24>(v2925)
  t128 = extract<23:16>(v2925)
  t129 = extract<15:8>(v2925)
  t130 = extract<63:56>(v2938)
  t131 = extract<55:48>(v2938)
  t132 = extract<47:40>(v2938)
  t133 = extract<39:32>(v2938)
  t134 = extract<31:24>(v2938)
  t135 = extract<23:16>(v2938)
  t136 = extract<15:8>(v2938)
  t137 = extract<63:56>(v2951)
  t138 = extract<55:48>(v2951)
  t139 = extract<47:40>(v2951)
  t140 = extract<39:32>(v2951)
  t141 = extract<31:24>(v2951)
  t142 = extract<23:16>(v2951)
  t143 = extract<15:8>(v2951)
  t144 = extract<63:56>(v2977)
  t145 = extract<55:48>(v2977)
  t146 = extract<47:40>(v2977)
  t147 = extract<39:32>(v2977)
  t148 = extract<31:24>(v2977)
  t149 = extract<23:16>(v2977)
  t150 = extract<15:8>(v2977)
  t151 = extract<63:56>(v2990)
  t152 = extract<55:48>(v2990)
  t153 = extract<47:40>(v2990)
  t154 = extract<39:32>(v2990)
  t155 = extract<31:24>(v2990)
  t156 = extract<23:16>(v2990)
  t157 = extract<15:8>(v2990)
  t158 = extract<63:56>(v2805)
  t159 = extract<55:48>(v2805)
  t160 = extract<47:40>(v2805)
  t161 = extract<39:32>(v2805)
  t162 = extract<31:24>(v2805)
  t163 = extract<23:16>(v2805)
  t164 = extract<15:8>(v2805)
  t165 = extract<63:56>(v5744)
  t166 = extract<55:48>(v5744)
  t167 = extract<47:40>(v5744)
  t168 = extract<39:32>(v5744)
  t169 = extract<31:24>(v5744)
  t170 = extract<23:16>(v5744)
  t171 = extract<15:8>(v5744)
  t172 = extract<63:56>(v5996)
  t173 = extract<55:48>(v5996)
  t174 = extract<47:40>(v5996)
  t175 = extract<39:32>(v5996)
  t176 = extract<31:24>(v5996)
  t177 = extract<23:16>(v5996)
  t178 = extract<15:8>(v5996)
  t179 = extract<63:56>(v6978)
  t180 = extract<55:48>(v6978)
  t181 = extract<47:40>(v6978)
  t182 = extract<39:32>(v6978)
  t183 = extract<31:24>(v6978)
  t184 = extract<23:16>(v6978)
  t185 = extract<15:8>(v6978)
  t186 = extract<63:56>(v6968)
  t187 = extract<55:48>(v6968)
  t188 = extract<47:40>(v6968)
  t189 = extract<39:32>(v6968)
  t190 = extract<31:24>(v6968)
  t191 = extract<23:16>(v6968)
  t192 = extract<15:8>(v6968)
  t193 = extract<63:56>(v6934)
  t194 = extract<55:48>(v6934)
  t195 = extract<47:40>(v6934)
  t196 = extract<39:32>(v6934)
  t197 = extract<31:24>(v6934)
  t198 = extract<23:16>(v6934)
  t199 = extract<15:8>(v6934)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822efa1f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18224aeae: mov rbp, rsp
    rbp = v2770;

    // 0x18224aeb8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18224aec0: mov r11, qword ptr [r12 + 8]
    r11 = v2056;

    // 0x18224aece: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x18224aeda: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18224aee3: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x18224aee8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18224aef7: mov rdx, rsi
    rdx = v2850;

    // 0x18224aefa: sub rdx, r8
    rdx = t1;

    // 0x18224af22: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x18224af2f: mov rdi, qword ptr [r12 + 0x68]
    rdi = v2050;

    // 0x18224af3b: mov rdi, qword ptr [r12 + 0xd8]
    rdi = v2059;

    // 0x18224af4a: mov rdi, qword ptr [r12 + 0x118]
    rdi = v2058;

    // 0x18224af59: mov rdi, qword ptr [r12 + 0x130]
    rdi = v2057;

    // 0x18224af68: mov rdi, qword ptr [r12 + 0x148]
    rdi = v2484;

    // 0x18224af77: mov rdi, qword ptr [r12 + 0x160]
    rdi = v2048;

    // 0x18224af86: mov rdi, qword ptr [r12 + 0x168]
    rdi = v2051;

    // 0x18224af99: mov r14, qword ptr [r12 + 0x188]
    r14 = v2598;

    // 0x18224afa5: mov r10, qword ptr [r12 + 0x190]
    r10 = v2652;

    // 0x18224afba: mov r8, rdi
    r8 = v3029;

    // 0x18224afcc: mov r9, r8
    r9 = v3066;

    // 0x18224afd3: or rdx, r9
    rdx = v3033;

    // 0x18224afff: or rdi, rdx
    rdi = v3123;

    // 0x18224b01f: mov rdx, rsi
    rdx = v2850;

    // 0x18224b047: mov rdx, rsi
    rdx = v2850;

    // 0x18224b051: sub rdx, r11
    rdx = t2;

    // 0x18224b06c: mov r11, r10
    r11 = v3027;

    // 0x18224b06f: mov rdi, rsi
    rdi = v2850;

    // 0x18224b086: add r8, rdx
    r8 = v3262;

    // 0x18224b112: add rdi, r8
    rdi = v3360;

    // 0x18224b158: sub r8, r9
    r8 = v3498;

    // 0x18224b172: add rdi, r9
    rdi = v3535;

    // 0x18224b17d: add rdi, r10
    rdi = v3543;

    // 0x18224b18d: mov r9, r14
    r9 = v3014;

    // 0x18224b1b1: add r9, r10
    r9 = v3605;

    // 0x18224b1c2: mov rdi, r11
    rdi = v3270;

    // 0x18224b1c8: sub rsi, rcx
    rsi = t3;

    // 0x18224b1cb: mov r8, r15
    r8 = v2906;

    // 0x18224b1df: sub rsi, r9
    rsi = t4;

    // 0x18224b1ec: add r10, rsi
    r10 = t5;

    // 0x18224b1ef: mov rsi, qword ptr [r8 + rcx]
    rsi = v3209;

    // 0x18224b1fa: add r9, rcx
    r9 = t6;

    // 0x18224b201: add r9, r10
    r9 = v3702;

    // 0x18224b243: sub rcx, rsi
    rcx = v3762;

    // 0x18224b257: add rdi, rsi
    rdi = v3770;

    // 0x18224b264: mov r8, rax
    r8 = v3724;

    // 0x18224b267: xor r8, rsi
    r8 = v3804;

    // 0x18224b26e: mov rcx, r8
    rcx = v3815;

    // 0x18224b275: mov r9, r8
    r9 = v3815;

    // 0x18224b28c: mov r11, rax
    r11 = v3724;

    // 0x18224b28f: xor r11, r10
    r11 = v3851;

    // 0x18224b296: mov rcx, r11
    rcx = v3862;

    // 0x18224b29d: mov r8, r11
    r8 = v3862;

    // 0x18224b2bf: mov r11, rax
    r11 = v3724;

    // 0x18224b2c2: xor r11, r10
    r11 = v3913;

    // 0x18224b2c9: mov rcx, r11
    rcx = v3924;

    // 0x18224b2d0: mov r14, r11
    r14 = v3924;

    // 0x18224b2ee: lea r9, [rdi + rbp]
    r9 = v2782;

    // 0x18224b31f: mov r11, rax
    r11 = v3724;

    // 0x18224b329: xor r11, r10
    r11 = v4022;

    // 0x18224b330: mov rcx, r11
    rcx = v4044;

    // 0x18224b337: mov r14, r11
    r14 = v4044;

    // 0x18224b371: xor rax, r10
    rax = v4121;

    // 0x18224b378: mov rcx, rax
    rcx = v4130;

    // 0x18224b37f: mov rbx, rax
    rbx = v4130;

    // 0x18224b3bc: mov r9, rax
    r9 = v4194;

    // 0x18224b3bf: xor r9, rdi
    r9 = v4207;

    // 0x18224b3c6: mov rcx, r9
    rcx = v4218;

    // 0x18224b3cd: mov r8, r9
    r8 = v4218;

    // 0x18224b3e8: mov r10, rax
    r10 = v4194;

    // 0x18224b3eb: xor r10, r9
    r10 = v4258;

    // 0x18224b3f2: mov rcx, r10
    rcx = v4269;

    // 0x18224b3f9: mov rdi, r10
    rdi = v4269;

    // 0x18224b41a: mov r14, rcx
    r14 = v4318;

    // 0x18224b42e: mov r9, rax
    r9 = v4194;

    // 0x18224b431: mov r11, rax
    r11 = v4194;

    // 0x18224b434: xor r9, r8
    r9 = v4338;

    // 0x18224b43b: mov rcx, r9
    rcx = v4351;

    // 0x18224b442: mov r10, r9
    r10 = v4351;

    // 0x18224b490: sub r8, rsi
    r8 = v4462;

    // 0x18224b497: mov rcx, r14
    rcx = v4325;

    // 0x18224b4aa: mov rax, r11
    rax = v4342;

    // 0x18224b4b4: mov r10, r11
    r10 = v4342;

    // 0x18224b4b7: xor r10, r9
    r10 = v4487;

    // 0x18224b4be: mov rcx, r10
    rcx = v4511;

    // 0x18224b4c5: mov r11, r10
    r11 = v4511;

    // 0x18224b4f5: mov rbx, rcx
    rbx = v4592;

    // 0x18224b502: mov r10, rax
    r10 = v4489;

    // 0x18224b505: xor r10, r9
    r10 = v4596;

    // 0x18224b50c: mov rcx, r10
    rcx = v4607;

    // 0x18224b513: mov r11, r10
    r11 = v4607;

    // 0x18224b531: add r8, rsi
    r8 = v4438;

    // 0x18224b534: sub r11, r8
    r11 = v4667;

    // 0x18224b548: add r10, r8
    r10 = v4674;

    // 0x18224b555: mov r11, qword ptr [rbp - 0x10]
    r11 = v2807;

    // 0x18224b559: mov rsi, r11
    rsi = v4714;

    // 0x18224b563: mov rcx, rsi
    rcx = v4725;

    // 0x18224b56a: mov rax, rsi
    rax = v4725;

    // 0x18224b581: mov r9, r11
    r9 = v4714;

    // 0x18224b58b: mov rcx, r9
    rcx = v4772;

    // 0x18224b592: mov rsi, r9
    rsi = v4772;

    // 0x18224b5b4: mov r8, r11
    r8 = v4714;

    // 0x18224b5be: mov rcx, r8
    rcx = v4834;

    // 0x18224b5c5: mov r9, r8
    r9 = v4834;

    // 0x18224b600: mov r8, r11
    r8 = v4714;

    // 0x18224b603: mov r14, r11
    r14 = v4714;

    // 0x18224b60d: mov rcx, r8
    rcx = v4919;

    // 0x18224b614: mov r9, r8
    r9 = v4919;

    // 0x18224b645: sub rbx, r10
    rbx = v4984;

    // 0x18224b665: mov r11, rax
    r11 = v5022;

    // 0x18224b672: mov rdi, r14
    rdi = v4910;

    // 0x18224b67c: mov rcx, rdi
    rcx = v5042;

    // 0x18224b683: mov rax, rdi
    rax = v5042;

    // 0x18224b697: sub rax, r10
    rax = v5082;

    // 0x18224b69a: sub rax, rbx
    rax = v5089;

    // 0x18224b6a7: mov r12, qword ptr [rbp - 0x40]
    r12 = v3014;

    // 0x18224b6ab: mov rdi, r12
    rdi = v5107;

    // 0x18224b6ae: xor rdi, rdx
    rdi = v5105;

    // 0x18224b6b5: mov rcx, rdi
    rcx = v5118;

    // 0x18224b6bc: mov rsi, rdi
    rsi = v5118;

    // 0x18224b6c3: shr rsi, cl
    rsi = v5133;

    // 0x18224b6e4: mov rdx, r12
    rdx = v5107;

    // 0x18224b6e7: xor rdx, rax
    rdx = v5168;

    // 0x18224b6ee: mov rcx, rdx
    rcx = v5179;

    // 0x18224b6f5: mov rdi, rdx
    rdi = v5179;

    // 0x18224b713: mov rdx, r12
    rdx = v5107;

    // 0x18224b716: xor rdx, rax
    rdx = v5226;

    // 0x18224b71d: mov rcx, rdx
    rcx = v5237;

    // 0x18224b724: mov r8, rdx
    r8 = v5237;

    // 0x18224b764: mov r14, qword ptr [rbp - 0x18]
    r14 = v3487;

    // 0x18224b76f: add r8, r10
    r8 = v4704;

    // 0x18224b77c: sub rax, r8
    rax = v5347;

    // 0x18224b79e: mov r15, r12
    r15 = v5107;

    // 0x18224b7a1: xor r15, r11
    r15 = v5390;

    // 0x18224b7a8: mov rcx, r15
    rcx = v5401;

    // 0x18224b7af: mov r14, r15
    r14 = v5401;

    // 0x18224b7d7: mov r15, r11
    r15 = v5465;

    // 0x18224b7e4: mov r11, r12
    r11 = v5107;

    // 0x18224b7e7: xor r11, r14
    r11 = v5469;

    // 0x18224b7ee: mov rcx, r11
    rcx = v5480;

    // 0x18224b7f5: mov r12, r11
    r12 = v5480;

    // 0x18224b813: mov rcx, r12
    rcx = v5529;

    // 0x18224b816: sub rcx, r10
    rcx = v5547;

    // 0x18224b819: sub rcx, rbx
    rcx = v5549;

    // 0x18224b81c: sub rcx, r9
    rcx = v5557;

    // 0x18224b81f: sub rcx, rax
    rcx = v5565;

    // 0x18224b82f: add r8, qword ptr [rbp - 0x58]
    r8 = v2792;

    // 0x18224b833: add r8, rax
    r8 = v5591;

    // 0x18224b847: add rax, rdx
    rax = v5609;

    // 0x18224b84a: mov r10, rax
    r10 = v5621;

    // 0x18224b85e: mov r11, r13
    r11 = v2848;

    // 0x18224b868: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2964;

    // 0x18224b876: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2805;

    // 0x18224b87d: sub rax, rdx
    rax = t7;

    // 0x18224b88a: add rcx, rax
    rcx = t8;

    // 0x18224b88d: mov rax, r15
    rax = v5511;

    // 0x18224b894: mov r14, qword ptr [rbp - 0x60]
    r14 = v5357;

    // 0x18224b898: or rax, r14
    rax = v5718;

    // 0x18224b89f: mov rdi, rax
    rdi = v5720;

    // 0x18224b8a6: add rcx, rdx
    rcx = v5685;

    // 0x18224b8a9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4574;

    // 0x18224b8bd: mov r8, qword ptr [rbp - 0x20]
    r8 = v2833;

    // 0x18224b8c1: mov r12, qword ptr [rbp - 0x10]
    r12 = v2807;

    // 0x18224b8c5: sub r8, r12
    r8 = t9;

    // 0x18224b8d4: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x18224b8e0: setne cl
    rcx = t10;

    // 0x18224b8f2: or cl, bl
    rcx = t10;

    // 0x18224b8fc: mov rdx, r8
    rdx = v5774;

    // 0x18224b903: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2925;

    // 0x18224b90a: sub rsi, r12
    rsi = t11;

    // 0x18224b90d: lea rcx, [rax + r12]
    rcx = v5772;

    // 0x18224b911: sub rsi, rax
    rsi = v5880;

    // 0x18224b914: sub rdx, rax
    rdx = v5872;

    // 0x18224b917: mov rax, rdx
    rax = v5898;

    // 0x18224b91e: mov r12, r14
    r12 = v5718;

    // 0x18224b921: add rcx, rsi
    rcx = v5888;

    // 0x18224b924: sub rax, rsi
    rax = v5906;

    // 0x18224b92b: add rax, rcx
    rax = v5914;

    // 0x18224b94f: mov rax, r10
    rax = v5972;

    // 0x18224b952: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2846;

    // 0x18224b956: sub rax, rcx
    rax = t12;

    // 0x18224b95d: add rax, rcx
    rax = v5982;

    // 0x18224b96e: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4420;

    // 0x18224b983: add rcx, rdx
    rcx = v6023;

    // 0x18224b986: mov rax, qword ptr [rbp - 0xb0]
    rax = v4444;

    // 0x18224b995: sub rdx, rcx
    rdx = v6019;

    // 0x18224b9a2: add rcx, rdx
    rcx = v6058;

    // 0x18224b9a5: mov r9, qword ptr [rbp - 0x48]
    r9 = v4638;

    // 0x18224b9b1: sub rdx, rcx
    rdx = v6050;

    // 0x18224b9be: add rdi, rdx
    rdi = v6093;

    // 0x18224b9c1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4994;

    // 0x18224b9d0: or rcx, rax
    rcx = v6033;

    // 0x18224b9d3: mov r13, qword ptr [rbp - 0x108]
    r13 = v2912;

    // 0x18224b9da: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3724;

    // 0x18224b9e1: sub r13, rsi
    r13 = v6127;

    // 0x18224b9e4: mov r11, r8
    r11 = v6017;

    // 0x18224b9ef: mov rax, qword ptr [rbp - 0x110]
    rax = v2938;

    // 0x18224b9f6: sub rax, r14
    rax = v6147;

    // 0x18224b9f9: or r9, rcx
    r9 = v6120;

    // 0x18224ba00: sub r13, r11
    r13 = v6131;

    // 0x18224ba03: sub r13, rax
    r13 = v6168;

    // 0x18224ba06: sub r10, rsi
    r10 = v5972;

    // 0x18224ba09: sub r10, r11
    r10 = v6184;

    // 0x18224ba0c: add r14, rax
    r14 = v6164;

    // 0x18224ba0f: sub r10, rax
    r10 = v6192;

    // 0x18224ba12: mov rbx, r13
    rbx = v6176;

    // 0x18224ba15: mov r11, r13
    r11 = v6176;

    // 0x18224ba18: mov r13, qword ptr [rbp - 0x38]
    r13 = v5029;

    // 0x18224ba20: add r14, r11
    r14 = v6222;

    // 0x18224ba23: sub r10, r11
    r10 = v6208;

    // 0x18224ba26: sub rbx, r11
    rbx = v6216;

    // 0x18224ba29: mov r15, r12
    r15 = v5912;

    // 0x18224ba30: add r14, r10
    r14 = v6252;

    // 0x18224ba33: sub rbx, r10
    rbx = v6242;

    // 0x18224ba36: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5511;

    // 0x18224ba3e: add rbx, r14
    rbx = v6256;

    // 0x18224ba41: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x18224ba4a: mov r14, qword ptr [rbp - 0x118]
    r14 = v2977;

    // 0x18224ba51: mov rax, qword ptr [rbp - 0xf8]
    rax = v3306;

    // 0x18224ba58: sub r14, rax
    r14 = t13;

    // 0x18224ba65: add r14, r10
    r14 = t14;

    // 0x18224ba68: mov r11, r8
    r11 = v6017;

    // 0x18224ba6f: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4342;

    // 0x18224ba79: sub rsi, r11
    rsi = v6329;

    // 0x18224ba7f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5666;

    // 0x18224ba8a: sub rbx, r11
    rbx = v6355;

    // 0x18224ba91: sub rbx, rsi
    rbx = v6367;

    // 0x18224ba94: sub r14, r10
    r14 = v6313;

    // 0x18224ba97: mov r11, r14
    r11 = v6385;

    // 0x18224ba9a: mov rsi, r13
    rsi = v6220;

    // 0x18224baa1: sub rbx, r11
    rbx = v6377;

    // 0x18224baa4: mov rax, rbx
    rax = v6401;

    // 0x18224bab4: mov rax, qword ptr [rbp - 0x100]
    rax = v3326;

    // 0x18224babb: add rax, r10
    rax = v6421;

    // 0x18224babe: sub r14, r11
    r14 = v6385;

    // 0x18224bac1: add rax, r11
    rax = v6423;

    // 0x18224bac4: mov r13, r15
    r13 = v6250;

    // 0x18224bacb: sub r14, rbx
    r14 = v6431;

    // 0x18224bace: add rax, rbx
    rax = v6439;

    // 0x18224bad5: mov r15, rdi
    r15 = v6272;

    // 0x18224bad8: add rax, r14
    rax = v6461;

    // 0x18224bae3: or rcx, rsi
    rcx = v6395;

    // 0x18224bae6: or rcx, qword ptr [rbp - 0x70]
    rcx = v5720;

    // 0x18224baea: or rcx, r8
    rcx = v6017;

    // 0x18224bafb: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2990;

    // 0x18224bb02: mov rax, qword ptr [rbp - 0xe8]
    rax = v3689;

    // 0x18224bb09: sub rbx, rax
    rbx = t15;

    // 0x18224bb10: add rax, r8
    rax = v6523;

    // 0x18224bb13: mov r11, qword ptr [rbp - 0x130]
    r11 = v2820;

    // 0x18224bb1a: sub r11, rax
    r11 = t16;

    // 0x18224bb21: add r8, r11
    r8 = v6555;

    // 0x18224bb24: sub rbx, r8
    rbx = v6525;

    // 0x18224bb27: mov r14, qword ptr [rbp - 0x128]
    r14 = v2951;

    // 0x18224bb2e: sub r14, rax
    r14 = t17;

    // 0x18224bb31: lea r9, [rax + r11]
    r9 = v6537;

    // 0x18224bb35: sub r14, r11
    r14 = v6577;

    // 0x18224bb38: mov r10, rbx
    r10 = v6567;

    // 0x18224bb3f: add r9, r10
    r9 = v6585;

    // 0x18224bb42: sub r14, r10
    r14 = v6587;

    // 0x18224bb45: sub rbx, r10
    rbx = v6567;

    // 0x18224bb4c: add r9, r14
    r9 = v6601;

    // 0x18224bb4f: sub rbx, r14
    rbx = v6617;

    // 0x18224bb56: add rbx, r9
    rbx = v6629;

    // 0x18224bb6f: mov r11, qword ptr [rbp - 0x40]
    r11 = v3014;

    // 0x18224bb83: or rcx, qword ptr [rbp - 0x48]
    rcx = v4638;

    // 0x18224bb98: add r10, rcx
    r10 = v6710;

    // 0x18224bbbd: mov r8, qword ptr [rbp - 0x20]
    r8 = v6105;

    // 0x18224bbc1: sub rdx, r8
    rdx = v6085;

    // 0x18224bbce: add rax, rdx
    rax = v6776;

    // 0x18224bbd5: sub rdx, rax
    rdx = v6768;

    // 0x18224bbe2: add r9, rdx
    r9 = v6798;

    // 0x18224bbe9: sub rdx, r9
    rdx = v6790;

    // 0x18224bbf6: add r10, rdx
    r10 = v6820;

    // 0x18224bbfd: add rdi, qword ptr [rbp - 0xf0]
    rdi = v3270;

    // 0x18224bc04: add rdi, qword ptr [rbp - 0x10]
    rdi = v6834;

    // 0x18224bc08: add rdi, qword ptr [rbp - 0x28]
    rdi = v6842;

    // 0x18224bc0c: add rdi, r8
    rdi = v6850;

    // 0x18224bc0f: add rdi, rax
    rdi = v6858;

    // 0x18224bc12: add rdi, r9
    rdi = v6866;

    // 0x18224bc15: add rdi, r10
    rdi = v6874;

    // 0x18224bc33: pop rbp
    rbp = v2057;

    // 0x18221afa7: mov rsp, r12
    rsp = v6286;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v5744;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v5934;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v5996;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6278;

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
    rcx = v6475;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6649;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6718;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6988;

    // 0x18005c632: mov rsi, rdx
    rsi = v6942;

    // 0x18005c639: mov rax, rsi
    rax = v7054;

    // 0x18005c640: mov rcx, rsi
    rcx = v7054;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7109;

    // 0x18005c697: mov rax, r11
    rax = v7139;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x870fb3dad91b051e;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t18;
    *(uint8_t*)0x7fff001fee4e = t19;
    *(uint8_t*)0x7fff001fee4d = t20;
    *(uint8_t*)0x7fff001fee4c = t21;
    *(uint8_t*)0x7fff001fee4b = t22;
    *(uint8_t*)0x7fff001fee4a = t23;
    *(uint8_t*)0x7fff001fee49 = t24;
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
    *(uint8_t*)0x7fff001fee6f = t25;
    *(uint8_t*)0x7fff001fee6e = t26;
    *(uint8_t*)0x7fff001fee6d = t27;
    *(uint8_t*)0x7fff001fee6c = t28;
    *(uint8_t*)0x7fff001fee6b = t29;
    *(uint8_t*)0x7fff001fee6a = t30;
    *(uint8_t*)0x7fff001fee69 = t31;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t32;
    *(uint8_t*)0x7fff001fee76 = t33;
    *(uint8_t*)0x7fff001fee75 = t34;
    *(uint8_t*)0x7fff001fee74 = t35;
    *(uint8_t*)0x7fff001fee73 = t36;
    *(uint8_t*)0x7fff001fee72 = t37;
    *(uint8_t*)0x7fff001fee71 = t38;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t39;
    *(uint8_t*)0x7fff001fee7e = t40;
    *(uint8_t*)0x7fff001fee7d = t41;
    *(uint8_t*)0x7fff001fee7c = t42;
    *(uint8_t*)0x7fff001fee7b = t43;
    *(uint8_t*)0x7fff001fee7a = t44;
    *(uint8_t*)0x7fff001fee79 = t45;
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
    *(uint8_t*)0x7fff001fee97 = t46;
    *(uint8_t*)0x7fff001fee96 = t47;
    *(uint8_t*)0x7fff001fee95 = t48;
    *(uint8_t*)0x7fff001fee94 = t49;
    *(uint8_t*)0x7fff001fee93 = t50;
    *(uint8_t*)0x7fff001fee92 = t51;
    *(uint8_t*)0x7fff001fee91 = t52;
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
    *(uint8_t*)0x7fff001feeaf = t53;
    *(uint8_t*)0x7fff001feeae = t54;
    *(uint8_t*)0x7fff001feead = t55;
    *(uint8_t*)0x7fff001feeac = t56;
    *(uint8_t*)0x7fff001feeab = t57;
    *(uint8_t*)0x7fff001feeaa = t58;
    *(uint8_t*)0x7fff001feea9 = t59;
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
    *(uint8_t*)0x7fff001fef1f = t60;
    *(uint8_t*)0x7fff001fef1e = t61;
    *(uint8_t*)0x7fff001fef1d = t62;
    *(uint8_t*)0x7fff001fef1c = t63;
    *(uint8_t*)0x7fff001fef1b = t64;
    *(uint8_t*)0x7fff001fef1a = t65;
    *(uint8_t*)0x7fff001fef19 = t66;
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
    *(uint8_t*)0x7fff001fef5f = t67;
    *(uint8_t*)0x7fff001fef5e = t68;
    *(uint8_t*)0x7fff001fef5d = t69;
    *(uint8_t*)0x7fff001fef5c = t70;
    *(uint8_t*)0x7fff001fef5b = t71;
    *(uint8_t*)0x7fff001fef5a = t72;
    *(uint8_t*)0x7fff001fef59 = t73;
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
    *(uint8_t*)0x7fff001fef77 = t74;
    *(uint8_t*)0x7fff001fef76 = t75;
    *(uint8_t*)0x7fff001fef75 = t76;
    *(uint8_t*)0x7fff001fef74 = t77;
    *(uint8_t*)0x7fff001fef73 = t78;
    *(uint8_t*)0x7fff001fef72 = t79;
    *(uint8_t*)0x7fff001fef71 = t80;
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
    *(uint8_t*)0x7fff001fefa7 = t81;
    *(uint8_t*)0x7fff001fefa6 = t82;
    *(uint8_t*)0x7fff001fefa5 = t83;
    *(uint8_t*)0x7fff001fefa4 = t84;
    *(uint8_t*)0x7fff001fefa3 = t85;
    *(uint8_t*)0x7fff001fefa2 = t86;
    *(uint8_t*)0x7fff001fefa1 = t87;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t88;
    *(uint8_t*)0x7fff001fefae = t89;
    *(uint8_t*)0x7fff001fefad = t90;
    *(uint8_t*)0x7fff001fefac = t91;
    *(uint8_t*)0x7fff001fefab = t92;
    *(uint8_t*)0x7fff001fefaa = t93;
    *(uint8_t*)0x7fff001fefa9 = t94;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t18;
    *(uint8_t*)0x7fff001fee26 = t19;
    *(uint8_t*)0x7fff001fee25 = t20;
    *(uint8_t*)0x7fff001fee24 = t21;
    *(uint8_t*)0x7fff001fee23 = t22;
    *(uint8_t*)0x7fff001fee22 = t23;
    *(uint8_t*)0x7fff001fee21 = t24;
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

    // 0x18222275b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822efa30: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822efa41: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18224aead: push rbp
    *(uint8_t*)0x7fff001fee37 = t74;
    *(uint8_t*)0x7fff001fee36 = t75;
    *(uint8_t*)0x7fff001fee35 = t76;
    *(uint8_t*)0x7fff001fee34 = t77;
    *(uint8_t*)0x7fff001fee33 = t78;
    *(uint8_t*)0x7fff001fee32 = t79;
    *(uint8_t*)0x7fff001fee31 = t80;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18224aebc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x89;
    *(uint8_t*)0x7fff001fedde = 0x7e;
    *(uint8_t*)0x7fff001feddd = 0xe0;
    *(uint8_t*)0x7fff001feddc = 0x51;
    *(uint8_t*)0x7fff001feddb = 0xa0;
    *(uint8_t*)0x7fff001fedda = 0xd;
    *(uint8_t*)0x7fff001fedd9 = 0xae;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18224aeca: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x18224aed3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t95;
    *(uint8_t*)0x7fff001fed06 = t96;
    *(uint8_t*)0x7fff001fed05 = t97;
    *(uint8_t*)0x7fff001fed04 = t98;
    *(uint8_t*)0x7fff001fed03 = t99;
    *(uint8_t*)0x7fff001fed02 = t100;
    *(uint8_t*)0x7fff001fed01 = t101;
    *(uint64_t*)0x7fff001fed00 = v2820;

    // 0x18224aedf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t102;
    *(uint8_t*)0x7fff001fee16 = t103;
    *(uint8_t*)0x7fff001fee15 = t104;
    *(uint8_t*)0x7fff001fee14 = t105;
    *(uint8_t*)0x7fff001fee13 = t106;
    *(uint8_t*)0x7fff001fee12 = t107;
    *(uint8_t*)0x7fff001fee11 = t108;
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x18224aefd: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t109;
    *(uint8_t*)0x7fff001fee0e = t110;
    *(uint8_t*)0x7fff001fee0d = t111;
    *(uint8_t*)0x7fff001fee0c = t112;
    *(uint8_t*)0x7fff001fee0b = t113;
    *(uint8_t*)0x7fff001fee0a = t114;
    *(uint8_t*)0x7fff001fee09 = t115;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x18224af0b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf3e4f76041fc2995;

    // 0x18224af0e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18224af1f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf3e4f76041fc2996;

    // 0x18224af34: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t116;
    *(uint8_t*)0x7fff001fed2e = t117;
    *(uint8_t*)0x7fff001fed2d = t118;
    *(uint8_t*)0x7fff001fed2c = t119;
    *(uint8_t*)0x7fff001fed2b = t120;
    *(uint8_t*)0x7fff001fed2a = t121;
    *(uint8_t*)0x7fff001fed29 = t122;
    *(uint64_t*)0x7fff001fed28 = v2912;

    // 0x18224af43: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t123;
    *(uint8_t*)0x7fff001fed56 = t124;
    *(uint8_t*)0x7fff001fed55 = t125;
    *(uint8_t*)0x7fff001fed54 = t126;
    *(uint8_t*)0x7fff001fed53 = t127;
    *(uint8_t*)0x7fff001fed52 = t128;
    *(uint8_t*)0x7fff001fed51 = t129;
    *(uint64_t*)0x7fff001fed50 = v2925;

    // 0x18224af52: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t130;
    *(uint8_t*)0x7fff001fed26 = t131;
    *(uint8_t*)0x7fff001fed25 = t132;
    *(uint8_t*)0x7fff001fed24 = t133;
    *(uint8_t*)0x7fff001fed23 = t134;
    *(uint8_t*)0x7fff001fed22 = t135;
    *(uint8_t*)0x7fff001fed21 = t136;
    *(uint64_t*)0x7fff001fed20 = v2938;

    // 0x18224af61: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t137;
    *(uint8_t*)0x7fff001fed0e = t138;
    *(uint8_t*)0x7fff001fed0d = t139;
    *(uint8_t*)0x7fff001fed0c = t140;
    *(uint8_t*)0x7fff001fed0b = t141;
    *(uint8_t*)0x7fff001fed0a = t142;
    *(uint8_t*)0x7fff001fed09 = t143;
    *(uint64_t*)0x7fff001fed08 = v2951;

    // 0x18224af70: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2964;

    // 0x18224af7f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t144;
    *(uint8_t*)0x7fff001fed1e = t145;
    *(uint8_t*)0x7fff001fed1d = t146;
    *(uint8_t*)0x7fff001fed1c = t147;
    *(uint8_t*)0x7fff001fed1b = t148;
    *(uint8_t*)0x7fff001fed1a = t149;
    *(uint8_t*)0x7fff001fed19 = t150;
    *(uint64_t*)0x7fff001fed18 = v2977;

    // 0x18224af8e: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t151;
    *(uint8_t*)0x7fff001fed16 = t152;
    *(uint8_t*)0x7fff001fed15 = t153;
    *(uint8_t*)0x7fff001fed14 = t154;
    *(uint8_t*)0x7fff001fed13 = t155;
    *(uint8_t*)0x7fff001fed12 = t156;
    *(uint8_t*)0x7fff001fed11 = t157;
    *(uint64_t*)0x7fff001fed10 = v2990;

    // 0x18224af95: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x18224afa1: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3014;

    // 0x18224afc3: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18224afda: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18224b029: mov qword ptr [rdx + rdi], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v3165;

    // 0x18224b04a: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t158;
    *(uint8_t*)0x7fff001fed66 = t159;
    *(uint8_t*)0x7fff001fed65 = t160;
    *(uint8_t*)0x7fff001fed64 = t161;
    *(uint8_t*)0x7fff001fed63 = t162;
    *(uint8_t*)0x7fff001fed62 = t163;
    *(uint8_t*)0x7fff001fed61 = t164;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x18224b058: mov qword ptr [rdx + r11], rdi
    *(uint8_t*)0x7 = 0xe8;
    *(uint8_t*)0x6 = 0x9e;
    *(uint8_t*)0x5 = 0x12;
    *(uint8_t*)0x4 = 0x19;
    *(uint8_t*)0x3 = 0xca;
    *(uint8_t*)0x2 = 0x38;
    *(uint8_t*)0x1 = 0xec;
    *(uint64_t*)0x0 = v3209;

    // 0x18224b096: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x88;
    *(uint8_t*)0x7fff001fed3e = 0x6a;
    *(uint8_t*)0x7fff001fed3d = 0x36;
    *(uint8_t*)0x7fff001fed3c = 0x11;
    *(uint8_t*)0x7fff001fed3b = 0x15;
    *(uint8_t*)0x7fff001fed3a = 0xa8;
    *(uint8_t*)0x7fff001fed39 = 0xe7;
    *(uint64_t*)0x7fff001fed38 = v3306;

    // 0x18224b0aa: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xfd;
    *(uint8_t*)0x7fff001fed32 = 0x9e;
    *(uint8_t*)0x7fff001fed31 = 0x5c;
    *(uint64_t*)0x7fff001fed30 = v3326;

    // 0x18224b0bb: mov qword ptr [rdx + r8], rdi
    *(uint8_t*)0x1821d3737 = 0x0;
    *(uint8_t*)0x1821d3736 = 0x0;
    *(uint8_t*)0x1821d3735 = 0x0;
    *(uint8_t*)0x1821d3734 = 0x0;
    *(uint8_t*)0x1821d3733 = 0xfd;
    *(uint8_t*)0x1821d3732 = 0x9e;
    *(uint8_t*)0x1821d3731 = 0x5c;
    *(uint64_t*)0x1821d3730 = v3326;

    // 0x18224b0f7: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe84d0ac9c856b5d7;

    // 0x18224b0fa: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18224b10b: cmp r13, r9
    *(bytes<0>*)<sym> = 0xe84d0ac9c856b5d8;

    // 0x18224b142: cmp r13, r8
    *(bytes<0>*)<sym> = 0xb54c91c6fbfd8a4c;

    // 0x18224b168: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xbd;
    *(uint64_t*)0x7fff001fed40 = v3270;

    // 0x18224b179: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3487;

    // 0x18224b1be: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x1821d373f = 0x0;
    *(uint8_t*)0x1821d373e = 0x0;
    *(uint8_t*)0x1821d373d = 0x0;
    *(uint8_t*)0x1821d373c = 0x0;
    *(uint8_t*)0x1821d373b = 0x79;
    *(uint8_t*)0x1821d373a = 0x17;
    *(uint8_t*)0x1821d3739 = 0x59;
    *(uint64_t*)0x1821d3738 = v3617;

    // 0x18224b1f3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xe8;
    *(uint8_t*)0x7fff001fed4e = 0x9e;
    *(uint8_t*)0x7fff001fed4d = 0x12;
    *(uint8_t*)0x7fff001fed4c = 0x19;
    *(uint8_t*)0x7fff001fed4b = 0xca;
    *(uint8_t*)0x7fff001fed4a = 0x38;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v3689;

    // 0x18224b30f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbecdc704d861bb;

    // 0x18224b322: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3724;

    // 0x18224b355: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x41e1286940f34ed7;

    // 0x18224b364: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18224b3a0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x204cd99fbcfa2f2f;

    // 0x18224b3ae: mov dword ptr [rbp - 0x2c], r8d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x18224b41d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb0;
    *(uint8_t*)0x7fff001fed96 = 0x96;
    *(uint8_t*)0x7fff001fed95 = 0xa0;
    *(uint8_t*)0x7fff001fed94 = 0xbb;
    *(uint8_t*)0x7fff001fed93 = 0x37;
    *(uint8_t*)0x7fff001fed92 = 0x3d;
    *(uint8_t*)0x7fff001fed91 = 0x78;
    *(uint64_t*)0x7fff001fed90 = v4318;

    // 0x18224b463: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x3d;
    *(uint8_t*)0x7fff001fed9e = 0xcf;
    *(uint8_t*)0x7fff001fed9d = 0x88;
    *(uint8_t*)0x7fff001fed9c = 0xef;
    *(uint8_t*)0x7fff001fed9b = 0x49;
    *(uint8_t*)0x7fff001fed9a = 0xdd;
    *(uint8_t*)0x7fff001fed99 = 0x8d;
    *(uint64_t*)0x7fff001fed98 = v4400;

    // 0x18224b46e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4420;

    // 0x18224b47f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4444;

    // 0x18224b4ad: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4342;

    // 0x18224b4eb: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xbf;
    *(uint8_t*)0x7fff001fedae = 0xb;
    *(uint8_t*)0x7fff001fedad = 0x71;
    *(uint8_t*)0x7fff001fedac = 0x2a;
    *(uint8_t*)0x7fff001fedab = 0xa8;
    *(uint8_t*)0x7fff001fedaa = 0x35;
    *(uint8_t*)0x7fff001feda9 = 0x5;
    *(uint64_t*)0x7fff001feda8 = v4574;

    // 0x18224b523: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4638;

    // 0x18224b64c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4994;

    // 0x18224b752: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5029;

    // 0x18224b783: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5357;

    // 0x18224b7d0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1be4f2a9a68dbe95;

    // 0x18224b80f: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x75;
    *(uint8_t*)0x7fff001fee1e = 0x1f;
    *(uint8_t*)0x7fff001fee1d = 0x40;
    *(uint8_t*)0x7fff001fee1c = 0x70;
    *(uint8_t*)0x7fff001fee1b = 0x4e;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x1;
    *(uint64_t*)0x7fff001fee18 = v5529;

    // 0x18224b84d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xe4;
    *(uint8_t*)0x7fff001feda6 = 0x18;
    *(uint8_t*)0x7fff001feda5 = 0x4f;
    *(uint8_t*)0x7fff001feda4 = 0x33;
    *(uint8_t*)0x7fff001feda3 = 0x8f;
    *(uint8_t*)0x7fff001feda2 = 0xd7;
    *(uint8_t*)0x7fff001feda1 = 0xa6;
    *(uint64_t*)0x7fff001feda0 = v5621;

    // 0x18224b861: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x4f;
    *(uint8_t*)0x7fff001fedb6 = 0x84;
    *(uint8_t*)0x7fff001fedb5 = 0x23;
    *(uint8_t*)0x7fff001fedb4 = 0x1f;
    *(uint8_t*)0x7fff001fedb3 = 0xbe;
    *(uint8_t*)0x7fff001fedb2 = 0xfb;
    *(uint8_t*)0x7fff001fedb1 = 0x2;
    *(uint64_t*)0x7fff001fedb0 = v2848;

    // 0x18224b872: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xd7;
    *(uint8_t*)0x7fff001fedbe = 0xd7;
    *(uint8_t*)0x7fff001fedbd = 0xa0;
    *(uint8_t*)0x7fff001fedbc = 0xf7;
    *(uint8_t*)0x7fff001fedbb = 0xd1;
    *(uint8_t*)0x7fff001fedba = 0xa7;
    *(uint8_t*)0x7fff001fedb9 = 0xad;
    *(uint64_t*)0x7fff001fedb8 = v5666;

    // 0x18224b890: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5511;

    // 0x18224b8a2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5720;

    // 0x18224b8d8: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = 0xe4;
    *(uint8_t*)0x7fff001fee46 = 0x18;
    *(uint8_t*)0x7fff001fee45 = 0x4f;
    *(uint8_t*)0x7fff001fee44 = 0x33;
    *(uint8_t*)0x7fff001fee43 = 0x8f;
    *(uint8_t*)0x7fff001fee42 = 0xd7;
    *(uint8_t*)0x7fff001fee41 = 0xa6;
    *(uint64_t*)0x7fff001fee40 = v5629;

    // 0x18224b8dc: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
    *(uint64_t*)0x7fff001fee48 = v5744;

    // 0x18224b92e: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v5934;

    // 0x18224b960: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
    *(uint64_t*)0x7fff001fee90 = v5996;

    // 0x18224b991: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6035;

    // 0x18224b9ad: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6070;

    // 0x18224b9cc: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6105;

    // 0x18224ba45: mov qword ptr [r12 + 0x68], rbx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6278;

    // 0x18224badb: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xfd;
    *(uint8_t*)0x7fff001fefa2 = 0x9e;
    *(uint8_t*)0x7fff001fefa1 = 0x5c;
    *(uint64_t*)0x7fff001fefa0 = v6475;

    // 0x18224bb59: mov qword ptr [r12 + 0x168], rbx
    *(uint8_t*)0x7fff001fefaf = 0xe8;
    *(uint8_t*)0x7fff001fefae = 0x9e;
    *(uint8_t*)0x7fff001fefad = 0x12;
    *(uint8_t*)0x7fff001fefac = 0x19;
    *(uint8_t*)0x7fff001fefab = 0xca;
    *(uint8_t*)0x7fff001fefaa = 0x38;
    *(uint8_t*)0x7fff001fefa9 = 0xec;
    *(uint64_t*)0x7fff001fefa8 = v6649;

    // 0x18224bb9b: mov qword ptr [r12 + 0x188], r10
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v6718;

    // 0x18224bbb5: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xb3;
    *(uint8_t*)0x7fff001fefde = 0x7f;
    *(uint8_t*)0x7fff001fefdd = 0xaf;
    *(uint8_t*)0x7fff001fefdc = 0x24;
    *(uint8_t*)0x7fff001fefdb = 0x6f;
    *(uint8_t*)0x7fff001fefda = 0x45;
    *(uint8_t*)0x7fff001fefd9 = 0x68;
    *(uint64_t*)0x7fff001fefd8 = v6747;

    // 0x18221afaa: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x18221afaf;

    // 0x18221afb7: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x18221afbc;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t179;
    *(uint8_t*)0x7fff001feff6 = t180;
    *(uint8_t*)0x7fff001feff5 = t181;
    *(uint8_t*)0x7fff001feff4 = t182;
    *(uint8_t*)0x7fff001feff3 = t183;
    *(uint8_t*)0x7fff001feff2 = t184;
    *(uint8_t*)0x7fff001feff1 = t185;
    *(uint64_t*)0x7fff001feff0 = v6978;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t186;
    *(uint8_t*)0x7fff001fefee = t187;
    *(uint8_t*)0x7fff001fefed = t188;
    *(uint8_t*)0x7fff001fefec = t189;
    *(uint8_t*)0x7fff001fefeb = t190;
    *(uint8_t*)0x7fff001fefea = t191;
    *(uint8_t*)0x7fff001fefe9 = t192;
    *(uint64_t*)0x7fff001fefe8 = v6968;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t193;
    *(uint8_t*)0x7fff001fefe6 = t194;
    *(uint8_t*)0x7fff001fefe5 = t195;
    *(uint8_t*)0x7fff001fefe4 = t196;
    *(uint8_t*)0x7fff001fefe3 = t197;
    *(uint8_t*)0x7fff001fefe2 = t198;
    *(uint8_t*)0x7fff001fefe1 = t199;
    *(uint64_t*)0x7fff001fefe0 = v6934;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6990;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x88080018c0184415;
```
