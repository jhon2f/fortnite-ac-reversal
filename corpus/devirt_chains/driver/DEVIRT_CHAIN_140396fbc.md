# Devirtualized pseudocode — chain driver_140396fbc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140396fbc` |
| seed | `0x2bee9b5009adce3b` |
| insns_emulated | `10000` |
| expected_insns | `319` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4b26` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 325 |
| raw mem_writes | 19947 |
| stmts after lifting | 20272 |
| constant-only writes before fold | 19948 |
| constant-only writes after fold  | 19948 |
| byte-stores coalesced | 64 |
| stmts killed by DCE | 19488 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4b28
```

## CSE common sub-expressions

```
    t1 = (v2897 - v2831)
    t2 = (v3399 ^ v3397)
    t3 = (v3401 * v3397)
    t4 = (v3412 >> 0x3c)
    t5 = (v3421 >> 0x20)
    t6 = (v3423 >> (zext<64>(extract<7:0>(v3414)) & 0x3f))
    t7 = (v3439 ^ v3437)
    t8 = (v3441 * v3437)
    t9 = (v3452 >> 0x3c)
   t10 = (v3461 >> 0x20)
   t11 = (v3463 >> (zext<64>(extract<7:0>(v3454)) & 0x3f))
   t12 = (v3430 ^ v3408)
   t13 = (v3477 * v3397)
   t14 = (v3470 ^ v3448)
   t15 = (v3488 * v3437)
   t16 = (v3484 ^ v3495)
   t17 = (v3506 ^ v3499)
   t18 = (v3517 ^ v3515)
   t19 = (v3519 * v3515)
   t20 = (v3530 >> 0x3c)
   t21 = (v3539 >> 0x20)
   t22 = (v3541 >> (zext<64>(extract<7:0>(v3532)) & 0x3f))
   t23 = (v3548 ^ v3526)
   t24 = (v3555 * v3515)
   t25 = (v3562 ^ v3495)
   t26 = (v3573 ^ v3566)
   t27 = (v3575 | v3508)
   t28 = concat(extract<63:8>(v3508), ((v3614 == 1) ? 0x1 : 0x0))
   t29 = (v3620 ^ v3618)
   t30 = (v3622 * v3618)
   t31 = (v3633 >> 0x3c)
   t32 = (v3642 >> 0x20)
   t33 = (v3644 >> (zext<64>(extract<7:0>(v3635)) & 0x3f))
   t34 = (v3651 ^ v3629)
   t35 = (v3658 * v3618)
   t36 = (v3665 ^ v3495)
   t37 = concat(0x0, ((v3698 == 1) ? 0x1 : 0x0))
   t38 = (v2872 ^ v3711)
   t39 = (v3713 * v3711)
   t40 = (v3724 >> 0x3c)
   t41 = (v3733 >> 0x20)
   t42 = (v3735 >> (zext<64>(extract<7:0>(v3726)) & 0x3f))
   t43 = (v3742 ^ v3720)
   t44 = (v3749 * v3711)
   t45 = (v3756 ^ v3495)
   t46 = (v3783 + v3760)
   t47 = (v3825 + v3817)
   t48 = (v3887 + v3879)
   t49 = (v3908 - v3910)
   t50 = extract<63:56>(v2048)
   t51 = extract<55:48>(v2048)
   t52 = extract<47:40>(v2048)
   t53 = extract<39:32>(v2048)
   t54 = extract<31:24>(v2048)
   t55 = extract<23:16>(v2048)
   t56 = extract<15:8>(v2048)
   t57 = extract<63:56>(v2050)
   t58 = extract<55:48>(v2050)
   t59 = extract<47:40>(v2050)
   t60 = extract<39:32>(v2050)
   t61 = extract<31:24>(v2050)
   t62 = extract<23:16>(v2050)
   t63 = extract<15:8>(v2050)
   t64 = extract<63:56>(v2054)
   t65 = extract<55:48>(v2054)
   t66 = extract<47:40>(v2054)
   t67 = extract<39:32>(v2054)
   t68 = extract<31:24>(v2054)
   t69 = extract<23:16>(v2054)
   t70 = extract<15:8>(v2054)
   t71 = extract<63:56>(v2058)
   t72 = extract<55:48>(v2058)
   t73 = extract<47:40>(v2058)
   t74 = extract<39:32>(v2058)
   t75 = extract<31:24>(v2058)
   t76 = extract<23:16>(v2058)
   t77 = extract<15:8>(v2058)
   t78 = extract<63:56>(v2056)
   t79 = extract<55:48>(v2056)
   t80 = extract<47:40>(v2056)
   t81 = extract<39:32>(v2056)
   t82 = extract<31:24>(v2056)
   t83 = extract<23:16>(v2056)
   t84 = extract<15:8>(v2056)
   t85 = extract<63:56>(v2051)
   t86 = extract<55:48>(v2051)
   t87 = extract<47:40>(v2051)
   t88 = extract<39:32>(v2051)
   t89 = extract<31:24>(v2051)
   t90 = extract<23:16>(v2051)
   t91 = extract<15:8>(v2051)
   t92 = extract<63:56>(v2053)
   t93 = extract<55:48>(v2053)
   t94 = extract<47:40>(v2053)
   t95 = extract<39:32>(v2053)
   t96 = extract<31:24>(v2053)
   t97 = extract<23:16>(v2053)
   t98 = extract<15:8>(v2053)
   t99 = extract<63:56>(v2055)
  t100 = extract<55:48>(v2055)
  t101 = extract<47:40>(v2055)
  t102 = extract<39:32>(v2055)
  t103 = extract<31:24>(v2055)
  t104 = extract<23:16>(v2055)
  t105 = extract<15:8>(v2055)
  t106 = extract<63:56>(v2057)
  t107 = extract<55:48>(v2057)
  t108 = extract<47:40>(v2057)
  t109 = extract<39:32>(v2057)
  t110 = extract<31:24>(v2057)
  t111 = extract<23:16>(v2057)
  t112 = extract<15:8>(v2057)
  t113 = extract<63:56>(v2403)
  t114 = extract<55:48>(v2403)
  t115 = extract<47:40>(v2403)
  t116 = extract<39:32>(v2403)
  t117 = extract<31:24>(v2403)
  t118 = extract<23:16>(v2403)
  t119 = extract<15:8>(v2403)
  t120 = extract<63:56>(v2059)
  t121 = extract<55:48>(v2059)
  t122 = extract<47:40>(v2059)
  t123 = extract<39:32>(v2059)
  t124 = extract<31:24>(v2059)
  t125 = extract<23:16>(v2059)
  t126 = extract<15:8>(v2059)
  t127 = extract<63:56>(v2049)
  t128 = extract<55:48>(v2049)
  t129 = extract<47:40>(v2049)
  t130 = extract<39:32>(v2049)
  t131 = extract<31:24>(v2049)
  t132 = extract<23:16>(v2049)
  t133 = extract<15:8>(v2049)
  t134 = extract<63:56>(v2805)
  t135 = extract<55:48>(v2805)
  t136 = extract<47:40>(v2805)
  t137 = extract<39:32>(v2805)
  t138 = extract<31:24>(v2805)
  t139 = extract<23:16>(v2805)
  t140 = extract<15:8>(v2805)
  t141 = extract<63:56>(v2818)
  t142 = extract<55:48>(v2818)
  t143 = extract<47:40>(v2818)
  t144 = extract<39:32>(v2818)
  t145 = extract<31:24>(v2818)
  t146 = extract<23:16>(v2818)
  t147 = extract<15:8>(v2818)
  t148 = extract<63:56>(v2859)
  t149 = extract<55:48>(v2859)
  t150 = extract<47:40>(v2859)
  t151 = extract<39:32>(v2859)
  t152 = extract<31:24>(v2859)
  t153 = extract<23:16>(v2859)
  t154 = extract<15:8>(v2859)
  t155 = (v3676 - v3683)
  t156 = extract<63:56>(v3924)
  t157 = extract<55:48>(v3924)
  t158 = extract<47:40>(v3924)
  t159 = extract<39:32>(v3924)
  t160 = extract<31:24>(v3924)
  t161 = extract<23:16>(v3924)
  t162 = extract<15:8>(v3924)
  t163 = extract<63:56>(v3997)
  t164 = extract<55:48>(v3997)
  t165 = extract<47:40>(v3997)
  t166 = extract<39:32>(v3997)
  t167 = extract<31:24>(v3997)
  t168 = extract<23:16>(v3997)
  t169 = extract<15:8>(v3997)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141204feb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400cefe4: mov rbp, rsp
    rbp = v2770;

    // 0x1400cefeb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1400ceff3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1400ceffc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1400cf005: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1400cf00a: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1400cf016: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1400cf022: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1400cf02e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x1400cf036: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1400cf056: mov rdx, rcx
    rdx = v2895;

    // 0x1400cf059: sub rdx, rax
    rdx = t1;

    // 0x1400cf071: mov r8, rdi
    r8 = v2874;

    // 0x1400cf08f: add r9, rdx
    r9 = v2935;

    // 0x1400cf09c: mov r10, rax
    r10 = v2911;

    // 0x1400cf09f: xor r10, rdx
    r10 = v2973;

    // 0x1400cf0a6: mov rcx, r10
    rcx = v2984;

    // 0x1400cf0ad: mov rsi, r10
    rsi = v2984;

    // 0x1400cf0d6: mov r9, rax
    r9 = v2911;

    // 0x1400cf0d9: xor r9, rdx
    r9 = v3037;

    // 0x1400cf0e0: mov rcx, r9
    rcx = v3048;

    // 0x1400cf0e7: mov r11, r9
    r11 = v3048;

    // 0x1400cf0fe: mov r10, rax
    r10 = v2911;

    // 0x1400cf101: xor r10, r9
    r10 = v3084;

    // 0x1400cf108: mov rcx, r10
    rcx = v3095;

    // 0x1400cf10f: mov r15, r10
    r15 = v3095;

    // 0x1400cf157: mov r10, rax
    r10 = v2911;

    // 0x1400cf15a: xor r10, rdx
    r10 = v3192;

    // 0x1400cf161: mov rcx, r10
    rcx = v3203;

    // 0x1400cf168: mov r15, r10
    r15 = v3203;

    // 0x1400cf1a4: xor rax, r9
    rax = v3295;

    // 0x1400cf1ab: mov rcx, rax
    rcx = v3304;

    // 0x1400cf1b2: mov r10, rax
    r10 = v3304;

    // 0x1400cf1f0: mov r9, rbx
    r9 = v2872;

    // 0x1400cf1f3: xor r9, rdi
    r9 = t2;

    // 0x1400cf1f6: imul r9, rdi
    r9 = t3;

    // 0x1400cf1fa: mov rcx, r9
    rcx = v3408;

    // 0x1400cf1fd: shr rcx, 0x3c
    rcx = t4;

    // 0x1400cf201: mov rdx, r9
    rdx = v3408;

    // 0x1400cf204: shr rdx, 0x20
    rdx = t5;

    // 0x1400cf208: shr rdx, cl
    rdx = t6;

    // 0x1400cf215: mov rax, rbx
    rax = v2872;

    // 0x1400cf218: xor rax, r10
    rax = t7;

    // 0x1400cf21b: imul rax, r10
    rax = t8;

    // 0x1400cf21f: mov rcx, rax
    rcx = v3448;

    // 0x1400cf222: shr rcx, 0x3c
    rcx = t9;

    // 0x1400cf226: mov rsi, rax
    rsi = v3448;

    // 0x1400cf229: shr rsi, 0x20
    rsi = t10;

    // 0x1400cf22d: shr rsi, cl
    rsi = t11;

    // 0x1400cf230: xor rdx, r9
    rdx = t12;

    // 0x1400cf233: imul rdx, rdi
    rdx = t13;

    // 0x1400cf237: xor rsi, rax
    rsi = t14;

    // 0x1400cf23a: imul rsi, r10
    rsi = t15;

    // 0x1400cf23e: xor rdx, rsi
    rdx = t16;

    // 0x1400cf24b: xor rax, rdx
    rax = t17;

    // 0x1400cf258: mov rdi, rbx
    rdi = v2872;

    // 0x1400cf25b: xor rdi, rdx
    rdi = t18;

    // 0x1400cf25e: imul rdi, rdx
    rdi = t19;

    // 0x1400cf262: mov rcx, rdi
    rcx = v3526;

    // 0x1400cf265: shr rcx, 0x3c
    rcx = t20;

    // 0x1400cf269: mov r9, rdi
    r9 = v3526;

    // 0x1400cf26c: shr r9, 0x20
    r9 = t21;

    // 0x1400cf270: shr r9, cl
    r9 = t22;

    // 0x1400cf273: xor r9, rdi
    r9 = t23;

    // 0x1400cf276: imul r9, rdx
    r9 = t24;

    // 0x1400cf27a: xor r9, rsi
    r9 = t25;

    // 0x1400cf287: xor rcx, r9
    rcx = t26;

    // 0x1400cf29e: sub r9, r14
    r9 = v3595;

    // 0x1400cf2a5: or rcx, rax
    rcx = t27;

    // 0x1400cf2a8: sete al
    rax = t28;

    // 0x1400cf2b5: mov r8, rbx
    r8 = v2872;

    // 0x1400cf2b8: xor r8, rdx
    r8 = t29;

    // 0x1400cf2bb: imul r8, rdx
    r8 = t30;

    // 0x1400cf2bf: mov rcx, r8
    rcx = v3629;

    // 0x1400cf2c2: shr rcx, 0x3c
    rcx = t31;

    // 0x1400cf2c6: mov rdi, r8
    rdi = v3629;

    // 0x1400cf2c9: shr rdi, 0x20
    rdi = t32;

    // 0x1400cf2cd: shr rdi, cl
    rdi = t33;

    // 0x1400cf2d0: xor rdi, r8
    rdi = t34;

    // 0x1400cf2d3: imul rdi, rdx
    rdi = t35;

    // 0x1400cf2da: xor rdi, rsi
    rdi = t36;

    // 0x1400cf2ec: sete dl
    rdx = t37;

    // 0x1400cf2ff: xor rbx, rax
    rbx = t38;

    // 0x1400cf302: imul rbx, rax
    rbx = t39;

    // 0x1400cf306: mov rcx, rbx
    rcx = v3720;

    // 0x1400cf309: shr rcx, 0x3c
    rcx = t40;

    // 0x1400cf30d: mov rdi, rbx
    rdi = v3720;

    // 0x1400cf310: shr rdi, 0x20
    rdi = t41;

    // 0x1400cf314: shr rdi, cl
    rdi = t42;

    // 0x1400cf317: xor rdi, rbx
    rdi = t43;

    // 0x1400cf31a: imul rdi, rax
    rdi = t44;

    // 0x1400cf31e: xor rdi, rsi
    rdi = t45;

    // 0x1400cf32f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2846;

    // 0x1400cf333: add rax, rbx
    rax = v3773;

    // 0x1400cf346: add rbx, rdi
    rbx = t46;

    // 0x1400cf349: sub rdi, r14
    rdi = v3760;

    // 0x1400cf34c: sub rdi, r9
    rdi = v3809;

    // 0x1400cf359: add rsi, rdi
    rsi = t47;

    // 0x1400cf35c: mov r13, qword ptr [rbp - 0x30]
    r13 = v2792;

    // 0x1400cf360: add r14, r13
    r14 = v3835;

    // 0x1400cf363: add r14, r9
    r14 = v3837;

    // 0x1400cf377: add rcx, rsi
    rcx = v3855;

    // 0x1400cf37e: sub rbx, r8
    rbx = v3801;

    // 0x1400cf38b: add rsi, rbx
    rsi = t48;

    // 0x1400cf392: or rdx, r10
    rdx = v3588;

    // 0x1400cf395: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2805;

    // 0x1400cf399: mov r9, qword ptr [rbp - 0x40]
    r9 = v2859;

    // 0x1400cf39d: sub rdi, r9
    rdi = t49;

    // 0x1400cf3a4: add rdi, r9
    rdi = v3910;

    // 0x1400cf3b0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3375;

    // 0x1400cf3b8: mov r9, qword ptr [rbp - 0x20]
    r9 = v3179;

    // 0x1400cf3bc: or r9, rdx
    r9 = v3963;

    // 0x1400cf3cc: imul rdi, r9
    rdi = v3979;

    // 0x1400cf3d0: mov r10, r9
    r10 = v3972;

    // 0x1400cf3e0: imul r9, qword ptr [rbp - 0x50]
    r9 = v2818;

    // 0x1400cf3f4: imul rdi, r10
    rdi = v4012;

    // 0x1400cf405: imul r9, qword ptr [rbp - 0x38]
    r9 = v2833;

    // 0x1400cf43b: add rdi, r9
    rdi = v4066;

    // 0x1400cf449: add r11, r8
    r11 = v4087;

    // 0x1400cf459: add rdi, rsi
    rdi = v4105;

    // 0x1400cf47c: add rdi, rsi
    rdi = v4138;

    // 0x1400cf483: add rax, rdi
    rax = v3775;

    // 0x1400cf49a: pop rbp
    rbp = v2057;

    // 0x1403ed7e0: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v3924;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v3997;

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

    // 0x1403ed7f0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t50;
    *(uint8_t*)0x7fff001fee4e = t51;
    *(uint8_t*)0x7fff001fee4d = t52;
    *(uint8_t*)0x7fff001fee4c = t53;
    *(uint8_t*)0x7fff001fee4b = t54;
    *(uint8_t*)0x7fff001fee4a = t55;
    *(uint8_t*)0x7fff001fee49 = t56;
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
    *(uint8_t*)0x7fff001fee77 = t57;
    *(uint8_t*)0x7fff001fee76 = t58;
    *(uint8_t*)0x7fff001fee75 = t59;
    *(uint8_t*)0x7fff001fee74 = t60;
    *(uint8_t*)0x7fff001fee73 = t61;
    *(uint8_t*)0x7fff001fee72 = t62;
    *(uint8_t*)0x7fff001fee71 = t63;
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
    *(uint8_t*)0x7fff001fee97 = t64;
    *(uint8_t*)0x7fff001fee96 = t65;
    *(uint8_t*)0x7fff001fee95 = t66;
    *(uint8_t*)0x7fff001fee94 = t67;
    *(uint8_t*)0x7fff001fee93 = t68;
    *(uint8_t*)0x7fff001fee92 = t69;
    *(uint8_t*)0x7fff001fee91 = t70;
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
    *(uint8_t*)0x7fff001feecf = t71;
    *(uint8_t*)0x7fff001feece = t72;
    *(uint8_t*)0x7fff001feecd = t73;
    *(uint8_t*)0x7fff001feecc = t74;
    *(uint8_t*)0x7fff001feecb = t75;
    *(uint8_t*)0x7fff001feeca = t76;
    *(uint8_t*)0x7fff001feec9 = t77;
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
    *(uint8_t*)0x7fff001fee27 = t78;
    *(uint8_t*)0x7fff001fee26 = t79;
    *(uint8_t*)0x7fff001fee25 = t80;
    *(uint8_t*)0x7fff001fee24 = t81;
    *(uint8_t*)0x7fff001fee23 = t82;
    *(uint8_t*)0x7fff001fee22 = t83;
    *(uint8_t*)0x7fff001fee21 = t84;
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
    *(uint8_t*)0x7fff001fef2f = t85;
    *(uint8_t*)0x7fff001fef2e = t86;
    *(uint8_t*)0x7fff001fef2d = t87;
    *(uint8_t*)0x7fff001fef2c = t88;
    *(uint8_t*)0x7fff001fef2b = t89;
    *(uint8_t*)0x7fff001fef2a = t90;
    *(uint8_t*)0x7fff001fef29 = t91;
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
    *(uint8_t*)0x7fff001fef3f = t92;
    *(uint8_t*)0x7fff001fef3e = t93;
    *(uint8_t*)0x7fff001fef3d = t94;
    *(uint8_t*)0x7fff001fef3c = t95;
    *(uint8_t*)0x7fff001fef3b = t96;
    *(uint8_t*)0x7fff001fef3a = t97;
    *(uint8_t*)0x7fff001fef39 = t98;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t99;
    *(uint8_t*)0x7fff001fef46 = t100;
    *(uint8_t*)0x7fff001fef45 = t101;
    *(uint8_t*)0x7fff001fef44 = t102;
    *(uint8_t*)0x7fff001fef43 = t103;
    *(uint8_t*)0x7fff001fef42 = t104;
    *(uint8_t*)0x7fff001fef41 = t105;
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
    *(uint8_t*)0x7fff001fef67 = t106;
    *(uint8_t*)0x7fff001fef66 = t107;
    *(uint8_t*)0x7fff001fef65 = t108;
    *(uint8_t*)0x7fff001fef64 = t109;
    *(uint8_t*)0x7fff001fef63 = t110;
    *(uint8_t*)0x7fff001fef62 = t111;
    *(uint8_t*)0x7fff001fef61 = t112;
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
    *(uint8_t*)0x7fff001fef97 = t113;
    *(uint8_t*)0x7fff001fef96 = t114;
    *(uint8_t*)0x7fff001fef95 = t115;
    *(uint8_t*)0x7fff001fef94 = t116;
    *(uint8_t*)0x7fff001fef93 = t117;
    *(uint8_t*)0x7fff001fef92 = t118;
    *(uint8_t*)0x7fff001fef91 = t119;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t120;
    *(uint8_t*)0x7fff001fef9e = t121;
    *(uint8_t*)0x7fff001fef9d = t122;
    *(uint8_t*)0x7fff001fef9c = t123;
    *(uint8_t*)0x7fff001fef9b = t124;
    *(uint8_t*)0x7fff001fef9a = t125;
    *(uint8_t*)0x7fff001fef99 = t126;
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
    *(uint8_t*)0x7fff001fefb7 = t127;
    *(uint8_t*)0x7fff001fefb6 = t128;
    *(uint8_t*)0x7fff001fefb5 = t129;
    *(uint8_t*)0x7fff001fefb4 = t130;
    *(uint8_t*)0x7fff001fefb3 = t131;
    *(uint8_t*)0x7fff001fefb2 = t132;
    *(uint8_t*)0x7fff001fefb1 = t133;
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

    // 0x140396fd3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141204ffc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14120500d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400cefe3: push rbp
    *(uint8_t*)0x7fff001fee37 = t106;
    *(uint8_t*)0x7fff001fee36 = t107;
    *(uint8_t*)0x7fff001fee35 = t108;
    *(uint8_t*)0x7fff001fee34 = t109;
    *(uint8_t*)0x7fff001fee33 = t110;
    *(uint8_t*)0x7fff001fee32 = t111;
    *(uint8_t*)0x7fff001fee31 = t112;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400cefef: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x7e;
    *(uint8_t*)0x7fff001fee06 = 0x8f;
    *(uint8_t*)0x7fff001fee05 = 0x2d;
    *(uint8_t*)0x7fff001fee04 = 0x2e;
    *(uint8_t*)0x7fff001fee03 = 0x62;
    *(uint8_t*)0x7fff001fee02 = 0xcb;
    *(uint8_t*)0x7fff001fee01 = 0x99;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1400ceff8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t134;
    *(uint8_t*)0x7fff001fedee = t135;
    *(uint8_t*)0x7fff001feded = t136;
    *(uint8_t*)0x7fff001fedec = t137;
    *(uint8_t*)0x7fff001fedeb = t138;
    *(uint8_t*)0x7fff001fedea = t139;
    *(uint8_t*)0x7fff001fede9 = t140;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1400cf001: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t141;
    *(uint8_t*)0x7fff001fede6 = t142;
    *(uint8_t*)0x7fff001fede5 = t143;
    *(uint8_t*)0x7fff001fede4 = t144;
    *(uint8_t*)0x7fff001fede3 = t145;
    *(uint8_t*)0x7fff001fede2 = t146;
    *(uint8_t*)0x7fff001fede1 = t147;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1400cf012: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2833;

    // 0x1400cf01e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x1400cf02a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t148;
    *(uint8_t*)0x7fff001fedf6 = t149;
    *(uint8_t*)0x7fff001fedf5 = t150;
    *(uint8_t*)0x7fff001fedf4 = t151;
    *(uint8_t*)0x7fff001fedf3 = t152;
    *(uint8_t*)0x7fff001fedf2 = t153;
    *(uint8_t*)0x7fff001fedf1 = t154;
    *(uint64_t*)0x7fff001fedf0 = v2859;

    // 0x1400cf04b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xff82f08bae030070;

    // 0x1400cf074: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x80;
    *(uint8_t*)0x7fff001fee2e = 0xb7;
    *(uint8_t*)0x7fff001fee2d = 0xff;
    *(uint8_t*)0x7fff001fee2c = 0xac;
    *(uint8_t*)0x7fff001fee2b = 0x48;
    *(uint8_t*)0x7fff001fee2a = 0x9a;
    *(uint8_t*)0x7fff001fee29 = 0x4d;
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x1400cf0c1: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v2911;

    // 0x1400cf149: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3179;

    // 0x1400cf18e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3266;

    // 0x1400cf1d5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x245dece61bc1ec49;

    // 0x1400cf1db: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3375;

    // 0x1400cf2e9: cmp rdi, rax
    *(bytes<0>*)<sym> = t155;

    // 0x1400cf3a7: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9a;
    *(uint8_t*)0x7fff001fee46 = 0x36;
    *(uint8_t*)0x7fff001fee45 = 0x58;
    *(uint8_t*)0x7fff001fee44 = 0xc7;
    *(uint8_t*)0x7fff001fee43 = 0x19;
    *(uint8_t*)0x7fff001fee42 = 0xa7;
    *(uint8_t*)0x7fff001fee41 = 0x1c;
    *(uint64_t*)0x7fff001fee40 = v3867;

    // 0x1400cf3ab: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
    *(uint64_t*)0x7fff001fee48 = v3924;

    // 0x1400cf3e5: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t163;
    *(uint8_t*)0x7fff001fee76 = t164;
    *(uint8_t*)0x7fff001fee75 = t165;
    *(uint8_t*)0x7fff001fee74 = t166;
    *(uint8_t*)0x7fff001fee73 = t167;
    *(uint8_t*)0x7fff001fee72 = t168;
    *(uint8_t*)0x7fff001fee71 = t169;
    *(uint64_t*)0x7fff001fee70 = v3997;

    // 0x1400cf40a: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v4028;

    // 0x1400cf43e: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xa9;
    *(uint8_t*)0x7fff001fefde = 0x91;
    *(uint8_t*)0x7fff001fefdd = 0xf9;
    *(uint8_t*)0x7fff001fefdc = 0xe;
    *(uint8_t*)0x7fff001fefdb = 0x85;
    *(uint8_t*)0x7fff001fefda = 0x46;
    *(uint8_t*)0x7fff001fefd9 = 0x9f;
    *(uint64_t*)0x7fff001fefd8 = v4068;

    // 0x1400cf45c: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0xd9;
    *(uint8_t*)0x7fff001fefe6 = 0xe;
    *(uint8_t*)0x7fff001fefe5 = 0x5b;
    *(uint8_t*)0x7fff001fefe4 = 0x12;
    *(uint8_t*)0x7fff001fefe3 = 0xd4;
    *(uint8_t*)0x7fff001fefe2 = 0xa;
    *(uint8_t*)0x7fff001fefe1 = 0xa1;
    *(uint64_t*)0x7fff001fefe0 = v4113;

    // 0x1403ed7e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ed7e8;

    // 0x1403ed7f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ed7f4;

    // 0x4b26: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
