# Devirtualized pseudocode — chain adll_18221c5ac

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221c5ac` |
| seed | `0xb4bf2f559f6396de` |
| insns_emulated | `876` |
| expected_insns | `785` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 783 |
| raw mem_writes | 1015 |
| stmts after lifting | 1798 |
| constant-only writes before fold | 1231 |
| constant-only writes after fold  | 1231 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 580 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.02 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xaede434f48557c4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2867 - v2848)
    t2 = (v3086 - v2805)
    t3 = (v3518 - v2846)
    t4 = (v3531 - v3558)
    t5 = (v3573 + v3565)
    t6 = (v3558 + v2846)
    t7 = (v5464 - v5063)
    t8 = (v5884 - v5874)
    t9 = (v5902 + v5894)
   t10 = (v5954 + v5894)
   t11 = (v6081 - v6083)
   t12 = (v6099 - v6083)
   t13 = extract<63:56>(v2056)
   t14 = extract<55:48>(v2056)
   t15 = extract<47:40>(v2056)
   t16 = extract<39:32>(v2056)
   t17 = extract<31:24>(v2056)
   t18 = extract<23:16>(v2056)
   t19 = extract<15:8>(v2056)
   t20 = extract<63:56>(v2055)
   t21 = extract<55:48>(v2055)
   t22 = extract<47:40>(v2055)
   t23 = extract<39:32>(v2055)
   t24 = extract<31:24>(v2055)
   t25 = extract<23:16>(v2055)
   t26 = extract<15:8>(v2055)
   t27 = extract<63:56>(v2049)
   t28 = extract<55:48>(v2049)
   t29 = extract<47:40>(v2049)
   t30 = extract<39:32>(v2049)
   t31 = extract<31:24>(v2049)
   t32 = extract<23:16>(v2049)
   t33 = extract<15:8>(v2049)
   t34 = extract<63:56>(v2053)
   t35 = extract<55:48>(v2053)
   t36 = extract<47:40>(v2053)
   t37 = extract<39:32>(v2053)
   t38 = extract<31:24>(v2053)
   t39 = extract<23:16>(v2053)
   t40 = extract<15:8>(v2053)
   t41 = extract<63:56>(v2054)
   t42 = extract<55:48>(v2054)
   t43 = extract<47:40>(v2054)
   t44 = extract<39:32>(v2054)
   t45 = extract<31:24>(v2054)
   t46 = extract<23:16>(v2054)
   t47 = extract<15:8>(v2054)
   t48 = extract<63:56>(v2050)
   t49 = extract<55:48>(v2050)
   t50 = extract<47:40>(v2050)
   t51 = extract<39:32>(v2050)
   t52 = extract<31:24>(v2050)
   t53 = extract<23:16>(v2050)
   t54 = extract<15:8>(v2050)
   t55 = extract<63:56>(v2059)
   t56 = extract<55:48>(v2059)
   t57 = extract<47:40>(v2059)
   t58 = extract<39:32>(v2059)
   t59 = extract<31:24>(v2059)
   t60 = extract<23:16>(v2059)
   t61 = extract<15:8>(v2059)
   t62 = extract<63:56>(v2058)
   t63 = extract<55:48>(v2058)
   t64 = extract<47:40>(v2058)
   t65 = extract<39:32>(v2058)
   t66 = extract<31:24>(v2058)
   t67 = extract<23:16>(v2058)
   t68 = extract<15:8>(v2058)
   t69 = extract<63:56>(v2057)
   t70 = extract<55:48>(v2057)
   t71 = extract<47:40>(v2057)
   t72 = extract<39:32>(v2057)
   t73 = extract<31:24>(v2057)
   t74 = extract<23:16>(v2057)
   t75 = extract<15:8>(v2057)
   t76 = extract<63:56>(v2048)
   t77 = extract<55:48>(v2048)
   t78 = extract<47:40>(v2048)
   t79 = extract<39:32>(v2048)
   t80 = extract<31:24>(v2048)
   t81 = extract<23:16>(v2048)
   t82 = extract<15:8>(v2048)
   t83 = extract<63:56>(v2051)
   t84 = extract<55:48>(v2051)
   t85 = extract<47:40>(v2051)
   t86 = extract<39:32>(v2051)
   t87 = extract<31:24>(v2051)
   t88 = extract<23:16>(v2051)
   t89 = extract<15:8>(v2051)
   t90 = extract<63:56>(v2820)
   t91 = extract<55:48>(v2820)
   t92 = extract<47:40>(v2820)
   t93 = extract<39:32>(v2820)
   t94 = extract<31:24>(v2820)
   t95 = extract<23:16>(v2820)
   t96 = extract<15:8>(v2820)
   t97 = extract<63:56>(v2833)
   t98 = extract<55:48>(v2833)
   t99 = extract<47:40>(v2833)
  t100 = extract<39:32>(v2833)
  t101 = extract<31:24>(v2833)
  t102 = extract<23:16>(v2833)
  t103 = extract<15:8>(v2833)
  t104 = extract<63:56>(v2894)
  t105 = extract<55:48>(v2894)
  t106 = extract<47:40>(v2894)
  t107 = extract<39:32>(v2894)
  t108 = extract<31:24>(v2894)
  t109 = extract<23:16>(v2894)
  t110 = extract<15:8>(v2894)
  t111 = extract<63:56>(v2913)
  t112 = extract<55:48>(v2913)
  t113 = extract<47:40>(v2913)
  t114 = extract<39:32>(v2913)
  t115 = extract<31:24>(v2913)
  t116 = extract<23:16>(v2913)
  t117 = extract<15:8>(v2913)
  t118 = extract<63:56>(v2926)
  t119 = extract<55:48>(v2926)
  t120 = extract<47:40>(v2926)
  t121 = extract<39:32>(v2926)
  t122 = extract<31:24>(v2926)
  t123 = extract<23:16>(v2926)
  t124 = extract<15:8>(v2926)
  t125 = extract<63:56>(v2939)
  t126 = extract<55:48>(v2939)
  t127 = extract<47:40>(v2939)
  t128 = extract<39:32>(v2939)
  t129 = extract<31:24>(v2939)
  t130 = extract<23:16>(v2939)
  t131 = extract<15:8>(v2939)
  t132 = extract<63:56>(v2846)
  t133 = extract<55:48>(v2846)
  t134 = extract<47:40>(v2846)
  t135 = extract<39:32>(v2846)
  t136 = extract<31:24>(v2846)
  t137 = extract<23:16>(v2846)
  t138 = extract<15:8>(v2846)
  t139 = extract<63:56>(v3595)
  t140 = extract<55:48>(v3595)
  t141 = extract<47:40>(v3595)
  t142 = extract<39:32>(v3595)
  t143 = extract<31:24>(v3595)
  t144 = extract<23:16>(v3595)
  t145 = extract<15:8>(v3595)
  t146 = extract<63:56>(v6166)
  t147 = extract<55:48>(v6166)
  t148 = extract<47:40>(v6166)
  t149 = extract<39:32>(v6166)
  t150 = extract<31:24>(v6166)
  t151 = extract<23:16>(v6166)
  t152 = extract<15:8>(v6166)
  t153 = extract<63:56>(v6732)
  t154 = extract<55:48>(v6732)
  t155 = extract<47:40>(v6732)
  t156 = extract<39:32>(v6732)
  t157 = extract<31:24>(v6732)
  t158 = extract<23:16>(v6732)
  t159 = extract<15:8>(v6732)
  t160 = extract<63:56>(v6722)
  t161 = extract<55:48>(v6722)
  t162 = extract<47:40>(v6722)
  t163 = extract<39:32>(v6722)
  t164 = extract<31:24>(v6722)
  t165 = extract<23:16>(v6722)
  t166 = extract<15:8>(v6722)
  t167 = extract<63:56>(v6688)
  t168 = extract<55:48>(v6688)
  t169 = extract<47:40>(v6688)
  t170 = extract<39:32>(v6688)
  t171 = extract<31:24>(v6688)
  t172 = extract<23:16>(v6688)
  t173 = extract<15:8>(v6688)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800c7b03: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18229a080: mov rbp, rsp
    rbp = v2770;

    // 0x18229a08a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18229a092: mov rcx, qword ptr [r12 + 8]
    rcx = v2056;

    // 0x18229a0a0: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x18229a0a9: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18229a0b5: mov rbx, qword ptr [r12 + 0x38]
    rbx = v2053;

    // 0x18229a0ba: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x18229a0bf: mov r8, r12
    r8 = v2673;

    // 0x18229a0c6: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18229a0d5: mov rdi, r11
    rdi = v2865;

    // 0x18229a0d8: sub rdi, rdx
    rdi = t1;

    // 0x18229a0ea: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x18229a0fe: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x18229a10d: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x18229a119: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x18229a125: mov r12, qword ptr [r12 + 0x188]
    r12 = v2598;

    // 0x18229a12d: mov r10, qword ptr [r8 + 0x190]
    r10 = v2652;

    // 0x18229a142: mov r8, rdx
    r8 = v2956;

    // 0x18229a15d: or rdx, r9
    rdx = v2971;

    // 0x18229a17d: mov rdi, r11
    rdi = v2865;

    // 0x18229a1a5: mov rdx, r11
    rdx = v2865;

    // 0x18229a1a8: sub rdx, rcx
    rdx = t2;

    // 0x18229a1c3: mov rdi, r11
    rdi = v2865;

    // 0x18229a1da: add rcx, rdx
    rcx = v3120;

    // 0x18229a228: mov r9, rdi
    r9 = v3218;

    // 0x18229a25b: add r8, rdx
    r8 = v3162;

    // 0x18229a2ca: sub rcx, rdx
    rcx = v3392;

    // 0x18229a2e4: add r8, rdx
    r8 = v3429;

    // 0x18229a2eb: add r8, rdi
    r8 = v3437;

    // 0x18229a2fb: mov rdx, r12
    rdx = v2952;

    // 0x18229a326: mov rcx, r11
    rcx = v2865;

    // 0x18229a330: sub rcx, rbx
    rcx = t3;

    // 0x18229a333: mov rax, rsi
    rax = v2907;

    // 0x18229a34b: sub rcx, rax
    rcx = t4;

    // 0x18229a358: add rdx, rcx
    rdx = t5;

    // 0x18229a35f: add rax, rbx
    rax = t6;

    // 0x18229a362: add rax, rdx
    rax = v3587;

    // 0x18229a379: mov rcx, r10
    rcx = v2954;

    // 0x18229a3a3: sub rdx, rdi
    rdx = v3664;

    // 0x18229a3c3: add r11, rdi
    r11 = v2865;

    // 0x18229a3c6: sub rdx, rdi
    rdx = v3699;

    // 0x18229a3cd: add r11, r9
    r11 = v3707;

    // 0x18229a3d7: sub rdx, r9
    rdx = v3715;

    // 0x18229a3f1: mov rdi, r12
    rdi = v2952;

    // 0x18229a3f4: xor rdi, rdx
    rdi = v3764;

    // 0x18229a3fb: mov rcx, rdi
    rcx = v3775;

    // 0x18229a402: mov r9, rdi
    r9 = v3775;

    // 0x18229a419: mov r11, r12
    r11 = v2952;

    // 0x18229a41c: xor r11, r10
    r11 = v3811;

    // 0x18229a423: mov rcx, r11
    rcx = v3822;

    // 0x18229a42a: mov rdi, r11
    rdi = v3822;

    // 0x18229a44c: mov r11, r12
    r11 = v2952;

    // 0x18229a44f: xor r11, r10
    r11 = v3873;

    // 0x18229a456: mov rcx, r11
    rcx = v3884;

    // 0x18229a45d: mov rbx, r11
    rbx = v3884;

    // 0x18229a495: mov r10, r12
    r10 = v2952;

    // 0x18229a498: xor r10, rdi
    r10 = v3950;

    // 0x18229a49f: mov rcx, r10
    rcx = v3961;

    // 0x18229a4a6: mov rbx, r10
    rbx = v3961;

    // 0x18229a4c7: mov r10, qword ptr [rbp - 0x78]
    r10 = v3478;

    // 0x18229a4cf: add r10, r14
    r10 = v3499;

    // 0x18229a4f1: mov rbx, r12
    rbx = v2952;

    // 0x18229a4f4: xor rbx, r11
    rbx = v4062;

    // 0x18229a4fb: mov rcx, rbx
    rcx = v4073;

    // 0x18229a502: mov r14, rbx
    r14 = v4073;

    // 0x18229a53b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2807;

    // 0x18229a53f: mov r9, r15
    r9 = v4154;

    // 0x18229a549: mov rcx, r9
    rcx = v4165;

    // 0x18229a550: mov r11, r9
    r11 = v4165;

    // 0x18229a567: mov r14, r15
    r14 = v4154;

    // 0x18229a571: mov rcx, r14
    rcx = v4212;

    // 0x18229a578: mov r9, r14
    r9 = v4212;

    // 0x18229a59a: mov rbx, r15
    rbx = v4154;

    // 0x18229a5a4: mov rcx, rbx
    rcx = v4274;

    // 0x18229a5ab: mov r14, rbx
    r14 = v4274;

    // 0x18229a5e6: mov rbx, r15
    rbx = v4154;

    // 0x18229a5f0: mov rcx, rbx
    rcx = v4357;

    // 0x18229a5f7: mov r14, rbx
    r14 = v4357;

    // 0x18229a62d: sub rbx, rdx
    rbx = v4426;

    // 0x18229a646: mov r14, r11
    r14 = v4467;

    // 0x18229a653: mov r11, r15
    r11 = v4154;

    // 0x18229a65d: mov rcx, r11
    rcx = v4482;

    // 0x18229a664: mov rax, r11
    rax = v4482;

    // 0x18229a691: add rbx, rdx
    rbx = v4413;

    // 0x18229a694: mov rcx, rax
    rcx = v4553;

    // 0x18229a697: sub rcx, rbx
    rcx = v4579;

    // 0x18229a6ab: add r15, rbx
    r15 = v4571;

    // 0x18229a6b8: mov rdi, r12
    rdi = v2952;

    // 0x18229a6bb: xor rdi, rsi
    rdi = v4611;

    // 0x18229a6c2: mov rcx, rdi
    rcx = v4622;

    // 0x18229a6c9: mov rdx, rdi
    rdx = v4622;

    // 0x18229a6dd: mov r9, r12
    r9 = v2952;

    // 0x18229a6e0: xor r9, r8
    r9 = v4651;

    // 0x18229a6e7: mov rcx, r9
    rcx = v4662;

    // 0x18229a6ee: mov r11, r9
    r11 = v4662;

    // 0x18229a720: mov r8, r12
    r8 = v2952;

    // 0x18229a723: xor r8, rdi
    r8 = v4729;

    // 0x18229a72a: mov rcx, r8
    rcx = v4740;

    // 0x18229a731: mov r9, r8
    r9 = v4740;

    // 0x18229a738: shr r9, cl
    r9 = v4755;

    // 0x18229a75b: mov r8, qword ptr [rbp - 0x18]
    r8 = v3274;

    // 0x18229a76c: sub r9, r15
    r9 = v4816;

    // 0x18229a77b: mov r11, r9
    r11 = v4839;

    // 0x18229a792: mov r8, r12
    r8 = v2952;

    // 0x18229a795: xor r8, rdi
    r8 = v4861;

    // 0x18229a79c: mov rcx, r8
    rcx = v4872;

    // 0x18229a7a3: mov r9, r8
    r9 = v4872;

    // 0x18229a7e0: xor r12, rsi
    r12 = v4953;

    // 0x18229a7e7: mov rcx, r12
    rcx = v4962;

    // 0x18229a7ee: mov r9, r12
    r9 = v4962;

    // 0x18229a802: mov rax, r9
    rax = v5002;

    // 0x18229a805: sub rax, r15
    rax = v5009;

    // 0x18229a80f: sub rax, r11
    rax = v5011;

    // 0x18229a812: mov r8, r11
    r8 = v4843;

    // 0x18229a833: mov r12, qword ptr [rbp - 0x20]
    r12 = v2807;

    // 0x18229a837: mov rsi, r12
    rsi = v5063;

    // 0x18229a841: mov rcx, rsi
    rcx = v5074;

    // 0x18229a848: mov rdx, rsi
    rdx = v5074;

    // 0x18229a852: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3357;

    // 0x18229a86d: mov rsi, r12
    rsi = v5063;

    // 0x18229a877: mov rcx, rsi
    rcx = v5136;

    // 0x18229a87e: mov r11, rsi
    r11 = v5136;

    // 0x18229a8a9: mov r13, r12
    r13 = v5063;

    // 0x18229a8b3: mov rcx, r13
    rcx = v5203;

    // 0x18229a8ba: mov rsi, r13
    rsi = v5203;

    // 0x18229a8d8: mov rax, r12
    rax = v5063;

    // 0x18229a8e2: mov rcx, rax
    rcx = v5261;

    // 0x18229a8e9: mov r13, rax
    r13 = v5261;

    // 0x18229a91a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4935;

    // 0x18229a926: add r13, r15
    r13 = v4603;

    // 0x18229a933: sub r8, r13
    r8 = v5349;

    // 0x18229a948: mov rax, qword ptr [rbp - 0x28]
    rax = v3541;

    // 0x18229a94c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2846;

    // 0x18229a953: mov rax, qword ptr [rax + rcx]
    rax = v3078;

    // 0x18229a965: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3595;

    // 0x18229a97b: mov rsi, rax
    rsi = v5410;

    // 0x18229a989: mov r10, qword ptr [rbp - 0x58]
    r10 = v4524;

    // 0x18229a997: mov rdi, r12
    rdi = v5063;

    // 0x18229a99a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2833;

    // 0x18229a9a1: sub rcx, r12
    rcx = t7;

    // 0x18229a9a4: mov r11, rsi
    r11 = v5417;

    // 0x18229a9ae: add rax, r12
    rax = v5063;

    // 0x18229a9c2: mov rcx, rdi
    rcx = v5504;

    // 0x18229a9c9: mov rbx, rdi
    rbx = v5504;

    // 0x18229a9d3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3727;

    // 0x18229a9da: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4031;

    // 0x18229a9ef: mov rdx, rbx
    rdx = v5550;

    // 0x18229a9f2: sub rdx, qword ptr [rbp - 0x88]
    rdx = v5557;

    // 0x18229a9f9: sub rdx, qword ptr [rbp - 0x90]
    rdx = v5559;

    // 0x18229aa00: sub rdx, r14
    rdx = v5567;

    // 0x18229aa03: sub rdx, r8
    rdx = v5575;

    // 0x18229aa13: add r13, qword ptr [rbp - 0x80]
    r13 = v2792;

    // 0x18229aa17: add r13, r8
    r13 = v5601;

    // 0x18229aa2f: add rdi, rsi
    rdi = v5619;

    // 0x18229aa36: mov r8, qword ptr [rbp - 0x70]
    r8 = v2673;

    // 0x18229aa41: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2913;

    // 0x18229aa48: sub rdi, r15
    rdi = v5685;

    // 0x18229aa4b: mov rax, rdi
    rax = v5687;

    // 0x18229aa4e: mov r14, qword ptr [rbp - 0x60]
    r14 = v4436;

    // 0x18229aa56: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2894;

    // 0x18229aa5d: sub rsi, r15
    rsi = v5703;

    // 0x18229aa64: sub rsi, rax
    rsi = v5705;

    // 0x18229aa67: sub rdi, rax
    rdi = v5687;

    // 0x18229aa6a: mov rax, rsi
    rax = v5715;

    // 0x18229aa71: add rdx, rax
    rdx = v5733;

    // 0x18229aa74: sub rdi, rax
    rdi = v5723;

    // 0x18229aa77: sub rsi, rax
    rsi = v5715;

    // 0x18229aa7a: mov rax, rdi
    rax = v5745;

    // 0x18229aa7d: mov r15, qword ptr [rbp - 0x50]
    r15 = v4826;

    // 0x18229aa85: add rdx, rax
    rdx = v5765;

    // 0x18229aa88: sub rsi, rax
    rsi = v5753;

    // 0x18229aa8b: sub rdi, rax
    rdi = v5745;

    // 0x18229aa8e: mov rax, rsi
    rax = v5777;

    // 0x18229aa91: mov r12, qword ptr [rbp - 0x18]
    r12 = v4935;

    // 0x18229aa99: add rdx, rax
    rdx = v5797;

    // 0x18229aa9c: sub rdi, rax
    rdi = v5785;

    // 0x18229aa9f: sub rsi, rax
    rsi = v5777;

    // 0x18229aaa2: mov r13, qword ptr [rbp - 0x98]
    r13 = v5359;

    // 0x18229aaad: add rdx, rdi
    rdx = v5827;

    // 0x18229aab0: mov rax, rsi
    rax = v5817;

    // 0x18229aab3: sub rax, rdi
    rax = v5839;

    // 0x18229aaba: add rax, rdx
    rax = v5831;

    // 0x18229aac1: mov r11, r8
    r11 = v5661;

    // 0x18229aac4: mov rax, qword ptr [rbp - 0xc8]
    rax = v3198;

    // 0x18229aace: mov r8, qword ptr [rbp - 0x30]
    r8 = v2926;

    // 0x18229aad2: sub r8, rax
    r8 = t8;

    // 0x18229aae7: sub r8, rdx
    r8 = v5886;

    // 0x18229aaea: lea rax, [r8 + rsi]
    rax = t9;

    // 0x18229aaf2: sub rcx, rdx
    rcx = v5876;

    // 0x18229aaf5: sub rcx, rax
    rcx = v5916;

    // 0x18229aafb: mov rdi, rcx
    rdi = v5932;

    // 0x18229ab02: sub r8, rax
    r8 = v5902;

    // 0x18229ab05: sub r8, rdi
    r8 = v5946;

    // 0x18229ab08: add r8, rsi
    r8 = t10;

    // 0x18229ab0b: mov rsi, r8
    rsi = v5962;

    // 0x18229ab0e: add rdx, qword ptr [rbp - 0xd0]
    rdx = v3218;

    // 0x18229ab15: add rdx, rax
    rdx = v5972;

    // 0x18229ab18: sub rcx, rdi
    rcx = v5932;

    // 0x18229ab1b: add rdx, rdi
    rdx = v5980;

    // 0x18229ab1e: mov rax, r8
    rax = v5962;

    // 0x18229ab25: mov r8, r12
    r8 = v5795;

    // 0x18229ab28: sub rcx, rax
    rcx = v5988;

    // 0x18229ab2b: sub rsi, rax
    rsi = v5970;

    // 0x18229ab2e: add rdx, rax
    rdx = v5996;

    // 0x18229ab35: mov r12, r13
    r12 = v5825;

    // 0x18229ab38: sub rsi, rcx
    rsi = v6020;

    // 0x18229ab3b: add rdx, rcx
    rdx = v6028;

    // 0x18229ab43: add rdx, rsi
    rdx = v6050;

    // 0x18229ab4d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2820;

    // 0x18229ab51: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5387;

    // 0x18229ab55: sub rdi, rcx
    rdi = t11;

    // 0x18229ab58: mov rax, rdi
    rax = v6085;

    // 0x18229ab5f: mov r15, qword ptr [rbp - 0x48]
    r15 = v2939;

    // 0x18229ab63: sub r15, rcx
    r15 = t12;

    // 0x18229ab66: add rcx, rax
    rcx = v6083;

    // 0x18229ab69: sub r15, rax
    r15 = v6101;

    // 0x18229ab6c: sub rdi, rax
    rdi = v6085;

    // 0x18229ab6f: mov rax, r15
    rax = v6117;

    // 0x18229ab76: add rcx, rax
    rcx = v6109;

    // 0x18229ab7d: sub rdi, rax
    rdi = v6125;

    // 0x18229ab80: sub r15, rax
    r15 = v6117;

    // 0x18229ab87: mov rax, qword ptr [rbp - 0x68]
    rax = v4553;

    // 0x18229ab9b: mov r11, r8
    r11 = v6010;

    // 0x18229aba5: sub rbx, rsi
    rbx = v6211;

    // 0x18229abb5: mov rdx, rax
    rdx = v6229;

    // 0x18229abd1: add r8, r13
    r8 = v6245;

    // 0x18229abd8: sub r13, r8
    r13 = v6241;

    // 0x18229abe5: add r9, r13
    r9 = v6267;

    // 0x18229abec: sub r13, r9
    r13 = v6259;

    // 0x18229abf9: add r10, r13
    r10 = v6289;

    // 0x18229abfc: mov r15, qword ptr [rbp - 0x50]
    r15 = v4826;

    // 0x18229ac04: sub r13, r10
    r13 = v6281;

    // 0x18229ac11: add rbx, r13
    rbx = v6313;

    // 0x18229ac18: sub r13, rbx
    r13 = v6305;

    // 0x18229ac25: add r14, r13
    r14 = v6335;

    // 0x18229ac28: mov rax, r12
    rax = v6040;

    // 0x18229ac2f: sub r13, r14
    r13 = v6327;

    // 0x18229ac3c: add r12, r13
    r12 = v6359;

    // 0x18229ac3f: mov r11, qword ptr [rbp - 0x10]
    r11 = v5474;

    // 0x18229ac4f: or r11, rax
    r11 = v6345;

    // 0x18229ac52: mov rax, rdi
    rax = v6158;

    // 0x18229ac59: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6139;

    // 0x18229ac5d: add rcx, rax
    rcx = v6403;

    // 0x18229ac60: mov r13, qword ptr [rbp - 0x48]
    r13 = v6166;

    // 0x18229ac64: sub r13, rax
    r13 = v6413;

    // 0x18229ac67: sub rdi, rax
    rdi = v6158;

    // 0x18229ac6a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4935;

    // 0x18229ac72: add rcx, r13
    rcx = v6405;

    // 0x18229ac75: sub rdi, r13
    rdi = v6423;

    // 0x18229ac7c: add rdi, rcx
    rdi = v6437;

    // 0x18229ac7f: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x18229ac8a: mov rax, qword ptr [rbp - 0x60]
    rax = v4436;

    // 0x18229ac8e: or rax, r15
    rax = v6299;

    // 0x18229ac91: or rax, qword ptr [rbp - 0x58]
    rax = v4524;

    // 0x18229ac95: or rax, r11
    rax = v6390;

    // 0x18229ac98: or rax, rdx
    rax = v6431;

    // 0x18229aca0: add rax, qword ptr [rbp - 0xc0]
    rax = v3499;

    // 0x18229acae: mov rax, qword ptr [rbp - 0x68]
    rax = v4553;

    // 0x18229acb6: add rax, rsi
    rax = v6533;

    // 0x18229acb9: mov rcx, rax
    rcx = v6541;

    // 0x18229acc9: add rax, qword ptr [rbp - 0x30]
    rax = v6553;

    // 0x18229ace3: add rax, qword ptr [rbp - 0xf0]
    rax = v2954;

    // 0x18229acea: add rax, r8
    rax = v6586;

    // 0x18229aced: add rax, r9
    rax = v6594;

    // 0x18229acf0: add rax, r10
    rax = v6602;

    // 0x18229acf3: add rax, rbx
    rax = v6610;

    // 0x18229acf6: add rax, r14
    rax = v6618;

    // 0x18229acf9: add rax, r12
    rax = v6626;

    // 0x18229ad0d: mov r12, r13
    r12 = v6465;

    // 0x18229ad17: pop rbp
    rbp = v2057;

    // 0x182220da8: mov rsp, r12
    rsp = v6660;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v5487;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v5853;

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
    rcx = v6062;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6457;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6512;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6742;

    // 0x18005c632: mov rsi, rdx
    rsi = v6696;

    // 0x18005c639: mov rax, rsi
    rax = v6808;

    // 0x18005c640: mov rcx, rsi
    rcx = v6808;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v6863;

    // 0x18005c697: mov rax, r11
    rax = v6893;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0xaede434f48557c4;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t13;
    *(uint8_t*)0x7fff001fee4e = t14;
    *(uint8_t*)0x7fff001fee4d = t15;
    *(uint8_t*)0x7fff001fee4c = t16;
    *(uint8_t*)0x7fff001fee4b = t17;
    *(uint8_t*)0x7fff001fee4a = t18;
    *(uint8_t*)0x7fff001fee49 = t19;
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
    *(uint8_t*)0x7fff001fee6f = t20;
    *(uint8_t*)0x7fff001fee6e = t21;
    *(uint8_t*)0x7fff001fee6d = t22;
    *(uint8_t*)0x7fff001fee6c = t23;
    *(uint8_t*)0x7fff001fee6b = t24;
    *(uint8_t*)0x7fff001fee6a = t25;
    *(uint8_t*)0x7fff001fee69 = t26;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t27;
    *(uint8_t*)0x7fff001fee76 = t28;
    *(uint8_t*)0x7fff001fee75 = t29;
    *(uint8_t*)0x7fff001fee74 = t30;
    *(uint8_t*)0x7fff001fee73 = t31;
    *(uint8_t*)0x7fff001fee72 = t32;
    *(uint8_t*)0x7fff001fee71 = t33;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t34;
    *(uint8_t*)0x7fff001fee7e = t35;
    *(uint8_t*)0x7fff001fee7d = t36;
    *(uint8_t*)0x7fff001fee7c = t37;
    *(uint8_t*)0x7fff001fee7b = t38;
    *(uint8_t*)0x7fff001fee7a = t39;
    *(uint8_t*)0x7fff001fee79 = t40;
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
    *(uint8_t*)0x7fff001fee97 = t41;
    *(uint8_t*)0x7fff001fee96 = t42;
    *(uint8_t*)0x7fff001fee95 = t43;
    *(uint8_t*)0x7fff001fee94 = t44;
    *(uint8_t*)0x7fff001fee93 = t45;
    *(uint8_t*)0x7fff001fee92 = t46;
    *(uint8_t*)0x7fff001fee91 = t47;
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
    *(uint8_t*)0x7fff001feeaf = t48;
    *(uint8_t*)0x7fff001feeae = t49;
    *(uint8_t*)0x7fff001feead = t50;
    *(uint8_t*)0x7fff001feeac = t51;
    *(uint8_t*)0x7fff001feeab = t52;
    *(uint8_t*)0x7fff001feeaa = t53;
    *(uint8_t*)0x7fff001feea9 = t54;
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
    *(uint8_t*)0x7fff001fef1f = t55;
    *(uint8_t*)0x7fff001fef1e = t56;
    *(uint8_t*)0x7fff001fef1d = t57;
    *(uint8_t*)0x7fff001fef1c = t58;
    *(uint8_t*)0x7fff001fef1b = t59;
    *(uint8_t*)0x7fff001fef1a = t60;
    *(uint8_t*)0x7fff001fef19 = t61;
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
    *(uint8_t*)0x7fff001fef5f = t62;
    *(uint8_t*)0x7fff001fef5e = t63;
    *(uint8_t*)0x7fff001fef5d = t64;
    *(uint8_t*)0x7fff001fef5c = t65;
    *(uint8_t*)0x7fff001fef5b = t66;
    *(uint8_t*)0x7fff001fef5a = t67;
    *(uint8_t*)0x7fff001fef59 = t68;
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
    *(uint8_t*)0x7fff001fef77 = t69;
    *(uint8_t*)0x7fff001fef76 = t70;
    *(uint8_t*)0x7fff001fef75 = t71;
    *(uint8_t*)0x7fff001fef74 = t72;
    *(uint8_t*)0x7fff001fef73 = t73;
    *(uint8_t*)0x7fff001fef72 = t74;
    *(uint8_t*)0x7fff001fef71 = t75;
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
    *(uint8_t*)0x7fff001fefa7 = t76;
    *(uint8_t*)0x7fff001fefa6 = t77;
    *(uint8_t*)0x7fff001fefa5 = t78;
    *(uint8_t*)0x7fff001fefa4 = t79;
    *(uint8_t*)0x7fff001fefa3 = t80;
    *(uint8_t*)0x7fff001fefa2 = t81;
    *(uint8_t*)0x7fff001fefa1 = t82;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t83;
    *(uint8_t*)0x7fff001fefae = t84;
    *(uint8_t*)0x7fff001fefad = t85;
    *(uint8_t*)0x7fff001fefac = t86;
    *(uint8_t*)0x7fff001fefab = t87;
    *(uint8_t*)0x7fff001fefaa = t88;
    *(uint8_t*)0x7fff001fefa9 = t89;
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
    *(uint8_t*)0x7fff001fee27 = t13;
    *(uint8_t*)0x7fff001fee26 = t14;
    *(uint8_t*)0x7fff001fee25 = t15;
    *(uint8_t*)0x7fff001fee24 = t16;
    *(uint8_t*)0x7fff001fee23 = t17;
    *(uint8_t*)0x7fff001fee22 = t18;
    *(uint8_t*)0x7fff001fee21 = t19;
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

    // 0x18221c5c3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c7b14: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c7b25: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18229a07f: push rbp
    *(uint8_t*)0x7fff001fee37 = t69;
    *(uint8_t*)0x7fff001fee36 = t70;
    *(uint8_t*)0x7fff001fee35 = t71;
    *(uint8_t*)0x7fff001fee34 = t72;
    *(uint8_t*)0x7fff001fee33 = t73;
    *(uint8_t*)0x7fff001fee32 = t74;
    *(uint8_t*)0x7fff001fee31 = t75;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18229a08e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x7a;
    *(uint8_t*)0x7fff001fedb6 = 0x4f;
    *(uint8_t*)0x7fff001fedb5 = 0x6c;
    *(uint8_t*)0x7fff001fedb4 = 0xe9;
    *(uint8_t*)0x7fff001fedb3 = 0x2b;
    *(uint8_t*)0x7fff001fedb2 = 0x8b;
    *(uint8_t*)0x7fff001fedb1 = 0x18;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x18229a09c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x18229a0a5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t90;
    *(uint8_t*)0x7fff001fedfe = t91;
    *(uint8_t*)0x7fff001fedfd = t92;
    *(uint8_t*)0x7fff001fedfc = t93;
    *(uint8_t*)0x7fff001fedfb = t94;
    *(uint8_t*)0x7fff001fedfa = t95;
    *(uint8_t*)0x7fff001fedf9 = t96;
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x18229a0ae: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t97;
    *(uint8_t*)0x7fff001fed5e = t98;
    *(uint8_t*)0x7fff001fed5d = t99;
    *(uint8_t*)0x7fff001fed5c = t100;
    *(uint8_t*)0x7fff001fed5b = t101;
    *(uint8_t*)0x7fff001fed5a = t102;
    *(uint8_t*)0x7fff001fed59 = t103;
    *(uint64_t*)0x7fff001fed58 = v2833;

    // 0x18229a0c2: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x18229a0e7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf1d4c1f33125b412;

    // 0x18229a0ef: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t104;
    *(uint8_t*)0x7fff001fed4e = t105;
    *(uint8_t*)0x7fff001fed4d = t106;
    *(uint8_t*)0x7fff001fed4c = t107;
    *(uint8_t*)0x7fff001fed4b = t108;
    *(uint8_t*)0x7fff001fed4a = t109;
    *(uint8_t*)0x7fff001fed49 = t110;
    *(uint64_t*)0x7fff001fed48 = v2894;

    // 0x18229a106: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t111;
    *(uint8_t*)0x7fff001fed56 = t112;
    *(uint8_t*)0x7fff001fed55 = t113;
    *(uint8_t*)0x7fff001fed54 = t114;
    *(uint8_t*)0x7fff001fed53 = t115;
    *(uint8_t*)0x7fff001fed52 = t116;
    *(uint8_t*)0x7fff001fed51 = t117;
    *(uint64_t*)0x7fff001fed50 = v2913;

    // 0x18229a115: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t118;
    *(uint8_t*)0x7fff001fee06 = t119;
    *(uint8_t*)0x7fff001fee05 = t120;
    *(uint8_t*)0x7fff001fee04 = t121;
    *(uint8_t*)0x7fff001fee03 = t122;
    *(uint8_t*)0x7fff001fee02 = t123;
    *(uint8_t*)0x7fff001fee01 = t124;
    *(uint64_t*)0x7fff001fee00 = v2926;

    // 0x18229a121: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t125;
    *(uint8_t*)0x7fff001fedee = t126;
    *(uint8_t*)0x7fff001feded = t127;
    *(uint8_t*)0x7fff001fedec = t128;
    *(uint8_t*)0x7fff001fedeb = t129;
    *(uint8_t*)0x7fff001fedea = t130;
    *(uint8_t*)0x7fff001fede9 = t131;
    *(uint64_t*)0x7fff001fede8 = v2939;

    // 0x18229a153: cmp r9, r8
    *(bytes<0>*)<sym> = v2971;

    // 0x18229a187: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x39;
    *(uint64_t*)0x18 = v3034;

    // 0x18229a1af: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7 = 0xcb;
    *(uint8_t*)0x6 = 0x93;
    *(uint8_t*)0x5 = 0xd0;
    *(uint8_t*)0x4 = 0x96;
    *(uint8_t*)0x3 = 0xb;
    *(uint8_t*)0x2 = 0xb9;
    *(uint8_t*)0x1 = 0x62;
    *(uint64_t*)0x0 = v3078;

    // 0x18229a214: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x57;
    *(uint8_t*)0x7fff001fed6e = 0xa;
    *(uint8_t*)0x7fff001fed6d = 0xdf;
    *(uint8_t*)0x7fff001fed6c = 0xa0;
    *(uint8_t*)0x7fff001fed6b = 0x7;
    *(uint8_t*)0x7fff001fed6a = 0xe6;
    *(uint8_t*)0x7fff001fed69 = 0x4b;
    *(uint64_t*)0x7fff001fed68 = v3198;

    // 0x18229a22b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x87;
    *(uint8_t*)0x7fff001fed62 = 0x35;
    *(uint8_t*)0x7fff001fed61 = 0x61;
    *(uint64_t*)0x7fff001fed60 = v3218;

    // 0x18229a240: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xc3d2c48bcb21d119;

    // 0x18229a243: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18229a254: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xc3d2c48bcb21d11a;

    // 0x18229a27f: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3274;

    // 0x18229a28d: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xa337bb6de2a61fd9;

    // 0x18229a290: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18229a2a1: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xa337bb6de2a61fda;

    // 0x18229a2a8: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3357;

    // 0x18229a2b6: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x182213e8f = 0x0;
    *(uint8_t*)0x182213e8e = 0x0;
    *(uint8_t*)0x182213e8d = 0x0;
    *(uint8_t*)0x182213e8c = 0x0;
    *(uint8_t*)0x182213e8b = 0x87;
    *(uint8_t*)0x182213e8a = 0x35;
    *(uint8_t*)0x182213e89 = 0x61;
    *(uint64_t*)0x182213e88 = v3226;

    // 0x18229a2da: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xbd;
    *(uint64_t*)0x7fff001fed40 = v2954;

    // 0x18229a30e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0xa;
    *(uint8_t*)0x7fff001fedba = 0x7b;
    *(uint8_t*)0x7fff001fedb9 = 0xdb;
    *(uint64_t*)0x7fff001fedb8 = v3478;

    // 0x18229a31f: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xf5;
    *(uint8_t*)0x7fff001fed72 = 0x84;
    *(uint8_t*)0x7fff001fed71 = 0x24;
    *(uint64_t*)0x7fff001fed70 = v3499;

    // 0x18229a329: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t132;
    *(uint8_t*)0x7fff001fed86 = t133;
    *(uint8_t*)0x7fff001fed85 = t134;
    *(uint8_t*)0x7fff001fed84 = t135;
    *(uint8_t*)0x7fff001fed83 = t136;
    *(uint8_t*)0x7fff001fed82 = t137;
    *(uint8_t*)0x7fff001fed81 = t138;
    *(uint64_t*)0x7fff001fed80 = v2846;

    // 0x18229a33a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3541;

    // 0x18229a365: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t139;
    *(uint8_t*)0x7fff001fed8e = t140;
    *(uint8_t*)0x7fff001fed8d = t141;
    *(uint8_t*)0x7fff001fed8c = t142;
    *(uint8_t*)0x7fff001fed8b = t143;
    *(uint8_t*)0x7fff001fed8a = t144;
    *(uint8_t*)0x7fff001fed89 = t145;
    *(uint64_t*)0x7fff001fed88 = v3595;

    // 0x18229a3d0: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xed;
    *(uint64_t*)0x7fff001fed78 = v3727;

    // 0x18229a4d7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4031;

    // 0x18229a520: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1ffb6fa97d663740;

    // 0x18229a52d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4134;

    // 0x18229a634: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4436;

    // 0x18229a678: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x182213e97 = 0x0;
    *(uint8_t*)0x182213e96 = 0x0;
    *(uint8_t*)0x182213e95 = 0x0;
    *(uint8_t*)0x182213e94 = 0x0;
    *(uint8_t*)0x182213e93 = 0xf5;
    *(uint8_t*)0x182213e92 = 0x84;
    *(uint8_t*)0x182213e91 = 0x24;
    *(uint64_t*)0x182213e90 = v4023;

    // 0x18229a67f: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4524;

    // 0x18229a68d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x29;
    *(uint8_t*)0x7fff001fedce = 0xec;
    *(uint8_t*)0x7fff001fedcd = 0x79;
    *(uint8_t*)0x7fff001fedcc = 0x98;
    *(uint8_t*)0x7fff001fedcb = 0xf7;
    *(uint8_t*)0x7fff001fedca = 0x75;
    *(uint8_t*)0x7fff001fedc9 = 0xb8;
    *(uint64_t*)0x7fff001fedc8 = v4553;

    // 0x18229a773: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4826;

    // 0x18229a7c1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x22f7e052c81a3333;

    // 0x18229a7d2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4935;

    // 0x18229a808: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4603;

    // 0x18229a815: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4843;

    // 0x18229a93a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5359;

    // 0x18229a957: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xcb;
    *(uint8_t*)0x7fff001fee0e = 0x93;
    *(uint8_t*)0x7fff001fee0d = 0xd0;
    *(uint8_t*)0x7fff001fee0c = 0x96;
    *(uint8_t*)0x7fff001fee0b = 0xb;
    *(uint8_t*)0x7fff001fee0a = 0xb9;
    *(uint8_t*)0x7fff001fee09 = 0x62;
    *(uint64_t*)0x7fff001fee08 = v5387;

    // 0x18229aa2b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5474;

    // 0x18229aa32: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xca;
    *(uint8_t*)0x7fff001fee16 = 0x58;
    *(uint8_t*)0x7fff001fee15 = 0xc7;
    *(uint8_t*)0x7fff001fee14 = 0xb;
    *(uint8_t*)0x7fff001fee13 = 0x11;
    *(uint8_t*)0x7fff001fee12 = 0xf7;
    *(uint8_t*)0x7fff001fee11 = 0xc;
    *(uint64_t*)0x7fff001fee10 = v5642;

    // 0x18229aa3a: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = 0xca;
    *(uint8_t*)0x7fff001fee46 = 0x58;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0xb;
    *(uint8_t*)0x7fff001fee43 = 0x11;
    *(uint8_t*)0x7fff001fee42 = 0xf7;
    *(uint8_t*)0x7fff001fee41 = 0xc;
    *(uint64_t*)0x7fff001fee40 = v5642;

    // 0x18229aa3d: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v5487;

    // 0x18229aabd: mov qword ptr [r8 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v5853;

    // 0x18229ab46: mov qword ptr [r11 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x87;
    *(uint8_t*)0x7fff001fefa2 = 0x35;
    *(uint8_t*)0x7fff001fefa1 = 0x61;
    *(uint64_t*)0x7fff001fefa0 = v6062;

    // 0x18229ab79: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xcb;
    *(uint8_t*)0x7fff001fedfe = 0x93;
    *(uint8_t*)0x7fff001fedfd = 0xd0;
    *(uint8_t*)0x7fff001fedfc = 0x96;
    *(uint8_t*)0x7fff001fedfb = 0xb;
    *(uint8_t*)0x7fff001fedfa = 0xb9;
    *(uint8_t*)0x7fff001fedf9 = 0x62;
    *(uint64_t*)0x7fff001fedf8 = v6139;

    // 0x18229ab83: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t146;
    *(uint8_t*)0x7fff001fedee = t147;
    *(uint8_t*)0x7fff001feded = t148;
    *(uint8_t*)0x7fff001fedec = t149;
    *(uint8_t*)0x7fff001fedeb = t150;
    *(uint8_t*)0x7fff001fedea = t151;
    *(uint8_t*)0x7fff001fede9 = t152;
    *(uint64_t*)0x7fff001fede8 = v6166;

    // 0x18229ac47: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6371;

    // 0x18229ac83: mov qword ptr [r13 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0xcb;
    *(uint8_t*)0x7fff001fefae = 0x93;
    *(uint8_t*)0x7fff001fefad = 0xd0;
    *(uint8_t*)0x7fff001fefac = 0x96;
    *(uint8_t*)0x7fff001fefab = 0xb;
    *(uint8_t*)0x7fff001fefaa = 0xb9;
    *(uint8_t*)0x7fff001fefa9 = 0x62;
    *(uint64_t*)0x7fff001fefa8 = v6457;

    // 0x18229aca7: mov qword ptr [r13 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xf5;
    *(uint8_t*)0x7fff001fefca = 0x84;
    *(uint8_t*)0x7fff001fefc9 = 0x24;
    *(uint64_t*)0x7fff001fefc8 = v6512;

    // 0x18229accd: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x58;
    *(uint8_t*)0x7fff001fefde = 0x1f;
    *(uint8_t*)0x7fff001fefdd = 0xa9;
    *(uint8_t*)0x7fff001fefdc = 0x3e;
    *(uint8_t*)0x7fff001fefdb = 0xa1;
    *(uint8_t*)0x7fff001fefda = 0xea;
    *(uint8_t*)0x7fff001fefd9 = 0xaa;
    *(uint64_t*)0x7fff001fefd8 = v6561;

    // 0x182220dab: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x182220db0;

    // 0x182220db8: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x182220dbd;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t153;
    *(uint8_t*)0x7fff001feff6 = t154;
    *(uint8_t*)0x7fff001feff5 = t155;
    *(uint8_t*)0x7fff001feff4 = t156;
    *(uint8_t*)0x7fff001feff3 = t157;
    *(uint8_t*)0x7fff001feff2 = t158;
    *(uint8_t*)0x7fff001feff1 = t159;
    *(uint64_t*)0x7fff001feff0 = v6732;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t160;
    *(uint8_t*)0x7fff001fefee = t161;
    *(uint8_t*)0x7fff001fefed = t162;
    *(uint8_t*)0x7fff001fefec = t163;
    *(uint8_t*)0x7fff001fefeb = t164;
    *(uint8_t*)0x7fff001fefea = t165;
    *(uint8_t*)0x7fff001fefe9 = t166;
    *(uint64_t*)0x7fff001fefe8 = v6722;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t167;
    *(uint8_t*)0x7fff001fefe6 = t168;
    *(uint8_t*)0x7fff001fefe5 = t169;
    *(uint8_t*)0x7fff001fefe4 = t170;
    *(uint8_t*)0x7fff001fefe3 = t171;
    *(uint8_t*)0x7fff001fefe2 = t172;
    *(uint8_t*)0x7fff001fefe1 = t173;
    *(uint64_t*)0x7fff001fefe0 = v6688;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6744;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x8b01c01401994205;
```
