# Devirtualized pseudocode — chain driver_14042971a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042971a` |
| seed | `0x44da0ba36462711` |
| insns_emulated | `4000` |
| expected_insns | `892` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfb4b7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 850 |
| raw mem_writes | 7142 |
| stmts after lifting | 7992 |
| constant-only writes before fold | 7366 |
| constant-only writes after fold  | 7366 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 6764 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff060
   rdx = 0x7fff001ff130
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfb4b9
```

## CSE common sub-expressions

```
    t1 = (v3510 ^ v3508)
    t2 = (v3514 * v3508)
    t3 = (v3525 >> 0x3c)
    t4 = (v3553 >> 0x2)
    t5 = zext<?>(v3564)
    t6 = (v3557 >> (zext<64>(extract<7:0>(v3527)) & 0x3f))
    t7 = (v3567 ^ v3521)
    t8 = (v3584 * v3508)
    t9 = (v3597 ^ v3595)
   t10 = (v3599 * v3595)
   t11 = (v3610 >> 0x3c)
   t12 = (v3619 >> 0x2)
   t13 = zext<?>(v3630)
   t14 = (v3623 >> (zext<64>(extract<7:0>(v3612)) & 0x3f))
   t15 = (v3633 ^ v3606)
   t16 = (v3640 * v3595)
   t17 = (v3647 ^ v3591)
   t18 = (v3658 + v3651)
   t19 = (v3670 ^ v3668)
   t20 = (v3674 * v3668)
   t21 = (v3685 >> 0x3c)
   t22 = (v3694 >> 0x2)
   t23 = zext<?>(v3705)
   t24 = (v3698 >> (zext<64>(extract<7:0>(v3687)) & 0x3f))
   t25 = (v3708 ^ v3681)
   t26 = (v3715 * v3668)
   t27 = (v3722 ^ v3591)
   t28 = (v3733 ^ v3726)
   t29 = (v3744 ^ v3742)
   t30 = (v3759 * v3742)
   t31 = (v3770 >> 0x3c)
   t32 = (v3779 >> 0x2)
   t33 = zext<?>(v3790)
   t34 = (v3783 >> (zext<64>(extract<7:0>(v3772)) & 0x3f))
   t35 = (v3793 ^ v3766)
   t36 = (v3800 * v3742)
   t37 = (v3807 ^ v3591)
   t38 = (v3818 ^ v3811)
   t39 = (v3820 | v3735)
   t40 = concat(0x0, ((v3862 == 1) ? 0x1 : 0x0))
   t41 = (v3868 ^ v3866)
   t42 = (v3870 * v3866)
   t43 = (v3881 >> 0x3c)
   t44 = (v3890 >> 0x2)
   t45 = zext<?>(v3901)
   t46 = (v3894 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t47 = (v3904 ^ v3877)
   t48 = (v3911 * v3866)
   t49 = (v3918 ^ v3591)
   t50 = concat(0x0, ((v3937 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3943)
   t52 = (v3660 * v3944)
   t53 = (v4229 - v4201)
   t54 = (v4239 + v4201)
   t55 = (v4484 - v4476)
   t56 = (v4494 + v4486)
   t57 = (v4745 - v4516)
   t58 = (v5072 - v4516)
   t59 = (v5105 + v5097)
   t60 = (v5369 - v5361)
   t61 = (v5774 - v4516)
   t62 = (v5808 + v5800)
   t63 = (v5361 + v4838)
   t64 = (v5834 + v5826)
   t65 = (v5963 * v3944)
   t66 = (v5969 + v5965)
   t67 = (v5965 - v5979)
   t68 = (v5991 + v5983)
   t69 = (v6024 + v6016)
   t70 = (v6057 + v6049)
   t71 = (v6157 * v6159)
   t72 = (v6159 - v6149)
   t73 = (v6165 + v6173)
   t74 = (v6161 - v6149)
   t75 = (v6229 + v6173)
   t76 = (v6336 * v6338)
   t77 = (v6338 - v6344)
   t78 = (v6340 - v6344)
   t79 = (v6544 * v6546)
   t80 = (v6546 - v6552)
   t81 = (v6554 + v6562)
   t82 = (v6585 - v6552)
   t83 = (v6593 + v6562)
   t84 = (v6833 - v6835)
   t85 = (v6837 - v6845)
   t86 = (v6857 + v6855)
   t87 = (v7027 * v3944)
   t88 = (v7043 + v7035)
   t89 = (v7065 + v7057)
   t90 = (v5979 + v7029)
   t91 = (v7127 + v7119)
   t92 = (v7129 + (v4905 + v5848))
   t93 = extract<63:56>(v2048)
   t94 = extract<55:48>(v2048)
   t95 = extract<47:40>(v2048)
   t96 = extract<39:32>(v2048)
   t97 = extract<31:24>(v2048)
   t98 = extract<23:16>(v2048)
   t99 = extract<15:8>(v2048)
  t100 = extract<63:56>(v2050)
  t101 = extract<55:48>(v2050)
  t102 = extract<47:40>(v2050)
  t103 = extract<39:32>(v2050)
  t104 = extract<31:24>(v2050)
  t105 = extract<23:16>(v2050)
  t106 = extract<15:8>(v2050)
  t107 = extract<63:56>(v2054)
  t108 = extract<55:48>(v2054)
  t109 = extract<47:40>(v2054)
  t110 = extract<39:32>(v2054)
  t111 = extract<31:24>(v2054)
  t112 = extract<23:16>(v2054)
  t113 = extract<15:8>(v2054)
  t114 = extract<63:56>(v2058)
  t115 = extract<55:48>(v2058)
  t116 = extract<47:40>(v2058)
  t117 = extract<39:32>(v2058)
  t118 = extract<31:24>(v2058)
  t119 = extract<23:16>(v2058)
  t120 = extract<15:8>(v2058)
  t121 = extract<63:56>(v2056)
  t122 = extract<55:48>(v2056)
  t123 = extract<47:40>(v2056)
  t124 = extract<39:32>(v2056)
  t125 = extract<31:24>(v2056)
  t126 = extract<23:16>(v2056)
  t127 = extract<15:8>(v2056)
  t128 = extract<63:56>(v2051)
  t129 = extract<55:48>(v2051)
  t130 = extract<47:40>(v2051)
  t131 = extract<39:32>(v2051)
  t132 = extract<31:24>(v2051)
  t133 = extract<23:16>(v2051)
  t134 = extract<15:8>(v2051)
  t135 = extract<63:56>(v2053)
  t136 = extract<55:48>(v2053)
  t137 = extract<47:40>(v2053)
  t138 = extract<39:32>(v2053)
  t139 = extract<31:24>(v2053)
  t140 = extract<23:16>(v2053)
  t141 = extract<15:8>(v2053)
  t142 = extract<63:56>(v2055)
  t143 = extract<55:48>(v2055)
  t144 = extract<47:40>(v2055)
  t145 = extract<39:32>(v2055)
  t146 = extract<31:24>(v2055)
  t147 = extract<23:16>(v2055)
  t148 = extract<15:8>(v2055)
  t149 = extract<63:56>(v2057)
  t150 = extract<55:48>(v2057)
  t151 = extract<47:40>(v2057)
  t152 = extract<39:32>(v2057)
  t153 = extract<31:24>(v2057)
  t154 = extract<23:16>(v2057)
  t155 = extract<15:8>(v2057)
  t156 = extract<63:56>(v2403)
  t157 = extract<55:48>(v2403)
  t158 = extract<47:40>(v2403)
  t159 = extract<39:32>(v2403)
  t160 = extract<31:24>(v2403)
  t161 = extract<23:16>(v2403)
  t162 = extract<15:8>(v2403)
  t163 = extract<63:56>(v2059)
  t164 = extract<55:48>(v2059)
  t165 = extract<47:40>(v2059)
  t166 = extract<39:32>(v2059)
  t167 = extract<31:24>(v2059)
  t168 = extract<23:16>(v2059)
  t169 = extract<15:8>(v2059)
  t170 = extract<63:56>(v2049)
  t171 = extract<55:48>(v2049)
  t172 = extract<47:40>(v2049)
  t173 = extract<39:32>(v2049)
  t174 = extract<31:24>(v2049)
  t175 = extract<23:16>(v2049)
  t176 = extract<15:8>(v2049)
  t177 = extract<31:0>(v3527)
  t178 = extract<31:0>(v3612)
  t179 = extract<31:0>(v3687)
  t180 = extract<63:56>(v3672)
  t181 = extract<55:48>(v3672)
  t182 = extract<47:40>(v3672)
  t183 = extract<39:32>(v3672)
  t184 = extract<31:24>(v3672)
  t185 = extract<23:16>(v3672)
  t186 = extract<15:8>(v3672)
  t187 = extract<31:0>(v3772)
  t188 = extract<31:0>(v3883)
  t189 = (v3922 - v3929)
  t190 = (extract<31:0>(v3941) & extract<31:0>(v3864))
  t191 = extract<63:56>(v3944)
  t192 = extract<55:48>(v3944)
  t193 = extract<47:40>(v3944)
  t194 = extract<39:32>(v3944)
  t195 = extract<31:24>(v3943)
  t196 = extract<23:16>(v3943)
  t197 = extract<15:8>(v3943)
  t198 = extract<63:56>(v4851)
  t199 = extract<55:48>(v4851)
  t200 = extract<47:40>(v4851)
  t201 = extract<39:32>(v4851)
  t202 = extract<31:24>(v4851)
  t203 = extract<23:16>(v4851)
  t204 = extract<15:8>(v4851)
  t205 = extract<63:56>(v4864)
  t206 = extract<55:48>(v4864)
  t207 = extract<47:40>(v4864)
  t208 = extract<39:32>(v4864)
  t209 = extract<31:24>(v4864)
  t210 = extract<23:16>(v4864)
  t211 = extract<15:8>(v4864)
  t212 = extract<63:56>(v4879)
  t213 = extract<55:48>(v4879)
  t214 = extract<47:40>(v4879)
  t215 = extract<39:32>(v4879)
  t216 = extract<31:24>(v4879)
  t217 = extract<23:16>(v4879)
  t218 = extract<15:8>(v4879)
  t219 = extract<63:56>(v4892)
  t220 = extract<55:48>(v4892)
  t221 = extract<47:40>(v4892)
  t222 = extract<39:32>(v4892)
  t223 = extract<31:24>(v4892)
  t224 = extract<23:16>(v4892)
  t225 = extract<15:8>(v4892)
  t226 = extract<63:56>(v4516)
  t227 = extract<55:48>(v4516)
  t228 = extract<47:40>(v4516)
  t229 = extract<39:32>(v4516)
  t230 = extract<31:24>(v4516)
  t231 = extract<23:16>(v4516)
  t232 = extract<15:8>(v4516)
  t233 = extract<63:56>((v4905 + v5848))
  t234 = extract<55:48>((v4905 + v5848))
  t235 = extract<47:40>((v4905 + v5848))
  t236 = extract<39:32>((v4905 + v5848))
  t237 = extract<31:24>((v4905 + v5848))
  t238 = extract<23:16>((v4905 + v5848))
  t239 = extract<15:8>((v4905 + v5848))
  t240 = (v4905 + v5848)
  t241 = extract<63:56>(v5848)
  t242 = extract<55:48>(v5848)
  t243 = extract<47:40>(v5848)
  t244 = extract<39:32>(v5848)
  t245 = extract<31:24>(v5848)
  t246 = extract<23:16>(v5848)
  t247 = extract<15:8>(v5848)
  t248 = extract<63:56>(v6414)
  t249 = extract<55:48>(v6414)
  t250 = extract<47:40>(v6414)
  t251 = extract<39:32>(v6414)
  t252 = extract<31:24>(v6414)
  t253 = extract<23:16>(v6414)
  t254 = extract<15:8>(v6414)
  t255 = extract<63:56>(v6501)
  t256 = extract<55:48>(v6501)
  t257 = extract<47:40>(v6501)
  t258 = extract<39:32>(v6501)
  t259 = extract<31:24>(v6501)
  t260 = extract<23:16>(v6501)
  t261 = extract<15:8>(v6501)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd8ae8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412a2fdf: mov rbp, rsp
    rbp = v2770;

    // 0x1412a2fe9: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412a2ff5: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1412a302c: mov rsi, rcx
    rsi = v2865;

    // 0x1412a3033: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1412a3042: mov rax, rdx
    rax = v2792;

    // 0x1412a3065: imul rdx, rsi
    rdx = v2913;

    // 0x1412a30ba: add rsi, rdx
    rsi = v2921;

    // 0x1412a30cf: mov r13, rcx
    r13 = v3044;

    // 0x1412a30db: mov rdx, r9
    rdx = v2880;

    // 0x1412a30de: mov r14, r9
    r14 = v2880;

    // 0x1412a30e4: mov rbx, r9
    rbx = v2880;

    // 0x1412a30f9: mov r11, r9
    r11 = v3099;

    // 0x1412a3107: add r11, rdi
    r11 = v3112;

    // 0x1412a3111: mov rax, r8
    rax = v3124;

    // 0x1412a3118: add rax, r11
    rax = v3116;

    // 0x1412a3135: mov r15, rax
    r15 = v3137;

    // 0x1412a313b: add r15, r15
    r15 = v3165;

    // 0x1412a313e: add rax, r12
    rax = v3161;

    // 0x1412a3141: mov r10, rax
    r10 = v3180;

    // 0x1412a3144: sub rax, r15
    rax = v3180;

    // 0x1412a31a7: mov r9, rcx
    r9 = v3154;

    // 0x1412a31f4: mov r12, qword ptr [rbp - 0x60]
    r12 = v2805;

    // 0x1412a31fe: mov r14, r9
    r14 = v3465;

    // 0x1412a3208: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x1412a320c: mov rax, qword ptr [rax + 0x88]
    rax = v2058;

    // 0x1412a321d: mov r9, rax
    r9 = v3506;

    // 0x1412a3220: mov r11, rax
    r11 = v3506;

    // 0x1412a3223: xor r9, r8
    r9 = t1;

    // 0x1412a3226: imul r9, r8
    r9 = t2;

    // 0x1412a322a: mov rdx, r9
    rdx = v3521;

    // 0x1412a322d: shr rdx, 0x3c
    rdx = t3;

    // 0x1412a3234: mov r13, r12
    r13 = v3474;

    // 0x1412a323b: mov r10, r9
    r10 = v3521;

    // 0x1412a3240: shr r10, cl
    r10 = t4;

    // 0x1412a3243: mov ecx, edx
    rcx = t5;

    // 0x1412a3245: shr r10, cl
    r10 = t6;

    // 0x1412a3255: xor r10, r9
    r10 = t7;

    // 0x1412a3258: imul r10, r8
    r10 = t8;

    // 0x1412a3266: mov r8, r11
    r8 = v3512;

    // 0x1412a3269: xor r8, rdi
    r8 = t9;

    // 0x1412a326c: imul r8, rdi
    r8 = t10;

    // 0x1412a3270: mov rdx, r8
    rdx = v3606;

    // 0x1412a3273: shr rdx, 0x3c
    rdx = t11;

    // 0x1412a3277: mov r9, r8
    r9 = v3606;

    // 0x1412a327c: shr r9, cl
    r9 = t12;

    // 0x1412a327f: mov ecx, edx
    rcx = t13;

    // 0x1412a3281: shr r9, cl
    r9 = t14;

    // 0x1412a3284: xor r9, r8
    r9 = t15;

    // 0x1412a3287: imul r9, rdi
    r9 = t16;

    // 0x1412a328b: xor r9, r10
    r9 = t17;

    // 0x1412a3298: add rdi, r9
    rdi = t18;

    // 0x1412a32a5: mov r9, r11
    r9 = v3512;

    // 0x1412a32a8: mov rbx, r11
    rbx = v3512;

    // 0x1412a32ab: xor r9, r8
    r9 = t19;

    // 0x1412a32ae: imul r9, r8
    r9 = t20;

    // 0x1412a32b2: mov rdx, r9
    rdx = v3681;

    // 0x1412a32b5: shr rdx, 0x3c
    rdx = t21;

    // 0x1412a32b9: mov r11, r9
    r11 = v3681;

    // 0x1412a32be: shr r11, cl
    r11 = t22;

    // 0x1412a32c1: mov ecx, edx
    rcx = t23;

    // 0x1412a32c3: shr r11, cl
    r11 = t24;

    // 0x1412a32c6: xor r11, r9
    r11 = t25;

    // 0x1412a32c9: imul r11, r8
    r11 = t26;

    // 0x1412a32cd: xor r11, r10
    r11 = t27;

    // 0x1412a32da: xor r8, r11
    r8 = t28;

    // 0x1412a32e7: mov r11, rbx
    r11 = v3672;

    // 0x1412a32ea: mov r15, rbx
    r15 = v3672;

    // 0x1412a32f4: xor r11, r9
    r11 = t29;

    // 0x1412a32f7: imul r11, r9
    r11 = t30;

    // 0x1412a32fb: mov rdx, r11
    rdx = v3766;

    // 0x1412a32fe: shr rdx, 0x3c
    rdx = t31;

    // 0x1412a3302: mov rbx, r11
    rbx = v3766;

    // 0x1412a3307: shr rbx, cl
    rbx = t32;

    // 0x1412a330a: mov ecx, edx
    rcx = t33;

    // 0x1412a330c: shr rbx, cl
    rbx = t34;

    // 0x1412a330f: xor rbx, r11
    rbx = t35;

    // 0x1412a3312: imul rbx, r9
    rbx = t36;

    // 0x1412a3316: xor rbx, r10
    rbx = t37;

    // 0x1412a3323: xor rcx, rbx
    rcx = t38;

    // 0x1412a332b: add rsi, r14
    rsi = v3491;

    // 0x1412a3334: or rcx, r8
    rcx = t39;

    // 0x1412a3337: sete bl
    rbx = t40;

    // 0x1412a3344: mov r9, r15
    r9 = v3746;

    // 0x1412a3347: xor r9, r8
    r9 = t41;

    // 0x1412a334a: imul r9, r8
    r9 = t42;

    // 0x1412a334e: mov rdx, r9
    rdx = v3877;

    // 0x1412a3351: shr rdx, 0x3c
    rdx = t43;

    // 0x1412a3355: mov r11, r9
    r11 = v3877;

    // 0x1412a335a: shr r11, cl
    r11 = t44;

    // 0x1412a335d: mov ecx, edx
    rcx = t45;

    // 0x1412a335f: shr r11, cl
    r11 = t46;

    // 0x1412a3362: xor r11, r9
    r11 = t47;

    // 0x1412a3365: imul r11, r8
    r11 = t48;

    // 0x1412a3369: xor r11, r10
    r11 = t49;

    // 0x1412a337f: sete r12b
    r12 = t50;

    // 0x1412a3383: and r12d, ebx
    r12 = t51;

    // 0x1412a3397: mov r15, qword ptr [rbp - 0x68]
    r15 = v2880;

    // 0x1412a339b: mov r10, r15
    r10 = v3964;

    // 0x1412a339e: xor r10, r9
    r10 = v3962;

    // 0x1412a33a5: mov rdx, r10
    rdx = v3975;

    // 0x1412a33b3: mov r8, r10
    r8 = v3975;

    // 0x1412a33d1: mov r9, r15
    r9 = v3964;

    // 0x1412a33d4: xor r9, rbx
    r9 = v4036;

    // 0x1412a33db: mov rdx, r9
    rdx = v4047;

    // 0x1412a33e2: mov r10, r9
    r10 = v4047;

    // 0x1412a33fc: mov r14, r15
    r14 = v3964;

    // 0x1412a33ff: xor r14, rsi
    r14 = v4087;

    // 0x1412a3406: mov rdx, r14
    rdx = v4098;

    // 0x1412a340d: mov r11, r14
    r11 = v4098;

    // 0x1412a3428: mov rdx, r15
    rdx = v3964;

    // 0x1412a342b: xor rdx, rbx
    rdx = v4135;

    // 0x1412a3432: mov r9, rdx
    r9 = v4146;

    // 0x1412a3439: mov r13, rdx
    r13 = v4146;

    // 0x1412a3455: imul rdi, r12
    rdi = t52;

    // 0x1412a3459: mov r14, qword ptr [rbp - 0x60]
    r14 = v2805;

    // 0x1412a3460: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2865;

    // 0x1412a3477: sub r9, rdi
    r9 = t53;

    // 0x1412a347a: imul r9, rcx
    r9 = v4231;

    // 0x1412a34a6: mov rsi, rdx
    rsi = v4301;

    // 0x1412a34e3: mov rdx, rbx
    rdx = v4209;

    // 0x1412a34eb: mov r11, rsi
    r11 = v4303;

    // 0x1412a34ff: mov r8, r15
    r8 = v3964;

    // 0x1412a3502: xor r8, rsi
    r8 = v4403;

    // 0x1412a3509: mov rdx, r8
    rdx = v4414;

    // 0x1412a3510: mov rbx, r8
    rbx = v4414;

    // 0x1412a352b: add r9, rdi
    r9 = t54;

    // 0x1412a352e: mov rax, rbx
    rax = v4458;

    // 0x1412a3531: sub rax, r9
    rax = t55;

    // 0x1412a353e: add rcx, rax
    rcx = t56;

    // 0x1412a3545: add rcx, r9
    rcx = v4476;

    // 0x1412a3548: mov r12, rcx
    r12 = v4508;

    // 0x1412a3555: mov r9, r15
    r9 = v3964;

    // 0x1412a3558: xor r9, r8
    r9 = v4518;

    // 0x1412a355f: mov rdx, r9
    rdx = v4529;

    // 0x1412a3566: mov rsi, r14
    rsi = v4205;

    // 0x1412a356f: mov rdi, r9
    rdi = v4529;

    // 0x1412a358d: mov r9, r15
    r9 = v3964;

    // 0x1412a3590: xor r9, r8
    r9 = v4592;

    // 0x1412a3597: mov rdx, r9
    rdx = v4603;

    // 0x1412a359e: mov r13, r9
    r13 = v4603;

    // 0x1412a35cc: mov r9, r15
    r9 = v3964;

    // 0x1412a35cf: xor r9, rdi
    r9 = v4663;

    // 0x1412a35d6: mov rdx, r9
    rdx = v4674;

    // 0x1412a35dd: mov r10, r9
    r10 = v4674;

    // 0x1412a3603: mov rsi, qword ptr [rbp - 8]
    rsi = v2956;

    // 0x1412a3614: sub rdi, r12
    rdi = t57;

    // 0x1412a3637: mov r14, r15
    r14 = v3964;

    // 0x1412a363a: xor r14, r9
    r14 = v4792;

    // 0x1412a3641: mov rdx, r14
    rdx = v4803;

    // 0x1412a3648: mov rbx, r14
    rbx = v4803;

    // 0x1412a3655: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x1412a3659: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x1412a3660: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1412a366b: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x1412a367a: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x1412a3688: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1412a3696: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x1412a36a1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3216;

    // 0x1412a36a5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3243;

    // 0x1412a36a9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3831;

    // 0x1412a36d0: mov rsi, rdx
    rsi = v4977;

    // 0x1412a36dd: xor r15, rdi
    r15 = v4981;

    // 0x1412a36e4: mov rdx, r15
    rdx = v4990;

    // 0x1412a36eb: mov r9, r15
    r9 = v4990;

    // 0x1412a3710: mov rax, r9
    rax = v5054;

    // 0x1412a3713: mov rsi, r12
    rsi = v4516;

    // 0x1412a371d: sub rax, r12
    rax = t58;

    // 0x1412a3720: mov r13, qword ptr [rbp - 0x20]
    r13 = v4768;

    // 0x1412a3724: sub rax, r13
    rax = v5087;

    // 0x1412a3731: add r15, rax
    r15 = t59;

    // 0x1412a373e: mov r14, r10
    r14 = v4877;

    // 0x1412a3741: mov r8, r10
    r8 = v4877;

    // 0x1412a374b: mov rdx, r8
    rdx = v5128;

    // 0x1412a3752: mov r10, qword ptr [rbp - 0x60]
    r10 = v2805;

    // 0x1412a375f: mov r12, r8
    r12 = v5128;

    // 0x1412a3779: mov r9, r14
    r9 = v5117;

    // 0x1412a3783: mov rdx, r9
    rdx = v5198;

    // 0x1412a378a: mov r11, r9
    r11 = v5198;

    // 0x1412a37af: mov r8, r14
    r8 = v5117;

    // 0x1412a37c0: mov rdx, r8
    rdx = v5275;

    // 0x1412a37c7: mov r9, r8
    r9 = v5275;

    // 0x1412a3800: mov rax, qword ptr [rbp - 0x50]
    rax = v3044;

    // 0x1412a380b: add rdi, rsi
    rdi = v5074;

    // 0x1412a3818: sub r8, rdi
    r8 = t60;

    // 0x1412a383f: mov r9, r14
    r9 = v5414;

    // 0x1412a3846: mov r13, r14
    r13 = v5414;

    // 0x1412a388e: mov r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x1412a389c: mov rdx, rax
    rdx = v5526;

    // 0x1412a38b3: imul r9, rsi
    r9 = v5546;

    // 0x1412a38ea: mov r13, r10
    r13 = v5141;

    // 0x1412a38fd: imul r9, rsi
    r9 = v5623;

    // 0x1412a3904: mov r10, r11
    r10 = v5522;

    // 0x1412a3932: mov rax, qword ptr [rbp - 0xb0]
    rax = v5117;

    // 0x1412a3940: mov rdx, rax
    rdx = v5688;

    // 0x1412a3947: mov rsi, rax
    rsi = v5688;

    // 0x1412a394a: mov r11, rax
    r11 = v5688;

    // 0x1412a395b: mov rdx, qword ptr [rbp - 8]
    rdx = v5491;

    // 0x1412a3973: mov rax, rsi
    rax = v5756;

    // 0x1412a3976: sub rax, qword ptr [rbp - 0xb8]
    rax = t61;

    // 0x1412a397d: sub rax, qword ptr [rbp - 0x20]
    rax = v5776;

    // 0x1412a3981: sub rax, r15
    rax = v5784;

    // 0x1412a3984: sub rax, r8
    rax = v5792;

    // 0x1412a3991: add rcx, rax
    rcx = t62;

    // 0x1412a3994: add rdi, qword ptr [rbp - 0x30]
    rdi = t63;

    // 0x1412a3998: add rdi, r8
    rdi = v5818;

    // 0x1412a39a5: add rax, rdi
    rax = t64;

    // 0x1412a39ac: add rax, rcx
    rax = v5836;

    // 0x1412a39b3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x1412a39c8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4385;

    // 0x1412a39da: sub r14, rcx
    r14 = v5902;

    // 0x1412a39dd: mov rax, qword ptr [rbp - 0x40]
    rax = v4755;

    // 0x1412a39e5: add r14, rcx
    r14 = v5898;

    // 0x1412a39e8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5054;

    // 0x1412a39ec: sub rcx, r14
    rcx = v5926;

    // 0x1412a39fc: mov r15, qword ptr [rbp - 0x10]
    r15 = v5025;

    // 0x1412a3a12: imul rsi, qword ptr [rbp - 0x90]
    rsi = t65;

    // 0x1412a3a24: add r11, rsi
    r11 = t66;

    // 0x1412a3a27: imul r11, qword ptr [rbp - 0x88]
    r11 = v5971;

    // 0x1412a3a2f: sub rsi, r11
    rsi = t67;

    // 0x1412a3a3c: add rcx, rsi
    rcx = t68;

    // 0x1412a3a47: sub rsi, rcx
    rsi = v5983;

    // 0x1412a3a54: add rcx, rsi
    rcx = t69;

    // 0x1412a3a5f: sub rsi, rcx
    rsi = v6016;

    // 0x1412a3a6c: add rcx, rsi
    rcx = t70;

    // 0x1412a3a77: or r15, rax
    r15 = v5912;

    // 0x1412a3a84: mov rax, r13
    rax = v5611;

    // 0x1412a3ac0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4851;

    // 0x1412a3ac7: imul rax, rcx
    rax = t71;

    // 0x1412a3acb: sub rcx, r8
    rcx = t72;

    // 0x1412a3ad8: add rcx, r13
    rcx = t73;

    // 0x1412a3aed: or r9, rdx
    r9 = v5896;

    // 0x1412a3af0: or r9, r15
    r9 = v6082;

    // 0x1412a3af3: mov r12, r9
    r12 = v6208;

    // 0x1412a3afa: sub rax, r8
    rax = t74;

    // 0x1412a3afd: sub rax, r12
    rax = v6221;

    // 0x1412a3b00: add rax, r13
    rax = t75;

    // 0x1412a3b03: sub rcx, r12
    rcx = v6175;

    // 0x1412a3b06: add r12, r8
    r12 = v6149;

    // 0x1412a3b09: mov r13, qword ptr [rbp - 0x28]
    r13 = v5379;

    // 0x1412a3b11: sub rcx, rax
    rcx = v6245;

    // 0x1412a3b14: add r12, rax
    r12 = v6253;

    // 0x1412a3b24: mov rbx, qword ptr [rbp - 8]
    rbx = v5727;

    // 0x1412a3b2c: add rax, rcx
    rax = v6285;

    // 0x1412a3b2f: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x1412a3b38: mov r8, r13
    r8 = v6261;

    // 0x1412a3b3b: or r8, rbx
    r8 = v6293;

    // 0x1412a3b3e: or r8, r9
    r8 = v6208;

    // 0x1412a3b4b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4864;

    // 0x1412a3b52: imul rax, rcx
    rax = t76;

    // 0x1412a3b56: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3672;

    // 0x1412a3b5d: sub rcx, rdi
    rcx = t77;

    // 0x1412a3b64: sub rax, rdi
    rax = t78;

    // 0x1412a3b67: sub rax, r9
    rax = v6358;

    // 0x1412a3b6a: sub rcx, r9
    rcx = v6346;

    // 0x1412a3b6d: add r9, rdi
    r9 = v6344;

    // 0x1412a3b74: add r9, rax
    r9 = v6382;

    // 0x1412a3b77: sub rcx, rax
    rcx = v6374;

    // 0x1412a3b7e: add rcx, r9
    rcx = v6394;

    // 0x1412a3b86: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2824;

    // 0x1412a3b8d: mov rax, r9
    rax = v6433;

    // 0x1412a3b90: or rax, r13
    rax = v6261;

    // 0x1412a3b93: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4350;

    // 0x1412a3b9a: or rax, rdi
    rax = v6444;

    // 0x1412a3b9d: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4321;

    // 0x1412a3ba7: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4288;

    // 0x1412a3bb1: or rax, rbx
    rax = v6464;

    // 0x1412a3bb4: or rax, r15
    rax = v6471;

    // 0x1412a3bc1: imul rcx, rax
    rcx = v6485;

    // 0x1412a3bd2: imul rax, qword ptr [rbp - 0x98]
    rax = v3672;

    // 0x1412a3bf8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4879;

    // 0x1412a3bff: imul rax, rcx
    rax = t79;

    // 0x1412a3c03: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6102;

    // 0x1412a3c07: sub rcx, rdx
    rcx = t80;

    // 0x1412a3c14: add rcx, r9
    rcx = t81;

    // 0x1412a3c1b: or r10, r15
    r10 = v6082;

    // 0x1412a3c22: sub rax, r10
    rax = v6548;

    // 0x1412a3c25: sub rax, rdx
    rax = t82;

    // 0x1412a3c28: add rax, r9
    rax = t83;

    // 0x1412a3c2b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5379;

    // 0x1412a3c33: sub rcx, rax
    rcx = v6564;

    // 0x1412a3c36: sub rcx, r10
    rcx = v6615;

    // 0x1412a3c39: add r10, rdx
    r10 = v6552;

    // 0x1412a3c3c: add r10, rax
    r10 = v6631;

    // 0x1412a3c4c: mov r10, qword ptr [rbp - 8]
    r10 = v5727;

    // 0x1412a3c54: add rax, rcx
    rax = v6659;

    // 0x1412a3c69: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3465;

    // 0x1412a3c74: mov r9, qword ptr [rbp - 0x68]
    r9 = v2880;

    // 0x1412a3c78: sub rcx, r9
    rcx = v6684;

    // 0x1412a3c7b: imul rcx, qword ptr [rbp - 0x88]
    rcx = v6692;

    // 0x1412a3c83: sub rax, r9
    rax = v6686;

    // 0x1412a3c8e: add rax, rcx
    rax = v6700;

    // 0x1412a3c9f: add r9, rax
    r9 = v6724;

    // 0x1412a3cac: add r9, r15
    r9 = v6738;

    // 0x1412a3caf: sub rcx, r15
    rcx = v6746;

    // 0x1412a3cb2: sub rax, r15
    rax = v6754;

    // 0x1412a3cb9: add r9, rcx
    r9 = v6766;

    // 0x1412a3cbc: sub rax, rcx
    rax = v6782;

    // 0x1412a3cc3: add rax, r9
    rax = v6794;

    // 0x1412a3cce: mov rax, qword ptr [rbp - 0xd8]
    rax = v4892;

    // 0x1412a3cd5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x1412a3cd9: sub rax, rdx
    rax = t84;

    // 0x1412a3cdc: mov r9, qword ptr [rbp - 0x10]
    r9 = v6122;

    // 0x1412a3ce0: sub rax, r9
    rax = t85;

    // 0x1412a3ce3: mov rcx, rax
    rcx = v6847;

    // 0x1412a3cf0: add rax, rcx
    rax = t86;

    // 0x1412a3d07: add rax, r8
    rax = v6881;

    // 0x1412a3d12: mov r8, qword ptr [rbp - 0x20]
    r8 = v5948;

    // 0x1412a3d20: sub rcx, r14
    rcx = v6910;

    // 0x1412a3d23: sub rcx, r8
    rcx = v6912;

    // 0x1412a3d2a: mov rax, qword ptr [rbp - 0x58]
    rax = v5756;

    // 0x1412a3d2e: sub rax, r14
    rax = v6932;

    // 0x1412a3d31: sub rax, r8
    rax = v6934;

    // 0x1412a3d34: sub rax, rcx
    rax = v6942;

    // 0x1412a3d37: mov rdx, rax
    rdx = v6950;

    // 0x1412a3d47: add r14, qword ptr [rbp - 0x30]
    r14 = v4838;

    // 0x1412a3d4b: add r14, r8
    r14 = v6970;

    // 0x1412a3d4e: add r14, rcx
    r14 = v6978;

    // 0x1412a3d62: add rcx, rax
    rcx = v6996;

    // 0x1412a3d77: imul rax, qword ptr [rbp - 0x90]
    rax = t87;

    // 0x1412a3d7f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6067;

    // 0x1412a3d83: sub rsi, rdx
    rsi = v6049;

    // 0x1412a3d90: add rcx, rsi
    rcx = t88;

    // 0x1412a3d97: sub rsi, rcx
    rsi = v7035;

    // 0x1412a3da4: add rdi, rsi
    rdi = t89;

    // 0x1412a3dab: add r11, rax
    r11 = t90;

    // 0x1412a3dae: add r11, qword ptr [rbp - 0x50]
    r11 = v7079;

    // 0x1412a3db2: add r11, qword ptr [rbp - 0x48]
    r11 = v7087;

    // 0x1412a3db6: add r11, rdx
    r11 = v7095;

    // 0x1412a3db9: add r11, rcx
    r11 = v7103;

    // 0x1412a3dbc: add r11, rdi
    r11 = v7111;

    // 0x1412a3dc9: add rax, r11
    rax = t91;

    // 0x1412a3dcc: add rax, qword ptr [rbp - 0x70]
    rax = t92;

    // 0x1412a3dd7: pop rbp
    rbp = v2057;

    // 0x14042f6c6: mov rsp, r12
    rsp = v6307;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6299;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6414;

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
    rsi = v6501;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6663;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6814;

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
    rdx = v6889;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042f6d6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t93;
    *(uint8_t*)0x7fff001fee4e = t94;
    *(uint8_t*)0x7fff001fee4d = t95;
    *(uint8_t*)0x7fff001fee4c = t96;
    *(uint8_t*)0x7fff001fee4b = t97;
    *(uint8_t*)0x7fff001fee4a = t98;
    *(uint8_t*)0x7fff001fee49 = t99;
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
    *(uint8_t*)0x7fff001fee77 = t100;
    *(uint8_t*)0x7fff001fee76 = t101;
    *(uint8_t*)0x7fff001fee75 = t102;
    *(uint8_t*)0x7fff001fee74 = t103;
    *(uint8_t*)0x7fff001fee73 = t104;
    *(uint8_t*)0x7fff001fee72 = t105;
    *(uint8_t*)0x7fff001fee71 = t106;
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
    *(uint8_t*)0x7fff001fee97 = t107;
    *(uint8_t*)0x7fff001fee96 = t108;
    *(uint8_t*)0x7fff001fee95 = t109;
    *(uint8_t*)0x7fff001fee94 = t110;
    *(uint8_t*)0x7fff001fee93 = t111;
    *(uint8_t*)0x7fff001fee92 = t112;
    *(uint8_t*)0x7fff001fee91 = t113;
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
    *(uint8_t*)0x7fff001feecf = t114;
    *(uint8_t*)0x7fff001feece = t115;
    *(uint8_t*)0x7fff001feecd = t116;
    *(uint8_t*)0x7fff001feecc = t117;
    *(uint8_t*)0x7fff001feecb = t118;
    *(uint8_t*)0x7fff001feeca = t119;
    *(uint8_t*)0x7fff001feec9 = t120;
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
    *(uint8_t*)0x7fff001fee27 = t121;
    *(uint8_t*)0x7fff001fee26 = t122;
    *(uint8_t*)0x7fff001fee25 = t123;
    *(uint8_t*)0x7fff001fee24 = t124;
    *(uint8_t*)0x7fff001fee23 = t125;
    *(uint8_t*)0x7fff001fee22 = t126;
    *(uint8_t*)0x7fff001fee21 = t127;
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
    *(uint8_t*)0x7fff001fef2f = t128;
    *(uint8_t*)0x7fff001fef2e = t129;
    *(uint8_t*)0x7fff001fef2d = t130;
    *(uint8_t*)0x7fff001fef2c = t131;
    *(uint8_t*)0x7fff001fef2b = t132;
    *(uint8_t*)0x7fff001fef2a = t133;
    *(uint8_t*)0x7fff001fef29 = t134;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t135;
    *(uint8_t*)0x7fff001fef3e = t136;
    *(uint8_t*)0x7fff001fef3d = t137;
    *(uint8_t*)0x7fff001fef3c = t138;
    *(uint8_t*)0x7fff001fef3b = t139;
    *(uint8_t*)0x7fff001fef3a = t140;
    *(uint8_t*)0x7fff001fef39 = t141;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t142;
    *(uint8_t*)0x7fff001fef46 = t143;
    *(uint8_t*)0x7fff001fef45 = t144;
    *(uint8_t*)0x7fff001fef44 = t145;
    *(uint8_t*)0x7fff001fef43 = t146;
    *(uint8_t*)0x7fff001fef42 = t147;
    *(uint8_t*)0x7fff001fef41 = t148;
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
    *(uint8_t*)0x7fff001fef67 = t149;
    *(uint8_t*)0x7fff001fef66 = t150;
    *(uint8_t*)0x7fff001fef65 = t151;
    *(uint8_t*)0x7fff001fef64 = t152;
    *(uint8_t*)0x7fff001fef63 = t153;
    *(uint8_t*)0x7fff001fef62 = t154;
    *(uint8_t*)0x7fff001fef61 = t155;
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
    *(uint8_t*)0x7fff001fef97 = t156;
    *(uint8_t*)0x7fff001fef96 = t157;
    *(uint8_t*)0x7fff001fef95 = t158;
    *(uint8_t*)0x7fff001fef94 = t159;
    *(uint8_t*)0x7fff001fef93 = t160;
    *(uint8_t*)0x7fff001fef92 = t161;
    *(uint8_t*)0x7fff001fef91 = t162;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t163;
    *(uint8_t*)0x7fff001fef9e = t164;
    *(uint8_t*)0x7fff001fef9d = t165;
    *(uint8_t*)0x7fff001fef9c = t166;
    *(uint8_t*)0x7fff001fef9b = t167;
    *(uint8_t*)0x7fff001fef9a = t168;
    *(uint8_t*)0x7fff001fef99 = t169;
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
    *(uint8_t*)0x7fff001fefb7 = t170;
    *(uint8_t*)0x7fff001fefb6 = t171;
    *(uint8_t*)0x7fff001fefb5 = t172;
    *(uint8_t*)0x7fff001fefb4 = t173;
    *(uint8_t*)0x7fff001fefb3 = t174;
    *(uint8_t*)0x7fff001fefb2 = t175;
    *(uint8_t*)0x7fff001fefb1 = t176;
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

    // 0x140429731: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd8af9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd8b0a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412a2fde: push rbp
    *(uint8_t*)0x7fff001fee37 = t149;
    *(uint8_t*)0x7fff001fee36 = t150;
    *(uint8_t*)0x7fff001fee35 = t151;
    *(uint8_t*)0x7fff001fee34 = t152;
    *(uint8_t*)0x7fff001fee33 = t153;
    *(uint8_t*)0x7fff001fee32 = t154;
    *(uint8_t*)0x7fff001fee31 = t155;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412a2ff1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1412a3009: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1283f2f2a446d8c7;

    // 0x1412a300f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2824;

    // 0x1412a3020: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x1412a3026: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1283f2f2a446d8c8;

    // 0x1412a302f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x1412a3073: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xff0a81ecdf60c51d;

    // 0x1412a3087: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xff0a81ecdf60c51e;

    // 0x1412a308e: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2956;

    // 0x1412a309f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x7b;
    *(uint8_t*)0x7fff001fedd6 = 0xf1;
    *(uint8_t*)0x7fff001fedd5 = 0xd1;
    *(uint8_t*)0x7fff001fedd4 = 0x3e;
    *(uint8_t*)0x7fff001fedd3 = 0x86;
    *(uint8_t*)0x7fff001fedd2 = 0x74;
    *(uint8_t*)0x7fff001fedd1 = 0x75;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1412a30c9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9e8e194bb691e862;

    // 0x1412a30d2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3044;

    // 0x1412a30e7: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2880;

    // 0x1412a3162: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3216;

    // 0x1412a316d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3243;

    // 0x1412a3174: cmp rax, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a31b0: cmp rdi, r11
    *(bytes<0>*)<sym> = v3112;

    // 0x1412a31b6: cmp rcx, r11
    *(bytes<0>*)<sym> = v3154;

    // 0x1412a31d3: cmp r10, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a3201: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x1c;
    *(uint8_t*)0x7fff001fed3e = 0x18;
    *(uint8_t*)0x7fff001fed3d = 0xdc;
    *(uint8_t*)0x7fff001fed3c = 0x85;
    *(uint8_t*)0x7fff001fed3b = 0x17;
    *(uint8_t*)0x7fff001fed3a = 0xcf;
    *(uint8_t*)0x7fff001fed39 = 0x9c;
    *(uint64_t*)0x7fff001fed38 = v3465;

    // 0x1412a3243: mov ecx, edx
    *(bytes<0>*)<sym> = t177;

    // 0x1412a327f: mov ecx, edx
    *(bytes<0>*)<sym> = t178;

    // 0x1412a32c1: mov ecx, edx
    *(bytes<0>*)<sym> = t179;

    // 0x1412a32ed: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t180;
    *(uint8_t*)0x7fff001fed9e = t181;
    *(uint8_t*)0x7fff001fed9d = t182;
    *(uint8_t*)0x7fff001fed9c = t183;
    *(uint8_t*)0x7fff001fed9b = t184;
    *(uint8_t*)0x7fff001fed9a = t185;
    *(uint8_t*)0x7fff001fed99 = t186;
    *(uint64_t*)0x7fff001fed98 = v3672;

    // 0x1412a330a: mov ecx, edx
    *(bytes<0>*)<sym> = t187;

    // 0x1412a332e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3831;

    // 0x1412a335d: mov ecx, edx
    *(bytes<0>*)<sym> = t188;

    // 0x1412a3376: cmp r11, rax
    *(bytes<0>*)<sym> = t189;

    // 0x1412a3383: and r12d, ebx
    *(bytes<0>*)<sym> = t190;

    // 0x1412a3386: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t191;
    *(uint8_t*)0x7fff001feda6 = t192;
    *(uint8_t*)0x7fff001feda5 = t193;
    *(uint8_t*)0x7fff001feda4 = t194;
    *(uint8_t*)0x7fff001feda3 = t195;
    *(uint8_t*)0x7fff001feda2 = t196;
    *(uint8_t*)0x7fff001feda1 = t197;
    *(uint64_t*)0x7fff001feda0 = v3944;

    // 0x1412a3466: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4211;

    // 0x1412a3495: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xec4d227e7ac68cb1;

    // 0x1412a349c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4288;

    // 0x1412a34bb: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4321;

    // 0x1412a34d6: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4350;

    // 0x1412a34f1: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4385;

    // 0x1412a3527: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v4458;

    // 0x1412a361a: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4755;

    // 0x1412a3622: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4768;

    // 0x1412a365c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x1;
    *(uint8_t*)0x7fff001fee06 = 0x1d;
    *(uint8_t*)0x7fff001fee05 = 0x3a;
    *(uint8_t*)0x7fff001fee04 = 0x95;
    *(uint8_t*)0x7fff001fee03 = 0xb3;
    *(uint8_t*)0x7fff001fee02 = 0x43;
    *(uint8_t*)0x7fff001fee01 = 0x8f;
    *(uint64_t*)0x7fff001fee00 = v4838;

    // 0x1412a3664: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t198;
    *(uint8_t*)0x7fff001fed76 = t199;
    *(uint8_t*)0x7fff001fed75 = t200;
    *(uint8_t*)0x7fff001fed74 = t201;
    *(uint8_t*)0x7fff001fed73 = t202;
    *(uint8_t*)0x7fff001fed72 = t203;
    *(uint8_t*)0x7fff001fed71 = t204;
    *(uint64_t*)0x7fff001fed70 = v4851;

    // 0x1412a366f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t205;
    *(uint8_t*)0x7fff001fed6e = t206;
    *(uint8_t*)0x7fff001fed6d = t207;
    *(uint8_t*)0x7fff001fed6c = t208;
    *(uint8_t*)0x7fff001fed6b = t209;
    *(uint8_t*)0x7fff001fed6a = t210;
    *(uint8_t*)0x7fff001fed69 = t211;
    *(uint64_t*)0x7fff001fed68 = v4864;

    // 0x1412a3681: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t212;
    *(uint8_t*)0x7fff001fed66 = t213;
    *(uint8_t*)0x7fff001fed65 = t214;
    *(uint8_t*)0x7fff001fed64 = t215;
    *(uint8_t*)0x7fff001fed63 = t216;
    *(uint8_t*)0x7fff001fed62 = t217;
    *(uint8_t*)0x7fff001fed61 = t218;
    *(uint64_t*)0x7fff001fed60 = v4879;

    // 0x1412a368f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t219;
    *(uint8_t*)0x7fff001fed5e = t220;
    *(uint8_t*)0x7fff001fed5d = t221;
    *(uint8_t*)0x7fff001fed5c = t222;
    *(uint8_t*)0x7fff001fed5b = t223;
    *(uint8_t*)0x7fff001fed5a = t224;
    *(uint8_t*)0x7fff001fed59 = t225;
    *(uint64_t*)0x7fff001fed58 = v4892;

    // 0x1412a369d: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4905;

    // 0x1412a36ad: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v4922;

    // 0x1412a36ca: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf82d97e2360b8756;

    // 0x1412a36fe: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5025;

    // 0x1412a370c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5054;

    // 0x1412a3716: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t226;
    *(uint8_t*)0x7fff001fed7e = t227;
    *(uint8_t*)0x7fff001fed7d = t228;
    *(uint8_t*)0x7fff001fed7c = t229;
    *(uint8_t*)0x7fff001fed7b = t230;
    *(uint8_t*)0x7fff001fed7a = t231;
    *(uint8_t*)0x7fff001fed79 = t232;
    *(uint64_t*)0x7fff001fed78 = v4516;

    // 0x1412a37b2: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v5117;

    // 0x1412a381f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5379;

    // 0x1412a3870: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6dfb5b7c4a5ba999;

    // 0x1412a3876: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5491;

    // 0x1412a38d8: mov dword ptr [r13 + rcx], r9d
    *(uint8_t*)0x7fff001fed8b = 0xf8;
    *(uint8_t*)0x7fff001fed8a = 0x48;
    *(uint32_t*)0x7fff001fed88 = 0xf8482b12;

    // 0x1412a3923: mov word ptr [r9 + rcx], dx
    *(uint8_t*)0x7fff001fed89 = 0x6f;
    *(uint8_t*)0x7fff001fed88 = 0x1a;
    *(uint16_t*)0x7fff001fed88 = 0x6f1a;

    // 0x1412a3961: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5727;

    // 0x1412a396f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x83;
    *(uint8_t*)0x7fff001fedde = 0x28;
    *(uint8_t*)0x7fff001feddd = 0x1e;
    *(uint8_t*)0x7fff001feddc = 0x6;
    *(uint8_t*)0x7fff001feddb = 0x65;
    *(uint8_t*)0x7fff001fedda = 0x80;
    *(uint8_t*)0x7fff001fedd9 = 0xc9;
    *(uint64_t*)0x7fff001fedd8 = v5756;

    // 0x1412a39af: add qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t233;
    *(uint8_t*)0x7fff001fedc6 = t234;
    *(uint8_t*)0x7fff001fedc5 = t235;
    *(uint8_t*)0x7fff001fedc4 = t236;
    *(uint8_t*)0x7fff001fedc3 = t237;
    *(uint8_t*)0x7fff001fedc2 = t238;
    *(uint8_t*)0x7fff001fedc1 = t239;
    *(uint64_t*)0x7fff001fedc0 = t240;

    // 0x1412a39b7: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t241;
    *(uint8_t*)0x7fff001fee46 = t242;
    *(uint8_t*)0x7fff001fee45 = t243;
    *(uint8_t*)0x7fff001fee44 = t244;
    *(uint8_t*)0x7fff001fee43 = t245;
    *(uint8_t*)0x7fff001fee42 = t246;
    *(uint8_t*)0x7fff001fee41 = t247;
    *(uint64_t*)0x7fff001fee40 = v5848;

    // 0x1412a3a04: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5948;

    // 0x1412a3a43: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6001;

    // 0x1412a3a5b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6034;

    // 0x1412a3a73: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6067;

    // 0x1412a3a97: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xe8;
    *(uint8_t*)0x7fff001fedf6 = 0x4d;
    *(uint8_t*)0x7fff001fedf5 = 0x53;
    *(uint8_t*)0x7fff001fedf4 = 0x7f;
    *(uint8_t*)0x7fff001fedf3 = 0x7c;
    *(uint8_t*)0x7fff001fedf2 = 0x30;
    *(uint8_t*)0x7fff001fedf1 = 0x2d;
    *(uint64_t*)0x7fff001fedf0 = v6102;

    // 0x1412a3aa8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x82;
    *(uint8_t*)0x7fff001fee26 = 0x27;
    *(uint8_t*)0x7fff001fee25 = 0x19;
    *(uint8_t*)0x7fff001fee24 = 0x7f;
    *(uint8_t*)0x7fff001fee23 = 0x7b;
    *(uint8_t*)0x7fff001fee22 = 0x87;
    *(uint8_t*)0x7fff001fee21 = 0x64;
    *(uint64_t*)0x7fff001fee20 = v6122;

    // 0x1412a3b33: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v6299;

    // 0x1412a3b81: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
    *(uint64_t*)0x7fff001fee70 = v6414;

    // 0x1412a3bda: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t255;
    *(uint8_t*)0x7fff001feece = t256;
    *(uint8_t*)0x7fff001feecd = t257;
    *(uint8_t*)0x7fff001feecc = t258;
    *(uint8_t*)0x7fff001feecb = t259;
    *(uint8_t*)0x7fff001feeca = t260;
    *(uint8_t*)0x7fff001feec9 = t261;
    *(uint64_t*)0x7fff001feec8 = v6501;

    // 0x1412a3c57: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6663;

    // 0x1412a3cc6: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x1c;
    *(uint8_t*)0x7fff001fef36 = 0x18;
    *(uint8_t*)0x7fff001fef35 = 0xdc;
    *(uint8_t*)0x7fff001fef34 = 0x85;
    *(uint8_t*)0x7fff001fef33 = 0x17;
    *(uint8_t*)0x7fff001fef32 = 0xcf;
    *(uint8_t*)0x7fff001fef31 = 0x9c;
    *(uint64_t*)0x7fff001fef30 = v6814;

    // 0x1412a3d0a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf1;
    *(uint64_t*)0x7fff001fefb0 = v6889;

    // 0x1412a3d65: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xb8;
    *(uint8_t*)0x7fff001fefde = 0x67;
    *(uint8_t*)0x7fff001fefdd = 0x21;
    *(uint8_t*)0x7fff001fefdc = 0x44;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xc;
    *(uint8_t*)0x7fff001fefd9 = 0x75;
    *(uint64_t*)0x7fff001fefd8 = v7008;

    // 0x14042f6c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xf6;
    *(uint64_t*)0x7fff001fee38 = 0x14042f6ce;

    // 0x14042f6d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xf6;
    *(uint64_t*)0x7fff001feff8 = 0x14042f6da;

    // 0x1c18dc8517cfb4b7: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = 0xd;
```
