# Devirtualized pseudocode — chain driver_14046cf7f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046cf7f` |
| seed | `0xf5d4a1204298cba4` |
| insns_emulated | `4000` |
| expected_insns | `3654` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x703509e8827576d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1929 |
| raw mem_writes | 5265 |
| stmts after lifting | 7194 |
| constant-only writes before fold | 6229 |
| constant-only writes after fold  | 6229 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 5281 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x1f3b3a7023977316
   rcx = 0xed85b6f8da58781a
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x703509e8827576d6
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2885)
    t2 = (v2887 + v2867)
    t3 = (v2903 + v2895)
    t4 = (v2922 - v4002)
    t5 = (v4012 - v3995)
    t6 = (v4022 + v4014)
    t7 = (v4032 - v3872)
    t8 = (v3995 + v4034)
    t9 = (v4050 + v4042)
   t10 = (v4081 - v4074)
   t11 = (v4091 + v4083)
   t12 = (v4074 + v4034)
   t13 = (v4512 + v4504)
   t14 = (v4597 - v4590)
   t15 = (v4607 + v4599)
   t16 = (v4590 + v4034)
   t17 = (v4625 + v4617)
   t18 = (v4004 - v4649)
   t19 = (v4664 + v4656)
   t20 = (v4649 + v4034)
   t21 = (v4686 + v4678)
   t22 = (v9513 + v9465)
   t23 = (v10068 - v10060)
   t24 = (v10505 * v10507)
   t25 = (v10507 - v10513)
   t26 = (v10509 - v10513)
   t27 = (v10529 - v10525)
   t28 = (v10513 + v10553)
   t29 = (v10515 - v10553)
   t30 = -(v10553)
   t31 = (v11805 - v11807)
   t32 = (v11817 + v11809)
   t33 = (v11849 + v11843)
   t34 = (v12506 - v12552)
   t35 = extract<63:56>(v2048)
   t36 = extract<55:48>(v2048)
   t37 = extract<47:40>(v2048)
   t38 = extract<39:32>(v2048)
   t39 = extract<31:24>(v2048)
   t40 = extract<23:16>(v2048)
   t41 = extract<15:8>(v2048)
   t42 = extract<63:56>(v2050)
   t43 = extract<55:48>(v2050)
   t44 = extract<47:40>(v2050)
   t45 = extract<39:32>(v2050)
   t46 = extract<31:24>(v2050)
   t47 = extract<23:16>(v2050)
   t48 = extract<15:8>(v2050)
   t49 = extract<63:56>(v2054)
   t50 = extract<55:48>(v2054)
   t51 = extract<47:40>(v2054)
   t52 = extract<39:32>(v2054)
   t53 = extract<31:24>(v2054)
   t54 = extract<23:16>(v2054)
   t55 = extract<15:8>(v2054)
   t56 = extract<63:56>(v2058)
   t57 = extract<55:48>(v2058)
   t58 = extract<47:40>(v2058)
   t59 = extract<39:32>(v2058)
   t60 = extract<31:24>(v2058)
   t61 = extract<23:16>(v2058)
   t62 = extract<15:8>(v2058)
   t63 = extract<63:56>(v2056)
   t64 = extract<55:48>(v2056)
   t65 = extract<47:40>(v2056)
   t66 = extract<39:32>(v2056)
   t67 = extract<31:24>(v2056)
   t68 = extract<23:16>(v2056)
   t69 = extract<15:8>(v2056)
   t70 = extract<63:56>(v2051)
   t71 = extract<55:48>(v2051)
   t72 = extract<47:40>(v2051)
   t73 = extract<39:32>(v2051)
   t74 = extract<31:24>(v2051)
   t75 = extract<23:16>(v2051)
   t76 = extract<15:8>(v2051)
   t77 = extract<63:56>(v2053)
   t78 = extract<55:48>(v2053)
   t79 = extract<47:40>(v2053)
   t80 = extract<39:32>(v2053)
   t81 = extract<31:24>(v2053)
   t82 = extract<23:16>(v2053)
   t83 = extract<15:8>(v2053)
   t84 = extract<63:56>(v2055)
   t85 = extract<55:48>(v2055)
   t86 = extract<47:40>(v2055)
   t87 = extract<39:32>(v2055)
   t88 = extract<31:24>(v2055)
   t89 = extract<23:16>(v2055)
   t90 = extract<15:8>(v2055)
   t91 = extract<63:56>(v2057)
   t92 = extract<55:48>(v2057)
   t93 = extract<47:40>(v2057)
   t94 = extract<39:32>(v2057)
   t95 = extract<31:24>(v2057)
   t96 = extract<23:16>(v2057)
   t97 = extract<15:8>(v2057)
   t98 = extract<63:56>(v2403)
   t99 = extract<55:48>(v2403)
  t100 = extract<47:40>(v2403)
  t101 = extract<39:32>(v2403)
  t102 = extract<31:24>(v2403)
  t103 = extract<23:16>(v2403)
  t104 = extract<15:8>(v2403)
  t105 = extract<63:56>(v2059)
  t106 = extract<55:48>(v2059)
  t107 = extract<47:40>(v2059)
  t108 = extract<39:32>(v2059)
  t109 = extract<31:24>(v2059)
  t110 = extract<23:16>(v2059)
  t111 = extract<15:8>(v2059)
  t112 = extract<63:56>(v2049)
  t113 = extract<55:48>(v2049)
  t114 = extract<47:40>(v2049)
  t115 = extract<39:32>(v2049)
  t116 = extract<31:24>(v2049)
  t117 = extract<23:16>(v2049)
  t118 = extract<15:8>(v2049)
  t119 = extract<63:56>(v2792)
  t120 = extract<55:48>(v2792)
  t121 = extract<47:40>(v2792)
  t122 = extract<39:32>(v2792)
  t123 = extract<31:24>(v2792)
  t124 = extract<23:16>(v2792)
  t125 = extract<15:8>(v2792)
  t126 = extract<63:56>(v2980)
  t127 = extract<55:48>(v2980)
  t128 = extract<47:40>(v2980)
  t129 = extract<39:32>(v2980)
  t130 = extract<31:24>(v2980)
  t131 = extract<23:16>(v2980)
  t132 = extract<15:8>(v2980)
  t133 = extract<63:56>(v2993)
  t134 = extract<55:48>(v2993)
  t135 = extract<47:40>(v2993)
  t136 = extract<39:32>(v2993)
  t137 = extract<31:24>(v2993)
  t138 = extract<23:16>(v2993)
  t139 = extract<15:8>(v2993)
  t140 = extract<63:56>(v3019)
  t141 = extract<55:48>(v3019)
  t142 = extract<47:40>(v3019)
  t143 = extract<39:32>(v3019)
  t144 = extract<31:24>(v3019)
  t145 = extract<23:16>(v3019)
  t146 = extract<15:8>(v3019)
  t147 = extract<63:56>(v3058)
  t148 = extract<55:48>(v3058)
  t149 = extract<47:40>(v3058)
  t150 = extract<39:32>(v3058)
  t151 = extract<31:24>(v3058)
  t152 = extract<23:16>(v3058)
  t153 = extract<15:8>(v3058)
  t154 = extract<63:56>(v3071)
  t155 = extract<55:48>(v3071)
  t156 = extract<47:40>(v3071)
  t157 = extract<39:32>(v3071)
  t158 = extract<31:24>(v3071)
  t159 = extract<23:16>(v3071)
  t160 = extract<15:8>(v3071)
  t161 = extract<63:56>(v3097)
  t162 = extract<55:48>(v3097)
  t163 = extract<47:40>(v3097)
  t164 = extract<39:32>(v3097)
  t165 = extract<31:24>(v3097)
  t166 = extract<23:16>(v3097)
  t167 = extract<15:8>(v3097)
  t168 = extract<63:56>(v3110)
  t169 = extract<55:48>(v3110)
  t170 = extract<47:40>(v3110)
  t171 = extract<39:32>(v3110)
  t172 = extract<31:24>(v3110)
  t173 = extract<23:16>(v3110)
  t174 = extract<15:8>(v3110)
  t175 = extract<63:56>(v9515)
  t176 = extract<55:48>(v9515)
  t177 = extract<47:40>(v9515)
  t178 = extract<39:32>(v9515)
  t179 = extract<31:24>(v9515)
  t180 = extract<23:16>(v9515)
  t181 = extract<15:8>(v9515)
  t182 = extract<63:56>(v10673)
  t183 = extract<55:48>(v10673)
  t184 = extract<47:40>(v10673)
  t185 = extract<39:32>(v10673)
  t186 = extract<31:24>(v10673)
  t187 = extract<23:16>(v10673)
  t188 = extract<15:8>(v10673)
  t189 = extract<63:56>(v11857)
  t190 = extract<55:48>(v11857)
  t191 = extract<47:40>(v11857)
  t192 = extract<39:32>(v11857)
  t193 = extract<31:24>(v11857)
  t194 = extract<23:16>(v11857)
  t195 = extract<15:8>(v11857)
  t196 = extract<63:56>(v13400)
  t197 = extract<55:48>(v13400)
  t198 = extract<47:40>(v13400)
  t199 = extract<39:32>(v13400)
  t200 = extract<31:24>(v13400)
  t201 = extract<23:16>(v13400)
  t202 = extract<15:8>(v13400)
  t203 = extract<63:56>(v13398)
  t204 = extract<55:48>(v13398)
  t205 = extract<47:40>(v13398)
  t206 = extract<39:32>(v13398)
  t207 = extract<31:24>(v13398)
  t208 = extract<23:16>(v13398)
  t209 = extract<15:8>(v13398)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bd03c2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b2fdfa: mov rbp, rsp
    rbp = v2770;

    // 0x142b2fe04: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142b2fe13: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142b2fe4b: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x142b2fe6b: sub rcx, rdi
    rcx = t1;

    // 0x142b2fe6e: add rcx, rax
    rcx = t2;

    // 0x142b2fe7b: add rax, rcx
    rax = t3;

    // 0x142b2fe92: mov rcx, r13
    rcx = v2922;

    // 0x142b2feac: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142b2feb7: imul rax, rsi
    rax = v2905;

    // 0x142b2febb: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142b2fec4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142b2fedc: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142b2fee8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142b2fef7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142b2ff06: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142b2ff15: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142b2ff33: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142b2ff42: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142b2ff84: mov r9, rsi
    r9 = v3162;

    // 0x142b2ff87: xor r9, rdi
    r9 = v3164;

    // 0x142b2ff8e: mov rcx, r9
    rcx = v3175;

    // 0x142b2ff95: mov rax, r9
    rax = v3175;

    // 0x142b2ffac: mov r10, rsi
    r10 = v3162;

    // 0x142b2ffaf: xor r10, r9
    r10 = v3211;

    // 0x142b2ffb6: mov rcx, r10
    rcx = v3222;

    // 0x142b2ffbd: mov rbx, r10
    rbx = v3222;

    // 0x142b2ffdf: mov r9, rsi
    r9 = v3162;

    // 0x142b2ffe2: xor r9, rdi
    r9 = v3273;

    // 0x142b2ffe9: mov rcx, r9
    rcx = v3284;

    // 0x142b2fff0: mov r10, r9
    r10 = v3284;

    // 0x142b30015: mov r14, rbx
    r14 = v3262;

    // 0x142b3004b: mov rdi, rsi
    rdi = v3162;

    // 0x142b3004e: xor rdi, rax
    rdi = v3414;

    // 0x142b30055: mov rcx, rdi
    rcx = v3425;

    // 0x142b3005c: mov r9, rdi
    r9 = v3425;

    // 0x142b3009c: mov r9, rsi
    r9 = v3162;

    // 0x142b3009f: xor r9, rax
    r9 = v3510;

    // 0x142b300a6: mov rcx, r9
    rcx = v3521;

    // 0x142b300ad: mov rdi, r9
    rdi = v3521;

    // 0x142b300c8: mov r9, rsi
    r9 = v3162;

    // 0x142b300cb: xor r9, rax
    r9 = v3561;

    // 0x142b300d2: mov rcx, r9
    rcx = v3572;

    // 0x142b300d9: mov r14, r9
    r14 = v3572;

    // 0x142b3010e: mov r9, rsi
    r9 = v3162;

    // 0x142b30118: xor r9, rdi
    r9 = v3647;

    // 0x142b3011f: mov rcx, r9
    rcx = v3669;

    // 0x142b30126: mov r10, r9
    r10 = v3669;

    // 0x142b30166: xor rsi, rdi
    rsi = v3760;

    // 0x142b3016d: mov rcx, rsi
    rcx = v3769;

    // 0x142b30174: mov r10, rsi
    r10 = v3769;

    // 0x142b301b1: or rax, rdi
    rax = v3846;

    // 0x142b301b4: mov r9, rdi
    r9 = v3839;

    // 0x142b301b7: imul rax, r11
    rax = v2955;

    // 0x142b301e9: mov r14, qword ptr [rbp - 0x28]
    r14 = v2805;

    // 0x142b301f0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2926;

    // 0x142b30214: mov r10, r9
    r10 = v3866;

    // 0x142b3021f: add rdi, r8
    rdi = v3960;

    // 0x142b3022f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3097;

    // 0x142b30236: sub r13, rdx
    r13 = t4;

    // 0x142b30239: mov rsi, r13
    rsi = v4004;

    // 0x142b3023c: sub rsi, rax
    rsi = t5;

    // 0x142b30249: add r8, rsi
    r8 = t6;

    // 0x142b3024c: mov rsi, rdx
    rsi = v4002;

    // 0x142b3024f: sub rsi, rbx
    rsi = t7;

    // 0x142b30252: add rax, rsi
    rax = t8;

    // 0x142b3025f: add r9, rax
    r9 = t9;

    // 0x142b30266: add r9, r8
    r9 = v4052;

    // 0x142b30276: mov r10, r13
    r10 = v4004;

    // 0x142b30279: sub r10, r8
    r10 = t10;

    // 0x142b30286: add rdx, r10
    rdx = t11;

    // 0x142b30289: mov r10, qword ptr [rbp - 0x90]
    r10 = v2850;

    // 0x142b30290: imul rcx, r10
    rcx = v3911;

    // 0x142b3029f: imul rdi, r10
    rdi = v3985;

    // 0x142b302a9: imul r9, r10
    r9 = v4064;

    // 0x142b302d3: mov r11, rax
    r11 = v4134;

    // 0x142b302d6: xor r11, r9
    r11 = v4179;

    // 0x142b302dd: mov rcx, r11
    rcx = v4190;

    // 0x142b302e4: mov r10, r11
    r10 = v4190;

    // 0x142b302f8: mov r15, rax
    r15 = v4134;

    // 0x142b302fb: xor r15, r14
    r15 = v4219;

    // 0x142b30302: mov rcx, r15
    rcx = v4230;

    // 0x142b30309: mov rdi, r15
    rdi = v4230;

    // 0x142b3033b: mov r11, rax
    r11 = v4134;

    // 0x142b3033e: xor r11, r10
    r11 = v4297;

    // 0x142b30345: mov rcx, r11
    rcx = v4308;

    // 0x142b3034c: mov r14, r11
    r14 = v4308;

    // 0x142b30377: mov r14, rax
    r14 = v4134;

    // 0x142b30381: xor r14, r11
    r14 = v4364;

    // 0x142b30388: mov rcx, r14
    rcx = v4386;

    // 0x142b3038f: mov r15, r14
    r15 = v4386;

    // 0x142b303d1: add r8, rsi
    r8 = t12;

    // 0x142b303de: add rcx, r8
    rcx = t13;

    // 0x142b303fe: or rdi, qword ptr [rbp - 0x38]
    rdi = v3866;

    // 0x142b30406: add rcx, rdx
    rcx = v4514;

    // 0x142b30413: mov r10, qword ptr [rbp - 0x28]
    r10 = v2805;

    // 0x142b3041a: mov rax, r13
    rax = v4004;

    // 0x142b3041d: sub rax, r8
    rax = t14;

    // 0x142b3042a: add r9, rax
    r9 = t15;

    // 0x142b3042d: add r8, rsi
    r8 = t16;

    // 0x142b3043a: add rax, r8
    rax = t17;

    // 0x142b30441: add rax, r9
    rax = v4627;

    // 0x142b30451: sub r13, r8
    r13 = t18;

    // 0x142b3045e: add r9, r13
    r9 = t19;

    // 0x142b30465: add r8, rsi
    r8 = t20;

    // 0x142b30472: add rdx, r8
    rdx = t21;

    // 0x142b30475: add rdx, r9
    rdx = v4688;

    // 0x142b3048c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2926;

    // 0x142b304a4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2850;

    // 0x142b304ab: imul rcx, rdi
    rcx = v4578;

    // 0x142b304ba: imul rax, rdi
    rax = v4639;

    // 0x142b304c2: imul rdx, rdi
    rdx = v4696;

    // 0x142b304d4: mov rdi, rcx
    rdi = v4763;

    // 0x142b304de: mov rdx, rax
    rdx = v4769;

    // 0x142b304e3: mov r9, rax
    r9 = v4769;

    // 0x142b30508: mov r10, rdi
    r10 = v4793;

    // 0x142b3050f: mov rdi, r9
    rdi = v4816;

    // 0x142b30522: mov r11, r8
    r11 = v4848;

    // 0x142b30558: mov r14, r10
    r14 = v4977;

    // 0x142b30578: mov r8, rdi
    r8 = v5016;

    // 0x142b3058a: mov r9, rsi
    r9 = v4775;

    // 0x142b30623: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3149;

    // 0x142b30640: mov rax, qword ptr [rbp - 0xc8]
    rax = v3162;

    // 0x142b306b5: mov rax, qword ptr [rbp - 0x48]
    rax = v5155;

    // 0x142b3074a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4775;

    // 0x142b30777: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5016;

    // 0x142b30811: mov r9, rax
    r9 = v6100;

    // 0x142b3081b: mov rcx, r9
    rcx = v6150;

    // 0x142b30822: mov r8, r9
    r8 = v6150;

    // 0x142b30829: shr r8, cl
    r8 = v6165;

    // 0x142b30840: mov r9, rax
    r9 = v6100;

    // 0x142b3084a: mov rcx, r9
    rcx = v6208;

    // 0x142b30851: mov rsi, r9
    rsi = v6208;

    // 0x142b3087c: mov r9, rax
    r9 = v6100;

    // 0x142b30886: mov rcx, r9
    rcx = v6275;

    // 0x142b3088d: mov r10, r9
    r10 = v6275;

    // 0x142b308bf: mov rcx, rax
    rcx = v6340;

    // 0x142b308c6: mov r10, rax
    r10 = v6340;

    // 0x142b3091d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3481;

    // 0x142b30934: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4107;

    // 0x142b30949: mov rdx, rcx
    rdx = v6507;

    // 0x142b3094c: mov rsi, rcx
    rsi = v6507;

    // 0x142b3094f: xor rdx, rax
    rdx = v6509;

    // 0x142b30956: mov rcx, rdx
    rcx = v6522;

    // 0x142b3095d: mov rdi, rdx
    rdi = v6522;

    // 0x142b30978: mov rdx, rsi
    rdx = v6513;

    // 0x142b3097b: xor rdx, rax
    rdx = v6562;

    // 0x142b30982: mov rcx, rdx
    rcx = v6573;

    // 0x142b30989: mov r8, rdx
    r8 = v6573;

    // 0x142b30990: shr r8, cl
    r8 = v6588;

    // 0x142b309b4: mov r8, rsi
    r8 = v6513;

    // 0x142b309b7: mov r9, rsi
    r9 = v6513;

    // 0x142b309c1: xor r8, rdx
    r8 = v6629;

    // 0x142b309c8: mov rcx, r8
    rcx = v6653;

    // 0x142b309cf: mov rax, r8
    rax = v6653;

    // 0x142b309ed: mov r8, r9
    r8 = v6633;

    // 0x142b309f0: xor r8, rsi
    r8 = v6700;

    // 0x142b309f7: mov rcx, r8
    rcx = v6711;

    // 0x142b309fe: mov r9, r8
    r9 = v6711;

    // 0x142b30a36: mov rax, r11
    rax = v6505;

    // 0x142b30a60: mov rdi, rax
    rdi = v6796;

    // 0x142b30acd: mov rax, qword ptr [rbp - 0x48]
    rax = v5155;

    // 0x142b30b70: mov rax, rdx
    rax = v7284;

    // 0x142b30b7a: mov rcx, rax
    rcx = v7302;

    // 0x142b30b81: mov rdi, rax
    rdi = v7302;

    // 0x142b30b98: mov r9, rdx
    r9 = v7284;

    // 0x142b30ba2: mov rcx, r9
    rcx = v7349;

    // 0x142b30ba9: mov rax, r9
    rax = v7349;

    // 0x142b30bb0: shr rax, cl
    rax = v7364;

    // 0x142b30bcb: mov r8, rdx
    r8 = v7284;

    // 0x142b30bd5: mov rcx, r8
    rcx = v7411;

    // 0x142b30bdc: mov r9, r8
    r9 = v7411;

    // 0x142b30c1e: mov rcx, rdx
    rcx = v7492;

    // 0x142b30c25: mov r8, rdx
    r8 = v7492;

    // 0x142b30c6a: mov rax, rcx
    rax = v7609;

    // 0x142b30c6d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4736;

    // 0x142b30c75: sub rax, r15
    rax = v7615;

    // 0x142b30c78: sub rdx, r15
    rdx = v7613;

    // 0x142b30c7b: mov rsi, rdx
    rsi = v7627;

    // 0x142b30c7e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3874;

    // 0x142b30c85: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4706;

    // 0x142b30c8f: add rdx, r15
    rdx = v7641;

    // 0x142b30c92: mov r9, qword ptr [rbp - 0x20]
    r9 = v6778;

    // 0x142b30c9a: sub rsi, rax
    rsi = v7635;

    // 0x142b30c9d: add rdx, rax
    rdx = v7649;

    // 0x142b30cad: mov r11, qword ptr [rbp - 0x38]
    r11 = v3866;

    // 0x142b30cb5: add r15, rsi
    r15 = v7681;

    // 0x142b30cc2: mov r10, qword ptr [rbp - 0x28]
    r10 = v2805;

    // 0x142b30cc9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2926;

    // 0x142b30ccd: mov rdi, rbx
    rdi = v7714;

    // 0x142b30ce0: mov r14, qword ptr [rbp - 0x138]
    r14 = v6461;

    // 0x142b30ce7: mov rdi, r14
    rdi = v7736;

    // 0x142b30cee: mov r8, rcx
    r8 = v7609;

    // 0x142b30cf5: sub r8, rdi
    r8 = v7746;

    // 0x142b30cf8: sub rsi, rdi
    rsi = v7728;

    // 0x142b30cfe: add rax, rdi
    rax = v7766;

    // 0x142b30d05: mov rdx, r9
    rdx = v7657;

    // 0x142b30d08: sub rsi, r8
    rsi = v7758;

    // 0x142b30d0b: add rax, r8
    rax = v7774;

    // 0x142b30d1f: add r9, rsi
    r9 = v7806;

    // 0x142b30d22: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5016;

    // 0x142b30d35: mov r8, rsi
    r8 = v7847;

    // 0x142b30d41: mov r13, qword ptr [rbp - 0x90]
    r13 = v2850;

    // 0x142b30d48: imul r15, r13
    r15 = v7695;

    // 0x142b30d4c: imul r9, r13
    r9 = v7818;

    // 0x142b30d7e: mov rax, rbx
    rax = v7714;

    // 0x142b30d9c: sub rcx, r14
    rcx = v7973;

    // 0x142b30d9f: sub r8, r14
    r8 = v7953;

    // 0x142b30da2: add rdi, r14
    rdi = v7961;

    // 0x142b30da9: sub r8, rcx
    r8 = v7985;

    // 0x142b30dac: add rdi, rcx
    rdi = v7993;

    // 0x142b30dc0: add rax, r8
    rax = v8023;

    // 0x142b30dda: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3045;

    // 0x142b30de1: mov r11, rbx
    r11 = v8054;

    // 0x142b30de4: xor r11, r8
    r11 = v8052;

    // 0x142b30deb: mov rcx, r11
    rcx = v8065;

    // 0x142b30df2: mov rdi, r11
    rdi = v8065;

    // 0x142b30e21: mov r8, rbx
    r8 = v8054;

    // 0x142b30e24: mov r12, rbx
    r12 = v8054;

    // 0x142b30e27: xor r8, rsi
    r8 = v8123;

    // 0x142b30e2e: mov rcx, r8
    rcx = v8136;

    // 0x142b30e35: mov r11, r8
    r11 = v8136;

    // 0x142b30e53: mov r14, r12
    r14 = v8127;

    // 0x142b30e56: xor r14, rbx
    r14 = v8183;

    // 0x142b30e5d: mov rcx, r14
    rcx = v8194;

    // 0x142b30e64: mov r8, r14
    r8 = v8194;

    // 0x142b30e8f: mov rbx, r12
    rbx = v8127;

    // 0x142b30e92: xor rbx, rdi
    rbx = v8251;

    // 0x142b30e99: mov rcx, rbx
    rcx = v8262;

    // 0x142b30ea0: mov r14, rbx
    r14 = v8262;

    // 0x142b30ece: imul rax, r13
    rax = v8035;

    // 0x142b30ee4: mov r8, r12
    r8 = v8127;

    // 0x142b30ee7: xor r8, rdi
    r8 = v8347;

    // 0x142b30eee: mov rcx, r8
    rcx = v8358;

    // 0x142b30ef5: mov r14, r8
    r14 = v8358;

    // 0x142b30f23: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7914;

    // 0x142b30f32: mov r8, rdi
    r8 = v8439;

    // 0x142b30f3f: mov rdi, r12
    rdi = v8424;

    // 0x142b30f42: xor rdi, rdx
    rdi = v8443;

    // 0x142b30f49: mov rcx, rdi
    rcx = v8454;

    // 0x142b30f50: mov r9, rdi
    r9 = v8454;

    // 0x142b30f5e: mov r10, r8
    r10 = v8441;

    // 0x142b30f7c: mov rdi, r12
    rdi = v8424;

    // 0x142b30f7f: xor rdi, rdx
    rdi = v8525;

    // 0x142b30f86: mov rcx, rdi
    rcx = v8536;

    // 0x142b30f8d: mov rax, rdi
    rax = v8536;

    // 0x142b30fab: mov rdi, r12
    rdi = v8424;

    // 0x142b30fae: xor rdi, rdx
    rdi = v8583;

    // 0x142b30fb5: mov rcx, rdi
    rcx = v8594;

    // 0x142b30fbc: mov r8, rdi
    r8 = v8594;

    // 0x142b30fc3: shr r8, cl
    r8 = v8609;

    // 0x142b30ffe: sub r10, rsi
    r10 = v8672;

    // 0x142b31008: imul r10, rdx
    r10 = v8674;

    // 0x142b3101c: mov rdi, r12
    rdi = v8424;

    // 0x142b3101f: xor rdi, rdx
    rdi = v8708;

    // 0x142b31026: mov rcx, rdi
    rcx = v8719;

    // 0x142b3102d: mov r8, rdi
    r8 = v8719;

    // 0x142b31056: mov r11, rdx
    r11 = v8790;

    // 0x142b31063: mov rdi, r12
    rdi = v8424;

    // 0x142b31066: xor rdi, rdx
    rdi = v8794;

    // 0x142b3106d: mov rcx, rdi
    rcx = v8805;

    // 0x142b31074: mov r8, rdi
    r8 = v8805;

    // 0x142b31092: add r10, rsi
    r10 = v8695;

    // 0x142b310a9: add rax, r10
    rax = v8872;

    // 0x142b310c4: imul r10, rcx
    r10 = v8912;

    // 0x142b310d2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3162;

    // 0x142b310d9: mov rsi, r8
    rsi = v8946;

    // 0x142b310dc: xor rsi, rdx
    rsi = v8944;

    // 0x142b310e3: mov rcx, rsi
    rcx = v8957;

    // 0x142b310ea: mov rdi, rsi
    rdi = v8957;

    // 0x142b3110f: mov rdx, rdi
    rdx = v9015;

    // 0x142b3111d: mov r9, qword ptr [rbp - 0x98]
    r9 = v4554;

    // 0x142b31135: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6778;

    // 0x142b31142: sub rdx, rbx
    rdx = v9082;

    // 0x142b3115c: mov r14, rcx
    r14 = v9067;

    // 0x142b31163: sub rdx, rsi
    rdx = v9090;

    // 0x142b31177: sub rdx, r15
    rdx = v9143;

    // 0x142b31184: xor r8, rdi
    r8 = v9173;

    // 0x142b3118b: mov rcx, r8
    rcx = v9182;

    // 0x142b31192: mov r11, r8
    r11 = v9182;

    // 0x142b311cc: mov rdx, r11
    rdx = v9232;

    // 0x142b311d5: sub rdx, rbx
    rdx = v9284;

    // 0x142b311d8: sub rdx, rsi
    rdx = v9292;

    // 0x142b311db: sub rdx, r15
    rdx = v9300;

    // 0x142b311de: sub rdx, rcx
    rdx = v9308;

    // 0x142b311f8: add rax, rbx
    rax = v9342;

    // 0x142b311fb: add rax, rsi
    rax = v9350;

    // 0x142b311fe: add rax, r15
    rax = v9358;

    // 0x142b31201: add rax, rcx
    rax = v9366;

    // 0x142b31211: mov rax, qword ptr [rbp - 0x38]
    rax = v3866;

    // 0x142b31220: add rcx, rdi
    rcx = v9384;

    // 0x142b31230: mov r10, qword ptr [rbp - 0x158]
    r10 = v5652;

    // 0x142b3125e: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x142b3126d: or rcx, qword ptr [rbp - 0x58]
    rcx = v8836;

    // 0x142b31275: mov r13, qword ptr [rbp - 0x70]
    r13 = v2980;

    // 0x142b31279: add r13, r14
    r13 = t22;

    // 0x142b31284: add r10, r13
    r10 = v9471;

    // 0x142b312ac: mov r11, r12
    r11 = v8424;

    // 0x142b312b3: mov rsi, r12
    rsi = v8424;

    // 0x142b312fa: mov r8, r12
    r8 = v8424;

    // 0x142b31362: mov r8, qword ptr [rbp - 0x148]
    r8 = v7141;

    // 0x142b31374: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3149;

    // 0x142b31390: sub r14, r13
    r14 = v9465;

    // 0x142b31396: mov r12, qword ptr [rbp - 0x50]
    r12 = v8922;

    // 0x142b3139a: mov rcx, r12
    rcx = v9966;

    // 0x142b3139d: imul rcx, rdx
    rcx = v9958;

    // 0x142b313af: add rsi, r14
    rsi = v9950;

    // 0x142b313b5: mov r9, qword ptr [rbp - 0x48]
    r9 = v9048;

    // 0x142b313bd: lea rdi, [rcx + rsi]
    rdi = v9970;

    // 0x142b313c7: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6513;

    // 0x142b313d5: add rdi, r14
    rdi = v9950;

    // 0x142b313de: mov rax, rdi
    rax = v10050;

    // 0x142b313e1: add rcx, r13
    rcx = v9970;

    // 0x142b313e4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9515;

    // 0x142b313e8: sub rdi, rcx
    rdi = t23;

    // 0x142b313eb: mov rcx, r8
    rcx = v10042;

    // 0x142b313ee: sub rcx, rsi
    rcx = v10078;

    // 0x142b313f1: sub rax, rsi
    rax = v10058;

    // 0x142b313f4: sub rdi, rsi
    rdi = v10070;

    // 0x142b313f7: mov r15, qword ptr [rbp - 0x20]
    r15 = v9067;

    // 0x142b313ff: add r10, rcx
    r10 = v10004;

    // 0x142b31402: sub rdx, rcx
    rdx = v10012;

    // 0x142b31405: sub rax, rcx
    rax = v10088;

    // 0x142b31408: sub rdi, rcx
    rdi = v10096;

    // 0x142b3140b: mov r13, qword ptr [rbp - 0x18]
    r13 = v9112;

    // 0x142b31413: add r10, rdx
    r10 = v10110;

    // 0x142b31416: sub rax, rdx
    rax = v10126;

    // 0x142b31419: sub rdi, rdx
    rdi = v10134;

    // 0x142b3141c: mov r14, qword ptr [rbp - 0x30]
    r14 = v9252;

    // 0x142b31424: add r10, rax
    r10 = v10148;

    // 0x142b31427: sub rdi, rax
    rdi = v10164;

    // 0x142b3142a: mov r11, qword ptr [rbp - 0x38]
    r11 = v9394;

    // 0x142b31432: add rdi, r10
    rdi = v10178;

    // 0x142b31435: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2673;

    // 0x142b3143c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9416;

    // 0x142b31447: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5925;

    // 0x142b31473: mov rax, rdx
    rax = v10269;

    // 0x142b3147a: add rax, qword ptr [rbp - 0x1a0]
    rax = v2993;

    // 0x142b31496: mov r8, rax
    r8 = v10284;

    // 0x142b3149e: add rsi, r8
    rsi = v10311;

    // 0x142b314a1: sub rcx, r8
    rcx = v10305;

    // 0x142b314a4: mov rdi, r12
    rdi = v9966;

    // 0x142b314ab: add r8, rdi
    r8 = v10333;

    // 0x142b314ae: sub rax, r8
    rax = v10284;

    // 0x142b314b1: mov rdx, rax
    rdx = v10345;

    // 0x142b314b4: mov r10, r9
    r10 = v9996;

    // 0x142b314bb: sub rcx, rdi
    rcx = v10323;

    // 0x142b314be: sub rcx, rdx
    rcx = v10361;

    // 0x142b314c1: add r8, rdx
    r8 = v10357;

    // 0x142b314cb: sub rax, rdx
    rax = v10345;

    // 0x142b314ce: sub rax, r8
    rax = v10397;

    // 0x142b314d1: add rdi, rsi
    rdi = v10315;

    // 0x142b314d4: add rdi, rdx
    rdi = v10357;

    // 0x142b314d7: sub rcx, r8
    rcx = v10369;

    // 0x142b314da: add rdi, r8
    rdi = v10393;

    // 0x142b314dd: mov r8, r13
    r8 = v10142;

    // 0x142b314e4: sub rax, rcx
    rax = v10405;

    // 0x142b314e7: add rdi, rcx
    rdi = v10447;

    // 0x142b314ea: mov rcx, r14
    rcx = v10172;

    // 0x142b314ed: mov r15, r14
    r15 = v10172;

    // 0x142b314f0: mov r14, r11
    r14 = v10194;

    // 0x142b314f3: or rcx, r11
    rcx = v10194;

    // 0x142b314fa: mov r13, rcx
    r13 = v10473;

    // 0x142b314fd: add rdi, rax
    rdi = v10480;

    // 0x142b3150e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3097;

    // 0x142b31515: imul rcx, rdx
    rcx = t24;

    // 0x142b31519: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3006;

    // 0x142b31520: sub rdx, r9
    rdx = t25;

    // 0x142b31523: mov rax, r12
    rax = v9966;

    // 0x142b31526: imul rax, rdx
    rax = v10515;

    // 0x142b3152a: sub rcx, r9
    rcx = t26;

    // 0x142b3152d: sub rcx, rax
    rcx = t27;

    // 0x142b31530: mov rsi, rcx
    rsi = v10537;

    // 0x142b31537: mov r12, r10
    r12 = v10355;

    // 0x142b3153a: add rax, rsi
    rax = v10525;

    // 0x142b3153d: add r9, rax
    r9 = t28;

    // 0x142b31540: sub rdx, rax
    rdx = t29;

    // 0x142b31543: neg rax
    rax = t30;

    // 0x142b31546: mov rdi, rax
    rdi = v10577;

    // 0x142b31549: mov r11, qword ptr [rbp - 0x20]
    r11 = v9067;

    // 0x142b31551: sub rdx, rdi
    rdx = v10569;

    // 0x142b3155c: add rdi, rsi
    rdi = v10547;

    // 0x142b3155f: sub rcx, rdi
    rcx = v10537;

    // 0x142b31562: sub rcx, rdx
    rcx = v10615;

    // 0x142b31565: add r9, r8
    r9 = v10561;

    // 0x142b31568: sub rax, r8
    rax = v10577;

    // 0x142b3156f: add r9, rcx
    r9 = v10631;

    // 0x142b31572: sub rax, rcx
    rax = v10639;

    // 0x142b31579: mov r15, r14
    r15 = v10471;

    // 0x142b3157c: add rax, r9
    rax = v10651;

    // 0x142b3157f: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4977;

    // 0x142b3158a: mov r8, qword ptr [rbp - 0x170]
    r8 = v4848;

    // 0x142b31591: or r8, rcx
    r8 = v10683;

    // 0x142b31594: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4763;

    // 0x142b3159b: mov rcx, rdi
    rcx = v10699;

    // 0x142b315a2: mov r9, qword ptr [rbp - 0x190]
    r9 = v4769;

    // 0x142b315c3: mov r10, qword ptr [rbp - 0x180]
    r10 = v4877;

    // 0x142b3160b: mov rsi, r8
    rsi = v10692;

    // 0x142b3161f: or rsi, rdx
    rsi = v10880;

    // 0x142b31622: mov rcx, r12
    rcx = v10551;

    // 0x142b31625: mov r10, r12
    r10 = v10551;

    // 0x142b31628: or rcx, r11
    rcx = v10587;

    // 0x142b3162b: mov r14, r11
    r14 = v10587;

    // 0x142b3162e: mov r12, qword ptr [rbp - 0x60]
    r12 = v8682;

    // 0x142b31632: or r12, r15
    r12 = v10907;

    // 0x142b31635: or r12, rcx
    r12 = v10909;

    // 0x142b3165d: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3019;

    // 0x142b31664: sub rcx, rsi
    rcx = v10977;

    // 0x142b3166b: or rax, r13
    rax = v10484;

    // 0x142b31672: add rax, rsi
    rax = v10887;

    // 0x142b31683: mov rax, rdi
    rax = v10699;

    // 0x142b3168a: add rax, qword ptr [rbp - 0x1c0]
    rax = v2792;

    // 0x142b316a6: mov r11, qword ptr [rbp - 0x10]
    r11 = v9495;

    // 0x142b316aa: mov rdi, r11
    rdi = v11061;

    // 0x142b316b1: add rdx, rdi
    rdx = v11065;

    // 0x142b316b4: sub rcx, rdi
    rcx = v11057;

    // 0x142b316b7: mov r8, qword ptr [rbp - 0x50]
    r8 = v8922;

    // 0x142b316bf: add rdi, r8
    rdi = v11087;

    // 0x142b316c2: sub rax, rdi
    rax = v11036;

    // 0x142b316c5: mov r9, rax
    r9 = v11099;

    // 0x142b316cc: sub rcx, r8
    rcx = v11077;

    // 0x142b316cf: sub rcx, r9
    rcx = v11113;

    // 0x142b316d2: add rdi, r9
    rdi = v11109;

    // 0x142b316dc: sub rax, r9
    rax = v11099;

    // 0x142b316df: sub rax, rdi
    rax = v11149;

    // 0x142b316e2: add r8, rdx
    r8 = v11069;

    // 0x142b316e5: add r8, r9
    r8 = v11109;

    // 0x142b316e8: sub rcx, rdi
    rcx = v11121;

    // 0x142b316eb: add r8, rdi
    r8 = v11145;

    // 0x142b316f3: sub rax, rcx
    rax = v11157;

    // 0x142b316f6: add r8, rcx
    r8 = v11197;

    // 0x142b316fd: add r8, rax
    r8 = v11217;

    // 0x142b31707: mov rax, qword ptr [rbp - 0x198]
    rax = v5588;

    // 0x142b31711: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4107;

    // 0x142b3171f: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v4134;

    // 0x142b31726: or r8, r10
    r8 = v11258;

    // 0x142b31729: sub r10, rax
    r10 = v11258;

    // 0x142b31736: mov r9, r10
    r9 = v11267;

    // 0x142b31752: mov rax, qword ptr [rbp - 0x118]
    rax = v3045;

    // 0x142b31759: add rax, r9
    rax = v11279;

    // 0x142b31760: add r10, rax
    r10 = v11310;

    // 0x142b31763: sub rsi, rax
    rsi = v11290;

    // 0x142b31766: sub r9, rax
    r9 = v11279;

    // 0x142b31777: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x142b317b8: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3162;

    // 0x142b317bf: mov rdx, rdi
    rdx = v11410;

    // 0x142b317c2: xor rdx, rcx
    rdx = v11408;

    // 0x142b317c9: mov rcx, rdx
    rcx = v11421;

    // 0x142b317d0: mov rbx, rdx
    rbx = v11421;

    // 0x142b317da: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4107;

    // 0x142b317ef: xor rdi, rax
    rdi = v11456;

    // 0x142b317f6: mov rcx, rdi
    rcx = v11465;

    // 0x142b317fd: mov rax, rdi
    rax = v11465;

    // 0x142b31847: add r14, r9
    r14 = v11330;

    // 0x142b3184e: add r13, r9
    r13 = v11330;

    // 0x142b31851: add r8, r9
    r8 = v11330;

    // 0x142b31854: add r15, r9
    r15 = v11330;

    // 0x142b31857: add rcx, r9
    rcx = v11538;

    // 0x142b3185a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8922;

    // 0x142b31862: add r10, rsi
    r10 = v11588;

    // 0x142b31865: sub r14, rsi
    r14 = v11542;

    // 0x142b31868: sub r13, rsi
    r13 = v11554;

    // 0x142b3186b: sub r8, rsi
    r8 = v11562;

    // 0x142b3186e: sub r15, rsi
    r15 = v11570;

    // 0x142b31871: sub rcx, rsi
    rcx = v11578;

    // 0x142b31879: add r10, r14
    r10 = v11640;

    // 0x142b3187c: sub r13, r14
    r13 = v11608;

    // 0x142b3187f: sub r8, r14
    r8 = v11616;

    // 0x142b31882: sub r15, r14
    r15 = v11624;

    // 0x142b31885: sub rcx, r14
    rcx = v11632;

    // 0x142b3188d: add r10, r13
    r10 = v11684;

    // 0x142b31890: sub r8, r13
    r8 = v11660;

    // 0x142b31893: sub r15, r13
    r15 = v11668;

    // 0x142b31896: sub rcx, r13
    rcx = v11676;

    // 0x142b31899: mov r14, qword ptr [rbp - 0x18]
    r14 = v9112;

    // 0x142b318a1: add r10, r8
    r10 = v11722;

    // 0x142b318a4: sub r15, r8
    r15 = v11704;

    // 0x142b318a7: sub rcx, r8
    rcx = v11712;

    // 0x142b318af: add r10, r15
    r10 = v11750;

    // 0x142b318b2: sub rcx, r15
    rcx = v11742;

    // 0x142b318c7: add rax, r10
    rax = v11754;

    // 0x142b318ca: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2673;

    // 0x142b318d8: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3058;

    // 0x142b318df: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11344;

    // 0x142b318e3: sub rcx, rdi
    rcx = t31;

    // 0x142b318f0: add rax, rcx
    rax = t32;

    // 0x142b318f6: mov r15, rdx
    r15 = v11586;

    // 0x142b318f9: or r12, qword ptr [rbp - 0x58]
    r12 = v11827;

    // 0x142b318fd: imul r12, rax
    r12 = v11819;

    // 0x142b3190e: add rax, r12
    rax = t33;

    // 0x142b31918: mov rax, qword ptr [rbp - 0xa8]
    rax = v4107;

    // 0x142b3191f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11362;

    // 0x142b31946: mov r9, r11
    r9 = v11394;

    // 0x142b31962: mov rdi, r11
    rdi = v11394;

    // 0x142b31973: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v3071;

    // 0x142b3197a: add r11, r9
    r11 = v11943;

    // 0x142b3197d: mov r10, r11
    r10 = v11945;

    // 0x142b31980: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9495;

    // 0x142b31988: add rdi, r10
    rdi = v11957;

    // 0x142b3198b: sub rcx, r10
    rcx = v11925;

    // 0x142b31992: mov r12, r15
    r12 = v11834;

    // 0x142b31995: add r10, rcx
    r10 = v11977;

    // 0x142b3199c: sub r9, r10
    r9 = v11914;

    // 0x142b3199f: add rax, r9
    rax = v11995;

    // 0x142b319b0: add r8, r9
    r8 = v11995;

    // 0x142b319b3: add rsi, r9
    rsi = v11995;

    // 0x142b319b6: sub rdx, r10
    rdx = v11931;

    // 0x142b319b9: sub r11, r10
    r11 = v11945;

    // 0x142b319bc: add rcx, rdi
    rcx = v11961;

    // 0x142b319bf: mov r13, qword ptr [rbp - 0x48]
    r13 = v9048;

    // 0x142b319c7: sub rax, rdx
    rax = v12003;

    // 0x142b319ca: sub r8, rdx
    r8 = v12017;

    // 0x142b319cd: sub rsi, rdx
    rsi = v12025;

    // 0x142b319d0: sub r11, rdx
    r11 = v12041;

    // 0x142b319d3: add rcx, rdx
    rcx = v12059;

    // 0x142b319d6: mov r15, qword ptr [rbp - 0x20]
    r15 = v9067;

    // 0x142b319de: sub r8, rax
    r8 = v12071;

    // 0x142b319e1: sub rsi, rax
    rsi = v12079;

    // 0x142b319e4: mov rdx, r11
    rdx = v12087;

    // 0x142b319e7: sub rdx, rax
    rdx = v12125;

    // 0x142b319ea: add rcx, rax
    rcx = v12105;

    // 0x142b319f1: sub rsi, r8
    rsi = v12117;

    // 0x142b319f4: sub rdx, r8
    rdx = v12127;

    // 0x142b319f7: add rcx, r8
    rcx = v12143;

    // 0x142b319fa: mov r11, qword ptr [rbp - 0x30]
    r11 = v9252;

    // 0x142b31a02: sub rdx, rsi
    rdx = v12155;

    // 0x142b31a05: add rcx, rsi
    rcx = v12173;

    // 0x142b31a08: mov r14, qword ptr [rbp - 0x38]
    r14 = v9394;

    // 0x142b31a10: add rcx, rdx
    rcx = v12195;

    // 0x142b31a13: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x142b31a21: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3084;

    // 0x142b31a28: mov rdi, rdx
    rdi = v12220;

    // 0x142b31a3b: mov rcx, rdi
    rcx = v12226;

    // 0x142b31a42: add rcx, rdx
    rcx = v12220;

    // 0x142b31a6c: add rsi, rbx
    rsi = v12267;

    // 0x142b31a6f: sub rax, rbx
    rax = v12257;

    // 0x142b31a72: mov rdi, r12
    rdi = v11981;

    // 0x142b31a79: add rbx, rdi
    rbx = v12289;

    // 0x142b31a7c: sub rdx, rbx
    rdx = v12263;

    // 0x142b31a7f: mov r9, rdx
    r9 = v12301;

    // 0x142b31a86: sub rax, rdi
    rax = v12279;

    // 0x142b31a89: sub rax, r9
    rax = v12315;

    // 0x142b31a8c: add rbx, r9
    rbx = v12311;

    // 0x142b31a8f: sub rcx, rbx
    rcx = v12236;

    // 0x142b31a99: sub rdx, r9
    rdx = v12301;

    // 0x142b31a9c: sub rdx, rbx
    rdx = v12359;

    // 0x142b31a9f: add rdi, rsi
    rdi = v12271;

    // 0x142b31aa2: add rdi, r9
    rdi = v12311;

    // 0x142b31aa5: sub rax, rbx
    rax = v12323;

    // 0x142b31aa8: sub rcx, rbx
    rcx = v12339;

    // 0x142b31aab: add rdi, rbx
    rdi = v12355;

    // 0x142b31aae: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9112;

    // 0x142b31ab6: sub rdx, rax
    rdx = v12367;

    // 0x142b31ab9: sub rcx, rax
    rcx = v12399;

    // 0x142b31abc: add rdi, rax
    rdi = v12417;

    // 0x142b31ac3: sub rcx, rdx
    rcx = v12429;

    // 0x142b31ac6: add rdi, rdx
    rdi = v12445;

    // 0x142b31acd: add rdi, rcx
    rdi = v12465;

    // 0x142b31ad0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x142b31ae8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4775;

    // 0x142b31b01: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3110;

    // 0x142b31b08: add rdi, rax
    rdi = v12504;

    // 0x142b31b0b: add rax, qword ptr [rbp - 0x88]
    rax = v7914;

    // 0x142b31b12: mov r9, qword ptr [rbp - 0x10]
    r9 = v9495;

    // 0x142b31b1a: add rcx, r9
    rcx = v12524;

    // 0x142b31b1d: sub rax, r9
    rax = v12514;

    // 0x142b31b20: mov r11, r12
    r11 = v11981;

    // 0x142b31b23: mov rdx, r12
    rdx = v11981;

    // 0x142b31b26: imul rdx, rax
    rdx = v12536;

    // 0x142b31b2a: add r9, rdx
    r9 = v12548;

    // 0x142b31b2d: sub rdi, r9
    rdi = t34;

    // 0x142b31b30: mov rsi, rdi
    rsi = v12560;

    // 0x142b31b33: mov r8, rdi
    r8 = v12560;

    // 0x142b31b3d: sub rax, rsi
    rax = v12576;

    // 0x142b31b40: add r9, rsi
    r9 = v12552;

    // 0x142b31b4a: sub r8, rsi
    r8 = v12570;

    // 0x142b31b4d: sub r8, r9
    r8 = v12612;

    // 0x142b31b50: sub rax, r9
    rax = v12584;

    // 0x142b31b57: sub r8, rax
    r8 = v12620;

    // 0x142b31b5f: add rdx, rcx
    rdx = v12548;

    // 0x142b31b62: add rdx, rsi
    rdx = v12652;

    // 0x142b31b65: add rdx, r9
    rdx = v12660;

    // 0x142b31b68: add rdx, rax
    rdx = v12668;

    // 0x142b31b6b: add rdx, r8
    rdx = v12676;

    // 0x142b31b75: mov r12, r10
    r12 = v12477;

    // 0x142b31b7e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2850;

    // 0x142b31b8f: mov rax, qword ptr [rbp - 0x98]
    rax = v4554;

    // 0x142b31bab: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3846;

    // 0x142b31bd0: imul rcx, rax
    rcx = v12802;

    // 0x142b31bde: imul rdx, rax
    rdx = v12808;

    // 0x142b31bfc: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3136;

    // 0x142b31c07: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3123;

    // 0x142b31c15: add rdx, rcx
    rdx = v12842;

    // 0x142b31c18: add rdx, rsi
    rdx = v12836;

    // 0x142b31c33: mov r8, qword ptr [rbp - 0x60]
    r8 = v8682;

    // 0x142b31c37: imul rcx, r8
    rcx = v12889;

    // 0x142b31c4c: sub rcx, rax
    rcx = v12893;

    // 0x142b31c4f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9015;

    // 0x142b31c6a: sub rsi, rdx
    rsi = v12921;

    // 0x142b31c6d: mov rdi, rsi
    rdi = v12943;

    // 0x142b31c84: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9252;

    // 0x142b31c8c: sub rcx, rdx
    rcx = v12963;

    // 0x142b31c8f: sub rcx, rsi
    rcx = v12977;

    // 0x142b31ca9: imul rcx, r8
    rcx = v13003;

    // 0x142b31cb4: add rcx, rax
    rcx = v13009;

    // 0x142b31cb7: add rcx, rdx
    rcx = v13017;

    // 0x142b31cba: add rcx, rsi
    rcx = v13025;

    // 0x142b31cce: add rax, rdi
    rax = v13043;

    // 0x142b31ce2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8496;

    // 0x142b31d05: lea rdx, [rsi + rcx]
    rdx = v13088;

    // 0x142b31d09: imul rdx, r8
    rdx = v13090;

    // 0x142b31d22: sub rsi, r8
    rsi = v13096;

    // 0x142b31d33: imul r10, r11
    r10 = v13128;

    // 0x142b31d4c: sub rsi, r11
    rsi = v13134;

    // 0x142b31d56: sub rsi, rcx
    rsi = v13150;

    // 0x142b31d61: sub rsi, rdi
    rsi = v13170;

    // 0x142b31d6b: sub rsi, r9
    rsi = v13190;

    // 0x142b31d7f: add rax, qword ptr [rbp - 0x130]
    rax = v3032;

    // 0x142b31d89: add rax, r8
    rax = v13240;

    // 0x142b31d8f: add rax, r11
    rax = v13256;

    // 0x142b31d92: add rax, rcx
    rax = v13264;

    // 0x142b31d95: add rax, rdi
    rax = v13272;

    // 0x142b31d98: add rax, r9
    rax = v13280;

    // 0x142b31d9b: add rax, rbx
    rax = v13288;

    // 0x142b31db6: pop rbp
    rbp = v2057;

    // 0x1403cbfcd: mov rsp, r12
    rsp = v12703;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10200;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10486;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10673;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11009;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11221;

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
    rax = v11784;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11857;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12199;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12469;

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
    rdx = v12684;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13404;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13348;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13348;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13478;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13478;

    // 0x1401b08b4: xor rbx, rdi
    rbx = 0x55d03ff8c1e6022f;

    // 0x1401b08d2: xor rcx, rax
    rcx = 0xed85b6f8da58781a;

    // 0x1401b08ed: xor r8, rax
    r8 = 0x6b3d5e007df7a2c0;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x1f3b3a7023977316;

    // 0x1401b0905: sub r9, rax
    r9 = 0x703509e88275681c;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t35;
    *(uint8_t*)0x7fff001fee4e = t36;
    *(uint8_t*)0x7fff001fee4d = t37;
    *(uint8_t*)0x7fff001fee4c = t38;
    *(uint8_t*)0x7fff001fee4b = t39;
    *(uint8_t*)0x7fff001fee4a = t40;
    *(uint8_t*)0x7fff001fee49 = t41;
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
    *(uint8_t*)0x7fff001fee77 = t42;
    *(uint8_t*)0x7fff001fee76 = t43;
    *(uint8_t*)0x7fff001fee75 = t44;
    *(uint8_t*)0x7fff001fee74 = t45;
    *(uint8_t*)0x7fff001fee73 = t46;
    *(uint8_t*)0x7fff001fee72 = t47;
    *(uint8_t*)0x7fff001fee71 = t48;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t49;
    *(uint8_t*)0x7fff001fee96 = t50;
    *(uint8_t*)0x7fff001fee95 = t51;
    *(uint8_t*)0x7fff001fee94 = t52;
    *(uint8_t*)0x7fff001fee93 = t53;
    *(uint8_t*)0x7fff001fee92 = t54;
    *(uint8_t*)0x7fff001fee91 = t55;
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
    *(uint8_t*)0x7fff001feecf = t56;
    *(uint8_t*)0x7fff001feece = t57;
    *(uint8_t*)0x7fff001feecd = t58;
    *(uint8_t*)0x7fff001feecc = t59;
    *(uint8_t*)0x7fff001feecb = t60;
    *(uint8_t*)0x7fff001feeca = t61;
    *(uint8_t*)0x7fff001feec9 = t62;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t63;
    *(uint8_t*)0x7fff001fee26 = t64;
    *(uint8_t*)0x7fff001fee25 = t65;
    *(uint8_t*)0x7fff001fee24 = t66;
    *(uint8_t*)0x7fff001fee23 = t67;
    *(uint8_t*)0x7fff001fee22 = t68;
    *(uint8_t*)0x7fff001fee21 = t69;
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
    *(uint8_t*)0x7fff001fef2f = t70;
    *(uint8_t*)0x7fff001fef2e = t71;
    *(uint8_t*)0x7fff001fef2d = t72;
    *(uint8_t*)0x7fff001fef2c = t73;
    *(uint8_t*)0x7fff001fef2b = t74;
    *(uint8_t*)0x7fff001fef2a = t75;
    *(uint8_t*)0x7fff001fef29 = t76;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t77;
    *(uint8_t*)0x7fff001fef3e = t78;
    *(uint8_t*)0x7fff001fef3d = t79;
    *(uint8_t*)0x7fff001fef3c = t80;
    *(uint8_t*)0x7fff001fef3b = t81;
    *(uint8_t*)0x7fff001fef3a = t82;
    *(uint8_t*)0x7fff001fef39 = t83;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t84;
    *(uint8_t*)0x7fff001fef46 = t85;
    *(uint8_t*)0x7fff001fef45 = t86;
    *(uint8_t*)0x7fff001fef44 = t87;
    *(uint8_t*)0x7fff001fef43 = t88;
    *(uint8_t*)0x7fff001fef42 = t89;
    *(uint8_t*)0x7fff001fef41 = t90;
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
    *(uint8_t*)0x7fff001fef67 = t91;
    *(uint8_t*)0x7fff001fef66 = t92;
    *(uint8_t*)0x7fff001fef65 = t93;
    *(uint8_t*)0x7fff001fef64 = t94;
    *(uint8_t*)0x7fff001fef63 = t95;
    *(uint8_t*)0x7fff001fef62 = t96;
    *(uint8_t*)0x7fff001fef61 = t97;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t98;
    *(uint8_t*)0x7fff001fef96 = t99;
    *(uint8_t*)0x7fff001fef95 = t100;
    *(uint8_t*)0x7fff001fef94 = t101;
    *(uint8_t*)0x7fff001fef93 = t102;
    *(uint8_t*)0x7fff001fef92 = t103;
    *(uint8_t*)0x7fff001fef91 = t104;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t105;
    *(uint8_t*)0x7fff001fef9e = t106;
    *(uint8_t*)0x7fff001fef9d = t107;
    *(uint8_t*)0x7fff001fef9c = t108;
    *(uint8_t*)0x7fff001fef9b = t109;
    *(uint8_t*)0x7fff001fef9a = t110;
    *(uint8_t*)0x7fff001fef99 = t111;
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
    *(uint8_t*)0x7fff001fefb7 = t112;
    *(uint8_t*)0x7fff001fefb6 = t113;
    *(uint8_t*)0x7fff001fefb5 = t114;
    *(uint8_t*)0x7fff001fefb4 = t115;
    *(uint8_t*)0x7fff001fefb3 = t116;
    *(uint8_t*)0x7fff001fefb2 = t117;
    *(uint8_t*)0x7fff001fefb1 = t118;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14046cf96: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bd03d3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bd03e4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b2fdf9: push rbp
    *(uint8_t*)0x7fff001fee37 = t91;
    *(uint8_t*)0x7fff001fee36 = t92;
    *(uint8_t*)0x7fff001fee35 = t93;
    *(uint8_t*)0x7fff001fee34 = t94;
    *(uint8_t*)0x7fff001fee33 = t95;
    *(uint8_t*)0x7fff001fee32 = t96;
    *(uint8_t*)0x7fff001fee31 = t97;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b2fe0c: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t119;
    *(uint8_t*)0x7fff001fec76 = t120;
    *(uint8_t*)0x7fff001fec75 = t121;
    *(uint8_t*)0x7fff001fec74 = t122;
    *(uint8_t*)0x7fff001fec73 = t123;
    *(uint8_t*)0x7fff001fec72 = t124;
    *(uint8_t*)0x7fff001fec71 = t125;
    *(uint64_t*)0x7fff001fec70 = v2792;

    // 0x142b2fe27: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb4bb8433d85b42f7;

    // 0x142b2fe2e: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x142b2fe3d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb4bb8433d85b42f8;

    // 0x142b2fe44: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2850;

    // 0x142b2fe60: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x142b2fe98: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2926;

    // 0x142b2feb0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xbe;
    *(uint8_t*)0x7fff001fed0e = 0x20;
    *(uint8_t*)0x7fff001fed0d = 0x10;
    *(uint8_t*)0x7fff001fed0c = 0xe2;
    *(uint8_t*)0x7fff001fed0b = 0x41;
    *(uint8_t*)0x7fff001fed0a = 0xcf;
    *(uint8_t*)0x7fff001fed09 = 0x46;
    *(uint64_t*)0x7fff001fed08 = v2963;

    // 0x142b2fec0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t126;
    *(uint8_t*)0x7fff001fedc6 = t127;
    *(uint8_t*)0x7fff001fedc5 = t128;
    *(uint8_t*)0x7fff001fedc4 = t129;
    *(uint8_t*)0x7fff001fedc3 = t130;
    *(uint8_t*)0x7fff001fedc2 = t131;
    *(uint8_t*)0x7fff001fedc1 = t132;
    *(uint64_t*)0x7fff001fedc0 = v2980;

    // 0x142b2fec9: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t133;
    *(uint8_t*)0x7fff001fec96 = t134;
    *(uint8_t*)0x7fff001fec95 = t135;
    *(uint8_t*)0x7fff001fec94 = t136;
    *(uint8_t*)0x7fff001fec93 = t137;
    *(uint8_t*)0x7fff001fec92 = t138;
    *(uint8_t*)0x7fff001fec91 = t139;
    *(uint64_t*)0x7fff001fec90 = v2993;

    // 0x142b2fed5: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x60;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x4;
    *(uint64_t*)0x7fff001fec80 = v3006;

    // 0x142b2fee1: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t140;
    *(uint8_t*)0x7fff001fec7e = t141;
    *(uint8_t*)0x7fff001fec7d = t142;
    *(uint8_t*)0x7fff001fec7c = t143;
    *(uint8_t*)0x7fff001fec7b = t144;
    *(uint8_t*)0x7fff001fec7a = t145;
    *(uint8_t*)0x7fff001fec79 = t146;
    *(uint64_t*)0x7fff001fec78 = v3019;

    // 0x142b2fef0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3032;

    // 0x142b2feff: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3045;

    // 0x142b2ff0e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t147;
    *(uint8_t*)0x7fff001fec6e = t148;
    *(uint8_t*)0x7fff001fec6d = t149;
    *(uint8_t*)0x7fff001fec6c = t150;
    *(uint8_t*)0x7fff001fec6b = t151;
    *(uint8_t*)0x7fff001fec6a = t152;
    *(uint8_t*)0x7fff001fec69 = t153;
    *(uint64_t*)0x7fff001fec68 = v3058;

    // 0x142b2ff1d: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t154;
    *(uint8_t*)0x7fff001fec66 = t155;
    *(uint8_t*)0x7fff001fec65 = t156;
    *(uint8_t*)0x7fff001fec64 = t157;
    *(uint8_t*)0x7fff001fec63 = t158;
    *(uint8_t*)0x7fff001fec62 = t159;
    *(uint8_t*)0x7fff001fec61 = t160;
    *(uint64_t*)0x7fff001fec60 = v3071;

    // 0x142b2ff2c: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3084;

    // 0x142b2ff3b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t161;
    *(uint8_t*)0x7fff001fed16 = t162;
    *(uint8_t*)0x7fff001fed15 = t163;
    *(uint8_t*)0x7fff001fed14 = t164;
    *(uint8_t*)0x7fff001fed13 = t165;
    *(uint8_t*)0x7fff001fed12 = t166;
    *(uint8_t*)0x7fff001fed11 = t167;
    *(uint64_t*)0x7fff001fed10 = v3097;

    // 0x142b2ff4a: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t168;
    *(uint8_t*)0x7fff001fec4e = t169;
    *(uint8_t*)0x7fff001fec4d = t170;
    *(uint8_t*)0x7fff001fec4c = t171;
    *(uint8_t*)0x7fff001fec4b = t172;
    *(uint8_t*)0x7fff001fec4a = t173;
    *(uint8_t*)0x7fff001fec49 = t174;
    *(uint64_t*)0x7fff001fec48 = v3110;

    // 0x142b2ff59: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3123;

    // 0x142b2ff68: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3136;

    // 0x142b2ff73: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3149;

    // 0x142b30007: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3315;

    // 0x142b30018: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3262;

    // 0x142b3002e: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x142b3003b: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x1;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x142b3007f: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3481;

    // 0x142b3008c: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x142b300fe: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2aa0a46c78f2bcbb;

    // 0x142b30111: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3162;

    // 0x142b3013a: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v3608;

    // 0x142b3014d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x81d43f6bf74ebdb5;

    // 0x142b30156: mov dword ptr [rbp - 0x110], ebx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x142b30192: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x86305c6a96b12a12;

    // 0x142b3019d: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x142b301aa: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3846;

    // 0x142b301c8: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v3874;

    // 0x142b30217: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3866;

    // 0x142b30298: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4107;

    // 0x142b302a6: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142b302c3: cmp dil, cl
    *(bytes<0>*)<sym> = 0xf;

    // 0x142b3037a: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4134;

    // 0x142b303f7: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4554;

    // 0x142b30485: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x70;
    *(uint8_t*)0x7fff001fecf6 = 0x3c;
    *(uint8_t*)0x7fff001fecf5 = 0xd5;
    *(uint8_t*)0x7fff001fecf4 = 0x1c;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x3a;
    *(uint8_t*)0x7fff001fecf1 = 0xa2;
    *(uint64_t*)0x7fff001fecf0 = v4706;

    // 0x142b304a0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4736;

    // 0x142b304d0: mov dword ptr [rbp - 0x50], r15d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142b304d7: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4763;

    // 0x142b304e6: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4769;

    // 0x142b30516: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4877;

    // 0x142b3051f: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30525: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4848;

    // 0x142b3052f: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142b30535: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3053f: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x142b30548: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4950;

    // 0x142b3055b: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4977;

    // 0x142b30565: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x142b3057b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5016;

    // 0x142b30582: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142b3058d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4775;

    // 0x142b305c8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5155;

    // 0x142b305d5: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b305e6: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142b305e9: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x142b305f8: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30606: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3065e: test r14w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3066e: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x200;

    // 0x142b30680: test r14w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30692: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b306ae: mov dword ptr [rbp - 0xfc], r15d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x142b306c9: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0xffb1;

    // 0x142b306d5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5588;

    // 0x142b30701: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5652;

    // 0x142b30708: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x4f;

    // 0x142b30710: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x142b3072a: cmp r12w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30734: test si, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30767: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142b30770: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30781: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30791: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3079d: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5925;

    // 0x142b307b4: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b307c4: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b307de: mov dword ptr [rbp - 0xe4], edi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x142b308fb: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142b30902: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142b3090f: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6461;

    // 0x142b3092e: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x142b309ba: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6513;

    // 0x142b30a32: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6778;

    // 0x142b30a4a: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30a6f: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30a79: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30ac7: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x142b30ae6: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30ae9: mov dword ptr [rbp - 0xdc], edi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x4f;
    *(uint32_t*)0x7fff001fed54 = 0x4f;

    // 0x142b30afc: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30b14: cmp di, cx
    *(bytes<0>*)<sym> = 0x4f;

    // 0x142b30b1c: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7141;

    // 0x142b30b35: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b30c57: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x142b30c5e: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142b30d50: cmp ax, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x2;

    // 0x142b30d6a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x10;
    *(uint64_t*)0x7fff001feda8 = v7914;

    // 0x142b30f15: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x36b01da71658e204;

    // 0x142b30f2a: mov qword ptr [r9 + r11], rcx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x10;
    *(uint64_t*)0x7fff001ff078 = v8426;

    // 0x142b30f5a: mov qword ptr [rax + r11], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v8104;

    // 0x142b30f64: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8496;

    // 0x142b31004: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8682;

    // 0x142b31050: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfe95685156943f08;

    // 0x142b31084: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8836;

    // 0x142b310c0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8922;

    // 0x142b31112: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x9;
    *(uint8_t*)0x7fff001fed86 = 0xe9;
    *(uint8_t*)0x7fff001fed85 = 0x45;
    *(uint8_t*)0x7fff001fed84 = 0x67;
    *(uint8_t*)0x7fff001fed83 = 0x28;
    *(uint8_t*)0x7fff001fed82 = 0x73;
    *(uint8_t*)0x7fff001fed81 = 0xaf;
    *(uint64_t*)0x7fff001fed80 = v9015;

    // 0x142b3112d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9048;

    // 0x142b31158: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9112;

    // 0x142b3115f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9067;

    // 0x142b311b7: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x9d;
    *(uint8_t*)0x7fff001fed76 = 0xfa;
    *(uint8_t*)0x7fff001fed75 = 0x67;
    *(uint8_t*)0x7fff001fed74 = 0x5b;
    *(uint8_t*)0x7fff001fed73 = 0xad;
    *(uint8_t*)0x7fff001fed72 = 0x4a;
    *(uint8_t*)0x7fff001fed71 = 0x1b;
    *(uint64_t*)0x7fff001fed70 = v9232;

    // 0x142b311c4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9252;

    // 0x142b31218: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9394;

    // 0x142b31223: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x99;
    *(uint8_t*)0x7fff001fedb6 = 0xa4;
    *(uint8_t*)0x7fff001fedb5 = 0x7b;
    *(uint8_t*)0x7fff001fedb4 = 0x69;
    *(uint8_t*)0x7fff001fedb3 = 0x27;
    *(uint8_t*)0x7fff001fedb2 = 0x29;
    *(uint8_t*)0x7fff001fedb1 = 0xb7;
    *(uint64_t*)0x7fff001fedb0 = v9416;

    // 0x142b31271: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9495;

    // 0x142b3127c: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t175;
    *(uint8_t*)0x7fff001fedc6 = t176;
    *(uint8_t*)0x7fff001fedc5 = t177;
    *(uint8_t*)0x7fff001fedc4 = t178;
    *(uint8_t*)0x7fff001fedc3 = t179;
    *(uint8_t*)0x7fff001fedc2 = t180;
    *(uint8_t*)0x7fff001fedc1 = t181;
    *(uint64_t*)0x7fff001fedc0 = v9515;

    // 0x142b312c3: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b312cc: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3130e: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b31315: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b31326: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b31332: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b31440: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = 0x99;
    *(uint8_t*)0x7fff001fee46 = 0xa4;
    *(uint8_t*)0x7fff001fee45 = 0x7b;
    *(uint8_t*)0x7fff001fee44 = 0x69;
    *(uint8_t*)0x7fff001fee43 = 0x27;
    *(uint8_t*)0x7fff001fee42 = 0x29;
    *(uint8_t*)0x7fff001fee41 = 0xb7;
    *(uint64_t*)0x7fff001fee40 = v10210;

    // 0x142b31443: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0xa2;
    *(uint8_t*)0x7fff001fee4e = 0x15;
    *(uint8_t*)0x7fff001fee4d = 0x19;
    *(uint8_t*)0x7fff001fee4c = 0x8e;
    *(uint8_t*)0x7fff001fee4b = 0xc2;
    *(uint8_t*)0x7fff001fee4a = 0xba;
    *(uint8_t*)0x7fff001fee49 = 0x60;
    *(uint64_t*)0x7fff001fee48 = v10200;

    // 0x142b31500: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10486;

    // 0x142b315af: test dword ptr [rbp - 0x178], 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b315e1: cmp r10d, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b315eb: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t182;
    *(uint8_t*)0x7fff001fee8e = t183;
    *(uint8_t*)0x7fff001fee8d = t184;
    *(uint8_t*)0x7fff001fee8c = t185;
    *(uint8_t*)0x7fff001fee8b = t186;
    *(uint8_t*)0x7fff001fee8a = t187;
    *(uint8_t*)0x7fff001fee89 = t188;
    *(uint64_t*)0x7fff001fee88 = v10673;

    // 0x142b315f5: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b31667: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10484;

    // 0x142b31675: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v11009;

    // 0x142b31700: mov qword ptr [rbx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11221;

    // 0x142b3177e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xd7;
    *(uint8_t*)0x7fff001fedce = 0xd4;
    *(uint8_t*)0x7fff001fedcd = 0xa3;
    *(uint8_t*)0x7fff001fedcc = 0xb5;
    *(uint8_t*)0x7fff001fedcb = 0x3;
    *(uint8_t*)0x7fff001fedca = 0x75;
    *(uint8_t*)0x7fff001fedc9 = 0x22;
    *(uint64_t*)0x7fff001fedc8 = v11344;

    // 0x142b31787: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0xd1;
    *(uint8_t*)0x7fff001fee0a = 0x51;
    *(uint8_t*)0x7fff001fee09 = 0x5d;
    *(uint64_t*)0x7fff001fee08 = v11362;

    // 0x142b318d1: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11784;

    // 0x142b31911: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t189;
    *(uint8_t*)0x7fff001fef3e = t190;
    *(uint8_t*)0x7fff001fef3d = t191;
    *(uint8_t*)0x7fff001fef3c = t192;
    *(uint8_t*)0x7fff001fef3b = t193;
    *(uint8_t*)0x7fff001fef3a = t194;
    *(uint8_t*)0x7fff001fef39 = t195;
    *(uint64_t*)0x7fff001fef38 = v11857;

    // 0x142b31a1a: mov qword ptr [rax + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v12199;

    // 0x142b31ad7: mov qword ptr [r10 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12469;

    // 0x142b31b6e: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v12684;

    // 0x142b31c1b: mov qword ptr [r10 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12859;

    // 0x142b31c22: mov qword ptr [r10 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v12846;

    // 0x142b31cd1: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd1;
    *(uint8_t*)0x7fff001fefde = 0xa4;
    *(uint8_t*)0x7fff001fefdd = 0xc6;
    *(uint8_t*)0x7fff001fefdc = 0xe4;
    *(uint8_t*)0x7fff001fefdb = 0x68;
    *(uint8_t*)0x7fff001fefda = 0x5f;
    *(uint8_t*)0x7fff001fefd9 = 0xf8;
    *(uint64_t*)0x7fff001fefd8 = v13055;

    // 0x1403cbfd0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x1403cbfd5;

    // 0x1403cbfdd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x1403cbfe1;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v13368;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t196;
    *(uint8_t*)0x7fff001fefee = t197;
    *(uint8_t*)0x7fff001fefed = t198;
    *(uint8_t*)0x7fff001fefec = t199;
    *(uint8_t*)0x7fff001fefeb = t200;
    *(uint8_t*)0x7fff001fefea = t201;
    *(uint8_t*)0x7fff001fefe9 = t202;
    *(uint64_t*)0x7fff001fefe8 = v13400;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t203;
    *(uint8_t*)0x7fff001fefe6 = t204;
    *(uint8_t*)0x7fff001fefe5 = t205;
    *(uint8_t*)0x7fff001fefe4 = t206;
    *(uint8_t*)0x7fff001fefe3 = t207;
    *(uint8_t*)0x7fff001fefe2 = t208;
    *(uint8_t*)0x7fff001fefe1 = t209;
    *(uint64_t*)0x7fff001fefe0 = v13398;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x703509e8827576d4: add byte ptr [rax], al
    *(uint8_t*)0x1f3b3a7023977316 = 0xfe;
```
