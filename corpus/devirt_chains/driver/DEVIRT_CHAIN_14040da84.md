# Devirtualized pseudocode — chain driver_14040da84

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040da84` |
| seed | `0xaaff9b82973417ba` |
| insns_emulated | `4000` |
| expected_insns | `488` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc3e20ee417b3f83f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 522 |
| raw mem_writes | 7737 |
| stmts after lifting | 8259 |
| constant-only writes before fold | 7816 |
| constant-only writes after fold  | 7816 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 7298 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xc3e20ee417b3dda7
   rcx = 0xa991e937b476d3ed
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc3e20ee417b3f841
```

## CSE common sub-expressions

```
    t1 = (v2826 + v2820)
    t2 = (v2871 - v2863)
    t3 = (v2881 + v2873)
    t4 = (v2820 - v2914)
    t5 = (v2907 + v2916)
    t6 = (v2932 + v2924)
    t7 = (v3421 + v2916)
    t8 = (v3436 + v3428)
    t9 = (v3464 - v3446)
   t10 = (v3446 + v3454)
   t11 = (v3454 + v3482)
   t12 = (v3456 - v3482)
   t13 = (v4352 * v4354)
   t14 = (v4360 + v4354)
   t15 = (v4356 + v4360)
   t16 = (v4362 - v4374)
   t17 = (v4364 - v4374)
   t18 = (v4455 - v4448)
   t19 = (v4465 + v4457)
   t20 = -(v4482)
   t21 = (v4498 - v4482)
   t22 = (v4500 - v4494)
   t23 = (v4535 + v4529)
   t24 = (v4551 + v4482)
   t25 = extract<63:56>(v2048)
   t26 = extract<55:48>(v2048)
   t27 = extract<47:40>(v2048)
   t28 = extract<39:32>(v2048)
   t29 = extract<31:24>(v2048)
   t30 = extract<23:16>(v2048)
   t31 = extract<15:8>(v2048)
   t32 = extract<63:56>(v2050)
   t33 = extract<55:48>(v2050)
   t34 = extract<47:40>(v2050)
   t35 = extract<39:32>(v2050)
   t36 = extract<31:24>(v2050)
   t37 = extract<23:16>(v2050)
   t38 = extract<15:8>(v2050)
   t39 = extract<63:56>(v2054)
   t40 = extract<55:48>(v2054)
   t41 = extract<47:40>(v2054)
   t42 = extract<39:32>(v2054)
   t43 = extract<31:24>(v2054)
   t44 = extract<23:16>(v2054)
   t45 = extract<15:8>(v2054)
   t46 = extract<63:56>(v2058)
   t47 = extract<55:48>(v2058)
   t48 = extract<47:40>(v2058)
   t49 = extract<39:32>(v2058)
   t50 = extract<31:24>(v2058)
   t51 = extract<23:16>(v2058)
   t52 = extract<15:8>(v2058)
   t53 = extract<63:56>(v2056)
   t54 = extract<55:48>(v2056)
   t55 = extract<47:40>(v2056)
   t56 = extract<39:32>(v2056)
   t57 = extract<31:24>(v2056)
   t58 = extract<23:16>(v2056)
   t59 = extract<15:8>(v2056)
   t60 = extract<63:56>(v2051)
   t61 = extract<55:48>(v2051)
   t62 = extract<47:40>(v2051)
   t63 = extract<39:32>(v2051)
   t64 = extract<31:24>(v2051)
   t65 = extract<23:16>(v2051)
   t66 = extract<15:8>(v2051)
   t67 = extract<63:56>(v2053)
   t68 = extract<55:48>(v2053)
   t69 = extract<47:40>(v2053)
   t70 = extract<39:32>(v2053)
   t71 = extract<31:24>(v2053)
   t72 = extract<23:16>(v2053)
   t73 = extract<15:8>(v2053)
   t74 = extract<63:56>(v2055)
   t75 = extract<55:48>(v2055)
   t76 = extract<47:40>(v2055)
   t77 = extract<39:32>(v2055)
   t78 = extract<31:24>(v2055)
   t79 = extract<23:16>(v2055)
   t80 = extract<15:8>(v2055)
   t81 = extract<63:56>(v2057)
   t82 = extract<55:48>(v2057)
   t83 = extract<47:40>(v2057)
   t84 = extract<39:32>(v2057)
   t85 = extract<31:24>(v2057)
   t86 = extract<23:16>(v2057)
   t87 = extract<15:8>(v2057)
   t88 = extract<63:56>(v2403)
   t89 = extract<55:48>(v2403)
   t90 = extract<47:40>(v2403)
   t91 = extract<39:32>(v2403)
   t92 = extract<31:24>(v2403)
   t93 = extract<23:16>(v2403)
   t94 = extract<15:8>(v2403)
   t95 = extract<63:56>(v2059)
   t96 = extract<55:48>(v2059)
   t97 = extract<47:40>(v2059)
   t98 = extract<39:32>(v2059)
   t99 = extract<31:24>(v2059)
  t100 = extract<23:16>(v2059)
  t101 = extract<15:8>(v2059)
  t102 = extract<63:56>(v2049)
  t103 = extract<55:48>(v2049)
  t104 = extract<47:40>(v2049)
  t105 = extract<39:32>(v2049)
  t106 = extract<31:24>(v2049)
  t107 = extract<23:16>(v2049)
  t108 = extract<15:8>(v2049)
  t109 = extract<63:56>(v3261)
  t110 = extract<55:48>(v3261)
  t111 = extract<47:40>(v3261)
  t112 = extract<39:32>(v3261)
  t113 = extract<31:24>(v3261)
  t114 = extract<23:16>(v3261)
  t115 = extract<15:8>(v3261)
  t116 = extract<63:56>(v3274)
  t117 = extract<55:48>(v3274)
  t118 = extract<47:40>(v3274)
  t119 = extract<39:32>(v3274)
  t120 = extract<31:24>(v3274)
  t121 = extract<23:16>(v3274)
  t122 = extract<15:8>(v3274)
  t123 = extract<63:56>(v3287)
  t124 = extract<55:48>(v3287)
  t125 = extract<47:40>(v3287)
  t126 = extract<39:32>(v3287)
  t127 = extract<31:24>(v3287)
  t128 = extract<23:16>(v3287)
  t129 = extract<15:8>(v3287)
  t130 = extract<63:56>(v3313)
  t131 = extract<55:48>(v3313)
  t132 = extract<47:40>(v3313)
  t133 = extract<39:32>(v3313)
  t134 = extract<31:24>(v3313)
  t135 = extract<23:16>(v3313)
  t136 = extract<15:8>(v3313)
  t137 = extract<63:56>(v3497)
  t138 = extract<55:48>(v3497)
  t139 = extract<47:40>(v3497)
  t140 = extract<39:32>(v3497)
  t141 = extract<31:24>(v3497)
  t142 = extract<23:16>(v3497)
  t143 = extract<15:8>(v3497)
  t144 = extract<63:56>(v4543)
  t145 = extract<55:48>(v4543)
  t146 = extract<47:40>(v4543)
  t147 = extract<39:32>(v4543)
  t148 = extract<31:24>(v4543)
  t149 = extract<23:16>(v4543)
  t150 = extract<15:8>(v4543)
  t151 = extract<63:56>(v4559)
  t152 = extract<55:48>(v4559)
  t153 = extract<47:40>(v4559)
  t154 = extract<39:32>(v4559)
  t155 = extract<31:24>(v4559)
  t156 = extract<23:16>(v4559)
  t157 = extract<15:8>(v4559)
  t158 = extract<63:56>(v5094)
  t159 = extract<55:48>(v5094)
  t160 = extract<47:40>(v5094)
  t161 = extract<39:32>(v5094)
  t162 = extract<31:24>(v5094)
  t163 = extract<23:16>(v5094)
  t164 = extract<15:8>(v5094)
  t165 = extract<63:56>(v5070)
  t166 = extract<55:48>(v5070)
  t167 = extract<47:40>(v5070)
  t168 = extract<31:24>(v5070)
  t169 = extract<23:16>(v5070)
  t170 = extract<15:8>(v5070)
  t171 = extract<63:56>(v5092)
  t172 = extract<55:48>(v5092)
  t173 = extract<47:40>(v5092)
  t174 = extract<39:32>(v5092)
  t175 = extract<31:24>(v5092)
  t176 = extract<23:16>(v5092)
  t177 = extract<15:8>(v5092)
  t178 = extract<63:56>(v5078)
  t179 = extract<55:48>(v5078)
  t180 = extract<47:40>(v5078)
  t181 = extract<39:32>(v5078)
  t182 = extract<31:24>(v5078)
  t183 = extract<23:16>(v5078)
  t184 = extract<15:8>(v5078)
  t185 = extract<63:56>(v5110)
  t186 = extract<55:48>(v5110)
  t187 = extract<47:40>(v5110)
  t188 = extract<39:32>(v5110)
  t189 = extract<31:24>(v5110)
  t190 = extract<23:16>(v5110)
  t191 = extract<15:8>(v5110)
  t192 = extract<63:56>(v5100)
  t193 = extract<55:48>(v5100)
  t194 = extract<47:40>(v5100)
  t195 = extract<39:32>(v5100)
  t196 = extract<31:24>(v5100)
  t197 = extract<23:16>(v5100)
  t198 = extract<15:8>(v5100)
  t199 = extract<63:56>(v5108)
  t200 = extract<55:48>(v5108)
  t201 = extract<47:40>(v5108)
  t202 = extract<39:32>(v5108)
  t203 = extract<31:24>(v5108)
  t204 = extract<23:16>(v5108)
  t205 = extract<15:8>(v5108)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140077f88: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141990268: mov rbp, rsp
    rbp = v2796;

    // 0x141990272: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14199027a: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141990282: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v2757;

    // 0x1419902ae: add rax, r14
    rax = t1;

    // 0x1419902b8: sub rcx, rax
    rcx = t2;

    // 0x1419902c5: add r8, rcx
    r8 = t3;

    // 0x1419902cc: add r8, rax
    r8 = v2863;

    // 0x1419902d9: mov rcx, rdx
    rcx = v2822;

    // 0x1419902e6: sub r14, rdx
    r14 = t4;

    // 0x1419902e9: add rax, r14
    rax = t5;

    // 0x1419902f6: add r15, rax
    r15 = t6;

    // 0x141990303: mov rdi, r13
    rdi = v2818;

    // 0x141990306: xor rdi, rax
    rdi = v2942;

    // 0x14199030d: mov rdx, rdi
    rdx = v2953;

    // 0x141990317: mov rsi, rcx
    rsi = v2905;

    // 0x141990326: mov r9, rdi
    r9 = v2953;

    // 0x141990341: mov rbx, r13
    rbx = v2818;

    // 0x141990344: xor rbx, r11
    rbx = v3023;

    // 0x14199034b: mov rdx, rbx
    rdx = v3034;

    // 0x141990352: mov rdi, rbx
    rdi = v3034;

    // 0x141990378: mov r11, r13
    r11 = v2818;

    // 0x14199037b: xor r11, rax
    r11 = v3089;

    // 0x141990382: mov rdx, r11
    rdx = v3100;

    // 0x141990389: mov rbx, r11
    rbx = v3100;

    // 0x1419903d2: or rdx, rcx
    rdx = v3135;

    // 0x1419903e2: mov rdx, r13
    rdx = v2818;

    // 0x1419903e5: mov rax, r13
    rax = v2818;

    // 0x1419903e8: xor rdx, rsi
    rdx = v3202;

    // 0x1419903ef: mov r9, rdx
    r9 = v3215;

    // 0x1419903f6: mov r13, rdx
    r13 = v3215;

    // 0x141990405: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14199040d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141990416: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14199041f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14199042e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14199043d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141990453: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x14199046d: mov r12, rax
    r12 = v3206;

    // 0x141990495: mov r8, rcx
    r8 = v3408;

    // 0x1419904a2: mov rax, qword ptr [rbp - 0x30]
    rax = v2905;

    // 0x1419904a9: add rcx, r14
    rcx = t7;

    // 0x1419904b6: add rdx, rcx
    rdx = t8;

    // 0x1419904b9: imul r15, r8
    r15 = v2934;

    // 0x1419904c4: mov r13, rbx
    r13 = v3450;

    // 0x1419904d1: mov rcx, r13
    rcx = v3456;

    // 0x1419904d4: sub rcx, r15
    rcx = t9;

    // 0x1419904d7: add r15, rsi
    r15 = t10;

    // 0x1419904da: imul rdx, r8
    rdx = v3438;

    // 0x1419904e2: add rsi, rdx
    rsi = t11;

    // 0x1419904e9: sub r13, rdx
    r13 = t12;

    // 0x1419904ec: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2850;

    // 0x1419904f8: mov rcx, rbx
    rcx = v3450;

    // 0x14199050f: add rsi, r11
    rsi = v3178;

    // 0x141990550: mov r9, rdx
    r9 = v3621;

    // 0x141990553: imul rsi, r8
    rsi = v3603;

    // 0x141990561: xor r12, r8
    r12 = v3635;

    // 0x141990568: mov rdx, r12
    rdx = v3644;

    // 0x14199056f: mov rbx, r12
    rbx = v3644;

    // 0x1419905a5: mov r12, qword ptr [rbp - 0x50]
    r12 = v3337;

    // 0x1419905a9: mov r11, r12
    r11 = v3726;

    // 0x1419905b3: mov rdx, r11
    rdx = v3737;

    // 0x1419905ba: mov r10, rax
    r10 = v3419;

    // 0x1419905c1: mov r8, r11
    r8 = v3737;

    // 0x1419905db: mov rbx, r12
    rbx = v3726;

    // 0x1419905e5: mov rdx, rbx
    rdx = v3805;

    // 0x1419905ec: mov r14, rbx
    r14 = v3805;

    // 0x141990604: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2850;

    // 0x141990616: mov rdx, r10
    rdx = v3750;

    // 0x141990631: add r15, r9
    r15 = v3883;

    // 0x141990634: imul rsi, qword ptr [rbp - 0x38]
    rsi = v3716;

    // 0x14199063f: mov r10, rcx
    r10 = v3853;

    // 0x141990672: mov r14, r12
    r14 = v3726;

    // 0x14199067c: mov rdi, r14
    rdi = v3985;

    // 0x141990683: mov rdx, r14
    rdx = v3985;

    // 0x1419906af: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3497;

    // 0x1419906cd: mov rdx, r12
    rdx = v3726;

    // 0x1419906d7: mov rdi, rdx
    rdi = v4097;

    // 0x1419906de: mov r9, rdx
    r9 = v4097;

    // 0x1419906f5: mov rdi, qword ptr [rbp - 8]
    rdi = v3677;

    // 0x1419906f9: mov r13, qword ptr [rbp - 0x48]
    r13 = v3556;

    // 0x141990734: mov rdx, r12
    rdx = v4202;

    // 0x14199073b: mov r13, r12
    r13 = v4202;

    // 0x14199073e: mov r9, r12
    r9 = v4202;

    // 0x141990762: mov rcx, r13
    rcx = v4266;

    // 0x141990768: sub rcx, r11
    rcx = v4275;

    // 0x14199077c: add rsi, r11
    rsi = v4301;

    // 0x14199078c: mov r8, rax
    r8 = v4248;

    // 0x141990797: add rcx, rdx
    rcx = v4319;

    // 0x1419907a4: mov rax, qword ptr [rbp - 0x78]
    rax = v3261;

    // 0x1419907a8: imul rsi, rax
    rsi = t13;

    // 0x1419907ac: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3883;

    // 0x1419907b0: lea rdx, [rdi + rax]
    rdx = t14;

    // 0x1419907b4: add rsi, rdi
    rsi = t15;

    // 0x1419907b7: mov r9, qword ptr [rbp - 0x38]
    r9 = v3415;

    // 0x1419907bb: imul r15, r9
    r15 = v3902;

    // 0x1419907bf: sub rdx, r15
    rdx = t16;

    // 0x1419907c2: sub rsi, r15
    rsi = t17;

    // 0x1419907c9: mov r10, qword ptr [rbp - 0x28]
    r10 = v3914;

    // 0x1419907d1: sub rsi, rdx
    rsi = v4386;

    // 0x1419907d4: add r15, rdx
    r15 = v4394;

    // 0x1419907e8: add rdx, rsi
    rdx = v4434;

    // 0x1419907f9: mov rax, qword ptr [rbp - 0x80]
    rax = v3274;

    // 0x1419907fd: sub rax, rdi
    rax = t18;

    // 0x14199080a: add rsi, rax
    rsi = t19;

    // 0x14199080d: or r8, r10
    r8 = v4402;

    // 0x141990810: mov r10, qword ptr [rbp - 0x90]
    r10 = v3287;

    // 0x141990817: mov r11, qword ptr [rbp - 0x60]
    r11 = v4064;

    // 0x14199081b: sub r11, r10
    r11 = t20;

    // 0x14199081e: imul r11, r9
    r11 = v4486;

    // 0x141990822: mov rax, qword ptr [rbp - 0x98]
    rax = v3313;

    // 0x141990829: sub rax, r10
    rax = t21;

    // 0x14199082c: sub rax, r11
    rax = t22;

    // 0x141990833: or r8, r9
    r8 = v4372;

    // 0x141990836: mov r15, r9
    r15 = v4372;

    // 0x141990839: imul r8, rsi
    r8 = v4467;

    // 0x14199084a: add rsi, r8
    rsi = t23;

    // 0x14199084d: add rax, r11
    rax = v4494;

    // 0x141990850: add rax, r10
    rax = t24;

    // 0x141990858: mov r14, qword ptr [rbp - 0x70]
    r14 = v3206;

    // 0x141990869: mov r11, r14
    r11 = v4569;

    // 0x1419908b2: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1419908d7: mov rsi, r14
    rsi = v4698;

    // 0x1419908f8: mov r9, qword ptr [rbp - 0x88]
    r9 = v3300;

    // 0x1419908ff: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3248;

    // 0x14199096d: imul rdx, r15
    rdx = v4942;

    // 0x14199097b: imul rsi, r15
    rsi = v4948;

    // 0x141990991: sub rsi, rdi
    rsi = v4950;

    // 0x1419909a9: add rdx, rdi
    rdx = v4990;

    // 0x1419909ac: add rdx, r8
    rdx = v4998;

    // 0x1419909c6: pop rbp
    rbp = v2057;

    // 0x1403f1343: mov rsp, r12
    rsp = v4713;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4438;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4543;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    rdx = v4559;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140088fcd: mov rsi, rdx
    rsi = v5114;

    // 0x140088fd0: mov rdi, rcx
    rdi = v5058;

    // 0x140088fdd: movabs r8, 0xa991e937b476d3ed
    r8 = 0xa991e937b476d3ed;

    // 0x140088ffb: mov r9, rcx
    r9 = v5058;

    // 0x140088ffe: imul r9, rax
    r9 = 0x0;

    // 0x140089002: mov r15, r9
    r15 = v5254;

    // 0x140089009: mov rcx, r9
    rcx = v5254;

    // 0x140089013: xor r15, r9
    r15 = v5276;

    // 0x14008901a: xor r15, rdi
    r15 = v5290;

    // 0x1400890a0: xor rdi, r8
    rdi = v5246;

    // 0x1400890a3: xor rdi, rdx
    rdi = v5315;

    // 0x1400890b1: sub rax, r15
    rax = v5333;

    // 0x1400890b4: mov rcx, rdi
    rcx = v5322;

    // 0x1400890b7: mov rdx, rsi
    rdx = v5240;

    // 0x1400890be: pop rbx
    rbx = v5108;

    // 0x1400890bf: pop rbp
    rbp = v5100;

    // 0x1400890c0: pop rdi
    rdi = v5110;

    // 0x1400890c1: pop rsi
    rsi = v5078;

    // 0x1400890c2: pop r12
    r12 = v5068;

    // 0x1400890c4: pop r13
    r13 = v5092;

    // 0x1400890c6: pop r14
    r14 = v5070;

    // 0x1400890c8: pop r15
    r15 = v5094;
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t25;
    *(uint8_t*)0x7fff001fee4e = t26;
    *(uint8_t*)0x7fff001fee4d = t27;
    *(uint8_t*)0x7fff001fee4c = t28;
    *(uint8_t*)0x7fff001fee4b = t29;
    *(uint8_t*)0x7fff001fee4a = t30;
    *(uint8_t*)0x7fff001fee49 = t31;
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
    *(uint8_t*)0x7fff001fee77 = t32;
    *(uint8_t*)0x7fff001fee76 = t33;
    *(uint8_t*)0x7fff001fee75 = t34;
    *(uint8_t*)0x7fff001fee74 = t35;
    *(uint8_t*)0x7fff001fee73 = t36;
    *(uint8_t*)0x7fff001fee72 = t37;
    *(uint8_t*)0x7fff001fee71 = t38;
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
    *(uint8_t*)0x7fff001fee97 = t39;
    *(uint8_t*)0x7fff001fee96 = t40;
    *(uint8_t*)0x7fff001fee95 = t41;
    *(uint8_t*)0x7fff001fee94 = t42;
    *(uint8_t*)0x7fff001fee93 = t43;
    *(uint8_t*)0x7fff001fee92 = t44;
    *(uint8_t*)0x7fff001fee91 = t45;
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
    *(uint8_t*)0x7fff001feecf = t46;
    *(uint8_t*)0x7fff001feece = t47;
    *(uint8_t*)0x7fff001feecd = t48;
    *(uint8_t*)0x7fff001feecc = t49;
    *(uint8_t*)0x7fff001feecb = t50;
    *(uint8_t*)0x7fff001feeca = t51;
    *(uint8_t*)0x7fff001feec9 = t52;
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
    *(uint8_t*)0x7fff001fee27 = t53;
    *(uint8_t*)0x7fff001fee26 = t54;
    *(uint8_t*)0x7fff001fee25 = t55;
    *(uint8_t*)0x7fff001fee24 = t56;
    *(uint8_t*)0x7fff001fee23 = t57;
    *(uint8_t*)0x7fff001fee22 = t58;
    *(uint8_t*)0x7fff001fee21 = t59;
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
    *(uint8_t*)0x7fff001fef2f = t60;
    *(uint8_t*)0x7fff001fef2e = t61;
    *(uint8_t*)0x7fff001fef2d = t62;
    *(uint8_t*)0x7fff001fef2c = t63;
    *(uint8_t*)0x7fff001fef2b = t64;
    *(uint8_t*)0x7fff001fef2a = t65;
    *(uint8_t*)0x7fff001fef29 = t66;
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
    *(uint8_t*)0x7fff001fef3f = t67;
    *(uint8_t*)0x7fff001fef3e = t68;
    *(uint8_t*)0x7fff001fef3d = t69;
    *(uint8_t*)0x7fff001fef3c = t70;
    *(uint8_t*)0x7fff001fef3b = t71;
    *(uint8_t*)0x7fff001fef3a = t72;
    *(uint8_t*)0x7fff001fef39 = t73;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t74;
    *(uint8_t*)0x7fff001fef46 = t75;
    *(uint8_t*)0x7fff001fef45 = t76;
    *(uint8_t*)0x7fff001fef44 = t77;
    *(uint8_t*)0x7fff001fef43 = t78;
    *(uint8_t*)0x7fff001fef42 = t79;
    *(uint8_t*)0x7fff001fef41 = t80;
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
    *(uint8_t*)0x7fff001fef67 = t81;
    *(uint8_t*)0x7fff001fef66 = t82;
    *(uint8_t*)0x7fff001fef65 = t83;
    *(uint8_t*)0x7fff001fef64 = t84;
    *(uint8_t*)0x7fff001fef63 = t85;
    *(uint8_t*)0x7fff001fef62 = t86;
    *(uint8_t*)0x7fff001fef61 = t87;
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
    *(uint8_t*)0x7fff001fef97 = t88;
    *(uint8_t*)0x7fff001fef96 = t89;
    *(uint8_t*)0x7fff001fef95 = t90;
    *(uint8_t*)0x7fff001fef94 = t91;
    *(uint8_t*)0x7fff001fef93 = t92;
    *(uint8_t*)0x7fff001fef92 = t93;
    *(uint8_t*)0x7fff001fef91 = t94;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t95;
    *(uint8_t*)0x7fff001fef9e = t96;
    *(uint8_t*)0x7fff001fef9d = t97;
    *(uint8_t*)0x7fff001fef9c = t98;
    *(uint8_t*)0x7fff001fef9b = t99;
    *(uint8_t*)0x7fff001fef9a = t100;
    *(uint8_t*)0x7fff001fef99 = t101;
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
    *(uint8_t*)0x7fff001fefb7 = t102;
    *(uint8_t*)0x7fff001fefb6 = t103;
    *(uint8_t*)0x7fff001fefb5 = t104;
    *(uint8_t*)0x7fff001fefb4 = t105;
    *(uint8_t*)0x7fff001fefb3 = t106;
    *(uint8_t*)0x7fff001fefb2 = t107;
    *(uint8_t*)0x7fff001fefb1 = t108;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040da9b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140077f99: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140077fa7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140077fb9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140077fce: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141990267: push rbp
    *(uint8_t*)0x7fff001fee37 = t81;
    *(uint8_t*)0x7fff001fee36 = t82;
    *(uint8_t*)0x7fff001fee35 = t83;
    *(uint8_t*)0x7fff001fee34 = t84;
    *(uint8_t*)0x7fff001fee33 = t85;
    *(uint8_t*)0x7fff001fee32 = t86;
    *(uint8_t*)0x7fff001fee31 = t87;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419902a3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf9520ca56e527a06;

    // 0x1419902aa: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x14199031a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xa5;
    *(uint8_t*)0x7fff001fee06 = 0x2a;
    *(uint8_t*)0x7fff001fee05 = 0xd0;
    *(uint8_t*)0x7fff001fee04 = 0x15;
    *(uint8_t*)0x7fff001fee03 = 0xb;
    *(uint8_t*)0x7fff001fee02 = 0x54;
    *(uint8_t*)0x7fff001fee01 = 0xc6;
    *(uint64_t*)0x7fff001fee00 = v2905;

    // 0x141990409: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xca;
    *(uint8_t*)0x7fff001fedf6 = 0x42;
    *(uint8_t*)0x7fff001fedf5 = 0x2;
    *(uint8_t*)0x7fff001fedf4 = 0xb6;
    *(uint8_t*)0x7fff001fedf3 = 0x8a;
    *(uint8_t*)0x7fff001fedf2 = 0x57;
    *(uint8_t*)0x7fff001fedf1 = 0x26;
    *(uint64_t*)0x7fff001fedf0 = v3248;

    // 0x141990412: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t109;
    *(uint8_t*)0x7fff001fedbe = t110;
    *(uint8_t*)0x7fff001fedbd = t111;
    *(uint8_t*)0x7fff001fedbc = t112;
    *(uint8_t*)0x7fff001fedbb = t113;
    *(uint8_t*)0x7fff001fedba = t114;
    *(uint8_t*)0x7fff001fedb9 = t115;
    *(uint64_t*)0x7fff001fedb8 = v3261;

    // 0x14199041b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t116;
    *(uint8_t*)0x7fff001fedb6 = t117;
    *(uint8_t*)0x7fff001fedb5 = t118;
    *(uint8_t*)0x7fff001fedb4 = t119;
    *(uint8_t*)0x7fff001fedb3 = t120;
    *(uint8_t*)0x7fff001fedb2 = t121;
    *(uint8_t*)0x7fff001fedb1 = t122;
    *(uint64_t*)0x7fff001fedb0 = v3274;

    // 0x141990427: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t123;
    *(uint8_t*)0x7fff001feda6 = t124;
    *(uint8_t*)0x7fff001feda5 = t125;
    *(uint8_t*)0x7fff001feda4 = t126;
    *(uint8_t*)0x7fff001feda3 = t127;
    *(uint8_t*)0x7fff001feda2 = t128;
    *(uint8_t*)0x7fff001feda1 = t129;
    *(uint64_t*)0x7fff001feda0 = v3287;

    // 0x141990436: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3300;

    // 0x141990445: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t130;
    *(uint8_t*)0x7fff001fed9e = t131;
    *(uint8_t*)0x7fff001fed9d = t132;
    *(uint8_t*)0x7fff001fed9c = t133;
    *(uint8_t*)0x7fff001fed9b = t134;
    *(uint8_t*)0x7fff001fed9a = t135;
    *(uint8_t*)0x7fff001fed99 = t136;
    *(uint64_t*)0x7fff001fed98 = v3313;

    // 0x14199044c: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x14199045b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xe6;
    *(uint8_t*)0x7fff001fede6 = 0x4;
    *(uint8_t*)0x7fff001fede5 = 0xcc;
    *(uint8_t*)0x7fff001fede4 = 0xc0;
    *(uint8_t*)0x7fff001fede3 = 0x9f;
    *(uint8_t*)0x7fff001fede2 = 0xa0;
    *(uint8_t*)0x7fff001fede1 = 0xdd;
    *(uint64_t*)0x7fff001fede0 = v3337;

    // 0x141990469: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x57f = 0x0;
    *(uint8_t*)0x57e = 0x0;
    *(uint8_t*)0x57d = 0x0;
    *(uint8_t*)0x57c = 0x0;
    *(uint8_t*)0x57b = 0x0;
    *(uint8_t*)0x57a = 0x0;
    *(uint8_t*)0x579 = 0x0;
    *(uint64_t*)0x578 = v3206;

    // 0x141990470: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3206;

    // 0x141990488: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419904de: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3415;

    // 0x1419904e5: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t137;
    *(uint8_t*)0x7fff001fee26 = t138;
    *(uint8_t*)0x7fff001fee25 = t139;
    *(uint8_t*)0x7fff001fee24 = t140;
    *(uint8_t*)0x7fff001fee23 = t141;
    *(uint8_t*)0x7fff001fee22 = t142;
    *(uint8_t*)0x7fff001fee21 = t143;
    *(uint64_t*)0x7fff001fee20 = v3497;

    // 0x141990512: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xe4;
    *(uint8_t*)0x7fff001fedee = 0xb7;
    *(uint8_t*)0x7fff001feded = 0x58;
    *(uint8_t*)0x7fff001fedec = 0x42;
    *(uint8_t*)0x7fff001fedeb = 0x4f;
    *(uint8_t*)0x7fff001fedea = 0xe3;
    *(uint8_t*)0x7fff001fede9 = 0x9e;
    *(uint64_t*)0x7fff001fede8 = v3556;

    // 0x141990580: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint64_t*)0x7fff001fee28 = v3677;

    // 0x14199061c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x28;
    *(uint8_t*)0x7fff001fedce = 0x83;
    *(uint8_t*)0x7fff001fedcd = 0xd0;
    *(uint8_t*)0x7fff001fedcc = 0x9;
    *(uint8_t*)0x7fff001fedcb = 0x93;
    *(uint8_t*)0x7fff001fedca = 0xc9;
    *(uint8_t*)0x7fff001fedc9 = 0x67;
    *(uint64_t*)0x7fff001fedc8 = v3863;

    // 0x14199062d: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v3883;

    // 0x14199063b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3914;

    // 0x141990662: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x57ff9f8649eed687;

    // 0x1419906ac: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x978b5c26caa6f801;

    // 0x1419906b8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4064;

    // 0x1419906c0: mov dword ptr [rbp - 0x1c], edi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1419906fd: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v4132;

    // 0x141990717: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe97d198be827b819;

    // 0x141990720: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x14199078f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4248;

    // 0x141990876: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1419908af: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419908b9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x85;
    *(uint8_t*)0x7fff001fee46 = 0x3c;
    *(uint8_t*)0x7fff001fee45 = 0x50;
    *(uint8_t*)0x7fff001fee44 = 0xf3;
    *(uint8_t*)0x7fff001fee43 = 0xac;
    *(uint8_t*)0x7fff001fee42 = 0x39;
    *(uint8_t*)0x7fff001fee41 = 0x64;
    *(uint64_t*)0x7fff001fee40 = v4344;

    // 0x1419908bd: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v4438;

    // 0x1419908c2: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t144;
    *(uint8_t*)0x7fff001fee76 = t145;
    *(uint8_t*)0x7fff001fee75 = t146;
    *(uint8_t*)0x7fff001fee74 = t147;
    *(uint8_t*)0x7fff001fee73 = t148;
    *(uint8_t*)0x7fff001fee72 = t149;
    *(uint8_t*)0x7fff001fee71 = t150;
    *(uint64_t*)0x7fff001fee70 = v4543;

    // 0x1419908c7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t151;
    *(uint8_t*)0x7fff001fefb6 = t152;
    *(uint8_t*)0x7fff001fefb5 = t153;
    *(uint8_t*)0x7fff001fefb4 = t154;
    *(uint8_t*)0x7fff001fefb3 = t155;
    *(uint8_t*)0x7fff001fefb2 = t156;
    *(uint8_t*)0x7fff001fefb1 = t157;
    *(uint64_t*)0x7fff001fefb0 = v4559;

    // 0x1419908cf: mov dword ptr [r12 + 0x198], r9d
    *(uint32_t*)0x7fff001fefd8 = 0x8;

    // 0x1419908f0: mov dword ptr [r12 + 0x19c], edx
    *(uint32_t*)0x7fff001fefdc = 0x0;

    // 0x14199091f: mov dword ptr [r12 + 0x1a0], edx
    *(uint32_t*)0x7fff001fefe0 = 0x403b75d1;

    // 0x141990937: mov dword ptr [r12 + 0x1a4], edx
    *(uint32_t*)0x7fff001fefe4 = 0x1;

    // 0x14199094c: mov dword ptr [r12 + 0x1a8], 0xa552ce1d
    *(uint32_t*)0x7fff001fefe8 = 0xa552ce1d;

    // 0x14199095b: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v4923;

    // 0x1403f1346: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x1403f134b;

    // 0x1403f1353: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x1403f1357;

    // 0x140088fbd: push r15
    *(uint8_t*)0x7fff001feff7 = t158;
    *(uint8_t*)0x7fff001feff6 = t159;
    *(uint8_t*)0x7fff001feff5 = t160;
    *(uint8_t*)0x7fff001feff4 = t161;
    *(uint8_t*)0x7fff001feff3 = t162;
    *(uint8_t*)0x7fff001feff2 = t163;
    *(uint8_t*)0x7fff001feff1 = t164;
    *(uint64_t*)0x7fff001feff0 = v5094;

    // 0x140088fbf: push r14
    *(uint8_t*)0x7fff001fefef = t165;
    *(uint8_t*)0x7fff001fefee = t166;
    *(uint8_t*)0x7fff001fefed = t167;
    *(uint8_t*)0x7fff001fefeb = t168;
    *(uint8_t*)0x7fff001fefea = t169;
    *(uint8_t*)0x7fff001fefe9 = t170;
    *(uint64_t*)0x7fff001fefe8 = v5070;

    // 0x140088fc1: push r13
    *(uint8_t*)0x7fff001fefe7 = t171;
    *(uint8_t*)0x7fff001fefe6 = t172;
    *(uint8_t*)0x7fff001fefe5 = t173;
    *(uint8_t*)0x7fff001fefe4 = t174;
    *(uint8_t*)0x7fff001fefe3 = t175;
    *(uint8_t*)0x7fff001fefe2 = t176;
    *(uint8_t*)0x7fff001fefe1 = t177;
    *(uint64_t*)0x7fff001fefe0 = v5092;

    // 0x140088fc3: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5068;

    // 0x140088fc5: push rsi
    *(uint8_t*)0x7fff001fefd7 = t178;
    *(uint8_t*)0x7fff001fefd6 = t179;
    *(uint8_t*)0x7fff001fefd5 = t180;
    *(uint8_t*)0x7fff001fefd4 = t181;
    *(uint8_t*)0x7fff001fefd3 = t182;
    *(uint8_t*)0x7fff001fefd2 = t183;
    *(uint8_t*)0x7fff001fefd1 = t184;
    *(uint64_t*)0x7fff001fefd0 = v5078;

    // 0x140088fc6: push rdi
    *(uint8_t*)0x7fff001fefcf = t185;
    *(uint8_t*)0x7fff001fefce = t186;
    *(uint8_t*)0x7fff001fefcd = t187;
    *(uint8_t*)0x7fff001fefcc = t188;
    *(uint8_t*)0x7fff001fefcb = t189;
    *(uint8_t*)0x7fff001fefca = t190;
    *(uint8_t*)0x7fff001fefc9 = t191;
    *(uint64_t*)0x7fff001fefc8 = v5110;

    // 0x140088fc7: push rbp
    *(uint8_t*)0x7fff001fefc7 = t192;
    *(uint8_t*)0x7fff001fefc6 = t193;
    *(uint8_t*)0x7fff001fefc5 = t194;
    *(uint8_t*)0x7fff001fefc4 = t195;
    *(uint8_t*)0x7fff001fefc3 = t196;
    *(uint8_t*)0x7fff001fefc2 = t197;
    *(uint8_t*)0x7fff001fefc1 = t198;
    *(uint64_t*)0x7fff001fefc0 = v5100;

    // 0x140088fc8: push rbx
    *(uint8_t*)0x7fff001fefbf = t199;
    *(uint8_t*)0x7fff001fefbe = t200;
    *(uint8_t*)0x7fff001fefbd = t201;
    *(uint8_t*)0x7fff001fefbc = t202;
    *(uint8_t*)0x7fff001fefbb = t203;
    *(uint8_t*)0x7fff001fefba = t204;
    *(uint8_t*)0x7fff001fefb9 = t205;
    *(uint64_t*)0x7fff001fefb8 = v5108;

    // 0x14008901f: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0xc3e20ee417b3f83f: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = 0x3b;
```
