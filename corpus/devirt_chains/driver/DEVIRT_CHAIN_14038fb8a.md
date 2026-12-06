# Devirtualized pseudocode — chain driver_14038fb8a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038fb8a` |
| seed | `0x534c04508e6b3d3d` |
| insns_emulated | `10000` |
| expected_insns | `518` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15d8b71a5f8b61fd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 506 |
| raw mem_writes | 19623 |
| stmts after lifting | 20129 |
| constant-only writes before fold | 19779 |
| constant-only writes after fold  | 19779 |
| byte-stores coalesced | 69 |
| stmts killed by DCE | 19255 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.51 |

## Final register state (meta.final_regs)

```
   rax = 0x15d8b71a5f8b1865
   rcx = 0x1
   rdx = 0x7fff001ff0b0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15d8b71a5f8b61ff
```

## CSE common sub-expressions

```
    t1 = (v2796 + v2053)
    t2 = (v2834 - v2826)
    t3 = (v2844 + v2836)
    t4 = (v2854 + v2826)
    t5 = (v4058 - v4656)
    t6 = (v4678 - v4656)
    t7 = (v4701 + v4693)
    t8 = (v4711 + v4723)
    t9 = (v4713 - v4723)
   t10 = (v4779 - v4781)
   t11 = (v4809 + v4781)
   t12 = (v5096 & 0xffffffffffffff00)
   t13 = (v5105 | v5098)
   t14 = (v5094 - v5107)
   t15 = (v5138 - v5107)
   t16 = (v5162 + v5154)
   t17 = (v5172 + v5182)
   t18 = (v5194 - v5182)
   t19 = extract<63:56>(v2048)
   t20 = extract<55:48>(v2048)
   t21 = extract<47:40>(v2048)
   t22 = extract<39:32>(v2048)
   t23 = extract<31:24>(v2048)
   t24 = extract<23:16>(v2048)
   t25 = extract<15:8>(v2048)
   t26 = extract<63:56>(v2050)
   t27 = extract<55:48>(v2050)
   t28 = extract<47:40>(v2050)
   t29 = extract<39:32>(v2050)
   t30 = extract<31:24>(v2050)
   t31 = extract<23:16>(v2050)
   t32 = extract<15:8>(v2050)
   t33 = extract<63:56>(v2054)
   t34 = extract<55:48>(v2054)
   t35 = extract<47:40>(v2054)
   t36 = extract<39:32>(v2054)
   t37 = extract<31:24>(v2054)
   t38 = extract<23:16>(v2054)
   t39 = extract<15:8>(v2054)
   t40 = extract<63:56>(v2058)
   t41 = extract<55:48>(v2058)
   t42 = extract<47:40>(v2058)
   t43 = extract<39:32>(v2058)
   t44 = extract<31:24>(v2058)
   t45 = extract<23:16>(v2058)
   t46 = extract<15:8>(v2058)
   t47 = extract<63:56>(v2056)
   t48 = extract<55:48>(v2056)
   t49 = extract<47:40>(v2056)
   t50 = extract<39:32>(v2056)
   t51 = extract<31:24>(v2056)
   t52 = extract<23:16>(v2056)
   t53 = extract<15:8>(v2056)
   t54 = extract<63:56>(v2051)
   t55 = extract<55:48>(v2051)
   t56 = extract<47:40>(v2051)
   t57 = extract<39:32>(v2051)
   t58 = extract<31:24>(v2051)
   t59 = extract<23:16>(v2051)
   t60 = extract<15:8>(v2051)
   t61 = extract<63:56>(v2053)
   t62 = extract<55:48>(v2053)
   t63 = extract<47:40>(v2053)
   t64 = extract<39:32>(v2053)
   t65 = extract<31:24>(v2053)
   t66 = extract<23:16>(v2053)
   t67 = extract<15:8>(v2053)
   t68 = extract<63:56>(v2055)
   t69 = extract<55:48>(v2055)
   t70 = extract<47:40>(v2055)
   t71 = extract<39:32>(v2055)
   t72 = extract<31:24>(v2055)
   t73 = extract<23:16>(v2055)
   t74 = extract<15:8>(v2055)
   t75 = extract<63:56>(v2057)
   t76 = extract<55:48>(v2057)
   t77 = extract<47:40>(v2057)
   t78 = extract<39:32>(v2057)
   t79 = extract<31:24>(v2057)
   t80 = extract<23:16>(v2057)
   t81 = extract<15:8>(v2057)
   t82 = extract<63:56>(v2403)
   t83 = extract<55:48>(v2403)
   t84 = extract<47:40>(v2403)
   t85 = extract<39:32>(v2403)
   t86 = extract<31:24>(v2403)
   t87 = extract<23:16>(v2403)
   t88 = extract<15:8>(v2403)
   t89 = extract<63:56>(v2059)
   t90 = extract<55:48>(v2059)
   t91 = extract<47:40>(v2059)
   t92 = extract<39:32>(v2059)
   t93 = extract<31:24>(v2059)
   t94 = extract<23:16>(v2059)
   t95 = extract<15:8>(v2059)
   t96 = extract<63:56>(v2049)
   t97 = extract<55:48>(v2049)
   t98 = extract<47:40>(v2049)
   t99 = extract<39:32>(v2049)
  t100 = extract<31:24>(v2049)
  t101 = extract<23:16>(v2049)
  t102 = extract<15:8>(v2049)
  t103 = extract<63:56>(v4060)
  t104 = extract<55:48>(v4060)
  t105 = extract<47:40>(v4060)
  t106 = extract<39:32>(v4060)
  t107 = extract<31:24>(v4060)
  t108 = extract<23:16>(v4060)
  t109 = extract<15:8>(v4060)
  t110 = extract<63:56>(v4073)
  t111 = extract<55:48>(v4073)
  t112 = extract<47:40>(v4073)
  t113 = extract<39:32>(v4073)
  t114 = extract<31:24>(v4073)
  t115 = extract<23:16>(v4073)
  t116 = extract<15:8>(v4073)
  t117 = extract<63:56>(v4099)
  t118 = extract<55:48>(v4099)
  t119 = extract<47:40>(v4099)
  t120 = extract<39:32>(v4099)
  t121 = extract<31:24>(v4099)
  t122 = extract<23:16>(v4099)
  t123 = extract<15:8>(v4099)
  t124 = extract<63:56>(v4112)
  t125 = extract<55:48>(v4112)
  t126 = extract<47:40>(v4112)
  t127 = extract<39:32>(v4112)
  t128 = extract<31:24>(v4112)
  t129 = extract<23:16>(v4112)
  t130 = extract<15:8>(v4112)
  t131 = extract<63:56>(v4747)
  t132 = extract<55:48>(v4747)
  t133 = extract<47:40>(v4747)
  t134 = extract<39:32>(v4747)
  t135 = extract<31:24>(v4747)
  t136 = extract<23:16>(v4747)
  t137 = extract<15:8>(v4747)
  t138 = extract<63:56>(v4813)
  t139 = extract<55:48>(v4813)
  t140 = extract<47:40>(v4813)
  t141 = extract<39:32>(v4813)
  t142 = extract<31:24>(v4813)
  t143 = extract<23:16>(v4813)
  t144 = extract<15:8>(v4813)
  t145 = extract<63:56>(v5208)
  t146 = extract<55:48>(v5208)
  t147 = extract<47:40>(v5208)
  t148 = extract<39:32>(v5208)
  t149 = extract<31:24>(v5208)
  t150 = extract<23:16>(v5208)
  t151 = extract<15:8>(v5208)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14015b12a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427117e4: mov rbp, rsp
    rbp = v2770;

    // 0x1427117ee: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142711815: mov r8, r12
    r8 = v2673;

    // 0x142711818: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x142711820: add rax, qword ptr [r8 + 0xf8]
    rax = t1;

    // 0x14271182b: sub rcx, rax
    rcx = t2;

    // 0x142711838: add r14, rcx
    r14 = t3;

    // 0x14271183b: imul r14, rdx
    r14 = v2846;

    // 0x14271183f: mov r15, rdx
    r15 = v2820;

    // 0x142711842: add r14, rax
    r14 = t4;

    // 0x14271190f: mov r9, r12
    r9 = v2824;

    // 0x142711912: xor r9, rdi
    r9 = v3196;

    // 0x142711919: mov rcx, r9
    rcx = v3207;

    // 0x142711920: mov rsi, r9
    rsi = v3207;

    // 0x142711934: mov rbx, r12
    rbx = v2824;

    // 0x142711937: xor rbx, r10
    rbx = v3236;

    // 0x14271193e: mov rcx, rbx
    rcx = v3247;

    // 0x142711945: mov rdx, rbx
    rdx = v3247;

    // 0x142711977: mov rdi, r12
    rdi = v2824;

    // 0x14271197a: xor rdi, rsi
    rdi = v3315;

    // 0x142711981: mov rcx, rdi
    rcx = v3326;

    // 0x142711988: mov r9, rdi
    r9 = v3326;

    // 0x1427119b3: mov r9, r12
    r9 = v2824;

    // 0x1427119b6: xor r9, rdi
    r9 = v3382;

    // 0x1427119bd: mov rcx, r9
    rcx = v3393;

    // 0x1427119c4: mov r10, r9
    r10 = v3393;

    // 0x142711a4c: mov rdi, r12
    rdi = v2824;

    // 0x142711a4f: xor rdi, rsi
    rdi = v3625;

    // 0x142711a56: mov rcx, rdi
    rcx = v3636;

    // 0x142711a5d: mov r9, rdi
    r9 = v3636;

    // 0x142711a88: mov r9, rcx
    r9 = v3697;

    // 0x142711ab9: imul rcx, r15
    rcx = v3745;

    // 0x142711abd: mov rax, qword ptr [r8 + 0xa8]
    rax = v2315;

    // 0x142711ad1: mov rsi, r12
    rsi = v2824;

    // 0x142711ae2: mov rax, rsi
    rax = v3788;

    // 0x142711ae8: mov rcx, rax
    rcx = v3799;

    // 0x142711b20: mov rdi, qword ptr [r8]
    rdi = v2710;

    // 0x142711b23: add rdi, r13
    rdi = v3874;

    // 0x142711b3b: add rax, rcx
    rax = v3804;

    // 0x142711b4d: add rsi, rsi
    rsi = v3933;

    // 0x142711b5a: lea rcx, [rax + rdi]
    rcx = v3948;

    // 0x142711b5e: mov r9, rcx
    r9 = v3950;

    // 0x142711b61: sub rcx, rsi
    rcx = v3950;

    // 0x142711b67: mov rsi, rax
    rsi = v3915;

    // 0x142711b98: mov rdi, qword ptr [r8 + 8]
    rdi = v2048;

    // 0x142711b9c: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x142711ba4: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x142711baf: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2390;

    // 0x142711bba: mov rax, qword ptr [r8 + 0x120]
    rax = v2057;

    // 0x142711bc5: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x142711bef: mov rcx, rsi
    rcx = v4147;

    // 0x142711c0f: imul rax, r15
    rax = v4174;

    // 0x142711c13: mov r9, r15
    r9 = v2858;

    // 0x142711c20: mov r13, r12
    r13 = v2824;

    // 0x142711c23: xor r13, r14
    r13 = v4198;

    // 0x142711c2a: mov rcx, r13
    rcx = v4209;

    // 0x142711c31: mov rdx, r13
    rdx = v4209;

    // 0x142711c4f: mov r13, r12
    r13 = v2824;

    // 0x142711c52: xor r13, r14
    r13 = v4257;

    // 0x142711c59: mov rcx, r13
    rcx = v4268;

    // 0x142711c60: mov rax, r13
    rax = v4268;

    // 0x142711c8b: mov r8, r12
    r8 = v2824;

    // 0x142711c8e: xor r8, rdx
    r8 = v4324;

    // 0x142711c95: mov rcx, r8
    rcx = v4335;

    // 0x142711c9c: mov r14, r8
    r14 = v4335;

    // 0x142711cd1: mov r14, qword ptr [rbp - 0x40]
    r14 = v3859;

    // 0x142711cd5: sub rdx, r14
    rdx = v4411;

    // 0x142711cd8: imul rdx, r8
    rdx = v4415;

    // 0x142711ced: mov r15, r12
    r15 = v2824;

    // 0x142711cf0: xor r15, r13
    r15 = v4436;

    // 0x142711cf7: mov rcx, r15
    rcx = v4447;

    // 0x142711cfe: mov r11, r15
    r11 = v4447;

    // 0x142711d48: mov r11, r12
    r11 = v2824;

    // 0x142711d4b: xor r11, r8
    r11 = v4542;

    // 0x142711d52: mov rcx, r11
    rcx = v4553;

    // 0x142711d59: mov rbx, r11
    rbx = v4553;

    // 0x142711d6d: sub rbx, r14
    rbx = v4593;

    // 0x142711d95: add rcx, rax
    rcx = v4636;

    // 0x142711d98: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4073;

    // 0x142711d9c: sub rdi, rbx
    rdi = t5;

    // 0x142711d9f: mov r11, qword ptr [rbp - 0x70]
    r11 = v3697;

    // 0x142711da3: mov rax, r11
    rax = v4666;

    // 0x142711db4: mov r13, qword ptr [rbp - 0x28]
    r13 = v2792;

    // 0x142711dbb: sub rdx, rbx
    rdx = t6;

    // 0x142711dbe: sub rdx, rax
    rdx = v4685;

    // 0x142711dcb: add r8, rdx
    r8 = t7;

    // 0x142711dce: lea rdx, [rax + rbx]
    rdx = v4656;

    // 0x142711dd2: sub rdi, rax
    rdi = v4658;

    // 0x142711dd5: mov r14, qword ptr [rbp - 0x30]
    r14 = v4393;

    // 0x142711dd9: imul r8, r14
    r8 = v4703;

    // 0x142711ddd: add rdx, r8
    rdx = t8;

    // 0x142711de0: sub rdi, r8
    rdi = t9;

    // 0x142711de7: add rdi, rdx
    rdi = v4727;

    // 0x142711dea: mov r15, qword ptr [rbp - 0x50]
    r15 = v2822;

    // 0x142711df5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4060;

    // 0x142711df9: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4099;

    // 0x142711dfd: sub rdx, rdi
    rdx = t10;

    // 0x142711e00: mov rax, r11
    rax = v4666;

    // 0x142711e03: mov r8, r11
    r8 = v4666;

    // 0x142711e06: or rax, r14
    rax = v4721;

    // 0x142711e09: or rax, r10
    rax = v4795;

    // 0x142711e0c: imul rax, rdx
    rax = v4783;

    // 0x142711e10: add rax, rdi
    rax = t11;

    // 0x142711e6d: mov rax, r12
    rax = v4985;

    // 0x142711e77: lea rdx, [rax + rdi]
    rdx = v4978;

    // 0x142711e7b: sub rsi, rax
    rsi = v4999;

    // 0x142711e7e: sub r12, rax
    r12 = v4985;

    // 0x142711e81: imul rsi, r14
    rsi = v5009;

    // 0x142711e8f: add r12, rdx
    r12 = v5029;

    // 0x142711ea3: mov rdx, r13
    rdx = v4676;

    // 0x142711eaf: mov r9, qword ptr [rbp - 0x38]
    r9 = v4112;

    // 0x142711eb3: mov rdi, r9
    rdi = v5094;

    // 0x142711eb6: and rdi, 0xffffffffffffff00
    rdi = t12;

    // 0x142711ec0: or rsi, rdi
    rsi = t13;

    // 0x142711ec3: sub r9, rsi
    r9 = t14;

    // 0x142711eed: sub rax, rsi
    rax = t15;

    // 0x142711ef0: sub rax, r8
    rax = v5146;

    // 0x142711efd: add r11, rax
    r11 = t16;

    // 0x142711f00: lea rax, [r8 + rsi]
    rax = v5107;

    // 0x142711f04: sub r9, r8
    r9 = v5114;

    // 0x142711f07: imul r11, r14
    r11 = v5164;

    // 0x142711f0b: add rax, r11
    rax = t17;

    // 0x142711f0e: mov rsi, r9
    rsi = v5174;

    // 0x142711f11: sub rsi, r11
    rsi = t18;

    // 0x142711f18: add rsi, rax
    rsi = v5186;

    // 0x142711f2c: add rax, rdi
    rax = v5227;

    // 0x142711f2f: imul rax, r14
    rax = v5229;

    // 0x142711f47: add rdx, qword ptr [rbp - 0x78]
    rdx = v4086;

    // 0x142711f4e: add rdx, rsi
    rdx = v5271;

    // 0x142711f61: mov r12, r15
    r12 = v4755;

    // 0x142711f6b: pop rbp
    rbp = v2057;

    // 0x140420352: mov rsp, r12
    rsp = v5305;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4747;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4813;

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
    rax = v5049;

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
    rdx = v5208;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140420362: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t19;
    *(uint8_t*)0x7fff001fee4e = t20;
    *(uint8_t*)0x7fff001fee4d = t21;
    *(uint8_t*)0x7fff001fee4c = t22;
    *(uint8_t*)0x7fff001fee4b = t23;
    *(uint8_t*)0x7fff001fee4a = t24;
    *(uint8_t*)0x7fff001fee49 = t25;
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
    *(uint8_t*)0x7fff001fee77 = t26;
    *(uint8_t*)0x7fff001fee76 = t27;
    *(uint8_t*)0x7fff001fee75 = t28;
    *(uint8_t*)0x7fff001fee74 = t29;
    *(uint8_t*)0x7fff001fee73 = t30;
    *(uint8_t*)0x7fff001fee72 = t31;
    *(uint8_t*)0x7fff001fee71 = t32;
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
    *(uint8_t*)0x7fff001fee97 = t33;
    *(uint8_t*)0x7fff001fee96 = t34;
    *(uint8_t*)0x7fff001fee95 = t35;
    *(uint8_t*)0x7fff001fee94 = t36;
    *(uint8_t*)0x7fff001fee93 = t37;
    *(uint8_t*)0x7fff001fee92 = t38;
    *(uint8_t*)0x7fff001fee91 = t39;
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
    *(uint8_t*)0x7fff001feecf = t40;
    *(uint8_t*)0x7fff001feece = t41;
    *(uint8_t*)0x7fff001feecd = t42;
    *(uint8_t*)0x7fff001feecc = t43;
    *(uint8_t*)0x7fff001feecb = t44;
    *(uint8_t*)0x7fff001feeca = t45;
    *(uint8_t*)0x7fff001feec9 = t46;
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
    *(uint8_t*)0x7fff001fee27 = t47;
    *(uint8_t*)0x7fff001fee26 = t48;
    *(uint8_t*)0x7fff001fee25 = t49;
    *(uint8_t*)0x7fff001fee24 = t50;
    *(uint8_t*)0x7fff001fee23 = t51;
    *(uint8_t*)0x7fff001fee22 = t52;
    *(uint8_t*)0x7fff001fee21 = t53;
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
    *(uint8_t*)0x7fff001fef2f = t54;
    *(uint8_t*)0x7fff001fef2e = t55;
    *(uint8_t*)0x7fff001fef2d = t56;
    *(uint8_t*)0x7fff001fef2c = t57;
    *(uint8_t*)0x7fff001fef2b = t58;
    *(uint8_t*)0x7fff001fef2a = t59;
    *(uint8_t*)0x7fff001fef29 = t60;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t61;
    *(uint8_t*)0x7fff001fef3e = t62;
    *(uint8_t*)0x7fff001fef3d = t63;
    *(uint8_t*)0x7fff001fef3c = t64;
    *(uint8_t*)0x7fff001fef3b = t65;
    *(uint8_t*)0x7fff001fef3a = t66;
    *(uint8_t*)0x7fff001fef39 = t67;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t68;
    *(uint8_t*)0x7fff001fef46 = t69;
    *(uint8_t*)0x7fff001fef45 = t70;
    *(uint8_t*)0x7fff001fef44 = t71;
    *(uint8_t*)0x7fff001fef43 = t72;
    *(uint8_t*)0x7fff001fef42 = t73;
    *(uint8_t*)0x7fff001fef41 = t74;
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
    *(uint8_t*)0x7fff001fef67 = t75;
    *(uint8_t*)0x7fff001fef66 = t76;
    *(uint8_t*)0x7fff001fef65 = t77;
    *(uint8_t*)0x7fff001fef64 = t78;
    *(uint8_t*)0x7fff001fef63 = t79;
    *(uint8_t*)0x7fff001fef62 = t80;
    *(uint8_t*)0x7fff001fef61 = t81;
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
    *(uint8_t*)0x7fff001fef97 = t82;
    *(uint8_t*)0x7fff001fef96 = t83;
    *(uint8_t*)0x7fff001fef95 = t84;
    *(uint8_t*)0x7fff001fef94 = t85;
    *(uint8_t*)0x7fff001fef93 = t86;
    *(uint8_t*)0x7fff001fef92 = t87;
    *(uint8_t*)0x7fff001fef91 = t88;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t89;
    *(uint8_t*)0x7fff001fef9e = t90;
    *(uint8_t*)0x7fff001fef9d = t91;
    *(uint8_t*)0x7fff001fef9c = t92;
    *(uint8_t*)0x7fff001fef9b = t93;
    *(uint8_t*)0x7fff001fef9a = t94;
    *(uint8_t*)0x7fff001fef99 = t95;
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
    *(uint8_t*)0x7fff001fefb7 = t96;
    *(uint8_t*)0x7fff001fefb6 = t97;
    *(uint8_t*)0x7fff001fefb5 = t98;
    *(uint8_t*)0x7fff001fefb4 = t99;
    *(uint8_t*)0x7fff001fefb3 = t100;
    *(uint8_t*)0x7fff001fefb2 = t101;
    *(uint8_t*)0x7fff001fefb1 = t102;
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

    // 0x14038fba1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14015b13b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015b14c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x88;
    *(uint8_t*)0x7fff001fefde = 0xd;
    *(uint8_t*)0x7fff001fefdd = 0x64;
    *(uint8_t*)0x7fff001fefdc = 0xd2;
    *(uint8_t*)0x7fff001fefdb = 0xad;
    *(uint8_t*)0x7fff001fefda = 0x94;
    *(uint8_t*)0x7fff001fefd9 = 0x32;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427117e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t75;
    *(uint8_t*)0x7fff001fee36 = t76;
    *(uint8_t*)0x7fff001fee35 = t77;
    *(uint8_t*)0x7fff001fee34 = t78;
    *(uint8_t*)0x7fff001fee33 = t79;
    *(uint8_t*)0x7fff001fee32 = t80;
    *(uint8_t*)0x7fff001fee31 = t81;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14271180f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x434f04865acc48be;

    // 0x14271188c: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142711894: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x14df;

    // 0x1427118c2: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427118cf: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427118e2: cmp dx, si
    *(bytes<0>*)<sym> = 0x1ffe;

    // 0x1427118f7: mov dword ptr [rbp - 0x1c], r10d
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x3c;
    *(uint32_t*)0x7fff001fee14 = 0x3c;

    // 0x1427119db: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0xf;
    *(uint8_t*)0x7fff001fee2a = 0xff;
    *(uint8_t*)0x7fff001fee29 = 0xc0;
    *(uint32_t*)0x7fff001fee28 = 0xfffc000;

    // 0x1427119fe: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = 0x5;
    *(uint8_t*)0x7fff001fee26 = 0x37;
    *(uint8_t*)0x7fff001fee25 = 0xab;
    *(uint8_t*)0x7fff001fee24 = 0x21;
    *(uint32_t*)0x7fff001fee24 = 0x537ab21;

    // 0x142711a07: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x2;
    *(uint8_t*)0x7fff001fedaa = 0x37;
    *(uint8_t*)0x7fff001feda9 = 0x83;
    *(uint64_t*)0x7fff001feda8 = v3498;

    // 0x142711a11: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xea;
    *(uint8_t*)0x7fff001fedb2 = 0xc8;
    *(uint8_t*)0x7fff001fedb1 = 0x40;
    *(uint64_t*)0x7fff001fedb0 = v3513;

    // 0x142711a18: mov dword ptr [rbp - 4], ebx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x3f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint32_t*)0x7fff001fee2c = 0x3fff;

    // 0x142711a21: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = 0x6;
    *(uint8_t*)0x7fff001fee1e = 0xcc;
    *(uint8_t*)0x7fff001fee1d = 0x24;
    *(uint8_t*)0x7fff001fee1c = 0xcf;
    *(uint32_t*)0x7fff001fee1c = 0x6cc24cf;

    // 0x142711a32: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = 0xc;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xc3;
    *(uint32_t*)0x7fff001fee20 = 0xcffc3af;

    // 0x142711a37: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x6;
    *(uint8_t*)0x7fff001fee1a = 0x33;
    *(uint8_t*)0x7fff001fee19 = 0x83;
    *(uint8_t*)0x7fff001fee18 = 0xaf;
    *(uint32_t*)0x7fff001fee18 = 0x63383af;

    // 0x142711a7b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3b8260b3112944d3;

    // 0x142711a8b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3697;

    // 0x142711ac4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3757;

    // 0x142711b1c: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3859;

    // 0x142711b26: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xa3;
    *(uint8_t*)0x7fff001fedce = 0xcf;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x7c;
    *(uint8_t*)0x7fff001fedcb = 0x6;
    *(uint8_t*)0x7fff001fedca = 0x78;
    *(uint8_t*)0x7fff001fedc9 = 0xcc;
    *(uint64_t*)0x7fff001fedc8 = v3876;

    // 0x142711b37: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x88;
    *(uint8_t*)0x7fff001fee0e = 0xd;
    *(uint8_t*)0x7fff001fee0d = 0x64;
    *(uint8_t*)0x7fff001fee0c = 0xd2;
    *(uint8_t*)0x7fff001fee0b = 0xad;
    *(uint8_t*)0x7fff001fee0a = 0x94;
    *(uint8_t*)0x7fff001fee09 = 0x32;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x142711b86: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142711b8f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142711b94: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2822;

    // 0x142711ba0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t103;
    *(uint8_t*)0x7fff001fedd6 = t104;
    *(uint8_t*)0x7fff001fedd5 = t105;
    *(uint8_t*)0x7fff001fedd4 = t106;
    *(uint8_t*)0x7fff001fedd3 = t107;
    *(uint8_t*)0x7fff001fedd2 = t108;
    *(uint8_t*)0x7fff001fedd1 = t109;
    *(uint64_t*)0x7fff001fedd0 = v4060;

    // 0x142711bab: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t110;
    *(uint8_t*)0x7fff001fedee = t111;
    *(uint8_t*)0x7fff001feded = t112;
    *(uint8_t*)0x7fff001fedec = t113;
    *(uint8_t*)0x7fff001fedeb = t114;
    *(uint8_t*)0x7fff001fedea = t115;
    *(uint8_t*)0x7fff001fede9 = t116;
    *(uint64_t*)0x7fff001fede8 = v4073;

    // 0x142711bb6: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v4086;

    // 0x142711bc1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t117;
    *(uint8_t*)0x7fff001fedde = t118;
    *(uint8_t*)0x7fff001feddd = t119;
    *(uint8_t*)0x7fff001feddc = t120;
    *(uint8_t*)0x7fff001feddb = t121;
    *(uint8_t*)0x7fff001fedda = t122;
    *(uint8_t*)0x7fff001fedd9 = t123;
    *(uint64_t*)0x7fff001fedd8 = v4099;

    // 0x142711bcc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t124;
    *(uint8_t*)0x7fff001fedfe = t125;
    *(uint8_t*)0x7fff001fedfd = t126;
    *(uint8_t*)0x7fff001fedfc = t127;
    *(uint8_t*)0x7fff001fedfb = t128;
    *(uint8_t*)0x7fff001fedfa = t129;
    *(uint8_t*)0x7fff001fedf9 = t130;
    *(uint64_t*)0x7fff001fedf8 = v4112;

    // 0x142711bda: mov word ptr [rax + r14], bx
    *(uint8_t*)0x7fff001fee13 = 0x83;
    *(uint8_t*)0x7fff001fee12 = 0xaf;
    *(uint16_t*)0x7fff001fee12 = 0x83af;

    // 0x142711cc3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4393;

    // 0x142711d12: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0x15;
    *(uint8_t*)0x7fff001ff00e = 0xd8;
    *(uint8_t*)0x7fff001ff00d = 0xb7;
    *(uint8_t*)0x7fff001ff00c = 0x1a;
    *(uint8_t*)0x7fff001ff00b = 0x5f;
    *(uint8_t*)0x7fff001ff00a = 0x8b;
    *(uint8_t*)0x7fff001ff009 = 0x18;
    *(uint64_t*)0x7fff001ff008 = v4238;

    // 0x142711d30: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc3b7f75fe03e9ec5;

    // 0x142711dee: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = 0xce;
    *(uint8_t*)0x7fff001fee46 = 0xa2;
    *(uint8_t*)0x7fff001fee45 = 0x3;
    *(uint8_t*)0x7fff001fee44 = 0xa3;
    *(uint8_t*)0x7fff001fee43 = 0xfe;
    *(uint8_t*)0x7fff001fee42 = 0xfc;
    *(uint8_t*)0x7fff001fee41 = 0xfb;
    *(uint64_t*)0x7fff001fee40 = v4648;

    // 0x142711df1: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t131;
    *(uint8_t*)0x7fff001fee4e = t132;
    *(uint8_t*)0x7fff001fee4d = t133;
    *(uint8_t*)0x7fff001fee4c = t134;
    *(uint8_t*)0x7fff001fee4b = t135;
    *(uint8_t*)0x7fff001fee4a = t136;
    *(uint8_t*)0x7fff001fee49 = t137;
    *(uint64_t*)0x7fff001fee48 = v4747;

    // 0x142711e47: cmp dword ptr [rbp - 0x88], r11d
    *(bytes<0>*)<sym> = 0xf537c000;

    // 0x142711e58: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x6cc4000;

    // 0x142711e5f: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t138;
    *(uint8_t*)0x7fff001fee76 = t139;
    *(uint8_t*)0x7fff001fee75 = t140;
    *(uint8_t*)0x7fff001fee74 = t141;
    *(uint8_t*)0x7fff001fee73 = t142;
    *(uint8_t*)0x7fff001fee72 = t143;
    *(uint8_t*)0x7fff001fee71 = t144;
    *(uint64_t*)0x7fff001fee70 = v4813;

    // 0x142711e92: mov qword ptr [r15 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x15;
    *(uint8_t*)0x7fff001fef36 = 0xd8;
    *(uint8_t*)0x7fff001fef35 = 0xb7;
    *(uint8_t*)0x7fff001fef34 = 0x1a;
    *(uint8_t*)0x7fff001fef33 = 0x5f;
    *(uint8_t*)0x7fff001fef32 = 0x8b;
    *(uint8_t*)0x7fff001fef31 = 0x18;
    *(uint64_t*)0x7fff001fef30 = v5049;

    // 0x142711f1b: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t145;
    *(uint8_t*)0x7fff001fefb6 = t146;
    *(uint8_t*)0x7fff001fefb5 = t147;
    *(uint8_t*)0x7fff001fefb4 = t148;
    *(uint8_t*)0x7fff001fefb3 = t149;
    *(uint8_t*)0x7fff001fefb2 = t150;
    *(uint8_t*)0x7fff001fefb1 = t151;
    *(uint64_t*)0x7fff001fefb0 = v5208;

    // 0x140420355: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x14042035a;

    // 0x140420362: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x140420366;

    // 0x15d8b71a5f8b61fd: add byte ptr [rax], al
    *(uint8_t*)0x15d8b71a5f8b1865 = 0xe1;
```
