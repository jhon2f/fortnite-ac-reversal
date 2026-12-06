# Devirtualized pseudocode — chain driver_1404697b7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404697b7` |
| seed | `0x7c9198c782f6eadb` |
| insns_emulated | `3557` |
| expected_insns | `843` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a80` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 837 |
| raw mem_writes | 6366 |
| stmts after lifting | 2057 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 672 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a82
```

## CSE common sub-expressions

```
    t1 = (v2955 - v2857)
    t2 = (v2965 - v2863)
    t3 = (v2975 + v2967)
    t4 = (v2863 + v2857)
    t5 = (v2957 - v3134)
    t6 = (v3149 + v3141)
    t7 = (v3134 + v2857)
    t8 = (v3117 + v3318)
    t9 = (v5760 - v5836)
   t10 = (v5906 - v5883)
   t11 = (v5962 - v5964)
   t12 = zext<?>(v6057)
   t13 = zext<?>(v6065)
   t14 = zext<?>(v6080)
   t15 = zext<?>(v6083)
   t16 = zext<?>(v6091)
   t17 = (v6106 >> 0x1b)
   t18 = zext<?>(v6115)
   t19 = zext<?>(v6118)
   t20 = zext<?>(v6135)
   t21 = zext<?>(v6138)
   t22 = concat(0x0, (((~(v6172) & ~(v6176)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v6190)
   t24 = zext<?>(v6206)
   t25 = zext<?>(v6215)
   t26 = (v6207 << 0x1b)
   t27 = (v6055 >> 0x36)
   t28 = zext<?>(v6253)
   t29 = concat(0x0, (((~(v6325) & ~(v6329)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v6350)
   t31 = zext<?>(v6359)
   t32 = concat(0x0, ((v6380 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v6384)
   t34 = zext<?>(v6392)
   t35 = zext<?>(v6400)
   t36 = zext<?>(v6409)
   t37 = zext<?>(v6426)
   t38 = (v6435 & v6230)
   t39 = (v6427 << 0x36)
   t40 = (v6437 | v6444)
   t41 = (v6458 - v6451)
   t42 = (v6662 - v6660)
   t43 = (v7180 * v7178)
   t44 = (v7186 >> 0x20)
   t45 = (v7195 >> 0x3c)
   t46 = (v7188 >> (zext<64>(extract<7:0>(v7197)) & 0x3f))
   t47 = (v7204 ^ v7182)
   t48 = (v7213 * v7178)
   t49 = (v7220 ^ v7174)
   t50 = (v7245 * v7224)
   t51 = -(v7247)
   t52 = (v7263 * v7224)
   t53 = (v7269 ^ v7174)
   t54 = (v7271 ^ v7265)
   t55 = (v7285 * v7224)
   t56 = (v7291 - v7287)
   t57 = extract<63:56>(v2048)
   t58 = extract<55:48>(v2048)
   t59 = extract<47:40>(v2048)
   t60 = extract<39:32>(v2048)
   t61 = extract<31:24>(v2048)
   t62 = extract<23:16>(v2048)
   t63 = extract<15:8>(v2048)
   t64 = extract<63:56>(v2050)
   t65 = extract<55:48>(v2050)
   t66 = extract<47:40>(v2050)
   t67 = extract<39:32>(v2050)
   t68 = extract<31:24>(v2050)
   t69 = extract<23:16>(v2050)
   t70 = extract<15:8>(v2050)
   t71 = extract<63:56>(v2054)
   t72 = extract<55:48>(v2054)
   t73 = extract<47:40>(v2054)
   t74 = extract<39:32>(v2054)
   t75 = extract<31:24>(v2054)
   t76 = extract<23:16>(v2054)
   t77 = extract<15:8>(v2054)
   t78 = extract<63:56>(v2058)
   t79 = extract<55:48>(v2058)
   t80 = extract<47:40>(v2058)
   t81 = extract<39:32>(v2058)
   t82 = extract<31:24>(v2058)
   t83 = extract<23:16>(v2058)
   t84 = extract<15:8>(v2058)
   t85 = extract<63:56>(v2056)
   t86 = extract<55:48>(v2056)
   t87 = extract<47:40>(v2056)
   t88 = extract<39:32>(v2056)
   t89 = extract<31:24>(v2056)
   t90 = extract<23:16>(v2056)
   t91 = extract<15:8>(v2056)
   t92 = extract<63:56>(v2051)
   t93 = extract<55:48>(v2051)
   t94 = extract<47:40>(v2051)
   t95 = extract<39:32>(v2051)
   t96 = extract<31:24>(v2051)
   t97 = extract<23:16>(v2051)
   t98 = extract<15:8>(v2051)
   t99 = extract<63:56>(v2053)
  t100 = extract<55:48>(v2053)
  t101 = extract<47:40>(v2053)
  t102 = extract<39:32>(v2053)
  t103 = extract<31:24>(v2053)
  t104 = extract<23:16>(v2053)
  t105 = extract<15:8>(v2053)
  t106 = extract<63:56>(v2055)
  t107 = extract<55:48>(v2055)
  t108 = extract<47:40>(v2055)
  t109 = extract<39:32>(v2055)
  t110 = extract<31:24>(v2055)
  t111 = extract<23:16>(v2055)
  t112 = extract<15:8>(v2055)
  t113 = extract<63:56>(v2057)
  t114 = extract<55:48>(v2057)
  t115 = extract<47:40>(v2057)
  t116 = extract<39:32>(v2057)
  t117 = extract<31:24>(v2057)
  t118 = extract<23:16>(v2057)
  t119 = extract<15:8>(v2057)
  t120 = extract<63:56>(v2403)
  t121 = extract<55:48>(v2403)
  t122 = extract<47:40>(v2403)
  t123 = extract<39:32>(v2403)
  t124 = extract<31:24>(v2403)
  t125 = extract<23:16>(v2403)
  t126 = extract<15:8>(v2403)
  t127 = extract<63:56>(v2059)
  t128 = extract<55:48>(v2059)
  t129 = extract<47:40>(v2059)
  t130 = extract<39:32>(v2059)
  t131 = extract<31:24>(v2059)
  t132 = extract<23:16>(v2059)
  t133 = extract<15:8>(v2059)
  t134 = extract<63:56>(v2049)
  t135 = extract<55:48>(v2049)
  t136 = extract<47:40>(v2049)
  t137 = extract<39:32>(v2049)
  t138 = extract<31:24>(v2049)
  t139 = extract<23:16>(v2049)
  t140 = extract<15:8>(v2049)
  t141 = extract<63:56>(v2844)
  t142 = extract<55:48>(v2844)
  t143 = extract<47:40>(v2844)
  t144 = extract<39:32>(v2844)
  t145 = extract<31:24>(v2844)
  t146 = extract<23:16>(v2844)
  t147 = extract<15:8>(v2844)
  t148 = extract<63:56>(v2857)
  t149 = extract<55:48>(v2857)
  t150 = extract<47:40>(v2857)
  t151 = extract<39:32>(v2857)
  t152 = extract<31:24>(v2857)
  t153 = extract<23:16>(v2857)
  t154 = extract<15:8>(v2857)
  t155 = extract<63:56>(v3031)
  t156 = extract<55:48>(v3031)
  t157 = extract<47:40>(v3031)
  t158 = extract<39:32>(v3031)
  t159 = extract<31:24>(v3031)
  t160 = extract<23:16>(v3031)
  t161 = extract<15:8>(v3031)
  t162 = extract<63:56>(v3048)
  t163 = extract<55:48>(v3048)
  t164 = extract<47:40>(v3048)
  t165 = extract<39:32>(v3048)
  t166 = extract<31:24>(v3048)
  t167 = extract<23:16>(v3048)
  t168 = extract<15:8>(v3048)
  t169 = extract<63:56>(v3063)
  t170 = extract<55:48>(v3063)
  t171 = extract<47:40>(v3063)
  t172 = extract<39:32>(v3063)
  t173 = extract<31:24>(v3063)
  t174 = extract<23:16>(v3063)
  t175 = extract<15:8>(v3063)
  t176 = extract<63:56>(v3076)
  t177 = extract<55:48>(v3076)
  t178 = extract<47:40>(v3076)
  t179 = extract<39:32>(v3076)
  t180 = extract<31:24>(v3076)
  t181 = extract<23:16>(v3076)
  t182 = extract<15:8>(v3076)
  t183 = extract<63:56>(v3089)
  t184 = extract<55:48>(v3089)
  t185 = extract<47:40>(v3089)
  t186 = extract<39:32>(v3089)
  t187 = extract<31:24>(v3089)
  t188 = extract<23:16>(v3089)
  t189 = extract<15:8>(v3089)
  t190 = extract<63:56>(v3337)
  t191 = extract<55:48>(v3337)
  t192 = extract<47:40>(v3337)
  t193 = extract<39:32>(v3337)
  t194 = extract<31:24>(v3337)
  t195 = extract<23:16>(v3337)
  t196 = extract<15:8>(v3337)
  t197 = extract<63:56>(v6034)
  t198 = extract<55:48>(v6034)
  t199 = extract<47:40>(v6034)
  t200 = extract<39:32>(v6034)
  t201 = extract<31:24>(v6034)
  t202 = extract<23:16>(v6034)
  t203 = extract<15:8>(v6034)
  t204 = extract<31:0>(v6055)
  t205 = (v6080 & 0x7ffffff)
  t206 = (v6065 & 0x7ffffff)
  t207 = extract<31:0>(v6108)
  t208 = (v6115 & 0x7ffffff)
  t209 = -(v6091)
  t210 = (v6135 & 0x7ffffff)
  t211 = -(extract<31:0>(v6178))
  t212 = (0x7ffffff & v6206)
  t213 = extract<31:0>(v6244)
  t214 = (v6215 - v6190)
  t215 = (v6138 + extract<31:0>(v6178))
  t216 = -(v6350)
  t217 = (v6359 & 0x7ffffff)
  t218 = (extract<31:0>(v6382) & extract<31:0>(v6178))
  t219 = (v6384 | extract<31:0>(v6331))
  t220 = (v6392 + v6253)
  t221 = (v6409 - v6400)
  t222 = extract<63:56>(v6558)
  t223 = extract<55:48>(v6558)
  t224 = extract<47:40>(v6558)
  t225 = extract<39:32>(v6558)
  t226 = extract<31:24>(v6558)
  t227 = extract<23:16>(v6558)
  t228 = extract<15:8>(v6558)
  t229 = extract<63:56>(v6482)
  t230 = extract<55:48>(v6482)
  t231 = extract<47:40>(v6482)
  t232 = extract<39:32>(v6482)
  t233 = extract<31:24>(v6482)
  t234 = extract<23:16>(v6482)
  t235 = extract<15:8>(v6482)
  t236 = extract<63:56>(v6676)
  t237 = extract<55:48>(v6676)
  t238 = extract<47:40>(v6676)
  t239 = extract<39:32>(v6676)
  t240 = extract<31:24>(v6676)
  t241 = extract<23:16>(v6676)
  t242 = extract<15:8>(v6676)
  t243 = extract<63:56>(v7052)
  t244 = extract<55:48>(v7052)
  t245 = extract<47:40>(v7052)
  t246 = extract<39:32>(v7052)
  t247 = extract<31:24>(v7052)
  t248 = extract<23:16>(v7052)
  t249 = extract<15:8>(v7052)
  t250 = extract<63:56>(v7060)
  t251 = extract<55:48>(v7060)
  t252 = extract<47:40>(v7060)
  t253 = extract<39:32>(v7060)
  t254 = extract<31:24>(v7060)
  t255 = extract<23:16>(v7060)
  t256 = extract<15:8>(v7060)
  t257 = extract<63:56>(v7092)
  t258 = extract<55:48>(v7092)
  t259 = extract<47:40>(v7092)
  t260 = extract<39:32>(v7092)
  t261 = extract<31:24>(v7092)
  t262 = extract<23:16>(v7092)
  t263 = extract<15:8>(v7092)
  t264 = extract<7:0>(v7238)
  t265 = (0x2 * extract<7:0>(v7238))
  t266 = (0x3 * extract<7:0>(v7238))
  t267 = (0x4 * extract<7:0>(v7238))
  t268 = (0x5 * extract<7:0>(v7238))
  t269 = (0x6 * extract<7:0>(v7238))
  t270 = (0x7 * extract<7:0>(v7238))
  t271 = (0x8 * extract<7:0>(v7238))
  t272 = (0x9 * extract<7:0>(v7238))
  t273 = (0xa * extract<7:0>(v7238))
  t274 = (0xb * extract<7:0>(v7238))
  t275 = (0xc * extract<7:0>(v7238))
  t276 = (0xd * extract<7:0>(v7238))
  t277 = (0xe * extract<7:0>(v7238))
  t278 = (0xf * extract<7:0>(v7238))
  t279 = (0x10 * extract<7:0>(v7238))
  t280 = (0x11 * extract<7:0>(v7238))
  t281 = (0x12 * extract<7:0>(v7238))
  t282 = (0x13 * extract<7:0>(v7238))
  t283 = (0x14 * extract<7:0>(v7238))
  t284 = (0x15 * extract<7:0>(v7238))
  t285 = (0x16 * extract<7:0>(v7238))
  t286 = (0x17 * extract<7:0>(v7238))
  t287 = (0x18 * extract<7:0>(v7238))
  t288 = (0x19 * extract<7:0>(v7238))
  t289 = (0x1a * extract<7:0>(v7238))
  t290 = (0x1b * extract<7:0>(v7238))
  t291 = (0x1c * extract<7:0>(v7238))
  t292 = (0x1d * extract<7:0>(v7238))
  t293 = (0x1e * extract<7:0>(v7238))
  t294 = (0x1f * extract<7:0>(v7238))
  t295 = (0x20 * extract<7:0>(v7238))
  t296 = (0x21 * extract<7:0>(v7238))
  t297 = (0x22 * extract<7:0>(v7238))
  t298 = (0x23 * extract<7:0>(v7238))
  t299 = (0x24 * extract<7:0>(v7238))
  t300 = (0x25 * extract<7:0>(v7238))
  t301 = (0x26 * extract<7:0>(v7238))
  t302 = (0x27 * extract<7:0>(v7238))
  t303 = (0x28 * extract<7:0>(v7238))
  t304 = (0x29 * extract<7:0>(v7238))
  t305 = (0x2a * extract<7:0>(v7238))
  t306 = (0x2b * extract<7:0>(v7238))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427d45d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b4ca59: mov rbp, rsp
    rbp = v2809;

    // 0x141b4ca63: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b4ca6b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b4ca74: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x141b4ca7c: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x141b4cad9: mov r8, rsi
    r8 = v2953;

    // 0x141b4cadc: sub r8, r10
    r8 = t1;

    // 0x141b4cadf: mov rcx, r8
    rcx = v2957;

    // 0x141b4cae2: sub rcx, rdi
    rcx = t2;

    // 0x141b4caef: add rdx, rcx
    rdx = t3;

    // 0x141b4caf9: add rdi, r10
    rdi = t4;

    // 0x141b4cb03: add rdi, rdx
    rdi = v2991;

    // 0x141b4cb12: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141b4cb21: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141b4cb29: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141b4cb31: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141b4cb40: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141b4cb48: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141b4cb57: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141b4cb66: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141b4cb75: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141b4cb81: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v2755;

    // 0x141b4cb89: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x141b4cba9: sub r8, rdi
    r8 = t5;

    // 0x141b4cbb6: add r9, r8
    r9 = t6;

    // 0x141b4cbbd: add rdi, r10
    rdi = t7;

    // 0x141b4cbc0: add rdi, r9
    rdi = v3163;

    // 0x141b4cbd0: mov r10, rsi
    r10 = v2953;

    // 0x141b4cbd6: mov r9, r10
    r9 = v3190;

    // 0x141b4cbf0: add r8, rbx
    r8 = v3222;

    // 0x141b4cc1e: add r9, rbx
    r9 = v3269;

    // 0x141b4cc49: add r14, r10
    r14 = t8;

    // 0x141b4cca4: mov rsi, r10
    rsi = v3443;

    // 0x141b4cca7: imul rsi, rbx
    rsi = v3451;

    // 0x141b4ccd4: mov rbx, qword ptr [rbp - 8]
    rbx = v2917;

    // 0x141b4ccd8: imul r14, rbx
    r14 = v3484;

    // 0x141b4cce7: add rax, r10
    rax = v3530;

    // 0x141b4cd2b: imul r10, rbx
    r10 = v3589;

    // 0x141b4cd43: mov r11, r15
    r11 = v3061;

    // 0x141b4cd46: mov rbx, r15
    rbx = v3061;

    // 0x141b4cd49: xor rbx, rsi
    rbx = v3638;

    // 0x141b4cd50: mov rcx, rbx
    rcx = v3651;

    // 0x141b4cd57: mov r10, rbx
    r10 = v3651;

    // 0x141b4cd6b: xor r15, r14
    r15 = v3680;

    // 0x141b4cd72: mov rcx, r15
    rcx = v3689;

    // 0x141b4cd80: mov r12, r15
    r12 = v3689;

    // 0x141b4cdb2: mov r14, r11
    r14 = v3640;

    // 0x141b4cdb5: xor r14, rbx
    r14 = v3768;

    // 0x141b4cdbc: mov rcx, r14
    rcx = v3779;

    // 0x141b4cdc3: mov r15, r14
    r15 = v3779;

    // 0x141b4cdee: mov r15, r11
    r15 = v3640;

    // 0x141b4cdf8: xor r15, rbx
    r15 = v3835;

    // 0x141b4cdff: mov rcx, r15
    rcx = v3857;

    // 0x141b4ce06: mov r12, r15
    r12 = v3857;

    // 0x141b4ce39: mov r15, r11
    r15 = v3640;

    // 0x141b4ce3c: xor r15, r14
    r15 = v3929;

    // 0x141b4ce43: mov rcx, r15
    rcx = v3940;

    // 0x141b4ce4a: mov r12, r15
    r12 = v3940;

    // 0x141b4cead: mov rbx, rdx
    rbx = v3115;

    // 0x141b4ceb7: mov rcx, rbx
    rcx = v4060;

    // 0x141b4cebe: mov r8, rbx
    r8 = v4060;

    // 0x141b4ced2: mov r15, rdx
    r15 = v3115;

    // 0x141b4cedc: mov rcx, r15
    rcx = v4100;

    // 0x141b4cee3: mov rdi, r15
    rdi = v4100;

    // 0x141b4cf0b: mov r11, rcx
    r11 = v4160;

    // 0x141b4cf1f: mov r10, rdx
    r10 = v3115;

    // 0x141b4cf29: mov rcx, r10
    rcx = v4191;

    // 0x141b4cf30: mov rbx, r10
    rbx = v4191;

    // 0x141b4cf51: mov r14, rcx
    r14 = v4240;

    // 0x141b4cf65: mov r10, rdx
    r10 = v3115;

    // 0x141b4cf6f: mov rcx, r10
    rcx = v4271;

    // 0x141b4cf76: mov rbx, r10
    rbx = v4271;

    // 0x141b4cfa5: mov r8, qword ptr [rbp - 0x10]
    r8 = v3412;

    // 0x141b4cfba: sub rbx, rsi
    rbx = v4364;

    // 0x141b4cfbd: imul rbx, rax
    rbx = v4366;

    // 0x141b4cfc1: mov rcx, r14
    rcx = v4247;

    // 0x141b4cfd8: mov r14, rdx
    r14 = v3115;

    // 0x141b4cfe2: mov rcx, r14
    rcx = v4407;

    // 0x141b4cfe9: mov rdi, r14
    rdi = v4407;

    // 0x141b4cff0: shr rdi, cl
    rdi = v4422;

    // 0x141b4d012: mov r10, rdx
    r10 = v3115;

    // 0x141b4d01c: mov rcx, r10
    rcx = v4462;

    // 0x141b4d023: mov r14, r10
    r14 = v4462;

    // 0x141b4d052: mov r14, rdx
    r14 = v3115;

    // 0x141b4d05c: mov rcx, r14
    rcx = v4540;

    // 0x141b4d063: mov r9, r14
    r9 = v4540;

    // 0x141b4d081: mov r14, rdx
    r14 = v3115;

    // 0x141b4d08b: mov rcx, r14
    rcx = v4598;

    // 0x141b4d092: mov r15, r14
    r15 = v4598;

    // 0x141b4d0da: mov r9, rax
    r9 = v4710;

    // 0x141b4d0f2: mov rcx, rdx
    rcx = v4739;

    // 0x141b4d0f9: mov r8, rdx
    r8 = v4739;

    // 0x141b4d114: add rbx, rsi
    rbx = v4374;

    // 0x141b4d117: mov rax, r8
    rax = v4779;

    // 0x141b4d134: mov rsi, r12
    rsi = v4438;

    // 0x141b4d137: xor rsi, rax
    rsi = v4825;

    // 0x141b4d13e: mov rcx, rsi
    rcx = v4836;

    // 0x141b4d145: mov rdx, rsi
    rdx = v4836;

    // 0x141b4d153: add r11, rbx
    r11 = v4797;

    // 0x141b4d167: mov rdi, r12
    rdi = v4438;

    // 0x141b4d16a: xor rdi, rsi
    rdi = v4888;

    // 0x141b4d171: mov rcx, rdi
    rcx = v4899;

    // 0x141b4d178: mov rax, rdi
    rax = v4899;

    // 0x141b4d196: mov rdi, r12
    rdi = v4438;

    // 0x141b4d199: xor rdi, rsi
    rdi = v4946;

    // 0x141b4d1a0: mov rcx, rdi
    rcx = v4957;

    // 0x141b4d1a7: mov r9, rdi
    r9 = v4957;

    // 0x141b4d1d8: mov rsi, qword ptr [rbp - 8]
    rsi = v2917;

    // 0x141b4d1f3: imul r9, rdx
    r9 = v5035;

    // 0x141b4d20e: mov rdi, r12
    rdi = v4438;

    // 0x141b4d215: xor rdi, rsi
    rdi = v5087;

    // 0x141b4d21c: mov rcx, rdi
    rcx = v5109;

    // 0x141b4d223: mov r10, rdi
    r10 = v5109;

    // 0x141b4d256: mov r15, rsi
    r15 = v5182;

    // 0x141b4d267: mov rsi, r12
    rsi = v4438;

    // 0x141b4d26a: xor rsi, rdx
    rsi = v5202;

    // 0x141b4d271: mov rcx, rsi
    rcx = v5213;

    // 0x141b4d278: mov r10, rsi
    r10 = v5213;

    // 0x141b4d2a9: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3018;

    // 0x141b4d2b0: mov rdx, r12
    rdx = v5288;

    // 0x141b4d2ba: mov rcx, rdx
    rcx = v5299;

    // 0x141b4d2c1: mov rdi, rdx
    rdi = v5299;

    // 0x141b4d2d8: mov rbx, r12
    rbx = v5288;

    // 0x141b4d2e2: mov rcx, rbx
    rcx = v5346;

    // 0x141b4d2e9: mov rdx, rbx
    rdx = v5346;

    // 0x141b4d30b: mov r10, r12
    r10 = v5288;

    // 0x141b4d315: mov rcx, r10
    rcx = v5408;

    // 0x141b4d31c: mov rbx, r10
    rbx = v5408;

    // 0x141b4d357: mov rdx, r12
    rdx = v5288;

    // 0x141b4d361: mov rcx, rdx
    rcx = v5491;

    // 0x141b4d368: mov r10, rdx
    r10 = v5491;

    // 0x141b4d38d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2887;

    // 0x141b4d397: lea rdx, [r9 + r8]
    rdx = v5056;

    // 0x141b4d3cd: mov rcx, r12
    rcx = v5613;

    // 0x141b4d3d4: mov rax, r12
    rax = v5613;

    // 0x141b4d3f1: sub rax, r8
    rax = v5675;

    // 0x141b4d3f4: sub rax, rsi
    rax = v5683;

    // 0x141b4d408: add rdx, rsi
    rdx = v5709;

    // 0x141b4d41c: add rax, rcx
    rax = v5727;

    // 0x141b4d423: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4031;

    // 0x141b4d427: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3337;

    // 0x141b4d43d: mov r10, qword ptr [rbp - 0x88]
    r10 = v4014;

    // 0x141b4d444: mov rdx, r10
    rdx = v5783;

    // 0x141b4d44d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3318;

    // 0x141b4d454: add rdx, rdi
    rdx = v5796;

    // 0x141b4d457: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3102;

    // 0x141b4d45e: sub rcx, rsi
    rcx = v5808;

    // 0x141b4d461: imul rcx, qword ptr [rbp - 0x40]
    rcx = v5816;

    // 0x141b4d466: sub rdx, rsi
    rdx = v5798;

    // 0x141b4d469: add rsi, rcx
    rsi = v5824;

    // 0x141b4d46f: sub r8, rsi
    r8 = t9;

    // 0x141b4d472: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4710;

    // 0x141b4d47a: mov rdi, qword ptr [rbp - 8]
    rdi = v5182;

    // 0x141b4d47e: or rdi, qword ptr [rbp - 0x30]
    rdi = v5043;

    // 0x141b4d482: sub rdx, rcx
    rdx = v5844;

    // 0x141b4d485: imul rdx, rdi
    rdx = v5875;

    // 0x141b4d489: or r15, rbx
    r15 = v5582;

    // 0x141b4d48c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3298;

    // 0x141b4d496: mov rsi, r8
    rsi = v5852;

    // 0x141b4d499: sub rsi, rcx
    rsi = v5904;

    // 0x141b4d49c: add rdi, rcx
    rdi = v5896;

    // 0x141b4d49f: sub rsi, rdx
    rsi = t10;

    // 0x141b4d4b6: add r12, rsi
    r12 = v5948;

    // 0x141b4d4bb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2844;

    // 0x141b4d4bf: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3063;

    // 0x141b4d4c6: sub rdx, rsi
    rdx = t11;

    // 0x141b4d4ce: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5158;

    // 0x141b4d4e0: or rcx, r15
    rcx = v5887;

    // 0x141b4d4e7: mov rax, rdx
    rax = v5966;

    // 0x141b4d4ee: add rax, rsi
    rax = v5964;

    // 0x141b4d4f8: mov r14, qword ptr [rbp - 0x100]
    r14 = v3031;

    // 0x141b4d4ff: or eax, r14d
    rax = t12;

    // 0x141b4d502: lea esi, [r10 + r14]
    rsi = t13;

    // 0x141b4d506: mov ecx, esi
    rcx = t13;

    // 0x141b4d50f: mov r9d, r14d
    r9 = t14;

    // 0x141b4d512: and r9d, ebx
    r9 = t15;

    // 0x141b4d515: and ecx, ebx
    rcx = t16;

    // 0x141b4d519: mov rdi, r14
    rdi = v6055;

    // 0x141b4d51c: shr rdi, 0x1b
    rdi = t17;

    // 0x141b4d520: mov r13d, edi
    r13 = t18;

    // 0x141b4d523: and r13d, ebx
    r13 = t19;

    // 0x141b4d526: mov r8, r10
    r8 = v5783;

    // 0x141b4d52d: lea eax, [r8 + rdi]
    rax = t20;

    // 0x141b4d531: or edi, r8d
    rdi = t21;

    // 0x141b4d543: seta r9b
    r9 = t22;

    // 0x141b4d547: add eax, r11d
    rax = t20;

    // 0x141b4d54a: mov ecx, eax
    rcx = t20;

    // 0x141b4d54c: and ecx, ebx
    rcx = t23;

    // 0x141b4d550: sub eax, r9d
    rax = t24;

    // 0x141b4d553: and ebx, eax
    rbx = t25;

    // 0x141b4d555: shl rax, 0x1b
    rax = t26;

    // 0x141b4d559: or rsi, rax
    rsi = v6223;

    // 0x141b4d560: shr r14, 0x36
    r14 = t27;

    // 0x141b4d567: or edx, r14d
    rdx = t28;

    // 0x141b4d58d: seta al
    rax = t29;

    // 0x141b4d59a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3542;

    // 0x141b4d5a1: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3619;

    // 0x141b4d5ac: add edi, r9d
    rdi = t30;

    // 0x141b4d5af: neg edi
    rdi = t31;

    // 0x141b4d5b9: sete cl
    rcx = t32;

    // 0x141b4d5bc: and ecx, r9d
    rcx = t33;

    // 0x141b4d5bf: or ecx, eax
    rcx = t34;

    // 0x141b4d5c1: add ecx, edx
    rcx = t35;

    // 0x141b4d5c3: add r10d, r14d
    r10 = t36;

    // 0x141b4d5c6: add r10d, r13d
    r10 = t36;

    // 0x141b4d5c9: sub r10d, ecx
    r10 = t37;

    // 0x141b4d5d6: and rax, rsi
    rax = t38;

    // 0x141b4d5d9: shl r10, 0x36
    r10 = t39;

    // 0x141b4d5dd: or rax, r10
    rax = t40;

    // 0x141b4d5e0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3048;

    // 0x141b4d5e7: sub rcx, rax
    rcx = t41;

    // 0x141b4d5ea: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6010;

    // 0x141b4d5f2: add rcx, rax
    rcx = v6451;

    // 0x141b4d5f5: mov rdx, rcx
    rdx = v6474;

    // 0x141b4d5f8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4667;

    // 0x141b4d609: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4320;

    // 0x141b4d620: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2673;

    // 0x141b4d627: mov r10, qword ptr [rbp - 0x18]
    r10 = v5739;

    // 0x141b4d632: mov r8, qword ptr [rbp - 0x28]
    r8 = v6034;

    // 0x141b4d641: mov r12, rsi
    r12 = v6532;

    // 0x141b4d649: mov rax, qword ptr [rbp - 0x110]
    rax = v3382;

    // 0x141b4d650: mov r8, qword ptr [rbp - 0x30]
    r8 = v5043;

    // 0x141b4d654: or rax, r8
    rax = v6595;

    // 0x141b4d65a: or rax, r15
    rax = v6604;

    // 0x141b4d65d: mov r9, qword ptr [rbp - 8]
    r9 = v5182;

    // 0x141b4d661: or rax, r9
    rax = v6611;

    // 0x141b4d664: mov rcx, rax
    rcx = v6620;

    // 0x141b4d671: imul rax, rcx
    rax = v6629;

    // 0x141b4d691: mov rax, qword ptr [rbp - 0x120]
    rax = v2857;

    // 0x141b4d698: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3102;

    // 0x141b4d69c: sub rcx, rax
    rcx = t42;

    // 0x141b4d6a3: add rcx, rax
    rcx = v6660;

    // 0x141b4d6ad: mov rax, qword ptr [rbp - 0x128]
    rax = v3076;

    // 0x141b4d6b4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3999;

    // 0x141b4d6bb: sub rax, rcx
    rax = v6695;

    // 0x141b4d6c2: add rax, rcx
    rax = v6697;

    // 0x141b4d6cc: mov rax, qword ptr [rbp - 0x130]
    rax = v3089;

    // 0x141b4d6d3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4438;

    // 0x141b4d6d7: sub rax, rcx
    rax = v6730;

    // 0x141b4d6de: add rax, rcx
    rax = v6732;

    // 0x141b4d6e8: mov r11, qword ptr [rbp - 0x108]
    r11 = v3046;

    // 0x141b4d6ef: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4779;

    // 0x141b4d706: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2831;

    // 0x141b4d71a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4710;

    // 0x141b4d722: add rcx, rax
    rcx = v6799;

    // 0x141b4d736: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4031;

    // 0x141b4d756: add rcx, rdx
    rcx = v6846;

    // 0x141b4d759: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6848;

    // 0x141b4d772: sub rdx, rsi
    rdx = v6860;

    // 0x141b4d782: imul rdi, r8
    rdi = v6892;

    // 0x141b4d79a: sub rdx, r8
    rdx = v6904;

    // 0x141b4d7ae: add rax, r11
    rax = v6765;

    // 0x141b4d7b4: add rax, rsi
    rax = v6956;

    // 0x141b4d7ba: add rax, r8
    rax = v6972;

    // 0x141b4d7bd: add rax, r9
    rax = v6980;

    // 0x141b4d7d7: pop rbp
    rbp = v2057;

    // 0x1403d4209: mov rsp, r12
    rsp = v6582;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5952;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6558;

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
    r9 = v6482;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6645;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6676;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6711;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6746;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7046;

    // 0x14014ff7b: mov rax, rcx
    rax = v7040;

    // 0x14014ff88: mov r10, rsi
    r10 = v7174;

    // 0x14014ff8b: imul r10, r8
    r10 = t43;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7182;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t44;

    // 0x14014ff96: mov rcx, r10
    rcx = v7182;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t45;

    // 0x14014ff9d: shr rbx, cl
    rbx = t46;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7096;

    // 0x14014ffa3: xor rbx, r10
    rbx = t47;

    // 0x14014ffa6: imul rbx, r8
    rbx = t48;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t49;

    // 0x14014ffb1: or rax, r9
    rax = v7070;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t50;

    // 0x14014ffc9: neg rcx
    rcx = t51;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t52;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t53;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t54;

    // 0x14014fff8: imul rdx, rbx
    rdx = t55;

    // 0x140150003: sub r9, rdx
    r9 = t56;

    // 0x140150006: mov rdx, rax
    rdx = v7238;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t57;
    *(uint8_t*)0x7fff001fee4e = t58;
    *(uint8_t*)0x7fff001fee4d = t59;
    *(uint8_t*)0x7fff001fee4c = t60;
    *(uint8_t*)0x7fff001fee4b = t61;
    *(uint8_t*)0x7fff001fee4a = t62;
    *(uint8_t*)0x7fff001fee49 = t63;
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
    *(uint8_t*)0x7fff001fee77 = t64;
    *(uint8_t*)0x7fff001fee76 = t65;
    *(uint8_t*)0x7fff001fee75 = t66;
    *(uint8_t*)0x7fff001fee74 = t67;
    *(uint8_t*)0x7fff001fee73 = t68;
    *(uint8_t*)0x7fff001fee72 = t69;
    *(uint8_t*)0x7fff001fee71 = t70;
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
    *(uint8_t*)0x7fff001fee97 = t71;
    *(uint8_t*)0x7fff001fee96 = t72;
    *(uint8_t*)0x7fff001fee95 = t73;
    *(uint8_t*)0x7fff001fee94 = t74;
    *(uint8_t*)0x7fff001fee93 = t75;
    *(uint8_t*)0x7fff001fee92 = t76;
    *(uint8_t*)0x7fff001fee91 = t77;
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
    *(uint8_t*)0x7fff001feecf = t78;
    *(uint8_t*)0x7fff001feece = t79;
    *(uint8_t*)0x7fff001feecd = t80;
    *(uint8_t*)0x7fff001feecc = t81;
    *(uint8_t*)0x7fff001feecb = t82;
    *(uint8_t*)0x7fff001feeca = t83;
    *(uint8_t*)0x7fff001feec9 = t84;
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
    *(uint8_t*)0x7fff001fee27 = t85;
    *(uint8_t*)0x7fff001fee26 = t86;
    *(uint8_t*)0x7fff001fee25 = t87;
    *(uint8_t*)0x7fff001fee24 = t88;
    *(uint8_t*)0x7fff001fee23 = t89;
    *(uint8_t*)0x7fff001fee22 = t90;
    *(uint8_t*)0x7fff001fee21 = t91;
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
    *(uint8_t*)0x7fff001fef2f = t92;
    *(uint8_t*)0x7fff001fef2e = t93;
    *(uint8_t*)0x7fff001fef2d = t94;
    *(uint8_t*)0x7fff001fef2c = t95;
    *(uint8_t*)0x7fff001fef2b = t96;
    *(uint8_t*)0x7fff001fef2a = t97;
    *(uint8_t*)0x7fff001fef29 = t98;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t99;
    *(uint8_t*)0x7fff001fef3e = t100;
    *(uint8_t*)0x7fff001fef3d = t101;
    *(uint8_t*)0x7fff001fef3c = t102;
    *(uint8_t*)0x7fff001fef3b = t103;
    *(uint8_t*)0x7fff001fef3a = t104;
    *(uint8_t*)0x7fff001fef39 = t105;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t106;
    *(uint8_t*)0x7fff001fef46 = t107;
    *(uint8_t*)0x7fff001fef45 = t108;
    *(uint8_t*)0x7fff001fef44 = t109;
    *(uint8_t*)0x7fff001fef43 = t110;
    *(uint8_t*)0x7fff001fef42 = t111;
    *(uint8_t*)0x7fff001fef41 = t112;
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
    *(uint8_t*)0x7fff001fef67 = t113;
    *(uint8_t*)0x7fff001fef66 = t114;
    *(uint8_t*)0x7fff001fef65 = t115;
    *(uint8_t*)0x7fff001fef64 = t116;
    *(uint8_t*)0x7fff001fef63 = t117;
    *(uint8_t*)0x7fff001fef62 = t118;
    *(uint8_t*)0x7fff001fef61 = t119;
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
    *(uint8_t*)0x7fff001fef97 = t120;
    *(uint8_t*)0x7fff001fef96 = t121;
    *(uint8_t*)0x7fff001fef95 = t122;
    *(uint8_t*)0x7fff001fef94 = t123;
    *(uint8_t*)0x7fff001fef93 = t124;
    *(uint8_t*)0x7fff001fef92 = t125;
    *(uint8_t*)0x7fff001fef91 = t126;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t127;
    *(uint8_t*)0x7fff001fef9e = t128;
    *(uint8_t*)0x7fff001fef9d = t129;
    *(uint8_t*)0x7fff001fef9c = t130;
    *(uint8_t*)0x7fff001fef9b = t131;
    *(uint8_t*)0x7fff001fef9a = t132;
    *(uint8_t*)0x7fff001fef99 = t133;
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
    *(uint8_t*)0x7fff001fefb7 = t134;
    *(uint8_t*)0x7fff001fefb6 = t135;
    *(uint8_t*)0x7fff001fefb5 = t136;
    *(uint8_t*)0x7fff001fefb4 = t137;
    *(uint8_t*)0x7fff001fefb3 = t138;
    *(uint8_t*)0x7fff001fefb2 = t139;
    *(uint8_t*)0x7fff001fefb1 = t140;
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

    // 0x1404697ce: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427d45e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427d45f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1427d4604: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1427d4616: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1427d462b: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141b4ca58: push rbp
    *(uint8_t*)0x7fff001fee37 = t113;
    *(uint8_t*)0x7fff001fee36 = t114;
    *(uint8_t*)0x7fff001fee35 = t115;
    *(uint8_t*)0x7fff001fee34 = t116;
    *(uint8_t*)0x7fff001fee33 = t117;
    *(uint8_t*)0x7fff001fee32 = t118;
    *(uint8_t*)0x7fff001fee31 = t119;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b4ca67: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x68;
    *(uint8_t*)0x7fff001fede6 = 0x1c;
    *(uint8_t*)0x7fff001fede5 = 0x57;
    *(uint8_t*)0x7fff001fede4 = 0xea;
    *(uint8_t*)0x7fff001fede3 = 0xc1;
    *(uint8_t*)0x7fff001fede2 = 0x5;
    *(uint8_t*)0x7fff001fede1 = 0x51;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x141b4ca70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t141;
    *(uint8_t*)0x7fff001fee0e = t142;
    *(uint8_t*)0x7fff001fee0d = t143;
    *(uint8_t*)0x7fff001fee0c = t144;
    *(uint8_t*)0x7fff001fee0b = t145;
    *(uint8_t*)0x7fff001fee0a = t146;
    *(uint8_t*)0x7fff001fee09 = t147;
    *(uint64_t*)0x7fff001fee08 = v2844;

    // 0x141b4ca9d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd013f232da888ed6;

    // 0x141b4caa3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2887;

    // 0x141b4cab3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4ee9e1e4befd570;

    // 0x141b4cab9: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2917;

    // 0x141b4cac7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4ee9e1e4befd56f;

    // 0x141b4cafc: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t148;
    *(uint8_t*)0x7fff001fed16 = t149;
    *(uint8_t*)0x7fff001fed15 = t150;
    *(uint8_t*)0x7fff001fed14 = t151;
    *(uint8_t*)0x7fff001fed13 = t152;
    *(uint8_t*)0x7fff001fed12 = t153;
    *(uint8_t*)0x7fff001fed11 = t154;
    *(uint64_t*)0x7fff001fed10 = v2857;

    // 0x141b4cb0b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3018;

    // 0x141b4cb1a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t155;
    *(uint8_t*)0x7fff001fed36 = t156;
    *(uint8_t*)0x7fff001fed35 = t157;
    *(uint8_t*)0x7fff001fed34 = t158;
    *(uint8_t*)0x7fff001fed33 = t159;
    *(uint8_t*)0x7fff001fed32 = t160;
    *(uint8_t*)0x7fff001fed31 = t161;
    *(uint64_t*)0x7fff001fed30 = v3031;

    // 0x141b4cb39: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t162;
    *(uint8_t*)0x7fff001fed1e = t163;
    *(uint8_t*)0x7fff001fed1d = t164;
    *(uint8_t*)0x7fff001fed1c = t165;
    *(uint8_t*)0x7fff001fed1b = t166;
    *(uint8_t*)0x7fff001fed1a = t167;
    *(uint8_t*)0x7fff001fed19 = t168;
    *(uint64_t*)0x7fff001fed18 = v3048;

    // 0x141b4cb50: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t169;
    *(uint8_t*)0x7fff001fed3e = t170;
    *(uint8_t*)0x7fff001fed3d = t171;
    *(uint8_t*)0x7fff001fed3c = t172;
    *(uint8_t*)0x7fff001fed3b = t173;
    *(uint8_t*)0x7fff001fed3a = t174;
    *(uint8_t*)0x7fff001fed39 = t175;
    *(uint64_t*)0x7fff001fed38 = v3063;

    // 0x141b4cb5f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t176;
    *(uint8_t*)0x7fff001fed0e = t177;
    *(uint8_t*)0x7fff001fed0d = t178;
    *(uint8_t*)0x7fff001fed0c = t179;
    *(uint8_t*)0x7fff001fed0b = t180;
    *(uint8_t*)0x7fff001fed0a = t181;
    *(uint8_t*)0x7fff001fed09 = t182;
    *(uint64_t*)0x7fff001fed08 = v3076;

    // 0x141b4cb6e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t183;
    *(uint8_t*)0x7fff001fed06 = t184;
    *(uint8_t*)0x7fff001fed05 = t185;
    *(uint8_t*)0x7fff001fed04 = t186;
    *(uint8_t*)0x7fff001fed03 = t187;
    *(uint8_t*)0x7fff001fed02 = t188;
    *(uint8_t*)0x7fff001fed01 = t189;
    *(uint64_t*)0x7fff001fed00 = v3089;

    // 0x141b4cb7d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x10;
    *(uint8_t*)0x7fff001fedee = 0xfc;
    *(uint8_t*)0x7fff001feded = 0xa1;
    *(uint8_t*)0x7fff001fedec = 0x1a;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0xf8;
    *(uint8_t*)0x7fff001fede9 = 0xcd;
    *(uint64_t*)0x7fff001fede8 = v3102;

    // 0x141b4cb98: mov qword ptr [r9 + rdi], r15
    *(uint8_t*)0xb7 = 0x0;
    *(uint8_t*)0xb6 = 0x0;
    *(uint8_t*)0xb5 = 0x0;
    *(uint8_t*)0xb4 = 0x0;
    *(uint8_t*)0xb3 = 0x0;
    *(uint8_t*)0xb2 = 0x0;
    *(uint8_t*)0xb1 = 0x0;
    *(uint64_t*)0xb0 = v3061;

    // 0x141b4cc17: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3046;

    // 0x141b4cc2e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x87;
    *(uint8_t*)0x7fff001fed6e = 0x53;
    *(uint8_t*)0x7fff001fed6d = 0x86;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xcc;
    *(uint8_t*)0x7fff001fed6a = 0x57;
    *(uint8_t*)0x7fff001fed69 = 0xc;
    *(uint64_t*)0x7fff001fed68 = v3298;

    // 0x141b4cc42: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x81;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0x8;
    *(uint8_t*)0x7fff001fed74 = 0x33;
    *(uint8_t*)0x7fff001fed73 = 0x3e;
    *(uint8_t*)0x7fff001fed72 = 0xc8;
    *(uint8_t*)0x7fff001fed71 = 0x52;
    *(uint64_t*)0x7fff001fed70 = v3318;

    // 0x141b4cc4c: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t190;
    *(uint8_t*)0x7fff001fed7e = t191;
    *(uint8_t*)0x7fff001fed7d = t192;
    *(uint8_t*)0x7fff001fed7c = t193;
    *(uint8_t*)0x7fff001fed7b = t194;
    *(uint8_t*)0x7fff001fed7a = t195;
    *(uint8_t*)0x7fff001fed79 = t196;
    *(uint64_t*)0x7fff001fed78 = v3337;

    // 0x141b4cc6d: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x151844794676ae91;

    // 0x141b4cc74: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3382;

    // 0x141b4cc87: cmp r13, r10
    *(bytes<0>*)<sym> = 0x151844794676ae92;

    // 0x141b4cc8d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3412;

    // 0x141b4ccea: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x23;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x23;
    *(uint8_t*)0x7fff001fed4c = 0x1e;
    *(uint8_t*)0x7fff001fed4b = 0x94;
    *(uint8_t*)0x7fff001fed4a = 0xc4;
    *(uint8_t*)0x7fff001fed49 = 0x95;
    *(uint64_t*)0x7fff001fed48 = v3542;

    // 0x141b4cd32: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v3619;

    // 0x141b4cd79: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141b4cdf1: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3640;

    // 0x141b4ce68: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x46dcce181de340b6;

    // 0x141b4ce79: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3999;

    // 0x141b4ce8e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4014;

    // 0x141b4ce9f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4031;

    // 0x141b4cf0e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xfe;
    *(uint8_t*)0x7fff001fed96 = 0x27;
    *(uint8_t*)0x7fff001fed95 = 0xdd;
    *(uint8_t*)0x7fff001fed94 = 0xf6;
    *(uint8_t*)0x7fff001fed93 = 0xd1;
    *(uint8_t*)0x7fff001fed92 = 0x36;
    *(uint8_t*)0x7fff001fed91 = 0x70;
    *(uint64_t*)0x7fff001fed90 = v4160;

    // 0x141b4cf54: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x69;
    *(uint8_t*)0x7fff001fed8e = 0xde;
    *(uint8_t*)0x7fff001fed8d = 0x6;
    *(uint8_t*)0x7fff001fed8c = 0x4e;
    *(uint8_t*)0x7fff001fed8b = 0xa0;
    *(uint8_t*)0x7fff001fed8a = 0x11;
    *(uint8_t*)0x7fff001fed89 = 0xe4;
    *(uint64_t*)0x7fff001fed88 = v4240;

    // 0x141b4cf97: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x4b;
    *(uint8_t*)0x7fff001fed9e = 0x6e;
    *(uint8_t*)0x7fff001fed9d = 0xcd;
    *(uint8_t*)0x7fff001fed9c = 0x10;
    *(uint8_t*)0x7fff001fed9b = 0x27;
    *(uint8_t*)0x7fff001fed9a = 0x6a;
    *(uint8_t*)0x7fff001fed99 = 0x6e;
    *(uint64_t*)0x7fff001fed98 = v4320;

    // 0x141b4cfac: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4346;

    // 0x141b4d044: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xfb;
    *(uint8_t*)0x7fff001fedb6 = 0x4;
    *(uint8_t*)0x7fff001fedb5 = 0x10;
    *(uint8_t*)0x7fff001fedb4 = 0xa;
    *(uint8_t*)0x7fff001fedb3 = 0xaa;
    *(uint8_t*)0x7fff001fedb2 = 0x30;
    *(uint8_t*)0x7fff001fedb1 = 0xd2;
    *(uint64_t*)0x7fff001fedb0 = v4511;

    // 0x141b4d0a9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x81;
    *(uint8_t*)0x7fff001fedbe = 0xe7;
    *(uint8_t*)0x7fff001fedbd = 0xe7;
    *(uint8_t*)0x7fff001fedbc = 0xa4;
    *(uint8_t*)0x7fff001fedbb = 0xde;
    *(uint8_t*)0x7fff001fedba = 0x96;
    *(uint8_t*)0x7fff001fedb9 = 0xf8;
    *(uint64_t*)0x7fff001fedb8 = v4629;

    // 0x141b4d0c4: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x32;
    *(uint8_t*)0x7fff001fedc6 = 0x60;
    *(uint8_t*)0x7fff001fedc5 = 0xe8;
    *(uint8_t*)0x7fff001fedc4 = 0xcb;
    *(uint8_t*)0x7fff001fedc3 = 0xdf;
    *(uint8_t*)0x7fff001fedc2 = 0x53;
    *(uint8_t*)0x7fff001fedc1 = 0xa;
    *(uint64_t*)0x7fff001fedc0 = v4667;

    // 0x141b4d0dd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4710;

    // 0x141b4d10d: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xfe;
    *(uint8_t*)0x7fff001feda6 = 0xe9;
    *(uint8_t*)0x7fff001feda5 = 0x89;
    *(uint8_t*)0x7fff001feda4 = 0x5d;
    *(uint8_t*)0x7fff001feda3 = 0xcc;
    *(uint8_t*)0x7fff001feda2 = 0x88;
    *(uint8_t*)0x7fff001feda1 = 0xcd;
    *(uint64_t*)0x7fff001feda0 = v4779;

    // 0x141b4d1ef: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5043;

    // 0x141b4d1fa: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x7f;
    *(uint8_t*)0x7fff001fedd6 = 0xfd;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xa9;
    *(uint8_t*)0x7fff001fedd3 = 0xf5;
    *(uint8_t*)0x7fff001fedd2 = 0xf7;
    *(uint8_t*)0x7fff001fedd1 = 0xfd;
    *(uint64_t*)0x7fff001fedd0 = v5060;

    // 0x141b4d211: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4438;

    // 0x141b4d244: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x25;
    *(uint8_t*)0x7fff001fedde = 0x50;
    *(uint8_t*)0x7fff001feddd = 0x30;
    *(uint8_t*)0x7fff001feddc = 0xc8;
    *(uint8_t*)0x7fff001feddb = 0x1e;
    *(uint8_t*)0x7fff001fedda = 0x9f;
    *(uint8_t*)0x7fff001fedd9 = 0xd7;
    *(uint64_t*)0x7fff001fedd8 = v5158;

    // 0x141b4d259: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5182;

    // 0x141b4d41f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x60;
    *(uint8_t*)0x7fff001fee1e = 0x1e;
    *(uint8_t*)0x7fff001fee1d = 0xb8;
    *(uint8_t*)0x7fff001fee1c = 0xf2;
    *(uint8_t*)0x7fff001fee1b = 0x3;
    *(uint8_t*)0x7fff001fee1a = 0xbb;
    *(uint8_t*)0x7fff001fee19 = 0x1c;
    *(uint64_t*)0x7fff001fee18 = v5739;

    // 0x141b4d4e3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6010;

    // 0x141b4d4f1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t197;
    *(uint8_t*)0x7fff001fee0e = t198;
    *(uint8_t*)0x7fff001fee0d = t199;
    *(uint8_t*)0x7fff001fee0c = t200;
    *(uint8_t*)0x7fff001fee0b = t201;
    *(uint8_t*)0x7fff001fee0a = t202;
    *(uint8_t*)0x7fff001fee09 = t203;
    *(uint64_t*)0x7fff001fee08 = v6034;

    // 0x141b4d4ff: or eax, r14d
    *(bytes<0>*)<sym> = t204;

    // 0x141b4d502: lea esi, [r10 + r14]
    *(bytes<0>*)<sym> = t204;

    // 0x141b4d50f: mov r9d, r14d
    *(bytes<0>*)<sym> = t204;

    // 0x141b4d512: and r9d, ebx
    *(bytes<0>*)<sym> = t205;

    // 0x141b4d515: and ecx, ebx
    *(bytes<0>*)<sym> = t206;

    // 0x141b4d520: mov r13d, edi
    *(bytes<0>*)<sym> = t207;

    // 0x141b4d523: and r13d, ebx
    *(bytes<0>*)<sym> = t208;

    // 0x141b4d52d: lea eax, [r8 + rdi]
    *(bytes<0>*)<sym> = t207;

    // 0x141b4d531: or edi, r8d
    *(bytes<0>*)<sym> = t207;

    // 0x141b4d537: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4d541: cmp esi, ecx
    *(bytes<0>*)<sym> = t209;

    // 0x141b4d54c: and ecx, ebx
    *(bytes<0>*)<sym> = t210;

    // 0x141b4d550: sub eax, r9d
    *(bytes<0>*)<sym> = t211;

    // 0x141b4d553: and ebx, eax
    *(bytes<0>*)<sym> = t212;

    // 0x141b4d567: or edx, r14d
    *(bytes<0>*)<sym> = t213;

    // 0x141b4d56c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4d578: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b4d58b: cmp ebx, ecx
    *(bytes<0>*)<sym> = t214;

    // 0x141b4d5a8: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6337;

    // 0x141b4d5ac: add edi, r9d
    *(bytes<0>*)<sym> = t215;

    // 0x141b4d5af: neg edi
    *(bytes<0>*)<sym> = t216;

    // 0x141b4d5b3: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t217;

    // 0x141b4d5bc: and ecx, r9d
    *(bytes<0>*)<sym> = t218;

    // 0x141b4d5bf: or ecx, eax
    *(bytes<0>*)<sym> = t219;

    // 0x141b4d5c1: add ecx, edx
    *(bytes<0>*)<sym> = t220;

    // 0x141b4d5c3: add r10d, r14d
    *(bytes<0>*)<sym> = t213;

    // 0x141b4d5c9: sub r10d, ecx
    *(bytes<0>*)<sym> = t221;

    // 0x141b4d62b: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001fee47 = 0x60;
    *(uint8_t*)0x7fff001fee46 = 0x1e;
    *(uint8_t*)0x7fff001fee45 = 0xb8;
    *(uint8_t*)0x7fff001fee44 = 0xf2;
    *(uint8_t*)0x7fff001fee43 = 0x3;
    *(uint8_t*)0x7fff001fee42 = 0xbb;
    *(uint8_t*)0x7fff001fee41 = 0x1c;
    *(uint64_t*)0x7fff001fee40 = v6534;

    // 0x141b4d62e: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5952;

    // 0x141b4d636: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
    *(uint64_t*)0x7fff001fee70 = v6558;

    // 0x141b4d63a: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t229;
    *(uint8_t*)0x7fff001fef2e = t230;
    *(uint8_t*)0x7fff001fef2d = t231;
    *(uint8_t*)0x7fff001fef2c = t232;
    *(uint8_t*)0x7fff001fef2b = t233;
    *(uint8_t*)0x7fff001fef2a = t234;
    *(uint8_t*)0x7fff001fef29 = t235;
    *(uint64_t*)0x7fff001fef28 = v6482;

    // 0x141b4d68a: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6645;

    // 0x141b4d6a6: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
    *(uint64_t*)0x7fff001fef60 = v6676;

    // 0x141b4d6c5: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v6711;

    // 0x141b4d6e1: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6746;

    // 0x141b4d725: mov qword ptr [rsi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6813;

    // 0x1403d420c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1403d4211;

    // 0x1403d4219: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1403d421d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t243;
    *(uint8_t*)0x7fff001feff6 = t244;
    *(uint8_t*)0x7fff001feff5 = t245;
    *(uint8_t*)0x7fff001feff4 = t246;
    *(uint8_t*)0x7fff001feff3 = t247;
    *(uint8_t*)0x7fff001feff2 = t248;
    *(uint8_t*)0x7fff001feff1 = t249;
    *(uint64_t*)0x7fff001feff0 = v7052;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t250;
    *(uint8_t*)0x7fff001fefee = t251;
    *(uint8_t*)0x7fff001fefed = t252;
    *(uint8_t*)0x7fff001fefec = t253;
    *(uint8_t*)0x7fff001fefeb = t254;
    *(uint8_t*)0x7fff001fefea = t255;
    *(uint8_t*)0x7fff001fefe9 = t256;
    *(uint64_t*)0x7fff001fefe8 = v7060;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t257;
    *(uint8_t*)0x7fff001fefe6 = t258;
    *(uint8_t*)0x7fff001fefe5 = t259;
    *(uint8_t*)0x7fff001fefe4 = t260;
    *(uint8_t*)0x7fff001fefe3 = t261;
    *(uint8_t*)0x7fff001fefe2 = t262;
    *(uint8_t*)0x7fff001fefe1 = t263;
    *(uint64_t*)0x7fff001fefe0 = v7092;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7090;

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
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;
```
