# Devirtualized pseudocode — chain driver_140433878

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140433878` |
| seed | `0xaa42500d6a23896b` |
| insns_emulated | `3687` |
| expected_insns | `1051` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048bd5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1050 |
| raw mem_writes | 6315 |
| stmts after lifting | 2413 |
| constant-only writes before fold | 1613 |
| constant-only writes after fold  | 1613 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 899 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048bd7
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3149)
    t2 = zext<?>(v4018)
    t3 = zext<?>(v4031)
    t4 = zext<?>(v4040)
    t5 = zext<?>(v4049)
    t6 = zext<?>(v4067)
    t7 = zext<?>(v4076)
    t8 = zext<?>(v4113)
    t9 = -(v6396)
   t10 = (v6539 + v6396)
   t11 = (v6586 - v6588)
   t12 = (v6590 - v6579)
   t13 = (v6608 + v6606)
   t14 = (v6670 - v6666)
   t15 = (v6903 - v6588)
   t16 = (v6905 - v6626)
   t17 = (v6921 + v6913)
   t18 = (v7005 - v6998)
   t19 = (v7015 + v7007)
   t20 = (v7017 - v7074)
   t21 = (v7374 - v7279)
   t22 = (v7376 + v7289)
   t23 = (v7384 - v7465)
   t24 = (v7907 - v7900)
   t25 = (v7917 + v7909)
   t26 = (v7935 + v7929)
   t27 = (v8506 * v8504)
   t28 = (v8512 >> 0x20)
   t29 = (v8521 >> 0x3c)
   t30 = (v8514 >> (zext<64>(extract<7:0>(v8523)) & 0x3f))
   t31 = (v8530 ^ v8508)
   t32 = (v8537 * v8504)
   t33 = (v8544 ^ v8498)
   t34 = (v8555 * v8548)
   t35 = (v8561 ^ v8557)
   t36 = (v8563 * v8496)
   t37 = (v8574 * v8548)
   t38 = -(v8576)
   t39 = (v8592 * v8548)
   t40 = -(v8594)
   t41 = (v8610 * v8548)
   t42 = (v8616 ^ v8498)
   t43 = (v8618 ^ v8612)
   t44 = (v8500 * v8548)
   t45 = (v8652 - v8648)
   t46 = extract<63:56>(v2048)
   t47 = extract<55:48>(v2048)
   t48 = extract<47:40>(v2048)
   t49 = extract<39:32>(v2048)
   t50 = extract<31:24>(v2048)
   t51 = extract<23:16>(v2048)
   t52 = extract<15:8>(v2048)
   t53 = extract<63:56>(v2050)
   t54 = extract<55:48>(v2050)
   t55 = extract<47:40>(v2050)
   t56 = extract<39:32>(v2050)
   t57 = extract<31:24>(v2050)
   t58 = extract<23:16>(v2050)
   t59 = extract<15:8>(v2050)
   t60 = extract<63:56>(v2054)
   t61 = extract<55:48>(v2054)
   t62 = extract<47:40>(v2054)
   t63 = extract<39:32>(v2054)
   t64 = extract<31:24>(v2054)
   t65 = extract<23:16>(v2054)
   t66 = extract<15:8>(v2054)
   t67 = extract<63:56>(v2058)
   t68 = extract<55:48>(v2058)
   t69 = extract<47:40>(v2058)
   t70 = extract<39:32>(v2058)
   t71 = extract<31:24>(v2058)
   t72 = extract<23:16>(v2058)
   t73 = extract<15:8>(v2058)
   t74 = extract<63:56>(v2056)
   t75 = extract<55:48>(v2056)
   t76 = extract<47:40>(v2056)
   t77 = extract<39:32>(v2056)
   t78 = extract<31:24>(v2056)
   t79 = extract<23:16>(v2056)
   t80 = extract<15:8>(v2056)
   t81 = extract<63:56>(v2051)
   t82 = extract<55:48>(v2051)
   t83 = extract<47:40>(v2051)
   t84 = extract<39:32>(v2051)
   t85 = extract<31:24>(v2051)
   t86 = extract<23:16>(v2051)
   t87 = extract<15:8>(v2051)
   t88 = extract<63:56>(v2053)
   t89 = extract<55:48>(v2053)
   t90 = extract<47:40>(v2053)
   t91 = extract<39:32>(v2053)
   t92 = extract<31:24>(v2053)
   t93 = extract<23:16>(v2053)
   t94 = extract<15:8>(v2053)
   t95 = extract<63:56>(v2055)
   t96 = extract<55:48>(v2055)
   t97 = extract<47:40>(v2055)
   t98 = extract<39:32>(v2055)
   t99 = extract<31:24>(v2055)
  t100 = extract<23:16>(v2055)
  t101 = extract<15:8>(v2055)
  t102 = extract<63:56>(v2057)
  t103 = extract<55:48>(v2057)
  t104 = extract<47:40>(v2057)
  t105 = extract<39:32>(v2057)
  t106 = extract<31:24>(v2057)
  t107 = extract<23:16>(v2057)
  t108 = extract<15:8>(v2057)
  t109 = extract<63:56>(v2403)
  t110 = extract<55:48>(v2403)
  t111 = extract<47:40>(v2403)
  t112 = extract<39:32>(v2403)
  t113 = extract<31:24>(v2403)
  t114 = extract<23:16>(v2403)
  t115 = extract<15:8>(v2403)
  t116 = extract<63:56>(v2059)
  t117 = extract<55:48>(v2059)
  t118 = extract<47:40>(v2059)
  t119 = extract<39:32>(v2059)
  t120 = extract<31:24>(v2059)
  t121 = extract<23:16>(v2059)
  t122 = extract<15:8>(v2059)
  t123 = extract<63:56>(v2049)
  t124 = extract<55:48>(v2049)
  t125 = extract<47:40>(v2049)
  t126 = extract<39:32>(v2049)
  t127 = extract<31:24>(v2049)
  t128 = extract<23:16>(v2049)
  t129 = extract<15:8>(v2049)
  t130 = extract<63:56>(v2803)
  t131 = extract<55:48>(v2803)
  t132 = extract<47:40>(v2803)
  t133 = extract<39:32>(v2803)
  t134 = extract<31:24>(v2803)
  t135 = extract<23:16>(v2803)
  t136 = extract<15:8>(v2803)
  t137 = extract<63:56>(v2816)
  t138 = extract<55:48>(v2816)
  t139 = extract<47:40>(v2816)
  t140 = extract<39:32>(v2816)
  t141 = extract<31:24>(v2816)
  t142 = extract<23:16>(v2816)
  t143 = extract<15:8>(v2816)
  t144 = extract<63:56>(v2829)
  t145 = extract<55:48>(v2829)
  t146 = extract<47:40>(v2829)
  t147 = extract<39:32>(v2829)
  t148 = extract<31:24>(v2829)
  t149 = extract<23:16>(v2829)
  t150 = extract<15:8>(v2829)
  t151 = extract<63:56>(v3106)
  t152 = extract<55:48>(v3106)
  t153 = extract<47:40>(v3106)
  t154 = extract<39:32>(v3106)
  t155 = extract<31:24>(v3106)
  t156 = extract<23:16>(v3106)
  t157 = extract<15:8>(v3106)
  t158 = extract<63:56>(v3123)
  t159 = extract<55:48>(v3123)
  t160 = extract<47:40>(v3123)
  t161 = extract<39:32>(v3123)
  t162 = extract<31:24>(v3123)
  t163 = extract<23:16>(v3123)
  t164 = extract<15:8>(v3123)
  t165 = extract<63:56>(v3136)
  t166 = extract<55:48>(v3136)
  t167 = extract<47:40>(v3136)
  t168 = extract<39:32>(v3136)
  t169 = extract<31:24>(v3136)
  t170 = extract<23:16>(v3136)
  t171 = extract<15:8>(v3136)
  t172 = extract<31:0>(v2059)
  t173 = extract<63:56>(v3121)
  t174 = extract<55:48>(v3121)
  t175 = extract<47:40>(v3121)
  t176 = extract<39:32>(v3121)
  t177 = extract<31:24>(v3121)
  t178 = extract<23:16>(v3121)
  t179 = extract<15:8>(v3121)
  t180 = (v3149 + 0xf09166b6)
  t181 = (0x49cd5920 + v4018)
  t182 = (0xf09166b6 + extract<31:0>(v3123))
  t183 = (v4040 - v4018)
  t184 = (0xf86c82ab - v4031)
  t185 = (v4067 + 0x6a64bb1)
  t186 = (v4031 + 0xc5a1402a)
  t187 = extract<31:24>(v4113)
  t188 = extract<23:16>(v4113)
  t189 = extract<15:8>(v4113)
  t190 = extract<7:0>(v4113)
  t191 = extract<63:56>(v6543)
  t192 = extract<55:48>(v6543)
  t193 = extract<47:40>(v6543)
  t194 = extract<39:32>(v6543)
  t195 = extract<31:24>(v6543)
  t196 = extract<23:16>(v6543)
  t197 = extract<15:8>(v6543)
  t198 = extract<63:56>(v6923)
  t199 = extract<55:48>(v6923)
  t200 = extract<47:40>(v6923)
  t201 = extract<39:32>(v6923)
  t202 = extract<31:24>(v6923)
  t203 = extract<23:16>(v6923)
  t204 = extract<15:8>(v6923)
  t205 = extract<63:56>(v7943)
  t206 = extract<55:48>(v7943)
  t207 = extract<47:40>(v7943)
  t208 = extract<39:32>(v7943)
  t209 = extract<31:24>(v7943)
  t210 = extract<23:16>(v7943)
  t211 = extract<15:8>(v7943)
  t212 = extract<63:56>(v8333)
  t213 = extract<55:48>(v8333)
  t214 = extract<47:40>(v8333)
  t215 = extract<39:32>(v8333)
  t216 = extract<31:24>(v8333)
  t217 = extract<23:16>(v8333)
  t218 = extract<15:8>(v8333)
  t219 = extract<63:56>(v8331)
  t220 = extract<55:48>(v8331)
  t221 = extract<47:40>(v8331)
  t222 = extract<39:32>(v8331)
  t223 = extract<31:24>(v8331)
  t224 = extract<23:16>(v8331)
  t225 = extract<15:8>(v8331)
  t226 = extract<63:56>(v8317)
  t227 = extract<55:48>(v8317)
  t228 = extract<47:40>(v8317)
  t229 = extract<39:32>(v8317)
  t230 = extract<31:24>(v8317)
  t231 = extract<23:16>(v8317)
  t232 = extract<15:8>(v8317)
  t233 = extract<63:56>(v8349)
  t234 = extract<55:48>(v8349)
  t235 = extract<47:40>(v8349)
  t236 = extract<39:32>(v8349)
  t237 = extract<31:24>(v8349)
  t238 = extract<23:16>(v8349)
  t239 = extract<15:8>(v8349)
  t240 = extract<63:56>(v8339)
  t241 = extract<55:48>(v8339)
  t242 = extract<47:40>(v8339)
  t243 = extract<39:32>(v8339)
  t244 = extract<31:24>(v8339)
  t245 = extract<23:16>(v8339)
  t246 = extract<15:8>(v8339)
  t247 = extract<63:56>(v8347)
  t248 = extract<55:48>(v8347)
  t249 = extract<47:40>(v8347)
  t250 = extract<39:32>(v8347)
  t251 = extract<31:24>(v8347)
  t252 = extract<23:16>(v8347)
  t253 = extract<15:8>(v8347)
  t254 = extract<7:0>(v8654)
  t255 = (0x2 * extract<7:0>(v8654))
  t256 = (0x3 * extract<7:0>(v8654))
  t257 = (0x4 * extract<7:0>(v8654))
  t258 = (0x5 * extract<7:0>(v8654))
  t259 = (0x6 * extract<7:0>(v8654))
  t260 = (0x7 * extract<7:0>(v8654))
  t261 = (0x8 * extract<7:0>(v8654))
  t262 = (0x9 * extract<7:0>(v8654))
  t263 = (0xa * extract<7:0>(v8654))
  t264 = (0xb * extract<7:0>(v8654))
  t265 = (0xc * extract<7:0>(v8654))
  t266 = (0xd * extract<7:0>(v8654))
  t267 = (0xe * extract<7:0>(v8654))
  t268 = (0xf * extract<7:0>(v8654))
  t269 = (0x10 * extract<7:0>(v8654))
  t270 = (0x11 * extract<7:0>(v8654))
  t271 = (0x12 * extract<7:0>(v8654))
  t272 = (0x13 * extract<7:0>(v8654))
  t273 = (0x14 * extract<7:0>(v8654))
  t274 = (0x15 * extract<7:0>(v8654))
  t275 = (0x16 * extract<7:0>(v8654))
  t276 = (0x17 * extract<7:0>(v8654))
  t277 = (0x18 * extract<7:0>(v8654))
  t278 = (0x19 * extract<7:0>(v8654))
  t279 = (0x1a * extract<7:0>(v8654))
  t280 = (0x1b * extract<7:0>(v8654))
  t281 = (0x1c * extract<7:0>(v8654))
  t282 = (0x1d * extract<7:0>(v8654))
  t283 = (0x1e * extract<7:0>(v8654))
  t284 = (0x1f * extract<7:0>(v8654))
  t285 = (0x20 * extract<7:0>(v8654))
  t286 = (0x21 * extract<7:0>(v8654))
  t287 = (0x22 * extract<7:0>(v8654))
  t288 = (0x23 * extract<7:0>(v8654))
  t289 = (0x24 * extract<7:0>(v8654))
  t290 = (0x25 * extract<7:0>(v8654))
  t291 = (0x26 * extract<7:0>(v8654))
  t292 = (0x27 * extract<7:0>(v8654))
  t293 = (0x28 * extract<7:0>(v8654))
  t294 = (0x29 * extract<7:0>(v8654))
  t295 = (0x2a * extract<7:0>(v8654))
  t296 = (0x2b * extract<7:0>(v8654))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140194b1b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a9e181: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142a9e18d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142a9e197: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142a9e1a4: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142a9e1b1: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142a9e209: imul rdx, r9
    rdx = v2905;

    // 0x142a9e270: mov r8, rdi
    r8 = v3022;

    // 0x142a9e283: sub rcx, rax
    rcx = v3035;

    // 0x142a9e293: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a9e2a3: add rdx, rax
    rdx = v3074;

    // 0x142a9e2a6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142a9e2b2: mov rbp, r8
    rbp = v3024;

    // 0x142a9e2b5: add rdx, rdi
    rdx = v3082;

    // 0x142a9e2b8: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142a9e2c8: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x142a9e2d0: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x142a9e2d8: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x142a9e2e8: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142a9e2f8: mov eax, dword ptr [r12 + 0x158]
    rax = t1;

    // 0x142a9e33d: imul rdx, r9
    rdx = v3195;

    // 0x142a9e375: sub r8, r10
    r8 = v3255;

    // 0x142a9e388: add rdx, r10
    rdx = v3281;

    // 0x142a9e38f: add rdx, r11
    rdx = v3289;

    // 0x142a9e3ca: imul rdx, r9
    rdx = v3350;

    // 0x142a9e402: sub rdi, r8
    rdi = v3410;

    // 0x142a9e415: add rdx, r8
    rdx = v3436;

    // 0x142a9e41c: add rdx, r10
    rdx = v3444;

    // 0x142a9e43c: mov r11, r8
    r11 = v3466;

    // 0x142a9e486: mov r13, r11
    r13 = v3490;

    // 0x142a9e4a3: mov rdi, r8
    rdi = v3494;

    // 0x142a9e4a6: imul rdi, r9
    rdi = v3602;

    // 0x142a9e4aa: mov r8, r10
    r8 = v3532;

    // 0x142a9e4b4: mov r10, r11
    r10 = v3583;

    // 0x142a9e4ba: sub r10, r8
    r10 = v3624;

    // 0x142a9e4d5: add rdi, r8
    rdi = v3618;

    // 0x142a9e4dc: add rdi, r10
    rdi = v3677;

    // 0x142a9e517: imul rdx, r9
    rdx = v3730;

    // 0x142a9e54f: sub r8, r10
    r8 = v3790;

    // 0x142a9e562: add rdx, r10
    rdx = v3816;

    // 0x142a9e569: add rdx, r11
    rdx = v3824;

    // 0x142a9e5a4: imul rdi, r9
    rdi = v3885;

    // 0x142a9e5dc: sub rdx, r8
    rdx = v3945;

    // 0x142a9e5ef: add rdi, r8
    rdi = v3971;

    // 0x142a9e5f6: add rdi, r10
    rdi = v3979;

    // 0x142a9e60a: add eax, r8d
    rax = t2;

    // 0x142a9e60d: imul eax, r9d
    rax = t2;

    // 0x142a9e611: add edx, eax
    rdx = t3;

    // 0x142a9e613: add r8d, ebx
    r8 = t4;

    // 0x142a9e616: sub r8d, eax
    r8 = t5;

    // 0x142a9e620: sub eax, edx
    rax = t6;

    // 0x142a9e622: add eax, 0x6a64bb1
    rax = t7;

    // 0x142a9e62b: sub r8d, eax
    r8 = t5;

    // 0x142a9e62e: add eax, edx
    rax = t3;

    // 0x142a9e634: mov rdx, rbp
    rdx = v3096;

    // 0x142a9e637: lea r10d, [r8 + rax]
    r10 = t3;

    // 0x142a9e63b: add r10d, 0xc5a1402a
    r10 = t8;

    // 0x142a9e66c: imul rbp, r9
    rbp = v4150;

    // 0x142a9e6a4: sub rax, r8
    rax = v4210;

    // 0x142a9e6b7: add rbp, r8
    rbp = v4236;

    // 0x142a9e6c3: add rbp, r11
    rbp = v4244;

    // 0x142a9e6f0: imul rax, r9
    rax = v4303;

    // 0x142a9e728: sub rcx, r8
    rcx = v4363;

    // 0x142a9e73d: add rax, r8
    rax = v4389;

    // 0x142a9e74d: mov rbx, rcx
    rbx = v4407;

    // 0x142a9e75e: mov r8, r14
    r8 = v3119;

    // 0x142a9e761: xor r8, rax
    r8 = v4421;

    // 0x142a9e768: mov rcx, r8
    rcx = v4432;

    // 0x142a9e76f: mov rdx, r8
    rdx = v4432;

    // 0x142a9e779: add rbx, r11
    rbx = v4415;

    // 0x142a9e792: mov r11, r14
    r11 = v3119;

    // 0x142a9e795: xor r11, rax
    r11 = v4491;

    // 0x142a9e79c: mov rcx, r11
    rcx = v4502;

    // 0x142a9e7a3: mov r8, r11
    r8 = v4502;

    // 0x142a9e7ba: mov rbx, r14
    rbx = v3119;

    // 0x142a9e7bd: xor rbx, r11
    rbx = v4538;

    // 0x142a9e7c4: mov rcx, rbx
    rcx = v4549;

    // 0x142a9e7d3: mov r12, rbx
    r12 = v4549;

    // 0x142a9e7e8: mov rax, rdx
    rax = v4487;

    // 0x142a9e826: mov r12, r14
    r12 = v3119;

    // 0x142a9e829: xor r12, rbx
    r12 = v4666;

    // 0x142a9e830: mov rcx, r12
    rcx = v4677;

    // 0x142a9e837: mov r13, r12
    r13 = v4677;

    // 0x142a9e83e: shr r13, cl
    r13 = v4692;

    // 0x142a9e882: mov r11, r14
    r11 = v3119;

    // 0x142a9e885: xor r11, r10
    r11 = v4774;

    // 0x142a9e88c: mov rcx, r11
    rcx = v4785;

    // 0x142a9e893: mov rbx, r11
    rbx = v4785;

    // 0x142a9e8cf: mov r11, r14
    r11 = v3119;

    // 0x142a9e8d2: xor r11, r8
    r11 = v4867;

    // 0x142a9e8d9: mov rcx, r11
    rcx = v4878;

    // 0x142a9e8e0: mov rbx, r11
    rbx = v4878;

    // 0x142a9e902: mov r11, r14
    r11 = v3119;

    // 0x142a9e905: xor r11, rdi
    r11 = v4936;

    // 0x142a9e90c: mov rcx, r11
    rcx = v4947;

    // 0x142a9e913: mov r8, r11
    r8 = v4947;

    // 0x142a9e93c: sub rdi, rdx
    rdi = v5011;

    // 0x142a9e93f: imul rdi, rax
    rdi = v5013;

    // 0x142a9e96c: mov r12, r14
    r12 = v3119;

    // 0x142a9e96f: xor r12, rbx
    r12 = v5061;

    // 0x142a9e976: mov rcx, r12
    rcx = v5072;

    // 0x142a9e97d: mov r13, r12
    r13 = v5072;

    // 0x142a9e9ba: mov rax, r14
    rax = v3119;

    // 0x142a9e9bd: xor rax, r12
    rax = v5155;

    // 0x142a9e9c4: mov rcx, rax
    rcx = v5166;

    // 0x142a9e9cb: mov r13, rax
    r13 = v5166;

    // 0x142a9e9d2: shr r13, cl
    r13 = v5181;

    // 0x142a9e9ff: mov rbx, rax
    rbx = v5237;

    // 0x142a9ea0c: mov r9, r14
    r9 = v3119;

    // 0x142a9ea0f: xor r9, rax
    r9 = v5246;

    // 0x142a9ea16: mov rcx, r9
    rcx = v5257;

    // 0x142a9ea1d: mov r10, r9
    r10 = v5257;

    // 0x142a9ea44: add rdi, rdx
    rdi = v5021;

    // 0x142a9ea47: mov rcx, r10
    rcx = v5315;

    // 0x142a9ea5e: add r10, rdi
    r10 = v5333;

    // 0x142a9ea6b: mov rdi, r14
    rdi = v3119;

    // 0x142a9ea6e: xor rdi, rax
    rdi = v5373;

    // 0x142a9ea75: mov rcx, rdi
    rcx = v5384;

    // 0x142a9ea7c: mov r8, rdi
    r8 = v5384;

    // 0x142a9ea93: mov r11, r14
    r11 = v3119;

    // 0x142a9ea96: mov rdx, r14
    rdx = v3119;

    // 0x142a9ea99: xor r11, rdi
    r11 = v5420;

    // 0x142a9eaa0: mov rcx, r11
    rcx = v5433;

    // 0x142a9eaa7: mov r9, r11
    r9 = v5433;

    // 0x142a9eaca: mov r14, rsi
    r14 = v2842;

    // 0x142a9eb17: mov r8, rdx
    r8 = v5424;

    // 0x142a9eb1a: xor r8, rsi
    r8 = v5575;

    // 0x142a9eb21: mov rcx, r8
    rcx = v5586;

    // 0x142a9eb28: mov r12, r8
    r12 = v5586;

    // 0x142a9eb2f: shr r12, cl
    r12 = v5601;

    // 0x142a9eb64: mov r12, rdx
    r12 = v5424;

    // 0x142a9eb67: xor r12, r15
    r12 = v5669;

    // 0x142a9eb6e: mov rcx, r12
    rcx = v5680;

    // 0x142a9eb75: mov r13, r12
    r13 = v5680;

    // 0x142a9eb89: mov rax, qword ptr [rsp + 0x28]
    rax = v4461;

    // 0x142a9ebc5: mov r15, rdx
    r15 = v5424;

    // 0x142a9ebc8: xor r15, rsi
    r15 = v5780;

    // 0x142a9ebcf: mov rcx, r15
    rcx = v5791;

    // 0x142a9ebd6: mov r11, r15
    r11 = v5791;

    // 0x142a9ebed: sub r11, rbx
    r11 = v5838;

    // 0x142a9ebfa: mov r12, rdx
    r12 = v5424;

    // 0x142a9ebfd: mov rsi, rdx
    rsi = v5424;

    // 0x142a9ec00: xor r12, r15
    r12 = v5854;

    // 0x142a9ec07: mov rcx, r12
    rcx = v5867;

    // 0x142a9ec0e: mov r9, r12
    r9 = v5867;

    // 0x142a9ec36: mov r15, rdx
    r15 = v5424;

    // 0x142a9ec39: xor r15, r11
    r15 = v5917;

    // 0x142a9ec40: mov rcx, r15
    rcx = v5928;

    // 0x142a9ec47: mov r13, r15
    r13 = v5928;

    // 0x142a9ec5c: mov rdx, qword ptr [rsp + 0x30]
    rdx = v4109;

    // 0x142a9ec6a: add r11, r10
    r11 = v5365;

    // 0x142a9ecaa: mov rax, rsi
    rax = v5858;

    // 0x142a9ecad: xor rax, r15
    rax = v6046;

    // 0x142a9ecb4: mov rcx, rax
    rcx = v6057;

    // 0x142a9ecbb: mov r13, rax
    r13 = v6057;

    // 0x142a9ecef: mov rax, rsi
    rax = v5858;

    // 0x142a9ecfa: xor rax, rdx
    rax = v6130;

    // 0x142a9ed01: mov rcx, rax
    rcx = v6152;

    // 0x142a9ed08: mov r13, rax
    r13 = v6152;

    // 0x142a9ed34: mov r13, rax
    r13 = v6213;

    // 0x142a9ed41: xor rsi, rax
    rsi = v6222;

    // 0x142a9ed48: mov rcx, rsi
    rcx = v6231;

    // 0x142a9ed4f: mov r15, rsi
    r15 = v6231;

    // 0x142a9ed69: sub r15, rbx
    r15 = v6285;

    // 0x142a9ed6c: sub r15, rdi
    r15 = v6293;

    // 0x142a9ed6f: sub r15, r12
    r15 = v6301;

    // 0x142a9ed87: add r11, r12
    r11 = v6327;

    // 0x142a9eda3: add rcx, rax
    rcx = v6345;

    // 0x142a9eda6: mov rdi, rcx
    rdi = v6368;

    // 0x142a9edb9: mov rdx, qword ptr [rsp + 0x78]
    rdx = v2803;

    // 0x142a9edbe: mov rsi, qword ptr [rsp + 0x18]
    rsi = v3154;

    // 0x142a9edc3: sub rsi, rdx
    rsi = t9;

    // 0x142a9edc6: or r13, r14
    r13 = v6003;

    // 0x142a9edc9: mov r9, r13
    r9 = v6408;

    // 0x142a9ede4: mov r8, qword ptr [rsp + 0x48]
    r8 = v4993;

    // 0x142a9edf2: mov r10, qword ptr [rsp + 0xd8]
    r10 = v5135;

    // 0x142a9ee02: mov rcx, qword ptr [rsp + 8]
    rcx = v2934;

    // 0x142a9ee21: mov r13, qword ptr [rsp + 0x10]
    r13 = v5522;

    // 0x142a9ee2e: or rax, r9
    rax = v6525;

    // 0x142a9ee31: imul rax, rsi
    rax = v6400;

    // 0x142a9ee35: add rax, rdx
    rax = t10;

    // 0x142a9ee38: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2673;

    // 0x142a9ee51: mov rbp, qword ptr [rsp + 0xa0]
    rbp = v2842;

    // 0x142a9ee5c: mov rcx, qword ptr [rsp + 0x80]
    rcx = v2816;

    // 0x142a9ee64: mov r14, qword ptr [rsp + 0x50]
    r14 = v3061;

    // 0x142a9ee69: sub rcx, r14
    rcx = t11;

    // 0x142a9ee6c: sub rcx, rax
    rcx = t12;

    // 0x142a9ee6f: mov rdx, rcx
    rdx = v6598;

    // 0x142a9ee7c: add rcx, rdx
    rcx = t13;

    // 0x142a9ee7f: mov rdx, qword ptr [rsp + 0x38]
    rdx = v4907;

    // 0x142a9ee95: lea r9, [rax + rdx]
    r9 = v6579;

    // 0x142a9ee99: mov rdi, r11
    rdi = v6626;

    // 0x142a9eeb4: imul rsi, r8
    rsi = v6658;

    // 0x142a9eeb8: sub rcx, rdx
    rcx = v6610;

    // 0x142a9eebb: sub rcx, rsi
    rcx = t14;

    // 0x142a9eebe: mov rdi, rcx
    rdi = v6678;

    // 0x142a9eec1: mov r12, qword ptr [rsp + 0x98]
    r12 = v5286;

    // 0x142a9eee0: sub r10, rdi
    r10 = v6711;

    // 0x142a9ef04: sub rcx, rdi
    rcx = v6678;

    // 0x142a9ef07: sub rcx, r8
    rcx = v6758;

    // 0x142a9ef0a: mov rbx, qword ptr [rsp + 0x28]
    rbx = v5762;

    // 0x142a9ef16: sub r10, rdi
    r10 = v6780;

    // 0x142a9ef19: sub r10, r8
    r10 = v6788;

    // 0x142a9ef1c: sub r10, rcx
    r10 = v6796;

    // 0x142a9ef2f: add rax, rdx
    rax = v6822;

    // 0x142a9ef35: add rax, rdi
    rax = v6838;

    // 0x142a9ef38: add rax, r8
    rax = v6846;

    // 0x142a9ef3b: add rax, rcx
    rax = v6854;

    // 0x142a9ef51: add rcx, r9
    rcx = v6872;

    // 0x142a9ef58: mov rax, qword ptr [rsp + 0x90]
    rax = v2829;

    // 0x142a9ef60: sub rax, r14
    rax = t15;

    // 0x142a9ef63: sub rax, r11
    rax = t16;

    // 0x142a9ef70: add rcx, rax
    rcx = t17;

    // 0x142a9ef85: or rcx, qword ptr [rsp + 8]
    rcx = v2934;

    // 0x142a9efa7: mov rsi, rbp
    rsi = v6577;

    // 0x142a9efad: mov rax, qword ptr [rsp + 0x88]
    rax = v3106;

    // 0x142a9efb5: sub rax, rdi
    rax = t18;

    // 0x142a9efc2: add r10, rax
    r10 = t19;

    // 0x142a9efc5: mov rdx, qword ptr [rsp + 0x38]
    rdx = v4907;

    // 0x142a9efca: mov rax, rdx
    rax = v7025;

    // 0x142a9efde: add rdi, rax
    rdi = v6998;

    // 0x142a9eff1: mov r8, qword ptr [rsp + 0x48]
    r8 = v4993;

    // 0x142a9eff6: imul rbp, r8
    rbp = v7060;

    // 0x142a9effa: add rax, rbp
    rax = v7070;

    // 0x142a9effd: sub r10, rax
    r10 = t20;

    // 0x142a9f000: mov rcx, r10
    rcx = v7082;

    // 0x142a9f01f: sub rax, rcx
    rax = v7124;

    // 0x142a9f035: sub r10, rcx
    r10 = v7082;

    // 0x142a9f040: sub r10, r9
    r10 = v7154;

    // 0x142a9f064: sub rax, rcx
    rax = v7224;

    // 0x142a9f067: sub rax, r9
    rax = v7232;

    // 0x142a9f06a: sub rax, r10
    rax = v7240;

    // 0x142a9f07f: mov r9, qword ptr [rsp + 0xc8]
    r9 = v5858;

    // 0x142a9f087: mov rdi, qword ptr [rsp + 0x110]
    rdi = v3490;

    // 0x142a9f09f: mov rcx, rdx
    rcx = v7025;

    // 0x142a9f0a2: mov rax, rdx
    rax = v7025;

    // 0x142a9f0a9: mov rbx, qword ptr [rsp + 0x20]
    rbx = v3494;

    // 0x142a9f0ae: mov rdx, rbx
    rdx = v7307;

    // 0x142a9f0b1: sub rdx, rcx
    rdx = v7309;

    // 0x142a9f0b4: imul rdx, r8
    rdx = v7311;

    // 0x142a9f0b8: mov rsi, qword ptr [rsp + 0x118]
    rsi = v3532;

    // 0x142a9f0c0: mov r12, rsi
    r12 = v7323;

    // 0x142a9f0c3: sub r12, rcx
    r12 = v7325;

    // 0x142a9f0c6: mov r13, qword ptr [rsp + 0x58]
    r13 = v3583;

    // 0x142a9f0cb: sub r13, rcx
    r13 = v7335;

    // 0x142a9f0ce: lea r11, [rcx + rdx]
    r11 = v7319;

    // 0x142a9f0dd: mov r15, qword ptr [rsp + 0x130]
    r15 = v3136;

    // 0x142a9f0e5: sub r15, rdi
    r15 = t21;

    // 0x142a9f0e8: add r15, r10
    r15 = t22;

    // 0x142a9f0f5: mov rcx, rax
    rcx = v7301;

    // 0x142a9f10d: mov r11, r9
    r11 = v7406;

    // 0x142a9f110: mov rax, qword ptr [rsp + 0x98]
    rax = v5286;

    // 0x142a9f11c: sub r12, r11
    r12 = v7358;

    // 0x142a9f11f: mov rdx, qword ptr [rsp + 0x10]
    rdx = v5522;

    // 0x142a9f128: mov r14, r12
    r14 = v7432;

    // 0x142a9f12f: sub rbx, rcx
    rbx = v7307;

    // 0x142a9f132: imul rbx, qword ptr [rsp + 0x48]
    rbx = v7442;

    // 0x142a9f13d: lea r8, [rcx + rbx]
    r8 = v7450;

    // 0x142a9f146: sub r15, r8
    r15 = t23;

    // 0x142a9f149: mov r8, r15
    r8 = v7478;

    // 0x142a9f150: mov r12, rsi
    r12 = v7323;

    // 0x142a9f153: sub r12, rcx
    r12 = v7492;

    // 0x142a9f159: sub r12, r8
    r12 = v7502;

    // 0x142a9f15c: mov rbx, rdx
    rbx = v7430;

    // 0x142a9f163: mov rax, qword ptr [rsp + 0x28]
    rax = v5762;

    // 0x142a9f168: or rbx, rax
    rbx = v7524;

    // 0x142a9f170: sub r9, r11
    r9 = v7406;

    // 0x142a9f173: mov rsi, r14
    rsi = v7436;

    // 0x142a9f176: sub r9, r14
    r9 = v7544;

    // 0x142a9f17d: mov rdx, qword ptr [rsp + 8]
    rdx = v6953;

    // 0x142a9f182: or rdx, rax
    rdx = v7566;

    // 0x142a9f185: sub r15, r8
    r15 = v7478;

    // 0x142a9f188: sub r15, r12
    r15 = v7575;

    // 0x142a9f18f: mov rax, qword ptr [rsp + 0x58]
    rax = v3583;

    // 0x142a9f194: sub rax, rcx
    rax = v7595;

    // 0x142a9f1a6: mov rcx, qword ptr [rsp + 0x30]
    rcx = v6408;

    // 0x142a9f1ab: mov r14, qword ptr [rsp + 0x68]
    r14 = v7258;

    // 0x142a9f1b4: sub r13, r11
    r13 = v7366;

    // 0x142a9f1b7: sub r13, rsi
    r13 = v7634;

    // 0x142a9f1ba: sub r13, r9
    r13 = v7642;

    // 0x142a9f1c1: or rdx, rcx
    rdx = v7568;

    // 0x142a9f1c9: sub rax, r8
    rax = v7605;

    // 0x142a9f1cc: sub rax, r12
    rax = v7680;

    // 0x142a9f1cf: sub rax, r15
    rax = v7688;

    // 0x142a9f1db: mov rax, rcx
    rax = v7626;

    // 0x142a9f1de: or rax, rbx
    rax = v7526;

    // 0x142a9f1e1: or rax, qword ptr [rsp + 0x20]
    rax = v7613;

    // 0x142a9f1ef: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6626;

    // 0x142a9f209: add rbx, rax
    rbx = v7751;

    // 0x142a9f20c: mov rcx, qword ptr [rsp + 0xa8]
    rcx = v2673;

    // 0x142a9f21d: add rbp, qword ptr [rsp + 0x88]
    rbp = v7780;

    // 0x142a9f225: add rbp, qword ptr [rsp + 0x78]
    rbp = v7788;

    // 0x142a9f22a: add rbp, qword ptr [rsp + 0x70]
    rbp = v7796;

    // 0x142a9f23c: add rax, r14
    rax = v7814;

    // 0x142a9f23f: mov rbx, rcx
    rbx = v7767;

    // 0x142a9f249: mov rbp, qword ptr [rsp + 0x128]
    rbp = v3642;

    // 0x142a9f251: mov rax, qword ptr [rsp + 0x60]
    rax = v7345;

    // 0x142a9f259: add rax, r11
    rax = v7418;

    // 0x142a9f25c: add rax, rsi
    rax = v7552;

    // 0x142a9f25f: add rax, r9
    rax = v7562;

    // 0x142a9f262: add rax, r13
    rax = v7658;

    // 0x142a9f27e: mov r9, qword ptr [rsp + 0x120]
    r9 = v3123;

    // 0x142a9f286: sub r9, rax
    r9 = t24;

    // 0x142a9f293: add rdx, r9
    rdx = t25;

    // 0x142a9f296: mov rcx, qword ptr [rsp + 8]
    rcx = v7662;

    // 0x142a9f29b: imul rcx, rdx
    rcx = v7919;

    // 0x142a9f2ac: add rdx, rcx
    rdx = t26;

    // 0x142a9f2b6: mov rax, rbp
    rax = v7843;

    // 0x142a9f2be: add rax, r8
    rax = v7488;

    // 0x142a9f2c1: add rax, r12
    rax = v7520;

    // 0x142a9f2c4: add rax, r15
    rax = v7591;

    // 0x142a9f2c7: add rax, qword ptr [rsp + 0x58]
    rax = v7704;

    // 0x142a9f2d3: mov rsi, qword ptr [rsp + 0xb0]
    rsi = v2790;

    // 0x142a9f2db: mov rcx, qword ptr [rsp + 0x108]
    rcx = v4606;

    // 0x142a9f300: mov rcx, qword ptr [rsp + 0x98]
    rcx = v5286;

    // 0x142a9f30c: add rdx, rax
    rdx = v8039;

    // 0x142a9f332: mov r12, rbx
    r12 = v7830;

    // 0x142a9f33f: add rdx, rdi
    rdx = v8103;

    // 0x142a9f342: imul rdx, qword ptr [rsp + 0x48]
    rdx = v8105;

    // 0x142a9f35c: sub rdi, rsi
    rdi = v8117;

    // 0x142a9f372: sub rdi, rax
    rdi = v8139;

    // 0x142a9f38b: sub rdi, r8
    rdi = v8161;

    // 0x142a9f3a4: add r10, qword ptr [rsp + 0x50]
    r10 = v3061;

    // 0x142a9f3ac: add r10, rsi
    r10 = v8213;

    // 0x142a9f3af: add r10, rax
    r10 = v8221;

    // 0x142a9f3b2: add r10, r8
    r10 = v8229;

    // 0x142a9f3b5: add r10, r9
    r10 = v8237;

    // 0x142a9f3d4: pop rbp
    rbp = v2057;

    // 0x140467309: mov rsp, r12
    rsp = v8101;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6543;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6884;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7759;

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
    r9 = v7822;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7879;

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
    rbx = v7943;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7996;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8327;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8303;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8297;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t8;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3121;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8498;

    // 0x1401c0827: imul r8, rdx
    r8 = t27;

    // 0x1401c082b: mov r13, r8
    r13 = v8508;

    // 0x1401c082e: shr r13, 0x20
    r13 = t28;

    // 0x1401c0832: mov rcx, r8
    rcx = v8508;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t29;

    // 0x1401c0839: shr r13, cl
    r13 = t30;

    // 0x1401c083c: xor r13, r8
    r13 = t31;

    // 0x1401c083f: imul r13, rdx
    r13 = t32;

    // 0x1401c0843: xor r13, rbx
    r13 = t33;

    // 0x1401c0850: imul rcx, r13
    rcx = t34;

    // 0x1401c085e: xor r14, rcx
    r14 = t35;

    // 0x1401c0861: imul r14, rax
    r14 = t36;

    // 0x1401c086f: imul rax, r13
    rax = t37;

    // 0x1401c087a: neg rax
    rax = t38;

    // 0x1401c088b: imul rax, r13
    rax = t39;

    // 0x1401c0896: neg rax
    rax = t40;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t41;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t42;

    // 0x1401c08b8: xor rbp, rax
    rbp = t43;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8590;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t44;

    // 0x1401c08d0: sub rax, r12
    rax = t45;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8625;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t46;
    *(uint8_t*)0x7fff001fee4e = t47;
    *(uint8_t*)0x7fff001fee4d = t48;
    *(uint8_t*)0x7fff001fee4c = t49;
    *(uint8_t*)0x7fff001fee4b = t50;
    *(uint8_t*)0x7fff001fee4a = t51;
    *(uint8_t*)0x7fff001fee49 = t52;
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
    *(uint8_t*)0x7fff001fee77 = t53;
    *(uint8_t*)0x7fff001fee76 = t54;
    *(uint8_t*)0x7fff001fee75 = t55;
    *(uint8_t*)0x7fff001fee74 = t56;
    *(uint8_t*)0x7fff001fee73 = t57;
    *(uint8_t*)0x7fff001fee72 = t58;
    *(uint8_t*)0x7fff001fee71 = t59;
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
    *(uint8_t*)0x7fff001fee97 = t60;
    *(uint8_t*)0x7fff001fee96 = t61;
    *(uint8_t*)0x7fff001fee95 = t62;
    *(uint8_t*)0x7fff001fee94 = t63;
    *(uint8_t*)0x7fff001fee93 = t64;
    *(uint8_t*)0x7fff001fee92 = t65;
    *(uint8_t*)0x7fff001fee91 = t66;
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
    *(uint8_t*)0x7fff001feecf = t67;
    *(uint8_t*)0x7fff001feece = t68;
    *(uint8_t*)0x7fff001feecd = t69;
    *(uint8_t*)0x7fff001feecc = t70;
    *(uint8_t*)0x7fff001feecb = t71;
    *(uint8_t*)0x7fff001feeca = t72;
    *(uint8_t*)0x7fff001feec9 = t73;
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
    *(uint8_t*)0x7fff001fee27 = t74;
    *(uint8_t*)0x7fff001fee26 = t75;
    *(uint8_t*)0x7fff001fee25 = t76;
    *(uint8_t*)0x7fff001fee24 = t77;
    *(uint8_t*)0x7fff001fee23 = t78;
    *(uint8_t*)0x7fff001fee22 = t79;
    *(uint8_t*)0x7fff001fee21 = t80;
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
    *(uint8_t*)0x7fff001fef2f = t81;
    *(uint8_t*)0x7fff001fef2e = t82;
    *(uint8_t*)0x7fff001fef2d = t83;
    *(uint8_t*)0x7fff001fef2c = t84;
    *(uint8_t*)0x7fff001fef2b = t85;
    *(uint8_t*)0x7fff001fef2a = t86;
    *(uint8_t*)0x7fff001fef29 = t87;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t88;
    *(uint8_t*)0x7fff001fef3e = t89;
    *(uint8_t*)0x7fff001fef3d = t90;
    *(uint8_t*)0x7fff001fef3c = t91;
    *(uint8_t*)0x7fff001fef3b = t92;
    *(uint8_t*)0x7fff001fef3a = t93;
    *(uint8_t*)0x7fff001fef39 = t94;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t95;
    *(uint8_t*)0x7fff001fef46 = t96;
    *(uint8_t*)0x7fff001fef45 = t97;
    *(uint8_t*)0x7fff001fef44 = t98;
    *(uint8_t*)0x7fff001fef43 = t99;
    *(uint8_t*)0x7fff001fef42 = t100;
    *(uint8_t*)0x7fff001fef41 = t101;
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
    *(uint8_t*)0x7fff001fef67 = t102;
    *(uint8_t*)0x7fff001fef66 = t103;
    *(uint8_t*)0x7fff001fef65 = t104;
    *(uint8_t*)0x7fff001fef64 = t105;
    *(uint8_t*)0x7fff001fef63 = t106;
    *(uint8_t*)0x7fff001fef62 = t107;
    *(uint8_t*)0x7fff001fef61 = t108;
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
    *(uint8_t*)0x7fff001fef97 = t109;
    *(uint8_t*)0x7fff001fef96 = t110;
    *(uint8_t*)0x7fff001fef95 = t111;
    *(uint8_t*)0x7fff001fef94 = t112;
    *(uint8_t*)0x7fff001fef93 = t113;
    *(uint8_t*)0x7fff001fef92 = t114;
    *(uint8_t*)0x7fff001fef91 = t115;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t116;
    *(uint8_t*)0x7fff001fef9e = t117;
    *(uint8_t*)0x7fff001fef9d = t118;
    *(uint8_t*)0x7fff001fef9c = t119;
    *(uint8_t*)0x7fff001fef9b = t120;
    *(uint8_t*)0x7fff001fef9a = t121;
    *(uint8_t*)0x7fff001fef99 = t122;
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
    *(uint8_t*)0x7fff001fefb7 = t123;
    *(uint8_t*)0x7fff001fefb6 = t124;
    *(uint8_t*)0x7fff001fefb5 = t125;
    *(uint8_t*)0x7fff001fefb4 = t126;
    *(uint8_t*)0x7fff001fefb3 = t127;
    *(uint8_t*)0x7fff001fefb2 = t128;
    *(uint8_t*)0x7fff001fefb1 = t129;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14043388f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140194b2c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140194b3d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a9e179: push rbp
    *(uint8_t*)0x7fff001fee37 = t102;
    *(uint8_t*)0x7fff001fee36 = t103;
    *(uint8_t*)0x7fff001fee35 = t104;
    *(uint8_t*)0x7fff001fee34 = t105;
    *(uint8_t*)0x7fff001fee33 = t106;
    *(uint8_t*)0x7fff001fee32 = t107;
    *(uint8_t*)0x7fff001fee31 = t108;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a9e185: mov qword ptr [rsp + 0xb0], rax
    *(uint8_t*)0x7fff001fedaf = 0xc8;
    *(uint8_t*)0x7fff001fedae = 0xdc;
    *(uint8_t*)0x7fff001fedad = 0x95;
    *(uint8_t*)0x7fff001fedac = 0xd4;
    *(uint8_t*)0x7fff001fedab = 0xad;
    *(uint8_t*)0x7fff001fedaa = 0xc;
    *(uint8_t*)0x7fff001feda9 = 0x50;
    *(uint64_t*)0x7fff001feda8 = v2790;

    // 0x142a9e192: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fed77 = t130;
    *(uint8_t*)0x7fff001fed76 = t131;
    *(uint8_t*)0x7fff001fed75 = t132;
    *(uint8_t*)0x7fff001fed74 = t133;
    *(uint8_t*)0x7fff001fed73 = t134;
    *(uint8_t*)0x7fff001fed72 = t135;
    *(uint8_t*)0x7fff001fed71 = t136;
    *(uint64_t*)0x7fff001fed70 = v2803;

    // 0x142a9e19c: mov qword ptr [rsp + 0x80], rax
    *(uint8_t*)0x7fff001fed7f = t137;
    *(uint8_t*)0x7fff001fed7e = t138;
    *(uint8_t*)0x7fff001fed7d = t139;
    *(uint8_t*)0x7fff001fed7c = t140;
    *(uint8_t*)0x7fff001fed7b = t141;
    *(uint8_t*)0x7fff001fed7a = t142;
    *(uint8_t*)0x7fff001fed79 = t143;
    *(uint64_t*)0x7fff001fed78 = v2816;

    // 0x142a9e1a9: mov qword ptr [rsp + 0x90], rax
    *(uint8_t*)0x7fff001fed8f = t144;
    *(uint8_t*)0x7fff001fed8e = t145;
    *(uint8_t*)0x7fff001fed8d = t146;
    *(uint8_t*)0x7fff001fed8c = t147;
    *(uint8_t*)0x7fff001fed8b = t148;
    *(uint8_t*)0x7fff001fed8a = t149;
    *(uint8_t*)0x7fff001fed89 = t150;
    *(uint64_t*)0x7fff001fed88 = v2829;

    // 0x142a9e1d0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2abf5c34d62774d7;

    // 0x142a9e1e5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2abf5c34d62774d8;

    // 0x142a9e219: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfe139e8e6eaf5eaf;

    // 0x142a9e220: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001fed00 = v2934;

    // 0x142a9e232: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfe139e8e6eaf5eb0;

    // 0x142a9e269: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xea68597b3250462a;

    // 0x142a9e29b: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3061;

    // 0x142a9e2c0: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001fed87 = t151;
    *(uint8_t*)0x7fff001fed86 = t152;
    *(uint8_t*)0x7fff001fed85 = t153;
    *(uint8_t*)0x7fff001fed84 = t154;
    *(uint8_t*)0x7fff001fed83 = t155;
    *(uint8_t*)0x7fff001fed82 = t156;
    *(uint8_t*)0x7fff001fed81 = t157;
    *(uint64_t*)0x7fff001fed80 = v3106;

    // 0x142a9e2e0: mov qword ptr [rsp + 0x120], rbx
    *(uint8_t*)0x7fff001fee1f = t158;
    *(uint8_t*)0x7fff001fee1e = t159;
    *(uint8_t*)0x7fff001fee1d = t160;
    *(uint8_t*)0x7fff001fee1c = t161;
    *(uint8_t*)0x7fff001fee1b = t162;
    *(uint8_t*)0x7fff001fee1a = t163;
    *(uint8_t*)0x7fff001fee19 = t164;
    *(uint64_t*)0x7fff001fee18 = v3123;

    // 0x142a9e2f0: mov qword ptr [rsp + 0x130], rax
    *(uint8_t*)0x7fff001fee2f = t165;
    *(uint8_t*)0x7fff001fee2e = t166;
    *(uint8_t*)0x7fff001fee2d = t167;
    *(uint8_t*)0x7fff001fee2c = t168;
    *(uint8_t*)0x7fff001fee2b = t169;
    *(uint8_t*)0x7fff001fee2a = t170;
    *(uint8_t*)0x7fff001fee29 = t171;
    *(uint64_t*)0x7fff001fee28 = v3136;

    // 0x142a9e2f8: mov eax, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t172;

    // 0x142a9e30e: mov qword ptr [rsp + 0x18], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3154;

    // 0x142a9e39c: mov qword ptr [r8 + rdx], rdi
    *(uint8_t*)0x7fff001ff03f = t173;
    *(uint8_t*)0x7fff001ff03e = t174;
    *(uint8_t*)0x7fff001ff03d = t175;
    *(uint8_t*)0x7fff001ff03c = t176;
    *(uint8_t*)0x7fff001ff03b = t177;
    *(uint8_t*)0x7fff001ff03a = t178;
    *(uint8_t*)0x7fff001ff039 = t179;
    *(uint64_t*)0x7fff001ff038 = v3121;

    // 0x142a9e44c: mov qword ptr [rsp + 0x20], r8
    *(uint64_t*)0x7fff001fed18 = v3494;

    // 0x142a9e46e: mov qword ptr [rsp + 0x118], r10
    *(uint8_t*)0x7fff001fee17 = 0xbe;
    *(uint8_t*)0x7fff001fee16 = 0x22;
    *(uint8_t*)0x7fff001fee15 = 0x5c;
    *(uint8_t*)0x7fff001fee14 = 0x53;
    *(uint8_t*)0x7fff001fee13 = 0xe8;
    *(uint8_t*)0x7fff001fee12 = 0x96;
    *(uint8_t*)0x7fff001fee11 = 0x4c;
    *(uint64_t*)0x7fff001fee10 = v3532;

    // 0x142a9e489: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fee0f = 0xe;
    *(uint8_t*)0x7fff001fee0e = 0xdd;
    *(uint8_t*)0x7fff001fee0d = 0xb9;
    *(uint8_t*)0x7fff001fee0c = 0xc4;
    *(uint8_t*)0x7fff001fee0b = 0x2f;
    *(uint8_t*)0x7fff001fee0a = 0x92;
    *(uint8_t*)0x7fff001fee09 = 0x6f;
    *(uint64_t*)0x7fff001fee08 = v3490;

    // 0x142a9e49e: mov qword ptr [rsp + 0x58], r11
    *(uint64_t*)0x7fff001fed50 = v3583;

    // 0x142a9e4ca: mov qword ptr [rsp + 0x128], r11
    *(uint8_t*)0x7fff001fee27 = 0x9a;
    *(uint8_t*)0x7fff001fee26 = 0x5;
    *(uint8_t*)0x7fff001fee25 = 0x41;
    *(uint8_t*)0x7fff001fee24 = 0x17;
    *(uint8_t*)0x7fff001fee23 = 0xd2;
    *(uint8_t*)0x7fff001fee22 = 0xb6;
    *(uint8_t*)0x7fff001fee21 = 0x7;
    *(uint64_t*)0x7fff001fee20 = v3642;

    // 0x142a9e4e9: mov qword ptr [r8 + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3681;

    // 0x142a9e576: mov qword ptr [r8 + rdx], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3681;

    // 0x142a9e60a: add eax, r8d
    *(bytes<0>*)<sym> = t180;

    // 0x142a9e611: add edx, eax
    *(bytes<0>*)<sym> = t181;

    // 0x142a9e613: add r8d, ebx
    *(bytes<0>*)<sym> = t182;

    // 0x142a9e616: sub r8d, eax
    *(bytes<0>*)<sym> = t183;

    // 0x142a9e620: sub eax, edx
    *(bytes<0>*)<sym> = t184;

    // 0x142a9e622: add eax, 0x6a64bb1
    *(bytes<0>*)<sym> = t185;

    // 0x142a9e63b: add r10d, 0xc5a1402a
    *(bytes<0>*)<sym> = t186;

    // 0x142a9e6be: mov qword ptr [rsp + 0x30], rdx
    *(uint64_t*)0x7fff001fed28 = v4109;

    // 0x142a9e77c: mov qword ptr [rsp + 0x28], rbx
    *(uint64_t*)0x7fff001fed20 = v4461;

    // 0x142a9e7cb: mov qword ptr [rsp + 0xa8], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x142a9e7ee: mov qword ptr [rsp + 0x108], rax
    *(uint8_t*)0x7fff001fee07 = 0xa7;
    *(uint8_t*)0x7fff001fee06 = 0x44;
    *(uint8_t*)0x7fff001fee05 = 0xcc;
    *(uint8_t*)0x7fff001fee04 = 0x6a;
    *(uint8_t*)0x7fff001fee03 = 0x87;
    *(uint8_t*)0x7fff001fee02 = 0x6;
    *(uint8_t*)0x7fff001fee01 = 0xde;
    *(uint64_t*)0x7fff001fee00 = v4606;

    // 0x142a9e818: mov dword ptr [rsp + 0x70], eax
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x142a9e84b: mov dword ptr [rcx + rdi], r10d
    *(uint8_t*)0x7fff001ff023 = t187;
    *(uint8_t*)0x7fff001ff022 = t188;
    *(uint8_t*)0x7fff001ff021 = t189;
    *(uint8_t*)0x7fff001ff020 = t190;
    *(uint32_t*)0x7fff001ff020 = v4113;

    // 0x142a9e86b: mov dword ptr [rsp + 0x68], eax
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x142a9e8b6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x22a7233ebcf745dd;

    // 0x142a9e8bd: mov dword ptr [rsp + 0x60], r8d
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x142a9e8ec: mov qword ptr [rsp + 0x38], rax
    *(uint64_t*)0x7fff001fed30 = v4907;

    // 0x142a9e92d: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4993;

    // 0x142a9e956: mov qword ptr [rsp + 0xe0], rax
    *(uint8_t*)0x7fff001feddf = 0xbb;
    *(uint8_t*)0x7fff001fedde = 0x38;
    *(uint8_t*)0x7fff001feddd = 0x26;
    *(uint8_t*)0x7fff001feddc = 0xe9;
    *(uint8_t*)0x7fff001feddb = 0xa;
    *(uint8_t*)0x7fff001fedda = 0x7b;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5041;

    // 0x142a9e9a4: mov qword ptr [rsp + 0xd8], rax
    *(uint8_t*)0x7fff001fedd7 = 0xe4;
    *(uint8_t*)0x7fff001fedd6 = 0x2e;
    *(uint8_t*)0x7fff001fedd5 = 0xbe;
    *(uint8_t*)0x7fff001fedd4 = 0x3d;
    *(uint8_t*)0x7fff001fedd3 = 0x58;
    *(uint8_t*)0x7fff001fedd2 = 0x2e;
    *(uint8_t*)0x7fff001fedd1 = 0x85;
    *(uint64_t*)0x7fff001fedd0 = v5135;

    // 0x142a9e9ec: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fedcf = 0xb9;
    *(uint8_t*)0x7fff001fedce = 0xf4;
    *(uint8_t*)0x7fff001fedcd = 0xc;
    *(uint8_t*)0x7fff001fedcc = 0x98;
    *(uint8_t*)0x7fff001fedcb = 0x8f;
    *(uint8_t*)0x7fff001fedca = 0x7e;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v5215;

    // 0x142a9ea2a: mov qword ptr [rsp + 0x98], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5286;

    // 0x142a9ea3c: mov qword ptr [rsp + 0x100], r10
    *(uint8_t*)0x7fff001fedff = 0xd9;
    *(uint8_t*)0x7fff001fedfe = 0x4c;
    *(uint8_t*)0x7fff001fedfd = 0x3a;
    *(uint8_t*)0x7fff001fedfc = 0x83;
    *(uint8_t*)0x7fff001fedfb = 0x5b;
    *(uint8_t*)0x7fff001fedfa = 0x91;
    *(uint8_t*)0x7fff001fedf9 = 0x55;
    *(uint64_t*)0x7fff001fedf8 = v5315;

    // 0x142a9eac0: mov byte ptr [rsp + 7], al
    *(uint8_t*)0x7fff001fecff = 0xba;

    // 0x142a9eacd: mov qword ptr [rsp + 0xa0], rsi
    *(uint8_t*)0x7fff001fed9f = 0x78;
    *(uint8_t*)0x7fff001fed9e = 0xea;
    *(uint8_t*)0x7fff001fed9d = 0x37;
    *(uint8_t*)0x7fff001fed9c = 0xa9;
    *(uint8_t*)0x7fff001fed9b = 0x46;
    *(uint8_t*)0x7fff001fed9a = 0x38;
    *(uint8_t*)0x7fff001fed99 = 0x15;
    *(uint64_t*)0x7fff001fed98 = v2842;

    // 0x142a9eae5: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed08 = v5522;

    // 0x142a9eb01: mov qword ptr [rsp + 0xc0], rax
    *(uint8_t*)0x7fff001fedbf = 0xb2;
    *(uint8_t*)0x7fff001fedbe = 0x21;
    *(uint8_t*)0x7fff001fedbd = 0xf7;
    *(uint8_t*)0x7fff001fedbc = 0xf1;
    *(uint8_t*)0x7fff001fedbb = 0x50;
    *(uint8_t*)0x7fff001fedba = 0x8a;
    *(uint8_t*)0x7fff001fedb9 = 0xa8;
    *(uint64_t*)0x7fff001fedb8 = v5555;

    // 0x142a9eb4e: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001fedb7 = 0xca;
    *(uint8_t*)0x7fff001fedb6 = 0x90;
    *(uint8_t*)0x7fff001fedb5 = 0xdc;
    *(uint8_t*)0x7fff001fedb4 = 0x45;
    *(uint8_t*)0x7fff001fedb3 = 0xd8;
    *(uint8_t*)0x7fff001fedb2 = 0xe1;
    *(uint8_t*)0x7fff001fedb1 = 0x75;
    *(uint64_t*)0x7fff001fedb0 = v5649;

    // 0x142a9eb8e: mov qword ptr [rcx + rbp], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5711;

    // 0x142a9ebb6: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5762;

    // 0x142a9ec82: mov qword ptr [rsp + 0xf0], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6003;

    // 0x142a9ec99: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9fc28dea067c6acd;

    // 0x142a9ecde: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc57cf061cecd4427;

    // 0x142a9ecf2: mov qword ptr [rsp + 0xc8], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5858;

    // 0x142a9ed26: cmp r13, rax
    *(bytes<0>*)<sym> = 0x545e6818f5d8bbc7;

    // 0x142a9ed97: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6260;

    // 0x142a9eda9: mov qword ptr [rsp + 0xe8], rcx
    *(uint8_t*)0x7fff001fede7 = 0xf;
    *(uint8_t*)0x7fff001fede6 = 0xe2;
    *(uint8_t*)0x7fff001fede5 = 0x2a;
    *(uint8_t*)0x7fff001fede4 = 0x49;
    *(uint8_t*)0x7fff001fede3 = 0x2c;
    *(uint8_t*)0x7fff001fede2 = 0xb0;
    *(uint8_t*)0x7fff001fede1 = 0x5f;
    *(uint64_t*)0x7fff001fede0 = v6368;

    // 0x142a9edcc: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6408;

    // 0x142a9ee40: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = 0xf;
    *(uint8_t*)0x7fff001fee46 = 0xe2;
    *(uint8_t*)0x7fff001fee45 = 0x2a;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0x2c;
    *(uint8_t*)0x7fff001fee42 = 0xb0;
    *(uint8_t*)0x7fff001fee41 = 0x5f;
    *(uint64_t*)0x7fff001fee40 = v6376;

    // 0x142a9ee43: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
    *(uint64_t*)0x7fff001fee48 = v6543;

    // 0x142a9ee9c: mov qword ptr [rsp + 0x80], r11
    *(uint8_t*)0x7fff001fed7f = 0x3a;
    *(uint8_t*)0x7fff001fed7e = 0x30;
    *(uint8_t*)0x7fff001fed7d = 0xbb;
    *(uint8_t*)0x7fff001fed7c = 0x4c;
    *(uint8_t*)0x7fff001fed7b = 0x8d;
    *(uint8_t*)0x7fff001fed7a = 0x2e;
    *(uint8_t*)0x7fff001fed79 = 0xd2;
    *(uint64_t*)0x7fff001fed78 = v6626;

    // 0x142a9ef54: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0x5c;
    *(uint64_t*)0x7fff001fee70 = v6884;

    // 0x142a9ef73: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001fed8f = t198;
    *(uint8_t*)0x7fff001fed8e = t199;
    *(uint8_t*)0x7fff001fed8d = t200;
    *(uint8_t*)0x7fff001fed8c = t201;
    *(uint8_t*)0x7fff001fed8b = t202;
    *(uint8_t*)0x7fff001fed8a = t203;
    *(uint8_t*)0x7fff001fed89 = t204;
    *(uint64_t*)0x7fff001fed88 = v6923;

    // 0x142a9ef8a: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed00 = v6953;

    // 0x142a9ef99: mov dword ptr [rsp + 0x18], ecx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x142a9f014: mov qword ptr [rsp + 0x40], rdi
    *(uint8_t*)0x7fff001fed3f = 0x30;
    *(uint8_t*)0x7fff001fed3e = 0xa6;
    *(uint8_t*)0x7fff001fed3d = 0xc0;
    *(uint8_t*)0x7fff001fed3c = 0x32;
    *(uint8_t*)0x7fff001fed3b = 0xf6;
    *(uint8_t*)0x7fff001fed3a = 0x86;
    *(uint8_t*)0x7fff001fed39 = 0x3e;
    *(uint64_t*)0x7fff001fed38 = v7042;

    // 0x142a9f038: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7092;

    // 0x142a9f043: mov qword ptr [rsp + 0x78], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7150;

    // 0x142a9f04c: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7192;

    // 0x142a9f07a: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fed67 = 0x1e;
    *(uint8_t*)0x7fff001fed66 = 0xa0;
    *(uint8_t*)0x7fff001fed65 = 0x95;
    *(uint8_t*)0x7fff001fed64 = 0x46;
    *(uint8_t*)0x7fff001fed63 = 0xd6;
    *(uint8_t*)0x7fff001fed62 = 0x97;
    *(uint8_t*)0x7fff001fed61 = 0x13;
    *(uint64_t*)0x7fff001fed60 = v7258;

    // 0x142a9f0d2: mov qword ptr [rsp + 0x60], r11
    *(uint8_t*)0x7fff001fed5f = 0x65;
    *(uint8_t*)0x7fff001fed5e = 0xfa;
    *(uint8_t*)0x7fff001fed5d = 0xbe;
    *(uint8_t*)0x7fff001fed5c = 0xe8;
    *(uint8_t*)0x7fff001fed5b = 0x2d;
    *(uint8_t*)0x7fff001fed5a = 0x49;
    *(uint8_t*)0x7fff001fed59 = 0xf8;
    *(uint64_t*)0x7fff001fed58 = v7345;

    // 0x142a9f138: mov qword ptr [rsp + 0x20], rbx
    *(uint64_t*)0x7fff001fed18 = v7450;

    // 0x142a9f141: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fed37 = 0x65;
    *(uint8_t*)0x7fff001fed36 = 0xfa;
    *(uint8_t*)0x7fff001fed35 = 0xbe;
    *(uint8_t*)0x7fff001fed34 = 0xe8;
    *(uint8_t*)0x7fff001fed33 = 0x2d;
    *(uint8_t*)0x7fff001fed32 = 0x49;
    *(uint8_t*)0x7fff001fed31 = 0xf8;
    *(uint64_t*)0x7fff001fed30 = v7465;

    // 0x142a9f16b: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7526;

    // 0x142a9f1a1: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7613;

    // 0x142a9f1c4: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7662;

    // 0x142a9f1d6: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7704;

    // 0x142a9f214: mov qword ptr [rcx + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x16;
    *(uint8_t*)0x7fff001fee91 = 0x5c;
    *(uint64_t*)0x7fff001fee90 = v7759;

    // 0x142a9f242: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0xf6;
    *(uint8_t*)0x7fff001fef2e = 0x73;
    *(uint8_t*)0x7fff001fef2d = 0xdc;
    *(uint8_t*)0x7fff001fef2c = 0x4;
    *(uint8_t*)0x7fff001fef2b = 0x26;
    *(uint8_t*)0x7fff001fef2a = 0xb0;
    *(uint8_t*)0x7fff001fef29 = 0x33;
    *(uint64_t*)0x7fff001fef28 = v7822;

    // 0x142a9f265: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7879;

    // 0x142a9f2af: mov qword ptr [rbx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t205;
    *(uint8_t*)0x7fff001fef96 = t206;
    *(uint8_t*)0x7fff001fef95 = t207;
    *(uint8_t*)0x7fff001fef94 = t208;
    *(uint8_t*)0x7fff001fef93 = t209;
    *(uint8_t*)0x7fff001fef92 = t210;
    *(uint8_t*)0x7fff001fef91 = t211;
    *(uint64_t*)0x7fff001fef90 = v7943;

    // 0x142a9f2cc: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7996;

    // 0x142a9f30f: mov qword ptr [rbx + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8053;

    // 0x142a9f32b: mov qword ptr [rbx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8082;

    // 0x14046730c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x140467311;

    // 0x140467319: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x14046731d;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t212;
    *(uint8_t*)0x7fff001feff6 = t213;
    *(uint8_t*)0x7fff001feff5 = t214;
    *(uint8_t*)0x7fff001feff4 = t215;
    *(uint8_t*)0x7fff001feff3 = t216;
    *(uint8_t*)0x7fff001feff2 = t217;
    *(uint8_t*)0x7fff001feff1 = t218;
    *(uint64_t*)0x7fff001feff0 = v8333;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x16;
    *(uint8_t*)0x7fff001fefe9 = 0x5c;
    *(uint64_t*)0x7fff001fefe8 = v8309;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t219;
    *(uint8_t*)0x7fff001fefe6 = t220;
    *(uint8_t*)0x7fff001fefe5 = t221;
    *(uint8_t*)0x7fff001fefe4 = t222;
    *(uint8_t*)0x7fff001fefe3 = t223;
    *(uint8_t*)0x7fff001fefe2 = t224;
    *(uint8_t*)0x7fff001fefe1 = t225;
    *(uint64_t*)0x7fff001fefe0 = v8331;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8307;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t226;
    *(uint8_t*)0x7fff001fefd6 = t227;
    *(uint8_t*)0x7fff001fefd5 = t228;
    *(uint8_t*)0x7fff001fefd4 = t229;
    *(uint8_t*)0x7fff001fefd3 = t230;
    *(uint8_t*)0x7fff001fefd2 = t231;
    *(uint8_t*)0x7fff001fefd1 = t232;
    *(uint64_t*)0x7fff001fefd0 = v8317;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t233;
    *(uint8_t*)0x7fff001fefce = t234;
    *(uint8_t*)0x7fff001fefcd = t235;
    *(uint8_t*)0x7fff001fefcc = t236;
    *(uint8_t*)0x7fff001fefcb = t237;
    *(uint8_t*)0x7fff001fefca = t238;
    *(uint8_t*)0x7fff001fefc9 = t239;
    *(uint64_t*)0x7fff001fefc8 = v8349;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t240;
    *(uint8_t*)0x7fff001fefc6 = t241;
    *(uint8_t*)0x7fff001fefc5 = t242;
    *(uint8_t*)0x7fff001fefc4 = t243;
    *(uint8_t*)0x7fff001fefc3 = t244;
    *(uint8_t*)0x7fff001fefc2 = t245;
    *(uint8_t*)0x7fff001fefc1 = t246;
    *(uint64_t*)0x7fff001fefc0 = v8339;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t247;
    *(uint8_t*)0x7fff001fefbe = t248;
    *(uint8_t*)0x7fff001fefbd = t249;
    *(uint8_t*)0x7fff001fefbc = t250;
    *(uint8_t*)0x7fff001fefbb = t251;
    *(uint8_t*)0x7fff001fefba = t252;
    *(uint8_t*)0x7fff001fefb9 = t253;
    *(uint64_t*)0x7fff001fefb8 = v8347;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v8353;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t254;
    *(uint8_t*)0xc7ac146427047829 = t254;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t255;
    *(uint8_t*)0xc7ac146427047829 = t255;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t256;
    *(uint8_t*)0xc7ac146427047829 = t256;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t257;
    *(uint8_t*)0xc7ac146427047829 = t257;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t258;
    *(uint8_t*)0xc7ac146427047829 = t258;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t259;
    *(uint8_t*)0xc7ac146427047829 = t259;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t260;
    *(uint8_t*)0xc7ac146427047829 = t260;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t261;
    *(uint8_t*)0xc7ac146427047829 = t261;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t262;
    *(uint8_t*)0xc7ac146427047829 = t262;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t263;
    *(uint8_t*)0xc7ac146427047829 = t263;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t264;
    *(uint8_t*)0xc7ac146427047829 = t264;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t265;
    *(uint8_t*)0xc7ac146427047829 = t265;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t266;
    *(uint8_t*)0xc7ac146427047829 = t266;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t267;
    *(uint8_t*)0xc7ac146427047829 = t267;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t268;
    *(uint8_t*)0xc7ac146427047829 = t268;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t269;
    *(uint8_t*)0xc7ac146427047829 = t269;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t270;
    *(uint8_t*)0xc7ac146427047829 = t270;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t271;
    *(uint8_t*)0xc7ac146427047829 = t271;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t272;
    *(uint8_t*)0xc7ac146427047829 = t272;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t273;
    *(uint8_t*)0xc7ac146427047829 = t273;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t274;
    *(uint8_t*)0xc7ac146427047829 = t274;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t275;
    *(uint8_t*)0xc7ac146427047829 = t275;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t276;
    *(uint8_t*)0xc7ac146427047829 = t276;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t277;
    *(uint8_t*)0xc7ac146427047829 = t277;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t278;
    *(uint8_t*)0xc7ac146427047829 = t278;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t279;
    *(uint8_t*)0xc7ac146427047829 = t279;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t280;
    *(uint8_t*)0xc7ac146427047829 = t280;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t281;
    *(uint8_t*)0xc7ac146427047829 = t281;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t282;
    *(uint8_t*)0xc7ac146427047829 = t282;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t283;
    *(uint8_t*)0xc7ac146427047829 = t283;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t284;
    *(uint8_t*)0xc7ac146427047829 = t284;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t285;
    *(uint8_t*)0xc7ac146427047829 = t285;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t286;
    *(uint8_t*)0xc7ac146427047829 = t286;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t287;
    *(uint8_t*)0xc7ac146427047829 = t287;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t288;
    *(uint8_t*)0xc7ac146427047829 = t288;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t289;
    *(uint8_t*)0xc7ac146427047829 = t289;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t290;
    *(uint8_t*)0xc7ac146427047829 = t290;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t291;
    *(uint8_t*)0xc7ac146427047829 = t291;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t292;
    *(uint8_t*)0xc7ac146427047829 = t292;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t293;
    *(uint8_t*)0xc7ac146427047829 = t293;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t294;
    *(uint8_t*)0xc7ac146427047829 = t294;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t295;
    *(uint8_t*)0xc7ac146427047829 = t295;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t296;
    *(uint8_t*)0xc7ac146427047829 = t296;
```
