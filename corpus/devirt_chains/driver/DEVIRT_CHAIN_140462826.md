# Devirtualized pseudocode — chain driver_140462826

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462826` |
| seed | `0x474b1bfcaa39976` |
| insns_emulated | `3473` |
| expected_insns | `796` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cf01` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 769 |
| raw mem_writes | 6088 |
| stmts after lifting | 1711 |
| constant-only writes before fold | 1110 |
| constant-only writes after fold  | 1110 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 574 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cf03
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
   t27 = concat(0xb98cfc, ((v4064 == 1) ? 0x1 : 0x0))
   t28 = (v4070 ^ v4068)
   t29 = (v4072 * v4068)
   t30 = (v4083 >> 0x3c)
   t31 = (v4092 >> 0x20)
   t32 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t33 = (v4101 ^ v4079)
   t34 = (v4108 * v4068)
   t35 = concat(0xb98cfc, (((v4064 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v4115 ^ v3932)
   t37 = concat(0x0, ((v4148 == 1) ? 0x1 : 0x0))
   t38 = (v3832 ^ v4152)
   t39 = (v4154 * v4152)
   t40 = (v4165 >> 0x3c)
   t41 = (v4174 >> 0x20)
   t42 = (v4176 >> (zext<64>(extract<7:0>(v4167)) & 0x3f))
   t43 = zext<?>(v4191)
   t44 = zext<?>(v4194)
   t45 = (v4183 ^ v4161)
   t46 = (v4213 * v4152)
   t47 = (v4220 ^ v3932)
   t48 = (v4224 - v3824)
   t49 = (v4231 - v4055)
   t50 = (v4247 + v4239)
   t51 = (v4249 * v4195)
   t52 = (v4055 + v4444)
   t53 = (v4459 + v3824)
   t54 = (v4469 - v4461)
   t55 = (v4686 - v4444)
   t56 = (v4694 - v4481)
   t57 = (v4710 + v4702)
   t58 = (v4461 + v4722)
   t59 = (v4735 + v4481)
   t60 = (v4751 + v4743)
   t61 = (v4840 | v4195)
   t62 = (v4854 * v4847)
   t63 = (v4860 + v4856)
   t64 = (v4870 * v2403)
   t65 = (v5082 + v4784)
   t66 = (v6157 | v6164)
   t67 = (v6166 * v6147)
   t68 = (v6179 - v6173)
   t69 = (v6147 - v6173)
   t70 = (v6187 + v6213)
   t71 = (v6203 - v6213)
   t72 = (v6378 | v6155)
   t73 = (v6380 * v6362)
   t74 = (v6352 + v6387)
   t75 = -(v6387)
   t76 = (v6362 - v6387)
   t77 = (v6391 + v6415)
   t78 = (v6407 - v6415)
   t79 = (v6614 * v6155)
   t80 = (v6604 - v6622)
   t81 = (v6634 + v6626)
   t82 = (v6626 - v6644)
   t83 = (v6656 + v6648)
   t84 = (v6686 + v6622)
   t85 = (v6694 + v6644)
   t86 = (v6718 + v6710)
   t87 = (v6720 + v5084)
   t88 = extract<63:56>(v2048)
   t89 = extract<55:48>(v2048)
   t90 = extract<47:40>(v2048)
   t91 = extract<39:32>(v2048)
   t92 = extract<31:24>(v2048)
   t93 = extract<23:16>(v2048)
   t94 = extract<15:8>(v2048)
   t95 = extract<63:56>(v2050)
   t96 = extract<55:48>(v2050)
   t97 = extract<47:40>(v2050)
   t98 = extract<39:32>(v2050)
   t99 = extract<31:24>(v2050)
  t100 = extract<23:16>(v2050)
  t101 = extract<15:8>(v2050)
  t102 = extract<63:56>(v2054)
  t103 = extract<55:48>(v2054)
  t104 = extract<47:40>(v2054)
  t105 = extract<39:32>(v2054)
  t106 = extract<31:24>(v2054)
  t107 = extract<23:16>(v2054)
  t108 = extract<15:8>(v2054)
  t109 = extract<63:56>(v2058)
  t110 = extract<55:48>(v2058)
  t111 = extract<47:40>(v2058)
  t112 = extract<39:32>(v2058)
  t113 = extract<31:24>(v2058)
  t114 = extract<23:16>(v2058)
  t115 = extract<15:8>(v2058)
  t116 = extract<63:56>(v2056)
  t117 = extract<55:48>(v2056)
  t118 = extract<47:40>(v2056)
  t119 = extract<39:32>(v2056)
  t120 = extract<31:24>(v2056)
  t121 = extract<23:16>(v2056)
  t122 = extract<15:8>(v2056)
  t123 = extract<63:56>(v2051)
  t124 = extract<55:48>(v2051)
  t125 = extract<47:40>(v2051)
  t126 = extract<39:32>(v2051)
  t127 = extract<31:24>(v2051)
  t128 = extract<23:16>(v2051)
  t129 = extract<15:8>(v2051)
  t130 = extract<63:56>(v2053)
  t131 = extract<55:48>(v2053)
  t132 = extract<47:40>(v2053)
  t133 = extract<39:32>(v2053)
  t134 = extract<31:24>(v2053)
  t135 = extract<23:16>(v2053)
  t136 = extract<15:8>(v2053)
  t137 = extract<63:56>(v2055)
  t138 = extract<55:48>(v2055)
  t139 = extract<47:40>(v2055)
  t140 = extract<39:32>(v2055)
  t141 = extract<31:24>(v2055)
  t142 = extract<23:16>(v2055)
  t143 = extract<15:8>(v2055)
  t144 = extract<63:56>(v2057)
  t145 = extract<55:48>(v2057)
  t146 = extract<47:40>(v2057)
  t147 = extract<39:32>(v2057)
  t148 = extract<31:24>(v2057)
  t149 = extract<23:16>(v2057)
  t150 = extract<15:8>(v2057)
  t151 = extract<63:56>(v2403)
  t152 = extract<55:48>(v2403)
  t153 = extract<47:40>(v2403)
  t154 = extract<39:32>(v2403)
  t155 = extract<31:24>(v2403)
  t156 = extract<23:16>(v2403)
  t157 = extract<15:8>(v2403)
  t158 = extract<63:56>(v2059)
  t159 = extract<55:48>(v2059)
  t160 = extract<47:40>(v2059)
  t161 = extract<39:32>(v2059)
  t162 = extract<31:24>(v2059)
  t163 = extract<23:16>(v2059)
  t164 = extract<15:8>(v2059)
  t165 = extract<63:56>(v2049)
  t166 = extract<55:48>(v2049)
  t167 = extract<47:40>(v2049)
  t168 = extract<39:32>(v2049)
  t169 = extract<31:24>(v2049)
  t170 = extract<23:16>(v2049)
  t171 = extract<15:8>(v2049)
  t172 = (v4126 - v4133)
  t173 = (((v4064 == 1) ? 0x1 : 0x0) & 0x1)
  t174 = zext<?>(v4190)
  t175 = (extract<31:0>(v4150) & v4191)
  t176 = extract<63:56>(v4195)
  t177 = extract<55:48>(v4195)
  t178 = extract<47:40>(v4195)
  t179 = extract<39:32>(v4195)
  t180 = extract<31:24>(v4194)
  t181 = extract<23:16>(v4194)
  t182 = extract<15:8>(v4194)
  t183 = extract<63:56>(v4776)
  t184 = extract<55:48>(v4776)
  t185 = extract<47:40>(v4776)
  t186 = extract<39:32>(v4776)
  t187 = extract<31:24>(v4776)
  t188 = extract<23:16>(v4776)
  t189 = extract<15:8>(v4776)
  t190 = extract<63:56>(v5067)
  t191 = extract<55:48>(v5067)
  t192 = extract<47:40>(v5067)
  t193 = extract<39:32>(v5067)
  t194 = extract<31:24>(v5067)
  t195 = extract<23:16>(v5067)
  t196 = extract<15:8>(v5067)
  t197 = extract<63:56>(v5084)
  t198 = extract<55:48>(v5084)
  t199 = extract<47:40>(v5084)
  t200 = extract<39:32>(v5084)
  t201 = extract<31:24>(v5084)
  t202 = extract<23:16>(v5084)
  t203 = extract<15:8>(v5084)
  t204 = extract<63:56>(v6114)
  t205 = extract<55:48>(v6114)
  t206 = extract<47:40>(v6114)
  t207 = extract<39:32>(v6114)
  t208 = extract<31:24>(v6114)
  t209 = extract<23:16>(v6114)
  t210 = extract<15:8>(v6114)
  t211 = extract<63:56>(v6239)
  t212 = extract<55:48>(v6239)
  t213 = extract<47:40>(v6239)
  t214 = extract<39:32>(v6239)
  t215 = extract<31:24>(v6239)
  t216 = extract<23:16>(v6239)
  t217 = extract<15:8>(v6239)
  t218 = extract<63:56>(v6439)
  t219 = extract<55:48>(v6439)
  t220 = extract<47:40>(v6439)
  t221 = extract<39:32>(v6439)
  t222 = extract<31:24>(v6439)
  t223 = extract<23:16>(v6439)
  t224 = extract<15:8>(v6439)
  t225 = extract<63:56>(v6460)
  t226 = extract<55:48>(v6460)
  t227 = extract<47:40>(v6460)
  t228 = extract<39:32>(v6460)
  t229 = extract<31:24>(v6460)
  t230 = extract<23:16>(v6460)
  t231 = extract<15:8>(v6460)
  t232 = extract<7:0>(v6794)
  t233 = (0x2 * extract<7:0>(v6794))
  t234 = (0x3 * extract<7:0>(v6794))
  t235 = (0x4 * extract<7:0>(v6794))
  t236 = (0x5 * extract<7:0>(v6794))
  t237 = (0x6 * extract<7:0>(v6794))
  t238 = (0x7 * extract<7:0>(v6794))
  t239 = (0x8 * extract<7:0>(v6794))
  t240 = (0x9 * extract<7:0>(v6794))
  t241 = (0xa * extract<7:0>(v6794))
  t242 = (0xb * extract<7:0>(v6794))
  t243 = (0xc * extract<7:0>(v6794))
  t244 = (0xd * extract<7:0>(v6794))
  t245 = (0xe * extract<7:0>(v6794))
  t246 = (0xf * extract<7:0>(v6794))
  t247 = (0x10 * extract<7:0>(v6794))
  t248 = (0x11 * extract<7:0>(v6794))
  t249 = (0x12 * extract<7:0>(v6794))
  t250 = (0x13 * extract<7:0>(v6794))
  t251 = (0x14 * extract<7:0>(v6794))
  t252 = (0x15 * extract<7:0>(v6794))
  t253 = (0x16 * extract<7:0>(v6794))
  t254 = (0x17 * extract<7:0>(v6794))
  t255 = (0x18 * extract<7:0>(v6794))
  t256 = (0x19 * extract<7:0>(v6794))
  t257 = (0x1a * extract<7:0>(v6794))
  t258 = (0x1b * extract<7:0>(v6794))
  t259 = (0x1c * extract<7:0>(v6794))
  t260 = (0x1d * extract<7:0>(v6794))
  t261 = (0x1e * extract<7:0>(v6794))
  t262 = (0x1f * extract<7:0>(v6794))
  t263 = (0x20 * extract<7:0>(v6794))
  t264 = (0x21 * extract<7:0>(v6794))
  t265 = (0x22 * extract<7:0>(v6794))
  t266 = (0x23 * extract<7:0>(v6794))
  t267 = (0x24 * extract<7:0>(v6794))
  t268 = (0x25 * extract<7:0>(v6794))
  t269 = (0x26 * extract<7:0>(v6794))
  t270 = (0x27 * extract<7:0>(v6794))
  t271 = (0x28 * extract<7:0>(v6794))
  t272 = (0x29 * extract<7:0>(v6794))
  t273 = (0x2a * extract<7:0>(v6794))
  t274 = (0x2b * extract<7:0>(v6794))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400458f1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14295e342: mov rbp, rsp
    rbp = v2770;

    // 0x14295e34c: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14295e354: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14295e35c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14295e3e2: imul rsi, rcx
    rsi = v2849;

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

    // 0x14295e781: imul r9, rax
    r9 = v4034;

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

    // 0x14295e7b7: and bl, dl
    rbx = t35;

    // 0x14295e7b9: xor r14, r10
    r14 = t36;

    // 0x14295e7cb: sete al
    rax = t37;

    // 0x14295e7d8: xor rsi, rdx
    rsi = t38;

    // 0x14295e7db: imul rsi, rdx
    rsi = t39;

    // 0x14295e7df: mov rcx, rsi
    rcx = v4161;

    // 0x14295e7e2: shr rcx, 0x3c
    rcx = t40;

    // 0x14295e7e6: mov r8, rsi
    r8 = v4161;

    // 0x14295e7e9: shr r8, 0x20
    r8 = t41;

    // 0x14295e7ed: shr r8, cl
    r8 = t42;

    // 0x14295e7f0: movzx ecx, bl
    rcx = t43;

    // 0x14295e7f3: and eax, ecx
    rax = t44;

    // 0x14295e7f9: xor r8, rsi
    r8 = t45;

    // 0x14295e7fc: imul r8, rdx
    r8 = t46;

    // 0x14295e800: xor r8, r10
    r8 = t47;

    // 0x14295e803: sub r8, r12
    r8 = t48;

    // 0x14295e806: sub r8, r9
    r8 = t49;

    // 0x14295e813: add rdi, r8
    rdi = t50;

    // 0x14295e820: mov rdx, r13
    rdx = v2794;

    // 0x14295e823: mov r10, r13
    r10 = v2794;

    // 0x14295e826: xor r10, r8
    r10 = v4257;

    // 0x14295e82d: mov rcx, r10
    rcx = v4270;

    // 0x14295e834: mov rsi, r10
    rsi = v4270;

    // 0x14295e848: mov rbx, r13
    rbx = v2794;

    // 0x14295e84b: xor rbx, r11
    rbx = v4299;

    // 0x14295e852: mov rcx, rbx
    rcx = v4310;

    // 0x14295e859: mov r14, rbx
    r14 = v4310;

    // 0x14295e88b: mov r10, r13
    r10 = v2794;

    // 0x14295e88e: xor r10, r8
    r10 = v4377;

    // 0x14295e895: mov rcx, r10
    rcx = v4388;

    // 0x14295e89c: mov rbx, r10
    rbx = v4388;

    // 0x14295e8bd: imul rdi, rax
    rdi = t51;

    // 0x14295e8c1: mov rax, qword ptr [rbp - 0x40]
    rax = v2996;

    // 0x14295e8ca: lea r8, [r9 + rdi]
    r8 = t52;

    // 0x14295e8ce: add r8, r12
    r8 = t53;

    // 0x14295e8db: sub r10, r8
    r10 = t54;

    // 0x14295e8e2: imul r10, r13
    r10 = v4471;

    // 0x14295e8fa: mov r14, rdx
    r14 = v4259;

    // 0x14295e901: xor r14, r11
    r14 = v4505;

    // 0x14295e908: mov rcx, r14
    rcx = v4527;

    // 0x14295e90f: mov r15, r14
    r15 = v4527;

    // 0x14295e916: shr r15, cl
    r15 = v4542;

    // 0x14295e941: xor rdx, r11
    rdx = v4600;

    // 0x14295e948: mov rcx, rdx
    rcx = v4609;

    // 0x14295e94f: mov r15, rdx
    r15 = v4609;

    // 0x14295e96f: mov rcx, r15
    rcx = v4658;

    // 0x14295e978: sub rcx, rdi
    rcx = t55;

    // 0x14295e97b: sub rcx, r10
    rcx = t56;

    // 0x14295e988: add rdx, rcx
    rdx = t57;

    // 0x14295e98b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2673;

    // 0x14295e98f: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x14295e999: add r8, rcx
    r8 = t58;

    // 0x14295e99c: add r8, r10
    r8 = t59;

    // 0x14295e9a9: add rcx, r8
    rcx = t60;

    // 0x14295e9b7: add rcx, rdx
    rcx = v4753;

    // 0x14295e9ba: mov rbx, rcx
    rbx = v4776;

    // 0x14295e9c1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3758;

    // 0x14295e9c5: or rdx, qword ptr [rbp - 0x48]
    rdx = v4042;

    // 0x14295e9cd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3580;

    // 0x14295e9d4: or rcx, qword ptr [rbp - 0x58]
    rcx = v4819;

    // 0x14295e9d8: or rcx, rax
    rcx = v4826;

    // 0x14295e9de: or rcx, qword ptr [rbp - 0x10]
    rcx = t61;

    // 0x14295e9ec: imul rdx, rcx
    rdx = t62;

    // 0x14295e9fa: add rax, rdx
    rax = t63;

    // 0x14295e9fd: mov r8, rax
    r8 = v4862;

    // 0x14295ea0a: mov rdx, qword ptr [rbp - 8]
    rdx = v2796;

    // 0x14295ea11: mov rax, qword ptr [rbp - 0x28]
    rax = v2809;

    // 0x14295ea25: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4895;

    // 0x14295ea51: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4934;

    // 0x14295ea62: mov r14, qword ptr [rbp - 0x30]
    r14 = v4259;

    // 0x14295ea66: mov r11, r14
    r11 = v4983;

    // 0x14295ea7a: mov rax, rdi
    rax = v5008;

    // 0x14295ea88: mov rdx, r9
    rdx = v5021;

    // 0x14295ea9a: add rdx, rcx
    rdx = v5034;

    // 0x14295ea9d: mov r10, rdx
    r10 = v5049;

    // 0x14295eaa0: add rdx, rax
    rdx = v5014;

    // 0x14295eaa3: imul r8, qword ptr [rsi + 0x150]
    r8 = t64;

    // 0x14295eaaf: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x14295eab6: add rcx, rbx
    rcx = t65;

    // 0x14295eaf7: mov rcx, rsi
    rcx = v5112;

    // 0x14295eb4e: mov rax, qword ptr [rbp - 0x30]
    rax = v4259;

    // 0x14295eb66: mov r9, rsi
    r9 = v5112;

    // 0x14295ebe7: mov r12, qword ptr [rbp - 8]
    r12 = v2796;

    // 0x14295ec22: btr rdx, 0x3f
    rdx = v5579;

    // 0x14295ec2f: mov r13, qword ptr [rbp - 0x30]
    r13 = v4259;

    // 0x14295ec33: mov rcx, r13
    rcx = v5710;

    // 0x14295ec39: mov r10, r13
    r10 = v5710;

    // 0x14295ec51: mov rax, r11
    rax = v5741;

    // 0x14295ec58: add rax, r8
    rax = v5737;

    // 0x14295ec62: mov r9, rdi
    r9 = v5762;

    // 0x14295ec69: add r9, rax
    r9 = v5754;

    // 0x14295ec75: add rbx, rbx
    rbx = v5785;

    // 0x14295ec7d: add rcx, r9
    rcx = v5800;

    // 0x14295ec80: mov rsi, rcx
    rsi = v5802;

    // 0x14295ec83: sub rcx, rbx
    rcx = v5802;

    // 0x14295ec8a: mov rbx, r13
    rbx = v5710;

    // 0x14295ecae: mov r11, rax
    r11 = v5754;

    // 0x14295ecd1: mov rax, r10
    rax = v5888;

    // 0x14295ed12: mov r9, qword ptr [rbp - 0x38]
    r9 = v2673;

    // 0x14295ed16: mov rsi, qword ptr [r9 + 8]
    rsi = v2048;

    // 0x14295ed24: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2960;

    // 0x14295ed40: mov rcx, rax
    rcx = v6070;

    // 0x14295ed4b: add rcx, rdx
    rcx = v5701;

    // 0x14295ed58: mov r10, qword ptr [rbp - 0x18]
    r10 = v4962;

    // 0x14295ed60: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4776;

    // 0x14295ed67: mov rcx, r12
    rcx = v5593;

    // 0x14295ed72: or rcx, qword ptr [rbp - 0xb0]
    rcx = v2915;

    // 0x14295ed79: sub rsi, rdi
    rsi = v6031;

    // 0x14295ed7c: mov r14, qword ptr [rbp - 0x10]
    r14 = v4195;

    // 0x14295ed80: or rcx, r14
    rcx = v6155;

    // 0x14295ed83: mov r12, qword ptr [rbp - 0x78]
    r12 = v4799;

    // 0x14295ed87: or rcx, r12
    rcx = t66;

    // 0x14295ed8a: imul rcx, rsi
    rcx = t67;

    // 0x14295ed8e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3431;

    // 0x14295ed95: sub r8, rdi
    r8 = v6177;

    // 0x14295ed98: add rdi, rcx
    rdi = v6173;

    // 0x14295ed9b: sub r8, rcx
    r8 = t68;

    // 0x14295ed9e: sub rsi, rcx
    rsi = t69;

    // 0x14295eda1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4479;

    // 0x14295eda5: imul r8, rbx
    r8 = v6195;

    // 0x14295eda9: add rdi, r8
    rdi = t70;

    // 0x14295edac: sub rsi, r8
    rsi = t71;

    // 0x14295edaf: mov r15, qword ptr [rbp - 0x88]
    r15 = v4640;

    // 0x14295edba: add rsi, rdi
    rsi = v6217;

    // 0x14295eddd: mov r9, qword ptr [rbp - 0x58]
    r9 = v3350;

    // 0x14295ee01: mov r11, r9
    r11 = v6280;

    // 0x14295ee08: add r11, rdi
    r11 = v6262;

    // 0x14295ee1b: add rsi, r9
    rsi = v6300;

    // 0x14295ee1e: add r13, r9
    r13 = v6300;

    // 0x14295ee21: add rdx, rsi
    rdx = v5701;

    // 0x14295ee24: add rsi, rax
    rsi = v6070;

    // 0x14295ee27: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3580;

    // 0x14295ee2b: imul rdx, rdi
    rdx = v6330;

    // 0x14295ee2f: add r11, rdx
    r11 = v6348;

    // 0x14295ee32: mov rax, r13
    rax = v6322;

    // 0x14295ee3b: mov rdx, r12
    rdx = v6164;

    // 0x14295ee3e: or rdx, r14
    rdx = t72;

    // 0x14295ee41: imul rdx, rax
    rdx = t73;

    // 0x14295ee45: add r11, rdx
    r11 = t74;

    // 0x14295ee48: sub rsi, rdx
    rsi = t75;

    // 0x14295ee4b: sub rax, rdx
    rax = t76;

    // 0x14295ee4e: imul rsi, rbx
    rsi = v6399;

    // 0x14295ee52: add r11, rsi
    r11 = t77;

    // 0x14295ee55: sub rax, rsi
    rax = t78;

    // 0x14295ee5c: add rax, r11
    rax = v6419;

    // 0x14295ee5f: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x14295ee6b: mov rax, qword ptr [rbp - 0x20]
    rax = v5067;

    // 0x14295ee81: mov r9, qword ptr [rbp - 0x48]
    r9 = v4042;

    // 0x14295ee85: imul rax, r9
    rax = v6473;

    // 0x14295eea7: imul rax, r9
    rax = v6499;

    // 0x14295eec3: add rsi, rdx
    rsi = v6515;

    // 0x14295eed8: add rax, r8
    rax = v6546;

    // 0x14295eedb: imul rax, rdi
    rax = v6548;

    // 0x14295eef4: sub r8, rdx
    r8 = v6560;

    // 0x14295ef04: imul rsi, r9
    rsi = v6592;

    // 0x14295ef18: imul rdi, r14
    rdi = t79;

    // 0x14295ef1c: sub r8, rdi
    r8 = t80;

    // 0x14295ef29: add r9, r8
    r9 = t81;

    // 0x14295ef2c: imul r9, rbx
    r9 = v6636;

    // 0x14295ef30: sub r8, r9
    r8 = t82;

    // 0x14295ef3d: add r10, r8
    r10 = t83;

    // 0x14295ef44: add rax, rcx
    rax = v6556;

    // 0x14295ef47: add rax, rdx
    rax = v6670;

    // 0x14295ef4d: add rax, rdi
    rax = t84;

    // 0x14295ef50: add rax, r9
    rax = t85;

    // 0x14295ef53: add rax, r10
    rax = v6702;

    // 0x14295ef60: add rcx, rax
    rcx = t86;

    // 0x14295ef63: add rcx, qword ptr [rbp - 0x28]
    rcx = t87;

    // 0x14295ef6e: pop rbp
    rbp = v2057;

    // 0x1403eb36e: mov rsp, r12
    rsp = v6447;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6239;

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
    rax = v6439;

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
    rbx = v6460;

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

    // 0x1403eb37e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t88;
    *(uint8_t*)0x7fff001fee4e = t89;
    *(uint8_t*)0x7fff001fee4d = t90;
    *(uint8_t*)0x7fff001fee4c = t91;
    *(uint8_t*)0x7fff001fee4b = t92;
    *(uint8_t*)0x7fff001fee4a = t93;
    *(uint8_t*)0x7fff001fee49 = t94;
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
    *(uint8_t*)0x7fff001fee77 = t95;
    *(uint8_t*)0x7fff001fee76 = t96;
    *(uint8_t*)0x7fff001fee75 = t97;
    *(uint8_t*)0x7fff001fee74 = t98;
    *(uint8_t*)0x7fff001fee73 = t99;
    *(uint8_t*)0x7fff001fee72 = t100;
    *(uint8_t*)0x7fff001fee71 = t101;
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
    *(uint8_t*)0x7fff001fee97 = t102;
    *(uint8_t*)0x7fff001fee96 = t103;
    *(uint8_t*)0x7fff001fee95 = t104;
    *(uint8_t*)0x7fff001fee94 = t105;
    *(uint8_t*)0x7fff001fee93 = t106;
    *(uint8_t*)0x7fff001fee92 = t107;
    *(uint8_t*)0x7fff001fee91 = t108;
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
    *(uint8_t*)0x7fff001feecf = t109;
    *(uint8_t*)0x7fff001feece = t110;
    *(uint8_t*)0x7fff001feecd = t111;
    *(uint8_t*)0x7fff001feecc = t112;
    *(uint8_t*)0x7fff001feecb = t113;
    *(uint8_t*)0x7fff001feeca = t114;
    *(uint8_t*)0x7fff001feec9 = t115;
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
    *(uint8_t*)0x7fff001fee27 = t116;
    *(uint8_t*)0x7fff001fee26 = t117;
    *(uint8_t*)0x7fff001fee25 = t118;
    *(uint8_t*)0x7fff001fee24 = t119;
    *(uint8_t*)0x7fff001fee23 = t120;
    *(uint8_t*)0x7fff001fee22 = t121;
    *(uint8_t*)0x7fff001fee21 = t122;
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
    *(uint8_t*)0x7fff001fef2f = t123;
    *(uint8_t*)0x7fff001fef2e = t124;
    *(uint8_t*)0x7fff001fef2d = t125;
    *(uint8_t*)0x7fff001fef2c = t126;
    *(uint8_t*)0x7fff001fef2b = t127;
    *(uint8_t*)0x7fff001fef2a = t128;
    *(uint8_t*)0x7fff001fef29 = t129;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t130;
    *(uint8_t*)0x7fff001fef3e = t131;
    *(uint8_t*)0x7fff001fef3d = t132;
    *(uint8_t*)0x7fff001fef3c = t133;
    *(uint8_t*)0x7fff001fef3b = t134;
    *(uint8_t*)0x7fff001fef3a = t135;
    *(uint8_t*)0x7fff001fef39 = t136;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t137;
    *(uint8_t*)0x7fff001fef46 = t138;
    *(uint8_t*)0x7fff001fef45 = t139;
    *(uint8_t*)0x7fff001fef44 = t140;
    *(uint8_t*)0x7fff001fef43 = t141;
    *(uint8_t*)0x7fff001fef42 = t142;
    *(uint8_t*)0x7fff001fef41 = t143;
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
    *(uint8_t*)0x7fff001fef67 = t144;
    *(uint8_t*)0x7fff001fef66 = t145;
    *(uint8_t*)0x7fff001fef65 = t146;
    *(uint8_t*)0x7fff001fef64 = t147;
    *(uint8_t*)0x7fff001fef63 = t148;
    *(uint8_t*)0x7fff001fef62 = t149;
    *(uint8_t*)0x7fff001fef61 = t150;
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
    *(uint8_t*)0x7fff001fef97 = t151;
    *(uint8_t*)0x7fff001fef96 = t152;
    *(uint8_t*)0x7fff001fef95 = t153;
    *(uint8_t*)0x7fff001fef94 = t154;
    *(uint8_t*)0x7fff001fef93 = t155;
    *(uint8_t*)0x7fff001fef92 = t156;
    *(uint8_t*)0x7fff001fef91 = t157;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t158;
    *(uint8_t*)0x7fff001fef9e = t159;
    *(uint8_t*)0x7fff001fef9d = t160;
    *(uint8_t*)0x7fff001fef9c = t161;
    *(uint8_t*)0x7fff001fef9b = t162;
    *(uint8_t*)0x7fff001fef9a = t163;
    *(uint8_t*)0x7fff001fef99 = t164;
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
    *(uint8_t*)0x7fff001fefb7 = t165;
    *(uint8_t*)0x7fff001fefb6 = t166;
    *(uint8_t*)0x7fff001fefb5 = t167;
    *(uint8_t*)0x7fff001fefb4 = t168;
    *(uint8_t*)0x7fff001fefb3 = t169;
    *(uint8_t*)0x7fff001fefb2 = t170;
    *(uint8_t*)0x7fff001fefb1 = t171;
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

    // 0x14046283d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140045902: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140045913: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14295e341: push rbp
    *(uint8_t*)0x7fff001fee37 = t144;
    *(uint8_t*)0x7fff001fee36 = t145;
    *(uint8_t*)0x7fff001fee35 = t146;
    *(uint8_t*)0x7fff001fee34 = t147;
    *(uint8_t*)0x7fff001fee33 = t148;
    *(uint8_t*)0x7fff001fee32 = t149;
    *(uint8_t*)0x7fff001fee31 = t150;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14295e37b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x14295e37f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14295e39d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x489256ace065cfec;

    // 0x14295e3b2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5fd644c45b02ba24;

    // 0x14295e3c3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5fd644c45b02ba23;

    // 0x14295e3c6: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0xc4;
    *(uint8_t*)0x7fff001fee2e = 0x3e;
    *(uint8_t*)0x7fff001fee2d = 0x84;
    *(uint8_t*)0x7fff001fee2c = 0x96;
    *(uint8_t*)0x7fff001fee2b = 0xb9;
    *(uint8_t*)0x7fff001fee2a = 0x8c;
    *(uint8_t*)0x7fff001fee29 = 0xfc;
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
    *(uint8_t*)0x7fff001fed89 = 0xb3;
    *(uint64_t*)0x7fff001fed88 = v2960;

    // 0x14295e3ff: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3171e22ec7fce3a8;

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
    *(bytes<0>*)<sym> = t172;

    // 0x14295e7f0: movzx ecx, bl
    *(bytes<0>*)<sym> = t173;
    *(bytes<0>*)<sym> = t174;

    // 0x14295e7f3: and eax, ecx
    *(bytes<0>*)<sym> = t175;

    // 0x14295e7f5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
    *(uint64_t*)0x7fff001fee20 = v4195;

    // 0x14295e8e6: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4479;

    // 0x14295e8fd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4259;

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
    *(uint64_t*)0x7fff001fed98 = v4658;

    // 0x14295e992: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xe4;
    *(uint8_t*)0x7fff001feda6 = 0x38;
    *(uint8_t*)0x7fff001feda5 = 0xb1;
    *(uint8_t*)0x7fff001feda4 = 0xe3;
    *(uint8_t*)0x7fff001feda3 = 0xda;
    *(uint8_t*)0x7fff001feda2 = 0x7c;
    *(uint8_t*)0x7fff001feda1 = 0xf4;
    *(uint64_t*)0x7fff001feda0 = v4722;

    // 0x14295e9ac: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4640;

    // 0x14295e9bd: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t183;
    *(uint8_t*)0x7fff001fedc6 = t184;
    *(uint8_t*)0x7fff001fedc5 = t185;
    *(uint8_t*)0x7fff001fedc4 = t186;
    *(uint8_t*)0x7fff001fedc3 = t187;
    *(uint8_t*)0x7fff001fedc2 = t188;
    *(uint8_t*)0x7fff001fedc1 = t189;
    *(uint64_t*)0x7fff001fedc0 = v4776;

    // 0x14295e9c9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4799;

    // 0x14295ea59: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x17;
    *(uint8_t*)0x7fff001fee1e = 0xf9;
    *(uint8_t*)0x7fff001fee1d = 0x3f;
    *(uint8_t*)0x7fff001fee1c = 0x82;
    *(uint8_t*)0x7fff001fee1b = 0x5e;
    *(uint8_t*)0x7fff001fee1a = 0x77;
    *(uint8_t*)0x7fff001fee19 = 0xcf;
    *(uint64_t*)0x7fff001fee18 = v4962;

    // 0x14295ea96: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5034;

    // 0x14295eaab: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t190;
    *(uint8_t*)0x7fff001fee16 = t191;
    *(uint8_t*)0x7fff001fee15 = t192;
    *(uint8_t*)0x7fff001fee14 = t193;
    *(uint8_t*)0x7fff001fee13 = t194;
    *(uint8_t*)0x7fff001fee12 = t195;
    *(uint8_t*)0x7fff001fee11 = t196;
    *(uint64_t*)0x7fff001fee10 = v5067;

    // 0x14295eab9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t197;
    *(uint8_t*)0x7fff001fee0e = t198;
    *(uint8_t*)0x7fff001fee0d = t199;
    *(uint8_t*)0x7fff001fee0c = t200;
    *(uint8_t*)0x7fff001fee0b = t201;
    *(uint8_t*)0x7fff001fee0a = t202;
    *(uint8_t*)0x7fff001fee09 = t203;
    *(uint64_t*)0x7fff001fee08 = v5084;

    // 0x14295eb11: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295eb18: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x8ba93;

    // 0x14295eb6f: cmp qword ptr [rbp - 0x68], r10
    *(bytes<0>*)<sym> = v5034;

    // 0x14295eb77: cmp rsi, r10
    *(bytes<0>*)<sym> = v5112;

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
    *(bytes<0>*)<sym> = v5737;

    // 0x14295ece2: cmp r10, r11
    *(bytes<0>*)<sym> = v5888;

    // 0x14295ecf3: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295ed0f: cmp rsi, r9
    *(bytes<0>*)<sym> = v5904;

    // 0x14295ed5c: mov qword ptr [r8 + r10], rcx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6091;

    // 0x14295ed64: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t204;
    *(uint8_t*)0x7fff001fee46 = t205;
    *(uint8_t*)0x7fff001fee45 = t206;
    *(uint8_t*)0x7fff001fee44 = t207;
    *(uint8_t*)0x7fff001fee43 = t208;
    *(uint8_t*)0x7fff001fee42 = t209;
    *(uint8_t*)0x7fff001fee41 = t210;
    *(uint64_t*)0x7fff001fee40 = v6114;

    // 0x14295edbd: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
    *(uint64_t*)0x7fff001fee48 = v6239;

    // 0x14295ee63: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t218;
    *(uint8_t*)0x7fff001fef36 = t219;
    *(uint8_t*)0x7fff001fef35 = t220;
    *(uint8_t*)0x7fff001fef34 = t221;
    *(uint8_t*)0x7fff001fef33 = t222;
    *(uint8_t*)0x7fff001fef32 = t223;
    *(uint8_t*)0x7fff001fef31 = t224;
    *(uint64_t*)0x7fff001fef30 = v6439;

    // 0x14295ee6f: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t225;
    *(uint8_t*)0x7fff001fef96 = t226;
    *(uint8_t*)0x7fff001fef95 = t227;
    *(uint8_t*)0x7fff001fef94 = t228;
    *(uint8_t*)0x7fff001fef93 = t229;
    *(uint8_t*)0x7fff001fef92 = t230;
    *(uint8_t*)0x7fff001fef91 = t231;
    *(uint64_t*)0x7fff001fef90 = v6460;

    // 0x14295eec6: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xe4;
    *(uint8_t*)0x7fff001fefde = 0xa6;
    *(uint8_t*)0x7fff001fefdd = 0x95;
    *(uint8_t*)0x7fff001fefdc = 0x43;
    *(uint8_t*)0x7fff001fefdb = 0xe7;
    *(uint8_t*)0x7fff001fefda = 0x9e;
    *(uint8_t*)0x7fff001fefd9 = 0xad;
    *(uint64_t*)0x7fff001fefd8 = v6527;

    // 0x1403eb371: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1403eb376;

    // 0x1403eb37e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x1403eb382;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t232;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t232;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t233;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t233;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t234;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t234;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t235;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t235;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t236;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t236;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t237;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t237;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t238;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t238;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t239;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t239;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t240;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t240;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t241;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t241;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t242;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t242;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t243;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t243;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t244;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t244;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t245;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t245;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t246;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t246;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t247;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t247;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t248;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t248;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t249;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t249;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t250;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t250;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t251;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t251;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t252;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t252;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t253;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t253;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t254;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t254;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t255;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t255;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t256;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t256;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t257;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t257;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t258;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t258;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t259;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t259;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t260;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t260;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t261;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t261;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t262;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t262;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t263;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t263;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t264;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t264;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t265;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t265;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t266;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t266;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t267;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t267;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t268;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t268;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t269;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t269;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t270;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t270;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t271;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t271;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t272;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t272;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t273;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t273;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t274;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t274;
```
