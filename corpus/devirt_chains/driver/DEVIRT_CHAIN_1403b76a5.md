# Devirtualized pseudocode — chain driver_1403b76a5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b76a5` |
| seed | `0x31c0049bf652b4c0` |
| insns_emulated | `1918` |
| expected_insns | `1754` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1656 |
| raw mem_writes | 1885 |
| stmts after lifting | 3541 |
| constant-only writes before fold | 2834 |
| constant-only writes after fold  | 2834 |
| byte-stores coalesced | 198 |
| stmts killed by DCE | 1745 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v11136 - v11140)
    t2 = (v11156 - v11140)
    t3 = (v11236 - v11238)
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
   t88 = extract<63:56>(v3343)
   t89 = extract<55:48>(v3343)
   t90 = extract<47:40>(v3343)
   t91 = extract<39:32>(v3343)
   t92 = extract<31:24>(v3343)
   t93 = extract<23:16>(v3343)
   t94 = extract<15:8>(v3343)
   t95 = extract<63:56>(v3395)
   t96 = extract<55:48>(v3395)
   t97 = extract<47:40>(v3395)
   t98 = extract<39:32>(v3395)
   t99 = extract<31:24>(v3395)
  t100 = extract<23:16>(v3395)
  t101 = extract<15:8>(v3395)
  t102 = extract<63:56>(v3408)
  t103 = extract<55:48>(v3408)
  t104 = extract<47:40>(v3408)
  t105 = extract<39:32>(v3408)
  t106 = extract<31:24>(v3408)
  t107 = extract<23:16>(v3408)
  t108 = extract<15:8>(v3408)
  t109 = extract<63:56>(v11215)
  t110 = extract<55:48>(v11215)
  t111 = extract<47:40>(v11215)
  t112 = extract<39:32>(v11215)
  t113 = extract<31:24>(v11215)
  t114 = extract<23:16>(v11215)
  t115 = extract<15:8>(v11215)
  t116 = extract<63:56>(v12070)
  t117 = extract<55:48>(v12070)
  t118 = extract<47:40>(v12070)
  t119 = extract<39:32>(v12070)
  t120 = extract<31:24>(v12070)
  t121 = extract<23:16>(v12070)
  t122 = extract<15:8>(v12070)
  t123 = extract<63:56>(v12046)
  t124 = extract<55:48>(v12046)
  t125 = extract<47:40>(v12046)
  t126 = extract<39:32>(v12046)
  t127 = extract<31:24>(v12046)
  t128 = extract<23:16>(v12046)
  t129 = extract<15:8>(v12046)
  t130 = extract<63:56>(v12054)
  t131 = extract<55:48>(v12054)
  t132 = extract<47:40>(v12054)
  t133 = extract<39:32>(v12054)
  t134 = extract<31:24>(v12054)
  t135 = extract<23:16>(v12054)
  t136 = extract<15:8>(v12054)
  t137 = extract<63:56>(v12086)
  t138 = extract<55:48>(v12086)
  t139 = extract<47:40>(v12086)
  t140 = extract<31:24>(v12086)
  t141 = extract<23:16>(v12086)
  t142 = extract<15:8>(v12086)
  t143 = extract<63:56>(v12084)
  t144 = extract<55:48>(v12084)
  t145 = extract<47:40>(v12084)
  t146 = extract<39:32>(v12084)
  t147 = extract<31:24>(v12084)
  t148 = extract<23:16>(v12084)
  t149 = extract<15:8>(v12084)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141edea44: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cf1ace: mov rbp, rsp
    rbp = v2777;

    // 0x140cf1ad8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140cf1aec: mov r13, qword ptr [r12 + 0x19c]
    r13 = v2738;

    // 0x140cf1b41: mov rcx, rdx
    rcx = v2887;

    // 0x140cf1b5b: add r14, rdx
    r14 = v2930;

    // 0x140cf1b68: mov rsi, r11
    rsi = v2812;

    // 0x140cf1b72: mov rcx, rsi
    rcx = v2957;

    // 0x140cf1b79: mov rdi, rsi
    rdi = v2957;

    // 0x140cf1b8d: mov r9, r11
    r9 = v2812;

    // 0x140cf1b97: mov rcx, r9
    rcx = v2997;

    // 0x140cf1b9e: mov rax, r9
    rax = v2997;

    // 0x140cf1c03: mov r8, r11
    r8 = v2812;

    // 0x140cf1c14: mov rcx, r8
    rcx = v3142;

    // 0x140cf1c1b: mov r9, r8
    r9 = v3142;

    // 0x140cf1c71: mov rcx, r11
    rcx = v3257;

    // 0x140cf1c78: mov r9, r11
    r9 = v3257;

    // 0x140cf1ca1: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140cf1cac: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140cf1cc4: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140cf1cd3: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140cf1ce2: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140cf1cf1: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140cf1d3f: mov r8, rcx
    r8 = v3462;

    // 0x140cf1d66: sub rdx, rax
    rdx = v3511;

    // 0x140cf1d69: add rax, rsi
    rax = v3046;

    // 0x140cf1d6c: or r15, rdi
    r15 = v2842;

    // 0x140cf1d6f: imul rdx, r15
    rdx = v3519;

    // 0x140cf1d94: mov r14, r13
    r14 = v2814;

    // 0x140cf1daf: mov r13, r10
    r13 = v3509;

    // 0x140cf1db5: sub rcx, rdx
    rcx = v3598;

    // 0x140cf1db8: add rdx, rax
    rdx = v3573;

    // 0x140cf1dbb: imul rcx, r15
    rcx = v3606;

    // 0x140cf1df4: mov rdi, r9
    rdi = v3469;

    // 0x140cf1dfb: mov r9, r8
    r9 = v3477;

    // 0x140cf1e01: sub rcx, rdx
    rcx = v3678;

    // 0x140cf1e04: add rdx, rax
    rdx = v3651;

    // 0x140cf1e07: imul rcx, r15
    rcx = v3686;

    // 0x140cf1e41: sub rcx, rdx
    rcx = v3743;

    // 0x140cf1e44: add rdx, rax
    rdx = v3720;

    // 0x140cf1e47: imul rcx, r15
    rcx = v3751;

    // 0x140cf1e4b: mov rbx, r15
    rbx = v3535;

    // 0x140cf1e87: sub rcx, rdx
    rcx = v3821;

    // 0x140cf1e8a: add rdx, rax
    rdx = v3798;

    // 0x140cf1e8d: imul rcx, r15
    rcx = v3829;

    // 0x140cf1ec3: mov r11, rdi
    r11 = v3670;

    // 0x140cf1ecd: sub rcx, rdx
    rcx = v3899;

    // 0x140cf1ed0: add rdx, rax
    rdx = v3874;

    // 0x140cf1ed3: imul rcx, r15
    rcx = v3907;

    // 0x140cf1f0f: mov r15, qword ptr [rbp - 8]
    r15 = v2799;

    // 0x140cf1f19: mov rsi, rdx
    rsi = v3981;

    // 0x140cf1f45: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2887;

    // 0x140cf1f4c: sub rax, rcx
    rax = v4037;

    // 0x140cf1f4f: imul rax, rbx
    rax = v4045;

    // 0x140cf1f53: add rcx, rsi
    rcx = v3989;

    // 0x140cf1f7c: mov rcx, r9
    rcx = v3676;

    // 0x140cf1f8a: mov r9, rdi
    r9 = v4035;

    // 0x140cf1f8d: sub rax, rdx
    rax = v4125;

    // 0x140cf1f93: add r8, rdx
    r8 = v4143;

    // 0x140cf1f9a: imul rax, rbx
    rax = v4135;

    // 0x140cf1fc6: sub rax, rsi
    rax = v4207;

    // 0x140cf1fcc: add rdi, rsi
    rdi = v4223;

    // 0x140cf1fcf: imul rax, rbx
    rax = v4215;

    // 0x140cf1fd6: mov r11, r10
    r11 = v3716;

    // 0x140cf1fdc: mov r10, qword ptr [rbp - 0x90]
    r10 = v3636;

    // 0x140cf1ff1: mov r13, r10
    r13 = v4255;

    // 0x140cf20d7: mov r10, qword ptr [rbp - 0x78]
    r10 = v4021;

    // 0x140cf20e4: mov r8, qword ptr [rbp - 0x30]
    r8 = v2887;

    // 0x140cf20eb: sub rcx, rdx
    rcx = v4597;

    // 0x140cf20f2: add rax, rdx
    rax = v4613;

    // 0x140cf20f5: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4605;

    // 0x140cf2100: mov r11, r14
    r11 = v3571;

    // 0x140cf2116: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3981;

    // 0x140cf2123: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3783;

    // 0x140cf212d: mov rbx, rdi
    rbx = v4680;

    // 0x140cf21e0: mov r10, qword ptr [rbp - 0x38]
    r10 = v3676;

    // 0x140cf21eb: sub rcx, rdx
    rcx = v4980;

    // 0x140cf21ee: mov r11, qword ptr [rbp - 8]
    r11 = v2799;

    // 0x140cf21f5: add rax, rdx
    rax = v4998;

    // 0x140cf21f8: mov r14, qword ptr [rbp - 0x10]
    r14 = v3771;

    // 0x140cf21fc: imul rcx, r14
    rcx = v4988;

    // 0x140cf2203: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3859;

    // 0x140cf2209: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3556;

    // 0x140cf2216: mov r8, rcx
    r8 = v5032;

    // 0x140cf2224: mov r12, rsi
    r12 = v5028;

    // 0x140cf22c0: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3571;

    // 0x140cf22d7: mov r12, qword ptr [rbp - 0x78]
    r12 = v4021;

    // 0x140cf22e7: sub rax, rcx
    rax = v5321;

    // 0x140cf22ea: imul rax, r14
    rax = v5333;

    // 0x140cf22f1: mov r13, r11
    r13 = v4996;

    // 0x140cf22f4: add rdx, rcx
    rdx = v5345;

    // 0x140cf22fe: mov r8, qword ptr [rbp - 0x18]
    r8 = v3937;

    // 0x140cf235d: mov r14, r9
    r14 = v5532;

    // 0x140cf236d: mov r8, r12
    r8 = v5317;

    // 0x140cf237d: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2812;

    // 0x140cf2384: mov r11, rbx
    r11 = v5563;

    // 0x140cf238e: mov rcx, r11
    rcx = v5574;

    // 0x140cf2395: mov rsi, r11
    rsi = v5574;

    // 0x140cf23bd: mov r10, rbx
    r10 = v5563;

    // 0x140cf23c0: mov rdx, rbx
    rdx = v5563;

    // 0x140cf23ca: mov rcx, r10
    rcx = v5637;

    // 0x140cf23d1: mov r11, r10
    r11 = v5637;

    // 0x140cf240c: mov r8, rdx
    r8 = v5628;

    // 0x140cf2416: mov rcx, r8
    rcx = v5732;

    // 0x140cf241d: mov r10, r8
    r10 = v5732;

    // 0x140cf245a: mov r8, rdx
    r8 = v5628;

    // 0x140cf2464: mov rcx, r8
    rcx = v5834;

    // 0x140cf246b: mov r10, r8
    r10 = v5834;

    // 0x140cf249b: mov rsi, r13
    rsi = v5353;

    // 0x140cf249e: mov rcx, r13
    rcx = v5353;

    // 0x140cf24c4: mov r11, rax
    r11 = v5943;

    // 0x140cf24ce: add r13, r9
    r13 = v5933;

    // 0x140cf24de: mov r9, r12
    r9 = v5317;

    // 0x140cf24e1: mov rax, r12
    rax = v5317;

    // 0x140cf2501: mov r14, rdi
    r14 = v5298;

    // 0x140cf2519: add rax, r8
    rax = v6027;

    // 0x140cf2540: add rcx, r8
    rcx = v6078;

    // 0x140cf2543: mov rdi, qword ptr [rbp - 0x178]
    rdi = v2872;

    // 0x140cf254e: sub rcx, rax
    rcx = v6086;

    // 0x140cf2561: add rdx, rax
    rdx = v6118;

    // 0x140cf2564: mov r15, qword ptr [rbp - 0x168]
    r15 = v3496;

    // 0x140cf256f: add rdx, r8
    rdx = v6126;

    // 0x140cf2593: mov r10, qword ptr [rbp - 0x190]
    r10 = v3369;

    // 0x140cf25c1: sub rcx, r8
    rcx = v6218;

    // 0x140cf25d4: add rax, r8
    rax = v6244;

    // 0x140cf25e4: mov rdx, rcx
    rdx = v6262;

    // 0x140cf25f1: mov r11, qword ptr [rbp - 0x180]
    r11 = v3356;

    // 0x140cf25f8: mov r10, r11
    r10 = v6274;

    // 0x140cf2602: mov rcx, r10
    rcx = v6285;

    // 0x140cf2609: mov r8, r10
    r8 = v6285;

    // 0x140cf2617: add rdx, r9
    rdx = v6270;

    // 0x140cf2632: mov r9, r11
    r9 = v6274;

    // 0x140cf2635: mov r12, r11
    r12 = v6274;

    // 0x140cf263f: mov rcx, r9
    rcx = v6361;

    // 0x140cf2646: mov rdx, r9
    rdx = v6361;

    // 0x140cf2661: mov rcx, r11
    rcx = v6399;

    // 0x140cf2668: mov rbx, r11
    rbx = v6399;

    // 0x140cf269a: mov r10, r12
    r10 = v6352;

    // 0x140cf26a4: mov rcx, r10
    rcx = v6477;

    // 0x140cf26ab: mov r11, r10
    r11 = v6477;

    // 0x140cf2700: mov r10, r12
    r10 = v6352;

    // 0x140cf270a: mov rcx, r10
    rcx = v6603;

    // 0x140cf2711: mov r11, r10
    r11 = v6603;

    // 0x140cf273c: mov rdx, rcx
    rdx = v6664;

    // 0x140cf2750: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3937;

    // 0x140cf2754: mov r8, rsi
    r8 = v6686;

    // 0x140cf2757: xor r8, r9
    r8 = v6684;

    // 0x140cf275e: mov rcx, r8
    rcx = v6697;

    // 0x140cf2765: mov r12, r8
    r12 = v6697;

    // 0x140cf277c: mov r11, rsi
    r11 = v6686;

    // 0x140cf277f: xor r11, r10
    r11 = v6733;

    // 0x140cf2786: mov rcx, r11
    rcx = v6744;

    // 0x140cf278d: mov r8, r11
    r8 = v6744;

    // 0x140cf27a8: mov rdx, r14
    rdx = v6015;

    // 0x140cf27b7: sub r9, rax
    r9 = v6803;

    // 0x140cf27e4: mov r11, rsi
    r11 = v6686;

    // 0x140cf27e7: xor r11, r10
    r11 = v6856;

    // 0x140cf27ee: mov rcx, r11
    rcx = v6867;

    // 0x140cf27f5: mov r14, r11
    r14 = v6867;

    // 0x140cf2829: mov r14, rsi
    r14 = v6686;

    // 0x140cf282c: xor r14, r11
    r14 = v6940;

    // 0x140cf2833: mov rcx, r14
    rcx = v6951;

    // 0x140cf283a: mov r12, r14
    r12 = v6951;

    // 0x140cf2868: mov r14, rcx
    r14 = v7019;

    // 0x140cf287c: mov r11, rsi
    r11 = v6686;

    // 0x140cf287f: xor r11, r10
    r11 = v7039;

    // 0x140cf2886: mov rcx, r11
    rcx = v7050;

    // 0x140cf288d: mov rbx, r11
    rbx = v7050;

    // 0x140cf28a1: add r9, rax
    r9 = v6788;

    // 0x140cf28a4: sub rbx, r9
    rbx = v7090;

    // 0x140cf28be: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2812;

    // 0x140cf28cc: mov rcx, r10
    rcx = v7134;

    // 0x140cf28d3: mov r11, r10
    r11 = v7134;

    // 0x140cf28f6: add r8, r9
    r8 = v7097;

    // 0x140cf28f9: mov rax, r11
    rax = v7174;

    // 0x140cf28fc: sub rax, r8
    rax = v7204;

    // 0x140cf2916: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3382;

    // 0x140cf291d: mov r10, rsi
    r10 = v7226;

    // 0x140cf2920: xor r10, rax
    r10 = v7224;

    // 0x140cf2927: mov rcx, r10
    rcx = v7237;

    // 0x140cf292e: mov r14, r10
    r14 = v7237;

    // 0x140cf2942: mov rbx, rsi
    rbx = v7226;

    // 0x140cf2945: xor rbx, r11
    rbx = v7266;

    // 0x140cf294c: mov rcx, rbx
    rcx = v7277;

    // 0x140cf2953: mov r13, rbx
    r13 = v7277;

    // 0x140cf296b: mov rax, qword ptr [rbp - 0x38]
    rax = v3676;

    // 0x140cf298c: sub rbx, rax
    rbx = v7363;

    // 0x140cf29ad: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5449;

    // 0x140cf29b4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5677;

    // 0x140cf29d0: mov r11, rsi
    r11 = v7226;

    // 0x140cf29d3: xor r11, r10
    r11 = v7422;

    // 0x140cf29da: mov rcx, r11
    rcx = v7433;

    // 0x140cf29e1: mov r13, r11
    r13 = v7433;

    // 0x140cf29f5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5363;

    // 0x140cf2a23: mov r10, rsi
    r10 = v7226;

    // 0x140cf2a26: xor r10, rdx
    r10 = v7510;

    // 0x140cf2a2d: mov rcx, r10
    rcx = v7521;

    // 0x140cf2a34: mov r11, r10
    r11 = v7521;

    // 0x140cf2a5f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6533;

    // 0x140cf2a77: mov r11, rcx
    r11 = v7602;

    // 0x140cf2a84: xor rsi, r12
    rsi = v7611;

    // 0x140cf2a8b: mov rcx, rsi
    rcx = v7620;

    // 0x140cf2a92: mov r10, rsi
    r10 = v7620;

    // 0x140cf2aad: mov rcx, r10
    rcx = v7660;

    // 0x140cf2ab0: sub rcx, r8
    rcx = v7678;

    // 0x140cf2ab3: sub rcx, r9
    rcx = v7680;

    // 0x140cf2ab6: sub rcx, rbx
    rcx = v7688;

    // 0x140cf2ad0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2812;

    // 0x140cf2ade: mov rcx, r10
    rcx = v7725;

    // 0x140cf2ae5: mov r14, r10
    r14 = v7725;

    // 0x140cf2b01: mov rcx, r14
    rcx = v7765;

    // 0x140cf2b04: sub rcx, r8
    rcx = v7783;

    // 0x140cf2b07: sub rcx, r9
    rcx = v7785;

    // 0x140cf2b15: sub rcx, rbx
    rcx = v7793;

    // 0x140cf2b18: sub rcx, rsi
    rcx = v7816;

    // 0x140cf2b28: add rax, qword ptr [rbp - 0x1a0]
    rax = v3330;

    // 0x140cf2b2f: add rax, rbx
    rax = v7842;

    // 0x140cf2b32: add rax, rsi
    rax = v7850;

    // 0x140cf2b42: mov rax, qword ptr [rbp - 0x110]
    rax = v5943;

    // 0x140cf2b50: mov r8, rax
    r8 = v7878;

    // 0x140cf2b5a: add rcx, rdi
    rcx = v7868;

    // 0x140cf2b64: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3343;

    // 0x140cf2b6b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3423;

    // 0x140cf2b72: sub rsi, rcx
    rsi = v7921;

    // 0x140cf2b75: mov rax, qword ptr [rbp - 0x188]
    rax = v6664;

    // 0x140cf2b7c: or rax, qword ptr [rbp - 0x30]
    rax = v6813;

    // 0x140cf2b80: or rax, qword ptr [rbp - 0x38]
    rax = v7330;

    // 0x140cf2b84: or rax, qword ptr [rbp - 0x108]
    rax = v7019;

    // 0x140cf2b8f: sub rdx, rcx
    rdx = v7589;

    // 0x140cf2b92: add rcx, rax
    rcx = v7956;

    // 0x140cf2b95: sub rdx, rax
    rdx = v7960;

    // 0x140cf2b98: sub rsi, rax
    rsi = v7925;

    // 0x140cf2b9b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7373;

    // 0x140cf2ba3: add rcx, rdx
    rcx = v7994;

    // 0x140cf2ba6: mov rax, rsi
    rax = v7984;

    // 0x140cf2ba9: sub rax, rdx
    rax = v8006;

    // 0x140cf2bac: or r8, r11
    r8 = v7609;

    // 0x140cf2bba: add rax, rcx
    rax = v7998;

    // 0x140cf2bc4: mov rax, qword ptr [rbp - 0xa0]
    rax = v3224;

    // 0x140cf2bcf: or rax, qword ptr [rbp - 0xa8]
    rax = v8059;

    // 0x140cf2bda: mov rcx, r8
    rcx = v8016;

    // 0x140cf2bdd: or rcx, rdi
    rcx = v7992;

    // 0x140cf2be7: or rax, rcx
    rax = v8073;

    // 0x140cf2bea: mov rcx, rax
    rcx = v8100;

    // 0x140cf2bf7: imul rax, rcx
    rax = v8109;

    // 0x140cf2c08: imul rcx, qword ptr [rbp - 8]
    rcx = v2799;

    // 0x140cf2c14: mov rax, qword ptr [rbp - 0x50]
    rax = v3783;

    // 0x140cf2c1a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3556;

    // 0x140cf2c2d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3937;

    // 0x140cf2c38: mov r14, rsi
    r14 = v8144;

    // 0x140cf2c3e: mov r9, qword ptr [rbp - 0x70]
    r9 = v3859;

    // 0x140cf2c4c: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4264;

    // 0x140cf2c76: mov r15, r9
    r15 = v8184;

    // 0x140cf2c84: mov rax, qword ptr [rbp - 0x80]
    rax = v4251;

    // 0x140cf2caf: mov rax, qword ptr [rbp - 0x90]
    rax = v3636;

    // 0x140cf2cba: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4680;

    // 0x140cf2cf2: mov r9, r14
    r9 = v8180;

    // 0x140cf2cff: mov r10, r15
    r10 = v8278;

    // 0x140cf2d0d: mov r11, qword ptr [rbp - 8]
    r11 = v8258;

    // 0x140cf2d1b: mov r11, qword ptr [rbp - 0x40]
    r11 = v8333;

    // 0x140cf2d2c: mov r11, qword ptr [rbp - 0x48]
    r11 = v8384;

    // 0x140cf2d64: mov r12, qword ptr [rbp - 0x80]
    r12 = v4251;

    // 0x140cf2d73: mov rax, qword ptr [rbp - 0x50]
    rax = v3783;

    // 0x140cf2d96: mov r10, qword ptr [rbp - 0x18]
    r10 = v3937;

    // 0x140cf2db3: mov rax, qword ptr [rbp - 0x90]
    rax = v3636;

    // 0x140cf2dc4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8146;

    // 0x140cf2e02: mov rax, qword ptr [rbp - 0x58]
    rax = v4680;

    // 0x140cf2e54: mov r12, r8
    r12 = v9091;

    // 0x140cf2e69: mov r8, qword ptr [rbp - 8]
    r8 = v8554;

    // 0x140cf2e76: mov r9, qword ptr [rbp - 0x40]
    r9 = v8586;

    // 0x140cf2e96: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3859;

    // 0x140cf2eaf: mov rcx, r12
    rcx = v9098;

    // 0x140cf2eed: mov r10, qword ptr [rbp - 0x48]
    r10 = v8618;

    // 0x140cf2f0d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4251;

    // 0x140cf2f32: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9178;

    // 0x140cf2f46: mov rdi, r14
    rdi = v9457;

    // 0x140cf2f60: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8664;

    // 0x140cf2f7b: mov r9, qword ptr [rbp - 0x90]
    r9 = v3636;

    // 0x140cf2f8a: mov rax, qword ptr [rbp - 0xe0]
    rax = v8852;

    // 0x140cf2fa3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v9098;

    // 0x140cf2fb4: mov r13, rcx
    r13 = v9436;

    // 0x140cf2fbc: mov r8, rdi
    r8 = v9464;

    // 0x140cf2fc6: mov r12, qword ptr [rbp - 0x98]
    r12 = v9360;

    // 0x140cf301b: mov r14, qword ptr [rbp - 0xf8]
    r14 = v9276;

    // 0x140cf3081: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4680;

    // 0x140cf3088: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8664;

    // 0x140cf30df: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v8710;

    // 0x140cf310a: mov rcx, rsi
    rcx = v10127;

    // 0x140cf3127: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3382;

    // 0x140cf3131: or r8, rax
    r8 = v10205;

    // 0x140cf3142: sub rdx, rcx
    rdx = v10232;

    // 0x140cf3161: mov r8, qword ptr [rbp - 0x50]
    r8 = v8750;

    // 0x140cf31ab: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8872;

    // 0x140cf31d5: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v9255;

    // 0x140cf320a: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v8730;

    // 0x140cf3248: mov r8, qword ptr [rbp - 0x18]
    r8 = v9178;

    // 0x140cf3267: mov r15, qword ptr [rbp - 0xe0]
    r15 = v8852;

    // 0x140cf3293: mov r12, qword ptr [rbp - 0x200]
    r12 = v6140;

    // 0x140cf329a: mov r15, qword ptr [rbp - 0x1f8]
    r15 = v6318;

    // 0x140cf32b1: mov r15, qword ptr [rbp - 0x98]
    r15 = v9360;

    // 0x140cf335f: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x140cf3366: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7902;

    // 0x140cf3371: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8038;

    // 0x140cf3380: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v8125;

    // 0x140cf339a: mov r9, qword ptr [rbp - 0x118]
    r9 = v3382;

    // 0x140cf33a5: sub rax, rcx
    rax = v10205;

    // 0x140cf33a8: add rax, rsi
    rax = v10977;

    // 0x140cf33ab: mov r14, qword ptr [rbp - 0x108]
    r14 = v7019;

    // 0x140cf33c4: add rdx, rax
    rdx = v10995;

    // 0x140cf33c7: sub rsi, rdx
    rsi = v11001;

    // 0x140cf33cd: mov rdi, rdx
    rdi = v11021;

    // 0x140cf33d0: sub rdi, r9
    rdi = v11029;

    // 0x140cf33d3: mov r9, qword ptr [rbp - 0x38]
    r9 = v7330;

    // 0x140cf33db: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2812;

    // 0x140cf33e2: add rdi, r11
    rdi = v11045;

    // 0x140cf33e5: sub rdi, rsi
    rdi = v11047;

    // 0x140cf33ed: sub rdx, rsi
    rdx = v11021;

    // 0x140cf33f0: sub rdx, rdi
    rdx = v11067;

    // 0x140cf33fb: add rax, rcx
    rax = v10975;

    // 0x140cf33fe: add rax, rsi
    rax = v11041;

    // 0x140cf3401: add rax, rdi
    rax = v11063;

    // 0x140cf3404: add rax, rdx
    rax = v11083;

    // 0x140cf3407: mov rsi, r12
    rsi = v10907;

    // 0x140cf341c: mov r12, r11
    r12 = v11045;

    // 0x140cf3423: mov rdx, qword ptr [rbp - 0x218]
    rdx = v3395;

    // 0x140cf342a: sub rax, rdx
    rax = t1;

    // 0x140cf342d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6813;

    // 0x140cf3435: mov rcx, r11
    rcx = v11045;

    // 0x140cf3438: sub rcx, rdx
    rcx = t2;

    // 0x140cf343b: sub rcx, rax
    rcx = v11158;

    // 0x140cf3442: add rcx, rax
    rcx = v11152;

    // 0x140cf3445: add rdx, rcx
    rdx = v11140;

    // 0x140cf3448: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v8082;

    // 0x140cf344f: or rbx, r9
    rbx = v11039;

    // 0x140cf3459: add rcx, rdx
    rcx = v11186;

    // 0x140cf3463: mov r15, rsi
    r15 = v11119;

    // 0x140cf3466: mov r10, qword ptr [rbp - 0x220]
    r10 = v3408;

    // 0x140cf346d: mov r9, qword ptr [rbp - 0x180]
    r9 = v3356;

    // 0x140cf3474: sub r10, r9
    r10 = t3;

    // 0x140cf3481: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6664;

    // 0x140cf349e: add r9, rdx
    r9 = v11238;

    // 0x140cf34bc: mov r11, qword ptr [rbp - 0x170]
    r11 = v3571;

    // 0x140cf34c9: sub rdi, rsi
    rdi = v11299;

    // 0x140cf34d9: add r9, rsi
    r9 = v11266;

    // 0x140cf34dc: add rsi, rdx
    rsi = v11262;

    // 0x140cf34df: mov rdx, r10
    rdx = v11240;

    // 0x140cf34e2: sub rdx, rsi
    rdx = v11341;

    // 0x140cf34e9: add r9, r8
    r9 = v11325;

    // 0x140cf34ec: sub rdx, r8
    rdx = v11343;

    // 0x140cf34f3: add rdx, r9
    rdx = v11355;

    // 0x140cf3507: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v3330;

    // 0x140cf3518: mov rdx, qword ptr [rbp - 0x178]
    rdx = v2872;

    // 0x140cf35ad: mov r10, r12
    r10 = v11572;

    // 0x140cf35b0: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v7609;

    // 0x140cf35c8: mov r9, qword ptr [rbp - 0x198]
    r9 = v2673;

    // 0x140cf361e: mov r10, r12
    r10 = v11590;

    // 0x140cf362d: mov r12, r9
    r12 = v11624;

    // 0x140cf364c: add rdx, rcx
    rdx = v11810;

    // 0x140cf3654: sub rcx, rdx
    rcx = v11258;

    // 0x140cf3661: add rsi, rcx
    rsi = v11832;

    // 0x140cf366c: sub rcx, rsi
    rcx = v11824;

    // 0x140cf3679: add rdi, rcx
    rdi = v11854;

    // 0x140cf3681: sub rcx, rdi
    rcx = v11846;

    // 0x140cf368e: add r8, rcx
    r8 = v11876;

    // 0x140cf3696: sub rcx, r8
    rcx = v11868;

    // 0x140cf36a3: add r9, rcx
    r9 = v11898;

    // 0x140cf36aa: sub rcx, r9
    rcx = v11890;

    // 0x140cf36b7: add r10, rcx
    r10 = v11920;

    // 0x140cf36c2: add rax, qword ptr [rbp - 0x190]
    rax = v3369;

    // 0x140cf36c9: add rax, rdx
    rax = v11934;

    // 0x140cf36cc: add rax, rsi
    rax = v11942;

    // 0x140cf36cf: add rax, rdi
    rax = v11950;

    // 0x140cf36d2: add rax, r8
    rax = v11958;

    // 0x140cf36d5: add rax, r9
    rax = v11966;

    // 0x140cf36d8: add rax, r10
    rax = v11974;

    // 0x140cf36f6: pop rbp
    rbp = v2057;

    // 0x1403fd684: mov rsp, r12
    rsp = v11787;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10922;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v11111;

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
    rbx = v11215;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11375;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v12034;

    // 0x1401b0df3: mov r8, rcx
    r8 = v12034;

    // 0x1401b0dfa: mov r14, r8
    r14 = v12186;

    // 0x1401b0e01: mov rcx, r8
    rcx = v12186;

    // 0x1401b0e08: mov r15, r14
    r15 = v12192;

    // 0x1401b0e17: xor r15, r8
    r15 = v12210;

    // 0x1401b0e1e: xor r15, rsi
    r15 = v12232;

    // 0x1401b0e24: xor r14, r8
    r14 = v12243;

    // 0x1401b0e2b: xor r14, rsi
    r14 = v12257;

    // 0x1401b0e46: xor rax, rcx
    rax = v12274;

    // 0x1401b0e51: sub r8, rcx
    r8 = v12285;

    // 0x1401b0e89: xor r8, rcx
    r8 = v12339;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = 0x512e1824a0d246;

    // 0x1401b0ec8: xor r8, rcx
    r8 = v12391;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v12393;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v12381;

    // 0x14027c200: mov rax, rcx
    rax = v12408;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0xb05aba12049f1208;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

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
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b76bc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141edea55: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141edea72: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2738;

    // 0x140cf1acd: push rbp
    *(uint8_t*)0x7fff001fee37 = t60;
    *(uint8_t*)0x7fff001fee36 = t61;
    *(uint8_t*)0x7fff001fee35 = t62;
    *(uint8_t*)0x7fff001fee34 = t63;
    *(uint8_t*)0x7fff001fee33 = t64;
    *(uint8_t*)0x7fff001fee32 = t65;
    *(uint8_t*)0x7fff001fee31 = t66;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cf1ae0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2799;

    // 0x140cf1b0e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeee692f1ea829251;

    // 0x140cf1b15: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2842;

    // 0x140cf1b25: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeee692f1ea829252;

    // 0x140cf1b2c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2872;

    // 0x140cf1b3d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2887;

    // 0x140cf1be2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd16ce8925fc1700a;

    // 0x140cf1be9: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3098;

    // 0x140cf1bf3: mov dword ptr [rbp - 0x158], ebx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x140cf1c06: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x92;
    *(uint8_t*)0x7fff001fed42 = 0x54;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v2812;

    // 0x140cf1c2f: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3053;

    // 0x140cf1c45: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe9a0cf67ae38b7ab;

    // 0x140cf1c4c: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3224;

    // 0x140cf1c5a: mov dword ptr [rbp - 0x15c], edi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x140cf1c9e: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xbe52c61ac8288c5d;

    // 0x140cf1ca5: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xcc;
    *(uint8_t*)0x7fff001fec96 = 0xf4;
    *(uint8_t*)0x7fff001fec95 = 0x8b;
    *(uint8_t*)0x7fff001fec94 = 0xec;
    *(uint8_t*)0x7fff001fec93 = 0xd2;
    *(uint8_t*)0x7fff001fec92 = 0x6a;
    *(uint8_t*)0x7fff001fec91 = 0xba;
    *(uint64_t*)0x7fff001fec90 = v3330;

    // 0x140cf1cb1: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t88;
    *(uint8_t*)0x7fff001fed16 = t89;
    *(uint8_t*)0x7fff001fed15 = t90;
    *(uint8_t*)0x7fff001fed14 = t91;
    *(uint8_t*)0x7fff001fed13 = t92;
    *(uint8_t*)0x7fff001fed12 = t93;
    *(uint8_t*)0x7fff001fed11 = t94;
    *(uint64_t*)0x7fff001fed10 = v3343;

    // 0x140cf1cbd: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3356;

    // 0x140cf1ccc: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3d;
    *(uint64_t*)0x7fff001feca0 = v3369;

    // 0x140cf1cdb: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3382;

    // 0x140cf1cea: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = t95;
    *(uint8_t*)0x7fff001fec1e = t96;
    *(uint8_t*)0x7fff001fec1d = t97;
    *(uint8_t*)0x7fff001fec1c = t98;
    *(uint8_t*)0x7fff001fec1b = t99;
    *(uint8_t*)0x7fff001fec1a = t100;
    *(uint8_t*)0x7fff001fec19 = t101;
    *(uint64_t*)0x7fff001fec18 = v3395;

    // 0x140cf1cf9: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = t102;
    *(uint8_t*)0x7fff001fec16 = t103;
    *(uint8_t*)0x7fff001fec15 = t104;
    *(uint8_t*)0x7fff001fec14 = t105;
    *(uint8_t*)0x7fff001fec13 = t106;
    *(uint8_t*)0x7fff001fec12 = t107;
    *(uint8_t*)0x7fff001fec11 = t108;
    *(uint64_t*)0x7fff001fec10 = v3408;

    // 0x140cf1d0e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3423;

    // 0x140cf1d19: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3436;

    // 0x140cf1d25: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x140cf1d4e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6f648fdd710e0598;

    // 0x140cf1d55: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3496;

    // 0x140cf1d83: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3556;

    // 0x140cf1dcf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3636;

    // 0x140cf1e5e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3783;

    // 0x140cf1ea1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3859;

    // 0x140cf1ee7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3937;

    // 0x140cf1f1c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3981;

    // 0x140cf1f56: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed0f = 0x92;
    *(uint8_t*)0x7fff001fed0e = 0xa3;
    *(uint8_t*)0x7fff001fed0d = 0xe2;
    *(uint8_t*)0x7fff001fed0c = 0x51;
    *(uint64_t*)0x7fff001fed08 = v4013;

    // 0x140cf1f78: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4021;

    // 0x140cf1f7f: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3676;

    // 0x140cf1f96: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3771;

    // 0x140cf1fea: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4264;

    // 0x140cf2013: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4251;

    // 0x140cf202f: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x140cf2054: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf205b: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2083: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2098: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xc3ec3;

    // 0x140cf2103: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x46;
    *(uint8_t*)0x7fff001fecc6 = 0xa8;
    *(uint8_t*)0x7fff001fecc5 = 0x3b;
    *(uint8_t*)0x7fff001fecc4 = 0x40;
    *(uint8_t*)0x7fff001fecc3 = 0x84;
    *(uint8_t*)0x7fff001fecc2 = 0x59;
    *(uint8_t*)0x7fff001fecc1 = 0xea;
    *(uint64_t*)0x7fff001fecc0 = v3571;

    // 0x140cf2130: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4680;

    // 0x140cf2174: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf217b: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0xfa8aa;

    // 0x140cf2198: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xaeffc;

    // 0x140cf219e: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xfff2df17;

    // 0x140cf225e: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2265: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2287: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2292: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf22fa: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xbb;
    *(uint8_t*)0x7fff001fee26 = 0x3e;
    *(uint8_t*)0x7fff001fee25 = 0xba;
    *(uint8_t*)0x7fff001fee24 = 0x55;
    *(uint64_t*)0x7fff001fee20 = v5363;

    // 0x140cf2330: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v5449;

    // 0x140cf234c: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2353: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x2b067;

    // 0x140cf23e6: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5677;

    // 0x140cf23fc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x73200e1002c364f5;

    // 0x140cf2431: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x70;
    *(uint8_t*)0x7fff001fedce = 0x7a;
    *(uint8_t*)0x7fff001fedcd = 0xaf;
    *(uint8_t*)0x7fff001fedcc = 0x25;
    *(uint64_t*)0x7fff001fedc8 = v5673;

    // 0x140cf2441: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x35814f033977f6a9;

    // 0x140cf244a: mov dword ptr [rbp - 0x150], ebx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140cf248b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x701f115738f63a40;

    // 0x140cf2495: mov dword ptr [rbp - 0x14c], esi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x140cf24c7: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5943;

    // 0x140cf2572: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x92;
    *(uint8_t*)0x7fff001fec36 = 0x75;
    *(uint8_t*)0x7fff001fec35 = 0x24;
    *(uint8_t*)0x7fff001fec34 = 0x95;
    *(uint8_t*)0x7fff001fec33 = 0x9c;
    *(uint8_t*)0x7fff001fec32 = 0x95;
    *(uint8_t*)0x7fff001fec31 = 0x11;
    *(uint64_t*)0x7fff001fec30 = v6140;

    // 0x140cf261a: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x40;
    *(uint8_t*)0x7fff001fec3a = 0x1b;
    *(uint8_t*)0x7fff001fec39 = 0xd;
    *(uint64_t*)0x7fff001fec38 = v6318;

    // 0x140cf26d0: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6533;

    // 0x140cf26da: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x4c;
    *(uint8_t*)0x7fff001fec26 = 0x28;
    *(uint8_t*)0x7fff001fec25 = 0x4c;
    *(uint8_t*)0x7fff001fec24 = 0xd4;
    *(uint8_t*)0x7fff001fec23 = 0xf4;
    *(uint8_t*)0x7fff001fec22 = 0x55;
    *(uint8_t*)0x7fff001fec21 = 0x7f;
    *(uint64_t*)0x7fff001fec20 = v6548;

    // 0x140cf272f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d5b1beb76a8a65d;

    // 0x140cf273f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6664;

    // 0x140cf27bd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6813;

    // 0x140cf27d4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x34437aab90b7fa99;

    // 0x140cf2818: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7722f6207e9d53c5;

    // 0x140cf2858: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x893ceb3e00502ade;

    // 0x140cf286b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7019;

    // 0x140cf28eb: mov qword ptr [rbp - 0x208], r11
    *(uint8_t*)0x7fff001fec2f = 0xb1;
    *(uint8_t*)0x7fff001fec2e = 0x51;
    *(uint8_t*)0x7fff001fec2d = 0xe6;
    *(uint8_t*)0x7fff001fec2c = 0x98;
    *(uint8_t*)0x7fff001fec2b = 0xbb;
    *(uint8_t*)0x7fff001fec2a = 0x6d;
    *(uint8_t*)0x7fff001fec29 = 0xf1;
    *(uint64_t*)0x7fff001fec28 = v7174;

    // 0x140cf2971: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7330;

    // 0x140cf2992: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7373;

    // 0x140cf29aa: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x518fbdb6188641e4;

    // 0x140cf29f9: mov dword ptr [rcx + rdx], edi
    *(uint8_t*)0x7fff001fed0b = 0xa8;
    *(uint8_t*)0x7fff001fed0a = 0xa2;
    *(uint8_t*)0x7fff001fed09 = 0xb0;
    *(uint32_t*)0x7fff001fed08 = 0xa8a2b067;

    // 0x140cf2a12: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x58fcd95ac20131ef;

    // 0x140cf2a55: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa42dc406f5e01ffc;

    // 0x140cf2aa6: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0x7f;
    *(uint8_t*)0x7fff001fec46 = 0xcc;
    *(uint8_t*)0x7fff001fec45 = 0x13;
    *(uint8_t*)0x7fff001fec44 = 0x24;
    *(uint8_t*)0x7fff001fec43 = 0x4c;
    *(uint8_t*)0x7fff001fec42 = 0xde;
    *(uint8_t*)0x7fff001fec41 = 0x3c;
    *(uint64_t*)0x7fff001fec40 = v7660;

    // 0x140cf2afa: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0xbd;
    *(uint8_t*)0x7fff001fec4e = 0xb5;
    *(uint8_t*)0x7fff001fec4d = 0x7a;
    *(uint8_t*)0x7fff001fec4c = 0x3a;
    *(uint8_t*)0x7fff001fec4b = 0x4a;
    *(uint8_t*)0x7fff001fec4a = 0x49;
    *(uint8_t*)0x7fff001fec49 = 0x79;
    *(uint64_t*)0x7fff001fec48 = v7765;

    // 0x140cf2b0a: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v7609;

    // 0x140cf2b53: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7878;

    // 0x140cf2b5d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x84;
    *(uint8_t*)0x7fff001fed4e = 0xc;
    *(uint8_t*)0x7fff001fed4d = 0xd7;
    *(uint8_t*)0x7fff001fed4c = 0xea;
    *(uint8_t*)0x7fff001fed4b = 0xc5;
    *(uint8_t*)0x7fff001fed4a = 0xe1;
    *(uint8_t*)0x7fff001fed49 = 0x36;
    *(uint64_t*)0x7fff001fed48 = v7902;

    // 0x140cf2bb3: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8016;

    // 0x140cf2bbd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8038;

    // 0x140cf2be0: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v8082;

    // 0x140cf2c0d: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xf0;
    *(uint64_t*)0x7fff001fec68 = v8125;

    // 0x140cf2c23: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v8146;

    // 0x140cf2c6f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8258;

    // 0x140cf2c96: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8333;

    // 0x140cf2cab: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8384;

    // 0x140cf2d14: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8554;

    // 0x140cf2d22: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8586;

    // 0x140cf2d26: and dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140cf2d33: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8618;

    // 0x140cf2d45: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8664;

    // 0x140cf2d54: mov dword ptr [rbp - 0x148], r8d
    *(uint8_t*)0x7fff001feceb = 0xd;
    *(uint8_t*)0x7fff001fecea = 0xe6;
    *(uint8_t*)0x7fff001fece9 = 0x20;
    *(uint8_t*)0x7fff001fece8 = 0x19;
    *(uint32_t*)0x7fff001fece8 = 0xde62019;

    // 0x140cf2d5d: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x4d;
    *(uint8_t*)0x7fff001fec8a = 0x99;
    *(uint8_t*)0x7fff001fec89 = 0xdf;
    *(uint64_t*)0x7fff001fec88 = v8710;

    // 0x140cf2d6c: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8730;

    // 0x140cf2d7a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8750;

    // 0x140cf2d82: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8768;

    // 0x140cf2d8f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8788;

    // 0x140cf2dbd: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8852;

    // 0x140cf2dd5: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2ddf: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2de5: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140cf2df6: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8872;

    // 0x140cf2e11: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e1d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e31: mov dword ptr [rbp - 0x144], r9d
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x140cf2e45: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9070;

    // 0x140cf2e60: mov dword ptr [rbp - 0x140], edx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140cf2e6d: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e81: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e87: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140cf2e8c: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2e92: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9178;

    // 0x140cf2eb2: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9098;

    // 0x140cf2ebd: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140cf2ec4: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9255;

    // 0x140cf2edb: mov dword ptr [rbp - 0x134], edx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x140cf2ee5: mov dword ptr [rbp - 0x13c], edx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x140cf2ef5: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2f00: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2f06: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9360;

    // 0x140cf2f2b: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9276;

    // 0x140cf2f3a: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140cf2f50: mov dword ptr [rbp - 0x130], esi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140cf2f58: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140cf2f67: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x96405756;

    // 0x140cf2f6d: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140cf2f72: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf2f78: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140cf2fbf: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9464;

    // 0x140cf2fd0: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140cf2fe8: mov dword ptr [rbp - 0x12c], ecx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x140cf2ff3: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140cf3045: mov dword ptr [rbp - 0x5c], r8d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x140cf304f: cmp r8d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3059: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140cf3094: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140cf30a7: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140cf30af: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140cf30c0: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140cf30cc: cmp ebx, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = 0xa426776f;

    // 0x140cf30e6: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x3fb3bfac;

    // 0x140cf30f5: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x2;
    *(uint32_t*)0x7fff001fee0c = 0x2;

    // 0x140cf3100: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x140cf3151: cmp dword ptr [rbp - 0x88], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3171: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140cf317e: cmp dword ptr [rbp - 0x140], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf318e: add dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140cf319e: cmp dword ptr [rbp - 0x1b8], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf31be: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140cf31c8: cmp dword ptr [rbp - 0xd0], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf31df: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf31ef: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140cf31f2: cmp dword ptr [rbp - 0x13c], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf31fc: cmp dword ptr [rbp - 0x20], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf322a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf323a: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3240: cmp dword ptr [rbp - 0x40], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3252: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10546;

    // 0x140cf3261: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf327f: mov dword ptr [rbp - 8], r12d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140cf3283: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf32a1: mov qword ptr [r13 + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v10627;

    // 0x140cf32a6: cmp dword ptr [rbp - 0x90], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf32c2: add dword ptr [rbp - 0xd8], r14d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140cf32d9: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf32e2: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf32e9: cmp dword ptr [rbp - 0x58], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3302: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3309: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf3326: cmp dword ptr [rbp - 0xb0], edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140cf335c: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x2;

    // 0x140cf336d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x84;
    *(uint8_t*)0x7fff001fee46 = 0xc;
    *(uint8_t*)0x7fff001fee45 = 0xd7;
    *(uint8_t*)0x7fff001fee44 = 0xea;
    *(uint8_t*)0x7fff001fee43 = 0xc5;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0x36;
    *(uint64_t*)0x7fff001fee40 = v10909;

    // 0x140cf3378: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10922;

    // 0x140cf3387: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10943;

    // 0x140cf340a: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v11111;

    // 0x140cf345c: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t109;
    *(uint8_t*)0x7fff001fef96 = t110;
    *(uint8_t*)0x7fff001fef95 = t111;
    *(uint8_t*)0x7fff001fef94 = t112;
    *(uint8_t*)0x7fff001fef93 = t113;
    *(uint8_t*)0x7fff001fef92 = t114;
    *(uint8_t*)0x7fff001fef91 = t115;
    *(uint64_t*)0x7fff001fef90 = v11215;

    // 0x140cf34f6: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v11375;

    // 0x140cf35cf: mov dword ptr [r9 + 0x198], ebx
    *(uint32_t*)0x7fff001fefd8 = 0xaa3418ad;

    // 0x140cf3630: mov dword ptr [r9 + 0x19c], edx
    *(uint32_t*)0x7fff001fefdc = 0x92e8f19d;

    // 0x140cf363b: mov dword ptr [r9 + 0x1a0], edi
    *(uint32_t*)0x7fff001fefe0 = 0x7e06228e;

    // 0x1403fd687: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1403fd68c;

    // 0x1403fd694: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x1403fd698;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t116;
    *(uint8_t*)0x7fff001feff6 = t117;
    *(uint8_t*)0x7fff001feff5 = t118;
    *(uint8_t*)0x7fff001feff4 = t119;
    *(uint8_t*)0x7fff001feff3 = t120;
    *(uint8_t*)0x7fff001feff2 = t121;
    *(uint8_t*)0x7fff001feff1 = t122;
    *(uint64_t*)0x7fff001feff0 = v12070;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t123;
    *(uint8_t*)0x7fff001fefee = t124;
    *(uint8_t*)0x7fff001fefed = t125;
    *(uint8_t*)0x7fff001fefec = t126;
    *(uint8_t*)0x7fff001fefeb = t127;
    *(uint8_t*)0x7fff001fefea = t128;
    *(uint8_t*)0x7fff001fefe9 = t129;
    *(uint64_t*)0x7fff001fefe8 = v12046;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t130;
    *(uint8_t*)0x7fff001fefe6 = t131;
    *(uint8_t*)0x7fff001fefe5 = t132;
    *(uint8_t*)0x7fff001fefe4 = t133;
    *(uint8_t*)0x7fff001fefe3 = t134;
    *(uint8_t*)0x7fff001fefe2 = t135;
    *(uint8_t*)0x7fff001fefe1 = t136;
    *(uint64_t*)0x7fff001fefe0 = v12054;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t137;
    *(uint8_t*)0x7fff001fefde = t138;
    *(uint8_t*)0x7fff001fefdd = t139;
    *(uint8_t*)0x7fff001fefdb = t140;
    *(uint8_t*)0x7fff001fefda = t141;
    *(uint8_t*)0x7fff001fefd9 = t142;
    *(uint64_t*)0x7fff001fefd8 = v12086;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t143;
    *(uint8_t*)0x7fff001fefd6 = t144;
    *(uint8_t*)0x7fff001fefd5 = t145;
    *(uint8_t*)0x7fff001fefd4 = t146;
    *(uint8_t*)0x7fff001fefd3 = t147;
    *(uint8_t*)0x7fff001fefd2 = t148;
    *(uint8_t*)0x7fff001fefd1 = t149;
    *(uint64_t*)0x7fff001fefd0 = v12084;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v12090;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v12292;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = 0x81;
    *(uint8_t*)0xbd3692db420d234d = 0x3c;
    *(uint8_t*)0xbd3692db420d234c = 0x65;
    *(uint8_t*)0xbd3692db420d234b = 0xb;
    *(uint8_t*)0xbd3692db420d234a = 0xa7;
    *(uint8_t*)0xbd3692db420d2349 = 0x60;
    *(uint8_t*)0xbd3692db420d2348 = 0x35;
    *(uint64_t*)0xbd3692db420d2347 = 0x813c650ba76035b4;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0xb05aba12049f11c3;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xb05aba12049f0ee3;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x51;
    *(uint8_t*)0x7fff001fefa5 = 0x2e;
    *(uint8_t*)0x7fff001fefa4 = 0x18;
    *(uint8_t*)0x7fff001fefa3 = 0x24;
    *(uint8_t*)0x7fff001fefa2 = 0xa0;
    *(uint8_t*)0x7fff001fefa1 = 0xd2;
    *(uint64_t*)0x7fff001fefa0 = v12381;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v12433;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = 0xb0;
    *(uint8_t*)0x7fff001fef8e = 0x5a;
    *(uint8_t*)0x7fff001fef8d = 0xba;
    *(uint8_t*)0x7fff001fef8c = 0x12;
    *(uint8_t*)0x7fff001fef8b = 0x4;
    *(uint8_t*)0x7fff001fef8a = 0x9f;
    *(uint8_t*)0x7fff001fef89 = 0x12;
    *(uint64_t*)0x7fff001fef88 = v12400;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v12435;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x51;
    *(uint8_t*)0x7fff001fef7d = 0x2e;
    *(uint8_t*)0x7fff001fef7c = 0x18;
    *(uint8_t*)0x7fff001fef7b = 0x24;
    *(uint8_t*)0x7fff001fef7a = 0xa0;
    *(uint8_t*)0x7fff001fef79 = 0xd2;
    *(uint64_t*)0x7fff001fef78 = v12408;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x51;
    *(uint8_t*)0x7fff001fef75 = 0x2e;
    *(uint8_t*)0x7fff001fef74 = 0x18;
    *(uint8_t*)0x7fff001fef73 = 0x24;
    *(uint8_t*)0x7fff001fef72 = 0xa0;
    *(uint8_t*)0x7fff001fef71 = 0xd2;
    *(uint64_t*)0x7fff001fef70 = v12429;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12383;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
