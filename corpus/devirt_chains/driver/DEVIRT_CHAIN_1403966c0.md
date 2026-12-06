# Devirtualized pseudocode — chain driver_1403966c0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403966c0` |
| seed | `0x9b183a8d8c296713` |
| insns_emulated | `3268` |
| expected_insns | `1110` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bbdf6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1083 |
| raw mem_writes | 5259 |
| stmts after lifting | 2308 |
| constant-only writes before fold | 1488 |
| constant-only writes after fold  | 1488 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 823 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.03 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bbdf8
```

## CSE common sub-expressions

```
    t1 = (v6826 ^ v6822)
    t2 = (v6828 * v6822)
    t3 = (v6839 >> 0x3c)
    t4 = (v6848 >> 0x20)
    t5 = (v6850 >> (zext<64>(extract<7:0>(v6841)) & 0x3f))
    t6 = (v6857 ^ v6835)
    t7 = (v6874 * v6822)
    t8 = (v6887 ^ v6885)
    t9 = (v6889 * v6885)
   t10 = (v6900 >> 0x3c)
   t11 = (v6909 >> 0x20)
   t12 = (v6911 >> (zext<64>(extract<7:0>(v6902)) & 0x3f))
   t13 = (v6918 ^ v6896)
   t14 = (v6925 * v6885)
   t15 = (v6932 ^ v6881)
   t16 = (v6945 ^ v6943)
   t17 = (v6947 * v6943)
   t18 = (v6958 >> 0x3c)
   t19 = (v6967 >> 0x20)
   t20 = (v6969 >> (zext<64>(extract<7:0>(v6960)) & 0x3f))
   t21 = (v6983 ^ v6936)
   t22 = (v6976 ^ v6954)
   t23 = (v6992 * v6943)
   t24 = (v6999 ^ v6881)
   t25 = (v7010 ^ v7003)
   t26 = (v7012 | v6985)
   t27 = (v7028 ^ v7026)
   t28 = (v7030 * v7026)
   t29 = (v7041 >> 0x3c)
   t30 = (v7050 >> 0x20)
   t31 = (v7052 >> (zext<64>(extract<7:0>(v7043)) & 0x3f))
   t32 = (v7059 ^ v7037)
   t33 = (v7066 * v7026)
   t34 = (v7073 ^ v6881)
   t35 = (v7084 ^ v7077)
   t36 = (v7086 | v7019)
   t37 = concat(0x0, ((v7152 == 1) ? 0x1 : 0x0))
   t38 = (v7169 ^ v7167)
   t39 = (v7171 * v7167)
   t40 = (v7182 >> 0x3c)
   t41 = (v7191 >> 0x20)
   t42 = (v7193 >> (zext<64>(extract<7:0>(v7184)) & 0x3f))
   t43 = (v7200 ^ v7178)
   t44 = (v7207 * v7167)
   t45 = (v7214 ^ v6881)
   t46 = (v7257 + v7249)
   t47 = (v7510 - v7512)
   t48 = (v7600 & v7602)
   t49 = (v7590 & v7602)
   t50 = (v7627 >> 0x27)
   t51 = zext<?>(v7638)
   t52 = zext<?>(v7654)
   t53 = zext<?>(v7678)
   t54 = (v7679 << 0x27)
   t55 = (v7701 - v7694)
   t56 = extract<63:56>(v2048)
   t57 = extract<55:48>(v2048)
   t58 = extract<47:40>(v2048)
   t59 = extract<39:32>(v2048)
   t60 = extract<31:24>(v2048)
   t61 = extract<23:16>(v2048)
   t62 = extract<15:8>(v2048)
   t63 = extract<63:56>(v2050)
   t64 = extract<55:48>(v2050)
   t65 = extract<47:40>(v2050)
   t66 = extract<39:32>(v2050)
   t67 = extract<31:24>(v2050)
   t68 = extract<23:16>(v2050)
   t69 = extract<15:8>(v2050)
   t70 = extract<63:56>(v2054)
   t71 = extract<55:48>(v2054)
   t72 = extract<47:40>(v2054)
   t73 = extract<39:32>(v2054)
   t74 = extract<31:24>(v2054)
   t75 = extract<23:16>(v2054)
   t76 = extract<15:8>(v2054)
   t77 = extract<63:56>(v2058)
   t78 = extract<55:48>(v2058)
   t79 = extract<47:40>(v2058)
   t80 = extract<39:32>(v2058)
   t81 = extract<31:24>(v2058)
   t82 = extract<23:16>(v2058)
   t83 = extract<15:8>(v2058)
   t84 = extract<63:56>(v2056)
   t85 = extract<55:48>(v2056)
   t86 = extract<47:40>(v2056)
   t87 = extract<39:32>(v2056)
   t88 = extract<31:24>(v2056)
   t89 = extract<23:16>(v2056)
   t90 = extract<15:8>(v2056)
   t91 = extract<63:56>(v2051)
   t92 = extract<55:48>(v2051)
   t93 = extract<47:40>(v2051)
   t94 = extract<39:32>(v2051)
   t95 = extract<31:24>(v2051)
   t96 = extract<23:16>(v2051)
   t97 = extract<15:8>(v2051)
   t98 = extract<63:56>(v2053)
   t99 = extract<55:48>(v2053)
  t100 = extract<47:40>(v2053)
  t101 = extract<39:32>(v2053)
  t102 = extract<31:24>(v2053)
  t103 = extract<23:16>(v2053)
  t104 = extract<15:8>(v2053)
  t105 = extract<63:56>(v2055)
  t106 = extract<55:48>(v2055)
  t107 = extract<47:40>(v2055)
  t108 = extract<39:32>(v2055)
  t109 = extract<31:24>(v2055)
  t110 = extract<23:16>(v2055)
  t111 = extract<15:8>(v2055)
  t112 = extract<63:56>(v2057)
  t113 = extract<55:48>(v2057)
  t114 = extract<47:40>(v2057)
  t115 = extract<39:32>(v2057)
  t116 = extract<31:24>(v2057)
  t117 = extract<23:16>(v2057)
  t118 = extract<15:8>(v2057)
  t119 = extract<63:56>(v2403)
  t120 = extract<55:48>(v2403)
  t121 = extract<47:40>(v2403)
  t122 = extract<39:32>(v2403)
  t123 = extract<31:24>(v2403)
  t124 = extract<23:16>(v2403)
  t125 = extract<15:8>(v2403)
  t126 = extract<63:56>(v2059)
  t127 = extract<55:48>(v2059)
  t128 = extract<47:40>(v2059)
  t129 = extract<39:32>(v2059)
  t130 = extract<31:24>(v2059)
  t131 = extract<23:16>(v2059)
  t132 = extract<15:8>(v2059)
  t133 = extract<63:56>(v2049)
  t134 = extract<55:48>(v2049)
  t135 = extract<47:40>(v2049)
  t136 = extract<39:32>(v2049)
  t137 = extract<31:24>(v2049)
  t138 = extract<23:16>(v2049)
  t139 = extract<15:8>(v2049)
  t140 = extract<63:56>(v3157)
  t141 = extract<55:48>(v3157)
  t142 = extract<47:40>(v3157)
  t143 = extract<39:32>(v3157)
  t144 = extract<31:24>(v3157)
  t145 = extract<23:16>(v3157)
  t146 = extract<15:8>(v3157)
  t147 = extract<63:56>(v3170)
  t148 = extract<55:48>(v3170)
  t149 = extract<47:40>(v3170)
  t150 = extract<39:32>(v3170)
  t151 = extract<31:24>(v3170)
  t152 = extract<23:16>(v3170)
  t153 = extract<15:8>(v3170)
  t154 = extract<63:56>(v3183)
  t155 = extract<55:48>(v3183)
  t156 = extract<47:40>(v3183)
  t157 = extract<39:32>(v3183)
  t158 = extract<31:24>(v3183)
  t159 = extract<23:16>(v3183)
  t160 = extract<15:8>(v3183)
  t161 = extract<63:56>(v3211)
  t162 = extract<55:48>(v3211)
  t163 = extract<47:40>(v3211)
  t164 = extract<39:32>(v3211)
  t165 = extract<31:24>(v3211)
  t166 = extract<23:16>(v3211)
  t167 = extract<15:8>(v3211)
  t168 = extract<63:56>(v3237)
  t169 = extract<55:48>(v3237)
  t170 = extract<47:40>(v3237)
  t171 = extract<39:32>(v3237)
  t172 = extract<31:24>(v3237)
  t173 = extract<23:16>(v3237)
  t174 = extract<15:8>(v3237)
  t175 = extract<63:56>(v3250)
  t176 = extract<55:48>(v3250)
  t177 = extract<47:40>(v3250)
  t178 = extract<39:32>(v3250)
  t179 = extract<31:24>(v3250)
  t180 = extract<23:16>(v3250)
  t181 = extract<15:8>(v3250)
  t182 = extract<63:56>(v3263)
  t183 = extract<55:48>(v3263)
  t184 = extract<47:40>(v3263)
  t185 = extract<39:32>(v3263)
  t186 = extract<31:24>(v3263)
  t187 = extract<23:16>(v3263)
  t188 = extract<15:8>(v3263)
  t189 = extract<63:56>(v3276)
  t190 = extract<55:48>(v3276)
  t191 = extract<47:40>(v3276)
  t192 = extract<39:32>(v3276)
  t193 = extract<31:24>(v3276)
  t194 = extract<23:16>(v3276)
  t195 = extract<15:8>(v3276)
  t196 = extract<31:0>(v7629)
  t197 = (v7654 - (v7638 + zext<?>(v7672)))
  t198 = extract<63:56>(v7715)
  t199 = extract<55:48>(v7715)
  t200 = extract<47:40>(v7715)
  t201 = extract<39:32>(v7715)
  t202 = extract<31:24>(v7715)
  t203 = extract<23:16>(v7715)
  t204 = extract<15:8>(v7715)
  t205 = extract<63:56>(v7929)
  t206 = extract<55:48>(v7929)
  t207 = extract<47:40>(v7929)
  t208 = extract<39:32>(v7929)
  t209 = extract<31:24>(v7929)
  t210 = extract<23:16>(v7929)
  t211 = extract<15:8>(v7929)
  t212 = extract<63:56>(v7998)
  t213 = extract<55:48>(v7998)
  t214 = extract<47:40>(v7998)
  t215 = extract<39:32>(v7998)
  t216 = extract<31:24>(v7998)
  t217 = extract<23:16>(v7998)
  t218 = extract<15:8>(v7998)
  t219 = extract<63:56>(v8029)
  t220 = extract<55:48>(v8029)
  t221 = extract<47:40>(v8029)
  t222 = extract<39:32>(v8029)
  t223 = extract<31:24>(v8029)
  t224 = extract<23:16>(v8029)
  t225 = extract<15:8>(v8029)
  t226 = extract<63:56>(v8444)
  t227 = extract<55:48>(v8444)
  t228 = extract<47:40>(v8444)
  t229 = extract<39:32>(v8444)
  t230 = extract<31:24>(v8444)
  t231 = extract<23:16>(v8444)
  t232 = extract<15:8>(v8444)
  t233 = extract<63:56>(v8452)
  t234 = extract<55:48>(v8452)
  t235 = extract<47:40>(v8452)
  t236 = extract<39:32>(v8452)
  t237 = extract<31:24>(v8452)
  t238 = extract<23:16>(v8452)
  t239 = extract<15:8>(v8452)
  t240 = extract<63:56>(v8484)
  t241 = extract<55:48>(v8484)
  t242 = extract<47:40>(v8484)
  t243 = extract<39:32>(v8484)
  t244 = extract<31:24>(v8484)
  t245 = extract<23:16>(v8484)
  t246 = extract<15:8>(v8484)
  t247 = extract<63:56>(v8482)
  t248 = extract<55:48>(v8482)
  t249 = extract<47:40>(v8482)
  t250 = extract<39:32>(v8482)
  t251 = extract<31:24>(v8482)
  t252 = extract<23:16>(v8482)
  t253 = extract<15:8>(v8482)
  t254 = extract<7:0>(v8630)
  t255 = (0x2 * extract<7:0>(v8630))
  t256 = (0x3 * extract<7:0>(v8630))
  t257 = (0x4 * extract<7:0>(v8630))
  t258 = (0x5 * extract<7:0>(v8630))
  t259 = (0x6 * extract<7:0>(v8630))
  t260 = (0x7 * extract<7:0>(v8630))
  t261 = (0x8 * extract<7:0>(v8630))
  t262 = (0x9 * extract<7:0>(v8630))
  t263 = (0xa * extract<7:0>(v8630))
  t264 = (0xb * extract<7:0>(v8630))
  t265 = (0xc * extract<7:0>(v8630))
  t266 = (0xd * extract<7:0>(v8630))
  t267 = (0xe * extract<7:0>(v8630))
  t268 = (0xf * extract<7:0>(v8630))
  t269 = (0x10 * extract<7:0>(v8630))
  t270 = (0x11 * extract<7:0>(v8630))
  t271 = (0x12 * extract<7:0>(v8630))
  t272 = (0x13 * extract<7:0>(v8630))
  t273 = (0x14 * extract<7:0>(v8630))
  t274 = (0x15 * extract<7:0>(v8630))
  t275 = (0x16 * extract<7:0>(v8630))
  t276 = (0x17 * extract<7:0>(v8630))
  t277 = (0x18 * extract<7:0>(v8630))
  t278 = (0x19 * extract<7:0>(v8630))
  t279 = (0x1a * extract<7:0>(v8630))
  t280 = (0x1b * extract<7:0>(v8630))
  t281 = (0x1c * extract<7:0>(v8630))
  t282 = (0x1d * extract<7:0>(v8630))
  t283 = (0x1e * extract<7:0>(v8630))
  t284 = (0x1f * extract<7:0>(v8630))
  t285 = (0x20 * extract<7:0>(v8630))
  t286 = (0x21 * extract<7:0>(v8630))
  t287 = (0x22 * extract<7:0>(v8630))
  t288 = (0x23 * extract<7:0>(v8630))
  t289 = (0x24 * extract<7:0>(v8630))
  t290 = (0x25 * extract<7:0>(v8630))
  t291 = (0x26 * extract<7:0>(v8630))
  t292 = (0x27 * extract<7:0>(v8630))
  t293 = (0x28 * extract<7:0>(v8630))
  t294 = (0x29 * extract<7:0>(v8630))
  t295 = (0x2a * extract<7:0>(v8630))
  t296 = (0x2b * extract<7:0>(v8630))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14230c1b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c28724: mov rbp, rsp
    rbp = v2770;

    // 0x141c28733: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141c2874d: mov rdx, rcx
    rdx = v2792;

    // 0x141c28750: mov rdi, rcx
    rdi = v2792;

    // 0x141c28778: mov rax, rdi
    rax = v2818;

    // 0x141c2879b: or r13, rax
    r13 = v2946;

    // 0x141c287ea: mov rdi, rsi
    rdi = v2794;

    // 0x141c287fd: mov rcx, rbx
    rcx = v3066;

    // 0x141c2880a: imul rcx, rax
    rcx = v3070;

    // 0x141c28842: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141c2884d: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141c28859: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141c28865: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141c28871: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141c28879: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141c28885: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141c28894: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c288a0: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141c288af: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141c288be: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141c288cd: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141c288ec: mov rcx, rbx
    rcx = v3066;

    // 0x141c2890a: mov r10, rcx
    r10 = v3348;

    // 0x141c28925: mov r12, rdi
    r12 = v3289;

    // 0x141c28928: mov r8, rdi
    r8 = v3289;

    // 0x141c2893f: mov r15, r12
    r15 = v3423;

    // 0x141c28946: or rdx, r15
    rdx = v3366;

    // 0x141c28949: mov r15, r8
    r15 = v3386;

    // 0x141c28971: add rax, r10
    rax = v3489;

    // 0x141c28982: add rdx, rsi
    rdx = v3513;

    // 0x141c28985: sub rcx, r10
    rcx = v3348;

    // 0x141c2898c: sub rcx, rdx
    rcx = v3538;

    // 0x141c2898f: add rdx, rax
    rdx = v3497;

    // 0x141c28997: add rdx, rcx
    rdx = v3558;

    // 0x141c289b8: mov r9, r15
    r9 = v3580;

    // 0x141c289df: mov r11, r15
    r11 = v3580;

    // 0x141c28a21: mov rcx, rbx
    rcx = v3066;

    // 0x141c28a27: imul rcx, qword ptr [rbp - 0x28]
    rcx = v3762;

    // 0x141c28a2c: mov r12, r15
    r12 = v3580;

    // 0x141c28a43: mov r10, r15
    r10 = v3580;

    // 0x141c28a59: or r10, rax
    r10 = v3787;

    // 0x141c28a5c: mov rdi, rbx
    rdi = v3066;

    // 0x141c28a62: mov r8, rdi
    r8 = v3846;

    // 0x141c28a87: mov rcx, rdx
    rcx = v3890;

    // 0x141c28ac8: lea rcx, [r8 + r10]
    rcx = v3837;

    // 0x141c28acc: sub rax, r8
    rax = v3976;

    // 0x141c28acf: sub rdi, r8
    rdi = v3846;

    // 0x141c28ad2: mov r8, qword ptr [rbp - 0x10]
    r8 = v3021;

    // 0x141c28ada: add rcx, rax
    rcx = v3984;

    // 0x141c28add: sub rdi, rax
    rdi = v3994;

    // 0x141c28ae0: mov r12, qword ptr [rbp - 0x20]
    r12 = v2991;

    // 0x141c28ae8: mov rax, qword ptr [rbp - 0x88]
    rax = v3250;

    // 0x141c28aef: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3224;

    // 0x141c28af3: sub rax, rsi
    rax = v4030;

    // 0x141c28afa: add rax, rsi
    rax = v4032;

    // 0x141c28b1c: mov rdx, rcx
    rdx = v4101;

    // 0x141c28b66: mov r15, qword ptr [rbp - 0x78]
    r15 = v2792;

    // 0x141c28b6a: mov rdx, r15
    rdx = v4197;

    // 0x141c28b7b: mov rax, r15
    rax = v4197;

    // 0x141c28b7e: mov rdi, r15
    rdi = v4197;

    // 0x141c28b95: mov r15, qword ptr [rbp - 0x50]
    r15 = v2794;

    // 0x141c28ba8: mov r11, r12
    r11 = v4024;

    // 0x141c28bb0: sub rcx, r10
    rcx = v4263;

    // 0x141c28bb3: lea rdx, [r10 + rbx]
    rdx = v3066;

    // 0x141c28bc0: mov rax, rbx
    rax = v3066;

    // 0x141c28bc6: mov r9, qword ptr [rbp - 0x28]
    r9 = v3078;

    // 0x141c28bca: imul rax, r9
    rax = v4349;

    // 0x141c28bdc: mov r8, qword ptr [rbp - 0x48]
    r8 = v2831;

    // 0x141c28be3: mov rsi, r8
    rsi = v4391;

    // 0x141c28c12: or rcx, rdx
    rcx = v4450;

    // 0x141c28c15: mov rdx, rbx
    rdx = v3066;

    // 0x141c28c1b: imul rdx, r9
    rdx = v4466;

    // 0x141c28c3f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3198;

    // 0x141c28c43: mov rax, rdx
    rax = v4513;

    // 0x141c28c4c: mov r9, rdx
    r9 = v4513;

    // 0x141c28c4f: mov rdx, rbx
    rdx = v4525;

    // 0x141c28c62: mov rdi, rdx
    rdi = v4547;

    // 0x141c28c65: mov r10, qword ptr [rbp - 0x18]
    r10 = v3293;

    // 0x141c28c6d: mov r8, rax
    r8 = v4517;

    // 0x141c28c74: sub r8, rdi
    r8 = v4563;

    // 0x141c28c80: sub rdx, rdi
    rdx = v4547;

    // 0x141c28c86: mov r12, r9
    r12 = v4533;

    // 0x141c28c89: add rcx, rdi
    rcx = v4616;

    // 0x141c28c91: sub rdx, r8
    rdx = v4608;

    // 0x141c28c94: add rcx, r8
    rcx = v4626;

    // 0x141c28c9b: add rcx, rdx
    rcx = v4646;

    // 0x141c28cbb: mov rdx, rbx
    rdx = v4685;

    // 0x141c28cc2: mov r11, qword ptr [rbp - 0x28]
    r11 = v4491;

    // 0x141c28cd3: mov r10, r11
    r10 = v4699;

    // 0x141c28cd6: mov r13, r11
    r13 = v4699;

    // 0x141c28cf4: mov r8, r13
    r8 = v4721;

    // 0x141c28d21: mov rcx, rax
    rcx = v4517;

    // 0x141c28d24: sub rcx, rdx
    rcx = v4825;

    // 0x141c28d3b: sub rbx, rdx
    rbx = v4685;

    // 0x141c28d41: add rdi, rdx
    rdi = v4884;

    // 0x141c28d44: mov r12, qword ptr [rbp - 0x10]
    r12 = v3021;

    // 0x141c28d4c: sub rbx, rcx
    rbx = v4876;

    // 0x141c28d4f: add rdi, rcx
    rdi = v4892;

    // 0x141c28d52: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2991;

    // 0x141c28d5a: add rdi, rbx
    rdi = v4914;

    // 0x141c28d9e: add r13, rcx
    r13 = v4953;

    // 0x141c28dc2: mov rax, qword ptr [rbp - 0x38]
    rax = v3308;

    // 0x141c28dc9: sub rax, rdx
    rax = v5032;

    // 0x141c28ddd: add r13, rdx
    r13 = v5058;

    // 0x141c28de4: add r13, rcx
    r13 = v5066;

    // 0x141c28dec: mov rax, qword ptr [rbp - 0x80]
    rax = v3224;

    // 0x141c28df0: mov r11, rax
    r11 = v5088;

    // 0x141c28df6: mov rbx, rax
    rbx = v5088;

    // 0x141c28e07: mov rcx, rdx
    rcx = v5115;

    // 0x141c28e15: mov r9, rsi
    r9 = v5128;

    // 0x141c28e23: add r9, r8
    r9 = v5141;

    // 0x141c28e26: mov r10, r9
    r10 = v5145;

    // 0x141c28e29: add r9, rcx
    r9 = v5121;

    // 0x141c28e39: add r14, r14
    r14 = v5165;

    // 0x141c28e46: add rcx, r9
    rcx = v5180;

    // 0x141c28e49: mov rdi, rcx
    rdi = v5182;

    // 0x141c28e4c: sub rcx, r14
    rcx = v5182;

    // 0x141c28e98: mov rbx, r9
    rbx = v5155;

    // 0x141c28eab: mov rax, r11
    rax = v5283;

    // 0x141c28efb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4517;

    // 0x141c28f12: mov r14, qword ptr [rbp - 0x18]
    r14 = v3293;

    // 0x141c28f1a: add rcx, qword ptr [rbp - 0x48]
    rcx = v5471;

    // 0x141c28f1e: sub rcx, rax
    rcx = v5493;

    // 0x141c28f25: add rsi, rax
    rsi = v5509;

    // 0x141c28f39: add rax, rcx
    rax = v5527;

    // 0x141c28f46: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4803;

    // 0x141c28f4a: mov r8, rdx
    r8 = v5549;

    // 0x141c28f4d: xor r8, rsi
    r8 = v5547;

    // 0x141c28f54: mov rcx, r8
    rcx = v5560;

    // 0x141c28f5b: mov rdi, r8
    rdi = v5560;

    // 0x141c28f6f: mov r10, rdx
    r10 = v5549;

    // 0x141c28f72: mov r11, rdx
    r11 = v5549;

    // 0x141c28f75: xor r10, r9
    r10 = v5589;

    // 0x141c28f7c: mov rcx, r10
    rcx = v5602;

    // 0x141c28f83: mov rdx, r10
    rdx = v5602;

    // 0x141c28fb5: mov r8, r11
    r8 = v5593;

    // 0x141c28fb8: xor r8, rdi
    r8 = v5670;

    // 0x141c28fbf: mov rcx, r8
    rcx = v5681;

    // 0x141c28fc6: mov r9, r8
    r9 = v5681;

    // 0x141c28ff1: mov r9, r11
    r9 = v5593;

    // 0x141c28ff4: xor r9, rdi
    r9 = v5737;

    // 0x141c28ffb: mov rcx, r9
    rcx = v5748;

    // 0x141c29002: mov r10, r9
    r10 = v5748;

    // 0x141c29036: mov r9, r11
    r9 = v5593;

    // 0x141c29039: xor r9, r8
    r9 = v5820;

    // 0x141c29040: mov rcx, r9
    rcx = v5831;

    // 0x141c29047: mov r10, r9
    r10 = v5831;

    // 0x141c29072: mov rbx, rcx
    rbx = v5892;

    // 0x141c29083: mov r15, qword ptr [rbp - 0x78]
    r15 = v2792;

    // 0x141c29087: mov rdi, r15
    rdi = v5914;

    // 0x141c29091: mov rcx, rdi
    rcx = v5925;

    // 0x141c29098: mov r10, rdi
    r10 = v5925;

    // 0x141c290ac: mov r9, r15
    r9 = v5914;

    // 0x141c290b6: mov rcx, r9
    rcx = v5965;

    // 0x141c290bd: mov r11, r9
    r11 = v5965;

    // 0x141c290d9: mov r12, qword ptr [rbp - 0x50]
    r12 = v2794;

    // 0x141c290f1: sub rdx, rsi
    rdx = v6042;

    // 0x141c2911e: mov r9, r15
    r9 = v5914;

    // 0x141c29128: mov rcx, r9
    rcx = v6103;

    // 0x141c2912f: mov r11, r9
    r11 = v6103;

    // 0x141c29174: mov r9, r15
    r9 = v5914;

    // 0x141c2917e: mov rcx, r9
    rcx = v6203;

    // 0x141c29185: mov r11, r9
    r11 = v6203;

    // 0x141c291c4: mov r9, rax
    r9 = v6297;

    // 0x141c291d5: mov rdi, r15
    rdi = v5914;

    // 0x141c291df: mov rcx, rdi
    rcx = v6328;

    // 0x141c291e6: mov r8, rdi
    r8 = v6328;

    // 0x141c291ed: shr r8, cl
    r8 = v6343;

    // 0x141c29201: add rdx, rsi
    rdx = v6016;

    // 0x141c29204: mov rax, r8
    rax = v6368;

    // 0x141c29207: sub rax, rdx
    rax = v6394;

    // 0x141c29221: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3289;

    // 0x141c29225: mov rsi, rdi
    rsi = v6416;

    // 0x141c29228: xor rsi, rax
    rsi = v6414;

    // 0x141c2922f: mov rcx, rsi
    rcx = v6427;

    // 0x141c29236: mov r13, rsi
    r13 = v6427;

    // 0x141c29244: add rbx, rdx
    rbx = v6386;

    // 0x141c29258: mov rsi, rdi
    rsi = v6416;

    // 0x141c2925b: xor rsi, rdx
    rsi = v6479;

    // 0x141c29262: mov rcx, rsi
    rcx = v6490;

    // 0x141c29269: mov rax, rsi
    rax = v6490;

    // 0x141c29287: mov rsi, rdi
    rsi = v6416;

    // 0x141c2928a: xor rsi, rdx
    rsi = v6537;

    // 0x141c29291: mov rcx, rsi
    rcx = v6548;

    // 0x141c29298: mov r8, rsi
    r8 = v6548;

    // 0x141c292c6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3021;

    // 0x141c292d9: sub r14, rbx
    r14 = v6624;

    // 0x141c292fa: mov rsi, rdi
    rsi = v6416;

    // 0x141c292fd: xor rsi, rdx
    rsi = v6667;

    // 0x141c29304: mov rcx, rsi
    rcx = v6678;

    // 0x141c2930b: mov r8, rsi
    r8 = v6678;

    // 0x141c29346: mov rsi, rdi
    rsi = v6416;

    // 0x141c29349: xor rsi, rdx
    rsi = v6748;

    // 0x141c29350: mov rcx, rsi
    rcx = v6759;

    // 0x141c29357: mov rax, rsi
    rax = v6759;

    // 0x141c2936b: sub rax, rbx
    rax = v6799;

    // 0x141c2936e: sub rax, r14
    rax = v6806;

    // 0x141c2937b: mov r13, qword ptr [rbp - 0x70]
    r13 = v3183;

    // 0x141c2937f: mov rsi, r13
    rsi = v6824;

    // 0x141c29382: xor rsi, rdx
    rsi = t1;

    // 0x141c29385: imul rsi, rdx
    rsi = t2;

    // 0x141c29389: mov rcx, rsi
    rcx = v6835;

    // 0x141c2938c: shr rcx, 0x3c
    rcx = t3;

    // 0x141c29390: mov r11, rsi
    r11 = v6835;

    // 0x141c29393: shr r11, 0x20
    r11 = t4;

    // 0x141c29397: shr r11, cl
    r11 = t5;

    // 0x141c293a7: xor r11, rsi
    r11 = t6;

    // 0x141c293aa: imul r11, rdx
    r11 = t7;

    // 0x141c293b8: mov rsi, r13
    rsi = v6824;

    // 0x141c293bb: xor rsi, rdx
    rsi = t8;

    // 0x141c293be: imul rsi, rdx
    rsi = t9;

    // 0x141c293c2: mov rcx, rsi
    rcx = v6896;

    // 0x141c293c5: shr rcx, 0x3c
    rcx = t10;

    // 0x141c293c9: mov rax, rsi
    rax = v6896;

    // 0x141c293cc: shr rax, 0x20
    rax = t11;

    // 0x141c293d0: shr rax, cl
    rax = t12;

    // 0x141c293d3: xor rax, rsi
    rax = t13;

    // 0x141c293d6: imul rax, rdx
    rax = t14;

    // 0x141c293da: xor rax, r11
    rax = t15;

    // 0x141c293e7: mov rsi, r13
    rsi = v6824;

    // 0x141c293ea: xor rsi, rdx
    rsi = t16;

    // 0x141c293ed: imul rsi, rdx
    rsi = t17;

    // 0x141c293f1: mov rcx, rsi
    rcx = v6954;

    // 0x141c293f4: shr rcx, 0x3c
    rcx = t18;

    // 0x141c293f8: mov r10, rsi
    r10 = v6954;

    // 0x141c293fb: shr r10, 0x20
    r10 = t19;

    // 0x141c293ff: shr r10, cl
    r10 = t20;

    // 0x141c2940c: xor rcx, rax
    rcx = t21;

    // 0x141c2940f: xor r10, rsi
    r10 = t22;

    // 0x141c29412: imul r10, rdx
    r10 = t23;

    // 0x141c29416: xor r10, r11
    r10 = t24;

    // 0x141c29423: xor rax, r10
    rax = t25;

    // 0x141c29426: or rax, rcx
    rax = t26;

    // 0x141c29433: mov rdx, r13
    rdx = v6824;

    // 0x141c29436: xor rdx, rsi
    rdx = t27;

    // 0x141c29439: imul rdx, rsi
    rdx = t28;

    // 0x141c2943d: mov rcx, rdx
    rcx = v7037;

    // 0x141c29440: shr rcx, 0x3c
    rcx = t29;

    // 0x141c29444: mov r10, rdx
    r10 = v7037;

    // 0x141c29447: shr r10, 0x20
    r10 = t30;

    // 0x141c2944b: shr r10, cl
    r10 = t31;

    // 0x141c2944e: xor r10, rdx
    r10 = t32;

    // 0x141c29451: imul r10, rsi
    r10 = t33;

    // 0x141c29455: xor r10, r11
    r10 = t34;

    // 0x141c29462: xor rcx, r10
    rcx = t35;

    // 0x141c29469: mov r9, r12
    r9 = v6020;

    // 0x141c2946f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2991;

    // 0x141c2947a: add rdx, rbx
    rdx = v6460;

    // 0x141c29487: sub rsi, rdx
    rsi = v7120;

    // 0x141c29496: or rcx, rax
    rcx = t36;

    // 0x141c2949e: sete al
    rax = t37;

    // 0x141c294a3: mov r10, rax
    r10 = v7158;

    // 0x141c294b0: mov r12, r13
    r12 = v6824;

    // 0x141c294b3: xor r12, rdi
    r12 = t38;

    // 0x141c294b6: imul r12, rdi
    r12 = t39;

    // 0x141c294ba: mov rcx, r12
    rcx = v7178;

    // 0x141c294bd: shr rcx, 0x3c
    rcx = t40;

    // 0x141c294c1: mov rax, r12
    rax = v7178;

    // 0x141c294c4: shr rax, 0x20
    rax = t41;

    // 0x141c294c8: shr rax, cl
    rax = t42;

    // 0x141c294cb: xor rax, r12
    rax = t43;

    // 0x141c294ce: imul rax, rdi
    rax = t44;

    // 0x141c294d2: xor rax, r11
    rax = t45;

    // 0x141c294d5: sub rax, rbx
    rax = v7218;

    // 0x141c294d8: sub rax, r14
    rax = v7225;

    // 0x141c294db: sub rax, r8
    rax = v7233;

    // 0x141c294de: sub rax, rsi
    rax = v7241;

    // 0x141c294eb: add rcx, rax
    rcx = t46;

    // 0x141c294ee: add rdx, qword ptr [rbp - 0x90]
    rdx = v3144;

    // 0x141c294f5: add rdx, rsi
    rdx = v7267;

    // 0x141c29505: mov r11, r10
    r11 = v7165;

    // 0x141c29510: add rsi, rcx
    rsi = v7285;

    // 0x141c29520: mov r10, qword ptr [rbp - 0x40]
    r10 = v4803;

    // 0x141c29524: mov rax, r10
    rax = v7346;

    // 0x141c2952a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3237;

    // 0x141c29531: mov rdx, r8
    rdx = v7357;

    // 0x141c29534: sub rdx, rax
    rdx = v7359;

    // 0x141c29537: mov r14, qword ptr [rbp - 0x18]
    r14 = v6297;

    // 0x141c2953b: mov rcx, r14
    rcx = v7369;

    // 0x141c2953e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6024;

    // 0x141c29542: or rcx, rdi
    rcx = v7373;

    // 0x141c2954d: add rdx, rax
    rdx = v7350;

    // 0x141c29557: mov r13, r15
    r13 = v6741;

    // 0x141c2955a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6634;

    // 0x141c2955e: or r13, rbx
    r13 = v7418;

    // 0x141c29561: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4478;

    // 0x141c29568: sub rcx, rdx
    rcx = v7427;

    // 0x141c2956f: mov rax, qword ptr [rbp - 0xe0]
    rax = v3157;

    // 0x141c29576: sub rax, rdx
    rax = v7441;

    // 0x141c29579: add rdx, rcx
    rdx = v7437;

    // 0x141c2957c: sub rax, rcx
    rax = v7443;

    // 0x141c2957f: or r11, qword ptr [rbp - 0x10]
    r11 = v7130;

    // 0x141c29587: add rax, rdx
    rax = v7451;

    // 0x141c2958a: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x141c2959a: mov rax, qword ptr [rbp - 0xe8]
    rax = v3170;

    // 0x141c295a1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x141c295a5: sub rax, rdx
    rax = t47;

    // 0x141c295a8: mov rcx, rbx
    rcx = v7418;

    // 0x141c295ab: or rcx, rdi
    rcx = v7373;

    // 0x141c295ae: or rcx, r14
    rcx = v7369;

    // 0x141c295b1: or rcx, r11
    rcx = v7467;

    // 0x141c295b4: or rcx, r15
    rcx = v6741;

    // 0x141c295bb: add rax, rdx
    rax = v7512;

    // 0x141c295c3: mov rdx, r10
    rdx = v7346;

    // 0x141c295c6: mov r15, r8
    r15 = v7357;

    // 0x141c295c9: or rdx, r8
    rdx = v7357;

    // 0x141c295cc: lea rdi, [r10 + r8]
    rdi = v7357;

    // 0x141c295d0: mov r8, r10
    r8 = v7346;

    // 0x141c295d3: mov r9, rdi
    r9 = v7586;

    // 0x141c295d9: mov rsi, r15
    rsi = v7577;

    // 0x141c295e6: and rsi, r10
    rsi = t48;

    // 0x141c295e9: and r9, r10
    r9 = t49;

    // 0x141c295ec: mov rbx, r8
    rbx = v7588;

    // 0x141c295f3: mov rax, r15
    rax = v7577;

    // 0x141c295f6: shr rax, 0x27
    rax = t50;

    // 0x141c295fc: or edx, eax
    rdx = t51;

    // 0x141c29601: adc ebx, eax
    rbx = t52;

    // 0x141c29609: sbb ebx, edx
    rbx = t53;

    // 0x141c2960b: shl rbx, 0x27
    rbx = t54;

    // 0x141c2960f: or rbx, rdi
    rbx = v7687;

    // 0x141c29612: mov rax, qword ptr [rbp - 0xf0]
    rax = v3211;

    // 0x141c29619: sub rax, rbx
    rax = t55;

    // 0x141c29620: add rax, rbx
    rax = v7694;

    // 0x141c29635: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5441;

    // 0x141c29640: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3224;

    // 0x141c29644: sub rcx, rdx
    rcx = v7736;

    // 0x141c29647: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6024;

    // 0x141c2964f: add rdx, rcx
    rdx = v7754;

    // 0x141c29652: sub rax, rdx
    rax = v7738;

    // 0x141c29659: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4491;

    // 0x141c2965d: sub rsi, rdx
    rsi = v7778;

    // 0x141c29660: add rdx, rax
    rdx = v7774;

    // 0x141c29663: sub rsi, rax
    rsi = v7780;

    // 0x141c29666: add rax, rcx
    rax = v7754;

    // 0x141c2966d: add rdx, rsi
    rdx = v7812;

    // 0x141c29670: add rax, rsi
    rax = v7812;

    // 0x141c2967a: add rax, rdx
    rax = v7816;

    // 0x141c29685: mov rax, qword ptr [rbp - 0xa8]
    rax = v6266;

    // 0x141c29693: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6079;

    // 0x141c2969d: or rsi, qword ptr [rbp - 0xf8]
    rsi = v7874;

    // 0x141c296a4: mov r14, qword ptr [rbp - 0x30]
    r14 = v6634;

    // 0x141c296a8: or rsi, r14
    rsi = v7881;

    // 0x141c296ab: or rsi, r11
    rsi = v7890;

    // 0x141c296ae: mov r9, qword ptr [rbp - 0x98]
    r9 = v6741;

    // 0x141c296b5: or rsi, r9
    rsi = v7897;

    // 0x141c296c2: imul rax, rsi
    rax = v7913;

    // 0x141c296d3: imul rcx, r15
    rcx = v7577;

    // 0x141c296e9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2794;

    // 0x141c296fb: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7165;

    // 0x141c296ff: or rcx, rbx
    rcx = v7966;

    // 0x141c2970c: imul rdx, rcx
    rdx = v7982;

    // 0x141c2971d: imul rcx, qword ptr [rbp - 0x88]
    rcx = v3250;

    // 0x141c29737: imul rcx, rsi
    rcx = v8013;

    // 0x141c29748: imul rdx, qword ptr [rbp - 0x100]
    rdx = v3263;

    // 0x141c29758: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4938;

    // 0x141c2975c: sub rax, rdx
    rax = v7948;

    // 0x141c29771: add rcx, rdx
    rcx = v8044;

    // 0x141c29774: sub r8, rcx
    r8 = v7588;

    // 0x141c2977b: mov rax, qword ptr [rbp - 0x108]
    rax = v3276;

    // 0x141c29782: sub rax, rcx
    rax = v8088;

    // 0x141c29785: add rcx, r8
    rcx = v8084;

    // 0x141c29788: sub rax, r8
    rax = v8090;

    // 0x141c2978f: add rax, rcx
    rax = v8098;

    // 0x141c297a4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6368;

    // 0x141c297b5: mov rdx, rcx
    rdx = v8149;

    // 0x141c297c5: mov r10, qword ptr [rbp - 0x10]
    r10 = v7130;

    // 0x141c297cd: add rcx, rax
    rcx = v8161;

    // 0x141c297e2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5892;

    // 0x141c29802: add rcx, rdx
    rcx = v8208;

    // 0x141c29809: sub rdx, rcx
    rdx = v8204;

    // 0x141c29816: add rdi, rdx
    rdi = v8230;

    // 0x141c2981e: sub rdx, rdi
    rdx = v8222;

    // 0x141c2982b: add r8, rdx
    r8 = v8252;

    // 0x141c29832: sub rdx, r8
    rdx = v8244;

    // 0x141c2983f: add rsi, rdx
    rsi = v8274;

    // 0x141c29846: sub rdx, rsi
    rdx = v8266;

    // 0x141c29853: add r9, rdx
    r9 = v8296;

    // 0x141c2985a: sub rdx, r9
    rdx = v8288;

    // 0x141c29867: add r11, rdx
    r11 = v8318;

    // 0x141c2986e: add rax, qword ptr [rbp - 0x58]
    rax = v3198;

    // 0x141c29872: add rax, rcx
    rax = v8332;

    // 0x141c29875: add rax, rdi
    rax = v8340;

    // 0x141c29878: add rax, r8
    rax = v8348;

    // 0x141c2987b: add rax, rsi
    rax = v8356;

    // 0x141c2987e: add rax, r9
    rax = v8364;

    // 0x141c29881: add rax, r11
    rax = v8372;

    // 0x141c2989c: pop rbp
    rbp = v2057;

    // 0x140401845: mov rsp, r12
    rsp = v7486;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7478;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7556;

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
    r9 = v7715;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7844;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7929;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7998;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8029;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8118;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8438;

    // 0x14014ff7b: mov rax, rcx
    rax = v8432;

    // 0x14014ff88: mov r10, rsi
    r10 = v8566;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x5b8c3fb556333400;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8574;

    // 0x14014ff96: mov rcx, r10
    rcx = v8574;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8488;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x31d37f35acaf3399;

    // 0x14014ffb1: or rax, r9
    rax = v8462;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffeb: xor rcx, rdx
    rcx = 0x4fac64a9e4cd8f1c;

    // 0x140150003: sub r9, rdx
    r9 = 0x108bda169a4bade0;

    // 0x140150006: mov rdx, rax
    rdx = v8630;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t56;
    *(uint8_t*)0x7fff001fee4e = t57;
    *(uint8_t*)0x7fff001fee4d = t58;
    *(uint8_t*)0x7fff001fee4c = t59;
    *(uint8_t*)0x7fff001fee4b = t60;
    *(uint8_t*)0x7fff001fee4a = t61;
    *(uint8_t*)0x7fff001fee49 = t62;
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
    *(uint8_t*)0x7fff001fee77 = t63;
    *(uint8_t*)0x7fff001fee76 = t64;
    *(uint8_t*)0x7fff001fee75 = t65;
    *(uint8_t*)0x7fff001fee74 = t66;
    *(uint8_t*)0x7fff001fee73 = t67;
    *(uint8_t*)0x7fff001fee72 = t68;
    *(uint8_t*)0x7fff001fee71 = t69;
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
    *(uint8_t*)0x7fff001fee97 = t70;
    *(uint8_t*)0x7fff001fee96 = t71;
    *(uint8_t*)0x7fff001fee95 = t72;
    *(uint8_t*)0x7fff001fee94 = t73;
    *(uint8_t*)0x7fff001fee93 = t74;
    *(uint8_t*)0x7fff001fee92 = t75;
    *(uint8_t*)0x7fff001fee91 = t76;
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
    *(uint8_t*)0x7fff001feecf = t77;
    *(uint8_t*)0x7fff001feece = t78;
    *(uint8_t*)0x7fff001feecd = t79;
    *(uint8_t*)0x7fff001feecc = t80;
    *(uint8_t*)0x7fff001feecb = t81;
    *(uint8_t*)0x7fff001feeca = t82;
    *(uint8_t*)0x7fff001feec9 = t83;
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
    *(uint8_t*)0x7fff001fee27 = t84;
    *(uint8_t*)0x7fff001fee26 = t85;
    *(uint8_t*)0x7fff001fee25 = t86;
    *(uint8_t*)0x7fff001fee24 = t87;
    *(uint8_t*)0x7fff001fee23 = t88;
    *(uint8_t*)0x7fff001fee22 = t89;
    *(uint8_t*)0x7fff001fee21 = t90;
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
    *(uint8_t*)0x7fff001fef2f = t91;
    *(uint8_t*)0x7fff001fef2e = t92;
    *(uint8_t*)0x7fff001fef2d = t93;
    *(uint8_t*)0x7fff001fef2c = t94;
    *(uint8_t*)0x7fff001fef2b = t95;
    *(uint8_t*)0x7fff001fef2a = t96;
    *(uint8_t*)0x7fff001fef29 = t97;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t98;
    *(uint8_t*)0x7fff001fef3e = t99;
    *(uint8_t*)0x7fff001fef3d = t100;
    *(uint8_t*)0x7fff001fef3c = t101;
    *(uint8_t*)0x7fff001fef3b = t102;
    *(uint8_t*)0x7fff001fef3a = t103;
    *(uint8_t*)0x7fff001fef39 = t104;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t105;
    *(uint8_t*)0x7fff001fef46 = t106;
    *(uint8_t*)0x7fff001fef45 = t107;
    *(uint8_t*)0x7fff001fef44 = t108;
    *(uint8_t*)0x7fff001fef43 = t109;
    *(uint8_t*)0x7fff001fef42 = t110;
    *(uint8_t*)0x7fff001fef41 = t111;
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
    *(uint8_t*)0x7fff001fef67 = t112;
    *(uint8_t*)0x7fff001fef66 = t113;
    *(uint8_t*)0x7fff001fef65 = t114;
    *(uint8_t*)0x7fff001fef64 = t115;
    *(uint8_t*)0x7fff001fef63 = t116;
    *(uint8_t*)0x7fff001fef62 = t117;
    *(uint8_t*)0x7fff001fef61 = t118;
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
    *(uint8_t*)0x7fff001fef97 = t119;
    *(uint8_t*)0x7fff001fef96 = t120;
    *(uint8_t*)0x7fff001fef95 = t121;
    *(uint8_t*)0x7fff001fef94 = t122;
    *(uint8_t*)0x7fff001fef93 = t123;
    *(uint8_t*)0x7fff001fef92 = t124;
    *(uint8_t*)0x7fff001fef91 = t125;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t126;
    *(uint8_t*)0x7fff001fef9e = t127;
    *(uint8_t*)0x7fff001fef9d = t128;
    *(uint8_t*)0x7fff001fef9c = t129;
    *(uint8_t*)0x7fff001fef9b = t130;
    *(uint8_t*)0x7fff001fef9a = t131;
    *(uint8_t*)0x7fff001fef99 = t132;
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
    *(uint8_t*)0x7fff001fefb7 = t133;
    *(uint8_t*)0x7fff001fefb6 = t134;
    *(uint8_t*)0x7fff001fefb5 = t135;
    *(uint8_t*)0x7fff001fefb4 = t136;
    *(uint8_t*)0x7fff001fefb3 = t137;
    *(uint8_t*)0x7fff001fefb2 = t138;
    *(uint8_t*)0x7fff001fefb1 = t139;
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

    // 0x1403966d7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14230c1c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14230c1d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c28723: push rbp
    *(uint8_t*)0x7fff001fee37 = t112;
    *(uint8_t*)0x7fff001fee36 = t113;
    *(uint8_t*)0x7fff001fee35 = t114;
    *(uint8_t*)0x7fff001fee34 = t115;
    *(uint8_t*)0x7fff001fee33 = t116;
    *(uint8_t*)0x7fff001fee32 = t117;
    *(uint8_t*)0x7fff001fee31 = t118;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c28753: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141c2875b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x141c28764: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x141c2877f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2901;

    // 0x141c28783: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c287a8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x93ae7b3db1b8850f;

    // 0x141c287ab: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141c287bb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x93ae7b3db1b88510;

    // 0x141c287c1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2991;

    // 0x141c287d2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xbd8eb56af6c945b8;

    // 0x141c287d9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3021;

    // 0x141c287e7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xbd8eb56af6c945b7;

    // 0x141c287ed: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x6f;
    *(uint8_t*)0x7fff001fede6 = 0xde;
    *(uint8_t*)0x7fff001fede5 = 0x2e;
    *(uint8_t*)0x7fff001fede4 = 0xfd;
    *(uint8_t*)0x7fff001fede3 = 0xb7;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x20;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x141c28806: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3078;

    // 0x141c28827: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfb5cd0d58b628a7f;

    // 0x141c2882e: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3121;

    // 0x141c2883f: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfb5cd0d58b628a80;

    // 0x141c28846: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x8e;
    *(uint8_t*)0x7fff001feda6 = 0x21;
    *(uint8_t*)0x7fff001feda5 = 0xbc;
    *(uint8_t*)0x7fff001feda4 = 0x39;
    *(uint8_t*)0x7fff001feda3 = 0xca;
    *(uint8_t*)0x7fff001feda2 = 0x1e;
    *(uint8_t*)0x7fff001feda1 = 0x7b;
    *(uint64_t*)0x7fff001feda0 = v3144;

    // 0x141c28852: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t140;
    *(uint8_t*)0x7fff001fed56 = t141;
    *(uint8_t*)0x7fff001fed55 = t142;
    *(uint8_t*)0x7fff001fed54 = t143;
    *(uint8_t*)0x7fff001fed53 = t144;
    *(uint8_t*)0x7fff001fed52 = t145;
    *(uint8_t*)0x7fff001fed51 = t146;
    *(uint64_t*)0x7fff001fed50 = v3157;

    // 0x141c2885e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t147;
    *(uint8_t*)0x7fff001fed4e = t148;
    *(uint8_t*)0x7fff001fed4d = t149;
    *(uint8_t*)0x7fff001fed4c = t150;
    *(uint8_t*)0x7fff001fed4b = t151;
    *(uint8_t*)0x7fff001fed4a = t152;
    *(uint8_t*)0x7fff001fed49 = t153;
    *(uint64_t*)0x7fff001fed48 = v3170;

    // 0x141c2886d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t154;
    *(uint8_t*)0x7fff001fedc6 = t155;
    *(uint8_t*)0x7fff001fedc5 = t156;
    *(uint8_t*)0x7fff001fedc4 = t157;
    *(uint8_t*)0x7fff001fedc3 = t158;
    *(uint8_t*)0x7fff001fedc2 = t159;
    *(uint8_t*)0x7fff001fedc1 = t160;
    *(uint64_t*)0x7fff001fedc0 = v3183;

    // 0x141c28881: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3198;

    // 0x141c2888d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t161;
    *(uint8_t*)0x7fff001fed46 = t162;
    *(uint8_t*)0x7fff001fed45 = t163;
    *(uint8_t*)0x7fff001fed44 = t164;
    *(uint8_t*)0x7fff001fed43 = t165;
    *(uint8_t*)0x7fff001fed42 = t166;
    *(uint8_t*)0x7fff001fed41 = t167;
    *(uint64_t*)0x7fff001fed40 = v3211;

    // 0x141c2889c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3224;

    // 0x141c288a8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t168;
    *(uint8_t*)0x7fff001fed66 = t169;
    *(uint8_t*)0x7fff001fed65 = t170;
    *(uint8_t*)0x7fff001fed64 = t171;
    *(uint8_t*)0x7fff001fed63 = t172;
    *(uint8_t*)0x7fff001fed62 = t173;
    *(uint8_t*)0x7fff001fed61 = t174;
    *(uint64_t*)0x7fff001fed60 = v3237;

    // 0x141c288b7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t175;
    *(uint8_t*)0x7fff001fedae = t176;
    *(uint8_t*)0x7fff001fedad = t177;
    *(uint8_t*)0x7fff001fedac = t178;
    *(uint8_t*)0x7fff001fedab = t179;
    *(uint8_t*)0x7fff001fedaa = t180;
    *(uint8_t*)0x7fff001feda9 = t181;
    *(uint64_t*)0x7fff001feda8 = v3250;

    // 0x141c288c6: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t182;
    *(uint8_t*)0x7fff001fed36 = t183;
    *(uint8_t*)0x7fff001fed35 = t184;
    *(uint8_t*)0x7fff001fed34 = t185;
    *(uint8_t*)0x7fff001fed33 = t186;
    *(uint8_t*)0x7fff001fed32 = t187;
    *(uint8_t*)0x7fff001fed31 = t188;
    *(uint64_t*)0x7fff001fed30 = v3263;

    // 0x141c288d5: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t189;
    *(uint8_t*)0x7fff001fed2e = t190;
    *(uint8_t*)0x7fff001fed2d = t191;
    *(uint8_t*)0x7fff001fed2c = t192;
    *(uint8_t*)0x7fff001fed2b = t193;
    *(uint8_t*)0x7fff001fed2a = t194;
    *(uint8_t*)0x7fff001fed29 = t195;
    *(uint64_t*)0x7fff001fed28 = v3276;

    // 0x141c288e8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3293;

    // 0x141c288f2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3308;

    // 0x141c288f6: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3196;

    // 0x141c2891e: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141c2892b: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3289;

    // 0x141c28935: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c28950: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c289c7: cmp edx, esi
    *(bytes<0>*)<sym> = 0xc0000010;

    // 0x141c289e6: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141c28a4a: cmp rax, r12
    *(bytes<0>*)<sym> = v3787;

    // 0x141c28a51: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fed27 = 0x2b;
    *(uint8_t*)0x7fff001fed26 = 0xcd;
    *(uint8_t*)0x7fff001fed25 = 0x89;
    *(uint8_t*)0x7fff001fed24 = 0x5c;
    *(uint8_t*)0x7fff001fed23 = 0x8c;
    *(uint8_t*)0x7fff001fed22 = 0x53;
    *(uint8_t*)0x7fff001fed21 = 0xaa;
    *(uint64_t*)0x7fff001fed20 = v3752;

    // 0x141c28a79: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c28a91: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c28a9f: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c28afd: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4046;

    // 0x141c28b0f: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c28b28: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c28b31: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c28b85: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x30;

    // 0x141c28bd6: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x400;

    // 0x141c28bed: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x141c28c23: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x2b;
    *(uint8_t*)0x7fff001fed6e = 0xcd;
    *(uint8_t*)0x7fff001fed6d = 0x89;
    *(uint8_t*)0x7fff001fed6c = 0x5c;
    *(uint8_t*)0x7fff001fed6b = 0x8c;
    *(uint8_t*)0x7fff001fed6a = 0x53;
    *(uint8_t*)0x7fff001fed69 = 0xaa;
    *(uint64_t*)0x7fff001fed68 = v4478;

    // 0x141c28c2e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x2b;
    *(uint8_t*)0x7fff001fee0e = 0xcd;
    *(uint8_t*)0x7fff001fee0d = 0x89;
    *(uint8_t*)0x7fff001fee0c = 0x5c;
    *(uint8_t*)0x7fff001fee0b = 0x8c;
    *(uint8_t*)0x7fff001fee0a = 0x53;
    *(uint8_t*)0x7fff001fee09 = 0xaa;
    *(uint64_t*)0x7fff001fee08 = v4491;

    // 0x141c28c70: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4517;

    // 0x141c28ce3: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x141c28cfb: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c28d10: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4803;

    // 0x141c28d6b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4938;

    // 0x141c28eb5: cmp r8, r10
    *(bytes<0>*)<sym> = v5141;

    // 0x141c28ebc: cmp r11, r10
    *(bytes<0>*)<sym> = v5283;

    // 0x141c28eda: cmp rdi, rbx
    *(bytes<0>*)<sym> = v5301;

    // 0x141c28ee2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c28ef4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xeb;
    *(uint8_t*)0x7fff001fed76 = 0x88;
    *(uint8_t*)0x7fff001fed75 = 0x4b;
    *(uint8_t*)0x7fff001fed74 = 0x3e;
    *(uint8_t*)0x7fff001fed73 = 0xae;
    *(uint8_t*)0x7fff001fed72 = 0x53;
    *(uint8_t*)0x7fff001fed71 = 0x54;
    *(uint64_t*)0x7fff001fed70 = v5441;

    // 0x141c29065: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x829f4377d0f72b32;

    // 0x141c29075: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5892;

    // 0x141c290e3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6024;

    // 0x141c2910d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6079;

    // 0x141c29143: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5539;

    // 0x141c29163: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6179;

    // 0x141c291ac: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6266;

    // 0x141c291c7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6297;

    // 0x141c291fa: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x7;
    *(uint8_t*)0x7fff001fed96 = 0x95;
    *(uint8_t*)0x7fff001fed95 = 0xe8;
    *(uint8_t*)0x7fff001fed94 = 0x3d;
    *(uint8_t*)0x7fff001fed93 = 0x99;
    *(uint8_t*)0x7fff001fed92 = 0x17;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v6368;

    // 0x141c292df: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6634;

    // 0x141c29329: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x84319efdd0b155e5;

    // 0x141c2948e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7130;

    // 0x141c29508: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7165;

    // 0x141c29513: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xd8;
    *(uint8_t*)0x7fff001fee16 = 0x3f;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x86;
    *(uint8_t*)0x7fff001fee13 = 0xc;
    *(uint8_t*)0x7fff001fee12 = 0xf7;
    *(uint8_t*)0x7fff001fee11 = 0x2;
    *(uint64_t*)0x7fff001fee10 = v7310;

    // 0x141c29545: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7375;

    // 0x141c29550: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6741;

    // 0x141c29591: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xd8;
    *(uint8_t*)0x7fff001fee46 = 0x3f;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x86;
    *(uint8_t*)0x7fff001fee43 = 0xc;
    *(uint8_t*)0x7fff001fee42 = 0xf7;
    *(uint8_t*)0x7fff001fee41 = 0x2;
    *(uint64_t*)0x7fff001fee40 = v7310;

    // 0x141c29595: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7478;

    // 0x141c295be: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v7556;

    // 0x141c295fc: or edx, eax
    *(bytes<0>*)<sym> = t196;

    // 0x141c295fe: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c29601: adc ebx, eax
    *(bytes<0>*)<sym> = t196;

    // 0x141c29606: cmp r9, rdi
    *(bytes<0>*)<sym> = v7611;

    // 0x141c29609: sbb ebx, edx
    *(bytes<0>*)<sym> = t197;

    // 0x141c29623: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v7715;

    // 0x141c2967d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7844;

    // 0x141c296d7: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t205;
    *(uint8_t*)0x7fff001fef46 = t206;
    *(uint8_t*)0x7fff001fef45 = t207;
    *(uint8_t*)0x7fff001fef44 = t208;
    *(uint8_t*)0x7fff001fef43 = t209;
    *(uint8_t*)0x7fff001fef42 = t210;
    *(uint8_t*)0x7fff001fef41 = t211;
    *(uint64_t*)0x7fff001fef40 = v7929;

    // 0x141c29725: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
    *(uint64_t*)0x7fff001fef60 = v7998;

    // 0x141c29750: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
    *(uint64_t*)0x7fff001fef98 = v8029;

    // 0x141c29792: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8118;

    // 0x141c297d0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8175;

    // 0x140401848: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x14040184d;

    // 0x140401855: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x140401859;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t226;
    *(uint8_t*)0x7fff001feff6 = t227;
    *(uint8_t*)0x7fff001feff5 = t228;
    *(uint8_t*)0x7fff001feff4 = t229;
    *(uint8_t*)0x7fff001feff3 = t230;
    *(uint8_t*)0x7fff001feff2 = t231;
    *(uint8_t*)0x7fff001feff1 = t232;
    *(uint64_t*)0x7fff001feff0 = v8444;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t233;
    *(uint8_t*)0x7fff001fefee = t234;
    *(uint8_t*)0x7fff001fefed = t235;
    *(uint8_t*)0x7fff001fefec = t236;
    *(uint8_t*)0x7fff001fefeb = t237;
    *(uint8_t*)0x7fff001fefea = t238;
    *(uint8_t*)0x7fff001fefe9 = t239;
    *(uint64_t*)0x7fff001fefe8 = v8452;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t240;
    *(uint8_t*)0x7fff001fefe6 = t241;
    *(uint8_t*)0x7fff001fefe5 = t242;
    *(uint8_t*)0x7fff001fefe4 = t243;
    *(uint8_t*)0x7fff001fefe3 = t244;
    *(uint8_t*)0x7fff001fefe2 = t245;
    *(uint8_t*)0x7fff001fefe1 = t246;
    *(uint64_t*)0x7fff001fefe0 = v8484;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t247;
    *(uint8_t*)0x7fff001fefde = t248;
    *(uint8_t*)0x7fff001fefdd = t249;
    *(uint8_t*)0x7fff001fefdc = t250;
    *(uint8_t*)0x7fff001fefdb = t251;
    *(uint8_t*)0x7fff001fefda = t252;
    *(uint8_t*)0x7fff001fefd9 = t253;
    *(uint64_t*)0x7fff001fefd8 = v8482;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x108bda169a4bae32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x108bda169a4bae34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;
```
