# Devirtualized pseudocode — chain driver_1404316d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404316d1` |
| seed | `0x3dd2b9ea1d96c45e` |
| insns_emulated | `4000` |
| expected_insns | `796` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d31f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 769 |
| raw mem_writes | 7139 |
| stmts after lifting | 7908 |
| constant-only writes before fold | 7462 |
| constant-only writes after fold  | 7462 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 6877 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d321
```

## CSE common sub-expressions

```
    t1 = (v3836 ^ v3834)
    t2 = (v3838 * v3834)
    t3 = (v3849 >> 0x3c)
    t4 = (v3858 >> 0x20)
    t5 = (v3860 >> (zext<64>(extract<7:0>(v3851)) & 0x3f))
    t6 = (v3876 ^ v3874)
    t7 = (v3878 * v3874)
    t8 = (v3889 >> 0x3c)
    t9 = (v3898 >> 0x20)
   t10 = (v3900 >> (zext<64>(extract<7:0>(v3891)) & 0x3f))
   t11 = (v3867 ^ v3845)
   t12 = (v3914 * v3834)
   t13 = (v3907 ^ v3885)
   t14 = (v3925 * v3874)
   t15 = (v3921 ^ v3932)
   t16 = (v3943 ^ v3936)
   t17 = (v3954 ^ v3952)
   t18 = (v3956 * v3952)
   t19 = (v3967 >> 0x3c)
   t20 = (v3976 >> 0x20)
   t21 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t22 = (v3985 ^ v3963)
   t23 = (v3992 * v3952)
   t24 = (v3999 ^ v3932)
   t25 = (v4010 ^ v4003)
   t26 = (v4012 | v3945)
   t27 = concat(0x83746b, ((v4064 == 1) ? 0x1 : 0x0))
   t28 = (v4070 ^ v4068)
   t29 = (v4072 * v4068)
   t30 = (v4083 >> 0x3c)
   t31 = (v4092 >> 0x20)
   t32 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t33 = (v4101 ^ v4079)
   t34 = (v4108 * v4068)
   t35 = (v4115 ^ v3932)
   t36 = concat(0x0, ((v4148 == 1) ? 0x1 : 0x0))
   t37 = (v3832 ^ v4152)
   t38 = (v4154 * v4152)
   t39 = (v4165 >> 0x3c)
   t40 = (v4174 >> 0x20)
   t41 = (v4176 >> (zext<64>(extract<7:0>(v4167)) & 0x3f))
   t42 = (v4183 ^ v4161)
   t43 = (v4210 * v4152)
   t44 = (v4217 ^ v3932)
   t45 = (v4221 - v3824)
   t46 = (v4244 + v4236)
   t47 = extract<63:56>(v2048)
   t48 = extract<55:48>(v2048)
   t49 = extract<47:40>(v2048)
   t50 = extract<39:32>(v2048)
   t51 = extract<31:24>(v2048)
   t52 = extract<23:16>(v2048)
   t53 = extract<15:8>(v2048)
   t54 = extract<63:56>(v2050)
   t55 = extract<55:48>(v2050)
   t56 = extract<47:40>(v2050)
   t57 = extract<39:32>(v2050)
   t58 = extract<31:24>(v2050)
   t59 = extract<23:16>(v2050)
   t60 = extract<15:8>(v2050)
   t61 = extract<63:56>(v2054)
   t62 = extract<55:48>(v2054)
   t63 = extract<47:40>(v2054)
   t64 = extract<39:32>(v2054)
   t65 = extract<31:24>(v2054)
   t66 = extract<23:16>(v2054)
   t67 = extract<15:8>(v2054)
   t68 = extract<63:56>(v2058)
   t69 = extract<55:48>(v2058)
   t70 = extract<47:40>(v2058)
   t71 = extract<39:32>(v2058)
   t72 = extract<31:24>(v2058)
   t73 = extract<23:16>(v2058)
   t74 = extract<15:8>(v2058)
   t75 = extract<63:56>(v2056)
   t76 = extract<55:48>(v2056)
   t77 = extract<47:40>(v2056)
   t78 = extract<39:32>(v2056)
   t79 = extract<31:24>(v2056)
   t80 = extract<23:16>(v2056)
   t81 = extract<15:8>(v2056)
   t82 = extract<63:56>(v2051)
   t83 = extract<55:48>(v2051)
   t84 = extract<47:40>(v2051)
   t85 = extract<39:32>(v2051)
   t86 = extract<31:24>(v2051)
   t87 = extract<23:16>(v2051)
   t88 = extract<15:8>(v2051)
   t89 = extract<63:56>(v2053)
   t90 = extract<55:48>(v2053)
   t91 = extract<47:40>(v2053)
   t92 = extract<39:32>(v2053)
   t93 = extract<31:24>(v2053)
   t94 = extract<23:16>(v2053)
   t95 = extract<15:8>(v2053)
   t96 = extract<63:56>(v2055)
   t97 = extract<55:48>(v2055)
   t98 = extract<47:40>(v2055)
   t99 = extract<39:32>(v2055)
  t100 = extract<31:24>(v2055)
  t101 = extract<23:16>(v2055)
  t102 = extract<15:8>(v2055)
  t103 = extract<63:56>(v2057)
  t104 = extract<55:48>(v2057)
  t105 = extract<47:40>(v2057)
  t106 = extract<39:32>(v2057)
  t107 = extract<31:24>(v2057)
  t108 = extract<23:16>(v2057)
  t109 = extract<15:8>(v2057)
  t110 = extract<63:56>(v2403)
  t111 = extract<55:48>(v2403)
  t112 = extract<47:40>(v2403)
  t113 = extract<39:32>(v2403)
  t114 = extract<31:24>(v2403)
  t115 = extract<23:16>(v2403)
  t116 = extract<15:8>(v2403)
  t117 = extract<63:56>(v2059)
  t118 = extract<55:48>(v2059)
  t119 = extract<47:40>(v2059)
  t120 = extract<39:32>(v2059)
  t121 = extract<31:24>(v2059)
  t122 = extract<23:16>(v2059)
  t123 = extract<15:8>(v2059)
  t124 = extract<63:56>(v2049)
  t125 = extract<55:48>(v2049)
  t126 = extract<47:40>(v2049)
  t127 = extract<39:32>(v2049)
  t128 = extract<31:24>(v2049)
  t129 = extract<23:16>(v2049)
  t130 = extract<15:8>(v2049)
  t131 = (v4126 - v4133)
  t132 = extract<63:56>(v5064)
  t133 = extract<55:48>(v5064)
  t134 = extract<47:40>(v5064)
  t135 = extract<39:32>(v5064)
  t136 = extract<31:24>(v5064)
  t137 = extract<23:16>(v5064)
  t138 = extract<15:8>(v5064)
  t139 = extract<63:56>(v6457)
  t140 = extract<55:48>(v6457)
  t141 = extract<47:40>(v6457)
  t142 = extract<39:32>(v6457)
  t143 = extract<31:24>(v6457)
  t144 = extract<23:16>(v6457)
  t145 = extract<15:8>(v6457)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd12e2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14295e342: mov rbp, rsp
    rbp = v2770;

    // 0x14295e34c: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14295e354: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14295e35c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14295e3e9: add r9, rsi
    r9 = v2952;

    // 0x14295e413: mov r8, r13
    r8 = v2794;

    // 0x14295e416: xor r8, rsi
    r8 = v3009;

    // 0x14295e41d: mov rcx, r8
    rcx = v3020;

    // 0x14295e424: mov r9, r8
    r9 = v3020;

    // 0x14295e43b: mov r11, r13
    r11 = v2794;

    // 0x14295e43e: xor r11, r10
    r11 = v3056;

    // 0x14295e445: mov rcx, r11
    rcx = v3067;

    // 0x14295e44c: mov r8, r11
    r8 = v3067;

    // 0x14295e453: shr r8, cl
    r8 = v3082;

    // 0x14295e46e: mov r11, r13
    r11 = v2794;

    // 0x14295e471: xor r11, r10
    r11 = v3118;

    // 0x14295e478: mov rcx, r11
    rcx = v3129;

    // 0x14295e47f: mov rbx, r11
    rbx = v3129;

    // 0x14295e4b7: mov r11, r13
    r11 = v2794;

    // 0x14295e4ba: xor r11, r10
    r11 = v3195;

    // 0x14295e4c1: mov rcx, r11
    rcx = v3206;

    // 0x14295e4c8: mov rbx, r11
    rbx = v3206;

    // 0x14295e4fb: mov r10, r13
    r10 = v2794;

    // 0x14295e4fe: xor r10, r9
    r10 = v3278;

    // 0x14295e505: mov rcx, r10
    rcx = v3289;

    // 0x14295e50c: mov r11, r10
    r11 = v3289;

    // 0x14295e537: mov rax, rcx
    rax = v3350;

    // 0x14295e543: mov rdx, r12
    rdx = v2673;

    // 0x14295e554: mov r11, rcx
    r11 = v3370;

    // 0x14295e557: mov r9, rcx
    r9 = v3370;

    // 0x14295e561: mov rcx, r11
    rcx = v3398;

    // 0x14295e568: mov r8, r11
    r8 = v3398;

    // 0x14295e57c: mov r14, r9
    r14 = v3389;

    // 0x14295e57f: mov r15, r9
    r15 = v3389;

    // 0x14295e589: mov rcx, r14
    rcx = v3440;

    // 0x14295e590: mov r9, r14
    r9 = v3440;

    // 0x14295e5c2: mov r11, r15
    r11 = v3431;

    // 0x14295e5cc: mov rcx, r11
    rcx = v3518;

    // 0x14295e5d3: mov rbx, r11
    rbx = v3518;

    // 0x14295e5f8: mov rax, qword ptr [rbp - 8]
    rax = v2796;

    // 0x14295e60c: sub r8, rsi
    r8 = v3598;

    // 0x14295e60f: imul r8, rax
    r8 = v3600;

    // 0x14295e623: mov r11, r15
    r11 = v3431;

    // 0x14295e634: mov rcx, r11
    rcx = v3643;

    // 0x14295e63b: mov r14, r11
    r14 = v3643;

    // 0x14295e66e: mov r11, r15
    r11 = v3431;

    // 0x14295e678: mov rcx, r11
    rcx = v3727;

    // 0x14295e67f: mov rbx, r11
    rbx = v3727;

    // 0x14295e69d: add r8, rsi
    r8 = v3608;

    // 0x14295e6b4: add r12, r8
    r12 = v3794;

    // 0x14295e6b7: mov rsi, qword ptr [rdx + 0x158]
    rsi = v2059;

    // 0x14295e6c8: mov r11, rsi
    r11 = v3832;

    // 0x14295e6cb: xor r11, r9
    r11 = t1;

    // 0x14295e6ce: imul r11, r9
    r11 = t2;

    // 0x14295e6d2: mov rcx, r11
    rcx = v3845;

    // 0x14295e6d5: shr rcx, 0x3c
    rcx = t3;

    // 0x14295e6d9: mov r8, r11
    r8 = v3845;

    // 0x14295e6dc: shr r8, 0x20
    r8 = t4;

    // 0x14295e6e0: shr r8, cl
    r8 = t5;

    // 0x14295e6ed: mov r14, rsi
    r14 = v3832;

    // 0x14295e6f0: xor r14, rbx
    r14 = t6;

    // 0x14295e6f3: imul r14, rbx
    r14 = t7;

    // 0x14295e6f7: mov rcx, r14
    rcx = v3885;

    // 0x14295e6fa: shr rcx, 0x3c
    rcx = t8;

    // 0x14295e6fe: mov r10, r14
    r10 = v3885;

    // 0x14295e701: shr r10, 0x20
    r10 = t9;

    // 0x14295e705: shr r10, cl
    r10 = t10;

    // 0x14295e708: xor r8, r11
    r8 = t11;

    // 0x14295e70b: imul r8, r9
    r8 = t12;

    // 0x14295e70f: xor r10, r14
    r10 = t13;

    // 0x14295e712: imul r10, rbx
    r10 = t14;

    // 0x14295e716: xor r8, r10
    r8 = t15;

    // 0x14295e723: xor r11, r8
    r11 = t16;

    // 0x14295e730: mov r9, rsi
    r9 = v3832;

    // 0x14295e733: xor r9, r8
    r9 = t17;

    // 0x14295e736: imul r9, r8
    r9 = t18;

    // 0x14295e73a: mov rcx, r9
    rcx = v3963;

    // 0x14295e73d: shr rcx, 0x3c
    rcx = t19;

    // 0x14295e741: mov rbx, r9
    rbx = v3963;

    // 0x14295e744: shr rbx, 0x20
    rbx = t20;

    // 0x14295e748: shr rbx, cl
    rbx = t21;

    // 0x14295e74b: xor rbx, r9
    rbx = t22;

    // 0x14295e74e: imul rbx, r8
    rbx = t23;

    // 0x14295e752: xor rbx, r10
    rbx = t24;

    // 0x14295e75f: xor rcx, rbx
    rcx = t25;

    // 0x14295e762: mov rax, qword ptr [rbp - 8]
    rax = v2796;

    // 0x14295e785: or rcx, r11
    rcx = t26;

    // 0x14295e788: sete bl
    rbx = t27;

    // 0x14295e795: mov r11, rsi
    r11 = v3832;

    // 0x14295e798: xor r11, r8
    r11 = t28;

    // 0x14295e79b: imul r11, r8
    r11 = t29;

    // 0x14295e79f: mov rcx, r11
    rcx = v4079;

    // 0x14295e7a2: shr rcx, 0x3c
    rcx = t30;

    // 0x14295e7a6: mov r14, r11
    r14 = v4079;

    // 0x14295e7a9: shr r14, 0x20
    r14 = t31;

    // 0x14295e7ad: shr r14, cl
    r14 = t32;

    // 0x14295e7b0: xor r14, r11
    r14 = t33;

    // 0x14295e7b3: imul r14, r8
    r14 = t34;

    // 0x14295e7b9: xor r14, r10
    r14 = t35;

    // 0x14295e7cb: sete al
    rax = t36;

    // 0x14295e7d8: xor rsi, rdx
    rsi = t37;

    // 0x14295e7db: imul rsi, rdx
    rsi = t38;

    // 0x14295e7df: mov rcx, rsi
    rcx = v4161;

    // 0x14295e7e2: shr rcx, 0x3c
    rcx = t39;

    // 0x14295e7e6: mov r8, rsi
    r8 = v4161;

    // 0x14295e7e9: shr r8, 0x20
    r8 = t40;

    // 0x14295e7ed: shr r8, cl
    r8 = t41;

    // 0x14295e7f9: xor r8, rsi
    r8 = t42;

    // 0x14295e7fc: imul r8, rdx
    r8 = t43;

    // 0x14295e800: xor r8, r10
    r8 = t44;

    // 0x14295e803: sub r8, r12
    r8 = t45;

    // 0x14295e806: sub r8, r9
    r8 = v4228;

    // 0x14295e813: add rdi, r8
    rdi = t46;

    // 0x14295e820: mov rdx, r13
    rdx = v2794;

    // 0x14295e823: mov r10, r13
    r10 = v2794;

    // 0x14295e826: xor r10, r8
    r10 = v4254;

    // 0x14295e82d: mov rcx, r10
    rcx = v4267;

    // 0x14295e834: mov rsi, r10
    rsi = v4267;

    // 0x14295e848: mov rbx, r13
    rbx = v2794;

    // 0x14295e84b: xor rbx, r11
    rbx = v4296;

    // 0x14295e852: mov rcx, rbx
    rcx = v4307;

    // 0x14295e859: mov r14, rbx
    r14 = v4307;

    // 0x14295e88b: mov r10, r13
    r10 = v2794;

    // 0x14295e88e: xor r10, r8
    r10 = v4374;

    // 0x14295e895: mov rcx, r10
    rcx = v4385;

    // 0x14295e89c: mov rbx, r10
    rbx = v4385;

    // 0x14295e8c1: mov rax, qword ptr [rbp - 0x40]
    rax = v2996;

    // 0x14295e8ce: add r8, r12
    r8 = v3824;

    // 0x14295e8fa: mov r14, rdx
    r14 = v4256;

    // 0x14295e901: xor r14, r11
    r14 = v4502;

    // 0x14295e908: mov rcx, r14
    rcx = v4524;

    // 0x14295e90f: mov r15, r14
    r15 = v4524;

    // 0x14295e916: shr r15, cl
    r15 = v4539;

    // 0x14295e941: xor rdx, r11
    rdx = v4597;

    // 0x14295e948: mov rcx, rdx
    rcx = v4606;

    // 0x14295e94f: mov r15, rdx
    r15 = v4606;

    // 0x14295e96f: mov rcx, r15
    rcx = v4655;

    // 0x14295e975: sub rcx, r9
    rcx = v4675;

    // 0x14295e978: sub rcx, rdi
    rcx = v4683;

    // 0x14295e97b: sub rcx, r10
    rcx = v4691;

    // 0x14295e98b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2673;

    // 0x14295e98f: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x14295e99c: add r8, r10
    r8 = v4732;

    // 0x14295e9b7: add rcx, rdx
    rcx = v4750;

    // 0x14295e9ba: mov rbx, rcx
    rbx = v4773;

    // 0x14295e9c1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3758;

    // 0x14295e9c5: or rdx, qword ptr [rbp - 0x48]
    rdx = v4042;

    // 0x14295e9cd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3580;

    // 0x14295e9d1: or rcx, r13
    rcx = v4814;

    // 0x14295e9d4: or rcx, qword ptr [rbp - 0x58]
    rcx = v4816;

    // 0x14295e9d8: or rcx, rax
    rcx = v4823;

    // 0x14295e9db: or rcx, rdx
    rcx = v4830;

    // 0x14295e9de: or rcx, qword ptr [rbp - 0x10]
    rcx = v4837;

    // 0x14295e9ec: imul rdx, rcx
    rdx = v4851;

    // 0x14295e9fd: mov r8, rax
    r8 = v4859;

    // 0x14295ea0a: mov rdx, qword ptr [rbp - 8]
    rdx = v2796;

    // 0x14295ea11: mov rax, qword ptr [rbp - 0x28]
    rax = v2809;

    // 0x14295ea3a: sub rax, rcx
    rax = v4913;

    // 0x14295ea4e: add rdi, rcx
    rdi = v4939;

    // 0x14295ea56: add rdi, rdx
    rdi = v4947;

    // 0x14295ea62: mov r14, qword ptr [rbp - 0x30]
    r14 = v4256;

    // 0x14295ea66: mov r11, r14
    r11 = v4980;

    // 0x14295ea7a: mov rax, rdi
    rax = v5005;

    // 0x14295ea88: mov rdx, r9
    rdx = v5018;

    // 0x14295ea9a: add rdx, rcx
    rdx = v5031;

    // 0x14295ea9d: mov r10, rdx
    r10 = v5046;

    // 0x14295eaa0: add rdx, rax
    rdx = v5011;

    // 0x14295eaa3: imul r8, qword ptr [rsi + 0x150]
    r8 = v2403;

    // 0x14295eaaf: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x14295eaf7: mov rcx, rsi
    rcx = v5109;

    // 0x14295eb4e: mov rax, qword ptr [rbp - 0x30]
    rax = v4256;

    // 0x14295eb66: mov r9, rsi
    r9 = v5109;

    // 0x14295ebe7: mov r12, qword ptr [rbp - 8]
    r12 = v2796;

    // 0x14295ec22: btr rdx, 0x3f
    rdx = v5576;

    // 0x14295ec2f: mov r13, qword ptr [rbp - 0x30]
    r13 = v4256;

    // 0x14295ec33: mov rcx, r13
    rcx = v5707;

    // 0x14295ec39: mov r10, r13
    r10 = v5707;

    // 0x14295ec51: mov rax, r11
    rax = v5738;

    // 0x14295ec58: add rax, r8
    rax = v5734;

    // 0x14295ec62: mov r9, rdi
    r9 = v5759;

    // 0x14295ec69: add r9, rax
    r9 = v5751;

    // 0x14295ec75: add rbx, rbx
    rbx = v5782;

    // 0x14295ec7d: add rcx, r9
    rcx = v5797;

    // 0x14295ec80: mov rsi, rcx
    rsi = v5799;

    // 0x14295ec83: sub rcx, rbx
    rcx = v5799;

    // 0x14295ec8a: mov rbx, r13
    rbx = v5707;

    // 0x14295ecae: mov r11, rax
    r11 = v5751;

    // 0x14295ecd1: mov rax, r10
    rax = v5885;

    // 0x14295ed12: mov r9, qword ptr [rbp - 0x38]
    r9 = v2673;

    // 0x14295ed16: mov rsi, qword ptr [r9 + 8]
    rsi = v2048;

    // 0x14295ed24: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2960;

    // 0x14295ed40: mov rcx, rax
    rcx = v6067;

    // 0x14295ed4b: add rcx, rdx
    rcx = v5698;

    // 0x14295ed58: mov r10, qword ptr [rbp - 0x18]
    r10 = v4959;

    // 0x14295ed60: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4773;

    // 0x14295ed67: mov rcx, r12
    rcx = v5590;

    // 0x14295ed72: or rcx, qword ptr [rbp - 0xb0]
    rcx = v2915;

    // 0x14295ed79: sub rsi, rdi
    rsi = v6028;

    // 0x14295ed7c: mov r14, qword ptr [rbp - 0x10]
    r14 = v4192;

    // 0x14295ed80: or rcx, r14
    rcx = v6152;

    // 0x14295ed83: mov r12, qword ptr [rbp - 0x78]
    r12 = v4796;

    // 0x14295ed87: or rcx, r12
    rcx = v6161;

    // 0x14295ed8e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3431;

    // 0x14295ed95: sub r8, rdi
    r8 = v6174;

    // 0x14295ed98: add rdi, rcx
    rdi = v6170;

    // 0x14295ed9b: sub r8, rcx
    r8 = v6176;

    // 0x14295ed9e: sub rsi, rcx
    rsi = v6144;

    // 0x14295eda1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4476;

    // 0x14295eda9: add rdi, r8
    rdi = v6210;

    // 0x14295edac: sub rsi, r8
    rsi = v6200;

    // 0x14295edaf: mov r15, qword ptr [rbp - 0x88]
    r15 = v4637;

    // 0x14295edba: add rsi, rdi
    rsi = v6214;

    // 0x14295eddd: mov r9, qword ptr [rbp - 0x58]
    r9 = v3350;

    // 0x14295ee01: mov r11, r9
    r11 = v6277;

    // 0x14295ee08: add r11, rdi
    r11 = v6259;

    // 0x14295ee1b: add rsi, r9
    rsi = v6297;

    // 0x14295ee1e: add r13, r9
    r13 = v6297;

    // 0x14295ee21: add rdx, rsi
    rdx = v5698;

    // 0x14295ee24: add rsi, rax
    rsi = v6067;

    // 0x14295ee27: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3580;

    // 0x14295ee2b: imul rdx, rdi
    rdx = v6327;

    // 0x14295ee2f: add r11, rdx
    r11 = v6345;

    // 0x14295ee32: mov rax, r13
    rax = v6319;

    // 0x14295ee3b: mov rdx, r12
    rdx = v6161;

    // 0x14295ee3e: or rdx, r14
    rdx = v6152;

    // 0x14295ee45: add r11, rdx
    r11 = v6349;

    // 0x14295ee48: sub rsi, rdx
    rsi = v6367;

    // 0x14295ee4b: sub rax, rdx
    rax = v6359;

    // 0x14295ee52: add r11, rsi
    r11 = v6388;

    // 0x14295ee55: sub rax, rsi
    rax = v6404;

    // 0x14295ee5c: add rax, r11
    rax = v6416;

    // 0x14295ee5f: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x14295ee6b: mov rax, qword ptr [rbp - 0x20]
    rax = v5064;

    // 0x14295ee81: mov r9, qword ptr [rbp - 0x48]
    r9 = v4042;

    // 0x14295ee93: add rdx, rax
    rdx = v6478;

    // 0x14295eeab: add rax, qword ptr [rbp - 0x90]
    rax = v4719;

    // 0x14295eec3: add rsi, rdx
    rsi = v6512;

    // 0x14295eed8: add rax, r8
    rax = v6543;

    // 0x14295eedb: imul rax, rdi
    rax = v6545;

    // 0x14295eef4: sub r8, rdx
    r8 = v6557;

    // 0x14295ef08: sub r8, rsi
    r8 = v6579;

    // 0x14295ef1c: sub r8, rdi
    r8 = v6601;

    // 0x14295ef30: sub r8, r9
    r8 = v6623;

    // 0x14295ef44: add rax, rcx
    rax = v6553;

    // 0x14295ef47: add rax, rdx
    rax = v6667;

    // 0x14295ef4a: add rax, rsi
    rax = v6675;

    // 0x14295ef4d: add rax, rdi
    rax = v6683;

    // 0x14295ef50: add rax, r9
    rax = v6691;

    // 0x14295ef53: add rax, r10
    rax = v6699;

    // 0x14295ef6e: pop rbp
    rbp = v2057;

    // 0x140465b28: mov rsp, r12
    rsp = v6444;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6236;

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
    rax = v6436;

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
    rbx = v6457;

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

    // 0x140465b38: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t47;
    *(uint8_t*)0x7fff001fee4e = t48;
    *(uint8_t*)0x7fff001fee4d = t49;
    *(uint8_t*)0x7fff001fee4c = t50;
    *(uint8_t*)0x7fff001fee4b = t51;
    *(uint8_t*)0x7fff001fee4a = t52;
    *(uint8_t*)0x7fff001fee49 = t53;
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
    *(uint8_t*)0x7fff001fee77 = t54;
    *(uint8_t*)0x7fff001fee76 = t55;
    *(uint8_t*)0x7fff001fee75 = t56;
    *(uint8_t*)0x7fff001fee74 = t57;
    *(uint8_t*)0x7fff001fee73 = t58;
    *(uint8_t*)0x7fff001fee72 = t59;
    *(uint8_t*)0x7fff001fee71 = t60;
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
    *(uint8_t*)0x7fff001fee97 = t61;
    *(uint8_t*)0x7fff001fee96 = t62;
    *(uint8_t*)0x7fff001fee95 = t63;
    *(uint8_t*)0x7fff001fee94 = t64;
    *(uint8_t*)0x7fff001fee93 = t65;
    *(uint8_t*)0x7fff001fee92 = t66;
    *(uint8_t*)0x7fff001fee91 = t67;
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
    *(uint8_t*)0x7fff001feecf = t68;
    *(uint8_t*)0x7fff001feece = t69;
    *(uint8_t*)0x7fff001feecd = t70;
    *(uint8_t*)0x7fff001feecc = t71;
    *(uint8_t*)0x7fff001feecb = t72;
    *(uint8_t*)0x7fff001feeca = t73;
    *(uint8_t*)0x7fff001feec9 = t74;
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
    *(uint8_t*)0x7fff001fee27 = t75;
    *(uint8_t*)0x7fff001fee26 = t76;
    *(uint8_t*)0x7fff001fee25 = t77;
    *(uint8_t*)0x7fff001fee24 = t78;
    *(uint8_t*)0x7fff001fee23 = t79;
    *(uint8_t*)0x7fff001fee22 = t80;
    *(uint8_t*)0x7fff001fee21 = t81;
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
    *(uint8_t*)0x7fff001fef2f = t82;
    *(uint8_t*)0x7fff001fef2e = t83;
    *(uint8_t*)0x7fff001fef2d = t84;
    *(uint8_t*)0x7fff001fef2c = t85;
    *(uint8_t*)0x7fff001fef2b = t86;
    *(uint8_t*)0x7fff001fef2a = t87;
    *(uint8_t*)0x7fff001fef29 = t88;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t89;
    *(uint8_t*)0x7fff001fef3e = t90;
    *(uint8_t*)0x7fff001fef3d = t91;
    *(uint8_t*)0x7fff001fef3c = t92;
    *(uint8_t*)0x7fff001fef3b = t93;
    *(uint8_t*)0x7fff001fef3a = t94;
    *(uint8_t*)0x7fff001fef39 = t95;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t96;
    *(uint8_t*)0x7fff001fef46 = t97;
    *(uint8_t*)0x7fff001fef45 = t98;
    *(uint8_t*)0x7fff001fef44 = t99;
    *(uint8_t*)0x7fff001fef43 = t100;
    *(uint8_t*)0x7fff001fef42 = t101;
    *(uint8_t*)0x7fff001fef41 = t102;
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
    *(uint8_t*)0x7fff001fef67 = t103;
    *(uint8_t*)0x7fff001fef66 = t104;
    *(uint8_t*)0x7fff001fef65 = t105;
    *(uint8_t*)0x7fff001fef64 = t106;
    *(uint8_t*)0x7fff001fef63 = t107;
    *(uint8_t*)0x7fff001fef62 = t108;
    *(uint8_t*)0x7fff001fef61 = t109;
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
    *(uint8_t*)0x7fff001fef97 = t110;
    *(uint8_t*)0x7fff001fef96 = t111;
    *(uint8_t*)0x7fff001fef95 = t112;
    *(uint8_t*)0x7fff001fef94 = t113;
    *(uint8_t*)0x7fff001fef93 = t114;
    *(uint8_t*)0x7fff001fef92 = t115;
    *(uint8_t*)0x7fff001fef91 = t116;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t117;
    *(uint8_t*)0x7fff001fef9e = t118;
    *(uint8_t*)0x7fff001fef9d = t119;
    *(uint8_t*)0x7fff001fef9c = t120;
    *(uint8_t*)0x7fff001fef9b = t121;
    *(uint8_t*)0x7fff001fef9a = t122;
    *(uint8_t*)0x7fff001fef99 = t123;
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
    *(uint8_t*)0x7fff001fefb7 = t124;
    *(uint8_t*)0x7fff001fefb6 = t125;
    *(uint8_t*)0x7fff001fefb5 = t126;
    *(uint8_t*)0x7fff001fefb4 = t127;
    *(uint8_t*)0x7fff001fefb3 = t128;
    *(uint8_t*)0x7fff001fefb2 = t129;
    *(uint8_t*)0x7fff001fefb1 = t130;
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

    // 0x1404316e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd12f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd1304: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14295e341: push rbp
    *(uint8_t*)0x7fff001fee37 = t103;
    *(uint8_t*)0x7fff001fee36 = t104;
    *(uint8_t*)0x7fff001fee35 = t105;
    *(uint8_t*)0x7fff001fee34 = t106;
    *(uint8_t*)0x7fff001fee33 = t107;
    *(uint8_t*)0x7fff001fee32 = t108;
    *(uint8_t*)0x7fff001fee31 = t109;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14295e37b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x14295e37f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14295e39d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf20fdeb6aa4d3f10;

    // 0x14295e3b2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x953ccce24ea2948;

    // 0x14295e3c3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x953ccce24ea2947;

    // 0x14295e3c6: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x6d;
    *(uint8_t*)0x7fff001fee2e = 0xbc;
    *(uint8_t*)0x7fff001fee2d = 0xc;
    *(uint8_t*)0x7fff001fee2c = 0xa0;
    *(uint8_t*)0x7fff001fee2b = 0x83;
    *(uint8_t*)0x7fff001fee2a = 0x74;
    *(uint8_t*)0x7fff001fee29 = 0x6b;
    *(uint64_t*)0x7fff001fee28 = v2796;

    // 0x14295e3d2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2915;

    // 0x14295e3de: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2935;

    // 0x14295e3ec: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xe7;
    *(uint8_t*)0x7fff001fed8e = 0x4a;
    *(uint8_t*)0x7fff001fed8d = 0xea;
    *(uint8_t*)0x7fff001fed8c = 0xab;
    *(uint8_t*)0x7fff001fed8b = 0x7b;
    *(uint8_t*)0x7fff001fed8a = 0xb4;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v2960;

    // 0x14295e3ff: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdaef6a3891e452cc;

    // 0x14295e405: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2996;

    // 0x14295e52a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa2ca55da1c208348;

    // 0x14295e53a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3350;

    // 0x14295e546: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x14295e5fe: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3580;

    // 0x14295e626: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3431;

    // 0x14295e65e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x57239241c69ee357;

    // 0x14295e68f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3758;

    // 0x14295e77d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4042;

    // 0x14295e7c8: cmp r14, rcx
    *(bytes<0>*)<sym> = t131;

    // 0x14295e7f5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4192;

    // 0x14295e8e6: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4476;

    // 0x14295e8fd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4256;

    // 0x14295e931: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc3456578484726d2;

    // 0x14295e968: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xdc;
    *(uint8_t*)0x7fff001fed9e = 0xbe;
    *(uint8_t*)0x7fff001fed9d = 0xda;
    *(uint8_t*)0x7fff001fed9c = 0xeb;
    *(uint8_t*)0x7fff001fed9b = 0xe6;
    *(uint8_t*)0x7fff001fed9a = 0x13;
    *(uint8_t*)0x7fff001fed99 = 0xd6;
    *(uint64_t*)0x7fff001fed98 = v4655;

    // 0x14295e992: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xe4;
    *(uint8_t*)0x7fff001feda6 = 0x38;
    *(uint8_t*)0x7fff001feda5 = 0xb1;
    *(uint8_t*)0x7fff001feda4 = 0xe3;
    *(uint8_t*)0x7fff001feda3 = 0xda;
    *(uint8_t*)0x7fff001feda2 = 0x7c;
    *(uint8_t*)0x7fff001feda1 = 0xf4;
    *(uint64_t*)0x7fff001feda0 = v4719;

    // 0x14295e9ac: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4637;

    // 0x14295e9bd: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xfe;
    *(uint8_t*)0x7fff001fedc6 = 0xf8;
    *(uint8_t*)0x7fff001fedc5 = 0xde;
    *(uint8_t*)0x7fff001fedc4 = 0xf5;
    *(uint8_t*)0x7fff001fedc3 = 0x18;
    *(uint8_t*)0x7fff001fedc2 = 0x25;
    *(uint8_t*)0x7fff001fedc1 = 0x12;
    *(uint64_t*)0x7fff001fedc0 = v4773;

    // 0x14295e9c9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4796;

    // 0x14295ea59: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x17;
    *(uint8_t*)0x7fff001fee1e = 0xf9;
    *(uint8_t*)0x7fff001fee1d = 0x3f;
    *(uint8_t*)0x7fff001fee1c = 0x82;
    *(uint8_t*)0x7fff001fee1b = 0x5e;
    *(uint8_t*)0x7fff001fee1a = 0x77;
    *(uint8_t*)0x7fff001fee19 = 0xcf;
    *(uint64_t*)0x7fff001fee18 = v4959;

    // 0x14295ea96: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5031;

    // 0x14295eaab: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t132;
    *(uint8_t*)0x7fff001fee16 = t133;
    *(uint8_t*)0x7fff001fee15 = t134;
    *(uint8_t*)0x7fff001fee14 = t135;
    *(uint8_t*)0x7fff001fee13 = t136;
    *(uint8_t*)0x7fff001fee12 = t137;
    *(uint8_t*)0x7fff001fee11 = t138;
    *(uint64_t*)0x7fff001fee10 = v5064;

    // 0x14295eab9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xfe;
    *(uint8_t*)0x7fff001fee0e = 0xf8;
    *(uint8_t*)0x7fff001fee0d = 0xde;
    *(uint8_t*)0x7fff001fee0c = 0xf6;
    *(uint8_t*)0x7fff001fee0b = 0x58;
    *(uint8_t*)0x7fff001fee0a = 0x25;
    *(uint8_t*)0x7fff001fee09 = 0x50;
    *(uint64_t*)0x7fff001fee08 = v5081;

    // 0x14295eb11: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295eb18: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x8ba93;

    // 0x14295eb6f: cmp qword ptr [rbp - 0x68], r10
    *(bytes<0>*)<sym> = v5031;

    // 0x14295eb77: cmp rsi, r10
    *(bytes<0>*)<sym> = v5109;

    // 0x14295eb8a: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x13d63e;

    // 0x14295ebb8: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295ebee: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfff2e305;

    // 0x14295ec03: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295ec11: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295ecdb: cmp r8, r11
    *(bytes<0>*)<sym> = v5734;

    // 0x14295ece2: cmp r10, r11
    *(bytes<0>*)<sym> = v5885;

    // 0x14295ecf3: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295ed0f: cmp rsi, r9
    *(bytes<0>*)<sym> = v5901;

    // 0x14295ed5c: mov qword ptr [r8 + r10], rcx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6088;

    // 0x14295ed64: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = 0xfe;
    *(uint8_t*)0x7fff001fee46 = 0xf8;
    *(uint8_t*)0x7fff001fee45 = 0xde;
    *(uint8_t*)0x7fff001fee44 = 0xf5;
    *(uint8_t*)0x7fff001fee43 = 0x18;
    *(uint8_t*)0x7fff001fee42 = 0x25;
    *(uint8_t*)0x7fff001fee41 = 0x12;
    *(uint64_t*)0x7fff001fee40 = v6111;

    // 0x14295edbd: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6236;

    // 0x14295ee63: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6436;

    // 0x14295ee6f: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t139;
    *(uint8_t*)0x7fff001fef96 = t140;
    *(uint8_t*)0x7fff001fef95 = t141;
    *(uint8_t*)0x7fff001fef94 = t142;
    *(uint8_t*)0x7fff001fef93 = t143;
    *(uint8_t*)0x7fff001fef92 = t144;
    *(uint8_t*)0x7fff001fef91 = t145;
    *(uint64_t*)0x7fff001fef90 = v6457;

    // 0x14295eec6: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x96;
    *(uint8_t*)0x7fff001fefde = 0xb7;
    *(uint8_t*)0x7fff001fefdd = 0xce;
    *(uint8_t*)0x7fff001fefdc = 0x3a;
    *(uint8_t*)0x7fff001fefdb = 0xf5;
    *(uint8_t*)0x7fff001fefda = 0x4f;
    *(uint8_t*)0x7fff001fefd9 = 0xe7;
    *(uint64_t*)0x7fff001fefd8 = v6524;

    // 0x140465b2b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x140465b30;

    // 0x140465b38: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x140465b3c;

    // 0xb473ee7ac7c8d31f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xc5;
```
