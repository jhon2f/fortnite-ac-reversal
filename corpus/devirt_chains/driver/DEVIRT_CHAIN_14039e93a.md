# Devirtualized pseudocode — chain driver_14039e93a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039e93a` |
| seed | `0xf742ebf3ae305474` |
| insns_emulated | `10000` |
| expected_insns | `371` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4abe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 369 |
| raw mem_writes | 19909 |
| stmts after lifting | 20278 |
| constant-only writes before fold | 19917 |
| constant-only writes after fold  | 19917 |
| byte-stores coalesced | 71 |
| stmts killed by DCE | 19445 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4ac0
```

## CSE common sub-expressions

```
    t1 = (v2850 + v2792)
    t2 = (v2811 + v2863)
    t3 = (v2879 - v2871)
    t4 = (v2889 + v2881)
    t5 = (v2939 + v2871)
    t6 = (v3596 * v3592)
    t7 = (v3598 + v2059)
    t8 = (v3722 - v3742)
    t9 = (v4082 * v3592)
   t10 = (v3592 * v4094)
   t11 = (v4100 + v4134)
   t12 = (v4124 - v4134)
   t13 = (v4229 - v4227)
   t14 = (v4239 + v4227)
   t15 = extract<63:56>(v2048)
   t16 = extract<55:48>(v2048)
   t17 = extract<47:40>(v2048)
   t18 = extract<39:32>(v2048)
   t19 = extract<31:24>(v2048)
   t20 = extract<23:16>(v2048)
   t21 = extract<15:8>(v2048)
   t22 = extract<63:56>(v2050)
   t23 = extract<55:48>(v2050)
   t24 = extract<47:40>(v2050)
   t25 = extract<39:32>(v2050)
   t26 = extract<31:24>(v2050)
   t27 = extract<23:16>(v2050)
   t28 = extract<15:8>(v2050)
   t29 = extract<63:56>(v2054)
   t30 = extract<55:48>(v2054)
   t31 = extract<47:40>(v2054)
   t32 = extract<39:32>(v2054)
   t33 = extract<31:24>(v2054)
   t34 = extract<23:16>(v2054)
   t35 = extract<15:8>(v2054)
   t36 = extract<63:56>(v2058)
   t37 = extract<55:48>(v2058)
   t38 = extract<47:40>(v2058)
   t39 = extract<39:32>(v2058)
   t40 = extract<31:24>(v2058)
   t41 = extract<23:16>(v2058)
   t42 = extract<15:8>(v2058)
   t43 = extract<63:56>(v2056)
   t44 = extract<55:48>(v2056)
   t45 = extract<47:40>(v2056)
   t46 = extract<39:32>(v2056)
   t47 = extract<31:24>(v2056)
   t48 = extract<23:16>(v2056)
   t49 = extract<15:8>(v2056)
   t50 = extract<63:56>(v2051)
   t51 = extract<55:48>(v2051)
   t52 = extract<47:40>(v2051)
   t53 = extract<39:32>(v2051)
   t54 = extract<31:24>(v2051)
   t55 = extract<23:16>(v2051)
   t56 = extract<15:8>(v2051)
   t57 = extract<63:56>(v2053)
   t58 = extract<55:48>(v2053)
   t59 = extract<47:40>(v2053)
   t60 = extract<39:32>(v2053)
   t61 = extract<31:24>(v2053)
   t62 = extract<23:16>(v2053)
   t63 = extract<15:8>(v2053)
   t64 = extract<63:56>(v2055)
   t65 = extract<55:48>(v2055)
   t66 = extract<47:40>(v2055)
   t67 = extract<39:32>(v2055)
   t68 = extract<31:24>(v2055)
   t69 = extract<23:16>(v2055)
   t70 = extract<15:8>(v2055)
   t71 = extract<63:56>(v2057)
   t72 = extract<55:48>(v2057)
   t73 = extract<47:40>(v2057)
   t74 = extract<39:32>(v2057)
   t75 = extract<31:24>(v2057)
   t76 = extract<23:16>(v2057)
   t77 = extract<15:8>(v2057)
   t78 = extract<63:56>(v2403)
   t79 = extract<55:48>(v2403)
   t80 = extract<47:40>(v2403)
   t81 = extract<39:32>(v2403)
   t82 = extract<31:24>(v2403)
   t83 = extract<23:16>(v2403)
   t84 = extract<15:8>(v2403)
   t85 = extract<63:56>(v2059)
   t86 = extract<55:48>(v2059)
   t87 = extract<47:40>(v2059)
   t88 = extract<39:32>(v2059)
   t89 = extract<31:24>(v2059)
   t90 = extract<23:16>(v2059)
   t91 = extract<15:8>(v2059)
   t92 = extract<63:56>(v2049)
   t93 = extract<55:48>(v2049)
   t94 = extract<47:40>(v2049)
   t95 = extract<39:32>(v2049)
   t96 = extract<31:24>(v2049)
   t97 = extract<23:16>(v2049)
   t98 = extract<15:8>(v2049)
   t99 = extract<63:56>(v2850)
  t100 = extract<55:48>(v2850)
  t101 = extract<47:40>(v2850)
  t102 = extract<39:32>(v2850)
  t103 = extract<31:24>(v2850)
  t104 = extract<23:16>(v2850)
  t105 = extract<15:8>(v2850)
  t106 = extract<63:56>(v3610)
  t107 = extract<55:48>(v3610)
  t108 = extract<47:40>(v3610)
  t109 = extract<39:32>(v3610)
  t110 = extract<31:24>(v3610)
  t111 = extract<23:16>(v3610)
  t112 = extract<15:8>(v3610)
  t113 = extract<63:56>(v3641)
  t114 = extract<55:48>(v3641)
  t115 = extract<47:40>(v3641)
  t116 = extract<39:32>(v3641)
  t117 = extract<31:24>(v3641)
  t118 = extract<23:16>(v3641)
  t119 = extract<15:8>(v3641)
  t120 = extract<63:56>(v3696)
  t121 = extract<55:48>(v3696)
  t122 = extract<47:40>(v3696)
  t123 = extract<39:32>(v3696)
  t124 = extract<31:24>(v3696)
  t125 = extract<23:16>(v3696)
  t126 = extract<15:8>(v3696)
  t127 = extract<63:56>(v3709)
  t128 = extract<55:48>(v3709)
  t129 = extract<47:40>(v3709)
  t130 = extract<39:32>(v3709)
  t131 = extract<31:24>(v3709)
  t132 = extract<23:16>(v3709)
  t133 = extract<15:8>(v3709)
  t134 = extract<63:56>(v4158)
  t135 = extract<55:48>(v4158)
  t136 = extract<47:40>(v4158)
  t137 = extract<39:32>(v4158)
  t138 = extract<31:24>(v4158)
  t139 = extract<23:16>(v4158)
  t140 = extract<15:8>(v4158)
  t141 = extract<63:56>(v4190)
  t142 = extract<55:48>(v4190)
  t143 = extract<47:40>(v4190)
  t144 = extract<39:32>(v4190)
  t145 = extract<31:24>(v4190)
  t146 = extract<23:16>(v4190)
  t147 = extract<15:8>(v4190)
  t148 = extract<63:56>(v4203)
  t149 = extract<55:48>(v4203)
  t150 = extract<47:40>(v4203)
  t151 = extract<39:32>(v4203)
  t152 = extract<31:24>(v4203)
  t153 = extract<23:16>(v4203)
  t154 = extract<15:8>(v4203)
  t155 = extract<63:56>(v4243)
  t156 = extract<55:48>(v4243)
  t157 = extract<47:40>(v4243)
  t158 = extract<39:32>(v4243)
  t159 = extract<31:24>(v4243)
  t160 = extract<23:16>(v4243)
  t161 = extract<15:8>(v4243)
  t162 = extract<63:56>(v4278)
  t163 = extract<55:48>(v4278)
  t164 = extract<47:40>(v4278)
  t165 = extract<39:32>(v4278)
  t166 = extract<31:24>(v4278)
  t167 = extract<23:16>(v4278)
  t168 = extract<15:8>(v4278)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f54b5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400731e8: mov rbp, rsp
    rbp = v2770;

    // 0x1400731ef: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1400731fb: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140073203: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14007322b: mov rdi, rsi
    rdi = v2835;

    // 0x140073232: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14007323e: add rcx, rdx
    rcx = t1;

    // 0x140073241: add rax, rcx
    rax = t2;

    // 0x140073248: sub rcx, rax
    rcx = t3;

    // 0x140073255: add r15, rcx
    r15 = t4;

    // 0x140073262: mov rsi, r11
    rsi = v2805;

    // 0x140073265: xor rsi, rdx
    rsi = v2899;

    // 0x14007326c: mov rcx, rsi
    rcx = v2910;

    // 0x140073273: mov r14, rsi
    r14 = v2910;

    // 0x14007327d: imul r15, rdi
    r15 = v2891;

    // 0x140073281: add r15, rax
    r15 = t5;

    // 0x140073295: mov rsi, r11
    rsi = v2805;

    // 0x140073298: xor rsi, rdx
    rsi = v2962;

    // 0x14007329f: mov rcx, rsi
    rcx = v2973;

    // 0x1400732a6: mov rax, rsi
    rax = v2973;

    // 0x1400732c4: mov rsi, r11
    rsi = v2805;

    // 0x1400732c7: xor rsi, rdx
    rsi = v3020;

    // 0x1400732ce: mov rcx, rsi
    rcx = v3031;

    // 0x1400732d5: mov rdi, rsi
    rdi = v3031;

    // 0x140073328: mov rsi, r11
    rsi = v2805;

    // 0x14007332b: xor rsi, rdx
    rsi = v3140;

    // 0x140073332: mov rcx, rsi
    rcx = v3151;

    // 0x140073339: mov rdi, rsi
    rdi = v3151;

    // 0x140073372: mov rdi, r11
    rdi = v2805;

    // 0x140073375: xor rdi, rsi
    rdi = v3230;

    // 0x14007337c: mov rcx, rdi
    rcx = v3241;

    // 0x140073383: mov rax, rdi
    rax = v3241;

    // 0x140073397: mov r10, r11
    r10 = v2805;

    // 0x14007339a: xor r10, r9
    r10 = v3270;

    // 0x1400733a1: mov rcx, r10
    rcx = v3281;

    // 0x1400733a8: mov r8, r10
    r8 = v3281;

    // 0x1400733de: mov rdi, r11
    rdi = v2805;

    // 0x1400733e1: xor rdi, rax
    rdi = v3348;

    // 0x1400733e8: mov rcx, rdi
    rcx = v3370;

    // 0x1400733ef: mov r9, rdi
    r9 = v3370;

    // 0x140073413: mov rdx, qword ptr [rbp - 8]
    rdx = v2835;

    // 0x14007342e: mov rdi, r11
    rdi = v2805;

    // 0x140073431: xor rdi, rsi
    rdi = v3457;

    // 0x140073438: mov rcx, rdi
    rcx = v3468;

    // 0x14007343f: mov r9, rdi
    r9 = v3468;

    // 0x140073475: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3212;

    // 0x140073479: mov r13, rcx
    r13 = v3558;

    // 0x14007347c: or r13, r10
    r13 = v3430;

    // 0x14007347f: or r13, rdx
    r13 = v3562;

    // 0x14007348c: imul rax, r13
    rax = v3576;

    // 0x14007349d: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1400734b0: imul r9, rsi
    r9 = t6;

    // 0x1400734b4: add r9, qword ptr [r12 + 0x158]
    r9 = t7;

    // 0x1400734bc: imul rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1400734d0: imul rax, r13
    rax = v3625;

    // 0x1400734e1: imul rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1400734ee: mov rax, rcx
    rax = v3558;

    // 0x1400734ff: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14007350b: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140073513: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14007351f: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14007352b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140073550: mov r11, qword ptr [rbp - 0x68]
    r11 = v2792;

    // 0x14007356b: sub rax, rdx
    rax = t8;

    // 0x14007356e: mov rcx, qword ptr [rbp - 8]
    rcx = v2835;

    // 0x140073572: imul rax, rcx
    rax = v3770;

    // 0x140073576: imul r15, rcx
    r15 = v3762;

    // 0x140073584: mov r10, qword ptr [rbp - 0x30]
    r10 = v2805;

    // 0x140073588: mov r11, r10
    r11 = v3790;

    // 0x14007358b: xor r11, rcx
    r11 = v3788;

    // 0x140073592: mov rcx, r11
    rcx = v3801;

    // 0x140073599: mov rbx, r11
    rbx = v3801;

    // 0x1400735b8: imul rax, r13
    rax = v3850;

    // 0x1400735c9: mov rax, r10
    rax = v3790;

    // 0x1400735da: xor rax, rdx
    rax = v3872;

    // 0x1400735e1: mov rcx, rax
    rcx = v3881;

    // 0x1400735e8: mov r11, rax
    r11 = v3881;

    // 0x14007361a: mov r14, qword ptr [rbp - 0x10]
    r14 = v3212;

    // 0x14007362c: sub rcx, rax
    rcx = v3957;

    // 0x14007362f: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3959;

    // 0x140073634: mov rdx, r11
    rdx = v3934;

    // 0x140073637: sub rdx, rax
    rdx = v3971;

    // 0x14007364a: add rax, rdi
    rax = v3683;

    // 0x140073650: mov r10, qword ptr [rbp - 0x38]
    r10 = v3540;

    // 0x140073658: add rax, r8
    rax = v4007;

    // 0x14007367f: mov rax, r14
    rax = v3951;

    // 0x1400736a2: imul r14, rsi
    r14 = t9;

    // 0x1400736aa: mov rcx, rax
    rcx = v4088;

    // 0x1400736bb: add rcx, r14
    rcx = v4084;

    // 0x1400736c2: imul rsi, rdi
    rsi = t10;

    // 0x1400736c6: add r9, rax
    r9 = v3602;

    // 0x1400736c9: add rsi, rax
    rsi = v4112;

    // 0x1400736cc: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3430;

    // 0x1400736d0: imul r9, rbx
    r9 = v4116;

    // 0x1400736d4: add rcx, r9
    rcx = t11;

    // 0x1400736d7: sub rsi, r9
    rsi = t12;

    // 0x1400736de: add rsi, rcx
    rsi = v4138;

    // 0x1400736e1: mov r9, qword ptr [rbp - 8]
    r9 = v4039;

    // 0x1400736ee: mov rax, qword ptr [rbp - 0x58]
    rax = v3610;

    // 0x1400736f7: mov rax, qword ptr [rbp - 0x50]
    rax = v3641;

    // 0x14007370b: mov rax, qword ptr [rbp - 0x48]
    rax = v3696;

    // 0x14007370f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3709;

    // 0x140073713: sub rcx, rax
    rcx = t13;

    // 0x140073716: imul rcx, r13
    rcx = v4231;

    // 0x14007371a: add rcx, rax
    rcx = t14;

    // 0x14007372f: imul rax, r13
    rax = v4262;

    // 0x140073740: imul rcx, qword ptr [rbp - 0x70]
    rcx = v2850;

    // 0x14007374d: sub r11, rdx
    r11 = v3934;

    // 0x14007375d: add rdx, qword ptr [rbp - 0x20]
    rdx = v3683;

    // 0x140073772: add rcx, rax
    rcx = v4321;

    // 0x140073787: add rax, r8
    rax = v4352;

    // 0x14007378a: imul rax, rbx
    rax = v4354;

    // 0x1400737a6: add rax, rcx
    rax = v4388;

    // 0x1400737bd: pop rbp
    rbp = v2057;

    // 0x14048da72: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4158;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4190;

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
    r9 = v4203;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v3868;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4243;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v4278;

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

    // 0x14048da82: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t15;
    *(uint8_t*)0x7fff001fee4e = t16;
    *(uint8_t*)0x7fff001fee4d = t17;
    *(uint8_t*)0x7fff001fee4c = t18;
    *(uint8_t*)0x7fff001fee4b = t19;
    *(uint8_t*)0x7fff001fee4a = t20;
    *(uint8_t*)0x7fff001fee49 = t21;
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
    *(uint8_t*)0x7fff001fee77 = t22;
    *(uint8_t*)0x7fff001fee76 = t23;
    *(uint8_t*)0x7fff001fee75 = t24;
    *(uint8_t*)0x7fff001fee74 = t25;
    *(uint8_t*)0x7fff001fee73 = t26;
    *(uint8_t*)0x7fff001fee72 = t27;
    *(uint8_t*)0x7fff001fee71 = t28;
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
    *(uint8_t*)0x7fff001fee97 = t29;
    *(uint8_t*)0x7fff001fee96 = t30;
    *(uint8_t*)0x7fff001fee95 = t31;
    *(uint8_t*)0x7fff001fee94 = t32;
    *(uint8_t*)0x7fff001fee93 = t33;
    *(uint8_t*)0x7fff001fee92 = t34;
    *(uint8_t*)0x7fff001fee91 = t35;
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
    *(uint8_t*)0x7fff001feecf = t36;
    *(uint8_t*)0x7fff001feece = t37;
    *(uint8_t*)0x7fff001feecd = t38;
    *(uint8_t*)0x7fff001feecc = t39;
    *(uint8_t*)0x7fff001feecb = t40;
    *(uint8_t*)0x7fff001feeca = t41;
    *(uint8_t*)0x7fff001feec9 = t42;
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
    *(uint8_t*)0x7fff001fee27 = t43;
    *(uint8_t*)0x7fff001fee26 = t44;
    *(uint8_t*)0x7fff001fee25 = t45;
    *(uint8_t*)0x7fff001fee24 = t46;
    *(uint8_t*)0x7fff001fee23 = t47;
    *(uint8_t*)0x7fff001fee22 = t48;
    *(uint8_t*)0x7fff001fee21 = t49;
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
    *(uint8_t*)0x7fff001fef2f = t50;
    *(uint8_t*)0x7fff001fef2e = t51;
    *(uint8_t*)0x7fff001fef2d = t52;
    *(uint8_t*)0x7fff001fef2c = t53;
    *(uint8_t*)0x7fff001fef2b = t54;
    *(uint8_t*)0x7fff001fef2a = t55;
    *(uint8_t*)0x7fff001fef29 = t56;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t57;
    *(uint8_t*)0x7fff001fef3e = t58;
    *(uint8_t*)0x7fff001fef3d = t59;
    *(uint8_t*)0x7fff001fef3c = t60;
    *(uint8_t*)0x7fff001fef3b = t61;
    *(uint8_t*)0x7fff001fef3a = t62;
    *(uint8_t*)0x7fff001fef39 = t63;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t64;
    *(uint8_t*)0x7fff001fef46 = t65;
    *(uint8_t*)0x7fff001fef45 = t66;
    *(uint8_t*)0x7fff001fef44 = t67;
    *(uint8_t*)0x7fff001fef43 = t68;
    *(uint8_t*)0x7fff001fef42 = t69;
    *(uint8_t*)0x7fff001fef41 = t70;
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
    *(uint8_t*)0x7fff001fef67 = t71;
    *(uint8_t*)0x7fff001fef66 = t72;
    *(uint8_t*)0x7fff001fef65 = t73;
    *(uint8_t*)0x7fff001fef64 = t74;
    *(uint8_t*)0x7fff001fef63 = t75;
    *(uint8_t*)0x7fff001fef62 = t76;
    *(uint8_t*)0x7fff001fef61 = t77;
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
    *(uint8_t*)0x7fff001fef97 = t78;
    *(uint8_t*)0x7fff001fef96 = t79;
    *(uint8_t*)0x7fff001fef95 = t80;
    *(uint8_t*)0x7fff001fef94 = t81;
    *(uint8_t*)0x7fff001fef93 = t82;
    *(uint8_t*)0x7fff001fef92 = t83;
    *(uint8_t*)0x7fff001fef91 = t84;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t85;
    *(uint8_t*)0x7fff001fef9e = t86;
    *(uint8_t*)0x7fff001fef9d = t87;
    *(uint8_t*)0x7fff001fef9c = t88;
    *(uint8_t*)0x7fff001fef9b = t89;
    *(uint8_t*)0x7fff001fef9a = t90;
    *(uint8_t*)0x7fff001fef99 = t91;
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
    *(uint8_t*)0x7fff001fefb7 = t92;
    *(uint8_t*)0x7fff001fefb6 = t93;
    *(uint8_t*)0x7fff001fefb5 = t94;
    *(uint8_t*)0x7fff001fefb4 = t95;
    *(uint8_t*)0x7fff001fefb3 = t96;
    *(uint8_t*)0x7fff001fefb2 = t97;
    *(uint8_t*)0x7fff001fefb1 = t98;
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

    // 0x14039e951: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f54c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f54d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400731e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t71;
    *(uint8_t*)0x7fff001fee36 = t72;
    *(uint8_t*)0x7fff001fee35 = t73;
    *(uint8_t*)0x7fff001fee34 = t74;
    *(uint8_t*)0x7fff001fee33 = t75;
    *(uint8_t*)0x7fff001fee32 = t76;
    *(uint8_t*)0x7fff001fee31 = t77;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400731f7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140073224: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x235346f41b80e91a;

    // 0x14007322e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2835;

    // 0x14007323a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t99;
    *(uint8_t*)0x7fff001fedc6 = t100;
    *(uint8_t*)0x7fff001fedc5 = t101;
    *(uint8_t*)0x7fff001fedc4 = t102;
    *(uint8_t*)0x7fff001fedc3 = t103;
    *(uint8_t*)0x7fff001fedc2 = t104;
    *(uint8_t*)0x7fff001fedc1 = t105;
    *(uint64_t*)0x7fff001fedc0 = v2850;

    // 0x1400732f2: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xf0;
    *(uint8_t*)0x7fff001fee0e = 0x3c;
    *(uint8_t*)0x7fff001fee0d = 0x6e;
    *(uint8_t*)0x7fff001fee0c = 0xc8;
    *(uint8_t*)0x7fff001fee0b = 0xf6;
    *(uint8_t*)0x7fff001fee0a = 0x7;
    *(uint8_t*)0x7fff001fee09 = 0x68;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x140073357: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x64d38bf37116412e;

    // 0x140073364: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3212;

    // 0x1400733da: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x14007341a: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3430;

    // 0x140073461: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa2ab9852014a4a90;

    // 0x140073471: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3540;

    // 0x1400734c2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t106;
    *(uint8_t*)0x7fff001fedde = t107;
    *(uint8_t*)0x7fff001feddd = t108;
    *(uint8_t*)0x7fff001feddc = t109;
    *(uint8_t*)0x7fff001feddb = t110;
    *(uint8_t*)0x7fff001fedda = t111;
    *(uint8_t*)0x7fff001fedd9 = t112;
    *(uint64_t*)0x7fff001fedd8 = v3610;

    // 0x1400734ea: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t113;
    *(uint8_t*)0x7fff001fede6 = t114;
    *(uint8_t*)0x7fff001fede5 = t115;
    *(uint8_t*)0x7fff001fede4 = t116;
    *(uint8_t*)0x7fff001fede3 = t117;
    *(uint8_t*)0x7fff001fede2 = t118;
    *(uint8_t*)0x7fff001fede1 = t119;
    *(uint64_t*)0x7fff001fede0 = v3641;

    // 0x140073507: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3664;

    // 0x14007350f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x51;
    *(uint8_t*)0x7fff001fee16 = 0x9a;
    *(uint8_t*)0x7fff001fee15 = 0x4f;
    *(uint8_t*)0x7fff001fee14 = 0xb0;
    *(uint8_t*)0x7fff001fee13 = 0xa9;
    *(uint8_t*)0x7fff001fee12 = 0xba;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3683;

    // 0x14007351b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t120;
    *(uint8_t*)0x7fff001fedee = t121;
    *(uint8_t*)0x7fff001feded = t122;
    *(uint8_t*)0x7fff001fedec = t123;
    *(uint8_t*)0x7fff001fedeb = t124;
    *(uint8_t*)0x7fff001fedea = t125;
    *(uint8_t*)0x7fff001fede9 = t126;
    *(uint64_t*)0x7fff001fede8 = v3696;

    // 0x140073527: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t127;
    *(uint8_t*)0x7fff001fedf6 = t128;
    *(uint8_t*)0x7fff001fedf5 = t129;
    *(uint8_t*)0x7fff001fedf4 = t130;
    *(uint8_t*)0x7fff001fedf3 = t131;
    *(uint8_t*)0x7fff001fedf2 = t132;
    *(uint8_t*)0x7fff001fedf1 = t133;
    *(uint64_t*)0x7fff001fedf0 = v3709;

    // 0x14007353d: mov word ptr [rcx + r15], bx
    *(uint8_t*)0x7fff001fedb9 = 0x8c;
    *(uint8_t*)0x7fff001fedb8 = 0xe;
    *(uint16_t*)0x7fff001fedb8 = 0x8c0e;

    // 0x1400735a7: mov qword ptr [r15 + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3830;

    // 0x14007366e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x4f;
    *(uint8_t*)0x7fff001fee2e = 0x4d;
    *(uint8_t*)0x7fff001fee2d = 0x89;
    *(uint8_t*)0x7fff001fee2c = 0x7;
    *(uint8_t*)0x7fff001fee2b = 0x28;
    *(uint8_t*)0x7fff001fee2a = 0x58;
    *(uint8_t*)0x7fff001fee29 = 0x3b;
    *(uint64_t*)0x7fff001fee28 = v4039;

    // 0x1400736e5: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x4f;
    *(uint8_t*)0x7fff001fee46 = 0x4d;
    *(uint8_t*)0x7fff001fee45 = 0x89;
    *(uint8_t*)0x7fff001fee44 = 0x7;
    *(uint8_t*)0x7fff001fee43 = 0x28;
    *(uint8_t*)0x7fff001fee42 = 0x58;
    *(uint8_t*)0x7fff001fee41 = 0x3b;
    *(uint64_t*)0x7fff001fee40 = v4166;

    // 0x1400736e9: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t134;
    *(uint8_t*)0x7fff001fee4e = t135;
    *(uint8_t*)0x7fff001fee4d = t136;
    *(uint8_t*)0x7fff001fee4c = t137;
    *(uint8_t*)0x7fff001fee4b = t138;
    *(uint8_t*)0x7fff001fee4a = t139;
    *(uint8_t*)0x7fff001fee49 = t140;
    *(uint64_t*)0x7fff001fee48 = v4158;

    // 0x1400736f2: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t141;
    *(uint8_t*)0x7fff001fee76 = t142;
    *(uint8_t*)0x7fff001fee75 = t143;
    *(uint8_t*)0x7fff001fee74 = t144;
    *(uint8_t*)0x7fff001fee73 = t145;
    *(uint8_t*)0x7fff001fee72 = t146;
    *(uint8_t*)0x7fff001fee71 = t147;
    *(uint64_t*)0x7fff001fee70 = v4190;

    // 0x1400736fb: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t148;
    *(uint8_t*)0x7fff001fef2e = t149;
    *(uint8_t*)0x7fff001fef2d = t150;
    *(uint8_t*)0x7fff001fef2c = t151;
    *(uint8_t*)0x7fff001fef2b = t152;
    *(uint8_t*)0x7fff001fef2a = t153;
    *(uint8_t*)0x7fff001fef29 = t154;
    *(uint64_t*)0x7fff001fef28 = v4203;

    // 0x140073703: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v3868;

    // 0x14007371d: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t155;
    *(uint8_t*)0x7fff001fef46 = t156;
    *(uint8_t*)0x7fff001fef45 = t157;
    *(uint8_t*)0x7fff001fef44 = t158;
    *(uint8_t*)0x7fff001fef43 = t159;
    *(uint8_t*)0x7fff001fef42 = t160;
    *(uint8_t*)0x7fff001fef41 = t161;
    *(uint64_t*)0x7fff001fef40 = v4243;

    // 0x140073745: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t162;
    *(uint8_t*)0x7fff001fef66 = t163;
    *(uint8_t*)0x7fff001fef65 = t164;
    *(uint8_t*)0x7fff001fef64 = t165;
    *(uint8_t*)0x7fff001fef63 = t166;
    *(uint8_t*)0x7fff001fef62 = t167;
    *(uint8_t*)0x7fff001fef61 = t168;
    *(uint64_t*)0x7fff001fef60 = v4278;

    // 0x140073775: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x78;
    *(uint8_t*)0x7fff001fefde = 0xba;
    *(uint8_t*)0x7fff001fefdd = 0xaf;
    *(uint8_t*)0x7fff001fefdc = 0x9;
    *(uint8_t*)0x7fff001fefdb = 0x93;
    *(uint8_t*)0x7fff001fefda = 0xb4;
    *(uint8_t*)0x7fff001fefd9 = 0xad;
    *(uint64_t*)0x7fff001fefd8 = v4333;

    // 0x14048da75: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x14048da7a;

    // 0x14048da82: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x14048da86;

    // 0x4abe: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
