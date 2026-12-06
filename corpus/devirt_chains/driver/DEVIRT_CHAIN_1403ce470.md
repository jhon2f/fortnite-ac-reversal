# Devirtualized pseudocode — chain driver_1403ce470

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ce470` |
| seed | `0xa54bb5e525b3784d` |
| insns_emulated | `4000` |
| expected_insns | `1099` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25bf6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1072 |
| raw mem_writes | 6873 |
| stmts after lifting | 7945 |
| constant-only writes before fold | 7246 |
| constant-only writes after fold  | 7246 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 6493 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25bf8
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3001)
    t2 = (v6888 - v6731)
    t3 = (v6890 - v6881)
    t4 = (v6906 + v6898)
    t5 = (v6945 + v6967)
    t6 = (v3015 - v7558)
    t7 = (v8248 - v7540)
    t8 = (v8258 + v8250)
    t9 = (v8277 + v7605)
   t10 = extract<63:56>(v2048)
   t11 = extract<55:48>(v2048)
   t12 = extract<47:40>(v2048)
   t13 = extract<39:32>(v2048)
   t14 = extract<31:24>(v2048)
   t15 = extract<23:16>(v2048)
   t16 = extract<15:8>(v2048)
   t17 = extract<63:56>(v2050)
   t18 = extract<55:48>(v2050)
   t19 = extract<47:40>(v2050)
   t20 = extract<39:32>(v2050)
   t21 = extract<31:24>(v2050)
   t22 = extract<23:16>(v2050)
   t23 = extract<15:8>(v2050)
   t24 = extract<63:56>(v2054)
   t25 = extract<55:48>(v2054)
   t26 = extract<47:40>(v2054)
   t27 = extract<39:32>(v2054)
   t28 = extract<31:24>(v2054)
   t29 = extract<23:16>(v2054)
   t30 = extract<15:8>(v2054)
   t31 = extract<63:56>(v2058)
   t32 = extract<55:48>(v2058)
   t33 = extract<47:40>(v2058)
   t34 = extract<39:32>(v2058)
   t35 = extract<31:24>(v2058)
   t36 = extract<23:16>(v2058)
   t37 = extract<15:8>(v2058)
   t38 = extract<63:56>(v2056)
   t39 = extract<55:48>(v2056)
   t40 = extract<47:40>(v2056)
   t41 = extract<39:32>(v2056)
   t42 = extract<31:24>(v2056)
   t43 = extract<23:16>(v2056)
   t44 = extract<15:8>(v2056)
   t45 = extract<63:56>(v2051)
   t46 = extract<55:48>(v2051)
   t47 = extract<47:40>(v2051)
   t48 = extract<39:32>(v2051)
   t49 = extract<31:24>(v2051)
   t50 = extract<23:16>(v2051)
   t51 = extract<15:8>(v2051)
   t52 = extract<63:56>(v2053)
   t53 = extract<55:48>(v2053)
   t54 = extract<47:40>(v2053)
   t55 = extract<39:32>(v2053)
   t56 = extract<31:24>(v2053)
   t57 = extract<23:16>(v2053)
   t58 = extract<15:8>(v2053)
   t59 = extract<63:56>(v2055)
   t60 = extract<55:48>(v2055)
   t61 = extract<47:40>(v2055)
   t62 = extract<39:32>(v2055)
   t63 = extract<31:24>(v2055)
   t64 = extract<23:16>(v2055)
   t65 = extract<15:8>(v2055)
   t66 = extract<63:56>(v2057)
   t67 = extract<55:48>(v2057)
   t68 = extract<47:40>(v2057)
   t69 = extract<39:32>(v2057)
   t70 = extract<31:24>(v2057)
   t71 = extract<23:16>(v2057)
   t72 = extract<15:8>(v2057)
   t73 = extract<63:56>(v2403)
   t74 = extract<55:48>(v2403)
   t75 = extract<47:40>(v2403)
   t76 = extract<39:32>(v2403)
   t77 = extract<31:24>(v2403)
   t78 = extract<23:16>(v2403)
   t79 = extract<15:8>(v2403)
   t80 = extract<63:56>(v2059)
   t81 = extract<55:48>(v2059)
   t82 = extract<47:40>(v2059)
   t83 = extract<39:32>(v2059)
   t84 = extract<31:24>(v2059)
   t85 = extract<23:16>(v2059)
   t86 = extract<15:8>(v2059)
   t87 = extract<63:56>(v2049)
   t88 = extract<55:48>(v2049)
   t89 = extract<47:40>(v2049)
   t90 = extract<39:32>(v2049)
   t91 = extract<31:24>(v2049)
   t92 = extract<23:16>(v2049)
   t93 = extract<15:8>(v2049)
   t94 = extract<63:56>(v2805)
   t95 = extract<55:48>(v2805)
   t96 = extract<47:40>(v2805)
   t97 = extract<39:32>(v2805)
   t98 = extract<31:24>(v2805)
   t99 = extract<23:16>(v2805)
  t100 = extract<15:8>(v2805)
  t101 = extract<63:56>(v2818)
  t102 = extract<55:48>(v2818)
  t103 = extract<47:40>(v2818)
  t104 = extract<39:32>(v2818)
  t105 = extract<31:24>(v2818)
  t106 = extract<23:16>(v2818)
  t107 = extract<15:8>(v2818)
  t108 = extract<63:56>(v2960)
  t109 = extract<55:48>(v2960)
  t110 = extract<47:40>(v2960)
  t111 = extract<39:32>(v2960)
  t112 = extract<31:24>(v2960)
  t113 = extract<23:16>(v2960)
  t114 = extract<15:8>(v2960)
  t115 = extract<63:56>(v2975)
  t116 = extract<55:48>(v2975)
  t117 = extract<47:40>(v2975)
  t118 = extract<39:32>(v2975)
  t119 = extract<31:24>(v2975)
  t120 = extract<23:16>(v2975)
  t121 = extract<15:8>(v2975)
  t122 = extract<31:0>(v2053)
  t123 = extract<63:56>(v3002)
  t124 = extract<55:48>(v3002)
  t125 = extract<47:40>(v3002)
  t126 = extract<39:32>(v3002)
  t127 = extract<63:56>(v3015)
  t128 = extract<55:48>(v3015)
  t129 = extract<47:40>(v3015)
  t130 = extract<39:32>(v3015)
  t131 = extract<31:24>(v3015)
  t132 = extract<23:16>(v3015)
  t133 = extract<15:8>(v3015)
  t134 = extract<63:56>(v3028)
  t135 = extract<55:48>(v3028)
  t136 = extract<47:40>(v3028)
  t137 = extract<39:32>(v3028)
  t138 = extract<31:24>(v3028)
  t139 = extract<23:16>(v3028)
  t140 = extract<15:8>(v3028)
  t141 = extract<63:56>(v7045)
  t142 = extract<55:48>(v7045)
  t143 = extract<47:40>(v7045)
  t144 = extract<39:32>(v7045)
  t145 = extract<31:24>(v7045)
  t146 = extract<23:16>(v7045)
  t147 = extract<15:8>(v7045)
  t148 = extract<63:56>((v3015 - v7558))
  t149 = extract<55:48>((v3015 - v7558))
  t150 = extract<47:40>((v3015 - v7558))
  t151 = extract<39:32>((v3015 - v7558))
  t152 = extract<31:24>((v3015 - v7558))
  t153 = extract<23:16>((v3015 - v7558))
  t154 = extract<15:8>((v3015 - v7558))
  t155 = extract<63:56>(v7701)
  t156 = extract<55:48>(v7701)
  t157 = extract<47:40>(v7701)
  t158 = extract<39:32>(v7701)
  t159 = extract<31:24>(v7701)
  t160 = extract<23:16>(v7701)
  t161 = extract<15:8>(v7701)
  t162 = extract<63:56>(v8281)
  t163 = extract<55:48>(v8281)
  t164 = extract<47:40>(v8281)
  t165 = extract<39:32>(v8281)
  t166 = extract<31:24>(v8281)
  t167 = extract<23:16>(v8281)
  t168 = extract<15:8>(v8281)
  t169 = extract<63:56>(v8520)
  t170 = extract<55:48>(v8520)
  t171 = extract<47:40>(v8520)
  t172 = extract<39:32>(v8520)
  t173 = extract<31:24>(v8520)
  t174 = extract<23:16>(v8520)
  t175 = extract<15:8>(v8520)
  t176 = extract<63:56>(v8528)
  t177 = extract<55:48>(v8528)
  t178 = extract<47:40>(v8528)
  t179 = extract<39:32>(v8528)
  t180 = extract<31:24>(v8528)
  t181 = extract<23:16>(v8528)
  t182 = extract<15:8>(v8528)
  t183 = extract<63:56>(v8560)
  t184 = extract<55:48>(v8560)
  t185 = extract<47:40>(v8560)
  t186 = extract<39:32>(v8560)
  t187 = extract<31:24>(v8560)
  t188 = extract<23:16>(v8560)
  t189 = extract<15:8>(v8560)
  t190 = extract<63:56>(v8558)
  t191 = extract<55:48>(v8558)
  t192 = extract<47:40>(v8558)
  t193 = extract<39:32>(v8558)
  t194 = extract<31:24>(v8558)
  t195 = extract<23:16>(v8558)
  t196 = extract<15:8>(v8558)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411e8ec9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141518c23: mov rbp, rsp
    rbp = v2770;

    // 0x141518c2d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141518c38: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141518c41: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141518c4d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141518c8c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141518c9b: mov rsi, rcx
    rsi = v2893;

    // 0x141518ca1: mov rax, rsi
    rax = v2897;

    // 0x141518cb4: mov rax, r12
    rax = v2673;

    // 0x141518cca: add rdx, r8
    rdx = v2944;

    // 0x141518ccd: mov r8, qword ptr [rax + 0x88]
    r8 = v2058;

    // 0x141518cd8: mov r14, qword ptr [rax + 0xa8]
    r14 = v2315;

    // 0x141518cdf: mov r8, qword ptr [rax + 0xe8]
    r8 = v2051;

    // 0x141518ced: mov r8, qword ptr [rax + 0xf0]
    r8 = v2406;

    // 0x141518cf8: mov r8d, dword ptr [rax + 0xf8]
    r8 = t1;

    // 0x141518d06: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x141518d14: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x141518d5c: add rdx, r8
    rdx = v3087;

    // 0x141518de4: imul rcx, r9
    rcx = v3156;

    // 0x141518e4b: add rcx, r8
    rcx = v3326;

    // 0x141518e7f: sub r8, r9
    r8 = v3412;

    // 0x141518e99: add rcx, r9
    rcx = v3438;

    // 0x141518ea0: add rcx, r10
    rcx = v3457;

    // 0x141518edf: add r10, rcx
    r10 = v3483;

    // 0x141518f13: sub rcx, r8
    rcx = v3569;

    // 0x141518f26: add r10, r8
    r10 = v3595;

    // 0x141518f31: add r10, r9
    r10 = v3603;

    // 0x141518f69: add r9, rcx
    r9 = v3647;

    // 0x141518f70: mov r8, rdx
    r8 = v3479;

    // 0x141518f97: sub r8, r10
    r8 = v3724;

    // 0x141518fa7: add r10, rcx
    r10 = v3693;

    // 0x141518fbb: add rcx, r9
    rcx = v3764;

    // 0x141518fcf: mov r10, rdx
    r10 = v3479;

    // 0x141518fd2: xor r10, r8
    r10 = v3795;

    // 0x141518fd9: mov rcx, r10
    rcx = v3806;

    // 0x141518fe0: mov r14, r10
    r14 = v3806;

    // 0x141518ff4: mov rbx, rdx
    rbx = v3479;

    // 0x141518ff7: xor rbx, r11
    rbx = v3835;

    // 0x141518ffe: mov rcx, rbx
    rcx = v3846;

    // 0x141519005: mov r9, rbx
    r9 = v3846;

    // 0x141519027: mov r11, rdx
    r11 = v3479;

    // 0x14151902a: xor r11, r10
    r11 = v3897;

    // 0x141519031: mov rcx, r11
    rcx = v3908;

    // 0x141519038: mov r8, r11
    r8 = v3908;

    // 0x141519056: mov r11, rdx
    r11 = v3479;

    // 0x141519059: xor r11, r10
    r11 = v3955;

    // 0x141519060: mov rcx, r11
    rcx = v3966;

    // 0x141519067: mov rbx, r11
    rbx = v3966;

    // 0x14151906e: shr rbx, cl
    rbx = v3981;

    // 0x1415190be: mov r11, rdx
    r11 = v3479;

    // 0x1415190c1: xor r11, r10
    r11 = v4075;

    // 0x1415190c8: mov rcx, r11
    rcx = v4086;

    // 0x1415190cf: mov r14, r11
    r14 = v4086;

    // 0x141519108: mov rbx, rdx
    rbx = v3479;

    // 0x14151910b: xor rbx, r11
    rbx = v4165;

    // 0x141519112: mov rcx, rbx
    rcx = v4176;

    // 0x141519119: mov r9, rbx
    r9 = v4176;

    // 0x14151912d: mov r15, rdx
    r15 = v3479;

    // 0x141519130: xor r15, r14
    r15 = v4205;

    // 0x141519137: mov rcx, r15
    rcx = v4216;

    // 0x14151913e: mov r10, r15
    r10 = v4216;

    // 0x141519145: shr r10, cl
    r10 = v4231;

    // 0x141519170: mov rbx, rdx
    rbx = v3479;

    // 0x141519173: xor rbx, r9
    rbx = v4283;

    // 0x14151917a: mov rcx, rbx
    rcx = v4294;

    // 0x141519181: mov r14, rbx
    r14 = v4294;

    // 0x1415191b9: sub r9, r8
    r9 = v4374;

    // 0x1415191d0: mov r14, rdx
    r14 = v3479;

    // 0x1415191d3: xor r14, r11
    r14 = v4397;

    // 0x1415191da: mov rcx, r14
    rcx = v4408;

    // 0x1415191e1: mov r15, r14
    r15 = v4408;

    // 0x141519216: mov rax, r11
    rax = v4478;

    // 0x141519227: mov r11, rdx
    r11 = v3479;

    // 0x14151922a: xor r11, rdi
    r11 = v4498;

    // 0x141519231: mov rcx, r11
    rcx = v4509;

    // 0x141519238: mov rbx, r11
    rbx = v4509;

    // 0x14151924c: add r9, r8
    r9 = v4350;

    // 0x14151924f: sub rbx, r9
    rbx = v4549;

    // 0x141519263: add r15, r9
    r15 = v4556;

    // 0x141519270: mov r11, rdx
    r11 = v3479;

    // 0x141519273: xor r11, r9
    r11 = v4594;

    // 0x14151927a: mov rcx, r11
    rcx = v4605;

    // 0x141519281: mov r8, r11
    r8 = v4605;

    // 0x141519295: mov r14, rdx
    r14 = v3479;

    // 0x141519298: xor r14, rbx
    r14 = v4634;

    // 0x14151929f: mov rcx, r14
    rcx = v4645;

    // 0x1415192a6: mov r10, r14
    r10 = v4645;

    // 0x1415192d8: mov r11, rdx
    r11 = v3479;

    // 0x1415192db: xor r11, r8
    r11 = v4712;

    // 0x1415192e2: mov rcx, r11
    rcx = v4723;

    // 0x1415192e9: mov rbx, r11
    rbx = v4723;

    // 0x14151931a: sub r8, r15
    r8 = v4788;

    // 0x141519338: mov r11, rdx
    r11 = v3479;

    // 0x14151933f: xor r11, r9
    r11 = v4824;

    // 0x141519346: mov rcx, r11
    rcx = v4846;

    // 0x14151934d: mov r14, r11
    r14 = v4846;

    // 0x14151937f: mov rax, rsi
    rax = v4916;

    // 0x14151938c: xor rdx, rsi
    rdx = v4925;

    // 0x141519393: mov rcx, rdx
    rcx = v4934;

    // 0x14151939a: mov r11, rdx
    r11 = v4934;

    // 0x1415193b5: mov rcx, r11
    rcx = v4974;

    // 0x1415193b8: sub rcx, r15
    rcx = v4992;

    // 0x1415193bb: sub rcx, r8
    rcx = v4994;

    // 0x1415193d5: mov r10, r12
    r10 = v2938;

    // 0x1415193df: mov rcx, r10
    rcx = v5031;

    // 0x1415193e6: mov r9, r10
    r9 = v5031;

    // 0x1415193fd: mov r14, r12
    r14 = v2938;

    // 0x141519407: mov rcx, r14
    rcx = v5078;

    // 0x14151940e: mov r10, r14
    r10 = v5078;

    // 0x141519430: mov rbx, r12
    rbx = v2938;

    // 0x14151943a: mov rcx, rbx
    rcx = v5140;

    // 0x141519441: mov r14, rbx
    r14 = v5140;

    // 0x14151947c: mov rbx, r12
    rbx = v2938;

    // 0x141519486: mov rcx, rbx
    rcx = v5223;

    // 0x14151948d: mov r14, rbx
    r14 = v5223;

    // 0x1415194ae: mov r14, rax
    r14 = v4923;

    // 0x1415194c6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3211;

    // 0x1415194d1: add rdx, r15
    rdx = v4586;

    // 0x1415194de: sub r9, rdx
    r9 = v5328;

    // 0x1415194f4: mov rbx, rax
    rbx = v5369;

    // 0x141519508: mov rcx, r12
    rcx = v5382;

    // 0x14151950f: mov rax, r12
    rax = v5382;

    // 0x141519533: sub rax, r15
    rax = v5440;

    // 0x141519536: sub rax, r8
    rax = v5458;

    // 0x141519539: sub rax, rdi
    rax = v5466;

    // 0x14151953c: sub rax, r9
    rax = v5474;

    // 0x14151954c: add rdx, qword ptr [rbp - 0xb8]
    rdx = v2792;

    // 0x141519553: add rdx, r9
    rdx = v5500;

    // 0x14151955a: add rdx, rcx
    rdx = v5508;

    // 0x141519566: mov rax, qword ptr [rbp - 0x40]
    rax = v3043;

    // 0x14151956d: mov r13, qword ptr [rbp - 8]
    r13 = v2805;

    // 0x141519571: sub r13, rax
    r13 = v5554;

    // 0x141519574: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4147;

    // 0x14151957c: add rax, rcx
    rax = v5566;

    // 0x14151957f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3479;

    // 0x141519583: sub rsi, rax
    rsi = v5578;

    // 0x14151958b: add rcx, rsi
    rcx = v5588;

    // 0x14151958e: sub r13, rcx
    r13 = v5556;

    // 0x141519591: add rsi, rax
    rsi = v5570;

    // 0x1415195c1: mov rax, r13
    rax = v5600;

    // 0x1415195d0: or r14, qword ptr [rbp - 0x68]
    r14 = v4798;

    // 0x1415195e3: mov rax, qword ptr [rbp - 0x90]
    rax = v3015;

    // 0x1415195ea: sub rax, rcx
    rax = v5717;

    // 0x1415195f5: mov r8, qword ptr [rbp - 0x20]
    r8 = v2988;

    // 0x1415195f9: mov rax, r8
    rax = v5742;

    // 0x14151960a: mov r9, rax
    r9 = v5746;

    // 0x141519617: mov rsi, rax
    rsi = v5768;

    // 0x14151961a: mov rdi, rdx
    rdi = v5769;

    // 0x14151963b: mov rax, r8
    rax = v5779;

    // 0x141519641: mov rcx, rax
    rcx = v5801;

    // 0x141519644: mov r10, rdx
    r10 = v5802;

    // 0x141519662: add rcx, rsi
    rcx = v5773;

    // 0x141519694: mov r15, rcx
    r15 = v5852;

    // 0x1415196a1: mov rdx, rcx
    rdx = v5852;

    // 0x1415196d8: mov rax, rcx
    rax = v5852;

    // 0x1415196ee: mov r8, rcx
    r8 = v5852;

    // 0x14151973e: mov rbx, rcx
    rbx = v5852;

    // 0x14151978d: btr r14, 0x3f
    r14 = v6213;

    // 0x141519792: or r14, rax
    r14 = v6359;

    // 0x141519799: mov rax, r14
    rax = v6361;

    // 0x14151979c: sub rax, qword ptr [rbp - 0xd8]
    rax = v6379;

    // 0x1415197a3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5727;

    // 0x1415197a7: sub rax, rcx
    rax = v6381;

    // 0x1415197aa: add rcx, qword ptr [rbp - 0xf0]
    rcx = v5671;

    // 0x1415197b1: sub r13, rcx
    r13 = v5600;

    // 0x1415197b4: add rcx, qword ptr [rbp - 0x100]
    rcx = v5608;

    // 0x1415197bb: mov r11, qword ptr [rbp - 0x48]
    r11 = v5338;

    // 0x1415197c3: sub r13, rax
    r13 = v6407;

    // 0x1415197c6: add rcx, rax
    rcx = v6425;

    // 0x1415197c9: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5411;

    // 0x1415197d4: add rcx, r13
    rcx = v6447;

    // 0x1415197e5: mov rax, qword ptr [rbp - 0xd0]
    rax = v5746;

    // 0x1415197ef: mov rsi, rax
    rsi = v6474;

    // 0x1415197f2: mov rdi, rdx
    rdi = v6475;

    // 0x141519805: mov rax, qword ptr [rbp - 0xe0]
    rax = v5779;

    // 0x141519815: mov r8, qword ptr [rbp - 0x140]
    r8 = v2818;

    // 0x14151981c: mov r9, qword ptr [rbp - 0x18]
    r9 = v3479;

    // 0x141519820: sub r8, r9
    r8 = v6508;

    // 0x141519823: mov r10, qword ptr [rbp - 0x38]
    r10 = v4147;

    // 0x14151982b: add rax, rsi
    rax = v6479;

    // 0x141519842: add rcx, rax
    rcx = v6551;

    // 0x141519845: add rsi, rsi
    rsi = v6544;

    // 0x141519848: mov rdi, rcx
    rdi = v6553;

    // 0x14151984b: sub rcx, rsi
    rcx = v6553;

    // 0x141519851: mov rsi, rax
    rsi = v6526;

    // 0x14151985a: mov rdx, rax
    rdx = v6526;

    // 0x14151988e: mov rdi, r9
    rdi = v6510;

    // 0x141519895: sub rcx, rax
    rcx = v6650;

    // 0x1415198a0: add r10, rcx
    r10 = v6708;

    // 0x1415198ad: mov r13, qword ptr [rbp - 0x108]
    r13 = v2831;

    // 0x1415198b7: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2973;

    // 0x1415198be: mov rsi, r9
    rsi = v6731;

    // 0x1415198c1: sub rsi, r10
    rsi = v6733;

    // 0x1415198c7: sub rsi, rdi
    rsi = v6743;

    // 0x1415198ca: mov rdi, r8
    rdi = v6512;

    // 0x1415198cd: sub rdi, r10
    rdi = v6759;

    // 0x1415198d0: mov rdx, rdi
    rdx = v6761;

    // 0x1415198d3: mov r8, rdi
    r8 = v6761;

    // 0x1415198db: sub rsi, rdx
    rsi = v6751;

    // 0x1415198f0: add rdi, rdx
    rdi = v6773;

    // 0x1415198f3: add rcx, rax
    rcx = v6690;

    // 0x1415198f6: add r10, rdi
    r10 = v6799;

    // 0x1415198f9: sub r8, rdi
    r8 = v6771;

    // 0x1415198fc: add rcx, rdi
    rcx = v6799;

    // 0x141519906: sub r8, r10
    r8 = v6823;

    // 0x141519909: add rcx, r10
    rcx = v6847;

    // 0x141519910: add rcx, r8
    rcx = v6867;

    // 0x141519920: mov rax, qword ptr [rbp - 0x58]
    rax = v2960;

    // 0x141519924: sub rax, r9
    rax = t2;

    // 0x141519927: sub rax, rdx
    rax = t3;

    // 0x141519934: add rsi, rax
    rsi = t4;

    // 0x141519942: or rax, rbx
    rax = v6445;

    // 0x141519945: mov r15, qword ptr [rbp - 0x50]
    r15 = v3181;

    // 0x141519949: or r15, rax
    r15 = v6936;

    // 0x14151994c: imul r15, rsi
    r15 = v6908;

    // 0x141519960: mov rdi, rsi
    rdi = v6959;

    // 0x141519967: mov r10, qword ptr [rbp - 0x40]
    r10 = v3043;

    // 0x14151996b: mov r8, r10
    r8 = v6980;

    // 0x141519994: or rdx, r9
    rdx = v7020;

    // 0x14151999b: add r15, rdi
    r15 = t5;

    // 0x1415199c7: mov r11, qword ptr [rbp - 0x138]
    r11 = v3626;

    // 0x1415199ce: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3776;

    // 0x141519a02: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x141519a09: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5631;

    // 0x141519a13: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6451;

    // 0x141519a42: or r15, rcx
    r15 = v7268;

    // 0x141519a52: mov r11, qword ptr [rbp - 0x20]
    r11 = v2988;

    // 0x141519a66: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4147;

    // 0x141519a6a: mov r8, rbx
    r8 = v7311;

    // 0x141519a7e: add rsi, r8
    rsi = v7284;

    // 0x141519a91: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4356;

    // 0x141519a99: add r8, r10
    r8 = v7356;

    // 0x141519a9c: sub r11, r8
    r11 = v7303;

    // 0x141519a9f: add r10, rsi
    r10 = v7328;

    // 0x141519aa2: mov r8, r11
    r8 = v7368;

    // 0x141519aa5: mov r12, qword ptr [rbp - 0x70]
    r12 = v4478;

    // 0x141519aad: add r10, r8
    r10 = v7376;

    // 0x141519ab0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3282;

    // 0x141519ad1: mov rdx, qword ptr [rbp - 8]
    rdx = v6361;

    // 0x141519ad8: sub rdx, r9
    rdx = v7448;

    // 0x141519ae2: sub r11, r8
    r11 = v7368;

    // 0x141519ae9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2859;

    // 0x141519aed: or rsi, qword ptr [rbp - 0x68]
    rsi = v7502;

    // 0x141519af1: or rsi, qword ptr [rbp - 0x48]
    rsi = v7504;

    // 0x141519af5: or rsi, rax
    rsi = v7511;

    // 0x141519af8: mov r14, r12
    r14 = v7386;

    // 0x141519afb: mov r9, r12
    r9 = v7386;

    // 0x141519afe: mov r8, rdi
    r8 = v7354;

    // 0x141519b01: or r14, rdi
    r14 = v7354;

    // 0x141519b15: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2973;

    // 0x141519b30: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3116;

    // 0x141519b37: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3028;

    // 0x141519b3b: sub rdi, r12
    rdi = v7589;

    // 0x141519b3e: mov rax, rbx
    rax = v7311;

    // 0x141519b4d: sub rdx, r12
    rdx = v7558;

    // 0x141519b53: sub r10, rax
    r10 = v7626;

    // 0x141519b5a: add r10, rax
    r10 = v7601;

    // 0x141519b6a: sub rax, r10
    rax = v7656;

    // 0x141519b70: mov rcx, r9
    rcx = v7527;

    // 0x141519b73: or rsi, r9
    rsi = v7518;

    // 0x141519b7a: mov rdx, rdi
    rdx = v7591;

    // 0x141519b7d: sub rdx, r10
    rdx = v7699;

    // 0x141519b88: sub rax, rcx
    rax = v7671;

    // 0x141519ba2: mov rax, qword ptr [rbp - 0x38]
    rax = v4147;

    // 0x141519bb4: add r9, r13
    r9 = v7750;

    // 0x141519bbb: or r14, rax
    r14 = v7744;

    // 0x141519bbe: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2975;

    // 0x141519bc9: sub rdx, r15
    rdx = v7771;

    // 0x141519bd0: mov rax, qword ptr [rbp - 0x88]
    rax = v3002;

    // 0x141519bd7: sub rax, r15
    rax = v7796;

    // 0x141519bda: sub rax, r14
    rax = v7798;

    // 0x141519bdd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5686;

    // 0x141519bf0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6959;

    // 0x141519bf4: sub rdi, r10
    rdi = v7835;

    // 0x141519bf7: sub rdi, r12
    rdi = v7837;

    // 0x141519bfa: sub rdi, rcx
    rdi = v7845;

    // 0x141519c05: sub rdi, rbx
    rdi = v7853;

    // 0x141519c08: mov rax, qword ptr [rbp - 0xc0]
    rax = v4031;

    // 0x141519c0f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4974;

    // 0x141519c26: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4923;

    // 0x141519c31: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5440;

    // 0x141519c3b: sub rsi, r8
    rsi = v7912;

    // 0x141519c4b: sub r13, r9
    r13 = v7746;

    // 0x141519c58: add rbx, r13
    rbx = v7946;

    // 0x141519c60: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5338;

    // 0x141519c64: mov r15, qword ptr [rbp - 8]
    r15 = v7464;

    // 0x141519c70: mov rax, qword ptr [rbp - 0x20]
    rax = v7483;

    // 0x141519c74: sub rax, qword ptr [rbp - 0x10]
    rax = v7979;

    // 0x141519c78: sub rax, r15
    rax = v7981;

    // 0x141519c7b: mov r15, qword ptr [rbp - 0x98]
    r15 = v5411;

    // 0x141519c8a: mov rax, rdi
    rax = v7874;

    // 0x141519c95: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7701;

    // 0x141519c99: sub rdi, r11
    rdi = v8031;

    // 0x141519c9c: sub rdi, rax
    rdi = v8033;

    // 0x141519c9f: mov rax, r15
    rax = v7997;

    // 0x141519ca6: mov r15, rdi
    r15 = v8051;

    // 0x141519cad: sub r13, rbx
    r13 = v7938;

    // 0x141519cba: add rdi, r13
    rdi = v8069;

    // 0x141519cc1: sub r13, rdi
    r13 = v8061;

    // 0x141519cce: add rsi, r13
    rsi = v8091;

    // 0x141519cd1: mov r11, qword ptr [rbp - 0x48]
    r11 = v5338;

    // 0x141519cd9: sub r13, rsi
    r13 = v8083;

    // 0x141519ce6: add r13, rcx
    r13 = v8115;

    // 0x141519ced: mov rcx, rax
    rcx = v8049;

    // 0x141519cf0: or rcx, r11
    rcx = v8101;

    // 0x141519cf3: mov rax, qword ptr [rbp - 0x50]
    rax = v7275;

    // 0x141519cf7: add rax, r14
    rax = v7792;

    // 0x141519cfa: sub rdx, r14
    rdx = v7784;

    // 0x141519cfd: mov r11, qword ptr [rbp - 0x88]
    r11 = v7816;

    // 0x141519d04: add rax, r11
    rax = v8156;

    // 0x141519d07: sub rdx, r11
    rdx = v8148;

    // 0x141519d0e: add rdx, rax
    rdx = v8158;

    // 0x141519d11: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x141519d1f: mov rax, qword ptr [rbp - 0x10]
    rax = v7431;

    // 0x141519d23: add rax, qword ptr [rbp - 0x40]
    rax = v7392;

    // 0x141519d27: add rax, qword ptr [rbp - 8]
    rax = v8201;

    // 0x141519d2b: mov rcx, rax
    rcx = v8209;

    // 0x141519d3b: add rax, qword ptr [rbp - 0x20]
    rax = v8221;

    // 0x141519d46: mov rcx, qword ptr [rbp - 0x90]
    rcx = t6;

    // 0x141519d4d: sub rcx, qword ptr [rbp - 0x60]
    rcx = t7;

    // 0x141519d5b: add rax, rcx
    rax = t8;

    // 0x141519d5e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7681;

    // 0x141519d62: or rcx, qword ptr [rbp - 0xa0]
    rcx = v8268;

    // 0x141519d69: imul rcx, rax
    rcx = v8260;

    // 0x141519d6d: add rcx, qword ptr [rbp - 0x58]
    rcx = t9;

    // 0x141519d78: mov rax, qword ptr [rbp - 0xc8]
    rax = v3116;

    // 0x141519d7f: add rax, r10
    rax = v7646;

    // 0x141519d82: add rax, qword ptr [rbp - 0x30]
    rax = v7861;

    // 0x141519d86: add rax, qword ptr [rbp - 0x18]
    rax = v8016;

    // 0x141519d8a: add r15, rax
    r15 = v8318;

    // 0x141519d94: mov rax, qword ptr [rbp - 0xc0]
    rax = v4031;

    // 0x141519da2: add rax, r8
    rax = v8347;

    // 0x141519da5: mov rcx, rax
    rcx = v8355;

    // 0x141519db5: add rax, r12
    rax = v8367;

    // 0x141519dbf: mov r12, r11
    r12 = v8186;

    // 0x141519dc2: mov rax, qword ptr [rbp - 0x38]
    rax = v4147;

    // 0x141519dd4: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2891;

    // 0x141519ddb: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5650;

    // 0x141519dec: add r9, rax
    r9 = v8400;

    // 0x141519def: add r9, rbx
    r9 = v7956;

    // 0x141519df2: add r9, rdi
    r9 = v8079;

    // 0x141519df5: add r9, rsi
    r9 = v8103;

    // 0x141519df8: add r9, r13
    r9 = v8125;

    // 0x141519e05: add rax, r9
    rax = v8464;

    // 0x141519e12: pop rbp
    rbp = v2057;

    // 0x140468440: mov rsp, r12
    rsp = v8394;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7206;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6871;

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
    rsi = v7045;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8178;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8229;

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
    rdi = v8281;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8326;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8514;

    // 0x14014ff7b: mov rax, rcx
    rax = v8508;

    // 0x14014ff88: mov r10, rsi
    r10 = v8642;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8650;

    // 0x14014ff96: mov rcx, r10
    rcx = v8650;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8564;

    // 0x14014ffa3: xor rbx, r10
    rbx = v8672;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v8688;

    // 0x14014ffb1: or rax, r9
    rax = v8538;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v8737;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v8739;

    // 0x140150003: sub r9, rdx
    r9 = v8759;

    // 0x140150006: mov rdx, rax
    rdx = v8706;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t10;
    *(uint8_t*)0x7fff001fee4e = t11;
    *(uint8_t*)0x7fff001fee4d = t12;
    *(uint8_t*)0x7fff001fee4c = t13;
    *(uint8_t*)0x7fff001fee4b = t14;
    *(uint8_t*)0x7fff001fee4a = t15;
    *(uint8_t*)0x7fff001fee49 = t16;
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
    *(uint8_t*)0x7fff001fee77 = t17;
    *(uint8_t*)0x7fff001fee76 = t18;
    *(uint8_t*)0x7fff001fee75 = t19;
    *(uint8_t*)0x7fff001fee74 = t20;
    *(uint8_t*)0x7fff001fee73 = t21;
    *(uint8_t*)0x7fff001fee72 = t22;
    *(uint8_t*)0x7fff001fee71 = t23;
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
    *(uint8_t*)0x7fff001fee97 = t24;
    *(uint8_t*)0x7fff001fee96 = t25;
    *(uint8_t*)0x7fff001fee95 = t26;
    *(uint8_t*)0x7fff001fee94 = t27;
    *(uint8_t*)0x7fff001fee93 = t28;
    *(uint8_t*)0x7fff001fee92 = t29;
    *(uint8_t*)0x7fff001fee91 = t30;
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
    *(uint8_t*)0x7fff001feecf = t31;
    *(uint8_t*)0x7fff001feece = t32;
    *(uint8_t*)0x7fff001feecd = t33;
    *(uint8_t*)0x7fff001feecc = t34;
    *(uint8_t*)0x7fff001feecb = t35;
    *(uint8_t*)0x7fff001feeca = t36;
    *(uint8_t*)0x7fff001feec9 = t37;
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
    *(uint8_t*)0x7fff001fee27 = t38;
    *(uint8_t*)0x7fff001fee26 = t39;
    *(uint8_t*)0x7fff001fee25 = t40;
    *(uint8_t*)0x7fff001fee24 = t41;
    *(uint8_t*)0x7fff001fee23 = t42;
    *(uint8_t*)0x7fff001fee22 = t43;
    *(uint8_t*)0x7fff001fee21 = t44;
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
    *(uint8_t*)0x7fff001fef2f = t45;
    *(uint8_t*)0x7fff001fef2e = t46;
    *(uint8_t*)0x7fff001fef2d = t47;
    *(uint8_t*)0x7fff001fef2c = t48;
    *(uint8_t*)0x7fff001fef2b = t49;
    *(uint8_t*)0x7fff001fef2a = t50;
    *(uint8_t*)0x7fff001fef29 = t51;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t52;
    *(uint8_t*)0x7fff001fef3e = t53;
    *(uint8_t*)0x7fff001fef3d = t54;
    *(uint8_t*)0x7fff001fef3c = t55;
    *(uint8_t*)0x7fff001fef3b = t56;
    *(uint8_t*)0x7fff001fef3a = t57;
    *(uint8_t*)0x7fff001fef39 = t58;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t59;
    *(uint8_t*)0x7fff001fef46 = t60;
    *(uint8_t*)0x7fff001fef45 = t61;
    *(uint8_t*)0x7fff001fef44 = t62;
    *(uint8_t*)0x7fff001fef43 = t63;
    *(uint8_t*)0x7fff001fef42 = t64;
    *(uint8_t*)0x7fff001fef41 = t65;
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
    *(uint8_t*)0x7fff001fef67 = t66;
    *(uint8_t*)0x7fff001fef66 = t67;
    *(uint8_t*)0x7fff001fef65 = t68;
    *(uint8_t*)0x7fff001fef64 = t69;
    *(uint8_t*)0x7fff001fef63 = t70;
    *(uint8_t*)0x7fff001fef62 = t71;
    *(uint8_t*)0x7fff001fef61 = t72;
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
    *(uint8_t*)0x7fff001fef97 = t73;
    *(uint8_t*)0x7fff001fef96 = t74;
    *(uint8_t*)0x7fff001fef95 = t75;
    *(uint8_t*)0x7fff001fef94 = t76;
    *(uint8_t*)0x7fff001fef93 = t77;
    *(uint8_t*)0x7fff001fef92 = t78;
    *(uint8_t*)0x7fff001fef91 = t79;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t80;
    *(uint8_t*)0x7fff001fef9e = t81;
    *(uint8_t*)0x7fff001fef9d = t82;
    *(uint8_t*)0x7fff001fef9c = t83;
    *(uint8_t*)0x7fff001fef9b = t84;
    *(uint8_t*)0x7fff001fef9a = t85;
    *(uint8_t*)0x7fff001fef99 = t86;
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
    *(uint8_t*)0x7fff001fefb7 = t87;
    *(uint8_t*)0x7fff001fefb6 = t88;
    *(uint8_t*)0x7fff001fefb5 = t89;
    *(uint8_t*)0x7fff001fefb4 = t90;
    *(uint8_t*)0x7fff001fefb3 = t91;
    *(uint8_t*)0x7fff001fefb2 = t92;
    *(uint8_t*)0x7fff001fefb1 = t93;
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

    // 0x1403ce487: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411e8eda: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411e8eeb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141518c22: push rbp
    *(uint8_t*)0x7fff001fee37 = t66;
    *(uint8_t*)0x7fff001fee36 = t67;
    *(uint8_t*)0x7fff001fee35 = t68;
    *(uint8_t*)0x7fff001fee34 = t69;
    *(uint8_t*)0x7fff001fee33 = t70;
    *(uint8_t*)0x7fff001fee32 = t71;
    *(uint8_t*)0x7fff001fee31 = t72;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141518c31: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xe4;
    *(uint8_t*)0x7fff001fed7e = 0xc0;
    *(uint8_t*)0x7fff001fed7d = 0xab;
    *(uint8_t*)0x7fff001fed7c = 0xf2;
    *(uint8_t*)0x7fff001fed7b = 0x6e;
    *(uint8_t*)0x7fff001fed7a = 0xfe;
    *(uint8_t*)0x7fff001fed79 = 0x93;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x141518c3d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t94;
    *(uint8_t*)0x7fff001fee2e = t95;
    *(uint8_t*)0x7fff001fee2d = t96;
    *(uint8_t*)0x7fff001fee2c = t97;
    *(uint8_t*)0x7fff001fee2b = t98;
    *(uint8_t*)0x7fff001fee2a = t99;
    *(uint8_t*)0x7fff001fee29 = t100;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x141518c46: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t101;
    *(uint8_t*)0x7fff001fecf6 = t102;
    *(uint8_t*)0x7fff001fecf5 = t103;
    *(uint8_t*)0x7fff001fecf4 = t104;
    *(uint8_t*)0x7fff001fecf3 = t105;
    *(uint8_t*)0x7fff001fecf2 = t106;
    *(uint8_t*)0x7fff001fecf1 = t107;
    *(uint64_t*)0x7fff001fecf0 = v2818;

    // 0x141518c6e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf7b5b18d793638ad;

    // 0x141518c75: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2859;

    // 0x141518c85: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf7b5b18d793638ae;

    // 0x141518cb7: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141518cd4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t108;
    *(uint8_t*)0x7fff001fedde = t109;
    *(uint8_t*)0x7fff001feddd = t110;
    *(uint8_t*)0x7fff001feddc = t111;
    *(uint8_t*)0x7fff001feddb = t112;
    *(uint8_t*)0x7fff001fedda = t113;
    *(uint8_t*)0x7fff001fedd9 = t114;
    *(uint64_t*)0x7fff001fedd8 = v2960;

    // 0x141518ce6: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t115;
    *(uint8_t*)0x7fff001fece6 = t116;
    *(uint8_t*)0x7fff001fece5 = t117;
    *(uint8_t*)0x7fff001fece4 = t118;
    *(uint8_t*)0x7fff001fece3 = t119;
    *(uint8_t*)0x7fff001fece2 = t120;
    *(uint8_t*)0x7fff001fece1 = t121;
    *(uint64_t*)0x7fff001fece0 = v2975;

    // 0x141518cf4: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2988;

    // 0x141518cf8: mov r8d, dword ptr [rax + 0xf8]
    *(bytes<0>*)<sym> = t122;

    // 0x141518cff: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t123;
    *(uint8_t*)0x7fff001fedae = t124;
    *(uint8_t*)0x7fff001fedad = t125;
    *(uint8_t*)0x7fff001fedac = t126;
    *(uint8_t*)0x7fff001fedab = t56;
    *(uint8_t*)0x7fff001fedaa = t57;
    *(uint8_t*)0x7fff001feda9 = t58;
    *(uint64_t*)0x7fff001feda8 = v3002;

    // 0x141518d0d: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t127;
    *(uint8_t*)0x7fff001feda6 = t128;
    *(uint8_t*)0x7fff001feda5 = t129;
    *(uint8_t*)0x7fff001feda4 = t130;
    *(uint8_t*)0x7fff001feda3 = t131;
    *(uint8_t*)0x7fff001feda2 = t132;
    *(uint8_t*)0x7fff001feda1 = t133;
    *(uint64_t*)0x7fff001feda0 = v3015;

    // 0x141518d1b: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t134;
    *(uint8_t*)0x7fff001fedbe = t135;
    *(uint8_t*)0x7fff001fedbd = t136;
    *(uint8_t*)0x7fff001fedbc = t137;
    *(uint8_t*)0x7fff001fedbb = t138;
    *(uint8_t*)0x7fff001fedba = t139;
    *(uint8_t*)0x7fff001fedb9 = t140;
    *(uint64_t*)0x7fff001fedb8 = v3028;

    // 0x141518d2d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3043;

    // 0x141518d55: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v2891;

    // 0x141518d6d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3116;

    // 0x141518da0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6104e93a24396d03;

    // 0x141518da6: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3181;

    // 0x141518db6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6104e93a24396d04;

    // 0x141518dc8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdec0712eaf77e444;

    // 0x141518dd9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdec0712eaf77e443;

    // 0x141518dfe: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3282;

    // 0x141518e19: mov qword ptr [r9 + r8], rcx
    *(uint8_t*)0x7fff001fecdf = 0x13;
    *(uint8_t*)0x7fff001fecde = 0xa3;
    *(uint8_t*)0x7fff001fecdd = 0xa5;
    *(uint8_t*)0x7fff001fecdc = 0xe3;
    *(uint8_t*)0x7fff001fecdb = 0x1c;
    *(uint8_t*)0x7fff001fecda = 0xc6;
    *(uint8_t*)0x7fff001fecd9 = 0x52;
    *(uint64_t*)0x7fff001fecd8 = v3303;

    // 0x141518e92: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2973;

    // 0x141518f29: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3211;

    // 0x141518f34: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x47;
    *(uint8_t*)0x7fff001fecfe = 0xfc;
    *(uint8_t*)0x7fff001fecfd = 0x49;
    *(uint8_t*)0x7fff001fecfc = 0x3;
    *(uint8_t*)0x7fff001fecfb = 0xe;
    *(uint8_t*)0x7fff001fecfa = 0xd4;
    *(uint8_t*)0x7fff001fecf9 = 0x9a;
    *(uint64_t*)0x7fff001fecf8 = v3626;

    // 0x141518fbe: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v3776;

    // 0x141519098: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0xeb;
    *(uint8_t*)0x7fff001fed76 = 0xe9;
    *(uint8_t*)0x7fff001fed75 = 0xb3;
    *(uint8_t*)0x7fff001fed74 = 0x1f;
    *(uint8_t*)0x7fff001fed73 = 0x3f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0x8f;
    *(uint64_t*)0x7fff001fed70 = v4031;

    // 0x1415190ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9483e6fd7d8c0d86;

    // 0x1415190fa: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4147;

    // 0x1415191ab: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4356;

    // 0x141519202: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8ee1e49c167280fd;

    // 0x141519219: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4478;

    // 0x141519320: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4798;

    // 0x14151933b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3479;

    // 0x14151936e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6f0bf37c555b672e;

    // 0x1415193ae: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x5b;
    *(uint8_t*)0x7fff001fed0e = 0x99;
    *(uint8_t*)0x7fff001fed0d = 0x29;
    *(uint8_t*)0x7fff001fed0c = 0x7e;
    *(uint8_t*)0x7fff001fed0b = 0xbc;
    *(uint8_t*)0x7fff001fed0a = 0x30;
    *(uint8_t*)0x7fff001fed09 = 0x35;
    *(uint64_t*)0x7fff001fed08 = v4974;

    // 0x1415194b1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4923;

    // 0x1415194bc: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x3f;
    *(uint8_t*)0x7fff001fed2e = 0xb2;
    *(uint8_t*)0x7fff001fed2d = 0x24;
    *(uint8_t*)0x7fff001fed2c = 0x7e;
    *(uint8_t*)0x7fff001fed2b = 0x3b;
    *(uint8_t*)0x7fff001fed2a = 0x88;
    *(uint8_t*)0x7fff001fed29 = 0x14;
    *(uint64_t*)0x7fff001fed28 = v2831;

    // 0x1415194e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5338;

    // 0x14151951b: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5411;

    // 0x14151952c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x1d;
    *(uint8_t*)0x7fff001fed1e = 0x37;
    *(uint8_t*)0x7fff001fed1d = 0xd9;
    *(uint8_t*)0x7fff001fed1c = 0x64;
    *(uint8_t*)0x7fff001fed1b = 0xc;
    *(uint8_t*)0x7fff001fed1a = 0x20;
    *(uint8_t*)0x7fff001fed19 = 0xa9;
    *(uint64_t*)0x7fff001fed18 = v5440;

    // 0x141519594: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5608;

    // 0x1415195b0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x39;
    *(uint8_t*)0x7fff001fed26 = 0x8f;
    *(uint8_t*)0x7fff001fed25 = 0x7a;
    *(uint8_t*)0x7fff001fed24 = 0x78;
    *(uint8_t*)0x7fff001fed23 = 0x7b;
    *(uint8_t*)0x7fff001fed22 = 0x43;
    *(uint8_t*)0x7fff001fed21 = 0x9f;
    *(uint64_t*)0x7fff001fed20 = v5631;

    // 0x1415195ba: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x39;
    *(uint8_t*)0x7fff001fed16 = 0x8f;
    *(uint8_t*)0x7fff001fed15 = 0x7a;
    *(uint8_t*)0x7fff001fed14 = 0x78;
    *(uint8_t*)0x7fff001fed13 = 0x7b;
    *(uint8_t*)0x7fff001fed12 = 0x3d;
    *(uint8_t*)0x7fff001fed11 = 0xb0;
    *(uint64_t*)0x7fff001fed10 = v5650;

    // 0x1415195c9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5671;

    // 0x1415195d4: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5686;

    // 0x1415195dc: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5704;

    // 0x1415195f1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5727;

    // 0x14151960d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5746;

    // 0x14151962a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5779;

    // 0x14151964b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5810;

    // 0x141519658: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5831;

    // 0x1415196b1: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415196b8: cmp esi, eax
    *(bytes<0>*)<sym> = 0x69429;

    // 0x14151970f: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141519718: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x3cdec;

    // 0x14151975d: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xffeaa922;

    // 0x141519770: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151977c: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141519795: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v6361;

    // 0x1415197d7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6451;

    // 0x141519876: cmp rdi, rdx
    *(bytes<0>*)<sym> = v6613;

    // 0x14151987f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141519963: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6959;

    // 0x1415199b6: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x1415199d5: mov qword ptr [r10 + r11], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7106;

    // 0x1415199e6: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x1415199ef: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x1415199ff: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141519a10: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0x39;
    *(uint8_t*)0x7fff001fee46 = 0x8f;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0x78;
    *(uint8_t*)0x7fff001fee43 = 0x7b;
    *(uint8_t*)0x7fff001fee42 = 0x43;
    *(uint8_t*)0x7fff001fee41 = 0x9f;
    *(uint64_t*)0x7fff001fee40 = v7193;

    // 0x141519a17: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7206;

    // 0x141519a1b: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6871;

    // 0x141519a1f: mov qword ptr [rsi + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t141;
    *(uint8_t*)0x7fff001feece = t142;
    *(uint8_t*)0x7fff001feecd = t143;
    *(uint8_t*)0x7fff001feecc = t144;
    *(uint8_t*)0x7fff001feecb = t145;
    *(uint8_t*)0x7fff001feeca = t146;
    *(uint8_t*)0x7fff001feec9 = t147;
    *(uint64_t*)0x7fff001feec8 = v7045;

    // 0x141519ab7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x7e;
    *(uint8_t*)0x7fff001fedf6 = 0xb8;
    *(uint8_t*)0x7fff001fedf5 = 0xdf;
    *(uint8_t*)0x7fff001fedf4 = 0x9e;
    *(uint8_t*)0x7fff001fedf3 = 0x36;
    *(uint8_t*)0x7fff001fedf2 = 0xfc;
    *(uint8_t*)0x7fff001fedf1 = 0xc3;
    *(uint64_t*)0x7fff001fedf0 = v7392;

    // 0x141519acd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7431;

    // 0x141519ade: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7464;

    // 0x141519ae5: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7483;

    // 0x141519b11: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x66;
    *(uint8_t*)0x7fff001fedd6 = 0x39;
    *(uint8_t*)0x7fff001fedd5 = 0x49;
    *(uint8_t*)0x7fff001fedd4 = 0x7a;
    *(uint8_t*)0x7fff001fedd3 = 0x7e;
    *(uint8_t*)0x7fff001fedd2 = 0x30;
    *(uint8_t*)0x7fff001fedd1 = 0x1d;
    *(uint64_t*)0x7fff001fedd0 = v7540;

    // 0x141519b1c: sub qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t148;
    *(uint8_t*)0x7fff001feda6 = t149;
    *(uint8_t*)0x7fff001feda5 = t150;
    *(uint8_t*)0x7fff001feda4 = t151;
    *(uint8_t*)0x7fff001feda3 = t152;
    *(uint8_t*)0x7fff001feda2 = t153;
    *(uint8_t*)0x7fff001feda1 = t154;
    *(uint64_t*)0x7fff001feda0 = t6;

    // 0x141519b49: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x5c;
    *(uint8_t*)0x7fff001fedde = 0xa8;
    *(uint8_t*)0x7fff001feddd = 0x58;
    *(uint8_t*)0x7fff001feddc = 0x75;
    *(uint8_t*)0x7fff001feddb = 0x38;
    *(uint8_t*)0x7fff001fedda = 0x97;
    *(uint8_t*)0x7fff001fedd9 = 0x47;
    *(uint64_t*)0x7fff001fedd8 = v7605;

    // 0x141519b76: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7681;

    // 0x141519b80: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t155;
    *(uint8_t*)0x7fff001fedbe = t156;
    *(uint8_t*)0x7fff001fedbd = t157;
    *(uint8_t*)0x7fff001fedbc = t158;
    *(uint8_t*)0x7fff001fedbb = t159;
    *(uint8_t*)0x7fff001fedba = t160;
    *(uint8_t*)0x7fff001fedb9 = t161;
    *(uint64_t*)0x7fff001fedb8 = v7701;

    // 0x141519bc5: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7275;

    // 0x141519be5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7816;

    // 0x141519c01: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7861;

    // 0x141519c6c: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7964;

    // 0x141519c86: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7999;

    // 0x141519c91: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8016;

    // 0x141519d18: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8178;

    // 0x141519d3f: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v8229;

    // 0x141519d71: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t162;
    *(uint8_t*)0x7fff001fef9e = t163;
    *(uint8_t*)0x7fff001fef9d = t164;
    *(uint8_t*)0x7fff001fef9c = t165;
    *(uint8_t*)0x7fff001fef9b = t166;
    *(uint8_t*)0x7fff001fef9a = t167;
    *(uint8_t*)0x7fff001fef99 = t168;
    *(uint64_t*)0x7fff001fef98 = v8281;

    // 0x141519d8d: mov qword ptr [r11 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8326;

    // 0x141519db8: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8375;

    // 0x140468443: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x140468448;

    // 0x140468450: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x140468454;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t169;
    *(uint8_t*)0x7fff001feff6 = t170;
    *(uint8_t*)0x7fff001feff5 = t171;
    *(uint8_t*)0x7fff001feff4 = t172;
    *(uint8_t*)0x7fff001feff3 = t173;
    *(uint8_t*)0x7fff001feff2 = t174;
    *(uint8_t*)0x7fff001feff1 = t175;
    *(uint64_t*)0x7fff001feff0 = v8520;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t176;
    *(uint8_t*)0x7fff001fefee = t177;
    *(uint8_t*)0x7fff001fefed = t178;
    *(uint8_t*)0x7fff001fefec = t179;
    *(uint8_t*)0x7fff001fefeb = t180;
    *(uint8_t*)0x7fff001fefea = t181;
    *(uint8_t*)0x7fff001fefe9 = t182;
    *(uint64_t*)0x7fff001fefe8 = v8528;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t183;
    *(uint8_t*)0x7fff001fefe6 = t184;
    *(uint8_t*)0x7fff001fefe5 = t185;
    *(uint8_t*)0x7fff001fefe4 = t186;
    *(uint8_t*)0x7fff001fefe3 = t187;
    *(uint8_t*)0x7fff001fefe2 = t188;
    *(uint8_t*)0x7fff001fefe1 = t189;
    *(uint64_t*)0x7fff001fefe0 = v8560;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t190;
    *(uint8_t*)0x7fff001fefde = t191;
    *(uint8_t*)0x7fff001fefdd = t192;
    *(uint8_t*)0x7fff001fefdc = t193;
    *(uint8_t*)0x7fff001fefdb = t194;
    *(uint8_t*)0x7fff001fefda = t195;
    *(uint8_t*)0x7fff001fefd9 = t196;
    *(uint64_t*)0x7fff001fefd8 = v8558;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25bf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
