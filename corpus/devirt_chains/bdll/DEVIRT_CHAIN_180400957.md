# Devirtualized pseudocode — chain bdll_180400957

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180400957` |
| seed | `0x884915baf86431d8` |
| insns_emulated | `4000` |
| expected_insns | `15619` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1815beac1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3379 |
| raw mem_writes | 3066 |
| stmts after lifting | 6445 |
| constant-only writes before fold | 5545 |
| constant-only writes after fold  | 5545 |
| byte-stores coalesced | 361 |
| stmts killed by DCE | 3459 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x466f07e6aa73
   rcx = 0x7e6aa73
   rdx = 0x0
   r12 = 0xa7c1692aadee3ea1
   r13 = 0x3b672ed09c40258e
   rsp = 0x7fff001fe720
   rip = 0x1815beac5
```

## CSE common sub-expressions

```
    t1 = (v2856 - v2792)
    t2 = (v2866 - v2800)
    t3 = (v2919 + v2868)
    t4 = (v2800 + v2792)
    t5 = (v3283 + 0x1c)
    t6 = (v3279 >> 0x2a)
    t7 = zext<?>(v3307)
    t8 = (v3281 & v3350)
    t9 = concat(0x0, (((~(v3368) & ~(v3372)) == 1) ? 0x1 : 0x0))
   t10 = (v3285 & v3350)
   t11 = zext<?>(v3391)
   t12 = (v3410 - v2792)
   t13 = (v3414 + v3376)
   t14 = (v3392 << 0x2a)
   t15 = (v3422 + v3430)
   t16 = (v3343 + v2792)
   t17 = (v3491 - v3468)
   t18 = (v3512 + v3522)
   t19 = (v3545 + v3537)
   t20 = (v3555 + v3468)
   t21 = (v3791 - v3680)
   t22 = (v3804 - v3782)
   t23 = (v3837 + v3829)
   t24 = (v3782 + v3680)
   t25 = (v3412 + v2858)
   t26 = (v2858 - v3888)
   t27 = (v3903 + v3895)
   t28 = (v3888 + v2792)
   t29 = extract<63:56>(v2059)
   t30 = extract<55:48>(v2059)
   t31 = extract<47:40>(v2059)
   t32 = extract<39:32>(v2059)
   t33 = extract<31:24>(v2059)
   t34 = extract<23:16>(v2059)
   t35 = extract<15:8>(v2059)
   t36 = extract<63:56>(v2050)
   t37 = extract<55:48>(v2050)
   t38 = extract<47:40>(v2050)
   t39 = extract<39:32>(v2050)
   t40 = extract<31:24>(v2050)
   t41 = extract<23:16>(v2050)
   t42 = extract<15:8>(v2050)
   t43 = extract<63:56>(v2056)
   t44 = extract<55:48>(v2056)
   t45 = extract<47:40>(v2056)
   t46 = extract<39:32>(v2056)
   t47 = extract<31:24>(v2056)
   t48 = extract<23:16>(v2056)
   t49 = extract<15:8>(v2056)
   t50 = extract<63:56>(v2048)
   t51 = extract<55:48>(v2048)
   t52 = extract<47:40>(v2048)
   t53 = extract<39:32>(v2048)
   t54 = extract<31:24>(v2048)
   t55 = extract<23:16>(v2048)
   t56 = extract<15:8>(v2048)
   t57 = extract<63:56>(v2049)
   t58 = extract<55:48>(v2049)
   t59 = extract<47:40>(v2049)
   t60 = extract<39:32>(v2049)
   t61 = extract<31:24>(v2049)
   t62 = extract<23:16>(v2049)
   t63 = extract<15:8>(v2049)
   t64 = extract<63:56>(v2055)
   t65 = extract<55:48>(v2055)
   t66 = extract<47:40>(v2055)
   t67 = extract<39:32>(v2055)
   t68 = extract<31:24>(v2055)
   t69 = extract<23:16>(v2055)
   t70 = extract<15:8>(v2055)
   t71 = extract<63:56>(v2054)
   t72 = extract<55:48>(v2054)
   t73 = extract<47:40>(v2054)
   t74 = extract<39:32>(v2054)
   t75 = extract<31:24>(v2054)
   t76 = extract<23:16>(v2054)
   t77 = extract<15:8>(v2054)
   t78 = extract<63:56>(v2051)
   t79 = extract<55:48>(v2051)
   t80 = extract<47:40>(v2051)
   t81 = extract<39:32>(v2051)
   t82 = extract<31:24>(v2051)
   t83 = extract<23:16>(v2051)
   t84 = extract<15:8>(v2051)
   t85 = extract<63:56>(v2247)
   t86 = extract<55:48>(v2247)
   t87 = extract<47:40>(v2247)
   t88 = extract<39:32>(v2247)
   t89 = extract<31:24>(v2247)
   t90 = extract<23:16>(v2247)
   t91 = extract<15:8>(v2247)
   t92 = extract<63:56>(v2058)
   t93 = extract<55:48>(v2058)
   t94 = extract<47:40>(v2058)
   t95 = extract<39:32>(v2058)
   t96 = extract<31:24>(v2058)
   t97 = extract<23:16>(v2058)
   t98 = extract<15:8>(v2058)
   t99 = extract<63:56>(v2053)
  t100 = extract<55:48>(v2053)
  t101 = extract<47:40>(v2053)
  t102 = extract<39:32>(v2053)
  t103 = extract<31:24>(v2053)
  t104 = extract<23:16>(v2053)
  t105 = extract<15:8>(v2053)
  t106 = extract<63:56>(v2057)
  t107 = extract<55:48>(v2057)
  t108 = extract<47:40>(v2057)
  t109 = extract<39:32>(v2057)
  t110 = extract<31:24>(v2057)
  t111 = extract<23:16>(v2057)
  t112 = extract<15:8>(v2057)
  t113 = extract<63:56>(v2959)
  t114 = extract<55:48>(v2959)
  t115 = extract<47:40>(v2959)
  t116 = extract<39:32>(v2959)
  t117 = extract<31:24>(v2959)
  t118 = extract<23:16>(v2959)
  t119 = extract<15:8>(v2959)
  t120 = extract<31:0>(v3293)
  t121 = -(v3352)
  t122 = (v3376 - 0x1c)
  t123 = ((extract<31:0>(v3374) + v3307) + zext<?>(v3385))
  t124 = extract<63:56>(v3491)
  t125 = extract<55:48>(v3491)
  t126 = extract<47:40>(v3491)
  t127 = extract<39:32>(v3491)
  t128 = extract<31:24>(v3491)
  t129 = extract<23:16>(v3491)
  t130 = extract<15:8>(v3491)
  t131 = extract<63:56>(v3557)
  t132 = extract<55:48>(v3557)
  t133 = extract<47:40>(v3557)
  t134 = extract<39:32>(v3557)
  t135 = extract<31:24>(v3557)
  t136 = extract<23:16>(v3557)
  t137 = extract<15:8>(v3557)
  t138 = extract<63:56>(v3600)
  t139 = extract<55:48>(v3600)
  t140 = extract<47:40>(v3600)
  t141 = extract<39:32>(v3600)
  t142 = extract<31:24>(v3600)
  t143 = extract<23:16>(v3600)
  t144 = extract<15:8>(v3600)
  t145 = extract<63:56>(v3654)
  t146 = extract<55:48>(v3654)
  t147 = extract<47:40>(v3654)
  t148 = extract<39:32>(v3654)
  t149 = extract<31:24>(v3654)
  t150 = extract<23:16>(v3654)
  t151 = extract<15:8>(v3654)
  t152 = extract<63:56>(v3667)
  t153 = extract<55:48>(v3667)
  t154 = extract<47:40>(v3667)
  t155 = extract<39:32>(v3667)
  t156 = extract<31:24>(v3667)
  t157 = extract<23:16>(v3667)
  t158 = extract<15:8>(v3667)
  t159 = extract<63:56>(v3695)
  t160 = extract<55:48>(v3695)
  t161 = extract<47:40>(v3695)
  t162 = extract<39:32>(v3695)
  t163 = extract<31:24>(v3695)
  t164 = extract<23:16>(v3695)
  t165 = extract<15:8>(v3695)
  t166 = extract<63:56>(v3708)
  t167 = extract<55:48>(v3708)
  t168 = extract<47:40>(v3708)
  t169 = extract<39:32>(v3708)
  t170 = extract<31:24>(v3708)
  t171 = extract<23:16>(v3708)
  t172 = extract<15:8>(v3708)
  t173 = extract<63:56>(v3680)
  t174 = extract<55:48>(v3680)
  t175 = extract<47:40>(v3680)
  t176 = extract<39:32>(v3680)
  t177 = extract<31:24>(v3680)
  t178 = extract<23:16>(v3680)
  t179 = extract<15:8>(v3680)
  t180 = extract<63:56>(v3859)
  t181 = extract<55:48>(v3859)
  t182 = extract<47:40>(v3859)
  t183 = extract<39:32>(v3859)
  t184 = extract<31:24>(v3859)
  t185 = extract<23:16>(v3859)
  t186 = extract<15:8>(v3859)
  t187 = extract<63:56>(v3936)
  t188 = extract<55:48>(v3936)
  t189 = extract<47:40>(v3936)
  t190 = extract<39:32>(v3936)
  t191 = extract<31:24>(v3936)
  t192 = extract<23:16>(v3936)
  t193 = extract<15:8>(v3936)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18156afef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815bb0ef: mov rbp, rsp
    rbp = v2770;

    // 0x1815bb0f2: sub rsp, 0x710
    rsp = 0x7fff001fe720;

    // 0x1815bb0f9: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1815bb101: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x1815bb109: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1815bb153: sub rsi, rdx
    rsi = t1;

    // 0x1815bb156: mov r8, rsi
    r8 = v2858;

    // 0x1815bb159: sub r8, r13
    r8 = t2;

    // 0x1815bb166: mov r9, rbx
    r9 = v2794;

    // 0x1815bb169: xor r9, rdi
    r9 = v2876;

    // 0x1815bb17b: mov rax, r9
    rax = v2887;

    // 0x1815bb18e: add r10, r8
    r10 = t3;

    // 0x1815bb195: mov r8, r9
    r8 = v2887;

    // 0x1815bb1a1: add r13, rdx
    r13 = t4;

    // 0x1815bb1a4: add r13, r10
    r13 = v2951;

    // 0x1815bb1b1: mov r10, r8
    r10 = v2978;

    // 0x1815bb1be: mov r9, rbx
    r9 = v2794;

    // 0x1815bb1c1: xor r9, r8
    r9 = v2987;

    // 0x1815bb1c8: mov rax, r9
    rax = v2998;

    // 0x1815bb1d8: mov rdi, r9
    rdi = v2998;

    // 0x1815bb1ee: mov r11, r10
    r11 = v3015;

    // 0x1815bb1fb: mov r9, rbx
    r9 = v2794;

    // 0x1815bb1fe: xor r9, r8
    r9 = v3057;

    // 0x1815bb205: mov rax, r9
    rax = v3068;

    // 0x1815bb222: mov rdi, r9
    rdi = v3068;

    // 0x1815bb25f: mov r9, rbx
    r9 = v2794;

    // 0x1815bb262: xor r9, r8
    r9 = v3168;

    // 0x1815bb269: mov rax, r9
    rax = v3179;

    // 0x1815bb272: mov r10, r9
    r10 = v3179;

    // 0x1815bb29f: mov r10, rax
    r10 = v3244;

    // 0x1815bb2c4: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1815bb2cc: lea r9, [rax + rdi]
    r9 = v3279;

    // 0x1815bb2d0: lea rcx, [rax + rdi]
    rcx = v3279;

    // 0x1815bb2d4: add rcx, 0x1c
    rcx = t5;

    // 0x1815bb2d8: shr rdi, 0x2a
    rdi = t6;

    // 0x1815bb2e0: add eax, edi
    rax = t7;

    // 0x1815bb2f0: add rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1815bb313: and r9, r11
    r9 = t8;

    // 0x1815bb31c: seta r10b
    r10 = t9;

    // 0x1815bb320: and rcx, r11
    rcx = t10;

    // 0x1815bb327: adc r10d, eax
    r10 = t11;

    // 0x1815bb337: mov rax, r8
    rax = v3402;

    // 0x1815bb33a: mov r11, r8
    r11 = v3402;

    // 0x1815bb33d: sub rax, rdx
    rax = t12;

    // 0x1815bb340: add rax, rcx
    rax = t13;

    // 0x1815bb343: shl r10, 0x2a
    r10 = t14;

    // 0x1815bb347: add rax, r10
    rax = t15;

    // 0x1815bb35b: mov r13, r14
    r13 = v2796;

    // 0x1815bb361: lea rcx, [rdi + rdx]
    rcx = t16;

    // 0x1815bb369: mov r9, r8
    r9 = v3470;

    // 0x1815bb381: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1815bb390: sub r8, rcx
    r8 = t17;

    // 0x1815bb393: add r8, rdi
    r8 = v3504;

    // 0x1815bb3a3: add r8, rdi
    r8 = t18;

    // 0x1815bb3a6: sub r8, rax
    r8 = v3529;

    // 0x1815bb3b3: add rdi, r8
    rdi = t19;

    // 0x1815bb3c0: add r8, rcx
    r8 = t20;

    // 0x1815bb3d1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1815bb3dc: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1815bb40e: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1815bb41a: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815bb429: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x1815bb431: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1815bb440: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1815bb44f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1815bb495: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v2959;

    // 0x1815bb49c: movups xmm0, xmmword ptr [rcx + r12]
    zmm0 = 0x0;

    // 0x1815bb4a5: add rax, r8
    rax = v3557;

    // 0x1815bb4a8: movdqu xmm1, xmmword ptr [rdi + rax]
    zmm1 = 0x0;

    // 0x1815bb4c1: mov rax, r12
    rax = v3789;

    // 0x1815bb4cb: sub rax, r10
    rax = t21;

    // 0x1815bb4ce: mov rcx, r15
    rcx = v2854;

    // 0x1815bb4dc: sub rax, rdi
    rax = t22;

    // 0x1815bb4e9: add rcx, rax
    rcx = t23;

    // 0x1815bb4f0: add rdi, r10
    rdi = t24;

    // 0x1815bb4f3: add rdi, rcx
    rdi = v3851;

    // 0x1815bb4fd: add r11, rsi
    r11 = t25;

    // 0x1815bb50d: sub rsi, rcx
    rsi = t26;

    // 0x1815bb51a: add rax, rsi
    rax = t27;

    // 0x1815bb51d: add rcx, rdx
    rcx = t28;

    // 0x1815bb52b: add rcx, rax
    rcx = v3913;

    // 0x1815bb543: mov r10, rcx
    r10 = v3955;

    // 0x1815bb55c: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x1815bb595: mov rdi, r13
    rdi = v3458;

    // 0x1815bb5b0: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3682;

    // 0x1815bb5c7: add rcx, rax
    rcx = v4116;

    // 0x1815bb5fa: mov rdx, r13
    rdx = v4087;

    // 0x1815bb603: add rdx, rax
    rdx = v4190;

    // 0x1815bb606: sub rdx, rcx
    rdx = v4198;

    // 0x1815bb609: add rcx, r12
    rcx = v3789;

    // 0x1815bb634: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v3626;

    // 0x1815bb643: mov r15, r14
    r15 = v3652;

    // 0x1815bb74e: mov rsi, rcx
    rsi = v4676;

    // 0x1815bb797: mov r12, qword ptr [rbp - 0x60]
    r12 = v3458;

    // 0x1815bb7aa: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4331;

    // 0x1815bb7b6: mov r9, qword ptr [rbp - 0x40]
    r9 = v3968;

    // 0x1815bb7d1: mov rbx, r12
    rbx = v4815;

    // 0x1815bb819: mov rax, r9
    rax = v4868;

    // 0x1815bb8ba: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3981;

    // 0x1815bb9c7: mov r11, rsi
    r11 = v5702;

    // 0x1815bb9ca: xor r11, rax
    r11 = v5709;

    // 0x1815bb9d1: mov rax, qword ptr [rbp - 0x60]
    rax = v3458;

    // 0x1815bb9dd: mov rax, r11
    rax = v5720;

    // 0x1815bb9e5: mov rdi, r11
    rdi = v5720;

    // 0x1815bb9fb: mov r15, rsi
    r15 = v5702;

    // 0x1815bb9fe: xor r15, rax
    r15 = v5772;

    // 0x1815bba05: mov rax, r15
    rax = v5783;

    // 0x1815bba0d: mov r12, r15
    r12 = v5783;

    // 0x1815bba23: mov r9, rsi
    r9 = v5702;

    // 0x1815bba26: xor r9, rax
    r9 = v5816;

    // 0x1815bba2d: mov rax, r9
    rax = v5827;

    // 0x1815bba47: mov r8, r9
    r8 = v5827;

    // 0x1815bba5d: xor rsi, r13
    rsi = v5882;

    // 0x1815bba64: mov rax, rsi
    rax = v5891;

    // 0x1815bba7e: mov rbx, rsi
    rbx = v5891;

    // 0x1815bba87: shr rbx, cl
    rbx = v5942;

    // 0x1815bba9b: xor r12, r15
    r12 = v5783;

    // 0x1815bbb25: mov rax, qword ptr [rbp - 0x60]
    rax = v3458;

    // 0x1815bbb2f: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4797;

    // 0x1815bbb46: mov r14, qword ptr [rbp - 0x40]
    r14 = v3968;

    // 0x1815bbb51: mov r9, qword ptr [rbp - 0x28]
    r9 = v4276;

    // 0x1815bbb9e: mov rax, qword ptr [rbp - 0x10]
    rax = v4331;

    // 0x1815bbbba: mov r11, r9
    r11 = v6203;

    // 0x1815bbbc2: mov r13, rax
    r13 = v6308;

    // 0x1815bbc2c: mov r9, r8
    r9 = v6502;

    // 0x1815bbc7e: mov rsi, rcx
    rsi = v6629;

    // 0x1815bbcd5: mov rcx, r11
    rcx = v6348;

    // 0x1815bbce3: mov rax, r13
    rax = v6359;

    // 0x1815bbcf1: mov rdx, r14
    rdx = v6192;

    // 0x1815bbd1c: mov rcx, r13
    rcx = v6359;

    // 0x1815bbd2a: mov r12, r14
    r12 = v6192;

    // 0x1815bbd31: mov r8, r11
    r8 = v6348;

    // 0x1815bbd5d: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v6207;

    // 0x1815bbd8f: mov r11, qword ptr [rbp - 0x80]
    r11 = v5101;

    // 0x1815bbf41: mov r8, rdx
    r8 = v7722;

    // 0x1815bbf44: xor r8, rax
    r8 = v7729;

    // 0x1815bbf4b: mov rax, r8
    rax = v7740;

    // 0x1815bbf57: mov r9, r8
    r9 = v7740;

    // 0x1815bbf6d: mov rdi, rdx
    rdi = v7722;

    // 0x1815bbf70: xor rdi, rax
    rdi = v7775;

    // 0x1815bbf77: mov rax, rdi
    rax = v7786;

    // 0x1815bbf7f: mov r10, rdi
    r10 = v7786;

    // 0x1815bbf95: mov r15, rdx
    r15 = v7722;

    // 0x1815bbf98: xor r15, r14
    r15 = v7819;

    // 0x1815bbf9f: mov rax, r15
    rax = v7830;

    // 0x1815bbfaa: mov r12, r15
    r12 = v7830;

    // 0x1815bbfc0: xor rdx, r11
    rdx = v7870;

    // 0x1815bbfc7: mov rax, rdx
    rax = v7879;

    // 0x1815bbfd5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6800;

    // 0x1815bbfef: mov rbx, rdx
    rbx = v7879;

    // 0x1815bbffb: xor r9, r8
    r9 = v7740;

    // 0x1815bc00c: xor r10, rdi
    r10 = v7786;

    // 0x1815bc096: mov rax, qword ptr [rbp - 0x68]
    rax = v6140;

    // 0x1815bc0a3: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v6753;

    // 0x1815bc0e0: mov rdi, r10
    rdi = v8222;

    // 0x1815bc0e3: xor rdi, rax
    rdi = v8229;

    // 0x1815bc0ea: mov rax, rdi
    rax = v8240;

    // 0x1815bc0f6: mov r8, rdi
    r8 = v8240;

    // 0x1815bc10c: mov rbx, r10
    rbx = v8222;

    // 0x1815bc10f: xor rbx, r11
    rbx = v8275;

    // 0x1815bc116: mov rax, rbx
    rax = v8286;

    // 0x1815bc11e: mov r15, rbx
    r15 = v8286;

    // 0x1815bc134: mov rdx, r10
    rdx = v8222;

    // 0x1815bc137: xor rdx, r12
    rdx = v8319;

    // 0x1815bc13e: mov rax, rdx
    rax = v8330;

    // 0x1815bc146: mov r13, rdx
    r13 = v8330;

    // 0x1815bc15c: xor r10, r9
    r10 = v8363;

    // 0x1815bc163: mov rax, r10
    rax = v8372;

    // 0x1815bc16b: mov rsi, r10
    rsi = v8372;

    // 0x1815bc177: xor r8, rdi
    r8 = v8240;

    // 0x1815bc188: xor r15, rbx
    r15 = v8286;

    // 0x1815bc19f: xor r13, rdx
    r13 = v8330;

    // 0x1815bc1b9: xor rsi, r10
    rsi = v8372;

    // 0x1815bc1e2: mov r12, qword ptr [rbp - 0x60]
    r12 = v3458;

    // 0x1815bc20e: mov r11, qword ptr [rbp - 0x88]
    r11 = v7903;

    // 0x1815bc224: mov rax, qword ptr [rbp - 0x208]
    rax = v4739;

    // 0x1815bc231: mov rdx, rax
    rdx = v8621;

    // 0x1815bc25b: mov rsi, qword ptr [rbp - 0x318]
    rsi = v7363;

    // 0x1815bc2a3: mov rax, qword ptr [rbp - 0x80]
    rax = v5101;

    // 0x1815bc2e9: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v6466;

    // 0x1815bc2f4: mov rax, qword ptr [rbp - 0x230]
    rax = v6716;

    // 0x1815bc339: mov r9, qword ptr [rbp - 0x28]
    r9 = v4276;

    // 0x1815bc340: mov r8, qword ptr [rbp - 0x40]
    r8 = v3968;

    // 0x1815bc3b7: mov r13, r9
    r13 = v9075;

    // 0x1815bc3ba: mov r10, r9
    r10 = v9075;

    // 0x1815bc3c7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4331;

    // 0x1815bc3cb: mov rax, rsi
    rax = v9300;

    // 0x1815bc3d9: mov r12, r8
    r12 = v9079;

    // 0x1815bc3dc: mov rax, r8
    rax = v9079;

    // 0x1815bc409: mov rdi, r9
    rdi = v9382;

    // 0x1815bc413: mov rax, rsi
    rax = v9300;

    // 0x1815bc416: mov r11, rsi
    r11 = v9300;

    // 0x1815bc424: mov rsi, r8
    rsi = v9079;

    // 0x1815bc42b: mov rax, r10
    rax = v9282;

    // 0x1815bc42e: mov r14, r10
    r14 = v9282;

    // 0x1815bc46f: mov r15, r12
    r15 = v9322;

    // 0x1815bc479: mov rdi, r15
    rdi = v9552;

    // 0x1815bc486: mov r15, r14
    r15 = v9525;

    // 0x1815bc490: mov r14, r11
    r14 = v9574;

    // 0x1815bc526: mov r8, qword ptr [rbp - 0x10]
    r8 = v4331;

    // 0x1815bc52a: mov rax, r8
    rax = v9850;

    // 0x1815bc538: mov rsi, r12
    rsi = v9322;

    // 0x1815bc546: mov rax, qword ptr [rbp - 0x28]
    rax = v4276;

    // 0x1815bc54a: mov rdi, rax
    rdi = v9892;

    // 0x1815bc569: mov r14, rax
    r14 = v9892;

    // 0x1815bc56c: mov r15, rax
    r15 = v9892;

    // 0x1815bc57a: mov rax, r8
    rax = v9850;

    // 0x1815bc588: mov r9, r12
    r9 = v9322;

    // 0x1815bc598: mov rdx, r8
    rdx = v9850;

    // 0x1815bc5a6: mov r10, r12
    r10 = v9322;

    // 0x1815bc5df: mov rax, qword ptr [rbp - 0x80]
    rax = v5101;

    // 0x1815bc64e: mov rax, qword ptr [rbp - 0x2b0]
    rax = v10063;

    // 0x1815bc661: mov rax, qword ptr [rbp - 0xf0]
    rax = v9382;

    // 0x1815bc6dc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9382;

    // 0x1815bc6eb: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10338;

    // 0x1815bc77b: mov r8, rsi
    r8 = v10731;

    // 0x1815bc77e: xor r8, rax
    r8 = v10738;

    // 0x1815bc785: mov rax, r8
    rax = v10749;

    // 0x1815bc790: mov r11, r8
    r11 = v10749;

    // 0x1815bc7a6: mov r15, rsi
    r15 = v10731;

    // 0x1815bc7a9: xor r15, rax
    r15 = v10784;

    // 0x1815bc7b0: mov rax, r15
    rax = v10795;

    // 0x1815bc7b8: mov r14, r15
    r14 = v10795;

    // 0x1815bc7ce: mov r12, rsi
    r12 = v10731;

    // 0x1815bc7d1: xor r12, rdx
    r12 = v10828;

    // 0x1815bc7d8: mov rax, r12
    rax = v10839;

    // 0x1815bc7e0: mov r13, r12
    r13 = v10839;

    // 0x1815bc7f6: xor rsi, rdi
    rsi = v10872;

    // 0x1815bc7fd: mov rax, rsi
    rax = v10881;

    // 0x1815bc80c: mov r10, rsi
    r10 = v10881;

    // 0x1815bc85d: xor r13, r12
    r13 = v10839;

    // 0x1815bc877: xor r10, rsi
    r10 = v10881;

    // 0x1815bc8a5: mov r14, qword ptr [rbp - 0x40]
    r14 = v3968;

    // 0x1815bc8a9: mov r12, r14
    r12 = v11110;

    // 0x1815bc8b0: mov r13, qword ptr [rbp - 0x28]
    r13 = v4276;

    // 0x1815bc8b4: mov rcx, r13
    rcx = v11121;

    // 0x1815bc8c4: mov r8, rcx
    r8 = v11125;

    // 0x1815bc8da: mov r10, rcx
    r10 = v11167;

    // 0x1815bc8fb: mov rax, qword ptr [rbp - 0x68]
    rax = v6140;

    // 0x1815bc8ff: mov rsi, qword ptr [rbp - 0x190]
    rsi = v9818;

    // 0x1815bc92f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4331;

    // 0x1815bc933: mov rax, rdx
    rax = v11303;

    // 0x1815bc95e: mov rax, r13
    rax = v11121;

    // 0x1815bc967: mov rsi, rax
    rsi = v11364;

    // 0x1815bc974: mov rax, rdx
    rax = v11303;

    // 0x1815bc982: mov rdx, r14
    rdx = v11110;

    // 0x1815bc9eb: mov r9, r13
    r9 = v11121;

    // 0x1815bc9f9: mov r13, qword ptr [rbp - 0x10]
    r13 = v4331;

    // 0x1815bc9fd: mov r8, r13
    r8 = v11578;

    // 0x1815bca0b: mov r10, r14
    r10 = v11110;

    // 0x1815bca92: mov rax, r14
    rax = v11110;

    // 0x1815bca99: mov r8, r13
    r8 = v11578;

    // 0x1815bcaa4: mov r15, qword ptr [rbp - 0x30]
    r15 = v3639;

    // 0x1815bcaae: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4276;

    // 0x1815bcab2: mov r9, rsi
    r9 = v11863;

    // 0x1815bcac5: mov r10, r13
    r10 = v11578;

    // 0x1815bcad9: mov rax, r13
    rax = v11578;

    // 0x1815bcb10: mov rax, r13
    rax = v11578;

    // 0x1815bcb25: mov rax, r13
    rax = v11578;

    // 0x1815bcb33: mov rcx, r14
    rcx = v11110;

    // 0x1815bcb77: mov r14, qword ptr [rbp - 0x80]
    r14 = v5101;

    // 0x1815bcbed: mov rax, qword ptr [rbp - 0x250]
    rax = v12095;

    // 0x1815bcc00: mov rax, qword ptr [rbp - 0x58]
    rax = v11167;

    // 0x1815bcc7e: mov rax, qword ptr [rbp - 0x58]
    rax = v11167;

    // 0x1815bccbb: mov r9, qword ptr [rbp - 0x2d8]
    r9 = v11894;

    // 0x1815bcd2f: mov r14, rdi
    r14 = v12777;

    // 0x1815bcd32: xor r14, rax
    r14 = v12784;

    // 0x1815bcd39: mov rax, r14
    rax = v12795;

    // 0x1815bcd46: mov rdx, r14
    rdx = v12795;

    // 0x1815bcd5c: mov r10, rdi
    r10 = v12777;

    // 0x1815bcd5f: xor r10, rax
    r10 = v12830;

    // 0x1815bcd66: mov rax, r10
    rax = v12841;

    // 0x1815bcd6f: mov r12, r10
    r12 = v12841;

    // 0x1815bcd85: mov r8, rdi
    r8 = v12777;

    // 0x1815bcd88: xor r8, r13
    r8 = v12874;

    // 0x1815bcd8f: mov rax, r8
    rax = v12885;

    // 0x1815bcd98: mov rbx, r8
    rbx = v12885;

    // 0x1815bcdae: xor rdi, r11
    rdi = v12918;

    // 0x1815bcdb5: mov rax, rdi
    rax = v12927;

    // 0x1815bcdcc: mov r15, rdi
    r15 = v12927;

    // 0x1815bce8f: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v11807;

    // 0x1815bcecc: mov rdx, r8
    rdx = v13253;

    // 0x1815bcecf: xor rdx, rax
    rdx = v13260;

    // 0x1815bced6: mov rax, rdx
    rax = v13271;

    // 0x1815bcee2: mov r9, rdx
    r9 = v13271;

    // 0x1815bcef8: mov r14, r8
    r14 = v13253;

    // 0x1815bcefb: xor r14, r11
    r14 = v13306;

    // 0x1815bcf02: mov rax, r14
    rax = v13317;

    // 0x1815bcf0a: mov r10, r14
    r10 = v13317;

    // 0x1815bcf20: mov rdi, r8
    rdi = v13253;

    // 0x1815bcf23: xor rdi, r12
    rdi = v13350;

    // 0x1815bcf2a: mov rax, rdi
    rax = v13361;

    // 0x1815bcf32: mov r13, rdi
    r13 = v13361;

    // 0x1815bcf48: xor r8, rbx
    r8 = v13394;

    // 0x1815bcf4f: mov rax, r8
    rax = v13403;

    // 0x1815bcf57: mov rsi, r8
    rsi = v13403;

    // 0x1815bcf63: xor r9, rdx
    r9 = v13271;

    // 0x1815bcf74: xor r10, r14
    r10 = v13317;

    // 0x1815bcf8b: xor r13, rdi
    r13 = v13361;

    // 0x1815bcfd4: mov r13, qword ptr [rbp - 0x60]
    r13 = v3458;

    // 0x1815bd00a: mov rcx, qword ptr [rbp - 0x388]
    rcx = v9781;

    // 0x1815bd031: mov rdx, rcx
    rdx = v13641;

    // 0x1815bd054: mov r8, qword ptr [rbp - 0x268]
    r8 = v12677;

    // 0x1815bd089: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v9728;

    // 0x1815bd0ec: mov rdx, qword ptr [rbp - 0x210]
    rdx = v11521;

    // 0x1815bd13c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4276;

    // 0x1815bd14f: mov r8, r13
    r8 = v13561;

    // 0x1815bd1bd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4331;

    // 0x1815bd1c3: mov rax, qword ptr [rbp - 0x30]
    rax = v3639;

    // 0x1815bd1dd: mov rcx, rdi
    rcx = v14330;

    // 0x1815bd1ed: mov rdx, rax
    rdx = v14334;

    // 0x1815bd232: mov rcx, rdx
    rcx = v14398;

    // 0x1815bd28f: mov rcx, qword ptr [rbp - 0x228]
    rcx = v4997;

    // 0x1815bd2ae: mov rax, qword ptr [rbp - 0x80]
    rax = v5101;

    // 0x1815bd2ca: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4939;

    // 0x1815bd300: mov rdx, rsi
    rdx = v14689;

    // 0x1815bd30d: mov r8, rcx
    r8 = v14607;

    // 0x1815bd322: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v14347;

    // 0x1815bd441: mov r9, rsi
    r9 = v15234;

    // 0x1815bd444: xor r9, rax
    r9 = v15241;

    // 0x1815bd44b: mov rax, r9
    rax = v15252;

    // 0x1815bd456: mov r11, r9
    r11 = v15252;

    // 0x1815bd46c: mov r12, rsi
    r12 = v15234;

    // 0x1815bd46f: xor r12, rax
    r12 = v15287;

    // 0x1815bd476: mov rax, r12
    rax = v15298;

    // 0x1815bd47e: mov r14, r12
    r14 = v15298;

    // 0x1815bd494: mov rdx, rsi
    rdx = v15234;

    // 0x1815bd497: xor rdx, r13
    rdx = v15331;

    // 0x1815bd49e: mov rax, rdx
    rax = v15342;

    // 0x1815bd4b0: mov r10, rdx
    r10 = v15342;

    // 0x1815bd4c6: xor rsi, r15
    rsi = v15389;

    // 0x1815bd4cd: mov rax, rsi
    rax = v15398;

    // 0x1815bd4ea: mov r8, rsi
    r8 = v15398;

    // 0x1815bd542: xor r8, rsi
    r8 = v15398;

    // 0x1815bd5b3: mov r13, qword ptr [rbp - 0x30]
    r13 = v3639;

    // 0x1815bd5c4: mov r15, qword ptr [rbp - 0x270]
    r15 = v6312;

    // 0x1815bd5fb: mov r12, qword ptr [rbp - 0xe0]
    r12 = v6361;

    // 0x1815bd65c: mov r8, rdi
    r8 = v15908;

    // 0x1815bd66d: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v6533;

    // 0x1815bd699: mov rbx, rax
    rbx = v15997;

    // 0x1815bd6f5: mov rdx, r13
    rdx = v15705;

    // 0x1815bd705: mov rax, qword ptr [rbp - 0x118]
    rax = v6820;

    // 0x1815bd728: mov rax, r13
    rax = v15705;

    // 0x1815bd72b: mov rdx, r13
    rdx = v15705;

    // 0x1815bd732: mov r13, qword ptr [rbp - 0x198]
    r13 = v6902;

    // 0x1815bd740: mov rsi, qword ptr [rbp - 0x220]
    rsi = v6967;

    // 0x1815bd776: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5101;

    // 0x1815bd7d8: mov rax, qword ptr [rbp - 0x220]
    rax = v6967;

    // 0x1815bd7ee: mov r13, r9
    r13 = v16488;

    // 0x1815bd7f4: mov rdx, rax
    rdx = v16472;

    // 0x1815bd8ad: mov r9, r13
    r9 = v16504;

    // 0x1815bd93b: mov rbx, rsi
    rbx = v17015;

    // 0x1815bd93e: xor rbx, rax
    rbx = v17022;

    // 0x1815bd945: mov rax, rbx
    rax = v17033;

    // 0x1815bd952: mov rdi, rbx
    rdi = v17033;

    // 0x1815bd968: mov r11, rsi
    r11 = v17015;

    // 0x1815bd96b: xor r11, rax
    r11 = v17068;

    // 0x1815bd972: mov rax, r11
    rax = v17079;

    // 0x1815bd97b: mov r15, r11
    r15 = v17079;

    // 0x1815bd991: mov r13, rsi
    r13 = v17015;

    // 0x1815bd994: xor r13, r12
    r13 = v17112;

    // 0x1815bd99b: mov rax, r13
    rax = v17123;

    // 0x1815bd9a7: mov r9, r13
    r9 = v17123;

    // 0x1815bd9bd: xor rsi, r10
    rsi = v17163;

    // 0x1815bd9c4: mov rax, rsi
    rax = v17172;

    // 0x1815bd9d3: mov r8, qword ptr [rbp - 0xa0]
    r8 = v16168;

    // 0x1815bd9ed: mov rdx, rsi
    rdx = v17172;

    // 0x1815bd9f9: xor rdi, rbx
    rdi = v17033;

    // 0x1815bda0a: xor r15, r11
    r15 = v17079;

    // 0x1815bda2b: xor r9, r13
    r9 = v17123;

    // 0x1815bdaa4: mov rdx, qword ptr [rbp - 0x290]
    rdx = v16121;

    // 0x1815bdabb: mov r11, qword ptr [rbp - 0x30]
    r11 = v3639;

    // 0x1815bdacf: mov rdx, qword ptr [rbp - 0x240]
    rdx = v4346;

    // 0x1815bdae6: mov r13, rdx
    r13 = v17523;

    // 0x1815bdb33: mov r8, qword ptr [rbp - 0x248]
    r8 = v4517;

    // 0x1815bdc1b: mov r10, r9
    r10 = v17970;

    // 0x1815bdc1e: xor r10, r14
    r10 = v17977;

    // 0x1815bdc25: mov rax, r10
    rax = v17988;

    // 0x1815bdc31: mov rdi, r10
    rdi = v17988;

    // 0x1815bdc47: mov r11, r9
    r11 = v17970;

    // 0x1815bdc4a: xor r11, rax
    r11 = v18023;

    // 0x1815bdc51: mov rax, r11
    rax = v18034;

    // 0x1815bdc59: mov rbx, r11
    rbx = v18034;

    // 0x1815bdc6f: mov rdx, r9
    rdx = v17970;

    // 0x1815bdc72: xor rdx, r15
    rdx = v18067;

    // 0x1815bdc79: mov rax, rdx
    rax = v18078;

    // 0x1815bdc81: mov r13, rdx
    r13 = v18078;

    // 0x1815bdc97: xor r9, r8
    r9 = v18111;

    // 0x1815bdc9e: mov rax, r9
    rax = v18120;

    // 0x1815bdca6: mov rsi, r9
    rsi = v18120;

    // 0x1815bdcb2: xor rdi, r10
    rdi = v17988;

    // 0x1815bdd23: mov r11, qword ptr [rbp - 0x60]
    r11 = v3458;

    // 0x1815bdd48: mov r15, qword ptr [rbp - 0xa0]
    r15 = v17196;

    // 0x1815bdd58: mov rax, qword ptr [rbp - 0x108]
    rax = v17819;

    // 0x1815bdd92: mov rsi, qword ptr [rbp - 0x260]
    rsi = v16648;

    // 0x1815bddc5: mov rsi, qword ptr [rbp - 0x2d8]
    rsi = v17849;

    // 0x1815bde18: mov rdx, qword ptr [rbp - 0x368]
    rdx = v15872;

    // 0x1815bde23: mov rax, qword ptr [rbp - 0x228]
    rax = v16084;

    // 0x1815bde69: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3639;

    // 0x1815bde8e: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v15141;

    // 0x1815bdefb: mov r9, qword ptr [rbp - 0x2b8]
    r9 = v15686;

    // 0x1815bdf1f: mov rax, r9
    rax = v19046;

    // 0x1815bdf4f: mov rcx, qword ptr [rbp - 0x350]
    rcx = v17597;

    // 0x1815bdf5b: mov rax, qword ptr [rbp - 0x108]
    rax = v17819;

    // 0x1815bdfb3: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v3626;

    // 0x1815bdff1: mov rax, rcx
    rax = v19287;

    // 0x1815bdfff: mov r12, qword ptr [rbp - 0x30]
    r12 = v3639;

    // 0x1815be003: mov rsi, r12
    rsi = v19401;

    // 0x1815be00f: mov rax, qword ptr [rbp - 0x310]
    rax = v9304;

    // 0x1815be049: mov rdi, r12
    rdi = v19401;

    // 0x1815be05c: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9407;

    // 0x1815be07a: mov r14, rdi
    r14 = v19543;

    // 0x1815be0cf: mov r11, r12
    r11 = v19401;

    // 0x1815be0dd: mov r8, qword ptr [rbp - 0x308]
    r8 = v9532;

    // 0x1815be168: mov rdx, r12
    rdx = v19401;

    // 0x1815be178: mov rcx, qword ptr [rbp - 0x218]
    rcx = v9854;

    // 0x1815be19a: mov r15, r12
    r15 = v19401;

    // 0x1815be1c8: mov rcx, qword ptr [rbp - 0x380]
    rcx = v10010;

    // 0x1815be1e4: mov r11, qword ptr [rbp - 0x80]
    r11 = v5101;

    // 0x1815be204: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9965;

    // 0x1815be39e: mov r11, rsi
    r11 = v20760;

    // 0x1815be3a1: xor r11, rax
    r11 = v20767;

    // 0x1815be3a8: mov rax, r11
    rax = v20778;

    // 0x1815be3b3: mov rdi, r11
    rdi = v20778;

    // 0x1815be3c9: mov r14, rsi
    r14 = v20760;

    // 0x1815be3cc: xor r14, rax
    r14 = v20813;

    // 0x1815be3d3: mov rax, r14
    rax = v20824;

    // 0x1815be3db: mov r15, r14
    r15 = v20824;

    // 0x1815be3f1: mov r13, rsi
    r13 = v20760;

    // 0x1815be3f4: xor r13, r12
    r13 = v20857;

    // 0x1815be3fb: mov rax, r13
    rax = v20868;

    // 0x1815be40d: mov r9, r13
    r9 = v20868;

    // 0x1815be423: xor rsi, r10
    rsi = v20915;

    // 0x1815be42a: mov rax, rsi
    rax = v20924;

    // 0x1815be432: mov rdx, qword ptr [rbp - 0x198]
    rdx = v19932;

    // 0x1815be449: mov r8, rsi
    r8 = v20924;

    // 0x1815be487: xor r9, r13
    r9 = v20868;

    // 0x1815be4c8: mov r8, rdx
    r8 = v20941;

    // 0x1815be4d6: mov r12, qword ptr [rbp - 0x30]
    r12 = v3639;

    // 0x1815be4da: mov rcx, r12
    rcx = v21148;

    // 0x1815be4e1: mov r15, qword ptr [rbp - 0x438]
    r15 = v11307;

    // 0x1815be4f1: mov rdi, rcx
    rdi = v21152;

    // 0x1815be52a: mov rax, qword ptr [rbp - 0x68]
    rax = v6140;

    // 0x1815be52e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v19898;

    // 0x1815be584: mov rsi, qword ptr [rbp - 0x3b8]
    rsi = v11395;

    // 0x1815be590: mov rcx, r12
    rcx = v21148;

    // 0x1815be5aa: mov r14, rsi
    r14 = v21417;

    // 0x1815be5f9: mov r11, r12
    r11 = v21148;

    // 0x1815be607: mov r8, qword ptr [rbp - 0x3c0]
    r8 = v11582;

    // 0x1815be694: mov rsi, r12
    rsi = v21148;

    // 0x1815be697: mov r11, r12
    r11 = v21148;

    // 0x1815be6a4: mov rcx, qword ptr [rbp - 0x370]
    rcx = v11917;

    // 0x1815be6c0: mov r14, qword ptr [rbp - 0xf0]
    r14 = v11995;

    // 0x1815be6ce: mov rdi, r12
    rdi = v21148;

    // 0x1815be6d5: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v12024;

    // 0x1815be708: mov r10, qword ptr [rbp - 0x80]
    r10 = v5101;

    // 0x1815be766: mov rdi, qword ptr [rbp - 0x2a8]
    rdi = v12024;

    // 0x1815be77f: mov r8, rdi
    r8 = v22078;

    // 0x1815be87b: mov rax, qword ptr [rbp - 0x370]
    rax = v11917;

    // 0x1815be8ef: mov r12, r10
    r12 = v22639;

    // 0x1815be8f2: xor r12, rax
    r12 = v22646;

    // 0x1815be8f5: imul r12, rax
    r12 = 0xa7c1692aadee3ea1;

    // 0x1815be8f9: mov rax, r12
    rax = v22657;

    // 0x1815be906: mov r11, r12
    r11 = v22657;

    // 0x1815be91c: mov r15, r10
    r15 = v22639;

    // 0x1815be91f: xor r15, rax
    r15 = v22692;

    // 0x1815be926: mov rax, r15
    rax = v22703;

    // 0x1815be92f: mov rbx, r15
    rbx = v22703;

    // 0x1815be945: mov rsi, r10
    rsi = v22639;

    // 0x1815be948: xor rsi, rax
    rsi = v22736;

    // 0x1815be94f: mov rax, rsi
    rax = v22747;

    // 0x1815be958: mov r13, rsi
    r13 = v22747;

    // 0x1815be96e: xor r10, r9
    r10 = v22780;

    // 0x1815be975: mov rax, r10
    rax = v22789;

    // 0x1815be97e: mov r8, r10
    r8 = v22789;

    // 0x1815be999: xor r11, r12
    r11 = v22657;

    // 0x1815be9dc: xor r13, rbx
    r13 = 0x3b672ed09c40258e;

    // 0x1815bea1e: xor dl, cl
    rdx = 0x0;

    // 0x1815bea2d: mov rsi, qword ptr [rbp - 0x5e8]
    rsi = v21744;

    // 0x1815bea5a: and r10d, eax
    r10 = 0x0;

    // 0x1815bea67: mov r9, r10
    r9 = v23084;

    // 0x1815bea6a: xor r9, rax
    r9 = v23091;

    // 0x1815bea6d: imul r9, rax
    r9 = 0xf891c6d29a760b9;

    // 0x1815bea71: mov rax, r9
    rax = v23102;

    // 0x1815bea74: mov sil, byte ptr [rbp - 0x18]
    rsi = 0x90;

    // 0x1815bea7d: mov r8, r9
    r8 = v23102;

    // 0x1815bea86: shr r8, cl
    r8 = 0x0;

    // 0x1815bea89: movabs r11, 0xb133514651ca29db
    r11 = 0xb133514651ca29db;

    // 0x1815bea93: mov rbx, r10
    rbx = v23084;

    // 0x1815bea96: xor rbx, r11
    rbx = v23137;

    // 0x1815bea99: imul rbx, r11
    rbx = 0x466f07e6aa73e159;

    // 0x1815bea9d: mov rax, rbx
    rax = v23148;

    // 0x1815beaa2: shr rax, cl
    rax = 0x466f07e6aa73;

    // 0x1815beaa5: mov r14, rbx
    r14 = v23148;

    // 0x1815beaac: mov ecx, eax
    rcx = 0x7e6aa73;

    // 0x1815beaae: shr r14, cl
    r14 = 0x0;

    // 0x1815beab1: movabs rdi, 0x63775cb276a68b99
    rdi = 0x63775cb276a68b99;

    // 0x1815beabb: mov r15, r10
    r15 = v23084;

    // 0x1815beabe: xor r15, rdi
    r15 = v23181;

    // 0x1815beac1: imul r15, rdi
    r15 = 0x92c0dce628b8171;

    // 0x18040095f: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x180400964;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t29;
    *(uint8_t*)0x7fff001fee4e = t30;
    *(uint8_t*)0x7fff001fee4d = t31;
    *(uint8_t*)0x7fff001fee4c = t32;
    *(uint8_t*)0x7fff001fee4b = t33;
    *(uint8_t*)0x7fff001fee4a = t34;
    *(uint8_t*)0x7fff001fee49 = t35;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t36;
    *(uint8_t*)0x7fff001fee7e = t37;
    *(uint8_t*)0x7fff001fee7d = t38;
    *(uint8_t*)0x7fff001fee7c = t39;
    *(uint8_t*)0x7fff001fee7b = t40;
    *(uint8_t*)0x7fff001fee7a = t41;
    *(uint8_t*)0x7fff001fee79 = t42;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t43;
    *(uint8_t*)0x7fff001fee26 = t44;
    *(uint8_t*)0x7fff001fee25 = t45;
    *(uint8_t*)0x7fff001fee24 = t46;
    *(uint8_t*)0x7fff001fee23 = t47;
    *(uint8_t*)0x7fff001fee22 = t48;
    *(uint8_t*)0x7fff001fee21 = t49;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t50;
    *(uint8_t*)0x7fff001feebe = t51;
    *(uint8_t*)0x7fff001feebd = t52;
    *(uint8_t*)0x7fff001feebc = t53;
    *(uint8_t*)0x7fff001feebb = t54;
    *(uint8_t*)0x7fff001feeba = t55;
    *(uint8_t*)0x7fff001feeb9 = t56;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t57;
    *(uint8_t*)0x7fff001feec6 = t58;
    *(uint8_t*)0x7fff001feec5 = t59;
    *(uint8_t*)0x7fff001feec4 = t60;
    *(uint8_t*)0x7fff001feec3 = t61;
    *(uint8_t*)0x7fff001feec2 = t62;
    *(uint8_t*)0x7fff001feec1 = t63;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t64;
    *(uint8_t*)0x7fff001feee6 = t65;
    *(uint8_t*)0x7fff001feee5 = t66;
    *(uint8_t*)0x7fff001feee4 = t67;
    *(uint8_t*)0x7fff001feee3 = t68;
    *(uint8_t*)0x7fff001feee2 = t69;
    *(uint8_t*)0x7fff001feee1 = t70;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t71;
    *(uint8_t*)0x7fff001feefe = t72;
    *(uint8_t*)0x7fff001feefd = t73;
    *(uint8_t*)0x7fff001feefc = t74;
    *(uint8_t*)0x7fff001feefb = t75;
    *(uint8_t*)0x7fff001feefa = t76;
    *(uint8_t*)0x7fff001feef9 = t77;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t78;
    *(uint8_t*)0x7fff001fef0e = t79;
    *(uint8_t*)0x7fff001fef0d = t80;
    *(uint8_t*)0x7fff001fef0c = t81;
    *(uint8_t*)0x7fff001fef0b = t82;
    *(uint8_t*)0x7fff001fef0a = t83;
    *(uint8_t*)0x7fff001fef09 = t84;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t85;
    *(uint8_t*)0x7fff001fef36 = t86;
    *(uint8_t*)0x7fff001fef35 = t87;
    *(uint8_t*)0x7fff001fef34 = t88;
    *(uint8_t*)0x7fff001fef33 = t89;
    *(uint8_t*)0x7fff001fef32 = t90;
    *(uint8_t*)0x7fff001fef31 = t91;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t92;
    *(uint8_t*)0x7fff001fef66 = t93;
    *(uint8_t*)0x7fff001fef65 = t94;
    *(uint8_t*)0x7fff001fef64 = t95;
    *(uint8_t*)0x7fff001fef63 = t96;
    *(uint8_t*)0x7fff001fef62 = t97;
    *(uint8_t*)0x7fff001fef61 = t98;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t99;
    *(uint8_t*)0x7fff001fef7e = t100;
    *(uint8_t*)0x7fff001fef7d = t101;
    *(uint8_t*)0x7fff001fef7c = t102;
    *(uint8_t*)0x7fff001fef7b = t103;
    *(uint8_t*)0x7fff001fef7a = t104;
    *(uint8_t*)0x7fff001fef79 = t105;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t106;
    *(uint8_t*)0x7fff001fefbe = t107;
    *(uint8_t*)0x7fff001fefbd = t108;
    *(uint8_t*)0x7fff001fefbc = t109;
    *(uint8_t*)0x7fff001fefbb = t110;
    *(uint8_t*)0x7fff001fefba = t111;
    *(uint8_t*)0x7fff001fefb9 = t112;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18040096e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18156b000: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9c;
    *(uint8_t*)0x7fff001fee46 = 0x80;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0x60;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x6;
    *(uint8_t*)0x7fff001fee41 = 0x78;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18156b011: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x46;
    *(uint8_t*)0x7fff001fefde = 0x77;
    *(uint8_t*)0x7fff001fefdd = 0x6f;
    *(uint8_t*)0x7fff001fefdc = 0xe8;
    *(uint8_t*)0x7fff001fefdb = 0x88;
    *(uint8_t*)0x7fff001fefda = 0x24;
    *(uint8_t*)0x7fff001fefd9 = 0x64;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815bb0ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t106;
    *(uint8_t*)0x7fff001fee36 = t107;
    *(uint8_t*)0x7fff001fee35 = t108;
    *(uint8_t*)0x7fff001fee34 = t109;
    *(uint8_t*)0x7fff001fee33 = t110;
    *(uint8_t*)0x7fff001fee32 = t111;
    *(uint8_t*)0x7fff001fee31 = t112;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815bb12a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe74e92dd08fa37bf;

    // 0x1815bb131: mov qword ptr [rbp - 0x538], rsi
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v2824;

    // 0x1815bb145: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe74e92dd08fa37c0;

    // 0x1815bb1a7: mov qword ptr [rbp - 0x1b8], r13
    *(uint8_t*)0x7fff001fec7f = t113;
    *(uint8_t*)0x7fff001fec7e = t114;
    *(uint8_t*)0x7fff001fec7d = t115;
    *(uint8_t*)0x7fff001fec7c = t116;
    *(uint8_t*)0x7fff001fec7b = t117;
    *(uint8_t*)0x7fff001fec7a = t118;
    *(uint8_t*)0x7fff001fec79 = t119;
    *(uint64_t*)0x7fff001fec78 = v2959;

    // 0x1815bb20b: mov byte ptr [rbp - 0x4e8], r13b
    *(uint8_t*)0x7fff001fe948 = 0x3c;

    // 0x1815bb238: mov qword ptr [rbp - 0x500], r11
    *(uint8_t*)0x7fff001fe937 = 0x73;
    *(uint8_t*)0x7fff001fe936 = 0x68;
    *(uint8_t*)0x7fff001fe935 = 0x57;
    *(uint8_t*)0x7fff001fe934 = 0x8a;
    *(uint8_t*)0x7fff001fe933 = 0xbb;
    *(uint8_t*)0x7fff001fe932 = 0xda;
    *(uint8_t*)0x7fff001fe931 = 0x22;
    *(uint64_t*)0x7fff001fe930 = v3055;

    // 0x1815bb292: cmp r10, rax
    *(bytes<0>*)<sym> = 0x561dd59ab4930430;

    // 0x1815bb2a2: mov qword ptr [rbp - 0x5e0], rax
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint64_t*)0x7fff001fe850 = v3244;

    // 0x1815bb2e0: add eax, edi
    *(bytes<0>*)<sym> = t120;

    // 0x1815bb2f5: mov qword ptr [rbp - 0x708], rdi
    *(uint8_t*)0x7fff001fe72f = 0x0;
    *(uint8_t*)0x7fff001fe72e = 0x0;
    *(uint8_t*)0x7fff001fe72d = 0x0;
    *(uint8_t*)0x7fff001fe72c = 0x1;
    *(uint8_t*)0x7fff001fe72b = 0x7f;
    *(uint8_t*)0x7fff001fe72a = 0xff;
    *(uint8_t*)0x7fff001fe729 = 0xb6;
    *(uint64_t*)0x7fff001fe728 = v3322;

    // 0x1815bb319: cmp r8, r9
    *(bytes<0>*)<sym> = t121;

    // 0x1815bb323: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = t122;

    // 0x1815bb327: adc r10d, eax
    *(bytes<0>*)<sym> = t123;

    // 0x1815bb35e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x711af00a17164ad4;

    // 0x1815bb36c: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3470;

    // 0x1815bb389: mov qword ptr [rbp - 0x4d8], r8
    *(uint8_t*)0x7fff001fe95f = t124;
    *(uint8_t*)0x7fff001fe95e = t125;
    *(uint8_t*)0x7fff001fe95d = t126;
    *(uint8_t*)0x7fff001fe95c = t127;
    *(uint8_t*)0x7fff001fe95b = t128;
    *(uint8_t*)0x7fff001fe95a = t129;
    *(uint8_t*)0x7fff001fe959 = t130;
    *(uint64_t*)0x7fff001fe958 = v3491;

    // 0x1815bb3c3: mov qword ptr [rbp - 0x4c8], r8
    *(uint8_t*)0x7fff001fe96f = t131;
    *(uint8_t*)0x7fff001fe96e = t132;
    *(uint8_t*)0x7fff001fe96d = t133;
    *(uint8_t*)0x7fff001fe96c = t134;
    *(uint8_t*)0x7fff001fe96b = t135;
    *(uint8_t*)0x7fff001fe96a = t136;
    *(uint8_t*)0x7fff001fe969 = t137;
    *(uint64_t*)0x7fff001fe968 = v3557;

    // 0x1815bb3ca: mov qword ptr [rbp - 0x700], r12
    *(uint8_t*)0x7fff001fe737 = 0x0;
    *(uint8_t*)0x7fff001fe736 = 0x0;
    *(uint8_t*)0x7fff001fe735 = 0x7f;
    *(uint8_t*)0x7fff001fe734 = 0xff;
    *(uint8_t*)0x7fff001fe733 = 0x0;
    *(uint8_t*)0x7fff001fe732 = 0x1f;
    *(uint8_t*)0x7fff001fe731 = 0xee;
    *(uint64_t*)0x7fff001fe730 = v2673;

    // 0x1815bb3d5: mov qword ptr [rbp - 0x5d8], rcx
    *(uint8_t*)0x7fff001fe85f = 0x9c;
    *(uint8_t*)0x7fff001fe85e = 0x80;
    *(uint8_t*)0x7fff001fe85d = 0x54;
    *(uint8_t*)0x7fff001fe85c = 0x60;
    *(uint8_t*)0x7fff001fe85b = 0x95;
    *(uint8_t*)0x7fff001fe85a = 0x6;
    *(uint8_t*)0x7fff001fe859 = 0x78;
    *(uint64_t*)0x7fff001fe858 = v3587;

    // 0x1815bb3e1: mov qword ptr [rbp - 0x508], rcx
    *(uint8_t*)0x7fff001fe92f = t138;
    *(uint8_t*)0x7fff001fe92e = t139;
    *(uint8_t*)0x7fff001fe92d = t140;
    *(uint8_t*)0x7fff001fe92c = t141;
    *(uint8_t*)0x7fff001fe92b = t142;
    *(uint8_t*)0x7fff001fe92a = t143;
    *(uint8_t*)0x7fff001fe929 = t144;
    *(uint64_t*)0x7fff001fe928 = v3600;

    // 0x1815bb3ed: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v3613;

    // 0x1815bb3f9: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v3626;

    // 0x1815bb405: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3639;

    // 0x1815bb413: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = t145;
    *(uint8_t*)0x7fff001fea86 = t146;
    *(uint8_t*)0x7fff001fea85 = t147;
    *(uint8_t*)0x7fff001fea84 = t148;
    *(uint8_t*)0x7fff001fea83 = t149;
    *(uint8_t*)0x7fff001fea82 = t150;
    *(uint8_t*)0x7fff001fea81 = t151;
    *(uint64_t*)0x7fff001fea80 = v3654;

    // 0x1815bb422: mov qword ptr [rbp - 0x510], rcx
    *(uint8_t*)0x7fff001fe927 = t152;
    *(uint8_t*)0x7fff001fe926 = t153;
    *(uint8_t*)0x7fff001fe925 = t154;
    *(uint8_t*)0x7fff001fe924 = t155;
    *(uint8_t*)0x7fff001fe923 = t156;
    *(uint8_t*)0x7fff001fe922 = t157;
    *(uint8_t*)0x7fff001fe921 = t158;
    *(uint64_t*)0x7fff001fe920 = v3667;

    // 0x1815bb439: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3682;

    // 0x1815bb448: mov qword ptr [rbp - 0x520], rcx
    *(uint8_t*)0x7fff001fe917 = t159;
    *(uint8_t*)0x7fff001fe916 = t160;
    *(uint8_t*)0x7fff001fe915 = t161;
    *(uint8_t*)0x7fff001fe914 = t162;
    *(uint8_t*)0x7fff001fe913 = t163;
    *(uint8_t*)0x7fff001fe912 = t164;
    *(uint8_t*)0x7fff001fe911 = t165;
    *(uint64_t*)0x7fff001fe910 = v3695;

    // 0x1815bb457: mov qword ptr [rbp - 0x4d0], rcx
    *(uint8_t*)0x7fff001fe967 = t166;
    *(uint8_t*)0x7fff001fe966 = t167;
    *(uint8_t*)0x7fff001fe965 = t168;
    *(uint8_t*)0x7fff001fe964 = t169;
    *(uint8_t*)0x7fff001fe963 = t170;
    *(uint8_t*)0x7fff001fe962 = t171;
    *(uint8_t*)0x7fff001fe961 = t172;
    *(uint64_t*)0x7fff001fe960 = v3708;

    // 0x1815bb466: mov qword ptr [rbp - 0x518], rcx
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x60;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x4;
    *(uint64_t*)0x7fff001fe918 = v3721;

    // 0x1815bb475: mov qword ptr [rbp - 0x6f8], rcx
    *(uint8_t*)0x7fff001fe73f = 0x0;
    *(uint8_t*)0x7fff001fe73e = 0x0;
    *(uint8_t*)0x7fff001fe73d = 0x0;
    *(uint8_t*)0x7fff001fe73c = 0x0;
    *(uint8_t*)0x7fff001fe73b = 0x0;
    *(uint8_t*)0x7fff001fe73a = 0x0;
    *(uint8_t*)0x7fff001fe739 = 0x0;
    *(uint64_t*)0x7fff001fe738 = v3734;

    // 0x1815bb484: mov qword ptr [rbp - 0x6f0], rcx
    *(uint8_t*)0x7fff001fe747 = 0x0;
    *(uint8_t*)0x7fff001fe746 = 0x0;
    *(uint8_t*)0x7fff001fe745 = 0x0;
    *(uint8_t*)0x7fff001fe744 = 0x0;
    *(uint8_t*)0x7fff001fe743 = 0x0;
    *(uint8_t*)0x7fff001fe742 = 0x0;
    *(uint8_t*)0x7fff001fe741 = 0x0;
    *(uint64_t*)0x7fff001fe740 = v3747;

    // 0x1815bb4c4: mov qword ptr [rbp - 0x6e0], r10
    *(uint8_t*)0x7fff001fe757 = t173;
    *(uint8_t*)0x7fff001fe756 = t174;
    *(uint8_t*)0x7fff001fe755 = t175;
    *(uint8_t*)0x7fff001fe754 = t176;
    *(uint8_t*)0x7fff001fe753 = t177;
    *(uint8_t*)0x7fff001fe752 = t178;
    *(uint8_t*)0x7fff001fe751 = t179;
    *(uint64_t*)0x7fff001fe750 = v3680;

    // 0x1815bb4d5: mov qword ptr [rbp - 0x4c0], rcx
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v3814;

    // 0x1815bb4f6: mov qword ptr [rbp - 0x6d8], rdi
    *(uint8_t*)0x7fff001fe75f = t180;
    *(uint8_t*)0x7fff001fe75e = t181;
    *(uint8_t*)0x7fff001fe75d = t182;
    *(uint8_t*)0x7fff001fe75c = t183;
    *(uint8_t*)0x7fff001fe75b = t184;
    *(uint8_t*)0x7fff001fe75a = t185;
    *(uint8_t*)0x7fff001fe759 = t186;
    *(uint64_t*)0x7fff001fe758 = v3859;

    // 0x1815bb524: mov qword ptr [rbp - 0x1c8], r15
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v2854;

    // 0x1815bb52e: mov qword ptr [rbp - 0x6d0], rcx
    *(uint8_t*)0x7fff001fe767 = t187;
    *(uint8_t*)0x7fff001fe766 = t188;
    *(uint8_t*)0x7fff001fe765 = t189;
    *(uint8_t*)0x7fff001fe764 = t190;
    *(uint8_t*)0x7fff001fe763 = t191;
    *(uint8_t*)0x7fff001fe762 = t192;
    *(uint8_t*)0x7fff001fe761 = t193;
    *(uint64_t*)0x7fff001fe760 = v3936;

    // 0x1815bb54c: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1815bb555: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3981;

    // 0x1815bb565: mov qword ptr [rbp - 0x6c8], r11
    *(uint8_t*)0x7fff001fe76f = 0x0;
    *(uint8_t*)0x7fff001fe76e = 0x0;
    *(uint8_t*)0x7fff001fe76d = 0x0;
    *(uint8_t*)0x7fff001fe76c = 0x0;
    *(uint8_t*)0x7fff001fe76b = 0x0;
    *(uint8_t*)0x7fff001fe76a = 0x0;
    *(uint8_t*)0x7fff001fe769 = 0x0;
    *(uint64_t*)0x7fff001fe768 = v4002;

    // 0x1815bb579: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2794;

    // 0x1815bb584: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4037;

    // 0x1815bb598: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x46;
    *(uint8_t*)0x7fff001fedd6 = 0x77;
    *(uint8_t*)0x7fff001fedd5 = 0x6f;
    *(uint8_t*)0x7fff001fedd4 = 0xe8;
    *(uint8_t*)0x7fff001fedd3 = 0x88;
    *(uint8_t*)0x7fff001fedd2 = 0x24;
    *(uint8_t*)0x7fff001fedd1 = 0x64;
    *(uint64_t*)0x7fff001fedd0 = v3458;

    // 0x1815bb59f: mov qword ptr [rbp - 0x698], rdx
    *(uint8_t*)0x7fff001fe79f = 0x3;
    *(uint8_t*)0x7fff001fe79e = 0x3b;
    *(uint8_t*)0x7fff001fe79d = 0x52;
    *(uint8_t*)0x7fff001fe79c = 0xfd;
    *(uint8_t*)0x7fff001fe79b = 0x48;
    *(uint8_t*)0x7fff001fe79a = 0x5e;
    *(uint8_t*)0x7fff001fe799 = 0xdc;
    *(uint64_t*)0x7fff001fe798 = v4067;

    // 0x1815bb5ba: mov qword ptr [rbp - 0x4b0], rcx
    *(uint8_t*)0x7fff001fe987 = 0x77;
    *(uint8_t*)0x7fff001fe986 = 0xbe;
    *(uint8_t*)0x7fff001fe985 = 0xd6;
    *(uint8_t*)0x7fff001fe984 = 0xcc;
    *(uint8_t*)0x7fff001fe983 = 0x7f;
    *(uint8_t*)0x7fff001fe982 = 0x70;
    *(uint8_t*)0x7fff001fe981 = 0x53;
    *(uint64_t*)0x7fff001fe980 = v4089;

    // 0x1815bb5df: mov qword ptr [rbp - 0x530], rax
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v4145;

    // 0x1815bb5f3: mov qword ptr [rbp - 0x4b8], rsi
    *(uint8_t*)0x7fff001fe97f = 0x84;
    *(uint8_t*)0x7fff001fe97e = 0x89;
    *(uint8_t*)0x7fff001fe97d = 0x7f;
    *(uint8_t*)0x7fff001fe97c = 0x6a;
    *(uint8_t*)0x7fff001fe97b = 0xeb;
    *(uint8_t*)0x7fff001fe97a = 0xaa;
    *(uint8_t*)0x7fff001fe979 = 0x7b;
    *(uint64_t*)0x7fff001fe978 = v4162;

    // 0x1815bb60c: mov qword ptr [rbp - 0x6b0], rcx
    *(uint8_t*)0x7fff001fe787 = 0x0;
    *(uint8_t*)0x7fff001fe786 = 0x0;
    *(uint8_t*)0x7fff001fe785 = 0x7f;
    *(uint8_t*)0x7fff001fe784 = 0xff;
    *(uint8_t*)0x7fff001fe783 = 0x0;
    *(uint8_t*)0x7fff001fe782 = 0x1f;
    *(uint8_t*)0x7fff001fe781 = 0xe8;
    *(uint64_t*)0x7fff001fe780 = v4214;

    // 0x1815bb628: mov qword ptr [rbp - 0x6a8], rdx
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x0;
    *(uint8_t*)0x7fff001fe78b = 0x0;
    *(uint8_t*)0x7fff001fe78a = 0x0;
    *(uint8_t*)0x7fff001fe789 = 0x0;
    *(uint64_t*)0x7fff001fe788 = v4243;

    // 0x1815bb63d: mov dword ptr [rbp - 0x32c], ecx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x1815bb64b: mov byte ptr [rbp - 0x330], al
    *(uint8_t*)0x7fff001feb00 = 0x0;

    // 0x1815bb667: mov byte ptr [rbp - 0x6b], dl
    *(uint8_t*)0x7fff001fedc5 = 0x0;

    // 0x1815bb671: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4331;

    // 0x1815bb678: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v4346;

    // 0x1815bb682: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3968;

    // 0x1815bb689: mov qword ptr [rbp - 0x398], rdi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v4377;

    // 0x1815bb6a2: mov qword ptr [rbp - 0x490], r14
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v4413;

    // 0x1815bb6ac: mov byte ptr [rbp - 0x1ec], bl
    *(uint8_t*)0x7fff001fec44 = 0x0;

    // 0x1815bb6b2: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb6be: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb6c1: mov byte ptr [rbp - 0x390], r12b
    *(uint8_t*)0x7fff001feaa0 = 0x0;

    // 0x1815bb6ce: mov qword ptr [rbp - 0x400], r8
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v4473;

    // 0x1815bb6ee: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v4517;

    // 0x1815bb6fc: mov qword ptr [rbp - 0x4a8], r9
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v4537;

    // 0x1815bb70a: mov qword ptr [rbp - 0x4a0], r10
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v4557;

    // 0x1815bb717: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v4577;

    // 0x1815bb721: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4595;

    // 0x1815bb72b: mov byte ptr [rbp - 0x4b], r9b
    *(uint8_t*)0x7fff001fede5 = 0x0;

    // 0x1815bb737: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb740: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb751: cmp r13b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb75b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb763: mov byte ptr [rbp - 0x488], cl
    *(uint8_t*)0x7fff001fe9a8 = 0x0;

    // 0x1815bb76e: mov qword ptr [rbp - 0x208], rsi
    *(uint64_t*)0x7fff001fec28 = v4739;

    // 0x1815bb781: mov dword ptr [rbp - 0x284], r8d
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x1815bb790: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4797;

    // 0x1815bb7b3: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1815bb7ed: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4939;

    // 0x1815bb802: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4276;

    // 0x1815bb812: mov qword ptr [rbp - 0x228], rax
    *(uint64_t*)0x7fff001fec08 = v4997;

    // 0x1815bb83f: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb854: cmp r9b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb86a: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x46;
    *(uint8_t*)0x7fff001fedb6 = 0x77;
    *(uint8_t*)0x7fff001fedb5 = 0x6f;
    *(uint8_t*)0x7fff001fedb4 = 0xe8;
    *(uint8_t*)0x7fff001fedb3 = 0x88;
    *(uint8_t*)0x7fff001fedb2 = 0x24;
    *(uint8_t*)0x7fff001fedb1 = 0x64;
    *(uint64_t*)0x7fff001fedb0 = v5101;

    // 0x1815bb874: cmp dl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bb88e: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb8a2: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bb8c6: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb8ca: mov byte ptr [rbp - 0x2f8], dl
    *(uint8_t*)0x7fff001feb38 = 0x0;

    // 0x1815bb8df: mov byte ptr [rbp - 0x1c], dl
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x1815bb8e7: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bb8ef: cmp dl, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bb8fa: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb90b: cmp r14b, 3
    *(bytes<0>*)<sym> = 0x14;

    // 0x1815bb922: mov byte ptr [rbp - 0x2f0], bl
    *(uint8_t*)0x7fff001feb40 = 0x0;

    // 0x1815bb931: cmp bl, dl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bb93a: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb94c: cmp dl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bb96f: mov dword ptr [rbp - 0x344], eax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x1815bb979: mov qword ptr [rbp - 0x528], rsi
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v5595;

    // 0x1815bb98c: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1815bb9a4: mov dword ptr [rbp - 0x340], eax
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x1815bba32: mov byte ptr [rbp - 0x18], bl
    *(uint8_t*)0x7fff001fee18 = 0x90;

    // 0x1815bbb09: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1815bbb21: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1815bbb2b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6140;

    // 0x1815bbb5b: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6207;

    // 0x1815bbb66: mov dword ptr [rbp - 0x1d8], ebx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1815bbb91: mov dword ptr [rbp - 0x1e8], ecx
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1815bbba7: mov qword ptr [rbp - 0x270], rcx
    *(uint64_t*)0x7fff001febc0 = v6312;

    // 0x1815bbbc8: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6361;

    // 0x1815bbbe0: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbbed: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc0c: mov qword ptr [rbp - 0x1b0], r9
    *(uint64_t*)0x7fff001fec80 = v6466;

    // 0x1815bbc1d: mov byte ptr [rbp - 0x6a], r8b
    *(uint8_t*)0x7fff001fedc6 = 0x0;

    // 0x1815bbc2f: mov qword ptr [rbp - 0x5d0], r8
    *(uint8_t*)0x7fff001fe867 = 0x0;
    *(uint8_t*)0x7fff001fe866 = 0x0;
    *(uint8_t*)0x7fff001fe865 = 0x0;
    *(uint8_t*)0x7fff001fe864 = 0x0;
    *(uint8_t*)0x7fff001fe863 = 0x0;
    *(uint8_t*)0x7fff001fe862 = 0x0;
    *(uint8_t*)0x7fff001fe861 = 0x0;
    *(uint64_t*)0x7fff001fe860 = v6502;

    // 0x1815bbc44: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6533;

    // 0x1815bbc55: mov qword ptr [rbp - 0x480], r15
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v6553;

    // 0x1815bbc5f: mov qword ptr [rbp - 0x470], r10
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v6524;

    // 0x1815bbc66: mov byte ptr [rbp - 0x19], r8b
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x1815bbc6a: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc73: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc81: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc8b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc9b: mov qword ptr [rbp - 0x478], rcx
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v6695;

    // 0x1815bbca8: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v6716;

    // 0x1815bbcbc: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v6753;

    // 0x1815bbcdc: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6800;

    // 0x1815bbcea: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6820;

    // 0x1815bbcf8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6840;

    // 0x1815bbd23: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v6902;

    // 0x1815bbd50: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v6967;

    // 0x1815bbd73: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbd86: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbd96: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7049;

    // 0x1815bbda1: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbdb8: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbdc3: mov qword ptr [rbp - 0x320], rax
    *(uint64_t*)0x7fff001feb10 = v7130;

    // 0x1815bbdd2: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbe06: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbe16: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbe2e: cmp dil, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbe44: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbe4e: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v7363;

    // 0x1815bbe5f: cmp r10b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbe71: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bbe85: cmp dil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbe97: mov qword ptr [rbp - 0x4f0], r14
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v7477;

    // 0x1815bbea5: cmp bl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbebc: mov qword ptr [rbp - 0x4f8], r13
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v7537;

    // 0x1815bbeca: cmp cl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbed7: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbef2: mov dword ptr [rbp - 0x334], esi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0x0;

    // 0x1815bbefc: mov dword ptr [rbp - 0x338], ecx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x1815bbf10: mov dword ptr [rbp - 0x33c], eax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x1815bc073: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7903;

    // 0x1815bc093: mov byte ptr [rbp - 0x4a], al
    *(uint8_t*)0x7fff001fede6 = 0x0;

    // 0x1815bc09d: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x88;
    *(uint8_t*)0x7fff001fed7a = 0x24;
    *(uint8_t*)0x7fff001fed79 = 0x64;
    *(uint32_t*)0x7fff001fed78 = 0x8824644c;

    // 0x1815bc0c5: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1815bc1ed: mov byte ptr [rbp - 0x170], cl
    *(uint8_t*)0x7fff001fecc0 = 0x0;

    // 0x1815bc234: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8621;

    // 0x1815bc2af: mov dword ptr [rbp - 0x278], edx
    *(uint8_t*)0x7fff001febbb = 0x88;
    *(uint8_t*)0x7fff001febba = 0x24;
    *(uint8_t*)0x7fff001febb9 = 0x64;
    *(uint8_t*)0x7fff001febb8 = 0x34;
    *(uint32_t*)0x7fff001febb8 = 0x88246434;

    // 0x1815bc2d3: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bc2db: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bc305: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8947;

    // 0x1815bc32f: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bc34a: mov dword ptr [rbp - 0x138], esi
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1815bc366: mov byte ptr [rbp - 0x328], bl
    *(uint8_t*)0x7fff001feb08 = 0xe;

    // 0x1815bc3d2: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v9304;

    // 0x1815bc3e3: mov qword ptr [rbp - 0x468], rax
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v9326;

    // 0x1815bc3ee: mov dword ptr [rbp - 0x348], edx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x1815bc3fc: mov qword ptr [rbp - 0x540], rax
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v9362;

    // 0x1815bc40c: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v9382;

    // 0x1815bc41d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9407;

    // 0x1815bc442: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc44d: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc468: mov qword ptr [rbp - 0x308], r11
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v9532;

    // 0x1815bc47c: mov qword ptr [rbp - 0x450], r15
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v9552;

    // 0x1815bc489: mov qword ptr [rbp - 0x460], r14
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v9525;

    // 0x1815bc493: mov qword ptr [rbp - 0x3f0], r11
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v9574;

    // 0x1815bc49a: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc4a4: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc4b8: mov byte ptr [rbp - 0xa9], sil
    *(uint8_t*)0x7fff001fed87 = 0x0;

    // 0x1815bc4bf: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc4ca: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc4d4: mov qword ptr [rbp - 0x498], rax
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v9703;

    // 0x1815bc4e0: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v9728;

    // 0x1815bc4eb: mov qword ptr [rbp - 0x458], rcx
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v9746;

    // 0x1815bc4f5: mov byte ptr [rbp - 0x1a], r11b
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x1815bc501: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v9781;

    // 0x1815bc514: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9818;

    // 0x1815bc531: mov qword ptr [rbp - 0x218], rax
    *(uint64_t*)0x7fff001fec18 = v9854;

    // 0x1815bc53f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9874;

    // 0x1815bc581: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v9965;

    // 0x1815bc59f: mov qword ptr [rbp - 0x380], rdx
    *(uint64_t*)0x7fff001feab0 = v10010;

    // 0x1815bc5be: cmp r13b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc5c5: mov qword ptr [rbp - 0x2b0], rcx
    *(uint64_t*)0x7fff001feb80 = v10063;

    // 0x1815bc5d7: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc5e5: mov qword ptr [rbp - 0x4e0], rdx
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v10101;

    // 0x1815bc5f4: cmp r8b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bc60d: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc619: mov qword ptr [rbp - 0x3a8], r11
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v10176;

    // 0x1815bc627: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bc644: mov qword ptr [rbp - 0x3a0], rsi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v10257;

    // 0x1815bc658: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v10286;

    // 0x1815bc66f: cmp r15b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc676: mov byte ptr [rbp - 0x161], sil
    *(uint8_t*)0x7fff001feccf = 0x0;

    // 0x1815bc680: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v10338;

    // 0x1815bc68b: cmp r12b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc6a2: cmp r14b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bc6b2: mov byte ptr [rbp - 0x1b], bl
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x1815bc6bc: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc6ca: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bc6e8: cmp al, r15b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bc6f5: cmp r12b, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bc704: cmp r13b, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bc726: mov dword ptr [rbp - 0x5a4], eax
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint32_t*)0x7fff001fe88c = 0x0;

    // 0x1815bc72f: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v10631;

    // 0x1815bc742: mov dword ptr [rbp - 0x5a0], eax
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint8_t*)0x7fff001fe890 = 0x0;
    *(uint32_t*)0x7fff001fe890 = 0x0;

    // 0x1815bc758: mov dword ptr [rbp - 0x59c], eax
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint32_t*)0x7fff001fe894 = 0x0;

    // 0x1815bc89e: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1815bc8c7: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v11125;

    // 0x1815bc8d2: mov dword ptr [rbp - 0x11c], edx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1815bc8dd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11167;

    // 0x1815bc8f8: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815bc921: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1815bc93a: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v11307;

    // 0x1815bc946: mov byte ptr [rbp - 0x156], al
    *(uint8_t*)0x7fff001fecda = 0x0;

    // 0x1815bc958: mov byte ptr [rbp - 0x154], al
    *(uint8_t*)0x7fff001fecdc = 0x0;

    // 0x1815bc96a: mov qword ptr [rbp - 0x658], rax
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint64_t*)0x7fff001fe7d8 = v11364;

    // 0x1815bc97b: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v11395;

    // 0x1815bc98d: mov byte ptr [rbp - 0x155], al
    *(uint8_t*)0x7fff001fecdb = 0x0;

    // 0x1815bc99f: mov qword ptr [rbp - 0x650], r15
    *(uint8_t*)0x7fff001fe7e7 = 0x0;
    *(uint8_t*)0x7fff001fe7e6 = 0x0;
    *(uint8_t*)0x7fff001fe7e5 = 0x0;
    *(uint8_t*)0x7fff001fe7e4 = 0x0;
    *(uint8_t*)0x7fff001fe7e3 = 0x0;
    *(uint8_t*)0x7fff001fe7e2 = 0x0;
    *(uint8_t*)0x7fff001fe7e1 = 0x0;
    *(uint64_t*)0x7fff001fe7e0 = v11444;

    // 0x1815bc9a9: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc9b6: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc9bc: mov byte ptr [rbp - 0x298], bl
    *(uint8_t*)0x7fff001feb98 = 0x0;

    // 0x1815bc9c8: mov qword ptr [rbp - 0x3f8], r9
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v11502;

    // 0x1815bc9d2: mov qword ptr [rbp - 0x210], r9
    *(uint64_t*)0x7fff001fec20 = v11521;

    // 0x1815bc9f2: mov qword ptr [rbp - 0x660], r9
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x0;
    *(uint8_t*)0x7fff001fe7d4 = 0x0;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x0;
    *(uint8_t*)0x7fff001fe7d1 = 0x0;
    *(uint64_t*)0x7fff001fe7d0 = v11560;

    // 0x1815bca04: mov qword ptr [rbp - 0x3c0], r8
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v11582;

    // 0x1815bca12: mov qword ptr [rbp - 0x430], r10
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v11602;

    // 0x1815bca1f: mov byte ptr [rbp - 0x440], r8b
    *(uint8_t*)0x7fff001fe9f0 = 0x0;

    // 0x1815bca29: mov qword ptr [rbp - 0x668], r10
    *(uint8_t*)0x7fff001fe7cf = 0x0;
    *(uint8_t*)0x7fff001fe7ce = 0x0;
    *(uint8_t*)0x7fff001fe7cd = 0x0;
    *(uint8_t*)0x7fff001fe7cc = 0x0;
    *(uint8_t*)0x7fff001fe7cb = 0x0;
    *(uint8_t*)0x7fff001fe7ca = 0x0;
    *(uint8_t*)0x7fff001fe7c9 = 0x0;
    *(uint64_t*)0x7fff001fe7c8 = v11633;

    // 0x1815bca36: mov byte ptr [rbp - 0x153], r9b
    *(uint8_t*)0x7fff001fecdd = 0x0;

    // 0x1815bca45: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bca4e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bca5c: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bca66: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bca6d: mov byte ptr [rbp - 0x152], al
    *(uint8_t*)0x7fff001fecde = 0x0;

    // 0x1815bca8b: mov qword ptr [rbp - 0x2e0], r11
    *(uint64_t*)0x7fff001feb50 = v11807;

    // 0x1815bcae0: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v11917;

    // 0x1815bcaf2: mov qword ptr [rbp - 0x2d8], r10
    *(uint64_t*)0x7fff001feb58 = v11894;

    // 0x1815bcb17: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v11995;

    // 0x1815bcb2c: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v12024;

    // 0x1815bcb55: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcb5b: mov qword ptr [rbp - 0x250], rdx
    *(uint64_t*)0x7fff001febe0 = v12095;

    // 0x1815bcb6e: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcb7e: mov qword ptr [rbp - 0x6c0], rax
    *(uint8_t*)0x7fff001fe777 = 0x0;
    *(uint8_t*)0x7fff001fe776 = 0x0;
    *(uint8_t*)0x7fff001fe775 = 0x0;
    *(uint8_t*)0x7fff001fe774 = 0x0;
    *(uint8_t*)0x7fff001fe773 = 0x0;
    *(uint8_t*)0x7fff001fe772 = 0x0;
    *(uint8_t*)0x7fff001fe771 = 0x0;
    *(uint64_t*)0x7fff001fe770 = v12133;

    // 0x1815bcb89: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bcba0: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcbad: mov qword ptr [rbp - 0x6b8], r11
    *(uint8_t*)0x7fff001fe77f = 0x0;
    *(uint8_t*)0x7fff001fe77e = 0x0;
    *(uint8_t*)0x7fff001fe77d = 0x0;
    *(uint8_t*)0x7fff001fe77c = 0x0;
    *(uint8_t*)0x7fff001fe77b = 0x0;
    *(uint8_t*)0x7fff001fe77a = 0x0;
    *(uint8_t*)0x7fff001fe779 = 0x0;
    *(uint64_t*)0x7fff001fe778 = v12214;

    // 0x1815bcbbb: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bcbe3: mov qword ptr [rbp - 0x6a0], rax
    *(uint8_t*)0x7fff001fe797 = 0x0;
    *(uint8_t*)0x7fff001fe796 = 0x0;
    *(uint8_t*)0x7fff001fe795 = 0x0;
    *(uint8_t*)0x7fff001fe794 = 0x0;
    *(uint8_t*)0x7fff001fe793 = 0x0;
    *(uint8_t*)0x7fff001fe792 = 0x0;
    *(uint8_t*)0x7fff001fe791 = 0x0;
    *(uint64_t*)0x7fff001fe790 = v12301;

    // 0x1815bcbf6: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12330;

    // 0x1815bcc0a: cmp sil, byte ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcc15: mov byte ptr [rbp - 0x15f], r14b
    *(uint8_t*)0x7fff001fecd1 = 0x0;

    // 0x1815bcc26: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcc3e: cmp r10b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bcc55: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcc60: mov byte ptr [rbp - 0x160], al
    *(uint8_t*)0x7fff001fecd0 = 0x0;

    // 0x1815bcc6c: cmp cl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bcc89: cmp dil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bcc95: cmp r9b, bl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bcc9b: mov qword ptr [rbp - 0x2d0], rdx
    *(uint64_t*)0x7fff001feb60 = v12595;

    // 0x1815bccad: cmp r10b, sil
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bccda: mov dword ptr [rbp - 0x594], ecx
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint32_t*)0x7fff001fe89c = 0x0;

    // 0x1815bcce3: mov qword ptr [rbp - 0x268], rdi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v12677;

    // 0x1815bccf6: mov dword ptr [rbp - 0x598], eax
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint8_t*)0x7fff001fe898 = 0x0;
    *(uint32_t*)0x7fff001fe898 = 0x0;

    // 0x1815bcd0c: mov dword ptr [rbp - 0x590], eax
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint8_t*)0x7fff001fe8a0 = 0x0;
    *(uint32_t*)0x7fff001fe8a0 = 0x0;

    // 0x1815bce82: mov byte ptr [rbp - 0xfc], r9b
    *(uint8_t*)0x7fff001fed34 = 0x0;

    // 0x1815bd01a: mov byte ptr [rbp - 0x157], dl
    *(uint8_t*)0x7fff001fecd9 = 0x7;

    // 0x1815bd034: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v13641;

    // 0x1815bd03d: mov qword ptr [rbp - 0x678], rax
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x0;
    *(uint8_t*)0x7fff001fe7bc = 0x0;
    *(uint8_t*)0x7fff001fe7bb = 0x0;
    *(uint8_t*)0x7fff001fe7ba = 0x0;
    *(uint8_t*)0x7fff001fe7b9 = 0x0;
    *(uint64_t*)0x7fff001fe7b8 = v13686;

    // 0x1815bd096: mov byte ptr [rbp - 0x151], dl
    *(uint8_t*)0x7fff001fecdf = 0x1f;

    // 0x1815bd0c6: mov byte ptr [rbp - 0x200], bl
    *(uint8_t*)0x7fff001fec30 = 0x0;

    // 0x1815bd0d5: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bd0dd: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bd107: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13995;

    // 0x1815bd131: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bd148: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v14132;

    // 0x1815bd165: mov byte ptr [rbp - 0x14f], bl
    *(uint8_t*)0x7fff001fece1 = 0xe;

    // 0x1815bd1d7: mov dword ptr [rbp - 0x2c0], esi
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x1815bd1e4: mov qword ptr [rbp - 0x418], rcx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v14378;

    // 0x1815bd1f3: mov byte ptr [rbp - 0x150], cl
    *(uint8_t*)0x7fff001fece0 = 0x0;

    // 0x1815bd207: mov dword ptr [rbp - 0x568], ebx
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint8_t*)0x7fff001fe8c8 = 0x0;
    *(uint32_t*)0x7fff001fe8c8 = 0x0;

    // 0x1815bd210: mov byte ptr [rbp - 0x238], cl
    *(uint8_t*)0x7fff001febf8 = 0x0;

    // 0x1815bd216: mov qword ptr [rbp - 0x1c0], r9
    *(uint64_t*)0x7fff001fec70 = v14347;

    // 0x1815bd288: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd2a4: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd2bc: cmp r12b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd2df: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd2f2: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd306: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v14771;

    // 0x1815bd32d: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd333: mov byte ptr [rbp - 0x15c], al
    *(uint8_t*)0x7fff001fecd4 = 0x0;

    // 0x1815bd343: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd349: mov byte ptr [rbp - 0x15d], al
    *(uint8_t*)0x7fff001fecd3 = 0x0;

    // 0x1815bd363: cmp r10b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd379: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd37c: mov byte ptr [rbp - 0x15e], al
    *(uint8_t*)0x7fff001fecd2 = 0x0;

    // 0x1815bd396: cmp r8b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd3b0: mov dword ptr [rbp - 0x564], edx
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x1;
    *(uint32_t*)0x7fff001fe8cc = 0x1;

    // 0x1815bd3b9: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bd3c4: cmp r15b, dl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bd3d4: cmp al, dl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bd3e9: mov dword ptr [rbp - 0x584], edx
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint32_t*)0x7fff001fe8ac = 0x0;

    // 0x1815bd3f3: mov dword ptr [rbp - 0x588], eax
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint8_t*)0x7fff001fe8a8 = 0x0;
    *(uint32_t*)0x7fff001fe8a8 = 0x0;

    // 0x1815bd3fd: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v15141;

    // 0x1815bd410: mov dword ptr [rbp - 0x58c], eax
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint32_t*)0x7fff001fe8a4 = 0x0;

    // 0x1815bd56a: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1815bd57c: mov byte ptr [rbp - 0x78], al
    *(uint8_t*)0x7fff001fedb8 = 0x0;

    // 0x1815bd5ac: mov qword ptr [rbp - 0x2b8], rsi
    *(uint64_t*)0x7fff001feb78 = v15686;

    // 0x1815bd5bd: mov qword ptr [rbp - 0x648], rcx
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v15709;

    // 0x1815bd5eb: mov dword ptr [rbp - 0x560], edx
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint8_t*)0x7fff001fe8d0 = 0x0;
    *(uint32_t*)0x7fff001fe8d0 = 0x0;

    // 0x1815bd60f: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd61a: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd639: mov qword ptr [rbp - 0x368], r8
    *(uint64_t*)0x7fff001feac8 = v15872;

    // 0x1815bd64a: mov byte ptr [rbp - 0x14d], dil
    *(uint8_t*)0x7fff001fece3 = 0x0;

    // 0x1815bd65f: mov qword ptr [rbp - 0x5c8], rdi
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v15908;

    // 0x1815bd67a: mov qword ptr [rbp - 0x638], r11
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0x0;
    *(uint8_t*)0x7fff001fe7fa = 0x0;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint64_t*)0x7fff001fe7f8 = v15930;

    // 0x1815bd681: mov byte ptr [rbp - 0x14e], r10b
    *(uint8_t*)0x7fff001fece2 = 0x0;

    // 0x1815bd688: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd690: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd69c: cmp r14b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd6a8: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd6ba: mov qword ptr [rbp - 0x640], rax
    *(uint8_t*)0x7fff001fe7f7 = 0x0;
    *(uint8_t*)0x7fff001fe7f6 = 0x0;
    *(uint8_t*)0x7fff001fe7f5 = 0x0;
    *(uint8_t*)0x7fff001fe7f4 = 0x0;
    *(uint8_t*)0x7fff001fe7f3 = 0x0;
    *(uint8_t*)0x7fff001fe7f2 = 0x0;
    *(uint8_t*)0x7fff001fe7f1 = 0x0;
    *(uint64_t*)0x7fff001fe7f0 = v16063;

    // 0x1815bd6c5: mov qword ptr [rbp - 0x228], rbx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v16084;

    // 0x1815bd6d9: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v16121;

    // 0x1815bd6fc: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v16168;

    // 0x1815bd75a: cmp r15b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd76d: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd77d: mov qword ptr [rbp - 0x270], r9
    *(uint64_t*)0x7fff001febc0 = v16319;

    // 0x1815bd78b: cmp r9b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd7a4: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd7b1: mov qword ptr [rbp - 0x2c8], r14
    *(uint64_t*)0x7fff001feb68 = v16400;

    // 0x1815bd7c0: cmp dil, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd7d1: mov qword ptr [rbp - 0x198], r13
    *(uint64_t*)0x7fff001fec98 = v16452;

    // 0x1815bd805: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd814: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd829: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd83e: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd84c: mov qword ptr [rbp - 0x260], r8
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v16648;

    // 0x1815bd861: cmp cl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd871: cmp r10b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bd883: mov qword ptr [rbp - 0x688], r11
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x0;
    *(uint64_t*)0x7fff001fe7a8 = v16737;

    // 0x1815bd891: cmp dl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd8a5: cmp sil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd8ba: mov qword ptr [rbp - 0x690], r9
    *(uint8_t*)0x7fff001fe7a7 = 0x0;
    *(uint8_t*)0x7fff001fe7a6 = 0x0;
    *(uint8_t*)0x7fff001fe7a5 = 0x0;
    *(uint8_t*)0x7fff001fe7a4 = 0x0;
    *(uint8_t*)0x7fff001fe7a3 = 0x0;
    *(uint8_t*)0x7fff001fe7a2 = 0x0;
    *(uint8_t*)0x7fff001fe7a1 = 0x0;
    *(uint64_t*)0x7fff001fe7a0 = v16825;

    // 0x1815bd8ca: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd8d6: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd8eb: mov dword ptr [rbp - 0x578], edi
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint8_t*)0x7fff001fe8b8 = 0x0;
    *(uint32_t*)0x7fff001fe8b8 = 0x0;

    // 0x1815bd8f5: mov dword ptr [rbp - 0x57c], eax
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint32_t*)0x7fff001fe8b4 = 0x0;

    // 0x1815bd90a: mov dword ptr [rbp - 0x580], eax
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint8_t*)0x7fff001fe8b0 = 0x0;
    *(uint32_t*)0x7fff001fe8b0 = 0x0;

    // 0x1815bda70: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17196;

    // 0x1815bda97: mov byte ptr [rbp - 0x49], cl
    *(uint8_t*)0x7fff001fede7 = 0x0;

    // 0x1815bdac9: mov byte ptr [rbp - 0x143], al
    *(uint8_t*)0x7fff001feced = 0x0;

    // 0x1815bdae9: mov qword ptr [rbp - 0x5f8], rdx
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v17523;

    // 0x1815bdaf9: cmp byte ptr [rbp - 0x108], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bdb06: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bdb0f: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v17578;

    // 0x1815bdb1d: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v17597;

    // 0x1815bdb2c: mov qword ptr [rbp - 0x608], r11
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint64_t*)0x7fff001fe828 = v17619;

    // 0x1815bdb40: mov qword ptr [rbp - 0x3e8], r10
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v17641;

    // 0x1815bdb4a: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v17659;

    // 0x1815bdb54: mov qword ptr [rbp - 0x2e0], r11
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v17678;

    // 0x1815bdb63: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bdb6d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bdb7b: mov qword ptr [rbp - 0x6e8], rsi
    *(uint8_t*)0x7fff001fe74f = 0x0;
    *(uint8_t*)0x7fff001fe74e = 0x0;
    *(uint8_t*)0x7fff001fe74d = 0x0;
    *(uint8_t*)0x7fff001fe74c = 0x0;
    *(uint8_t*)0x7fff001fe74b = 0x0;
    *(uint8_t*)0x7fff001fe74a = 0x0;
    *(uint8_t*)0x7fff001fe749 = 0x0;
    *(uint64_t*)0x7fff001fe748 = v17740;

    // 0x1815bdb82: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bdb8c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bdb95: mov byte ptr [rbp - 0x13f], dil
    *(uint8_t*)0x7fff001fecf1 = 0x0;

    // 0x1815bdba1: mov byte ptr [rbp - 0x162], al
    *(uint8_t*)0x7fff001fecce = 0x0;

    // 0x1815bdbad: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v17819;

    // 0x1815bdbc3: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v17849;

    // 0x1815bdbe6: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v17876;

    // 0x1815bdd65: mov qword ptr [rbp - 0x680], rdx
    *(uint8_t*)0x7fff001fe7b7 = 0x0;
    *(uint8_t*)0x7fff001fe7b6 = 0x0;
    *(uint8_t*)0x7fff001fe7b5 = 0x0;
    *(uint8_t*)0x7fff001fe7b4 = 0x0;
    *(uint8_t*)0x7fff001fe7b3 = 0x0;
    *(uint8_t*)0x7fff001fe7b2 = 0x0;
    *(uint8_t*)0x7fff001fe7b1 = 0x0;
    *(uint64_t*)0x7fff001fe7b0 = v18352;

    // 0x1815bde00: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bde09: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bde34: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v18663;

    // 0x1815bde5f: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bde83: mov dword ptr [rbp - 0x220], esi
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1815bdeb0: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v18881;

    // 0x1815bdeba: mov byte ptr [rbp - 0x14a], r13b
    *(uint8_t*)0x7fff001fece6 = 0xe;

    // 0x1815bdf09: mov byte ptr [rbp - 0x13e], al
    *(uint8_t*)0x7fff001fecf2 = 0x0;

    // 0x1815bdf34: mov byte ptr [rbp - 0x13d], cl
    *(uint8_t*)0x7fff001fecf3 = 0x0;

    // 0x1815bdf9c: mov byte ptr [rbp - 0x13c], al
    *(uint8_t*)0x7fff001fecf4 = 0x0;

    // 0x1815bdfcd: mov qword ptr [rbp - 0x5f0], rax
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v19328;

    // 0x1815bdfdd: mov dword ptr [rbp - 0x554], r9d
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint32_t*)0x7fff001fe8dc = 0x0;

    // 0x1815bdfeb: mov dword ptr [rbp - 0x550], edx
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint8_t*)0x7fff001fe8e0 = 0x0;
    *(uint32_t*)0x7fff001fe8e0 = 0x0;

    // 0x1815bdff8: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v19383;

    // 0x1815be01b: mov byte ptr [rbp - 0x149], cl
    *(uint8_t*)0x7fff001fece7 = 0x0;

    // 0x1815be024: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1815be034: mov qword ptr [rbp - 0x670], rdi
    *(uint8_t*)0x7fff001fe7c7 = 0x0;
    *(uint8_t*)0x7fff001fe7c6 = 0x0;
    *(uint8_t*)0x7fff001fe7c5 = 0x0;
    *(uint8_t*)0x7fff001fe7c4 = 0x0;
    *(uint8_t*)0x7fff001fe7c3 = 0x0;
    *(uint8_t*)0x7fff001fe7c2 = 0x0;
    *(uint8_t*)0x7fff001fe7c1 = 0x0;
    *(uint64_t*)0x7fff001fe7c0 = v19456;

    // 0x1815be050: mov qword ptr [rbp - 0x630], rdi
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint64_t*)0x7fff001fe800 = v19492;

    // 0x1815be068: mov byte ptr [rbp - 0x14c], al
    *(uint8_t*)0x7fff001fece4 = 0x0;

    // 0x1815be07d: mov qword ptr [rbp - 0x628], rdi
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v19543;

    // 0x1815be087: mov byte ptr [rbp - 0x148], bl
    *(uint8_t*)0x7fff001fece8 = 0x0;

    // 0x1815be08d: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be099: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be09e: mov byte ptr [rbp - 0x147], dl
    *(uint8_t*)0x7fff001fece9 = 0x0;

    // 0x1815be0aa: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v19613;

    // 0x1815be0bc: mov byte ptr [rbp - 0x69], r9b
    *(uint8_t*)0x7fff001fedc7 = 0x0;

    // 0x1815be0c9: mov dword ptr [rbp - 0x3cc], ebx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint32_t*)0x7fff001fea64 = 0x0;

    // 0x1815be0d6: mov qword ptr [rbp - 0x620], r11
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v19672;

    // 0x1815be0ea: mov qword ptr [rbp - 0x378], r10
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v19694;

    // 0x1815be0f4: mov qword ptr [rbp - 0x360], r11
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v19712;

    // 0x1815be0fe: mov qword ptr [rbp - 0x270], r11
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v19731;

    // 0x1815be10c: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be114: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be125: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be12f: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be136: mov byte ptr [rbp - 0x14b], al
    *(uint8_t*)0x7fff001fece5 = 0x0;

    // 0x1815be141: mov qword ptr [rbp - 0x3c8], r8
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v19861;

    // 0x1815be156: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19898;

    // 0x1815be16f: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v19932;

    // 0x1815be1c1: cmp sil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be1db: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be1eb: mov qword ptr [rbp - 0x300], rdi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v20083;

    // 0x1815be1f8: cmp dil, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be215: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be227: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be238: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20207;

    // 0x1815be262: mov byte ptr [rbp - 0x3d8], dl
    *(uint8_t*)0x7fff001fea58 = 0x0;

    // 0x1815be268: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be278: mov byte ptr [rbp - 0x15a], dl
    *(uint8_t*)0x7fff001fecd6 = 0x0;

    // 0x1815be27e: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be294: cmp dl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be2a9: mov byte ptr [rbp - 0x15b], cl
    *(uint8_t*)0x7fff001fecd5 = 0x0;

    // 0x1815be2af: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be2b8: mov qword ptr [rbp - 0x380], r9
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v20411;

    // 0x1815be2cd: cmp r13b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be2df: cmp byte ptr [rbp - 0x3d8], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815be2f3: cmp dl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be30a: cmp r8b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be325: cmp r10b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be333: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be34f: mov dword ptr [rbp - 0x56c], edx
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint32_t*)0x7fff001fe8c4 = 0x0;

    // 0x1815be359: mov dword ptr [rbp - 0x570], eax
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint8_t*)0x7fff001fe8c0 = 0x0;
    *(uint32_t*)0x7fff001fe8c0 = 0x0;

    // 0x1815be36d: mov dword ptr [rbp - 0x574], eax
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint32_t*)0x7fff001fe8bc = 0x0;

    // 0x1815be4cb: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v20941;

    // 0x1815be4f4: mov qword ptr [rbp - 0x618], rcx
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x0;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x0;
    *(uint8_t*)0x7fff001fe819 = 0x0;
    *(uint64_t*)0x7fff001fe818 = v21152;

    // 0x1815be50e: mov byte ptr [rbp - 0x13a], al
    *(uint8_t*)0x7fff001fecf6 = 0x0;

    // 0x1815be53c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x46;
    *(uint8_t*)0x7fff001fedce = 0x77;
    *(uint8_t*)0x7fff001fedcd = 0x6f;
    *(uint8_t*)0x7fff001fedcc = 0xe8;
    *(uint8_t*)0x7fff001fedcb = 0x88;
    *(uint8_t*)0x7fff001fedca = 0x24;
    *(uint8_t*)0x7fff001fedc9 = 0x64;
    *(uint64_t*)0x7fff001fedc8 = v21257;

    // 0x1815be549: mov byte ptr [rbp - 0x13b], al
    *(uint8_t*)0x7fff001fecf5 = 0x0;

    // 0x1815be551: mov dword ptr [rbp - 0x54c], ecx
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint32_t*)0x7fff001fe8e4 = 0x0;

    // 0x1815be569: mov byte ptr [rbp - 0x145], al
    *(uint8_t*)0x7fff001feceb = 0x0;

    // 0x1815be574: mov dword ptr [rbp - 0x558], esi
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint8_t*)0x7fff001fe8d8 = 0x0;
    *(uint32_t*)0x7fff001fe8d8 = 0x0;

    // 0x1815be57e: mov byte ptr [rbp - 0x142], al
    *(uint8_t*)0x7fff001fecee = 0x0;

    // 0x1815be59b: mov byte ptr [rbp - 0x144], al
    *(uint8_t*)0x7fff001fecec = 0x0;

    // 0x1815be5ad: mov qword ptr [rbp - 0x600], rsi
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v21417;

    // 0x1815be5b7: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be5c4: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be5d6: mov qword ptr [rbp - 0x2c0], r9
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v21483;

    // 0x1815be5e0: mov qword ptr [rbp - 0x2b8], r9
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v21502;

    // 0x1815be600: mov qword ptr [rbp - 0x610], r11
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint64_t*)0x7fff001fe820 = v21541;

    // 0x1815be614: mov byte ptr [rbp - 0x146], r9b
    *(uint8_t*)0x7fff001fecea = 0x0;

    // 0x1815be61e: mov dword ptr [rbp - 0x55c], r8d
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint32_t*)0x7fff001fe8d4 = 0x0;

    // 0x1815be62b: mov byte ptr [rbp - 0x141], r8b
    *(uint8_t*)0x7fff001fecef = 0x0;

    // 0x1815be63a: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be643: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be653: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be65d: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be664: mov byte ptr [rbp - 0x140], al
    *(uint8_t*)0x7fff001fecf0 = 0x0;

    // 0x1815be66e: mov byte ptr [rbp - 0x139], dl
    *(uint8_t*)0x7fff001fecf7 = 0x0;

    // 0x1815be680: mov qword ptr [rbp - 0x5e8], r13
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v21744;

    // 0x1815be68a: mov byte ptr [rbp - 0x90], dl
    *(uint8_t*)0x7fff001feda0 = 0x0;

    // 0x1815be6ef: cmp r15b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be700: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be70f: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint64_t*)0x7fff001fea08 = v21925;

    // 0x1815be71b: cmp cl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be732: cmp r8b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be73f: mov qword ptr [rbp - 0x420], r15
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v22006;

    // 0x1815be74e: cmp r10b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be75f: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22058;

    // 0x1815be770: xor byte ptr [rbp - 0x19c], r10b
    *(uint8_t*)0x7fff001fec94 = 0xf;

    // 0x1815be793: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be799: mov byte ptr [rbp - 0x158], sil
    *(uint8_t*)0x7fff001fecd8 = 0x0;

    // 0x1815be7b5: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be7c3: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v22188;

    // 0x1815be7da: cmp bl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be7f3: mov byte ptr [rbp - 0x159], bl
    *(uint8_t*)0x7fff001fecd7 = 0x0;

    // 0x1815be7f9: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be80f: cmp bl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be825: cmp r9b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815be839: cmp r9b, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be850: cmp dl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be869: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815be870: mov byte ptr [rbp - 0x38], al
    *(uint8_t*)0x7fff001fedf8 = 0x0;

    // 0x1815be875: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815be89b: mov dword ptr [rbp - 0x428], eax
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint32_t*)0x7fff001fea08 = 0x0;

    // 0x1815be8b1: mov dword ptr [rbp - 0x324], eax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x1815be8c9: mov dword ptr [rbp - 0x420], eax
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint32_t*)0x7fff001fea10 = 0x0;

    // 0x1815bea4f: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;
```
