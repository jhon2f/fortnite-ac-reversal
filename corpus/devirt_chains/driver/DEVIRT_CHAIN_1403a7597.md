# Devirtualized pseudocode — chain driver_1403a7597

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a7597` |
| seed | `0xd66f17b0c00a0978` |
| insns_emulated | `10000` |
| expected_insns | `747` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590fd9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 719 |
| raw mem_writes | 19326 |
| stmts after lifting | 20045 |
| constant-only writes before fold | 19444 |
| constant-only writes after fold  | 19444 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 18930 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.77 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590fda0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v2996 * v2994)
    t4 = (v2998 + v2403)
    t5 = (v3748 ^ v3744)
    t6 = (v3750 * v3744)
    t7 = (v3761 >> 0x3c)
    t8 = (v3770 >> 0x20)
    t9 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t10 = (v3788 ^ v3786)
   t11 = (v3792 * v3786)
   t12 = (v3803 >> 0x3c)
   t13 = (v3812 >> 0x20)
   t14 = (v3814 >> (zext<64>(extract<7:0>(v3805)) & 0x3f))
   t15 = (v3779 ^ v3757)
   t16 = (v3828 * v3744)
   t17 = (v3821 ^ v3799)
   t18 = (v3839 * v3786)
   t19 = (v3852 ^ v3850)
   t20 = (v3854 * v3850)
   t21 = (v3865 >> 0x3c)
   t22 = (v3874 >> 0x20)
   t23 = (v3876 >> (zext<64>(extract<7:0>(v3867)) & 0x3f))
   t24 = (v3883 ^ v3861)
   t25 = (v3890 * v3850)
   t26 = (v3897 ^ v3846)
   t27 = (v3910 ^ v3908)
   t28 = (v3912 * v3908)
   t29 = (v3923 >> 0x3c)
   t30 = (v3932 >> 0x20)
   t31 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t32 = (v3948 ^ v3901)
   t33 = (v3941 ^ v3919)
   t34 = (v3957 * v3908)
   t35 = (v3964 ^ v3846)
   t36 = (v3975 ^ v3968)
   t37 = (v3835 ^ v3846)
   t38 = (v4002 + v3984)
   t39 = (v3977 | v3950)
   t40 = concat(0x0, ((v4024 == 1) ? 0x1 : 0x0))
   t41 = (v4030 ^ v4028)
   t42 = (v4032 * v4028)
   t43 = (v4043 >> 0x3c)
   t44 = (v4052 >> 0x20)
   t45 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t46 = (v4061 ^ v4039)
   t47 = (v4068 * v4028)
   t48 = (v4075 ^ v3846)
   t49 = concat(0x0, ((v4101 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4149)
   t51 = (v4004 * v4157)
   t52 = (v4334 - v4317)
   t53 = (v4357 + v4317)
   t54 = (v4553 - v4545)
   t55 = (v4563 + v4555)
   t56 = (v4783 - v4577)
   t57 = (v4991 - v4577)
   t58 = (v4993 - v4806)
   t59 = (v5009 + v5001)
   t60 = (v5219 + v4577)
   t61 = (v5229 - v5221)
   t62 = (v5409 - v4577)
   t63 = (v5416 - v4806)
   t64 = (v5432 - v5252)
   t65 = (v5448 + v5440)
   t66 = (v5221 + v2805)
   t67 = (v5458 + v5252)
   t68 = (v5466 + v5478)
   t69 = (v5631 * v5639)
   t70 = (v5641 + v5645)
   t71 = (v5645 - v5666)
   t72 = (v5676 + v5668)
   t73 = (v5678 + v4527)
   t74 = (v5706 - v5698)
   t75 = (v4984 - v5698)
   t76 = (v5722 - v5718)
   t77 = (v5738 + v5730)
   t78 = (v5889 * v5639)
   t79 = (v5926 + v5891)
   t80 = (v5891 - v5936)
   t81 = (v5948 + v5940)
   t82 = (v5971 * v5973)
   t83 = (v5985 * v5979)
   t84 = (v5992 + v5975)
   t85 = (v6006 * v5973)
   t86 = (v5979 * v6012)
   t87 = (v6008 + v6014)
   t88 = (v6014 + v3002)
   t89 = (v6004 + v6034)
   t90 = (v6026 - v6034)
   t91 = (v6054 + v6038)
   t92 = (v6216 - v6214)
   t93 = (v6226 + v6214)
   t94 = (v5698 + v2805)
   t95 = (v6300 + v5718)
   t96 = (v6316 + v6308)
   t97 = (v6355 + v6347)
   t98 = (v6347 - v6365)
   t99 = (v6377 + v6369)
  t100 = (v6391 + v5936)
  t101 = (v6401 + v6365)
  t102 = (v6409 + v6387)
  t103 = (v6425 + v6417)
  t104 = (v6427 + v6068)
  t105 = extract<63:56>(v2048)
  t106 = extract<55:48>(v2048)
  t107 = extract<47:40>(v2048)
  t108 = extract<39:32>(v2048)
  t109 = extract<31:24>(v2048)
  t110 = extract<23:16>(v2048)
  t111 = extract<15:8>(v2048)
  t112 = extract<63:56>(v2050)
  t113 = extract<55:48>(v2050)
  t114 = extract<47:40>(v2050)
  t115 = extract<39:32>(v2050)
  t116 = extract<31:24>(v2050)
  t117 = extract<23:16>(v2050)
  t118 = extract<15:8>(v2050)
  t119 = extract<63:56>(v2054)
  t120 = extract<55:48>(v2054)
  t121 = extract<47:40>(v2054)
  t122 = extract<39:32>(v2054)
  t123 = extract<31:24>(v2054)
  t124 = extract<23:16>(v2054)
  t125 = extract<15:8>(v2054)
  t126 = extract<63:56>(v2058)
  t127 = extract<55:48>(v2058)
  t128 = extract<47:40>(v2058)
  t129 = extract<39:32>(v2058)
  t130 = extract<31:24>(v2058)
  t131 = extract<23:16>(v2058)
  t132 = extract<15:8>(v2058)
  t133 = extract<63:56>(v2056)
  t134 = extract<55:48>(v2056)
  t135 = extract<47:40>(v2056)
  t136 = extract<39:32>(v2056)
  t137 = extract<31:24>(v2056)
  t138 = extract<23:16>(v2056)
  t139 = extract<15:8>(v2056)
  t140 = extract<63:56>(v2051)
  t141 = extract<55:48>(v2051)
  t142 = extract<47:40>(v2051)
  t143 = extract<39:32>(v2051)
  t144 = extract<31:24>(v2051)
  t145 = extract<23:16>(v2051)
  t146 = extract<15:8>(v2051)
  t147 = extract<63:56>(v2053)
  t148 = extract<55:48>(v2053)
  t149 = extract<47:40>(v2053)
  t150 = extract<39:32>(v2053)
  t151 = extract<31:24>(v2053)
  t152 = extract<23:16>(v2053)
  t153 = extract<15:8>(v2053)
  t154 = extract<63:56>(v2055)
  t155 = extract<55:48>(v2055)
  t156 = extract<47:40>(v2055)
  t157 = extract<39:32>(v2055)
  t158 = extract<31:24>(v2055)
  t159 = extract<23:16>(v2055)
  t160 = extract<15:8>(v2055)
  t161 = extract<63:56>(v2057)
  t162 = extract<55:48>(v2057)
  t163 = extract<47:40>(v2057)
  t164 = extract<39:32>(v2057)
  t165 = extract<31:24>(v2057)
  t166 = extract<23:16>(v2057)
  t167 = extract<15:8>(v2057)
  t168 = extract<63:56>(v2403)
  t169 = extract<55:48>(v2403)
  t170 = extract<47:40>(v2403)
  t171 = extract<39:32>(v2403)
  t172 = extract<31:24>(v2403)
  t173 = extract<23:16>(v2403)
  t174 = extract<15:8>(v2403)
  t175 = extract<63:56>(v2059)
  t176 = extract<55:48>(v2059)
  t177 = extract<47:40>(v2059)
  t178 = extract<39:32>(v2059)
  t179 = extract<31:24>(v2059)
  t180 = extract<23:16>(v2059)
  t181 = extract<15:8>(v2059)
  t182 = extract<63:56>(v2049)
  t183 = extract<55:48>(v2049)
  t184 = extract<47:40>(v2049)
  t185 = extract<39:32>(v2049)
  t186 = extract<31:24>(v2049)
  t187 = extract<23:16>(v2049)
  t188 = extract<15:8>(v2049)
  t189 = extract<63:56>(v2818)
  t190 = extract<55:48>(v2818)
  t191 = extract<47:40>(v2818)
  t192 = extract<39:32>(v2818)
  t193 = extract<31:24>(v2818)
  t194 = extract<23:16>(v2818)
  t195 = extract<15:8>(v2818)
  t196 = extract<63:56>(v2831)
  t197 = extract<55:48>(v2831)
  t198 = extract<47:40>(v2831)
  t199 = extract<39:32>(v2831)
  t200 = extract<31:24>(v2831)
  t201 = extract<23:16>(v2831)
  t202 = extract<15:8>(v2831)
  t203 = extract<63:56>(v3002)
  t204 = extract<55:48>(v3002)
  t205 = extract<47:40>(v3002)
  t206 = extract<39:32>(v3002)
  t207 = extract<31:24>(v3002)
  t208 = extract<23:16>(v3002)
  t209 = extract<15:8>(v3002)
  t210 = extract<63:56>(v3023)
  t211 = extract<55:48>(v3023)
  t212 = extract<47:40>(v3023)
  t213 = extract<39:32>(v3023)
  t214 = extract<31:24>(v3023)
  t215 = extract<23:16>(v3023)
  t216 = extract<15:8>(v3023)
  t217 = extract<63:56>(v3036)
  t218 = extract<55:48>(v3036)
  t219 = extract<47:40>(v3036)
  t220 = extract<39:32>(v3036)
  t221 = extract<31:24>(v3036)
  t222 = extract<23:16>(v3036)
  t223 = extract<15:8>(v3036)
  t224 = extract<63:56>(v3984)
  t225 = extract<55:48>(v3984)
  t226 = extract<47:40>(v3984)
  t227 = extract<39:32>(v3984)
  t228 = extract<31:24>(v3984)
  t229 = extract<23:16>(v3984)
  t230 = extract<15:8>(v3984)
  t231 = (v4079 - v4086)
  t232 = (extract<31:0>(v4105) & extract<31:0>(v4026))
  t233 = extract<63:56>(v4150)
  t234 = extract<55:48>(v4150)
  t235 = extract<47:40>(v4150)
  t236 = extract<39:32>(v4150)
  t237 = extract<31:24>(v4149)
  t238 = extract<23:16>(v4149)
  t239 = extract<15:8>(v4149)
  t240 = extract<63:56>(v5488)
  t241 = extract<55:48>(v5488)
  t242 = extract<47:40>(v5488)
  t243 = extract<39:32>(v5488)
  t244 = extract<31:24>(v5488)
  t245 = extract<23:16>(v5488)
  t246 = extract<15:8>(v5488)
  t247 = extract<63:56>(v5647)
  t248 = extract<55:48>(v5647)
  t249 = extract<47:40>(v5647)
  t250 = extract<39:32>(v5647)
  t251 = extract<31:24>(v5647)
  t252 = extract<23:16>(v5647)
  t253 = extract<15:8>(v5647)
  t254 = extract<63:56>(v6068)
  t255 = extract<55:48>(v6068)
  t256 = extract<47:40>(v6068)
  t257 = extract<39:32>(v6068)
  t258 = extract<31:24>(v6068)
  t259 = extract<23:16>(v6068)
  t260 = extract<15:8>(v6068)
  t261 = extract<63:56>(v6058)
  t262 = extract<55:48>(v6058)
  t263 = extract<47:40>(v6058)
  t264 = extract<39:32>(v6058)
  t265 = extract<31:24>(v6058)
  t266 = extract<23:16>(v6058)
  t267 = extract<15:8>(v6058)
  t268 = extract<63:56>(v6199)
  t269 = extract<55:48>(v6199)
  t270 = extract<47:40>(v6199)
  t271 = extract<39:32>(v6199)
  t272 = extract<31:24>(v6199)
  t273 = extract<23:16>(v6199)
  t274 = extract<15:8>(v6199)
  t275 = extract<63:56>(v6230)
  t276 = extract<55:48>(v6230)
  t277 = extract<47:40>(v6230)
  t278 = extract<39:32>(v6230)
  t279 = extract<31:24>(v6230)
  t280 = extract<23:16>(v6230)
  t281 = extract<15:8>(v6230)
  t282 = extract<63:56>(v6326)
  t283 = extract<55:48>(v6326)
  t284 = extract<47:40>(v6326)
  t285 = extract<39:32>(v6326)
  t286 = extract<31:24>(v6326)
  t287 = extract<23:16>(v6326)
  t288 = extract<15:8>(v6326)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14131e6b8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e38590: mov rbp, rsp
    rbp = v2783;

    // 0x140e3859a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e385a2: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x140e385ae: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140e385ba: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140e385c2: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x140e385e1: mov rdx, rsi
    rdx = v2859;

    // 0x140e38608: mov rdx, r8
    rdx = v2904;

    // 0x140e3860b: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140e38638: setb bl
    rbx = t1;

    // 0x140e3863b: or bl, dl
    rbx = t2;

    // 0x140e3863d: mov r14, rdx
    r14 = v2906;

    // 0x140e38648: imul r8, rdi
    r8 = v2879;

    // 0x140e3865c: mov rdx, r9
    rdx = v2818;

    // 0x140e3865f: imul rdx, rdi
    rdx = t3;

    // 0x140e38663: add rdx, qword ptr [r12 + 0x150]
    rdx = t4;

    // 0x140e38672: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140e3867a: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140e38689: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140e38698: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x140e386b5: mov rax, qword ptr [rdi + rax]
    rax = v3049;

    // 0x140e386e7: imul r9, r13
    r9 = v3116;

    // 0x140e38702: imul rdi, r14
    rdi = v3157;

    // 0x140e38729: mov rdx, r10
    rdx = v2846;

    // 0x140e38749: imul r8, rax
    r8 = v3239;

    // 0x140e38755: mov rax, r11
    rax = v3021;

    // 0x140e38758: mov r14, r11
    r14 = v3021;

    // 0x140e3875e: mov r15, r11
    r15 = v3021;

    // 0x140e38773: mov rcx, rsi
    rcx = v3315;

    // 0x140e38781: mov rbx, r11
    rbx = v3328;

    // 0x140e3878f: add rbx, r8
    rbx = v3341;

    // 0x140e38792: mov r10, rbx
    r10 = v3345;

    // 0x140e38795: add rbx, rcx
    rbx = v3321;

    // 0x140e387ac: add r12, r12
    r12 = v3376;

    // 0x140e387b9: add rcx, rbx
    rcx = v3391;

    // 0x140e387bc: mov rdi, rcx
    rdi = v3393;

    // 0x140e387bf: sub rcx, r12
    rcx = v3393;

    // 0x140e387da: mov r14, rax
    r14 = v3277;

    // 0x140e38810: mov rax, qword ptr [rbp - 0x18]
    rax = v3075;

    // 0x140e38818: imul r12, r13
    r12 = v3507;

    // 0x140e3883c: mov r13, r15
    r13 = v3522;

    // 0x140e3889d: mov r12, qword ptr [rbp - 0x30]
    r12 = v3186;

    // 0x140e388a1: imul r11, r12
    r11 = v3722;

    // 0x140e388b2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2831;

    // 0x140e388b6: mov r8, rdi
    r8 = v3746;

    // 0x140e388b9: xor r8, rsi
    r8 = t5;

    // 0x140e388bc: imul r8, rsi
    r8 = t6;

    // 0x140e388c0: mov rcx, r8
    rcx = v3757;

    // 0x140e388c3: shr rcx, 0x3c
    rcx = t7;

    // 0x140e388c7: mov r11, r8
    r11 = v3757;

    // 0x140e388ca: shr r11, 0x20
    r11 = t8;

    // 0x140e388ce: shr r11, cl
    r11 = t9;

    // 0x140e388db: mov rdx, rdi
    rdx = v3746;

    // 0x140e388de: mov r10, rdi
    r10 = v3746;

    // 0x140e388e1: xor rdx, rax
    rdx = t10;

    // 0x140e388e4: imul rdx, rax
    rdx = t11;

    // 0x140e388e8: mov rcx, rdx
    rcx = v3799;

    // 0x140e388eb: shr rcx, 0x3c
    rcx = t12;

    // 0x140e388ef: mov rdi, rdx
    rdi = v3799;

    // 0x140e388f2: shr rdi, 0x20
    rdi = t13;

    // 0x140e388f6: shr rdi, cl
    rdi = t14;

    // 0x140e388f9: xor r11, r8
    r11 = t15;

    // 0x140e388fc: imul r11, rsi
    r11 = t16;

    // 0x140e38900: xor rdi, rdx
    rdi = t17;

    // 0x140e38903: imul rdi, rax
    rdi = t18;

    // 0x140e38911: mov rdx, r10
    rdx = v3790;

    // 0x140e38914: xor rdx, rax
    rdx = t19;

    // 0x140e38917: imul rdx, rax
    rdx = t20;

    // 0x140e3891b: mov rcx, rdx
    rcx = v3861;

    // 0x140e3891e: shr rcx, 0x3c
    rcx = t21;

    // 0x140e38922: mov rsi, rdx
    rsi = v3861;

    // 0x140e38925: shr rsi, 0x20
    rsi = t22;

    // 0x140e38929: shr rsi, cl
    rsi = t23;

    // 0x140e3892c: xor rsi, rdx
    rsi = t24;

    // 0x140e3892f: imul rsi, rax
    rsi = t25;

    // 0x140e38933: xor rsi, rdi
    rsi = t26;

    // 0x140e38940: mov rdx, r10
    rdx = v3790;

    // 0x140e38943: xor rdx, rax
    rdx = t27;

    // 0x140e38946: imul rdx, rax
    rdx = t28;

    // 0x140e3894a: mov rcx, rdx
    rcx = v3919;

    // 0x140e3894d: shr rcx, 0x3c
    rcx = t29;

    // 0x140e38951: mov r8, rdx
    r8 = v3919;

    // 0x140e38954: shr r8, 0x20
    r8 = t30;

    // 0x140e38958: shr r8, cl
    r8 = t31;

    // 0x140e38965: xor rcx, rsi
    rcx = t32;

    // 0x140e38968: xor r8, rdx
    r8 = t33;

    // 0x140e3896b: imul r8, rax
    r8 = t34;

    // 0x140e3896f: xor r8, rdi
    r8 = t35;

    // 0x140e3897c: xor rax, r8
    rax = t36;

    // 0x140e3897f: xor r11, rdi
    r11 = t37;

    // 0x140e38990: add rsi, r11
    rsi = t38;

    // 0x140e38995: or rax, rcx
    rax = t39;

    // 0x140e38998: sete bl
    rbx = t40;

    // 0x140e389a5: mov rdx, r10
    rdx = v3790;

    // 0x140e389a8: xor rdx, rax
    rdx = t41;

    // 0x140e389ab: imul rdx, rax
    rdx = t42;

    // 0x140e389af: mov rcx, rdx
    rcx = v4039;

    // 0x140e389b2: shr rcx, 0x3c
    rcx = t43;

    // 0x140e389b6: mov r8, rdx
    r8 = v4039;

    // 0x140e389b9: shr r8, 0x20
    r8 = t44;

    // 0x140e389bd: shr r8, cl
    r8 = t45;

    // 0x140e389c0: xor r8, rdx
    r8 = t46;

    // 0x140e389c3: imul r8, rax
    r8 = t47;

    // 0x140e389c7: xor r8, rdi
    r8 = t48;

    // 0x140e389d9: sete cl
    rcx = t49;

    // 0x140e389dc: mov r8, rcx
    r8 = v4103;

    // 0x140e389e9: mov r13, qword ptr [rbp - 0x18]
    r13 = v3075;

    // 0x140e389ed: mov rdx, r13
    rdx = v4109;

    // 0x140e389f7: mov rcx, rdx
    rcx = v4120;

    // 0x140e389fe: mov rdi, rdx
    rdi = v4120;

    // 0x140e38a08: and r8d, ebx
    r8 = t50;

    // 0x140e38a0b: mov r11, r8
    r11 = v4150;

    // 0x140e38a23: mov rdx, r13
    rdx = v4109;

    // 0x140e38a2d: mov rcx, rdx
    rcx = v4192;

    // 0x140e38a34: mov r8, rdx
    r8 = v4192;

    // 0x140e38a52: mov rdx, r13
    rdx = v4109;

    // 0x140e38a55: mov rbx, r13
    rbx = v4109;

    // 0x140e38a5f: mov rcx, rdx
    rcx = v4252;

    // 0x140e38a66: mov r10, rdx
    r10 = v4252;

    // 0x140e38a6d: shr r10, cl
    r10 = v4267;

    // 0x140e38a94: imul rsi, r11
    rsi = t51;

    // 0x140e38a98: mov r11, qword ptr [rbp - 8]
    r11 = v2938;

    // 0x140e38a9f: mov r13, qword ptr [rbp - 0x28]
    r13 = v2846;

    // 0x140e38ab0: sub r8, rsi
    r8 = t52;

    // 0x140e38aba: imul r8, rdx
    r8 = v4336;

    // 0x140e38ad2: mov rdx, rbx
    rdx = v4243;

    // 0x140e38adc: mov rcx, rdx
    rcx = v4388;

    // 0x140e38ae3: mov r11, rdx
    r11 = v4388;

    // 0x140e38b09: mov r11, rcx
    r11 = v4452;

    // 0x140e38b16: mov rdx, rbx
    rdx = v4243;

    // 0x140e38b20: mov rcx, rdx
    rcx = v4467;

    // 0x140e38b27: mov rbx, rdx
    rbx = v4467;

    // 0x140e38b2e: shr rbx, cl
    rbx = v4482;

    // 0x140e38b4a: add r8, rsi
    r8 = t53;

    // 0x140e38b4d: mov rax, rbx
    rax = v4527;

    // 0x140e38b50: sub rax, r8
    rax = t54;

    // 0x140e38b5d: add rbx, rax
    rbx = t55;

    // 0x140e38b64: add rbx, r8
    rbx = v4545;

    // 0x140e38b71: mov r15, qword ptr [rbp - 0x38]
    r15 = v3021;

    // 0x140e38b75: mov rax, r15
    rax = v4587;

    // 0x140e38b78: xor rax, rdx
    rax = v4585;

    // 0x140e38b7f: mov rcx, rax
    rcx = v4598;

    // 0x140e38b86: mov r10, rax
    r10 = v4598;

    // 0x140e38b9d: mov r8, r15
    r8 = v4587;

    // 0x140e38ba0: xor r8, rax
    r8 = v4634;

    // 0x140e38ba7: mov rcx, r8
    rcx = v4645;

    // 0x140e38bae: mov rsi, r8
    rsi = v4645;

    // 0x140e38bd0: mov rdx, r15
    rdx = v4587;

    // 0x140e38bd3: xor rdx, rax
    rdx = v4696;

    // 0x140e38bda: mov rcx, rdx
    rcx = v4707;

    // 0x140e38be1: mov r8, rdx
    r8 = v4707;

    // 0x140e38c0f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2906;

    // 0x140e38c22: sub r8, rbx
    r8 = t56;

    // 0x140e38c2c: imul r8, rdx
    r8 = v4785;

    // 0x140e38c40: mov rsi, r15
    rsi = v4587;

    // 0x140e38c43: xor rsi, rax
    rsi = v4819;

    // 0x140e38c4a: mov rcx, rsi
    rcx = v4830;

    // 0x140e38c51: mov r11, rsi
    r11 = v4830;

    // 0x140e38c90: mov rdi, rcx
    rdi = v4913;

    // 0x140e38ca1: mov rdx, r15
    rdx = v4587;

    // 0x140e38ca4: xor rdx, rax
    rdx = v4933;

    // 0x140e38cab: mov rcx, rdx
    rcx = v4944;

    // 0x140e38cb2: mov r9, rdx
    r9 = v4944;

    // 0x140e38cc6: mov rax, r9
    rax = v4984;

    // 0x140e38cc9: sub rax, rbx
    rax = t57;

    // 0x140e38ccc: sub rax, r8
    rax = t58;

    // 0x140e38cd9: add rsi, rax
    rsi = t59;

    // 0x140e38ce6: mov r10, r15
    r10 = v4587;

    // 0x140e38ce9: xor r10, rdx
    r10 = v5019;

    // 0x140e38cf0: mov rcx, r10
    rcx = v5030;

    // 0x140e38cf7: mov rax, r10
    rax = v5030;

    // 0x140e38d0e: mov r14, r15
    r14 = v4587;

    // 0x140e38d11: xor r14, r11
    r14 = v5066;

    // 0x140e38d18: mov rcx, r14
    rcx = v5077;

    // 0x140e38d1f: mov r10, r14
    r10 = v5077;

    // 0x140e38d41: mov r11, r15
    r11 = v4587;

    // 0x140e38d44: xor r11, rdx
    r11 = v5128;

    // 0x140e38d4b: mov rcx, r11
    rcx = v5139;

    // 0x140e38d52: mov r14, r11
    r14 = v5139;

    // 0x140e38d87: mov r14, r12
    r14 = v3730;

    // 0x140e38d8d: lea rdi, [r8 + rsi]
    rdi = v4806;

    // 0x140e38d91: add rdi, rbx
    rdi = t60;

    // 0x140e38d9e: sub rdx, rdi
    rdx = t61;

    // 0x140e38da9: imul rdx, r11
    rdx = v5231;

    // 0x140e38dc1: mov r14, r15
    r14 = v4587;

    // 0x140e38dc4: xor r14, r11
    r14 = v5272;

    // 0x140e38dcb: mov rcx, r14
    rcx = v5283;

    // 0x140e38dd2: mov r12, r14
    r12 = v5283;

    // 0x140e38e0b: mov r14, r15
    r14 = v4587;

    // 0x140e38e0e: xor r14, r10
    r14 = v5358;

    // 0x140e38e15: mov rcx, r14
    rcx = v5369;

    // 0x140e38e1c: mov r12, r14
    r12 = v5369;

    // 0x140e38e30: sub r12, rbx
    r12 = t62;

    // 0x140e38e33: sub r12, r8
    r12 = t63;

    // 0x140e38e36: sub r12, rsi
    r12 = v5424;

    // 0x140e38e39: sub r12, rdx
    r12 = t64;

    // 0x140e38e46: add rax, r12
    rax = t65;

    // 0x140e38e49: add rdi, qword ptr [rbp - 0x48]
    rdi = t66;

    // 0x140e38e4d: add rdi, rdx
    rdi = t67;

    // 0x140e38e5e: add rdi, r14
    rdi = t68;

    // 0x140e38e61: add rdi, rax
    rdi = v5480;

    // 0x140e38e8f: mov r13, qword ptr [rbp - 0x18]
    r13 = v3075;

    // 0x140e38e96: mov r8, qword ptr [rbp - 0x68]
    r8 = v4344;

    // 0x140e38e9a: imul r13, r8
    r13 = v5537;

    // 0x140e38eb6: lea rax, [rbx + r15]
    rax = v5551;

    // 0x140e38eba: mov r10, qword ptr [rbp - 0x60]
    r10 = v4498;

    // 0x140e38ec5: sub rcx, rax
    rcx = v5592;

    // 0x140e38ec8: mov r13, rax
    r13 = v5588;

    // 0x140e38ee3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4150;

    // 0x140e38ee7: imul r14, rdx
    r14 = t69;

    // 0x140e38eeb: mov rax, qword ptr [rbp - 0x20]
    rax = v2908;

    // 0x140e38eef: add r14, rax
    r14 = t70;

    // 0x140e38ef6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3984;

    // 0x140e38efa: sub rax, rcx
    rax = t71;

    // 0x140e38f07: add rdi, rax
    rdi = t72;

    // 0x140e38f0a: add rdi, qword ptr [rbp - 8]
    rdi = t73;

    // 0x140e38f12: add rdi, rcx
    rdi = v5666;

    // 0x140e38f1f: sub r12, rdi
    r12 = t74;

    // 0x140e38f22: mov rax, qword ptr [rbp - 0x70]
    rax = v4793;

    // 0x140e38f26: imul r12, rax
    r12 = v5708;

    // 0x140e38f2a: sub r9, rdi
    r9 = t75;

    // 0x140e38f2d: sub r9, r12
    r9 = t76;

    // 0x140e38f3a: add rcx, r9
    rcx = t77;

    // 0x140e38f3d: imul r15, rax
    r15 = v5623;

    // 0x140e38f45: sub rbx, r13
    rbx = v5551;

    // 0x140e38f48: add rsi, rbx
    rsi = v5763;

    // 0x140e38f4e: mov r15, qword ptr [rbp - 0x58]
    r15 = v4913;

    // 0x140e38f62: or r15, rax
    r15 = v5716;

    // 0x140e38f65: mov r13, r11
    r13 = v5351;

    // 0x140e38f68: mov r9, qword ptr [rbp - 0x10]
    r9 = v5239;

    // 0x140e38f6c: or r13, r9
    r13 = v5828;

    // 0x140e38f6f: mov rax, r8
    rax = v5545;

    // 0x140e38f72: or r9, r8
    r9 = v5828;

    // 0x140e38f75: or r9, r11
    r9 = v5839;

    // 0x140e38f86: imul r8, rax
    r8 = v5855;

    // 0x140e38f8a: mov rcx, rax
    rcx = v5837;

    // 0x140e38f8d: mov rax, qword ptr [rbp - 0x90]
    rax = v3049;

    // 0x140e38fae: imul r11, rdx
    r11 = t78;

    // 0x140e38fb5: mov rax, r10
    rax = v5586;

    // 0x140e38fb8: or r9, r10
    r9 = v5895;

    // 0x140e38fcd: add r10, r11
    r10 = t79;

    // 0x140e38fd0: imul r10, rcx
    r10 = v5928;

    // 0x140e38fd4: sub r11, r10
    r11 = t80;

    // 0x140e38fe1: add r9, r11
    r9 = t81;

    // 0x140e38fe8: or rax, rcx
    rax = v5867;

    // 0x140e38ff9: mov r14, qword ptr [rbp - 0x98]
    r14 = v2818;

    // 0x140e39000: imul rdx, r14
    rdx = t82;

    // 0x140e39004: imul rax, r14
    rax = v5973;

    // 0x140e39015: imul rcx, rax
    rcx = t83;

    // 0x140e39019: add rcx, rdx
    rcx = t84;

    // 0x140e3901c: mov rdx, rcx
    rdx = v5996;

    // 0x140e39029: imul rcx, r14
    rcx = t85;

    // 0x140e39037: imul rax, r14
    rax = t86;

    // 0x140e3903b: add rcx, rax
    rcx = t87;

    // 0x140e3903e: add rax, qword ptr [rbp - 0xa0]
    rax = t88;

    // 0x140e39045: imul rcx, r15
    rcx = v6018;

    // 0x140e39049: add rdx, rcx
    rdx = t89;

    // 0x140e3904c: sub rax, rcx
    rax = t90;

    // 0x140e3904f: imul rax, r13
    rax = v6046;

    // 0x140e39053: add rax, rdx
    rax = t91;

    // 0x140e39056: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x140e3905d: mov r14, qword ptr [rbp - 0x30]
    r14 = v5488;

    // 0x140e3906c: mov rax, qword ptr [rbp - 0x18]
    rax = v5559;

    // 0x140e39070: add rax, qword ptr [rbp - 0x28]
    rax = v6100;

    // 0x140e39074: mov rcx, qword ptr [rbp - 8]
    rcx = v5748;

    // 0x140e3907e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5789;

    // 0x140e39082: sub rbx, rcx
    rbx = v6112;

    // 0x140e39085: add rax, rcx
    rax = v6120;

    // 0x140e39088: mov rcx, rax
    rcx = v6138;

    // 0x140e39098: imul rbx, r13
    rbx = v6130;

    // 0x140e390b0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5904;

    // 0x140e390b4: imul rax, rbx
    rax = v6181;

    // 0x140e390c5: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v3023;

    // 0x140e390d4: mov rax, qword ptr [rbp - 0x50]
    rax = v2831;

    // 0x140e390d8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3036;

    // 0x140e390df: sub rcx, rax
    rcx = t92;

    // 0x140e390e2: imul rcx, rbx
    rcx = v6218;

    // 0x140e390e6: add rcx, rax
    rcx = t93;

    // 0x140e390f0: add rsi, r8
    rsi = v5863;

    // 0x140e3910d: imul rax, r15
    rax = v6259;

    // 0x140e3911b: add rdi, qword ptr [rbp - 0x48]
    rdi = t94;

    // 0x140e3911f: add rdi, r12
    rdi = t95;

    // 0x140e3912c: add rax, rdi
    rax = t96;

    // 0x140e3912f: add rax, qword ptr [rbp - 0x20]
    rax = v6318;

    // 0x140e3913a: mov r12, rdx
    r12 = v6066;

    // 0x140e3913d: sub r11, r9
    r11 = v5940;

    // 0x140e3914a: add rax, r11
    rax = t97;

    // 0x140e3914d: imul rax, r15
    rax = v6357;

    // 0x140e39151: sub r11, rax
    r11 = t98;

    // 0x140e3915e: add rcx, r11
    rcx = t99;

    // 0x140e39161: imul rcx, r13
    rcx = v6379;

    // 0x140e39165: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5647;

    // 0x140e39169: add rdx, r10
    rdx = t100;

    // 0x140e3916c: add rdx, r9
    rdx = v6393;

    // 0x140e3916f: add rdx, rax
    rdx = t101;

    // 0x140e39172: add rdx, rcx
    rdx = t102;

    // 0x140e3917f: add rax, rdx
    rax = t103;

    // 0x140e39182: add rax, r14
    rax = t104;

    // 0x140e3918c: pop rbp
    rbp = v2057;

    // 0x1404360e0: mov rsp, r12
    rsp = v6345;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6058;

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
    rax = v6162;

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
    rdi = v6199;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6230;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404360f0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t105;
    *(uint8_t*)0x7fff001fee4e = t106;
    *(uint8_t*)0x7fff001fee4d = t107;
    *(uint8_t*)0x7fff001fee4c = t108;
    *(uint8_t*)0x7fff001fee4b = t109;
    *(uint8_t*)0x7fff001fee4a = t110;
    *(uint8_t*)0x7fff001fee49 = t111;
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
    *(uint8_t*)0x7fff001fee77 = t112;
    *(uint8_t*)0x7fff001fee76 = t113;
    *(uint8_t*)0x7fff001fee75 = t114;
    *(uint8_t*)0x7fff001fee74 = t115;
    *(uint8_t*)0x7fff001fee73 = t116;
    *(uint8_t*)0x7fff001fee72 = t117;
    *(uint8_t*)0x7fff001fee71 = t118;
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
    *(uint8_t*)0x7fff001fee97 = t119;
    *(uint8_t*)0x7fff001fee96 = t120;
    *(uint8_t*)0x7fff001fee95 = t121;
    *(uint8_t*)0x7fff001fee94 = t122;
    *(uint8_t*)0x7fff001fee93 = t123;
    *(uint8_t*)0x7fff001fee92 = t124;
    *(uint8_t*)0x7fff001fee91 = t125;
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
    *(uint8_t*)0x7fff001feecf = t126;
    *(uint8_t*)0x7fff001feece = t127;
    *(uint8_t*)0x7fff001feecd = t128;
    *(uint8_t*)0x7fff001feecc = t129;
    *(uint8_t*)0x7fff001feecb = t130;
    *(uint8_t*)0x7fff001feeca = t131;
    *(uint8_t*)0x7fff001feec9 = t132;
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
    *(uint8_t*)0x7fff001fee27 = t133;
    *(uint8_t*)0x7fff001fee26 = t134;
    *(uint8_t*)0x7fff001fee25 = t135;
    *(uint8_t*)0x7fff001fee24 = t136;
    *(uint8_t*)0x7fff001fee23 = t137;
    *(uint8_t*)0x7fff001fee22 = t138;
    *(uint8_t*)0x7fff001fee21 = t139;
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
    *(uint8_t*)0x7fff001fef2f = t140;
    *(uint8_t*)0x7fff001fef2e = t141;
    *(uint8_t*)0x7fff001fef2d = t142;
    *(uint8_t*)0x7fff001fef2c = t143;
    *(uint8_t*)0x7fff001fef2b = t144;
    *(uint8_t*)0x7fff001fef2a = t145;
    *(uint8_t*)0x7fff001fef29 = t146;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t147;
    *(uint8_t*)0x7fff001fef3e = t148;
    *(uint8_t*)0x7fff001fef3d = t149;
    *(uint8_t*)0x7fff001fef3c = t150;
    *(uint8_t*)0x7fff001fef3b = t151;
    *(uint8_t*)0x7fff001fef3a = t152;
    *(uint8_t*)0x7fff001fef39 = t153;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t154;
    *(uint8_t*)0x7fff001fef46 = t155;
    *(uint8_t*)0x7fff001fef45 = t156;
    *(uint8_t*)0x7fff001fef44 = t157;
    *(uint8_t*)0x7fff001fef43 = t158;
    *(uint8_t*)0x7fff001fef42 = t159;
    *(uint8_t*)0x7fff001fef41 = t160;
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
    *(uint8_t*)0x7fff001fef67 = t161;
    *(uint8_t*)0x7fff001fef66 = t162;
    *(uint8_t*)0x7fff001fef65 = t163;
    *(uint8_t*)0x7fff001fef64 = t164;
    *(uint8_t*)0x7fff001fef63 = t165;
    *(uint8_t*)0x7fff001fef62 = t166;
    *(uint8_t*)0x7fff001fef61 = t167;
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
    *(uint8_t*)0x7fff001fef97 = t168;
    *(uint8_t*)0x7fff001fef96 = t169;
    *(uint8_t*)0x7fff001fef95 = t170;
    *(uint8_t*)0x7fff001fef94 = t171;
    *(uint8_t*)0x7fff001fef93 = t172;
    *(uint8_t*)0x7fff001fef92 = t173;
    *(uint8_t*)0x7fff001fef91 = t174;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t175;
    *(uint8_t*)0x7fff001fef9e = t176;
    *(uint8_t*)0x7fff001fef9d = t177;
    *(uint8_t*)0x7fff001fef9c = t178;
    *(uint8_t*)0x7fff001fef9b = t179;
    *(uint8_t*)0x7fff001fef9a = t180;
    *(uint8_t*)0x7fff001fef99 = t181;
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
    *(uint8_t*)0x7fff001fefb7 = t182;
    *(uint8_t*)0x7fff001fefb6 = t183;
    *(uint8_t*)0x7fff001fefb5 = t184;
    *(uint8_t*)0x7fff001fefb4 = t185;
    *(uint8_t*)0x7fff001fefb3 = t186;
    *(uint8_t*)0x7fff001fefb2 = t187;
    *(uint8_t*)0x7fff001fefb1 = t188;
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

    // 0x1403a75ae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14131e6c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14131e6d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14131e6ec: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e3858f: push rbp
    *(uint8_t*)0x7fff001fee37 = t161;
    *(uint8_t*)0x7fff001fee36 = t162;
    *(uint8_t*)0x7fff001fee35 = t163;
    *(uint8_t*)0x7fff001fee34 = t164;
    *(uint8_t*)0x7fff001fee33 = t165;
    *(uint8_t*)0x7fff001fee32 = t166;
    *(uint8_t*)0x7fff001fee31 = t167;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e3859e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xc2;
    *(uint8_t*)0x7fff001fedee = 0xd6;
    *(uint8_t*)0x7fff001feded = 0xba;
    *(uint8_t*)0x7fff001fedec = 0xd5;
    *(uint8_t*)0x7fff001fedeb = 0x31;
    *(uint8_t*)0x7fff001fedea = 0xe;
    *(uint8_t*)0x7fff001fede9 = 0x5b;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x140e385a7: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t189;
    *(uint8_t*)0x7fff001fed9e = t190;
    *(uint8_t*)0x7fff001fed9d = t191;
    *(uint8_t*)0x7fff001fed9c = t192;
    *(uint8_t*)0x7fff001fed9b = t193;
    *(uint8_t*)0x7fff001fed9a = t194;
    *(uint8_t*)0x7fff001fed99 = t195;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x140e385b6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t196;
    *(uint8_t*)0x7fff001fede6 = t197;
    *(uint8_t*)0x7fff001fede5 = t198;
    *(uint8_t*)0x7fff001fede4 = t199;
    *(uint8_t*)0x7fff001fede3 = t200;
    *(uint8_t*)0x7fff001fede2 = t201;
    *(uint8_t*)0x7fff001fede1 = t202;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x140e38601: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x4363cd96242aab34;

    // 0x140e38613: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2908;

    // 0x140e38624: cmp r10, r8
    *(bytes<0>*)<sym> = 0x563c90df314f59d0;

    // 0x140e38635: cmp r10, r8
    *(bytes<0>*)<sym> = 0x563c90df314f59cf;

    // 0x140e38640: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x140e3866b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t203;
    *(uint8_t*)0x7fff001fed96 = t204;
    *(uint8_t*)0x7fff001fed95 = t205;
    *(uint8_t*)0x7fff001fed94 = t206;
    *(uint8_t*)0x7fff001fed93 = t207;
    *(uint8_t*)0x7fff001fed92 = t208;
    *(uint8_t*)0x7fff001fed91 = t209;
    *(uint64_t*)0x7fff001fed90 = v3002;

    // 0x140e38682: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t210;
    *(uint8_t*)0x7fff001fed8e = t211;
    *(uint8_t*)0x7fff001fed8d = t212;
    *(uint8_t*)0x7fff001fed8c = t213;
    *(uint8_t*)0x7fff001fed8b = t214;
    *(uint8_t*)0x7fff001fed8a = t215;
    *(uint8_t*)0x7fff001fed89 = t216;
    *(uint64_t*)0x7fff001fed88 = v3023;

    // 0x140e38691: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t217;
    *(uint8_t*)0x7fff001fed86 = t218;
    *(uint8_t*)0x7fff001fed85 = t219;
    *(uint8_t*)0x7fff001fed84 = t220;
    *(uint8_t*)0x7fff001fed83 = t221;
    *(uint8_t*)0x7fff001fed82 = t222;
    *(uint8_t*)0x7fff001fed81 = t223;
    *(uint64_t*)0x7fff001fed80 = v3036;

    // 0x140e386a0: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xc2;
    *(uint8_t*)0x7fff001feda6 = 0x80;
    *(uint8_t*)0x7fff001feda5 = 0xf;
    *(uint8_t*)0x7fff001feda4 = 0x3a;
    *(uint8_t*)0x7fff001feda3 = 0x8b;
    *(uint8_t*)0x7fff001feda2 = 0xaf;
    *(uint8_t*)0x7fff001feda1 = 0x8c;
    *(uint64_t*)0x7fff001feda0 = v3049;

    // 0x140e386b1: mov qword ptr [rdi + rax], rdx
    *(uint8_t*)0x7fff001fed7f = 0xc2;
    *(uint8_t*)0x7fff001fed7e = 0x80;
    *(uint8_t*)0x7fff001fed7d = 0xf;
    *(uint8_t*)0x7fff001fed7c = 0x3a;
    *(uint8_t*)0x7fff001fed7b = 0x8b;
    *(uint8_t*)0x7fff001fed7a = 0xaf;
    *(uint8_t*)0x7fff001fed79 = 0x8c;
    *(uint64_t*)0x7fff001fed78 = v3049;

    // 0x140e386b9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3075;

    // 0x140e386eb: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2938;

    // 0x140e38712: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x3ac3616469a0c6c2;

    // 0x140e38718: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3186;

    // 0x140e3872c: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x140e38761: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3021;

    // 0x140e38798: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x140e38845: cmp r8, r10
    *(bytes<0>*)<sym> = v3341;

    // 0x140e3884b: cmp r15, r10
    *(bytes<0>*)<sym> = v3522;

    // 0x140e38866: cmp rdi, rbx
    *(bytes<0>*)<sym> = v3538;

    // 0x140e3886f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e38883: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0xd7;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xbe;
    *(uint8_t*)0x7fff001fedb4 = 0x32;
    *(uint8_t*)0x7fff001fedb3 = 0x15;
    *(uint8_t*)0x7fff001fedb2 = 0x90;
    *(uint8_t*)0x7fff001fedb1 = 0xb5;
    *(uint64_t*)0x7fff001fedb0 = v3678;

    // 0x140e38982: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t224;
    *(uint8_t*)0x7fff001fedf6 = t225;
    *(uint8_t*)0x7fff001fedf5 = t226;
    *(uint8_t*)0x7fff001fedf4 = t227;
    *(uint8_t*)0x7fff001fedf3 = t228;
    *(uint8_t*)0x7fff001fedf2 = t229;
    *(uint8_t*)0x7fff001fedf1 = t230;
    *(uint64_t*)0x7fff001fedf0 = v3984;

    // 0x140e389d6: cmp r8, rax
    *(bytes<0>*)<sym> = t231;

    // 0x140e38a08: and r8d, ebx
    *(bytes<0>*)<sym> = t232;

    // 0x140e38a0e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t233;
    *(uint8_t*)0x7fff001fedbe = t234;
    *(uint8_t*)0x7fff001fedbd = t235;
    *(uint8_t*)0x7fff001fedbc = t236;
    *(uint8_t*)0x7fff001fedbb = t237;
    *(uint8_t*)0x7fff001fedba = t238;
    *(uint8_t*)0x7fff001fedb9 = t239;
    *(uint64_t*)0x7fff001fedb8 = v4150;

    // 0x140e38ab6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4344;

    // 0x140e38b03: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeb77d3858fce6724;

    // 0x140e38b38: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4498;

    // 0x140e38b46: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v4527;

    // 0x140e38c28: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4793;

    // 0x140e38c65: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v3736;

    // 0x140e38c80: cmp r11, rax
    *(bytes<0>*)<sym> = 0x98bdd7c9aa4fa27c;

    // 0x140e38c93: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4913;

    // 0x140e38da5: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5239;

    // 0x140e38df3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7f8599bd50e81d03;

    // 0x140e38e64: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t240;
    *(uint8_t*)0x7fff001fee06 = t241;
    *(uint8_t*)0x7fff001fee05 = t242;
    *(uint8_t*)0x7fff001fee04 = t243;
    *(uint8_t*)0x7fff001fee03 = t244;
    *(uint8_t*)0x7fff001fee02 = t245;
    *(uint8_t*)0x7fff001fee01 = t246;
    *(uint64_t*)0x7fff001fee00 = v5488;

    // 0x140e38ea4: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x41;
    *(uint8_t*)0x7fff001fee1e = 0x4b;
    *(uint8_t*)0x7fff001fee1d = 0xa6;
    *(uint8_t*)0x7fff001fee1c = 0xa5;
    *(uint8_t*)0x7fff001fee1b = 0x5;
    *(uint8_t*)0x7fff001fee1a = 0x6;
    *(uint8_t*)0x7fff001fee19 = 0xc5;
    *(uint64_t*)0x7fff001fee18 = v5559;

    // 0x140e38ecb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5588;

    // 0x140e38ef2: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t247;
    *(uint8_t*)0x7fff001fedfe = t248;
    *(uint8_t*)0x7fff001fedfd = t249;
    *(uint8_t*)0x7fff001fedfc = t250;
    *(uint8_t*)0x7fff001fedfb = t251;
    *(uint8_t*)0x7fff001fedfa = t252;
    *(uint8_t*)0x7fff001fedf9 = t253;
    *(uint64_t*)0x7fff001fedf8 = v5647;

    // 0x140e38f41: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0xfa;
    *(uint8_t*)0x7fff001fee2e = 0x26;
    *(uint8_t*)0x7fff001fee2d = 0xec;
    *(uint8_t*)0x7fff001fee2c = 0x56;
    *(uint8_t*)0x7fff001fee2b = 0x10;
    *(uint8_t*)0x7fff001fee2a = 0x75;
    *(uint8_t*)0x7fff001fee29 = 0x3b;
    *(uint64_t*)0x7fff001fee28 = v5748;

    // 0x140e38f56: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5789;

    // 0x140e38f5e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5804;

    // 0x140e38fbb: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5904;

    // 0x140e39061: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = t254;
    *(uint8_t*)0x7fff001fee46 = t255;
    *(uint8_t*)0x7fff001fee45 = t256;
    *(uint8_t*)0x7fff001fee44 = t257;
    *(uint8_t*)0x7fff001fee43 = t258;
    *(uint8_t*)0x7fff001fee42 = t259;
    *(uint8_t*)0x7fff001fee41 = t260;
    *(uint64_t*)0x7fff001fee40 = v6068;

    // 0x140e39064: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
    *(uint64_t*)0x7fff001fee48 = v6058;

    // 0x140e3909f: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xd7;
    *(uint8_t*)0x7fff001fef36 = 0xff;
    *(uint8_t*)0x7fff001fef35 = 0xbe;
    *(uint8_t*)0x7fff001fef34 = 0x32;
    *(uint8_t*)0x7fff001fef33 = 0x15;
    *(uint8_t*)0x7fff001fef32 = 0x90;
    *(uint8_t*)0x7fff001fef31 = 0xb5;
    *(uint64_t*)0x7fff001fef30 = v6162;

    // 0x140e390cd: mov qword ptr [rdx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
    *(uint64_t*)0x7fff001fef98 = v6199;

    // 0x140e390e9: mov qword ptr [rdx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
    *(uint64_t*)0x7fff001fefb0 = v6230;

    // 0x140e39114: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x9c;
    *(uint8_t*)0x7fff001fefde = 0x37;
    *(uint8_t*)0x7fff001fefdd = 0xdd;
    *(uint8_t*)0x7fff001fefdc = 0x9c;
    *(uint8_t*)0x7fff001fefdb = 0x28;
    *(uint8_t*)0x7fff001fefda = 0x5e;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v6281;

    // 0x140e39133: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t282;
    *(uint8_t*)0x7fff001fefe6 = t283;
    *(uint8_t*)0x7fff001fefe5 = t284;
    *(uint8_t*)0x7fff001fefe4 = t285;
    *(uint8_t*)0x7fff001fefe3 = t286;
    *(uint8_t*)0x7fff001fefe2 = t287;
    *(uint8_t*)0x7fff001fefe1 = t288;
    *(uint64_t*)0x7fff001fefe0 = v6326;

    // 0x1404360e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1404360e8;

    // 0x1404360f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x1404360f4;

    // 0xd7ffbe321590fd9e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = 0x80;
```
