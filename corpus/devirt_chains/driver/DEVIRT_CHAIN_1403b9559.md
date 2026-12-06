# Devirtualized pseudocode — chain driver_1403b9559

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b9559` |
| seed | `0xfd2a64e5c795bf31` |
| insns_emulated | `3044` |
| expected_insns | `1117` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2545a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1084 |
| raw mem_writes | 4952 |
| stmts after lifting | 2464 |
| constant-only writes before fold | 1571 |
| constant-only writes after fold  | 1571 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 856 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2545c
```

## CSE common sub-expressions

```
    t1 = (v5764 - v5757)
    t2 = (v5766 - v5832)
    t3 = (v5999 - v5992)
    t4 = (v6001 + v6009)
    t5 = (v6035 - v6025)
    t6 = (v6037 + v6009)
    t7 = (v6011 - v6057)
    t8 = (v6033 - v6083)
    t9 = (v6108 - v6053)
   t10 = (v6132 + v6124)
   t11 = (v6053 + v6025)
   t12 = (v6188 + v6180)
   t13 = (v6234 - v6236)
   t14 = (v6238 - v5721)
   t15 = (v6254 + v6246)
   t16 = (v6306 + v6090)
   t17 = concat(extract<63:8>(v6300), 0x92)
   t18 = concat(extract<63:8>(v6300), 0x93)
   t19 = (v6100 + v6352)
   t20 = (v6304 + v6605)
   t21 = (v6949 - v6942)
   t22 = (v6977 & v6975)
   t23 = (v6913 & v6975)
   t24 = (v6902 >> 0x29)
   t25 = zext<?>(v7011)
   t26 = zext<?>(v7027)
   t27 = zext<?>(v7051)
   t28 = (v7052 << 0x29)
   t29 = (v7147 - v6973)
   t30 = (v7074 - v7168)
   t31 = (v6973 + v7168)
   t32 = (v7375 - v7168)
   t33 = (v7980 - v7067)
   t34 = (v7973 - v7067)
   t35 = (v8010 + v8002)
   t36 = concat(extract<63:8>(v8205), 0x1)
   t37 = (v8689 * v8687)
   t38 = (v8695 >> 0x20)
   t39 = (v8704 >> 0x3c)
   t40 = (v8697 >> (zext<64>(extract<7:0>(v8706)) & 0x3f))
   t41 = (v8713 ^ v8691)
   t42 = (v8722 * v8687)
   t43 = (v8729 ^ v8683)
   t44 = (v8754 * v8733)
   t45 = -(v8756)
   t46 = (v8772 * v8733)
   t47 = (v8778 ^ v8683)
   t48 = (v8780 ^ v8774)
   t49 = (v8794 * v8733)
   t50 = (v8800 - v8796)
   t51 = extract<63:56>(v2048)
   t52 = extract<55:48>(v2048)
   t53 = extract<47:40>(v2048)
   t54 = extract<39:32>(v2048)
   t55 = extract<31:24>(v2048)
   t56 = extract<23:16>(v2048)
   t57 = extract<15:8>(v2048)
   t58 = extract<63:56>(v2050)
   t59 = extract<55:48>(v2050)
   t60 = extract<47:40>(v2050)
   t61 = extract<39:32>(v2050)
   t62 = extract<31:24>(v2050)
   t63 = extract<23:16>(v2050)
   t64 = extract<15:8>(v2050)
   t65 = extract<63:56>(v2054)
   t66 = extract<55:48>(v2054)
   t67 = extract<47:40>(v2054)
   t68 = extract<39:32>(v2054)
   t69 = extract<31:24>(v2054)
   t70 = extract<23:16>(v2054)
   t71 = extract<15:8>(v2054)
   t72 = extract<63:56>(v2058)
   t73 = extract<55:48>(v2058)
   t74 = extract<47:40>(v2058)
   t75 = extract<39:32>(v2058)
   t76 = extract<31:24>(v2058)
   t77 = extract<23:16>(v2058)
   t78 = extract<15:8>(v2058)
   t79 = extract<63:56>(v2056)
   t80 = extract<55:48>(v2056)
   t81 = extract<47:40>(v2056)
   t82 = extract<39:32>(v2056)
   t83 = extract<31:24>(v2056)
   t84 = extract<23:16>(v2056)
   t85 = extract<15:8>(v2056)
   t86 = extract<63:56>(v2051)
   t87 = extract<55:48>(v2051)
   t88 = extract<47:40>(v2051)
   t89 = extract<39:32>(v2051)
   t90 = extract<31:24>(v2051)
   t91 = extract<23:16>(v2051)
   t92 = extract<15:8>(v2051)
   t93 = extract<63:56>(v2053)
   t94 = extract<55:48>(v2053)
   t95 = extract<47:40>(v2053)
   t96 = extract<39:32>(v2053)
   t97 = extract<31:24>(v2053)
   t98 = extract<23:16>(v2053)
   t99 = extract<15:8>(v2053)
  t100 = extract<63:56>(v2055)
  t101 = extract<55:48>(v2055)
  t102 = extract<47:40>(v2055)
  t103 = extract<39:32>(v2055)
  t104 = extract<31:24>(v2055)
  t105 = extract<23:16>(v2055)
  t106 = extract<15:8>(v2055)
  t107 = extract<63:56>(v2057)
  t108 = extract<55:48>(v2057)
  t109 = extract<47:40>(v2057)
  t110 = extract<39:32>(v2057)
  t111 = extract<31:24>(v2057)
  t112 = extract<23:16>(v2057)
  t113 = extract<15:8>(v2057)
  t114 = extract<63:56>(v2403)
  t115 = extract<55:48>(v2403)
  t116 = extract<47:40>(v2403)
  t117 = extract<39:32>(v2403)
  t118 = extract<31:24>(v2403)
  t119 = extract<23:16>(v2403)
  t120 = extract<15:8>(v2403)
  t121 = extract<63:56>(v2059)
  t122 = extract<55:48>(v2059)
  t123 = extract<47:40>(v2059)
  t124 = extract<39:32>(v2059)
  t125 = extract<31:24>(v2059)
  t126 = extract<23:16>(v2059)
  t127 = extract<15:8>(v2059)
  t128 = extract<63:56>(v2049)
  t129 = extract<55:48>(v2049)
  t130 = extract<47:40>(v2049)
  t131 = extract<39:32>(v2049)
  t132 = extract<31:24>(v2049)
  t133 = extract<23:16>(v2049)
  t134 = extract<15:8>(v2049)
  t135 = extract<63:56>(v2805)
  t136 = extract<55:48>(v2805)
  t137 = extract<47:40>(v2805)
  t138 = extract<39:32>(v2805)
  t139 = extract<31:24>(v2805)
  t140 = extract<23:16>(v2805)
  t141 = extract<15:8>(v2805)
  t142 = extract<63:56>(v2818)
  t143 = extract<55:48>(v2818)
  t144 = extract<47:40>(v2818)
  t145 = extract<39:32>(v2818)
  t146 = extract<31:24>(v2818)
  t147 = extract<23:16>(v2818)
  t148 = extract<15:8>(v2818)
  t149 = extract<63:56>(v2831)
  t150 = extract<55:48>(v2831)
  t151 = extract<47:40>(v2831)
  t152 = extract<39:32>(v2831)
  t153 = extract<31:24>(v2831)
  t154 = extract<23:16>(v2831)
  t155 = extract<15:8>(v2831)
  t156 = extract<63:56>(v2935)
  t157 = extract<55:48>(v2935)
  t158 = extract<47:40>(v2935)
  t159 = extract<39:32>(v2935)
  t160 = extract<31:24>(v2935)
  t161 = extract<23:16>(v2935)
  t162 = extract<15:8>(v2935)
  t163 = extract<63:56>(v2954)
  t164 = extract<55:48>(v2954)
  t165 = extract<47:40>(v2954)
  t166 = extract<39:32>(v2954)
  t167 = extract<31:24>(v2954)
  t168 = extract<23:16>(v2954)
  t169 = extract<15:8>(v2954)
  t170 = extract<63:56>(v2980)
  t171 = extract<55:48>(v2980)
  t172 = extract<47:40>(v2980)
  t173 = extract<39:32>(v2980)
  t174 = extract<31:24>(v2980)
  t175 = extract<23:16>(v2980)
  t176 = extract<15:8>(v2980)
  t177 = extract<63:56>(v2993)
  t178 = extract<55:48>(v2993)
  t179 = extract<47:40>(v2993)
  t180 = extract<39:32>(v2993)
  t181 = extract<31:24>(v2993)
  t182 = extract<23:16>(v2993)
  t183 = extract<15:8>(v2993)
  t184 = extract<63:56>(v3006)
  t185 = extract<55:48>(v3006)
  t186 = extract<47:40>(v3006)
  t187 = extract<39:32>(v3006)
  t188 = extract<31:24>(v3006)
  t189 = extract<23:16>(v3006)
  t190 = extract<15:8>(v3006)
  t191 = extract<63:56>(v6215)
  t192 = extract<55:48>(v6215)
  t193 = extract<47:40>(v6215)
  t194 = extract<39:32>(v6215)
  t195 = extract<31:24>(v6215)
  t196 = extract<23:16>(v6215)
  t197 = extract<15:8>(v6215)
  t198 = extract<63:56>(v6356)
  t199 = extract<55:48>(v6356)
  t200 = extract<47:40>(v6356)
  t201 = extract<39:32>(v6356)
  t202 = extract<31:24>(v6356)
  t203 = extract<23:16>(v6356)
  t204 = extract<15:8>(v6356)
  t205 = extract<63:56>(v6607)
  t206 = extract<55:48>(v6607)
  t207 = extract<47:40>(v6607)
  t208 = extract<39:32>(v6607)
  t209 = extract<31:24>(v6607)
  t210 = extract<23:16>(v6607)
  t211 = extract<15:8>(v6607)
  t212 = extract<31:0>(v7002)
  t213 = (v6986 - v6979)
  t214 = (extract<31:0>(v7002) + zext<?>(v7021))
  t215 = (v7027 - (v7011 + zext<?>(v7045)))
  t216 = extract<63:56>(v7433)
  t217 = extract<55:48>(v7433)
  t218 = extract<47:40>(v7433)
  t219 = extract<39:32>(v7433)
  t220 = extract<31:24>(v7433)
  t221 = extract<23:16>(v7433)
  t222 = extract<15:8>(v7433)
  t223 = extract<63:56>(v8153)
  t224 = extract<55:48>(v8153)
  t225 = extract<47:40>(v8153)
  t226 = extract<39:32>(v8153)
  t227 = extract<31:24>(v8153)
  t228 = extract<23:16>(v8153)
  t229 = extract<15:8>(v8153)
  t230 = extract<63:56>(v8166)
  t231 = extract<55:48>(v8166)
  t232 = extract<47:40>(v8166)
  t233 = extract<39:32>(v8166)
  t234 = extract<31:24>(v8166)
  t235 = extract<23:16>(v8166)
  t236 = extract<15:8>(v8166)
  t237 = extract<63:56>(v8179)
  t238 = extract<55:48>(v8179)
  t239 = extract<47:40>(v8179)
  t240 = extract<39:32>(v8179)
  t241 = extract<31:24>(v8179)
  t242 = extract<23:16>(v8179)
  t243 = extract<15:8>(v8179)
  t244 = extract<63:56>(v8205)
  t245 = extract<55:48>(v8205)
  t246 = extract<47:40>(v8205)
  t247 = extract<39:32>(v8205)
  t248 = extract<31:24>(v8205)
  t249 = extract<23:16>(v8205)
  t250 = extract<15:8>(v8205)
  t251 = extract<63:56>(v8054)
  t252 = extract<55:48>(v8054)
  t253 = extract<47:40>(v8054)
  t254 = extract<39:32>(v8054)
  t255 = extract<31:24>(v8054)
  t256 = extract<23:16>(v8054)
  t257 = extract<15:8>(v8054)
  t258 = extract<63:56>(v8561)
  t259 = extract<55:48>(v8561)
  t260 = extract<47:40>(v8561)
  t261 = extract<39:32>(v8561)
  t262 = extract<31:24>(v8561)
  t263 = extract<23:16>(v8561)
  t264 = extract<15:8>(v8561)
  t265 = extract<63:56>(v8569)
  t266 = extract<55:48>(v8569)
  t267 = extract<47:40>(v8569)
  t268 = extract<39:32>(v8569)
  t269 = extract<31:24>(v8569)
  t270 = extract<23:16>(v8569)
  t271 = extract<15:8>(v8569)
  t272 = extract<63:56>(v8601)
  t273 = extract<55:48>(v8601)
  t274 = extract<47:40>(v8601)
  t275 = extract<39:32>(v8601)
  t276 = extract<31:24>(v8601)
  t277 = extract<23:16>(v8601)
  t278 = extract<15:8>(v8601)
  t279 = extract<7:0>(v8747)
  t280 = (0x2 * extract<7:0>(v8747))
  t281 = (0x3 * extract<7:0>(v8747))
  t282 = (0x4 * extract<7:0>(v8747))
  t283 = (0x5 * extract<7:0>(v8747))
  t284 = (0x6 * extract<7:0>(v8747))
  t285 = (0x7 * extract<7:0>(v8747))
  t286 = (0x8 * extract<7:0>(v8747))
  t287 = (0x9 * extract<7:0>(v8747))
  t288 = (0xa * extract<7:0>(v8747))
  t289 = (0xb * extract<7:0>(v8747))
  t290 = (0xc * extract<7:0>(v8747))
  t291 = (0xd * extract<7:0>(v8747))
  t292 = (0xe * extract<7:0>(v8747))
  t293 = (0xf * extract<7:0>(v8747))
  t294 = (0x10 * extract<7:0>(v8747))
  t295 = (0x11 * extract<7:0>(v8747))
  t296 = (0x12 * extract<7:0>(v8747))
  t297 = (0x13 * extract<7:0>(v8747))
  t298 = (0x14 * extract<7:0>(v8747))
  t299 = (0x15 * extract<7:0>(v8747))
  t300 = (0x16 * extract<7:0>(v8747))
  t301 = (0x17 * extract<7:0>(v8747))
  t302 = (0x18 * extract<7:0>(v8747))
  t303 = (0x19 * extract<7:0>(v8747))
  t304 = (0x1a * extract<7:0>(v8747))
  t305 = (0x1b * extract<7:0>(v8747))
  t306 = (0x1c * extract<7:0>(v8747))
  t307 = (0x1d * extract<7:0>(v8747))
  t308 = (0x1e * extract<7:0>(v8747))
  t309 = (0x1f * extract<7:0>(v8747))
  t310 = (0x20 * extract<7:0>(v8747))
  t311 = (0x21 * extract<7:0>(v8747))
  t312 = (0x22 * extract<7:0>(v8747))
  t313 = (0x23 * extract<7:0>(v8747))
  t314 = (0x24 * extract<7:0>(v8747))
  t315 = (0x25 * extract<7:0>(v8747))
  t316 = (0x26 * extract<7:0>(v8747))
  t317 = (0x27 * extract<7:0>(v8747))
  t318 = (0x28 * extract<7:0>(v8747))
  t319 = (0x29 * extract<7:0>(v8747))
  t320 = (0x2a * extract<7:0>(v8747))
  t321 = (0x2b * extract<7:0>(v8747))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425cdfe5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d23801: mov rbp, rsp
    rbp = v2770;

    // 0x141d2380b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d23816: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d2381f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d23828: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141d23831: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141d23839: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141d23864: mov rbx, rcx
    rbx = v2879;

    // 0x141d2387b: mov rax, rsi
    rax = v2844;

    // 0x141d2387e: mov r15, rsi
    r15 = v2844;

    // 0x141d23898: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141d238a8: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141d238b0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141d238bf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141d238ce: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141d238dd: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141d238ec: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141d2398b: mov rdi, rdx
    rdi = v3175;

    // 0x141d239a8: mov rcx, rdi
    rcx = v3183;

    // 0x141d239ab: mov r9, rdi
    r9 = v3183;

    // 0x141d239cd: mov rdx, rsi
    rdx = v2952;

    // 0x141d239d7: mov r11, rsi
    r11 = v2952;

    // 0x141d23a76: imul rax, rsi
    rax = v3447;

    // 0x141d23ada: mov r10, r15
    r10 = v3555;

    // 0x141d23ae0: mov rcx, r10
    rcx = v3559;

    // 0x141d23b04: mov rdi, r14
    rdi = v3506;

    // 0x141d23b07: mov rdx, r14
    rdx = v3506;

    // 0x141d23b0a: xor rdi, r13
    rdi = v3598;

    // 0x141d23b11: mov rcx, rdi
    rcx = v3611;

    // 0x141d23b18: mov r14, rdi
    r14 = v3611;

    // 0x141d23b2f: mov rax, rdx
    rax = v3602;

    // 0x141d23b32: xor rax, rsi
    rax = v3647;

    // 0x141d23b39: mov rcx, rax
    rcx = v3658;

    // 0x141d23b40: mov rdi, rax
    rdi = v3658;

    // 0x141d23b58: mov rax, rdi
    rax = v3698;

    // 0x141d23b65: mov rdi, rdx
    rdi = v3602;

    // 0x141d23b68: mov rsi, rdx
    rsi = v3602;

    // 0x141d23b72: xor rdi, r8
    rdi = v3711;

    // 0x141d23b79: mov rcx, rdi
    rcx = v3735;

    // 0x141d23b80: mov r13, rdi
    r13 = v3735;

    // 0x141d23bb2: mov r8, qword ptr [rbp - 0x20]
    r8 = v3415;

    // 0x141d23bb6: imul r9, r8
    r9 = v3538;

    // 0x141d23bc1: or rdx, rcx
    rdx = v3766;

    // 0x141d23bd2: xor rsi, rdx
    rsi = v3850;

    // 0x141d23bd9: mov rcx, rsi
    rcx = v3859;

    // 0x141d23be0: mov r13, rsi
    r13 = v3859;

    // 0x141d23c23: imul r12, rcx
    r12 = v3590;

    // 0x141d23c38: mov r9, qword ptr [rbp - 0x38]
    r9 = v2846;

    // 0x141d23c3f: mov rax, qword ptr [rbp - 0x50]
    rax = v2844;

    // 0x141d23c46: mov rdx, r15
    rdx = v4000;

    // 0x141d23c59: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2967;

    // 0x141d23c6f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2952;

    // 0x141d23c76: mov rsi, r13
    rsi = v4054;

    // 0x141d23c8f: sub rdi, rcx
    rdi = v4083;

    // 0x141d23cbf: mov r11, r8
    r11 = v3811;

    // 0x141d23cc2: imul rdx, r8
    rdx = v4101;

    // 0x141d23cc9: sub rdi, rcx
    rdi = v4150;

    // 0x141d23cdc: mov r10, qword ptr [rbp - 0x30]
    r10 = v3920;

    // 0x141d23ce0: imul r14, r10
    r14 = v4128;

    // 0x141d23cea: add rbx, rcx
    rbx = v4198;

    // 0x141d23cf0: mov r8, qword ptr [rbp - 0x18]
    r8 = v2881;

    // 0x141d23cf8: add rbx, rsi
    rbx = v4214;

    // 0x141d23d08: mov rdx, r15
    rdx = v4000;

    // 0x141d23d27: add rdx, rsi
    rdx = v4238;

    // 0x141d23d4a: imul r14, r11
    r14 = v4306;

    // 0x141d23d51: imul r15, r10
    r15 = v4314;

    // 0x141d23d5f: mov r10, r8
    r10 = v4222;

    // 0x141d23d65: add r14, r15
    r14 = v4360;

    // 0x141d23d89: mov r8, r9
    r8 = v3989;

    // 0x141d23d9c: imul rdx, r11
    rdx = v4417;

    // 0x141d23da0: mov r9, r11
    r9 = v4144;

    // 0x141d23db0: mov r15, r8
    r15 = v4405;

    // 0x141d23ddd: add rcx, rsi
    rcx = v4486;

    // 0x141d23df1: mov r8, qword ptr [rbp - 0x90]
    r8 = v2967;

    // 0x141d23df8: mov r14, r8
    r14 = v4519;

    // 0x141d23dfb: xor r14, rdx
    r14 = v4517;

    // 0x141d23e02: mov rcx, r14
    rcx = v4530;

    // 0x141d23e09: mov rax, r14
    rax = v4530;

    // 0x141d23e1d: mov rdi, r8
    rdi = v4519;

    // 0x141d23e20: xor rdi, rsi
    rdi = v4559;

    // 0x141d23e27: mov rcx, rdi
    rcx = v4570;

    // 0x141d23e2e: mov r12, rdi
    r12 = v4570;

    // 0x141d23e59: mov r11, qword ptr [rbp - 0x48]
    r11 = v4032;

    // 0x141d23e6b: add rsi, r13
    rsi = v4633;

    // 0x141d23e6e: mov rdx, r15
    rdx = v4440;

    // 0x141d23e7a: imul rsi, rcx
    rsi = v4635;

    // 0x141d23e92: mov r14, r8
    r14 = v4519;

    // 0x141d23e95: xor r14, rsi
    r14 = v4695;

    // 0x141d23e9c: mov rcx, r14
    rcx = v4706;

    // 0x141d23ea3: mov rdi, r14
    rdi = v4706;

    // 0x141d23ede: mov rsi, r8
    rsi = v4519;

    // 0x141d23ee1: xor rsi, rax
    rsi = v4780;

    // 0x141d23ee8: mov rcx, rsi
    rcx = v4791;

    // 0x141d23eef: mov rdi, rsi
    rdi = v4791;

    // 0x141d23f10: mov r9, qword ptr [rbp - 0x28]
    r9 = v3968;

    // 0x141d23f22: mov rsi, r11
    rsi = v4627;

    // 0x141d23f40: mov rax, r8
    rax = v4519;

    // 0x141d23f43: xor rax, rdi
    rax = v4883;

    // 0x141d23f4a: mov rcx, rax
    rcx = v4894;

    // 0x141d23f51: mov r14, rax
    r14 = v4894;

    // 0x141d23f65: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3415;

    // 0x141d23fa4: mov r8, rcx
    r8 = v4985;

    // 0x141d23fb5: mov rax, r10
    rax = v4977;

    // 0x141d23fb8: xor rax, rdx
    rax = v5005;

    // 0x141d23fbf: mov rcx, rax
    rcx = v5016;

    // 0x141d23fc6: mov r9, rax
    r9 = v5016;

    // 0x141d23fdd: mov rdi, r10
    rdi = v4977;

    // 0x141d23fe0: mov r11, r10
    r11 = v4977;

    // 0x141d23fe3: xor rdi, rax
    rdi = v5052;

    // 0x141d23fea: mov rcx, rdi
    rcx = v5065;

    // 0x141d23ff1: mov r10, rdi
    r10 = v5065;

    // 0x141d2400a: mov r12, qword ptr [rbp - 0x18]
    r12 = v2881;

    // 0x141d24014: sub r13, r15
    r13 = v4687;

    // 0x141d24055: mov rdi, r11
    rdi = v5056;

    // 0x141d24058: mov rax, r11
    rax = v5056;

    // 0x141d2405b: xor rdi, rdx
    rdi = v5195;

    // 0x141d24062: mov rcx, rdi
    rcx = v5208;

    // 0x141d24069: mov r10, rdi
    r10 = v5208;

    // 0x141d240a5: mov rdi, rax
    rdi = v5199;

    // 0x141d240a8: mov rdx, rax
    rdx = v5199;

    // 0x141d240b2: xor rdi, r8
    rdi = v5291;

    // 0x141d240b9: mov rcx, rdi
    rcx = v5315;

    // 0x141d240c0: mov r10, rdi
    r10 = v5315;

    // 0x141d240f5: mov r11, rax
    r11 = v5393;

    // 0x141d24102: xor rdx, rax
    rdx = v5402;

    // 0x141d24109: mov rcx, rdx
    rcx = v5411;

    // 0x141d24110: mov r10, rdx
    r10 = v5411;

    // 0x141d2412b: mov r9, qword ptr [rbp - 0x30]
    r9 = v3920;

    // 0x141d2413c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3602;

    // 0x141d24143: xor rdi, rax
    rdi = v5478;

    // 0x141d2414a: mov rcx, rdi
    rcx = v5489;

    // 0x141d24151: mov rdx, rdi
    rdx = v5489;

    // 0x141d2416a: sub r13, r14
    r13 = v5124;

    // 0x141d24188: sub r13, rax
    r13 = v5588;

    // 0x141d24198: add rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x141d241a3: add rsi, r15
    rsi = v5622;

    // 0x141d241a6: add rsi, r14
    rsi = v5630;

    // 0x141d241a9: add rsi, rax
    rsi = v5638;

    // 0x141d241c1: add rax, rcx
    rax = v5656;

    // 0x141d241d2: mov r14, qword ptr [rbp - 0x38]
    r14 = v2846;

    // 0x141d2420b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2805;

    // 0x141d2420f: sub rdi, rdx
    rdi = t1;

    // 0x141d2421b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4962;

    // 0x141d24222: mov rsi, rbx
    rsi = v5791;

    // 0x141d24228: mov rcx, rdi
    rcx = v5766;

    // 0x141d2422b: mov r13, qword ptr [rbp - 0x48]
    r13 = v4032;

    // 0x141d24233: add rdx, rcx
    rdx = v5757;

    // 0x141d24239: mov r12, qword ptr [rbp - 0x58]
    r12 = v4647;

    // 0x141d2423d: imul rsi, r12
    rsi = v5818;

    // 0x141d24241: add rcx, rsi
    rcx = v5828;

    // 0x141d24244: mov r10, rsi
    r10 = v5828;

    // 0x141d24247: sub rdi, rcx
    rdi = t2;

    // 0x141d2424a: mov rsi, rdi
    rsi = v5842;

    // 0x141d2424d: mov r8, rdi
    r8 = v5842;

    // 0x141d24250: mov rax, qword ptr [rbp - 0x28]
    rax = v4985;

    // 0x141d24261: mov rdi, rbx
    rdi = v5791;

    // 0x141d2426a: sub rdi, rsi
    rdi = v5886;

    // 0x141d24273: mov rcx, r8
    rcx = v5852;

    // 0x141d24276: sub rcx, rsi
    rcx = v5918;

    // 0x141d24279: add r10, rsi
    r10 = v5856;

    // 0x141d24281: sub rcx, rdi
    rcx = v5920;

    // 0x141d24284: add r10, rdi
    r10 = v5936;

    // 0x141d24287: mov rdx, r11
    rdx = v5400;

    // 0x141d2428a: or rdx, r9
    rdx = v5471;

    // 0x141d24291: mov r11, rdx
    r11 = v5958;

    // 0x141d24294: add r10, rcx
    r10 = v5965;

    // 0x141d242ab: mov r8, qword ptr [rbp - 0x78]
    r8 = v2818;

    // 0x141d242af: sub r8, rcx
    r8 = t3;

    // 0x141d242bc: add r8, rsi
    r8 = t4;

    // 0x141d242bf: mov rdi, r8
    rdi = v6011;

    // 0x141d242c6: add rcx, rdi
    rcx = v5992;

    // 0x141d242c9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2935;

    // 0x141d242cd: mov rdx, rbx
    rdx = v6033;

    // 0x141d242d0: sub rdx, rcx
    rdx = t5;

    // 0x141d242d3: add rdx, rsi
    rdx = t6;

    // 0x141d242d6: imul rdx, r12
    rdx = v6045;

    // 0x141d242da: add rdi, rdx
    rdi = v6053;

    // 0x141d242dd: sub r8, rdi
    r8 = t7;

    // 0x141d242e0: mov rdi, r8
    rdi = v6065;

    // 0x141d242e7: mov r13, rax
    r13 = v5854;

    // 0x141d242f7: sub rbx, r9
    rbx = t8;

    // 0x141d2430a: sub r9, rdx
    r9 = t9;

    // 0x141d2430d: sub r9, rdi
    r9 = v6116;

    // 0x141d2431a: add rsi, r9
    rsi = t10;

    // 0x141d2431d: add rdx, rcx
    rdx = t11;

    // 0x141d24320: sub r8, rdi
    r8 = v6065;

    // 0x141d24323: add rdx, rdi
    rdx = v6142;

    // 0x141d24326: mov r12, qword ptr [rbp - 0x10]
    r12 = v5142;

    // 0x141d2432e: sub r8, rsi
    r8 = v6150;

    // 0x141d24331: add rdx, rsi
    rdx = v6158;

    // 0x141d2433e: add rcx, rdx
    rcx = t12;

    // 0x141d24341: mov rdx, r11
    rdx = v5969;

    // 0x141d2434c: add rcx, r8
    rcx = v6190;

    // 0x141d24353: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2831;

    // 0x141d24357: mov r11, qword ptr [rbp - 0x50]
    r11 = v2844;

    // 0x141d2435b: sub rcx, r11
    rcx = t13;

    // 0x141d2435e: sub rcx, r15
    rcx = t14;

    // 0x141d2436b: add rax, rcx
    rax = t15;

    // 0x141d2436e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4032;

    // 0x141d24372: mov rcx, rsi
    rcx = v6264;

    // 0x141d24375: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4647;

    // 0x141d24379: or rcx, rdi
    rcx = v6268;

    // 0x141d2437c: or rcx, r12
    rcx = v6270;

    // 0x141d2437f: mov r8, r13
    r8 = v6079;

    // 0x141d24382: or rcx, r13
    rcx = v6277;

    // 0x141d24385: or rcx, rdx
    rcx = v6286;

    // 0x141d24388: imul rcx, rax
    rcx = v6256;

    // 0x141d2438c: mov r14, rcx
    r14 = v6300;

    // 0x141d24399: add rax, rbx
    rax = t16;

    // 0x141d2439c: mov cl, byte ptr [rbp - 1]
    rcx = t17;

    // 0x141d2439f: or cl, byte ptr [rbp - 2]
    rcx = t18;

    // 0x141d243ac: or rcx, rdx
    rcx = v6338;

    // 0x141d243af: imul rcx, rax
    rcx = v6308;

    // 0x141d243b3: add r10, rcx
    r10 = t19;

    // 0x141d243ce: mov r13, rsi
    r13 = v6264;

    // 0x141d243da: or rdx, r8
    rdx = v6396;

    // 0x141d243e4: mov rdi, rdx
    rdi = v6403;

    // 0x141d243e7: or rdi, r12
    rdi = v6421;

    // 0x141d243ea: or rdi, qword ptr [rbp - 0x20]
    rdi = v6423;

    // 0x141d243ee: imul rdi, r11
    rdi = v6236;

    // 0x141d24414: mov r10, qword ptr [rbp - 0x88]
    r10 = v3602;

    // 0x141d2441b: mov r8, r10
    r8 = v6468;

    // 0x141d2441e: xor r8, rax
    r8 = v6466;

    // 0x141d24425: mov rcx, r8
    rcx = v6479;

    // 0x141d2442c: mov rsi, r8
    rsi = v6479;

    // 0x141d24443: xor r10, r8
    r10 = v6515;

    // 0x141d2444a: mov rcx, r10
    rcx = v6524;

    // 0x141d24451: mov r9, r10
    r9 = v6524;

    // 0x141d2448a: mov r15, qword ptr [rbp - 0x18]
    r15 = v5738;

    // 0x141d2448e: add r14, r15
    r14 = t20;

    // 0x141d2449e: mov rax, r11
    rax = v6236;

    // 0x141d244ae: mov rsi, r11
    rsi = v6236;

    // 0x141d244b7: mov r9, rsi
    r9 = v6650;

    // 0x141d244c4: mov rsi, r10
    rsi = v6597;

    // 0x141d244e6: mov r8, r11
    r8 = v6236;

    // 0x141d24529: or rcx, rbx
    rcx = v6837;

    // 0x141d2452c: mov rax, r11
    rax = v6236;

    // 0x141d24548: add rax, rdx
    rax = v6454;

    // 0x141d24552: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4962;

    // 0x141d24559: mov rcx, r9
    rcx = v6898;

    // 0x141d2455c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2993;

    // 0x141d24563: or rcx, r8
    rcx = v6902;

    // 0x141d24566: lea rax, [r9 + r8]
    rax = v6902;

    // 0x141d2456a: mov rdx, rax
    rdx = v6911;

    // 0x141d24570: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2846;

    // 0x141d2457a: mov rsi, r15
    rsi = v6605;

    // 0x141d24580: mov r15, qword ptr [rbp - 0x98]
    r15 = v2954;

    // 0x141d24587: sub r15, rsi
    r15 = t21;

    // 0x141d2458a: mov rcx, r15
    rcx = v6951;

    // 0x141d24591: add rsi, rcx
    rsi = v6942;

    // 0x141d24594: mov r11, rsi
    r11 = v6965;

    // 0x141d245a1: mov rdi, r8
    rdi = v6902;

    // 0x141d245a4: and rdi, rsi
    rdi = t22;

    // 0x141d245a7: and rdx, rsi
    rdx = t23;

    // 0x141d245aa: mov r13, r9
    r13 = v6898;

    // 0x141d245b1: shr r8, 0x29
    r8 = t24;

    // 0x141d245b8: or ebx, r8d
    rbx = t25;

    // 0x141d245be: adc r13d, r8d
    r13 = t26;

    // 0x141d245c7: sbb r13d, ebx
    r13 = t27;

    // 0x141d245ca: shl r13, 0x29
    r13 = t28;

    // 0x141d245ce: or r13, rax
    r13 = v7060;

    // 0x141d245d1: sub r15, rcx
    r15 = v6951;

    // 0x141d245d4: mov rcx, r9
    rcx = v6898;

    // 0x141d245f8: or rdx, rsi
    rdx = v7120;

    // 0x141d24602: mov r10, r13
    r10 = v7067;

    // 0x141d24609: sub r10, r11
    r10 = t29;

    // 0x141d2460c: imul r10, qword ptr [rbp - 0x58]
    r10 = v7160;

    // 0x141d24611: sub r15, r10
    r15 = t30;

    // 0x141d24614: mov r9, r15
    r9 = v7172;

    // 0x141d2461c: add r11, r10
    r11 = t31;

    // 0x141d2461f: add r11, r9
    r11 = v7186;

    // 0x141d2467b: add rdx, rax
    rdx = v7352;

    // 0x141d2467e: sub rdx, r10
    rdx = t32;

    // 0x141d24681: sub rdx, r9
    rdx = v7383;

    // 0x141d24684: sub r15, r9
    r15 = v7172;

    // 0x141d24687: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5142;

    // 0x141d2468f: add r11, rdx
    r11 = v7194;

    // 0x141d24692: sub r15, rdx
    r15 = v7399;

    // 0x141d2469a: add r15, r11
    r15 = v7413;

    // 0x141d246ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2967;

    // 0x141d246b5: mov rax, rcx
    rax = v7454;

    // 0x141d246bc: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6403;

    // 0x141d246c7: mov r8, rcx
    r8 = v7454;

    // 0x141d246e0: add r9, rax
    r9 = v7458;

    // 0x141d246ef: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3183;

    // 0x141d246f6: add rcx, rax
    rcx = v7500;

    // 0x141d246f9: add rcx, rsi
    rcx = v7502;

    // 0x141d24700: mov rdi, rsi
    rdi = v7472;

    // 0x141d24703: sub rdi, rcx
    rdi = v7522;

    // 0x141d24706: add rdi, r8
    rdi = v7496;

    // 0x141d24709: add rsi, rax
    rsi = v7492;

    // 0x141d2470c: add r9, rcx
    r9 = v7518;

    // 0x141d2470f: sub rsi, rcx
    rsi = v7540;

    // 0x141d24735: add r9, rdi
    r9 = v7583;

    // 0x141d2473e: mov rax, qword ptr [rbp - 0x50]
    rax = v2844;

    // 0x141d24747: mov r10, rcx
    r10 = v7575;

    // 0x141d24766: mov r15, qword ptr [rbp - 0x128]
    r15 = v4368;

    // 0x141d2476d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4498;

    // 0x141d24778: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6650;

    // 0x141d247c9: or rax, r10
    rax = v7784;

    // 0x141d247d0: sub rsi, rdi
    rsi = v7556;

    // 0x141d247d3: add rsi, rax
    rsi = v7805;

    // 0x141d247d6: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5471;

    // 0x141d247de: add rsi, r9
    rsi = v7587;

    // 0x141d247e7: mov r9, qword ptr [rbp - 0x138]
    r9 = v2980;

    // 0x141d247ee: mov r8, qword ptr [rbp - 0x88]
    r8 = v3602;

    // 0x141d247f5: sub r9, r8
    r9 = v7848;

    // 0x141d247fb: mov r15, qword ptr [rbp - 0x48]
    r15 = v4032;

    // 0x141d24807: mov r12, qword ptr [rbp - 0x28]
    r12 = v4985;

    // 0x141d2480b: or rax, r12
    rax = v7880;

    // 0x141d2480e: mov rdx, r9
    rdx = v7852;

    // 0x141d24815: mov r10, qword ptr [rbp - 0x148]
    r10 = v3006;

    // 0x141d2481c: mov rdi, r10
    rdi = v7895;

    // 0x141d2481f: sub rdi, r8
    rdi = v7897;

    // 0x141d24822: add r8, rdx
    r8 = v7891;

    // 0x141d24825: sub rdi, rdx
    rdi = v7899;

    // 0x141d24828: sub r9, rdx
    r9 = v7852;

    // 0x141d2482b: mov rdx, r9
    rdx = v7923;

    // 0x141d2482e: mov r14, qword ptr [rbp - 0x10]
    r14 = v5142;

    // 0x141d24836: add r8, rdi
    r8 = v7935;

    // 0x141d24839: sub rdx, rdi
    rdx = v7931;

    // 0x141d2483c: mov r11, qword ptr [rbp - 0x40]
    r11 = v5969;

    // 0x141d24844: add rdx, r8
    rdx = v7939;

    // 0x141d24847: mov r8, rdx
    r8 = v7961;

    // 0x141d24858: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2993;

    // 0x141d2485f: sub r9, r13
    r9 = t33;

    // 0x141d24866: sub rdx, r13
    rdx = t34;

    // 0x141d24869: sub rdx, rax
    rdx = v7994;

    // 0x141d24876: add rdi, rdx
    rdi = t35;

    // 0x141d24879: lea rdx, [rax + r13]
    rdx = v7067;

    // 0x141d2487d: sub r9, rax
    r9 = v7982;

    // 0x141d24884: add rdx, rdi
    rdx = v8020;

    // 0x141d24887: sub r9, rdi
    r9 = v8022;

    // 0x141d2488e: add r9, rdx
    r9 = v8034;

    // 0x141d24894: mov r13, r12
    r13 = v7880;

    // 0x141d2489a: mov rax, r10
    rax = v7895;

    // 0x141d2489d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5199;

    // 0x141d248a4: sub rax, rdx
    rax = v8078;

    // 0x141d248a7: or rcx, r11
    rcx = v7955;

    // 0x141d248ae: add rcx, rdx
    rcx = v8080;

    // 0x141d248b1: mov rax, qword ptr [rbp - 0x108]
    rax = v5364;

    // 0x141d248c6: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x141d248cd: mov r10, qword ptr [rbp - 0x60]
    r10 = v5679;

    // 0x141d248d5: mov rax, qword ptr [rbp - 0xf0]
    rax = v5971;

    // 0x141d248e1: mov rax, qword ptr [rbp - 0x78]
    rax = v6215;

    // 0x141d248ea: mov rax, qword ptr [rbp - 0xe8]
    rax = v6607;

    // 0x141d248f6: mov rax, qword ptr [rbp - 0x80]
    rax = v6356;

    // 0x141d24902: mov rax, qword ptr [rbp - 0xe0]
    rax = v6879;

    // 0x141d24911: mov rax, qword ptr [rbp - 0x98]
    rax = v7433;

    // 0x141d24940: setne al
    rax = t36;

    // 0x141d24943: or al, byte ptr [rbp - 2]
    rax = t36;

    // 0x141d24949: or rax, rbx
    rax = v8271;

    // 0x141d24956: imul rcx, rax
    rcx = v8280;

    // 0x141d24985: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5529;

    // 0x141d24989: sub rsi, rax
    rsi = v8321;

    // 0x141d2499d: add rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x141d249b1: add rdx, rcx
    rdx = v8355;

    // 0x141d249d2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4647;

    // 0x141d249d6: or rcx, r13
    rcx = v8398;

    // 0x141d249e3: add rax, rdi
    rax = v8407;

    // 0x141d249e6: imul rcx, rax
    rcx = v8409;

    // 0x141d249ed: mov rdx, rcx
    rdx = v8417;

    // 0x141d24a01: mov rcx, r15
    rcx = v7862;

    // 0x141d24a12: sub rdi, rax
    rdi = v8421;

    // 0x141d24a1c: add rcx, qword ptr [rbp - 0xb0]
    rcx = v2952;

    // 0x141d24a26: add rcx, rax
    rcx = v8481;

    // 0x141d24a29: add rcx, rdi
    rcx = v8489;

    // 0x141d24a43: pop rbp
    rbp = v2057;

    // 0x14048c923: mov rsp, r12
    rsp = v8125;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8140;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8153;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8166;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8179;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8205;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7831;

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
    rbx = v7969;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8054;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8101;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8555;

    // 0x14014ff7b: mov rax, rcx
    rax = v8549;

    // 0x14014ff88: mov r10, rsi
    r10 = v8683;

    // 0x14014ff8b: imul r10, r8
    r10 = t37;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8691;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t38;

    // 0x14014ff96: mov rcx, r10
    rcx = v8691;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t39;

    // 0x14014ff9d: shr rbx, cl
    rbx = t40;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8605;

    // 0x14014ffa3: xor rbx, r10
    rbx = t41;

    // 0x14014ffa6: imul rbx, r8
    rbx = t42;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t43;

    // 0x14014ffb1: or rax, r9
    rax = v8579;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t44;

    // 0x14014ffc9: neg rcx
    rcx = t45;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t46;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t47;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t48;

    // 0x14014fff8: imul rdx, rbx
    rdx = t49;

    // 0x140150003: sub r9, rdx
    r9 = t50;

    // 0x140150006: mov rdx, rax
    rdx = v8747;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t51;
    *(uint8_t*)0x7fff001fee4e = t52;
    *(uint8_t*)0x7fff001fee4d = t53;
    *(uint8_t*)0x7fff001fee4c = t54;
    *(uint8_t*)0x7fff001fee4b = t55;
    *(uint8_t*)0x7fff001fee4a = t56;
    *(uint8_t*)0x7fff001fee49 = t57;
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
    *(uint8_t*)0x7fff001fee77 = t58;
    *(uint8_t*)0x7fff001fee76 = t59;
    *(uint8_t*)0x7fff001fee75 = t60;
    *(uint8_t*)0x7fff001fee74 = t61;
    *(uint8_t*)0x7fff001fee73 = t62;
    *(uint8_t*)0x7fff001fee72 = t63;
    *(uint8_t*)0x7fff001fee71 = t64;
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
    *(uint8_t*)0x7fff001fee97 = t65;
    *(uint8_t*)0x7fff001fee96 = t66;
    *(uint8_t*)0x7fff001fee95 = t67;
    *(uint8_t*)0x7fff001fee94 = t68;
    *(uint8_t*)0x7fff001fee93 = t69;
    *(uint8_t*)0x7fff001fee92 = t70;
    *(uint8_t*)0x7fff001fee91 = t71;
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
    *(uint8_t*)0x7fff001feecf = t72;
    *(uint8_t*)0x7fff001feece = t73;
    *(uint8_t*)0x7fff001feecd = t74;
    *(uint8_t*)0x7fff001feecc = t75;
    *(uint8_t*)0x7fff001feecb = t76;
    *(uint8_t*)0x7fff001feeca = t77;
    *(uint8_t*)0x7fff001feec9 = t78;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t79;
    *(uint8_t*)0x7fff001fee26 = t80;
    *(uint8_t*)0x7fff001fee25 = t81;
    *(uint8_t*)0x7fff001fee24 = t82;
    *(uint8_t*)0x7fff001fee23 = t83;
    *(uint8_t*)0x7fff001fee22 = t84;
    *(uint8_t*)0x7fff001fee21 = t85;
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
    *(uint8_t*)0x7fff001fef2f = t86;
    *(uint8_t*)0x7fff001fef2e = t87;
    *(uint8_t*)0x7fff001fef2d = t88;
    *(uint8_t*)0x7fff001fef2c = t89;
    *(uint8_t*)0x7fff001fef2b = t90;
    *(uint8_t*)0x7fff001fef2a = t91;
    *(uint8_t*)0x7fff001fef29 = t92;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t93;
    *(uint8_t*)0x7fff001fef3e = t94;
    *(uint8_t*)0x7fff001fef3d = t95;
    *(uint8_t*)0x7fff001fef3c = t96;
    *(uint8_t*)0x7fff001fef3b = t97;
    *(uint8_t*)0x7fff001fef3a = t98;
    *(uint8_t*)0x7fff001fef39 = t99;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t100;
    *(uint8_t*)0x7fff001fef46 = t101;
    *(uint8_t*)0x7fff001fef45 = t102;
    *(uint8_t*)0x7fff001fef44 = t103;
    *(uint8_t*)0x7fff001fef43 = t104;
    *(uint8_t*)0x7fff001fef42 = t105;
    *(uint8_t*)0x7fff001fef41 = t106;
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
    *(uint8_t*)0x7fff001fef67 = t107;
    *(uint8_t*)0x7fff001fef66 = t108;
    *(uint8_t*)0x7fff001fef65 = t109;
    *(uint8_t*)0x7fff001fef64 = t110;
    *(uint8_t*)0x7fff001fef63 = t111;
    *(uint8_t*)0x7fff001fef62 = t112;
    *(uint8_t*)0x7fff001fef61 = t113;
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
    *(uint8_t*)0x7fff001fef97 = t114;
    *(uint8_t*)0x7fff001fef96 = t115;
    *(uint8_t*)0x7fff001fef95 = t116;
    *(uint8_t*)0x7fff001fef94 = t117;
    *(uint8_t*)0x7fff001fef93 = t118;
    *(uint8_t*)0x7fff001fef92 = t119;
    *(uint8_t*)0x7fff001fef91 = t120;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t121;
    *(uint8_t*)0x7fff001fef9e = t122;
    *(uint8_t*)0x7fff001fef9d = t123;
    *(uint8_t*)0x7fff001fef9c = t124;
    *(uint8_t*)0x7fff001fef9b = t125;
    *(uint8_t*)0x7fff001fef9a = t126;
    *(uint8_t*)0x7fff001fef99 = t127;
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
    *(uint8_t*)0x7fff001fefb7 = t128;
    *(uint8_t*)0x7fff001fefb6 = t129;
    *(uint8_t*)0x7fff001fefb5 = t130;
    *(uint8_t*)0x7fff001fefb4 = t131;
    *(uint8_t*)0x7fff001fefb3 = t132;
    *(uint8_t*)0x7fff001fefb2 = t133;
    *(uint8_t*)0x7fff001fefb1 = t134;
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

    // 0x1403b9570: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425cdff6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425ce007: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d23800: push rbp
    *(uint8_t*)0x7fff001fee37 = t107;
    *(uint8_t*)0x7fff001fee36 = t108;
    *(uint8_t*)0x7fff001fee35 = t109;
    *(uint8_t*)0x7fff001fee34 = t110;
    *(uint8_t*)0x7fff001fee33 = t111;
    *(uint8_t*)0x7fff001fee32 = t112;
    *(uint8_t*)0x7fff001fee31 = t113;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d2380f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x97;
    *(uint8_t*)0x7fff001fed7e = 0xe0;
    *(uint8_t*)0x7fff001fed7d = 0xe2;
    *(uint8_t*)0x7fff001fed7c = 0x65;
    *(uint8_t*)0x7fff001fed7b = 0x5a;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0xc6;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x141d2381b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t135;
    *(uint8_t*)0x7fff001fedf6 = t136;
    *(uint8_t*)0x7fff001fedf5 = t137;
    *(uint8_t*)0x7fff001fedf4 = t138;
    *(uint8_t*)0x7fff001fedf3 = t139;
    *(uint8_t*)0x7fff001fedf2 = t140;
    *(uint8_t*)0x7fff001fedf1 = t141;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141d23824: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t142;
    *(uint8_t*)0x7fff001fedbe = t143;
    *(uint8_t*)0x7fff001fedbd = t144;
    *(uint8_t*)0x7fff001fedbc = t145;
    *(uint8_t*)0x7fff001fedbb = t146;
    *(uint8_t*)0x7fff001fedba = t147;
    *(uint8_t*)0x7fff001fedb9 = t148;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x141d2382d: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t149;
    *(uint8_t*)0x7fff001fedb6 = t150;
    *(uint8_t*)0x7fff001fedb5 = t151;
    *(uint8_t*)0x7fff001fedb4 = t152;
    *(uint8_t*)0x7fff001fedb3 = t153;
    *(uint8_t*)0x7fff001fedb2 = t154;
    *(uint8_t*)0x7fff001fedb1 = t155;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141d2384b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfedfd116e036e7a9;

    // 0x141d2384e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141d2385e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfedfd116e036e7aa;

    // 0x141d23881: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x141d238a0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t156;
    *(uint8_t*)0x7fff001fedc6 = t157;
    *(uint8_t*)0x7fff001fedc5 = t158;
    *(uint8_t*)0x7fff001fedc4 = t159;
    *(uint8_t*)0x7fff001fedc3 = t160;
    *(uint8_t*)0x7fff001fedc2 = t161;
    *(uint8_t*)0x7fff001fedc1 = t162;
    *(uint64_t*)0x7fff001fedc0 = v2935;

    // 0x141d238b8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t163;
    *(uint8_t*)0x7fff001fed9e = t164;
    *(uint8_t*)0x7fff001fed9d = t165;
    *(uint8_t*)0x7fff001fed9c = t166;
    *(uint8_t*)0x7fff001fed9b = t167;
    *(uint8_t*)0x7fff001fed9a = t168;
    *(uint8_t*)0x7fff001fed99 = t169;
    *(uint64_t*)0x7fff001fed98 = v2954;

    // 0x141d238c7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2967;

    // 0x141d238d6: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t170;
    *(uint8_t*)0x7fff001fecfe = t171;
    *(uint8_t*)0x7fff001fecfd = t172;
    *(uint8_t*)0x7fff001fecfc = t173;
    *(uint8_t*)0x7fff001fecfb = t174;
    *(uint8_t*)0x7fff001fecfa = t175;
    *(uint8_t*)0x7fff001fecf9 = t176;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x141d238e5: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t177;
    *(uint8_t*)0x7fff001fed8e = t178;
    *(uint8_t*)0x7fff001fed8d = t179;
    *(uint8_t*)0x7fff001fed8c = t180;
    *(uint8_t*)0x7fff001fed8b = t181;
    *(uint8_t*)0x7fff001fed8a = t182;
    *(uint8_t*)0x7fff001fed89 = t183;
    *(uint64_t*)0x7fff001fed88 = v2993;

    // 0x141d238f4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t184;
    *(uint8_t*)0x7fff001fecee = t185;
    *(uint8_t*)0x7fff001feced = t186;
    *(uint8_t*)0x7fff001fecec = t187;
    *(uint8_t*)0x7fff001feceb = t188;
    *(uint8_t*)0x7fff001fecea = t189;
    *(uint8_t*)0x7fff001fece9 = t190;
    *(uint64_t*)0x7fff001fece8 = v3006;

    // 0x141d238fb: mov qword ptr [rdx + r14], r11
    *(uint8_t*)0x7fff001fecdf = t149;
    *(uint8_t*)0x7fff001fecde = t150;
    *(uint8_t*)0x7fff001fecdd = t151;
    *(uint8_t*)0x7fff001fecdc = t152;
    *(uint8_t*)0x7fff001fecdb = t153;
    *(uint8_t*)0x7fff001fecda = t154;
    *(uint8_t*)0x7fff001fecd9 = t155;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x141d23920: mov qword ptr [rdx + r14], r10
    *(uint8_t*)0x7fff001fecdf = t156;
    *(uint8_t*)0x7fff001fecde = t157;
    *(uint8_t*)0x7fff001fecdd = t158;
    *(uint8_t*)0x7fff001fecdc = t159;
    *(uint8_t*)0x7fff001fecdb = t160;
    *(uint8_t*)0x7fff001fecda = t161;
    *(uint8_t*)0x7fff001fecd9 = t162;
    *(uint64_t*)0x7fff001fecd8 = v2935;

    // 0x141d23945: mov qword ptr [rdx + r14], r9
    *(uint8_t*)0x7fff001fecdf = t177;
    *(uint8_t*)0x7fff001fecde = t178;
    *(uint8_t*)0x7fff001fecdd = t179;
    *(uint8_t*)0x7fff001fecdc = t180;
    *(uint8_t*)0x7fff001fecdb = t181;
    *(uint8_t*)0x7fff001fecda = t182;
    *(uint8_t*)0x7fff001fecd9 = t183;
    *(uint64_t*)0x7fff001fecd8 = v2993;

    // 0x141d2396a: mov qword ptr [rdx + r14], rdi
    *(uint8_t*)0x7fff001fecdf = t170;
    *(uint8_t*)0x7fff001fecde = t171;
    *(uint8_t*)0x7fff001fecdd = t172;
    *(uint8_t*)0x7fff001fecdc = t173;
    *(uint8_t*)0x7fff001fecdb = t174;
    *(uint8_t*)0x7fff001fecda = t175;
    *(uint8_t*)0x7fff001fecd9 = t176;
    *(uint64_t*)0x7fff001fecd8 = v2980;

    // 0x141d239ae: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xc6;
    *(uint8_t*)0x7fff001fed06 = 0x78;
    *(uint8_t*)0x7fff001fed05 = 0x4;
    *(uint8_t*)0x7fff001fed04 = 0x21;
    *(uint8_t*)0x7fff001fed03 = 0x2a;
    *(uint8_t*)0x7fff001fed02 = 0x45;
    *(uint8_t*)0x7fff001fed01 = 0x4e;
    *(uint64_t*)0x7fff001fed00 = v3183;

    // 0x141d239bc: mov qword ptr [rcx + r14], rdx
    *(uint64_t*)0x7fff001fecd8 = v3196;

    // 0x141d239d0: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2952;

    // 0x141d239f1: mov qword ptr [rdi + r14], r9
    *(uint8_t*)0x7fff001fecdf = 0xc6;
    *(uint8_t*)0x7fff001fecde = 0x78;
    *(uint8_t*)0x7fff001fecdd = 0x4;
    *(uint8_t*)0x7fff001fecdc = 0x21;
    *(uint64_t*)0x7fff001fecd8 = v3206;

    // 0x141d23a16: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x141d23a29: mov dword ptr [rdi + r14], ecx
    *(uint8_t*)0x7fff001fecdb = 0x8e;
    *(uint8_t*)0x7fff001fecda = 0x24;
    *(uint8_t*)0x7fff001fecd9 = 0x5e;
    *(uint32_t*)0x7fff001fecd8 = 0x8e245ec3;

    // 0x141d23a2d: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x141d23a3b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1e2503b2d9aee367;

    // 0x141d23a3e: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141d23a4e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1e2503b2d9aee368;

    // 0x141d23a55: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3415;

    // 0x141d23aaf: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x6a;
    *(uint8_t*)0x7fff001fedfe = 0xec;
    *(uint8_t*)0x7fff001fedfd = 0xfd;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0x21;
    *(uint8_t*)0x7fff001fedfa = 0xce;
    *(uint8_t*)0x7fff001fedf9 = 0xac;
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x141d23ae6: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x141d23b6b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3602;

    // 0x141d23ba1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3709;

    // 0x141d23bfe: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d23c0c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3920;

    // 0x141d23c2a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3968;

    // 0x141d23c6b: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4032;

    // 0x141d23d68: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0xd7;
    *(uint8_t*)0x7fff001fed0e = 0x5;
    *(uint8_t*)0x7fff001fed0d = 0x1;
    *(uint8_t*)0x7fff001fed0c = 0xcb;
    *(uint8_t*)0x7fff001fed0b = 0x30;
    *(uint8_t*)0x7fff001fed0a = 0xb4;
    *(uint8_t*)0x7fff001fed09 = 0x15;
    *(uint64_t*)0x7fff001fed08 = v4368;

    // 0x141d23de0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v4498;

    // 0x141d23e76: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4647;

    // 0x141d23e7e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4665;

    // 0x141d23f2d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x92;

    // 0x141d23f76: cmp r14, rax
    *(bytes<0>*)<sym> = 0x68b3201c0acbba47;

    // 0x141d23f81: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4962;

    // 0x141d23fa7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4985;

    // 0x141d24027: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5142;

    // 0x141d24041: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xe1;
    *(uint8_t*)0x7fff001fed1e = 0x19;
    *(uint8_t*)0x7fff001fed1d = 0xbe;
    *(uint8_t*)0x7fff001fed1c = 0xf;
    *(uint8_t*)0x7fff001fed1b = 0xc2;
    *(uint8_t*)0x7fff001fed1a = 0x6;
    *(uint8_t*)0x7fff001fed19 = 0x3a;
    *(uint64_t*)0x7fff001fed18 = v5175;

    // 0x141d24090: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x8e;
    *(uint8_t*)0x7fff001fed26 = 0x36;
    *(uint8_t*)0x7fff001fed25 = 0x75;
    *(uint8_t*)0x7fff001fed24 = 0xc3;
    *(uint8_t*)0x7fff001fed23 = 0x6;
    *(uint8_t*)0x7fff001fed22 = 0x4a;
    *(uint8_t*)0x7fff001fed21 = 0x13;
    *(uint64_t*)0x7fff001fed20 = v5271;

    // 0x141d240ab: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5199;

    // 0x141d240e1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x15;
    *(uint8_t*)0x7fff001fed2e = 0x8e;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x5a;
    *(uint8_t*)0x7fff001fed2b = 0x6;
    *(uint8_t*)0x7fff001fed2a = 0xb;
    *(uint8_t*)0x7fff001fed29 = 0x91;
    *(uint64_t*)0x7fff001fed28 = v5364;

    // 0x141d24124: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x5f;
    *(uint8_t*)0x7fff001fed3e = 0x9e;
    *(uint8_t*)0x7fff001fed3d = 0x1c;
    *(uint8_t*)0x7fff001fed3c = 0xa8;
    *(uint8_t*)0x7fff001fed3b = 0xb8;
    *(uint8_t*)0x7fff001fed3a = 0x4a;
    *(uint8_t*)0x7fff001fed39 = 0xf8;
    *(uint64_t*)0x7fff001fed38 = v5451;

    // 0x141d24166: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x6a;
    *(uint8_t*)0x7fff001fedce = 0x55;
    *(uint8_t*)0x7fff001fedcd = 0x26;
    *(uint8_t*)0x7fff001fedcc = 0xb3;
    *(uint8_t*)0x7fff001fedcb = 0x65;
    *(uint8_t*)0x7fff001fedca = 0x9e;
    *(uint8_t*)0x7fff001fedc9 = 0x4f;
    *(uint64_t*)0x7fff001fedc8 = v5529;

    // 0x141d24181: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5400;

    // 0x141d241bd: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5471;

    // 0x141d241c4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xd8;
    *(uint8_t*)0x7fff001fedd6 = 0x2c;
    *(uint8_t*)0x7fff001fedd5 = 0xf7;
    *(uint8_t*)0x7fff001fedd4 = 0x2e;
    *(uint8_t*)0x7fff001fedd3 = 0xaa;
    *(uint8_t*)0x7fff001fedd2 = 0x8f;
    *(uint8_t*)0x7fff001fedd1 = 0xda;
    *(uint64_t*)0x7fff001fedd0 = v5679;

    // 0x141d24204: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5738;

    // 0x141d24297: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5971;

    // 0x141d24344: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5969;

    // 0x141d2434f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t191;
    *(uint8_t*)0x7fff001fedbe = t192;
    *(uint8_t*)0x7fff001fedbd = t193;
    *(uint8_t*)0x7fff001fedbc = t194;
    *(uint8_t*)0x7fff001fedbb = t195;
    *(uint8_t*)0x7fff001fedba = t196;
    *(uint8_t*)0x7fff001fedb9 = t197;
    *(uint64_t*)0x7fff001fedb8 = v6215;

    // 0x141d243a5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6325;

    // 0x141d243b6: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t198;
    *(uint8_t*)0x7fff001fedb6 = t199;
    *(uint8_t*)0x7fff001fedb5 = t200;
    *(uint8_t*)0x7fff001fedb4 = t201;
    *(uint8_t*)0x7fff001fedb3 = t202;
    *(uint8_t*)0x7fff001fedb2 = t203;
    *(uint8_t*)0x7fff001fedb1 = t204;
    *(uint64_t*)0x7fff001fedb0 = v6356;

    // 0x141d243dd: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6403;

    // 0x141d24469: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x43;
    *(uint8_t*)0x7fff001fed66 = 0x5d;
    *(uint8_t*)0x7fff001fed65 = 0xce;
    *(uint8_t*)0x7fff001fed64 = 0x4e;
    *(uint8_t*)0x7fff001fed63 = 0xaf;
    *(uint8_t*)0x7fff001fed62 = 0x98;
    *(uint8_t*)0x7fff001fed61 = 0x18;
    *(uint64_t*)0x7fff001fed60 = v6568;

    // 0x141d24491: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t205;
    *(uint8_t*)0x7fff001fed4e = t206;
    *(uint8_t*)0x7fff001fed4d = t207;
    *(uint8_t*)0x7fff001fed4c = t208;
    *(uint8_t*)0x7fff001fed4b = t209;
    *(uint8_t*)0x7fff001fed4a = t210;
    *(uint8_t*)0x7fff001fed49 = t211;
    *(uint64_t*)0x7fff001fed48 = v6607;

    // 0x141d244ba: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x3f;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v6650;

    // 0x141d244cd: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x88;

    // 0x141d244ed: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6740;

    // 0x141d244fe: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d24507: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2454b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v6879;

    // 0x141d245b8: or ebx, r8d
    *(bytes<0>*)<sym> = t212;

    // 0x141d245bb: cmp rdx, rdi
    *(bytes<0>*)<sym> = t213;

    // 0x141d245be: adc r13d, r8d
    *(bytes<0>*)<sym> = t214;

    // 0x141d245c4: cmp rdx, rax
    *(bytes<0>*)<sym> = v6986;

    // 0x141d245c7: sbb r13d, ebx
    *(bytes<0>*)<sym> = t215;

    // 0x141d24605: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x72;
    *(uint8_t*)0x7fff001fee19 = 0x58;
    *(uint64_t*)0x7fff001fee18 = v6973;

    // 0x141d24633: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x141d24647: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141d24655: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141d2465d: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141d2469d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t216;
    *(uint8_t*)0x7fff001fed9e = t217;
    *(uint8_t*)0x7fff001fed9d = t218;
    *(uint8_t*)0x7fff001fed9c = t219;
    *(uint8_t*)0x7fff001fed9b = t220;
    *(uint8_t*)0x7fff001fed9a = t221;
    *(uint8_t*)0x7fff001fed99 = t222;
    *(uint64_t*)0x7fff001fed98 = v7433;

    // 0x141d24756: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1e01000;

    // 0x141d24774: mov qword ptr [r8 + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7660;

    // 0x141d2479b: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x1c0007f;

    // 0x141d247a5: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff81;

    // 0x141d248d1: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xd8;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0xf7;
    *(uint8_t*)0x7fff001fee44 = 0x2e;
    *(uint8_t*)0x7fff001fee43 = 0xaa;
    *(uint8_t*)0x7fff001fee42 = 0x8f;
    *(uint8_t*)0x7fff001fee41 = 0xda;
    *(uint64_t*)0x7fff001fee40 = v8127;

    // 0x141d248dc: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8140;

    // 0x141d248e5: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
    *(uint64_t*)0x7fff001fee70 = v8153;

    // 0x141d248f1: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
    *(uint64_t*)0x7fff001fee90 = v8166;

    // 0x141d248fa: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
    *(uint64_t*)0x7fff001feec8 = v8179;

    // 0x141d24909: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8192;

    // 0x141d24918: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t244;
    *(uint8_t*)0x7fff001fef2e = t245;
    *(uint8_t*)0x7fff001fef2d = t246;
    *(uint8_t*)0x7fff001fef2c = t247;
    *(uint8_t*)0x7fff001fef2b = t248;
    *(uint8_t*)0x7fff001fef2a = t249;
    *(uint8_t*)0x7fff001fef29 = t250;
    *(uint64_t*)0x7fff001fef28 = v8205;

    // 0x141d24920: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7831;

    // 0x141d24928: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7969;

    // 0x141d24930: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t251;
    *(uint8_t*)0x7fff001fef9e = t252;
    *(uint8_t*)0x7fff001fef9d = t253;
    *(uint8_t*)0x7fff001fef9c = t254;
    *(uint8_t*)0x7fff001fef9b = t255;
    *(uint8_t*)0x7fff001fef9a = t256;
    *(uint8_t*)0x7fff001fef99 = t257;
    *(uint64_t*)0x7fff001fef98 = v8054;

    // 0x141d24938: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8101;

    // 0x141d24967: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8288;

    // 0x141d249b4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8363;

    // 0x14048c926: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x14048c92b;

    // 0x14048c933: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x14048c937;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t258;
    *(uint8_t*)0x7fff001feff6 = t259;
    *(uint8_t*)0x7fff001feff5 = t260;
    *(uint8_t*)0x7fff001feff4 = t261;
    *(uint8_t*)0x7fff001feff3 = t262;
    *(uint8_t*)0x7fff001feff2 = t263;
    *(uint8_t*)0x7fff001feff1 = t264;
    *(uint64_t*)0x7fff001feff0 = v8561;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t265;
    *(uint8_t*)0x7fff001fefee = t266;
    *(uint8_t*)0x7fff001fefed = t267;
    *(uint8_t*)0x7fff001fefec = t268;
    *(uint8_t*)0x7fff001fefeb = t269;
    *(uint8_t*)0x7fff001fefea = t270;
    *(uint8_t*)0x7fff001fefe9 = t271;
    *(uint64_t*)0x7fff001fefe8 = v8569;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t272;
    *(uint8_t*)0x7fff001fefe6 = t273;
    *(uint8_t*)0x7fff001fefe5 = t274;
    *(uint8_t*)0x7fff001fefe4 = t275;
    *(uint8_t*)0x7fff001fefe3 = t276;
    *(uint8_t*)0x7fff001fefe2 = t277;
    *(uint8_t*)0x7fff001fefe1 = t278;
    *(uint64_t*)0x7fff001fefe0 = v8601;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8599;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;
```
