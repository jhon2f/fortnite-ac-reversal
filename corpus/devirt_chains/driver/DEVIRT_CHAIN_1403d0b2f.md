# Devirtualized pseudocode — chain driver_1403d0b2f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d0b2f` |
| seed | `0x9705e1e9f92a4cb4` |
| insns_emulated | `3227` |
| expected_insns | `685` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7a2c222f6752cee2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 690 |
| raw mem_writes | 5863 |
| stmts after lifting | 1731 |
| constant-only writes before fold | 1072 |
| constant-only writes after fold  | 1072 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 489 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.85 |

## Final register state (meta.final_regs)

```
   rax = 0x480ebd2ee224ba28
   rcx = 0xe9eb5982b7fd09d5
   rdx = 0x7a2c222f6752bbb8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x7a2c222f6752cee4
```

## CSE common sub-expressions

```
    t1 = (v2925 ^ v2059)
    t2 = (v3850 ^ v3848)
    t3 = (v3852 * v3848)
    t4 = (v3863 >> 0x3c)
    t5 = (v3872 >> 0x20)
    t6 = (v3874 >> (zext<64>(extract<7:0>(v3865)) & 0x3f))
    t7 = (v3881 ^ v3859)
    t8 = (v3906 * v3848)
    t9 = (v3919 ^ v3917)
   t10 = (v3921 * v3917)
   t11 = (v3932 >> 0x3c)
   t12 = (v3941 >> 0x20)
   t13 = (v3943 >> (zext<64>(extract<7:0>(v3934)) & 0x3f))
   t14 = (v3950 ^ v3928)
   t15 = (v3957 * v3917)
   t16 = (v3913 ^ v3964)
   t17 = (v3975 ^ v3968)
   t18 = (v3986 ^ v3984)
   t19 = (v3988 * v3984)
   t20 = (v3999 >> 0x3c)
   t21 = (v4008 >> 0x20)
   t22 = (v4010 >> (zext<64>(extract<7:0>(v4001)) & 0x3f))
   t23 = (v4017 ^ v3995)
   t24 = (v4024 * v3984)
   t25 = (v4031 ^ v3964)
   t26 = (v4044 ^ v4042)
   t27 = (v4046 * v4042)
   t28 = (v4057 >> 0x3c)
   t29 = (v4066 >> 0x20)
   t30 = (v4068 >> (zext<64>(extract<7:0>(v4059)) & 0x3f))
   t31 = (v4082 ^ v4035)
   t32 = (v4084 | v3977)
   t33 = (v4075 ^ v4053)
   t34 = (v4098 * v4042)
   t35 = (v4105 ^ v3964)
   t36 = (v4116 ^ v4109)
   t37 = (v4118 | v4091)
   t38 = concat(0x0, ((v4177 == 1) ? 0x1 : 0x0))
   t39 = (v4183 ^ v4181)
   t40 = (v4185 * v4181)
   t41 = (v4196 >> 0x3c)
   t42 = (v4205 >> 0x20)
   t43 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t44 = (v4214 ^ v4192)
   t45 = (v4239 * v4181)
   t46 = (v4246 ^ v3964)
   t47 = (v4286 + v4278)
   t48 = (v3646 - v5265)
   t49 = -(v5265)
   t50 = (v5789 - v5791)
   t51 = (v5801 + v5791)
   t52 = (v5824 - v5750)
   t53 = (v5834 - v5750)
   t54 = (v5958 + v4250)
   t55 = (v6243 * v6241)
   t56 = (v6249 >> 0x20)
   t57 = (v6258 >> 0x3c)
   t58 = (v6251 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
   t59 = (v6267 ^ v6245)
   t60 = (v6274 * v6241)
   t61 = (v6281 ^ v6239)
   t62 = concat(extract<63:8>(v6179), vip_ctx_208)
   t63 = (v6296 * v6285)
   t64 = (v6302 ^ v6239)
   t65 = (v6304 ^ v6298)
   t66 = (v6318 * v6285)
   t67 = (v6324 - v6320)
   t68 = extract<63:56>(v2048)
   t69 = extract<55:48>(v2048)
   t70 = extract<47:40>(v2048)
   t71 = extract<39:32>(v2048)
   t72 = extract<31:24>(v2048)
   t73 = extract<23:16>(v2048)
   t74 = extract<15:8>(v2048)
   t75 = extract<63:56>(v2050)
   t76 = extract<55:48>(v2050)
   t77 = extract<47:40>(v2050)
   t78 = extract<39:32>(v2050)
   t79 = extract<31:24>(v2050)
   t80 = extract<23:16>(v2050)
   t81 = extract<15:8>(v2050)
   t82 = extract<63:56>(v2054)
   t83 = extract<55:48>(v2054)
   t84 = extract<47:40>(v2054)
   t85 = extract<39:32>(v2054)
   t86 = extract<31:24>(v2054)
   t87 = extract<23:16>(v2054)
   t88 = extract<15:8>(v2054)
   t89 = extract<63:56>(v2058)
   t90 = extract<55:48>(v2058)
   t91 = extract<47:40>(v2058)
   t92 = extract<39:32>(v2058)
   t93 = extract<31:24>(v2058)
   t94 = extract<23:16>(v2058)
   t95 = extract<15:8>(v2058)
   t96 = extract<63:56>(v2056)
   t97 = extract<55:48>(v2056)
   t98 = extract<47:40>(v2056)
   t99 = extract<39:32>(v2056)
  t100 = extract<31:24>(v2056)
  t101 = extract<23:16>(v2056)
  t102 = extract<15:8>(v2056)
  t103 = extract<63:56>(v2051)
  t104 = extract<55:48>(v2051)
  t105 = extract<47:40>(v2051)
  t106 = extract<39:32>(v2051)
  t107 = extract<31:24>(v2051)
  t108 = extract<23:16>(v2051)
  t109 = extract<15:8>(v2051)
  t110 = extract<63:56>(v2053)
  t111 = extract<55:48>(v2053)
  t112 = extract<47:40>(v2053)
  t113 = extract<39:32>(v2053)
  t114 = extract<31:24>(v2053)
  t115 = extract<23:16>(v2053)
  t116 = extract<15:8>(v2053)
  t117 = extract<63:56>(v2055)
  t118 = extract<55:48>(v2055)
  t119 = extract<47:40>(v2055)
  t120 = extract<39:32>(v2055)
  t121 = extract<31:24>(v2055)
  t122 = extract<23:16>(v2055)
  t123 = extract<15:8>(v2055)
  t124 = extract<63:56>(v2057)
  t125 = extract<55:48>(v2057)
  t126 = extract<47:40>(v2057)
  t127 = extract<39:32>(v2057)
  t128 = extract<31:24>(v2057)
  t129 = extract<23:16>(v2057)
  t130 = extract<15:8>(v2057)
  t131 = extract<63:56>(v2403)
  t132 = extract<55:48>(v2403)
  t133 = extract<47:40>(v2403)
  t134 = extract<39:32>(v2403)
  t135 = extract<31:24>(v2403)
  t136 = extract<23:16>(v2403)
  t137 = extract<15:8>(v2403)
  t138 = extract<63:56>(v2059)
  t139 = extract<55:48>(v2059)
  t140 = extract<47:40>(v2059)
  t141 = extract<39:32>(v2059)
  t142 = extract<31:24>(v2059)
  t143 = extract<23:16>(v2059)
  t144 = extract<15:8>(v2059)
  t145 = extract<63:56>(v2049)
  t146 = extract<55:48>(v2049)
  t147 = extract<47:40>(v2049)
  t148 = extract<39:32>(v2049)
  t149 = extract<31:24>(v2049)
  t150 = extract<23:16>(v2049)
  t151 = extract<15:8>(v2049)
  t152 = extract<63:56>(v2933)
  t153 = extract<55:48>(v2933)
  t154 = extract<47:40>(v2933)
  t155 = extract<39:32>(v2933)
  t156 = extract<31:24>(v2933)
  t157 = extract<23:16>(v2933)
  t158 = extract<15:8>(v2933)
  t159 = extract<63:56>(v3648)
  t160 = extract<55:48>(v3648)
  t161 = extract<47:40>(v3648)
  t162 = extract<39:32>(v3648)
  t163 = extract<31:24>(v3648)
  t164 = extract<23:16>(v3648)
  t165 = extract<15:8>(v3648)
  t166 = extract<63:56>(v3674)
  t167 = extract<55:48>(v3674)
  t168 = extract<47:40>(v3674)
  t169 = extract<39:32>(v3674)
  t170 = extract<31:24>(v3674)
  t171 = extract<23:16>(v3674)
  t172 = extract<15:8>(v3674)
  t173 = extract<63:56>(v3687)
  t174 = extract<55:48>(v3687)
  t175 = extract<47:40>(v3687)
  t176 = extract<39:32>(v3687)
  t177 = extract<31:24>(v3687)
  t178 = extract<23:16>(v3687)
  t179 = extract<15:8>(v3687)
  t180 = extract<63:56>(v3700)
  t181 = extract<55:48>(v3700)
  t182 = extract<47:40>(v3700)
  t183 = extract<39:32>(v3700)
  t184 = extract<31:24>(v3700)
  t185 = extract<23:16>(v3700)
  t186 = extract<15:8>(v3700)
  t187 = extract<63:56>(v3713)
  t188 = extract<55:48>(v3713)
  t189 = extract<47:40>(v3713)
  t190 = extract<39:32>(v3713)
  t191 = extract<31:24>(v3713)
  t192 = extract<23:16>(v3713)
  t193 = extract<15:8>(v3713)
  t194 = extract<63:56>(v4250)
  t195 = extract<55:48>(v4250)
  t196 = extract<47:40>(v4250)
  t197 = extract<39:32>(v4250)
  t198 = extract<31:24>(v4250)
  t199 = extract<23:16>(v4250)
  t200 = extract<15:8>(v4250)
  t201 = extract<63:56>(v5425)
  t202 = extract<55:48>(v5425)
  t203 = extract<47:40>(v5425)
  t204 = extract<39:32>(v5425)
  t205 = extract<31:24>(v5425)
  t206 = extract<23:16>(v5425)
  t207 = extract<15:8>(v5425)
  t208 = extract<63:56>(v5531)
  t209 = extract<55:48>(v5531)
  t210 = extract<47:40>(v5531)
  t211 = extract<39:32>(v5531)
  t212 = extract<31:24>(v5531)
  t213 = extract<23:16>(v5531)
  t214 = extract<15:8>(v5531)
  t215 = extract<63:56>(v5805)
  t216 = extract<55:48>(v5805)
  t217 = extract<47:40>(v5805)
  t218 = extract<39:32>(v5805)
  t219 = extract<31:24>(v5805)
  t220 = extract<23:16>(v5805)
  t221 = extract<15:8>(v5805)
  t222 = extract<63:56>(v6149)
  t223 = extract<55:48>(v6149)
  t224 = extract<47:40>(v6149)
  t225 = extract<39:32>(v6149)
  t226 = extract<31:24>(v6149)
  t227 = extract<23:16>(v6149)
  t228 = extract<15:8>(v6149)
  t229 = extract<63:56>(v6179)
  t230 = extract<55:48>(v6179)
  t231 = extract<47:40>(v6179)
  t232 = extract<39:32>(v6179)
  t233 = extract<31:24>(v6179)
  t234 = extract<23:16>(v6179)
  t235 = extract<15:8>(v6179)
  t236 = extract<7:0>(v6320)
  t237 = (0x2 * extract<7:0>(v6320))
  t238 = (0x3 * extract<7:0>(v6320))
  t239 = (0x4 * extract<7:0>(v6320))
  t240 = (0x5 * extract<7:0>(v6320))
  t241 = (0x6 * extract<7:0>(v6320))
  t242 = (0x7 * extract<7:0>(v6320))
  t243 = (0x8 * extract<7:0>(v6320))
  t244 = (0x9 * extract<7:0>(v6320))
  t245 = (0xa * extract<7:0>(v6320))
  t246 = (0xb * extract<7:0>(v6320))
  t247 = (0xc * extract<7:0>(v6320))
  t248 = (0xd * extract<7:0>(v6320))
  t249 = (0xe * extract<7:0>(v6320))
  t250 = (0xf * extract<7:0>(v6320))
  t251 = (0x10 * extract<7:0>(v6320))
  t252 = (0x11 * extract<7:0>(v6320))
  t253 = (0x12 * extract<7:0>(v6320))
  t254 = (0x13 * extract<7:0>(v6320))
  t255 = (0x14 * extract<7:0>(v6320))
  t256 = (0x15 * extract<7:0>(v6320))
  t257 = (0x16 * extract<7:0>(v6320))
  t258 = (0x17 * extract<7:0>(v6320))
  t259 = (0x18 * extract<7:0>(v6320))
  t260 = (0x19 * extract<7:0>(v6320))
  t261 = (0x1a * extract<7:0>(v6320))
  t262 = (0x1b * extract<7:0>(v6320))
  t263 = (0x1c * extract<7:0>(v6320))
  t264 = (0x1d * extract<7:0>(v6320))
  t265 = (0x1e * extract<7:0>(v6320))
  t266 = (0x1f * extract<7:0>(v6320))
  t267 = (0x20 * extract<7:0>(v6320))
  t268 = (0x21 * extract<7:0>(v6320))
  t269 = (0x22 * extract<7:0>(v6320))
  t270 = (0x23 * extract<7:0>(v6320))
  t271 = (0x24 * extract<7:0>(v6320))
  t272 = (0x25 * extract<7:0>(v6320))
  t273 = (0x26 * extract<7:0>(v6320))
  t274 = (0x27 * extract<7:0>(v6320))
  t275 = (0x28 * extract<7:0>(v6320))
  t276 = (0x29 * extract<7:0>(v6320))
  t277 = (0x2a * extract<7:0>(v6320))
  t278 = (0x2b * extract<7:0>(v6320))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401bec61: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412e92b9: mov rbp, rsp
    rbp = v2770;

    // 0x1412e92c3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1412e92cb: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1412e9307: mov r13, r8
    r13 = v2841;

    // 0x1412e9320: mov r15, rdi
    r15 = v2822;

    // 0x1412e9330: mov rdi, rsi
    rdi = v2874;

    // 0x1412e9343: imul r8, rax
    r8 = v2894;

    // 0x1412e9364: xor rdi, qword ptr [r12 + 0x158]
    rdi = t1;

    // 0x1412e9394: mov r8, rsi
    r8 = v2874;

    // 0x1412e93a7: mov r8, rdi
    r8 = v2999;

    // 0x1412e93be: sub r10, r8
    r10 = v3022;

    // 0x1412e93ce: sub rdi, r8
    rdi = v2999;

    // 0x1412e93d4: add r9, r8
    r9 = v3056;

    // 0x1412e93db: sub rdi, r11
    rdi = v3048;

    // 0x1412e93e6: add r9, r11
    r9 = v3064;

    // 0x1412e93e9: add r9, rdi
    r9 = v3099;

    // 0x1412e9409: mov rsi, rdi
    rsi = v3134;

    // 0x1412e9420: sub r8, rsi
    r8 = v3157;

    // 0x1412e943b: sub rdi, rsi
    rdi = v3134;

    // 0x1412e943e: sub rdi, r11
    rdi = v3206;

    // 0x1412e9445: add r10, rsi
    r10 = v3183;

    // 0x1412e9448: add r10, r11
    r10 = v3226;

    // 0x1412e944b: add r10, rdi
    r10 = v3234;

    // 0x1412e947c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1412e949f: add r11, rdi
    r11 = v3320;

    // 0x1412e94a2: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1412e94b4: mov rdi, rax
    rdi = v3340;

    // 0x1412e94b7: xor rdi, rsi
    rdi = v3342;

    // 0x1412e94be: mov rcx, rdi
    rcx = v3353;

    // 0x1412e94c5: mov r8, rdi
    r8 = v3353;

    // 0x1412e94dc: mov rbx, r12
    rbx = v2673;

    // 0x1412e94df: mov r12, rax
    r12 = v3340;

    // 0x1412e94e2: xor r12, r15
    r12 = v3389;

    // 0x1412e94e9: mov rcx, r12
    rcx = v3402;

    // 0x1412e94f0: mov rdi, r12
    rdi = v3402;

    // 0x1412e94f7: shr rdi, cl
    rdi = v3417;

    // 0x1412e9512: mov r12, rax
    r12 = v3340;

    // 0x1412e9515: xor r12, r15
    r12 = v3453;

    // 0x1412e951c: mov rcx, r12
    rcx = v3464;

    // 0x1412e9523: mov r13, r12
    r13 = v3464;

    // 0x1412e955b: mov r12, rax
    r12 = v3340;

    // 0x1412e9562: xor r12, r15
    r12 = v3530;

    // 0x1412e9569: mov rcx, r12
    rcx = v3552;

    // 0x1412e9570: mov r13, r12
    r13 = v3552;

    // 0x1412e959b: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1412e95a2: mov r13, qword ptr [rbx + 8]
    r13 = v2048;

    // 0x1412e95a6: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x1412e95b9: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x1412e95c7: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x1412e95d5: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x1412e95e3: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x1412e9623: xor rax, rdx
    rax = v3758;

    // 0x1412e962a: mov rcx, rax
    rcx = v3767;

    // 0x1412e9631: mov r12, rax
    r12 = v3767;

    // 0x1412e9638: shr r12, cl
    r12 = v3782;

    // 0x1412e9665: mov r8, rdx
    r8 = v3844;

    // 0x1412e9672: mov rdi, r13
    rdi = v3646;

    // 0x1412e9675: xor rdi, rdx
    rdi = t2;

    // 0x1412e9678: imul rdi, rdx
    rdi = t3;

    // 0x1412e967c: mov rcx, rdi
    rcx = v3859;

    // 0x1412e967f: shr rcx, 0x3c
    rcx = t4;

    // 0x1412e9683: mov r9, rdi
    r9 = v3859;

    // 0x1412e9686: shr r9, 0x20
    r9 = t5;

    // 0x1412e968a: shr r9, cl
    r9 = t6;

    // 0x1412e9694: xor r9, rdi
    r9 = t7;

    // 0x1412e9697: imul r9, rdx
    r9 = t8;

    // 0x1412e96a5: mov r10, r13
    r10 = v3646;

    // 0x1412e96a8: xor r10, rdi
    r10 = t9;

    // 0x1412e96ab: imul r10, rdi
    r10 = t10;

    // 0x1412e96af: mov rcx, r10
    rcx = v3928;

    // 0x1412e96b2: shr rcx, 0x3c
    rcx = t11;

    // 0x1412e96b6: mov rdx, r10
    rdx = v3928;

    // 0x1412e96b9: shr rdx, 0x20
    rdx = t12;

    // 0x1412e96bd: shr rdx, cl
    rdx = t13;

    // 0x1412e96c0: xor rdx, r10
    rdx = t14;

    // 0x1412e96c3: imul rdx, rdi
    rdx = t15;

    // 0x1412e96c7: xor r9, rdx
    r9 = t16;

    // 0x1412e96d4: xor rdi, r9
    rdi = t17;

    // 0x1412e96e1: mov r11, r13
    r11 = v3646;

    // 0x1412e96e4: xor r11, r10
    r11 = t18;

    // 0x1412e96e7: imul r11, r10
    r11 = t19;

    // 0x1412e96eb: mov rcx, r11
    rcx = v3995;

    // 0x1412e96ee: shr rcx, 0x3c
    rcx = t20;

    // 0x1412e96f2: mov r9, r11
    r9 = v3995;

    // 0x1412e96f5: shr r9, 0x20
    r9 = t21;

    // 0x1412e96f9: shr r9, cl
    r9 = t22;

    // 0x1412e96fc: xor r9, r11
    r9 = t23;

    // 0x1412e96ff: imul r9, r10
    r9 = t24;

    // 0x1412e9703: xor r9, rdx
    r9 = t25;

    // 0x1412e9710: mov r11, r13
    r11 = v3646;

    // 0x1412e9713: xor r11, r10
    r11 = t26;

    // 0x1412e9716: imul r11, r10
    r11 = t27;

    // 0x1412e971a: mov rcx, r11
    rcx = v4053;

    // 0x1412e971d: shr rcx, 0x3c
    rcx = t28;

    // 0x1412e9721: mov r15, r11
    r15 = v4053;

    // 0x1412e9724: shr r15, 0x20
    r15 = t29;

    // 0x1412e9728: shr r15, cl
    r15 = t30;

    // 0x1412e9735: xor rcx, r9
    rcx = t31;

    // 0x1412e9738: or rcx, rdi
    rcx = t32;

    // 0x1412e973b: xor r15, r11
    r15 = t33;

    // 0x1412e973e: imul r15, r10
    r15 = t34;

    // 0x1412e9742: xor r15, rdx
    r15 = t35;

    // 0x1412e974f: xor rdi, r15
    rdi = t36;

    // 0x1412e9756: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2794;

    // 0x1412e976d: sub r9, rsi
    r9 = v4151;

    // 0x1412e9777: or rdi, rcx
    rdi = t37;

    // 0x1412e977a: sete r8b
    r8 = t38;

    // 0x1412e9788: mov r10, r13
    r10 = v3646;

    // 0x1412e978b: xor r10, rdi
    r10 = t39;

    // 0x1412e978e: imul r10, rdi
    r10 = t40;

    // 0x1412e9792: mov rcx, r10
    rcx = v4192;

    // 0x1412e9795: shr rcx, 0x3c
    rcx = t41;

    // 0x1412e9799: mov r11, r10
    r11 = v4192;

    // 0x1412e979c: shr r11, 0x20
    r11 = t42;

    // 0x1412e97a0: shr r11, cl
    r11 = t43;

    // 0x1412e97aa: xor r11, r10
    r11 = t44;

    // 0x1412e97ad: imul r11, rdi
    r11 = t45;

    // 0x1412e97b1: xor r11, rdx
    r11 = t46;

    // 0x1412e97bb: add r9, rsi
    r9 = v4125;

    // 0x1412e97be: mov rax, r11
    rax = v4250;

    // 0x1412e97c1: sub rax, r9
    rax = v4276;

    // 0x1412e97ce: add r11, rax
    r11 = t47;

    // 0x1412e97d5: add r11, r9
    r11 = v4268;

    // 0x1412e97e2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3661;

    // 0x1412e97e6: mov rax, rdi
    rax = v4310;

    // 0x1412e97f0: mov rcx, rax
    rcx = v4321;

    // 0x1412e97f7: mov rdx, rax
    rdx = v4321;

    // 0x1412e980e: mov r10, rdi
    r10 = v4310;

    // 0x1412e9818: mov rcx, r10
    rcx = v4368;

    // 0x1412e981f: mov rax, r10
    rax = v4368;

    // 0x1412e9841: mov r9, rdi
    r9 = v4310;

    // 0x1412e984b: mov rcx, r9
    rcx = v4430;

    // 0x1412e9852: mov r10, r9
    r10 = v4430;

    // 0x1412e9869: mov r14, rcx
    r14 = v4461;

    // 0x1412e988a: mov r10, rcx
    r10 = v4501;

    // 0x1412e989e: mov rsi, rdi
    rsi = v4310;

    // 0x1412e98a1: mov r8, rdi
    r8 = v4310;

    // 0x1412e98ab: mov rcx, rsi
    rcx = v4534;

    // 0x1412e98b2: mov r9, rsi
    r9 = v4534;

    // 0x1412e98d3: mov rsi, rcx
    rsi = v4583;

    // 0x1412e98dd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2843;

    // 0x1412e98ef: sub rdi, r11
    rdi = v4614;

    // 0x1412e98fd: mov rcx, r10
    rcx = v4508;

    // 0x1412e9921: mov r9, r8
    r9 = v4525;

    // 0x1412e992b: mov rcx, r9
    rcx = v4690;

    // 0x1412e9932: mov r14, r9
    r14 = v4690;

    // 0x1412e9946: mov rax, r14
    rax = v4730;

    // 0x1412e9949: sub rax, r11
    rax = v4737;

    // 0x1412e994c: sub rax, rdi
    rax = v4739;

    // 0x1412e9966: mov r8, qword ptr [rbp - 0x18]
    r8 = v3340;

    // 0x1412e996a: mov r15, r8
    r15 = v4767;

    // 0x1412e996d: xor r15, r10
    r15 = v4765;

    // 0x1412e9974: mov rcx, r15
    rcx = v4778;

    // 0x1412e997b: mov r9, r15
    r9 = v4778;

    // 0x1412e998f: mov rax, r8
    rax = v4767;

    // 0x1412e9992: xor rax, r12
    rax = v4807;

    // 0x1412e9999: mov rcx, rax
    rcx = v4818;

    // 0x1412e99a0: mov rdx, rax
    rdx = v4818;

    // 0x1412e99d2: mov r9, r8
    r9 = v4767;

    // 0x1412e99d5: xor r9, rax
    r9 = v4885;

    // 0x1412e99dc: mov rcx, r9
    rcx = v4896;

    // 0x1412e99e3: mov r15, r9
    r15 = v4896;

    // 0x1412e9a08: mov r12, qword ptr [rbp - 0x10]
    r12 = v2868;

    // 0x1412e9a16: add r9, r11
    r9 = v4300;

    // 0x1412e9a23: sub r15, r9
    r15 = v4977;

    // 0x1412e9a44: mov rax, r8
    rax = v4767;

    // 0x1412e9a47: xor rax, r10
    rax = v5020;

    // 0x1412e9a4e: mov rcx, rax
    rcx = v5031;

    // 0x1412e9a55: mov r12, rax
    r12 = v5031;

    // 0x1412e9a83: mov r12, rcx
    r12 = v5094;

    // 0x1412e9a90: xor r8, rax
    r8 = v5103;

    // 0x1412e9a97: mov rcx, r8
    rcx = v5112;

    // 0x1412e9a9e: mov r10, r8
    r10 = v5112;

    // 0x1412e9ab2: sub r10, r11
    r10 = v5152;

    // 0x1412e9ab5: sub r10, rdi
    r10 = v5159;

    // 0x1412e9ab8: sub r10, rsi
    r10 = v5167;

    // 0x1412e9abb: sub r10, r15
    r10 = v5175;

    // 0x1412e9acb: mov r8, qword ptr [rbp - 0x60]
    r8 = v3633;

    // 0x1412e9acf: add r9, r8
    r9 = v5201;

    // 0x1412e9ad2: add r9, r15
    r9 = v5203;

    // 0x1412e9aea: add rcx, rax
    rcx = v5221;

    // 0x1412e9aed: mov r15, rcx
    r15 = v5244;

    // 0x1412e9af4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2933;

    // 0x1412e9af8: sub r13, rcx
    r13 = t48;

    // 0x1412e9afb: mov rax, qword ptr [rbp - 0x40]
    rax = v4133;

    // 0x1412e9aff: or rax, qword ptr [rbp - 0x68]
    rax = v4221;

    // 0x1412e9b07: mov rdx, rax
    rdx = v5277;

    // 0x1412e9b0a: or rdx, qword ptr [rbp - 0x50]
    rdx = v3888;

    // 0x1412e9b12: mov rax, rdx
    rax = v5297;

    // 0x1412e9b19: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3728;

    // 0x1412e9b1d: sub rdx, rcx
    rdx = t49;

    // 0x1412e9b20: add rcx, rax
    rcx = v5265;

    // 0x1412e9b23: sub rdx, rax
    rdx = v5323;

    // 0x1412e9b26: sub r13, rax
    r13 = v5267;

    // 0x1412e9b29: mov r11, qword ptr [rbp - 0x88]
    r11 = v4661;

    // 0x1412e9b30: mov rax, r11
    rax = v5355;

    // 0x1412e9b33: or rax, qword ptr [rbp - 0x48]
    rax = v4624;

    // 0x1412e9b3f: add rcx, rdx
    rcx = v5331;

    // 0x1412e9b42: sub r13, rdx
    r13 = v5347;

    // 0x1412e9b45: mov rax, r12
    rax = v5101;

    // 0x1412e9b48: mov r12, qword ptr [rbp - 0x80]
    r12 = v4987;

    // 0x1412e9b4c: or rax, r12
    rax = v5399;

    // 0x1412e9b53: mov rdi, rax
    rdi = v5401;

    // 0x1412e9b5a: add r13, rcx
    r13 = v5381;

    // 0x1412e9b5d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4583;

    // 0x1412e9b6b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2794;

    // 0x1412e9b73: mov r9, qword ptr [rbp - 0x70]
    r9 = v3743;

    // 0x1412e9b77: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3648;

    // 0x1412e9b7e: sub rbx, r9
    rbx = v5450;

    // 0x1412e9b8d: mov r10, qword ptr [rbp - 0x78]
    r10 = v3391;

    // 0x1412e9ba3: or r15, rdi
    r15 = v5516;

    // 0x1412e9ba6: mov rax, rbx
    rax = v5452;

    // 0x1412e9ba9: imul rax, r15
    rax = v5525;

    // 0x1412e9bad: add rax, r9
    rax = v5527;

    // 0x1412e9bc1: mov rax, r8
    rax = v5201;

    // 0x1412e9bd7: mov rdx, r11
    rdx = v5355;

    // 0x1412e9bde: sub rax, r8
    rax = v5561;

    // 0x1412e9bfc: mov rax, qword ptr [rbp - 0x50]
    rax = v3888;

    // 0x1412e9c0e: add rbx, r14
    rbx = v5623;

    // 0x1412e9c11: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5277;

    // 0x1412e9c19: sub r14, rbx
    r14 = v5619;

    // 0x1412e9c26: add r10, r14
    r10 = v5647;

    // 0x1412e9c29: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4624;

    // 0x1412e9c31: sub r14, r10
    r14 = v5639;

    // 0x1412e9c3e: add rsi, r14
    rsi = v5671;

    // 0x1412e9c45: mov r13, rdx
    r13 = v5587;

    // 0x1412e9c48: sub r14, rsi
    r14 = v5663;

    // 0x1412e9c55: add rdx, r14
    rdx = v5695;

    // 0x1412e9c5c: or r12, rcx
    r12 = v5657;

    // 0x1412e9c5f: or r12, r13
    r12 = v5685;

    // 0x1412e9c62: or r12, rdi
    r12 = v5633;

    // 0x1412e9c73: or rax, qword ptr [rbp - 0x10]
    rax = v5101;

    // 0x1412e9c77: or rax, r12
    rax = v5723;

    // 0x1412e9c7a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3661;

    // 0x1412e9c7e: mov r12, rcx
    r12 = v5750;

    // 0x1412e9c81: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3743;

    // 0x1412e9c85: sub r12, rdi
    r12 = v5752;

    // 0x1412e9c8c: add rax, rdi
    rax = v5754;

    // 0x1412e9c8f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3391;

    // 0x1412e9c97: mov rax, qword ptr [rbp - 0xc0]
    rax = v3687;

    // 0x1412e9c9e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3700;

    // 0x1412e9ca5: sub rax, r12
    rax = t50;

    // 0x1412e9ca8: imul rax, r15
    rax = v5793;

    // 0x1412e9cac: add rax, r12
    rax = t51;

    // 0x1412e9cb6: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3713;

    // 0x1412e9cbd: sub r12, rcx
    r12 = t52;

    // 0x1412e9cc0: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3674;

    // 0x1412e9cc7: sub r15, rcx
    r15 = t53;

    // 0x1412e9cca: mov rax, rcx
    rax = v5750;

    // 0x1412e9ccd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5297;

    // 0x1412e9cd5: sub r15, rcx
    r15 = v5836;

    // 0x1412e9cdd: add rax, rcx
    rax = v5844;

    // 0x1412e9ce0: sub r12, rcx
    r12 = v5826;

    // 0x1412e9ce3: add rax, r15
    rax = v5864;

    // 0x1412e9ce6: sub r12, r15
    r12 = v5872;

    // 0x1412e9cee: add r12, rax
    r12 = v5880;

    // 0x1412e9cf1: mov rcx, rdi
    rcx = v5776;

    // 0x1412e9cfb: add r8, r9
    r8 = v5552;

    // 0x1412e9d0b: add rax, r11
    rax = v5931;

    // 0x1412e9d1f: add rax, qword ptr [rbp - 0xa8]
    rax = t54;

    // 0x1412e9d2b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3297;

    // 0x1412e9d32: mov r9, qword ptr [rbp - 0x60]
    r9 = v3633;

    // 0x1412e9d46: add rdi, rax
    rdi = v5986;

    // 0x1412e9d50: mov r12, rcx
    r12 = v5908;

    // 0x1412e9d53: sub r14, rdx
    r14 = v5687;

    // 0x1412e9d60: add rax, r14
    rax = v6023;

    // 0x1412e9d68: add r13, r8
    r13 = v5972;

    // 0x1412e9d6b: add r13, rbx
    r13 = v6037;

    // 0x1412e9d6e: add r13, r10
    r13 = v6045;

    // 0x1412e9d71: add r13, rsi
    r13 = v6053;

    // 0x1412e9d74: add r13, rdx
    r13 = v6061;

    // 0x1412e9d77: add r13, rax
    r13 = v6069;

    // 0x1412e9d92: pop rbp
    rbp = v2057;

    // 0x14043647b: mov rsp, r12
    rsp = v6013;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5425;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5531;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5768;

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
    r9 = v5805;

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
    rdx = v5900;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6129;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6129;

    // 0x140016112: imul r9, r8
    r9 = t55;

    // 0x140016116: mov r10, r9
    r10 = v6245;

    // 0x140016119: shr r10, 0x20
    r10 = t56;

    // 0x14001611d: mov rcx, r9
    rcx = v6245;

    // 0x140016120: shr rcx, 0x3c
    rcx = t57;

    // 0x140016124: shr r10, cl
    r10 = t58;

    // 0x140016127: xor r10, r9
    r10 = t59;

    // 0x14001612a: imul r10, r8
    r10 = t60;

    // 0x14001612e: xor r10, rax
    r10 = t61;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t62;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t63;

    // 0x140016155: xor rcx, rax
    rcx = t64;

    // 0x140016158: xor rcx, rdx
    rcx = t65;

    // 0x140016165: imul rax, r10
    rax = t66;

    // 0x140016170: sub rdx, rax
    rdx = t67;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t68;
    *(uint8_t*)0x7fff001fee4e = t69;
    *(uint8_t*)0x7fff001fee4d = t70;
    *(uint8_t*)0x7fff001fee4c = t71;
    *(uint8_t*)0x7fff001fee4b = t72;
    *(uint8_t*)0x7fff001fee4a = t73;
    *(uint8_t*)0x7fff001fee49 = t74;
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
    *(uint8_t*)0x7fff001fee77 = t75;
    *(uint8_t*)0x7fff001fee76 = t76;
    *(uint8_t*)0x7fff001fee75 = t77;
    *(uint8_t*)0x7fff001fee74 = t78;
    *(uint8_t*)0x7fff001fee73 = t79;
    *(uint8_t*)0x7fff001fee72 = t80;
    *(uint8_t*)0x7fff001fee71 = t81;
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
    *(uint8_t*)0x7fff001fee97 = t82;
    *(uint8_t*)0x7fff001fee96 = t83;
    *(uint8_t*)0x7fff001fee95 = t84;
    *(uint8_t*)0x7fff001fee94 = t85;
    *(uint8_t*)0x7fff001fee93 = t86;
    *(uint8_t*)0x7fff001fee92 = t87;
    *(uint8_t*)0x7fff001fee91 = t88;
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
    *(uint8_t*)0x7fff001feecf = t89;
    *(uint8_t*)0x7fff001feece = t90;
    *(uint8_t*)0x7fff001feecd = t91;
    *(uint8_t*)0x7fff001feecc = t92;
    *(uint8_t*)0x7fff001feecb = t93;
    *(uint8_t*)0x7fff001feeca = t94;
    *(uint8_t*)0x7fff001feec9 = t95;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t96;
    *(uint8_t*)0x7fff001fee26 = t97;
    *(uint8_t*)0x7fff001fee25 = t98;
    *(uint8_t*)0x7fff001fee24 = t99;
    *(uint8_t*)0x7fff001fee23 = t100;
    *(uint8_t*)0x7fff001fee22 = t101;
    *(uint8_t*)0x7fff001fee21 = t102;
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
    *(uint8_t*)0x7fff001fef2f = t103;
    *(uint8_t*)0x7fff001fef2e = t104;
    *(uint8_t*)0x7fff001fef2d = t105;
    *(uint8_t*)0x7fff001fef2c = t106;
    *(uint8_t*)0x7fff001fef2b = t107;
    *(uint8_t*)0x7fff001fef2a = t108;
    *(uint8_t*)0x7fff001fef29 = t109;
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
    *(uint8_t*)0x7fff001fef3f = t110;
    *(uint8_t*)0x7fff001fef3e = t111;
    *(uint8_t*)0x7fff001fef3d = t112;
    *(uint8_t*)0x7fff001fef3c = t113;
    *(uint8_t*)0x7fff001fef3b = t114;
    *(uint8_t*)0x7fff001fef3a = t115;
    *(uint8_t*)0x7fff001fef39 = t116;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t117;
    *(uint8_t*)0x7fff001fef46 = t118;
    *(uint8_t*)0x7fff001fef45 = t119;
    *(uint8_t*)0x7fff001fef44 = t120;
    *(uint8_t*)0x7fff001fef43 = t121;
    *(uint8_t*)0x7fff001fef42 = t122;
    *(uint8_t*)0x7fff001fef41 = t123;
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
    *(uint8_t*)0x7fff001fef67 = t124;
    *(uint8_t*)0x7fff001fef66 = t125;
    *(uint8_t*)0x7fff001fef65 = t126;
    *(uint8_t*)0x7fff001fef64 = t127;
    *(uint8_t*)0x7fff001fef63 = t128;
    *(uint8_t*)0x7fff001fef62 = t129;
    *(uint8_t*)0x7fff001fef61 = t130;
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
    *(uint8_t*)0x7fff001fef97 = t131;
    *(uint8_t*)0x7fff001fef96 = t132;
    *(uint8_t*)0x7fff001fef95 = t133;
    *(uint8_t*)0x7fff001fef94 = t134;
    *(uint8_t*)0x7fff001fef93 = t135;
    *(uint8_t*)0x7fff001fef92 = t136;
    *(uint8_t*)0x7fff001fef91 = t137;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t138;
    *(uint8_t*)0x7fff001fef9e = t139;
    *(uint8_t*)0x7fff001fef9d = t140;
    *(uint8_t*)0x7fff001fef9c = t141;
    *(uint8_t*)0x7fff001fef9b = t142;
    *(uint8_t*)0x7fff001fef9a = t143;
    *(uint8_t*)0x7fff001fef99 = t144;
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
    *(uint8_t*)0x7fff001fefb7 = t145;
    *(uint8_t*)0x7fff001fefb6 = t146;
    *(uint8_t*)0x7fff001fefb5 = t147;
    *(uint8_t*)0x7fff001fefb4 = t148;
    *(uint8_t*)0x7fff001fefb3 = t149;
    *(uint8_t*)0x7fff001fefb2 = t150;
    *(uint8_t*)0x7fff001fefb1 = t151;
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

    // 0x1403d0b46: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401bec72: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401bec83: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412e92b8: push rbp
    *(uint8_t*)0x7fff001fee37 = t124;
    *(uint8_t*)0x7fff001fee36 = t125;
    *(uint8_t*)0x7fff001fee35 = t126;
    *(uint8_t*)0x7fff001fee34 = t127;
    *(uint8_t*)0x7fff001fee33 = t128;
    *(uint8_t*)0x7fff001fee32 = t129;
    *(uint8_t*)0x7fff001fee31 = t130;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412e92ec: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x669d696afc434b1a;

    // 0x1412e9300: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd7ece908c696ee60;

    // 0x1412e9314: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd7ece908c696ee5f;

    // 0x1412e931a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1412e936c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t152;
    *(uint8_t*)0x7fff001fee06 = t153;
    *(uint8_t*)0x7fff001fee05 = t154;
    *(uint8_t*)0x7fff001fee04 = t155;
    *(uint8_t*)0x7fff001fee03 = t156;
    *(uint8_t*)0x7fff001fee02 = t157;
    *(uint8_t*)0x7fff001fee01 = t158;
    *(uint64_t*)0x7fff001fee00 = v2933;

    // 0x1412e938d: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xffe8bec919564df0;

    // 0x1412e93de: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x1412e9433: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x1412e9458: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x34;
    *(uint8_t*)0x7fff001fedfe = 0x8b;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0x68;
    *(uint8_t*)0x7fff001fedfb = 0xd2;
    *(uint8_t*)0x7fff001fedfa = 0xb;
    *(uint8_t*)0x7fff001fedf9 = 0xb5;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1412e9484: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3297;

    // 0x1412e955e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3340;

    // 0x1412e9597: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3391;

    // 0x1412e959e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xd3;
    *(uint8_t*)0x7fff001fedd6 = 0x32;
    *(uint8_t*)0x7fff001fedd5 = 0x55;
    *(uint8_t*)0x7fff001fedd4 = 0x95;
    *(uint8_t*)0x7fff001fedd3 = 0x43;
    *(uint8_t*)0x7fff001fedd2 = 0xfe;
    *(uint8_t*)0x7fff001fedd1 = 0x70;
    *(uint64_t*)0x7fff001fedd0 = v3633;

    // 0x1412e95aa: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t159;
    *(uint8_t*)0x7fff001fed86 = t160;
    *(uint8_t*)0x7fff001fed85 = t161;
    *(uint8_t*)0x7fff001fed84 = t162;
    *(uint8_t*)0x7fff001fed83 = t163;
    *(uint8_t*)0x7fff001fed82 = t164;
    *(uint8_t*)0x7fff001fed81 = t165;
    *(uint64_t*)0x7fff001fed80 = v3648;

    // 0x1412e95b5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3661;

    // 0x1412e95c0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t166;
    *(uint8_t*)0x7fff001fed66 = t167;
    *(uint8_t*)0x7fff001fed65 = t168;
    *(uint8_t*)0x7fff001fed64 = t169;
    *(uint8_t*)0x7fff001fed63 = t170;
    *(uint8_t*)0x7fff001fed62 = t171;
    *(uint8_t*)0x7fff001fed61 = t172;
    *(uint64_t*)0x7fff001fed60 = v3674;

    // 0x1412e95ce: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t173;
    *(uint8_t*)0x7fff001fed76 = t174;
    *(uint8_t*)0x7fff001fed75 = t175;
    *(uint8_t*)0x7fff001fed74 = t176;
    *(uint8_t*)0x7fff001fed73 = t177;
    *(uint8_t*)0x7fff001fed72 = t178;
    *(uint8_t*)0x7fff001fed71 = t179;
    *(uint64_t*)0x7fff001fed70 = v3687;

    // 0x1412e95dc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t180;
    *(uint8_t*)0x7fff001fed7e = t181;
    *(uint8_t*)0x7fff001fed7d = t182;
    *(uint8_t*)0x7fff001fed7c = t183;
    *(uint8_t*)0x7fff001fed7b = t184;
    *(uint8_t*)0x7fff001fed7a = t185;
    *(uint8_t*)0x7fff001fed79 = t186;
    *(uint64_t*)0x7fff001fed78 = v3700;

    // 0x1412e95ea: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t187;
    *(uint8_t*)0x7fff001fed6e = t188;
    *(uint8_t*)0x7fff001fed6d = t189;
    *(uint8_t*)0x7fff001fed6c = t190;
    *(uint8_t*)0x7fff001fed6b = t191;
    *(uint8_t*)0x7fff001fed6a = t192;
    *(uint8_t*)0x7fff001fed69 = t193;
    *(uint64_t*)0x7fff001fed68 = v3713;

    // 0x1412e95ff: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3728;

    // 0x1412e9611: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3743;

    // 0x1412e9645: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3332;

    // 0x1412e965f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x71f9312f2c52b47d;

    // 0x1412e9690: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3888;

    // 0x1412e975f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4133;

    // 0x1412e97a6: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4221;

    // 0x1412e97b4: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t194;
    *(uint8_t*)0x7fff001fed8e = t195;
    *(uint8_t*)0x7fff001fed8d = t196;
    *(uint8_t*)0x7fff001fed8c = t197;
    *(uint8_t*)0x7fff001fed8b = t198;
    *(uint8_t*)0x7fff001fed8a = t199;
    *(uint8_t*)0x7fff001fed89 = t200;
    *(uint64_t*)0x7fff001fed88 = v4250;

    // 0x1412e986c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x76;
    *(uint8_t*)0x7fff001fed96 = 0xfd;
    *(uint8_t*)0x7fff001fed95 = 0xb;
    *(uint8_t*)0x7fff001fed94 = 0xa5;
    *(uint8_t*)0x7fff001fed93 = 0x6a;
    *(uint8_t*)0x7fff001fed92 = 0xa1;
    *(uint8_t*)0x7fff001fed91 = 0x4d;
    *(uint64_t*)0x7fff001fed90 = v4461;

    // 0x1412e988d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x8;
    *(uint8_t*)0x7fff001fed9e = 0xaa;
    *(uint8_t*)0x7fff001fed9d = 0xeb;
    *(uint8_t*)0x7fff001fed9c = 0xb3;
    *(uint8_t*)0x7fff001fed9b = 0x5e;
    *(uint8_t*)0x7fff001fed9a = 0xc6;
    *(uint8_t*)0x7fff001fed99 = 0x53;
    *(uint64_t*)0x7fff001fed98 = v4501;

    // 0x1412e98d6: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa9;
    *(uint8_t*)0x7fff001feda6 = 0xc2;
    *(uint8_t*)0x7fff001feda5 = 0xb6;
    *(uint8_t*)0x7fff001feda4 = 0xba;
    *(uint8_t*)0x7fff001feda3 = 0x77;
    *(uint8_t*)0x7fff001feda2 = 0x4e;
    *(uint8_t*)0x7fff001feda1 = 0xf2;
    *(uint64_t*)0x7fff001feda0 = v4583;

    // 0x1412e98f5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4624;

    // 0x1412e9910: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4661;

    // 0x1412e9a29: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4987;

    // 0x1412e9a73: cmp r12, rax
    *(bytes<0>*)<sym> = 0x24ec4181a207da0c;

    // 0x1412e9ae2: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5101;

    // 0x1412e9af0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x5a;
    *(uint8_t*)0x7fff001fee16 = 0x97;
    *(uint8_t*)0x7fff001fee15 = 0x8b;
    *(uint8_t*)0x7fff001fee14 = 0x50;
    *(uint8_t*)0x7fff001fee13 = 0xaf;
    *(uint8_t*)0x7fff001fee12 = 0x14;
    *(uint8_t*)0x7fff001fee11 = 0x28;
    *(uint64_t*)0x7fff001fee10 = v5244;

    // 0x1412e9b03: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5277;

    // 0x1412e9b0e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5297;

    // 0x1412e9b37: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5359;

    // 0x1412e9b56: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5401;

    // 0x1412e9b91: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = 0x5a;
    *(uint8_t*)0x7fff001fee46 = 0x97;
    *(uint8_t*)0x7fff001fee45 = 0x8b;
    *(uint8_t*)0x7fff001fee44 = 0x50;
    *(uint8_t*)0x7fff001fee43 = 0xaf;
    *(uint8_t*)0x7fff001fee42 = 0x14;
    *(uint8_t*)0x7fff001fee41 = 0x28;
    *(uint64_t*)0x7fff001fee40 = v5252;

    // 0x1412e9b94: mov qword ptr [r10 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
    *(uint64_t*)0x7fff001fee48 = v5425;

    // 0x1412e9bb0: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
    *(uint64_t*)0x7fff001fee70 = v5531;

    // 0x1412e9c93: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v5768;

    // 0x1412e9caf: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v5805;

    // 0x1412e9cf4: mov qword ptr [rdi + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v5900;

    // 0x1412e9d0e: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6a;
    *(uint8_t*)0x7fff001fefde = 0xd6;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0xb8;
    *(uint8_t*)0x7fff001fefdb = 0x73;
    *(uint8_t*)0x7fff001fefda = 0xa1;
    *(uint8_t*)0x7fff001fefd9 = 0x95;
    *(uint64_t*)0x7fff001fefd8 = v5939;

    // 0x1412e9d49: mov qword ptr [rcx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3d;
    *(uint8_t*)0x7fff001fefe1 = 0x1d;
    *(uint64_t*)0x7fff001fefe0 = v5994;

    // 0x14043647e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x140436483;

    // 0x14043648b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x14043648f;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t222;
    *(uint8_t*)0x7fff001feff6 = t223;
    *(uint8_t*)0x7fff001feff5 = t224;
    *(uint8_t*)0x7fff001feff4 = t225;
    *(uint8_t*)0x7fff001feff3 = t226;
    *(uint8_t*)0x7fff001feff2 = t227;
    *(uint8_t*)0x7fff001feff1 = t228;
    *(uint64_t*)0x7fff001feff0 = v6149;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t229;
    *(uint8_t*)0x7fff001fefee = t230;
    *(uint8_t*)0x7fff001fefed = t231;
    *(uint8_t*)0x7fff001fefec = t232;
    *(uint8_t*)0x7fff001fefeb = t233;
    *(uint8_t*)0x7fff001fefea = t234;
    *(uint8_t*)0x7fff001fefe9 = t235;
    *(uint64_t*)0x7fff001fefe8 = v6179;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x7a2c222f6752bbb8: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t236;
    *(uint8_t*)0x480ebd2ee224ba28 = t236;

    // 0x7a2c222f6752bbba: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t237;
    *(uint8_t*)0x480ebd2ee224ba28 = t237;

    // 0x7a2c222f6752bbbc: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t238;
    *(uint8_t*)0x480ebd2ee224ba28 = t238;

    // 0x7a2c222f6752bbbe: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t239;
    *(uint8_t*)0x480ebd2ee224ba28 = t239;

    // 0x7a2c222f6752bbc0: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t240;
    *(uint8_t*)0x480ebd2ee224ba28 = t240;

    // 0x7a2c222f6752bbc2: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t241;
    *(uint8_t*)0x480ebd2ee224ba28 = t241;

    // 0x7a2c222f6752bbc4: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t242;
    *(uint8_t*)0x480ebd2ee224ba28 = t242;

    // 0x7a2c222f6752bbc6: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t243;
    *(uint8_t*)0x480ebd2ee224ba28 = t243;

    // 0x7a2c222f6752bbc8: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t244;
    *(uint8_t*)0x480ebd2ee224ba28 = t244;

    // 0x7a2c222f6752bbca: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t245;
    *(uint8_t*)0x480ebd2ee224ba28 = t245;

    // 0x7a2c222f6752bbcc: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t246;
    *(uint8_t*)0x480ebd2ee224ba28 = t246;

    // 0x7a2c222f6752bbce: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t247;
    *(uint8_t*)0x480ebd2ee224ba28 = t247;

    // 0x7a2c222f6752bbd0: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t248;
    *(uint8_t*)0x480ebd2ee224ba28 = t248;

    // 0x7a2c222f6752bbd2: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t249;
    *(uint8_t*)0x480ebd2ee224ba28 = t249;

    // 0x7a2c222f6752bbd4: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t250;
    *(uint8_t*)0x480ebd2ee224ba28 = t250;

    // 0x7a2c222f6752bbd6: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t251;
    *(uint8_t*)0x480ebd2ee224ba28 = t251;

    // 0x7a2c222f6752bbd8: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t252;
    *(uint8_t*)0x480ebd2ee224ba28 = t252;

    // 0x7a2c222f6752bbda: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t253;
    *(uint8_t*)0x480ebd2ee224ba28 = t253;

    // 0x7a2c222f6752bbdc: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t254;
    *(uint8_t*)0x480ebd2ee224ba28 = t254;

    // 0x7a2c222f6752bbde: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t255;
    *(uint8_t*)0x480ebd2ee224ba28 = t255;

    // 0x7a2c222f6752bbe0: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t256;
    *(uint8_t*)0x480ebd2ee224ba28 = t256;

    // 0x7a2c222f6752bbe2: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t257;
    *(uint8_t*)0x480ebd2ee224ba28 = t257;

    // 0x7a2c222f6752bbe4: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t258;
    *(uint8_t*)0x480ebd2ee224ba28 = t258;

    // 0x7a2c222f6752bbe6: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t259;
    *(uint8_t*)0x480ebd2ee224ba28 = t259;

    // 0x7a2c222f6752bbe8: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t260;
    *(uint8_t*)0x480ebd2ee224ba28 = t260;

    // 0x7a2c222f6752bbea: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t261;
    *(uint8_t*)0x480ebd2ee224ba28 = t261;

    // 0x7a2c222f6752bbec: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t262;
    *(uint8_t*)0x480ebd2ee224ba28 = t262;

    // 0x7a2c222f6752bbee: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t263;
    *(uint8_t*)0x480ebd2ee224ba28 = t263;

    // 0x7a2c222f6752bbf0: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t264;
    *(uint8_t*)0x480ebd2ee224ba28 = t264;

    // 0x7a2c222f6752bbf2: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t265;
    *(uint8_t*)0x480ebd2ee224ba28 = t265;

    // 0x7a2c222f6752bbf4: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t266;
    *(uint8_t*)0x480ebd2ee224ba28 = t266;

    // 0x7a2c222f6752bbf6: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t267;
    *(uint8_t*)0x480ebd2ee224ba28 = t267;

    // 0x7a2c222f6752bbf8: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t268;
    *(uint8_t*)0x480ebd2ee224ba28 = t268;

    // 0x7a2c222f6752bbfa: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t269;
    *(uint8_t*)0x480ebd2ee224ba28 = t269;

    // 0x7a2c222f6752bbfc: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t270;
    *(uint8_t*)0x480ebd2ee224ba28 = t270;

    // 0x7a2c222f6752bbfe: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t271;
    *(uint8_t*)0x480ebd2ee224ba28 = t271;

    // 0x7a2c222f6752bc00: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t272;
    *(uint8_t*)0x480ebd2ee224ba28 = t272;

    // 0x7a2c222f6752bc02: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t273;
    *(uint8_t*)0x480ebd2ee224ba28 = t273;

    // 0x7a2c222f6752bc04: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t274;
    *(uint8_t*)0x480ebd2ee224ba28 = t274;

    // 0x7a2c222f6752bc06: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t275;
    *(uint8_t*)0x480ebd2ee224ba28 = t275;

    // 0x7a2c222f6752bc08: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t276;
    *(uint8_t*)0x480ebd2ee224ba28 = t276;

    // 0x7a2c222f6752bc0a: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t277;
    *(uint8_t*)0x480ebd2ee224ba28 = t277;

    // 0x7a2c222f6752bc0c: add byte ptr [rax], al
    *(uint8_t*)0x480ebd2ee224ba28 = t278;
    *(uint8_t*)0x480ebd2ee224ba28 = t278;
```
