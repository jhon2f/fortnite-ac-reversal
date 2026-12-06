# Devirtualized pseudocode — chain driver_140490dd8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140490dd8` |
| seed | `0x3448b945025f510b` |
| insns_emulated | `4000` |
| expected_insns | `1034` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x32606e460565bbc2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1011 |
| raw mem_writes | 6878 |
| stmts after lifting | 7889 |
| constant-only writes before fold | 7262 |
| constant-only writes after fold  | 7262 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 6618 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x32606e460565a550
   rcx = 0x54ccce220ae046f3
   rdx = 0x16d04900a0a647b8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x32606e460565bbc4
```

## CSE common sub-expressions

```
    t1 = (v6577 - v6569)
    t2 = (v7890 - v7892)
    t3 = (v7908 - v7892)
    t4 = extract<63:56>(v2048)
    t5 = extract<55:48>(v2048)
    t6 = extract<47:40>(v2048)
    t7 = extract<39:32>(v2048)
    t8 = extract<31:24>(v2048)
    t9 = extract<23:16>(v2048)
   t10 = extract<15:8>(v2048)
   t11 = extract<63:56>(v2050)
   t12 = extract<55:48>(v2050)
   t13 = extract<47:40>(v2050)
   t14 = extract<39:32>(v2050)
   t15 = extract<31:24>(v2050)
   t16 = extract<23:16>(v2050)
   t17 = extract<15:8>(v2050)
   t18 = extract<63:56>(v2054)
   t19 = extract<55:48>(v2054)
   t20 = extract<47:40>(v2054)
   t21 = extract<39:32>(v2054)
   t22 = extract<31:24>(v2054)
   t23 = extract<23:16>(v2054)
   t24 = extract<15:8>(v2054)
   t25 = extract<63:56>(v2058)
   t26 = extract<55:48>(v2058)
   t27 = extract<47:40>(v2058)
   t28 = extract<39:32>(v2058)
   t29 = extract<31:24>(v2058)
   t30 = extract<23:16>(v2058)
   t31 = extract<15:8>(v2058)
   t32 = extract<63:56>(v2056)
   t33 = extract<55:48>(v2056)
   t34 = extract<47:40>(v2056)
   t35 = extract<39:32>(v2056)
   t36 = extract<31:24>(v2056)
   t37 = extract<23:16>(v2056)
   t38 = extract<15:8>(v2056)
   t39 = extract<63:56>(v2051)
   t40 = extract<55:48>(v2051)
   t41 = extract<47:40>(v2051)
   t42 = extract<39:32>(v2051)
   t43 = extract<31:24>(v2051)
   t44 = extract<23:16>(v2051)
   t45 = extract<15:8>(v2051)
   t46 = extract<63:56>(v2053)
   t47 = extract<55:48>(v2053)
   t48 = extract<47:40>(v2053)
   t49 = extract<39:32>(v2053)
   t50 = extract<31:24>(v2053)
   t51 = extract<23:16>(v2053)
   t52 = extract<15:8>(v2053)
   t53 = extract<63:56>(v2055)
   t54 = extract<55:48>(v2055)
   t55 = extract<47:40>(v2055)
   t56 = extract<39:32>(v2055)
   t57 = extract<31:24>(v2055)
   t58 = extract<23:16>(v2055)
   t59 = extract<15:8>(v2055)
   t60 = extract<63:56>(v2057)
   t61 = extract<55:48>(v2057)
   t62 = extract<47:40>(v2057)
   t63 = extract<39:32>(v2057)
   t64 = extract<31:24>(v2057)
   t65 = extract<23:16>(v2057)
   t66 = extract<15:8>(v2057)
   t67 = extract<63:56>(v2403)
   t68 = extract<55:48>(v2403)
   t69 = extract<47:40>(v2403)
   t70 = extract<39:32>(v2403)
   t71 = extract<31:24>(v2403)
   t72 = extract<23:16>(v2403)
   t73 = extract<15:8>(v2403)
   t74 = extract<63:56>(v2059)
   t75 = extract<55:48>(v2059)
   t76 = extract<47:40>(v2059)
   t77 = extract<39:32>(v2059)
   t78 = extract<31:24>(v2059)
   t79 = extract<23:16>(v2059)
   t80 = extract<15:8>(v2059)
   t81 = extract<63:56>(v2049)
   t82 = extract<55:48>(v2049)
   t83 = extract<47:40>(v2049)
   t84 = extract<39:32>(v2049)
   t85 = extract<31:24>(v2049)
   t86 = extract<23:16>(v2049)
   t87 = extract<15:8>(v2049)
   t88 = extract<63:56>(v4538)
   t89 = extract<55:48>(v4538)
   t90 = extract<47:40>(v4538)
   t91 = extract<39:32>(v4538)
   t92 = extract<31:24>(v4538)
   t93 = extract<23:16>(v4538)
   t94 = extract<15:8>(v4538)
   t95 = extract<63:56>(v4551)
   t96 = extract<55:48>(v4551)
   t97 = extract<47:40>(v4551)
   t98 = extract<39:32>(v4551)
   t99 = extract<31:24>(v4551)
  t100 = extract<23:16>(v4551)
  t101 = extract<15:8>(v4551)
  t102 = extract<63:56>(v4566)
  t103 = extract<55:48>(v4566)
  t104 = extract<47:40>(v4566)
  t105 = extract<39:32>(v4566)
  t106 = extract<31:24>(v4566)
  t107 = extract<23:16>(v4566)
  t108 = extract<15:8>(v4566)
  t109 = extract<63:56>(v4579)
  t110 = extract<55:48>(v4579)
  t111 = extract<47:40>(v4579)
  t112 = extract<39:32>(v4579)
  t113 = extract<31:24>(v4579)
  t114 = extract<23:16>(v4579)
  t115 = extract<15:8>(v4579)
  t116 = extract<63:56>(v4592)
  t117 = extract<55:48>(v4592)
  t118 = extract<47:40>(v4592)
  t119 = extract<39:32>(v4592)
  t120 = extract<31:24>(v4592)
  t121 = extract<23:16>(v4592)
  t122 = extract<15:8>(v4592)
  t123 = extract<63:56>(v6100)
  t124 = extract<55:48>(v6100)
  t125 = extract<47:40>(v6100)
  t126 = extract<39:32>(v6100)
  t127 = extract<31:24>(v6100)
  t128 = extract<23:16>(v6100)
  t129 = extract<15:8>(v6100)
  t130 = extract<63:56>(v6858)
  t131 = extract<55:48>(v6858)
  t132 = extract<47:40>(v6858)
  t133 = extract<39:32>(v6858)
  t134 = extract<31:24>(v6858)
  t135 = extract<23:16>(v6858)
  t136 = extract<15:8>(v6858)
  t137 = extract<63:56>(v7966)
  t138 = extract<55:48>(v7966)
  t139 = extract<47:40>(v7966)
  t140 = extract<39:32>(v7966)
  t141 = extract<31:24>(v7966)
  t142 = extract<23:16>(v7966)
  t143 = extract<15:8>(v7966)
  t144 = extract<63:56>(v8154)
  t145 = extract<55:48>(v8154)
  t146 = extract<47:40>(v8154)
  t147 = extract<39:32>(v8154)
  t148 = extract<31:24>(v8154)
  t149 = extract<23:16>(v8154)
  t150 = extract<15:8>(v8154)
  t151 = extract<63:56>(v8162)
  t152 = extract<55:48>(v8162)
  t153 = extract<47:40>(v8162)
  t154 = extract<39:32>(v8162)
  t155 = extract<31:24>(v8162)
  t156 = extract<23:16>(v8162)
  t157 = extract<15:8>(v8162)
  t158 = extract<63:56>(v8194)
  t159 = extract<55:48>(v8194)
  t160 = extract<47:40>(v8194)
  t161 = extract<39:32>(v8194)
  t162 = extract<31:24>(v8194)
  t163 = extract<23:16>(v8194)
  t164 = extract<15:8>(v8194)
  t165 = extract<63:56>(v8192)
  t166 = extract<55:48>(v8192)
  t167 = extract<47:40>(v8192)
  t168 = extract<39:32>(v8192)
  t169 = extract<31:24>(v8192)
  t170 = extract<23:16>(v8192)
  t171 = extract<15:8>(v8192)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f25a05: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d0d9c1: mov rbp, rsp
    rbp = v2770;

    // 0x140d0d9cf: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140d0d9d7: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x140d0d9df: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x140d0da0e: mov r8, rsi
    r8 = v2840;

    // 0x140d0da18: mov rdx, rax
    rdx = v2803;

    // 0x140d0da3b: imul rsi, r8
    rsi = v2875;

    // 0x140d0da3f: mov r10, r8
    r10 = v2842;

    // 0x140d0da7e: mov r9, r8
    r9 = v2917;

    // 0x140d0da85: add rbx, rsi
    rbx = v2883;

    // 0x140d0da9a: mov r8, rdx
    r8 = v2996;

    // 0x140d0dac7: imul rdi, r10
    rdi = v3028;

    // 0x140d0daff: sub rdx, rcx
    rdx = v3088;

    // 0x140d0db13: mov r13, r8
    r13 = v2998;

    // 0x140d0db1d: add rdi, rcx
    rdi = v3131;

    // 0x140d0db20: add rdi, rsi
    rdi = v3139;

    // 0x140d0db2c: mov r9, r15
    r9 = v2805;

    // 0x140d0db39: mov r10, r15
    r10 = v2805;

    // 0x140d0db43: mov r8, rdi
    r8 = v3177;

    // 0x140d0db51: add r8, rsi
    r8 = v3206;

    // 0x140d0db5b: mov rcx, rdx
    rcx = v3218;

    // 0x140d0db62: add rcx, r8
    rcx = v3210;

    // 0x140d0db75: mov r14, rax
    r14 = v3248;

    // 0x140d0db8f: add rax, rcx
    rax = v3266;

    // 0x140d0db92: add r11, r11
    r11 = v3259;

    // 0x140d0db95: mov rcx, rax
    rcx = v3268;

    // 0x140d0db98: sub rax, r11
    rax = v3268;

    // 0x140d0dba9: add r10, r9
    r10 = v3294;

    // 0x140d0dbb0: mov r9, r15
    r9 = v2805;

    // 0x140d0dbbe: add r9, rdi
    r9 = v3310;

    // 0x140d0dbc1: add r9, r10
    r9 = v3302;

    // 0x140d0dbc8: add rdx, r9
    rdx = v3338;

    // 0x140d0dbf6: mov r9, r14
    r9 = v3255;

    // 0x140d0dc11: mov rdx, r14
    rdx = v3255;

    // 0x140d0dc71: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x140d0dc75: mov rax, qword ptr [rax + 0xc0]
    rax = v2390;

    // 0x140d0dc99: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3635;

    // 0x140d0dcb3: mov r12, r15
    r12 = v2805;

    // 0x140d0dcb9: mov r13, r15
    r13 = v2805;

    // 0x140d0dcca: mov rcx, r11
    rcx = v3709;

    // 0x140d0dcdc: add rcx, rax
    rcx = v3722;

    // 0x140d0dce6: mov rdx, rax
    rdx = v3745;

    // 0x140d0dced: add rdx, rcx
    rdx = v3737;

    // 0x140d0dd0e: mov r10, rdx
    r10 = v3758;

    // 0x140d0dd14: mov r14, rdx
    r14 = v3758;

    // 0x140d0dd17: add rdx, rdi
    rdx = v3793;

    // 0x140d0dd1a: add r10, r10
    r10 = v3797;

    // 0x140d0dd1d: mov rbx, rdx
    rbx = v3806;

    // 0x140d0dd20: sub rdx, r10
    rdx = v3806;

    // 0x140d0dd43: add r10, r8
    r10 = v3870;

    // 0x140d0dd5d: add r13, r12
    r13 = v3897;

    // 0x140d0dd64: add rax, r13
    rax = v3905;

    // 0x140d0dd67: mov r12, r15
    r12 = v2805;

    // 0x140d0dd79: add r11, r12
    r11 = v3937;

    // 0x140d0dd7c: add r11, rax
    r11 = v3920;

    // 0x140d0dd7f: mov r13, qword ptr [rbp - 0x50]
    r13 = v3775;

    // 0x140d0dd83: mov r12, r13
    r12 = v3964;

    // 0x140d0dd99: mov rcx, rax
    rcx = v4000;

    // 0x140d0dd9c: mov rax, r13
    rax = v3964;

    // 0x140d0dda3: mov r11, rcx
    r11 = v4008;

    // 0x140d0dddd: sub r12, r8
    r12 = v4134;

    // 0x140d0dde5: add r12, r10
    r12 = v3872;

    // 0x140d0ddf9: mov rsi, r15
    rsi = v2805;

    // 0x140d0ddfc: xor rsi, rax
    rsi = v4173;

    // 0x140d0de03: mov rcx, rsi
    rcx = v4184;

    // 0x140d0de0a: mov rdx, rsi
    rdx = v4184;

    // 0x140d0de21: mov rdi, r15
    rdi = v2805;

    // 0x140d0de24: xor rdi, rsi
    rdi = v4220;

    // 0x140d0de2b: mov rcx, rdi
    rcx = v4231;

    // 0x140d0de32: mov r8, rdi
    r8 = v4231;

    // 0x140d0de47: mov r9, r8
    r9 = v4271;

    // 0x140d0de54: mov rsi, r15
    rsi = v2805;

    // 0x140d0de57: xor rsi, rax
    rsi = v4277;

    // 0x140d0de5e: mov rcx, rsi
    rcx = v4288;

    // 0x140d0de65: mov r8, rsi
    r8 = v4288;

    // 0x140d0de90: mov rsi, r15
    rsi = v2805;

    // 0x140d0de93: xor rsi, rax
    rsi = v4344;

    // 0x140d0de9a: mov rcx, rsi
    rcx = v4355;

    // 0x140d0dea1: mov r8, rsi
    r8 = v4355;

    // 0x140d0deec: mov r8, r15
    r8 = v2805;

    // 0x140d0deef: xor r8, rdi
    r8 = v4455;

    // 0x140d0def6: mov rcx, r8
    rcx = v4466;

    // 0x140d0defd: mov r9, r8
    r9 = v4466;

    // 0x140d0df1e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x140d0df22: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x140d0df2c: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x140d0df34: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x140d0df43: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x140d0df51: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x140d0df5f: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x140d0df6d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3363;

    // 0x140d0df71: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3390;

    // 0x140d0df83: mov r10, rcx
    r10 = v4615;

    // 0x140d0df94: mov rdi, r11
    rdi = v4609;

    // 0x140d0df97: xor rdi, rsi
    rdi = v4635;

    // 0x140d0df9e: mov rcx, rdi
    rcx = v4646;

    // 0x140d0dfa5: mov rdx, rdi
    rdx = v4646;

    // 0x140d0dfbc: mov r8, r11
    r8 = v4609;

    // 0x140d0dfbf: mov rbx, r11
    rbx = v4609;

    // 0x140d0dfc2: xor r8, rdi
    r8 = v4682;

    // 0x140d0dfc9: mov rcx, r8
    rcx = v4695;

    // 0x140d0dfd0: mov r11, r8
    r11 = v4695;

    // 0x140d0dfd7: shr r11, cl
    r11 = v4710;

    // 0x140d0dff2: mov rdi, rbx
    rdi = v4686;

    // 0x140d0dff5: mov r14, rbx
    r14 = v4686;

    // 0x140d0dff8: xor rdi, rsi
    rdi = v4746;

    // 0x140d0dfff: mov rcx, rdi
    rcx = v4759;

    // 0x140d0e006: mov r8, rdi
    r8 = v4759;

    // 0x140d0e038: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x140d0e03f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2842;

    // 0x140d0e057: sub rdx, rax
    rdx = v4852;

    // 0x140d0e05a: imul rdx, rdi
    rdx = v4854;

    // 0x140d0e06e: mov rdi, r14
    rdi = v4750;

    // 0x140d0e075: xor rdi, rsi
    rdi = v4875;

    // 0x140d0e07c: mov rcx, rdi
    rcx = v4897;

    // 0x140d0e083: mov r8, rdi
    r8 = v4897;

    // 0x140d0e094: mov rdi, r10
    rdi = v4832;

    // 0x140d0e0b0: mov r10, rsi
    r10 = v4970;

    // 0x140d0e0c1: mov r8, r14
    r8 = v4750;

    // 0x140d0e0c4: xor r8, rdi
    r8 = v4976;

    // 0x140d0e0cb: mov rcx, r8
    rcx = v4987;

    // 0x140d0e0d2: mov rbx, r8
    rbx = v4987;

    // 0x140d0e0f7: add rdx, rax
    rdx = v4862;

    // 0x140d0e0fa: mov rax, rbx
    rax = v5045;

    // 0x140d0e111: add r14, rdx
    r14 = v5063;

    // 0x140d0e11e: mov rsi, r15
    rsi = v2805;

    // 0x140d0e121: xor rsi, rdx
    rsi = v5103;

    // 0x140d0e128: mov rcx, rsi
    rcx = v5114;

    // 0x140d0e12f: mov rax, rsi
    rax = v5114;

    // 0x140d0e146: mov rdi, r15
    rdi = v2805;

    // 0x140d0e149: mov r13, r15
    r13 = v2805;

    // 0x140d0e14c: xor rdi, rsi
    rdi = v5150;

    // 0x140d0e153: mov rcx, rdi
    rcx = v5163;

    // 0x140d0e15a: mov r11, rdi
    r11 = v5163;

    // 0x140d0e17c: mov rsi, r15
    rsi = v2805;

    // 0x140d0e17f: xor rsi, rdx
    rsi = v5214;

    // 0x140d0e186: mov rcx, rsi
    rcx = v5225;

    // 0x140d0e18d: mov rdi, rsi
    rdi = v5225;

    // 0x140d0e1be: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2917;

    // 0x140d0e1f0: mov rdi, r15
    rdi = v2805;

    // 0x140d0e1f3: xor rdi, rdx
    rdi = v5344;

    // 0x140d0e1fa: mov rcx, rdi
    rcx = v5355;

    // 0x140d0e201: mov r8, rdi
    r8 = v5355;

    // 0x140d0e227: mov r10, rdx
    r10 = v5419;

    // 0x140d0e234: mov rdi, r15
    rdi = v2805;

    // 0x140d0e237: xor rdi, rdx
    rdi = v5423;

    // 0x140d0e23e: mov rcx, rdi
    rcx = v5434;

    // 0x140d0e245: mov r8, rdi
    r8 = v5434;

    // 0x140d0e255: mov r15, r10
    r15 = v5465;

    // 0x140d0e269: sub r8, rsi
    r8 = v5503;

    // 0x140d0e283: mov rdx, r9
    rdx = v4564;

    // 0x140d0e28d: mov rcx, rdx
    rcx = v5540;

    // 0x140d0e294: mov r11, rdx
    r11 = v5540;

    // 0x140d0e2a8: mov r10, r9
    r10 = v4564;

    // 0x140d0e2b2: mov rcx, r10
    rcx = v5580;

    // 0x140d0e2b9: mov rbx, r10
    rbx = v5580;

    // 0x140d0e2c0: shr rbx, cl
    rbx = v5595;

    // 0x140d0e2eb: mov rdx, r9
    rdx = v4564;

    // 0x140d0e2f5: mov rcx, rdx
    rcx = v5658;

    // 0x140d0e2fc: mov r10, rdx
    r10 = v5658;

    // 0x140d0e325: mov r10, qword ptr [rbp - 0x28]
    r10 = v2998;

    // 0x140d0e338: add rax, r14
    rax = v5095;

    // 0x140d0e35f: mov r10, r9
    r10 = v4564;

    // 0x140d0e369: mov rcx, r10
    rcx = v5795;

    // 0x140d0e370: mov r15, r10
    r15 = v5795;

    // 0x140d0e3a1: mov r10, r8
    r10 = v5858;

    // 0x140d0e3bc: mov rcx, r9
    rcx = v5887;

    // 0x140d0e3c3: mov r15, r9
    r15 = v5887;

    // 0x140d0e3d7: mov rcx, r15
    rcx = v5927;

    // 0x140d0e3dd: sub rcx, rsi
    rcx = v5936;

    // 0x140d0e3e0: sub rcx, rdi
    rcx = v5944;

    // 0x140d0e3e3: sub rcx, rdx
    rcx = v5952;

    // 0x140d0e3fa: add rax, rdx
    rax = v5978;

    // 0x140d0e40e: add rcx, rsi
    rcx = v5996;

    // 0x140d0e415: mov r14, qword ptr [rbp - 0x60]
    r14 = v3459;

    // 0x140d0e41d: add r14, qword ptr [rbp - 0x68]
    r14 = v3255;

    // 0x140d0e428: mov rax, r13
    rax = v5154;

    // 0x140d0e439: mov rsi, rax
    rsi = v6057;

    // 0x140d0e443: mov rdi, rax
    rdi = v6079;

    // 0x140d0e44b: mov r11, qword ptr [rbp - 0x10]
    r11 = v4538;

    // 0x140d0e44f: sub r11, r14
    r11 = v6098;

    // 0x140d0e45b: add r14, r11
    r14 = v6119;

    // 0x140d0e47c: mov r8, rdx
    r8 = v6154;

    // 0x140d0e47f: add rax, rdi
    rax = v6084;

    // 0x140d0e48f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3147;

    // 0x140d0e493: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4154;

    // 0x140d0e4c0: mov r10, rax
    r10 = v6160;

    // 0x140d0e4c7: mov rcx, rax
    rcx = v6160;

    // 0x140d0e508: mov rdx, rax
    rdx = v6160;

    // 0x140d0e573: mov rax, r9
    rax = v6548;

    // 0x140d0e576: sub rax, r14
    rax = v6555;

    // 0x140d0e579: imul rax, qword ptr [rbp - 0xb0]
    rax = v6557;

    // 0x140d0e581: add r11, rax
    r11 = v6565;

    // 0x140d0e584: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6100;

    // 0x140d0e588: sub rdi, r11
    rdi = t1;

    // 0x140d0e58b: mov r11, rdi
    r11 = v6579;

    // 0x140d0e58e: mov r10, qword ptr [rbp - 0x98]
    r10 = v5016;

    // 0x140d0e599: mov r8, qword ptr [rbp - 0x30]
    r8 = v4750;

    // 0x140d0e59d: mov rcx, r8
    rcx = v6595;

    // 0x140d0e5a0: sub rcx, r14
    rcx = v6597;

    // 0x140d0e5a3: sub rcx, r11
    rcx = v6599;

    // 0x140d0e5ae: sub rdi, r11
    rdi = v6579;

    // 0x140d0e5b1: sub rdi, rcx
    rdi = v6627;

    // 0x140d0e5b4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4008;

    // 0x140d0e5bc: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3775;

    // 0x140d0e5c0: sub rsi, r14
    rsi = v6652;

    // 0x140d0e5c3: add rsi, rdx
    rsi = v6645;

    // 0x140d0e5c6: sub rsi, r11
    rsi = v6662;

    // 0x140d0e5c9: add r11, r14
    r11 = v6123;

    // 0x140d0e5cc: mov rdx, rdi
    rdx = v6635;

    // 0x140d0e5d4: sub rsi, rdx
    rsi = v6670;

    // 0x140d0e5da: add r11, rax
    r11 = v6565;

    // 0x140d0e5dd: sub rsi, rcx
    rsi = v6700;

    // 0x140d0e5e0: add r11, rcx
    r11 = v6708;

    // 0x140d0e5e3: mov rax, rdi
    rax = v6635;

    // 0x140d0e5e6: sub rax, rdx
    rax = v6732;

    // 0x140d0e5e9: add r11, rdx
    r11 = v6724;

    // 0x140d0e5f1: sub rax, rsi
    rax = v6734;

    // 0x140d0e5f4: add r11, rsi
    r11 = v6742;

    // 0x140d0e5ff: add r11, rax
    r11 = v6762;

    // 0x140d0e60c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6057;

    // 0x140d0e610: mov rax, rsi
    rax = v6784;

    // 0x140d0e616: mov rdi, rax
    rdi = v6788;

    // 0x140d0e61e: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5154;

    // 0x140d0e635: mov rax, qword ptr [rbp - 0x68]
    rax = v6133;

    // 0x140d0e64c: mov rsi, r8
    rsi = v6595;

    // 0x140d0e64f: mov r8, qword ptr [rbp - 0x90]
    r8 = v4551;

    // 0x140d0e656: sub r8, rsi
    r8 = v6856;

    // 0x140d0e666: or rbx, r10
    rbx = v6589;

    // 0x140d0e678: add rsi, rbx
    rsi = v6904;

    // 0x140d0e67f: add rax, rdi
    rax = v6793;

    // 0x140d0e6b6: mov rsi, rax
    rsi = v6938;

    // 0x140d0e6c2: mov r13, rax
    r13 = v6938;

    // 0x140d0e6f7: mov r14, rax
    r14 = v6938;

    // 0x140d0e731: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x140d0e735: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6008;

    // 0x140d0e762: mov r10, r12
    r10 = v6807;

    // 0x140d0e765: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3575;

    // 0x140d0e76c: mov rcx, r10
    rcx = v7330;

    // 0x140d0e76f: mov r8, qword ptr [rbp - 0x38]
    r8 = v4615;

    // 0x140d0e777: lea r11, [rcx + rdi]
    r11 = v7328;

    // 0x140d0e77e: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4834;

    // 0x140d0e785: imul r9, rbx
    r9 = v7348;

    // 0x140d0e78c: add r9, rcx
    r9 = v7358;

    // 0x140d0e79c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4115;

    // 0x140d0e7a3: mov rcx, r10
    rcx = v7405;

    // 0x140d0e7a6: mov r9, qword ptr [rbp - 0x98]
    r9 = v5016;

    // 0x140d0e7b1: sub rsi, rcx
    rsi = v7397;

    // 0x140d0e7b4: mov rax, qword ptr [rbp - 0x18]
    rax = v5311;

    // 0x140d0e7bc: sub rdi, rcx
    rdi = v7415;

    // 0x140d0e7c7: sub rdi, rsi
    rdi = v7445;

    // 0x140d0e7ca: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4411;

    // 0x140d0e7d1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5045;

    // 0x140d0e7f3: sub r15, r14
    r15 = v7511;

    // 0x140d0e81f: add r12, r13
    r12 = v7554;

    // 0x140d0e822: imul r12, rbx
    r12 = v7556;

    // 0x140d0e83a: sub r13, rbx
    r13 = v7568;

    // 0x140d0e84e: sub r13, r14
    r13 = v7590;

    // 0x140d0e85e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5465;

    // 0x140d0e866: sub r13, r15
    r13 = v7612;

    // 0x140d0e876: mov rax, qword ptr [rbp - 0x48]
    rax = v5731;

    // 0x140d0e87e: sub r13, r8
    r13 = v7636;

    // 0x140d0e88e: mov rsi, r10
    rsi = v7405;

    // 0x140d0e891: sub rsi, rdx
    rsi = v7678;

    // 0x140d0e894: mov r10, rsi
    r10 = v7680;

    // 0x140d0e89b: sub rdi, r10
    rdi = v7466;

    // 0x140d0e8a6: mov rdx, rax
    rdx = v7654;

    // 0x140d0e8a9: sub rsi, r10
    rsi = v7680;

    // 0x140d0e8ac: sub rsi, rdi
    rsi = v7719;

    // 0x140d0e8af: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5858;

    // 0x140d0e8ba: mov rax, qword ptr [rbp - 0x10]
    rax = v7529;

    // 0x140d0e8ca: or r13, rdx
    r13 = v7717;

    // 0x140d0e8cd: or r13, rcx
    r13 = v7630;

    // 0x140d0e8d0: mov rax, qword ptr [rbp - 0x90]
    rax = v6858;

    // 0x140d0e8d7: sub rax, qword ptr [rbp - 0x88]
    rax = v7776;

    // 0x140d0e8de: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6919;

    // 0x140d0e8e2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7319;

    // 0x140d0e8e6: sub rcx, rdx
    rcx = v7788;

    // 0x140d0e8e9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5311;

    // 0x140d0e8f1: add rdx, rcx
    rdx = v7800;

    // 0x140d0e8f4: sub rax, rcx
    rax = v7778;

    // 0x140d0e8fb: add rax, rdx
    rax = v7804;

    // 0x140d0e8fe: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2673;

    // 0x140d0e906: add r11, qword ptr [rbp - 0x70]
    r11 = v7362;

    // 0x140d0e90a: add r11, r10
    r11 = v7845;

    // 0x140d0e90d: add r11, qword ptr [rbp - 0x40]
    r11 = v7853;

    // 0x140d0e911: add rsi, r11
    rsi = v7861;

    // 0x140d0e91b: mov r11, rdx
    r11 = v7832;

    // 0x140d0e91e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4592;

    // 0x140d0e925: mov rax, qword ptr [rbp - 0xe0]
    rax = v4579;

    // 0x140d0e92c: sub rcx, rax
    rcx = t2;

    // 0x140d0e92f: mov r10, qword ptr [rbp - 0x50]
    r10 = v6886;

    // 0x140d0e937: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4566;

    // 0x140d0e93e: sub rdx, rax
    rdx = t3;

    // 0x140d0e941: sub rdx, r10
    rdx = v7910;

    // 0x140d0e948: add rax, r10
    rax = v7892;

    // 0x140d0e94b: sub rcx, r10
    rcx = v7894;

    // 0x140d0e94e: add rax, rdx
    rax = v7930;

    // 0x140d0e951: sub rcx, rdx
    rcx = v7938;

    // 0x140d0e958: add rcx, rax
    rcx = v7946;

    // 0x140d0e962: mov rax, qword ptr [rbp - 0xb8]
    rax = v4411;

    // 0x140d0e970: add rax, qword ptr [rbp - 0x78]
    rax = v7987;

    // 0x140d0e974: mov rcx, rax
    rcx = v7995;

    // 0x140d0e984: add rax, qword ptr [rbp - 0x10]
    rax = v8007;

    // 0x140d0e99e: add rax, qword ptr [rbp - 0xf0]
    rax = v3614;

    // 0x140d0e9a8: add rax, rbx
    rax = v8048;

    // 0x140d0e9ab: add rax, r14
    rax = v8056;

    // 0x140d0e9ae: add rax, r15
    rax = v8064;

    // 0x140d0e9b1: add rax, r8
    rax = v8072;

    // 0x140d0e9b4: add rax, r9
    rax = v8080;

    // 0x140d0e9c8: mov r12, r11
    r12 = v7888;

    // 0x140d0e9d2: pop rbp
    rbp = v2057;

    // 0x14045671e: mov rsp, r12
    rsp = v8114;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6774;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7824;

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
    rax = v7869;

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
    rdx = v7966;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401d934b: mov rsi, rdx
    rsi = v8198;

    // 0x1401d934e: mov rax, rcx
    rax = v8142;

    // 0x1401d9351: movabs rdx, 0x16d04900a0a647b8
    rdx = 0x16d04900a0a647b8;

    // 0x1401d935b: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1401d9365: mov r10, r8
    r10 = v8148;

    // 0x1401d9368: imul r10, r9
    r10 = 0x0;

    // 0x1401d936c: mov rbx, r10
    rbx = v8286;

    // 0x1401d9373: mov rcx, r10
    rcx = v8286;

    // 0x1401d937d: xor rbx, r10
    rbx = v8308;

    // 0x1401d9384: xor rbx, r8
    rbx = v8322;

    // 0x1401d938a: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1401d93ab: xor rdi, r8
    rdi = v8352;

    // 0x1401d93ae: xor rdi, rax
    rdi = v8354;

    // 0x1401d93b1: imul rbx, rdx
    rbx = 0x0;

    // 0x1401d93bc: sub rax, rbx
    rax = v8372;

    // 0x1401d93bf: mov rcx, rdi
    rcx = v8361;

    // 0x1401d93c2: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t4;
    *(uint8_t*)0x7fff001fee4e = t5;
    *(uint8_t*)0x7fff001fee4d = t6;
    *(uint8_t*)0x7fff001fee4c = t7;
    *(uint8_t*)0x7fff001fee4b = t8;
    *(uint8_t*)0x7fff001fee4a = t9;
    *(uint8_t*)0x7fff001fee49 = t10;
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
    *(uint8_t*)0x7fff001fee77 = t11;
    *(uint8_t*)0x7fff001fee76 = t12;
    *(uint8_t*)0x7fff001fee75 = t13;
    *(uint8_t*)0x7fff001fee74 = t14;
    *(uint8_t*)0x7fff001fee73 = t15;
    *(uint8_t*)0x7fff001fee72 = t16;
    *(uint8_t*)0x7fff001fee71 = t17;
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
    *(uint8_t*)0x7fff001fee97 = t18;
    *(uint8_t*)0x7fff001fee96 = t19;
    *(uint8_t*)0x7fff001fee95 = t20;
    *(uint8_t*)0x7fff001fee94 = t21;
    *(uint8_t*)0x7fff001fee93 = t22;
    *(uint8_t*)0x7fff001fee92 = t23;
    *(uint8_t*)0x7fff001fee91 = t24;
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
    *(uint8_t*)0x7fff001feecf = t25;
    *(uint8_t*)0x7fff001feece = t26;
    *(uint8_t*)0x7fff001feecd = t27;
    *(uint8_t*)0x7fff001feecc = t28;
    *(uint8_t*)0x7fff001feecb = t29;
    *(uint8_t*)0x7fff001feeca = t30;
    *(uint8_t*)0x7fff001feec9 = t31;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t32;
    *(uint8_t*)0x7fff001fee26 = t33;
    *(uint8_t*)0x7fff001fee25 = t34;
    *(uint8_t*)0x7fff001fee24 = t35;
    *(uint8_t*)0x7fff001fee23 = t36;
    *(uint8_t*)0x7fff001fee22 = t37;
    *(uint8_t*)0x7fff001fee21 = t38;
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
    *(uint8_t*)0x7fff001fef2f = t39;
    *(uint8_t*)0x7fff001fef2e = t40;
    *(uint8_t*)0x7fff001fef2d = t41;
    *(uint8_t*)0x7fff001fef2c = t42;
    *(uint8_t*)0x7fff001fef2b = t43;
    *(uint8_t*)0x7fff001fef2a = t44;
    *(uint8_t*)0x7fff001fef29 = t45;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t46;
    *(uint8_t*)0x7fff001fef3e = t47;
    *(uint8_t*)0x7fff001fef3d = t48;
    *(uint8_t*)0x7fff001fef3c = t49;
    *(uint8_t*)0x7fff001fef3b = t50;
    *(uint8_t*)0x7fff001fef3a = t51;
    *(uint8_t*)0x7fff001fef39 = t52;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t53;
    *(uint8_t*)0x7fff001fef46 = t54;
    *(uint8_t*)0x7fff001fef45 = t55;
    *(uint8_t*)0x7fff001fef44 = t56;
    *(uint8_t*)0x7fff001fef43 = t57;
    *(uint8_t*)0x7fff001fef42 = t58;
    *(uint8_t*)0x7fff001fef41 = t59;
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
    *(uint8_t*)0x7fff001fef67 = t60;
    *(uint8_t*)0x7fff001fef66 = t61;
    *(uint8_t*)0x7fff001fef65 = t62;
    *(uint8_t*)0x7fff001fef64 = t63;
    *(uint8_t*)0x7fff001fef63 = t64;
    *(uint8_t*)0x7fff001fef62 = t65;
    *(uint8_t*)0x7fff001fef61 = t66;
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
    *(uint8_t*)0x7fff001fef97 = t67;
    *(uint8_t*)0x7fff001fef96 = t68;
    *(uint8_t*)0x7fff001fef95 = t69;
    *(uint8_t*)0x7fff001fef94 = t70;
    *(uint8_t*)0x7fff001fef93 = t71;
    *(uint8_t*)0x7fff001fef92 = t72;
    *(uint8_t*)0x7fff001fef91 = t73;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t74;
    *(uint8_t*)0x7fff001fef9e = t75;
    *(uint8_t*)0x7fff001fef9d = t76;
    *(uint8_t*)0x7fff001fef9c = t77;
    *(uint8_t*)0x7fff001fef9b = t78;
    *(uint8_t*)0x7fff001fef9a = t79;
    *(uint8_t*)0x7fff001fef99 = t80;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t81;
    *(uint8_t*)0x7fff001fefb6 = t82;
    *(uint8_t*)0x7fff001fefb5 = t83;
    *(uint8_t*)0x7fff001fefb4 = t84;
    *(uint8_t*)0x7fff001fefb3 = t85;
    *(uint8_t*)0x7fff001fefb2 = t86;
    *(uint8_t*)0x7fff001fefb1 = t87;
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

    // 0x140490def: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f25a16: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f25a27: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d0d9c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t60;
    *(uint8_t*)0x7fff001fee36 = t61;
    *(uint8_t*)0x7fff001fee35 = t62;
    *(uint8_t*)0x7fff001fee34 = t63;
    *(uint8_t*)0x7fff001fee33 = t64;
    *(uint8_t*)0x7fff001fee32 = t65;
    *(uint8_t*)0x7fff001fee31 = t66;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d0d9cb: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140d0d9f1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x107df09ad6b66679;

    // 0x140d0da07: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x107df09ad6b6667a;

    // 0x140d0da42: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2842;

    // 0x140d0da53: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfa8eb07b5beaecb2;

    // 0x140d0da81: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2917;

    // 0x140d0da94: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc7c501008aa54c70;

    // 0x140d0db16: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2998;

    // 0x140d0db23: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3147;

    // 0x140d0dbd6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3363;

    // 0x140d0dbe1: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3390;

    // 0x140d0dbf2: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3255;

    // 0x140d0dc00: cmp rsi, r8
    *(bytes<0>*)<sym> = v3206;

    // 0x140d0dc07: cmp r14, r8
    *(bytes<0>*)<sym> = v3255;

    // 0x140d0dc0d: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3459;

    // 0x140d0dc36: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0dc3f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0dc5d: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x140d0dc7c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3614;

    // 0x140d0dcd8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3722;

    // 0x140d0dd00: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3775;

    // 0x140d0dd3b: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3575;

    // 0x140d0dd48: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0dd8c: cmp qword ptr [rbp - 0x40], rcx
    *(bytes<0>*)<sym> = v3722;

    // 0x140d0dd93: cmp r13, rcx
    *(bytes<0>*)<sym> = v3964;

    // 0x140d0dda6: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4008;

    // 0x140d0ddbc: cmp rbx, r14
    *(bytes<0>*)<sym> = v3841;

    // 0x140d0ddd6: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4115;

    // 0x140d0dde8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x1d;
    *(uint8_t*)0x7fff001fed69 = 0x93;
    *(uint64_t*)0x7fff001fed68 = v4154;

    // 0x140d0dec5: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xb;
    *(uint8_t*)0x7fff001fed7e = 0x71;
    *(uint8_t*)0x7fff001fed7d = 0xac;
    *(uint8_t*)0x7fff001fed7c = 0x4e;
    *(uint8_t*)0x7fff001fed7b = 0xad;
    *(uint8_t*)0x7fff001fed7a = 0x7b;
    *(uint8_t*)0x7fff001fed79 = 0x4b;
    *(uint64_t*)0x7fff001fed78 = v4411;

    // 0x140d0df1b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdd67d6d5ef8b0356;

    // 0x140d0df25: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xf6;
    *(uint8_t*)0x7fff001fed8e = 0x12;
    *(uint8_t*)0x7fff001fed8d = 0xce;
    *(uint8_t*)0x7fff001fed8c = 0x43;
    *(uint8_t*)0x7fff001fed8b = 0x3c;
    *(uint8_t*)0x7fff001fed8a = 0x4;
    *(uint8_t*)0x7fff001fed89 = 0x1e;
    *(uint64_t*)0x7fff001fed88 = v4525;

    // 0x140d0df30: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t88;
    *(uint8_t*)0x7fff001fee26 = t89;
    *(uint8_t*)0x7fff001fee25 = t90;
    *(uint8_t*)0x7fff001fee24 = t91;
    *(uint8_t*)0x7fff001fee23 = t92;
    *(uint8_t*)0x7fff001fee22 = t93;
    *(uint8_t*)0x7fff001fee21 = t94;
    *(uint64_t*)0x7fff001fee20 = v4538;

    // 0x140d0df38: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t95;
    *(uint8_t*)0x7fff001feda6 = t96;
    *(uint8_t*)0x7fff001feda5 = t97;
    *(uint8_t*)0x7fff001feda4 = t98;
    *(uint8_t*)0x7fff001feda3 = t99;
    *(uint8_t*)0x7fff001feda2 = t100;
    *(uint8_t*)0x7fff001feda1 = t101;
    *(uint64_t*)0x7fff001feda0 = v4551;

    // 0x140d0df4a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t102;
    *(uint8_t*)0x7fff001fed4e = t103;
    *(uint8_t*)0x7fff001fed4d = t104;
    *(uint8_t*)0x7fff001fed4c = t105;
    *(uint8_t*)0x7fff001fed4b = t106;
    *(uint8_t*)0x7fff001fed4a = t107;
    *(uint8_t*)0x7fff001fed49 = t108;
    *(uint64_t*)0x7fff001fed48 = v4566;

    // 0x140d0df58: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t109;
    *(uint8_t*)0x7fff001fed56 = t110;
    *(uint8_t*)0x7fff001fed55 = t111;
    *(uint8_t*)0x7fff001fed54 = t112;
    *(uint8_t*)0x7fff001fed53 = t113;
    *(uint8_t*)0x7fff001fed52 = t114;
    *(uint8_t*)0x7fff001fed51 = t115;
    *(uint64_t*)0x7fff001fed50 = v4579;

    // 0x140d0df66: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t116;
    *(uint8_t*)0x7fff001fed5e = t117;
    *(uint8_t*)0x7fff001fed5d = t118;
    *(uint8_t*)0x7fff001fed5c = t119;
    *(uint8_t*)0x7fff001fed5b = t120;
    *(uint8_t*)0x7fff001fed5a = t121;
    *(uint8_t*)0x7fff001fed59 = t122;
    *(uint64_t*)0x7fff001fed58 = v4592;

    // 0x140d0df86: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4615;

    // 0x140d0e046: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4834;

    // 0x140d0e071: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4750;

    // 0x140d0e0a9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdb3de6bfad41c9e6;

    // 0x140d0e0df: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5016;

    // 0x140d0e0f0: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x83;
    *(uint8_t*)0x7fff001fed66 = 0xdb;
    *(uint8_t*)0x7fff001fed65 = 0xca;
    *(uint8_t*)0x7fff001fed64 = 0xad;
    *(uint8_t*)0x7fff001fed63 = 0xf0;
    *(uint8_t*)0x7fff001fed62 = 0x81;
    *(uint8_t*)0x7fff001fed61 = 0xc0;
    *(uint64_t*)0x7fff001fed60 = v5045;

    // 0x140d0e1d5: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5311;

    // 0x140d0e221: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf8f7de4ae26cdcc9;

    // 0x140d0e258: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5465;

    // 0x140d0e321: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x49;

    // 0x140d0e330: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5731;

    // 0x140d0e38e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2618706006e51fe1;

    // 0x140d0e3a4: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5858;

    // 0x140d0e411: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x54;
    *(uint8_t*)0x7fff001fee0e = 0xd8;
    *(uint8_t*)0x7fff001fee0d = 0x78;
    *(uint8_t*)0x7fff001fee0c = 0x30;
    *(uint8_t*)0x7fff001fee0b = 0xab;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0xf6;
    *(uint64_t*)0x7fff001fee08 = v6008;

    // 0x140d0e421: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5154;

    // 0x140d0e43c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6057;

    // 0x140d0e452: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t123;
    *(uint8_t*)0x7fff001fee26 = t124;
    *(uint8_t*)0x7fff001fee25 = t125;
    *(uint8_t*)0x7fff001fee24 = t126;
    *(uint8_t*)0x7fff001fee23 = t127;
    *(uint8_t*)0x7fff001fee22 = t128;
    *(uint8_t*)0x7fff001fee21 = t129;
    *(uint64_t*)0x7fff001fee20 = v6100;

    // 0x140d0e46b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6133;

    // 0x140d0e49a: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0x93;
    *(uint64_t*)0x7fff001ff008 = v6180;

    // 0x140d0e4d7: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0e4e0: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0e51f: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0e534: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0e53e: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0e659: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t130;
    *(uint8_t*)0x7fff001feda6 = t131;
    *(uint8_t*)0x7fff001feda5 = t132;
    *(uint8_t*)0x7fff001feda4 = t133;
    *(uint8_t*)0x7fff001feda3 = t134;
    *(uint8_t*)0x7fff001feda2 = t135;
    *(uint8_t*)0x7fff001feda1 = t136;
    *(uint64_t*)0x7fff001feda0 = v6858;

    // 0x140d0e669: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6886;

    // 0x140d0e671: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6904;

    // 0x140d0e67b: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6919;

    // 0x140d0e6d2: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0e6d8: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x2fe44c;

    // 0x140d0e718: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0e726: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0e72f: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x12d7cb;

    // 0x140d0e739: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0x54;
    *(uint8_t*)0x7fff001fee46 = 0xd8;
    *(uint8_t*)0x7fff001fee45 = 0x78;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0xab;
    *(uint8_t*)0x7fff001fee42 = 0x73;
    *(uint8_t*)0x7fff001fee41 = 0xf6;
    *(uint64_t*)0x7fff001fee40 = v7255;

    // 0x140d0e740: mov qword ptr [rax + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x82;
    *(uint8_t*)0x7fff001fee4e = 0xb8;
    *(uint8_t*)0x7fff001fee4d = 0xcb;
    *(uint8_t*)0x7fff001fee4c = 0xd;
    *(uint8_t*)0x7fff001fee4b = 0x1c;
    *(uint8_t*)0x7fff001fee4a = 0xb4;
    *(uint8_t*)0x7fff001fee49 = 0xfd;
    *(uint64_t*)0x7fff001fee48 = v6774;

    // 0x140d0e792: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x71;
    *(uint8_t*)0x7fff001fedb6 = 0x61;
    *(uint8_t*)0x7fff001fedb5 = 0x44;
    *(uint8_t*)0x7fff001fedb4 = 0xb5;
    *(uint8_t*)0x7fff001fedb3 = 0xf2;
    *(uint8_t*)0x7fff001fedb2 = 0xef;
    *(uint8_t*)0x7fff001fedb1 = 0xe4;
    *(uint64_t*)0x7fff001fedb0 = v7319;

    // 0x140d0e7c3: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7453;

    // 0x140d0e7ec: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7496;

    // 0x140d0e803: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7529;

    // 0x140d0e8a2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7702;

    // 0x140d0e8c2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7743;

    // 0x140d0e902: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7824;

    // 0x140d0e914: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x82;
    *(uint8_t*)0x7fff001fef36 = 0xb8;
    *(uint8_t*)0x7fff001fef35 = 0xcb;
    *(uint8_t*)0x7fff001fef34 = 0xd;
    *(uint8_t*)0x7fff001fef33 = 0x1c;
    *(uint8_t*)0x7fff001fef32 = 0xb4;
    *(uint8_t*)0x7fff001fef31 = 0xfd;
    *(uint64_t*)0x7fff001fef30 = v7869;

    // 0x140d0e95b: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t137;
    *(uint8_t*)0x7fff001fefb6 = t138;
    *(uint8_t*)0x7fff001fefb5 = t139;
    *(uint8_t*)0x7fff001fefb4 = t140;
    *(uint8_t*)0x7fff001fefb3 = t141;
    *(uint8_t*)0x7fff001fefb2 = t142;
    *(uint8_t*)0x7fff001fefb1 = t143;
    *(uint64_t*)0x7fff001fefb0 = v7966;

    // 0x140d0e988: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8015;

    // 0x140456721: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x140456726;

    // 0x14045672e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x140456732;

    // 0x1401d9342: push r14
    *(uint8_t*)0x7fff001feff7 = t144;
    *(uint8_t*)0x7fff001feff6 = t145;
    *(uint8_t*)0x7fff001feff5 = t146;
    *(uint8_t*)0x7fff001feff4 = t147;
    *(uint8_t*)0x7fff001feff3 = t148;
    *(uint8_t*)0x7fff001feff2 = t149;
    *(uint8_t*)0x7fff001feff1 = t150;
    *(uint64_t*)0x7fff001feff0 = v8154;

    // 0x1401d9344: push rsi
    *(uint8_t*)0x7fff001fefef = t151;
    *(uint8_t*)0x7fff001fefee = t152;
    *(uint8_t*)0x7fff001fefed = t153;
    *(uint8_t*)0x7fff001fefec = t154;
    *(uint8_t*)0x7fff001fefeb = t155;
    *(uint8_t*)0x7fff001fefea = t156;
    *(uint8_t*)0x7fff001fefe9 = t157;
    *(uint64_t*)0x7fff001fefe8 = v8162;

    // 0x1401d9345: push rdi
    *(uint8_t*)0x7fff001fefe7 = t158;
    *(uint8_t*)0x7fff001fefe6 = t159;
    *(uint8_t*)0x7fff001fefe5 = t160;
    *(uint8_t*)0x7fff001fefe4 = t161;
    *(uint8_t*)0x7fff001fefe3 = t162;
    *(uint8_t*)0x7fff001fefe2 = t163;
    *(uint8_t*)0x7fff001fefe1 = t164;
    *(uint64_t*)0x7fff001fefe0 = v8194;

    // 0x1401d9346: push rbx
    *(uint8_t*)0x7fff001fefdf = t165;
    *(uint8_t*)0x7fff001fefde = t166;
    *(uint8_t*)0x7fff001fefdd = t167;
    *(uint8_t*)0x7fff001fefdc = t168;
    *(uint8_t*)0x7fff001fefdb = t169;
    *(uint8_t*)0x7fff001fefda = t170;
    *(uint8_t*)0x7fff001fefd9 = t171;
    *(uint64_t*)0x7fff001fefd8 = v8192;

    // 0x1401d9387: mov qword ptr [rsi], rax
    *(uint8_t*)0x7 = 0x82;
    *(uint8_t*)0x6 = 0xb8;
    *(uint8_t*)0x5 = 0xcb;
    *(uint8_t*)0x4 = 0xd;
    *(uint8_t*)0x3 = 0x1c;
    *(uint8_t*)0x2 = 0xb4;
    *(uint8_t*)0x1 = 0xfd;
    *(uint64_t*)0x0 = v8278;

    // 0x1401d93c2: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1d;
    *(uint8_t*)0x7fff001fefa9 = 0x93;
    *(uint64_t*)0x7fff001fefa8 = 0x1401d93c4;

    // 0x32606e460565bbc2: add byte ptr [rax], al
    *(uint8_t*)0x32606e460565a550 = 0x20;
```
