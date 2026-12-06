# Devirtualized pseudocode — chain driver_140475f93

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140475f93` |
| seed | `0xb7ffd183534b09a0` |
| insns_emulated | `3580` |
| expected_insns | `854` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf29b21948cf8be41` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 871 |
| raw mem_writes | 6243 |
| stmts after lifting | 1966 |
| constant-only writes before fold | 1253 |
| constant-only writes after fold  | 1253 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 689 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x2ac0ecab0fc00dca
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf29b21948cf8be43
```

## CSE common sub-expressions

```
    t1 = (v5709 & v5711)
    t2 = (v5713 + v5713)
    t3 = (v5707 + v5711)
    t4 = (v5728 - v5720)
    t5 = (v5842 & v5840)
    t6 = (v5730 & v5840)
    t7 = (v5867 >> 0x2a)
    t8 = (v5883 >> 0x29)
    t9 = zext<?>(v5903)
   t10 = zext<?>(v5919)
   t11 = (v5732 & v5840)
   t12 = zext<?>(v5943)
   t13 = (v5944 << 0x2a)
   t14 = (v5961 + v5952)
   t15 = (v5999 & v5997)
   t16 = (v6001 + v6001)
   t17 = (v5997 + v5707)
   t18 = (v6016 - v6008)
   t19 = (v6036 & v6034)
   t20 = (v6024 & v6034)
   t21 = (v6026 & v6034)
   t22 = (v6110 >> 0x27)
   t23 = (v6119 >> 0x26)
   t24 = zext<?>(v6128)
   t25 = concat(0x0, (((~(v6145) & ~(v6149)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v6153)
   t27 = zext<?>(v6184)
   t28 = zext<?>(v6193)
   t29 = zext<?>(v6210)
   t30 = (v6211 << 0x27)
   t31 = (v6202 + v6219)
   t32 = (v6426 & v5707)
   t33 = (v6428 + v6428)
   t34 = (v5707 + v6443)
   t35 = (v6445 - v6435)
   t36 = (v6453 & v6463)
   t37 = zext<?>(v6474)
   t38 = zext<?>(v6490)
   t39 = (v6455 & v6463)
   t40 = zext<?>(v6514)
   t41 = zext<?>(v6523)
   t42 = (v6524 << 0x2a)
   t43 = (v6532 | v6499)
   t44 = (v6546 - v6539)
   t45 = -(v6539)
   t46 = (v7088 * v7182)
   t47 = (v7188 >> 0x20)
   t48 = (v7197 >> 0x3c)
   t49 = (v7206 >> (zext<64>(extract<7:0>(v7199)) & 0x3f))
   t50 = (v7208 ^ v7184)
   t51 = (v7224 * v7182)
   t52 = (v7231 ^ v7178)
   t53 = (v7190 >> (zext<64>(extract<7:0>(v7199)) & 0x3f))
   t54 = (v7242 ^ v7184)
   t55 = (v7249 * v7182)
   t56 = (v7256 ^ v7178)
   t57 = (v7267 * v7235)
   t58 = -(v7269)
   t59 = (v7285 * v7235)
   t60 = -(v7287)
   t61 = (v7303 * v7260)
   t62 = (v7309 ^ v7178)
   t63 = (v7311 ^ v7305)
   t64 = (v7341 * v7235)
   t65 = (v7347 - v7343)
   t66 = extract<63:56>(v2048)
   t67 = extract<55:48>(v2048)
   t68 = extract<47:40>(v2048)
   t69 = extract<39:32>(v2048)
   t70 = extract<31:24>(v2048)
   t71 = extract<23:16>(v2048)
   t72 = extract<15:8>(v2048)
   t73 = extract<63:56>(v2050)
   t74 = extract<55:48>(v2050)
   t75 = extract<47:40>(v2050)
   t76 = extract<39:32>(v2050)
   t77 = extract<31:24>(v2050)
   t78 = extract<23:16>(v2050)
   t79 = extract<15:8>(v2050)
   t80 = extract<63:56>(v2054)
   t81 = extract<55:48>(v2054)
   t82 = extract<47:40>(v2054)
   t83 = extract<39:32>(v2054)
   t84 = extract<31:24>(v2054)
   t85 = extract<23:16>(v2054)
   t86 = extract<15:8>(v2054)
   t87 = extract<63:56>(v2058)
   t88 = extract<55:48>(v2058)
   t89 = extract<47:40>(v2058)
   t90 = extract<39:32>(v2058)
   t91 = extract<31:24>(v2058)
   t92 = extract<23:16>(v2058)
   t93 = extract<15:8>(v2058)
   t94 = extract<63:56>(v2056)
   t95 = extract<55:48>(v2056)
   t96 = extract<47:40>(v2056)
   t97 = extract<39:32>(v2056)
   t98 = extract<31:24>(v2056)
   t99 = extract<23:16>(v2056)
  t100 = extract<15:8>(v2056)
  t101 = extract<63:56>(v2051)
  t102 = extract<55:48>(v2051)
  t103 = extract<47:40>(v2051)
  t104 = extract<39:32>(v2051)
  t105 = extract<31:24>(v2051)
  t106 = extract<23:16>(v2051)
  t107 = extract<15:8>(v2051)
  t108 = extract<63:56>(v2053)
  t109 = extract<55:48>(v2053)
  t110 = extract<47:40>(v2053)
  t111 = extract<39:32>(v2053)
  t112 = extract<31:24>(v2053)
  t113 = extract<23:16>(v2053)
  t114 = extract<15:8>(v2053)
  t115 = extract<63:56>(v2055)
  t116 = extract<55:48>(v2055)
  t117 = extract<47:40>(v2055)
  t118 = extract<39:32>(v2055)
  t119 = extract<31:24>(v2055)
  t120 = extract<23:16>(v2055)
  t121 = extract<15:8>(v2055)
  t122 = extract<63:56>(v2057)
  t123 = extract<55:48>(v2057)
  t124 = extract<47:40>(v2057)
  t125 = extract<39:32>(v2057)
  t126 = extract<31:24>(v2057)
  t127 = extract<23:16>(v2057)
  t128 = extract<15:8>(v2057)
  t129 = extract<63:56>(v2403)
  t130 = extract<55:48>(v2403)
  t131 = extract<47:40>(v2403)
  t132 = extract<39:32>(v2403)
  t133 = extract<31:24>(v2403)
  t134 = extract<23:16>(v2403)
  t135 = extract<15:8>(v2403)
  t136 = extract<63:56>(v2059)
  t137 = extract<55:48>(v2059)
  t138 = extract<47:40>(v2059)
  t139 = extract<39:32>(v2059)
  t140 = extract<31:24>(v2059)
  t141 = extract<23:16>(v2059)
  t142 = extract<15:8>(v2059)
  t143 = extract<63:56>(v2049)
  t144 = extract<55:48>(v2049)
  t145 = extract<47:40>(v2049)
  t146 = extract<39:32>(v2049)
  t147 = extract<31:24>(v2049)
  t148 = extract<23:16>(v2049)
  t149 = extract<15:8>(v2049)
  t150 = extract<63:56>(v2805)
  t151 = extract<55:48>(v2805)
  t152 = extract<47:40>(v2805)
  t153 = extract<39:32>(v2805)
  t154 = extract<31:24>(v2805)
  t155 = extract<23:16>(v2805)
  t156 = extract<15:8>(v2805)
  t157 = extract<63:56>(v2950)
  t158 = extract<55:48>(v2950)
  t159 = extract<47:40>(v2950)
  t160 = extract<39:32>(v2950)
  t161 = extract<31:24>(v2950)
  t162 = extract<23:16>(v2950)
  t163 = extract<15:8>(v2950)
  t164 = extract<63:56>(v3028)
  t165 = extract<55:48>(v3028)
  t166 = extract<47:40>(v3028)
  t167 = extract<39:32>(v3028)
  t168 = extract<31:24>(v3028)
  t169 = extract<23:16>(v3028)
  t170 = extract<15:8>(v3028)
  t171 = extract<63:56>(v5885)
  t172 = extract<55:48>(v5885)
  t173 = extract<47:40>(v5885)
  t174 = extract<39:32>(v5885)
  t175 = extract<31:24>(v5885)
  t176 = extract<23:16>(v5885)
  t177 = extract<15:8>(v5885)
  t178 = (0x30 & extract<31:0>(v5885))
  t179 = (v5851 - v5844)
  t180 = ((0x18 + extract<31:0>(v5869)) + zext<?>(v5913))
  t181 = (v5851 - v5928)
  t182 = (v5919 - (v5903 + zext<?>(v5937)))
  t183 = (extract<31:0>(v6121) & 0x1f2ce7c)
  t184 = (v6052 - v6045)
  t185 = (extract<31:0>(v6151) | v6128)
  t186 = (v6045 - v6038)
  t187 = (extract<31:0>(v6112) + zext<?>(v6163))
  t188 = (v6184 - v6153)
  t189 = (v6193 + 0xf9673e)
  t190 = (extract<31:0>(v6472) & 0x3150a9)
  t191 = (v6465 - v6443)
  t192 = (extract<31:0>(v5869) + zext<?>(v6484))
  t193 = (v6465 - v6499)
  t194 = (v6490 - (v6474 + zext<?>(v6508)))
  t195 = (v6514 + 0x38a854)
  t196 = extract<63:56>(v6642)
  t197 = extract<55:48>(v6642)
  t198 = extract<47:40>(v6642)
  t199 = extract<39:32>(v6642)
  t200 = extract<31:24>(v6642)
  t201 = extract<23:16>(v6642)
  t202 = extract<15:8>(v6642)
  t203 = extract<63:56>(v7068)
  t204 = extract<55:48>(v7068)
  t205 = extract<47:40>(v7068)
  t206 = extract<39:32>(v7068)
  t207 = extract<31:24>(v7068)
  t208 = extract<23:16>(v7068)
  t209 = extract<15:8>(v7068)
  t210 = extract<63:56>(v7044)
  t211 = extract<55:48>(v7044)
  t212 = extract<47:40>(v7044)
  t213 = extract<39:32>(v7044)
  t214 = extract<31:24>(v7044)
  t215 = extract<23:16>(v7044)
  t216 = extract<15:8>(v7044)
  t217 = extract<63:56>(v7052)
  t218 = extract<55:48>(v7052)
  t219 = extract<47:40>(v7052)
  t220 = extract<39:32>(v7052)
  t221 = extract<31:24>(v7052)
  t222 = extract<23:16>(v7052)
  t223 = extract<15:8>(v7052)
  t224 = extract<63:56>(v7084)
  t225 = extract<55:48>(v7084)
  t226 = extract<47:40>(v7084)
  t227 = extract<39:32>(v7084)
  t228 = extract<31:24>(v7084)
  t229 = extract<23:16>(v7084)
  t230 = extract<15:8>(v7084)
  t231 = extract<63:56>(v7082)
  t232 = extract<55:48>(v7082)
  t233 = extract<47:40>(v7082)
  t234 = extract<39:32>(v7082)
  t235 = extract<31:24>(v7082)
  t236 = extract<23:16>(v7082)
  t237 = extract<15:8>(v7082)
  t238 = extract<7:0>(v7343)
  t239 = (0x2 * extract<7:0>(v7343))
  t240 = (0x3 * extract<7:0>(v7343))
  t241 = (0x4 * extract<7:0>(v7343))
  t242 = (0x5 * extract<7:0>(v7343))
  t243 = (0x6 * extract<7:0>(v7343))
  t244 = (0x7 * extract<7:0>(v7343))
  t245 = (0x8 * extract<7:0>(v7343))
  t246 = (0x9 * extract<7:0>(v7343))
  t247 = (0xa * extract<7:0>(v7343))
  t248 = (0xb * extract<7:0>(v7343))
  t249 = (0xc * extract<7:0>(v7343))
  t250 = (0xd * extract<7:0>(v7343))
  t251 = (0xe * extract<7:0>(v7343))
  t252 = (0xf * extract<7:0>(v7343))
  t253 = (0x10 * extract<7:0>(v7343))
  t254 = (0x11 * extract<7:0>(v7343))
  t255 = (0x12 * extract<7:0>(v7343))
  t256 = (0x13 * extract<7:0>(v7343))
  t257 = (0x14 * extract<7:0>(v7343))
  t258 = (0x15 * extract<7:0>(v7343))
  t259 = (0x16 * extract<7:0>(v7343))
  t260 = (0x17 * extract<7:0>(v7343))
  t261 = (0x18 * extract<7:0>(v7343))
  t262 = (0x19 * extract<7:0>(v7343))
  t263 = (0x1a * extract<7:0>(v7343))
  t264 = (0x1b * extract<7:0>(v7343))
  t265 = (0x1c * extract<7:0>(v7343))
  t266 = (0x1d * extract<7:0>(v7343))
  t267 = (0x1e * extract<7:0>(v7343))
  t268 = (0x1f * extract<7:0>(v7343))
  t269 = (0x20 * extract<7:0>(v7343))
  t270 = (0x21 * extract<7:0>(v7343))
  t271 = (0x22 * extract<7:0>(v7343))
  t272 = (0x23 * extract<7:0>(v7343))
  t273 = (0x24 * extract<7:0>(v7343))
  t274 = (0x25 * extract<7:0>(v7343))
  t275 = (0x26 * extract<7:0>(v7343))
  t276 = (0x27 * extract<7:0>(v7343))
  t277 = (0x28 * extract<7:0>(v7343))
  t278 = (0x29 * extract<7:0>(v7343))
  t279 = (0x2a * extract<7:0>(v7343))
  t280 = (0x2b * extract<7:0>(v7343))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410774f4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401a9cf5: mov rbp, rsp
    rbp = v2770;

    // 0x1401a9cff: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1401a9d0a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1401a9d1c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1401a9d36: mov rax, rcx
    rax = v2850;

    // 0x1401a9d3d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1401a9d56: mov rsi, rdi
    rsi = v2865;

    // 0x1401a9d59: mov r10, rdi
    r10 = v2865;

    // 0x1401a9d73: add rcx, rdi
    rcx = v2876;

    // 0x1401a9d8e: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1401a9dad: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1401a9dbc: sub rdx, rdi
    rdx = v2972;

    // 0x1401a9dcc: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1401a9ddc: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1401a9df6: mov r13, r10
    r13 = v2880;

    // 0x1401a9df9: mov r9, r10
    r9 = v2880;

    // 0x1401a9e2e: mov r10, rax
    r10 = v3041;

    // 0x1401a9e31: xor r10, rdi
    r10 = v3106;

    // 0x1401a9e38: mov rcx, r10
    rcx = v3117;

    // 0x1401a9e3f: mov rsi, r10
    rsi = v3117;

    // 0x1401a9e53: mov r15, rax
    r15 = v3041;

    // 0x1401a9e56: xor r15, r14
    r15 = v3146;

    // 0x1401a9e5d: mov rcx, r15
    rcx = v3157;

    // 0x1401a9e64: mov rbx, r15
    rbx = v3157;

    // 0x1401a9e96: mov rdi, rax
    rdi = v3041;

    // 0x1401a9e99: xor rdi, rsi
    rdi = v3224;

    // 0x1401a9ea0: mov rcx, rdi
    rcx = v3235;

    // 0x1401a9ea7: mov r10, rdi
    r10 = v3235;

    // 0x1401a9ee6: mov r9, rdx
    r9 = v3293;

    // 0x1401a9efc: mov r15, rax
    r15 = v3041;

    // 0x1401a9eff: xor r15, r14
    r15 = v3347;

    // 0x1401a9f06: mov rcx, r15
    rcx = v3358;

    // 0x1401a9f14: mov r12, r15
    r12 = v3358;

    // 0x1401a9f69: mov rdx, rax
    rdx = v3041;

    // 0x1401a9f6c: mov r14, rax
    r14 = v3041;

    // 0x1401a9f6f: xor r14, r12
    r14 = v3464;

    // 0x1401a9f76: mov rcx, r14
    rcx = v3477;

    // 0x1401a9f7d: mov r13, r14
    r13 = v3477;

    // 0x1401a9fa5: mov r12, rax
    r12 = v3041;

    // 0x1401a9fa8: xor r12, r14
    r12 = v3527;

    // 0x1401a9faf: mov rcx, r12
    rcx = v3538;

    // 0x1401a9fb6: mov r15, r12
    r15 = v3538;

    // 0x1401a9fca: mov rax, r13
    rax = v3523;

    // 0x1401a9fe4: mov r13, rdx
    r13 = v3466;

    // 0x1401a9feb: xor r13, r14
    r13 = v3596;

    // 0x1401a9ff2: mov rcx, r13
    rcx = v3618;

    // 0x1401a9ff9: mov r15, r13
    r15 = v3618;

    // 0x1401aa022: add r8, rsi
    r8 = v3439;

    // 0x1401aa03e: xor rdx, r14
    rdx = v3717;

    // 0x1401aa045: mov rcx, rdx
    rcx = v3726;

    // 0x1401aa04c: mov r13, rdx
    r13 = v3726;

    // 0x1401aa07c: mov r14, rcx
    r14 = v3787;

    // 0x1401aa083: add rdi, rsi
    rdi = v3439;

    // 0x1401aa086: sub rdi, r8
    rdi = v3811;

    // 0x1401aa089: mov rax, qword ptr [rbp - 0x30]
    rax = v2880;

    // 0x1401aa090: add r9, r8
    r9 = v3829;

    // 0x1401aa093: mov r13, qword ptr [rbp - 0x20]
    r13 = v2937;

    // 0x1401aa09b: add r9, rdi
    r9 = v3837;

    // 0x1401aa0af: mov r8, qword ptr [rbp - 0x28]
    r8 = v3060;

    // 0x1401aa0d0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3302;

    // 0x1401aa105: add rcx, rdx
    rcx = v3920;

    // 0x1401aa10c: add r9, rdx
    r9 = v3920;

    // 0x1401aa112: mov rdi, qword ptr [rbp - 8]
    rdi = v2850;

    // 0x1401aa11a: sub r9, rcx
    r9 = v3971;

    // 0x1401aa11d: add rsi, rcx
    rsi = v3979;

    // 0x1401aa124: mov r14, r13
    r14 = v3845;

    // 0x1401aa127: add rsi, r9
    rsi = v4001;

    // 0x1401aa158: mov r13, rdi
    r13 = v3987;

    // 0x1401aa16f: sub rcx, rdx
    rcx = v4085;

    // 0x1401aa186: add rax, rdx
    rax = v4111;

    // 0x1401aa19a: add rcx, rdi
    rcx = v4129;

    // 0x1401aa1ab: mov r8, qword ptr [rbp - 0x80]
    r8 = v3011;

    // 0x1401aa1af: mov rdi, r8
    rdi = v4162;

    // 0x1401aa1b2: xor rdi, rdx
    rdi = v4160;

    // 0x1401aa1b9: mov rcx, rdi
    rcx = v4173;

    // 0x1401aa1c0: mov rax, rdi
    rax = v4173;

    // 0x1401aa1d7: mov r9, r8
    r9 = v4162;

    // 0x1401aa1da: mov r14, r8
    r14 = v4162;

    // 0x1401aa1dd: xor r9, rdi
    r9 = v4209;

    // 0x1401aa1e4: mov rcx, r9
    rcx = v4222;

    // 0x1401aa1eb: mov r8, r9
    r8 = v4222;

    // 0x1401aa20a: mov rdi, r14
    rdi = v4213;

    // 0x1401aa20d: mov r15, r14
    r15 = v4213;

    // 0x1401aa210: xor rdi, rdx
    rdi = v4266;

    // 0x1401aa217: mov rcx, rdi
    rcx = v4279;

    // 0x1401aa21e: mov r14, rdi
    r14 = v4279;

    // 0x1401aa249: mov rdi, r15
    rdi = v4270;

    // 0x1401aa24c: xor rdi, rdx
    rdi = v4335;

    // 0x1401aa253: mov rcx, rdi
    rcx = v4346;

    // 0x1401aa25a: mov r14, rdi
    r14 = v4346;

    // 0x1401aa2a5: mov r14, r15
    r14 = v4270;

    // 0x1401aa2a8: xor r14, r9
    r14 = v4446;

    // 0x1401aa2af: mov rcx, r14
    rcx = v4457;

    // 0x1401aa2b6: mov r15, r14
    r15 = v4457;

    // 0x1401aa2e1: mov r8, rax
    r8 = v4518;

    // 0x1401aa2f2: mov r14, qword ptr [rbp - 0x40]
    r14 = v3466;

    // 0x1401aa2f6: mov rdi, r14
    rdi = v4540;

    // 0x1401aa2f9: xor rdi, rax
    rdi = v4538;

    // 0x1401aa300: mov rcx, rdi
    rcx = v4551;

    // 0x1401aa307: mov r9, rdi
    r9 = v4551;

    // 0x1401aa333: sub rax, rdx
    rax = v4622;

    // 0x1401aa33a: add rax, rdx
    rax = v4598;

    // 0x1401aa33d: sub r9, rax
    r9 = v4591;

    // 0x1401aa357: mov rdx, r14
    rdx = v4540;

    // 0x1401aa35a: mov r15, r14
    r15 = v4540;

    // 0x1401aa35d: xor r15, r11
    r15 = v4662;

    // 0x1401aa364: mov rcx, r15
    rcx = v4675;

    // 0x1401aa36b: mov r9, r15
    r9 = v4675;

    // 0x1401aa37f: mov r12, rdx
    r12 = v4664;

    // 0x1401aa382: xor r12, r14
    r12 = v4704;

    // 0x1401aa389: mov rcx, r12
    rcx = v4715;

    // 0x1401aa390: mov rdi, r12
    rdi = v4715;

    // 0x1401aa3c2: mov r14, rdx
    r14 = v4664;

    // 0x1401aa3c5: xor r14, r9
    r14 = v4782;

    // 0x1401aa3cc: mov rcx, r14
    rcx = v4793;

    // 0x1401aa3d3: mov r15, r14
    r15 = v4793;

    // 0x1401aa410: mov r14, rdx
    r14 = v4664;

    // 0x1401aa413: xor r14, r11
    r14 = v4880;

    // 0x1401aa41a: mov rcx, r14
    rcx = v4891;

    // 0x1401aa421: mov r15, r14
    r15 = v4891;

    // 0x1401aa456: mov r15, r9
    r15 = v4961;

    // 0x1401aa467: mov r9, rdx
    r9 = v4664;

    // 0x1401aa46a: xor r9, r8
    r9 = v4981;

    // 0x1401aa471: mov rcx, r9
    rcx = v4992;

    // 0x1401aa478: mov r11, r9
    r11 = v4992;

    // 0x1401aa48c: add rbx, rax
    rbx = v4636;

    // 0x1401aa48f: sub r11, rbx
    r11 = v5032;

    // 0x1401aa4a9: mov r9, rdx
    r9 = v4664;

    // 0x1401aa4ac: xor r9, r8
    r9 = v5065;

    // 0x1401aa4b3: mov rcx, r9
    rcx = v5076;

    // 0x1401aa4ba: mov rdi, r9
    rdi = v5076;

    // 0x1401aa4d1: mov r14, rdx
    r14 = v4664;

    // 0x1401aa4d4: mov r10, rdx
    r10 = v4664;

    // 0x1401aa4d7: xor r14, r9
    r14 = v5112;

    // 0x1401aa4de: mov rcx, r14
    rcx = v5125;

    // 0x1401aa4e5: mov r11, r14
    r11 = v5125;

    // 0x1401aa507: mov r9, rdx
    r9 = v4664;

    // 0x1401aa50a: xor r9, r8
    r9 = v5176;

    // 0x1401aa511: mov rcx, r9
    rcx = v5187;

    // 0x1401aa518: mov r14, r9
    r14 = v5187;

    // 0x1401aa54a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2831;

    // 0x1401aa551: mov r13, qword ptr [rbp - 0x20]
    r13 = v2937;

    // 0x1401aa56a: sub rdi, rdx
    rdi = v5282;

    // 0x1401aa589: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3851;

    // 0x1401aa5a3: mov r14, r10
    r14 = v5116;

    // 0x1401aa5a6: xor r14, r9
    r14 = v5335;

    // 0x1401aa5ad: mov rcx, r14
    rcx = v5346;

    // 0x1401aa5b4: mov r15, r14
    r15 = v5346;

    // 0x1401aa5c8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4141;

    // 0x1401aa5da: mov r9, r13
    r9 = v5260;

    // 0x1401aa609: mov r8, r10
    r8 = v5116;

    // 0x1401aa60c: xor r8, rsi
    r8 = v5451;

    // 0x1401aa613: mov rcx, r8
    rcx = v5462;

    // 0x1401aa61a: mov r12, r8
    r12 = v5462;

    // 0x1401aa62e: mov rcx, r12
    rcx = v5502;

    // 0x1401aa631: sub rcx, rbx
    rcx = v5509;

    // 0x1401aa634: sub rcx, rax
    rcx = v5511;

    // 0x1401aa637: sub rcx, rdi
    rcx = v5519;

    // 0x1401aa647: mov r11, qword ptr [rbp - 0x58]
    r11 = v3787;

    // 0x1401aa65c: xor r10, r8
    r10 = v5565;

    // 0x1401aa663: mov rcx, r10
    rcx = v5574;

    // 0x1401aa66a: mov r9, r10
    r9 = v5574;

    // 0x1401aa67f: sub r9, rbx
    r9 = v5614;

    // 0x1401aa682: sub r9, rax
    r9 = v5621;

    // 0x1401aa689: sub r9, rdi
    r9 = v5629;

    // 0x1401aa68c: sub r9, rsi
    r9 = v5641;

    // 0x1401aa69c: mov rcx, qword ptr [rbp - 8]
    rcx = v5269;

    // 0x1401aa6a0: add rcx, qword ptr [rbp - 0x88]
    rcx = v2792;

    // 0x1401aa6a7: add rcx, rdi
    rcx = v5669;

    // 0x1401aa6aa: add rcx, rsi
    rcx = v5677;

    // 0x1401aa6b1: add rcx, rax
    rcx = v5685;

    // 0x1401aa6b4: mov rdx, rcx
    rdx = v5697;

    // 0x1401aa6b7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2950;

    // 0x1401aa6be: mov rax, rbx
    rax = v5707;

    // 0x1401aa6c1: mov r8, qword ptr [rbp - 0x50]
    r8 = v2818;

    // 0x1401aa6c5: and rax, r8
    rax = t1;

    // 0x1401aa6c8: add rax, rax
    rax = t2;

    // 0x1401aa6cb: lea rdi, [rbx + r8]
    rdi = t3;

    // 0x1401aa6cf: mov rcx, rdi
    rcx = v5728;

    // 0x1401aa6d2: sub rdi, rax
    rdi = t4;

    // 0x1401aa6f8: mov r10, qword ptr [rbp - 0x60]
    r10 = v2805;

    // 0x1401aa6fc: mov r9, qword ptr [rbp - 0x18]
    r9 = v5320;

    // 0x1401aa700: sub r10, r9
    r10 = v5782;

    // 0x1401aa703: mov rax, qword ptr [rbp - 0x38]
    rax = v4518;

    // 0x1401aa707: or rax, qword ptr [rbp - 0x30]
    rax = v4604;

    // 0x1401aa713: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4961;

    // 0x1401aa717: or rdx, qword ptr [rbp - 0x28]
    rdx = v4849;

    // 0x1401aa71b: mov r11, rdx
    r11 = v5820;

    // 0x1401aa72c: mov rdx, rbx
    rdx = v5707;

    // 0x1401aa72f: and rdx, r15
    rdx = t5;

    // 0x1401aa732: and rcx, r15
    rcx = t6;

    // 0x1401aa735: mov rsi, r8
    rsi = v5711;

    // 0x1401aa73c: mov r13, rbx
    r13 = v5707;

    // 0x1401aa73f: shr r13, 0x2a
    r13 = t7;

    // 0x1401aa747: mov r14, rbx
    r14 = v5707;

    // 0x1401aa74a: shr r14, 0x29
    r14 = t8;

    // 0x1401aa752: and r8d, r14d
    r8 = t9;

    // 0x1401aa758: adc esi, r13d
    rsi = t10;

    // 0x1401aa75b: and rdi, r15
    rdi = t11;

    // 0x1401aa761: sbb esi, r8d
    rsi = t12;

    // 0x1401aa764: shl rsi, 0x2a
    rsi = t13;

    // 0x1401aa76c: sub rdi, r15
    rdi = v5928;

    // 0x1401aa76f: add rdi, rsi
    rdi = t14;

    // 0x1401aa776: add rax, rdi
    rax = v5977;

    // 0x1401aa779: sub r10, rax
    r10 = v5786;

    // 0x1401aa786: mov rsi, rbx
    rsi = v5707;

    // 0x1401aa789: and rsi, rax
    rsi = t15;

    // 0x1401aa78c: add rsi, rsi
    rsi = t16;

    // 0x1401aa78f: add rax, rbx
    rax = t17;

    // 0x1401aa792: mov r8, rax
    r8 = v6016;

    // 0x1401aa795: sub rax, rsi
    rax = t18;

    // 0x1401aa7a2: mov r9, rbx
    r9 = v5707;

    // 0x1401aa7a5: and r9, rcx
    r9 = t19;

    // 0x1401aa7a8: and r8, rcx
    r8 = t20;

    // 0x1401aa7ab: and rax, rcx
    rax = t21;

    // 0x1401aa7ae: mov r14, qword ptr [rbp - 0x10]
    r14 = v5433;

    // 0x1401aa7b2: mov rdx, r14
    rdx = v6059;

    // 0x1401aa7b5: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5292;

    // 0x1401aa7bc: or rdx, r11
    rdx = v6063;

    // 0x1401aa7c3: mov rcx, r10
    rcx = v5989;

    // 0x1401aa7d2: add r10, rcx
    r10 = v6085;

    // 0x1401aa7d5: mov rcx, rbx
    rcx = v5707;

    // 0x1401aa7d8: shr rcx, 0x27
    rcx = t22;

    // 0x1401aa7dc: mov rdx, rbx
    rdx = v5707;

    // 0x1401aa7df: shr rdx, 0x26
    rdx = t23;

    // 0x1401aa7e3: and edx, 0x1f2ce7c
    rdx = t24;

    // 0x1401aa7ee: seta sil
    rsi = t25;

    // 0x1401aa7f2: or esi, edx
    rsi = t26;

    // 0x1401aa7f7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x1401aa7fe: mov r8, qword ptr [rbp - 0x98]
    r8 = v5744;

    // 0x1401aa808: adc ecx, 0
    rcx = t27;

    // 0x1401aa80b: sub ecx, esi
    rcx = t28;

    // 0x1401aa80d: sub rax, r15
    rax = v6052;

    // 0x1401aa810: add ecx, 0xf9673e
    rcx = t29;

    // 0x1401aa816: shl rcx, 0x27
    rcx = t30;

    // 0x1401aa81a: add rax, rcx
    rax = t31;

    // 0x1401aa81d: sub rax, rdi
    rax = v6226;

    // 0x1401aa820: sub rax, qword ptr [rbp - 0x60]
    rax = v6234;

    // 0x1401aa824: mov r15, qword ptr [rbp - 0x58]
    r15 = v5547;

    // 0x1401aa82c: add rax, r10
    rax = v6102;

    // 0x1401aa833: mov r10, rdx
    r10 = v6169;

    // 0x1401aa840: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2831;

    // 0x1401aa847: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3011;

    // 0x1401aa85b: mov r9, qword ptr [rbp - 0x40]
    r9 = v5796;

    // 0x1401aa85f: mov rdx, r9
    rdx = v6308;

    // 0x1401aa862: or rdx, r11
    rdx = v6063;

    // 0x1401aa865: mov r8, qword ptr [rbp - 0x28]
    r8 = v4849;

    // 0x1401aa869: or rdx, r8
    rdx = v6319;

    // 0x1401aa86c: mov rsi, r14
    rsi = v6059;

    // 0x1401aa86f: mov r14, qword ptr [rbp - 0x70]
    r14 = v4961;

    // 0x1401aa873: or rsi, r14
    rsi = v6330;

    // 0x1401aa876: or rsi, rdx
    rsi = v6321;

    // 0x1401aa88d: sub rcx, rsi
    rcx = v6359;

    // 0x1401aa89d: add rsi, rax
    rsi = v6281;

    // 0x1401aa8b1: add rax, rdx
    rax = v6395;

    // 0x1401aa8c5: and rax, rbx
    rax = t32;

    // 0x1401aa8c8: add rax, rax
    rax = t33;

    // 0x1401aa8d5: add rbx, rcx
    rbx = t34;

    // 0x1401aa8d8: mov rdx, rbx
    rdx = v6445;

    // 0x1401aa8db: sub rbx, rax
    rbx = t35;

    // 0x1401aa8e8: and rdx, rax
    rdx = t36;

    // 0x1401aa8eb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5885;

    // 0x1401aa8ef: and edi, 0x3150a9
    rdi = t37;

    // 0x1401aa8f8: adc r13d, 0
    r13 = t38;

    // 0x1401aa8fc: and rbx, rax
    rbx = t39;

    // 0x1401aa902: sbb r13d, edi
    r13 = t40;

    // 0x1401aa905: add r13d, 0x38a854
    r13 = t41;

    // 0x1401aa90c: shl r13, 0x2a
    r13 = t42;

    // 0x1401aa910: or r13, rbx
    r13 = t43;

    // 0x1401aa913: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3028;

    // 0x1401aa91a: sub rcx, r13
    rcx = t44;

    // 0x1401aa921: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5320;

    // 0x1401aa925: sub rdx, r13
    rdx = t45;

    // 0x1401aa928: lea rax, [r9 + r13]
    rax = v6539;

    // 0x1401aa92c: sub rdx, r9
    rdx = v6562;

    // 0x1401aa92f: sub rcx, r9
    rcx = v6548;

    // 0x1401aa932: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5820;

    // 0x1401aa93a: sub rcx, rsi
    rcx = v6580;

    // 0x1401aa942: add rax, rsi
    rax = v6570;

    // 0x1401aa945: sub rdx, rsi
    rdx = v6572;

    // 0x1401aa948: add rax, rcx
    rax = v6606;

    // 0x1401aa94b: sub rdx, rcx
    rdx = v6614;

    // 0x1401aa952: add rdx, rax
    rdx = v6622;

    // 0x1401aa966: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4402;

    // 0x1401aa970: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4604;

    // 0x1401aa978: add rax, rcx
    rax = v6663;

    // 0x1401aa98f: sub r12, rcx
    r12 = v6701;

    // 0x1401aa9a6: add rax, rcx
    rax = v6727;

    // 0x1401aa9b6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5433;

    // 0x1401aa9be: add rcx, rdx
    rcx = v6745;

    // 0x1401aa9d2: mov rax, qword ptr [rbp - 0x38]
    rax = v4518;

    // 0x1401aa9f2: add rax, rdx
    rax = v6792;

    // 0x1401aa9f9: sub rdx, rax
    rdx = v6788;

    // 0x1401aaa06: add rsi, rdx
    rsi = v6814;

    // 0x1401aaa0d: sub rdx, rsi
    rdx = v6806;

    // 0x1401aaa1a: add rdi, rdx
    rdi = v6836;

    // 0x1401aaa21: sub rdx, rdi
    rdx = v6828;

    // 0x1401aaa2e: add r8, rdx
    r8 = v6858;

    // 0x1401aaa35: sub rdx, r8
    rdx = v6850;

    // 0x1401aaa42: add r9, rdx
    r9 = v6880;

    // 0x1401aaa49: sub rdx, r9
    rdx = v6872;

    // 0x1401aaa4c: mov r11, r9
    r11 = v6890;

    // 0x1401aaa59: add r9, rdx
    r9 = v6904;

    // 0x1401aaa60: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2980;

    // 0x1401aaa67: mov rbx, qword ptr [rbp - 8]
    rbx = v5763;

    // 0x1401aaa75: add rax, rcx
    rax = v6782;

    // 0x1401aaa78: add rax, rsi
    rax = v6824;

    // 0x1401aaa7b: add rax, rdi
    rax = v6846;

    // 0x1401aaa7e: add rax, r8
    rax = v6868;

    // 0x1401aaa81: add rax, r11
    rax = v6902;

    // 0x1401aaa84: add rax, r9
    rax = v6914;

    // 0x1401aaa91: add rcx, rax
    rcx = v6986;

    // 0x1401aaa97: mov r12, r10
    r12 = v6275;

    // 0x1401aaaa1: pop rbp
    rbp = v2057;

    // 0x1403db22c: mov rsp, r12
    rsp = v7004;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6256;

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
    rax = v6407;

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
    rdx = v6642;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146aa3: mov rsi, rdx
    rsi = v7088;

    // 0x140146aa6: mov rdi, rcx
    rdi = v7032;

    // 0x140146ab3: imul rdx, rax
    rdx = t46;

    // 0x140146ab7: mov r15, rdx
    r15 = v7184;

    // 0x140146aba: shr r15, 0x20
    r15 = t47;

    // 0x140146abe: mov rcx, rdx
    rcx = v7184;

    // 0x140146ac1: shr rcx, 0x3c
    rcx = t48;

    // 0x140146ac5: mov r14, r15
    r14 = v7190;

    // 0x140146ac8: shr r14, cl
    r14 = t49;

    // 0x140146ad5: xor r14, rdx
    r14 = t50;

    // 0x140146ad8: imul r14, rax
    r14 = t51;

    // 0x140146adc: xor r14, rsi
    r14 = t52;

    // 0x140146adf: shr r15, cl
    r15 = t53;

    // 0x140146ae2: xor r15, rdx
    r15 = t54;

    // 0x140146ae5: imul r15, rax
    r15 = t55;

    // 0x140146ae9: xor r15, rsi
    r15 = t56;

    // 0x140146af6: imul rax, r14
    rax = t57;

    // 0x140146b01: neg rax
    rax = t58;

    // 0x140146b12: imul rax, r14
    rax = t59;

    // 0x140146b1d: neg rax
    rax = t60;

    // 0x140146b20: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x140146b2e: imul rax, r15
    rax = t61;

    // 0x140146b3c: xor r8, rsi
    r8 = t62;

    // 0x140146b3f: xor r8, rax
    r8 = t63;

    // 0x140146b4c: and r9, rcx
    r9 = 0x0;

    // 0x140146b4f: shr rcx, 0x30
    rcx = 0x0;

    // 0x140146b5d: imul rax, r14
    rax = t64;

    // 0x140146b68: sub r10, rax
    r10 = t65;

    // 0x140146b6b: call r10
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t66;
    *(uint8_t*)0x7fff001fee4e = t67;
    *(uint8_t*)0x7fff001fee4d = t68;
    *(uint8_t*)0x7fff001fee4c = t69;
    *(uint8_t*)0x7fff001fee4b = t70;
    *(uint8_t*)0x7fff001fee4a = t71;
    *(uint8_t*)0x7fff001fee49 = t72;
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
    *(uint8_t*)0x7fff001fee77 = t73;
    *(uint8_t*)0x7fff001fee76 = t74;
    *(uint8_t*)0x7fff001fee75 = t75;
    *(uint8_t*)0x7fff001fee74 = t76;
    *(uint8_t*)0x7fff001fee73 = t77;
    *(uint8_t*)0x7fff001fee72 = t78;
    *(uint8_t*)0x7fff001fee71 = t79;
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
    *(uint8_t*)0x7fff001fee97 = t80;
    *(uint8_t*)0x7fff001fee96 = t81;
    *(uint8_t*)0x7fff001fee95 = t82;
    *(uint8_t*)0x7fff001fee94 = t83;
    *(uint8_t*)0x7fff001fee93 = t84;
    *(uint8_t*)0x7fff001fee92 = t85;
    *(uint8_t*)0x7fff001fee91 = t86;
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
    *(uint8_t*)0x7fff001feecf = t87;
    *(uint8_t*)0x7fff001feece = t88;
    *(uint8_t*)0x7fff001feecd = t89;
    *(uint8_t*)0x7fff001feecc = t90;
    *(uint8_t*)0x7fff001feecb = t91;
    *(uint8_t*)0x7fff001feeca = t92;
    *(uint8_t*)0x7fff001feec9 = t93;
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
    *(uint8_t*)0x7fff001fee27 = t94;
    *(uint8_t*)0x7fff001fee26 = t95;
    *(uint8_t*)0x7fff001fee25 = t96;
    *(uint8_t*)0x7fff001fee24 = t97;
    *(uint8_t*)0x7fff001fee23 = t98;
    *(uint8_t*)0x7fff001fee22 = t99;
    *(uint8_t*)0x7fff001fee21 = t100;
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
    *(uint8_t*)0x7fff001fef2f = t101;
    *(uint8_t*)0x7fff001fef2e = t102;
    *(uint8_t*)0x7fff001fef2d = t103;
    *(uint8_t*)0x7fff001fef2c = t104;
    *(uint8_t*)0x7fff001fef2b = t105;
    *(uint8_t*)0x7fff001fef2a = t106;
    *(uint8_t*)0x7fff001fef29 = t107;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t108;
    *(uint8_t*)0x7fff001fef3e = t109;
    *(uint8_t*)0x7fff001fef3d = t110;
    *(uint8_t*)0x7fff001fef3c = t111;
    *(uint8_t*)0x7fff001fef3b = t112;
    *(uint8_t*)0x7fff001fef3a = t113;
    *(uint8_t*)0x7fff001fef39 = t114;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t115;
    *(uint8_t*)0x7fff001fef46 = t116;
    *(uint8_t*)0x7fff001fef45 = t117;
    *(uint8_t*)0x7fff001fef44 = t118;
    *(uint8_t*)0x7fff001fef43 = t119;
    *(uint8_t*)0x7fff001fef42 = t120;
    *(uint8_t*)0x7fff001fef41 = t121;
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
    *(uint8_t*)0x7fff001fef67 = t122;
    *(uint8_t*)0x7fff001fef66 = t123;
    *(uint8_t*)0x7fff001fef65 = t124;
    *(uint8_t*)0x7fff001fef64 = t125;
    *(uint8_t*)0x7fff001fef63 = t126;
    *(uint8_t*)0x7fff001fef62 = t127;
    *(uint8_t*)0x7fff001fef61 = t128;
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
    *(uint8_t*)0x7fff001fef97 = t129;
    *(uint8_t*)0x7fff001fef96 = t130;
    *(uint8_t*)0x7fff001fef95 = t131;
    *(uint8_t*)0x7fff001fef94 = t132;
    *(uint8_t*)0x7fff001fef93 = t133;
    *(uint8_t*)0x7fff001fef92 = t134;
    *(uint8_t*)0x7fff001fef91 = t135;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t136;
    *(uint8_t*)0x7fff001fef9e = t137;
    *(uint8_t*)0x7fff001fef9d = t138;
    *(uint8_t*)0x7fff001fef9c = t139;
    *(uint8_t*)0x7fff001fef9b = t140;
    *(uint8_t*)0x7fff001fef9a = t141;
    *(uint8_t*)0x7fff001fef99 = t142;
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
    *(uint8_t*)0x7fff001fefb7 = t143;
    *(uint8_t*)0x7fff001fefb6 = t144;
    *(uint8_t*)0x7fff001fefb5 = t145;
    *(uint8_t*)0x7fff001fefb4 = t146;
    *(uint8_t*)0x7fff001fefb3 = t147;
    *(uint8_t*)0x7fff001fefb2 = t148;
    *(uint8_t*)0x7fff001fefb1 = t149;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140475faa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141077505: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141077516: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401a9cf4: push rbp
    *(uint8_t*)0x7fff001fee37 = t122;
    *(uint8_t*)0x7fff001fee36 = t123;
    *(uint8_t*)0x7fff001fee35 = t124;
    *(uint8_t*)0x7fff001fee34 = t125;
    *(uint8_t*)0x7fff001fee33 = t126;
    *(uint8_t*)0x7fff001fee32 = t127;
    *(uint8_t*)0x7fff001fee31 = t128;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401a9d03: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x2e;
    *(uint8_t*)0x7fff001fedae = 0xf5;
    *(uint8_t*)0x7fff001fedad = 0x8a;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0xd1;
    *(uint8_t*)0x7fff001fedaa = 0x27;
    *(uint8_t*)0x7fff001feda9 = 0x36;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1401a9d0f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t150;
    *(uint8_t*)0x7fff001fedd6 = t151;
    *(uint8_t*)0x7fff001fedd5 = t152;
    *(uint8_t*)0x7fff001fedd4 = t153;
    *(uint8_t*)0x7fff001fedd3 = t154;
    *(uint8_t*)0x7fff001fedd2 = t155;
    *(uint8_t*)0x7fff001fedd1 = t156;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1401a9d18: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1401a9d30: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcc3cef6644a12926;

    // 0x1401a9d39: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2850;

    // 0x1401a9d83: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x8d89c34c906eafd8;

    // 0x1401a9d8a: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x1401a9d96: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t157;
    *(uint8_t*)0x7fff001fed7e = t158;
    *(uint8_t*)0x7fff001fed7d = t159;
    *(uint8_t*)0x7fff001fed7c = t160;
    *(uint8_t*)0x7fff001fed7b = t161;
    *(uint8_t*)0x7fff001fed7a = t162;
    *(uint8_t*)0x7fff001fed79 = t163;
    *(uint64_t*)0x7fff001fed78 = v2950;

    // 0x1401a9db5: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2980;

    // 0x1401a9dd4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3011;

    // 0x1401a9de4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t164;
    *(uint8_t*)0x7fff001fed76 = t165;
    *(uint8_t*)0x7fff001fed75 = t166;
    *(uint8_t*)0x7fff001fed74 = t167;
    *(uint8_t*)0x7fff001fed73 = t168;
    *(uint8_t*)0x7fff001fed72 = t169;
    *(uint8_t*)0x7fff001fed71 = t170;
    *(uint64_t*)0x7fff001fed70 = v3028;

    // 0x1401a9dfc: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2880;

    // 0x1401a9e13: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3060;

    // 0x1401a9edf: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3302;

    // 0x1401a9f0d: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1401a9f32: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1ee90e93e92bf277;

    // 0x1401a9fe7: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3466;

    // 0x1401aa00d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3585;

    // 0x1401aa06a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x54f432762575560b;

    // 0x1401aa07f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3787;

    // 0x1401aa09e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3851;

    // 0x1401aa168: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x64;
    *(uint8_t*)0x7fff001fedbe = 0x7a;
    *(uint8_t*)0x7fff001fedbd = 0x1d;
    *(uint8_t*)0x7fff001fedbc = 0xf2;
    *(uint8_t*)0x7fff001fedbb = 0x23;
    *(uint8_t*)0x7fff001fedba = 0x6f;
    *(uint8_t*)0x7fff001fedb9 = 0x4e;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x1401aa19d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4141;

    // 0x1401aa27e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xce;
    *(uint8_t*)0x7fff001fed8e = 0x8;
    *(uint8_t*)0x7fff001fed8d = 0x85;
    *(uint8_t*)0x7fff001fed8c = 0xd8;
    *(uint8_t*)0x7fff001fed8b = 0xd5;
    *(uint8_t*)0x7fff001fed8a = 0x68;
    *(uint8_t*)0x7fff001fed89 = 0x4c;
    *(uint64_t*)0x7fff001fed88 = v4402;

    // 0x1401aa2d4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfe98d59eb5d0074e;

    // 0x1401aa2e4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4518;

    // 0x1401aa325: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4604;

    // 0x1401aa3f7: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4849;

    // 0x1401aa442: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xee3f33d81baa85cd;

    // 0x1401aa459: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4961;

    // 0x1401aa55c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5269;

    // 0x1401aa571: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5292;

    // 0x1401aa591: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5320;

    // 0x1401aa5cc: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x6a;
    *(uint64_t*)0x7fff001ff008 = v5377;

    // 0x1401aa5ea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe15d50ca3c5fe7d4;

    // 0x1401aa5fb: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5433;

    // 0x1401aa64e: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5547;

    // 0x1401aa6ea: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x6d;
    *(uint8_t*)0x7fff001fed9e = 0xa2;
    *(uint8_t*)0x7fff001fed9d = 0x7e;
    *(uint8_t*)0x7fff001fed9c = 0xe3;
    *(uint8_t*)0x7fff001fed9b = 0x5a;
    *(uint8_t*)0x7fff001fed9a = 0x57;
    *(uint8_t*)0x7fff001fed99 = 0xce;
    *(uint64_t*)0x7fff001fed98 = v5744;

    // 0x1401aa6f4: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x6d;
    *(uint8_t*)0x7fff001fee2e = 0xa2;
    *(uint8_t*)0x7fff001fee2d = 0x7e;
    *(uint8_t*)0x7fff001fee2c = 0xe3;
    *(uint8_t*)0x7fff001fee2b = 0x5a;
    *(uint8_t*)0x7fff001fee2a = 0x53;
    *(uint8_t*)0x7fff001fee29 = 0x4f;
    *(uint64_t*)0x7fff001fee28 = v5763;

    // 0x1401aa70b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5796;

    // 0x1401aa71e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5820;

    // 0x1401aa74e: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t171;
    *(uint8_t*)0x7fff001fede6 = t172;
    *(uint8_t*)0x7fff001fede5 = t173;
    *(uint8_t*)0x7fff001fede4 = t174;
    *(uint8_t*)0x7fff001fede3 = t175;
    *(uint8_t*)0x7fff001fede2 = t176;
    *(uint8_t*)0x7fff001fede1 = t177;
    *(uint64_t*)0x7fff001fede0 = v5885;

    // 0x1401aa752: and r8d, r14d
    *(bytes<0>*)<sym> = t178;

    // 0x1401aa755: cmp rcx, rdx
    *(bytes<0>*)<sym> = t179;

    // 0x1401aa758: adc esi, r13d
    *(bytes<0>*)<sym> = t180;

    // 0x1401aa75e: cmp rcx, rdi
    *(bytes<0>*)<sym> = t181;

    // 0x1401aa761: sbb esi, r8d
    *(bytes<0>*)<sym> = t182;

    // 0x1401aa7bf: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6065;

    // 0x1401aa7ca: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6085;

    // 0x1401aa7e3: and edx, 0x1f2ce7c
    *(bytes<0>*)<sym> = t183;

    // 0x1401aa7eb: cmp rax, r8
    *(bytes<0>*)<sym> = t184;

    // 0x1401aa7f2: or esi, edx
    *(bytes<0>*)<sym> = t185;

    // 0x1401aa7f4: cmp r8, r9
    *(bytes<0>*)<sym> = t186;

    // 0x1401aa805: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = 0x6d;
    *(uint8_t*)0x7fff001fee46 = 0xa2;
    *(uint8_t*)0x7fff001fee45 = 0x7e;
    *(uint8_t*)0x7fff001fee44 = 0xe3;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0x57;
    *(uint8_t*)0x7fff001fee41 = 0xce;
    *(uint64_t*)0x7fff001fee40 = v6171;

    // 0x1401aa808: adc ecx, 0
    *(bytes<0>*)<sym> = t187;

    // 0x1401aa80b: sub ecx, esi
    *(bytes<0>*)<sym> = t188;

    // 0x1401aa810: add ecx, 0xf9673e
    *(bytes<0>*)<sym> = t189;

    // 0x1401aa82f: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6256;

    // 0x1401aa8b4: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xe2;
    *(uint8_t*)0x7fff001fef36 = 0xa1;
    *(uint8_t*)0x7fff001fef35 = 0x53;
    *(uint8_t*)0x7fff001fef34 = 0xc5;
    *(uint8_t*)0x7fff001fef33 = 0x22;
    *(uint8_t*)0x7fff001fef32 = 0x74;
    *(uint8_t*)0x7fff001fef31 = 0xfd;
    *(uint64_t*)0x7fff001fef30 = v6407;

    // 0x1401aa8ef: and edi, 0x3150a9
    *(bytes<0>*)<sym> = t190;

    // 0x1401aa8f5: cmp rdx, rcx
    *(bytes<0>*)<sym> = t191;

    // 0x1401aa8f8: adc r13d, 0
    *(bytes<0>*)<sym> = t192;

    // 0x1401aa8ff: cmp rdx, rbx
    *(bytes<0>*)<sym> = t193;

    // 0x1401aa902: sbb r13d, edi
    *(bytes<0>*)<sym> = t194;

    // 0x1401aa905: add r13d, 0x38a854
    *(bytes<0>*)<sym> = t195;

    // 0x1401aa955: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t196;
    *(uint8_t*)0x7fff001fefb6 = t197;
    *(uint8_t*)0x7fff001fefb5 = t198;
    *(uint8_t*)0x7fff001fefb4 = t199;
    *(uint8_t*)0x7fff001fefb3 = t200;
    *(uint8_t*)0x7fff001fefb2 = t201;
    *(uint8_t*)0x7fff001fefb1 = t202;
    *(uint64_t*)0x7fff001fefb0 = v6642;

    // 0x1401aa9c1: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6759;

    // 0x1403db22f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x1403db234;

    // 0x1403db23c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x1403db240;

    // 0x140146a98: push r15
    *(uint8_t*)0x7fff001feff7 = t203;
    *(uint8_t*)0x7fff001feff6 = t204;
    *(uint8_t*)0x7fff001feff5 = t205;
    *(uint8_t*)0x7fff001feff4 = t206;
    *(uint8_t*)0x7fff001feff3 = t207;
    *(uint8_t*)0x7fff001feff2 = t208;
    *(uint8_t*)0x7fff001feff1 = t209;
    *(uint64_t*)0x7fff001feff0 = v7068;

    // 0x140146a9a: push r14
    *(uint8_t*)0x7fff001fefef = t210;
    *(uint8_t*)0x7fff001fefee = t211;
    *(uint8_t*)0x7fff001fefed = t212;
    *(uint8_t*)0x7fff001fefec = t213;
    *(uint8_t*)0x7fff001fefeb = t214;
    *(uint8_t*)0x7fff001fefea = t215;
    *(uint8_t*)0x7fff001fefe9 = t216;
    *(uint64_t*)0x7fff001fefe8 = v7044;

    // 0x140146a9c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t217;
    *(uint8_t*)0x7fff001fefe6 = t218;
    *(uint8_t*)0x7fff001fefe5 = t219;
    *(uint8_t*)0x7fff001fefe4 = t220;
    *(uint8_t*)0x7fff001fefe3 = t221;
    *(uint8_t*)0x7fff001fefe2 = t222;
    *(uint8_t*)0x7fff001fefe1 = t223;
    *(uint64_t*)0x7fff001fefe0 = v7052;

    // 0x140146a9d: push rdi
    *(uint8_t*)0x7fff001fefdf = t224;
    *(uint8_t*)0x7fff001fefde = t225;
    *(uint8_t*)0x7fff001fefdd = t226;
    *(uint8_t*)0x7fff001fefdc = t227;
    *(uint8_t*)0x7fff001fefdb = t228;
    *(uint8_t*)0x7fff001fefda = t229;
    *(uint8_t*)0x7fff001fefd9 = t230;
    *(uint64_t*)0x7fff001fefd8 = v7084;

    // 0x140146a9e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t231;
    *(uint8_t*)0x7fff001fefd6 = t232;
    *(uint8_t*)0x7fff001fefd5 = t233;
    *(uint8_t*)0x7fff001fefd4 = t234;
    *(uint8_t*)0x7fff001fefd3 = t235;
    *(uint8_t*)0x7fff001fefd2 = t236;
    *(uint8_t*)0x7fff001fefd1 = t237;
    *(uint64_t*)0x7fff001fefd0 = v7082;

    // 0x140146acb: cmp rdi, -3
    *(bytes<0>*)<sym> = 0x3;

    // 0x140146b6b: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0x6b;
    *(uint64_t*)0x7fff001fef98 = 0x140146b6e;

    // 0xf29b21948cf8a9d1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t238;
    *(uint8_t*)0x2ac0ecab0fc00dca = t238;

    // 0xf29b21948cf8a9d3: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t239;
    *(uint8_t*)0x2ac0ecab0fc00dca = t239;

    // 0xf29b21948cf8a9d5: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t240;
    *(uint8_t*)0x2ac0ecab0fc00dca = t240;

    // 0xf29b21948cf8a9d7: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t241;
    *(uint8_t*)0x2ac0ecab0fc00dca = t241;

    // 0xf29b21948cf8a9d9: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t242;
    *(uint8_t*)0x2ac0ecab0fc00dca = t242;

    // 0xf29b21948cf8a9db: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t243;
    *(uint8_t*)0x2ac0ecab0fc00dca = t243;

    // 0xf29b21948cf8a9dd: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t244;
    *(uint8_t*)0x2ac0ecab0fc00dca = t244;

    // 0xf29b21948cf8a9df: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t245;
    *(uint8_t*)0x2ac0ecab0fc00dca = t245;

    // 0xf29b21948cf8a9e1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t246;
    *(uint8_t*)0x2ac0ecab0fc00dca = t246;

    // 0xf29b21948cf8a9e3: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t247;
    *(uint8_t*)0x2ac0ecab0fc00dca = t247;

    // 0xf29b21948cf8a9e5: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t248;
    *(uint8_t*)0x2ac0ecab0fc00dca = t248;

    // 0xf29b21948cf8a9e7: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t249;
    *(uint8_t*)0x2ac0ecab0fc00dca = t249;

    // 0xf29b21948cf8a9e9: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t250;
    *(uint8_t*)0x2ac0ecab0fc00dca = t250;

    // 0xf29b21948cf8a9eb: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t251;
    *(uint8_t*)0x2ac0ecab0fc00dca = t251;

    // 0xf29b21948cf8a9ed: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t252;
    *(uint8_t*)0x2ac0ecab0fc00dca = t252;

    // 0xf29b21948cf8a9ef: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t253;
    *(uint8_t*)0x2ac0ecab0fc00dca = t253;

    // 0xf29b21948cf8a9f1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t254;
    *(uint8_t*)0x2ac0ecab0fc00dca = t254;

    // 0xf29b21948cf8a9f3: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t255;
    *(uint8_t*)0x2ac0ecab0fc00dca = t255;

    // 0xf29b21948cf8a9f5: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t256;
    *(uint8_t*)0x2ac0ecab0fc00dca = t256;

    // 0xf29b21948cf8a9f7: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t257;
    *(uint8_t*)0x2ac0ecab0fc00dca = t257;

    // 0xf29b21948cf8a9f9: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t258;
    *(uint8_t*)0x2ac0ecab0fc00dca = t258;

    // 0xf29b21948cf8a9fb: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t259;
    *(uint8_t*)0x2ac0ecab0fc00dca = t259;

    // 0xf29b21948cf8a9fd: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t260;
    *(uint8_t*)0x2ac0ecab0fc00dca = t260;

    // 0xf29b21948cf8a9ff: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t261;
    *(uint8_t*)0x2ac0ecab0fc00dca = t261;

    // 0xf29b21948cf8aa01: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t262;
    *(uint8_t*)0x2ac0ecab0fc00dca = t262;

    // 0xf29b21948cf8aa03: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t263;
    *(uint8_t*)0x2ac0ecab0fc00dca = t263;

    // 0xf29b21948cf8aa05: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t264;
    *(uint8_t*)0x2ac0ecab0fc00dca = t264;

    // 0xf29b21948cf8aa07: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t265;
    *(uint8_t*)0x2ac0ecab0fc00dca = t265;

    // 0xf29b21948cf8aa09: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t266;
    *(uint8_t*)0x2ac0ecab0fc00dca = t266;

    // 0xf29b21948cf8aa0b: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t267;
    *(uint8_t*)0x2ac0ecab0fc00dca = t267;

    // 0xf29b21948cf8aa0d: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t268;
    *(uint8_t*)0x2ac0ecab0fc00dca = t268;

    // 0xf29b21948cf8aa0f: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t269;
    *(uint8_t*)0x2ac0ecab0fc00dca = t269;

    // 0xf29b21948cf8aa11: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t270;
    *(uint8_t*)0x2ac0ecab0fc00dca = t270;

    // 0xf29b21948cf8aa13: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t271;
    *(uint8_t*)0x2ac0ecab0fc00dca = t271;

    // 0xf29b21948cf8aa15: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t272;
    *(uint8_t*)0x2ac0ecab0fc00dca = t272;

    // 0xf29b21948cf8aa17: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t273;
    *(uint8_t*)0x2ac0ecab0fc00dca = t273;

    // 0xf29b21948cf8aa19: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t274;
    *(uint8_t*)0x2ac0ecab0fc00dca = t274;

    // 0xf29b21948cf8aa1b: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t275;
    *(uint8_t*)0x2ac0ecab0fc00dca = t275;

    // 0xf29b21948cf8aa1d: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t276;
    *(uint8_t*)0x2ac0ecab0fc00dca = t276;

    // 0xf29b21948cf8aa1f: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t277;
    *(uint8_t*)0x2ac0ecab0fc00dca = t277;

    // 0xf29b21948cf8aa21: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t278;
    *(uint8_t*)0x2ac0ecab0fc00dca = t278;

    // 0xf29b21948cf8aa23: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t279;
    *(uint8_t*)0x2ac0ecab0fc00dca = t279;

    // 0xf29b21948cf8aa25: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t280;
    *(uint8_t*)0x2ac0ecab0fc00dca = t280;
```
