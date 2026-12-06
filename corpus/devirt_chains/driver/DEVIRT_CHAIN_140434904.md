# Devirtualized pseudocode — chain driver_140434904

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434904` |
| seed | `0xb956bc5d4c3ca375` |
| insns_emulated | `3448` |
| expected_insns | `857` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2598a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 856 |
| raw mem_writes | 6026 |
| stmts after lifting | 1982 |
| constant-only writes before fold | 1261 |
| constant-only writes after fold  | 1261 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 671 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2598c
```

## CSE common sub-expressions

```
    t1 = (v2852 + v2053)
    t2 = (v2931 - v2921)
    t3 = (v2941 + v2933)
    t4 = (v2951 + v2921)
    t5 = (v2965 * v2818)
    t6 = (v2972 + v2057)
    t7 = (v3189 >> 0x26)
    t8 = zext<?>(v3198)
    t9 = (v3209 & v3207)
   t10 = (v2844 + v3006)
   t11 = (v3226 & v3207)
   t12 = (v3218 + v3235)
   t13 = concat(0x0, (((~(v3254) & ~(v3258)) == 1) ? 0x1 : 0x0))
   t14 = (v3237 & v3207)
   t15 = zext<?>(v3277)
   t16 = (v3278 << 0x26)
   t17 = (v3286 | v3262)
   t18 = (v3355 - v3293)
   t19 = (v3544 * v3086)
   t20 = (v5697 * v5699)
   t21 = (v5779 * v5781)
   t22 = (v5809 * v5811)
   t23 = (v5813 + v5783)
   t24 = (v5805 * v5777)
   t25 = (v5829 + v5825)
   t26 = (v5817 + v5839)
   t27 = (v5825 - v5839)
   t28 = (v5859 * v5781)
   t29 = (v5865 * v5781)
   t30 = (v5861 + v5851)
   t31 = (v5867 + v5851)
   t32 = (v5979 & v5977)
   t33 = (v5967 & v5977)
   t34 = (v5956 >> 0x21)
   t35 = zext<?>(v6011)
   t36 = zext<?>(v6027)
   t37 = zext<?>(v6051)
   t38 = (v6052 << 0x21)
   t39 = (v6085 * v6087)
   t40 = (v6087 - v6078)
   t41 = (v6089 - v6078)
   t42 = (v6335 * v6337)
   t43 = (v6368 * v6370)
   t44 = (v6382 * v6384)
   t45 = (v6386 + v6372)
   t46 = (v6378 * v6366)
   t47 = (v6370 * v6384)
   t48 = (v6406 + v6398)
   t49 = (v6402 + v6398)
   t50 = (v6390 + v6426)
   t51 = (v6416 - v6426)
   t52 = (v6987 * v6985)
   t53 = (v6993 >> 0x20)
   t54 = (v7002 >> 0x3c)
   t55 = (v6995 >> (zext<64>(extract<7:0>(v7004)) & 0x3f))
   t56 = (v7011 ^ v6989)
   t57 = (v7020 * v6985)
   t58 = (v7027 ^ v6981)
   t59 = (v7052 * v7031)
   t60 = -(v7054)
   t61 = (v7070 * v7031)
   t62 = (v7076 ^ v6981)
   t63 = (v7078 ^ v7072)
   t64 = (v7092 * v7031)
   t65 = (v7098 - v7094)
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
  t157 = extract<63:56>(v2818)
  t158 = extract<55:48>(v2818)
  t159 = extract<47:40>(v2818)
  t160 = extract<39:32>(v2818)
  t161 = extract<31:24>(v2818)
  t162 = extract<23:16>(v2818)
  t163 = extract<15:8>(v2818)
  t164 = extract<63:56>(v2987)
  t165 = extract<55:48>(v2987)
  t166 = extract<47:40>(v2987)
  t167 = extract<39:32>(v2987)
  t168 = extract<31:24>(v2987)
  t169 = extract<23:16>(v2987)
  t170 = extract<15:8>(v2987)
  t171 = extract<63:56>(v3021)
  t172 = extract<55:48>(v3021)
  t173 = extract<47:40>(v3021)
  t174 = extract<39:32>(v3021)
  t175 = extract<31:24>(v3021)
  t176 = extract<23:16>(v3021)
  t177 = extract<15:8>(v3021)
  t178 = extract<63:56>(v3073)
  t179 = extract<55:48>(v3073)
  t180 = extract<47:40>(v3073)
  t181 = extract<39:32>(v3073)
  t182 = extract<31:24>(v3073)
  t183 = extract<23:16>(v3073)
  t184 = extract<15:8>(v3073)
  t185 = extract<63:56>(v3086)
  t186 = extract<55:48>(v3086)
  t187 = extract<47:40>(v3086)
  t188 = extract<39:32>(v3086)
  t189 = extract<31:24>(v3086)
  t190 = extract<23:16>(v3086)
  t191 = extract<15:8>(v3086)
  t192 = extract<63:56>(v2844)
  t193 = extract<55:48>(v2844)
  t194 = extract<47:40>(v2844)
  t195 = extract<39:32>(v2844)
  t196 = extract<31:24>(v2844)
  t197 = extract<23:16>(v2844)
  t198 = extract<15:8>(v2844)
  t199 = (extract<31:0>(v3191) + 0x1ff)
  t200 = (v3211 - v3228)
  t201 = (v3262 - v3235)
  t202 = ((extract<31:0>(v3260) + v3198) + zext<?>(v3271))
  t203 = extract<63:56>(v3557)
  t204 = extract<55:48>(v3557)
  t205 = extract<47:40>(v3557)
  t206 = extract<39:32>(v3557)
  t207 = extract<31:24>(v3557)
  t208 = extract<23:16>(v3557)
  t209 = extract<15:8>(v3557)
  t210 = extract<63:56>(v5913)
  t211 = extract<55:48>(v5913)
  t212 = extract<47:40>(v5913)
  t213 = extract<39:32>(v5913)
  t214 = extract<31:24>(v5913)
  t215 = extract<23:16>(v5913)
  t216 = extract<15:8>(v5913)
  t217 = extract<31:0>(v6002)
  t218 = (v5988 - v5981)
  t219 = (extract<31:0>(v6002) + zext<?>(v6021))
  t220 = (v6027 - (v6011 + zext<?>(v6045)))
  t221 = extract<63:56>(v5948)
  t222 = extract<55:48>(v5948)
  t223 = extract<47:40>(v5948)
  t224 = extract<39:32>(v5948)
  t225 = extract<31:24>(v5948)
  t226 = extract<23:16>(v5948)
  t227 = extract<15:8>(v5948)
  t228 = extract<63:56>(v6133)
  t229 = extract<55:48>(v6133)
  t230 = extract<47:40>(v6133)
  t231 = extract<39:32>(v6133)
  t232 = extract<31:24>(v6133)
  t233 = extract<23:16>(v6133)
  t234 = extract<15:8>(v6133)
  t235 = extract<63:56>(v6347)
  t236 = extract<55:48>(v6347)
  t237 = extract<47:40>(v6347)
  t238 = extract<39:32>(v6347)
  t239 = extract<31:24>(v6347)
  t240 = extract<23:16>(v6347)
  t241 = extract<15:8>(v6347)
  t242 = extract<63:56>(v6459)
  t243 = extract<55:48>(v6459)
  t244 = extract<47:40>(v6459)
  t245 = extract<39:32>(v6459)
  t246 = extract<31:24>(v6459)
  t247 = extract<23:16>(v6459)
  t248 = extract<15:8>(v6459)
  t249 = extract<63:56>(v6859)
  t250 = extract<55:48>(v6859)
  t251 = extract<47:40>(v6859)
  t252 = extract<39:32>(v6859)
  t253 = extract<31:24>(v6859)
  t254 = extract<23:16>(v6859)
  t255 = extract<15:8>(v6859)
  t256 = extract<63:56>(v6867)
  t257 = extract<55:48>(v6867)
  t258 = extract<47:40>(v6867)
  t259 = extract<39:32>(v6867)
  t260 = extract<31:24>(v6867)
  t261 = extract<23:16>(v6867)
  t262 = extract<15:8>(v6867)
  t263 = extract<63:56>(v6899)
  t264 = extract<55:48>(v6899)
  t265 = extract<47:40>(v6899)
  t266 = extract<39:32>(v6899)
  t267 = extract<31:24>(v6899)
  t268 = extract<23:16>(v6899)
  t269 = extract<15:8>(v6899)
  t270 = extract<63:56>(v6897)
  t271 = extract<55:48>(v6897)
  t272 = extract<47:40>(v6897)
  t273 = extract<39:32>(v6897)
  t274 = extract<31:24>(v6897)
  t275 = extract<23:16>(v6897)
  t276 = extract<15:8>(v6897)
  t277 = extract<7:0>(v7045)
  t278 = (0x2 * extract<7:0>(v7045))
  t279 = (0x3 * extract<7:0>(v7045))
  t280 = (0x4 * extract<7:0>(v7045))
  t281 = (0x5 * extract<7:0>(v7045))
  t282 = (0x6 * extract<7:0>(v7045))
  t283 = (0x7 * extract<7:0>(v7045))
  t284 = (0x8 * extract<7:0>(v7045))
  t285 = (0x9 * extract<7:0>(v7045))
  t286 = (0xa * extract<7:0>(v7045))
  t287 = (0xb * extract<7:0>(v7045))
  t288 = (0xc * extract<7:0>(v7045))
  t289 = (0xd * extract<7:0>(v7045))
  t290 = (0xe * extract<7:0>(v7045))
  t291 = (0xf * extract<7:0>(v7045))
  t292 = (0x10 * extract<7:0>(v7045))
  t293 = (0x11 * extract<7:0>(v7045))
  t294 = (0x12 * extract<7:0>(v7045))
  t295 = (0x13 * extract<7:0>(v7045))
  t296 = (0x14 * extract<7:0>(v7045))
  t297 = (0x15 * extract<7:0>(v7045))
  t298 = (0x16 * extract<7:0>(v7045))
  t299 = (0x17 * extract<7:0>(v7045))
  t300 = (0x18 * extract<7:0>(v7045))
  t301 = (0x19 * extract<7:0>(v7045))
  t302 = (0x1a * extract<7:0>(v7045))
  t303 = (0x1b * extract<7:0>(v7045))
  t304 = (0x1c * extract<7:0>(v7045))
  t305 = (0x1d * extract<7:0>(v7045))
  t306 = (0x1e * extract<7:0>(v7045))
  t307 = (0x1f * extract<7:0>(v7045))
  t308 = (0x20 * extract<7:0>(v7045))
  t309 = (0x21 * extract<7:0>(v7045))
  t310 = (0x22 * extract<7:0>(v7045))
  t311 = (0x23 * extract<7:0>(v7045))
  t312 = (0x24 * extract<7:0>(v7045))
  t313 = (0x25 * extract<7:0>(v7045))
  t314 = (0x26 * extract<7:0>(v7045))
  t315 = (0x27 * extract<7:0>(v7045))
  t316 = (0x28 * extract<7:0>(v7045))
  t317 = (0x29 * extract<7:0>(v7045))
  t318 = (0x2a * extract<7:0>(v7045))
  t319 = (0x2b * extract<7:0>(v7045))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dfc1d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14109d64d: mov rbp, rsp
    rbp = v2770;

    // 0x14109d657: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14109d65f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14109d668: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x14109d67d: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14109d685: mov rdi, r12
    rdi = v2673;

    // 0x14109d688: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14109d6ca: mov r9, rcx
    r9 = v2906;

    // 0x14109d6d1: add rdx, qword ptr [rdi + 0xf8]
    rdx = t1;

    // 0x14109d6df: mov rsi, rcx
    rsi = v2929;

    // 0x14109d6e2: sub rsi, rdx
    rsi = t2;

    // 0x14109d6ef: add rax, rsi
    rax = t3;

    // 0x14109d6f2: imul rax, r9
    rax = v2943;

    // 0x14109d6f6: add rax, rdx
    rax = t4;

    // 0x14109d706: imul rdx, r8
    rdx = t5;

    // 0x14109d711: add rdx, qword ptr [rdi + 0x120]
    rdx = t6;

    // 0x14109d71f: mov rdx, qword ptr [rdi + 0xa8]
    rdx = v2315;

    // 0x14109d726: mov rsi, qword ptr [rdi + 0xc0]
    rsi = v2390;

    // 0x14109d731: mov rsi, qword ptr [rdi + 0xe8]
    rsi = v2051;

    // 0x14109d73f: mov rsi, qword ptr [rdi + 0xf0]
    rsi = v2406;

    // 0x14109d766: mov rsi, qword ptr [rdi + 0x150]
    rsi = v2403;

    // 0x14109d771: mov r13, qword ptr [rdi + 0x170]
    r13 = v2049;

    // 0x14109d7b5: mov rax, rdx
    rax = v3006;

    // 0x14109d7c3: mov rsi, r11
    rsi = v2844;

    // 0x14109d7c6: shr rsi, 0x26
    rsi = t7;

    // 0x14109d7ca: add esi, eax
    rsi = t8;

    // 0x14109d7d6: mov r10, r11
    r10 = v2844;

    // 0x14109d7d9: and r10, r8
    r10 = t9;

    // 0x14109d7dc: add r11, rdx
    r11 = t10;

    // 0x14109d7df: mov rbx, r11
    rbx = v3218;

    // 0x14109d7e2: and rbx, r8
    rbx = t11;

    // 0x14109d7eb: add r11, r14
    r11 = t12;

    // 0x14109d7f3: seta al
    rax = t13;

    // 0x14109d7f6: and r11, r8
    r11 = t14;

    // 0x14109d7fc: adc eax, esi
    rax = t15;

    // 0x14109d7fe: shl rax, 0x26
    rax = t16;

    // 0x14109d802: or rax, r11
    rax = t17;

    // 0x14109d83a: mov rsi, rcx
    rsi = v2929;

    // 0x14109d83d: sub rsi, rax
    rsi = t18;

    // 0x14109d844: imul rsi, r8
    rsi = v3357;

    // 0x14109d874: mov r8, rcx
    r8 = v2929;

    // 0x14109d877: mov r15, qword ptr [rbp - 0x60]
    r15 = v3008;

    // 0x14109d87e: mov rax, r8
    rax = v3421;

    // 0x14109d89f: add rsi, r10
    rsi = v3464;

    // 0x14109d8db: add rsi, r10
    rsi = v3526;

    // 0x14109d8eb: imul rdi, r13
    rdi = t19;

    // 0x14109d8f9: add rdi, qword ptr [r8 + rsi]
    rdi = v3551;

    // 0x14109d928: add r14, rsi
    r14 = v3585;

    // 0x14109d945: mov rdi, rcx
    rdi = v3634;

    // 0x14109d952: mov rbx, r9
    rbx = v3101;

    // 0x14109d955: xor rbx, r13
    rbx = v3644;

    // 0x14109d95c: mov rsi, rbx
    rsi = v3655;

    // 0x14109d96c: mov r15, rbx
    r15 = v3655;

    // 0x14109d98a: mov r11, r9
    r11 = v3101;

    // 0x14109d98d: xor r11, rdi
    r11 = v3724;

    // 0x14109d994: mov rsi, r11
    rsi = v3735;

    // 0x14109d99b: mov r10, r11
    r10 = v3735;

    // 0x14109d9b5: mov rsi, r9
    rsi = v3101;

    // 0x14109d9b8: xor rsi, r8
    rsi = v3775;

    // 0x14109d9bf: mov rax, rsi
    rax = v3786;

    // 0x14109d9c6: mov rbx, rsi
    rbx = v3786;

    // 0x14109d9ee: mov rdi, r9
    rdi = v3101;

    // 0x14109d9f1: xor rdi, rax
    rdi = v3848;

    // 0x14109d9f8: mov rsi, rdi
    rsi = v3859;

    // 0x14109d9ff: mov r8, rdi
    r8 = v3859;

    // 0x14109da5d: xor r9, rdi
    r9 = v3976;

    // 0x14109da64: mov rsi, r9
    rsi = v3985;

    // 0x14109da6b: mov r8, r9
    r8 = v3985;

    // 0x14109da94: mov rdi, rdx
    rdi = v4053;

    // 0x14109daa1: mov r15, qword ptr [rbp - 0x50]
    r15 = v3034;

    // 0x14109daa5: mov r11, r15
    r11 = v4059;

    // 0x14109daa8: xor r11, r10
    r11 = v4057;

    // 0x14109daaf: mov rsi, r11
    rsi = v4070;

    // 0x14109dab6: mov r13, r12
    r13 = v2848;

    // 0x14109dabf: mov r9, r11
    r9 = v4070;

    // 0x14109dace: mov r12, rdi
    r12 = v4114;

    // 0x14109dadf: mov r8, r15
    r8 = v4059;

    // 0x14109dae2: xor r8, rdi
    r8 = v4134;

    // 0x14109dae9: mov rsi, r8
    rsi = v4145;

    // 0x14109daf0: mov rax, r8
    rax = v4145;

    // 0x14109db18: mov r8, r15
    r8 = v4059;

    // 0x14109db1b: xor r8, rdi
    r8 = v4207;

    // 0x14109db22: mov rsi, r8
    rsi = v4218;

    // 0x14109db29: mov r10, r8
    r10 = v4218;

    // 0x14109db5e: mov r8, qword ptr [rbp - 8]
    r8 = v2906;

    // 0x14109db72: sub rax, rbx
    rax = v4302;

    // 0x14109db7d: imul rax, rdi
    rax = v4304;

    // 0x14109db95: mov r10, r15
    r10 = v4059;

    // 0x14109db98: xor r10, r8
    r10 = v4345;

    // 0x14109db9f: mov rsi, r10
    rsi = v4356;

    // 0x14109dba6: mov r11, r10
    r11 = v4356;

    // 0x14109dbd9: mov r11, rsi
    r11 = v4423;

    // 0x14109dbea: mov r8, r15
    r8 = v4059;

    // 0x14109dbed: xor r8, rdi
    r8 = v4443;

    // 0x14109dbf4: mov rsi, r8
    rsi = v4454;

    // 0x14109dbfb: mov r10, r8
    r10 = v4454;

    // 0x14109dc19: add rax, rbx
    rax = v4325;

    // 0x14109dc1c: mov rcx, r10
    rcx = v4498;

    // 0x14109dc33: add r12, rax
    r12 = v4516;

    // 0x14109dc40: mov r15, qword ptr [rbp - 0x20]
    r15 = v2831;

    // 0x14109dc44: mov rdi, r15
    rdi = v4558;

    // 0x14109dc4e: mov rsi, rdi
    rsi = v4569;

    // 0x14109dc5e: mov r10, rdi
    r10 = v4569;

    // 0x14109dc78: mov r11, r15
    r11 = v4558;

    // 0x14109dc82: mov rsi, r11
    rsi = v4637;

    // 0x14109dc89: mov rdi, r11
    rdi = v4637;

    // 0x14109dcb1: mov r8, r15
    r8 = v4558;

    // 0x14109dcc5: mov rsi, r8
    rsi = v4712;

    // 0x14109dccc: mov r10, r8
    r10 = v4712;

    // 0x14109dd0e: imul r8, rsi
    r8 = v4785;

    // 0x14109dd12: mov r11, r8
    r11 = v4806;

    // 0x14109dd25: mov r10, r15
    r10 = v4558;

    // 0x14109dd2f: mov rsi, r10
    rsi = v4832;

    // 0x14109dd36: mov rbx, r10
    rbx = v4832;

    // 0x14109dd4d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3705;

    // 0x14109dd8a: mov r8, r15
    r8 = v4558;

    // 0x14109dd94: mov rsi, r8
    rsi = v4950;

    // 0x14109dd9b: mov r10, r8
    r10 = v4950;

    // 0x14109ddb8: mov r9, r11
    r9 = v4810;

    // 0x14109ddd6: mov r10, r15
    r10 = v4558;

    // 0x14109dde0: mov rsi, r10
    rsi = v5051;

    // 0x14109ddf4: mov rax, r10
    rax = v5051;

    // 0x14109de0e: mov r14, r15
    r14 = v4558;

    // 0x14109de18: mov rsi, r14
    rsi = v5130;

    // 0x14109de1f: mov r10, r14
    r10 = v5130;

    // 0x14109de44: mov rbx, r15
    rbx = v4558;

    // 0x14109de4e: mov rsi, rbx
    rsi = v5196;

    // 0x14109de55: mov r14, rbx
    r14 = v5196;

    // 0x14109de95: lea rax, [r9 + r11]
    rax = v5017;

    // 0x14109dec6: mov r8, r15
    r8 = v4558;

    // 0x14109ded0: mov r13, r8
    r13 = v5337;

    // 0x14109ded7: mov rsi, r8
    rsi = v5337;

    // 0x14109df0e: mov r8, rsi
    r8 = v5411;

    // 0x14109df22: mov rsi, r15
    rsi = v5429;

    // 0x14109df29: mov r9, r15
    r9 = v5429;

    // 0x14109df44: mov rcx, r9
    rcx = v5473;

    // 0x14109df4e: sub rcx, r11
    rcx = v5501;

    // 0x14109df51: sub rcx, rbx
    rcx = v5509;

    // 0x14109df65: add rax, rbx
    rax = v5535;

    // 0x14109df79: add rcx, rsi
    rcx = v5553;

    // 0x14109df7c: mov r11, rcx
    r11 = v5565;

    // 0x14109df83: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4083;

    // 0x14109df91: mov rax, qword ptr [rbp - 0x10]
    rax = v4921;

    // 0x14109df95: or rax, qword ptr [rbp - 0x18]
    rax = v5300;

    // 0x14109df9d: or rdi, rax
    rdi = v5603;

    // 0x14109dfa0: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2876;

    // 0x14109dfa7: mov rsi, qword ptr [rbp - 8]
    rsi = v4793;

    // 0x14109dfab: or rbx, rsi
    rbx = v5630;

    // 0x14109dfae: mov rdx, r8
    rdx = v5418;

    // 0x14109dfb1: or rbx, r8
    rbx = v5632;

    // 0x14109dfb4: mov r10, qword ptr [rbp - 0x38]
    r10 = v4423;

    // 0x14109dfb8: or rbx, r10
    rbx = v5641;

    // 0x14109dfbb: or rbx, rdi
    rbx = v5650;

    // 0x14109dfbe: or rdi, qword ptr [rbp - 0x98]
    rdi = v3317;

    // 0x14109dfcb: mov r13, qword ptr [rbp - 0x90]
    r13 = v3482;

    // 0x14109dfd2: mov rax, r13
    rax = v5686;

    // 0x14109dfe2: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x14109dfe6: imul rcx, r9
    rcx = t20;

    // 0x14109dfea: sub r9, rax
    r9 = v5699;

    // 0x14109dff1: sub rcx, rax
    rcx = v5701;

    // 0x14109dff4: add rax, r9
    rax = v5713;

    // 0x14109dff7: sub rcx, r9
    rcx = v5717;

    // 0x14109dffe: add rcx, rax
    rcx = v5725;

    // 0x14109e001: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2846;

    // 0x14109e01f: mov rax, qword ptr [rbp - 0xc0]
    rax = v2818;

    // 0x14109e026: imul r9, rax
    r9 = t21;

    // 0x14109e02a: or r10, qword ptr [rbp - 0x40]
    r10 = v4312;

    // 0x14109e032: imul r10, rax
    r10 = v5781;

    // 0x14109e036: mov r11, r10
    r11 = v5805;

    // 0x14109e043: imul r11, r15
    r11 = t22;

    // 0x14109e047: add r11, r9
    r11 = t23;

    // 0x14109e04a: imul r10, rcx
    r10 = t24;

    // 0x14109e04e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2987;

    // 0x14109e055: add rcx, r10
    rcx = t25;

    // 0x14109e058: imul rcx, rsi
    rcx = v5831;

    // 0x14109e05c: add r11, rcx
    r11 = t26;

    // 0x14109e05f: sub r10, rcx
    r10 = t27;

    // 0x14109e062: mov r9, r15
    r9 = v5811;

    // 0x14109e065: imul r9, rax
    r9 = t28;

    // 0x14109e073: imul rcx, rax
    rcx = t29;

    // 0x14109e077: add r9, r10
    r9 = t30;

    // 0x14109e07a: add rcx, r10
    rcx = t31;

    // 0x14109e07d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5603;

    // 0x14109e085: add r11, r9
    r11 = v5843;

    // 0x14109e088: sub rcx, r9
    rcx = v5879;

    // 0x14109e08f: add rcx, r11
    rcx = v5893;

    // 0x14109e0a1: imul r9, rbx
    r9 = v5932;

    // 0x14109e0b2: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v2844;

    // 0x14109e0ba: mov rax, r13
    rax = v5686;

    // 0x14109e0bd: mov r10, r13
    r10 = v5686;

    // 0x14109e0c0: mov r15, qword ptr [rbp - 0x58]
    r15 = v3073;

    // 0x14109e0c4: or r10, r15
    r10 = v5956;

    // 0x14109e0c7: lea r9, [r15 + r13]
    r9 = v5956;

    // 0x14109e0cb: mov r11, r9
    r11 = v5965;

    // 0x14109e0db: mov rbx, r15
    rbx = v5956;

    // 0x14109e0de: and rbx, r10
    rbx = t32;

    // 0x14109e0e1: and r11, r10
    r11 = t33;

    // 0x14109e0e8: shr r15, 0x21
    r15 = t34;

    // 0x14109e0ef: or r13d, r15d
    r13 = t35;

    // 0x14109e0f5: adc eax, r15d
    rax = t36;

    // 0x14109e0fe: sbb eax, r13d
    rax = t37;

    // 0x14109e109: shl rax, 0x21
    rax = t38;

    // 0x14109e10d: or rax, r9
    rax = v6071;

    // 0x14109e11a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3021;

    // 0x14109e121: imul rcx, r9
    rcx = t39;

    // 0x14109e125: sub r9, rax
    r9 = t40;

    // 0x14109e12c: sub rcx, rax
    rcx = t41;

    // 0x14109e12f: sub rcx, r9
    rcx = v6105;

    // 0x14109e136: add rcx, r9
    rcx = v6101;

    // 0x14109e139: add rcx, rax
    rcx = v6078;

    // 0x14109e144: mov r15, r12
    r15 = v5753;

    // 0x14109e158: mov rax, qword ptr [rbp - 0x48]
    rax = v4114;

    // 0x14109e16a: sub rdi, r10
    rdi = v6170;

    // 0x14109e16d: mov r11, qword ptr [rbp - 0x40]
    r11 = v4312;

    // 0x14109e171: imul rdi, r11
    rdi = v6172;

    // 0x14109e18d: add r8, r9
    r8 = v6192;

    // 0x14109e190: imul r8, r11
    r8 = v6194;

    // 0x14109e198: mov r12, rdx
    r12 = v5639;

    // 0x14109e19b: or r11, rdx
    r11 = v6206;

    // 0x14109e19e: mov rdx, rsi
    rdx = v5887;

    // 0x14109e1a1: or r11, rsi
    r11 = v6215;

    // 0x14109e1a4: mov r14, qword ptr [rbp - 0x38]
    r14 = v4423;

    // 0x14109e1a8: or r11, r14
    r11 = v6224;

    // 0x14109e1b5: imul rbx, r11
    rbx = v6240;

    // 0x14109e1cb: mov rsi, r15
    rsi = v6152;

    // 0x14109e1df: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3047;

    // 0x14109e1ee: add r11, rbx
    r11 = v6275;

    // 0x14109e202: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3060;

    // 0x14109e211: add r11, rbx
    r11 = v6306;

    // 0x14109e225: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3073;

    // 0x14109e229: imul r11, rbx
    r11 = t42;

    // 0x14109e231: add r11, rbx
    r11 = v6337;

    // 0x14109e249: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3086;

    // 0x14109e250: imul rbx, r13
    rbx = t43;

    // 0x14109e254: mov r15, qword ptr [rbp - 0x30]
    r15 = v5787;

    // 0x14109e258: imul r15, r13
    r15 = v6370;

    // 0x14109e25c: mov rcx, r15
    rcx = v6378;

    // 0x14109e269: imul rcx, rax
    rcx = t44;

    // 0x14109e26d: add rcx, rbx
    rcx = t45;

    // 0x14109e270: imul r15, r11
    r15 = t46;

    // 0x14109e274: imul r13, rax
    r13 = t47;

    // 0x14109e278: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3557;

    // 0x14109e27f: add r11, r15
    r11 = t48;

    // 0x14109e282: add r13, r15
    r13 = t49;

    // 0x14109e285: mov rbx, qword ptr [rbp - 8]
    rbx = v4793;

    // 0x14109e289: imul r11, rbx
    r11 = v6408;

    // 0x14109e28d: add rcx, r11
    rcx = t50;

    // 0x14109e290: sub r13, r11
    r13 = t51;

    // 0x14109e293: mov rax, rdx
    rax = v6222;

    // 0x14109e296: or rax, r12
    rax = v6213;

    // 0x14109e29d: add r13, rcx
    r13 = v6430;

    // 0x14109e2a0: mov r15, rsi
    r15 = v6260;

    // 0x14109e2aa: add rdi, r10
    rdi = v6182;

    // 0x14109e2ad: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4498;

    // 0x14109e2d5: sub r10, rax
    r10 = v6514;

    // 0x14109e2d8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5300;

    // 0x14109e2e0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5473;

    // 0x14109e2e7: sub rcx, rax
    rcx = v6538;

    // 0x14109e2ea: sub rcx, r10
    rcx = v6546;

    // 0x14109e2fe: add rdi, rax
    rdi = v6572;

    // 0x14109e301: add rdi, r10
    rdi = v6580;

    // 0x14109e315: add rax, rsi
    rax = v6598;

    // 0x14109e342: sub r9, rcx
    r9 = v6635;

    // 0x14109e352: imul rsi, rbx
    rsi = v6667;

    // 0x14109e36b: sub r9, r10
    r9 = v6679;

    // 0x14109e37f: sub r9, r11
    r9 = v6701;

    // 0x14109e393: add rax, qword ptr [rbp - 0x60]
    rax = v3008;

    // 0x14109e39a: add rax, rcx
    rax = v6753;

    // 0x14109e3a0: add rax, r10
    rax = v6769;

    // 0x14109e3a3: add rax, r11
    rax = v6777;

    // 0x14109e3a6: add rax, rbx
    rax = v6785;

    // 0x14109e3ba: mov r12, r15
    r12 = v6467;

    // 0x14109e3c4: pop rbp
    rbp = v2057;

    // 0x140458837: mov rsp, r12
    rsp = v6819;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5745;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5913;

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
    rsi = v5948;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6133;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6256;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6285;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6316;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6347;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6459;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6853;

    // 0x14014ff7b: mov rax, rcx
    rax = v6847;

    // 0x14014ff88: mov r10, rsi
    r10 = v6981;

    // 0x14014ff8b: imul r10, r8
    r10 = t52;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6989;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t53;

    // 0x14014ff96: mov rcx, r10
    rcx = v6989;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t54;

    // 0x14014ff9d: shr rbx, cl
    rbx = t55;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6903;

    // 0x14014ffa3: xor rbx, r10
    rbx = t56;

    // 0x14014ffa6: imul rbx, r8
    rbx = t57;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t58;

    // 0x14014ffb1: or rax, r9
    rax = v6877;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t59;

    // 0x14014ffc9: neg rcx
    rcx = t60;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t61;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t62;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t63;

    // 0x14014fff8: imul rdx, rbx
    rdx = t64;

    // 0x140150003: sub r9, rdx
    r9 = t65;

    // 0x140150006: mov rdx, rax
    rdx = v7045;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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

    // 0x14043491b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dfc2e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dfc3f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14109d64c: push rbp
    *(uint8_t*)0x7fff001fee37 = t122;
    *(uint8_t*)0x7fff001fee36 = t123;
    *(uint8_t*)0x7fff001fee35 = t124;
    *(uint8_t*)0x7fff001fee34 = t125;
    *(uint8_t*)0x7fff001fee33 = t126;
    *(uint8_t*)0x7fff001fee32 = t127;
    *(uint8_t*)0x7fff001fee31 = t128;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14109d65b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xcb;
    *(uint8_t*)0x7fff001fedce = 0xad;
    *(uint8_t*)0x7fff001fedcd = 0x33;
    *(uint8_t*)0x7fff001fedcc = 0x92;
    *(uint8_t*)0x7fff001fedcb = 0xa2;
    *(uint8_t*)0x7fff001fedca = 0xe;
    *(uint8_t*)0x7fff001fedc9 = 0xdf;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x14109d664: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t150;
    *(uint8_t*)0x7fff001fee06 = t151;
    *(uint8_t*)0x7fff001fee05 = t152;
    *(uint8_t*)0x7fff001fee04 = t153;
    *(uint8_t*)0x7fff001fee03 = t154;
    *(uint8_t*)0x7fff001fee02 = t155;
    *(uint8_t*)0x7fff001fee01 = t156;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x14109d66d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t157;
    *(uint8_t*)0x7fff001fed76 = t158;
    *(uint8_t*)0x7fff001fed75 = t159;
    *(uint8_t*)0x7fff001fed74 = t160;
    *(uint8_t*)0x7fff001fed73 = t161;
    *(uint8_t*)0x7fff001fed72 = t162;
    *(uint8_t*)0x7fff001fed71 = t163;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x14109d679: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x14109d6aa: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3362189b08a1b467;

    // 0x14109d6b1: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2876;

    // 0x14109d6c4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3362189b08a1b468;

    // 0x14109d6cd: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2906;

    // 0x14109d70a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2846;

    // 0x14109d718: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t164;
    *(uint8_t*)0x7fff001fed6e = t165;
    *(uint8_t*)0x7fff001fed6d = t166;
    *(uint8_t*)0x7fff001fed6c = t167;
    *(uint8_t*)0x7fff001fed6b = t168;
    *(uint8_t*)0x7fff001fed6a = t169;
    *(uint8_t*)0x7fff001fed69 = t170;
    *(uint64_t*)0x7fff001fed68 = v2987;

    // 0x14109d72d: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3008;

    // 0x14109d738: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t171;
    *(uint8_t*)0x7fff001fed66 = t172;
    *(uint8_t*)0x7fff001fed65 = t173;
    *(uint8_t*)0x7fff001fed64 = t174;
    *(uint8_t*)0x7fff001fed63 = t175;
    *(uint8_t*)0x7fff001fed62 = t176;
    *(uint8_t*)0x7fff001fed61 = t177;
    *(uint64_t*)0x7fff001fed60 = v3021;

    // 0x14109d746: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3034;

    // 0x14109d751: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3047;

    // 0x14109d75f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3060;

    // 0x14109d76d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t178;
    *(uint8_t*)0x7fff001fedde = t179;
    *(uint8_t*)0x7fff001feddd = t180;
    *(uint8_t*)0x7fff001feddc = t181;
    *(uint8_t*)0x7fff001feddb = t182;
    *(uint8_t*)0x7fff001fedda = t183;
    *(uint8_t*)0x7fff001fedd9 = t184;
    *(uint64_t*)0x7fff001fedd8 = v3073;

    // 0x14109d778: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t185;
    *(uint8_t*)0x7fff001fed5e = t186;
    *(uint8_t*)0x7fff001fed5d = t187;
    *(uint8_t*)0x7fff001fed5c = t188;
    *(uint8_t*)0x7fff001fed5b = t189;
    *(uint8_t*)0x7fff001fed5a = t190;
    *(uint8_t*)0x7fff001fed59 = t191;
    *(uint64_t*)0x7fff001fed58 = v3086;

    // 0x14109d7a5: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x14109d7b2: mov dword ptr [rsi + rax], ebx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x14109d7bc: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t192;
    *(uint8_t*)0x7fff001fed86 = t193;
    *(uint8_t*)0x7fff001fed85 = t194;
    *(uint8_t*)0x7fff001fed84 = t195;
    *(uint8_t*)0x7fff001fed83 = t196;
    *(uint8_t*)0x7fff001fed82 = t197;
    *(uint8_t*)0x7fff001fed81 = t198;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x14109d7ca: add esi, eax
    *(bytes<0>*)<sym> = t199;

    // 0x14109d7f0: cmp r10, rbx
    *(bytes<0>*)<sym> = t200;

    // 0x14109d7f9: cmp r11, r14
    *(bytes<0>*)<sym> = t201;

    // 0x14109d7fc: adc eax, esi
    *(bytes<0>*)<sym> = t202;

    // 0x14109d811: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x5194d5e13c49567;

    // 0x14109d818: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3317;

    // 0x14109d829: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x5194d5e13c49568;

    // 0x14109d851: mov byte ptr [rsi + rax], bl
    *(uint8_t*)0x7fff001fed38 = 0xbe;

    // 0x14109d86b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf6ffda7643173588;

    // 0x14109d8b0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3482;

    // 0x14109d8fd: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t203;
    *(uint8_t*)0x7fff001fed56 = t204;
    *(uint8_t*)0x7fff001fed55 = t205;
    *(uint8_t*)0x7fff001fed54 = t206;
    *(uint8_t*)0x7fff001fed53 = t207;
    *(uint8_t*)0x7fff001fed52 = t208;
    *(uint8_t*)0x7fff001fed51 = t209;
    *(uint64_t*)0x7fff001fed50 = v3557;

    // 0x14109d97c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3705;

    // 0x14109da37: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xff;
    *(uint8_t*)0x7fff001fed96 = 0x5a;
    *(uint8_t*)0x7fff001fed95 = 0x2e;
    *(uint8_t*)0x7fff001fed94 = 0xf7;
    *(uint8_t*)0x7fff001fed93 = 0x1c;
    *(uint8_t*)0x7fff001fed92 = 0xf2;
    *(uint8_t*)0x7fff001fed91 = 0x33;
    *(uint64_t*)0x7fff001fed90 = v3932;

    // 0x14109da8e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1fcb327923b126ba;

    // 0x14109dad1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4114;

    // 0x14109db79: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4312;

    // 0x14109dbc7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa91bba829bd1bb26;

    // 0x14109dbdc: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4423;

    // 0x14109dc12: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x14;
    *(uint8_t*)0x7fff001fedae = 0xfc;
    *(uint8_t*)0x7fff001fedad = 0xd4;
    *(uint8_t*)0x7fff001fedac = 0xa3;
    *(uint8_t*)0x7fff001fedab = 0xf;
    *(uint8_t*)0x7fff001fedaa = 0xdf;
    *(uint8_t*)0x7fff001feda9 = 0xb2;
    *(uint64_t*)0x7fff001feda8 = v4498;

    // 0x14109dd0a: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4793;

    // 0x14109dd51: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4867;

    // 0x14109dd6c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x66b4cac18a520c52;

    // 0x14109dd7c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4921;

    // 0x14109ddbb: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x7f;
    *(uint8_t*)0x7fff001fedc6 = 0x57;
    *(uint8_t*)0x7fff001fedc5 = 0xf1;
    *(uint8_t*)0x7fff001fedc4 = 0x93;
    *(uint8_t*)0x7fff001fedc3 = 0x6a;
    *(uint8_t*)0x7fff001fedc2 = 0xcd;
    *(uint8_t*)0x7fff001fedc1 = 0x65;
    *(uint64_t*)0x7fff001fedc0 = v4810;

    // 0x14109ddea: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0xa7;
    *(uint8_t*)0x7fff001fedbe = 0xbd;
    *(uint8_t*)0x7fff001fedbd = 0xb1;
    *(uint8_t*)0x7fff001fedbc = 0x60;
    *(uint8_t*)0x7fff001fedbb = 0x3f;
    *(uint8_t*)0x7fff001fedba = 0x8c;
    *(uint8_t*)0x7fff001fedb9 = 0xeb;
    *(uint64_t*)0x7fff001fedb8 = v4083;

    // 0x14109dead: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5300;

    // 0x14109defc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x73b894aa13f5b63b;

    // 0x14109df40: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x90;
    *(uint8_t*)0x7fff001fedb6 = 0x91;
    *(uint8_t*)0x7fff001fedb5 = 0x12;
    *(uint8_t*)0x7fff001fedb4 = 0x62;
    *(uint8_t*)0x7fff001fedb3 = 0x20;
    *(uint8_t*)0x7fff001fedb2 = 0x88;
    *(uint8_t*)0x7fff001fedb1 = 0x19;
    *(uint64_t*)0x7fff001fedb0 = v5473;

    // 0x14109df7f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xa1;
    *(uint8_t*)0x7fff001fee0e = 0xa;
    *(uint8_t*)0x7fff001fee0d = 0x22;
    *(uint8_t*)0x7fff001fee0c = 0xe6;
    *(uint8_t*)0x7fff001fee0b = 0x80;
    *(uint8_t*)0x7fff001fee0a = 0x8c;
    *(uint8_t*)0x7fff001fee09 = 0x9;
    *(uint64_t*)0x7fff001fee08 = v5565;

    // 0x14109df99: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5603;

    // 0x14109e008: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xa1;
    *(uint8_t*)0x7fff001fee46 = 0xa;
    *(uint8_t*)0x7fff001fee45 = 0x22;
    *(uint8_t*)0x7fff001fee44 = 0xe6;
    *(uint8_t*)0x7fff001fee43 = 0x80;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0x9;
    *(uint64_t*)0x7fff001fee40 = v5573;

    // 0x14109e00c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5745;

    // 0x14109e02e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5787;

    // 0x14109e092: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
    *(uint64_t*)0x7fff001fee70 = v5913;

    // 0x14109e0ef: or r13d, r15d
    *(bytes<0>*)<sym> = t217;

    // 0x14109e0f2: cmp r11, rbx
    *(bytes<0>*)<sym> = t218;

    // 0x14109e0f5: adc eax, r15d
    *(bytes<0>*)<sym> = t219;

    // 0x14109e0fb: cmp r11, r9
    *(bytes<0>*)<sym> = v5988;

    // 0x14109e0fe: sbb eax, r13d
    *(bytes<0>*)<sym> = t220;

    // 0x14109e101: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
    *(uint64_t*)0x7fff001feec8 = v5948;

    // 0x14109e13c: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v6133;

    // 0x14109e1ce: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6256;

    // 0x14109e1f1: mov qword ptr [r15 + 0x108], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6285;

    // 0x14109e214: mov qword ptr [r15 + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6316;

    // 0x14109e234: mov qword ptr [r15 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t235;
    *(uint8_t*)0x7fff001fef96 = t236;
    *(uint8_t*)0x7fff001fef95 = t237;
    *(uint8_t*)0x7fff001fef94 = t238;
    *(uint8_t*)0x7fff001fef93 = t239;
    *(uint8_t*)0x7fff001fef92 = t240;
    *(uint8_t*)0x7fff001fef91 = t241;
    *(uint64_t*)0x7fff001fef90 = v6347;

    // 0x14109e2a3: mov qword ptr [rsi + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t242;
    *(uint8_t*)0x7fff001fefb6 = t243;
    *(uint8_t*)0x7fff001fefb5 = t244;
    *(uint8_t*)0x7fff001fefb4 = t245;
    *(uint8_t*)0x7fff001fefb3 = t246;
    *(uint8_t*)0x7fff001fefb2 = t247;
    *(uint8_t*)0x7fff001fefb1 = t248;
    *(uint64_t*)0x7fff001fefb0 = v6459;

    // 0x14109e318: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6610;

    // 0x14045883a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x14045883f;

    // 0x140458847: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x88;
    *(uint64_t*)0x7fff001feff8 = 0x14045884b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t249;
    *(uint8_t*)0x7fff001feff6 = t250;
    *(uint8_t*)0x7fff001feff5 = t251;
    *(uint8_t*)0x7fff001feff4 = t252;
    *(uint8_t*)0x7fff001feff3 = t253;
    *(uint8_t*)0x7fff001feff2 = t254;
    *(uint8_t*)0x7fff001feff1 = t255;
    *(uint64_t*)0x7fff001feff0 = v6859;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t256;
    *(uint8_t*)0x7fff001fefee = t257;
    *(uint8_t*)0x7fff001fefed = t258;
    *(uint8_t*)0x7fff001fefec = t259;
    *(uint8_t*)0x7fff001fefeb = t260;
    *(uint8_t*)0x7fff001fefea = t261;
    *(uint8_t*)0x7fff001fefe9 = t262;
    *(uint64_t*)0x7fff001fefe8 = v6867;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t263;
    *(uint8_t*)0x7fff001fefe6 = t264;
    *(uint8_t*)0x7fff001fefe5 = t265;
    *(uint8_t*)0x7fff001fefe4 = t266;
    *(uint8_t*)0x7fff001fefe3 = t267;
    *(uint8_t*)0x7fff001fefe2 = t268;
    *(uint8_t*)0x7fff001fefe1 = t269;
    *(uint64_t*)0x7fff001fefe0 = v6899;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t270;
    *(uint8_t*)0x7fff001fefde = t271;
    *(uint8_t*)0x7fff001fefdd = t272;
    *(uint8_t*)0x7fff001fefdc = t273;
    *(uint8_t*)0x7fff001fefdb = t274;
    *(uint8_t*)0x7fff001fefda = t275;
    *(uint8_t*)0x7fff001fefd9 = t276;
    *(uint64_t*)0x7fff001fefd8 = v6897;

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
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;
```
