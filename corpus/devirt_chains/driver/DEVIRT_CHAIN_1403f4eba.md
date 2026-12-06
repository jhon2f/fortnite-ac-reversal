# Devirtualized pseudocode — chain driver_1403f4eba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f4eba` |
| seed | `0x716c701add9eab16` |
| insns_emulated | `4000` |
| expected_insns | `752` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d377` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 727 |
| raw mem_writes | 7257 |
| stmts after lifting | 7984 |
| constant-only writes before fold | 7542 |
| constant-only writes after fold  | 7542 |
| byte-stores coalesced | 82 |
| stmts killed by DCE | 6967 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d379
```

## CSE common sub-expressions

```
    t1 = (v5662 * v5664)
    t2 = (v5664 - v5527)
    t3 = (v5666 - v5713)
    t4 = (v5822 - v5820)
    t5 = (v5824 - v5813)
    t6 = (v5840 + v5832)
    t7 = (v5955 + v5963)
    t8 = (v6104 - v6102)
    t9 = (v6114 + v6102)
   t10 = extract<63:56>(v2048)
   t11 = extract<55:48>(v2048)
   t12 = extract<47:40>(v2048)
   t13 = extract<39:32>(v2048)
   t14 = extract<31:24>(v2048)
   t15 = extract<23:16>(v2048)
   t16 = extract<15:8>(v2048)
   t17 = extract<63:56>(v2050)
   t18 = extract<55:48>(v2050)
   t19 = extract<47:40>(v2050)
   t20 = extract<39:32>(v2050)
   t21 = extract<31:24>(v2050)
   t22 = extract<23:16>(v2050)
   t23 = extract<15:8>(v2050)
   t24 = extract<63:56>(v2054)
   t25 = extract<55:48>(v2054)
   t26 = extract<47:40>(v2054)
   t27 = extract<39:32>(v2054)
   t28 = extract<31:24>(v2054)
   t29 = extract<23:16>(v2054)
   t30 = extract<15:8>(v2054)
   t31 = extract<63:56>(v2058)
   t32 = extract<55:48>(v2058)
   t33 = extract<47:40>(v2058)
   t34 = extract<39:32>(v2058)
   t35 = extract<31:24>(v2058)
   t36 = extract<23:16>(v2058)
   t37 = extract<15:8>(v2058)
   t38 = extract<63:56>(v2056)
   t39 = extract<55:48>(v2056)
   t40 = extract<47:40>(v2056)
   t41 = extract<39:32>(v2056)
   t42 = extract<31:24>(v2056)
   t43 = extract<23:16>(v2056)
   t44 = extract<15:8>(v2056)
   t45 = extract<63:56>(v2051)
   t46 = extract<55:48>(v2051)
   t47 = extract<47:40>(v2051)
   t48 = extract<39:32>(v2051)
   t49 = extract<31:24>(v2051)
   t50 = extract<23:16>(v2051)
   t51 = extract<15:8>(v2051)
   t52 = extract<63:56>(v2053)
   t53 = extract<55:48>(v2053)
   t54 = extract<47:40>(v2053)
   t55 = extract<39:32>(v2053)
   t56 = extract<31:24>(v2053)
   t57 = extract<23:16>(v2053)
   t58 = extract<15:8>(v2053)
   t59 = extract<63:56>(v2055)
   t60 = extract<55:48>(v2055)
   t61 = extract<47:40>(v2055)
   t62 = extract<39:32>(v2055)
   t63 = extract<31:24>(v2055)
   t64 = extract<23:16>(v2055)
   t65 = extract<15:8>(v2055)
   t66 = extract<63:56>(v2057)
   t67 = extract<55:48>(v2057)
   t68 = extract<47:40>(v2057)
   t69 = extract<39:32>(v2057)
   t70 = extract<31:24>(v2057)
   t71 = extract<23:16>(v2057)
   t72 = extract<15:8>(v2057)
   t73 = extract<63:56>(v2403)
   t74 = extract<55:48>(v2403)
   t75 = extract<47:40>(v2403)
   t76 = extract<39:32>(v2403)
   t77 = extract<31:24>(v2403)
   t78 = extract<23:16>(v2403)
   t79 = extract<15:8>(v2403)
   t80 = extract<63:56>(v2059)
   t81 = extract<55:48>(v2059)
   t82 = extract<47:40>(v2059)
   t83 = extract<39:32>(v2059)
   t84 = extract<31:24>(v2059)
   t85 = extract<23:16>(v2059)
   t86 = extract<15:8>(v2059)
   t87 = extract<63:56>(v2049)
   t88 = extract<55:48>(v2049)
   t89 = extract<47:40>(v2049)
   t90 = extract<39:32>(v2049)
   t91 = extract<31:24>(v2049)
   t92 = extract<23:16>(v2049)
   t93 = extract<15:8>(v2049)
   t94 = extract<63:56>(v4171)
   t95 = extract<55:48>(v4171)
   t96 = extract<47:40>(v4171)
   t97 = extract<39:32>(v4171)
   t98 = extract<31:24>(v4171)
   t99 = extract<23:16>(v4171)
  t100 = extract<15:8>(v4171)
  t101 = extract<63:56>(v4184)
  t102 = extract<55:48>(v4184)
  t103 = extract<47:40>(v4184)
  t104 = extract<39:32>(v4184)
  t105 = extract<31:24>(v4184)
  t106 = extract<23:16>(v4184)
  t107 = extract<15:8>(v4184)
  t108 = extract<63:56>(v4197)
  t109 = extract<55:48>(v4197)
  t110 = extract<47:40>(v4197)
  t111 = extract<39:32>(v4197)
  t112 = extract<31:24>(v4197)
  t113 = extract<23:16>(v4197)
  t114 = extract<15:8>(v4197)
  t115 = extract<63:56>(v4210)
  t116 = extract<55:48>(v4210)
  t117 = extract<47:40>(v4210)
  t118 = extract<39:32>(v4210)
  t119 = extract<31:24>(v4210)
  t120 = extract<23:16>(v4210)
  t121 = extract<15:8>(v4210)
  t122 = extract<63:56>(v5967)
  t123 = extract<55:48>(v5967)
  t124 = extract<47:40>(v5967)
  t125 = extract<39:32>(v5967)
  t126 = extract<31:24>(v5967)
  t127 = extract<23:16>(v5967)
  t128 = extract<15:8>(v5967)
  t129 = extract<63:56>(v6118)
  t130 = extract<55:48>(v6118)
  t131 = extract<47:40>(v6118)
  t132 = extract<39:32>(v6118)
  t133 = extract<31:24>(v6118)
  t134 = extract<23:16>(v6118)
  t135 = extract<15:8>(v6118)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14247fcfb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407ab6f0: mov rbp, rsp
    rbp = v2770;

    // 0x1407ab6fa: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1407ab702: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1407ab725: mov rdx, rcx
    rdx = v2818;

    // 0x1407ab74a: mov r10, rax
    r10 = v2863;

    // 0x1407ab75f: mov rsi, rax
    rsi = v2884;

    // 0x1407ab766: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1407ab78b: imul rdx, rdi
    rdx = v2838;

    // 0x1407ab7ba: mov r8, rdi
    r8 = v2981;

    // 0x1407ab7d4: sub rcx, rdi
    rcx = v3021;

    // 0x1407ab7eb: add r8, rdi
    r8 = v3051;

    // 0x1407ab7ee: add r8, rdx
    r8 = v3059;

    // 0x1407ab7fa: mov rsi, rax
    rsi = v2899;

    // 0x1407ab7fd: mov r10, rax
    r10 = v2899;

    // 0x1407ab80a: mov r13, rax
    r13 = v2899;

    // 0x1407ab818: mov r15, r9
    r15 = v3099;

    // 0x1407ab826: add r15, r14
    r15 = v3139;

    // 0x1407ab830: mov rdi, r11
    rdi = v3151;

    // 0x1407ab837: add rdi, r15
    rdi = v3143;

    // 0x1407ab8ae: mov r11, rdx
    r11 = v3181;

    // 0x1407ab958: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2673;

    // 0x1407ab970: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x1407ab996: mov r13, qword ptr [rbp - 0x10]
    r13 = v2794;

    // 0x1407ab9a3: mov r11, rdi
    r11 = v3713;

    // 0x1407ab9b7: mov rdi, r15
    rdi = v3666;

    // 0x1407ab9c1: mov rcx, rdi
    rcx = v3771;

    // 0x1407ab9c8: mov r8, rdi
    r8 = v3771;

    // 0x1407ab9e6: mov r14, r8
    r14 = v3817;

    // 0x1407ab9f3: mov r8, r15
    r8 = v3666;

    // 0x1407ab9fd: mov rcx, r8
    rcx = v3834;

    // 0x1407aba04: mov rdi, r8
    rdi = v3834;

    // 0x1407aba18: mov r9, r15
    r9 = v3666;

    // 0x1407aba22: mov rcx, r9
    rcx = v3874;

    // 0x1407aba29: mov r10, r9
    r10 = v3874;

    // 0x1407aba5f: mov rdx, r15
    rdx = v3666;

    // 0x1407aba69: mov rcx, rdx
    rcx = v3963;

    // 0x1407aba70: mov r8, rdx
    r8 = v3963;

    // 0x1407aba91: mov r12, qword ptr [rbp - 0x28]
    r12 = v2884;

    // 0x1407aba99: add rsi, r11
    rsi = v3747;

    // 0x1407abacb: mov r9, r15
    r9 = v3666;

    // 0x1407abad5: mov rcx, r9
    rcx = v4099;

    // 0x1407abadc: mov r10, r9
    r10 = v4099;

    // 0x1407abafd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x1407abb01: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1407abb08: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1407abb13: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1407abb1e: mov rax, qword ptr [rcx + 0x120]
    rax = v2057;

    // 0x1407abb2c: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1407abb53: mov r14, rax
    r14 = v4231;

    // 0x1407abb64: mov rax, rcx
    rax = v4225;

    // 0x1407abb67: mov r9, rcx
    r9 = v4225;

    // 0x1407abb6a: xor r9, r8
    r9 = v4251;

    // 0x1407abb71: mov rcx, r9
    rcx = v4264;

    // 0x1407abb78: mov rdi, r9
    rdi = v4264;

    // 0x1407abb8c: mov r11, rax
    r11 = v4253;

    // 0x1407abb8f: mov r10, rax
    r10 = v4253;

    // 0x1407abb92: xor r11, rsi
    r11 = v4293;

    // 0x1407abb99: mov rcx, r11
    rcx = v4306;

    // 0x1407abba0: mov rax, r11
    rax = v4306;

    // 0x1407abbd2: mov rdi, r10
    rdi = v4297;

    // 0x1407abbd5: xor rdi, rsi
    rdi = v4373;

    // 0x1407abbdc: mov rcx, rdi
    rcx = v4384;

    // 0x1407abbe3: mov r9, rdi
    r9 = v4384;

    // 0x1407abc1c: sub r9, rdx
    r9 = v4464;

    // 0x1407abc38: mov r8, r10
    r8 = v4297;

    // 0x1407abc3f: xor r8, rdi
    r8 = v4498;

    // 0x1407abc46: mov rcx, r8
    rcx = v4520;

    // 0x1407abc4d: mov r11, r8
    r11 = v4520;

    // 0x1407abc7a: mov rbx, rcx
    rbx = v4601;

    // 0x1407abc87: mov rdi, r10
    rdi = v4297;

    // 0x1407abc8a: xor rdi, rsi
    rdi = v4605;

    // 0x1407abc91: mov rcx, rdi
    rcx = v4616;

    // 0x1407abc98: mov r11, rdi
    r11 = v4616;

    // 0x1407abcb6: add r9, rdx
    r9 = v4440;

    // 0x1407abcb9: mov rax, r11
    rax = v4676;

    // 0x1407abcbc: sub rax, r9
    rax = v4691;

    // 0x1407abcd0: add r10, r9
    r10 = v4683;

    // 0x1407abcdd: mov r14, qword ptr [rbp - 0x40]
    r14 = v2899;

    // 0x1407abce1: mov rsi, r14
    rsi = v4725;

    // 0x1407abce4: xor rsi, rdx
    rsi = v4723;

    // 0x1407abceb: mov rcx, rsi
    rcx = v4736;

    // 0x1407abcf2: mov rax, rsi
    rax = v4736;

    // 0x1407abd06: mov r9, r14
    r9 = v4725;

    // 0x1407abd09: xor r9, rdi
    r9 = v4765;

    // 0x1407abd10: mov rcx, r9
    rcx = v4776;

    // 0x1407abd17: mov r13, r9
    r13 = v4776;

    // 0x1407abd49: mov rbx, r14
    rbx = v4725;

    // 0x1407abd4c: mov rdi, r14
    rdi = v4725;

    // 0x1407abd4f: xor rdi, rsi
    rdi = v4843;

    // 0x1407abd56: mov rcx, rdi
    rcx = v4856;

    // 0x1407abd5d: mov r9, rdi
    r9 = v4856;

    // 0x1407abd7e: mov r15, qword ptr [rbp - 0x20]
    r15 = v2865;

    // 0x1407abd85: mov r14, qword ptr [rbp - 0x10]
    r14 = v2794;

    // 0x1407abd96: sub r9, r10
    r9 = v4925;

    // 0x1407abdb5: mov rdi, rbx
    rdi = v4845;

    // 0x1407abdb8: mov r12, rbx
    r12 = v4845;

    // 0x1407abdbb: xor rdi, rsi
    rdi = v4961;

    // 0x1407abdc2: mov rcx, rdi
    rcx = v4974;

    // 0x1407abdc9: mov r13, rdi
    r13 = v4974;

    // 0x1407abdf3: mov rbx, rsi
    rbx = v5045;

    // 0x1407abe00: mov r13, r12
    r13 = v4965;

    // 0x1407abe03: xor r13, rsi
    r13 = v5049;

    // 0x1407abe0a: mov rcx, r13
    rcx = v5060;

    // 0x1407abe11: mov rdi, r13
    rdi = v5060;

    // 0x1407abe18: shr rdi, cl
    rdi = v5075;

    // 0x1407abe2e: sub rdi, r10
    rdi = v5120;

    // 0x1407abe31: sub rdi, r9
    rdi = v5127;

    // 0x1407abe55: mov r12, r14
    r12 = v4916;

    // 0x1407abe66: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3666;

    // 0x1407abe6a: mov rdi, rdx
    rdi = v5180;

    // 0x1407abe74: mov rcx, rdi
    rcx = v5191;

    // 0x1407abe7b: mov rax, rdi
    rax = v5191;

    // 0x1407abe8f: mov r14, qword ptr [rbp - 0x18]
    r14 = v3067;

    // 0x1407abe93: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4025;

    // 0x1407abeac: mov rbx, rdx
    rbx = v5180;

    // 0x1407abeb6: mov rcx, rbx
    rcx = v5259;

    // 0x1407abebd: mov rdi, rbx
    rdi = v5259;

    // 0x1407abee8: mov r14, rdx
    r14 = v5180;

    // 0x1407abef2: mov rcx, r14
    rcx = v5326;

    // 0x1407abef9: mov rdi, r14
    rdi = v5326;

    // 0x1407abf2c: add rdi, r10
    rdi = v4715;

    // 0x1407abf39: sub rsi, rdi
    rsi = v5414;

    // 0x1407abf50: mov r12, rdx
    r12 = v5180;

    // 0x1407abf5a: mov rcx, r12
    rcx = v5448;

    // 0x1407abf61: mov r15, r12
    r15 = v5448;

    // 0x1407abf98: mov r12, rdx
    r12 = v5180;

    // 0x1407abf9b: mov r8, rdx
    r8 = v5180;

    // 0x1407abfa5: mov rcx, r12
    rcx = v5536;

    // 0x1407abfac: mov rdx, r12
    rdx = v5536;

    // 0x1407abfc3: mov rax, rdx
    rax = v5583;

    // 0x1407abfc6: sub rax, r10
    rax = v5590;

    // 0x1407abfc9: sub rax, r9
    rax = v5592;

    // 0x1407abfcc: sub rax, r13
    rax = v5600;

    // 0x1407abfcf: sub rax, rsi
    rax = v5608;

    // 0x1407abfdf: add rdi, qword ptr [rbp - 0x58]
    rdi = v4158;

    // 0x1407abfe3: add rdi, rsi
    rdi = v5634;

    // 0x1407abfea: add rdi, rcx
    rdi = v5642;

    // 0x1407abff7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4171;

    // 0x1407abffe: imul rax, rcx
    rax = t1;

    // 0x1407ac002: mov r9, r8
    r9 = v5527;

    // 0x1407ac005: sub rcx, r8
    rcx = t2;

    // 0x1407ac008: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4231;

    // 0x1407ac010: add r9, rsi
    r9 = v5670;

    // 0x1407ac013: mov r8, qword ptr [rbp - 0x28]
    r8 = v4647;

    // 0x1407ac017: or r8, qword ptr [rbp - 0x48]
    r8 = v4446;

    // 0x1407ac01b: mov r10, qword ptr [rbp - 0x60]
    r10 = v4297;

    // 0x1407ac022: mov r14, r9
    r14 = v5686;

    // 0x1407ac029: add rsi, r10
    rsi = v5715;

    // 0x1407ac02c: sub rcx, rsi
    rcx = v5672;

    // 0x1407ac02f: mov r9, qword ptr [rbp - 0x20]
    r9 = v5091;

    // 0x1407ac033: or r9, qword ptr [rbp - 0x38]
    r9 = v4935;

    // 0x1407ac03b: sub rax, r14
    rax = t3;

    // 0x1407ac03e: sub rax, rcx
    rax = v5748;

    // 0x1407ac041: sub rax, r10
    rax = v5756;

    // 0x1407ac044: add r10, r14
    r10 = v5713;

    // 0x1407ac047: add r10, rcx
    r10 = v5772;

    // 0x1407ac04a: mov rcx, rbx
    rcx = v5565;

    // 0x1407ac04d: or rcx, qword ptr [rbp - 0x18]
    rcx = v5391;

    // 0x1407ac055: add r10, rax
    r10 = v5780;

    // 0x1407ac062: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1407ac069: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2792;

    // 0x1407ac070: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4184;

    // 0x1407ac077: sub rsi, r15
    rsi = t4;

    // 0x1407ac07a: sub rsi, r8
    rsi = t5;

    // 0x1407ac087: add r14, rsi
    r14 = t6;

    // 0x1407ac093: mov r12, rax
    r12 = v5854;

    // 0x1407ac096: mov rax, qword ptr [rbp - 0x78]
    rax = v4583;

    // 0x1407ac0b4: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x1407ac0c9: mov rdi, r9
    rdi = v5737;

    // 0x1407ac0cc: or rdi, rcx
    rdi = v5790;

    // 0x1407ac0d3: or rdi, r10
    rdi = v5936;

    // 0x1407ac0e6: imul r14, rdi
    r14 = v5842;

    // 0x1407ac0ea: add r10, r14
    r10 = t7;

    // 0x1407ac103: add r8, r15
    r8 = v5820;

    // 0x1407ac10d: mov r15, qword ptr [rbp - 0x48]
    r15 = v4446;

    // 0x1407ac111: or r9, r15
    r9 = v6015;

    // 0x1407ac114: mov r12, qword ptr [rbp - 0x28]
    r12 = v4647;

    // 0x1407ac118: or r9, r12
    r9 = v6024;

    // 0x1407ac125: mov r10, qword ptr [rbp - 0x40]
    r10 = v2899;

    // 0x1407ac12d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3713;

    // 0x1407ac13e: sub r8, r10
    r8 = v6055;

    // 0x1407ac145: add r8, r10
    r8 = v6051;

    // 0x1407ac148: add r8, r14
    r8 = v6041;

    // 0x1407ac152: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4197;

    // 0x1407ac159: mov r9, qword ptr [rbp - 0x98]
    r9 = v4210;

    // 0x1407ac160: sub r9, r8
    r9 = t8;

    // 0x1407ac163: imul r9, rdi
    r9 = v6106;

    // 0x1407ac167: add r9, r8
    r9 = t9;

    // 0x1407ac171: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4044;

    // 0x1407ac18c: add rdi, r8
    rdi = v6137;

    // 0x1407ac19c: mov r14, qword ptr [rbp - 0x38]
    r14 = v4935;

    // 0x1407ac1a4: lea r9, [rdi + r8]
    r9 = v6161;

    // 0x1407ac1bd: sub rdx, r8
    rdx = v6201;

    // 0x1407ac1c0: sub rdx, r10
    rdx = v6209;

    // 0x1407ac1d8: add r9, r10
    r9 = v6239;

    // 0x1407ac1e8: add rdx, rdi
    rdx = v6257;

    // 0x1407ac1fc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4231;

    // 0x1407ac21c: add rdi, r8
    rdi = v6298;

    // 0x1407ac223: sub r8, rdi
    r8 = v6294;

    // 0x1407ac226: add rsi, r8
    rsi = v5872;

    // 0x1407ac22d: sub r8, rsi
    r8 = v6312;

    // 0x1407ac23a: add r9, r8
    r9 = v6340;

    // 0x1407ac241: sub r8, r9
    r8 = v6332;

    // 0x1407ac24e: add r10, r8
    r10 = v6362;

    // 0x1407ac256: sub r8, r10
    r8 = v6354;

    // 0x1407ac263: add r11, r8
    r11 = v6384;

    // 0x1407ac26a: add rdx, qword ptr [rbp - 0xb8]
    rdx = v3685;

    // 0x1407ac271: add rdx, rdi
    rdx = v6398;

    // 0x1407ac274: add rdx, rsi
    rdx = v6406;

    // 0x1407ac277: add rdx, r9
    rdx = v6414;

    // 0x1407ac27a: add rdx, r10
    rdx = v6422;

    // 0x1407ac27d: add rdx, r11
    rdx = v6430;

    // 0x1407ac291: mov r12, rax
    r12 = v5887;

    // 0x1407ac29b: pop rbp
    rbp = v2057;

    // 0x1403bb700: mov rsp, r12
    rsp = v6464;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5801;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5967;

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
    rax = v6083;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v6118;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bb710: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t10;
    *(uint8_t*)0x7fff001fee4e = t11;
    *(uint8_t*)0x7fff001fee4d = t12;
    *(uint8_t*)0x7fff001fee4c = t13;
    *(uint8_t*)0x7fff001fee4b = t14;
    *(uint8_t*)0x7fff001fee4a = t15;
    *(uint8_t*)0x7fff001fee49 = t16;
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
    *(uint8_t*)0x7fff001fee77 = t17;
    *(uint8_t*)0x7fff001fee76 = t18;
    *(uint8_t*)0x7fff001fee75 = t19;
    *(uint8_t*)0x7fff001fee74 = t20;
    *(uint8_t*)0x7fff001fee73 = t21;
    *(uint8_t*)0x7fff001fee72 = t22;
    *(uint8_t*)0x7fff001fee71 = t23;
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
    *(uint8_t*)0x7fff001fee97 = t24;
    *(uint8_t*)0x7fff001fee96 = t25;
    *(uint8_t*)0x7fff001fee95 = t26;
    *(uint8_t*)0x7fff001fee94 = t27;
    *(uint8_t*)0x7fff001fee93 = t28;
    *(uint8_t*)0x7fff001fee92 = t29;
    *(uint8_t*)0x7fff001fee91 = t30;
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
    *(uint8_t*)0x7fff001feecf = t31;
    *(uint8_t*)0x7fff001feece = t32;
    *(uint8_t*)0x7fff001feecd = t33;
    *(uint8_t*)0x7fff001feecc = t34;
    *(uint8_t*)0x7fff001feecb = t35;
    *(uint8_t*)0x7fff001feeca = t36;
    *(uint8_t*)0x7fff001feec9 = t37;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t38;
    *(uint8_t*)0x7fff001fee26 = t39;
    *(uint8_t*)0x7fff001fee25 = t40;
    *(uint8_t*)0x7fff001fee24 = t41;
    *(uint8_t*)0x7fff001fee23 = t42;
    *(uint8_t*)0x7fff001fee22 = t43;
    *(uint8_t*)0x7fff001fee21 = t44;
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
    *(uint8_t*)0x7fff001fef2f = t45;
    *(uint8_t*)0x7fff001fef2e = t46;
    *(uint8_t*)0x7fff001fef2d = t47;
    *(uint8_t*)0x7fff001fef2c = t48;
    *(uint8_t*)0x7fff001fef2b = t49;
    *(uint8_t*)0x7fff001fef2a = t50;
    *(uint8_t*)0x7fff001fef29 = t51;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t52;
    *(uint8_t*)0x7fff001fef3e = t53;
    *(uint8_t*)0x7fff001fef3d = t54;
    *(uint8_t*)0x7fff001fef3c = t55;
    *(uint8_t*)0x7fff001fef3b = t56;
    *(uint8_t*)0x7fff001fef3a = t57;
    *(uint8_t*)0x7fff001fef39 = t58;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t59;
    *(uint8_t*)0x7fff001fef46 = t60;
    *(uint8_t*)0x7fff001fef45 = t61;
    *(uint8_t*)0x7fff001fef44 = t62;
    *(uint8_t*)0x7fff001fef43 = t63;
    *(uint8_t*)0x7fff001fef42 = t64;
    *(uint8_t*)0x7fff001fef41 = t65;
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
    *(uint8_t*)0x7fff001fef67 = t66;
    *(uint8_t*)0x7fff001fef66 = t67;
    *(uint8_t*)0x7fff001fef65 = t68;
    *(uint8_t*)0x7fff001fef64 = t69;
    *(uint8_t*)0x7fff001fef63 = t70;
    *(uint8_t*)0x7fff001fef62 = t71;
    *(uint8_t*)0x7fff001fef61 = t72;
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
    *(uint8_t*)0x7fff001fef97 = t73;
    *(uint8_t*)0x7fff001fef96 = t74;
    *(uint8_t*)0x7fff001fef95 = t75;
    *(uint8_t*)0x7fff001fef94 = t76;
    *(uint8_t*)0x7fff001fef93 = t77;
    *(uint8_t*)0x7fff001fef92 = t78;
    *(uint8_t*)0x7fff001fef91 = t79;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t80;
    *(uint8_t*)0x7fff001fef9e = t81;
    *(uint8_t*)0x7fff001fef9d = t82;
    *(uint8_t*)0x7fff001fef9c = t83;
    *(uint8_t*)0x7fff001fef9b = t84;
    *(uint8_t*)0x7fff001fef9a = t85;
    *(uint8_t*)0x7fff001fef99 = t86;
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
    *(uint8_t*)0x7fff001fefb7 = t87;
    *(uint8_t*)0x7fff001fefb6 = t88;
    *(uint8_t*)0x7fff001fefb5 = t89;
    *(uint8_t*)0x7fff001fefb4 = t90;
    *(uint8_t*)0x7fff001fefb3 = t91;
    *(uint8_t*)0x7fff001fefb2 = t92;
    *(uint8_t*)0x7fff001fefb1 = t93;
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

    // 0x1403f4ed1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14247fd0c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14247fd1d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407ab6ef: push rbp
    *(uint8_t*)0x7fff001fee37 = t66;
    *(uint8_t*)0x7fff001fee36 = t67;
    *(uint8_t*)0x7fff001fee35 = t68;
    *(uint8_t*)0x7fff001fee34 = t69;
    *(uint8_t*)0x7fff001fee33 = t70;
    *(uint8_t*)0x7fff001fee32 = t71;
    *(uint8_t*)0x7fff001fee31 = t72;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407ab70a: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1407ab744: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x674bb0da06d5a99a;

    // 0x1407ab759: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc1a986020f13f648;

    // 0x1407ab762: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2884;

    // 0x1407ab778: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc1a986020f13f647;

    // 0x1407ab77e: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1407ab784: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x1407ab78f: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1407ab7a6: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1407ab7f1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3067;

    // 0x1407ab80d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2899;

    // 0x1407ab874: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ab87c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ab8b8: cmp r14, r15
    *(bytes<0>*)<sym> = v3139;

    // 0x1407ab8bf: cmp rdx, r15
    *(bytes<0>*)<sym> = v3181;

    // 0x1407ab919: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ab930: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ab93c: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ab94a: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ab977: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3685;

    // 0x1407ab9a6: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xb4;
    *(uint8_t*)0x7fff001fed8e = 0x73;
    *(uint8_t*)0x7fff001fed8d = 0xee;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0xc7;
    *(uint8_t*)0x7fff001fed8a = 0xc8;
    *(uint8_t*)0x7fff001fed89 = 0xba;
    *(uint64_t*)0x7fff001fed88 = v3713;

    // 0x1407aba5b: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v3666;

    // 0x1407aba9c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xb4;
    *(uint8_t*)0x7fff001fedc6 = 0x73;
    *(uint8_t*)0x7fff001fedc5 = 0xee;
    *(uint8_t*)0x7fff001fedc4 = 0x7a;
    *(uint8_t*)0x7fff001fedc3 = 0xc7;
    *(uint8_t*)0x7fff001fedc2 = 0xc8;
    *(uint8_t*)0x7fff001fedc1 = 0xba;
    *(uint64_t*)0x7fff001fedc0 = v4025;

    // 0x1407abaa3: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x6c;
    *(uint8_t*)0x7fff001fed86 = 0x12;
    *(uint8_t*)0x7fff001fed85 = 0x4d;
    *(uint8_t*)0x7fff001fed84 = 0x94;
    *(uint8_t*)0x7fff001fed83 = 0x73;
    *(uint8_t*)0x7fff001fed82 = 0xc8;
    *(uint8_t*)0x7fff001fed81 = 0x83;
    *(uint64_t*)0x7fff001fed80 = v4044;

    // 0x1407abafa: cmp r10, rax
    *(bytes<0>*)<sym> = 0x149d5b9c678a7d1;

    // 0x1407abb04: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x28;
    *(uint8_t*)0x7fff001fedde = 0x58;
    *(uint8_t*)0x7fff001feddd = 0xb4;
    *(uint8_t*)0x7fff001feddc = 0xa5;
    *(uint8_t*)0x7fff001feddb = 0x18;
    *(uint8_t*)0x7fff001fedda = 0xf5;
    *(uint8_t*)0x7fff001fedd9 = 0x76;
    *(uint64_t*)0x7fff001fedd8 = v4158;

    // 0x1407abb0c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t94;
    *(uint8_t*)0x7fff001fedae = t95;
    *(uint8_t*)0x7fff001fedad = t96;
    *(uint8_t*)0x7fff001fedac = t97;
    *(uint8_t*)0x7fff001fedab = t98;
    *(uint8_t*)0x7fff001fedaa = t99;
    *(uint8_t*)0x7fff001feda9 = t100;
    *(uint64_t*)0x7fff001feda8 = v4171;

    // 0x1407abb17: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t101;
    *(uint8_t*)0x7fff001feda6 = t102;
    *(uint8_t*)0x7fff001feda5 = t103;
    *(uint8_t*)0x7fff001feda4 = t104;
    *(uint8_t*)0x7fff001feda3 = t105;
    *(uint8_t*)0x7fff001feda2 = t106;
    *(uint8_t*)0x7fff001feda1 = t107;
    *(uint64_t*)0x7fff001feda0 = v4184;

    // 0x1407abb25: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t108;
    *(uint8_t*)0x7fff001fed96 = t109;
    *(uint8_t*)0x7fff001fed95 = t110;
    *(uint8_t*)0x7fff001fed94 = t111;
    *(uint8_t*)0x7fff001fed93 = t112;
    *(uint8_t*)0x7fff001fed92 = t113;
    *(uint8_t*)0x7fff001fed91 = t114;
    *(uint64_t*)0x7fff001fed90 = v4197;

    // 0x1407abb33: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t115;
    *(uint8_t*)0x7fff001fed9e = t116;
    *(uint8_t*)0x7fff001fed9d = t117;
    *(uint8_t*)0x7fff001fed9c = t118;
    *(uint8_t*)0x7fff001fed9b = t119;
    *(uint8_t*)0x7fff001fed9a = t120;
    *(uint8_t*)0x7fff001fed99 = t121;
    *(uint64_t*)0x7fff001fed98 = v4210;

    // 0x1407abb56: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4231;

    // 0x1407abc0e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4446;

    // 0x1407abc26: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xf7;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x33;
    *(uint8_t*)0x7fff001fedb2 = 0x8c;
    *(uint8_t*)0x7fff001fedb1 = 0x7f;
    *(uint64_t*)0x7fff001fedb0 = v4478;

    // 0x1407abc3b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4297;

    // 0x1407abc73: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xa8;
    *(uint8_t*)0x7fff001fedbe = 0xef;
    *(uint8_t*)0x7fff001fedbd = 0xdc;
    *(uint8_t*)0x7fff001fedbc = 0x1e;
    *(uint8_t*)0x7fff001fedbb = 0x68;
    *(uint8_t*)0x7fff001fedba = 0x2e;
    *(uint8_t*)0x7fff001fedb9 = 0x65;
    *(uint64_t*)0x7fff001fedb8 = v4583;

    // 0x1407abca8: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4647;

    // 0x1407abd9d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4935;

    // 0x1407abdec: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb73f472d8b7589ff;

    // 0x1407abe20: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5091;

    // 0x1407abe52: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3e9ffadec9aaf144;

    // 0x1407abe97: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5224;

    // 0x1407abf24: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5391;

    // 0x1407abf84: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x76b54ebe83879795;

    // 0x1407ac0b0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xa7;
    *(uint8_t*)0x7fff001fee26 = 0xdd;
    *(uint8_t*)0x7fff001fee25 = 0xea;
    *(uint8_t*)0x7fff001fee24 = 0x25;
    *(uint8_t*)0x7fff001fee23 = 0xd7;
    *(uint8_t*)0x7fff001fee22 = 0xeb;
    *(uint8_t*)0x7fff001fee21 = 0x6e;
    *(uint64_t*)0x7fff001fee20 = v5874;

    // 0x1407ac0b8: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = 0xa7;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0xea;
    *(uint8_t*)0x7fff001fee44 = 0x25;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0xeb;
    *(uint8_t*)0x7fff001fee41 = 0x6e;
    *(uint64_t*)0x7fff001fee40 = v5874;

    // 0x1407ac0bb: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v5801;

    // 0x1407ac0ed: mov qword ptr [rax + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t122;
    *(uint8_t*)0x7fff001fee76 = t123;
    *(uint8_t*)0x7fff001fee75 = t124;
    *(uint8_t*)0x7fff001fee74 = t125;
    *(uint8_t*)0x7fff001fee73 = t126;
    *(uint8_t*)0x7fff001fee72 = t127;
    *(uint8_t*)0x7fff001fee71 = t128;
    *(uint64_t*)0x7fff001fee70 = v5967;

    // 0x1407ac106: mov qword ptr [rax + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5996;

    // 0x1407ac14b: mov qword ptr [rax + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6083;

    // 0x1407ac16a: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t129;
    *(uint8_t*)0x7fff001fefb6 = t130;
    *(uint8_t*)0x7fff001fefb5 = t131;
    *(uint8_t*)0x7fff001fefb4 = t132;
    *(uint8_t*)0x7fff001fefb3 = t133;
    *(uint8_t*)0x7fff001fefb2 = t134;
    *(uint8_t*)0x7fff001fefb1 = t135;
    *(uint64_t*)0x7fff001fefb0 = v6118;

    // 0x1407ac1eb: mov qword ptr [rax + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xbc;
    *(uint8_t*)0x7fff001fefde = 0x91;
    *(uint8_t*)0x7fff001fefdd = 0xeb;
    *(uint8_t*)0x7fff001fefdc = 0x65;
    *(uint8_t*)0x7fff001fefdb = 0x21;
    *(uint8_t*)0x7fff001fefda = 0x88;
    *(uint8_t*)0x7fff001fefd9 = 0x48;
    *(uint64_t*)0x7fff001fefd8 = v6265;

    // 0x1403bb703: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x1403bb708;

    // 0x1403bb710: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x1403bb714;

    // 0xb473ee7ac7c8d377: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x9;
```
