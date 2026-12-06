# Devirtualized pseudocode — chain driver_1404631c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404631c2` |
| seed | `0xac4e0e445e793103` |
| insns_emulated | `4000` |
| expected_insns | `1138` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x224a70f592e6f165` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1101 |
| raw mem_writes | 6921 |
| stmts after lifting | 8022 |
| constant-only writes before fold | 7251 |
| constant-only writes after fold  | 7251 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 6428 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x224a70f592e6dbc3
   rcx = 0xcd4a6f55e36be1f4
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x224a70f592e6f167
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3098)
    t2 = zext<?>(v3179)
    t3 = (v3218 * v3180)
    t4 = (v3235 - v3231)
    t5 = (v3251 + v3231)
    t6 = (v3259 + v3276)
    t7 = (v3153 + v3318)
    t8 = (v3477 * v3180)
    t9 = (v3520 + v3528)
   t10 = (v3734 * v3180)
   t11 = (v3736 - v3755)
   t12 = (v3771 + v3755)
   t13 = (v3779 + v3767)
   t14 = (v3971 * v3180)
   t15 = (v3989 + v3997)
   t16 = (v4805 * v3180)
   t17 = (v4832 + v4840)
   t18 = concat(extract<63:8>(v6071), 0x0)
   t19 = (v6159 ^ v6155)
   t20 = (v6161 * v6155)
   t21 = (v6172 >> 0x3c)
   t22 = (v6181 >> 0x20)
   t23 = (v6183 >> (zext<64>(extract<7:0>(v6174)) & 0x3f))
   t24 = (v6190 ^ v6168)
   t25 = (v6207 * v6155)
   t26 = (v6220 ^ v6218)
   t27 = (v6222 * v6218)
   t28 = (v6233 >> 0x3c)
   t29 = (v6242 >> 0x20)
   t30 = (v6244 >> (zext<64>(extract<7:0>(v6235)) & 0x3f))
   t31 = (v6251 ^ v6229)
   t32 = (v6258 * v6218)
   t33 = (v6214 ^ v6265)
   t34 = (v6278 ^ v6276)
   t35 = (v6280 * v6276)
   t36 = (v6291 >> 0x3c)
   t37 = (v6300 >> 0x20)
   t38 = (v6302 >> (zext<64>(extract<7:0>(v6293)) & 0x3f))
   t39 = (v6316 ^ v6269)
   t40 = (v6309 ^ v6287)
   t41 = (v6325 * v6276)
   t42 = (v6332 ^ v6265)
   t43 = (v6343 ^ v6336)
   t44 = (v6345 | v6318)
   t45 = (v6361 ^ v6359)
   t46 = (v6363 * v6359)
   t47 = (v6374 >> 0x3c)
   t48 = (v6383 >> 0x20)
   t49 = (v6385 >> (zext<64>(extract<7:0>(v6376)) & 0x3f))
   t50 = (v6392 ^ v6370)
   t51 = (v6399 * v6359)
   t52 = (v6406 ^ v6265)
   t53 = (v6417 ^ v6410)
   t54 = (v6419 | v6352)
   t55 = concat(0x0, ((v6466 == 1) ? 0x1 : 0x0))
   t56 = (v6472 ^ v6470)
   t57 = (v6474 * v6470)
   t58 = (v6485 >> 0x3c)
   t59 = (v6494 >> 0x20)
   t60 = (v6496 >> (zext<64>(extract<7:0>(v6487)) & 0x3f))
   t61 = (v6503 ^ v6481)
   t62 = (v6510 * v6470)
   t63 = (v6517 ^ v6265)
   t64 = (v6573 + v6565)
   t65 = (v6869 * v6871)
   t66 = (v6877 * v6871)
   t67 = (v6873 - v6861)
   t68 = (v6879 - v6861)
   t69 = (v7236 * v7238)
   t70 = (v7240 - v7229)
   t71 = (v7264 * v7238)
   t72 = (v7272 * v7238)
   t73 = (v7270 - v7256)
   t74 = (v7266 - v7256)
   t75 = (v7311 - v7256)
   t76 = (v7274 - v7256)
   t77 = (v7425 - v7423)
   t78 = (v7491 + v7423)
   t79 = (v7514 * v7516)
   t80 = (v7631 - v7656)
   t81 = (v7658 + v7649)
   t82 = (v7678 * v7656)
   t83 = (v8262 * v8264)
   t84 = (v8270 * v8264)
   t85 = (v8266 + v8276)
   t86 = (v8272 + v8276)
   t87 = (v8415 + v6521)
   t88 = (v8453 + v8445)
   t89 = extract<63:56>(v2048)
   t90 = extract<55:48>(v2048)
   t91 = extract<47:40>(v2048)
   t92 = extract<39:32>(v2048)
   t93 = extract<31:24>(v2048)
   t94 = extract<23:16>(v2048)
   t95 = extract<15:8>(v2048)
   t96 = extract<63:56>(v2050)
   t97 = extract<55:48>(v2050)
   t98 = extract<47:40>(v2050)
   t99 = extract<39:32>(v2050)
  t100 = extract<31:24>(v2050)
  t101 = extract<23:16>(v2050)
  t102 = extract<15:8>(v2050)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2058)
  t111 = extract<55:48>(v2058)
  t112 = extract<47:40>(v2058)
  t113 = extract<39:32>(v2058)
  t114 = extract<31:24>(v2058)
  t115 = extract<23:16>(v2058)
  t116 = extract<15:8>(v2058)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2051)
  t125 = extract<55:48>(v2051)
  t126 = extract<47:40>(v2051)
  t127 = extract<39:32>(v2051)
  t128 = extract<31:24>(v2051)
  t129 = extract<23:16>(v2051)
  t130 = extract<15:8>(v2051)
  t131 = extract<63:56>(v2053)
  t132 = extract<55:48>(v2053)
  t133 = extract<47:40>(v2053)
  t134 = extract<39:32>(v2053)
  t135 = extract<31:24>(v2053)
  t136 = extract<23:16>(v2053)
  t137 = extract<15:8>(v2053)
  t138 = extract<63:56>(v2055)
  t139 = extract<55:48>(v2055)
  t140 = extract<47:40>(v2055)
  t141 = extract<39:32>(v2055)
  t142 = extract<31:24>(v2055)
  t143 = extract<23:16>(v2055)
  t144 = extract<15:8>(v2055)
  t145 = extract<63:56>(v2057)
  t146 = extract<55:48>(v2057)
  t147 = extract<47:40>(v2057)
  t148 = extract<39:32>(v2057)
  t149 = extract<31:24>(v2057)
  t150 = extract<23:16>(v2057)
  t151 = extract<15:8>(v2057)
  t152 = extract<63:56>(v2403)
  t153 = extract<55:48>(v2403)
  t154 = extract<47:40>(v2403)
  t155 = extract<39:32>(v2403)
  t156 = extract<31:24>(v2403)
  t157 = extract<23:16>(v2403)
  t158 = extract<15:8>(v2403)
  t159 = extract<63:56>(v2059)
  t160 = extract<55:48>(v2059)
  t161 = extract<47:40>(v2059)
  t162 = extract<39:32>(v2059)
  t163 = extract<31:24>(v2059)
  t164 = extract<23:16>(v2059)
  t165 = extract<15:8>(v2059)
  t166 = extract<63:56>(v2049)
  t167 = extract<55:48>(v2049)
  t168 = extract<47:40>(v2049)
  t169 = extract<39:32>(v2049)
  t170 = extract<31:24>(v2049)
  t171 = extract<23:16>(v2049)
  t172 = extract<15:8>(v2049)
  t173 = extract<63:56>(v2974)
  t174 = extract<55:48>(v2974)
  t175 = extract<47:40>(v2974)
  t176 = extract<39:32>(v2974)
  t177 = extract<31:24>(v2974)
  t178 = extract<23:16>(v2974)
  t179 = extract<15:8>(v2974)
  t180 = extract<63:56>(v3007)
  t181 = extract<55:48>(v3007)
  t182 = extract<47:40>(v3007)
  t183 = extract<39:32>(v3007)
  t184 = extract<31:24>(v3007)
  t185 = extract<23:16>(v3007)
  t186 = extract<15:8>(v3007)
  t187 = extract<63:56>(v3033)
  t188 = extract<55:48>(v3033)
  t189 = extract<47:40>(v3033)
  t190 = extract<39:32>(v3033)
  t191 = extract<31:24>(v3033)
  t192 = extract<23:16>(v3033)
  t193 = extract<15:8>(v3033)
  t194 = extract<63:56>(v3046)
  t195 = extract<55:48>(v3046)
  t196 = extract<47:40>(v3046)
  t197 = extract<39:32>(v3046)
  t198 = extract<31:24>(v3046)
  t199 = extract<23:16>(v3046)
  t200 = extract<15:8>(v3046)
  t201 = extract<63:56>(v3072)
  t202 = extract<55:48>(v3072)
  t203 = extract<47:40>(v3072)
  t204 = extract<39:32>(v3072)
  t205 = extract<31:24>(v3072)
  t206 = extract<23:16>(v3072)
  t207 = extract<15:8>(v3072)
  t208 = extract<31:0>(v2053)
  t209 = extract<63:56>(v3101)
  t210 = extract<55:48>(v3101)
  t211 = extract<47:40>(v3101)
  t212 = extract<39:32>(v3101)
  t213 = extract<31:24>(v3101)
  t214 = extract<23:16>(v3101)
  t215 = extract<15:8>(v3101)
  t216 = extract<63:56>(v3140)
  t217 = extract<55:48>(v3140)
  t218 = extract<47:40>(v3140)
  t219 = extract<39:32>(v3140)
  t220 = extract<31:24>(v3140)
  t221 = extract<23:16>(v3140)
  t222 = extract<15:8>(v3140)
  t223 = (v3098 >> 0x1f)
  t224 = extract<63:56>(v3337)
  t225 = extract<55:48>(v3337)
  t226 = extract<47:40>(v3337)
  t227 = extract<39:32>(v3337)
  t228 = extract<31:24>(v3337)
  t229 = extract<23:16>(v3337)
  t230 = extract<15:8>(v3337)
  t231 = extract<63:56>(v3180)
  t232 = extract<55:48>(v3180)
  t233 = extract<47:40>(v3180)
  t234 = extract<39:32>(v3180)
  t235 = extract<31:24>(v3179)
  t236 = extract<23:16>(v3179)
  t237 = extract<15:8>(v3179)
  t238 = extract<63:56>(v6521)
  t239 = extract<55:48>(v6521)
  t240 = extract<47:40>(v6521)
  t241 = extract<39:32>(v6521)
  t242 = extract<31:24>(v6521)
  t243 = extract<23:16>(v6521)
  t244 = extract<15:8>(v6521)
  t245 = extract<63:56>(v7495)
  t246 = extract<55:48>(v7495)
  t247 = extract<47:40>(v7495)
  t248 = extract<39:32>(v7495)
  t249 = extract<31:24>(v7495)
  t250 = extract<23:16>(v7495)
  t251 = extract<15:8>(v7495)
  t252 = extract<63:56>(v8025)
  t253 = extract<55:48>(v8025)
  t254 = extract<47:40>(v8025)
  t255 = extract<39:32>(v8025)
  t256 = extract<31:24>(v8025)
  t257 = extract<23:16>(v8025)
  t258 = extract<15:8>(v8025)
  t259 = extract<63:56>(v7526)
  t260 = extract<55:48>(v7526)
  t261 = extract<47:40>(v7526)
  t262 = extract<39:32>(v7526)
  t263 = extract<31:24>(v7526)
  t264 = extract<23:16>(v7526)
  t265 = extract<15:8>(v7526)
  t266 = extract<63:56>(v7717)
  t267 = extract<55:48>(v7717)
  t268 = extract<47:40>(v7717)
  t269 = extract<39:32>(v7717)
  t270 = extract<31:24>(v7717)
  t271 = extract<23:16>(v7717)
  t272 = extract<15:8>(v7717)
  t273 = extract<63:56>(v8705)
  t274 = extract<55:48>(v8705)
  t275 = extract<47:40>(v8705)
  t276 = extract<39:32>(v8705)
  t277 = extract<31:24>(v8705)
  t278 = extract<23:16>(v8705)
  t279 = extract<15:8>(v8705)
  t280 = extract<63:56>(v8713)
  t281 = extract<55:48>(v8713)
  t282 = extract<47:40>(v8713)
  t283 = extract<39:32>(v8713)
  t284 = extract<31:24>(v8713)
  t285 = extract<23:16>(v8713)
  t286 = extract<15:8>(v8713)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415c2a72: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cceb55: mov rbp, rsp
    rbp = v2770;

    // 0x140cceb5f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140cceb6a: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140cceb9a: mov rdi, rcx
    rdi = v2854;

    // 0x140ccebca: mov r8, rcx
    r8 = v2905;

    // 0x140ccebd1: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140ccebf0: mov rcx, rsi
    rcx = v2933;

    // 0x140ccebf3: mov r14, rsi
    r14 = v2933;

    // 0x140ccec0a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140ccec1a: add rax, rsi
    rax = v2991;

    // 0x140ccec1d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140ccec32: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140ccec3b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140ccec4a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140ccec56: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140ccec65: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140ccec71: mov r10d, dword ptr [r12 + 0xf8]
    r10 = t1;

    // 0x140ccec79: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140cceca6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140ccecb5: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140ccecdf: shr r10d, 0x1f
    r10 = t2;

    // 0x140cced09: imul rax, r10
    rax = t3;

    // 0x140cced10: sub rsi, rax
    rsi = t4;

    // 0x140cced16: add rcx, rax
    rcx = t5;

    // 0x140cced19: mov rax, rdi
    rax = v2856;

    // 0x140cced1c: or rax, r9
    rax = v3267;

    // 0x140cced1f: imul rsi, rax
    rsi = v3243;

    // 0x140cced23: add rcx, rsi
    rcx = t6;

    // 0x140cced4e: add r11, rdi
    r11 = t7;

    // 0x140cced74: mov rbx, r11
    rbx = v3358;

    // 0x140cced87: mov r15, rdi
    r15 = v3374;

    // 0x140cced96: mov r14, rsi
    r14 = v3395;

    // 0x140ccedc0: mov rcx, r8
    rcx = v3200;

    // 0x140ccedd3: mov rcx, r13
    rcx = v2920;

    // 0x140ccedd6: mov r8, r13
    r8 = v2920;

    // 0x140ccedfa: imul r11, r10
    r11 = t8;

    // 0x140ccedfe: add rsi, r11
    rsi = t9;

    // 0x140ccee01: mov r12, qword ptr [rbp - 0x40]
    r12 = v2905;

    // 0x140ccee19: sub r11, rsi
    r11 = v3555;

    // 0x140ccee29: add rsi, r13
    rsi = v3500;

    // 0x140ccee87: add r13, r15
    r13 = v3405;

    // 0x140ccee8a: adc r11, r14
    r11 = v3420;

    // 0x140cceeba: mov rbx, qword ptr [rbp - 8]
    rbx = v3200;

    // 0x140cceeca: imul r11, r10
    r11 = t10;

    // 0x140cceece: sub rdi, r11
    rdi = t11;

    // 0x140cceed1: imul rdi, rax
    rdi = v3759;

    // 0x140cceed8: add rsi, r11
    rsi = t12;

    // 0x140cceedb: add rsi, rdi
    rsi = t13;

    // 0x140cceee8: mov r14, rdx
    r14 = v2805;

    // 0x140ccef86: mov rax, rbx
    rax = v3732;

    // 0x140ccefa9: imul rsi, r10
    rsi = t14;

    // 0x140ccefad: add rax, rsi
    rax = t15;

    // 0x140ccefc4: sub rsi, rax
    rsi = v4022;

    // 0x140ccefee: mov r8, qword ptr [rbp - 0x48]
    r8 = v3059;

    // 0x140ccf019: add rax, r15
    rax = v3888;

    // 0x140ccf028: add r11, rdi
    r11 = v4104;

    // 0x140ccf059: mov rdx, r8
    rdx = v4066;

    // 0x140ccf066: mov rax, rsi
    rax = v4209;

    // 0x140ccf069: mov r8, rsi
    r8 = v4209;

    // 0x140ccf080: mov rdi, qword ptr [rcx + r15]
    rdi = v4150;

    // 0x140ccf08b: mov r11, rdi
    r11 = v4243;

    // 0x140ccf09c: mov rax, rdi
    rax = v4243;

    // 0x140ccf0b8: mov rsi, rdi
    rsi = v4243;

    // 0x140ccf0d4: mov rax, rdi
    rax = v4243;

    // 0x140ccf0de: mov rcx, rax
    rcx = v4361;

    // 0x140ccf0e5: mov rdx, rax
    rdx = v4361;

    // 0x140ccf106: mov r15, rdi
    r15 = v4243;

    // 0x140ccf110: mov rcx, r15
    rcx = v4426;

    // 0x140ccf117: mov r11, r15
    r11 = v4426;

    // 0x140ccf135: mov rax, rdi
    rax = v4243;

    // 0x140ccf146: mov rcx, rax
    rcx = v4495;

    // 0x140ccf14d: mov r15, rax
    r15 = v4495;

    // 0x140ccf18f: mov rcx, rdi
    rcx = v4576;

    // 0x140ccf196: mov r15, rdi
    r15 = v4576;

    // 0x140ccf1c0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4245;

    // 0x140ccf1e7: mov rdx, rax
    rdx = v4696;

    // 0x140ccf1ea: add r11, r12
    r11 = v4660;

    // 0x140ccf21e: mov r8, rdx
    r8 = v4702;

    // 0x140ccf228: add r10, rcx
    r10 = v4749;

    // 0x140ccf238: mov rsi, qword ptr [rbp - 8]
    rsi = v3200;

    // 0x140ccf23c: mov rax, rsi
    rax = v4791;

    // 0x140ccf26c: imul rdx, qword ptr [rbp - 0x68]
    rdx = t16;

    // 0x140ccf271: add rax, rdx
    rax = t17;

    // 0x140ccf291: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2905;

    // 0x140ccf29c: sub rcx, rax
    rcx = v4885;

    // 0x140ccf2b0: add rsi, rdx
    rsi = v4903;

    // 0x140ccf2ba: add rbx, rax
    rbx = v4923;

    // 0x140ccf2bd: mov r15, qword ptr [rbp - 0x60]
    r15 = v2886;

    // 0x140ccf2c5: add rbx, rsi
    rbx = v4931;

    // 0x140ccf2d9: mov r8, r14
    r8 = v3797;

    // 0x140ccf2df: mov r13, qword ptr [rbp - 0x18]
    r13 = v3020;

    // 0x140ccf2e3: mov rcx, r13
    rcx = v4975;

    // 0x140ccf2e6: mov r9, qword ptr [rbp - 0x48]
    r9 = v3059;

    // 0x140ccf301: mov r14, rdi
    r14 = v4879;

    // 0x140ccf311: mov r12, r8
    r12 = v4966;

    // 0x140ccf317: sub rcx, rdx
    rcx = v5024;

    // 0x140ccf32a: add rax, rdx
    rax = v5050;

    // 0x140ccf33e: mov r9, r15
    r9 = v4939;

    // 0x140ccf341: add rcx, rsi
    rcx = v5068;

    // 0x140ccf355: mov r15, qword ptr [rbp - 0x38]
    r15 = v3085;

    // 0x140ccf359: mov rdx, r15
    rdx = v5103;

    // 0x140ccf35c: xor rdx, rax
    rdx = v5101;

    // 0x140ccf363: mov rcx, rdx
    rcx = v5114;

    // 0x140ccf36a: mov rsi, rdx
    rsi = v5114;

    // 0x140ccf37e: mov r8, r15
    r8 = v5103;

    // 0x140ccf381: xor r8, rdi
    r8 = v5143;

    // 0x140ccf388: mov rcx, r8
    rcx = v5154;

    // 0x140ccf38f: mov rbx, r8
    rbx = v5154;

    // 0x140ccf3b7: mov r8, rax
    r8 = v5214;

    // 0x140ccf3cb: mov rdx, r15
    rdx = v5103;

    // 0x140ccf3ce: xor rdx, rax
    rdx = v5234;

    // 0x140ccf3d5: mov rcx, rdx
    rcx = v5245;

    // 0x140ccf3dc: mov rdi, rdx
    rdi = v5245;

    // 0x140ccf416: mov rcx, r8
    rcx = v5221;

    // 0x140ccf429: mov r8, r15
    r8 = v5103;

    // 0x140ccf42c: xor r8, rdi
    r8 = v5351;

    // 0x140ccf433: mov rcx, r8
    rcx = v5362;

    // 0x140ccf43a: mov rbx, r8
    rbx = v5362;

    // 0x140ccf47f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3297;

    // 0x140ccf4a4: sub rax, rdx
    rax = v5487;

    // 0x140ccf4a7: mov r12, rdx
    r12 = v5474;

    // 0x140ccf4c5: mov rax, qword ptr [r11 + r8]
    rax = v4150;

    // 0x140ccf4d7: mov rdi, r13
    rdi = v4975;

    // 0x140ccf4e1: mov rcx, rdi
    rcx = v5552;

    // 0x140ccf4e8: mov rdx, rdi
    rdx = v5552;

    // 0x140ccf4f2: mov rbx, qword ptr [r10 + r8]
    rbx = v4150;

    // 0x140ccf507: mov rdi, r13
    rdi = v4975;

    // 0x140ccf511: mov rcx, rdi
    rcx = v5605;

    // 0x140ccf518: mov r8, rdi
    r8 = v5605;

    // 0x140ccf543: mov r10, r13
    r10 = v4975;

    // 0x140ccf54d: mov rcx, r10
    rcx = v5673;

    // 0x140ccf554: mov rdi, r10
    rdi = v5673;

    // 0x140ccf572: mov r10, r13
    r10 = v4975;

    // 0x140ccf57c: mov rcx, r10
    rcx = v5731;

    // 0x140ccf583: mov r11, r10
    r11 = v5731;

    // 0x140ccf5bc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3318;

    // 0x140ccf5c0: sub rdi, r12
    rdi = v5811;

    // 0x140ccf5c3: sub rdi, r14
    rdi = v5813;

    // 0x140ccf5ee: mov rcx, r13
    rcx = v5884;

    // 0x140ccf5f5: mov r10, r13
    r10 = v5884;

    // 0x140ccf5fc: shr r10, cl
    r10 = v5899;

    // 0x140ccf627: mov r8, qword ptr [rbp - 0x38]
    r8 = v3085;

    // 0x140ccf62b: xor r8, rdi
    r8 = v5957;

    // 0x140ccf632: mov rcx, r8
    rcx = v5968;

    // 0x140ccf639: mov r10, r8
    r10 = v5968;

    // 0x140ccf65b: sub rax, rdx
    rax = v6019;

    // 0x140ccf663: add rax, rdx
    rax = v5997;

    // 0x140ccf666: sub r10, rax
    r10 = v6012;

    // 0x140ccf67a: add rsi, rax
    rsi = v6033;

    // 0x140ccf67d: mov rax, qword ptr [rbp - 0x68]
    rax = v3180;

    // 0x140ccf681: and al, byte ptr [rbp - 0x40]
    rax = t18;

    // 0x140ccf68e: sub rdi, rsi
    rdi = v6080;

    // 0x140ccf69c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2886;

    // 0x140ccf6b3: sub r8, rdx
    r8 = v6120;

    // 0x140ccf6c1: add rdx, r8
    rdx = v6143;

    // 0x140ccf6ce: mov r9, qword ptr [rbp - 0x30]
    r9 = v3033;

    // 0x140ccf6d2: mov r14, r9
    r14 = v6157;

    // 0x140ccf6d5: xor r14, r11
    r14 = t19;

    // 0x140ccf6d8: imul r14, r11
    r14 = t20;

    // 0x140ccf6dc: mov rcx, r14
    rcx = v6168;

    // 0x140ccf6df: shr rcx, 0x3c
    rcx = t21;

    // 0x140ccf6e3: mov r10, r14
    r10 = v6168;

    // 0x140ccf6e6: shr r10, 0x20
    r10 = t22;

    // 0x140ccf6ea: shr r10, cl
    r10 = t23;

    // 0x140ccf6f7: sub rax, rdx
    rax = v6197;

    // 0x140ccf6fa: xor r10, r14
    r10 = t24;

    // 0x140ccf6fd: imul r10, r11
    r10 = t25;

    // 0x140ccf70b: mov r14, r9
    r14 = v6157;

    // 0x140ccf70e: xor r14, r11
    r14 = t26;

    // 0x140ccf711: imul r14, r11
    r14 = t27;

    // 0x140ccf715: mov rcx, r14
    rcx = v6229;

    // 0x140ccf718: shr rcx, 0x3c
    rcx = t28;

    // 0x140ccf71c: mov rdx, r14
    rdx = v6229;

    // 0x140ccf71f: shr rdx, 0x20
    rdx = t29;

    // 0x140ccf723: shr rdx, cl
    rdx = t30;

    // 0x140ccf726: xor rdx, r14
    rdx = t31;

    // 0x140ccf729: imul rdx, r11
    rdx = t32;

    // 0x140ccf72d: xor r10, rdx
    r10 = t33;

    // 0x140ccf73a: mov r14, r9
    r14 = v6157;

    // 0x140ccf73d: xor r14, r11
    r14 = t34;

    // 0x140ccf740: imul r14, r11
    r14 = t35;

    // 0x140ccf744: mov rcx, r14
    rcx = v6287;

    // 0x140ccf747: shr rcx, 0x3c
    rcx = t36;

    // 0x140ccf74b: mov r12, r14
    r12 = v6287;

    // 0x140ccf74e: shr r12, 0x20
    r12 = t37;

    // 0x140ccf752: shr r12, cl
    r12 = t38;

    // 0x140ccf75f: xor rcx, r10
    rcx = t39;

    // 0x140ccf762: xor r12, r14
    r12 = t40;

    // 0x140ccf765: imul r12, r11
    r12 = t41;

    // 0x140ccf769: xor r12, rdx
    r12 = t42;

    // 0x140ccf776: xor r10, r12
    r10 = t43;

    // 0x140ccf779: or r10, rcx
    r10 = t44;

    // 0x140ccf786: mov r14, r9
    r14 = v6157;

    // 0x140ccf789: xor r14, r11
    r14 = t45;

    // 0x140ccf78c: imul r14, r11
    r14 = t46;

    // 0x140ccf790: mov rcx, r14
    rcx = v6370;

    // 0x140ccf793: shr rcx, 0x3c
    rcx = t47;

    // 0x140ccf797: mov r12, r14
    r12 = v6370;

    // 0x140ccf79a: shr r12, 0x20
    r12 = t48;

    // 0x140ccf79e: shr r12, cl
    r12 = t49;

    // 0x140ccf7a1: xor r12, r14
    r12 = t50;

    // 0x140ccf7a4: imul r12, r11
    r12 = t51;

    // 0x140ccf7a8: xor r12, rdx
    r12 = t52;

    // 0x140ccf7b5: xor rcx, r12
    rcx = t53;

    // 0x140ccf7b8: mov r11, qword ptr [rbp - 0x98]
    r11 = v4702;

    // 0x140ccf7bf: mov r14, rbx
    r14 = v6107;

    // 0x140ccf7d7: or rcx, r10
    rcx = t54;

    // 0x140ccf7da: sete r12b
    r12 = t55;

    // 0x140ccf7e8: mov r11, r9
    r11 = v6157;

    // 0x140ccf7eb: xor r11, r10
    r11 = t56;

    // 0x140ccf7ee: imul r11, r10
    r11 = t57;

    // 0x140ccf7f2: mov rcx, r11
    rcx = v6481;

    // 0x140ccf7f5: shr rcx, 0x3c
    rcx = t58;

    // 0x140ccf7f9: mov r13, r11
    r13 = v6481;

    // 0x140ccf7fc: shr r13, 0x20
    r13 = t59;

    // 0x140ccf800: shr r13, cl
    r13 = t60;

    // 0x140ccf803: xor r13, r11
    r13 = t61;

    // 0x140ccf806: imul r13, r10
    r13 = t62;

    // 0x140ccf80a: xor r13, rdx
    r13 = t63;

    // 0x140ccf814: mov rcx, r13
    rcx = v6521;

    // 0x140ccf817: sub rcx, rsi
    rcx = v6539;

    // 0x140ccf81a: sub rcx, rdi
    rcx = v6541;

    // 0x140ccf81d: sub rcx, r8
    rcx = v6549;

    // 0x140ccf820: sub rcx, rax
    rcx = v6557;

    // 0x140ccf82d: add rdx, rcx
    rdx = t64;

    // 0x140ccf830: add rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x140ccf837: add rsi, rdi
    rsi = v6583;

    // 0x140ccf83a: add rsi, r8
    rsi = v6591;

    // 0x140ccf83d: add rsi, rax
    rsi = v6599;

    // 0x140ccf854: mov r14, r12
    r14 = v6625;

    // 0x140ccf85e: add rax, rdx
    rax = v6617;

    // 0x140ccf872: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3157;

    // 0x140ccf879: mov rcx, rdi
    rcx = v6670;

    // 0x140ccf886: add rax, rax
    rax = v6683;

    // 0x140ccf8a1: mov rax, rdi
    rax = v6670;

    // 0x140ccf8d7: mov rcx, r15
    rcx = v5442;

    // 0x140ccf8da: mov r10, qword ptr [rbp - 8]
    r10 = v5461;

    // 0x140ccf8de: or rcx, r10
    rcx = v6827;

    // 0x140ccf8e8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3808;

    // 0x140ccf8f3: add rsi, rax
    rsi = v6818;

    // 0x140ccf900: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2974;

    // 0x140ccf904: imul rax, rcx
    rax = t65;

    // 0x140ccf912: imul rdi, rcx
    rdi = t66;

    // 0x140ccf916: sub rax, rsi
    rax = t67;

    // 0x140ccf919: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5022;

    // 0x140ccf923: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5528;

    // 0x140ccf92a: mov r12, qword ptr [rbp - 0x18]
    r12 = v6090;

    // 0x140ccf935: sub rdi, rsi
    rdi = t68;

    // 0x140ccf938: lea rcx, [rsi + rax]
    rcx = v6861;

    // 0x140ccf93c: sub rdx, rax
    rdx = v6923;

    // 0x140ccf93f: sub rdi, rax
    rdi = v6931;

    // 0x140ccf942: mov r9, qword ptr [rbp - 0x80]
    r9 = v6130;

    // 0x140ccf94a: add rcx, rdx
    rcx = v6939;

    // 0x140ccf94d: sub rdi, rdx
    rdi = v6949;

    // 0x140ccf950: or rbx, r14
    rbx = v6636;

    // 0x140ccf957: add rdi, rcx
    rdi = v6963;

    // 0x140ccf95e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3085;

    // 0x140ccf962: mov rdi, rsi
    rdi = v7009;

    // 0x140ccf973: mov rax, rdi
    rax = v7013;

    // 0x140ccf979: mov rcx, rax
    rcx = v7024;

    // 0x140ccf97c: mov r8, rdx
    r8 = v7025;

    // 0x140ccf97f: mov rax, rsi
    rax = v7009;

    // 0x140ccf99f: add rax, rcx
    rax = v7029;

    // 0x140ccf9b6: add rcx, rax
    rcx = v7094;

    // 0x140ccf9b9: add rdi, rdi
    rdi = v7087;

    // 0x140ccf9bc: mov r8, rcx
    r8 = v7096;

    // 0x140ccf9bf: sub rcx, rdi
    rcx = v7096;

    // 0x140ccf9c5: mov rdi, rax
    rdi = v7069;

    // 0x140ccf9da: mov rdx, r8
    rdx = v7145;

    // 0x140ccfa09: mov rax, qword ptr [rbp - 0x148]
    rax = v3007;

    // 0x140ccfa10: imul rcx, rax
    rcx = t69;

    // 0x140ccfa14: sub rcx, rdi
    rcx = t70;

    // 0x140ccfa1b: add rcx, rdi
    rcx = v7229;

    // 0x140ccfa28: imul rdx, rax
    rdx = t71;

    // 0x140ccfa2c: mov rdi, rax
    rdi = v7238;

    // 0x140ccfa39: imul rsi, rax
    rsi = t72;

    // 0x140ccfa3d: sub rdi, rcx
    rdi = t73;

    // 0x140ccfa44: mov r14, r15
    r14 = v5442;

    // 0x140ccfa4e: sub rdx, rcx
    rdx = t74;

    // 0x140ccfa51: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3101;

    // 0x140ccfa58: sub r8, rcx
    r8 = t75;

    // 0x140ccfa5b: sub rsi, rcx
    rsi = t76;

    // 0x140ccfa5e: add rcx, rdi
    rcx = v7256;

    // 0x140ccfa61: sub rdx, rdi
    rdx = v7303;

    // 0x140ccfa64: sub r8, rdi
    r8 = v7313;

    // 0x140ccfa67: sub rsi, rdi
    rsi = v7321;

    // 0x140ccfa6e: add rcx, rdx
    rcx = v7329;

    // 0x140ccfa71: sub r8, rdx
    r8 = v7345;

    // 0x140ccfa74: sub rsi, rdx
    rsi = v7353;

    // 0x140ccfa77: mov r15, r9
    r15 = v6957;

    // 0x140ccfa7e: add rcx, r8
    rcx = v7365;

    // 0x140ccfa81: sub rsi, r8
    rsi = v7381;

    // 0x140ccfa88: add rsi, rcx
    rsi = v7395;

    // 0x140ccfa8b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4243;

    // 0x140ccfa92: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3033;

    // 0x140ccfa96: sub rdx, rcx
    rdx = t77;

    // 0x140ccfa99: mov rax, qword ptr [rbp - 0x10]
    rax = v5022;

    // 0x140ccfaad: mov rax, qword ptr [rbp - 0x78]
    rax = v2824;

    // 0x140ccfab1: or rax, rdi
    rax = v7475;

    // 0x140ccfab4: or rax, rbx
    rax = v7477;

    // 0x140ccfab7: imul rax, rdx
    rax = v7427;

    // 0x140ccfabb: add rax, rcx
    rax = t78;

    // 0x140ccfacc: mov rax, qword ptr [rbp - 0x158]
    rax = v3046;

    // 0x140ccfad3: imul r11, rax
    r11 = t79;

    // 0x140ccfadb: add r11, rax
    r11 = v7516;

    // 0x140ccfae8: mov rax, qword ptr [rbp - 0xa8]
    rax = v2920;

    // 0x140ccfaf7: add r10, rax
    r10 = v7536;

    // 0x140ccfafa: mov rax, qword ptr [rbp - 0x28]
    rax = v5528;

    // 0x140ccfafe: mov rcx, rax
    rcx = v7554;

    // 0x140ccfb15: mov rdi, rax
    rdi = v7554;

    // 0x140ccfb2f: mov rcx, rdi
    rcx = v7578;

    // 0x140ccfb38: mov rdx, rcx
    rdx = v7616;

    // 0x140ccfb45: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3072;

    // 0x140ccfb4c: sub rdx, rcx
    rdx = t80;

    // 0x140ccfb4f: add rdx, rax
    rdx = t81;

    // 0x140ccfb60: imul r13, rcx
    r13 = t82;

    // 0x140ccfb64: sub r13, rdx
    r13 = v7680;

    // 0x140ccfb67: mov r8, rbx
    r8 = v6979;

    // 0x140ccfb72: add r13, rdx
    r13 = v7674;

    // 0x140ccfb75: add r13, rcx
    r13 = v7656;

    // 0x140ccfb87: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3085;

    // 0x140ccfb8b: sub rax, rdx
    rax = v7727;

    // 0x140ccfba0: mov rax, qword ptr [rbp - 0x20]
    rax = v4104;

    // 0x140ccfba4: sub rax, rdx
    rax = v7755;

    // 0x140ccfba7: sub rax, rcx
    rax = v7757;

    // 0x140ccfbae: add rax, rcx
    rax = v7751;

    // 0x140ccfbb1: add rdx, rax
    rdx = v7777;

    // 0x140ccfbb7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6090;

    // 0x140ccfbbb: or rbx, r15
    rbx = v7389;

    // 0x140ccfbbe: or rbx, r8
    rbx = v7692;

    // 0x140ccfbc5: add rax, rdx
    rax = v7785;

    // 0x140ccfbcc: or rbx, qword ptr [rbp - 0xe0]
    rbx = v6829;

    // 0x140ccfbd3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3101;

    // 0x140ccfbda: mov rax, qword ptr [rbp - 0xa0]
    rax = v3157;

    // 0x140ccfbe1: sub r14, rax
    r14 = v7847;

    // 0x140ccfbe8: add r14, rax
    r14 = v7849;

    // 0x140ccfc04: add rbx, r9
    rbx = v7877;

    // 0x140ccfc07: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3127;

    // 0x140ccfc15: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3114;

    // 0x140ccfc43: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4945;

    // 0x140ccfc4a: mov r12, qword ptr [rbp - 0x130]
    r12 = v5082;

    // 0x140ccfc55: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3180;

    // 0x140ccfc5c: mov rax, qword ptr [rbp - 0x118]
    rax = v5418;

    // 0x140ccfc6a: mov r12, qword ptr [rbp - 0x190]
    r12 = v2854;

    // 0x140ccfc71: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7444;

    // 0x140ccfc7f: mov rax, qword ptr [rbp - 0x198]
    rax = v2673;

    // 0x140ccfc86: mov r15, qword ptr [rbp - 0x88]
    r15 = v6649;

    // 0x140ccfc90: mov r15, qword ptr [rbp - 0x58]
    r15 = v6990;

    // 0x140ccfc9c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7495;

    // 0x140ccfcb9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7821;

    // 0x140ccfccb: mov r10, rax
    r10 = v7986;

    // 0x140ccfcd9: or rsi, rdx
    rsi = v8113;

    // 0x140ccfce0: imul rsi, rdi
    rsi = v7917;

    // 0x140ccfce4: mov rax, qword ptr [rbp - 0x98]
    rax = v4702;

    // 0x140ccfcee: mov r14, qword ptr [rbp - 0xe8]
    r14 = v6625;

    // 0x140ccfcf5: mov rdx, r14
    rdx = v8139;

    // 0x140ccfcf8: mov r15, qword ptr [rbp - 0x80]
    r15 = v6130;

    // 0x140ccfcfc: or rdx, r15
    rdx = v8143;

    // 0x140ccfcff: or rax, rdx
    rax = v8145;

    // 0x140ccfd02: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3624;

    // 0x140ccfd0c: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3645;

    // 0x140ccfd13: sbb rdi, r8
    rdi = v8169;

    // 0x140ccfd1d: mov r11, rax
    r11 = v8152;

    // 0x140ccfd27: or rdx, rdi
    rdx = v8197;

    // 0x140ccfd38: add rsi, rax
    rsi = v8192;

    // 0x140ccfd56: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3140;

    // 0x140ccfd5d: imul rax, rdx
    rax = t83;

    // 0x140ccfd6b: imul rcx, rdx
    rcx = t84;

    // 0x140ccfd6f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5821;

    // 0x140ccfd73: add rax, rdx
    rax = t85;

    // 0x140ccfd76: add rcx, rdx
    rcx = t86;

    // 0x140ccfd79: add r9, qword ptr [rbp - 0x100]
    r9 = v7877;

    // 0x140ccfd80: add r9, qword ptr [rbp - 0x108]
    r9 = v8294;

    // 0x140ccfd87: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6090;

    // 0x140ccfd8f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5840;

    // 0x140ccfd96: sub rdx, rax
    rdx = v8316;

    // 0x140ccfd99: sub rcx, rax
    rcx = v8286;

    // 0x140ccfd9c: add r9, rax
    r9 = v8302;

    // 0x140ccfda3: sub rcx, rdx
    rcx = v8326;

    // 0x140ccfda6: add r9, rdx
    r9 = v8334;

    // 0x140ccfda9: mov r11, qword ptr [rbp - 0x50]
    r11 = v6979;

    // 0x140ccfdb1: add r9, rcx
    r9 = v8354;

    // 0x140ccfdc5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2792;

    // 0x140ccfdd3: mov r9, rsi
    r9 = v8310;

    // 0x140ccfde3: sub rdx, rax
    rdx = v8389;

    // 0x140ccfdfb: add rdx, qword ptr [rbp - 0xf8]
    rdx = t87;

    // 0x140ccfe02: sub rdx, rsi
    rdx = v8437;

    // 0x140ccfe0f: add rdi, rdx
    rdi = t88;

    // 0x140ccfe16: add rsi, rax
    rsi = v8399;

    // 0x140ccfe23: add rax, rsi
    rax = v8475;

    // 0x140ccfe26: add rax, rdi
    rax = v8477;

    // 0x140ccfe37: mov rax, qword ptr [rbp - 0x10]
    rax = v7457;

    // 0x140ccfe3b: or rax, r12
    rax = v7968;

    // 0x140ccfe3e: or rax, qword ptr [rbp - 0xd8]
    rax = v8517;

    // 0x140ccfe56: imul rdi, rax
    rdi = v8533;

    // 0x140ccfe5a: mov rcx, rax
    rcx = v8524;

    // 0x140ccfe67: imul rax, rcx
    rax = v8547;

    // 0x140ccfe7c: sub rax, rcx
    rax = v8549;

    // 0x140ccfe90: sub rax, rdx
    rax = v8567;

    // 0x140ccfea4: mov rax, rdi
    rax = v8541;

    // 0x140ccfeab: add rax, rcx
    rax = v8613;

    // 0x140ccfeae: add rax, rdx
    rax = v8621;

    // 0x140ccfeb1: add rax, rsi
    rax = v8629;

    // 0x140ccfeb4: mov rcx, rax
    rcx = v8637;

    // 0x140ccfecb: mov r12, r10
    r12 = v8095;

    // 0x140ccfed5: pop rbp
    rbp = v2057;

    // 0x1403bbe2d: mov rsp, r12
    rsp = v8665;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8001;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7415;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8025;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7526;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7717;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8071;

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
    rbx = v7863;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7885;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8368;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8749;

    // 0x14001603c: mov rax, rcx
    rax = v8693;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8693;

    // 0x140016056: imul r10, r9
    r10 = 0xabfd21c7b6b5faec;

    // 0x14001605a: mov rbx, r10
    rbx = v8837;

    // 0x140016061: mov rcx, r10
    rcx = v8837;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001609c: xor rdi, rcx
    rdi = 0xcd4a6f55e36be1f4;

    // 0x14001609f: imul rbx, rdx
    rbx = 0x6dc326a639fa0ce8;

    // 0x1400160aa: sub rax, rbx
    rax = 0x224a70f592e6dbc3;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8912;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t89;
    *(uint8_t*)0x7fff001fee4e = t90;
    *(uint8_t*)0x7fff001fee4d = t91;
    *(uint8_t*)0x7fff001fee4c = t92;
    *(uint8_t*)0x7fff001fee4b = t93;
    *(uint8_t*)0x7fff001fee4a = t94;
    *(uint8_t*)0x7fff001fee49 = t95;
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
    *(uint8_t*)0x7fff001fee77 = t96;
    *(uint8_t*)0x7fff001fee76 = t97;
    *(uint8_t*)0x7fff001fee75 = t98;
    *(uint8_t*)0x7fff001fee74 = t99;
    *(uint8_t*)0x7fff001fee73 = t100;
    *(uint8_t*)0x7fff001fee72 = t101;
    *(uint8_t*)0x7fff001fee71 = t102;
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
    *(uint8_t*)0x7fff001fee97 = t103;
    *(uint8_t*)0x7fff001fee96 = t104;
    *(uint8_t*)0x7fff001fee95 = t105;
    *(uint8_t*)0x7fff001fee94 = t106;
    *(uint8_t*)0x7fff001fee93 = t107;
    *(uint8_t*)0x7fff001fee92 = t108;
    *(uint8_t*)0x7fff001fee91 = t109;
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
    *(uint8_t*)0x7fff001feecf = t110;
    *(uint8_t*)0x7fff001feece = t111;
    *(uint8_t*)0x7fff001feecd = t112;
    *(uint8_t*)0x7fff001feecc = t113;
    *(uint8_t*)0x7fff001feecb = t114;
    *(uint8_t*)0x7fff001feeca = t115;
    *(uint8_t*)0x7fff001feec9 = t116;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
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
    *(uint8_t*)0x7fff001fef2f = t124;
    *(uint8_t*)0x7fff001fef2e = t125;
    *(uint8_t*)0x7fff001fef2d = t126;
    *(uint8_t*)0x7fff001fef2c = t127;
    *(uint8_t*)0x7fff001fef2b = t128;
    *(uint8_t*)0x7fff001fef2a = t129;
    *(uint8_t*)0x7fff001fef29 = t130;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t131;
    *(uint8_t*)0x7fff001fef3e = t132;
    *(uint8_t*)0x7fff001fef3d = t133;
    *(uint8_t*)0x7fff001fef3c = t134;
    *(uint8_t*)0x7fff001fef3b = t135;
    *(uint8_t*)0x7fff001fef3a = t136;
    *(uint8_t*)0x7fff001fef39 = t137;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t138;
    *(uint8_t*)0x7fff001fef46 = t139;
    *(uint8_t*)0x7fff001fef45 = t140;
    *(uint8_t*)0x7fff001fef44 = t141;
    *(uint8_t*)0x7fff001fef43 = t142;
    *(uint8_t*)0x7fff001fef42 = t143;
    *(uint8_t*)0x7fff001fef41 = t144;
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
    *(uint8_t*)0x7fff001fef67 = t145;
    *(uint8_t*)0x7fff001fef66 = t146;
    *(uint8_t*)0x7fff001fef65 = t147;
    *(uint8_t*)0x7fff001fef64 = t148;
    *(uint8_t*)0x7fff001fef63 = t149;
    *(uint8_t*)0x7fff001fef62 = t150;
    *(uint8_t*)0x7fff001fef61 = t151;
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
    *(uint8_t*)0x7fff001fef97 = t152;
    *(uint8_t*)0x7fff001fef96 = t153;
    *(uint8_t*)0x7fff001fef95 = t154;
    *(uint8_t*)0x7fff001fef94 = t155;
    *(uint8_t*)0x7fff001fef93 = t156;
    *(uint8_t*)0x7fff001fef92 = t157;
    *(uint8_t*)0x7fff001fef91 = t158;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t159;
    *(uint8_t*)0x7fff001fef9e = t160;
    *(uint8_t*)0x7fff001fef9d = t161;
    *(uint8_t*)0x7fff001fef9c = t162;
    *(uint8_t*)0x7fff001fef9b = t163;
    *(uint8_t*)0x7fff001fef9a = t164;
    *(uint8_t*)0x7fff001fef99 = t165;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t166;
    *(uint8_t*)0x7fff001fefb6 = t167;
    *(uint8_t*)0x7fff001fefb5 = t168;
    *(uint8_t*)0x7fff001fefb4 = t169;
    *(uint8_t*)0x7fff001fefb3 = t170;
    *(uint8_t*)0x7fff001fefb2 = t171;
    *(uint8_t*)0x7fff001fefb1 = t172;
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

    // 0x1404631d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415c2a83: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415c2a94: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cceb54: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cceb63: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x1d;
    *(uint8_t*)0x7fff001fed7e = 0x12;
    *(uint8_t*)0x7fff001fed7d = 0x53;
    *(uint8_t*)0x7fff001fed7c = 0x76;
    *(uint8_t*)0x7fff001fed7b = 0x28;
    *(uint8_t*)0x7fff001fed7a = 0x54;
    *(uint8_t*)0x7fff001fed79 = 0x84;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x140cceb7e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9c1951c34295e519;

    // 0x140cceb84: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2824;

    // 0x140cceb94: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe2916f1fdadc6b6b;

    // 0x140cceb9d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2854;

    // 0x140ccebb1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9c1951c34295e51a;

    // 0x140ccebc4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe2916f1fdadc6b6c;

    // 0x140ccebcd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2905;

    // 0x140ccebf6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2933;

    // 0x140ccec0f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t173;
    *(uint8_t*)0x7fff001fedde = t174;
    *(uint8_t*)0x7fff001feddd = t175;
    *(uint8_t*)0x7fff001feddc = t176;
    *(uint8_t*)0x7fff001feddb = t177;
    *(uint8_t*)0x7fff001fedda = t178;
    *(uint8_t*)0x7fff001fedd9 = t179;
    *(uint64_t*)0x7fff001fedd8 = v2974;

    // 0x140ccec22: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t180;
    *(uint8_t*)0x7fff001fecee = t181;
    *(uint8_t*)0x7fff001feced = t182;
    *(uint8_t*)0x7fff001fecec = t183;
    *(uint8_t*)0x7fff001feceb = t184;
    *(uint8_t*)0x7fff001fecea = t185;
    *(uint8_t*)0x7fff001fece9 = t186;
    *(uint64_t*)0x7fff001fece8 = v3007;

    // 0x140ccec2e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3020;

    // 0x140ccec37: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t187;
    *(uint8_t*)0x7fff001fee06 = t188;
    *(uint8_t*)0x7fff001fee05 = t189;
    *(uint8_t*)0x7fff001fee04 = t190;
    *(uint8_t*)0x7fff001fee03 = t191;
    *(uint8_t*)0x7fff001fee02 = t192;
    *(uint8_t*)0x7fff001fee01 = t193;
    *(uint64_t*)0x7fff001fee00 = v3033;

    // 0x140ccec43: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t194;
    *(uint8_t*)0x7fff001fecde = t195;
    *(uint8_t*)0x7fff001fecdd = t196;
    *(uint8_t*)0x7fff001fecdc = t197;
    *(uint8_t*)0x7fff001fecdb = t198;
    *(uint8_t*)0x7fff001fecda = t199;
    *(uint8_t*)0x7fff001fecd9 = t200;
    *(uint64_t*)0x7fff001fecd8 = v3046;

    // 0x140ccec52: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v3059;

    // 0x140ccec5e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t201;
    *(uint8_t*)0x7fff001fecae = t202;
    *(uint8_t*)0x7fff001fecad = t203;
    *(uint8_t*)0x7fff001fecac = t204;
    *(uint8_t*)0x7fff001fecab = t205;
    *(uint8_t*)0x7fff001fecaa = t206;
    *(uint8_t*)0x7fff001feca9 = t207;
    *(uint64_t*)0x7fff001feca8 = v3072;

    // 0x140ccec6d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3085;

    // 0x140ccec71: mov r10d, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t208;

    // 0x140ccec81: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t209;
    *(uint8_t*)0x7fff001fed86 = t210;
    *(uint8_t*)0x7fff001fed85 = t211;
    *(uint8_t*)0x7fff001fed84 = t212;
    *(uint8_t*)0x7fff001fed83 = t213;
    *(uint8_t*)0x7fff001fed82 = t214;
    *(uint8_t*)0x7fff001fed81 = t215;
    *(uint64_t*)0x7fff001fed80 = v3101;

    // 0x140ccec90: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3114;

    // 0x140ccec9f: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3127;

    // 0x140ccecae: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t216;
    *(uint8_t*)0x7fff001fec86 = t217;
    *(uint8_t*)0x7fff001fec85 = t218;
    *(uint8_t*)0x7fff001fec84 = t219;
    *(uint8_t*)0x7fff001fec83 = t220;
    *(uint8_t*)0x7fff001fec82 = t221;
    *(uint8_t*)0x7fff001fec81 = t222;
    *(uint64_t*)0x7fff001fec80 = v3140;

    // 0x140cceccb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3157;

    // 0x140ccecdf: shr r10d, 0x1f
    *(bytes<0>*)<sym> = t223;

    // 0x140ccecea: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x140cced05: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3200;

    // 0x140cced36: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x41;
    *(uint8_t*)0x7fff001feda6 = 0x3d;
    *(uint8_t*)0x7fff001feda5 = 0xf5;
    *(uint8_t*)0x7fff001feda4 = 0x46;
    *(uint8_t*)0x7fff001feda3 = 0x15;
    *(uint8_t*)0x7fff001feda2 = 0x8b;
    *(uint8_t*)0x7fff001feda1 = 0x86;
    *(uint64_t*)0x7fff001feda0 = v3297;

    // 0x140cced4a: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3318;

    // 0x140cced51: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t224;
    *(uint8_t*)0x7fff001fecc6 = t225;
    *(uint8_t*)0x7fff001fecc5 = t226;
    *(uint8_t*)0x7fff001fecc4 = t227;
    *(uint8_t*)0x7fff001fecc3 = t228;
    *(uint8_t*)0x7fff001fecc2 = t229;
    *(uint8_t*)0x7fff001fecc1 = t230;
    *(uint64_t*)0x7fff001fecc0 = v3337;

    // 0x140cced77: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x54;
    *(uint8_t*)0x7fff001fece6 = 0x74;
    *(uint8_t*)0x7fff001fece5 = 0x18;
    *(uint8_t*)0x7fff001fece4 = 0xfe;
    *(uint8_t*)0x7fff001fece3 = 0x7b;
    *(uint8_t*)0x7fff001fece2 = 0x4a;
    *(uint8_t*)0x7fff001fece1 = 0x33;
    *(uint64_t*)0x7fff001fece0 = v3358;

    // 0x140cced8a: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0xb8;
    *(uint8_t*)0x7fff001fecbe = 0xbe;
    *(uint8_t*)0x7fff001fecbd = 0x8d;
    *(uint8_t*)0x7fff001fecbc = 0x7f;
    *(uint8_t*)0x7fff001fecbb = 0x26;
    *(uint8_t*)0x7fff001fecba = 0xde;
    *(uint8_t*)0x7fff001fecb9 = 0x81;
    *(uint64_t*)0x7fff001fecb8 = v3374;

    // 0x140cced99: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v3395;

    // 0x140ccedd9: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2920;

    // 0x140ccee64: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0xd3;
    *(uint8_t*)0x7fff001fecd6 = 0xdf;
    *(uint8_t*)0x7fff001fecd5 = 0x5b;
    *(uint8_t*)0x7fff001fecd4 = 0x73;
    *(uint8_t*)0x7fff001fecd3 = 0xbf;
    *(uint8_t*)0x7fff001fecd2 = 0x17;
    *(uint8_t*)0x7fff001fecd1 = 0x29;
    *(uint64_t*)0x7fff001fecd0 = v3624;

    // 0x140ccee78: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3645;

    // 0x140ccee9b: movdqu xmmword ptr [rdi + rsi], xmm1
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint8_t*)0x7fff001fed68 = 0xff;
    *(uint128_t*)0x7fff001fed60 = 0xffffffffffffffffb8be8d7f26de81aa;

    // 0x140cceec6: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t231;
    *(uint8_t*)0x7fff001fedce = t232;
    *(uint8_t*)0x7fff001fedcd = t233;
    *(uint8_t*)0x7fff001fedcc = t234;
    *(uint8_t*)0x7fff001fedcb = t235;
    *(uint8_t*)0x7fff001fedca = t236;
    *(uint8_t*)0x7fff001fedc9 = t237;
    *(uint64_t*)0x7fff001fedc8 = v3180;

    // 0x140cceefb: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3808;

    // 0x140ccef09: mov qword ptr [rax + rsi], rdx
    *(uint64_t*)0x7fff001fed60 = v3808;

    // 0x140ccef42: mov word ptr [rdx + r15], ax
    *(uint16_t*)0x7fff001fed60 = 0x9a8e;

    // 0x140ccef75: mov dword ptr [rdx + r15], eax
    *(uint32_t*)0x7fff001fed60 = 0xe6b36b6e;

    // 0x140ccf015: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4104;

    // 0x140ccf024: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2886;

    // 0x140ccf02b: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001fed67 = 0x39;
    *(uint8_t*)0x7fff001fed66 = 0xbe;
    *(uint8_t*)0x7fff001fed65 = 0x70;
    *(uint8_t*)0x7fff001fed64 = 0x82;
    *(uint8_t*)0x7fff001fed63 = 0x6f;
    *(uint8_t*)0x7fff001fed62 = 0x50;
    *(uint8_t*)0x7fff001fed61 = 0xa2;
    *(uint64_t*)0x7fff001fed60 = v4150;

    // 0x140ccf087: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4245;

    // 0x140ccf0a9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3;

    // 0x140ccf138: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x39;
    *(uint8_t*)0x7fff001fecfe = 0xbe;
    *(uint8_t*)0x7fff001fecfd = 0x70;
    *(uint8_t*)0x7fff001fecfc = 0x82;
    *(uint8_t*)0x7fff001fecfb = 0x6f;
    *(uint8_t*)0x7fff001fecfa = 0x50;
    *(uint8_t*)0x7fff001fecf9 = 0xa2;
    *(uint64_t*)0x7fff001fecf8 = v4243;

    // 0x140ccf221: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4702;

    // 0x140ccf2c8: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x62;
    *(uint8_t*)0x7fff001fecf6 = 0x49;
    *(uint8_t*)0x7fff001fecf5 = 0xad;
    *(uint8_t*)0x7fff001fecf4 = 0x82;
    *(uint8_t*)0x7fff001fecf3 = 0xea;
    *(uint8_t*)0x7fff001fecf2 = 0x9;
    *(uint8_t*)0x7fff001fecf1 = 0xcb;
    *(uint64_t*)0x7fff001fecf0 = v4945;

    // 0x140ccf344: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x1;
    *(uint8_t*)0x7fff001fed01 = 0x60;
    *(uint64_t*)0x7fff001fed00 = v5082;

    // 0x140ccf3ba: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xd8;
    *(uint8_t*)0x7fff001fed0e = 0x5c;
    *(uint8_t*)0x7fff001fed0d = 0x6a;
    *(uint8_t*)0x7fff001fed0c = 0x8e;
    *(uint8_t*)0x7fff001fed0b = 0x3e;
    *(uint8_t*)0x7fff001fed0a = 0x5b;
    *(uint8_t*)0x7fff001fed09 = 0x1d;
    *(uint64_t*)0x7fff001fed08 = v5214;

    // 0x140ccf3fd: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x35;
    *(uint8_t*)0x7fff001fed16 = 0x1b;
    *(uint8_t*)0x7fff001fed15 = 0x41;
    *(uint8_t*)0x7fff001fed14 = 0xb6;
    *(uint8_t*)0x7fff001fed13 = 0xb3;
    *(uint8_t*)0x7fff001fed12 = 0xc0;
    *(uint8_t*)0x7fff001fed11 = 0x18;
    *(uint64_t*)0x7fff001fed10 = v5294;

    // 0x140ccf40f: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5022;

    // 0x140ccf45e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0xd3;
    *(uint8_t*)0x7fff001fed1d = 0xec;
    *(uint8_t*)0x7fff001fed1c = 0xf3;
    *(uint8_t*)0x7fff001fed1b = 0x51;
    *(uint8_t*)0x7fff001fed1a = 0x37;
    *(uint8_t*)0x7fff001fed19 = 0x8;
    *(uint64_t*)0x7fff001fed18 = v5418;

    // 0x140ccf48c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5461;

    // 0x140ccf4aa: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5474;

    // 0x140ccf4c9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x39;
    *(uint8_t*)0x7fff001fee0e = 0xbe;
    *(uint8_t*)0x7fff001fee0d = 0x70;
    *(uint8_t*)0x7fff001fee0c = 0x82;
    *(uint8_t*)0x7fff001fee0b = 0x6f;
    *(uint8_t*)0x7fff001fee0a = 0x50;
    *(uint8_t*)0x7fff001fee09 = 0xa2;
    *(uint64_t*)0x7fff001fee08 = v5528;

    // 0x140ccf5b5: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5796;

    // 0x140ccf5c6: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xff;
    *(uint8_t*)0x7fff001fedc6 = 0xff;
    *(uint8_t*)0x7fff001fedc5 = 0x80;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0xff;
    *(uint8_t*)0x7fff001fedc2 = 0xe0;
    *(uint8_t*)0x7fff001fedc1 = 0xf;
    *(uint64_t*)0x7fff001fedc0 = v5821;

    // 0x140ccf5cd: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x39;
    *(uint8_t*)0x7fff001fed26 = 0xbd;
    *(uint8_t*)0x7fff001fed25 = 0xf0;
    *(uint8_t*)0x7fff001fed24 = 0x83;
    *(uint8_t*)0x7fff001fed23 = 0x6f;
    *(uint8_t*)0x7fff001fed22 = 0x30;
    *(uint8_t*)0x7fff001fed21 = 0xb2;
    *(uint64_t*)0x7fff001fed20 = v5840;

    // 0x140ccf615: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x514b1d4edc56b09;

    // 0x140ccf694: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6090;

    // 0x140ccf6b9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6130;

    // 0x140ccf7cd: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6437;

    // 0x140ccf80d: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t238;
    *(uint8_t*)0x7fff001fed3e = t239;
    *(uint8_t*)0x7fff001fed3d = t240;
    *(uint8_t*)0x7fff001fed3c = t241;
    *(uint8_t*)0x7fff001fed3b = t242;
    *(uint8_t*)0x7fff001fed3a = t243;
    *(uint8_t*)0x7fff001fed39 = t244;
    *(uint64_t*)0x7fff001fed38 = v6521;

    // 0x140ccf857: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6625;

    // 0x140ccf861: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x97;
    *(uint8_t*)0x7fff001fedae = 0x3b;
    *(uint8_t*)0x7fff001fedad = 0xab;
    *(uint8_t*)0x7fff001fedac = 0x8;
    *(uint8_t*)0x7fff001fedab = 0xeb;
    *(uint8_t*)0x7fff001fedaa = 0xa5;
    *(uint8_t*)0x7fff001feda9 = 0xb4;
    *(uint64_t*)0x7fff001feda8 = v6649;

    // 0x140ccf8b8: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ccf8c2: cmp rsi, rcx
    *(bytes<0>*)<sym> = v6700;

    // 0x140ccf8e1: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6829;

    // 0x140ccf95a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xa8;
    *(uint8_t*)0x7fff001fedde = 0x84;
    *(uint8_t*)0x7fff001feddd = 0xc;
    *(uint8_t*)0x7fff001feddc = 0x42;
    *(uint8_t*)0x7fff001feddb = 0x22;
    *(uint8_t*)0x7fff001fedda = 0x64;
    *(uint8_t*)0x7fff001fedd9 = 0xe6;
    *(uint64_t*)0x7fff001fedd8 = v6990;

    // 0x140ccf9e1: cmp edx, 0x7cbbf913
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ccf9ed: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ccfa47: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5442;

    // 0x140ccfaa2: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7444;

    // 0x140ccfaa9: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7457;

    // 0x140ccfabe: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t245;
    *(uint8_t*)0x7fff001fedbe = t246;
    *(uint8_t*)0x7fff001fedbd = t247;
    *(uint8_t*)0x7fff001fedbc = t248;
    *(uint8_t*)0x7fff001fedbb = t249;
    *(uint8_t*)0x7fff001fedba = t250;
    *(uint8_t*)0x7fff001fedb9 = t251;
    *(uint64_t*)0x7fff001fedb8 = v7495;

    // 0x140ccfb27: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xffffff826f50a2ee;

    // 0x140ccfb35: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140ccfb6a: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6979;

    // 0x140ccfbc8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7821;

    // 0x140ccfc51: mov qword ptr [rax + rdx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7937;

    // 0x140ccfc8d: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = 0x97;
    *(uint8_t*)0x7fff001fee46 = 0x3b;
    *(uint8_t*)0x7fff001fee45 = 0xab;
    *(uint8_t*)0x7fff001fee44 = 0x8;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0xa5;
    *(uint8_t*)0x7fff001fee41 = 0xb4;
    *(uint64_t*)0x7fff001fee40 = v7988;

    // 0x140ccfc94: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0xa8;
    *(uint8_t*)0x7fff001fee4e = 0x84;
    *(uint8_t*)0x7fff001fee4d = 0xc;
    *(uint8_t*)0x7fff001fee4c = 0x42;
    *(uint8_t*)0x7fff001fee4b = 0x22;
    *(uint8_t*)0x7fff001fee4a = 0x64;
    *(uint8_t*)0x7fff001fee49 = 0xe6;
    *(uint64_t*)0x7fff001fee48 = v8001;

    // 0x140ccfc98: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x71;
    *(uint8_t*)0x7fff001fee76 = 0x61;
    *(uint8_t*)0x7fff001fee75 = 0x44;
    *(uint8_t*)0x7fff001fee74 = 0xb5;
    *(uint8_t*)0x7fff001fee73 = 0xf2;
    *(uint8_t*)0x7fff001fee72 = 0xef;
    *(uint8_t*)0x7fff001fee71 = 0xe4;
    *(uint64_t*)0x7fff001fee70 = v7415;

    // 0x140ccfca0: mov qword ptr [rax + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
    *(uint64_t*)0x7fff001fee90 = v8025;

    // 0x140ccfca4: mov qword ptr [rax + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
    *(uint64_t*)0x7fff001feec8 = v7526;

    // 0x140ccfcab: mov qword ptr [rax + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7546;

    // 0x140ccfcb2: mov qword ptr [rax + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t266;
    *(uint8_t*)0x7fff001fef2e = t267;
    *(uint8_t*)0x7fff001fef2d = t268;
    *(uint8_t*)0x7fff001fef2c = t269;
    *(uint8_t*)0x7fff001fef2b = t270;
    *(uint8_t*)0x7fff001fef2a = t271;
    *(uint8_t*)0x7fff001fef29 = t272;
    *(uint64_t*)0x7fff001fef28 = v7717;

    // 0x140ccfcbd: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8071;

    // 0x140ccfcc4: mov qword ptr [rax + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7863;

    // 0x140ccfd16: mov qword ptr [r10 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v7885;

    // 0x140ccfd3e: mov qword ptr [r10 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v8232;

    // 0x140ccfd45: mov qword ptr [r10 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8224;

    // 0x140ccfdb4: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8368;

    // 0x140ccfe29: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8485;

    // 0x140ccfe30: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8407;

    // 0x1403bbe30: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x1403bbe35;

    // 0x1403bbe3d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x1403bbe41;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t273;
    *(uint8_t*)0x7fff001feff6 = t274;
    *(uint8_t*)0x7fff001feff5 = t275;
    *(uint8_t*)0x7fff001feff4 = t276;
    *(uint8_t*)0x7fff001feff3 = t277;
    *(uint8_t*)0x7fff001feff2 = t278;
    *(uint8_t*)0x7fff001feff1 = t279;
    *(uint64_t*)0x7fff001feff0 = v8705;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t280;
    *(uint8_t*)0x7fff001fefee = t281;
    *(uint8_t*)0x7fff001fefed = t282;
    *(uint8_t*)0x7fff001fefec = t283;
    *(uint8_t*)0x7fff001fefeb = t284;
    *(uint8_t*)0x7fff001fefea = t285;
    *(uint8_t*)0x7fff001fefe9 = t286;
    *(uint64_t*)0x7fff001fefe8 = v8713;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint64_t*)0x7fff001fefe0 = v8745;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8743;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff087 = 0x71;
    *(uint8_t*)0x7fff001ff086 = 0x61;
    *(uint8_t*)0x7fff001ff085 = 0x44;
    *(uint8_t*)0x7fff001ff084 = 0xb5;
    *(uint8_t*)0x7fff001ff083 = 0xf2;
    *(uint8_t*)0x7fff001ff082 = 0xef;
    *(uint8_t*)0x7fff001ff081 = 0xe4;
    *(uint64_t*)0x7fff001ff080 = v8699;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x224a70f592e6f165: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = 0xf6;
```
