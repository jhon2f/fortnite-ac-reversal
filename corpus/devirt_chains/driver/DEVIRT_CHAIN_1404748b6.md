# Devirtualized pseudocode — chain driver_1404748b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404748b6` |
| seed | `0x1e59192763470193` |
| insns_emulated | `3018` |
| expected_insns | `347` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1462` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 354 |
| raw mem_writes | 5912 |
| stmts after lifting | 1132 |
| constant-only writes before fold | 741 |
| constant-only writes after fold  | 741 |
| byte-stores coalesced | 62 |
| stmts killed by DCE | 304 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1464
```

## CSE common sub-expressions

```
    t1 = (v2901 & v2792)
    t2 = (v2792 >> 0x22)
    t3 = (v2951 & v2899)
    t4 = (v2832 >> 0x23)
    t5 = (v3016 & v2899)
    t6 = (v3049 >> 0x24)
    t7 = zext<?>(v3094)
    t8 = (v3018 & v2899)
    t9 = (v3118 << 0x24)
   t10 = (v3126 | v3103)
   t11 = (v4025 * v3826)
   t12 = (v4031 * v3826)
   t13 = (v3826 & 0xffffffffffff0000)
   t14 = (v4037 + v4033)
   t15 = (v4078 + v4044)
   t16 = (v4127 + v4027)
   t17 = (v4161 - v4056)
   t18 = (v4171 + v4163)
   t19 = (v4183 + v4191)
   t20 = extract<63:56>(v2048)
   t21 = extract<55:48>(v2048)
   t22 = extract<47:40>(v2048)
   t23 = extract<39:32>(v2048)
   t24 = extract<31:24>(v2048)
   t25 = extract<23:16>(v2048)
   t26 = extract<15:8>(v2048)
   t27 = extract<63:56>(v2050)
   t28 = extract<55:48>(v2050)
   t29 = extract<47:40>(v2050)
   t30 = extract<39:32>(v2050)
   t31 = extract<31:24>(v2050)
   t32 = extract<23:16>(v2050)
   t33 = extract<15:8>(v2050)
   t34 = extract<63:56>(v2054)
   t35 = extract<55:48>(v2054)
   t36 = extract<47:40>(v2054)
   t37 = extract<39:32>(v2054)
   t38 = extract<31:24>(v2054)
   t39 = extract<23:16>(v2054)
   t40 = extract<15:8>(v2054)
   t41 = extract<63:56>(v2058)
   t42 = extract<55:48>(v2058)
   t43 = extract<47:40>(v2058)
   t44 = extract<39:32>(v2058)
   t45 = extract<31:24>(v2058)
   t46 = extract<23:16>(v2058)
   t47 = extract<15:8>(v2058)
   t48 = extract<63:56>(v2056)
   t49 = extract<55:48>(v2056)
   t50 = extract<47:40>(v2056)
   t51 = extract<39:32>(v2056)
   t52 = extract<31:24>(v2056)
   t53 = extract<23:16>(v2056)
   t54 = extract<15:8>(v2056)
   t55 = extract<63:56>(v2051)
   t56 = extract<55:48>(v2051)
   t57 = extract<47:40>(v2051)
   t58 = extract<39:32>(v2051)
   t59 = extract<31:24>(v2051)
   t60 = extract<23:16>(v2051)
   t61 = extract<15:8>(v2051)
   t62 = extract<63:56>(v2053)
   t63 = extract<55:48>(v2053)
   t64 = extract<47:40>(v2053)
   t65 = extract<39:32>(v2053)
   t66 = extract<31:24>(v2053)
   t67 = extract<23:16>(v2053)
   t68 = extract<15:8>(v2053)
   t69 = extract<63:56>(v2055)
   t70 = extract<55:48>(v2055)
   t71 = extract<47:40>(v2055)
   t72 = extract<39:32>(v2055)
   t73 = extract<31:24>(v2055)
   t74 = extract<23:16>(v2055)
   t75 = extract<15:8>(v2055)
   t76 = extract<63:56>(v2057)
   t77 = extract<55:48>(v2057)
   t78 = extract<47:40>(v2057)
   t79 = extract<39:32>(v2057)
   t80 = extract<31:24>(v2057)
   t81 = extract<23:16>(v2057)
   t82 = extract<15:8>(v2057)
   t83 = extract<63:56>(v2403)
   t84 = extract<55:48>(v2403)
   t85 = extract<47:40>(v2403)
   t86 = extract<39:32>(v2403)
   t87 = extract<31:24>(v2403)
   t88 = extract<23:16>(v2403)
   t89 = extract<15:8>(v2403)
   t90 = extract<63:56>(v2059)
   t91 = extract<55:48>(v2059)
   t92 = extract<47:40>(v2059)
   t93 = extract<39:32>(v2059)
   t94 = extract<31:24>(v2059)
   t95 = extract<23:16>(v2059)
   t96 = extract<15:8>(v2059)
   t97 = extract<63:56>(v2049)
   t98 = extract<55:48>(v2049)
   t99 = extract<47:40>(v2049)
  t100 = extract<39:32>(v2049)
  t101 = extract<31:24>(v2049)
  t102 = extract<23:16>(v2049)
  t103 = extract<15:8>(v2049)
  t104 = (v3072 - v2953)
  t105 = (extract<31:0>(v3079) + zext<?>(v3088))
  t106 = extract<63:56>(v3828)
  t107 = extract<55:48>(v3828)
  t108 = extract<47:40>(v3828)
  t109 = extract<39:32>(v3828)
  t110 = extract<31:24>(v3828)
  t111 = extract<23:16>(v3828)
  t112 = extract<15:8>(v3828)
  t113 = extract<63:56>(v3133)
  t114 = extract<55:48>(v3133)
  t115 = extract<47:40>(v3133)
  t116 = extract<39:32>(v3133)
  t117 = extract<31:24>(v3133)
  t118 = extract<23:16>(v3133)
  t119 = extract<15:8>(v3133)
  t120 = extract<63:56>(v4131)
  t121 = extract<55:48>(v4131)
  t122 = extract<47:40>(v4131)
  t123 = extract<39:32>(v4131)
  t124 = extract<31:24>(v4131)
  t125 = extract<23:16>(v4131)
  t126 = extract<15:8>(v4131)
  t127 = extract<63:56>(v4195)
  t128 = extract<55:48>(v4195)
  t129 = extract<47:40>(v4195)
  t130 = extract<39:32>(v4195)
  t131 = extract<31:24>(v4195)
  t132 = extract<23:16>(v4195)
  t133 = extract<15:8>(v4195)
  t134 = extract<63:56>(v4259)
  t135 = extract<55:48>(v4259)
  t136 = extract<47:40>(v4259)
  t137 = extract<39:32>(v4259)
  t138 = extract<31:24>(v4259)
  t139 = extract<23:16>(v4259)
  t140 = extract<15:8>(v4259)
  t141 = extract<7:0>(v4383)
  t142 = (0x2 * extract<7:0>(v4383))
  t143 = (0x3 * extract<7:0>(v4383))
  t144 = (0x4 * extract<7:0>(v4383))
  t145 = (0x5 * extract<7:0>(v4383))
  t146 = (0x6 * extract<7:0>(v4383))
  t147 = (0x7 * extract<7:0>(v4383))
  t148 = (0x8 * extract<7:0>(v4383))
  t149 = (0x9 * extract<7:0>(v4383))
  t150 = (0xa * extract<7:0>(v4383))
  t151 = (0xb * extract<7:0>(v4383))
  t152 = (0xc * extract<7:0>(v4383))
  t153 = (0xd * extract<7:0>(v4383))
  t154 = (0xe * extract<7:0>(v4383))
  t155 = (0xf * extract<7:0>(v4383))
  t156 = (0x10 * extract<7:0>(v4383))
  t157 = (0x11 * extract<7:0>(v4383))
  t158 = (0x12 * extract<7:0>(v4383))
  t159 = (0x13 * extract<7:0>(v4383))
  t160 = (0x14 * extract<7:0>(v4383))
  t161 = (0x15 * extract<7:0>(v4383))
  t162 = (0x16 * extract<7:0>(v4383))
  t163 = (0x17 * extract<7:0>(v4383))
  t164 = (0x18 * extract<7:0>(v4383))
  t165 = (0x19 * extract<7:0>(v4383))
  t166 = (0x1a * extract<7:0>(v4383))
  t167 = (0x1b * extract<7:0>(v4383))
  t168 = (0x1c * extract<7:0>(v4383))
  t169 = (0x1d * extract<7:0>(v4383))
  t170 = (0x1e * extract<7:0>(v4383))
  t171 = (0x1f * extract<7:0>(v4383))
  t172 = (0x20 * extract<7:0>(v4383))
  t173 = (0x21 * extract<7:0>(v4383))
  t174 = (0x22 * extract<7:0>(v4383))
  t175 = (0x23 * extract<7:0>(v4383))
  t176 = (0x24 * extract<7:0>(v4383))
  t177 = (0x25 * extract<7:0>(v4383))
  t178 = (0x26 * extract<7:0>(v4383))
  t179 = (0x27 * extract<7:0>(v4383))
  t180 = (0x28 * extract<7:0>(v4383))
  t181 = (0x29 * extract<7:0>(v4383))
  t182 = (0x2a * extract<7:0>(v4383))
  t183 = (0x2b * extract<7:0>(v4383))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd9bca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142246f7c: mov rbp, rsp
    rbp = v2770;

    // 0x142246f83: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142246f8b: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142246f97: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x142246f9f: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142246fb9: mov r8, rcx
    r8 = v2828;

    // 0x142246fbc: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142246fec: imul rax, r8
    rax = v2874;

    // 0x142246ff4: mov r13, r8
    r13 = v2830;

    // 0x14224700b: mov rax, r14
    rax = v2807;

    // 0x142247011: and rdi, rdx
    rdi = t1;

    // 0x142247014: mov r8, r14
    r8 = v2807;

    // 0x14224701f: shr rdx, 0x22
    rdx = t2;

    // 0x142247027: add r8, rdx
    r8 = v2939;

    // 0x14224702a: mov r9, rcx
    r9 = v2832;

    // 0x14224702d: and r9, rsi
    r9 = t3;

    // 0x142247033: mov r10, r8
    r10 = v2943;

    // 0x14224703e: add r8, rax
    r8 = v2960;

    // 0x142247044: mov rdi, r8
    rdi = v2981;

    // 0x14224704a: add rdi, rdi
    rdi = v2999;

    // 0x14224704d: lea rax, [r8 + rcx]
    rax = v2832;

    // 0x142247051: mov rdx, rax
    rdx = v3014;

    // 0x142247054: sub rax, rdi
    rax = v3014;

    // 0x14224705b: mov rbx, r8
    rbx = v2981;

    // 0x142247065: mov r10, rcx
    r10 = v2832;

    // 0x142247068: shr rcx, 0x23
    rcx = t4;

    // 0x142247073: and rdx, rsi
    rdx = t5;

    // 0x142247076: shr r10, 0x24
    r10 = t6;

    // 0x14224707d: adc ebx, r10d
    rbx = t7;

    // 0x142247080: and rax, rsi
    rax = t8;

    // 0x142247086: sbb ebx, r8d
    rbx = t7;

    // 0x142247089: shl rbx, 0x24
    rbx = t9;

    // 0x14224708d: or rbx, rax
    rbx = t10;

    // 0x14224709a: mov rdx, r14
    rdx = v2807;

    // 0x14224709d: xor rdx, rax
    rdx = v3140;

    // 0x1422470a4: mov rcx, rdx
    rcx = v3151;

    // 0x1422470ab: mov rsi, rdx
    rsi = v3151;

    // 0x1422470bf: mov r9, r14
    r9 = v2807;

    // 0x1422470c2: xor r9, r8
    r9 = v3180;

    // 0x1422470c9: mov rcx, r9
    rcx = v3191;

    // 0x1422470d0: mov r10, r9
    r10 = v3191;

    // 0x142247102: mov r8, r14
    r8 = v2807;

    // 0x142247105: xor r8, rdx
    r8 = v3259;

    // 0x14224710c: mov rcx, r8
    rcx = v3270;

    // 0x142247113: mov r9, r8
    r9 = v3270;

    // 0x14224713e: mov r9, r14
    r9 = v2807;

    // 0x142247145: xor r9, rdx
    r9 = v3326;

    // 0x14224714c: mov rcx, r9
    rcx = v3348;

    // 0x142247153: mov r10, r9
    r10 = v3348;

    // 0x142247186: mov r9, r14
    r9 = v2807;

    // 0x142247189: xor r9, r8
    r9 = v3420;

    // 0x142247190: mov rcx, r9
    rcx = v3431;

    // 0x142247197: mov r10, r9
    r10 = v3431;

    // 0x1422471ce: mov r9, r10
    r9 = v3495;

    // 0x1422471d8: mov rcx, r9
    rcx = v3510;

    // 0x1422471df: mov rsi, r9
    rsi = v3510;

    // 0x142247201: mov r8, r10
    r8 = v3495;

    // 0x14224720b: mov rcx, r8
    rcx = v3572;

    // 0x142247212: mov rax, r8
    rax = v3572;

    // 0x142247230: mov r8, r10
    r8 = v3495;

    // 0x14224723a: mov rcx, r8
    rcx = v3630;

    // 0x142247241: mov r9, r8
    r9 = v3630;

    // 0x14224726f: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x142247273: add rsi, r14
    rsi = v3695;

    // 0x14224727d: mov r8, r13
    r8 = v2897;

    // 0x142247291: imul rsi, rdi
    rsi = v3738;

    // 0x1422472ab: sub rsi, r14
    rsi = v3763;

    // 0x1422472ae: imul rsi, rdi
    rsi = v3765;

    // 0x1422472c3: mov rdi, r10
    rdi = v3495;

    // 0x1422472cd: mov rcx, rdi
    rcx = v3797;

    // 0x1422472d4: mov r13, rdi
    r13 = v3797;

    // 0x1422472de: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1422472e3: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1422472f0: mov r15, qword ptr [rbp - 0x38]
    r15 = v2882;

    // 0x142247302: mov r9, r8
    r9 = v3867;

    // 0x14224732d: mov rcx, r10
    rcx = v3911;

    // 0x142247334: mov r8, r10
    r8 = v3911;

    // 0x14224734f: sub r8, r14
    r8 = v3960;

    // 0x142247362: mov r8, qword ptr [rbp - 8]
    r8 = v3697;

    // 0x14224737a: add rcx, rax
    rcx = v4005;

    // 0x142247387: imul rax, rdx
    rax = t11;

    // 0x142247395: imul rsi, rdx
    rsi = t12;

    // 0x142247399: and rdx, 0xffffffffffff0000
    rdx = t13;

    // 0x1422473a0: add rdx, rsi
    rdx = t14;

    // 0x1422473ad: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2809;

    // 0x1422473c4: add r14, rdx
    r14 = t15;

    // 0x1422473d8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3720;

    // 0x1422473dc: imul rdx, rdi
    rdx = v4090;

    // 0x1422473e0: mov r9, rdx
    r9 = v4100;

    // 0x1422473f4: or r11, rdi
    r11 = v4098;

    // 0x1422473f7: imul r14, r11
    r14 = v4080;

    // 0x1422473fb: add r14, rax
    r14 = t16;

    // 0x142247407: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3828;

    // 0x14224740b: sub rdi, rsi
    rdi = t17;

    // 0x142247418: add rax, rdi
    rax = t18;

    // 0x142247428: imul rax, r11
    rax = v4173;

    // 0x14224742c: add rdi, rax
    rdi = t19;

    // 0x14224743e: imul rax, r11
    rax = v4214;

    // 0x14224744f: imul rsi, qword ptr [rbp - 0x40]
    rsi = v2794;

    // 0x14224745c: mov rax, qword ptr [rbp - 0x30]
    rax = v2807;

    // 0x142247460: sub rbx, rax
    rbx = v3133;

    // 0x142247463: imul rbx, r11
    rbx = v4247;

    // 0x142247467: add rbx, rax
    rbx = v4255;

    // 0x142247487: add rdx, qword ptr [rbp - 0x28]
    rdx = v3744;

    // 0x14224749f: pop rbp
    rbp = v2057;

    // 0x140445e7c: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4131;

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
    r14 = v4195;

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
    rax = v4259;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140445e8c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t20;
    *(uint8_t*)0x7fff001fee4e = t21;
    *(uint8_t*)0x7fff001fee4d = t22;
    *(uint8_t*)0x7fff001fee4c = t23;
    *(uint8_t*)0x7fff001fee4b = t24;
    *(uint8_t*)0x7fff001fee4a = t25;
    *(uint8_t*)0x7fff001fee49 = t26;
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
    *(uint8_t*)0x7fff001fee77 = t27;
    *(uint8_t*)0x7fff001fee76 = t28;
    *(uint8_t*)0x7fff001fee75 = t29;
    *(uint8_t*)0x7fff001fee74 = t30;
    *(uint8_t*)0x7fff001fee73 = t31;
    *(uint8_t*)0x7fff001fee72 = t32;
    *(uint8_t*)0x7fff001fee71 = t33;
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
    *(uint8_t*)0x7fff001fee97 = t34;
    *(uint8_t*)0x7fff001fee96 = t35;
    *(uint8_t*)0x7fff001fee95 = t36;
    *(uint8_t*)0x7fff001fee94 = t37;
    *(uint8_t*)0x7fff001fee93 = t38;
    *(uint8_t*)0x7fff001fee92 = t39;
    *(uint8_t*)0x7fff001fee91 = t40;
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
    *(uint8_t*)0x7fff001feecf = t41;
    *(uint8_t*)0x7fff001feece = t42;
    *(uint8_t*)0x7fff001feecd = t43;
    *(uint8_t*)0x7fff001feecc = t44;
    *(uint8_t*)0x7fff001feecb = t45;
    *(uint8_t*)0x7fff001feeca = t46;
    *(uint8_t*)0x7fff001feec9 = t47;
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
    *(uint8_t*)0x7fff001fee27 = t48;
    *(uint8_t*)0x7fff001fee26 = t49;
    *(uint8_t*)0x7fff001fee25 = t50;
    *(uint8_t*)0x7fff001fee24 = t51;
    *(uint8_t*)0x7fff001fee23 = t52;
    *(uint8_t*)0x7fff001fee22 = t53;
    *(uint8_t*)0x7fff001fee21 = t54;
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
    *(uint8_t*)0x7fff001fef2f = t55;
    *(uint8_t*)0x7fff001fef2e = t56;
    *(uint8_t*)0x7fff001fef2d = t57;
    *(uint8_t*)0x7fff001fef2c = t58;
    *(uint8_t*)0x7fff001fef2b = t59;
    *(uint8_t*)0x7fff001fef2a = t60;
    *(uint8_t*)0x7fff001fef29 = t61;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t62;
    *(uint8_t*)0x7fff001fef3e = t63;
    *(uint8_t*)0x7fff001fef3d = t64;
    *(uint8_t*)0x7fff001fef3c = t65;
    *(uint8_t*)0x7fff001fef3b = t66;
    *(uint8_t*)0x7fff001fef3a = t67;
    *(uint8_t*)0x7fff001fef39 = t68;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t69;
    *(uint8_t*)0x7fff001fef46 = t70;
    *(uint8_t*)0x7fff001fef45 = t71;
    *(uint8_t*)0x7fff001fef44 = t72;
    *(uint8_t*)0x7fff001fef43 = t73;
    *(uint8_t*)0x7fff001fef42 = t74;
    *(uint8_t*)0x7fff001fef41 = t75;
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
    *(uint8_t*)0x7fff001fef67 = t76;
    *(uint8_t*)0x7fff001fef66 = t77;
    *(uint8_t*)0x7fff001fef65 = t78;
    *(uint8_t*)0x7fff001fef64 = t79;
    *(uint8_t*)0x7fff001fef63 = t80;
    *(uint8_t*)0x7fff001fef62 = t81;
    *(uint8_t*)0x7fff001fef61 = t82;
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
    *(uint8_t*)0x7fff001fef97 = t83;
    *(uint8_t*)0x7fff001fef96 = t84;
    *(uint8_t*)0x7fff001fef95 = t85;
    *(uint8_t*)0x7fff001fef94 = t86;
    *(uint8_t*)0x7fff001fef93 = t87;
    *(uint8_t*)0x7fff001fef92 = t88;
    *(uint8_t*)0x7fff001fef91 = t89;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t90;
    *(uint8_t*)0x7fff001fef9e = t91;
    *(uint8_t*)0x7fff001fef9d = t92;
    *(uint8_t*)0x7fff001fef9c = t93;
    *(uint8_t*)0x7fff001fef9b = t94;
    *(uint8_t*)0x7fff001fef9a = t95;
    *(uint8_t*)0x7fff001fef99 = t96;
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
    *(uint8_t*)0x7fff001fefb7 = t97;
    *(uint8_t*)0x7fff001fefb6 = t98;
    *(uint8_t*)0x7fff001fefb5 = t99;
    *(uint8_t*)0x7fff001fefb4 = t100;
    *(uint8_t*)0x7fff001fefb3 = t101;
    *(uint8_t*)0x7fff001fefb2 = t102;
    *(uint8_t*)0x7fff001fefb1 = t103;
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

    // 0x1404748cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd9bdb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd9bec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142246f7b: push rbp
    *(uint8_t*)0x7fff001fee37 = t76;
    *(uint8_t*)0x7fff001fee36 = t77;
    *(uint8_t*)0x7fff001fee35 = t78;
    *(uint8_t*)0x7fff001fee34 = t79;
    *(uint8_t*)0x7fff001fee33 = t80;
    *(uint8_t*)0x7fff001fee32 = t81;
    *(uint8_t*)0x7fff001fee31 = t82;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142246f93: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x142246fb3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x93dfdd08d32d546;

    // 0x142246fd1: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0xd6;
    *(uint8_t*)0x7fff001fee26 = 0x89;
    *(uint8_t*)0x7fff001fee25 = 0x11;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x92;
    *(uint8_t*)0x7fff001fee22 = 0xe3;
    *(uint8_t*)0x7fff001fee21 = 0xdc;
    *(uint64_t*)0x7fff001fee20 = v2809;

    // 0x142246ff0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x2;
    *(uint64_t*)0x7fff001fedf8 = v2882;

    // 0x14224707a: cmp rdx, r9
    *(bytes<0>*)<sym> = t104;

    // 0x14224707d: adc ebx, r10d
    *(bytes<0>*)<sym> = t105;

    // 0x142247083: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142247141: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x1422471b8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2a63655301b7962f;

    // 0x142247276: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x2b;
    *(uint8_t*)0x7fff001fee2e = 0x80;
    *(uint8_t*)0x7fff001fee2d = 0x99;
    *(uint8_t*)0x7fff001fee2c = 0xa5;
    *(uint8_t*)0x7fff001fee2b = 0x2e;
    *(uint8_t*)0x7fff001fee2a = 0xe9;
    *(uint8_t*)0x7fff001fee29 = 0x4d;
    *(uint64_t*)0x7fff001fee28 = v3697;

    // 0x142247283: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3720;

    // 0x14224729d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xbb;
    *(uint8_t*)0x7fff001fee0e = 0xbe;
    *(uint8_t*)0x7fff001fee0d = 0xe9;
    *(uint8_t*)0x7fff001fee0c = 0xc1;
    *(uint8_t*)0x7fff001fee0b = 0xe4;
    *(uint8_t*)0x7fff001fee0a = 0xfc;
    *(uint8_t*)0x7fff001fee09 = 0x16;
    *(uint64_t*)0x7fff001fee08 = v3744;

    // 0x1422472e8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t106;
    *(uint8_t*)0x7fff001fee1e = t107;
    *(uint8_t*)0x7fff001fee1d = t108;
    *(uint8_t*)0x7fff001fee1c = t109;
    *(uint8_t*)0x7fff001fee1b = t110;
    *(uint8_t*)0x7fff001fee1a = t111;
    *(uint8_t*)0x7fff001fee19 = t112;
    *(uint64_t*)0x7fff001fee18 = v3828;

    // 0x1422472f4: mov qword ptr [r15 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = t113;
    *(uint8_t*)0x7fff001ff00e = t114;
    *(uint8_t*)0x7fff001ff00d = t115;
    *(uint8_t*)0x7fff001ff00c = t116;
    *(uint8_t*)0x7fff001ff00b = t117;
    *(uint8_t*)0x7fff001ff00a = t118;
    *(uint8_t*)0x7fff001ff009 = t119;
    *(uint64_t*)0x7fff001ff008 = v3133;

    // 0x142247315: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x513340f213c81b9b;

    // 0x1422473fe: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd4;
    *(uint8_t*)0x7fff001fee46 = 0x48;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0xd3;
    *(uint8_t*)0x7fff001fee43 = 0xf1;
    *(uint8_t*)0x7fff001fee42 = 0x52;
    *(uint8_t*)0x7fff001fee41 = 0xe5;
    *(uint64_t*)0x7fff001fee40 = v4017;

    // 0x142247402: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t120;
    *(uint8_t*)0x7fff001fee4e = t121;
    *(uint8_t*)0x7fff001fee4d = t122;
    *(uint8_t*)0x7fff001fee4c = t123;
    *(uint8_t*)0x7fff001fee4b = t124;
    *(uint8_t*)0x7fff001fee4a = t125;
    *(uint8_t*)0x7fff001fee49 = t126;
    *(uint64_t*)0x7fff001fee48 = v4131;

    // 0x14224742f: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t127;
    *(uint8_t*)0x7fff001fee96 = t128;
    *(uint8_t*)0x7fff001fee95 = t129;
    *(uint8_t*)0x7fff001fee94 = t130;
    *(uint8_t*)0x7fff001fee93 = t131;
    *(uint8_t*)0x7fff001fee92 = t132;
    *(uint8_t*)0x7fff001fee91 = t133;
    *(uint64_t*)0x7fff001fee90 = v4195;

    // 0x142247454: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v4230;

    // 0x14224746a: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t134;
    *(uint8_t*)0x7fff001fef36 = t135;
    *(uint8_t*)0x7fff001fef35 = t136;
    *(uint8_t*)0x7fff001fef34 = t137;
    *(uint8_t*)0x7fff001fef33 = t138;
    *(uint8_t*)0x7fff001fef32 = t139;
    *(uint8_t*)0x7fff001fef31 = t140;
    *(uint64_t*)0x7fff001fef30 = v4259;

    // 0x14224747f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x61;
    *(uint8_t*)0x7fff001fefde = 0x81;
    *(uint8_t*)0x7fff001fefdd = 0x8b;
    *(uint8_t*)0x7fff001fefdc = 0xd;
    *(uint8_t*)0x7fff001fefdb = 0xf3;
    *(uint8_t*)0x7fff001fefda = 0x78;
    *(uint8_t*)0x7fff001fefd9 = 0xaa;
    *(uint64_t*)0x7fff001fefd8 = v4280;

    // 0x140445e7f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x140445e84;

    // 0x140445e8c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x140445e90;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t141;
    *(uint8_t*)0x0 = t141;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t142;
    *(uint8_t*)0x0 = t142;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t143;
    *(uint8_t*)0x0 = t143;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t144;
    *(uint8_t*)0x0 = t144;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t145;
    *(uint8_t*)0x0 = t145;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t146;
    *(uint8_t*)0x0 = t146;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t147;
    *(uint8_t*)0x0 = t147;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t148;
    *(uint8_t*)0x0 = t148;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t149;
    *(uint8_t*)0x0 = t149;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t150;
    *(uint8_t*)0x0 = t150;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t151;
    *(uint8_t*)0x0 = t151;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t152;
    *(uint8_t*)0x0 = t152;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t153;
    *(uint8_t*)0x0 = t153;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t154;
    *(uint8_t*)0x0 = t154;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t155;
    *(uint8_t*)0x0 = t155;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t156;
    *(uint8_t*)0x0 = t156;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t157;
    *(uint8_t*)0x0 = t157;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t158;
    *(uint8_t*)0x0 = t158;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t159;
    *(uint8_t*)0x0 = t159;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t160;
    *(uint8_t*)0x0 = t160;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t161;
    *(uint8_t*)0x0 = t161;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t162;
    *(uint8_t*)0x0 = t162;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t163;
    *(uint8_t*)0x0 = t163;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t164;
    *(uint8_t*)0x0 = t164;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t165;
    *(uint8_t*)0x0 = t165;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t166;
    *(uint8_t*)0x0 = t166;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t167;
    *(uint8_t*)0x0 = t167;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t168;
    *(uint8_t*)0x0 = t168;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t169;
    *(uint8_t*)0x0 = t169;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t170;
    *(uint8_t*)0x0 = t170;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t171;
    *(uint8_t*)0x0 = t171;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t172;
    *(uint8_t*)0x0 = t172;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t173;
    *(uint8_t*)0x0 = t173;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t174;
    *(uint8_t*)0x0 = t174;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t175;
    *(uint8_t*)0x0 = t175;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t176;
    *(uint8_t*)0x0 = t176;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t177;
    *(uint8_t*)0x0 = t177;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t178;
    *(uint8_t*)0x0 = t178;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t179;
    *(uint8_t*)0x0 = t179;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t180;
    *(uint8_t*)0x0 = t180;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t181;
    *(uint8_t*)0x0 = t181;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t182;
    *(uint8_t*)0x0 = t182;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t183;
    *(uint8_t*)0x0 = t183;
```
