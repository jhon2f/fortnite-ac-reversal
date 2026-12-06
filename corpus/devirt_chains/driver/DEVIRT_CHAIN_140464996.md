# Devirtualized pseudocode — chain driver_140464996

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140464996` |
| seed | `0xc2e2a34973ad5aa5` |
| insns_emulated | `3778` |
| expected_insns | `1051` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c8b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1050 |
| raw mem_writes | 6500 |
| stmts after lifting | 2416 |
| constant-only writes before fold | 1612 |
| constant-only writes after fold  | 1612 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 914 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c8d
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
    t8 = zext<?>(v4089)
    t9 = zext<?>(v4098)
   t10 = zext<?>(v4113)
   t11 = zext<?>(v4116)
   t12 = -(v6399)
   t13 = (v6542 + v6399)
   t14 = (v6589 - v6591)
   t15 = (v6593 - v6582)
   t16 = (v6611 + v6609)
   t17 = (v6673 - v6669)
   t18 = (v6761 - v6757)
   t19 = (v6906 - v6591)
   t20 = (v6908 - v6629)
   t21 = (v6924 + v6916)
   t22 = (v7008 - v7001)
   t23 = (v7018 + v7010)
   t24 = (v7020 - v7077)
   t25 = (v7157 - v7153)
   t26 = (v7377 - v7282)
   t27 = (v7379 + v7292)
   t28 = (v7387 - v7468)
   t29 = (v7578 - v7523)
   t30 = (v7754 + v7738)
   t31 = (v7910 - v7903)
   t32 = (v7920 + v7912)
   t33 = (v7938 + v7932)
   t34 = (v8509 * v8507)
   t35 = (v8515 >> 0x20)
   t36 = (v8524 >> 0x3c)
   t37 = (v8517 >> (zext<64>(extract<7:0>(v8526)) & 0x3f))
   t38 = (v8533 ^ v8511)
   t39 = (v8540 * v8507)
   t40 = (v8547 ^ v8501)
   t41 = (v8558 * v8551)
   t42 = (v8564 ^ v8560)
   t43 = (v8566 * v8499)
   t44 = (v8577 * v8551)
   t45 = -(v8579)
   t46 = (v8595 * v8551)
   t47 = -(v8597)
   t48 = (v8613 * v8551)
   t49 = (v8619 ^ v8501)
   t50 = (v8621 ^ v8615)
   t51 = (v8503 * v8551)
   t52 = (v8655 - v8651)
   t53 = extract<63:56>(v2048)
   t54 = extract<55:48>(v2048)
   t55 = extract<47:40>(v2048)
   t56 = extract<39:32>(v2048)
   t57 = extract<31:24>(v2048)
   t58 = extract<23:16>(v2048)
   t59 = extract<15:8>(v2048)
   t60 = extract<63:56>(v2050)
   t61 = extract<55:48>(v2050)
   t62 = extract<47:40>(v2050)
   t63 = extract<39:32>(v2050)
   t64 = extract<31:24>(v2050)
   t65 = extract<23:16>(v2050)
   t66 = extract<15:8>(v2050)
   t67 = extract<63:56>(v2054)
   t68 = extract<55:48>(v2054)
   t69 = extract<47:40>(v2054)
   t70 = extract<39:32>(v2054)
   t71 = extract<31:24>(v2054)
   t72 = extract<23:16>(v2054)
   t73 = extract<15:8>(v2054)
   t74 = extract<63:56>(v2058)
   t75 = extract<55:48>(v2058)
   t76 = extract<47:40>(v2058)
   t77 = extract<39:32>(v2058)
   t78 = extract<31:24>(v2058)
   t79 = extract<23:16>(v2058)
   t80 = extract<15:8>(v2058)
   t81 = extract<63:56>(v2056)
   t82 = extract<55:48>(v2056)
   t83 = extract<47:40>(v2056)
   t84 = extract<39:32>(v2056)
   t85 = extract<31:24>(v2056)
   t86 = extract<23:16>(v2056)
   t87 = extract<15:8>(v2056)
   t88 = extract<63:56>(v2051)
   t89 = extract<55:48>(v2051)
   t90 = extract<47:40>(v2051)
   t91 = extract<39:32>(v2051)
   t92 = extract<31:24>(v2051)
   t93 = extract<23:16>(v2051)
   t94 = extract<15:8>(v2051)
   t95 = extract<63:56>(v2053)
   t96 = extract<55:48>(v2053)
   t97 = extract<47:40>(v2053)
   t98 = extract<39:32>(v2053)
   t99 = extract<31:24>(v2053)
  t100 = extract<23:16>(v2053)
  t101 = extract<15:8>(v2053)
  t102 = extract<63:56>(v2055)
  t103 = extract<55:48>(v2055)
  t104 = extract<47:40>(v2055)
  t105 = extract<39:32>(v2055)
  t106 = extract<31:24>(v2055)
  t107 = extract<23:16>(v2055)
  t108 = extract<15:8>(v2055)
  t109 = extract<63:56>(v2057)
  t110 = extract<55:48>(v2057)
  t111 = extract<47:40>(v2057)
  t112 = extract<39:32>(v2057)
  t113 = extract<31:24>(v2057)
  t114 = extract<23:16>(v2057)
  t115 = extract<15:8>(v2057)
  t116 = extract<63:56>(v2403)
  t117 = extract<55:48>(v2403)
  t118 = extract<47:40>(v2403)
  t119 = extract<39:32>(v2403)
  t120 = extract<31:24>(v2403)
  t121 = extract<23:16>(v2403)
  t122 = extract<15:8>(v2403)
  t123 = extract<63:56>(v2059)
  t124 = extract<55:48>(v2059)
  t125 = extract<47:40>(v2059)
  t126 = extract<39:32>(v2059)
  t127 = extract<31:24>(v2059)
  t128 = extract<23:16>(v2059)
  t129 = extract<15:8>(v2059)
  t130 = extract<63:56>(v2049)
  t131 = extract<55:48>(v2049)
  t132 = extract<47:40>(v2049)
  t133 = extract<39:32>(v2049)
  t134 = extract<31:24>(v2049)
  t135 = extract<23:16>(v2049)
  t136 = extract<15:8>(v2049)
  t137 = extract<63:56>(v2803)
  t138 = extract<55:48>(v2803)
  t139 = extract<47:40>(v2803)
  t140 = extract<39:32>(v2803)
  t141 = extract<31:24>(v2803)
  t142 = extract<23:16>(v2803)
  t143 = extract<15:8>(v2803)
  t144 = extract<63:56>(v2816)
  t145 = extract<55:48>(v2816)
  t146 = extract<47:40>(v2816)
  t147 = extract<39:32>(v2816)
  t148 = extract<31:24>(v2816)
  t149 = extract<23:16>(v2816)
  t150 = extract<15:8>(v2816)
  t151 = extract<63:56>(v2829)
  t152 = extract<55:48>(v2829)
  t153 = extract<47:40>(v2829)
  t154 = extract<39:32>(v2829)
  t155 = extract<31:24>(v2829)
  t156 = extract<23:16>(v2829)
  t157 = extract<15:8>(v2829)
  t158 = extract<63:56>(v3106)
  t159 = extract<55:48>(v3106)
  t160 = extract<47:40>(v3106)
  t161 = extract<39:32>(v3106)
  t162 = extract<31:24>(v3106)
  t163 = extract<23:16>(v3106)
  t164 = extract<15:8>(v3106)
  t165 = extract<63:56>(v3123)
  t166 = extract<55:48>(v3123)
  t167 = extract<47:40>(v3123)
  t168 = extract<39:32>(v3123)
  t169 = extract<31:24>(v3123)
  t170 = extract<23:16>(v3123)
  t171 = extract<15:8>(v3123)
  t172 = extract<63:56>(v3136)
  t173 = extract<55:48>(v3136)
  t174 = extract<47:40>(v3136)
  t175 = extract<39:32>(v3136)
  t176 = extract<31:24>(v3136)
  t177 = extract<23:16>(v3136)
  t178 = extract<15:8>(v3136)
  t179 = extract<31:0>(v2059)
  t180 = extract<63:56>(v3121)
  t181 = extract<55:48>(v3121)
  t182 = extract<47:40>(v3121)
  t183 = extract<39:32>(v3121)
  t184 = extract<31:24>(v3121)
  t185 = extract<23:16>(v3121)
  t186 = extract<15:8>(v3121)
  t187 = (v3149 + 0xcad7c462)
  t188 = (0x6f86fb74 + v4018)
  t189 = (0xcad7c462 + extract<31:0>(v3123))
  t190 = (v4040 - v4018)
  t191 = (0xde2720ff - v4031)
  t192 = (v4067 + 0x6a64bb1)
  t193 = (v4049 - v4076)
  t194 = (v4076 + v4031)
  t195 = extract<31:0>((v4107 + v4099))
  t196 = (v4113 + 0xc5a1402a)
  t197 = extract<31:24>(v4116)
  t198 = extract<23:16>(v4116)
  t199 = extract<15:8>(v4116)
  t200 = extract<7:0>(v4116)
  t201 = extract<63:56>(v6546)
  t202 = extract<55:48>(v6546)
  t203 = extract<47:40>(v6546)
  t204 = extract<39:32>(v6546)
  t205 = extract<31:24>(v6546)
  t206 = extract<23:16>(v6546)
  t207 = extract<15:8>(v6546)
  t208 = extract<63:56>(v6926)
  t209 = extract<55:48>(v6926)
  t210 = extract<47:40>(v6926)
  t211 = extract<39:32>(v6926)
  t212 = extract<31:24>(v6926)
  t213 = extract<23:16>(v6926)
  t214 = extract<15:8>(v6926)
  t215 = extract<63:56>(v7762)
  t216 = extract<55:48>(v7762)
  t217 = extract<47:40>(v7762)
  t218 = extract<39:32>(v7762)
  t219 = extract<31:24>(v7762)
  t220 = extract<23:16>(v7762)
  t221 = extract<15:8>(v7762)
  t222 = extract<63:56>(v7946)
  t223 = extract<55:48>(v7946)
  t224 = extract<47:40>(v7946)
  t225 = extract<39:32>(v7946)
  t226 = extract<31:24>(v7946)
  t227 = extract<23:16>(v7946)
  t228 = extract<15:8>(v7946)
  t229 = extract<63:56>(v8336)
  t230 = extract<55:48>(v8336)
  t231 = extract<47:40>(v8336)
  t232 = extract<39:32>(v8336)
  t233 = extract<31:24>(v8336)
  t234 = extract<23:16>(v8336)
  t235 = extract<15:8>(v8336)
  t236 = extract<63:56>(v8312)
  t237 = extract<55:48>(v8312)
  t238 = extract<47:40>(v8312)
  t239 = extract<39:32>(v8312)
  t240 = extract<31:24>(v8312)
  t241 = extract<23:16>(v8312)
  t242 = extract<15:8>(v8312)
  t243 = extract<63:56>(v8334)
  t244 = extract<55:48>(v8334)
  t245 = extract<47:40>(v8334)
  t246 = extract<39:32>(v8334)
  t247 = extract<31:24>(v8334)
  t248 = extract<23:16>(v8334)
  t249 = extract<15:8>(v8334)
  t250 = extract<63:56>(v8320)
  t251 = extract<55:48>(v8320)
  t252 = extract<47:40>(v8320)
  t253 = extract<39:32>(v8320)
  t254 = extract<31:24>(v8320)
  t255 = extract<23:16>(v8320)
  t256 = extract<15:8>(v8320)
  t257 = extract<63:56>(v8352)
  t258 = extract<55:48>(v8352)
  t259 = extract<47:40>(v8352)
  t260 = extract<39:32>(v8352)
  t261 = extract<31:24>(v8352)
  t262 = extract<23:16>(v8352)
  t263 = extract<15:8>(v8352)
  t264 = extract<63:56>(v8342)
  t265 = extract<55:48>(v8342)
  t266 = extract<47:40>(v8342)
  t267 = extract<39:32>(v8342)
  t268 = extract<31:24>(v8342)
  t269 = extract<23:16>(v8342)
  t270 = extract<15:8>(v8342)
  t271 = extract<63:56>(v8350)
  t272 = extract<55:48>(v8350)
  t273 = extract<47:40>(v8350)
  t274 = extract<39:32>(v8350)
  t275 = extract<31:24>(v8350)
  t276 = extract<23:16>(v8350)
  t277 = extract<15:8>(v8350)
  t278 = extract<7:0>(v8657)
  t279 = (0x2 * extract<7:0>(v8657))
  t280 = (0x3 * extract<7:0>(v8657))
  t281 = (0x4 * extract<7:0>(v8657))
  t282 = (0x5 * extract<7:0>(v8657))
  t283 = (0x6 * extract<7:0>(v8657))
  t284 = (0x7 * extract<7:0>(v8657))
  t285 = (0x8 * extract<7:0>(v8657))
  t286 = (0x9 * extract<7:0>(v8657))
  t287 = (0xa * extract<7:0>(v8657))
  t288 = (0xb * extract<7:0>(v8657))
  t289 = (0xc * extract<7:0>(v8657))
  t290 = (0xd * extract<7:0>(v8657))
  t291 = (0xe * extract<7:0>(v8657))
  t292 = (0xf * extract<7:0>(v8657))
  t293 = (0x10 * extract<7:0>(v8657))
  t294 = (0x11 * extract<7:0>(v8657))
  t295 = (0x12 * extract<7:0>(v8657))
  t296 = (0x13 * extract<7:0>(v8657))
  t297 = (0x14 * extract<7:0>(v8657))
  t298 = (0x15 * extract<7:0>(v8657))
  t299 = (0x16 * extract<7:0>(v8657))
  t300 = (0x17 * extract<7:0>(v8657))
  t301 = (0x18 * extract<7:0>(v8657))
  t302 = (0x19 * extract<7:0>(v8657))
  t303 = (0x1a * extract<7:0>(v8657))
  t304 = (0x1b * extract<7:0>(v8657))
  t305 = (0x1c * extract<7:0>(v8657))
  t306 = (0x1d * extract<7:0>(v8657))
  t307 = (0x1e * extract<7:0>(v8657))
  t308 = (0x1f * extract<7:0>(v8657))
  t309 = (0x20 * extract<7:0>(v8657))
  t310 = (0x21 * extract<7:0>(v8657))
  t311 = (0x22 * extract<7:0>(v8657))
  t312 = (0x23 * extract<7:0>(v8657))
  t313 = (0x24 * extract<7:0>(v8657))
  t314 = (0x25 * extract<7:0>(v8657))
  t315 = (0x26 * extract<7:0>(v8657))
  t316 = (0x27 * extract<7:0>(v8657))
  t317 = (0x28 * extract<7:0>(v8657))
  t318 = (0x29 * extract<7:0>(v8657))
  t319 = (0x2a * extract<7:0>(v8657))
  t320 = (0x2b * extract<7:0>(v8657))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411bbff5: mov rax, qword ptr [r12]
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

    // 0x142a9e259: imul rax, r15
    rax = v2993;

    // 0x142a9e270: mov r8, rdi
    r8 = v3022;

    // 0x142a9e293: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a9e2a6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142a9e2ae: imul rdi, r8
    rdi = v3053;

    // 0x142a9e2b2: mov rbp, r8
    rbp = v3024;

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

    // 0x142a9e361: imul r10, r15
    r10 = v3234;

    // 0x142a9e38b: imul r11, rbp
    r11 = v3273;

    // 0x142a9e3ca: imul rdx, r9
    rdx = v3350;

    // 0x142a9e3ee: imul r8, r15
    r8 = v3389;

    // 0x142a9e418: imul r10, rbp
    r10 = v3428;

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

    // 0x142a9e4b0: imul r8, r15
    r8 = v3610;

    // 0x142a9e4b4: mov r10, r11
    r10 = v3583;

    // 0x142a9e4d8: imul r10, rbp
    r10 = v3632;

    // 0x142a9e517: imul rdx, r9
    rdx = v3730;

    // 0x142a9e53b: imul r10, r15
    r10 = v3769;

    // 0x142a9e565: imul r11, rbp
    r11 = v3808;

    // 0x142a9e5a4: imul rdi, r9
    rdi = v3885;

    // 0x142a9e5c8: imul r8, r15
    r8 = v3924;

    // 0x142a9e5f2: imul r10, rbp
    r10 = v3963;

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

    // 0x142a9e627: imul eax, r15d
    rax = t7;

    // 0x142a9e62b: sub r8d, eax
    r8 = t8;

    // 0x142a9e62e: add eax, edx
    rax = t9;

    // 0x142a9e630: imul r8d, ebp
    r8 = t8;

    // 0x142a9e634: mov rdx, rbp
    rdx = v3096;

    // 0x142a9e637: lea r10d, [r8 + rax]
    r10 = t10;

    // 0x142a9e63b: add r10d, 0xc5a1402a
    r10 = t11;

    // 0x142a9e66c: imul rbp, r9
    rbp = v4153;

    // 0x142a9e690: imul r8, r15
    r8 = v4192;

    // 0x142a9e6ba: imul r11, rdx
    r11 = v4231;

    // 0x142a9e6f0: imul rax, r9
    rax = v4306;

    // 0x142a9e714: imul r8, r15
    r8 = v4345;

    // 0x142a9e74d: mov rbx, rcx
    rbx = v4410;

    // 0x142a9e750: imul r11, rdx
    r11 = v4384;

    // 0x142a9e75e: mov r8, r14
    r8 = v3119;

    // 0x142a9e761: xor r8, rax
    r8 = v4424;

    // 0x142a9e768: mov rcx, r8
    rcx = v4435;

    // 0x142a9e76f: mov rdx, r8
    rdx = v4435;

    // 0x142a9e792: mov r11, r14
    r11 = v3119;

    // 0x142a9e795: xor r11, rax
    r11 = v4494;

    // 0x142a9e79c: mov rcx, r11
    rcx = v4505;

    // 0x142a9e7a3: mov r8, r11
    r8 = v4505;

    // 0x142a9e7ba: mov rbx, r14
    rbx = v3119;

    // 0x142a9e7bd: xor rbx, r11
    rbx = v4541;

    // 0x142a9e7c4: mov rcx, rbx
    rcx = v4552;

    // 0x142a9e7d3: mov r12, rbx
    r12 = v4552;

    // 0x142a9e7e8: mov rax, rdx
    rax = v4490;

    // 0x142a9e826: mov r12, r14
    r12 = v3119;

    // 0x142a9e829: xor r12, rbx
    r12 = v4669;

    // 0x142a9e830: mov rcx, r12
    rcx = v4680;

    // 0x142a9e837: mov r13, r12
    r13 = v4680;

    // 0x142a9e83e: shr r13, cl
    r13 = v4695;

    // 0x142a9e882: mov r11, r14
    r11 = v3119;

    // 0x142a9e885: xor r11, r10
    r11 = v4777;

    // 0x142a9e88c: mov rcx, r11
    rcx = v4788;

    // 0x142a9e893: mov rbx, r11
    rbx = v4788;

    // 0x142a9e8cf: mov r11, r14
    r11 = v3119;

    // 0x142a9e8d2: xor r11, r8
    r11 = v4870;

    // 0x142a9e8d9: mov rcx, r11
    rcx = v4881;

    // 0x142a9e8e0: mov rbx, r11
    rbx = v4881;

    // 0x142a9e902: mov r11, r14
    r11 = v3119;

    // 0x142a9e905: xor r11, rdi
    r11 = v4939;

    // 0x142a9e90c: mov rcx, r11
    rcx = v4950;

    // 0x142a9e913: mov r8, r11
    r8 = v4950;

    // 0x142a9e93c: sub rdi, rdx
    rdi = v5014;

    // 0x142a9e93f: imul rdi, rax
    rdi = v5016;

    // 0x142a9e96c: mov r12, r14
    r12 = v3119;

    // 0x142a9e96f: xor r12, rbx
    r12 = v5064;

    // 0x142a9e976: mov rcx, r12
    rcx = v5075;

    // 0x142a9e97d: mov r13, r12
    r13 = v5075;

    // 0x142a9e9ba: mov rax, r14
    rax = v3119;

    // 0x142a9e9bd: xor rax, r12
    rax = v5158;

    // 0x142a9e9c4: mov rcx, rax
    rcx = v5169;

    // 0x142a9e9cb: mov r13, rax
    r13 = v5169;

    // 0x142a9e9d2: shr r13, cl
    r13 = v5184;

    // 0x142a9e9ff: mov rbx, rax
    rbx = v5240;

    // 0x142a9ea0c: mov r9, r14
    r9 = v3119;

    // 0x142a9ea0f: xor r9, rax
    r9 = v5249;

    // 0x142a9ea16: mov rcx, r9
    rcx = v5260;

    // 0x142a9ea1d: mov r10, r9
    r10 = v5260;

    // 0x142a9ea44: add rdi, rdx
    rdi = v5024;

    // 0x142a9ea47: mov rcx, r10
    rcx = v5318;

    // 0x142a9ea5e: add r10, rdi
    r10 = v5336;

    // 0x142a9ea6b: mov rdi, r14
    rdi = v3119;

    // 0x142a9ea6e: xor rdi, rax
    rdi = v5376;

    // 0x142a9ea75: mov rcx, rdi
    rcx = v5387;

    // 0x142a9ea7c: mov r8, rdi
    r8 = v5387;

    // 0x142a9ea93: mov r11, r14
    r11 = v3119;

    // 0x142a9ea96: mov rdx, r14
    rdx = v3119;

    // 0x142a9ea99: xor r11, rdi
    r11 = v5423;

    // 0x142a9eaa0: mov rcx, r11
    rcx = v5436;

    // 0x142a9eaa7: mov r9, r11
    r9 = v5436;

    // 0x142a9eaca: mov r14, rsi
    r14 = v2842;

    // 0x142a9eaea: imul rbx, rax
    rbx = v5517;

    // 0x142a9eb17: mov r8, rdx
    r8 = v5427;

    // 0x142a9eb1a: xor r8, rsi
    r8 = v5578;

    // 0x142a9eb21: mov rcx, r8
    rcx = v5589;

    // 0x142a9eb28: mov r12, r8
    r12 = v5589;

    // 0x142a9eb2f: shr r12, cl
    r12 = v5604;

    // 0x142a9eb64: mov r12, rdx
    r12 = v5427;

    // 0x142a9eb67: xor r12, r15
    r12 = v5672;

    // 0x142a9eb6e: mov rcx, r12
    rcx = v5683;

    // 0x142a9eb75: mov r13, r12
    r13 = v5683;

    // 0x142a9eb89: mov rax, qword ptr [rsp + 0x28]
    rax = v4464;

    // 0x142a9ebc5: mov r15, rdx
    r15 = v5427;

    // 0x142a9ebc8: xor r15, rsi
    r15 = v5783;

    // 0x142a9ebcf: mov rcx, r15
    rcx = v5794;

    // 0x142a9ebd6: mov r11, r15
    r11 = v5794;

    // 0x142a9ebfa: mov r12, rdx
    r12 = v5427;

    // 0x142a9ebfd: mov rsi, rdx
    rsi = v5427;

    // 0x142a9ec00: xor r12, r15
    r12 = v5857;

    // 0x142a9ec07: mov rcx, r12
    rcx = v5870;

    // 0x142a9ec0e: mov r9, r12
    r9 = v5870;

    // 0x142a9ec36: mov r15, rdx
    r15 = v5427;

    // 0x142a9ec39: xor r15, r11
    r15 = v5920;

    // 0x142a9ec40: mov rcx, r15
    rcx = v5931;

    // 0x142a9ec47: mov r13, r15
    r13 = v5931;

    // 0x142a9ec5c: mov rdx, qword ptr [rsp + 0x30]
    rdx = v4111;

    // 0x142a9ec66: lea r11, [rbx + rdi]
    r11 = v5538;

    // 0x142a9ec7e: imul r12, r14
    r12 = v5998;

    // 0x142a9ecaa: mov rax, rsi
    rax = v5861;

    // 0x142a9ecad: xor rax, r15
    rax = v6049;

    // 0x142a9ecb4: mov rcx, rax
    rcx = v6060;

    // 0x142a9ecbb: mov r13, rax
    r13 = v6060;

    // 0x142a9ecef: mov rax, rsi
    rax = v5861;

    // 0x142a9ecfa: xor rax, rdx
    rax = v6133;

    // 0x142a9ed01: mov rcx, rax
    rcx = v6155;

    // 0x142a9ed08: mov r13, rax
    r13 = v6155;

    // 0x142a9ed34: mov r13, rax
    r13 = v6216;

    // 0x142a9ed41: xor rsi, rax
    rsi = v6225;

    // 0x142a9ed48: mov rcx, rsi
    rcx = v6234;

    // 0x142a9ed4f: mov r15, rsi
    r15 = v6234;

    // 0x142a9ed6c: sub r15, rdi
    r15 = v6296;

    // 0x142a9eda3: add rcx, rax
    rcx = v6348;

    // 0x142a9eda6: mov rdi, rcx
    rdi = v6371;

    // 0x142a9edb9: mov rdx, qword ptr [rsp + 0x78]
    rdx = v2803;

    // 0x142a9edbe: mov rsi, qword ptr [rsp + 0x18]
    rsi = v3154;

    // 0x142a9edc3: sub rsi, rdx
    rsi = t12;

    // 0x142a9edc6: or r13, r14
    r13 = v6006;

    // 0x142a9edc9: mov r9, r13
    r9 = v6411;

    // 0x142a9ede4: mov r8, qword ptr [rsp + 0x48]
    r8 = v4996;

    // 0x142a9edf2: mov r10, qword ptr [rsp + 0xd8]
    r10 = v5138;

    // 0x142a9ee02: mov rcx, qword ptr [rsp + 8]
    rcx = v2934;

    // 0x142a9ee21: mov r13, qword ptr [rsp + 0x10]
    r13 = v5525;

    // 0x142a9ee31: imul rax, rsi
    rax = v6403;

    // 0x142a9ee35: add rax, rdx
    rax = t13;

    // 0x142a9ee38: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2673;

    // 0x142a9ee51: mov rbp, qword ptr [rsp + 0xa0]
    rbp = v2842;

    // 0x142a9ee5c: mov rcx, qword ptr [rsp + 0x80]
    rcx = v2816;

    // 0x142a9ee64: mov r14, qword ptr [rsp + 0x50]
    r14 = v3061;

    // 0x142a9ee69: sub rcx, r14
    rcx = t14;

    // 0x142a9ee6c: sub rcx, rax
    rcx = t15;

    // 0x142a9ee6f: mov rdx, rcx
    rdx = v6601;

    // 0x142a9ee7c: add rcx, rdx
    rcx = t16;

    // 0x142a9ee7f: mov rdx, qword ptr [rsp + 0x38]
    rdx = v4910;

    // 0x142a9ee95: lea r9, [rax + rdx]
    r9 = v6582;

    // 0x142a9ee99: mov rdi, r11
    rdi = v6629;

    // 0x142a9eeb4: imul rsi, r8
    rsi = v6661;

    // 0x142a9eeb8: sub rcx, rdx
    rcx = v6613;

    // 0x142a9eebb: sub rcx, rsi
    rcx = t17;

    // 0x142a9eebe: mov rdi, rcx
    rdi = v6681;

    // 0x142a9eec1: mov r12, qword ptr [rsp + 0x98]
    r12 = v5289;

    // 0x142a9eee0: sub r10, rdi
    r10 = v6714;

    // 0x142a9ef00: imul r8, r13
    r8 = v6732;

    // 0x142a9ef04: sub rcx, rdi
    rcx = v6681;

    // 0x142a9ef07: sub rcx, r8
    rcx = t18;

    // 0x142a9ef0a: mov rbx, qword ptr [rsp + 0x28]
    rbx = v5765;

    // 0x142a9ef16: sub r10, rdi
    r10 = v6783;

    // 0x142a9ef1c: sub r10, rcx
    r10 = v6799;

    // 0x142a9ef2f: add rax, rdx
    rax = v6825;

    // 0x142a9ef35: add rax, rdi
    rax = v6841;

    // 0x142a9ef3b: add rax, rcx
    rax = v6857;

    // 0x142a9ef4b: imul r9, qword ptr [rsp + 0x30]
    r9 = v6817;

    // 0x142a9ef58: mov rax, qword ptr [rsp + 0x90]
    rax = v2829;

    // 0x142a9ef60: sub rax, r14
    rax = t19;

    // 0x142a9ef63: sub rax, r11
    rax = t20;

    // 0x142a9ef70: add rcx, rax
    rcx = t21;

    // 0x142a9ef85: or rcx, qword ptr [rsp + 8]
    rcx = v2934;

    // 0x142a9efa7: mov rsi, rbp
    rsi = v6580;

    // 0x142a9efad: mov rax, qword ptr [rsp + 0x88]
    rax = v3106;

    // 0x142a9efb5: sub rax, rdi
    rax = t22;

    // 0x142a9efc2: add r10, rax
    r10 = t23;

    // 0x142a9efc5: mov rdx, qword ptr [rsp + 0x38]
    rdx = v4910;

    // 0x142a9efca: mov rax, rdx
    rax = v7028;

    // 0x142a9efde: add rdi, rax
    rdi = v7001;

    // 0x142a9eff1: mov r8, qword ptr [rsp + 0x48]
    r8 = v4996;

    // 0x142a9eff6: imul rbp, r8
    rbp = v7063;

    // 0x142a9effa: add rax, rbp
    rax = v7073;

    // 0x142a9effd: sub r10, rax
    r10 = t24;

    // 0x142a9f000: mov rcx, r10
    rcx = v7085;

    // 0x142a9f01f: sub rax, rcx
    rax = v7127;

    // 0x142a9f02f: imul r9, qword ptr [rsp + 0x10]
    r9 = v7145;

    // 0x142a9f035: sub r10, rcx
    r10 = v7085;

    // 0x142a9f040: sub r10, r9
    r10 = t25;

    // 0x142a9f064: sub rax, rcx
    rax = v7227;

    // 0x142a9f06a: sub rax, r10
    rax = v7243;

    // 0x142a9f07f: mov r9, qword ptr [rsp + 0xc8]
    r9 = v5861;

    // 0x142a9f087: mov rdi, qword ptr [rsp + 0x110]
    rdi = v3490;

    // 0x142a9f09f: mov rcx, rdx
    rcx = v7028;

    // 0x142a9f0a2: mov rax, rdx
    rax = v7028;

    // 0x142a9f0a9: mov rbx, qword ptr [rsp + 0x20]
    rbx = v3494;

    // 0x142a9f0ae: mov rdx, rbx
    rdx = v7310;

    // 0x142a9f0b1: sub rdx, rcx
    rdx = v7312;

    // 0x142a9f0b4: imul rdx, r8
    rdx = v7314;

    // 0x142a9f0b8: mov rsi, qword ptr [rsp + 0x118]
    rsi = v3532;

    // 0x142a9f0c0: mov r12, rsi
    r12 = v7326;

    // 0x142a9f0c3: sub r12, rcx
    r12 = v7328;

    // 0x142a9f0c6: mov r13, qword ptr [rsp + 0x58]
    r13 = v3583;

    // 0x142a9f0cb: sub r13, rcx
    r13 = v7338;

    // 0x142a9f0ce: lea r11, [rcx + rdx]
    r11 = v7322;

    // 0x142a9f0dd: mov r15, qword ptr [rsp + 0x130]
    r15 = v3136;

    // 0x142a9f0e5: sub r15, rdi
    r15 = t26;

    // 0x142a9f0e8: add r15, r10
    r15 = t27;

    // 0x142a9f0f5: mov rcx, rax
    rcx = v7304;

    // 0x142a9f10d: mov r11, r9
    r11 = v7409;

    // 0x142a9f110: mov rax, qword ptr [rsp + 0x98]
    rax = v5289;

    // 0x142a9f11c: sub r12, r11
    r12 = v7361;

    // 0x142a9f11f: mov rdx, qword ptr [rsp + 0x10]
    rdx = v5525;

    // 0x142a9f124: imul r12, rdx
    r12 = v7425;

    // 0x142a9f128: mov r14, r12
    r14 = v7435;

    // 0x142a9f12f: sub rbx, rcx
    rbx = v7310;

    // 0x142a9f132: imul rbx, qword ptr [rsp + 0x48]
    rbx = v7445;

    // 0x142a9f13d: lea r8, [rcx + rbx]
    r8 = v7453;

    // 0x142a9f146: sub r15, r8
    r15 = t28;

    // 0x142a9f149: mov r8, r15
    r8 = v7481;

    // 0x142a9f150: mov r12, rsi
    r12 = v7326;

    // 0x142a9f153: sub r12, rcx
    r12 = v7495;

    // 0x142a9f159: sub r12, r8
    r12 = v7505;

    // 0x142a9f15c: mov rbx, rdx
    rbx = v7433;

    // 0x142a9f15f: imul r12, rdx
    r12 = v7513;

    // 0x142a9f163: mov rax, qword ptr [rsp + 0x28]
    rax = v5765;

    // 0x142a9f168: or rbx, rax
    rbx = v7521;

    // 0x142a9f170: sub r9, r11
    r9 = v7409;

    // 0x142a9f173: mov rsi, r14
    rsi = v7439;

    // 0x142a9f17d: mov rdx, qword ptr [rsp + 8]
    rdx = v6956;

    // 0x142a9f182: or rdx, rax
    rdx = v7527;

    // 0x142a9f185: sub r15, r8
    r15 = v7481;

    // 0x142a9f188: sub r15, r12
    r15 = t29;

    // 0x142a9f18f: mov rax, qword ptr [rsp + 0x58]
    rax = v3583;

    // 0x142a9f194: sub rax, rcx
    rax = v7598;

    // 0x142a9f1a6: mov rcx, qword ptr [rsp + 0x30]
    rcx = v6411;

    // 0x142a9f1ab: mov r14, qword ptr [rsp + 0x68]
    r14 = v7261;

    // 0x142a9f1b0: imul r14, rcx
    r14 = v7631;

    // 0x142a9f1b4: sub r13, r11
    r13 = v7369;

    // 0x142a9f1ba: sub r13, r9
    r13 = v7645;

    // 0x142a9f1bd: imul r13, rcx
    r13 = v7653;

    // 0x142a9f1c1: or rdx, rcx
    rdx = v7629;

    // 0x142a9f1c9: sub rax, r8
    rax = v7608;

    // 0x142a9f1cf: sub rax, r15
    rax = v7691;

    // 0x142a9f1d2: imul rax, rcx
    rax = v7699;

    // 0x142a9f1db: mov rax, rcx
    rax = v7629;

    // 0x142a9f1de: or rax, rbx
    rax = v7722;

    // 0x142a9f1e1: or rax, qword ptr [rsp + 0x20]
    rax = v7724;

    // 0x142a9f1e6: imul rax, qword ptr [rsp + 0x90]
    rax = v6926;

    // 0x142a9f1ef: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6629;

    // 0x142a9f209: add rbx, rax
    rbx = t30;

    // 0x142a9f20c: mov rcx, qword ptr [rsp + 0xa8]
    rcx = v2673;

    // 0x142a9f21d: add rbp, qword ptr [rsp + 0x88]
    rbp = v7783;

    // 0x142a9f22a: add rbp, qword ptr [rsp + 0x70]
    rbp = v7799;

    // 0x142a9f23f: mov rbx, rcx
    rbx = v7770;

    // 0x142a9f249: mov rbp, qword ptr [rsp + 0x128]
    rbp = v3642;

    // 0x142a9f251: mov rax, qword ptr [rsp + 0x60]
    rax = v7348;

    // 0x142a9f259: add rax, r11
    rax = v7850;

    // 0x142a9f25f: add rax, r9
    rax = v7866;

    // 0x142a9f27e: mov r9, qword ptr [rsp + 0x120]
    r9 = v3123;

    // 0x142a9f286: sub r9, rax
    r9 = t31;

    // 0x142a9f293: add rdx, r9
    rdx = t32;

    // 0x142a9f296: mov rcx, qword ptr [rsp + 8]
    rcx = v7665;

    // 0x142a9f29b: imul rcx, rdx
    rcx = v7922;

    // 0x142a9f2ac: add rdx, rcx
    rdx = t33;

    // 0x142a9f2b6: mov rax, rbp
    rax = v7846;

    // 0x142a9f2be: add rax, r8
    rax = v7967;

    // 0x142a9f2c4: add rax, r15
    rax = v7983;

    // 0x142a9f2d3: mov rsi, qword ptr [rsp + 0xb0]
    rsi = v2790;

    // 0x142a9f2db: mov rcx, qword ptr [rsp + 0x108]
    rcx = v4609;

    // 0x142a9f300: mov rcx, qword ptr [rsp + 0x98]
    rcx = v5289;

    // 0x142a9f30c: add rdx, rax
    rdx = v8042;

    // 0x142a9f332: mov r12, rbx
    r12 = v7833;

    // 0x142a9f33f: add rdx, rdi
    rdx = v8106;

    // 0x142a9f342: imul rdx, qword ptr [rsp + 0x48]
    rdx = v8108;

    // 0x142a9f35c: sub rdi, rsi
    rdi = v8120;

    // 0x142a9f36c: imul rax, qword ptr [rsp + 0x10]
    rax = v8152;

    // 0x142a9f382: imul r8, qword ptr [rsp + 0xf0]
    r8 = v8174;

    // 0x142a9f3a4: add r10, qword ptr [rsp + 0x50]
    r10 = v3061;

    // 0x142a9f3ac: add r10, rsi
    r10 = v8216;

    // 0x142a9f3b5: add r10, r9
    r10 = v8240;

    // 0x142a9f3d4: pop rbp
    rbp = v2057;

    // 0x14042d86a: mov rsp, r12
    rsp = v8104;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6546;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6887;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7762;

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
    r9 = v7825;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7882;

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
    rbx = v7946;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7999;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8330;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8306;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8300;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t11;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3121;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8501;

    // 0x1401c0827: imul r8, rdx
    r8 = t34;

    // 0x1401c082b: mov r13, r8
    r13 = v8511;

    // 0x1401c082e: shr r13, 0x20
    r13 = t35;

    // 0x1401c0832: mov rcx, r8
    rcx = v8511;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t36;

    // 0x1401c0839: shr r13, cl
    r13 = t37;

    // 0x1401c083c: xor r13, r8
    r13 = t38;

    // 0x1401c083f: imul r13, rdx
    r13 = t39;

    // 0x1401c0843: xor r13, rbx
    r13 = t40;

    // 0x1401c0850: imul rcx, r13
    rcx = t41;

    // 0x1401c085e: xor r14, rcx
    r14 = t42;

    // 0x1401c0861: imul r14, rax
    r14 = t43;

    // 0x1401c086f: imul rax, r13
    rax = t44;

    // 0x1401c087a: neg rax
    rax = t45;

    // 0x1401c088b: imul rax, r13
    rax = t46;

    // 0x1401c0896: neg rax
    rax = t47;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t48;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t49;

    // 0x1401c08b8: xor rbp, rax
    rbp = t50;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8593;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t51;

    // 0x1401c08d0: sub rax, r12
    rax = t52;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8628;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t53;
    *(uint8_t*)0x7fff001fee4e = t54;
    *(uint8_t*)0x7fff001fee4d = t55;
    *(uint8_t*)0x7fff001fee4c = t56;
    *(uint8_t*)0x7fff001fee4b = t57;
    *(uint8_t*)0x7fff001fee4a = t58;
    *(uint8_t*)0x7fff001fee49 = t59;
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
    *(uint8_t*)0x7fff001fee77 = t60;
    *(uint8_t*)0x7fff001fee76 = t61;
    *(uint8_t*)0x7fff001fee75 = t62;
    *(uint8_t*)0x7fff001fee74 = t63;
    *(uint8_t*)0x7fff001fee73 = t64;
    *(uint8_t*)0x7fff001fee72 = t65;
    *(uint8_t*)0x7fff001fee71 = t66;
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
    *(uint8_t*)0x7fff001fee97 = t67;
    *(uint8_t*)0x7fff001fee96 = t68;
    *(uint8_t*)0x7fff001fee95 = t69;
    *(uint8_t*)0x7fff001fee94 = t70;
    *(uint8_t*)0x7fff001fee93 = t71;
    *(uint8_t*)0x7fff001fee92 = t72;
    *(uint8_t*)0x7fff001fee91 = t73;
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
    *(uint8_t*)0x7fff001feecf = t74;
    *(uint8_t*)0x7fff001feece = t75;
    *(uint8_t*)0x7fff001feecd = t76;
    *(uint8_t*)0x7fff001feecc = t77;
    *(uint8_t*)0x7fff001feecb = t78;
    *(uint8_t*)0x7fff001feeca = t79;
    *(uint8_t*)0x7fff001feec9 = t80;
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
    *(uint8_t*)0x7fff001fee27 = t81;
    *(uint8_t*)0x7fff001fee26 = t82;
    *(uint8_t*)0x7fff001fee25 = t83;
    *(uint8_t*)0x7fff001fee24 = t84;
    *(uint8_t*)0x7fff001fee23 = t85;
    *(uint8_t*)0x7fff001fee22 = t86;
    *(uint8_t*)0x7fff001fee21 = t87;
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
    *(uint8_t*)0x7fff001fef2f = t88;
    *(uint8_t*)0x7fff001fef2e = t89;
    *(uint8_t*)0x7fff001fef2d = t90;
    *(uint8_t*)0x7fff001fef2c = t91;
    *(uint8_t*)0x7fff001fef2b = t92;
    *(uint8_t*)0x7fff001fef2a = t93;
    *(uint8_t*)0x7fff001fef29 = t94;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t95;
    *(uint8_t*)0x7fff001fef3e = t96;
    *(uint8_t*)0x7fff001fef3d = t97;
    *(uint8_t*)0x7fff001fef3c = t98;
    *(uint8_t*)0x7fff001fef3b = t99;
    *(uint8_t*)0x7fff001fef3a = t100;
    *(uint8_t*)0x7fff001fef39 = t101;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t102;
    *(uint8_t*)0x7fff001fef46 = t103;
    *(uint8_t*)0x7fff001fef45 = t104;
    *(uint8_t*)0x7fff001fef44 = t105;
    *(uint8_t*)0x7fff001fef43 = t106;
    *(uint8_t*)0x7fff001fef42 = t107;
    *(uint8_t*)0x7fff001fef41 = t108;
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
    *(uint8_t*)0x7fff001fef67 = t109;
    *(uint8_t*)0x7fff001fef66 = t110;
    *(uint8_t*)0x7fff001fef65 = t111;
    *(uint8_t*)0x7fff001fef64 = t112;
    *(uint8_t*)0x7fff001fef63 = t113;
    *(uint8_t*)0x7fff001fef62 = t114;
    *(uint8_t*)0x7fff001fef61 = t115;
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
    *(uint8_t*)0x7fff001fef97 = t116;
    *(uint8_t*)0x7fff001fef96 = t117;
    *(uint8_t*)0x7fff001fef95 = t118;
    *(uint8_t*)0x7fff001fef94 = t119;
    *(uint8_t*)0x7fff001fef93 = t120;
    *(uint8_t*)0x7fff001fef92 = t121;
    *(uint8_t*)0x7fff001fef91 = t122;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t123;
    *(uint8_t*)0x7fff001fef9e = t124;
    *(uint8_t*)0x7fff001fef9d = t125;
    *(uint8_t*)0x7fff001fef9c = t126;
    *(uint8_t*)0x7fff001fef9b = t127;
    *(uint8_t*)0x7fff001fef9a = t128;
    *(uint8_t*)0x7fff001fef99 = t129;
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
    *(uint8_t*)0x7fff001fefb7 = t130;
    *(uint8_t*)0x7fff001fefb6 = t131;
    *(uint8_t*)0x7fff001fefb5 = t132;
    *(uint8_t*)0x7fff001fefb4 = t133;
    *(uint8_t*)0x7fff001fefb3 = t134;
    *(uint8_t*)0x7fff001fefb2 = t135;
    *(uint8_t*)0x7fff001fefb1 = t136;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404649ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411bc006: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411bc017: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a9e179: push rbp
    *(uint8_t*)0x7fff001fee37 = t109;
    *(uint8_t*)0x7fff001fee36 = t110;
    *(uint8_t*)0x7fff001fee35 = t111;
    *(uint8_t*)0x7fff001fee34 = t112;
    *(uint8_t*)0x7fff001fee33 = t113;
    *(uint8_t*)0x7fff001fee32 = t114;
    *(uint8_t*)0x7fff001fee31 = t115;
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
    *(uint8_t*)0x7fff001fed77 = t137;
    *(uint8_t*)0x7fff001fed76 = t138;
    *(uint8_t*)0x7fff001fed75 = t139;
    *(uint8_t*)0x7fff001fed74 = t140;
    *(uint8_t*)0x7fff001fed73 = t141;
    *(uint8_t*)0x7fff001fed72 = t142;
    *(uint8_t*)0x7fff001fed71 = t143;
    *(uint64_t*)0x7fff001fed70 = v2803;

    // 0x142a9e19c: mov qword ptr [rsp + 0x80], rax
    *(uint8_t*)0x7fff001fed7f = t144;
    *(uint8_t*)0x7fff001fed7e = t145;
    *(uint8_t*)0x7fff001fed7d = t146;
    *(uint8_t*)0x7fff001fed7c = t147;
    *(uint8_t*)0x7fff001fed7b = t148;
    *(uint8_t*)0x7fff001fed7a = t149;
    *(uint8_t*)0x7fff001fed79 = t150;
    *(uint64_t*)0x7fff001fed78 = v2816;

    // 0x142a9e1a9: mov qword ptr [rsp + 0x90], rax
    *(uint8_t*)0x7fff001fed8f = t151;
    *(uint8_t*)0x7fff001fed8e = t152;
    *(uint8_t*)0x7fff001fed8d = t153;
    *(uint8_t*)0x7fff001fed8c = t154;
    *(uint8_t*)0x7fff001fed8b = t155;
    *(uint8_t*)0x7fff001fed8a = t156;
    *(uint8_t*)0x7fff001fed89 = t157;
    *(uint64_t*)0x7fff001fed88 = v2829;

    // 0x142a9e1d0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x77271aa9f063170b;

    // 0x142a9e1e5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x77271aa9f063170c;

    // 0x142a9e219: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4a7b5d0388eb00e3;

    // 0x142a9e220: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001fed00 = v2934;

    // 0x142a9e232: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4a7b5d0388eb00e4;

    // 0x142a9e269: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x36d017f04c8be85e;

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
    *(uint8_t*)0x7fff001fed87 = t158;
    *(uint8_t*)0x7fff001fed86 = t159;
    *(uint8_t*)0x7fff001fed85 = t160;
    *(uint8_t*)0x7fff001fed84 = t161;
    *(uint8_t*)0x7fff001fed83 = t162;
    *(uint8_t*)0x7fff001fed82 = t163;
    *(uint8_t*)0x7fff001fed81 = t164;
    *(uint64_t*)0x7fff001fed80 = v3106;

    // 0x142a9e2e0: mov qword ptr [rsp + 0x120], rbx
    *(uint8_t*)0x7fff001fee1f = t165;
    *(uint8_t*)0x7fff001fee1e = t166;
    *(uint8_t*)0x7fff001fee1d = t167;
    *(uint8_t*)0x7fff001fee1c = t168;
    *(uint8_t*)0x7fff001fee1b = t169;
    *(uint8_t*)0x7fff001fee1a = t170;
    *(uint8_t*)0x7fff001fee19 = t171;
    *(uint64_t*)0x7fff001fee18 = v3123;

    // 0x142a9e2f0: mov qword ptr [rsp + 0x130], rax
    *(uint8_t*)0x7fff001fee2f = t172;
    *(uint8_t*)0x7fff001fee2e = t173;
    *(uint8_t*)0x7fff001fee2d = t174;
    *(uint8_t*)0x7fff001fee2c = t175;
    *(uint8_t*)0x7fff001fee2b = t176;
    *(uint8_t*)0x7fff001fee2a = t177;
    *(uint8_t*)0x7fff001fee29 = t178;
    *(uint64_t*)0x7fff001fee28 = v3136;

    // 0x142a9e2f8: mov eax, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t179;

    // 0x142a9e30e: mov qword ptr [rsp + 0x18], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3154;

    // 0x142a9e39c: mov qword ptr [r8 + rdx], rdi
    *(uint8_t*)0x7fff001ff03f = t180;
    *(uint8_t*)0x7fff001ff03e = t181;
    *(uint8_t*)0x7fff001ff03d = t182;
    *(uint8_t*)0x7fff001ff03c = t183;
    *(uint8_t*)0x7fff001ff03b = t184;
    *(uint8_t*)0x7fff001ff03a = t185;
    *(uint8_t*)0x7fff001ff039 = t186;
    *(uint64_t*)0x7fff001ff038 = v3121;

    // 0x142a9e44c: mov qword ptr [rsp + 0x20], r8
    *(uint64_t*)0x7fff001fed18 = v3494;

    // 0x142a9e46e: mov qword ptr [rsp + 0x118], r10
    *(uint8_t*)0x7fff001fee17 = 0x7e;
    *(uint8_t*)0x7fff001fee16 = 0x32;
    *(uint8_t*)0x7fff001fee15 = 0xde;
    *(uint8_t*)0x7fff001fee14 = 0xf;
    *(uint8_t*)0x7fff001fee13 = 0xf0;
    *(uint8_t*)0x7fff001fee12 = 0x84;
    *(uint8_t*)0x7fff001fee11 = 0x90;
    *(uint64_t*)0x7fff001fee10 = v3532;

    // 0x142a9e489: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fee0f = 0xb3;
    *(uint8_t*)0x7fff001fee0e = 0x66;
    *(uint8_t*)0x7fff001fee0d = 0x78;
    *(uint8_t*)0x7fff001fee0c = 0x73;
    *(uint8_t*)0x7fff001fee0b = 0x9;
    *(uint8_t*)0x7fff001fee0a = 0xd9;
    *(uint8_t*)0x7fff001fee09 = 0xcd;
    *(uint64_t*)0x7fff001fee08 = v3490;

    // 0x142a9e49e: mov qword ptr [rsp + 0x58], r11
    *(uint64_t*)0x7fff001fed50 = v3583;

    // 0x142a9e4ca: mov qword ptr [rsp + 0x128], r11
    *(uint8_t*)0x7fff001fee27 = 0x3e;
    *(uint8_t*)0x7fff001fee26 = 0x8d;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xc6;
    *(uint8_t*)0x7fff001fee23 = 0xac;
    *(uint8_t*)0x7fff001fee22 = 0xfd;
    *(uint8_t*)0x7fff001fee21 = 0x65;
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
    *(bytes<0>*)<sym> = t187;

    // 0x142a9e611: add edx, eax
    *(bytes<0>*)<sym> = t188;

    // 0x142a9e613: add r8d, ebx
    *(bytes<0>*)<sym> = t189;

    // 0x142a9e616: sub r8d, eax
    *(bytes<0>*)<sym> = t190;

    // 0x142a9e620: sub eax, edx
    *(bytes<0>*)<sym> = t191;

    // 0x142a9e622: add eax, 0x6a64bb1
    *(bytes<0>*)<sym> = t192;

    // 0x142a9e62b: sub r8d, eax
    *(bytes<0>*)<sym> = t193;

    // 0x142a9e62e: add eax, edx
    *(bytes<0>*)<sym> = t194;

    // 0x142a9e637: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t195;

    // 0x142a9e63b: add r10d, 0xc5a1402a
    *(bytes<0>*)<sym> = t196;

    // 0x142a9e6be: mov qword ptr [rsp + 0x30], rdx
    *(uint64_t*)0x7fff001fed28 = v4111;

    // 0x142a9e77c: mov qword ptr [rsp + 0x28], rbx
    *(uint64_t*)0x7fff001fed20 = v4464;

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
    *(uint64_t*)0x7fff001fee00 = v4609;

    // 0x142a9e818: mov dword ptr [rsp + 0x70], eax
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x142a9e84b: mov dword ptr [rcx + rdi], r10d
    *(uint8_t*)0x7fff001ff023 = t197;
    *(uint8_t*)0x7fff001ff022 = t198;
    *(uint8_t*)0x7fff001ff021 = t199;
    *(uint8_t*)0x7fff001ff020 = t200;
    *(uint32_t*)0x7fff001ff020 = v4116;

    // 0x142a9e86b: mov dword ptr [rsp + 0x68], eax
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x142a9e8b6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x22a7233ebcf745dd;

    // 0x142a9e8bd: mov dword ptr [rsp + 0x60], r8d
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x142a9e8ec: mov qword ptr [rsp + 0x38], rax
    *(uint64_t*)0x7fff001fed30 = v4910;

    // 0x142a9e92d: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4996;

    // 0x142a9e956: mov qword ptr [rsp + 0xe0], rax
    *(uint8_t*)0x7fff001feddf = 0xbb;
    *(uint8_t*)0x7fff001fedde = 0x38;
    *(uint8_t*)0x7fff001feddd = 0x26;
    *(uint8_t*)0x7fff001feddc = 0xe9;
    *(uint8_t*)0x7fff001feddb = 0xa;
    *(uint8_t*)0x7fff001fedda = 0x7b;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5044;

    // 0x142a9e9a4: mov qword ptr [rsp + 0xd8], rax
    *(uint8_t*)0x7fff001fedd7 = 0xe4;
    *(uint8_t*)0x7fff001fedd6 = 0x2e;
    *(uint8_t*)0x7fff001fedd5 = 0xbe;
    *(uint8_t*)0x7fff001fedd4 = 0x3d;
    *(uint8_t*)0x7fff001fedd3 = 0x58;
    *(uint8_t*)0x7fff001fedd2 = 0x2e;
    *(uint8_t*)0x7fff001fedd1 = 0x85;
    *(uint64_t*)0x7fff001fedd0 = v5138;

    // 0x142a9e9ec: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fedcf = 0xb9;
    *(uint8_t*)0x7fff001fedce = 0xf4;
    *(uint8_t*)0x7fff001fedcd = 0xc;
    *(uint8_t*)0x7fff001fedcc = 0x98;
    *(uint8_t*)0x7fff001fedcb = 0x8f;
    *(uint8_t*)0x7fff001fedca = 0x7e;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v5218;

    // 0x142a9ea2a: mov qword ptr [rsp + 0x98], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5289;

    // 0x142a9ea3c: mov qword ptr [rsp + 0x100], r10
    *(uint8_t*)0x7fff001fedff = 0xd9;
    *(uint8_t*)0x7fff001fedfe = 0x4c;
    *(uint8_t*)0x7fff001fedfd = 0x3a;
    *(uint8_t*)0x7fff001fedfc = 0x83;
    *(uint8_t*)0x7fff001fedfb = 0x5b;
    *(uint8_t*)0x7fff001fedfa = 0x91;
    *(uint8_t*)0x7fff001fedf9 = 0x55;
    *(uint64_t*)0x7fff001fedf8 = v5318;

    // 0x142a9eac0: mov byte ptr [rsp + 7], al
    *(uint8_t*)0x7fff001fecff = 0xee;

    // 0x142a9eacd: mov qword ptr [rsp + 0xa0], rsi
    *(uint8_t*)0x7fff001fed9f = 0xc5;
    *(uint8_t*)0x7fff001fed9e = 0x51;
    *(uint8_t*)0x7fff001fed9d = 0xf6;
    *(uint8_t*)0x7fff001fed9c = 0x1e;
    *(uint8_t*)0x7fff001fed9b = 0x60;
    *(uint8_t*)0x7fff001fed9a = 0x73;
    *(uint8_t*)0x7fff001fed99 = 0xb7;
    *(uint64_t*)0x7fff001fed98 = v2842;

    // 0x142a9eae5: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed08 = v5525;

    // 0x142a9eb01: mov qword ptr [rsp + 0xc0], rax
    *(uint8_t*)0x7fff001fedbf = 0xb2;
    *(uint8_t*)0x7fff001fedbe = 0x21;
    *(uint8_t*)0x7fff001fedbd = 0xf7;
    *(uint8_t*)0x7fff001fedbc = 0xf1;
    *(uint8_t*)0x7fff001fedbb = 0x50;
    *(uint8_t*)0x7fff001fedba = 0x8a;
    *(uint8_t*)0x7fff001fedb9 = 0xa8;
    *(uint64_t*)0x7fff001fedb8 = v5558;

    // 0x142a9eb4e: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001fedb7 = 0xca;
    *(uint8_t*)0x7fff001fedb6 = 0x90;
    *(uint8_t*)0x7fff001fedb5 = 0xdc;
    *(uint8_t*)0x7fff001fedb4 = 0x45;
    *(uint8_t*)0x7fff001fedb3 = 0xd8;
    *(uint8_t*)0x7fff001fedb2 = 0xe1;
    *(uint8_t*)0x7fff001fedb1 = 0x75;
    *(uint64_t*)0x7fff001fedb0 = v5652;

    // 0x142a9eb8e: mov qword ptr [rcx + rbp], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5714;

    // 0x142a9ebb6: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5765;

    // 0x142a9ec82: mov qword ptr [rsp + 0xf0], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6006;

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
    *(uint64_t*)0x7fff001fedc0 = v5861;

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
    *(uint64_t*)0x7fff001fedf0 = v6263;

    // 0x142a9eda9: mov qword ptr [rsp + 0xe8], rcx
    *(uint8_t*)0x7fff001fede7 = 0x39;
    *(uint8_t*)0x7fff001fede6 = 0x25;
    *(uint8_t*)0x7fff001fede5 = 0xfa;
    *(uint8_t*)0x7fff001fede4 = 0x79;
    *(uint8_t*)0x7fff001fede3 = 0xe;
    *(uint8_t*)0x7fff001fede2 = 0x23;
    *(uint8_t*)0x7fff001fede1 = 0x5d;
    *(uint64_t*)0x7fff001fede0 = v6371;

    // 0x142a9edcc: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6411;

    // 0x142a9ee40: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = 0x39;
    *(uint8_t*)0x7fff001fee46 = 0x25;
    *(uint8_t*)0x7fff001fee45 = 0xfa;
    *(uint8_t*)0x7fff001fee44 = 0x79;
    *(uint8_t*)0x7fff001fee43 = 0xe;
    *(uint8_t*)0x7fff001fee42 = 0x23;
    *(uint8_t*)0x7fff001fee41 = 0x5d;
    *(uint64_t*)0x7fff001fee40 = v6379;

    // 0x142a9ee43: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
    *(uint64_t*)0x7fff001fee48 = v6546;

    // 0x142a9ee9c: mov qword ptr [rsp + 0x80], r11
    *(uint8_t*)0x7fff001fed7f = 0x87;
    *(uint8_t*)0x7fff001fed7e = 0x8b;
    *(uint8_t*)0x7fff001fed7d = 0x7a;
    *(uint8_t*)0x7fff001fed7c = 0xfb;
    *(uint8_t*)0x7fff001fed7b = 0xab;
    *(uint8_t*)0x7fff001fed7a = 0x65;
    *(uint8_t*)0x7fff001fed79 = 0x70;
    *(uint64_t*)0x7fff001fed78 = v6629;

    // 0x142a9ef54: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0xbc;
    *(uint64_t*)0x7fff001fee70 = v6887;

    // 0x142a9ef73: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001fed8f = t208;
    *(uint8_t*)0x7fff001fed8e = t209;
    *(uint8_t*)0x7fff001fed8d = t210;
    *(uint8_t*)0x7fff001fed8c = t211;
    *(uint8_t*)0x7fff001fed8b = t212;
    *(uint8_t*)0x7fff001fed8a = t213;
    *(uint8_t*)0x7fff001fed89 = t214;
    *(uint64_t*)0x7fff001fed88 = v6926;

    // 0x142a9ef8a: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed00 = v6956;

    // 0x142a9ef99: mov dword ptr [rsp + 0x18], ecx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x142a9f014: mov qword ptr [rsp + 0x40], rdi
    *(uint8_t*)0x7fff001fed3f = 0x8d;
    *(uint8_t*)0x7fff001fed3e = 0x1d;
    *(uint8_t*)0x7fff001fed3d = 0x1;
    *(uint8_t*)0x7fff001fed3c = 0x85;
    *(uint8_t*)0x7fff001fed3b = 0xd0;
    *(uint8_t*)0x7fff001fed3a = 0xcd;
    *(uint8_t*)0x7fff001fed39 = 0x9c;
    *(uint64_t*)0x7fff001fed38 = v7045;

    // 0x142a9f038: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7095;

    // 0x142a9f043: mov qword ptr [rsp + 0x78], r9
    *(uint8_t*)0x7fff001fed77 = 0x31;
    *(uint8_t*)0x7fff001fed76 = 0x5a;
    *(uint8_t*)0x7fff001fed75 = 0x93;
    *(uint8_t*)0x7fff001fed74 = 0x93;
    *(uint8_t*)0x7fff001fed73 = 0x7c;
    *(uint8_t*)0x7fff001fed72 = 0xc4;
    *(uint8_t*)0x7fff001fed71 = 0x93;
    *(uint64_t*)0x7fff001fed70 = v7153;

    // 0x142a9f04c: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7195;

    // 0x142a9f07a: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fed67 = 0xf4;
    *(uint8_t*)0x7fff001fed66 = 0x83;
    *(uint8_t*)0x7fff001fed65 = 0x80;
    *(uint8_t*)0x7fff001fed64 = 0xd3;
    *(uint8_t*)0x7fff001fed63 = 0x61;
    *(uint8_t*)0x7fff001fed62 = 0xd5;
    *(uint8_t*)0x7fff001fed61 = 0xc0;
    *(uint64_t*)0x7fff001fed60 = v7261;

    // 0x142a9f0d2: mov qword ptr [rsp + 0x60], r11
    *(uint8_t*)0x7fff001fed5f = 0x6;
    *(uint8_t*)0x7fff001fed5e = 0xca;
    *(uint8_t*)0x7fff001fed5d = 0x3e;
    *(uint8_t*)0x7fff001fed5c = 0xee;
    *(uint8_t*)0x7fff001fed5b = 0x79;
    *(uint8_t*)0x7fff001fed5a = 0x3a;
    *(uint8_t*)0x7fff001fed59 = 0xf8;
    *(uint64_t*)0x7fff001fed58 = v7348;

    // 0x142a9f138: mov qword ptr [rsp + 0x20], rbx
    *(uint64_t*)0x7fff001fed18 = v7453;

    // 0x142a9f141: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fed37 = 0x6;
    *(uint8_t*)0x7fff001fed36 = 0xca;
    *(uint8_t*)0x7fff001fed35 = 0x3e;
    *(uint8_t*)0x7fff001fed34 = 0xee;
    *(uint8_t*)0x7fff001fed33 = 0x79;
    *(uint8_t*)0x7fff001fed32 = 0x3a;
    *(uint8_t*)0x7fff001fed31 = 0xf8;
    *(uint64_t*)0x7fff001fed30 = v7468;

    // 0x142a9f16b: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7529;

    // 0x142a9f1a1: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7616;

    // 0x142a9f1c4: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7665;

    // 0x142a9f1d6: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fed57 = 0x43;
    *(uint8_t*)0x7fff001fed56 = 0x3f;
    *(uint8_t*)0x7fff001fed55 = 0x22;
    *(uint8_t*)0x7fff001fed54 = 0x29;
    *(uint8_t*)0x7fff001fed53 = 0x62;
    *(uint8_t*)0x7fff001fed52 = 0x7e;
    *(uint8_t*)0x7fff001fed51 = 0xa;
    *(uint64_t*)0x7fff001fed50 = v7707;

    // 0x142a9f214: mov qword ptr [rcx + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
    *(uint64_t*)0x7fff001fee90 = v7762;

    // 0x142a9f242: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x8f;
    *(uint8_t*)0x7fff001fef2e = 0xbd;
    *(uint8_t*)0x7fff001fef2d = 0xb1;
    *(uint8_t*)0x7fff001fef2c = 0xfa;
    *(uint8_t*)0x7fff001fef2b = 0x23;
    *(uint8_t*)0x7fff001fef2a = 0xe;
    *(uint8_t*)0x7fff001fef29 = 0xe5;
    *(uint64_t*)0x7fff001fef28 = v7825;

    // 0x142a9f265: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7882;

    // 0x142a9f2af: mov qword ptr [rbx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t222;
    *(uint8_t*)0x7fff001fef96 = t223;
    *(uint8_t*)0x7fff001fef95 = t224;
    *(uint8_t*)0x7fff001fef94 = t225;
    *(uint8_t*)0x7fff001fef93 = t226;
    *(uint8_t*)0x7fff001fef92 = t227;
    *(uint8_t*)0x7fff001fef91 = t228;
    *(uint64_t*)0x7fff001fef90 = v7946;

    // 0x142a9f2cc: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7999;

    // 0x142a9f30f: mov qword ptr [rbx + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8056;

    // 0x142a9f32b: mov qword ptr [rbx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8085;

    // 0x14042d86d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x14042d872;

    // 0x14042d87a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x14042d87e;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t229;
    *(uint8_t*)0x7fff001feff6 = t230;
    *(uint8_t*)0x7fff001feff5 = t231;
    *(uint8_t*)0x7fff001feff4 = t232;
    *(uint8_t*)0x7fff001feff3 = t233;
    *(uint8_t*)0x7fff001feff2 = t234;
    *(uint8_t*)0x7fff001feff1 = t235;
    *(uint64_t*)0x7fff001feff0 = v8336;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t236;
    *(uint8_t*)0x7fff001fefee = t237;
    *(uint8_t*)0x7fff001fefed = t238;
    *(uint8_t*)0x7fff001fefec = t239;
    *(uint8_t*)0x7fff001fefeb = t240;
    *(uint8_t*)0x7fff001fefea = t241;
    *(uint8_t*)0x7fff001fefe9 = t242;
    *(uint64_t*)0x7fff001fefe8 = v8312;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t243;
    *(uint8_t*)0x7fff001fefe6 = t244;
    *(uint8_t*)0x7fff001fefe5 = t245;
    *(uint8_t*)0x7fff001fefe4 = t246;
    *(uint8_t*)0x7fff001fefe3 = t247;
    *(uint8_t*)0x7fff001fefe2 = t248;
    *(uint8_t*)0x7fff001fefe1 = t249;
    *(uint64_t*)0x7fff001fefe0 = v8334;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8310;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t250;
    *(uint8_t*)0x7fff001fefd6 = t251;
    *(uint8_t*)0x7fff001fefd5 = t252;
    *(uint8_t*)0x7fff001fefd4 = t253;
    *(uint8_t*)0x7fff001fefd3 = t254;
    *(uint8_t*)0x7fff001fefd2 = t255;
    *(uint8_t*)0x7fff001fefd1 = t256;
    *(uint64_t*)0x7fff001fefd0 = v8320;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t257;
    *(uint8_t*)0x7fff001fefce = t258;
    *(uint8_t*)0x7fff001fefcd = t259;
    *(uint8_t*)0x7fff001fefcc = t260;
    *(uint8_t*)0x7fff001fefcb = t261;
    *(uint8_t*)0x7fff001fefca = t262;
    *(uint8_t*)0x7fff001fefc9 = t263;
    *(uint64_t*)0x7fff001fefc8 = v8352;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t264;
    *(uint8_t*)0x7fff001fefc6 = t265;
    *(uint8_t*)0x7fff001fefc5 = t266;
    *(uint8_t*)0x7fff001fefc4 = t267;
    *(uint8_t*)0x7fff001fefc3 = t268;
    *(uint8_t*)0x7fff001fefc2 = t269;
    *(uint8_t*)0x7fff001fefc1 = t270;
    *(uint64_t*)0x7fff001fefc0 = v8342;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t271;
    *(uint8_t*)0x7fff001fefbe = t272;
    *(uint8_t*)0x7fff001fefbd = t273;
    *(uint8_t*)0x7fff001fefbc = t274;
    *(uint8_t*)0x7fff001fefbb = t275;
    *(uint8_t*)0x7fff001fefba = t276;
    *(uint8_t*)0x7fff001fefb9 = t277;
    *(uint64_t*)0x7fff001fefb8 = v8350;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v8356;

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
    *(uint8_t*)0xc7ac146427047829 = t278;
    *(uint8_t*)0xc7ac146427047829 = t278;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t279;
    *(uint8_t*)0xc7ac146427047829 = t279;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t280;
    *(uint8_t*)0xc7ac146427047829 = t280;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t281;
    *(uint8_t*)0xc7ac146427047829 = t281;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t282;
    *(uint8_t*)0xc7ac146427047829 = t282;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t283;
    *(uint8_t*)0xc7ac146427047829 = t283;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t284;
    *(uint8_t*)0xc7ac146427047829 = t284;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t285;
    *(uint8_t*)0xc7ac146427047829 = t285;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t286;
    *(uint8_t*)0xc7ac146427047829 = t286;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t287;
    *(uint8_t*)0xc7ac146427047829 = t287;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t288;
    *(uint8_t*)0xc7ac146427047829 = t288;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t289;
    *(uint8_t*)0xc7ac146427047829 = t289;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t290;
    *(uint8_t*)0xc7ac146427047829 = t290;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t291;
    *(uint8_t*)0xc7ac146427047829 = t291;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t292;
    *(uint8_t*)0xc7ac146427047829 = t292;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t293;
    *(uint8_t*)0xc7ac146427047829 = t293;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t294;
    *(uint8_t*)0xc7ac146427047829 = t294;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t295;
    *(uint8_t*)0xc7ac146427047829 = t295;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t296;
    *(uint8_t*)0xc7ac146427047829 = t296;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t297;
    *(uint8_t*)0xc7ac146427047829 = t297;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t298;
    *(uint8_t*)0xc7ac146427047829 = t298;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t299;
    *(uint8_t*)0xc7ac146427047829 = t299;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t300;
    *(uint8_t*)0xc7ac146427047829 = t300;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t301;
    *(uint8_t*)0xc7ac146427047829 = t301;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t302;
    *(uint8_t*)0xc7ac146427047829 = t302;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t303;
    *(uint8_t*)0xc7ac146427047829 = t303;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t304;
    *(uint8_t*)0xc7ac146427047829 = t304;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t305;
    *(uint8_t*)0xc7ac146427047829 = t305;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t306;
    *(uint8_t*)0xc7ac146427047829 = t306;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t307;
    *(uint8_t*)0xc7ac146427047829 = t307;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t308;
    *(uint8_t*)0xc7ac146427047829 = t308;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t309;
    *(uint8_t*)0xc7ac146427047829 = t309;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t310;
    *(uint8_t*)0xc7ac146427047829 = t310;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t311;
    *(uint8_t*)0xc7ac146427047829 = t311;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t312;
    *(uint8_t*)0xc7ac146427047829 = t312;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t313;
    *(uint8_t*)0xc7ac146427047829 = t313;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t314;
    *(uint8_t*)0xc7ac146427047829 = t314;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t315;
    *(uint8_t*)0xc7ac146427047829 = t315;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t316;
    *(uint8_t*)0xc7ac146427047829 = t316;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t317;
    *(uint8_t*)0xc7ac146427047829 = t317;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t318;
    *(uint8_t*)0xc7ac146427047829 = t318;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t319;
    *(uint8_t*)0xc7ac146427047829 = t319;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t320;
    *(uint8_t*)0xc7ac146427047829 = t320;
```
