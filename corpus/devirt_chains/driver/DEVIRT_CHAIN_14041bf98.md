# Devirtualized pseudocode — chain driver_14041bf98

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041bf98` |
| seed | `0x950cd9e11932a8f7` |
| insns_emulated | `4000` |
| expected_insns | `271` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1ca6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 286 |
| raw mem_writes | 7962 |
| stmts after lifting | 8248 |
| constant-only writes before fold | 8010 |
| constant-only writes after fold  | 8010 |
| byte-stores coalesced | 55 |
| stmts killed by DCE | 7597 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1ca8
```

## CSE common sub-expressions

```
    t1 = (v2871 - v2833)
    t2 = (v3785 - v3787)
    t3 = extract<63:56>(v2048)
    t4 = extract<55:48>(v2048)
    t5 = extract<47:40>(v2048)
    t6 = extract<39:32>(v2048)
    t7 = extract<31:24>(v2048)
    t8 = extract<23:16>(v2048)
    t9 = extract<15:8>(v2048)
   t10 = extract<63:56>(v2050)
   t11 = extract<55:48>(v2050)
   t12 = extract<47:40>(v2050)
   t13 = extract<39:32>(v2050)
   t14 = extract<31:24>(v2050)
   t15 = extract<23:16>(v2050)
   t16 = extract<15:8>(v2050)
   t17 = extract<63:56>(v2054)
   t18 = extract<55:48>(v2054)
   t19 = extract<47:40>(v2054)
   t20 = extract<39:32>(v2054)
   t21 = extract<31:24>(v2054)
   t22 = extract<23:16>(v2054)
   t23 = extract<15:8>(v2054)
   t24 = extract<63:56>(v2058)
   t25 = extract<55:48>(v2058)
   t26 = extract<47:40>(v2058)
   t27 = extract<39:32>(v2058)
   t28 = extract<31:24>(v2058)
   t29 = extract<23:16>(v2058)
   t30 = extract<15:8>(v2058)
   t31 = extract<63:56>(v2056)
   t32 = extract<55:48>(v2056)
   t33 = extract<47:40>(v2056)
   t34 = extract<39:32>(v2056)
   t35 = extract<31:24>(v2056)
   t36 = extract<23:16>(v2056)
   t37 = extract<15:8>(v2056)
   t38 = extract<63:56>(v2051)
   t39 = extract<55:48>(v2051)
   t40 = extract<47:40>(v2051)
   t41 = extract<39:32>(v2051)
   t42 = extract<31:24>(v2051)
   t43 = extract<23:16>(v2051)
   t44 = extract<15:8>(v2051)
   t45 = extract<63:56>(v2053)
   t46 = extract<55:48>(v2053)
   t47 = extract<47:40>(v2053)
   t48 = extract<39:32>(v2053)
   t49 = extract<31:24>(v2053)
   t50 = extract<23:16>(v2053)
   t51 = extract<15:8>(v2053)
   t52 = extract<63:56>(v2055)
   t53 = extract<55:48>(v2055)
   t54 = extract<47:40>(v2055)
   t55 = extract<39:32>(v2055)
   t56 = extract<31:24>(v2055)
   t57 = extract<23:16>(v2055)
   t58 = extract<15:8>(v2055)
   t59 = extract<63:56>(v2057)
   t60 = extract<55:48>(v2057)
   t61 = extract<47:40>(v2057)
   t62 = extract<39:32>(v2057)
   t63 = extract<31:24>(v2057)
   t64 = extract<23:16>(v2057)
   t65 = extract<15:8>(v2057)
   t66 = extract<63:56>(v2403)
   t67 = extract<55:48>(v2403)
   t68 = extract<47:40>(v2403)
   t69 = extract<39:32>(v2403)
   t70 = extract<31:24>(v2403)
   t71 = extract<23:16>(v2403)
   t72 = extract<15:8>(v2403)
   t73 = extract<63:56>(v2059)
   t74 = extract<55:48>(v2059)
   t75 = extract<47:40>(v2059)
   t76 = extract<39:32>(v2059)
   t77 = extract<31:24>(v2059)
   t78 = extract<23:16>(v2059)
   t79 = extract<15:8>(v2059)
   t80 = extract<63:56>(v2049)
   t81 = extract<55:48>(v2049)
   t82 = extract<47:40>(v2049)
   t83 = extract<39:32>(v2049)
   t84 = extract<31:24>(v2049)
   t85 = extract<23:16>(v2049)
   t86 = extract<15:8>(v2049)
   t87 = extract<63:56>(v2805)
   t88 = extract<55:48>(v2805)
   t89 = extract<47:40>(v2805)
   t90 = extract<39:32>(v2805)
   t91 = extract<31:24>(v2805)
   t92 = extract<23:16>(v2805)
   t93 = extract<15:8>(v2805)
   t94 = extract<63:56>(v2856)
   t95 = extract<55:48>(v2856)
   t96 = extract<47:40>(v2856)
   t97 = extract<39:32>(v2856)
   t98 = extract<31:24>(v2856)
   t99 = extract<23:16>(v2856)
  t100 = extract<15:8>(v2856)
  t101 = extract<63:56>(v3801)
  t102 = extract<55:48>(v3801)
  t103 = extract<47:40>(v3801)
  t104 = extract<39:32>(v3801)
  t105 = extract<31:24>(v3801)
  t106 = extract<23:16>(v3801)
  t107 = extract<15:8>(v3801)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140095216: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416d8e22: mov rbp, rsp
    rbp = v2770;

    // 0x1416d8e29: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416d8e31: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1416d8e3f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1416d8e4b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1416d8e53: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1416d8e6f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1416d8e7f: mov r9, rcx
    r9 = v2869;

    // 0x1416d8e82: sub r9, rax
    r9 = t1;

    // 0x1416d8eb6: add rax, r14
    rax = v2890;

    // 0x1416d8ec3: mov r15, rdx
    r15 = v2902;

    // 0x1416d8ec6: xor r15, r14
    r15 = v2934;

    // 0x1416d8ecd: mov rcx, r15
    rcx = v2945;

    // 0x1416d8ed4: mov r9, r15
    r9 = v2945;

    // 0x1416d8edb: shr r9, cl
    r9 = v2960;

    // 0x1416d8efd: mov r14, rdx
    r14 = v2902;

    // 0x1416d8f00: xor r14, rax
    r14 = v2998;

    // 0x1416d8f07: mov rcx, r14
    rcx = v3009;

    // 0x1416d8f0e: mov r15, r14
    r15 = v3009;

    // 0x1416d8f25: mov rbx, rdx
    rbx = v2902;

    // 0x1416d8f28: xor rbx, r13
    rbx = v3045;

    // 0x1416d8f2f: mov rcx, rbx
    rcx = v3056;

    // 0x1416d8f36: mov r14, rbx
    r14 = v3056;

    // 0x1416d8f58: mov rbx, rdx
    rbx = v2902;

    // 0x1416d8f5b: xor rbx, rax
    rbx = v3107;

    // 0x1416d8f62: mov rcx, rbx
    rcx = v3118;

    // 0x1416d8f69: mov r13, rbx
    r13 = v3118;

    // 0x1416d8fb9: xor rdx, rbx
    rdx = v3216;

    // 0x1416d8fc0: mov rcx, rdx
    rcx = v3225;

    // 0x1416d8fc7: mov r13, rdx
    r13 = v3225;

    // 0x1416d8ff7: mov r15, rdi
    r15 = v2818;

    // 0x1416d9001: mov rcx, r15
    rcx = v3302;

    // 0x1416d9008: mov r13, r15
    r13 = v3302;

    // 0x1416d9025: mov rdx, rdi
    rdx = v2818;

    // 0x1416d902f: mov rcx, rdx
    rcx = v3360;

    // 0x1416d9036: mov r15, rdx
    r15 = v3360;

    // 0x1416d9061: mov r10, rdi
    r10 = v2818;

    // 0x1416d906b: mov rcx, r10
    rcx = v3427;

    // 0x1416d9072: mov r13, r10
    r13 = v3427;

    // 0x1416d90a4: sub r13, r14
    r13 = v3494;

    // 0x1416d90bb: mov rsi, rdi
    rsi = v2818;

    // 0x1416d90c5: mov rcx, rsi
    rcx = v3528;

    // 0x1416d90cc: mov r10, rsi
    r10 = v3528;

    // 0x1416d910a: mov rcx, rdi
    rcx = v3612;

    // 0x1416d9111: mov r11, rdi
    r11 = v3612;

    // 0x1416d9127: mov rcx, r11
    rcx = v3659;

    // 0x1416d912a: sub rcx, r14
    rcx = v3666;

    // 0x1416d912d: sub rcx, r13
    rcx = v3668;

    // 0x1416d9141: mov rdi, qword ptr [rbp - 8]
    rdi = v2792;

    // 0x1416d9145: add r14, rdi
    r14 = v3698;

    // 0x1416d9148: add r14, r13
    r14 = v3700;

    // 0x1416d9158: add rcx, rdx
    rcx = v3718;

    // 0x1416d916f: sub r11, rdx
    r11 = v3748;

    // 0x1416d9183: or rax, r8
    rax = v3487;

    // 0x1416d9186: mov r8, qword ptr [rbp - 0x18]
    r8 = v2805;

    // 0x1416d918a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2856;

    // 0x1416d918e: sub r8, r10
    r8 = t2;

    // 0x1416d9195: add r8, r10
    r8 = v3787;

    // 0x1416d91a4: add r9, rdx
    r9 = v3831;

    // 0x1416d91b4: add rdx, rsi
    rdx = v3849;

    // 0x1416d91bf: or rax, rbx
    rax = v3331;

    // 0x1416d91d0: add rdx, qword ptr [rbp - 0x20]
    rdx = v2820;

    // 0x1416d91e8: pop rbp
    rbp = v2057;

    // 0x1403ff8dd: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v3801;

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

    // 0x1403ff8ed: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t3;
    *(uint8_t*)0x7fff001fee4e = t4;
    *(uint8_t*)0x7fff001fee4d = t5;
    *(uint8_t*)0x7fff001fee4c = t6;
    *(uint8_t*)0x7fff001fee4b = t7;
    *(uint8_t*)0x7fff001fee4a = t8;
    *(uint8_t*)0x7fff001fee49 = t9;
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
    *(uint8_t*)0x7fff001fee77 = t10;
    *(uint8_t*)0x7fff001fee76 = t11;
    *(uint8_t*)0x7fff001fee75 = t12;
    *(uint8_t*)0x7fff001fee74 = t13;
    *(uint8_t*)0x7fff001fee73 = t14;
    *(uint8_t*)0x7fff001fee72 = t15;
    *(uint8_t*)0x7fff001fee71 = t16;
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
    *(uint8_t*)0x7fff001fee97 = t17;
    *(uint8_t*)0x7fff001fee96 = t18;
    *(uint8_t*)0x7fff001fee95 = t19;
    *(uint8_t*)0x7fff001fee94 = t20;
    *(uint8_t*)0x7fff001fee93 = t21;
    *(uint8_t*)0x7fff001fee92 = t22;
    *(uint8_t*)0x7fff001fee91 = t23;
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
    *(uint8_t*)0x7fff001feecf = t24;
    *(uint8_t*)0x7fff001feece = t25;
    *(uint8_t*)0x7fff001feecd = t26;
    *(uint8_t*)0x7fff001feecc = t27;
    *(uint8_t*)0x7fff001feecb = t28;
    *(uint8_t*)0x7fff001feeca = t29;
    *(uint8_t*)0x7fff001feec9 = t30;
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
    *(uint8_t*)0x7fff001fee27 = t31;
    *(uint8_t*)0x7fff001fee26 = t32;
    *(uint8_t*)0x7fff001fee25 = t33;
    *(uint8_t*)0x7fff001fee24 = t34;
    *(uint8_t*)0x7fff001fee23 = t35;
    *(uint8_t*)0x7fff001fee22 = t36;
    *(uint8_t*)0x7fff001fee21 = t37;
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
    *(uint8_t*)0x7fff001fef2f = t38;
    *(uint8_t*)0x7fff001fef2e = t39;
    *(uint8_t*)0x7fff001fef2d = t40;
    *(uint8_t*)0x7fff001fef2c = t41;
    *(uint8_t*)0x7fff001fef2b = t42;
    *(uint8_t*)0x7fff001fef2a = t43;
    *(uint8_t*)0x7fff001fef29 = t44;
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
    *(uint8_t*)0x7fff001fef3f = t45;
    *(uint8_t*)0x7fff001fef3e = t46;
    *(uint8_t*)0x7fff001fef3d = t47;
    *(uint8_t*)0x7fff001fef3c = t48;
    *(uint8_t*)0x7fff001fef3b = t49;
    *(uint8_t*)0x7fff001fef3a = t50;
    *(uint8_t*)0x7fff001fef39 = t51;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t52;
    *(uint8_t*)0x7fff001fef46 = t53;
    *(uint8_t*)0x7fff001fef45 = t54;
    *(uint8_t*)0x7fff001fef44 = t55;
    *(uint8_t*)0x7fff001fef43 = t56;
    *(uint8_t*)0x7fff001fef42 = t57;
    *(uint8_t*)0x7fff001fef41 = t58;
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
    *(uint8_t*)0x7fff001fef67 = t59;
    *(uint8_t*)0x7fff001fef66 = t60;
    *(uint8_t*)0x7fff001fef65 = t61;
    *(uint8_t*)0x7fff001fef64 = t62;
    *(uint8_t*)0x7fff001fef63 = t63;
    *(uint8_t*)0x7fff001fef62 = t64;
    *(uint8_t*)0x7fff001fef61 = t65;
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
    *(uint8_t*)0x7fff001fef97 = t66;
    *(uint8_t*)0x7fff001fef96 = t67;
    *(uint8_t*)0x7fff001fef95 = t68;
    *(uint8_t*)0x7fff001fef94 = t69;
    *(uint8_t*)0x7fff001fef93 = t70;
    *(uint8_t*)0x7fff001fef92 = t71;
    *(uint8_t*)0x7fff001fef91 = t72;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t73;
    *(uint8_t*)0x7fff001fef9e = t74;
    *(uint8_t*)0x7fff001fef9d = t75;
    *(uint8_t*)0x7fff001fef9c = t76;
    *(uint8_t*)0x7fff001fef9b = t77;
    *(uint8_t*)0x7fff001fef9a = t78;
    *(uint8_t*)0x7fff001fef99 = t79;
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
    *(uint8_t*)0x7fff001fefb7 = t80;
    *(uint8_t*)0x7fff001fefb6 = t81;
    *(uint8_t*)0x7fff001fefb5 = t82;
    *(uint8_t*)0x7fff001fefb4 = t83;
    *(uint8_t*)0x7fff001fefb3 = t84;
    *(uint8_t*)0x7fff001fefb2 = t85;
    *(uint8_t*)0x7fff001fefb1 = t86;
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

    // 0x14041bfaf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140095227: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140095238: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416d8e21: push rbp
    *(uint8_t*)0x7fff001fee37 = t59;
    *(uint8_t*)0x7fff001fee36 = t60;
    *(uint8_t*)0x7fff001fee35 = t61;
    *(uint8_t*)0x7fff001fee34 = t62;
    *(uint8_t*)0x7fff001fee33 = t63;
    *(uint8_t*)0x7fff001fee32 = t64;
    *(uint8_t*)0x7fff001fee31 = t65;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416d8e2d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xc3;
    *(uint8_t*)0x7fff001fee2e = 0xc0;
    *(uint8_t*)0x7fff001fee2d = 0x8b;
    *(uint8_t*)0x7fff001fee2c = 0xf2;
    *(uint8_t*)0x7fff001fee2b = 0x7b;
    *(uint8_t*)0x7fff001fee2a = 0x84;
    *(uint8_t*)0x7fff001fee29 = 0x52;
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1416d8e36: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t87;
    *(uint8_t*)0x7fff001fee1e = t88;
    *(uint8_t*)0x7fff001fee1d = t89;
    *(uint8_t*)0x7fff001fee1c = t90;
    *(uint8_t*)0x7fff001fee1b = t91;
    *(uint8_t*)0x7fff001fee1a = t92;
    *(uint8_t*)0x7fff001fee19 = t93;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1416d8e47: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x1416d8e68: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc8ee7d56083da2fc;

    // 0x1416d8e77: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t94;
    *(uint8_t*)0x7fff001fee26 = t95;
    *(uint8_t*)0x7fff001fee25 = t96;
    *(uint8_t*)0x7fff001fee24 = t97;
    *(uint8_t*)0x7fff001fee23 = t98;
    *(uint8_t*)0x7fff001fee22 = t99;
    *(uint8_t*)0x7fff001fee21 = t100;
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x1416d8ee8: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v2902;

    // 0x1416d8fe7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x23d21cca46b975a6;

    // 0x1416d90ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd31225ea9e7db9d5;

    // 0x1416d9198: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc;
    *(uint8_t*)0x7fff001fee46 = 0xd7;
    *(uint8_t*)0x7fff001fee45 = 0x6e;
    *(uint8_t*)0x7fff001fee44 = 0xba;
    *(uint8_t*)0x7fff001fee43 = 0xce;
    *(uint8_t*)0x7fff001fee42 = 0xba;
    *(uint8_t*)0x7fff001fee41 = 0x5d;
    *(uint64_t*)0x7fff001fee40 = v3726;

    // 0x1416d919c: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t101;
    *(uint8_t*)0x7fff001fee4e = t102;
    *(uint8_t*)0x7fff001fee4d = t103;
    *(uint8_t*)0x7fff001fee4c = t104;
    *(uint8_t*)0x7fff001fee4b = t105;
    *(uint8_t*)0x7fff001fee4a = t106;
    *(uint8_t*)0x7fff001fee49 = t107;
    *(uint64_t*)0x7fff001fee48 = v3801;

    // 0x1416d91b7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x6c;
    *(uint8_t*)0x7fff001fefde = 0xec;
    *(uint8_t*)0x7fff001fefdd = 0xf3;
    *(uint8_t*)0x7fff001fefdc = 0xa1;
    *(uint8_t*)0x7fff001fefdb = 0x1a;
    *(uint8_t*)0x7fff001fefda = 0xc;
    *(uint8_t*)0x7fff001fefd9 = 0x68;
    *(uint64_t*)0x7fff001fefd8 = v3857;

    // 0x1403ff8e0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1403ff8e5;

    // 0x1403ff8ed: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ff8f1;

    // 0x1ca6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
