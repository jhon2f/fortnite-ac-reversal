# Devirtualized pseudocode — chain driver_1403fc7ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fc7ae` |
| seed | `0x9e1b1b516c37aa8b` |
| insns_emulated | `4000` |
| expected_insns | `8631` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142a25366` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3475 |
| raw mem_writes | 3001 |
| stmts after lifting | 6476 |
| constant-only writes before fold | 5290 |
| constant-only writes after fold  | 5290 |
| byte-stores coalesced | 313 |
| stmts killed by DCE | 3308 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3fffffff
   rdx = 0x0
   r12 = 0x3b7d5d0200c9ac0b
   r13 = 0x69e672b9465a5313
   rsp = 0x7fff001fe860
   rip = 0x142a25369
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2981)
    t2 = (v3060 + v3405)
    t3 = (v3062 + v3447)
    t4 = (v3064 + v3447)
    t5 = extract<63:56>(v2048)
    t6 = extract<55:48>(v2048)
    t7 = extract<47:40>(v2048)
    t8 = extract<39:32>(v2048)
    t9 = extract<31:24>(v2048)
   t10 = extract<23:16>(v2048)
   t11 = extract<15:8>(v2048)
   t12 = extract<63:56>(v2050)
   t13 = extract<55:48>(v2050)
   t14 = extract<47:40>(v2050)
   t15 = extract<39:32>(v2050)
   t16 = extract<31:24>(v2050)
   t17 = extract<23:16>(v2050)
   t18 = extract<15:8>(v2050)
   t19 = extract<63:56>(v2054)
   t20 = extract<55:48>(v2054)
   t21 = extract<47:40>(v2054)
   t22 = extract<39:32>(v2054)
   t23 = extract<31:24>(v2054)
   t24 = extract<23:16>(v2054)
   t25 = extract<15:8>(v2054)
   t26 = extract<63:56>(v2058)
   t27 = extract<55:48>(v2058)
   t28 = extract<47:40>(v2058)
   t29 = extract<39:32>(v2058)
   t30 = extract<31:24>(v2058)
   t31 = extract<23:16>(v2058)
   t32 = extract<15:8>(v2058)
   t33 = extract<63:56>(v2056)
   t34 = extract<55:48>(v2056)
   t35 = extract<47:40>(v2056)
   t36 = extract<39:32>(v2056)
   t37 = extract<31:24>(v2056)
   t38 = extract<23:16>(v2056)
   t39 = extract<15:8>(v2056)
   t40 = extract<63:56>(v2051)
   t41 = extract<55:48>(v2051)
   t42 = extract<47:40>(v2051)
   t43 = extract<39:32>(v2051)
   t44 = extract<31:24>(v2051)
   t45 = extract<23:16>(v2051)
   t46 = extract<15:8>(v2051)
   t47 = extract<63:56>(v2053)
   t48 = extract<55:48>(v2053)
   t49 = extract<47:40>(v2053)
   t50 = extract<39:32>(v2053)
   t51 = extract<31:24>(v2053)
   t52 = extract<23:16>(v2053)
   t53 = extract<15:8>(v2053)
   t54 = extract<63:56>(v2055)
   t55 = extract<55:48>(v2055)
   t56 = extract<47:40>(v2055)
   t57 = extract<39:32>(v2055)
   t58 = extract<31:24>(v2055)
   t59 = extract<23:16>(v2055)
   t60 = extract<15:8>(v2055)
   t61 = extract<63:56>(v2057)
   t62 = extract<55:48>(v2057)
   t63 = extract<47:40>(v2057)
   t64 = extract<39:32>(v2057)
   t65 = extract<31:24>(v2057)
   t66 = extract<23:16>(v2057)
   t67 = extract<15:8>(v2057)
   t68 = extract<63:56>(v2403)
   t69 = extract<55:48>(v2403)
   t70 = extract<47:40>(v2403)
   t71 = extract<39:32>(v2403)
   t72 = extract<31:24>(v2403)
   t73 = extract<23:16>(v2403)
   t74 = extract<15:8>(v2403)
   t75 = extract<63:56>(v2059)
   t76 = extract<55:48>(v2059)
   t77 = extract<47:40>(v2059)
   t78 = extract<39:32>(v2059)
   t79 = extract<31:24>(v2059)
   t80 = extract<23:16>(v2059)
   t81 = extract<15:8>(v2059)
   t82 = extract<63:56>(v2049)
   t83 = extract<55:48>(v2049)
   t84 = extract<47:40>(v2049)
   t85 = extract<39:32>(v2049)
   t86 = extract<31:24>(v2049)
   t87 = extract<23:16>(v2049)
   t88 = extract<15:8>(v2049)
   t89 = extract<63:56>(v2818)
   t90 = extract<55:48>(v2818)
   t91 = extract<47:40>(v2818)
   t92 = extract<39:32>(v2818)
   t93 = extract<31:24>(v2818)
   t94 = extract<23:16>(v2818)
   t95 = extract<15:8>(v2818)
   t96 = extract<63:56>(v2967)
   t97 = extract<55:48>(v2967)
   t98 = extract<47:40>(v2967)
   t99 = extract<39:32>(v2967)
  t100 = extract<31:24>(v2967)
  t101 = extract<23:16>(v2967)
  t102 = extract<15:8>(v2967)
  t103 = extract<15:0>(v2057)
  t104 = zext<?>(v2980)
  t105 = extract<63:56>(v2982)
  t106 = extract<55:48>(v2982)
  t107 = extract<47:40>(v2982)
  t108 = extract<39:32>(v2982)
  t109 = extract<31:24>(v2981)
  t110 = extract<23:16>(v2981)
  t111 = extract<63:56>(v3047)
  t112 = extract<55:48>(v3047)
  t113 = extract<47:40>(v3047)
  t114 = extract<39:32>(v3047)
  t115 = extract<31:24>(v3047)
  t116 = extract<23:16>(v3047)
  t117 = extract<15:8>(v3047)
  t118 = extract<63:56>((v3047 + v3347))
  t119 = extract<55:48>((v3047 + v3347))
  t120 = extract<47:40>((v3047 + v3347))
  t121 = extract<39:32>((v3047 + v3347))
  t122 = extract<31:24>((v3047 + v3347))
  t123 = extract<23:16>((v3047 + v3347))
  t124 = extract<15:8>((v3047 + v3347))
  t125 = (v3047 + v3347)
  t126 = extract<63:56>(v3424)
  t127 = extract<55:48>(v3424)
  t128 = extract<47:40>(v3424)
  t129 = extract<39:32>(v3424)
  t130 = extract<31:24>(v3424)
  t131 = extract<23:16>(v3424)
  t132 = extract<15:8>(v3424)
  t133 = extract<63:56>(v3466)
  t134 = extract<55:48>(v3466)
  t135 = extract<47:40>(v3466)
  t136 = extract<39:32>(v3466)
  t137 = extract<31:24>(v3466)
  t138 = extract<23:16>(v3466)
  t139 = extract<15:8>(v3466)
  t140 = extract<63:56>(v3485)
  t141 = extract<55:48>(v3485)
  t142 = extract<47:40>(v3485)
  t143 = extract<39:32>(v3485)
  t144 = extract<31:24>(v3485)
  t145 = extract<23:16>(v3485)
  t146 = extract<15:8>(v3485)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140109e16: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a21658: mov rbp, rsp
    rbp = v2770;

    // 0x142a2165b: sub rsp, 0x5d0
    rsp = 0x7fff001fe860;

    // 0x142a21662: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142a21679: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142a21688: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142a21690: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142a2169f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142a216c6: mov r8, rdx
    r8 = v2874;

    // 0x142a216d0: mov rdx, rax
    rdx = v2878;

    // 0x142a216d3: mov rdi, rax
    rdi = v2878;

    // 0x142a216e4: mov rax, rdx
    rax = v2895;

    // 0x142a216f7: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142a216ff: imul rdx, r8
    rdx = v2926;

    // 0x142a21710: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142a2171f: movzx eax, word ptr [r12 + 0x120]
    rax = t1;

    // 0x142a2176b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142a21774: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x142a21779: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x142a21781: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x142a21797: mov rcx, rdi
    rcx = v2882;

    // 0x142a2179a: sub rcx, rax
    rcx = v3070;

    // 0x142a2179d: imul rcx, r8
    rcx = v3072;

    // 0x142a217b8: mov rdx, r9
    rdx = v3102;

    // 0x142a217bb: xor rdx, rax
    rdx = v3104;

    // 0x142a217c2: mov rcx, rdx
    rcx = v3115;

    // 0x142a217c9: mov rsi, rdx
    rsi = v3115;

    // 0x142a217d6: mov r8, rsi
    r8 = v3144;

    // 0x142a217e3: mov rdi, r9
    rdi = v3102;

    // 0x142a217e6: xor rdi, rsi
    rdi = v3153;

    // 0x142a217ed: mov rcx, rdi
    rcx = v3164;

    // 0x142a217f4: mov rdx, rdi
    rdx = v3164;

    // 0x142a2180c: mov r11, r8
    r11 = v3193;

    // 0x142a21819: mov rdi, r9
    rdi = v3102;

    // 0x142a21823: xor rdi, rsi
    rdi = v3217;

    // 0x142a2182a: mov rcx, rdi
    rcx = v3239;

    // 0x142a21831: mov r8, rdi
    r8 = v3239;

    // 0x142a21852: mov r10, r11
    r10 = v3215;

    // 0x142a218c4: add r15, rdx
    r15 = t2;

    // 0x142a218d8: mov r8, qword ptr [rbp - 0x158]
    r8 = v2831;

    // 0x142a218e9: add r14, rdx
    r14 = t3;

    // 0x142a218f3: add rbx, rdx
    rbx = t4;

    // 0x142a21904: mov rdx, r8
    rdx = v3445;

    // 0x142a2190a: mov r14, rdx
    r14 = v3508;

    // 0x142a21939: mov rsi, rcx
    rsi = v3562;

    // 0x142a21945: or r11, rax
    r11 = v3270;

    // 0x142a21956: mov rdx, r9
    rdx = v3102;

    // 0x142a21959: xor rdx, rax
    rdx = v3599;

    // 0x142a21960: mov rcx, rdx
    rcx = v3610;

    // 0x142a21967: mov r9, rdx
    r9 = v3610;

    // 0x142a2196e: shr r9, cl
    r9 = v3625;

    // 0x142a2199d: imul rcx, rdx
    rcx = v3688;

    // 0x142a219b1: mov rsi, rbx
    rsi = v3504;

    // 0x142a219b4: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v3704;

    // 0x142a219cc: mov rdi, rsi
    rdi = v3735;

    // 0x142a219dc: or rax, r11
    rax = v3590;

    // 0x142a21a2e: mov rdx, rsi
    rdx = v3762;

    // 0x142a21a31: xor rdx, rax
    rdx = v3890;

    // 0x142a21a38: mov rcx, rdx
    rcx = v3901;

    // 0x142a21a46: mov r12, rdx
    r12 = v3901;

    // 0x142a21a5d: mov r11, rsi
    r11 = v3762;

    // 0x142a21a60: xor r11, r13
    r11 = v3948;

    // 0x142a21a67: mov rcx, r11
    rcx = v3959;

    // 0x142a21a6e: mov rdx, r11
    rdx = v3959;

    // 0x142a21a90: mov r11, rsi
    r11 = v3762;

    // 0x142a21a93: xor r11, rax
    r11 = v4010;

    // 0x142a21a9a: mov rcx, r11
    rcx = v4021;

    // 0x142a21aa1: mov r13, r11
    r13 = v4021;

    // 0x142a21adc: xor rsi, rdx
    rsi = v4093;

    // 0x142a21ae3: mov rcx, rsi
    rcx = v4102;

    // 0x142a21aea: mov r11, rsi
    r11 = v4102;

    // 0x142a21b2f: mov rbx, rdi
    rbx = v3743;

    // 0x142a21b36: imul rax, r11
    rax = v4219;

    // 0x142a21b3a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2895;

    // 0x142a21b4a: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2876;

    // 0x142a21b51: imul r10, r14
    r10 = v4235;

    // 0x142a21b74: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2846;

    // 0x142a21b93: imul rdx, r11
    rdx = v4309;

    // 0x142a21ba0: mov r10, r8
    r10 = v3445;

    // 0x142a21ba6: imul rax, r14
    rax = v4334;

    // 0x142a21bba: mov r8, rsi
    r8 = v4290;

    // 0x142a21bce: imul rsi, r11
    rsi = v4393;

    // 0x142a21bde: imul rdx, r14
    rdx = v4407;

    // 0x142a21c24: mov rax, qword ptr [rbp - 0x178]
    rax = v2934;

    // 0x142a21c44: mov rdx, r9
    rdx = v4529;

    // 0x142a21c47: xor rdx, rax
    rdx = v4531;

    // 0x142a21c4e: mov rcx, rdx
    rcx = v4542;

    // 0x142a21c55: mov r11, rdx
    r11 = v4542;

    // 0x142a21c70: mov rdx, r9
    rdx = v4529;

    // 0x142a21c73: xor rdx, rax
    rdx = v4582;

    // 0x142a21c7a: mov rcx, rdx
    rcx = v4593;

    // 0x142a21c81: mov rsi, rdx
    rsi = v4593;

    // 0x142a21cd0: mov rsi, rax
    rsi = v4678;

    // 0x142a21cd3: mov rdi, rax
    rdi = v4678;

    // 0x142a21cd6: xor rsi, rdx
    rsi = v4680;

    // 0x142a21cdd: mov rcx, rsi
    rcx = v4693;

    // 0x142a21ce4: mov rax, rsi
    rax = v4693;

    // 0x142a21cff: mov rsi, rdi
    rsi = v4684;

    // 0x142a21d02: xor rsi, rdx
    rsi = v4733;

    // 0x142a21d09: mov rcx, rsi
    rcx = v4744;

    // 0x142a21d10: mov r13, rsi
    r13 = v4744;

    // 0x142a21d3b: mov rsi, rdi
    rsi = v4684;

    // 0x142a21d3e: mov r8, rdi
    r8 = v4684;

    // 0x142a21d48: xor rsi, rax
    rsi = v4800;

    // 0x142a21d4f: mov rcx, rsi
    rcx = v4824;

    // 0x142a21d56: mov rdx, rsi
    rdx = v4824;

    // 0x142a21d74: mov rsi, r8
    rsi = v4804;

    // 0x142a21d77: xor rsi, rdi
    rsi = v4871;

    // 0x142a21d7e: mov rcx, rsi
    rcx = v4882;

    // 0x142a21d85: mov rax, rsi
    rax = v4882;

    // 0x142a21db0: mov r13, r9
    r13 = v4529;

    // 0x142a21db3: xor r13, rsi
    r13 = v4938;

    // 0x142a21dba: mov rcx, r13
    rcx = v4949;

    // 0x142a21dc1: mov rdi, r13
    rdi = v4949;

    // 0x142a21e00: xor r9, rax
    r9 = v5024;

    // 0x142a21e07: mov rcx, r9
    rcx = v5033;

    // 0x142a21e0e: mov rsi, r9
    rsi = v5033;

    // 0x142a21e43: or r13, r14
    r13 = v5022;

    // 0x142a21e46: or rax, qword ptr [rbp - 0xa8]
    rax = v5120;

    // 0x142a21e4d: or r13, rax
    r13 = v5133;

    // 0x142a21e53: mov rcx, qword ptr [rbp - 8]
    rcx = v4217;

    // 0x142a21e5b: imul r13, rax
    r13 = v5163;

    // 0x142a21e70: imul r10, qword ptr [rbp - 0xa0]
    r10 = v5177;

    // 0x142a21e85: mov r8, qword ptr [rbp - 0x88]
    r8 = v2846;

    // 0x142a21e93: mov rax, rcx
    rax = v5161;

    // 0x142a21ea6: mov rax, qword ptr [rbp - 0x80]
    rax = v4275;

    // 0x142a21eb5: mov r9, qword ptr [rbp - 0x148]
    r9 = v3102;

    // 0x142a21eca: mov rdx, r14
    rdx = v5277;

    // 0x142a21ecd: xor rdx, rax
    rdx = v5279;

    // 0x142a21ed4: mov rcx, rdx
    rcx = v5290;

    // 0x142a21edb: mov r12, rdx
    r12 = v5290;

    // 0x142a21ef2: mov rsi, r14
    rsi = v5277;

    // 0x142a21ef5: xor rsi, rdx
    rsi = v5326;

    // 0x142a21efc: mov rcx, rsi
    rcx = v5337;

    // 0x142a21f03: mov r15, rsi
    r15 = v5337;

    // 0x142a21f25: mov rdx, r14
    rdx = v5277;

    // 0x142a21f28: xor rdx, rax
    rdx = v5388;

    // 0x142a21f2f: mov rcx, rdx
    rcx = v5399;

    // 0x142a21f36: mov rsi, rdx
    rsi = v5399;

    // 0x142a21f3d: shr rsi, cl
    rsi = v5414;

    // 0x142a21f71: xor r14, rdx
    r14 = v5471;

    // 0x142a21f78: mov rcx, r14
    rcx = v5480;

    // 0x142a21f7f: mov rsi, r14
    rsi = v5480;

    // 0x142a21fc0: add r12, qword ptr [rbp - 0x160]
    r12 = v4491;

    // 0x142a21fd1: mov rdx, r12
    rdx = v5567;

    // 0x142a21fd4: xor rdx, rax
    rdx = v5575;

    // 0x142a21fdb: mov rcx, rdx
    rcx = v5586;

    // 0x142a21fe2: mov r13, rdx
    r13 = v5586;

    // 0x142a21ff9: mov rsi, r12
    rsi = v5567;

    // 0x142a21ffc: xor rsi, rdx
    rsi = v5622;

    // 0x142a22003: mov rcx, rsi
    rcx = v5633;

    // 0x142a2200a: mov rdi, rsi
    rdi = v5633;

    // 0x142a2203d: mov rdx, r12
    rdx = v5567;

    // 0x142a22040: xor rdx, rax
    rdx = v5696;

    // 0x142a22047: mov rcx, rdx
    rcx = v5707;

    // 0x142a2204e: mov rsi, rdx
    rsi = v5707;

    // 0x142a22055: shr rsi, cl
    rsi = v5722;

    // 0x142a2207d: xor r12, rax
    r12 = v5766;

    // 0x142a22084: mov rcx, r12
    rcx = v5775;

    // 0x142a2208b: mov rdx, r12
    rdx = v5775;

    // 0x142a220d8: mov r13, r9
    r13 = v5275;

    // 0x142a220db: xor r13, r10
    r13 = v5861;

    // 0x142a220e2: mov rcx, r13
    rcx = v5872;

    // 0x142a220e9: mov rax, r13
    rax = v5872;

    // 0x142a220fd: mov rdi, r9
    rdi = v5275;

    // 0x142a22100: xor rdi, rsi
    rdi = v5901;

    // 0x142a22107: mov rcx, rdi
    rcx = v5912;

    // 0x142a2210e: mov rdx, rdi
    rdx = v5912;

    // 0x142a2213c: imul rbx, r11
    rbx = v5247;

    // 0x142a22143: mov r10, rdx
    r10 = v5959;

    // 0x142a2216a: mov rdx, r9
    rdx = v5275;

    // 0x142a2216d: xor rdx, rax
    rdx = v6041;

    // 0x142a22174: mov rcx, rdx
    rcx = v6052;

    // 0x142a2217b: mov rsi, rdx
    rsi = v6052;

    // 0x142a221a8: mov r14, rcx
    r14 = v6127;

    // 0x142a221bc: mov rdx, r9
    rdx = v5275;

    // 0x142a221bf: xor rdx, rax
    rdx = v6142;

    // 0x142a221c6: mov rcx, rdx
    rcx = v6153;

    // 0x142a221cd: mov rsi, rdx
    rsi = v6153;

    // 0x142a22209: imul r8, r14
    r8 = v5853;

    // 0x142a22213: mov r10, qword ptr [rbp - 0x50]
    r10 = v5217;

    // 0x142a22221: imul r8, qword ptr [rbp - 0xa0]
    r8 = v6258;

    // 0x142a22233: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4275;

    // 0x142a2223a: or r14, r9
    r14 = v5275;

    // 0x142a22247: mov rdx, r14
    rdx = v6299;

    // 0x142a2224a: xor rdx, rax
    rdx = v6306;

    // 0x142a22251: mov rcx, rdx
    rcx = v6317;

    // 0x142a22258: mov r15, rdx
    r15 = v6317;

    // 0x142a2225f: shr r15, cl
    r15 = v6332;

    // 0x142a22276: mov rdx, r14
    rdx = v6299;

    // 0x142a22279: xor rdx, rax
    rdx = v6365;

    // 0x142a22280: mov rcx, rdx
    rcx = v6376;

    // 0x142a22287: mov rsi, rdx
    rsi = v6376;

    // 0x142a222a2: mov r13, qword ptr [rbp - 0x88]
    r13 = v2846;

    // 0x142a222b9: mov rax, rdi
    rax = v6290;

    // 0x142a222e6: mov rdx, r14
    rdx = v6299;

    // 0x142a222e9: xor rdx, rax
    rdx = v6483;

    // 0x142a222f0: mov rcx, rdx
    rcx = v6494;

    // 0x142a222f7: mov rsi, rdx
    rsi = v6494;

    // 0x142a22329: xor r14, rdx
    r14 = v6560;

    // 0x142a22330: mov rcx, r14
    rcx = v6569;

    // 0x142a22337: mov rax, r14
    rax = v6569;

    // 0x142a22375: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v4460;

    // 0x142a22383: mov rax, qword ptr [rbp - 0x180]
    rax = v4445;

    // 0x142a22395: or r10, rax
    r10 = v6668;

    // 0x142a22398: mov rax, qword ptr [rbp - 0x150]
    rax = v5545;

    // 0x142a223b0: or r10, rax
    r10 = v6695;

    // 0x142a223bd: mov rsi, r10
    rsi = v6711;

    // 0x142a223c0: xor rsi, rdx
    rsi = v6718;

    // 0x142a223c7: mov rcx, rsi
    rcx = v6729;

    // 0x142a223ce: mov rax, rsi
    rax = v6729;

    // 0x142a223e5: mov rdi, r10
    rdi = v6711;

    // 0x142a223e8: xor rdi, rsi
    rdi = v6765;

    // 0x142a223ef: mov rcx, rdi
    rcx = v6776;

    // 0x142a223f6: mov r14, rdi
    r14 = v6776;

    // 0x142a22420: mov rdi, rdx
    rdi = v6844;

    // 0x142a22434: mov rdx, r10
    rdx = v6711;

    // 0x142a22437: xor rdx, rax
    rdx = v6859;

    // 0x142a2243e: mov rcx, rdx
    rcx = v6870;

    // 0x142a22445: mov rsi, rdx
    rsi = v6870;

    // 0x142a22475: xor r10, rsi
    r10 = v6936;

    // 0x142a2247c: mov rcx, r10
    rcx = v6945;

    // 0x142a22483: mov rdx, r10
    rdx = v6945;

    // 0x142a224ac: or rcx, rax
    rcx = v7004;

    // 0x142a224b6: or r9, rbx
    r9 = v6558;

    // 0x142a224c0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5120;

    // 0x142a224c4: or rbx, r9
    rbx = v7042;

    // 0x142a224c7: or r12, qword ptr [rbp - 0xa8]
    r12 = v6648;

    // 0x142a224de: mov r14, qword ptr [rbp - 8]
    r14 = v4217;

    // 0x142a224e6: imul rax, rbx
    rax = v7092;

    // 0x142a224ea: mov r10, qword ptr [rbp - 0x10]
    r10 = v2895;

    // 0x142a224f4: mov rsi, qword ptr [rbp - 0x158]
    rsi = v2831;

    // 0x142a22501: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2876;

    // 0x142a22508: imul r11, r9
    r11 = v7108;

    // 0x142a22540: imul rdx, rbx
    rdx = v7171;

    // 0x142a2254d: imul rcx, r9
    rcx = v7185;

    // 0x142a2255e: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x142a22570: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v2833;

    // 0x142a22592: imul rdx, rbx
    rdx = v7256;

    // 0x142a225ac: imul rcx, r9
    rcx = v7280;

    // 0x142a225bd: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x142a225dc: mov rdx, r10
    rdx = v7238;

    // 0x142a225e2: imul rdx, rbx
    rdx = v7341;

    // 0x142a225f2: imul rax, r9
    rax = v7361;

    // 0x142a2260d: mov rdx, r14
    rdx = v7090;

    // 0x142a2262c: pshufd xmm4, xmm1, 0xee
    zmm4 = 0x0;

    // 0x142a22638: mov r13, rdx
    r13 = v7452;

    // 0x142a2264c: mov r14, rdx
    r14 = v7474;

    // 0x142a22659: mov r12, rax
    r12 = v7503;

    // 0x142a22667: add r12, qword ptr [rbp - 0x298]
    r12 = v4684;

    // 0x142a2266e: mov rsi, r13
    rsi = v7456;

    // 0x142a226b8: or r12, r10
    r12 = v7627;

    // 0x142a226c1: mov r10, r13
    r10 = v7456;

    // 0x142a226c8: mov r11, r14
    r11 = v7478;

    // 0x142a22719: or r12, rdx
    r12 = v7778;

    // 0x142a2271c: mov rdx, r13
    rdx = v7456;

    // 0x142a22723: mov r9, r14
    r9 = v7478;

    // 0x142a22732: mov rdx, rax
    rdx = v7829;

    // 0x142a22735: mov r8, rax
    r8 = v7829;

    // 0x142a22750: or r12, rdx
    r12 = v7846;

    // 0x142a22759: mov rsi, r13
    rsi = v7456;

    // 0x142a22766: mov rdx, r14
    rdx = v7478;

    // 0x142a227a9: or r12, r10
    r12 = v7982;

    // 0x142a227b2: mov r10, r13
    r10 = v7456;

    // 0x142a227b9: mov r11, r14
    r11 = v7478;

    // 0x142a2280a: or r12, rdx
    r12 = v8133;

    // 0x142a22816: mov rdx, rax
    rdx = v8166;

    // 0x142a22827: or r12, rdx
    r12 = v8181;

    // 0x142a22881: or r12, r8
    r12 = v8328;

    // 0x142a228f3: or r12, rcx
    r12 = v8498;

    // 0x142a228fd: mov r10, rax
    r10 = v8521;

    // 0x142a22907: mov r11, rax
    r11 = v8527;

    // 0x142a2290d: mov rcx, rax
    rcx = v8539;

    // 0x142a22910: mov rdi, rax
    rdi = v8539;

    // 0x142a2292b: or r12, rcx
    r12 = v8556;

    // 0x142a2292e: pshufd xmm2, xmm2, 0xee
    zmm2 = 0x0;

    // 0x142a22933: pshufd xmm3, xmm3, 0xee
    zmm3 = 0x0;

    // 0x142a22949: mov r14, rcx
    r14 = v8600;

    // 0x142a22962: mov r15, rdx
    r15 = v8629;

    // 0x142a229af: or r12, r8
    r12 = v8729;

    // 0x142a22a29: or r12, rcx
    r12 = v8927;

    // 0x142a22a36: mov rdi, r12
    rdi = v8943;

    // 0x142a22a39: xor rdi, rsi
    rdi = v8950;

    // 0x142a22a40: mov rcx, rdi
    rcx = v8961;

    // 0x142a22a47: mov rax, rdi
    rax = v8961;

    // 0x142a22a62: mov rdi, r12
    rdi = v8943;

    // 0x142a22a65: xor rdi, rsi
    rdi = v9001;

    // 0x142a22a6c: mov rcx, rdi
    rcx = v9012;

    // 0x142a22a73: mov r8, rdi
    r8 = v9012;

    // 0x142a22a87: mov rdx, rax
    rdx = v8997;

    // 0x142a22ab4: mov rsi, r12
    rsi = v8943;

    // 0x142a22ab7: xor rsi, rax
    rsi = v9102;

    // 0x142a22abe: mov rcx, rsi
    rcx = v9113;

    // 0x142a22ac5: mov rdi, rsi
    rdi = v9113;

    // 0x142a22af2: mov rax, r15
    rax = v8633;

    // 0x142a22b00: mov rax, r11
    rax = v8537;

    // 0x142a22b07: mov rcx, r14
    rcx = v8604;

    // 0x142a22b15: mov rcx, r10
    rcx = v8525;

    // 0x142a22b2a: mov rsi, r15
    rsi = v8633;

    // 0x142a22b3c: mov rdi, r11
    rdi = v8537;

    // 0x142a22b47: mov rsi, r14
    rsi = v8604;

    // 0x142a22b56: mov rsi, r10
    rsi = v8525;

    // 0x142a22b59: mov r13, r10
    r13 = v8525;

    // 0x142a22ba1: mov rax, r15
    rax = v8633;

    // 0x142a22baf: mov r10, r11
    r10 = v8537;

    // 0x142a22bb6: mov rax, r14
    rax = v8604;

    // 0x142a22bc4: mov r11, r13
    r11 = v9366;

    // 0x142a22c09: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7456;

    // 0x142a22c23: mov r11, qword ptr [rbp - 0x78]
    r11 = v7478;

    // 0x142a22c4f: mov r9, rax
    r9 = v9740;

    // 0x142a22d3d: mov rcx, r13
    rcx = v9677;

    // 0x142a22d44: mov rsi, r10
    rsi = v9706;

    // 0x142a22d71: mov r9, rdx
    r9 = v9659;

    // 0x142a22d79: mov rcx, r11
    rcx = v9688;

    // 0x142a22dca: mov r15, r11
    r15 = v9688;

    // 0x142a22dd2: mov rax, r13
    rax = v9677;

    // 0x142a22e34: mov r9, rcx
    r9 = v10511;

    // 0x142a22e53: mov rsi, r10
    rsi = v9706;

    // 0x142a22e5a: mov rcx, r13
    rcx = v9677;

    // 0x142a22e9f: mov r9, r10
    r9 = v9706;

    // 0x142a22ea6: mov rax, r13
    rax = v9677;

    // 0x142a22f04: mov rax, r8
    rax = v10837;

    // 0x142a22f07: xor rax, rdi
    rax = v10844;

    // 0x142a22f0e: mov rcx, rax
    rcx = v10855;

    // 0x142a22f15: mov rsi, rax
    rsi = v10855;

    // 0x142a22f2c: mov r9, r8
    r9 = v10837;

    // 0x142a22f2f: xor r9, rax
    r9 = v10891;

    // 0x142a22f36: mov rcx, r9
    rcx = v10902;

    // 0x142a22f3d: mov rbx, r9
    rbx = v10902;

    // 0x142a22f78: mov rdi, r8
    rdi = v10837;

    // 0x142a22f7b: xor rdi, rax
    rdi = v10983;

    // 0x142a22f82: mov rcx, rdi
    rcx = v10994;

    // 0x142a22f89: mov r9, rdi
    r9 = v10994;

    // 0x142a22fc0: xor r8, rax
    r8 = v11071;

    // 0x142a22fc7: mov rcx, r8
    rcx = v11080;

    // 0x142a22fce: mov rdi, r8
    rdi = v11080;

    // 0x142a23005: xor r12, rax
    r12 = v11157;

    // 0x142a2300c: mov rcx, r12
    rcx = v11166;

    // 0x142a23013: mov rsi, r12
    rsi = v11166;

    // 0x142a23044: mov rax, rdx
    rax = v9659;

    // 0x142a23052: mov rcx, r13
    rcx = v9677;

    // 0x142a23059: mov r8, r11
    r8 = v9688;

    // 0x142a2305c: mov rax, r11
    rax = v9688;

    // 0x142a2306a: mov rax, r10
    rax = v9706;

    // 0x142a2307e: mov r14, rdx
    r14 = v9659;

    // 0x142a23085: mov rbx, r13
    rbx = v9677;

    // 0x142a23090: mov rdi, r11
    rdi = v9688;

    // 0x142a2309e: mov r9, r10
    r9 = v9706;

    // 0x142a230ef: mov rax, r8
    rax = v11272;

    // 0x142a23164: mov rbx, rax
    rbx = v11715;

    // 0x142a2321c: mov rax, r8
    rax = v11272;

    // 0x142a23223: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7456;

    // 0x142a23227: mov rcx, rdi
    rcx = v12021;

    // 0x142a2324f: mov rax, r8
    rax = v11272;

    // 0x142a23256: mov rsi, rdi
    rsi = v12021;

    // 0x142a23259: mov r15, rdi
    r15 = v12021;

    // 0x142a2329a: mov r10, r15
    r10 = v12104;

    // 0x142a232e7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9706;

    // 0x142a232ed: mov r9, qword ptr [rbp - 0x70]
    r9 = v9677;

    // 0x142a232f9: mov rdi, rcx
    rdi = v12383;

    // 0x142a23311: mov rax, rdx
    rax = v12369;

    // 0x142a2331e: mov r15, rax
    r15 = v12423;

    // 0x142a2332d: mov r12, r9
    r12 = v12373;

    // 0x142a233be: mov rax, qword ptr [rbp - 0x110]
    rax = v11276;

    // 0x142a233c5: mov rdx, qword ptr [rbp - 0x238]
    rdx = v11245;

    // 0x142a233d1: mov rax, rcx
    rax = v12730;

    // 0x142a233d8: or r13, rax
    r13 = v12734;

    // 0x142a233db: mov rax, rdx
    rax = v12720;

    // 0x142a233f6: mov rsi, qword ptr [rbp - 0x240]
    rsi = v11368;

    // 0x142a23402: mov rdi, rsi
    rdi = v12804;

    // 0x142a23425: or r13, rsi
    r13 = v12845;

    // 0x142a2347c: or r13, rax
    r13 = v12993;

    // 0x142a2347f: mov r8, qword ptr [rbp - 0x28]
    r8 = v8537;

    // 0x142a23483: mov rax, r8
    rax = v13016;

    // 0x142a2348a: mov r15, qword ptr [rbp - 0x20]
    r15 = v8525;

    // 0x142a2348e: mov rsi, r15
    rsi = v13027;

    // 0x142a2349b: mov rax, rcx
    rax = v13046;

    // 0x142a2349e: mov rdi, rcx
    rdi = v13046;

    // 0x142a234b9: or r13, rax
    r13 = v13063;

    // 0x142a234bc: mov rax, qword ptr [rbp - 0x10]
    rax = v8633;

    // 0x142a234c0: mov rcx, rax
    rcx = v13086;

    // 0x142a234ce: mov r12, qword ptr [rbp - 8]
    r12 = v8604;

    // 0x142a234d2: mov rdx, r12
    rdx = v13108;

    // 0x142a234e7: mov rdx, rax
    rdx = v13086;

    // 0x142a234ea: mov r10, rax
    r10 = v13086;

    // 0x142a234f8: mov rdx, r8
    rdx = v13016;

    // 0x142a234fb: mov r9, r8
    r9 = v13016;

    // 0x142a23502: mov rax, r12
    rax = v13108;

    // 0x142a23510: mov rax, r15
    rax = v13027;

    // 0x142a23551: or r13, rdi
    r13 = v13278;

    // 0x142a2355c: mov rdi, r10
    rdi = v13147;

    // 0x142a23567: mov rdi, r9
    rdi = v13169;

    // 0x142a2356e: mov r8, r12
    r8 = v13108;

    // 0x142a2357c: mov r8, r15
    r8 = v13027;

    // 0x142a235c4: or r13, rax
    r13 = v13484;

    // 0x142a235c7: mov r15, r10
    r15 = v13147;

    // 0x142a235dc: mov rax, rcx
    rax = v13535;

    // 0x142a235df: mov rdi, rcx
    rdi = v13535;

    // 0x142a235fa: or r13, rax
    r13 = v13552;

    // 0x142a2364a: or r13, rdi
    r13 = v13679;

    // 0x142a236a5: or r13, rax
    r13 = v13845;

    // 0x142a236a8: mov r8, qword ptr [rbp - 0x60]
    r8 = v9706;

    // 0x142a236ac: mov rax, r8
    rax = v13868;

    // 0x142a236b3: mov r9, qword ptr [rbp - 0x70]
    r9 = v9677;

    // 0x142a236b7: mov rdx, r9
    rdx = v13879;

    // 0x142a236c5: mov rax, rcx
    rax = v13900;

    // 0x142a236c8: mov rdi, rcx
    rdi = v13900;

    // 0x142a236e3: or r13, rax
    r13 = v13917;

    // 0x142a236ec: mov rcx, r8
    rcx = v13868;

    // 0x142a236ef: mov r10, r8
    r10 = v13868;

    // 0x142a236fb: mov rax, r9
    rax = v13879;

    // 0x142a236fe: mov r11, r9
    r11 = v13879;

    // 0x142a23740: or r13, r8
    r13 = v14055;

    // 0x142a23748: mov r8, r10
    r8 = v13957;

    // 0x142a2374f: mov r10, r11
    r10 = v13977;

    // 0x142a23796: or r13, rax
    r13 = v14206;

    // 0x142a237a3: mov rdx, r13
    rdx = v14222;

    // 0x142a237a6: xor rdx, rax
    rdx = v14229;

    // 0x142a237ad: mov rcx, rdx
    rcx = v14240;

    // 0x142a237b4: mov rsi, rdx
    rsi = v14240;

    // 0x142a237c1: mov r8, rsi
    r8 = v14269;

    // 0x142a237ce: mov rsi, r13
    rsi = v14222;

    // 0x142a237d1: xor rsi, rdx
    rsi = v14278;

    // 0x142a237d8: mov rcx, rsi
    rcx = v14289;

    // 0x142a237df: mov rdi, rsi
    rdi = v14289;

    // 0x142a23817: mov r9, qword ptr [rbp - 0x78]
    r9 = v7478;

    // 0x142a2381b: mov rax, r9
    rax = v14381;

    // 0x142a23822: mov r11, qword ptr [rbp - 0x50]
    r11 = v7456;

    // 0x142a23826: mov rcx, r11
    rcx = v14392;

    // 0x142a2382f: mov rsi, rax
    rsi = v14403;

    // 0x142a2383e: mov rdx, r9
    rdx = v14381;

    // 0x142a23841: mov r8, r9
    r8 = v14381;

    // 0x142a23848: mov rax, r11
    rax = v14392;

    // 0x142a23886: mov rdi, r8
    rdi = v14441;

    // 0x142a238d2: mov rax, r12
    rax = v13108;

    // 0x142a238df: mov rdx, r15
    rdx = v13507;

    // 0x142a238ef: mov r9, rsi
    r9 = v14733;

    // 0x142a23908: mov rsi, r12
    rsi = v13108;

    // 0x142a23914: mov rcx, r15
    rcx = v13507;

    // 0x142a2395f: mov r11, r12
    r11 = v13108;

    // 0x142a239ab: mov r8, qword ptr [rbp - 0x28]
    r8 = v8537;

    // 0x142a239b5: mov r12, qword ptr [rbp - 0x20]
    r12 = v8525;

    // 0x142a239ca: mov r9, rdx
    r9 = v15079;

    // 0x142a23a94: mov rcx, r8
    rcx = v15047;

    // 0x142a23a9b: mov r11, r12
    r11 = v15058;

    // 0x142a23a9e: mov rbx, r12
    rbx = v15058;

    // 0x142a23aac: mov r9, rdx
    r9 = v15446;

    // 0x142a23ac2: mov r12, qword ptr [rbp - 0x10]
    r12 = v8633;

    // 0x142a23ac6: mov rcx, r12
    rcx = v15486;

    // 0x142a23ad4: mov rcx, qword ptr [rbp - 8]
    rcx = v8604;

    // 0x142a23ad8: mov rdx, rcx
    rdx = v15508;

    // 0x142a23aeb: mov rdx, r12
    rdx = v15486;

    // 0x142a23af9: mov rsi, r8
    rsi = v15047;

    // 0x142a23afc: mov r10, r8
    r10 = v15047;

    // 0x142a23b03: mov rdx, rcx
    rdx = v15508;

    // 0x142a23b06: mov rdi, rcx
    rdi = v15508;

    // 0x142a23b14: mov rcx, r11
    rcx = v15427;

    // 0x142a23b17: mov r8, r11
    r8 = v15427;

    // 0x142a23b63: mov r9, r12
    r9 = v15486;

    // 0x142a23b66: mov r11, r12
    r11 = v15486;

    // 0x142a23b74: mov r15, r10
    r15 = v15567;

    // 0x142a23b7b: mov r9, rdi
    r9 = v15578;

    // 0x142a23b89: mov r12, r8
    r12 = v15600;

    // 0x142a23bd5: mov rcx, r10
    rcx = v15567;

    // 0x142a23bdc: mov rbx, r8
    rbx = v15600;

    // 0x142a23be8: mov rcx, rdx
    rcx = v15937;

    // 0x142a23beb: mov rsi, rdx
    rsi = v15937;

    // 0x142a23bf9: or rax, rcx
    rax = v15954;

    // 0x142a23bfc: mov rdx, r10
    rdx = v15567;

    // 0x142a23c10: mov rdx, rdi
    rdx = v15578;

    // 0x142a23c56: or rax, r15
    rax = v16086;

    // 0x142a23c66: mov r12, rdi
    r12 = v15578;

    // 0x142a23cba: or rax, rcx
    rax = v16252;

    // 0x142a23cbd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9677;

    // 0x142a23cc1: mov rcx, rdi
    rcx = v16275;

    // 0x142a23cc8: mov r8, qword ptr [rbp - 0x60]
    r8 = v9706;

    // 0x142a23ccc: mov rdx, r8
    rdx = v16286;

    // 0x142a23cd8: mov rcx, rsi
    rcx = v16305;

    // 0x142a23cdb: mov r9, rsi
    r9 = v16305;

    // 0x142a23cf6: or rax, rcx
    rax = v16322;

    // 0x142a23cfe: mov rsi, rdi
    rsi = v16275;

    // 0x142a23d05: mov rcx, r8
    rcx = v16286;

    // 0x142a23d45: or rax, r14
    rax = v16449;

    // 0x142a23d4b: mov r14, rdi
    r14 = v16275;

    // 0x142a23d52: mov r12, r8
    r12 = v16286;

    // 0x142a23da6: or rax, rcx
    rax = v16615;

    // 0x142a23da9: mov r12, qword ptr [rbp - 0x50]
    r12 = v7456;

    // 0x142a23db3: mov r10, qword ptr [rbp - 0x78]
    r10 = v7478;

    // 0x142a23dc2: mov rcx, rdx
    rcx = v16668;

    // 0x142a23dc5: mov r9, rdx
    r9 = v16668;

    // 0x142a23de0: or rax, rcx
    rax = v16685;

    // 0x142a23e2f: or rax, r15
    rax = v16810;

    // 0x142a23e88: or rax, rcx
    rax = v16972;

    // 0x142a23ea0: mov rcx, rdx
    rcx = v17023;

    // 0x142a23ea3: mov r9, rdx
    r9 = v17023;

    // 0x142a23ebe: or rax, rcx
    rax = v17040;

    // 0x142a23f15: or rax, r12
    rax = v17174;

    // 0x142a23f6b: or rax, rcx
    rax = v17321;

    // 0x142a23f78: mov rbx, rax
    rbx = v17337;

    // 0x142a23f7b: xor rbx, rsi
    rbx = v17344;

    // 0x142a23f82: mov rcx, rbx
    rcx = v17355;

    // 0x142a23f89: mov rdx, rbx
    rdx = v17355;

    // 0x142a23f9d: mov r14, rax
    r14 = v17337;

    // 0x142a23fa0: xor r14, r9
    r14 = v17384;

    // 0x142a23fa7: mov rcx, r14
    rcx = v17395;

    // 0x142a23fae: mov r15, r14
    r15 = v17395;

    // 0x142a23fea: mov rbx, r13
    rbx = v14222;

    // 0x142a23fed: xor rbx, rsi
    rbx = v17483;

    // 0x142a23ff4: mov rcx, rbx
    rcx = v17494;

    // 0x142a23ffb: mov r14, rbx
    r14 = v17494;

    // 0x142a2400c: mov rdi, qword ptr [rbp - 0x198]
    rdi = v14318;

    // 0x142a24037: xor r13, rsi
    r13 = v17573;

    // 0x142a2403e: mov rcx, r13
    rcx = v17582;

    // 0x142a24045: mov rbx, r13
    rbx = v17582;

    // 0x142a2407a: mov r8, rax
    r8 = v17337;

    // 0x142a2407d: xor r8, rsi
    r8 = v17659;

    // 0x142a24084: mov rcx, r8
    rcx = v17670;

    // 0x142a2408b: mov rbx, r8
    rbx = v17670;

    // 0x142a240c3: xor rax, rsi
    rax = v17747;

    // 0x142a240ca: mov rcx, rax
    rcx = v17756;

    // 0x142a240d1: mov r8, rax
    r8 = v17756;

    // 0x142a240fe: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9192;

    // 0x142a24109: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9221;

    // 0x142a24112: mov rsi, rcx
    rsi = v17846;

    // 0x142a2411e: mov r9, qword ptr [rbp - 0x138]
    r9 = v9295;

    // 0x142a2413b: mov r8, qword ptr [rbp - 0x68]
    r8 = v9346;

    // 0x142a24142: mov rax, r9
    rax = v17875;

    // 0x142a24148: mov r9, r8
    r9 = v17914;

    // 0x142a2414d: mov r8, rax
    r8 = v17934;

    // 0x142a241b1: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v13090;

    // 0x142a241bd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13112;

    // 0x142a241c8: mov r8, rcx
    r8 = v18121;

    // 0x142a241d0: mov rsi, rdx
    rsi = v18131;

    // 0x142a241dd: mov r9, rcx
    r9 = v18148;

    // 0x142a241e7: mov r14, qword ptr [rbp - 0x1d8]
    r14 = v13149;

    // 0x142a24213: mov r8, qword ptr [rbp - 0x118]
    r8 = v13180;

    // 0x142a24225: mov r12, r8
    r12 = v18224;

    // 0x142a2423a: mov r15, r14
    r15 = v18273;

    // 0x142a242a8: mov rsi, qword ptr [rbp - 0x340]
    rsi = v15512;

    // 0x142a242af: mov rax, qword ptr [rbp - 0x3d8]
    rax = v15490;

    // 0x142a242d3: mov rax, rsi
    rax = v18449;

    // 0x142a242dc: mov rdx, rax
    rdx = v18509;

    // 0x142a242f0: mov r9, qword ptr [rbp - 0x2b8]
    r9 = v15580;

    // 0x142a242fa: mov rdi, qword ptr [rbp - 0x378]
    rdi = v15547;

    // 0x142a2430e: mov r8, rdi
    r8 = v18570;

    // 0x142a24326: mov rsi, r9
    rsi = v18550;

    // 0x142a24377: mov r10, qword ptr [rbp - 0x20]
    r10 = v8525;

    // 0x142a24381: mov r12, qword ptr [rbp - 0x28]
    r12 = v8537;

    // 0x142a243a9: mov rcx, qword ptr [rbp - 8]
    rcx = v8604;

    // 0x142a243b4: mov r11, qword ptr [rbp - 0x10]
    r11 = v8633;

    // 0x142a2442c: mov rax, qword ptr [rbp - 8]
    rax = v8604;

    // 0x142a24436: mov rax, qword ptr [rbp - 0x20]
    rax = v8525;

    // 0x142a24494: mov rax, rcx
    rax = v19197;

    // 0x142a2449b: or r14, rax
    r14 = v19201;

    // 0x142a244e9: or r14, rcx
    r14 = v19308;

    // 0x142a2452b: mov r13, qword ptr [rbp - 0x10]
    r13 = v8633;

    // 0x142a24532: mov r12, qword ptr [rbp - 8]
    r12 = v8604;

    // 0x142a2453c: mov rax, rcx
    rax = v19445;

    // 0x142a24550: or r14, rax
    r14 = v19476;

    // 0x142a24553: mov rax, rdx
    rax = v19472;

    // 0x142a2456b: or r14, rax
    r14 = v19512;

    // 0x142a245ba: or r14, rsi
    r14 = v19625;

    // 0x142a24616: or r14, rax
    r14 = v19777;

    // 0x142a24619: mov r10, qword ptr [rbp - 0x20]
    r10 = v8525;

    // 0x142a24623: mov r15, qword ptr [rbp - 0x28]
    r15 = v8537;

    // 0x142a24637: mov rax, rcx
    rax = v19832;

    // 0x142a2463a: mov r9, rcx
    r9 = v19832;

    // 0x142a24655: or r14, rax
    r14 = v19849;

    // 0x142a24658: mov rax, r12
    rax = v19462;

    // 0x142a24664: mov r12, r13
    r12 = v19458;

    // 0x142a2467b: mov rsi, r10
    rsi = v19800;

    // 0x142a2467e: mov rax, r10
    rax = v19800;

    // 0x142a2468a: mov rcx, r13
    rcx = v19458;

    // 0x142a24691: mov r10, r15
    r10 = v19811;

    // 0x142a24694: mov r13, r15
    r13 = v19811;

    // 0x142a246dd: or r14, r9
    r14 = v20036;

    // 0x142a246e7: mov r12, qword ptr [rbp - 8]
    r12 = v8604;

    // 0x142a24744: or r14, rsi
    r14 = v20208;

    // 0x142a2474e: mov rsi, rdi
    rsi = v20239;

    // 0x142a24751: mov r8, rdi
    r8 = v20239;

    // 0x142a2476c: or r14, rsi
    r14 = v20256;

    // 0x142a2478d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v19909;

    // 0x142a247ba: or r14, rdi
    r14 = v20367;

    // 0x142a24807: or r14, rax
    r14 = v20515;

    // 0x142a24814: mov rsi, r14
    rsi = v20531;

    // 0x142a24817: xor rsi, rdx
    rsi = v20538;

    // 0x142a2481e: mov rcx, rsi
    rcx = v20549;

    // 0x142a24825: mov rax, rsi
    rax = v20549;

    // 0x142a24839: mov r8, r14
    r8 = v20531;

    // 0x142a2483c: xor r8, rdi
    r8 = v20578;

    // 0x142a24843: mov rcx, r8
    rcx = v20589;

    // 0x142a2484a: mov r9, r8
    r9 = v20589;

    // 0x142a24851: shr r9, cl
    r9 = v20604;

    // 0x142a24883: mov rsi, r14
    rsi = v20531;

    // 0x142a24886: xor rsi, rdx
    rsi = v20666;

    // 0x142a2488d: mov rcx, rsi
    rcx = v20677;

    // 0x142a24894: mov rdi, rsi
    rdi = v20677;

    // 0x142a2489b: shr rdi, cl
    rdi = v20692;

    // 0x142a248c6: xor r14, rdx
    r14 = v20743;

    // 0x142a248cd: mov rcx, r14
    rcx = v20752;

    // 0x142a248d4: mov rsi, r14
    rsi = v20752;

    // 0x142a24906: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3102;

    // 0x142a2490d: xor rdx, rax
    rdx = v20818;

    // 0x142a24914: mov rcx, rdx
    rcx = v20829;

    // 0x142a2491b: mov rax, rdx
    rax = v20829;

    // 0x142a24925: mov rbx, qword ptr [rbp - 0x230]
    rbx = v6635;

    // 0x142a24935: add rbx, qword ptr [rbp - 0x108]
    rbx = v4511;

    // 0x142a24946: mov rdi, rbx
    rdi = v20875;

    // 0x142a24949: xor rdi, r10
    rdi = v20883;

    // 0x142a24950: mov rcx, rdi
    rcx = v20894;

    // 0x142a24957: mov r13, rdi
    r13 = v20894;

    // 0x142a2496b: mov r11, rbx
    r11 = v20875;

    // 0x142a2496e: xor r11, rsi
    r11 = v20923;

    // 0x142a24975: mov rcx, r11
    rcx = v20934;

    // 0x142a2497c: mov r8, r11
    r8 = v20934;

    // 0x142a24986: or r14, r15
    r14 = v20741;

    // 0x142a24989: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v7051;

    // 0x142a24997: or rcx, qword ptr [rbp - 0x1b8]
    rcx = v20972;

    // 0x142a2499e: or rcx, qword ptr [rbp - 0x1b0]
    rcx = v20979;

    // 0x142a249ac: mov r9, qword ptr [rbp - 0x2f0]
    r9 = v11230;

    // 0x142a249ba: or r9, rcx
    r9 = v21002;

    // 0x142a249bd: mov rcx, qword ptr [rbp - 0x348]
    rcx = v11058;

    // 0x142a249c4: or rcx, qword ptr [rbp - 0x350]
    rcx = v10970;

    // 0x142a249cb: or rcx, qword ptr [rbp - 0x2f8]
    rcx = v11144;

    // 0x142a249d2: or rcx, r9
    rcx = v21009;

    // 0x142a249d5: or rcx, r12
    rcx = v21032;

    // 0x142a249d8: or rcx, r14
    rcx = v21039;

    // 0x142a249db: mov r9, qword ptr [rbp - 0x60]
    r9 = v17560;

    // 0x142a249df: or r9, qword ptr [rbp - 0x2d8]
    r9 = v14368;

    // 0x142a249e6: or r9, rcx
    r9 = v21046;

    // 0x142a249e9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v17646;

    // 0x142a249ed: or rcx, qword ptr [rbp - 0x50]
    rcx = v17470;

    // 0x142a249f1: or rcx, r9
    rcx = v21062;

    // 0x142a249f4: mov r9, qword ptr [rbp - 0x2c0]
    r9 = v17820;

    // 0x142a249fb: or r9, qword ptr [rbp - 0x2d0]
    r9 = v17734;

    // 0x142a24a02: or r9, rcx
    r9 = v21078;

    // 0x142a24a05: imul r9, qword ptr [rbp - 0x1a8]
    r9 = v7429;

    // 0x142a24a17: mov r15, qword ptr [rbp - 0x88]
    r15 = v2846;

    // 0x142a24a21: mov r14, qword ptr [rbp - 0x400]
    r14 = v7399;

    // 0x142a24a2e: mov r12, r9
    r12 = v21101;

    // 0x142a24a48: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2876;

    // 0x142a24a4f: imul r9, r12
    r9 = v21138;

    // 0x142a24aa4: imul r14, qword ptr [rbp - 0xe8]
    r14 = v21215;

    // 0x142a24ac3: imul r15, r12
    r15 = v21254;

    // 0x142a24ae9: mov rcx, rax
    rcx = v21316;

    // 0x142a24b4e: mov rdx, rbx
    rdx = v20875;

    // 0x142a24b51: xor rdx, rax
    rdx = v21438;

    // 0x142a24b58: mov rcx, rdx
    rcx = v21449;

    // 0x142a24b5f: mov rdi, rdx
    rdi = v21449;

    // 0x142a24ba4: mov rdx, rbx
    rdx = v20875;

    // 0x142a24ba7: xor rdx, rax
    rdx = v21544;

    // 0x142a24bae: mov rcx, rdx
    rcx = v21555;

    // 0x142a24bb5: mov rdi, rdx
    rdi = v21555;

    // 0x142a24bbc: shr rdi, cl
    rdi = v21570;

    // 0x142a24c01: xor rbx, rax
    rbx = v21664;

    // 0x142a24c08: mov rcx, rbx
    rcx = v21673;

    // 0x142a24c0f: mov rsi, rbx
    rsi = v21673;

    // 0x142a24c23: mov r15, qword ptr [rbp - 0x80]
    r15 = v4275;

    // 0x142a24c27: mov r10, r15
    r10 = v21704;

    // 0x142a24c2a: xor r10, rcx
    r10 = v21702;

    // 0x142a24c31: mov rcx, r10
    rcx = v21715;

    // 0x142a24c38: mov r11, r10
    r11 = v21715;

    // 0x142a24c4c: mov r13, r15
    r13 = v21704;

    // 0x142a24c4f: xor r13, r12
    r13 = v21744;

    // 0x142a24c56: mov rcx, r13
    rcx = v21755;

    // 0x142a24c5d: mov r14, r13
    r14 = v21755;

    // 0x142a24c71: mov rdx, r15
    rdx = v21704;

    // 0x142a24c74: xor rdx, rdi
    rdx = v21784;

    // 0x142a24c7b: mov rcx, rdx
    rcx = v21795;

    // 0x142a24c82: mov rax, rdx
    rax = v21795;

    // 0x142a24ca7: mov rcx, rsi
    rcx = v21837;

    // 0x142a24caa: mov r8, qword ptr [rbp - 0x10]
    r8 = v21368;

    // 0x142a24cae: sub rcx, r8
    rcx = v21855;

    // 0x142a24ccf: add rsi, r8
    rsi = v21857;

    // 0x142a24cd2: mov r9, rsi
    r9 = v21901;

    // 0x142a24d31: mov r8, r15
    r8 = v21704;

    // 0x142a24d34: mov rsi, r15
    rsi = v21704;

    // 0x142a24d37: xor rsi, rax
    rsi = v22022;

    // 0x142a24d3e: mov rcx, rsi
    rcx = v22035;

    // 0x142a24d45: mov rdi, rsi
    rdi = v22035;

    // 0x142a24d6b: mov r15, rcx
    r15 = v22099;

    // 0x142a24d78: xor r8, rsi
    r8 = v22103;

    // 0x142a24d7f: mov rcx, r8
    rcx = v22112;

    // 0x142a24d86: mov r12, r8
    r12 = v22112;

    // 0x142a24d9a: mov r13, qword ptr [rbp - 0x100]
    r13 = v6439;

    // 0x142a24da1: mov rdi, r13
    rdi = v22143;

    // 0x142a24da4: xor rdi, r10
    rdi = v22141;

    // 0x142a24dab: mov rcx, rdi
    rcx = v22154;

    // 0x142a24db2: mov rax, rdi
    rax = v22154;

    // 0x142a24dc6: mov r11, r13
    r11 = v22143;

    // 0x142a24dc9: xor r11, r9
    r11 = v22183;

    // 0x142a24dd0: mov rcx, r11
    rcx = v22194;

    // 0x142a24dd7: mov rbx, r11
    rbx = v22194;

    // 0x142a24e00: sub r12, qword ptr [rbp - 0x10]
    r12 = v22252;

    // 0x142a24e4f: mov rsi, r13
    rsi = v22143;

    // 0x142a24e52: xor rsi, rdx
    rsi = v22378;

    // 0x142a24e59: mov rcx, rsi
    rcx = v22389;

    // 0x142a24e60: mov rdi, rsi
    rdi = v22389;

    // 0x142a24ea3: mov rsi, r13
    rsi = v22143;

    // 0x142a24ea6: xor rsi, rdx
    rsi = v22482;

    // 0x142a24ead: mov rcx, rsi
    rcx = v22493;

    // 0x142a24eb4: mov rdi, rsi
    rdi = v22493;

    // 0x142a24ef4: mov rdi, r13
    rdi = v22143;

    // 0x142a24ef7: xor rdi, rdx
    rdi = v22586;

    // 0x142a24efe: mov rcx, rdi
    rcx = v22597;

    // 0x142a24f05: mov rsi, rdi
    rsi = v22597;

    // 0x142a24f25: mov r11, rsi
    r11 = v22650;

    // 0x142a24f28: mov rax, qword ptr [rbp - 0x88]
    rax = v2846;

    // 0x142a24f59: mov rax, qword ptr [rbp - 0x4f0]
    rax = v19295;

    // 0x142a24f69: mov rcx, qword ptr [rbp - 0x4e8]
    rcx = v19445;

    // 0x142a24f77: mov rdx, qword ptr [rbp - 0x48]
    rdx = v19472;

    // 0x142a24f8c: mov rax, qword ptr [rbp - 0x278]
    rax = v19612;

    // 0x142a24fa7: mov rax, qword ptr [rbp - 0x270]
    rax = v19764;

    // 0x142a24fc2: mov rax, qword ptr [rbp - 0x1a0]
    rax = v19832;

    // 0x142a24fd5: mov rax, qword ptr [rbp - 0xb8]
    rax = v20023;

    // 0x142a24fe8: mov rax, qword ptr [rbp - 0x20]
    rax = v20195;

    // 0x142a24ff8: mov rax, qword ptr [rbp - 0x4e0]
    rax = v20239;

    // 0x142a2500b: mov rax, qword ptr [rbp - 0xf8]
    rax = v20354;

    // 0x142a2501e: mov rax, qword ptr [rbp - 0xf0]
    rax = v20502;

    // 0x142a25043: or rdx, rax
    rdx = v23018;

    // 0x142a25065: or rdx, rax
    rdx = v23045;

    // 0x142a25068: mov rax, r8
    rax = v22626;

    // 0x142a2506f: movabs rbx, 0x3fffffffff
    rbx = 0x3fffffffff;

    // 0x142a2507c: or rdx, rax
    rdx = v23070;

    // 0x142a2507f: mov rax, qword ptr [rbp - 0x3e0]
    rax = v9740;

    // 0x142a2508a: movabs r15, 0xffffffffff
    r15 = 0xffffffffff;

    // 0x142a25097: or rdx, rax
    rdx = v23095;

    // 0x142a2509a: mov rax, qword ptr [rbp - 0x1f0]
    rax = v9892;

    // 0x142a250a5: movabs r14, 0x7ffffffffff
    r14 = 0x7ffffffffff;

    // 0x142a250b2: or rdx, rax
    rdx = v23120;

    // 0x142a250b5: mov rax, qword ptr [rbp - 0x1e8]
    rax = v10092;

    // 0x142a250cd: or rdx, rax
    rdx = v23145;

    // 0x142a250d0: mov rcx, qword ptr [rbp - 0x3a8]
    rcx = v10158;

    // 0x142a250e8: or rdx, rcx
    rdx = v23170;

    // 0x142a250eb: mov rax, qword ptr [rbp - 0x228]
    rax = v10294;

    // 0x142a25103: or rdx, rax
    rdx = v23195;

    // 0x142a25106: mov rax, qword ptr [rbp - 0x220]
    rax = v10449;

    // 0x142a2511e: or rdx, rax
    rdx = v23220;

    // 0x142a25121: mov rcx, qword ptr [rbp - 0x398]
    rcx = v10511;

    // 0x142a25139: or rdx, rcx
    rdx = v23245;

    // 0x142a2513c: mov rax, qword ptr [rbp - 0x200]
    rax = v10642;

    // 0x142a25154: or rdx, rax
    rdx = v23270;

    // 0x142a25157: mov rax, qword ptr [rbp - 0x1f8]
    rax = v10808;

    // 0x142a2516f: or rdx, rax
    rdx = v23295;

    // 0x142a2517c: mov rdi, rdx
    rdi = v23311;

    // 0x142a2517f: xor rdi, r10
    rdi = v23318;

    // 0x142a25182: imul rdi, r10
    rdi = 0x2394c90125a6dfb1;

    // 0x142a25186: mov rcx, rdi
    rcx = v23329;

    // 0x142a2518d: mov rax, rdi
    rax = v23329;

    // 0x142a25197: movabs r8, 0xe495b58b6c9d26e3
    r8 = 0xe495b58b6c9d26e3;

    // 0x142a251a1: mov r9, rdx
    r9 = v23311;

    // 0x142a251a4: xor r9, r8
    r9 = v23358;

    // 0x142a251a7: imul r9, r8
    r9 = 0xf5f831ca40562d49;

    // 0x142a251ab: mov rcx, r9
    rcx = v23369;

    // 0x142a251b2: mov r12, r9
    r12 = v23369;

    // 0x142a251d3: and esi, dword ptr [rbp - 0x28]
    rsi = 0x0;

    // 0x142a251dd: mov r13, r11
    r13 = v22678;

    // 0x142a251e0: sub r13, qword ptr [rbp - 0x10]
    r13 = v23441;

    // 0x142a251fc: imul r12, r8
    r12 = 0x3b7d5d0200c9ac0b;

    // 0x142a25200: sub r13, qword ptr [rbp - 8]
    r13 = v23451;

    // 0x142a2521c: sub r13, rcx
    r13 = v23492;

    // 0x142a25229: add r13, rcx
    r13 = 0x69e672b9465a5313;

    // 0x142a25243: mov rax, qword ptr [rbp - 0x358]
    rax = v12832;

    // 0x142a25253: mov rcx, qword ptr [rbp - 0x338]
    rcx = v12980;

    // 0x142a25261: mov r11, qword ptr [rbp - 0x330]
    r11 = v13046;

    // 0x142a25279: mov rax, qword ptr [rbp - 0x478]
    rax = v13265;

    // 0x142a2528e: mov rax, qword ptr [rbp - 0x470]
    rax = v13471;

    // 0x142a252a3: mov rax, qword ptr [rbp - 0x328]
    rax = v13535;

    // 0x142a252b8: mov rax, qword ptr [rbp - 0x218]
    rax = v13666;

    // 0x142a252cd: mov rax, qword ptr [rbp - 0x488]
    rax = v13832;

    // 0x142a252e2: mov rax, qword ptr [rbp - 0x320]
    rax = v13900;

    // 0x142a252f7: mov rax, qword ptr [rbp - 0x1e0]
    rax = v14042;

    // 0x142a2530c: mov rax, qword ptr [rbp - 0x480]
    rax = v14193;

    // 0x142a25316: mov ecx, 0x3fffffff
    rcx = 0x3fffffff;

    // 0x142a2532c: or r11, rax
    r11 = v23835;

    // 0x142a2533a: movabs r10, 0x7ffffffff
    r10 = 0x7ffffffff;

    // 0x142a25347: or r11, rax
    r11 = v23851;

    // 0x142a2534a: mov rax, qword ptr [rbp - 0x100]
    rax = v22682;

    // 0x142a25358: or r11, rax
    r11 = v23876;

    // 0x142a2535b: mov rax, qword ptr [rbp - 0x308]
    rax = v14733;

    // 0x142a25362: shl rax, 0x28
    rax = 0x0;

    // 0x142a25366: and r11, r15
    r11 = 0x0;

    // 0x1403fc7b6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x1403fc7bb;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t5;
    *(uint8_t*)0x7fff001fee4e = t6;
    *(uint8_t*)0x7fff001fee4d = t7;
    *(uint8_t*)0x7fff001fee4c = t8;
    *(uint8_t*)0x7fff001fee4b = t9;
    *(uint8_t*)0x7fff001fee4a = t10;
    *(uint8_t*)0x7fff001fee49 = t11;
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
    *(uint8_t*)0x7fff001fee77 = t12;
    *(uint8_t*)0x7fff001fee76 = t13;
    *(uint8_t*)0x7fff001fee75 = t14;
    *(uint8_t*)0x7fff001fee74 = t15;
    *(uint8_t*)0x7fff001fee73 = t16;
    *(uint8_t*)0x7fff001fee72 = t17;
    *(uint8_t*)0x7fff001fee71 = t18;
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
    *(uint8_t*)0x7fff001fee97 = t19;
    *(uint8_t*)0x7fff001fee96 = t20;
    *(uint8_t*)0x7fff001fee95 = t21;
    *(uint8_t*)0x7fff001fee94 = t22;
    *(uint8_t*)0x7fff001fee93 = t23;
    *(uint8_t*)0x7fff001fee92 = t24;
    *(uint8_t*)0x7fff001fee91 = t25;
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
    *(uint8_t*)0x7fff001feecf = t26;
    *(uint8_t*)0x7fff001feece = t27;
    *(uint8_t*)0x7fff001feecd = t28;
    *(uint8_t*)0x7fff001feecc = t29;
    *(uint8_t*)0x7fff001feecb = t30;
    *(uint8_t*)0x7fff001feeca = t31;
    *(uint8_t*)0x7fff001feec9 = t32;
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
    *(uint8_t*)0x7fff001fee27 = t33;
    *(uint8_t*)0x7fff001fee26 = t34;
    *(uint8_t*)0x7fff001fee25 = t35;
    *(uint8_t*)0x7fff001fee24 = t36;
    *(uint8_t*)0x7fff001fee23 = t37;
    *(uint8_t*)0x7fff001fee22 = t38;
    *(uint8_t*)0x7fff001fee21 = t39;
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
    *(uint8_t*)0x7fff001fef2f = t40;
    *(uint8_t*)0x7fff001fef2e = t41;
    *(uint8_t*)0x7fff001fef2d = t42;
    *(uint8_t*)0x7fff001fef2c = t43;
    *(uint8_t*)0x7fff001fef2b = t44;
    *(uint8_t*)0x7fff001fef2a = t45;
    *(uint8_t*)0x7fff001fef29 = t46;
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
    *(uint8_t*)0x7fff001fef3f = t47;
    *(uint8_t*)0x7fff001fef3e = t48;
    *(uint8_t*)0x7fff001fef3d = t49;
    *(uint8_t*)0x7fff001fef3c = t50;
    *(uint8_t*)0x7fff001fef3b = t51;
    *(uint8_t*)0x7fff001fef3a = t52;
    *(uint8_t*)0x7fff001fef39 = t53;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t54;
    *(uint8_t*)0x7fff001fef46 = t55;
    *(uint8_t*)0x7fff001fef45 = t56;
    *(uint8_t*)0x7fff001fef44 = t57;
    *(uint8_t*)0x7fff001fef43 = t58;
    *(uint8_t*)0x7fff001fef42 = t59;
    *(uint8_t*)0x7fff001fef41 = t60;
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
    *(uint8_t*)0x7fff001fef67 = t61;
    *(uint8_t*)0x7fff001fef66 = t62;
    *(uint8_t*)0x7fff001fef65 = t63;
    *(uint8_t*)0x7fff001fef64 = t64;
    *(uint8_t*)0x7fff001fef63 = t65;
    *(uint8_t*)0x7fff001fef62 = t66;
    *(uint8_t*)0x7fff001fef61 = t67;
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
    *(uint8_t*)0x7fff001fef97 = t68;
    *(uint8_t*)0x7fff001fef96 = t69;
    *(uint8_t*)0x7fff001fef95 = t70;
    *(uint8_t*)0x7fff001fef94 = t71;
    *(uint8_t*)0x7fff001fef93 = t72;
    *(uint8_t*)0x7fff001fef92 = t73;
    *(uint8_t*)0x7fff001fef91 = t74;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t75;
    *(uint8_t*)0x7fff001fef9e = t76;
    *(uint8_t*)0x7fff001fef9d = t77;
    *(uint8_t*)0x7fff001fef9c = t78;
    *(uint8_t*)0x7fff001fef9b = t79;
    *(uint8_t*)0x7fff001fef9a = t80;
    *(uint8_t*)0x7fff001fef99 = t81;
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
    *(uint8_t*)0x7fff001fefb7 = t82;
    *(uint8_t*)0x7fff001fefb6 = t83;
    *(uint8_t*)0x7fff001fefb5 = t84;
    *(uint8_t*)0x7fff001fefb4 = t85;
    *(uint8_t*)0x7fff001fefb3 = t86;
    *(uint8_t*)0x7fff001fefb2 = t87;
    *(uint8_t*)0x7fff001fefb1 = t88;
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

    // 0x1403fc7c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140109e27: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xea;
    *(uint8_t*)0x7fff001fee46 = 0x39;
    *(uint8_t*)0x7fff001fee45 = 0xc8;
    *(uint8_t*)0x7fff001fee44 = 0xf;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0x8f;
    *(uint8_t*)0x7fff001fee41 = 0xfb;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140109e38: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd1;
    *(uint8_t*)0x7fff001fefde = 0x2e;
    *(uint8_t*)0x7fff001fefdd = 0x75;
    *(uint8_t*)0x7fff001fefdc = 0xe8;
    *(uint8_t*)0x7fff001fefdb = 0x8f;
    *(uint8_t*)0x7fff001fefda = 0x11;
    *(uint8_t*)0x7fff001fefd9 = 0x9;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a21657: push rbp
    *(uint8_t*)0x7fff001fee37 = t61;
    *(uint8_t*)0x7fff001fee36 = t62;
    *(uint8_t*)0x7fff001fee35 = t63;
    *(uint8_t*)0x7fff001fee34 = t64;
    *(uint8_t*)0x7fff001fee33 = t65;
    *(uint8_t*)0x7fff001fee32 = t66;
    *(uint8_t*)0x7fff001fee31 = t67;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a21666: mov qword ptr [rbp - 0x3f8], rax
    *(uint64_t*)0x7fff001fea38 = v2792;

    // 0x142a21672: mov qword ptr [rbp - 0x4a8], rax
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x60;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x4;
    *(uint64_t*)0x7fff001fe988 = v2805;

    // 0x142a21681: mov qword ptr [rbp - 0x548], rax
    *(uint8_t*)0x7fff001fe8ef = t89;
    *(uint8_t*)0x7fff001fe8ee = t90;
    *(uint8_t*)0x7fff001fe8ed = t91;
    *(uint8_t*)0x7fff001fe8ec = t92;
    *(uint8_t*)0x7fff001fe8eb = t93;
    *(uint8_t*)0x7fff001fe8ea = t94;
    *(uint8_t*)0x7fff001fe8e9 = t95;
    *(uint64_t*)0x7fff001fe8e8 = v2818;

    // 0x142a21698: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint8_t*)0x7fff001feb8b = 0x40;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x3d;
    *(uint64_t*)0x7fff001feb88 = v2833;

    // 0x142a216c0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9c33abc06c43eb6c;

    // 0x142a216d6: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x142a216e0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x142a21703: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2876;

    // 0x142a21718: mov qword ptr [rbp - 0x540], rax
    *(uint8_t*)0x7fff001fe8f7 = t96;
    *(uint8_t*)0x7fff001fe8f6 = t97;
    *(uint8_t*)0x7fff001fe8f5 = t98;
    *(uint8_t*)0x7fff001fe8f4 = t99;
    *(uint8_t*)0x7fff001fe8f3 = t100;
    *(uint8_t*)0x7fff001fe8f2 = t101;
    *(uint8_t*)0x7fff001fe8f1 = t102;
    *(uint64_t*)0x7fff001fe8f0 = v2967;

    // 0x142a2171f: movzx eax, word ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t103;
    *(bytes<0>*)<sym> = t104;

    // 0x142a21728: mov qword ptr [rbp - 0x550], rax
    *(uint8_t*)0x7fff001fe8e7 = t105;
    *(uint8_t*)0x7fff001fe8e6 = t106;
    *(uint8_t*)0x7fff001fe8e5 = t107;
    *(uint8_t*)0x7fff001fe8e4 = t108;
    *(uint8_t*)0x7fff001fe8e3 = t109;
    *(uint8_t*)0x7fff001fe8e2 = t110;
    *(uint8_t*)0x7fff001fe8e1 = t67;
    *(uint64_t*)0x7fff001fe8e0 = v2982;

    // 0x142a21737: mov qword ptr [rbp - 0x4b8], rax
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v2995;

    // 0x142a21746: mov qword ptr [rbp - 0x4b0], rax
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v3008;

    // 0x142a21755: mov qword ptr [rbp - 0x4d8], rax
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v3021;

    // 0x142a21764: mov qword ptr [rbp - 0x4d0], rax
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v3034;

    // 0x142a21770: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t111;
    *(uint8_t*)0x7fff001fedde = t112;
    *(uint8_t*)0x7fff001feddd = t113;
    *(uint8_t*)0x7fff001feddc = t114;
    *(uint8_t*)0x7fff001feddb = t115;
    *(uint8_t*)0x7fff001fedda = t116;
    *(uint8_t*)0x7fff001fedd9 = t117;
    *(uint64_t*)0x7fff001fedd8 = v3047;

    // 0x142a217a1: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2934;

    // 0x142a217a8: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint8_t*)0x7fff001fe870 = 0x0;
    *(uint32_t*)0x7fff001fe870 = 0x0;

    // 0x142a2181c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3102;

    // 0x142a21855: mov qword ptr [rbp - 0x170], r11
    *(uint64_t*)0x7fff001fecc0 = v3215;

    // 0x142a2187d: mov qword ptr [rbp - 0x558], rcx
    *(uint8_t*)0x7fff001fe8df = 0xf8;
    *(uint8_t*)0x7fff001fe8de = 0x8a;
    *(uint8_t*)0x7fff001fe8dd = 0x57;
    *(uint8_t*)0x7fff001fe8dc = 0x73;
    *(uint8_t*)0x7fff001fe8db = 0xee;
    *(uint8_t*)0x7fff001fe8da = 0xe;
    *(uint8_t*)0x7fff001fe8d9 = 0xb6;
    *(uint64_t*)0x7fff001fe8d8 = v3326;

    // 0x142a21891: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x3f;
    *(uint8_t*)0x7fff001febb6 = 0x11;
    *(uint8_t*)0x7fff001febb5 = 0xa8;
    *(uint8_t*)0x7fff001febb4 = 0x68;
    *(uint8_t*)0x7fff001febb3 = 0x6c;
    *(uint8_t*)0x7fff001febb2 = 0x57;
    *(uint8_t*)0x7fff001febb1 = 0xb2;
    *(uint64_t*)0x7fff001febb0 = v3347;

    // 0x142a21898: add qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t118;
    *(uint8_t*)0x7fff001fedde = t119;
    *(uint8_t*)0x7fff001feddd = t120;
    *(uint8_t*)0x7fff001feddc = t121;
    *(uint8_t*)0x7fff001feddb = t122;
    *(uint8_t*)0x7fff001fedda = t123;
    *(uint8_t*)0x7fff001fedd9 = t124;
    *(uint64_t*)0x7fff001fedd8 = t125;

    // 0x142a218a9: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0xc4;
    *(uint8_t*)0x7fff001fea66 = 0xbc;
    *(uint8_t*)0x7fff001fea65 = 0x3d;
    *(uint8_t*)0x7fff001fea64 = 0x2b;
    *(uint8_t*)0x7fff001fea63 = 0xf4;
    *(uint8_t*)0x7fff001fea62 = 0xf8;
    *(uint8_t*)0x7fff001fea61 = 0xfb;
    *(uint64_t*)0x7fff001fea60 = v3385;

    // 0x142a218bd: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = 0x46;
    *(uint8_t*)0x7fff001fea6e = 0xf1;
    *(uint8_t*)0x7fff001fea6d = 0x58;
    *(uint8_t*)0x7fff001fea6c = 0x59;
    *(uint8_t*)0x7fff001fea6b = 0xb;
    *(uint8_t*)0x7fff001fea6a = 0x75;
    *(uint8_t*)0x7fff001fea69 = 0x63;
    *(uint64_t*)0x7fff001fea68 = v3405;

    // 0x142a218c7: mov qword ptr [rbp - 0x560], r15
    *(uint8_t*)0x7fff001fe8d7 = t126;
    *(uint8_t*)0x7fff001fe8d6 = t127;
    *(uint8_t*)0x7fff001fe8d5 = t128;
    *(uint8_t*)0x7fff001fe8d4 = t129;
    *(uint8_t*)0x7fff001fe8d3 = t130;
    *(uint8_t*)0x7fff001fe8d2 = t131;
    *(uint8_t*)0x7fff001fe8d1 = t132;
    *(uint64_t*)0x7fff001fe8d0 = v3424;

    // 0x142a218e2: mov qword ptr [rbp - 0x5a0], rdx
    *(uint8_t*)0x7fff001fe897 = 0xab;
    *(uint8_t*)0x7fff001fe896 = 0xeb;
    *(uint8_t*)0x7fff001fe895 = 0x3f;
    *(uint8_t*)0x7fff001fe894 = 0x49;
    *(uint8_t*)0x7fff001fe893 = 0xb3;
    *(uint8_t*)0x7fff001fe892 = 0x4d;
    *(uint8_t*)0x7fff001fe891 = 0x72;
    *(uint64_t*)0x7fff001fe890 = v3447;

    // 0x142a218ec: mov qword ptr [rbp - 0x598], r14
    *(uint8_t*)0x7fff001fe89f = t133;
    *(uint8_t*)0x7fff001fe89e = t134;
    *(uint8_t*)0x7fff001fe89d = t135;
    *(uint8_t*)0x7fff001fe89c = t136;
    *(uint8_t*)0x7fff001fe89b = t137;
    *(uint8_t*)0x7fff001fe89a = t138;
    *(uint8_t*)0x7fff001fe899 = t139;
    *(uint64_t*)0x7fff001fe898 = v3466;

    // 0x142a218f6: mov qword ptr [rbp - 0x5a8], rbx
    *(uint8_t*)0x7fff001fe88f = t140;
    *(uint8_t*)0x7fff001fe88e = t141;
    *(uint8_t*)0x7fff001fe88d = t142;
    *(uint8_t*)0x7fff001fe88c = t143;
    *(uint8_t*)0x7fff001fe88b = t144;
    *(uint8_t*)0x7fff001fe88a = t145;
    *(uint8_t*)0x7fff001fe889 = t146;
    *(uint64_t*)0x7fff001fe888 = v3485;

    // 0x142a2190d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3508;

    // 0x142a2191e: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0xd1;
    *(uint8_t*)0x7fff001fedae = 0x2e;
    *(uint8_t*)0x7fff001fedad = 0x75;
    *(uint8_t*)0x7fff001fedac = 0xe8;
    *(uint8_t*)0x7fff001fedab = 0x8f;
    *(uint8_t*)0x7fff001fedaa = 0x11;
    *(uint8_t*)0x7fff001feda9 = 0x9;
    *(uint64_t*)0x7fff001feda8 = v2846;

    // 0x142a21925: mov qword ptr [rbp - 0x590], rdx
    *(uint8_t*)0x7fff001fe8a7 = 0x64;
    *(uint8_t*)0x7fff001fe8a6 = 0xfa;
    *(uint8_t*)0x7fff001fe8a5 = 0x17;
    *(uint8_t*)0x7fff001fe8a4 = 0xe6;
    *(uint8_t*)0x7fff001fe8a3 = 0x47;
    *(uint8_t*)0x7fff001fe8a2 = 0xfb;
    *(uint8_t*)0x7fff001fe8a1 = 0xea;
    *(uint64_t*)0x7fff001fe8a0 = v3531;

    // 0x142a2193c: mov qword ptr [rbp - 0x588], rcx
    *(uint8_t*)0x7fff001fe8af = 0xb9;
    *(uint8_t*)0x7fff001fe8ae = 0xe;
    *(uint8_t*)0x7fff001fe8ad = 0x58;
    *(uint8_t*)0x7fff001fe8ac = 0x9d;
    *(uint8_t*)0x7fff001fe8ab = 0x94;
    *(uint8_t*)0x7fff001fe8aa = 0x8e;
    *(uint8_t*)0x7fff001fe8a9 = 0x88;
    *(uint64_t*)0x7fff001fe8a8 = v3562;

    // 0x142a21992: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3670;

    // 0x142a219ff: cmp ax, 1
    *(bytes<0>*)<sym> = 0xffff;

    // 0x142a21a06: cmp dx, ax
    *(bytes<0>*)<sym> = 0x60;

    // 0x142a21a3f: mov qword ptr [rbp - 0x410], r12
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x7f;
    *(uint8_t*)0x7fff001fea24 = 0xff;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x1f;
    *(uint8_t*)0x7fff001fea21 = 0xee;
    *(uint64_t*)0x7fff001fea20 = v2673;

    // 0x142a21b22: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4195;

    // 0x142a21b66: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4275;

    // 0x142a21b8f: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v4217;

    // 0x142a21bf3: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v4445;

    // 0x142a21c08: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v4460;

    // 0x142a21c1d: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4491;

    // 0x142a21c2f: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4511;

    // 0x142a21cbc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa43a21038f87c9b3;

    // 0x142a21d41: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v4684;

    // 0x142a21def: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9f018b8e521c65c1;

    // 0x142a21e2e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe734c64f0fa6e845;

    // 0x142a21e3f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5120;

    // 0x142a21e8f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5217;

    // 0x142a21eae: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v5257;

    // 0x142a21fb2: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v5545;

    // 0x142a2202c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xec014b014429b066;

    // 0x142a2206c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5cbffc4391fcb570;

    // 0x142a220a9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcde85b0cda0c4f69;

    // 0x142a22152: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2215a: mov dword ptr [rbp - 0x428], edx
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint8_t*)0x7fff001fea08 = 0x1;
    *(uint32_t*)0x7fff001fea08 = 0x1;

    // 0x142a2218f: mov qword ptr [rbp - 0x360], r10
    *(uint8_t*)0x7fff001fead7 = 0xfe;
    *(uint8_t*)0x7fff001fead6 = 0x7b;
    *(uint8_t*)0x7fff001fead5 = 0x6c;
    *(uint8_t*)0x7fff001fead4 = 0xb2;
    *(uint8_t*)0x7fff001fead3 = 0x6;
    *(uint8_t*)0x7fff001fead2 = 0x22;
    *(uint8_t*)0x7fff001fead1 = 0x50;
    *(uint64_t*)0x7fff001fead0 = v6011;

    // 0x142a221a2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a221ab: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v6127;

    // 0x142a221ee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a221f9: mov dword ptr [rbp - 0x424], eax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x1;
    *(uint32_t*)0x7fff001fea0c = 0x1;

    // 0x142a22202: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6228;

    // 0x142a222c0: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6439;

    // 0x142a222d6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2560e4e253950be2;

    // 0x142a22318: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xadb038a8d1071770;

    // 0x142a22358: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x7e49c2c8b9498a69;

    // 0x142a2236a: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v6635;

    // 0x142a2238e: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6668;

    // 0x142a2241a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf7405a8ba2bbf2e9;

    // 0x142a22423: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v6844;

    // 0x142a22465: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x67e42fb88830ee0f;

    // 0x142a224a1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xff6a7f8ce60bc6d;

    // 0x142a224af: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7006;

    // 0x142a224b9: mov qword ptr [rbp - 0x210], r9
    *(uint64_t*)0x7fff001fec20 = v7024;

    // 0x142a224ce: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7051;

    // 0x142a22606: mov qword ptr [rbp - 0x400], rax
    *(uint64_t*)0x7fff001fea30 = v7399;

    // 0x142a22620: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v7429;

    // 0x142a2265c: mov qword ptr [rbp - 0x568], rax
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v7503;

    // 0x142a2267f: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22687: mov byte ptr [rbp - 0x13], al
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x142a2268a: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a226a0: mov qword ptr [rbp - 0x290], r10
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v7614;

    // 0x142a226cf: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a226d6: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a226e4: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22701: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v7765;

    // 0x142a22738: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7829;

    // 0x142a22772: mov byte ptr [rbp - 0x3b], al
    *(uint8_t*)0x7fff001fedf5 = 0x0;

    // 0x142a22775: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2277b: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22791: mov qword ptr [rbp - 0x4c8], r10
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v7969;

    // 0x142a227c0: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a227c7: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a227d5: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a227f2: mov qword ptr [rbp - 0x4c0], rdx
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v8120;

    // 0x142a22819: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v8166;

    // 0x142a22837: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v7456;

    // 0x142a22841: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v7478;

    // 0x142a22848: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22850: mov byte ptr [rbp - 0x35], al
    *(uint8_t*)0x7fff001fedfb = 0x0;

    // 0x142a22853: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22869: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v8315;

    // 0x142a22896: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a228a8: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a228c2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a228db: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v8485;

    // 0x142a22913: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8539;

    // 0x142a2294f: mov dword ptr [rbp - 0x278], eax
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x142a22968: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142a22974: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2297e: mov byte ptr [rbp - 0x38], al
    *(uint8_t*)0x7fff001fedf8 = 0x0;

    // 0x142a22981: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22997: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8716;

    // 0x142a229bc: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x142a229cf: mov dword ptr [rbp - 0x270], eax
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x142a229e3: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a229ea: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a229f6: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22a11: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v8914;

    // 0x142a22a8a: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v8997;

    // 0x142a22a9d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xda2d732490dfb33f;

    // 0x142a22aa3: mov qword ptr [rbp - 0x3f0], rax
    *(uint64_t*)0x7fff001fea40 = v9089;

    // 0x142a22ae5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb1f7b9f4393d35cf;

    // 0x142a22aeb: mov qword ptr [rbp - 0x3e8], rax
    *(uint64_t*)0x7fff001fea48 = v9177;

    // 0x142a22af9: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v9192;

    // 0x142a22b0e: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v9221;

    // 0x142a22b1e: mov qword ptr [rbp - 0x268], rax
    *(uint64_t*)0x7fff001febc8 = v9248;

    // 0x142a22b2d: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v8633;

    // 0x142a22b35: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v9295;

    // 0x142a22b3f: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8537;

    // 0x142a22b4a: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v8604;

    // 0x142a22b52: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v9346;

    // 0x142a22b5c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v8525;

    // 0x142a22b64: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22b70: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22b82: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v9432;

    // 0x142a22ba8: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v9486;

    // 0x142a22bbd: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9515;

    // 0x142a22bcb: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22bd5: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22be2: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22bfe: mov byte ptr [rbp - 0x11], bl
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x142a22c12: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142a22c2d: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142a22c52: mov qword ptr [rbp - 0x3e0], rax
    *(uint64_t*)0x7fff001fea50 = v9740;

    // 0x142a22c60: mov qword ptr [rbp - 0x580], rax
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v9764;

    // 0x142a22c7e: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x142a22c8a: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22c96: mov byte ptr [rbp - 0x2e], al
    *(uint8_t*)0x7fff001fee02 = 0x0;

    // 0x142a22c99: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22caf: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v9892;

    // 0x142a22cd1: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142a22ce4: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142a22cf1: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22d02: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22d0c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22d26: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10092;

    // 0x142a22d55: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v10158;

    // 0x142a22d87: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22d91: mov byte ptr [rbp - 0x32], al
    *(uint8_t*)0x7fff001fedfe = 0x0;

    // 0x142a22d94: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22dab: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10294;

    // 0x142a22dd9: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ddf: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ded: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22e0b: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10449;

    // 0x142a22e37: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v10511;

    // 0x142a22e66: mov byte ptr [rbp - 0x2f], al
    *(uint8_t*)0x7fff001fee01 = 0x0;

    // 0x142a22e69: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22e70: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22e85: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v10642;

    // 0x142a22ead: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ebf: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ec9: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ee5: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10808;

    // 0x142a22f61: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22f67: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v10970;

    // 0x142a22fa9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22faf: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint64_t*)0x7fff001feae8 = v11058;

    // 0x142a22fee: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ff4: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint64_t*)0x7fff001feb38 = v11144;

    // 0x142a23037: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd62cf6e023619c9a;

    // 0x142a2303d: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v11230;

    // 0x142a2304b: mov qword ptr [rbp - 0x238], rax
    *(uint64_t*)0x7fff001febf8 = v11245;

    // 0x142a23063: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v11276;

    // 0x142a23073: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v11303;

    // 0x142a23088: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v9677;

    // 0x142a23097: mov qword ptr [rbp - 0x240], rdi
    *(uint64_t*)0x7fff001febf0 = v11368;

    // 0x142a230a1: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v9706;

    // 0x142a230b0: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a230b7: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a230c8: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v11452;

    // 0x142a230e4: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v11489;

    // 0x142a230f6: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v11516;

    // 0x142a2310b: cmp r9b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23112: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2311e: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23134: mov byte ptr [rbp - 0x12], cl
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x142a2315a: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v11700;

    // 0x142a23167: mov qword ptr [rbp - 0x538], rax
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v11715;

    // 0x142a2316e: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23176: mov byte ptr [rbp - 0x3a], cl
    *(uint8_t*)0x7fff001fedf6 = 0x0;

    // 0x142a23179: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2317f: mov qword ptr [rbp - 0x570], r9
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v11763;

    // 0x142a231a3: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11810;

    // 0x142a231b0: mov dword ptr [rbp - 0x420], esi
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint8_t*)0x7fff001fea10 = 0x0;
    *(uint32_t*)0x7fff001fea10 = 0x0;

    // 0x142a231d2: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a231d8: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a231e3: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23201: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11969;

    // 0x142a2320b: mov dword ptr [rbp - 0x41c], eax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint32_t*)0x7fff001fea14 = 0x0;

    // 0x142a23235: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v12040;

    // 0x142a23260: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23268: mov byte ptr [rbp - 0x34], dl
    *(uint8_t*)0x7fff001fedfc = 0x0;

    // 0x142a2326b: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2327d: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v12169;

    // 0x142a232a1: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a232b2: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a232ba: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a232d2: mov qword ptr [rbp - 0x4a0], rax
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v12333;

    // 0x142a232fc: mov qword ptr [rbp - 0x520], rcx
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v12383;

    // 0x142a2333a: mov byte ptr [rbp - 0x2b], r9b
    *(uint8_t*)0x7fff001fee05 = 0x0;

    // 0x142a2333e: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23345: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23358: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v12531;

    // 0x142a23381: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23387: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23392: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a233a9: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v12682;

    // 0x142a233e5: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v12765;

    // 0x142a233ec: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a233f1: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2340d: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v12832;

    // 0x142a2342b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2343e: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23446: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23464: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v12980;

    // 0x142a234a1: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v13046;

    // 0x142a234c7: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v13090;

    // 0x142a234d9: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v13112;

    // 0x142a234f1: mov qword ptr [rbp - 0x1d8], rdx
    *(uint64_t*)0x7fff001fec58 = v13149;

    // 0x142a23509: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v13180;

    // 0x142a23517: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23522: mov byte ptr [rbp - 0x2c], bl
    *(uint8_t*)0x7fff001fee04 = 0x0;

    // 0x142a23525: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23539: mov qword ptr [rbp - 0x478], rdi
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v13265;

    // 0x142a23563: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v13325;

    // 0x142a23575: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v13354;

    // 0x142a23585: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2358d: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23595: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a235ac: mov qword ptr [rbp - 0x470], rax
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v13471;

    // 0x142a235e2: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v13535;

    // 0x142a23610: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2361b: mov byte ptr [rbp - 0x30], bl
    *(uint8_t*)0x7fff001fee00 = 0x0;

    // 0x142a2361e: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23632: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v13666;

    // 0x142a23662: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2366b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23676: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2368d: mov qword ptr [rbp - 0x488], rax
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v13832;

    // 0x142a236cb: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v13900;

    // 0x142a23709: mov byte ptr [rbp - 0x2d], dil
    *(uint8_t*)0x7fff001fee03 = 0x0;

    // 0x142a2370d: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23714: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23728: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v14042;

    // 0x142a23756: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2375b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23767: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2377e: mov qword ptr [rbp - 0x480], rax
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v14193;

    // 0x142a237ed: mov qword ptr [rbp - 0x198], r8
    *(uint64_t*)0x7fff001fec98 = v14318;

    // 0x142a2380a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23810: mov qword ptr [rbp - 0x2d8], rcx
    *(uint64_t*)0x7fff001feb58 = v14368;

    // 0x142a23832: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v14403;

    // 0x142a23855: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2385c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2386d: mov qword ptr [rbp - 0x310], r9
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v14505;

    // 0x142a23897: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2389e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a238ab: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a238f2: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v14733;

    // 0x142a238ff: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14757;

    // 0x142a2391b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23925: mov byte ptr [rbp - 0x31], r9b
    *(uint8_t*)0x7fff001fedff = 0x0;

    // 0x142a23929: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2393f: mov qword ptr [rbp - 0x498], r9
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v14860;

    // 0x142a2396a: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23970: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2397e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23998: mov qword ptr [rbp - 0x490], rcx
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v15011;

    // 0x142a239cd: mov qword ptr [rbp - 0x440], rdx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v15079;

    // 0x142a239f8: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23a07: mov byte ptr [rbp - 0x36], sil
    *(uint8_t*)0x7fff001fedfa = 0x0;

    // 0x142a23a0b: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23a1e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v15217;

    // 0x142a23a4f: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23a61: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23a6a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23a81: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15382;

    // 0x142a23aaf: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v15446;

    // 0x142a23acd: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v15490;

    // 0x142a23adf: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v15512;

    // 0x142a23af2: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v15547;

    // 0x142a23b0d: mov qword ptr [rbp - 0x2b8], rdx
    *(uint64_t*)0x7fff001feb78 = v15580;

    // 0x142a23b1e: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23b27: mov byte ptr [rbp - 0x2a], r9b
    *(uint8_t*)0x7fff001fee06 = 0x0;

    // 0x142a23b2b: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23b40: mov qword ptr [rbp - 0x450], r9
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v15665;

    // 0x142a23b6d: mov qword ptr [rbp - 0x3c0], r9
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v15729;

    // 0x142a23b82: mov qword ptr [rbp - 0x370], r9
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v15758;

    // 0x142a23b93: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23b9e: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23ba7: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23bc2: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v15875;

    // 0x142a23bee: mov qword ptr [rbp - 0x528], rdx
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v15937;

    // 0x142a23c1c: mov byte ptr [rbp - 0x2e8], sil
    *(uint8_t*)0x7fff001feb48 = 0x0;

    // 0x142a23c23: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23c2a: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23c3e: mov qword ptr [rbp - 0x460], r15
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v16073;

    // 0x142a23c6e: cmp dl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23c78: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23c84: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23ca2: mov qword ptr [rbp - 0x458], rcx
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v16239;

    // 0x142a23cde: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16305;

    // 0x142a23d12: mov byte ptr [rbp - 0x33], bl
    *(uint8_t*)0x7fff001fedfd = 0x0;

    // 0x142a23d15: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23d1b: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23d2d: mov qword ptr [rbp - 0x240], r14
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v16436;

    // 0x142a23d59: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23d6b: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23d73: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23d8e: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v16602;

    // 0x142a23dc8: mov qword ptr [rbp - 0x468], rdx
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v16668;

    // 0x142a23df4: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23dfd: mov byte ptr [rbp - 0x39], r9b
    *(uint8_t*)0x7fff001fedf7 = 0x0;

    // 0x142a23e01: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23e17: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v16797;

    // 0x142a23e45: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23e4c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23e5a: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23e73: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16959;

    // 0x142a23ea6: mov qword ptr [rbp - 0x518], rdx
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v17023;

    // 0x142a23edb: mov byte ptr [rbp - 0x29], r9b
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x142a23edf: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23ee5: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23efd: mov qword ptr [rbp - 0x438], r12
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v17161;

    // 0x142a23f25: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23f37: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23f3c: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23f53: mov qword ptr [rbp - 0x430], rcx
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v17308;

    // 0x142a23fd5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23fdc: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v17470;

    // 0x142a24022: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24029: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17560;

    // 0x142a24065: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2406c: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v17646;

    // 0x142a240ab: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a240b2: mov qword ptr [rbp - 0x2d0], rsi
    *(uint64_t*)0x7fff001feb60 = v17734;

    // 0x142a240f1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a240f7: mov qword ptr [rbp - 0x2c0], rcx
    *(uint64_t*)0x7fff001feb70 = v17820;

    // 0x142a24115: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17846;

    // 0x142a2412b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24135: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24150: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17934;

    // 0x142a2416b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2417d: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24188: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a241d3: mov qword ptr [rbp - 0x510], rdx
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v18131;

    // 0x142a241e0: mov qword ptr [rbp - 0x530], rcx
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v18148;

    // 0x142a241f4: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a241ff: mov byte ptr [rbp - 0x37], sil
    *(uint8_t*)0x7fff001fedf9 = 0x0;

    // 0x142a24203: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2420c: mov qword ptr [rbp - 0x578], rsi
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v18209;

    // 0x142a2422f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18260;

    // 0x142a24241: mov dword ptr [rbp - 0x418], r8d
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint8_t*)0x7fff001fea18 = 0x0;
    *(uint32_t*)0x7fff001fea18 = 0x0;

    // 0x142a24257: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24262: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24270: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2428d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18406;

    // 0x142a24297: mov dword ptr [rbp - 0x414], eax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint32_t*)0x7fff001fea1c = 0x0;

    // 0x142a242be: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v18461;

    // 0x142a242da: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a242eb: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24311: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18578;

    // 0x142a24334: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2433c: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24344: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24362: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18722;

    // 0x142a24394: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v18790;

    // 0x142a243db: mov dword ptr [rbp - 0xf0], ecx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x142a243e8: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a243f9: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24410: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18977;

    // 0x142a24433: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142a24449: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24459: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24460: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2447b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19153;

    // 0x142a244a5: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a244af: mov qword ptr [rbp - 0x2b0], rcx
    *(uint64_t*)0x7fff001feb80 = v19239;

    // 0x142a244b6: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a244d1: mov qword ptr [rbp - 0x4f0], rcx
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v19295;

    // 0x142a244f5: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24500: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2450b: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24524: mov qword ptr [rbp - 0x4e8], rcx
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v19445;

    // 0x142a24556: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v19472;

    // 0x142a24576: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24584: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a245a2: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v19612;

    // 0x142a245cf: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a245d8: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a245e0: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a245fe: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v19764;

    // 0x142a2463d: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v19832;

    // 0x142a24674: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v19909;

    // 0x142a246a6: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a246ad: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a246c5: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20023;

    // 0x142a246fc: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2470e: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24714: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2472f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20195;

    // 0x142a24754: mov qword ptr [rbp - 0x4e0], rdi
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v20239;

    // 0x142a24774: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24787: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a247a2: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20354;

    // 0x142a247c1: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a247d0: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a247d8: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a247ef: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v20502;

    // 0x142a24872: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a248b5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a248f5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a24a56: mov qword ptr [rbp - 0x400], r14
    *(uint8_t*)0x7fff001fea37 = 0x4f;
    *(uint8_t*)0x7fff001fea36 = 0x8e;
    *(uint8_t*)0x7fff001fea35 = 0x8b;
    *(uint8_t*)0x7fff001fea34 = 0x4c;
    *(uint8_t*)0x7fff001fea33 = 0xf;
    *(uint8_t*)0x7fff001fea32 = 0x16;
    *(uint8_t*)0x7fff001fea31 = 0x4f;
    *(uint64_t*)0x7fff001fea30 = v21168;

    // 0x142a24aca: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x1;
    *(uint8_t*)0x7fff001fea4b = 0x40;
    *(uint8_t*)0x7fff001fea4a = 0x27;
    *(uint8_t*)0x7fff001fea49 = 0xbf;
    *(uint64_t*)0x7fff001fea48 = v21284;

    // 0x142a24aec: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x8c;
    *(uint8_t*)0x7fff001fecc6 = 0xf9;
    *(uint8_t*)0x7fff001fecc5 = 0x22;
    *(uint8_t*)0x7fff001fecc4 = 0xd2;
    *(uint8_t*)0x7fff001fecc3 = 0xb9;
    *(uint8_t*)0x7fff001fecc2 = 0x36;
    *(uint8_t*)0x7fff001fecc1 = 0x7b;
    *(uint64_t*)0x7fff001fecc0 = v21316;

    // 0x142a24b16: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21368;

    // 0x142a24b2b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd29c534466d4231;

    // 0x142a24b31: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v21414;

    // 0x142a24b3e: mov dword ptr [rbp - 0x348], ecx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x142a24b81: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd28e74b402c8886;

    // 0x142a24b87: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v21520;

    // 0x142a24b94: mov dword ptr [rbp - 0x350], ecx
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x142a24bc9: mov dword ptr [rbp - 0x28], r10d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142a24bde: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x954e6a7e79f62da8;

    // 0x142a24be4: mov qword ptr [rbp - 0x508], rdx
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v21640;

    // 0x142a24bf1: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x142a24ca0: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x3a;
    *(uint8_t*)0x7fff001fed2e = 0xb0;
    *(uint8_t*)0x7fff001fed2d = 0x3;
    *(uint8_t*)0x7fff001fed2c = 0xf6;
    *(uint8_t*)0x7fff001fed2b = 0x74;
    *(uint8_t*)0x7fff001fed2a = 0x94;
    *(uint8_t*)0x7fff001fed29 = 0x27;
    *(uint64_t*)0x7fff001fed28 = v21837;

    // 0x142a24cc4: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v21879;

    // 0x142a24cd5: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21901;

    // 0x142a24d18: add qword ptr [rbp - 0x3f8], r9
    *(uint8_t*)0x7fff001fea3f = 0xea;
    *(uint8_t*)0x7fff001fea3e = 0x39;
    *(uint8_t*)0x7fff001fea3d = 0xc8;
    *(uint8_t*)0x7fff001fea3c = 0xf;
    *(uint8_t*)0x7fff001fea3b = 0x74;
    *(uint8_t*)0x7fff001fea3a = 0x8f;
    *(uint8_t*)0x7fff001fea39 = 0xfb;
    *(uint64_t*)0x7fff001fea38 = v2792;

    // 0x142a24d65: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc6c8510e33064be9;

    // 0x142a24de4: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22223;

    // 0x142a24e04: mov qword ptr [rbp - 0x3f0], r12
    *(uint8_t*)0x7fff001fea47 = 0xa4;
    *(uint8_t*)0x7fff001fea46 = 0x4d;
    *(uint8_t*)0x7fff001fea45 = 0xa3;
    *(uint8_t*)0x7fff001fea44 = 0x9c;
    *(uint8_t*)0x7fff001fea43 = 0xdc;
    *(uint8_t*)0x7fff001fea42 = 0x70;
    *(uint8_t*)0x7fff001fea41 = 0x43;
    *(uint64_t*)0x7fff001fea40 = v22281;

    // 0x142a24e1c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22310;

    // 0x142a24e31: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa0f8174f2740d34c;

    // 0x142a24e38: mov qword ptr [rbp - 0x500], rsi
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v22356;

    // 0x142a24e42: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142a24e82: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x307402eead414006;

    // 0x142a24e89: mov qword ptr [rbp - 0x4f8], rsi
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v22460;

    // 0x142a24e93: mov dword ptr [rbp - 0x1b8], edx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x142a24ed6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3985e62ca2be073b;

    // 0x142a24edd: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22564;

    // 0x142a24ee4: mov dword ptr [rbp - 0x1b0], edx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x142a24f14: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v22626;

    // 0x142a24f44: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22682;

    // 0x142a24f52: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v22695;

    // 0x142a24f7e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22750;

    // 0x142a24f85: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v22768;

    // 0x142a24f96: mov dword ptr [rbp - 0x2f8], eax
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x142a24fb3: mov dword ptr [rbp - 0x2f0], ecx
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x142a25038: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v23005;

    // 0x142a2504d: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v23032;

    // 0x142a251d6: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v23423;

    // 0x142a251eb: mov qword ptr [rbp - 0x3e0], r13
    *(uint8_t*)0x7fff001fea57 = 0x2d;
    *(uint8_t*)0x7fff001fea56 = 0xe3;
    *(uint8_t*)0x7fff001fea55 = 0x74;
    *(uint8_t*)0x7fff001fea54 = 0x37;
    *(uint8_t*)0x7fff001fea53 = 0xd0;
    *(uint8_t*)0x7fff001fea52 = 0xa6;
    *(uint8_t*)0x7fff001fea51 = 0xef;
    *(uint64_t*)0x7fff001fea50 = v23451;

    // 0x142a25215: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v23510;

    // 0x142a25239: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2526f: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v23613;
```
