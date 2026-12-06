# Devirtualized pseudocode — chain bdll_1803f5012

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f5012` |
| seed | `0x4859eea04f5273d3` |
| insns_emulated | `4000` |
| expected_insns | `12878` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18044b6db` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3412 |
| raw mem_writes | 3234 |
| stmts after lifting | 6646 |
| constant-only writes before fold | 5592 |
| constant-only writes after fold  | 5592 |
| byte-stores coalesced | 299 |
| stmts killed by DCE | 3299 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x83cee035b5aed0b9
   rcx = 0x20f3b80d
   rdx = 0x96f0a91907f0c58e
   r12 = 0xe2
   r13 = 0x0
   rsp = 0x7fff001fe630
   rip = 0x18044b6e2
```

## CSE common sub-expressions

```
    t1 = extract<63:56>(v2059)
    t2 = extract<55:48>(v2059)
    t3 = extract<47:40>(v2059)
    t4 = extract<39:32>(v2059)
    t5 = extract<31:24>(v2059)
    t6 = extract<23:16>(v2059)
    t7 = extract<15:8>(v2059)
    t8 = extract<63:56>(v2050)
    t9 = extract<55:48>(v2050)
   t10 = extract<47:40>(v2050)
   t11 = extract<39:32>(v2050)
   t12 = extract<31:24>(v2050)
   t13 = extract<23:16>(v2050)
   t14 = extract<15:8>(v2050)
   t15 = extract<63:56>(v2056)
   t16 = extract<55:48>(v2056)
   t17 = extract<47:40>(v2056)
   t18 = extract<39:32>(v2056)
   t19 = extract<31:24>(v2056)
   t20 = extract<23:16>(v2056)
   t21 = extract<15:8>(v2056)
   t22 = extract<63:56>(v2048)
   t23 = extract<55:48>(v2048)
   t24 = extract<47:40>(v2048)
   t25 = extract<39:32>(v2048)
   t26 = extract<31:24>(v2048)
   t27 = extract<23:16>(v2048)
   t28 = extract<15:8>(v2048)
   t29 = extract<63:56>(v2049)
   t30 = extract<55:48>(v2049)
   t31 = extract<47:40>(v2049)
   t32 = extract<39:32>(v2049)
   t33 = extract<31:24>(v2049)
   t34 = extract<23:16>(v2049)
   t35 = extract<15:8>(v2049)
   t36 = extract<63:56>(v2055)
   t37 = extract<55:48>(v2055)
   t38 = extract<47:40>(v2055)
   t39 = extract<39:32>(v2055)
   t40 = extract<31:24>(v2055)
   t41 = extract<23:16>(v2055)
   t42 = extract<15:8>(v2055)
   t43 = extract<63:56>(v2054)
   t44 = extract<55:48>(v2054)
   t45 = extract<47:40>(v2054)
   t46 = extract<39:32>(v2054)
   t47 = extract<31:24>(v2054)
   t48 = extract<23:16>(v2054)
   t49 = extract<15:8>(v2054)
   t50 = extract<63:56>(v2051)
   t51 = extract<55:48>(v2051)
   t52 = extract<47:40>(v2051)
   t53 = extract<39:32>(v2051)
   t54 = extract<31:24>(v2051)
   t55 = extract<23:16>(v2051)
   t56 = extract<15:8>(v2051)
   t57 = extract<63:56>(v2247)
   t58 = extract<55:48>(v2247)
   t59 = extract<47:40>(v2247)
   t60 = extract<39:32>(v2247)
   t61 = extract<31:24>(v2247)
   t62 = extract<23:16>(v2247)
   t63 = extract<15:8>(v2247)
   t64 = extract<63:56>(v2058)
   t65 = extract<55:48>(v2058)
   t66 = extract<47:40>(v2058)
   t67 = extract<39:32>(v2058)
   t68 = extract<31:24>(v2058)
   t69 = extract<23:16>(v2058)
   t70 = extract<15:8>(v2058)
   t71 = extract<63:56>(v2053)
   t72 = extract<55:48>(v2053)
   t73 = extract<47:40>(v2053)
   t74 = extract<39:32>(v2053)
   t75 = extract<31:24>(v2053)
   t76 = extract<23:16>(v2053)
   t77 = extract<15:8>(v2053)
   t78 = extract<63:56>(v2057)
   t79 = extract<55:48>(v2057)
   t80 = extract<47:40>(v2057)
   t81 = extract<39:32>(v2057)
   t82 = extract<31:24>(v2057)
   t83 = extract<23:16>(v2057)
   t84 = extract<15:8>(v2057)
   t85 = extract<63:56>(v2805)
   t86 = extract<55:48>(v2805)
   t87 = extract<47:40>(v2805)
   t88 = extract<39:32>(v2805)
   t89 = extract<31:24>(v2805)
   t90 = extract<23:16>(v2805)
   t91 = extract<15:8>(v2805)
   t92 = extract<63:56>(v2968)
   t93 = extract<55:48>(v2968)
   t94 = extract<47:40>(v2968)
   t95 = extract<39:32>(v2968)
   t96 = extract<31:24>(v2968)
   t97 = extract<23:16>(v2968)
   t98 = extract<15:8>(v2968)
   t99 = extract<63:56>(v2981)
  t100 = extract<55:48>(v2981)
  t101 = extract<47:40>(v2981)
  t102 = extract<39:32>(v2981)
  t103 = extract<31:24>(v2981)
  t104 = extract<23:16>(v2981)
  t105 = extract<15:8>(v2981)
  t106 = extract<63:56>(v2994)
  t107 = extract<55:48>(v2994)
  t108 = extract<47:40>(v2994)
  t109 = extract<39:32>(v2994)
  t110 = extract<31:24>(v2994)
  t111 = extract<23:16>(v2994)
  t112 = extract<15:8>(v2994)
  t113 = extract<63:56>(v3007)
  t114 = extract<55:48>(v3007)
  t115 = extract<47:40>(v3007)
  t116 = extract<39:32>(v3007)
  t117 = extract<31:24>(v3007)
  t118 = extract<23:16>(v3007)
  t119 = extract<15:8>(v3007)
  t120 = extract<63:56>(v3022)
  t121 = extract<55:48>(v3022)
  t122 = extract<47:40>(v3022)
  t123 = extract<39:32>(v3022)
  t124 = extract<31:24>(v3022)
  t125 = extract<23:16>(v3022)
  t126 = extract<15:8>(v3022)
  t127 = extract<63:56>(v3035)
  t128 = extract<55:48>(v3035)
  t129 = extract<47:40>(v3035)
  t130 = extract<39:32>(v3035)
  t131 = extract<31:24>(v3035)
  t132 = extract<23:16>(v3035)
  t133 = extract<15:8>(v3035)
  t134 = extract<63:56>(v3061)
  t135 = extract<55:48>(v3061)
  t136 = extract<47:40>(v3061)
  t137 = extract<39:32>(v3061)
  t138 = extract<31:24>(v3061)
  t139 = extract<23:16>(v3061)
  t140 = extract<15:8>(v3061)
  t141 = extract<63:56>(v3074)
  t142 = extract<55:48>(v3074)
  t143 = extract<47:40>(v3074)
  t144 = extract<39:32>(v3074)
  t145 = extract<31:24>(v3074)
  t146 = extract<23:16>(v3074)
  t147 = extract<15:8>(v3074)
  t148 = extract<63:56>(v3126)
  t149 = extract<55:48>(v3126)
  t150 = extract<47:40>(v3126)
  t151 = extract<39:32>(v3126)
  t152 = extract<31:24>(v3126)
  t153 = extract<23:16>(v3126)
  t154 = extract<15:8>(v3126)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18110c918: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180447c4e: mov rbp, rsp
    rbp = v2770;

    // 0x180447c51: sub rsp, 0x800
    rsp = 0x7fff001fe630;

    // 0x180447c58: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180447c63: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180447c7b: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x180447c80: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180447cbc: mov r11, rsi
    r11 = v2875;

    // 0x180447cc6: mov rdx, r14
    rdx = v2879;

    // 0x180447ccc: mov rcx, rdx
    rcx = v2883;

    // 0x180447ccf: mov r9, rdx
    r9 = v2883;

    // 0x180447cf5: imul rdx, rsi
    rdx = v2916;

    // 0x180447d06: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180447d12: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180447d1e: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180447d2d: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180447d3c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180447d44: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180447d53: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180447d71: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180447d80: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180447dad: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180447dbc: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180447e17: mov rdx, r14
    rdx = v3191;

    // 0x180447e2a: imul rsi, r11
    rsi = v3211;

    // 0x180447e50: mov rdx, r14
    rdx = v3191;

    // 0x180447e63: imul rsi, r11
    rsi = v3281;

    // 0x180447e6a: mov r10, rdi
    r10 = v3020;

    // 0x180447e9d: mov rdx, r9
    rdx = v2893;

    // 0x180447eb4: imul rsi, r11
    rsi = v3369;

    // 0x180447ecb: mov rax, r8
    rax = v2833;

    // 0x180447ece: mov rdx, r14
    rdx = v3191;

    // 0x180447ee5: imul rdx, r11
    rdx = v3431;

    // 0x180447f1f: mov rcx, rdi
    rcx = v3496;

    // 0x180447f26: mov r8, rcx
    r8 = v3511;

    // 0x180447f30: mov rcx, rdi
    rcx = v3496;

    // 0x180447f53: mov rdx, rdi
    rdx = v3496;

    // 0x180447f77: mov rdx, r10
    rdx = v3628;

    // 0x180447f8c: mov rcx, r10
    rcx = v3628;

    // 0x180447f9e: or rdi, rcx
    rdi = v3686;

    // 0x180447fa1: mov rcx, r10
    rcx = v3628;

    // 0x180447fc0: or rdi, rcx
    rdi = v3720;

    // 0x180447fdd: or rdi, rcx
    rdi = v3745;

    // 0x180447fea: mov r9, rdi
    r9 = v3761;

    // 0x180447fed: xor r9, r8
    r9 = v3768;

    // 0x180447ff7: mov rbx, rax
    rbx = v3417;

    // 0x180448006: mov rdx, r9
    rdx = v3779;

    // 0x18044801d: mov rax, qword ptr [rbp - 0x70]
    rax = v3020;

    // 0x18044802b: mov r11, r9
    r11 = v3779;

    // 0x18044805b: mov r9, rdi
    r9 = v3761;

    // 0x18044805e: xor rdi, rsi
    rdi = v3912;

    // 0x180448065: mov rdx, rdi
    rdx = v3923;

    // 0x180448072: mov r8, rdi
    r8 = v3923;

    // 0x1804480b0: imul r14, qword ptr [rbp - 8]
    r14 = v4012;

    // 0x1804480c5: mov rax, rcx
    rax = v4034;

    // 0x1804480cf: mov rcx, r10
    rcx = v3628;

    // 0x1804480dd: mov rcx, r10
    rcx = v3628;

    // 0x180448112: mov rdi, r9
    rdi = v3914;

    // 0x180448115: mov r15, r9
    r15 = v3914;

    // 0x18044811f: xor rdi, rsi
    rdi = v4130;

    // 0x180448126: mov rdx, rdi
    rdx = v4154;

    // 0x180448133: mov r8, rdi
    r8 = v4154;

    // 0x18044813f: xor r8, rdi
    r8 = v4154;

    // 0x180448175: mov rdi, r15
    rdi = v4134;

    // 0x180448178: xor rdi, rsi
    rdi = v4248;

    // 0x18044817f: mov rdx, rdi
    rdx = v4259;

    // 0x180448188: mov r8, rdi
    r8 = v4259;

    // 0x180448194: xor r8, rdi
    r8 = v4259;

    // 0x1804481cd: mov rcx, r10
    rcx = v3628;

    // 0x1804481db: mov rax, r10
    rax = v3628;

    // 0x180448209: mov rax, qword ptr [rbp - 0x60]
    rax = v3496;

    // 0x180448246: mov rax, r12
    rax = v4519;

    // 0x180448252: mov rsi, r13
    rsi = v4530;

    // 0x180448261: mov rax, rcx
    rax = v4551;

    // 0x180448264: mov rdi, rcx
    rdi = v4551;

    // 0x180448272: or r11, rax
    r11 = v4568;

    // 0x180448285: mov rax, r12
    rax = v4519;

    // 0x180448291: mov rcx, r13
    rcx = v4530;

    // 0x1804482d0: or r11, rdi
    r11 = v4702;

    // 0x1804482db: mov rdi, r12
    rdi = v4519;

    // 0x1804482e2: mov r9, r13
    r9 = v4530;

    // 0x180448333: or r11, rax
    r11 = v4865;

    // 0x180448344: mov rsi, rcx
    rsi = v4892;

    // 0x18044834a: mov rax, rcx
    rax = v4904;

    // 0x18044834d: mov r9, rcx
    r9 = v4904;

    // 0x180448361: or r11, rax
    r11 = v4910;

    // 0x18044836c: mov r8, rsi
    r8 = v4902;

    // 0x18044837f: mov r10, rdx
    r10 = v4888;

    // 0x18044839d: mov rsi, r8
    rsi = v4944;

    // 0x180448467: mov rax, rcx
    rax = v5344;

    // 0x18044846a: mov r9, rcx
    r9 = v5344;

    // 0x180448485: or r11, rax
    r11 = v5370;

    // 0x180448496: mov r15, r12
    r15 = v4519;

    // 0x1804484d5: or r11, r9
    r11 = v5497;

    // 0x18044852e: or r11, rax
    r11 = v5663;

    // 0x180448531: mov rax, rsi
    rax = v5019;

    // 0x180448538: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4888;

    // 0x18044853c: mov rdx, rdi
    rdx = v5686;

    // 0x180448548: mov rax, rcx
    rax = v5705;

    // 0x18044854b: mov r9, rcx
    r9 = v5705;

    // 0x180448566: or r11, rax
    r11 = v5731;

    // 0x180448569: mov rax, r13
    rax = v4530;

    // 0x180448577: mov rax, r12
    rax = v4519;

    // 0x18044858a: mov rax, r13
    rax = v4530;

    // 0x18044858d: mov r14, r13
    r14 = v4530;

    // 0x18044859f: mov rcx, rsi
    rcx = v5019;

    // 0x1804485ad: mov rax, r12
    rax = v4519;

    // 0x1804485b0: mov r13, r12
    r13 = v4519;

    // 0x1804485bb: mov rax, rdi
    rax = v5686;

    // 0x1804485ff: or r11, r10
    r11 = v5964;

    // 0x180448606: mov r8, r14
    r8 = v5802;

    // 0x180448618: mov r8, r12
    r8 = v4519;

    // 0x180448626: mov r14, rdi
    r14 = v5686;

    // 0x180448674: or r11, rax
    r11 = v6168;

    // 0x180448681: mov r10, r11
    r10 = v6175;

    // 0x180448684: mov r15, r11
    r15 = v6175;

    // 0x18044868e: mov rdx, r10
    rdx = v6195;

    // 0x18044869b: mov rax, r10
    rax = v6195;

    // 0x1804486b1: mov r14, r11
    r14 = v6175;

    // 0x1804486bb: mov rdx, r14
    rdx = v6241;

    // 0x1804486c4: xor rax, r10
    rax = v6195;

    // 0x1804486cb: mov r9, r14
    r9 = v6241;

    // 0x1804486e1: mov r11, r9
    r11 = v6292;

    // 0x18044870f: mov r9, r15
    r9 = v6186;

    // 0x180448719: mov rdx, r9
    rdx = v6355;

    // 0x180448722: mov r10, r9
    r10 = v6355;

    // 0x18044876d: mov r9, r15
    r9 = v6186;

    // 0x180448777: mov rdx, r9
    rdx = v6465;

    // 0x180448780: mov r10, r9
    r10 = v6465;

    // 0x1804487c6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3496;

    // 0x1804487d4: mov r8, rdx
    r8 = v6561;

    // 0x180448867: mov rdx, r8
    rdx = v6579;

    // 0x18044889d: mov r15, rdx
    r15 = v6845;

    // 0x180448942: mov r14, qword ptr [rbp - 0x48]
    r14 = v4530;

    // 0x18044896a: mov r15, r14
    r15 = v7198;

    // 0x180448a0d: mov r10, qword ptr [rbp - 0x98]
    r10 = v5019;

    // 0x180448a14: mov rax, r10
    rax = v7503;

    // 0x180448a1b: mov r14, rdi
    r14 = v5686;

    // 0x180448a1e: mov rdx, rdi
    rdx = v5686;

    // 0x180448a43: mov rax, rdi
    rax = v5686;

    // 0x180448a52: mov r11, r15
    r11 = v7248;

    // 0x180448a55: mov rax, r15
    rax = v7248;

    // 0x180448a66: mov rax, r13
    rax = v5855;

    // 0x180448a76: mov r9, r15
    r9 = v7248;

    // 0x180448a7e: mov rax, r15
    rax = v7248;

    // 0x180448a91: mov rsi, r13
    rsi = v5855;

    // 0x180448add: mov rcx, r10
    rcx = v7503;

    // 0x180448ae4: mov rdx, r11
    rdx = v7598;

    // 0x180448af2: mov rdx, r14
    rdx = v7514;

    // 0x180448af9: mov r12, r13
    r12 = v5855;

    // 0x180448b58: mov r9, r10
    r9 = v7503;

    // 0x180448b66: mov rax, rcx
    rax = v8024;

    // 0x180448b74: or r8, rax
    r8 = v8039;

    // 0x180448b77: mov r10, r13
    r10 = v5855;

    // 0x180448b86: mov rdi, r11
    rdi = v7598;

    // 0x180448c63: mov rax, r11
    rax = v7598;

    // 0x180448c6a: mov r13, r10
    r13 = v8053;

    // 0x180448c6d: mov rcx, r10
    rcx = v8053;

    // 0x180448c79: mov rax, rdx
    rax = v8465;

    // 0x180448c94: or r8, rax
    r8 = v8489;

    // 0x180448c9c: mov r12, r11
    r12 = v7598;

    // 0x180448ca3: mov rax, r10
    rax = v8053;

    // 0x180448ce4: or r8, rdx
    r8 = v8625;

    // 0x180448cea: mov rdx, r11
    rdx = v7598;

    // 0x180448d40: or r8, rax
    r8 = v8789;

    // 0x180448d43: mov rdi, r9
    rdi = v8005;

    // 0x180448d58: mov rax, rdx
    rax = v8833;

    // 0x180448d5b: mov r9, rdx
    r9 = v8833;

    // 0x180448d81: mov r10, rdi
    r10 = v8803;

    // 0x180448e2c: mov rax, qword ptr [rbp - 0x218]
    rax = v7602;

    // 0x180448e35: mov rdi, qword ptr [rbp - 0x220]
    rdi = v7629;

    // 0x180448e42: mov rax, rdx
    rax = v9176;

    // 0x180448e45: mov rsi, rdx
    rsi = v9176;

    // 0x180448e60: or r8, rax
    r8 = v9202;

    // 0x180448e69: mov r10, qword ptr [rbp - 0x210]
    r10 = v7666;

    // 0x180448e89: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7695;

    // 0x180448e98: mov r9, rsi
    r9 = v9276;

    // 0x180448eba: or r8, rsi
    r8 = v9326;

    // 0x180448f11: or r8, rax
    r8 = v9459;

    // 0x180448f1e: mov rdi, r8
    rdi = v9466;

    // 0x180448f21: mov r9, r8
    r9 = v9466;

    // 0x180448f2b: mov rdx, rdi
    rdx = v9486;

    // 0x180448f38: mov rax, rdi
    rax = v9486;

    // 0x180448f55: mov rdx, r8
    rdx = v9530;

    // 0x180448f65: mov rsi, r8
    rsi = v9530;

    // 0x180448f7b: mov r10, rsi
    r10 = v9581;

    // 0x180448fa2: mov rax, r9
    rax = v9477;

    // 0x180448fb3: mov rdx, rax
    rdx = v9644;

    // 0x180448fbc: mov rsi, rax
    rsi = v9644;

    // 0x180449007: mov rsi, r9
    rsi = v9477;

    // 0x180449011: mov rdx, rsi
    rdx = v9754;

    // 0x18044901a: mov rdi, rsi
    rdi = v9754;

    // 0x180449026: xor rdi, rsi
    rdi = v9754;

    // 0x18044906a: mov r9, qword ptr [rbp - 0x60]
    r9 = v3496;

    // 0x180449116: mov rsi, rcx
    rsi = v10157;

    // 0x1804491f8: mov rcx, r9
    rcx = v9866;

    // 0x180449293: mov r9, qword ptr [rbp - 0x78]
    r9 = v4888;

    // 0x18044929d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5019;

    // 0x1804492b1: mov r10, rcx
    r10 = v10818;

    // 0x1804492c9: mov r13, qword ptr [rbp - 0x58]
    r13 = v8053;

    // 0x1804492d3: mov r8, qword ptr [rbp - 0x48]
    r8 = v4530;

    // 0x1804492e7: mov rcx, r13
    rcx = v10858;

    // 0x1804492f2: mov rax, r8
    rax = v10869;

    // 0x1804492f5: mov r12, r8
    r12 = v10869;

    // 0x1804492fc: mov r8, rdx
    r8 = v10799;

    // 0x180449352: mov r13, qword ptr [rbp - 0x78]
    r13 = v4888;

    // 0x180449356: mov r14, r13
    r14 = v11072;

    // 0x18044935d: mov rsi, r12
    rsi = v10920;

    // 0x180449364: mov r12, rdx
    r12 = v10799;

    // 0x1804493b6: mov r15, r13
    r15 = v11072;

    // 0x1804493b9: mov r8, r13
    r8 = v11072;

    // 0x1804493c0: mov r13, rdx
    r13 = v10799;

    // 0x1804493c3: mov rbx, rdx
    rbx = v10799;

    // 0x1804493d1: mov r8, r9
    r8 = v11253;

    // 0x1804493d4: mov r10, r9
    r10 = v11253;

    // 0x1804493e2: or r11, r8
    r11 = v11216;

    // 0x1804493ea: mov r9, r15
    r9 = v11223;

    // 0x1804493ed: mov rdx, r15
    rdx = v11223;

    // 0x1804493f4: mov r8, r13
    r8 = v11234;

    // 0x180449437: or r11, r14
    r11 = v11397;

    // 0x180449445: mov r14, rdx
    r14 = v11301;

    // 0x18044944c: mov r12, r13
    r12 = v11234;

    // 0x1804494a1: or r11, r8
    r11 = v11563;

    // 0x1804494b1: mov rdi, r9
    rdi = v11589;

    // 0x1804494cc: or r11, rdi
    r11 = v11613;

    // 0x180449519: or r11, r9
    r11 = v11731;

    // 0x180449541: mov rax, qword ptr [rbp - 0x58]
    rax = v11054;

    // 0x180449564: or r11, rax
    r11 = v11866;

    // 0x180449567: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5747;

    // 0x18044956e: mov rax, qword ptr [rbp - 0xd0]
    rax = v5767;

    // 0x18044957b: mov rax, rcx
    rax = v11892;

    // 0x180449596: or r11, rax
    r11 = v11916;

    // 0x180449599: mov rax, rsi
    rax = v11880;

    // 0x1804495a2: mov rdx, rax
    rdx = v11940;

    // 0x1804495b3: mov r8, qword ptr [rbp - 0x130]
    r8 = v5815;

    // 0x1804495bd: mov r9, qword ptr [rbp - 0x68]
    r9 = v5857;

    // 0x1804495e4: or r11, rsi
    r11 = v12031;

    // 0x1804495e7: mov rsi, r8
    rsi = v11981;

    // 0x1804495f4: mov rdi, r9
    rdi = v11989;

    // 0x18044961e: mov rax, qword ptr [rbp - 0x138]
    rax = v6014;

    // 0x180449644: or r11, rax
    r11 = v12185;

    // 0x180449647: mov rax, r13
    rax = v11234;

    // 0x18044964e: mov r8, qword ptr [rbp - 0x78]
    r8 = v4888;

    // 0x180449652: mov rsi, r8
    rsi = v12208;

    // 0x18044965f: mov rax, rcx
    rax = v12227;

    // 0x180449662: mov rdi, rcx
    rdi = v12227;

    // 0x18044967d: or r11, rax
    r11 = v12253;

    // 0x180449687: mov rdx, r13
    rdx = v11234;

    // 0x18044968e: mov rax, r8
    rax = v12208;

    // 0x180449691: mov r9, r8
    r9 = v12208;

    // 0x1804496d2: or r11, rsi
    r11 = v12382;

    // 0x180449728: or r11, rax
    r11 = v12544;

    // 0x180449735: mov rdi, r11
    rdi = v12551;

    // 0x18044973f: mov rdx, rdi
    rdx = v12569;

    // 0x18044974c: mov rsi, rdi
    rsi = v12569;

    // 0x180449762: mov r9, r11
    r9 = v12551;

    // 0x18044976c: mov rdx, r9
    rdx = v12615;

    // 0x180449775: mov r10, r9
    r10 = v12615;

    // 0x180449781: xor rsi, rdi
    rsi = v12569;

    // 0x180449788: xor r10, r9
    r10 = v12615;

    // 0x1804497bd: mov rsi, r11
    rsi = v12551;

    // 0x1804497c7: mov rdx, rsi
    rdx = v12727;

    // 0x1804497d0: mov rdi, rsi
    rdi = v12727;

    // 0x1804497dc: xor rdi, rsi
    rdi = v12727;

    // 0x1804497ff: mov r8, rcx
    r8 = v12806;

    // 0x18044981a: mov rdx, r11
    rdx = v12830;

    // 0x180449823: mov rdi, r11
    rdi = v12830;

    // 0x180449864: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3886;

    // 0x18044986f: mov r8, rcx
    r8 = v12920;

    // 0x180449872: mov rax, qword ptr [rbp - 0x50]
    rax = v3431;

    // 0x180449876: sub rax, rdx
    rax = v12935;

    // 0x180449879: add rdx, qword ptr [rbp - 0x80]
    rdx = v3464;

    // 0x18044987d: mov rbx, qword ptr [rbp - 8]
    rbx = v2877;

    // 0x180449881: imul rax, rbx
    rax = v12937;

    // 0x180449895: mov r14, qword ptr [rbp - 0x18]
    r14 = v3417;

    // 0x1804498a3: mov rdi, qword ptr [rbp - 0x518]
    rdi = v2831;

    // 0x1804498c9: mov r9, r8
    r9 = v12933;

    // 0x1804498cc: sub rdx, rsi
    rdx = v13003;

    // 0x1804498d2: mov r8, rdi
    r8 = v12981;

    // 0x1804498d5: add rcx, rsi
    rcx = v13025;

    // 0x1804498d8: imul rdx, rbx
    rdx = v13017;

    // 0x1804498fb: mov rdx, rcx
    rdx = v13061;

    // 0x180449905: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3839;

    // 0x18044990c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3993;

    // 0x18044991e: sub rdx, rsi
    rdx = v13070;

    // 0x180449921: mov rdi, rsi
    rdi = v13090;

    // 0x180449931: add rdi, qword ptr [rbp - 0xe0]
    rdi = v4034;

    // 0x180449938: imul rsi, rbx
    rsi = v13117;

    // 0x18044993c: movdqu xmm0, xmmword ptr [rsi + rdi]
    zmm0 = 0x0;

    // 0x18044996f: mov r10, qword ptr [rbp - 0x70]
    r10 = v3020;

    // 0x180449976: mov rax, rdx
    rax = v13181;

    // 0x180449979: mov r9, r8
    r9 = v13033;

    // 0x180449982: sub rax, rdi
    rax = v13201;

    // 0x180449995: add rsi, rdi
    rsi = v13227;

    // 0x180449998: imul r8, rbx
    r8 = v13219;

    // 0x1804499a9: movdqu xmm1, xmmword ptr [rax + rsi]
    zmm1 = 0x0;

    // 0x1804499ae: mov rdi, r10
    rdi = v13179;

    // 0x1804499d8: imul rsi, rbx
    rsi = v13290;

    // 0x1804499ff: imul rsi, rbx
    rsi = v13340;

    // 0x180449a33: imul rax, rbx
    rax = v13381;

    // 0x180449a72: imul rdx, rbx
    rdx = v13442;

    // 0x180449a8a: imul rax, rbx
    rax = v13494;

    // 0x180449a8e: mov rdx, r14
    rdx = v12970;

    // 0x180449ac7: mov r15, r14
    r15 = v12970;

    // 0x180449aca: mov rax, r11
    rax = v13078;

    // 0x180449ae1: imul rcx, rbx
    rcx = v13548;

    // 0x180449ae9: mov r9, r11
    r9 = v13602;

    // 0x180449af0: mov rax, r11
    rax = v13602;

    // 0x180449b08: sub rcx, r11
    rcx = v13632;

    // 0x180449b28: mov r14, r11
    r14 = v13602;

    // 0x180449b2b: xor r14, rax
    r14 = v13681;

    // 0x180449b38: mov rsi, r14
    rsi = v13692;

    // 0x180449b40: mov r10, r14
    r10 = v13692;

    // 0x180449b56: mov r12, r11
    r12 = v13602;

    // 0x180449b59: xor r12, rcx
    r12 = v13734;

    // 0x180449b60: mov rsi, r12
    rsi = v13745;

    // 0x180449b68: mov r13, r12
    r13 = v13745;

    // 0x180449b7e: mov r15, r11
    r15 = v13602;

    // 0x180449b81: xor r15, rcx
    r15 = v13778;

    // 0x180449b88: mov rsi, r15
    rsi = v13789;

    // 0x180449b93: mov r8, r15
    r8 = v13789;

    // 0x180449ba9: mov rsi, r11
    rsi = v13602;

    // 0x180449bac: xor rsi, rax
    rsi = v13826;

    // 0x180449bb3: mov rax, rsi
    rax = v13837;

    // 0x180449bbb: mov rbx, rsi
    rbx = v13837;

    // 0x180449bd2: mov rcx, r11
    rcx = v13602;

    // 0x180449c62: mov r8, qword ptr [rbp - 0x18]
    r8 = v3417;

    // 0x180449c8e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13579;

    // 0x180449c92: imul rdx, rcx
    rdx = v14114;

    // 0x180449c99: imul rax, qword ptr [rbp - 8]
    rax = v14120;

    // 0x180449cd8: mov rax, qword ptr [rbp - 0xb8]
    rax = v3839;

    // 0x180449cee: mov rax, rsi
    rax = v14134;

    // 0x180449d08: add rcx, rsi
    rcx = v14224;

    // 0x180449d1f: mov rcx, rsi
    rcx = v14271;

    // 0x180449d36: mov rax, rdi
    rax = v14293;

    // 0x180449d3d: mov rsi, rax
    rsi = v14302;

    // 0x180449d4d: mov rax, r9
    rax = v14313;

    // 0x180449d50: mov r10, rsi
    r10 = v14309;

    // 0x180449d57: sub r9, rsi
    r9 = v14313;

    // 0x180449d5a: sub r9, rsi
    r9 = v14335;

    // 0x180449d66: mov rbx, rsi
    rbx = v14353;

    // 0x180449d6d: mov r8, rbx
    r8 = v14362;

    // 0x180449d70: sub rbx, rsi
    rbx = v14362;

    // 0x180449d73: sub rbx, rsi
    rbx = v14371;

    // 0x180449d7d: sub rax, r10
    rax = v14320;

    // 0x180449d80: sub r8, rsi
    r8 = v14369;

    // 0x180449d83: mov r10, r11
    r10 = v13602;

    // 0x180449d86: mov rcx, r11
    rcx = v13602;

    // 0x180449d9b: mov rdx, r9
    rdx = v14343;

    // 0x180449da2: mov r12, rax
    r12 = v14404;

    // 0x180449da9: mov r14, r8
    r14 = v14412;

    // 0x180449db4: add r9, rbx
    r9 = v14379;

    // 0x180449dc1: mov r11, r9
    r11 = v14483;

    // 0x180449dd8: mov rbx, r8
    rbx = v14412;

    // 0x180449ddf: add rbx, r9
    rbx = v14483;

    // 0x180449de2: add r8, rax
    r8 = v14404;

    // 0x180449de5: add r8, r13
    r8 = v14502;

    // 0x180449de8: add r8, rdx
    r8 = v14451;

    // 0x180449deb: add r14, r12
    r14 = v14460;

    // 0x180449dee: add r14, r8
    r14 = v14556;

    // 0x180449dfb: sub r14, rcx
    r14 = v14572;

    // 0x180449dfe: mov r12, rcx
    r12 = v14587;

    // 0x180449e05: sub r14, rax
    r14 = v14594;

    // 0x180449e3e: mov r9, rdx
    r9 = v14648;

    // 0x180449e5b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14309;

    // 0x180449e63: or rcx, rsi
    rcx = v14717;

    // 0x180449e74: mov rsi, rcx
    rsi = v14741;

    // 0x180449e8d: add rsi, r12
    rsi = v14793;

    // 0x180449ead: mov r10, rax
    r10 = v14873;

    // 0x180449ec1: mov r12, rdx
    r12 = v14648;

    // 0x180449ec4: xor r12, rax
    r12 = v14894;

    // 0x180449ecb: mov rsi, r12
    rsi = v14905;

    // 0x180449ed8: mov rdi, r12
    rdi = v14905;

    // 0x180449eee: mov r15, rdx
    r15 = v14648;

    // 0x180449ef1: xor r15, rcx
    r15 = v14940;

    // 0x180449ef8: mov rsi, r15
    rsi = v14951;

    // 0x180449f01: mov rax, r15
    rax = v14951;

    // 0x180449f17: mov r9, rdx
    r9 = v14648;

    // 0x180449f1a: xor r9, rcx
    r9 = v14984;

    // 0x180449f21: mov rsi, r9
    rsi = v14995;

    // 0x180449f2a: mov r13, r9
    r13 = v14995;

    // 0x180449f40: xor rdx, rbx
    rdx = v15028;

    // 0x180449f47: mov rsi, rdx
    rsi = v15037;

    // 0x180449f50: mov r8, rdx
    r8 = v15037;

    // 0x180449f59: shr r8, cl
    r8 = v15054;

    // 0x180449fe7: mov rdx, r12
    rdx = v15214;

    // 0x180449ffd: mov rcx, rax
    rcx = v15238;

    // 0x18044a000: mov rdi, rax
    rdi = v15238;

    // 0x18044a02b: mov rcx, r12
    rcx = v15214;

    // 0x18044a045: mov rcx, r12
    rcx = v15214;

    // 0x18044a05f: mov rcx, r12
    rcx = v15214;

    // 0x18044a071: or rsi, rcx
    rsi = v15413;

    // 0x18044a074: mov rcx, r12
    rcx = v15214;

    // 0x18044a093: or rsi, rcx
    rsi = v15447;

    // 0x18044a096: mov rcx, r12
    rcx = v15214;

    // 0x18044a0aa: or rsi, rcx
    rsi = v15472;

    // 0x18044a0ad: mov rcx, r12
    rcx = v15214;

    // 0x18044a0cc: or rsi, rcx
    rsi = v15515;

    // 0x18044a0d9: mov r15, rsi
    r15 = v15531;

    // 0x18044a0dc: mov r13, rsi
    r13 = v15531;

    // 0x18044a0e6: xor r15, rax
    r15 = v15538;

    // 0x18044a0ed: mov rsi, r15
    rsi = v15562;

    // 0x18044a0f8: mov r11, r15
    r11 = v15562;

    // 0x18044a10e: xor r13, rcx
    r13 = v15597;

    // 0x18044a115: mov rsi, r13
    rsi = v15606;

    // 0x18044a11d: mov r9, r13
    r9 = v15606;

    // 0x18044a142: mov rbx, qword ptr [rbp - 0x60]
    rbx = v14083;

    // 0x18044a162: mov r8, qword ptr [rbp - 0x70]
    r8 = v3020;

    // 0x18044a166: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v14169;

    // 0x18044a17a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v14198;

    // 0x18044a181: sub rsi, rcx
    rsi = v15733;

    // 0x18044a184: mov rax, qword ptr [rbp - 0xd0]
    rax = v14149;

    // 0x18044a18e: add rax, rcx
    rax = v15753;

    // 0x18044a191: mov r10, qword ptr [rbp - 8]
    r10 = v2877;

    // 0x18044a195: imul rsi, r10
    rsi = v15743;

    // 0x18044a1ad: mov r14, qword ptr [rbp - 0x18]
    r14 = v3417;

    // 0x18044a1b4: mov rax, qword ptr [rbp - 0xb8]
    rax = v3839;

    // 0x18044a1bb: mov rcx, rax
    rcx = v15805;

    // 0x18044a1eb: imul rsi, rbx
    rsi = v15846;

    // 0x18044a1fa: sub rcx, rdx
    rcx = v15866;

    // 0x18044a20d: add rdi, rdx
    rdi = v15896;

    // 0x18044a210: imul rsi, r10
    rsi = v15888;

    // 0x18044a22f: mov rbx, r11
    rbx = v15944;

    // 0x18044a232: xor r9, r13
    r9 = v15606;

    // 0x18044a24a: mov rcx, r12
    rcx = v15214;

    // 0x18044a258: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v15238;

    // 0x18044a25f: mov rsi, r13
    rsi = v15994;

    // 0x18044a26d: mov rdx, r12
    rdx = v15214;

    // 0x18044a2c0: mov r11, rdi
    r11 = v16140;

    // 0x18044a2c3: mov rax, qword ptr [rbp - 0xd8]
    rax = v15696;

    // 0x18044a2ca: mov rcx, rax
    rcx = v16149;

    // 0x18044a2d1: or r11, rcx
    r11 = v16153;

    // 0x18044a2d9: mov r8, qword ptr [rbp - 0x4a0]
    r8 = v15497;

    // 0x18044a309: mov rcx, r13
    rcx = v15994;

    // 0x18044a33e: mov r14, rax
    r14 = v16149;

    // 0x18044a377: or r11, rsi
    r11 = v16375;

    // 0x18044a3ca: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x18044a3cf: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x18044a3e6: mov rcx, rsi
    rcx = v16525;

    // 0x18044a3fa: or r11, rcx
    r11 = v16560;

    // 0x18044a3fd: mov rcx, rdx
    rcx = v16556;

    // 0x18044a400: mov rsi, rdx
    rsi = v16556;

    // 0x18044a41b: or r11, rcx
    r11 = v16598;

    // 0x18044a46c: or r11, rsi
    r11 = v16725;

    // 0x18044a4cb: or r11, rcx
    r11 = v16891;

    // 0x18044a4ce: mov rcx, rax
    rcx = v16542;

    // 0x18044a4d5: mov rdx, r14
    rdx = v16544;

    // 0x18044a4e1: mov rcx, rsi
    rcx = v16940;

    // 0x18044a4fc: or r11, rcx
    r11 = v16955;

    // 0x18044a504: mov rdi, rax
    rdi = v16542;

    // 0x18044a50b: mov rcx, r14
    rcx = v16544;

    // 0x18044a54c: or r11, rsi
    r11 = v17082;

    // 0x18044a552: mov rsi, rax
    rsi = v16542;

    // 0x18044a559: mov r9, r14
    r9 = v16544;

    // 0x18044a5ad: or r11, rcx
    r11 = v17248;

    // 0x18044a5b7: mov rdi, rdx
    rdi = v17271;

    // 0x18044a5c4: mov r8, rdx
    r8 = v17284;

    // 0x18044a5cf: mov rcx, rsi
    rcx = v17305;

    // 0x18044a5e3: or r11, rcx
    r11 = v17309;

    // 0x18044a602: mov rcx, rax
    rcx = v16542;

    // 0x18044a617: mov r10, rdi
    r10 = v17275;

    // 0x18044a625: mov rcx, r14
    rcx = v16544;

    // 0x18044a633: mov rcx, r8
    rcx = v17288;

    // 0x18044a636: mov r15, r8
    r15 = v17288;

    // 0x18044a682: or r11, rsi
    r11 = v17548;

    // 0x18044a694: mov rsi, r10
    rsi = v17410;

    // 0x18044a69b: mov r9, r14
    r9 = v16544;

    // 0x18044a6a9: mov r9, r15
    r9 = v17452;

    // 0x18044a6fd: or r11, rcx
    r11 = v17752;

    // 0x18044a70a: mov rsi, r11
    rsi = v17768;

    // 0x18044a70d: mov r9, r11
    r9 = v17768;

    // 0x18044a717: xor rsi, rdx
    rsi = v17775;

    // 0x18044a71e: mov rdi, rsi
    rdi = v17799;

    // 0x18044a729: mov r10, rsi
    r10 = v17799;

    // 0x18044a73f: xor r9, r8
    r9 = v17834;

    // 0x18044a746: mov rdi, r9
    rdi = v17843;

    // 0x18044a74e: mov r11, r9
    r11 = v17843;

    // 0x18044a768: xor r11, r9
    r11 = v17843;

    // 0x18044a837: mov r9, rcx
    r9 = v18265;

    // 0x18044a90d: mov r8, rdi
    r8 = v18600;

    // 0x18044a92b: mov rcx, r13
    rcx = v15994;

    // 0x18044a9c9: mov r15, qword ptr [rbp - 0xb8]
    r15 = v16542;

    // 0x18044aa9c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v17288;

    // 0x18044aaa3: mov rax, rsi
    rax = v19276;

    // 0x18044aaaa: mov r11, qword ptr [rbp - 0xf0]
    r11 = v17275;

    // 0x18044aab1: mov r9, r11
    r9 = v19287;

    // 0x18044aabe: mov rax, rcx
    rax = v19306;

    // 0x18044aacc: or r10, rax
    r10 = v19321;

    // 0x18044aacf: mov rax, r14
    rax = v16544;

    // 0x18044aadd: mov r13, r15
    r13 = v18929;

    // 0x18044aaeb: mov rdi, r14
    rdi = v16544;

    // 0x18044aafd: mov rbx, rsi
    rbx = v19276;

    // 0x18044ab00: mov rdi, rsi
    rdi = v19276;

    // 0x18044ab0b: mov r8, r11
    r8 = v19287;

    // 0x18044ab4d: or r10, rcx
    r10 = v19508;

    // 0x18044ab56: mov rdx, rdi
    rdx = v19412;

    // 0x18044ab5d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v16542;

    // 0x18044ab64: mov r9, rdi
    r9 = v19554;

    // 0x18044abbd: or r10, rax
    r10 = v19690;

    // 0x18044abd2: mov rax, rcx
    rax = v19725;

    // 0x18044abed: or r10, rax
    r10 = v19740;

    // 0x18044ac08: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v17392;

    // 0x18044ac13: mov r8, rdx
    r8 = v19814;

    // 0x18044ac16: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v17432;

    // 0x18044ac3d: or r10, rdx
    r10 = v19857;

    // 0x18044ac43: mov rdx, r12
    rdx = v19826;

    // 0x18044ac4f: mov rsi, rdx
    rsi = v19905;

    // 0x18044ac96: or r10, rax
    r10 = v20009;

    // 0x18044ac99: mov rax, qword ptr [rbp - 0x1d0]
    rax = v19337;

    // 0x18044aca6: mov rax, rcx
    rax = v20042;

    // 0x18044acc1: or r10, rax
    r10 = v20057;

    // 0x18044ace1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v19392;

    // 0x18044ace9: mov r8, rdx
    r8 = v20129;

    // 0x18044ad0c: or r10, rdx
    r10 = v20170;

    // 0x18044ad5d: or r10, rax
    r10 = v20318;

    // 0x18044ad60: mov r8, rdi
    r8 = v19554;

    // 0x18044ad69: mov r14, qword ptr [rbp - 0x88]
    r14 = v16544;

    // 0x18044ad7b: mov rax, rdx
    rax = v20371;

    // 0x18044ad96: or r10, rax
    r10 = v20386;

    // 0x18044ad9e: mov r12, rdi
    r12 = v19554;

    // 0x18044adde: or r10, rsi
    r10 = v20511;

    // 0x18044ae39: or r10, rax
    r10 = v20677;

    // 0x18044ae46: mov rsi, r10
    rsi = v20693;

    // 0x18044ae49: xor rsi, rax
    rsi = v20700;

    // 0x18044ae50: mov rdi, rsi
    rdi = v20711;

    // 0x18044ae5b: mov r11, rsi
    r11 = v20711;

    // 0x18044ae71: mov r8, r10
    r8 = v20693;

    // 0x18044ae74: xor r8, rdx
    r8 = v20746;

    // 0x18044ae7b: mov rdi, r8
    rdi = v20757;

    // 0x18044ae83: mov r9, r8
    r9 = v20757;

    // 0x18044ae8f: xor r11, rsi
    r11 = v20711;

    // 0x18044ae96: xor r9, r8
    r9 = v20757;

    // 0x18044aeb4: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v17275;

    // 0x18044aec1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v17288;

    // 0x18044aed7: mov r15, rcx
    r15 = v20847;

    // 0x18044aee1: mov r9, r8
    r9 = v20890;

    // 0x18044aeea: mov r13, rsi
    r13 = v20860;

    // 0x18044af6e: mov rdi, r14
    rdi = v20352;

    // 0x18044af71: mov rcx, r14
    rcx = v20352;

    // 0x18044af7f: mov r9, r13
    r9 = v20910;

    // 0x18044af82: mov rcx, r13
    rcx = v20910;

    // 0x18044af8e: mov r14, r12
    r14 = v20424;

    // 0x18044af91: mov rdx, r12
    rdx = v20424;

    // 0x18044af9f: mov r13, r15
    r13 = v20888;

    // 0x18044afa2: mov rsi, r15
    rsi = v20888;

    // 0x18044afbe: mov r8, rdi
    r8 = v21137;

    // 0x18044afc1: mov r15, rdi
    r15 = v21137;

    // 0x18044afcf: mov r8, r9
    r8 = v21159;

    // 0x18044afdd: mov rdi, r12
    rdi = v20424;

    // 0x18044afeb: mov r12, r13
    r12 = v21201;

    // 0x18044b052: mov r15, qword ptr [rbp - 0xb0]
    r15 = v17288;

    // 0x18044b059: mov rdx, r15
    rdx = v21465;

    // 0x18044b06b: mov rcx, r13
    rcx = v21201;

    // 0x18044b186: mov r8, qword ptr [rbp - 0x88]
    r8 = v16544;

    // 0x18044b18d: mov rax, r8
    rax = v21977;

    // 0x18044b194: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v16542;

    // 0x18044b19b: mov rcx, rdx
    rcx = v21988;

    // 0x18044b1a9: mov rdi, rsi
    rdi = v22007;

    // 0x18044b1c6: mov r11, r8
    r11 = v21977;

    // 0x18044b1c9: mov rsi, r8
    rsi = v21977;

    // 0x18044b1d0: mov r8, rdx
    r8 = v21988;

    // 0x18044b20e: mov rcx, rsi
    rcx = v22064;

    // 0x18044b268: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v21141;

    // 0x18044b271: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v21183;

    // 0x18044b27e: mov rcx, rdx
    rcx = v22350;

    // 0x18044b28c: or r9, rcx
    r9 = v22365;

    // 0x18044b294: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v21254;

    // 0x18044b2b2: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v21292;

    // 0x18044b2c1: mov r8, rsi
    r8 = v22437;

    // 0x18044b2cb: mov r11, rdi
    r11 = v22457;

    // 0x18044b2e6: or r9, rsi
    r9 = v22480;

    // 0x18044b33d: or r9, rax
    r9 = v22622;

    // 0x18044b346: mov r12, r15
    r12 = v21465;

    // 0x18044b358: mov rax, r11
    rax = v22666;

    // 0x18044b36c: or r9, rax
    r9 = v22670;

    // 0x18044b3c5: or r9, rsi
    r9 = v22820;

    // 0x18044b41d: mov rax, rcx
    rax = v22949;

    // 0x18044b424: or r9, rax
    r9 = v22973;

    // 0x18044b427: mov rax, r13
    rax = v21201;

    // 0x18044b42e: mov rsi, r12
    rsi = v22645;

    // 0x18044b43d: mov rax, rcx
    rax = v23015;

    // 0x18044b440: mov r11, rcx
    r11 = v23015;

    // 0x18044b45b: or r9, rax
    r9 = v23032;

    // 0x18044b464: mov r8, r13
    r8 = v21201;

    // 0x18044b471: mov rcx, r12
    rcx = v22645;

    // 0x18044b4b3: or r9, rsi
    r9 = v23177;

    // 0x18044b4bc: mov rsi, r13
    rsi = v21201;

    // 0x18044b4c3: mov r11, r12
    r11 = v22645;

    // 0x18044b50b: or r9, rax
    r9 = v23328;

    // 0x18044b50e: mov rdi, r13
    rdi = v21201;

    // 0x18044b511: mov rcx, r13
    rcx = v21201;

    // 0x18044b518: mov rsi, r12
    rsi = v22645;

    // 0x18044b527: mov rcx, rdx
    rcx = v23372;

    // 0x18044b52a: mov r15, rdx
    r15 = v23372;

    // 0x18044b545: or r9, rcx
    r9 = v23389;

    // 0x18044b548: mov rdx, r12
    rdx = v22645;

    // 0x18044b54b: mov r13, r12
    r13 = v22645;

    // 0x18044b552: mov r12, qword ptr [rbp - 0x88]
    r12 = v16544;

    // 0x18044b563: mov r14, qword ptr [rbp - 0xb8]
    r14 = v16542;

    // 0x18044b56a: mov r8, r14
    r8 = v23448;

    // 0x18044b572: mov r11, rdi
    r11 = v23342;

    // 0x18044b5bb: or r9, rdx
    r9 = v23558;

    // 0x18044b5c4: mov rdx, r11
    rdx = v23459;

    // 0x18044b5cb: mov r11, r13
    r11 = v23414;

    // 0x18044b620: or r9, rax
    r9 = v23713;

    // 0x18044b62d: mov r8, r9
    r8 = v23720;

    // 0x18044b630: xor r8, rsi
    r8 = v23727;

    // 0x18044b637: mov rdi, r8
    rdi = v23738;

    // 0x18044b63a: mov r12b, byte ptr [rbp - 0x20]
    r12 = 0xe2;

    // 0x18044b644: mov rbx, r8
    rbx = v23738;

    // 0x18044b65a: mov r11, r9
    r11 = v23720;

    // 0x18044b65d: xor r11, rax
    r11 = v23773;

    // 0x18044b664: mov rdi, r11
    rdi = v23784;

    // 0x18044b66d: mov rdx, r11
    rdx = v23784;

    // 0x18044b679: xor rbx, r8
    rbx = v23738;

    // 0x18044b683: imul rdx, rax
    rdx = 0x96f0a91907f0c58e;

    // 0x18044b6a4: movabs r8, 0x4675bb152ca38995
    r8 = 0x4675bb152ca38995;

    // 0x18044b6ae: mov r11, qword ptr [rbp - 0xe8]
    r11 = v15531;

    // 0x18044b6b5: mov rax, r11
    rax = v23874;

    // 0x18044b6b8: xor rax, r8
    rax = v23872;

    // 0x18044b6bb: imul rax, r8
    rax = 0x83cee035b5aed0b9;

    // 0x18044b6bf: mov rdi, rax
    rdi = v23885;

    // 0x18044b6c5: shr rdi, cl
    rdi = 0x20f3b80d;

    // 0x18044b6c8: mov rsi, rax
    rsi = v23885;

    // 0x18044b6cf: mov ecx, edi
    rcx = 0x20f3b80d;

    // 0x18044b6d1: shr rsi, cl
    rsi = 0x41e77;

    // 0x18044b6d4: add rbx, qword ptr [rbp - 0xe0]
    rbx = 0x5530b4c1bb84ad2b;

    // 0x1803f501a: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1803f501f;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1;
    *(uint8_t*)0x7fff001fee4e = t2;
    *(uint8_t*)0x7fff001fee4d = t3;
    *(uint8_t*)0x7fff001fee4c = t4;
    *(uint8_t*)0x7fff001fee4b = t5;
    *(uint8_t*)0x7fff001fee4a = t6;
    *(uint8_t*)0x7fff001fee49 = t7;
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
    *(uint8_t*)0x7fff001fee7f = t8;
    *(uint8_t*)0x7fff001fee7e = t9;
    *(uint8_t*)0x7fff001fee7d = t10;
    *(uint8_t*)0x7fff001fee7c = t11;
    *(uint8_t*)0x7fff001fee7b = t12;
    *(uint8_t*)0x7fff001fee7a = t13;
    *(uint8_t*)0x7fff001fee79 = t14;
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
    *(uint8_t*)0x7fff001fee27 = t15;
    *(uint8_t*)0x7fff001fee26 = t16;
    *(uint8_t*)0x7fff001fee25 = t17;
    *(uint8_t*)0x7fff001fee24 = t18;
    *(uint8_t*)0x7fff001fee23 = t19;
    *(uint8_t*)0x7fff001fee22 = t20;
    *(uint8_t*)0x7fff001fee21 = t21;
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
    *(uint8_t*)0x7fff001feebf = t22;
    *(uint8_t*)0x7fff001feebe = t23;
    *(uint8_t*)0x7fff001feebd = t24;
    *(uint8_t*)0x7fff001feebc = t25;
    *(uint8_t*)0x7fff001feebb = t26;
    *(uint8_t*)0x7fff001feeba = t27;
    *(uint8_t*)0x7fff001feeb9 = t28;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t29;
    *(uint8_t*)0x7fff001feec6 = t30;
    *(uint8_t*)0x7fff001feec5 = t31;
    *(uint8_t*)0x7fff001feec4 = t32;
    *(uint8_t*)0x7fff001feec3 = t33;
    *(uint8_t*)0x7fff001feec2 = t34;
    *(uint8_t*)0x7fff001feec1 = t35;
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
    *(uint8_t*)0x7fff001feee7 = t36;
    *(uint8_t*)0x7fff001feee6 = t37;
    *(uint8_t*)0x7fff001feee5 = t38;
    *(uint8_t*)0x7fff001feee4 = t39;
    *(uint8_t*)0x7fff001feee3 = t40;
    *(uint8_t*)0x7fff001feee2 = t41;
    *(uint8_t*)0x7fff001feee1 = t42;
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
    *(uint8_t*)0x7fff001feeff = t43;
    *(uint8_t*)0x7fff001feefe = t44;
    *(uint8_t*)0x7fff001feefd = t45;
    *(uint8_t*)0x7fff001feefc = t46;
    *(uint8_t*)0x7fff001feefb = t47;
    *(uint8_t*)0x7fff001feefa = t48;
    *(uint8_t*)0x7fff001feef9 = t49;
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
    *(uint8_t*)0x7fff001fef0f = t50;
    *(uint8_t*)0x7fff001fef0e = t51;
    *(uint8_t*)0x7fff001fef0d = t52;
    *(uint8_t*)0x7fff001fef0c = t53;
    *(uint8_t*)0x7fff001fef0b = t54;
    *(uint8_t*)0x7fff001fef0a = t55;
    *(uint8_t*)0x7fff001fef09 = t56;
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
    *(uint8_t*)0x7fff001fef37 = t57;
    *(uint8_t*)0x7fff001fef36 = t58;
    *(uint8_t*)0x7fff001fef35 = t59;
    *(uint8_t*)0x7fff001fef34 = t60;
    *(uint8_t*)0x7fff001fef33 = t61;
    *(uint8_t*)0x7fff001fef32 = t62;
    *(uint8_t*)0x7fff001fef31 = t63;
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
    *(uint8_t*)0x7fff001fef67 = t64;
    *(uint8_t*)0x7fff001fef66 = t65;
    *(uint8_t*)0x7fff001fef65 = t66;
    *(uint8_t*)0x7fff001fef64 = t67;
    *(uint8_t*)0x7fff001fef63 = t68;
    *(uint8_t*)0x7fff001fef62 = t69;
    *(uint8_t*)0x7fff001fef61 = t70;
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
    *(uint8_t*)0x7fff001fef7f = t71;
    *(uint8_t*)0x7fff001fef7e = t72;
    *(uint8_t*)0x7fff001fef7d = t73;
    *(uint8_t*)0x7fff001fef7c = t74;
    *(uint8_t*)0x7fff001fef7b = t75;
    *(uint8_t*)0x7fff001fef7a = t76;
    *(uint8_t*)0x7fff001fef79 = t77;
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
    *(uint8_t*)0x7fff001fefbf = t78;
    *(uint8_t*)0x7fff001fefbe = t79;
    *(uint8_t*)0x7fff001fefbd = t80;
    *(uint8_t*)0x7fff001fefbc = t81;
    *(uint8_t*)0x7fff001fefbb = t82;
    *(uint8_t*)0x7fff001fefba = t83;
    *(uint8_t*)0x7fff001fefb9 = t84;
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

    // 0x1803f5029: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18110c929: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x18;
    *(uint8_t*)0x7fff001fee46 = 0xfc;
    *(uint8_t*)0x7fff001fee45 = 0xb;
    *(uint8_t*)0x7fff001fee44 = 0xdb;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0x93;
    *(uint8_t*)0x7fff001fee41 = 0x6b;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18110c93a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x6a;
    *(uint8_t*)0x7fff001fefde = 0xcb;
    *(uint8_t*)0x7fff001fefdd = 0xa3;
    *(uint8_t*)0x7fff001fefdc = 0x6b;
    *(uint8_t*)0x7fff001fefdb = 0x2d;
    *(uint8_t*)0x7fff001fefda = 0xea;
    *(uint8_t*)0x7fff001fefd9 = 0x3b;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180447c4d: push rbp
    *(uint8_t*)0x7fff001fee37 = t78;
    *(uint8_t*)0x7fff001fee36 = t79;
    *(uint8_t*)0x7fff001fee35 = t80;
    *(uint8_t*)0x7fff001fee34 = t81;
    *(uint8_t*)0x7fff001fee33 = t82;
    *(uint8_t*)0x7fff001fee32 = t83;
    *(uint8_t*)0x7fff001fee31 = t84;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180447c5c: mov qword ptr [rbp - 0x580], rax
    *(uint8_t*)0x7fff001fe8b7 = 0x18;
    *(uint8_t*)0x7fff001fe8b6 = 0xfc;
    *(uint8_t*)0x7fff001fe8b5 = 0xb;
    *(uint8_t*)0x7fff001fe8b4 = 0xdb;
    *(uint8_t*)0x7fff001fe8b3 = 0x58;
    *(uint8_t*)0x7fff001fe8b2 = 0x93;
    *(uint8_t*)0x7fff001fe8b1 = 0x6b;
    *(uint64_t*)0x7fff001fe8b0 = v2792;

    // 0x180447c68: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t85;
    *(uint8_t*)0x7fff001fed0e = t86;
    *(uint8_t*)0x7fff001fed0d = t87;
    *(uint8_t*)0x7fff001fed0c = t88;
    *(uint8_t*)0x7fff001fed0b = t89;
    *(uint8_t*)0x7fff001fed0a = t90;
    *(uint8_t*)0x7fff001fed09 = t91;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x180447c74: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v2818;

    // 0x180447c9f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x10934dd462f1b9bf;

    // 0x180447ca2: setb byte ptr [rbp - 0x358]
    *(uint8_t*)0x7fff001fead8 = 0x0;

    // 0x180447cb5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x10934dd462f1b9c0;

    // 0x180447cd2: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2883;

    // 0x180447cee: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v2924;

    // 0x180447cfc: mov qword ptr [rbp - 0x518], rbx
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x1;
    *(uint8_t*)0x7fff001fe91b = 0x7f;
    *(uint8_t*)0x7fff001fe91a = 0xff;
    *(uint8_t*)0x7fff001fe919 = 0xb6;
    *(uint64_t*)0x7fff001fe918 = v2831;

    // 0x180447d0b: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t92;
    *(uint8_t*)0x7fff001feb5e = t93;
    *(uint8_t*)0x7fff001feb5d = t94;
    *(uint8_t*)0x7fff001feb5c = t95;
    *(uint8_t*)0x7fff001feb5b = t96;
    *(uint8_t*)0x7fff001feb5a = t97;
    *(uint8_t*)0x7fff001feb59 = t98;
    *(uint64_t*)0x7fff001feb58 = v2968;

    // 0x180447d17: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = t99;
    *(uint8_t*)0x7fff001feae6 = t100;
    *(uint8_t*)0x7fff001feae5 = t101;
    *(uint8_t*)0x7fff001feae4 = t102;
    *(uint8_t*)0x7fff001feae3 = t103;
    *(uint8_t*)0x7fff001feae2 = t104;
    *(uint8_t*)0x7fff001feae1 = t105;
    *(uint64_t*)0x7fff001feae0 = v2981;

    // 0x180447d26: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = t106;
    *(uint8_t*)0x7fff001feaee = t107;
    *(uint8_t*)0x7fff001feaed = t108;
    *(uint8_t*)0x7fff001feaec = t109;
    *(uint8_t*)0x7fff001feaeb = t110;
    *(uint8_t*)0x7fff001feaea = t111;
    *(uint8_t*)0x7fff001feae9 = t112;
    *(uint64_t*)0x7fff001feae8 = v2994;

    // 0x180447d35: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t113;
    *(uint8_t*)0x7fff001feb4e = t114;
    *(uint8_t*)0x7fff001feb4d = t115;
    *(uint8_t*)0x7fff001feb4c = t116;
    *(uint8_t*)0x7fff001feb4b = t117;
    *(uint8_t*)0x7fff001feb4a = t118;
    *(uint8_t*)0x7fff001feb49 = t119;
    *(uint64_t*)0x7fff001feb48 = v3007;

    // 0x180447d4c: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = t120;
    *(uint8_t*)0x7fff001feb46 = t121;
    *(uint8_t*)0x7fff001feb45 = t122;
    *(uint8_t*)0x7fff001feb44 = t123;
    *(uint8_t*)0x7fff001feb43 = t124;
    *(uint8_t*)0x7fff001feb42 = t125;
    *(uint8_t*)0x7fff001feb41 = t126;
    *(uint64_t*)0x7fff001feb40 = v3022;

    // 0x180447d5b: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = t127;
    *(uint8_t*)0x7fff001feaa6 = t128;
    *(uint8_t*)0x7fff001feaa5 = t129;
    *(uint8_t*)0x7fff001feaa4 = t130;
    *(uint8_t*)0x7fff001feaa3 = t131;
    *(uint8_t*)0x7fff001feaa2 = t132;
    *(uint8_t*)0x7fff001feaa1 = t133;
    *(uint64_t*)0x7fff001feaa0 = v3035;

    // 0x180447d6a: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x60;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x4;
    *(uint64_t*)0x7fff001fea98 = v3048;

    // 0x180447d79: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = t134;
    *(uint8_t*)0x7fff001feb3e = t135;
    *(uint8_t*)0x7fff001feb3d = t136;
    *(uint8_t*)0x7fff001feb3c = t137;
    *(uint8_t*)0x7fff001feb3b = t138;
    *(uint8_t*)0x7fff001feb3a = t139;
    *(uint8_t*)0x7fff001feb39 = t140;
    *(uint64_t*)0x7fff001feb38 = v3061;

    // 0x180447d88: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t141;
    *(uint8_t*)0x7fff001fed16 = t142;
    *(uint8_t*)0x7fff001fed15 = t143;
    *(uint8_t*)0x7fff001fed14 = t144;
    *(uint8_t*)0x7fff001fed13 = t145;
    *(uint8_t*)0x7fff001fed12 = t146;
    *(uint8_t*)0x7fff001fed11 = t147;
    *(uint64_t*)0x7fff001fed10 = v3074;

    // 0x180447d97: mov qword ptr [rbp - 0x740], rcx
    *(uint8_t*)0x7fff001fe6f7 = 0x0;
    *(uint8_t*)0x7fff001fe6f6 = 0x0;
    *(uint8_t*)0x7fff001fe6f5 = 0x0;
    *(uint8_t*)0x7fff001fe6f4 = 0x0;
    *(uint8_t*)0x7fff001fe6f3 = 0x0;
    *(uint8_t*)0x7fff001fe6f2 = 0x0;
    *(uint8_t*)0x7fff001fe6f1 = 0x0;
    *(uint64_t*)0x7fff001fe6f0 = v3087;

    // 0x180447da6: mov qword ptr [rbp - 0x738], rcx
    *(uint8_t*)0x7fff001fe6ff = 0x0;
    *(uint8_t*)0x7fff001fe6fe = 0x0;
    *(uint8_t*)0x7fff001fe6fd = 0x0;
    *(uint8_t*)0x7fff001fe6fc = 0x0;
    *(uint8_t*)0x7fff001fe6fb = 0x0;
    *(uint8_t*)0x7fff001fe6fa = 0x0;
    *(uint8_t*)0x7fff001fe6f9 = 0x0;
    *(uint64_t*)0x7fff001fe6f8 = v3100;

    // 0x180447db5: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3113;

    // 0x180447dc4: mov qword ptr [rbp - 0x7c8], rcx
    *(uint8_t*)0x7fff001fe66f = t148;
    *(uint8_t*)0x7fff001fe66e = t149;
    *(uint8_t*)0x7fff001fe66d = t150;
    *(uint8_t*)0x7fff001fe66c = t151;
    *(uint8_t*)0x7fff001fe66b = t152;
    *(uint8_t*)0x7fff001fe66a = t153;
    *(uint8_t*)0x7fff001fe669 = t154;
    *(uint64_t*)0x7fff001fe668 = v3126;

    // 0x180447dd3: mov qword ptr [rbp - 0x7d8], rcx
    *(uint8_t*)0x7fff001fe65f = 0x0;
    *(uint8_t*)0x7fff001fe65e = 0x0;
    *(uint8_t*)0x7fff001fe65d = 0x0;
    *(uint8_t*)0x7fff001fe65c = 0x0;
    *(uint8_t*)0x7fff001fe65b = 0x0;
    *(uint8_t*)0x7fff001fe65a = 0x0;
    *(uint8_t*)0x7fff001fe659 = 0x0;
    *(uint64_t*)0x7fff001fe658 = v3139;

    // 0x180447de2: mov qword ptr [rbp - 0x7d0], rcx
    *(uint8_t*)0x7fff001fe667 = 0x0;
    *(uint8_t*)0x7fff001fe666 = 0x0;
    *(uint8_t*)0x7fff001fe665 = 0x0;
    *(uint8_t*)0x7fff001fe664 = 0x0;
    *(uint8_t*)0x7fff001fe663 = 0x0;
    *(uint8_t*)0x7fff001fe662 = 0x0;
    *(uint8_t*)0x7fff001fe661 = 0x0;
    *(uint64_t*)0x7fff001fe660 = v3152;

    // 0x180447df1: mov qword ptr [rbp - 0x7e0], rcx
    *(uint8_t*)0x7fff001fe657 = 0x0;
    *(uint8_t*)0x7fff001fe656 = 0x0;
    *(uint8_t*)0x7fff001fe655 = 0x0;
    *(uint8_t*)0x7fff001fe654 = 0x0;
    *(uint8_t*)0x7fff001fe653 = 0x0;
    *(uint8_t*)0x7fff001fe652 = 0x0;
    *(uint8_t*)0x7fff001fe651 = 0x0;
    *(uint64_t*)0x7fff001fe650 = v3165;

    // 0x180447e3e: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fe64f = 0x0;
    *(uint8_t*)0x7fff001fe64e = 0x0;
    *(uint8_t*)0x7fff001fe64d = 0x0;
    *(uint8_t*)0x7fff001fe64c = 0x0;
    *(uint8_t*)0x7fff001fe64b = 0x0;
    *(uint8_t*)0x7fff001fe64a = 0x0;
    *(uint8_t*)0x7fff001fe649 = 0x0;
    *(uint8_t*)0x7fff001fe648 = 0x0;
    *(uint8_t*)0x7fff001fe647 = 0x0;
    *(uint8_t*)0x7fff001fe646 = 0x0;
    *(uint8_t*)0x7fff001fe645 = 0x0;
    *(uint8_t*)0x7fff001fe644 = 0x0;
    *(uint128_t*)0x7fff001fe640 = 0x0;

    // 0x180447e6d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3020;

    // 0x180447e8d: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001fe643 = 0x6;
    *(uint8_t*)0x7fff001fe642 = 0xe3;
    *(uint8_t*)0x7fff001fe641 = 0xc5;
    *(uint32_t*)0x7fff001fe640 = 0x6e3c561;

    // 0x180447eb0: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2877;

    // 0x180447ee1: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3431;

    // 0x180447ef9: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xd8;
    *(uint8_t*)0x7fff001fedb6 = 0x3d;
    *(uint8_t*)0x7fff001fedb5 = 0x89;
    *(uint8_t*)0x7fff001fedb4 = 0xf2;
    *(uint8_t*)0x7fff001fedb3 = 0x3d;
    *(uint8_t*)0x7fff001fedb2 = 0x7a;
    *(uint8_t*)0x7fff001fedb1 = 0x9c;
    *(uint64_t*)0x7fff001fedb0 = v3464;

    // 0x180447f01: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x6e3c561;

    // 0x180447f1b: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3496;

    // 0x180447f29: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v3511;

    // 0x180447f37: mov qword ptr [rbp - 0x528], rcx
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v3533;

    // 0x180447f4b: mov dword ptr [rbp - 0x420], ebx
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint8_t*)0x7fff001fea10 = 0x0;
    *(uint32_t*)0x7fff001fea10 = 0x0;

    // 0x180447f5a: mov qword ptr [rbp - 0x498], rdx
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v3585;

    // 0x180447f7e: mov qword ptr [rbp - 0x570], rdx
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v3632;

    // 0x180447f93: mov qword ptr [rbp - 0x548], rcx
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v3668;

    // 0x180447fa8: mov qword ptr [rbp - 0x550], rcx
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v3702;

    // 0x180447ffa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x6a;
    *(uint8_t*)0x7fff001fee1e = 0xcb;
    *(uint8_t*)0x7fff001fee1d = 0xa3;
    *(uint8_t*)0x7fff001fee1c = 0x6b;
    *(uint8_t*)0x7fff001fee1b = 0x2d;
    *(uint8_t*)0x7fff001fee1a = 0xea;
    *(uint8_t*)0x7fff001fee19 = 0x3b;
    *(uint64_t*)0x7fff001fee18 = v3417;

    // 0x180448016: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3824;

    // 0x180448024: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v3839;

    // 0x180448047: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v3886;

    // 0x180448092: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3973;

    // 0x1804480a6: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3993;

    // 0x1804480c8: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4034;

    // 0x1804480d6: mov qword ptr [rbp - 0x568], rcx
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v4057;

    // 0x1804480e4: mov qword ptr [rbp - 0x4d8], rcx
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v4077;

    // 0x1804480fa: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc1167242c6fd0fb0;

    // 0x180448102: mov dword ptr [rbp - 0x40c], edx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint32_t*)0x7fff001fea24 = 0x0;

    // 0x180448118: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3914;

    // 0x180448129: mov byte ptr [rbp - 0x20], r13b
    *(uint8_t*)0x7fff001fee10 = 0xe2;

    // 0x180448149: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x7c;
    *(uint8_t*)0x7fff001fecf6 = 0x53;
    *(uint8_t*)0x7fff001fecf5 = 0x7d;
    *(uint8_t*)0x7fff001fecf4 = 0x90;
    *(uint8_t*)0x7fff001fecf3 = 0xde;
    *(uint8_t*)0x7fff001fecf2 = 0x2b;
    *(uint8_t*)0x7fff001fecf1 = 0x3f;
    *(uint64_t*)0x7fff001fecf0 = v3938;

    // 0x18044815c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa0d78f4b1683fff;

    // 0x180448165: mov dword ptr [rbp - 0x410], edx
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint8_t*)0x7fff001fea20 = 0x0;
    *(uint32_t*)0x7fff001fea20 = 0x0;

    // 0x18044819b: mov qword ptr [rbp - 0x578], r12
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x7f;
    *(uint8_t*)0x7fff001fe8bc = 0xff;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x1f;
    *(uint8_t*)0x7fff001fe8b9 = 0xee;
    *(uint64_t*)0x7fff001fe8b8 = v2673;

    // 0x1804481b9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb8cfb23350ac9cf1;

    // 0x1804481c7: mov dword ptr [rbp - 0x408], edx
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint8_t*)0x7fff001fea28 = 0x0;
    *(uint32_t*)0x7fff001fea28 = 0x0;

    // 0x1804481d4: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v4364;

    // 0x1804481de: mov qword ptr [rbp - 0x538], r10
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v3628;

    // 0x1804481e9: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v4395;

    // 0x180448200: mov dword ptr [rbp - 0x424], eax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint32_t*)0x7fff001fea0c = 0x0;

    // 0x180448211: mov qword ptr [rbp - 0x520], rax
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v4449;

    // 0x180448267: mov qword ptr [rbp - 0x7c0], rcx
    *(uint8_t*)0x7fff001fe677 = 0x0;
    *(uint8_t*)0x7fff001fe676 = 0x0;
    *(uint8_t*)0x7fff001fe675 = 0x0;
    *(uint8_t*)0x7fff001fe674 = 0x0;
    *(uint8_t*)0x7fff001fe673 = 0x0;
    *(uint8_t*)0x7fff001fe672 = 0x0;
    *(uint8_t*)0x7fff001fe671 = 0x0;
    *(uint64_t*)0x7fff001fe670 = v4551;

    // 0x180448298: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804482a4: mov byte ptr [rbp - 0x38], dil
    *(uint8_t*)0x7fff001fedf8 = 0x0;

    // 0x1804482a8: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804482b8: mov qword ptr [rbp - 0x560], rdi
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v4689;

    // 0x1804482e9: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804482fb: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448304: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044831b: mov qword ptr [rbp - 0x558], rax
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v4852;

    // 0x180448377: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x180448382: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4888;

    // 0x180448394: mov dword ptr [rbp - 0x260], esi
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x1804483a3: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804483ac: mov qword ptr [rbp - 0x310], r9
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v5037;

    // 0x1804483b3: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804483c4: mov qword ptr [rbp - 0x308], rdi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v5089;

    // 0x1804483ee: mov dword ptr [rbp - 0x110], edi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1804483fe: mov dword ptr [rbp - 0x270], edi
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x18044840b: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448415: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448420: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044843b: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v5282;

    // 0x18044846d: mov qword ptr [rbp - 0x7b8], rcx
    *(uint8_t*)0x7fff001fe67f = 0x0;
    *(uint8_t*)0x7fff001fe67e = 0x0;
    *(uint8_t*)0x7fff001fe67d = 0x0;
    *(uint8_t*)0x7fff001fe67c = 0x0;
    *(uint8_t*)0x7fff001fe67b = 0x0;
    *(uint8_t*)0x7fff001fe67a = 0x0;
    *(uint8_t*)0x7fff001fe679 = 0x0;
    *(uint64_t*)0x7fff001fe678 = v5344;

    // 0x18044849c: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804484a5: mov byte ptr [rbp - 0x37], r9b
    *(uint8_t*)0x7fff001fedf9 = 0x0;

    // 0x1804484a9: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804484bd: mov qword ptr [rbp - 0x540], r9
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v5475;

    // 0x1804484e9: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804484f8: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804484ff: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448516: mov qword ptr [rbp - 0x530], rax
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v5641;

    // 0x18044854e: mov qword ptr [rbp - 0x7a0], rcx
    *(uint8_t*)0x7fff001fe697 = 0x0;
    *(uint8_t*)0x7fff001fe696 = 0x0;
    *(uint8_t*)0x7fff001fe695 = 0x0;
    *(uint8_t*)0x7fff001fe694 = 0x0;
    *(uint8_t*)0x7fff001fe693 = 0x0;
    *(uint8_t*)0x7fff001fe692 = 0x0;
    *(uint8_t*)0x7fff001fe691 = 0x0;
    *(uint64_t*)0x7fff001fe690 = v5705;

    // 0x180448570: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5747;

    // 0x18044857e: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5767;

    // 0x180448590: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4530;

    // 0x180448598: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5815;

    // 0x1804485a2: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5019;

    // 0x1804485b7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5857;

    // 0x1804485c8: mov byte ptr [rbp - 0x318], bl
    *(uint8_t*)0x7fff001feb18 = 0x0;

    // 0x1804485ce: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804485d3: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804485e7: mov qword ptr [rbp - 0x510], r10
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v5942;

    // 0x18044860d: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5987;

    // 0x18044861f: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v6014;

    // 0x180448633: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044863a: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448645: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044865c: mov qword ptr [rbp - 0x508], rax
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v6146;

    // 0x1804486f0: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb11041f554428087;

    // 0x1804486f8: mov dword ptr [rbp - 0x404], edx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint32_t*)0x7fff001fea2c = 0x0;

    // 0x180448708: mov qword ptr [rbp - 0x380], r15
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x61;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v6186;

    // 0x180448742: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x5;
    *(uint8_t*)0x7fff001fecee = 0x2d;
    *(uint8_t*)0x7fff001feced = 0x61;
    *(uint8_t*)0x7fff001fecec = 0x78;
    *(uint8_t*)0x7fff001feceb = 0xec;
    *(uint8_t*)0x7fff001fecea = 0xa;
    *(uint8_t*)0x7fff001fece9 = 0xaa;
    *(uint64_t*)0x7fff001fece8 = v6303;

    // 0x180448755: cmp r10, rax
    *(bytes<0>*)<sym> = 0x18a262584f9a22b5;

    // 0x18044875d: mov dword ptr [rbp - 0x3fc], ecx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint32_t*)0x7fff001fea34 = 0x0;

    // 0x1804487a0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1e9ce116c0ba9d37;

    // 0x1804487ab: mov dword ptr [rbp - 0x400], eax
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint8_t*)0x7fff001fea30 = 0x0;
    *(uint32_t*)0x7fff001fea30 = 0x0;

    // 0x1804487cf: mov byte ptr [rbp - 0x3a], al
    *(uint8_t*)0x7fff001fedf6 = 0x0;

    // 0x1804487ed: cmp al, r10b
    *(bytes<0>*)<sym> = 0x7;

    // 0x1804487f4: test al, al
    *(bytes<0>*)<sym> = 0x7;

    // 0x180448805: mov qword ptr [rbp - 0x770], r14
    *(uint8_t*)0x7fff001fe6c7 = 0x0;
    *(uint8_t*)0x7fff001fe6c6 = 0x0;
    *(uint8_t*)0x7fff001fe6c5 = 0x0;
    *(uint8_t*)0x7fff001fe6c4 = 0x0;
    *(uint8_t*)0x7fff001fe6c3 = 0x0;
    *(uint8_t*)0x7fff001fe6c2 = 0xdc;
    *(uint8_t*)0x7fff001fe6c1 = 0x78;
    *(uint64_t*)0x7fff001fe6c0 = v6660;

    // 0x180448830: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x3;

    // 0x180448837: test dl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x180448844: test cl, cl
    *(bytes<0>*)<sym> = 0x3;

    // 0x180448859: mov byte ptr [rbp - 0x39], r12b
    *(uint8_t*)0x7fff001fedf7 = 0x0;

    // 0x180448891: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v6901;

    // 0x1804488ae: test r10b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1804488b9: mov dword ptr [rbp - 0x340], r14d
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x1804488c0: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x5;

    // 0x1804488d2: mov dword ptr [rbp - 0x338], r10d
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x180448900: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044890a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448915: test r10b, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18044892e: mov dword ptr [rbp - 0x330], eax
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x0;
    *(uint32_t*)0x7fff001feb00 = 0x0;

    // 0x180448953: mov dword ptr [rbp - 0x41c], ecx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint32_t*)0x7fff001fea14 = 0x0;

    // 0x180448982: mov byte ptr [rbp - 0x320], dl
    *(uint8_t*)0x7fff001feb10 = 0x0;

    // 0x180448988: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044898d: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804489ac: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v7338;

    // 0x1804489ca: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804489d0: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804489da: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804489f9: mov dword ptr [rbp - 0x15c], eax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x180448a2e: mov qword ptr [rbp - 0x798], rcx
    *(uint8_t*)0x7fff001fe69f = 0x0;
    *(uint8_t*)0x7fff001fe69e = 0x0;
    *(uint8_t*)0x7fff001fe69d = 0x0;
    *(uint8_t*)0x7fff001fe69c = 0x0;
    *(uint8_t*)0x7fff001fe69b = 0x0;
    *(uint8_t*)0x7fff001fe69a = 0x0;
    *(uint8_t*)0x7fff001fe699 = 0x0;
    *(uint64_t*)0x7fff001fe698 = v7535;

    // 0x180448a5c: mov qword ptr [rbp - 0x218], rax
    *(uint64_t*)0x7fff001fec18 = v7602;

    // 0x180448a6d: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7629;

    // 0x180448a85: mov qword ptr [rbp - 0x210], rax
    *(uint64_t*)0x7fff001fec20 = v7666;

    // 0x180448a98: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v7695;

    // 0x180448a9f: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448aa9: mov byte ptr [rbp - 0x32], cl
    *(uint8_t*)0x7fff001fedfe = 0x0;

    // 0x180448aac: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448ac1: mov qword ptr [rbp - 0x500], rcx
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v7769;

    // 0x180448aeb: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v7831;

    // 0x180448b00: mov qword ptr [rbp - 0x228], r12
    *(uint64_t*)0x7fff001fec08 = v7860;

    // 0x180448b07: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448b0d: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448b1b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448b3e: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x180448b69: mov qword ptr [rbp - 0x768], rcx
    *(uint8_t*)0x7fff001fe6cf = 0x0;
    *(uint8_t*)0x7fff001fe6ce = 0x0;
    *(uint8_t*)0x7fff001fe6cd = 0x0;
    *(uint8_t*)0x7fff001fe6cc = 0x0;
    *(uint8_t*)0x7fff001fe6cb = 0x0;
    *(uint8_t*)0x7fff001fe6ca = 0x0;
    *(uint8_t*)0x7fff001fe6c9 = 0x0;
    *(uint64_t*)0x7fff001fe6c8 = v8024;

    // 0x180448b80: mov dword ptr [rbp - 0x238], eax
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x180448b8e: mov dword ptr [rbp - 0x230], eax
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x180448b9f: mov dword ptr [rbp - 0x250], eax
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x180448bb9: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448bc2: mov byte ptr [rbp - 0x2f], cl
    *(uint8_t*)0x7fff001fee01 = 0x5;

    // 0x180448bc5: cmp bl, cl
    *(bytes<0>*)<sym> = 0xfb;

    // 0x180448bd7: mov qword ptr [rbp - 0x4f8], rdx
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v8203;

    // 0x180448c02: mov dword ptr [rbp - 0x248], edx
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x180448c13: mov dword ptr [rbp - 0x240], esi
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x180448c1f: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448c27: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448c30: test r12b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448c48: mov qword ptr [rbp - 0x4f0], rax
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v8401;

    // 0x180448c7c: mov qword ptr [rbp - 0x7a8], rdx
    *(uint8_t*)0x7fff001fe68f = 0x0;
    *(uint8_t*)0x7fff001fe68e = 0x0;
    *(uint8_t*)0x7fff001fe68d = 0x0;
    *(uint8_t*)0x7fff001fe68c = 0x0;
    *(uint8_t*)0x7fff001fe68b = 0x0;
    *(uint8_t*)0x7fff001fe68a = 0x0;
    *(uint8_t*)0x7fff001fe689 = 0x0;
    *(uint64_t*)0x7fff001fe688 = v8465;

    // 0x180448ca6: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v8053;

    // 0x180448cae: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448cb6: mov byte ptr [rbp - 0x35], dl
    *(uint8_t*)0x7fff001fedfb = 0x0;

    // 0x180448cb9: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448ccc: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8603;

    // 0x180448cf5: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448d06: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448d0e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448d28: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8767;

    // 0x180448d5e: mov qword ptr [rbp - 0x760], rdx
    *(uint8_t*)0x7fff001fe6d7 = 0x0;
    *(uint8_t*)0x7fff001fe6d6 = 0x0;
    *(uint8_t*)0x7fff001fe6d5 = 0x0;
    *(uint8_t*)0x7fff001fe6d4 = 0x0;
    *(uint8_t*)0x7fff001fe6d3 = 0x0;
    *(uint8_t*)0x7fff001fe6d2 = 0x0;
    *(uint8_t*)0x7fff001fe6d1 = 0x0;
    *(uint64_t*)0x7fff001fe6d0 = v8833;

    // 0x180448d93: test cl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x180448d9f: mov byte ptr [rbp - 0x2e], al
    *(uint8_t*)0x7fff001fee02 = 0x5;

    // 0x180448da2: cmp sil, al
    *(bytes<0>*)<sym> = 0xfb;

    // 0x180448db8: mov qword ptr [rbp - 0x4e8], rsi
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v8975;

    // 0x180448de5: test r13b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x180448df6: cmp bl, dl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x180448dfb: test r12b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x180448e11: mov qword ptr [rbp - 0x4e0], rax
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v9126;

    // 0x180448e48: mov qword ptr [rbp - 0x7b0], rdx
    *(uint8_t*)0x7fff001fe687 = 0x0;
    *(uint8_t*)0x7fff001fe686 = 0x0;
    *(uint8_t*)0x7fff001fe685 = 0x0;
    *(uint8_t*)0x7fff001fe684 = 0x0;
    *(uint8_t*)0x7fff001fe683 = 0x0;
    *(uint8_t*)0x7fff001fe682 = 0x0;
    *(uint8_t*)0x7fff001fe681 = 0x0;
    *(uint64_t*)0x7fff001fe680 = v9176;

    // 0x180448e75: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448e81: mov byte ptr [rbp - 0x36], bl
    *(uint8_t*)0x7fff001fedfa = 0x0;

    // 0x180448e84: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448ea2: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9304;

    // 0x180448ec4: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448ed6: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448edc: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180448ef9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9437;

    // 0x180448f8a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5d3ebd3a66aafa5f;

    // 0x180448f92: mov dword ptr [rbp - 0x3f4], edx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint32_t*)0x7fff001fea3c = 0x0;

    // 0x180448fa5: mov qword ptr [rbp - 0x378], r9
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x1d;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0xc5;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v9477;

    // 0x180448fd9: mov qword ptr [rbp - 0x370], r10
    *(uint8_t*)0x7fff001feac7 = 0x5e;
    *(uint8_t*)0x7fff001feac6 = 0x99;
    *(uint8_t*)0x7fff001feac5 = 0x8e;
    *(uint8_t*)0x7fff001feac4 = 0xcb;
    *(uint8_t*)0x7fff001feac3 = 0x6e;
    *(uint8_t*)0x7fff001feac2 = 0xf5;
    *(uint8_t*)0x7fff001feac1 = 0x54;
    *(uint64_t*)0x7fff001feac0 = v9592;

    // 0x180448fef: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc97f6a6ab9a873fa;

    // 0x180448ff7: mov dword ptr [rbp - 0x3f0], ecx
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint8_t*)0x7fff001fea40 = 0x0;
    *(uint32_t*)0x7fff001fea40 = 0x0;

    // 0x18044903a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2d126e45f5db369c;

    // 0x180449045: mov dword ptr [rbp - 0x3ec], eax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint32_t*)0x7fff001fea44 = 0x0;

    // 0x18044908f: cmp bl, cl
    *(bytes<0>*)<sym> = 0x3;

    // 0x180449095: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1804490c2: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x4;

    // 0x1804490c9: test dil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1804490d7: test dl, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x180449119: mov qword ptr [rbp - 0x790], rcx
    *(uint8_t*)0x7fff001fe6a7 = 0x0;
    *(uint8_t*)0x7fff001fe6a6 = 0x0;
    *(uint8_t*)0x7fff001fe6a5 = 0x0;
    *(uint8_t*)0x7fff001fe6a4 = 0x0;
    *(uint8_t*)0x7fff001fe6a3 = 0x0;
    *(uint8_t*)0x7fff001fe6a2 = 0x0;
    *(uint8_t*)0x7fff001fe6a1 = 0x0;
    *(uint64_t*)0x7fff001fe6a0 = v10157;

    // 0x180449120: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449129: mov dword ptr [rbp - 0x3bc], edx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint32_t*)0x7fff001fea74 = 0x0;

    // 0x18044912f: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449136: mov qword ptr [rbp - 0x448], r8
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v10208;

    // 0x18044915a: mov dword ptr [rbp - 0x3b8], edi
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint8_t*)0x7fff001fea78 = 0x0;
    *(uint32_t*)0x7fff001fea78 = 0x0;

    // 0x180449166: mov dword ptr [rbp - 0x418], edi
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint8_t*)0x7fff001fea18 = 0x0;
    *(uint32_t*)0x7fff001fea18 = 0x0;

    // 0x18044917b: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449186: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449191: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804491b1: mov dword ptr [rbp - 0x3b4], eax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint32_t*)0x7fff001fea7c = 0x0;

    // 0x1804491ba: mov dword ptr [rbp - 0x414], eax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint32_t*)0x7fff001fea1c = 0x0;

    // 0x18044920a: test sil, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x180449215: mov dword ptr [rbp - 0x3c8], r8d
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint8_t*)0x7fff001fea68 = 0x0;
    *(uint32_t*)0x7fff001fea68 = 0x0;

    // 0x18044921c: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x6;

    // 0x18044922d: mov dword ptr [rbp - 0x3c4], edi
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint32_t*)0x7fff001fea6c = 0x0;

    // 0x180449252: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044925b: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449266: test dil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18044927f: mov dword ptr [rbp - 0x3c0], eax
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint8_t*)0x7fff001fea70 = 0x0;
    *(uint32_t*)0x7fff001fea70 = 0x0;

    // 0x1804492b4: mov qword ptr [rbp - 0x750], rcx
    *(uint8_t*)0x7fff001fe6e7 = 0x0;
    *(uint8_t*)0x7fff001fe6e6 = 0x0;
    *(uint8_t*)0x7fff001fe6e5 = 0x0;
    *(uint8_t*)0x7fff001fe6e4 = 0x0;
    *(uint8_t*)0x7fff001fe6e3 = 0x0;
    *(uint8_t*)0x7fff001fe6e2 = 0x0;
    *(uint8_t*)0x7fff001fe6e1 = 0x0;
    *(uint64_t*)0x7fff001fe6e0 = v10818;

    // 0x1804492dd: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180449309: mov byte ptr [rbp - 0x2c], bl
    *(uint8_t*)0x7fff001fee04 = 0x6;

    // 0x18044930c: cmp sil, bl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x180449313: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449329: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10996;

    // 0x18044934e: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v11054;

    // 0x18044936b: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449375: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449383: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804493a1: mov dword ptr [rbp - 0x220], ebx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1804493d7: mov qword ptr [rbp - 0x758], r9
    *(uint8_t*)0x7fff001fe6df = 0x0;
    *(uint8_t*)0x7fff001fe6de = 0x0;
    *(uint8_t*)0x7fff001fe6dd = 0x0;
    *(uint8_t*)0x7fff001fe6dc = 0x0;
    *(uint8_t*)0x7fff001fe6db = 0x0;
    *(uint8_t*)0x7fff001fe6da = 0x0;
    *(uint8_t*)0x7fff001fe6d9 = 0x0;
    *(uint64_t*)0x7fff001fe6d8 = v11253;

    // 0x1804493ff: mov byte ptr [rbp - 0x2d], r10b
    *(uint8_t*)0x7fff001fee03 = 0x0;

    // 0x180449403: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044940a: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044941f: mov qword ptr [rbp - 0x238], r14
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11375;

    // 0x180449453: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044945d: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044946b: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449489: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11541;

    // 0x1804494b4: mov qword ptr [rbp - 0x780], r9
    *(uint8_t*)0x7fff001fe6b7 = 0x0;
    *(uint8_t*)0x7fff001fe6b6 = 0x0;
    *(uint8_t*)0x7fff001fe6b5 = 0x0;
    *(uint8_t*)0x7fff001fe6b4 = 0x0;
    *(uint8_t*)0x7fff001fe6b3 = 0x0;
    *(uint8_t*)0x7fff001fe6b2 = 0x0;
    *(uint8_t*)0x7fff001fe6b1 = 0x0;
    *(uint64_t*)0x7fff001fe6b0 = v11589;

    // 0x1804494e1: mov byte ptr [rbp - 0x33], dil
    *(uint8_t*)0x7fff001fedfd = 0x0;

    // 0x1804494e5: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804494ec: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449501: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11709;

    // 0x180449521: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449526: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449532: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044954c: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11844;

    // 0x18044957e: mov qword ptr [rbp - 0x788], rcx
    *(uint8_t*)0x7fff001fe6af = 0x0;
    *(uint8_t*)0x7fff001fe6ae = 0x0;
    *(uint8_t*)0x7fff001fe6ad = 0x0;
    *(uint8_t*)0x7fff001fe6ac = 0x0;
    *(uint8_t*)0x7fff001fe6ab = 0x0;
    *(uint8_t*)0x7fff001fe6aa = 0x0;
    *(uint8_t*)0x7fff001fe6a9 = 0x0;
    *(uint64_t*)0x7fff001fe6a8 = v11892;

    // 0x1804495a0: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804495ab: mov byte ptr [rbp - 0x34], cl
    *(uint8_t*)0x7fff001fedfc = 0x0;

    // 0x1804495ae: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804495cc: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v12009;

    // 0x1804495fa: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449603: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044960b: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044962c: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12163;

    // 0x180449665: mov qword ptr [rbp - 0x748], rcx
    *(uint8_t*)0x7fff001fe6ef = 0x0;
    *(uint8_t*)0x7fff001fe6ee = 0x0;
    *(uint8_t*)0x7fff001fe6ed = 0x0;
    *(uint8_t*)0x7fff001fe6ec = 0x0;
    *(uint8_t*)0x7fff001fe6eb = 0x0;
    *(uint8_t*)0x7fff001fe6ea = 0x0;
    *(uint8_t*)0x7fff001fe6e9 = 0x0;
    *(uint64_t*)0x7fff001fe6e8 = v12227;

    // 0x180449698: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804496a3: mov byte ptr [rbp - 0x2b], bl
    *(uint8_t*)0x7fff001fee05 = 0x0;

    // 0x1804496a6: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804496ba: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v12360;

    // 0x1804496e7: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804496ee: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804496f9: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449710: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v12522;

    // 0x18044979e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2c17e45e5c398a20;

    // 0x1804497a6: mov dword ptr [rbp - 0x3e8], ecx
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint8_t*)0x7fff001fea48 = 0x0;
    *(uint32_t*)0x7fff001fea48 = 0x0;

    // 0x1804497b6: mov qword ptr [rbp - 0x288], r11
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x6;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12551;

    // 0x1804497e6: mov qword ptr [rbp - 0x290], r10
    *(uint8_t*)0x7fff001feba7 = 0xb0;
    *(uint8_t*)0x7fff001feba6 = 0xcb;
    *(uint8_t*)0x7fff001feba5 = 0xa3;
    *(uint8_t*)0x7fff001feba4 = 0xe;
    *(uint8_t*)0x7fff001feba3 = 0x8f;
    *(uint8_t*)0x7fff001feba2 = 0x47;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v12666;

    // 0x1804497f9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7d7ec9289cb2e3a9;

    // 0x180449802: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12806;

    // 0x180449851: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x60eb5fdf6d557a13;

    // 0x18044985c: mov dword ptr [rbp - 0x3e4], eax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint32_t*)0x7fff001fea4c = 0x0;

    // 0x180449888: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x6e3c561;

    // 0x18044991a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13015;

    // 0x1804499dc: movdqu xmmword ptr [rsi + r10], xmm1
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint8_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint128_t*)0x7fff001ff1b0 = 0x0;

    // 0x180449a03: movdqu xmmword ptr [rsi + r10], xmm0
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint8_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint128_t*)0x7fff001ff1a0 = 0x0;

    // 0x180449a37: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v13400;

    // 0x180449a76: mov qword ptr [rdx + r10], rsi
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v13461;

    // 0x180449a99: mov byte ptr [rax + r10], cl
    *(uint8_t*)0x7fff001ff080 = 0x0;

    // 0x180449add: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v13579;

    // 0x180449b0e: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180449b16: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449c6b: mov byte ptr [rbp - 0x170], al
    *(uint8_t*)0x7fff001fecc0 = 0x4c;

    // 0x180449c7a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14083;

    // 0x180449ca9: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14134;

    // 0x180449cbd: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v14149;

    // 0x180449cd1: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v14169;

    // 0x180449ce7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v14198;

    // 0x180449d12: cmp rcx, rax
    *(bytes<0>*)<sym> = v14234;

    // 0x180449d22: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v14271;

    // 0x180449d53: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v14309;

    // 0x180449d89: mov qword ptr [rbp - 0x778], r11
    *(uint8_t*)0x7fff001fe6bf = 0x0;
    *(uint8_t*)0x7fff001fe6be = 0x0;
    *(uint8_t*)0x7fff001fe6bd = 0x0;
    *(uint8_t*)0x7fff001fe6bc = 0x0;
    *(uint8_t*)0x7fff001fe6bb = 0x0;
    *(uint8_t*)0x7fff001fe6ba = 0x0;
    *(uint8_t*)0x7fff001fe6b9 = 0x0;
    *(uint64_t*)0x7fff001fe6b8 = v13602;

    // 0x180449dd1: cmp rbx, r11
    *(bytes<0>*)<sym> = v14379;

    // 0x180449e15: cmp rbx, r11
    *(bytes<0>*)<sym> = v14616;

    // 0x180449e47: cmp r8, r9
    *(bytes<0>*)<sym> = v14678;

    // 0x180449e71: cmp rcx, rsi
    *(bytes<0>*)<sym> = v14741;

    // 0x180449e77: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14741;

    // 0x180449e86: mov qword ptr [rbp - 0x648], r12
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v14793;

    // 0x180449e97: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v14827;

    // 0x180449ea0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14845;

    // 0x180449ea4: cmp rsi, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180449eb0: mov qword ptr [rbp - 0x650], rax
    *(uint8_t*)0x7fff001fe7e7 = 0x0;
    *(uint8_t*)0x7fff001fe7e6 = 0x0;
    *(uint8_t*)0x7fff001fe7e5 = 0x0;
    *(uint8_t*)0x7fff001fe7e4 = 0x0;
    *(uint8_t*)0x7fff001fe7e3 = 0x0;
    *(uint8_t*)0x7fff001fe7e2 = 0x0;
    *(uint8_t*)0x7fff001fe7e1 = 0x0;
    *(uint64_t*)0x7fff001fe7e0 = v14873;

    // 0x180449ff1: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v15220;

    // 0x18044a003: mov qword ptr [rbp - 0x1f0], rax
    *(uint64_t*)0x7fff001fec40 = v15238;

    // 0x18044a00e: mov qword ptr [rbp - 0x470], rcx
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v15255;

    // 0x18044a023: mov dword ptr [rbp - 0x3f8], ecx
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint8_t*)0x7fff001fea38 = 0x0;
    *(uint32_t*)0x7fff001fea38 = 0x0;

    // 0x18044a032: mov qword ptr [rbp - 0x4c8], rcx
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v15309;

    // 0x18044a04c: mov qword ptr [rbp - 0x430], rcx
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v15352;

    // 0x18044a066: mov qword ptr [rbp - 0x4a8], rcx
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v15395;

    // 0x18044a07b: mov qword ptr [rbp - 0x4d0], rcx
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v15429;

    // 0x18044a0b4: mov qword ptr [rbp - 0x4a0], rcx
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v15497;

    // 0x18044a0df: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15531;

    // 0x18044a13c: mov byte ptr [rbp - 0x168], cl
    *(uint8_t*)0x7fff001fecc8 = 0x1;

    // 0x18044a153: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v15696;

    // 0x18044a19c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0x2c;
    *(uint8_t*)0x7fff001fed65 = 0xd5;
    *(uint8_t*)0x7fff001fed64 = 0xce;
    *(uint8_t*)0x7fff001fed63 = 0x1d;
    *(uint8_t*)0x7fff001fed62 = 0x74;
    *(uint8_t*)0x7fff001fed61 = 0xbf;
    *(uint64_t*)0x7fff001fed60 = v15775;

    // 0x18044a217: mov qword ptr [rbp - 0x610], rdi
    *(uint8_t*)0x7fff001fe827 = 0xef;
    *(uint8_t*)0x7fff001fe826 = 0x4a;
    *(uint8_t*)0x7fff001fe825 = 0x87;
    *(uint8_t*)0x7fff001fe824 = 0x49;
    *(uint8_t*)0x7fff001fe823 = 0x14;
    *(uint8_t*)0x7fff001fe822 = 0x91;
    *(uint8_t*)0x7fff001fe821 = 0x8a;
    *(uint64_t*)0x7fff001fe820 = v15916;

    // 0x18044a243: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xe7;
    *(uint8_t*)0x7fff001fed8e = 0xed;
    *(uint8_t*)0x7fff001fed8d = 0x97;
    *(uint8_t*)0x7fff001fed8c = 0xcd;
    *(uint8_t*)0x7fff001fed8b = 0x8;
    *(uint8_t*)0x7fff001fed8a = 0xcb;
    *(uint8_t*)0x7fff001fed89 = 0x86;
    *(uint64_t*)0x7fff001fed88 = v15959;

    // 0x18044a251: mov qword ptr [rbp - 0x4c0], rcx
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v15976;

    // 0x18044a266: mov qword ptr [rbp - 0x658], rsi
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint64_t*)0x7fff001fe7d8 = v15998;

    // 0x18044a270: mov qword ptr [rbp - 0x490], r12
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v15214;

    // 0x18044a27c: mov qword ptr [rbp - 0x488], rdx
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v16029;

    // 0x18044a291: mov dword ptr [rbp - 0x3dc], edx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint32_t*)0x7fff001fea54 = 0x0;

    // 0x18044a2aa: mov qword ptr [rbp - 0x2c8], r12
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v16104;

    // 0x18044a2e3: mov qword ptr [rbp - 0x2a0], r8
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v16171;

    // 0x18044a2ed: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v16189;

    // 0x18044a303: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x1d;
    *(uint8_t*)0x7fff001fed92 = 0x64;
    *(uint8_t*)0x7fff001fed91 = 0x9a;
    *(uint32_t*)0x7fff001fed90 = 0x1d649adf;

    // 0x18044a310: mov qword ptr [rbp - 0x700], rcx
    *(uint8_t*)0x7fff001fe737 = 0x0;
    *(uint8_t*)0x7fff001fe736 = 0x0;
    *(uint8_t*)0x7fff001fe735 = 0x0;
    *(uint8_t*)0x7fff001fe734 = 0x0;
    *(uint8_t*)0x7fff001fe733 = 0x0;
    *(uint8_t*)0x7fff001fe732 = 0x0;
    *(uint8_t*)0x7fff001fe731 = 0x0;
    *(uint64_t*)0x7fff001fe730 = v16233;

    // 0x18044a338: test cl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18044a345: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16310;

    // 0x18044a34c: cmp sil, r14b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18044a35f: mov qword ptr [rbp - 0x640], rsi
    *(uint8_t*)0x7fff001fe7f7 = 0x0;
    *(uint8_t*)0x7fff001fe7f6 = 0x0;
    *(uint8_t*)0x7fff001fe7f5 = 0x0;
    *(uint8_t*)0x7fff001fe7f4 = 0x0;
    *(uint8_t*)0x7fff001fe7f3 = 0x0;
    *(uint8_t*)0x7fff001fe7f2 = 0x0;
    *(uint8_t*)0x7fff001fe7f1 = 0x0;
    *(uint64_t*)0x7fff001fe7f0 = v16362;

    // 0x18044a390: cmp bl, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x18044a39b: test bl, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18044a3a6: test sil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18044a3c3: mov qword ptr [rbp - 0x630], rsi
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint64_t*)0x7fff001fe800 = v16525;

    // 0x18044a403: mov qword ptr [rbp - 0x710], rdx
    *(uint8_t*)0x7fff001fe727 = 0x0;
    *(uint8_t*)0x7fff001fe726 = 0x0;
    *(uint8_t*)0x7fff001fe725 = 0x0;
    *(uint8_t*)0x7fff001fe724 = 0x0;
    *(uint8_t*)0x7fff001fe723 = 0x0;
    *(uint8_t*)0x7fff001fe722 = 0x0;
    *(uint8_t*)0x7fff001fe721 = 0x0;
    *(uint64_t*)0x7fff001fe720 = v16556;

    // 0x18044a431: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a43a: mov byte ptr [rbp - 0x298], sil
    *(uint8_t*)0x7fff001feb98 = 0x0;

    // 0x18044a441: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a454: mov qword ptr [rbp - 0x480], rsi
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v16712;

    // 0x18044a47e: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a490: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a498: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a4b3: mov qword ptr [rbp - 0x478], rcx
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v16878;

    // 0x18044a4e4: mov qword ptr [rbp - 0x718], rsi
    *(uint8_t*)0x7fff001fe71f = 0x0;
    *(uint8_t*)0x7fff001fe71e = 0x0;
    *(uint8_t*)0x7fff001fe71d = 0x0;
    *(uint8_t*)0x7fff001fe71c = 0x0;
    *(uint8_t*)0x7fff001fe71b = 0x0;
    *(uint8_t*)0x7fff001fe71a = 0x0;
    *(uint8_t*)0x7fff001fe719 = 0x0;
    *(uint64_t*)0x7fff001fe718 = v16940;

    // 0x18044a517: mov byte ptr [rbp - 0x2b8], bl
    *(uint8_t*)0x7fff001feb78 = 0x0;

    // 0x18044a51d: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a523: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a534: mov qword ptr [rbp - 0x4b8], rsi
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v17069;

    // 0x18044a560: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a572: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a57a: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a595: mov qword ptr [rbp - 0x4b0], rcx
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v17235;

    // 0x18044a5eb: mov dword ptr [rbp - 0x1d8], ecx
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x18044a605: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16542;

    // 0x18044a610: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v17392;

    // 0x18044a61a: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17275;

    // 0x18044a62c: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v17432;

    // 0x18044a639: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17288;

    // 0x18044a644: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a64d: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v17481;

    // 0x18044a654: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a66a: mov qword ptr [rbp - 0x668], rsi
    *(uint8_t*)0x7fff001fe7cf = 0x0;
    *(uint8_t*)0x7fff001fe7ce = 0x0;
    *(uint8_t*)0x7fff001fe7cd = 0x0;
    *(uint8_t*)0x7fff001fe7cc = 0x0;
    *(uint8_t*)0x7fff001fe7cb = 0x0;
    *(uint8_t*)0x7fff001fe7ca = 0x0;
    *(uint8_t*)0x7fff001fe7c9 = 0x0;
    *(uint64_t*)0x7fff001fe7c8 = v17535;

    // 0x18044a68d: mov qword ptr [rbp - 0x200], rax
    *(uint64_t*)0x7fff001fec30 = v17578;

    // 0x18044a6a2: mov qword ptr [rbp - 0x1f8], r9
    *(uint64_t*)0x7fff001fec38 = v17607;

    // 0x18044a6b7: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a6be: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a6cc: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a6e5: mov qword ptr [rbp - 0x660], rcx
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x0;
    *(uint8_t*)0x7fff001fe7d4 = 0x0;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x0;
    *(uint8_t*)0x7fff001fe7d1 = 0x0;
    *(uint64_t*)0x7fff001fe7d0 = v17739;

    // 0x18044a710: mov qword ptr [rbp - 0x208], r11
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v17768;

    // 0x18044a761: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xe;
    *(uint8_t*)0x7fff001fed3e = 0x5f;
    *(uint8_t*)0x7fff001fed3d = 0xac;
    *(uint8_t*)0x7fff001fed3c = 0x99;
    *(uint8_t*)0x7fff001fed3b = 0xa4;
    *(uint8_t*)0x7fff001fed3a = 0x46;
    *(uint8_t*)0x7fff001fed39 = 0xbc;
    *(uint64_t*)0x7fff001fed38 = v17883;

    // 0x18044a772: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x64;
    *(uint8_t*)0x7fff001fed2e = 0xfa;
    *(uint8_t*)0x7fff001fed2d = 0xa9;
    *(uint8_t*)0x7fff001fed2c = 0x98;
    *(uint8_t*)0x7fff001fed2b = 0x30;
    *(uint8_t*)0x7fff001fed2a = 0x2c;
    *(uint8_t*)0x7fff001fed29 = 0x80;
    *(uint64_t*)0x7fff001fed28 = v17909;

    // 0x18044a79e: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x3;

    // 0x18044a7a5: test cl, cl
    *(bytes<0>*)<sym> = 0x3;

    // 0x18044a7d2: cmp dl, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x18044a7dc: test dil, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x18044a7ea: test dl, dl
    *(bytes<0>*)<sym> = 0x7;

    // 0x18044a810: mov qword ptr [rbp - 0x438], r10
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v18205;

    // 0x18044a83a: mov qword ptr [rbp - 0x6c8], rcx
    *(uint8_t*)0x7fff001fe76f = 0x0;
    *(uint8_t*)0x7fff001fe76e = 0x0;
    *(uint8_t*)0x7fff001fe76d = 0x0;
    *(uint8_t*)0x7fff001fe76c = 0x0;
    *(uint8_t*)0x7fff001fe76b = 0x0;
    *(uint8_t*)0x7fff001fe76a = 0x0;
    *(uint8_t*)0x7fff001fe769 = 0x0;
    *(uint64_t*)0x7fff001fe768 = v18265;

    // 0x18044a856: mov dword ptr [rbp - 0x3a4], edi
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint32_t*)0x7fff001fea8c = 0x0;

    // 0x18044a85c: cmp dl, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x18044a863: test r8b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x18044a87d: mov dword ptr [rbp - 0x3a0], r11d
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint8_t*)0x7fff001fea90 = 0x0;
    *(uint32_t*)0x7fff001fea90 = 0x0;

    // 0x18044a88b: mov dword ptr [rbp - 0x3d8], r11d
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint8_t*)0x7fff001fea58 = 0x0;
    *(uint32_t*)0x7fff001fea58 = 0x0;

    // 0x18044a8af: test sil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18044a8c1: cmp bl, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x18044a8c6: test r8b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18044a8de: mov dword ptr [rbp - 0x39c], ecx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint32_t*)0x7fff001fea94 = 0x0;

    // 0x18044a8e7: mov dword ptr [rbp - 0x3d4], ecx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint32_t*)0x7fff001fea5c = 0x0;

    // 0x18044a910: mov qword ptr [rbp - 0x6d0], rdi
    *(uint8_t*)0x7fff001fe767 = 0x0;
    *(uint8_t*)0x7fff001fe766 = 0x0;
    *(uint8_t*)0x7fff001fe765 = 0x0;
    *(uint8_t*)0x7fff001fe764 = 0x0;
    *(uint8_t*)0x7fff001fe763 = 0x0;
    *(uint8_t*)0x7fff001fe762 = 0x0;
    *(uint8_t*)0x7fff001fe761 = 0x0;
    *(uint64_t*)0x7fff001fe760 = v18600;

    // 0x18044a93d: test dl, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x18044a949: mov byte ptr [rbp - 0x22], al
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x18044a94c: cmp sil, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x18044a95f: mov qword ptr [rbp - 0x450], rdx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v18738;

    // 0x18044a983: test dl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18044a993: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a99e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044a9b5: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x18044a9e7: mov dword ptr [rbp - 0x3e0], ecx
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint8_t*)0x7fff001fea50 = 0x0;
    *(uint32_t*)0x7fff001fea50 = 0x0;

    // 0x18044aa16: mov byte ptr [rbp - 0x2a8], sil
    *(uint8_t*)0x7fff001feb88 = 0x0;

    // 0x18044aa1d: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044aa24: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044aa36: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v19093;

    // 0x18044aa60: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044aa66: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044aa71: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044aa88: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x18044aac1: mov qword ptr [rbp - 0x6d8], rcx
    *(uint8_t*)0x7fff001fe75f = 0x0;
    *(uint8_t*)0x7fff001fe75e = 0x0;
    *(uint8_t*)0x7fff001fe75d = 0x0;
    *(uint8_t*)0x7fff001fe75c = 0x0;
    *(uint8_t*)0x7fff001fe75b = 0x0;
    *(uint8_t*)0x7fff001fe75a = 0x0;
    *(uint8_t*)0x7fff001fe759 = 0x0;
    *(uint64_t*)0x7fff001fe758 = v19306;

    // 0x18044aad6: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v19337;

    // 0x18044aaee: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16544;

    // 0x18044aaf9: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v19392;

    // 0x18044ab12: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ab1d: mov byte ptr [rbp - 0x26], al
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x18044ab20: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ab35: mov qword ptr [rbp - 0x460], rcx
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v19495;

    // 0x18044ab6f: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ab82: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ab8a: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044aba5: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v19677;

    // 0x18044abd5: mov qword ptr [rbp - 0x6f8], rcx
    *(uint8_t*)0x7fff001fe73f = 0x0;
    *(uint8_t*)0x7fff001fe73e = 0x0;
    *(uint8_t*)0x7fff001fe73d = 0x0;
    *(uint8_t*)0x7fff001fe73c = 0x0;
    *(uint8_t*)0x7fff001fe73b = 0x0;
    *(uint8_t*)0x7fff001fe73a = 0x0;
    *(uint8_t*)0x7fff001fe739 = 0x0;
    *(uint64_t*)0x7fff001fe738 = v19725;

    // 0x18044abfb: mov byte ptr [rbp - 0x2a], al
    *(uint8_t*)0x7fff001fee06 = 0x0;

    // 0x18044abfe: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ac03: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ac25: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v19844;

    // 0x18044ac4d: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ac55: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ac60: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ac7e: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v19996;

    // 0x18044aca9: mov qword ptr [rbp - 0x708], rcx
    *(uint8_t*)0x7fff001fe72f = 0x0;
    *(uint8_t*)0x7fff001fe72e = 0x0;
    *(uint8_t*)0x7fff001fe72d = 0x0;
    *(uint8_t*)0x7fff001fe72c = 0x0;
    *(uint8_t*)0x7fff001fe72b = 0x0;
    *(uint8_t*)0x7fff001fe72a = 0x0;
    *(uint8_t*)0x7fff001fe729 = 0x0;
    *(uint64_t*)0x7fff001fe728 = v20042;

    // 0x18044accf: mov byte ptr [rbp - 0x2b0], al
    *(uint8_t*)0x7fff001feb80 = 0x0;

    // 0x18044acd5: cmp r13b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044acdb: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044acf4: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v20157;

    // 0x18044ad12: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ad25: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ad2d: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ad45: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v20305;

    // 0x18044ad7e: mov qword ptr [rbp - 0x6e8], rdx
    *(uint8_t*)0x7fff001fe74f = 0x0;
    *(uint8_t*)0x7fff001fe74e = 0x0;
    *(uint8_t*)0x7fff001fe74d = 0x0;
    *(uint8_t*)0x7fff001fe74c = 0x0;
    *(uint8_t*)0x7fff001fe74b = 0x0;
    *(uint8_t*)0x7fff001fe74a = 0x0;
    *(uint8_t*)0x7fff001fe749 = 0x0;
    *(uint64_t*)0x7fff001fe748 = v20371;

    // 0x18044adad: mov byte ptr [rbp - 9], dl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x18044adb0: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044adb5: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044adc6: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v20498;

    // 0x18044adf1: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ae02: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ae0a: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044ae21: mov qword ptr [rbp - 0x468], rax
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v20664;

    // 0x18044ae9d: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x54;
    *(uint8_t*)0x7fff001fede6 = 0xfc;
    *(uint8_t*)0x7fff001fede5 = 0x9e;
    *(uint8_t*)0x7fff001fede4 = 0x6d;
    *(uint8_t*)0x7fff001fede3 = 0x98;
    *(uint8_t*)0x7fff001fede2 = 0x8e;
    *(uint8_t*)0x7fff001fede1 = 0x16;
    *(uint64_t*)0x7fff001fede0 = v20808;

    // 0x18044aead: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x98;
    *(uint8_t*)0x7fff001fed36 = 0x9e;
    *(uint8_t*)0x7fff001fed35 = 0x2a;
    *(uint8_t*)0x7fff001fed34 = 0x18;
    *(uint8_t*)0x7fff001fed33 = 0x7c;
    *(uint8_t*)0x7fff001fed32 = 0xd4;
    *(uint8_t*)0x7fff001fed31 = 0xa1;
    *(uint64_t*)0x7fff001fed30 = v20832;

    // 0x18044aecd: mov byte ptr [rbp - 0x31], dl
    *(uint8_t*)0x7fff001fedff = 0x0;

    // 0x18044aef7: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044aefe: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044af0d: mov qword ptr [rbp - 0x6a8], r9
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x0;
    *(uint8_t*)0x7fff001fe78b = 0x0;
    *(uint8_t*)0x7fff001fe78a = 0x0;
    *(uint8_t*)0x7fff001fe789 = 0x0;
    *(uint64_t*)0x7fff001fe788 = v20965;

    // 0x18044af36: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044af3d: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044af4a: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044af60: mov byte ptr [rbp - 0x30], r8b
    *(uint8_t*)0x7fff001fee00 = 0x0;

    // 0x18044af78: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v21141;

    // 0x18044af98: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v21183;

    // 0x18044afb7: mov qword ptr [rbp - 0x6c0], rcx
    *(uint8_t*)0x7fff001fe777 = 0x0;
    *(uint8_t*)0x7fff001fe776 = 0x0;
    *(uint8_t*)0x7fff001fe775 = 0x0;
    *(uint8_t*)0x7fff001fe774 = 0x0;
    *(uint8_t*)0x7fff001fe773 = 0x0;
    *(uint8_t*)0x7fff001fe772 = 0x0;
    *(uint8_t*)0x7fff001fe771 = 0x0;
    *(uint64_t*)0x7fff001fe770 = v21232;

    // 0x18044afc8: mov qword ptr [rbp - 0x1a0], r8
    *(uint64_t*)0x7fff001fec90 = v21254;

    // 0x18044afe4: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v21292;

    // 0x18044aff2: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044affd: mov dword ptr [rbp - 0x3b0], edx
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint8_t*)0x7fff001fea80 = 0x0;
    *(uint32_t*)0x7fff001fea80 = 0x0;

    // 0x18044b003: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b008: mov qword ptr [rbp - 0x638], rdx
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0x0;
    *(uint8_t*)0x7fff001fe7fa = 0x0;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint64_t*)0x7fff001fe7f8 = v21350;

    // 0x18044b025: mov dword ptr [rbp - 0x3ac], eax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint32_t*)0x7fff001fea84 = 0x0;

    // 0x18044b032: mov dword ptr [rbp - 0x3d0], eax
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint8_t*)0x7fff001fea60 = 0x0;
    *(uint32_t*)0x7fff001fea60 = 0x0;

    // 0x18044b04b: mov qword ptr [rbp - 0x1c0], r15
    *(uint64_t*)0x7fff001fec70 = v21447;

    // 0x18044b064: mov qword ptr [rbp - 0x1b8], r14
    *(uint64_t*)0x7fff001fec78 = v21476;

    // 0x18044b072: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b083: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b08a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b09f: mov dword ptr [rbp - 0x3a8], eax
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint8_t*)0x7fff001fea88 = 0x0;
    *(uint32_t*)0x7fff001fea88 = 0x0;

    // 0x18044b0a8: mov dword ptr [rbp - 0x3cc], eax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint32_t*)0x7fff001fea64 = 0x0;

    // 0x18044b0cc: mov qword ptr [rbp - 0x6a0], rdx
    *(uint8_t*)0x7fff001fe797 = 0x0;
    *(uint8_t*)0x7fff001fe796 = 0x0;
    *(uint8_t*)0x7fff001fe795 = 0x0;
    *(uint8_t*)0x7fff001fe794 = 0x0;
    *(uint8_t*)0x7fff001fe793 = 0x0;
    *(uint8_t*)0x7fff001fe792 = 0x0;
    *(uint8_t*)0x7fff001fe791 = 0x0;
    *(uint64_t*)0x7fff001fe790 = v21650;

    // 0x18044b0f8: mov byte ptr [rbp - 0x23], al
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x18044b0fb: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b101: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b11c: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v21788;

    // 0x18044b141: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b147: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b155: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b172: mov dword ptr [rbp - 0x14c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x18044b1ac: mov qword ptr [rbp - 0x6f0], rsi
    *(uint8_t*)0x7fff001fe747 = 0x0;
    *(uint8_t*)0x7fff001fe746 = 0x0;
    *(uint8_t*)0x7fff001fe745 = 0x0;
    *(uint8_t*)0x7fff001fe744 = 0x0;
    *(uint8_t*)0x7fff001fe743 = 0x0;
    *(uint8_t*)0x7fff001fe742 = 0x0;
    *(uint8_t*)0x7fff001fe741 = 0x0;
    *(uint64_t*)0x7fff001fe740 = v22007;

    // 0x18044b1db: mov byte ptr [rbp - 0x29], al
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x18044b1de: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b1e4: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b1ff: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v22149;

    // 0x18044b223: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b229: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b237: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b254: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18044b281: mov qword ptr [rbp - 0x6e0], rdx
    *(uint8_t*)0x7fff001fe757 = 0x0;
    *(uint8_t*)0x7fff001fe756 = 0x0;
    *(uint8_t*)0x7fff001fe755 = 0x0;
    *(uint8_t*)0x7fff001fe754 = 0x0;
    *(uint8_t*)0x7fff001fe753 = 0x0;
    *(uint8_t*)0x7fff001fe752 = 0x0;
    *(uint8_t*)0x7fff001fe751 = 0x0;
    *(uint64_t*)0x7fff001fe750 = v22350;

    // 0x18044b2a3: mov byte ptr [rbp - 0x28], dl
    *(uint8_t*)0x7fff001fee08 = 0x0;

    // 0x18044b2a6: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b2ab: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b2ce: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v22465;

    // 0x18044b2f0: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b302: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b308: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b325: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v22600;

    // 0x18044b388: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b393: mov qword ptr [rbp - 0x628], r11
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v22744;

    // 0x18044b39a: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b3ba: mov qword ptr [rbp - 0x620], rsi
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v22807;

    // 0x18044b3db: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b3ed: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b3f3: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b409: mov qword ptr [rbp - 0x618], rcx
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x0;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x0;
    *(uint8_t*)0x7fff001fe819 = 0x0;
    *(uint64_t*)0x7fff001fe818 = v22949;

    // 0x18044b443: mov qword ptr [rbp - 0x6b0], rcx
    *(uint8_t*)0x7fff001fe787 = 0x0;
    *(uint8_t*)0x7fff001fe786 = 0x0;
    *(uint8_t*)0x7fff001fe785 = 0x0;
    *(uint8_t*)0x7fff001fe784 = 0x0;
    *(uint8_t*)0x7fff001fe783 = 0x0;
    *(uint8_t*)0x7fff001fe782 = 0x0;
    *(uint8_t*)0x7fff001fe781 = 0x0;
    *(uint64_t*)0x7fff001fe780 = v23015;

    // 0x18044b478: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b485: mov byte ptr [rbp - 0x24], al
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x18044b488: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b4a8: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v23164;

    // 0x18044b4ca: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b4d0: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b4da: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b4f3: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v23306;

    // 0x18044b52d: mov qword ptr [rbp - 0x6b8], rdx
    *(uint8_t*)0x7fff001fe77f = 0x0;
    *(uint8_t*)0x7fff001fe77e = 0x0;
    *(uint8_t*)0x7fff001fe77d = 0x0;
    *(uint8_t*)0x7fff001fe77c = 0x0;
    *(uint8_t*)0x7fff001fe77b = 0x0;
    *(uint8_t*)0x7fff001fe77a = 0x0;
    *(uint8_t*)0x7fff001fe779 = 0x0;
    *(uint64_t*)0x7fff001fe778 = v23372;

    // 0x18044b57e: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b58c: mov byte ptr [rbp - 0x25], dl
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x18044b58f: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b5b0: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v23545;

    // 0x18044b5d2: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b5d8: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b5e6: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18044b608: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v23691;

    // 0x18044b6db: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x55;
    *(uint8_t*)0x7fff001fed56 = 0x30;
    *(uint8_t*)0x7fff001fed55 = 0xb4;
    *(uint8_t*)0x7fff001fed54 = 0xc1;
    *(uint8_t*)0x7fff001fed53 = 0xbb;
    *(uint8_t*)0x7fff001fed52 = 0x84;
    *(uint8_t*)0x7fff001fed51 = 0xad;
    *(uint64_t*)0x7fff001fed50 = v23918;
```
