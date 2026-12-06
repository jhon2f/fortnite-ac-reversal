# Devirtualized pseudocode — chain driver_14045ccb7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045ccb7` |
| seed | `0xfd8c816d850563af` |
| insns_emulated | `4000` |
| expected_insns | `614` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x19f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 596 |
| raw mem_writes | 7500 |
| stmts after lifting | 8096 |
| constant-only writes before fold | 7719 |
| constant-only writes after fold  | 7719 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 7158 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x19fa
```

## CSE common sub-expressions

```
    t1 = (v2857 - v2835)
    t2 = (v2859 + v2867)
    t3 = (v2869 - v2841)
    t4 = concat(extract<63:8>(v2053), 0x0)
    t5 = concat(extract<63:8>(v2054), 0x0)
    t6 = (v2859 + v2934)
    t7 = (v2936 - v2841)
    t8 = (v2841 + v2835)
    t9 = zext<?>(v2960)
   t10 = concat(extract<63:8>(v2961), 0x0)
   t11 = extract<63:56>(v2048)
   t12 = extract<55:48>(v2048)
   t13 = extract<47:40>(v2048)
   t14 = extract<39:32>(v2048)
   t15 = extract<31:24>(v2048)
   t16 = extract<23:16>(v2048)
   t17 = extract<15:8>(v2048)
   t18 = extract<63:56>(v2050)
   t19 = extract<55:48>(v2050)
   t20 = extract<47:40>(v2050)
   t21 = extract<39:32>(v2050)
   t22 = extract<31:24>(v2050)
   t23 = extract<23:16>(v2050)
   t24 = extract<15:8>(v2050)
   t25 = extract<63:56>(v2054)
   t26 = extract<55:48>(v2054)
   t27 = extract<47:40>(v2054)
   t28 = extract<39:32>(v2054)
   t29 = extract<31:24>(v2054)
   t30 = extract<23:16>(v2054)
   t31 = extract<15:8>(v2054)
   t32 = extract<63:56>(v2058)
   t33 = extract<55:48>(v2058)
   t34 = extract<47:40>(v2058)
   t35 = extract<39:32>(v2058)
   t36 = extract<31:24>(v2058)
   t37 = extract<23:16>(v2058)
   t38 = extract<15:8>(v2058)
   t39 = extract<63:56>(v2056)
   t40 = extract<55:48>(v2056)
   t41 = extract<47:40>(v2056)
   t42 = extract<39:32>(v2056)
   t43 = extract<31:24>(v2056)
   t44 = extract<23:16>(v2056)
   t45 = extract<15:8>(v2056)
   t46 = extract<63:56>(v2051)
   t47 = extract<55:48>(v2051)
   t48 = extract<47:40>(v2051)
   t49 = extract<39:32>(v2051)
   t50 = extract<31:24>(v2051)
   t51 = extract<23:16>(v2051)
   t52 = extract<15:8>(v2051)
   t53 = extract<63:56>(v2053)
   t54 = extract<55:48>(v2053)
   t55 = extract<47:40>(v2053)
   t56 = extract<39:32>(v2053)
   t57 = extract<31:24>(v2053)
   t58 = extract<23:16>(v2053)
   t59 = extract<15:8>(v2053)
   t60 = extract<63:56>(v2055)
   t61 = extract<55:48>(v2055)
   t62 = extract<47:40>(v2055)
   t63 = extract<39:32>(v2055)
   t64 = extract<31:24>(v2055)
   t65 = extract<23:16>(v2055)
   t66 = extract<15:8>(v2055)
   t67 = extract<63:56>(v2057)
   t68 = extract<55:48>(v2057)
   t69 = extract<47:40>(v2057)
   t70 = extract<39:32>(v2057)
   t71 = extract<31:24>(v2057)
   t72 = extract<23:16>(v2057)
   t73 = extract<15:8>(v2057)
   t74 = extract<63:56>(v2403)
   t75 = extract<55:48>(v2403)
   t76 = extract<47:40>(v2403)
   t77 = extract<39:32>(v2403)
   t78 = extract<31:24>(v2403)
   t79 = extract<23:16>(v2403)
   t80 = extract<15:8>(v2403)
   t81 = extract<63:56>(v2059)
   t82 = extract<55:48>(v2059)
   t83 = extract<47:40>(v2059)
   t84 = extract<39:32>(v2059)
   t85 = extract<31:24>(v2059)
   t86 = extract<23:16>(v2059)
   t87 = extract<15:8>(v2059)
   t88 = extract<63:56>(v2049)
   t89 = extract<55:48>(v2049)
   t90 = extract<47:40>(v2049)
   t91 = extract<39:32>(v2049)
   t92 = extract<31:24>(v2049)
   t93 = extract<23:16>(v2049)
   t94 = extract<15:8>(v2049)
   t95 = extract<31:0>(v2928)
   t96 = extract<63:56>(v2992)
   t97 = extract<55:48>(v2992)
   t98 = extract<47:40>(v2992)
   t99 = extract<39:32>(v2992)
  t100 = extract<31:24>(v2992)
  t101 = extract<23:16>(v2992)
  t102 = extract<15:8>(v2992)
  t103 = extract<63:56>(v4666)
  t104 = extract<55:48>(v4666)
  t105 = extract<47:40>(v4666)
  t106 = extract<39:32>(v4666)
  t107 = extract<31:24>(v4666)
  t108 = extract<23:16>(v4666)
  t109 = extract<15:8>(v4666)
  t110 = extract<63:56>(v4692)
  t111 = extract<55:48>(v4692)
  t112 = extract<47:40>(v4692)
  t113 = extract<39:32>(v4692)
  t114 = extract<31:24>(v4692)
  t115 = extract<23:16>(v4692)
  t116 = extract<15:8>(v4692)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e2aed5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14245cc29: mov rbp, rsp
    rbp = v2809;

    // 0x14245cc33: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14245cc3b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14245cc43: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14245cc4b: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x14245cc6f: sub r8, rsi
    r8 = t1;

    // 0x14245cc79: lea r10, [r8 + rdx]
    r10 = t2;

    // 0x14245cc7d: sub r10, r15
    r10 = t3;

    // 0x14245cc91: seta r13b
    r13 = t4;

    // 0x14245ccb8: setb r14b
    r14 = t5;

    // 0x14245ccc7: add r8, r11
    r8 = t6;

    // 0x14245ccca: sub r8, r15
    r8 = t7;

    // 0x14245cccd: add r15, rsi
    r15 = t8;

    // 0x14245ccd0: mov esi, r14d
    rsi = t9;

    // 0x14245ccd3: or sil, r13b
    rsi = t10;

    // 0x14245ccda: sub r8, r10
    r8 = v2944;

    // 0x14245cce1: add r15, r10
    r15 = v2952;

    // 0x14245cce4: add r15, r8
    r15 = v2984;

    // 0x14245cd15: sub r8, rdx
    r8 = v3058;

    // 0x14245cd1f: add r10, rdx
    r10 = v3078;

    // 0x14245cd22: add r10, r8
    r10 = v3086;

    // 0x14245cd33: mov r8, rax
    r8 = v2833;

    // 0x14245cd36: xor r8, rdx
    r8 = v3113;

    // 0x14245cd3d: mov rcx, r8
    rcx = v3124;

    // 0x14245cd44: mov rsi, r8
    rsi = v3124;

    // 0x14245cd58: mov r11, rax
    r11 = v2833;

    // 0x14245cd5b: xor r11, r10
    r11 = v3153;

    // 0x14245cd62: mov rcx, r11
    rcx = v3164;

    // 0x14245cd69: mov r14, r11
    r14 = v3164;

    // 0x14245cd9b: mov r10, rax
    r10 = v2833;

    // 0x14245cd9e: xor r10, r8
    r10 = v3232;

    // 0x14245cda5: mov rcx, r10
    rcx = v3243;

    // 0x14245cdac: mov r11, r10
    r11 = v3243;

    // 0x14245cdb3: shr r11, cl
    r11 = v3258;

    // 0x14245cdd7: mov r11, rax
    r11 = v2833;

    // 0x14245cdda: xor r11, r8
    r11 = v3299;

    // 0x14245cde1: mov rcx, r11
    rcx = v3310;

    // 0x14245cde8: mov r14, r11
    r14 = v3310;

    // 0x14245ce1d: mov r11, rax
    r11 = v2833;

    // 0x14245ce20: xor r11, r10
    r11 = v3382;

    // 0x14245ce27: mov rcx, r11
    rcx = v3393;

    // 0x14245ce2e: mov r14, r11
    r14 = v3393;

    // 0x14245ce55: mov r15, rsi
    r15 = v3457;

    // 0x14245ce62: mov r11, rax
    r11 = v2833;

    // 0x14245ce65: xor r11, r10
    r11 = v3461;

    // 0x14245ce6c: mov rcx, r11
    rcx = v3472;

    // 0x14245ce73: mov rsi, r11
    rsi = v3472;

    // 0x14245ce98: mov r10, rax
    r10 = v2833;

    // 0x14245ce9b: xor r10, r8
    r10 = v3530;

    // 0x14245cea2: mov rcx, r10
    rcx = v3541;

    // 0x14245cea9: mov r14, r10
    r14 = v3541;

    // 0x14245ced1: sub r11, rdx
    r11 = v3605;

    // 0x14245ced4: imul r11, rcx
    r11 = v3607;

    // 0x14245cef6: mov r14, rax
    r14 = v2833;

    // 0x14245cef9: xor r14, r10
    r14 = v3639;

    // 0x14245cf00: mov rcx, r14
    rcx = v3650;

    // 0x14245cf07: mov r13, r14
    r13 = v3650;

    // 0x14245cf3d: mov r14, rax
    r14 = v2833;

    // 0x14245cf40: xor r14, r8
    r14 = v3719;

    // 0x14245cf47: mov rcx, r14
    rcx = v3730;

    // 0x14245cf4e: mov r13, r14
    r13 = v3730;

    // 0x14245cf79: mov r15, r8
    r15 = v3801;

    // 0x14245cf8a: xor rax, r14
    rax = v3809;

    // 0x14245cf91: mov rcx, rax
    rcx = v3818;

    // 0x14245cf98: mov r8, r12
    r8 = v2673;

    // 0x14245cf9b: mov r12, rax
    r12 = v3818;

    // 0x14245cfac: mov rcx, r15
    rcx = v3851;

    // 0x14245cfc4: add r11, rdx
    r11 = v3615;

    // 0x14245cfc7: mov rax, r12
    rax = v3882;

    // 0x14245cfe1: add r15, r11
    r15 = v3900;

    // 0x14245cfec: mov rax, r15
    rax = v3939;

    // 0x14245cff2: mov rdx, rax
    rdx = v3962;

    // 0x14245cff9: sub rax, rdx
    rax = v3962;

    // 0x14245cffc: mov rsi, rdx
    rsi = v3972;

    // 0x14245cfff: mov rdi, qword ptr [r8 + 0x1a8]
    rdi = v2755;

    // 0x14245d010: mov rbx, rdi
    rbx = v3986;

    // 0x14245d01a: mov rcx, rbx
    rcx = v3999;

    // 0x14245d021: mov r10, rbx
    r10 = v3999;

    // 0x14245d038: mov r13, rcx
    r13 = v4030;

    // 0x14245d04c: mov rbx, rdi
    rbx = v3986;

    // 0x14245d056: mov rcx, rbx
    rcx = v4062;

    // 0x14245d05d: mov rax, rbx
    rax = v4062;

    // 0x14245d088: mov rbx, rdi
    rbx = v3986;

    // 0x14245d092: mov rcx, rbx
    rcx = v4129;

    // 0x14245d099: mov r14, rbx
    r14 = v4129;

    // 0x14245d0e5: mov r10, rdi
    r10 = v3986;

    // 0x14245d0ef: mov rcx, r10
    rcx = v4246;

    // 0x14245d0f6: mov r11, r10
    r11 = v4246;

    // 0x14245d12b: mov r10, rdi
    r10 = v3986;

    // 0x14245d135: mov rcx, r10
    rcx = v4330;

    // 0x14245d13c: mov rdx, r10
    rdx = v4330;

    // 0x14245d15e: mov r9, rdx
    r9 = v4390;

    // 0x14245d164: sub r9, rsi
    r9 = v4410;

    // 0x14245d167: mov r12, rsi
    r12 = v3984;

    // 0x14245d16a: sub r9, r13
    r9 = v4418;

    // 0x14245d177: mov r11, rdi
    r11 = v3986;

    // 0x14245d181: mov rcx, r11
    rcx = v4447;

    // 0x14245d188: mov rax, r11
    rax = v4447;

    // 0x14245d1b0: mov r10, rdi
    r10 = v3986;

    // 0x14245d1ba: mov rcx, r10
    rcx = v4508;

    // 0x14245d1c1: mov r13, r10
    r13 = v4508;

    // 0x14245d1df: mov r10, rdi
    r10 = v3986;

    // 0x14245d1e9: mov rcx, r10
    rcx = v4566;

    // 0x14245d1f0: mov r11, r10
    r11 = v4566;

    // 0x14245d229: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x14245d230: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x14245d238: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x14245d243: mov r10, qword ptr [r8 + 0x158]
    r10 = v2059;

    // 0x14245d24a: mov r11, qword ptr [r8 + 0x198]
    r11 = v2729;

    // 0x14245d25b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2992;

    // 0x14245d274: mov rsi, rdi
    rsi = v3986;

    // 0x14245d27e: mov rcx, rsi
    rcx = v4726;

    // 0x14245d285: mov rdx, rsi
    rdx = v4726;

    // 0x14245d299: mov r9, qword ptr [rbp - 0x20]
    r9 = v3094;

    // 0x14245d2c8: mov r8, rcx
    r8 = v4811;

    // 0x14245d2e0: mov rcx, rdi
    rcx = v4840;

    // 0x14245d2e7: mov rax, rdi
    rax = v4840;

    // 0x14245d2ee: shr rax, cl
    rax = v4855;

    // 0x14245d305: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4653;

    // 0x14245d316: sub rax, r12
    rax = v4918;

    // 0x14245d319: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4211;

    // 0x14245d31d: sub rax, rsi
    rax = v4926;

    // 0x14245d320: sub rax, rbx
    rax = v4936;

    // 0x14245d333: add r15, r12
    r15 = v4962;

    // 0x14245d336: add r15, rsi
    r15 = v4970;

    // 0x14245d339: add r15, rbx
    r15 = v4978;

    // 0x14245d34d: add rax, rcx
    rax = v4996;

    // 0x14245d35e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3501;

    // 0x14245d373: add rax, rsi
    rax = v5035;

    // 0x14245d376: imul rax, qword ptr [rbp - 0x30]
    rax = v5037;

    // 0x14245d38f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3851;

    // 0x14245d39a: sub rsi, r12
    rsi = v5060;

    // 0x14245d39d: mov rbx, rsi
    rbx = v5084;

    // 0x14245d3a0: mov rax, qword ptr [rbp - 0x80]
    rax = v3947;

    // 0x14245d3bd: or rcx, rax
    rcx = v5131;

    // 0x14245d3c0: or rcx, rdi
    rcx = v5078;

    // 0x14245d3c3: mov r10, qword ptr [rbp - 0x58]
    r10 = v4666;

    // 0x14245d3c7: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4700;

    // 0x14245d3cb: sub r10, rdi
    r10 = v5147;

    // 0x14245d3d2: sub r11, rdi
    r11 = v4694;

    // 0x14245d3d9: sub r11, rcx
    r11 = v5163;

    // 0x14245d3dc: sub r10, rcx
    r10 = v5151;

    // 0x14245d3df: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4198;

    // 0x14245d3e7: add r15, r11
    r15 = v5191;

    // 0x14245d3ea: sub r10, r11
    r10 = v5181;

    // 0x14245d402: mov r8, qword ptr [rbp - 0x40]
    r8 = v3882;

    // 0x14245d40d: imul r13, rax
    r13 = v5238;

    // 0x14245d41f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4679;

    // 0x14245d423: add r11, rcx
    r11 = v5258;

    // 0x14245d43e: sub rsi, rbx
    rsi = v5084;

    // 0x14245d452: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4653;

    // 0x14245d459: add rax, rdx
    rax = v5316;

    // 0x14245d469: mov r14, qword ptr [rbp - 0x50]
    r14 = v4361;

    // 0x14245d471: sub rsi, r8
    rsi = v5292;

    // 0x14245d485: mov r9, qword ptr [rbp - 0x48]
    r9 = v4811;

    // 0x14245d489: or r14, r9
    r14 = v5370;

    // 0x14245d490: add r10, r15
    r10 = v5195;

    // 0x14245d493: mov r15, qword ptr [rbp - 0x68]
    r15 = v3831;

    // 0x14245d497: mov r14, qword ptr [rbp - 0x10]
    r14 = v5008;

    // 0x14245d4a2: add rax, rcx
    rax = v5324;

    // 0x14245d4b2: mov rax, qword ptr [rbp - 0x40]
    rax = v3882;

    // 0x14245d4bc: add rax, rdx
    rax = v5445;

    // 0x14245d4bf: add rax, rcx
    rax = v5453;

    // 0x14245d4c2: mov rcx, rax
    rcx = v5461;

    // 0x14245d4d6: add rax, r14
    rax = v5473;

    // 0x14245d4f8: add rcx, rax
    rcx = v5510;

    // 0x14245d502: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4390;

    // 0x14245d516: mov rdx, rcx
    rdx = v5533;

    // 0x14245d52a: add rcx, rax
    rcx = v5555;

    // 0x14245d534: mov rax, qword ptr [rbp - 0x20]
    rax = v4899;

    // 0x14245d53f: sub rsi, rdi
    rsi = v5348;

    // 0x14245d557: add r11, r12
    r11 = v5621;

    // 0x14245d55a: add r11, qword ptr [rbp - 0x18]
    r11 = v5629;

    // 0x14245d55e: add r11, r8
    r11 = v5637;

    // 0x14245d561: add r11, rdi
    r11 = v5645;

    // 0x14245d564: add r11, rax
    r11 = v5653;

    // 0x14245d578: mov r12, r15
    r12 = v5391;

    // 0x14245d582: pop rbp
    rbp = v2057;

    // 0x1403b3145: mov rsp, r12
    rsp = v5687;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5383;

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
    rax = v2406;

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

    // 0x1403b3155: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t11;
    *(uint8_t*)0x7fff001fee4e = t12;
    *(uint8_t*)0x7fff001fee4d = t13;
    *(uint8_t*)0x7fff001fee4c = t14;
    *(uint8_t*)0x7fff001fee4b = t15;
    *(uint8_t*)0x7fff001fee4a = t16;
    *(uint8_t*)0x7fff001fee49 = t17;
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
    *(uint8_t*)0x7fff001fee77 = t18;
    *(uint8_t*)0x7fff001fee76 = t19;
    *(uint8_t*)0x7fff001fee75 = t20;
    *(uint8_t*)0x7fff001fee74 = t21;
    *(uint8_t*)0x7fff001fee73 = t22;
    *(uint8_t*)0x7fff001fee72 = t23;
    *(uint8_t*)0x7fff001fee71 = t24;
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
    *(uint8_t*)0x7fff001fee97 = t25;
    *(uint8_t*)0x7fff001fee96 = t26;
    *(uint8_t*)0x7fff001fee95 = t27;
    *(uint8_t*)0x7fff001fee94 = t28;
    *(uint8_t*)0x7fff001fee93 = t29;
    *(uint8_t*)0x7fff001fee92 = t30;
    *(uint8_t*)0x7fff001fee91 = t31;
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
    *(uint8_t*)0x7fff001feecf = t32;
    *(uint8_t*)0x7fff001feece = t33;
    *(uint8_t*)0x7fff001feecd = t34;
    *(uint8_t*)0x7fff001feecc = t35;
    *(uint8_t*)0x7fff001feecb = t36;
    *(uint8_t*)0x7fff001feeca = t37;
    *(uint8_t*)0x7fff001feec9 = t38;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t39;
    *(uint8_t*)0x7fff001fee26 = t40;
    *(uint8_t*)0x7fff001fee25 = t41;
    *(uint8_t*)0x7fff001fee24 = t42;
    *(uint8_t*)0x7fff001fee23 = t43;
    *(uint8_t*)0x7fff001fee22 = t44;
    *(uint8_t*)0x7fff001fee21 = t45;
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
    *(uint8_t*)0x7fff001fef2f = t46;
    *(uint8_t*)0x7fff001fef2e = t47;
    *(uint8_t*)0x7fff001fef2d = t48;
    *(uint8_t*)0x7fff001fef2c = t49;
    *(uint8_t*)0x7fff001fef2b = t50;
    *(uint8_t*)0x7fff001fef2a = t51;
    *(uint8_t*)0x7fff001fef29 = t52;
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
    *(uint8_t*)0x7fff001fef3f = t53;
    *(uint8_t*)0x7fff001fef3e = t54;
    *(uint8_t*)0x7fff001fef3d = t55;
    *(uint8_t*)0x7fff001fef3c = t56;
    *(uint8_t*)0x7fff001fef3b = t57;
    *(uint8_t*)0x7fff001fef3a = t58;
    *(uint8_t*)0x7fff001fef39 = t59;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t60;
    *(uint8_t*)0x7fff001fef46 = t61;
    *(uint8_t*)0x7fff001fef45 = t62;
    *(uint8_t*)0x7fff001fef44 = t63;
    *(uint8_t*)0x7fff001fef43 = t64;
    *(uint8_t*)0x7fff001fef42 = t65;
    *(uint8_t*)0x7fff001fef41 = t66;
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
    *(uint8_t*)0x7fff001fef67 = t67;
    *(uint8_t*)0x7fff001fef66 = t68;
    *(uint8_t*)0x7fff001fef65 = t69;
    *(uint8_t*)0x7fff001fef64 = t70;
    *(uint8_t*)0x7fff001fef63 = t71;
    *(uint8_t*)0x7fff001fef62 = t72;
    *(uint8_t*)0x7fff001fef61 = t73;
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
    *(uint8_t*)0x7fff001fef97 = t74;
    *(uint8_t*)0x7fff001fef96 = t75;
    *(uint8_t*)0x7fff001fef95 = t76;
    *(uint8_t*)0x7fff001fef94 = t77;
    *(uint8_t*)0x7fff001fef93 = t78;
    *(uint8_t*)0x7fff001fef92 = t79;
    *(uint8_t*)0x7fff001fef91 = t80;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t81;
    *(uint8_t*)0x7fff001fef9e = t82;
    *(uint8_t*)0x7fff001fef9d = t83;
    *(uint8_t*)0x7fff001fef9c = t84;
    *(uint8_t*)0x7fff001fef9b = t85;
    *(uint8_t*)0x7fff001fef9a = t86;
    *(uint8_t*)0x7fff001fef99 = t87;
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
    *(uint8_t*)0x7fff001fefb7 = t88;
    *(uint8_t*)0x7fff001fefb6 = t89;
    *(uint8_t*)0x7fff001fefb5 = t90;
    *(uint8_t*)0x7fff001fefb4 = t91;
    *(uint8_t*)0x7fff001fefb3 = t92;
    *(uint8_t*)0x7fff001fefb2 = t93;
    *(uint8_t*)0x7fff001fefb1 = t94;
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

    // 0x14045ccce: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e2aee6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e2aef4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141e2af06: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141e2af18: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141e2af2d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14245cc28: push rbp
    *(uint8_t*)0x7fff001fee37 = t67;
    *(uint8_t*)0x7fff001fee36 = t68;
    *(uint8_t*)0x7fff001fee35 = t69;
    *(uint8_t*)0x7fff001fee34 = t70;
    *(uint8_t*)0x7fff001fee33 = t71;
    *(uint8_t*)0x7fff001fee32 = t72;
    *(uint8_t*)0x7fff001fee31 = t73;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14245cc8e: cmp r9, r11
    *(bytes<0>*)<sym> = 0xd40a7e9887786bb8;

    // 0x14245cca5: cmp r9, r11
    *(bytes<0>*)<sym> = 0xb43d3fcb5685a92;

    // 0x14245ccb5: cmp r9, r11
    *(bytes<0>*)<sym> = 0xb43d3fcb5685a91;

    // 0x14245ccbc: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14245ccd0: mov esi, r14d
    *(bytes<0>*)<sym> = t95;

    // 0x14245cce7: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t96;
    *(uint8_t*)0x7fff001fee0e = t97;
    *(uint8_t*)0x7fff001fee0d = t98;
    *(uint8_t*)0x7fff001fee0c = t99;
    *(uint8_t*)0x7fff001fee0b = t100;
    *(uint8_t*)0x7fff001fee0a = t101;
    *(uint8_t*)0x7fff001fee09 = t102;
    *(uint64_t*)0x7fff001fee08 = v2992;

    // 0x14245cd25: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3094;

    // 0x14245ce4e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd6bced85b065452;

    // 0x14245ce80: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3501;

    // 0x14245cec3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3587;

    // 0x14245cee8: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14245cf28: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14245cf72: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfc267758b7802b19;

    // 0x14245cf7c: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14245cfaf: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3851;

    // 0x14245cfc0: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x21;
    *(uint8_t*)0x7fff001fedf6 = 0x1;
    *(uint8_t*)0x7fff001fedf5 = 0x73;
    *(uint8_t*)0x7fff001fedf4 = 0xd6;
    *(uint8_t*)0x7fff001fedf3 = 0x61;
    *(uint8_t*)0x7fff001fedf2 = 0x43;
    *(uint8_t*)0x7fff001fedf1 = 0x81;
    *(uint64_t*)0x7fff001fedf0 = v3882;

    // 0x14245cfe8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3947;

    // 0x14245d0ba: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x7d;

    // 0x14245d0c9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4198;

    // 0x14245d0d1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4211;

    // 0x14245d11a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x129ba0edbd057375;

    // 0x14245d14c: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4361;

    // 0x14245d15a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x67;
    *(uint8_t*)0x7fff001fedbe = 0x3;
    *(uint8_t*)0x7fff001fedbd = 0x4c;
    *(uint8_t*)0x7fff001fedbc = 0xc3;
    *(uint8_t*)0x7fff001fedbb = 0xb3;
    *(uint8_t*)0x7fff001fedba = 0x5d;
    *(uint8_t*)0x7fff001fedb9 = 0x6a;
    *(uint64_t*)0x7fff001fedb8 = v4390;

    // 0x14245d225: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v3831;

    // 0x14245d22c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x24;
    *(uint8_t*)0x7fff001fedfe = 0x92;
    *(uint8_t*)0x7fff001fedfd = 0x34;
    *(uint8_t*)0x7fff001fedfc = 0xf0;
    *(uint8_t*)0x7fff001fedfb = 0x19;
    *(uint8_t*)0x7fff001fedfa = 0x58;
    *(uint8_t*)0x7fff001fedf9 = 0x91;
    *(uint64_t*)0x7fff001fedf8 = v4653;

    // 0x14245d234: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t103;
    *(uint8_t*)0x7fff001fedde = t104;
    *(uint8_t*)0x7fff001feddd = t105;
    *(uint8_t*)0x7fff001feddc = t106;
    *(uint8_t*)0x7fff001feddb = t107;
    *(uint8_t*)0x7fff001fedda = t108;
    *(uint8_t*)0x7fff001fedd9 = t109;
    *(uint64_t*)0x7fff001fedd8 = v4666;

    // 0x14245d23f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v4679;

    // 0x14245d263: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4700;

    // 0x14245d29d: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff00f = t110;
    *(uint8_t*)0x7fff001ff00e = t111;
    *(uint8_t*)0x7fff001ff00d = t112;
    *(uint8_t*)0x7fff001ff00c = t113;
    *(uint8_t*)0x7fff001ff00b = t114;
    *(uint8_t*)0x7fff001ff00a = t115;
    *(uint8_t*)0x7fff001ff009 = t116;
    *(uint64_t*)0x7fff001ff008 = v4692;

    // 0x14245d2b8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x52aeef8f5b118635;

    // 0x14245d2cb: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4811;

    // 0x14245d30f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xa5;
    *(uint8_t*)0x7fff001fee16 = 0x81;
    *(uint8_t*)0x7fff001fee15 = 0x49;
    *(uint8_t*)0x7fff001fee14 = 0x20;
    *(uint8_t*)0x7fff001fee13 = 0x83;
    *(uint8_t*)0x7fff001fee12 = 0x6d;
    *(uint8_t*)0x7fff001fee11 = 0xdb;
    *(uint64_t*)0x7fff001fee10 = v4899;

    // 0x14245d350: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x91;
    *(uint8_t*)0x7fff001fee26 = 0xd1;
    *(uint8_t*)0x7fff001fee25 = 0x3f;
    *(uint8_t*)0x7fff001fee24 = 0x9e;
    *(uint8_t*)0x7fff001fee23 = 0x5a;
    *(uint8_t*)0x7fff001fee22 = 0x85;
    *(uint8_t*)0x7fff001fee21 = 0x41;
    *(uint64_t*)0x7fff001fee20 = v5008;

    // 0x14245d37b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xfd;
    *(uint8_t*)0x7fff001fee06 = 0xe0;
    *(uint8_t*)0x7fff001fee05 = 0xee;
    *(uint8_t*)0x7fff001fee04 = 0xcb;
    *(uint8_t*)0x7fff001fee03 = 0xdf;
    *(uint8_t*)0x7fff001fee02 = 0x23;
    *(uint8_t*)0x7fff001fee01 = 0x5a;
    *(uint64_t*)0x7fff001fee00 = v5045;

    // 0x14245d3a8: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5096;

    // 0x14245d49b: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = 0x91;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0x3f;
    *(uint8_t*)0x7fff001fee44 = 0x9e;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0x85;
    *(uint8_t*)0x7fff001fee41 = 0x41;
    *(uint64_t*)0x7fff001fee40 = v5393;

    // 0x14245d49e: mov qword ptr [r15 + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5383;

    // 0x14245d4d9: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfb;
    *(uint8_t*)0x7fff001fefde = 0xdf;
    *(uint8_t*)0x7fff001fefdd = 0xdb;
    *(uint8_t*)0x7fff001fefdc = 0xf4;
    *(uint8_t*)0x7fff001fefdb = 0xc2;
    *(uint8_t*)0x7fff001fefda = 0x18;
    *(uint8_t*)0x7fff001fefd9 = 0x4d;
    *(uint64_t*)0x7fff001fefd8 = v5485;

    // 0x14245d4fb: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x36;
    *(uint8_t*)0x7fff001fefe6 = 0x61;
    *(uint8_t*)0x7fff001fefe5 = 0x4b;
    *(uint8_t*)0x7fff001fefe4 = 0xcf;
    *(uint8_t*)0x7fff001fefe3 = 0xaa;
    *(uint8_t*)0x7fff001fefe2 = 0x4;
    *(uint8_t*)0x7fff001fefe1 = 0xdb;
    *(uint64_t*)0x7fff001fefe0 = v5512;

    // 0x14245d52d: mov qword ptr [r15 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xc7;
    *(uint8_t*)0x7fff001fefee = 0x68;
    *(uint8_t*)0x7fff001fefed = 0xe0;
    *(uint8_t*)0x7fff001fefec = 0x8e;
    *(uint8_t*)0x7fff001fefeb = 0xc5;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0xb6;
    *(uint64_t*)0x7fff001fefe8 = v5567;

    // 0x14245d538: mov qword ptr [r15 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xa5;
    *(uint8_t*)0x7fff001feff6 = 0x81;
    *(uint8_t*)0x7fff001feff5 = 0x49;
    *(uint8_t*)0x7fff001feff4 = 0x20;
    *(uint8_t*)0x7fff001feff3 = 0x83;
    *(uint8_t*)0x7fff001feff2 = 0x6d;
    *(uint8_t*)0x7fff001feff1 = 0xdb;
    *(uint64_t*)0x7fff001feff0 = v5586;

    // 0x1403b3148: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1403b314d;

    // 0x1403b3155: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3159;

    // 0x19f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
