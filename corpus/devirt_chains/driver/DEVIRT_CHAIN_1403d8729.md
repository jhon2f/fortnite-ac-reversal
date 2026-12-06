# Devirtualized pseudocode — chain driver_1403d8729

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d8729` |
| seed | `0x5e9d66c2788d2146` |
| insns_emulated | `3361` |
| expected_insns | `896` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2588e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 891 |
| raw mem_writes | 5859 |
| stmts after lifting | 2102 |
| constant-only writes before fold | 1247 |
| constant-only writes after fold  | 1247 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 612 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25890
```

## CSE common sub-expressions

```
    t1 = (v4929 ^ v4927)
    t2 = (v4931 * v4927)
    t3 = (v4942 >> 0x3c)
    t4 = (v4951 >> 0x20)
    t5 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
    t6 = (v4960 ^ v4938)
    t7 = (v4976 ^ v4974)
    t8 = (v4978 * v4974)
    t9 = (v4989 >> 0x3c)
   t10 = (v4998 >> 0x20)
   t11 = (v5000 >> (zext<64>(extract<7:0>(v4991)) & 0x3f))
   t12 = (v4967 * v4927)
   t13 = (v5007 ^ v4985)
   t14 = (v5018 * v4974)
   t15 = (v5014 ^ v5025)
   t16 = (v5038 ^ v5036)
   t17 = (v5040 * v5036)
   t18 = (v5051 >> 0x3c)
   t19 = (v5060 >> 0x20)
   t20 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
   t21 = (v5076 ^ v5029)
   t22 = (v5069 ^ v5047)
   t23 = (v5085 * v5036)
   t24 = (v5092 ^ v5025)
   t25 = (v5103 ^ v5096)
   t26 = (v5105 | v5078)
   t27 = concat(extract<63:8>(v5150), ((v5155 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v5150), 0x0)
   t29 = (v5168 ^ v5166)
   t30 = (v5170 * v5166)
   t31 = (v5181 >> 0x3c)
   t32 = (v5190 >> 0x20)
   t33 = (v5192 >> (zext<64>(extract<7:0>(v5183)) & 0x3f))
   t34 = (v5199 ^ v5177)
   t35 = (v5206 * v5166)
   t36 = (v5213 ^ v5025)
   t37 = concat(0x0, ((v5239 == 1) ? 0x1 : 0x0))
   t38 = (v5247 ^ v5245)
   t39 = (v5260 * v5245)
   t40 = (v5271 >> 0x3c)
   t41 = (v5280 >> 0x20)
   t42 = (v5282 >> (zext<64>(extract<7:0>(v5273)) & 0x3f))
   t43 = (v5289 ^ v5267)
   t44 = (v5305 * v5245)
   t45 = (v5312 ^ v5025)
   t46 = (v5352 + v5344)
   t47 = (v5811 - v5813)
   t48 = (v6083 - v5813)
   t49 = (v6252 & v6262)
   t50 = (v6241 >> 0x28)
   t51 = zext<?>(v6296)
   t52 = zext<?>(v6312)
   t53 = zext<?>(v6336)
   t54 = (v6337 << 0x28)
   t55 = (v6359 * v6361)
   t56 = (v6361 - v6352)
   t57 = (v6363 - v6352)
   t58 = -(v6554)
   t59 = (v6600 * v6554)
   t60 = (v6730 * v6716)
   t61 = (v6996 - v6994)
   t62 = (v7006 + v6998)
   t63 = (v7455 * v7453)
   t64 = (v7461 >> 0x20)
   t65 = (v7470 >> 0x3c)
   t66 = (v7463 >> (zext<64>(extract<7:0>(v7472)) & 0x3f))
   t67 = (v7479 ^ v7457)
   t68 = (v7488 * v7453)
   t69 = (v7495 ^ v7449)
   t70 = (v7520 * v7499)
   t71 = -(v7522)
   t72 = (v7538 * v7499)
   t73 = (v7544 ^ v7449)
   t74 = (v7546 ^ v7540)
   t75 = (v7560 * v7499)
   t76 = (v7566 - v7562)
   t77 = extract<63:56>(v2048)
   t78 = extract<55:48>(v2048)
   t79 = extract<47:40>(v2048)
   t80 = extract<39:32>(v2048)
   t81 = extract<31:24>(v2048)
   t82 = extract<23:16>(v2048)
   t83 = extract<15:8>(v2048)
   t84 = extract<63:56>(v2050)
   t85 = extract<55:48>(v2050)
   t86 = extract<47:40>(v2050)
   t87 = extract<39:32>(v2050)
   t88 = extract<31:24>(v2050)
   t89 = extract<23:16>(v2050)
   t90 = extract<15:8>(v2050)
   t91 = extract<63:56>(v2054)
   t92 = extract<55:48>(v2054)
   t93 = extract<47:40>(v2054)
   t94 = extract<39:32>(v2054)
   t95 = extract<31:24>(v2054)
   t96 = extract<23:16>(v2054)
   t97 = extract<15:8>(v2054)
   t98 = extract<63:56>(v2058)
   t99 = extract<55:48>(v2058)
  t100 = extract<47:40>(v2058)
  t101 = extract<39:32>(v2058)
  t102 = extract<31:24>(v2058)
  t103 = extract<23:16>(v2058)
  t104 = extract<15:8>(v2058)
  t105 = extract<63:56>(v2056)
  t106 = extract<55:48>(v2056)
  t107 = extract<47:40>(v2056)
  t108 = extract<39:32>(v2056)
  t109 = extract<31:24>(v2056)
  t110 = extract<23:16>(v2056)
  t111 = extract<15:8>(v2056)
  t112 = extract<63:56>(v2051)
  t113 = extract<55:48>(v2051)
  t114 = extract<47:40>(v2051)
  t115 = extract<39:32>(v2051)
  t116 = extract<31:24>(v2051)
  t117 = extract<23:16>(v2051)
  t118 = extract<15:8>(v2051)
  t119 = extract<63:56>(v2053)
  t120 = extract<55:48>(v2053)
  t121 = extract<47:40>(v2053)
  t122 = extract<39:32>(v2053)
  t123 = extract<31:24>(v2053)
  t124 = extract<23:16>(v2053)
  t125 = extract<15:8>(v2053)
  t126 = extract<63:56>(v2055)
  t127 = extract<55:48>(v2055)
  t128 = extract<47:40>(v2055)
  t129 = extract<39:32>(v2055)
  t130 = extract<31:24>(v2055)
  t131 = extract<23:16>(v2055)
  t132 = extract<15:8>(v2055)
  t133 = extract<63:56>(v2057)
  t134 = extract<55:48>(v2057)
  t135 = extract<47:40>(v2057)
  t136 = extract<39:32>(v2057)
  t137 = extract<31:24>(v2057)
  t138 = extract<23:16>(v2057)
  t139 = extract<15:8>(v2057)
  t140 = extract<63:56>(v2403)
  t141 = extract<55:48>(v2403)
  t142 = extract<47:40>(v2403)
  t143 = extract<39:32>(v2403)
  t144 = extract<31:24>(v2403)
  t145 = extract<23:16>(v2403)
  t146 = extract<15:8>(v2403)
  t147 = extract<63:56>(v2059)
  t148 = extract<55:48>(v2059)
  t149 = extract<47:40>(v2059)
  t150 = extract<39:32>(v2059)
  t151 = extract<31:24>(v2059)
  t152 = extract<23:16>(v2059)
  t153 = extract<15:8>(v2059)
  t154 = extract<63:56>(v2049)
  t155 = extract<55:48>(v2049)
  t156 = extract<47:40>(v2049)
  t157 = extract<39:32>(v2049)
  t158 = extract<31:24>(v2049)
  t159 = extract<23:16>(v2049)
  t160 = extract<15:8>(v2049)
  t161 = extract<63:56>(v3436)
  t162 = extract<55:48>(v3436)
  t163 = extract<47:40>(v3436)
  t164 = extract<39:32>(v3436)
  t165 = extract<31:24>(v3436)
  t166 = extract<23:16>(v3436)
  t167 = extract<15:8>(v3436)
  t168 = extract<63:56>(v4239)
  t169 = extract<55:48>(v4239)
  t170 = extract<47:40>(v4239)
  t171 = extract<39:32>(v4239)
  t172 = extract<31:24>(v4239)
  t173 = extract<23:16>(v4239)
  t174 = extract<15:8>(v4239)
  t175 = extract<63:56>(v4252)
  t176 = extract<55:48>(v4252)
  t177 = extract<47:40>(v4252)
  t178 = extract<39:32>(v4252)
  t179 = extract<31:24>(v4252)
  t180 = extract<23:16>(v4252)
  t181 = extract<15:8>(v4252)
  t182 = extract<63:56>(v4265)
  t183 = extract<55:48>(v4265)
  t184 = extract<47:40>(v4265)
  t185 = extract<39:32>(v4265)
  t186 = extract<31:24>(v4265)
  t187 = extract<23:16>(v4265)
  t188 = extract<15:8>(v4265)
  t189 = extract<63:56>(v4278)
  t190 = extract<55:48>(v4278)
  t191 = extract<47:40>(v4278)
  t192 = extract<39:32>(v4278)
  t193 = extract<31:24>(v4278)
  t194 = extract<23:16>(v4278)
  t195 = extract<15:8>(v4278)
  t196 = extract<63:56>(v4304)
  t197 = extract<55:48>(v4304)
  t198 = extract<47:40>(v4304)
  t199 = extract<39:32>(v4304)
  t200 = extract<31:24>(v4304)
  t201 = extract<23:16>(v4304)
  t202 = extract<15:8>(v4304)
  t203 = extract<63:56>(v4317)
  t204 = extract<55:48>(v4317)
  t205 = extract<47:40>(v4317)
  t206 = extract<39:32>(v4317)
  t207 = extract<31:24>(v4317)
  t208 = extract<23:16>(v4317)
  t209 = extract<15:8>(v4317)
  t210 = extract<63:56>(v4330)
  t211 = extract<55:48>(v4330)
  t212 = extract<47:40>(v4330)
  t213 = extract<39:32>(v4330)
  t214 = extract<31:24>(v4330)
  t215 = extract<23:16>(v4330)
  t216 = extract<15:8>(v4330)
  t217 = extract<63:56>(v4345)
  t218 = extract<55:48>(v4345)
  t219 = extract<47:40>(v4345)
  t220 = extract<39:32>(v4345)
  t221 = extract<31:24>(v4345)
  t222 = extract<23:16>(v4345)
  t223 = extract<15:8>(v4345)
  t224 = (v5217 - v5224)
  t225 = extract<63:56>(v4343)
  t226 = extract<55:48>(v4343)
  t227 = extract<47:40>(v4343)
  t228 = extract<39:32>(v4343)
  t229 = extract<31:24>(v4343)
  t230 = extract<23:16>(v4343)
  t231 = extract<15:8>(v4343)
  t232 = extract<63:56>(v5316)
  t233 = extract<55:48>(v5316)
  t234 = extract<47:40>(v5316)
  t235 = extract<39:32>(v5316)
  t236 = extract<31:24>(v5316)
  t237 = extract<23:16>(v5316)
  t238 = extract<15:8>(v5316)
  t239 = extract<63:56>(v5815)
  t240 = extract<55:48>(v5815)
  t241 = extract<47:40>(v5815)
  t242 = extract<39:32>(v5815)
  t243 = extract<31:24>(v5815)
  t244 = extract<23:16>(v5815)
  t245 = extract<15:8>(v5815)
  t246 = extract<63:56>(v6139)
  t247 = extract<55:48>(v6139)
  t248 = extract<47:40>(v6139)
  t249 = extract<39:32>(v6139)
  t250 = extract<31:24>(v6139)
  t251 = extract<23:16>(v6139)
  t252 = extract<15:8>(v6139)
  t253 = extract<63:56>(v6222)
  t254 = extract<55:48>(v6222)
  t255 = extract<47:40>(v6222)
  t256 = extract<39:32>(v6222)
  t257 = extract<31:24>(v6222)
  t258 = extract<23:16>(v6222)
  t259 = extract<15:8>(v6222)
  t260 = extract<31:0>(v6287)
  t261 = (extract<31:0>(v6287) + zext<?>(v6306))
  t262 = (v6312 - (v6296 + zext<?>(v6330)))
  t263 = extract<63:56>(v6436)
  t264 = extract<55:48>(v6436)
  t265 = extract<47:40>(v6436)
  t266 = extract<39:32>(v6436)
  t267 = extract<31:24>(v6436)
  t268 = extract<23:16>(v6436)
  t269 = extract<15:8>(v6436)
  t270 = extract<63:56>(v6531)
  t271 = extract<55:48>(v6531)
  t272 = extract<47:40>(v6531)
  t273 = extract<39:32>(v6531)
  t274 = extract<31:24>(v6531)
  t275 = extract<23:16>(v6531)
  t276 = extract<15:8>(v6531)
  t277 = extract<63:56>(v6684)
  t278 = extract<55:48>(v6684)
  t279 = extract<47:40>(v6684)
  t280 = extract<39:32>(v6684)
  t281 = extract<31:24>(v6684)
  t282 = extract<23:16>(v6684)
  t283 = extract<15:8>(v6684)
  t284 = extract<63:56>(v6703)
  t285 = extract<55:48>(v6703)
  t286 = extract<47:40>(v6703)
  t287 = extract<39:32>(v6703)
  t288 = extract<31:24>(v6703)
  t289 = extract<23:16>(v6703)
  t290 = extract<15:8>(v6703)
  t291 = extract<63:56>(v7327)
  t292 = extract<55:48>(v7327)
  t293 = extract<47:40>(v7327)
  t294 = extract<39:32>(v7327)
  t295 = extract<31:24>(v7327)
  t296 = extract<23:16>(v7327)
  t297 = extract<15:8>(v7327)
  t298 = extract<63:56>(v7335)
  t299 = extract<55:48>(v7335)
  t300 = extract<47:40>(v7335)
  t301 = extract<39:32>(v7335)
  t302 = extract<31:24>(v7335)
  t303 = extract<23:16>(v7335)
  t304 = extract<15:8>(v7335)
  t305 = extract<63:56>(v7365)
  t306 = extract<55:48>(v7365)
  t307 = extract<47:40>(v7365)
  t308 = extract<39:32>(v7365)
  t309 = extract<31:24>(v7365)
  t310 = extract<23:16>(v7365)
  t311 = extract<15:8>(v7365)
  t312 = extract<7:0>(v7513)
  t313 = (0x2 * extract<7:0>(v7513))
  t314 = (0x3 * extract<7:0>(v7513))
  t315 = (0x4 * extract<7:0>(v7513))
  t316 = (0x5 * extract<7:0>(v7513))
  t317 = (0x6 * extract<7:0>(v7513))
  t318 = (0x7 * extract<7:0>(v7513))
  t319 = (0x8 * extract<7:0>(v7513))
  t320 = (0x9 * extract<7:0>(v7513))
  t321 = (0xa * extract<7:0>(v7513))
  t322 = (0xb * extract<7:0>(v7513))
  t323 = (0xc * extract<7:0>(v7513))
  t324 = (0xd * extract<7:0>(v7513))
  t325 = (0xe * extract<7:0>(v7513))
  t326 = (0xf * extract<7:0>(v7513))
  t327 = (0x10 * extract<7:0>(v7513))
  t328 = (0x11 * extract<7:0>(v7513))
  t329 = (0x12 * extract<7:0>(v7513))
  t330 = (0x13 * extract<7:0>(v7513))
  t331 = (0x14 * extract<7:0>(v7513))
  t332 = (0x15 * extract<7:0>(v7513))
  t333 = (0x16 * extract<7:0>(v7513))
  t334 = (0x17 * extract<7:0>(v7513))
  t335 = (0x18 * extract<7:0>(v7513))
  t336 = (0x19 * extract<7:0>(v7513))
  t337 = (0x1a * extract<7:0>(v7513))
  t338 = (0x1b * extract<7:0>(v7513))
  t339 = (0x1c * extract<7:0>(v7513))
  t340 = (0x1d * extract<7:0>(v7513))
  t341 = (0x1e * extract<7:0>(v7513))
  t342 = (0x1f * extract<7:0>(v7513))
  t343 = (0x20 * extract<7:0>(v7513))
  t344 = (0x21 * extract<7:0>(v7513))
  t345 = (0x22 * extract<7:0>(v7513))
  t346 = (0x23 * extract<7:0>(v7513))
  t347 = (0x24 * extract<7:0>(v7513))
  t348 = (0x25 * extract<7:0>(v7513))
  t349 = (0x26 * extract<7:0>(v7513))
  t350 = (0x27 * extract<7:0>(v7513))
  t351 = (0x28 * extract<7:0>(v7513))
  t352 = (0x29 * extract<7:0>(v7513))
  t353 = (0x2a * extract<7:0>(v7513))
  t354 = (0x2b * extract<7:0>(v7513))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14269735f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140875a4a: mov rbp, rsp
    rbp = v2770;

    // 0x140875a54: mov r13, r12
    r13 = v2673;

    // 0x140875a5c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140875a6b: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x140875aa8: mov rdx, rcx
    rdx = v2867;

    // 0x140875ab6: mov r11, rbx
    r11 = v2882;

    // 0x140875abc: mov rax, r11
    rax = v2886;

    // 0x140875ad6: add rdi, rcx
    rdi = v2918;

    // 0x140875b11: mov rdx, r9
    rdx = v2794;

    // 0x140875b1b: mov rcx, r9
    rcx = v3005;

    // 0x140875b22: mov rdi, r9
    rdi = v3005;

    // 0x140875b39: mov r14, rdx
    r14 = v2996;

    // 0x140875b3c: mov r10, rdx
    r10 = v2996;

    // 0x140875b46: mov rcx, r14
    rcx = v3054;

    // 0x140875b4d: mov rdx, r14
    rdx = v3054;

    // 0x140875b70: mov r9, r10
    r9 = v3045;

    // 0x140875b7a: mov rcx, r9
    rcx = v3120;

    // 0x140875b81: mov r14, r9
    r14 = v3120;

    // 0x140875bac: mov r14, r10
    r14 = v3045;

    // 0x140875bb6: mov rcx, r14
    rcx = v3187;

    // 0x140875bbd: mov r15, r14
    r15 = v3187;

    // 0x140875c23: or rax, rsi
    rax = v2962;

    // 0x140875c26: or rax, rcx
    rax = v3346;

    // 0x140875c33: imul rcx, rax
    rcx = v3360;

    // 0x140875c44: mov r14, rax
    r14 = v3368;

    // 0x140875c61: mov r10, qword ptr [r13 + 0xa8]
    r10 = v2315;

    // 0x140875c68: mov r9, r10
    r9 = v3396;

    // 0x140875c6b: mov r8, qword ptr [rbp - 0x88]
    r8 = v2796;

    // 0x140875c88: imul r14, qword ptr [r13 + 0x120]
    r14 = v2057;

    // 0x140875c97: mov rax, qword ptr [rbp - 0x20]
    rax = v2867;

    // 0x140875cdf: sub rsi, r15
    rsi = v3523;

    // 0x140875cef: add r15, rcx
    r15 = v3380;

    // 0x140875cf6: mov r14, rdx
    r14 = v3504;

    // 0x140875cfc: sub r11, r9
    r11 = v3563;

    // 0x140875d0f: add r15, r9
    r15 = v3589;

    // 0x140875d12: mov r9, qword ptr [rbp - 8]
    r9 = v2981;

    // 0x140875d1a: add r15, rcx
    r15 = v3597;

    // 0x140875d4b: mov rdx, rax
    rdx = v3451;

    // 0x140875d52: add r11, rcx
    r11 = v3621;

    // 0x140875d7d: sub rbx, rsi
    rbx = v3722;

    // 0x140875d93: add r11, rsi
    r11 = v3756;

    // 0x140875d9a: add r11, rcx
    r11 = v3764;

    // 0x140875dd2: mov r10, rdx
    r10 = v3666;

    // 0x140875de5: sub rcx, r9
    rcx = v3846;

    // 0x140875df8: add rax, r9
    rax = v3872;

    // 0x140875e08: mov rdx, rcx
    rdx = v3890;

    // 0x140875e15: mov r13, qword ptr [rbp - 0x28]
    r13 = v3045;

    // 0x140875e19: mov r9, r13
    r9 = v3902;

    // 0x140875e23: mov rcx, r9
    rcx = v3913;

    // 0x140875e2a: mov r8, r9
    r8 = v3913;

    // 0x140875e38: add rdx, rsi
    rdx = v3898;

    // 0x140875e53: mov r9, r13
    r9 = v3902;

    // 0x140875e5d: mov rcx, r9
    rcx = v3987;

    // 0x140875e64: mov rax, r9
    rax = v3987;

    // 0x140875e82: mov r9, r13
    r9 = v3902;

    // 0x140875e8c: mov rcx, r9
    rcx = v4045;

    // 0x140875e93: mov r11, r9
    r11 = v4045;

    // 0x140875eeb: mov r11, r13
    r11 = v3902;

    // 0x140875ef5: mov rcx, r11
    rcx = v4165;

    // 0x140875efc: mov rbx, r11
    rbx = v4165;

    // 0x140875f03: shr rbx, cl
    rbx = v4180;

    // 0x140875f1d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x140875f21: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x140875f28: mov rbx, qword ptr [rcx + 8]
    rbx = v2048;

    // 0x140875f2c: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x140875f34: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x140875f3f: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x140875f4d: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x140875f5b: mov rax, qword ptr [rcx + 0xf0]
    rax = v2406;

    // 0x140875f66: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x140875f74: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x140875f82: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x140875f90: mov r9, qword ptr [rcx + 0x158]
    r9 = v2059;

    // 0x140875f97: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x140875faf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2926;

    // 0x140875fd3: mov r8, rax
    r8 = v4383;

    // 0x140875fe4: mov r15, rsi
    r15 = v4377;

    // 0x140875fe7: xor r15, r11
    r15 = v4403;

    // 0x140875fee: mov rcx, r15
    rcx = v4414;

    // 0x140875ff5: mov rdi, r15
    rdi = v4414;

    // 0x140875ffc: shr rdi, cl
    rdi = v4429;

    // 0x140876009: mov rax, rsi
    rax = v4377;

    // 0x14087600c: xor rax, r13
    rax = v4443;

    // 0x140876013: mov rcx, rax
    rcx = v4454;

    // 0x14087601a: mov rdx, rax
    rdx = v4454;

    // 0x140876039: mov r8, r10
    r8 = v3835;

    // 0x14087604d: sub r13, r14
    r13 = v4531;

    // 0x14087607a: mov rdi, rsi
    rdi = v4377;

    // 0x14087607d: xor rdi, rax
    rdi = v4581;

    // 0x140876084: mov rcx, rdi
    rcx = v4592;

    // 0x14087608b: mov r15, rdi
    r15 = v4592;

    // 0x1408760c8: mov r11, rsi
    r11 = v4377;

    // 0x1408760cf: xor r11, rdi
    r11 = v4677;

    // 0x1408760d6: mov rcx, r11
    rcx = v4699;

    // 0x1408760dd: mov r15, r11
    r15 = v4699;

    // 0x1408760ee: mov rdi, r10
    rdi = v3835;

    // 0x140876117: mov r8, rcx
    r8 = v4792;

    // 0x140876128: mov r11, rsi
    r11 = v4377;

    // 0x14087612b: xor r11, rdi
    r11 = v4798;

    // 0x140876132: mov rcx, r11
    rcx = v4809;

    // 0x140876139: mov rsi, r11
    rsi = v4809;

    // 0x140876143: mov rcx, r8
    rcx = v4794;

    // 0x14087615d: add r13, r14
    r13 = v4505;

    // 0x140876160: mov rax, rsi
    rax = v4869;

    // 0x140876163: sub rax, r13
    rax = v4895;

    // 0x140876177: add r8, r13
    r8 = v4887;

    // 0x140876184: mov rax, r9
    rax = v4343;

    // 0x140876187: xor rax, rdi
    rax = t1;

    // 0x14087618a: imul rax, rdi
    rax = t2;

    // 0x14087618e: mov rcx, rax
    rcx = v4938;

    // 0x140876191: shr rcx, 0x3c
    rcx = t3;

    // 0x140876195: mov rsi, rax
    rsi = v4938;

    // 0x140876198: shr rsi, 0x20
    rsi = t4;

    // 0x14087619c: shr rsi, cl
    rsi = t5;

    // 0x14087619f: xor rsi, rax
    rsi = t6;

    // 0x1408761ac: mov r13, r9
    r13 = v4343;

    // 0x1408761af: xor r13, r11
    r13 = t7;

    // 0x1408761b2: imul r13, r11
    r13 = t8;

    // 0x1408761b6: mov rcx, r13
    rcx = v4985;

    // 0x1408761b9: shr rcx, 0x3c
    rcx = t9;

    // 0x1408761bd: mov rdx, r13
    rdx = v4985;

    // 0x1408761c0: shr rdx, 0x20
    rdx = t10;

    // 0x1408761c4: shr rdx, cl
    rdx = t11;

    // 0x1408761c7: imul rsi, rdi
    rsi = t12;

    // 0x1408761cb: xor rdx, r13
    rdx = t13;

    // 0x1408761ce: imul rdx, r11
    rdx = t14;

    // 0x1408761d2: xor rsi, rdx
    rsi = t15;

    // 0x1408761df: mov r11, r9
    r11 = v4343;

    // 0x1408761e2: xor r11, rdi
    r11 = t16;

    // 0x1408761e5: imul r11, rdi
    r11 = t17;

    // 0x1408761e9: mov rcx, r11
    rcx = v5047;

    // 0x1408761ec: shr rcx, 0x3c
    rcx = t18;

    // 0x1408761f0: mov r13, r11
    r13 = v5047;

    // 0x1408761f3: shr r13, 0x20
    r13 = t19;

    // 0x1408761f7: shr r13, cl
    r13 = t20;

    // 0x140876204: xor rcx, rsi
    rcx = t21;

    // 0x140876207: xor r13, r11
    r13 = t22;

    // 0x14087620a: imul r13, rdi
    r13 = t23;

    // 0x14087620e: xor r13, rdx
    r13 = t24;

    // 0x14087621b: xor rdi, r13
    rdi = t25;

    // 0x140876221: mov r15, qword ptr [rbp - 0x18]
    r15 = v3561;

    // 0x140876232: sub rsi, r8
    rsi = v5123;

    // 0x140876241: or rdi, rcx
    rdi = t26;

    // 0x140876244: sete dil
    rdi = t27;

    // 0x140876248: and dil, r15b
    rdi = t28;

    // 0x140876255: mov rax, r9
    rax = v4343;

    // 0x140876258: xor rax, r11
    rax = t29;

    // 0x14087625b: imul rax, r11
    rax = t30;

    // 0x14087625f: mov rcx, rax
    rcx = v5177;

    // 0x140876262: shr rcx, 0x3c
    rcx = t31;

    // 0x140876266: mov r13, rax
    r13 = v5177;

    // 0x140876269: shr r13, 0x20
    r13 = t32;

    // 0x14087626d: shr r13, cl
    r13 = t33;

    // 0x140876270: xor r13, rax
    r13 = t34;

    // 0x140876273: imul r13, r11
    r13 = t35;

    // 0x140876277: xor r13, rdx
    r13 = t36;

    // 0x140876289: sete cl
    rcx = t37;

    // 0x14087628c: mov r15, rcx
    r15 = v5241;

    // 0x140876299: mov r13, r9
    r13 = v4343;

    // 0x1408762a3: xor r13, rax
    r13 = t38;

    // 0x1408762a6: imul r13, rax
    r13 = t39;

    // 0x1408762aa: mov rcx, r13
    rcx = v5267;

    // 0x1408762ad: shr rcx, 0x3c
    rcx = t40;

    // 0x1408762b1: mov r11, r13
    r11 = v5267;

    // 0x1408762b4: shr r11, 0x20
    r11 = t41;

    // 0x1408762b8: shr r11, cl
    r11 = t42;

    // 0x1408762c2: xor r11, r13
    r11 = t43;

    // 0x1408762c5: imul r11, rax
    r11 = t44;

    // 0x1408762c9: xor r11, rdx
    r11 = t45;

    // 0x1408762d3: mov rcx, r11
    rcx = v5316;

    // 0x1408762d6: sub rcx, r8
    rcx = v5334;

    // 0x1408762d9: sub rcx, rsi
    rcx = v5336;

    // 0x1408762e6: add rax, rcx
    rax = t46;

    // 0x1408762f3: mov r14, qword ptr [rbp - 0x28]
    r14 = v3045;

    // 0x1408762fe: mov rcx, r14
    rcx = v5373;

    // 0x140876305: mov rdi, r14
    rdi = v5373;

    // 0x14087631e: mov r10, r15
    r10 = v5298;

    // 0x140876329: add rcx, r8
    rcx = v4919;

    // 0x14087632c: sub rdi, r8
    rdi = v5413;

    // 0x14087632f: sub rdi, rsi
    rdi = v5447;

    // 0x140876332: sub rdi, rax
    rdi = v5455;

    // 0x140876335: mov rax, qword ptr [rbp - 8]
    rax = v2981;

    // 0x140876349: sub rax, rcx
    rax = v5482;

    // 0x140876350: mov rsi, rdx
    rsi = v5480;

    // 0x140876357: sub rdi, rax
    rdi = v5463;

    // 0x140876367: add rcx, qword ptr [rbp - 0x78]
    rcx = v4224;

    // 0x14087636b: add rcx, rax
    rcx = v5527;

    // 0x14087637b: mov rdi, rax
    rdi = v5545;

    // 0x140876386: mov rax, qword ptr [rbp - 0x50]
    rax = v4362;

    // 0x140876390: mov r15, qword ptr [rbp - 0x60]
    r15 = v3297;

    // 0x140876398: add rdi, rdx
    rdi = v5553;

    // 0x14087639f: sub rbx, rax
    rbx = v4237;

    // 0x1408763a2: mov rcx, rbx
    rcx = v5606;

    // 0x1408763aa: add rax, rcx
    rax = v5616;

    // 0x1408763ad: sub r9, rax
    r9 = v4343;

    // 0x1408763b0: mov r14, qword ptr [rbp - 0x40]
    r14 = v4513;

    // 0x1408763b8: add rcx, r9
    rcx = v5638;

    // 0x1408763bb: sub rbx, rcx
    rbx = v5606;

    // 0x1408763be: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4377;

    // 0x1408763c2: sub rcx, rax
    rcx = v5658;

    // 0x1408763c5: add rax, r9
    rax = v5638;

    // 0x1408763c8: sub rcx, r9
    rcx = v5660;

    // 0x1408763cb: mov r8, qword ptr [rbp - 0x20]
    r8 = v4840;

    // 0x1408763cf: mov rdx, r8
    rdx = v5684;

    // 0x1408763d6: add rax, rdx
    rax = v5688;

    // 0x1408763d9: sub rcx, rdx
    rcx = v5676;

    // 0x1408763dc: sub rbx, rdx
    rbx = v5650;

    // 0x1408763e4: add rax, rcx
    rax = v5716;

    // 0x1408763e7: sub rbx, rcx
    rbx = v5708;

    // 0x1408763ea: or r15, rsi
    r15 = v5496;

    // 0x1408763ed: mov rcx, r15
    rcx = v5736;

    // 0x1408763f0: or rcx, r10
    rcx = v5424;

    // 0x1408763f7: mov r11, rcx
    r11 = v5745;

    // 0x1408763fe: add rbx, rax
    rbx = v5720;

    // 0x140876401: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4291;

    // 0x140876405: mov rcx, rsi
    rcx = v5777;

    // 0x140876416: mov rax, rcx
    rax = v5781;

    // 0x14087641c: mov rdi, rax
    rdi = v5792;

    // 0x140876426: mov rax, qword ptr [rbp - 0x38]
    rax = v4239;

    // 0x14087642a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4330;

    // 0x140876431: sub rax, r9
    rax = t47;

    // 0x140876438: or r8, r14
    r8 = v5636;

    // 0x14087643b: mov rcx, r8
    rcx = v5834;

    // 0x14087645c: add rax, rdi
    rax = v5797;

    // 0x14087646c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3946;

    // 0x140876473: mov r10, qword ptr [rbp - 0x90]
    r10 = v3776;

    // 0x140876488: lea rdi, [rax + r10]
    rdi = v5896;

    // 0x14087648f: add r10, r10
    r10 = v5900;

    // 0x140876492: mov r14, rdi
    r14 = v5898;

    // 0x140876495: sub rdi, r10
    rdi = v5898;

    // 0x140876498: mov r10, rax
    r10 = v5863;

    // 0x1408764af: mov r13, rax
    r13 = v5863;

    // 0x1408764d4: mov r12, qword ptr [rbp - 0x58]
    r12 = v2792;

    // 0x1408764d8: mov rax, qword ptr [rbp - 8]
    rax = v5587;

    // 0x1408764f8: mov rax, rdx
    rax = v6076;

    // 0x1408764fb: sub rax, r9
    rax = t48;

    // 0x1408764fe: lea rdi, [rcx + r9]
    rdi = v5813;

    // 0x140876502: sub rax, rcx
    rax = v6085;

    // 0x140876505: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5815;

    // 0x140876509: sub rsi, rcx
    rsi = v6103;

    // 0x14087650c: mov r13, qword ptr [rbp - 0x10]
    r13 = v5133;

    // 0x140876514: add rdi, rax
    rdi = v6093;

    // 0x140876517: sub rsi, rax
    rsi = v6105;

    // 0x14087651e: add rsi, rdi
    rsi = v6119;

    // 0x140876526: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4568;

    // 0x140876534: mov rax, qword ptr [rbp - 0x80]
    rax = v2837;

    // 0x140876538: or rax, r13
    rax = v6167;

    // 0x14087653b: mov r11, qword ptr [rbp - 0x18]
    r11 = v5298;

    // 0x14087653f: or rax, r11
    rax = v6169;

    // 0x140876542: or rax, r15
    rax = v6178;

    // 0x14087654c: or rax, rsi
    rax = v6192;

    // 0x140876559: imul rcx, rax
    rcx = v6206;

    // 0x14087656a: imul rdi, qword ptr [rbp - 0xd0]
    rdi = v4265;

    // 0x14087657a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4362;

    // 0x14087657e: mov rcx, rbx
    rcx = v6237;

    // 0x140876581: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4252;

    // 0x140876588: or rcx, rsi
    rcx = v6241;

    // 0x14087658b: lea rdi, [rbx + rsi]
    rdi = v6241;

    // 0x14087658f: mov r9, rdi
    r9 = v6250;

    // 0x14087659f: mov r10, rbx
    r10 = v6237;

    // 0x1408765a5: and r9, rcx
    r9 = t49;

    // 0x1408765ac: shr rsi, 0x28
    rsi = t50;

    // 0x1408765b3: or r14d, esi
    r14 = t51;

    // 0x1408765b9: adc ebx, esi
    rbx = t52;

    // 0x1408765c1: sbb ebx, r14d
    rbx = t53;

    // 0x1408765c4: shl rbx, 0x28
    rbx = t54;

    // 0x1408765c8: or rbx, rdi
    rbx = v6345;

    // 0x1408765d5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4278;

    // 0x1408765dc: imul rcx, rdi
    rcx = t55;

    // 0x1408765e0: sub rdi, rbx
    rdi = t56;

    // 0x1408765e3: or r8, r13
    r8 = v6113;

    // 0x1408765ea: sub rcx, rbx
    rcx = t57;

    // 0x1408765ed: lea r9, [r8 + rbx]
    r9 = v6352;

    // 0x1408765f1: sub rcx, r8
    rcx = v6386;

    // 0x1408765f4: sub rdi, r8
    rdi = v6367;

    // 0x1408765fb: add r9, rcx
    r9 = v6394;

    // 0x1408765fe: sub rdi, rcx
    rdi = v6404;

    // 0x140876605: add rdi, r9
    rdi = v6416;

    // 0x140876610: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3474;

    // 0x140876617: or rcx, qword ptr [rbp - 0x118]
    rcx = v6455;

    // 0x14087661e: or rcx, r11
    rcx = v6457;

    // 0x140876621: or rcx, r15
    rcx = v6464;

    // 0x140876624: mov rsi, rcx
    rsi = v6471;

    // 0x140876627: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4291;

    // 0x14087662b: mov rcx, rdi
    rcx = v6480;

    // 0x140876631: imul rcx, rsi
    rcx = v6484;

    // 0x14087664a: imul rcx, rax
    rcx = v6515;

    // 0x14087665b: imul rax, qword ptr [rbp - 0xf0]
    rax = v4304;

    // 0x14087667b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4317;

    // 0x140876682: sub rax, rdx
    rax = t58;

    // 0x140876685: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4513;

    // 0x14087668d: sub rcx, rdx
    rcx = t58;

    // 0x140876690: sub rcx, rax
    rcx = v6570;

    // 0x140876693: mov r14, qword ptr [rbp - 0x20]
    r14 = v4840;

    // 0x14087669b: add rcx, rax
    rcx = v6566;

    // 0x1408766a8: imul rax, rdx
    rax = t59;

    // 0x1408766ac: add rdx, rcx
    rdx = v6554;

    // 0x1408766af: sub rax, rcx
    rax = v6602;

    // 0x1408766b5: mov rsi, rcx
    rsi = v6622;

    // 0x1408766bc: add rdx, rsi
    rdx = v6606;

    // 0x1408766bf: sub rax, rsi
    rax = v6614;

    // 0x1408766c2: sub rcx, rsi
    rcx = v6622;

    // 0x1408766c9: add rdx, rax
    rdx = v6636;

    // 0x1408766cc: sub rcx, rax
    rcx = v6652;

    // 0x1408766d3: add rcx, rdx
    rcx = v6664;

    // 0x1408766de: mov rax, qword ptr [rbp - 0x120]
    rax = v3436;

    // 0x1408766ed: mov r9, qword ptr [rbp - 0x98]
    r9 = v4343;

    // 0x1408766f4: mov rdx, r9
    rdx = v6716;

    // 0x1408766f7: mov r8, rdi
    r8 = v6480;

    // 0x1408766fa: sub rdx, rdi
    rdx = v6718;

    // 0x140876707: imul rcx, r9
    rcx = t60;

    // 0x14087670b: sub rcx, rdi
    rcx = v6732;

    // 0x140876718: mov r10, qword ptr [rbp - 0x70]
    r10 = v4383;

    // 0x14087672a: add r11, rsi
    r11 = v6752;

    // 0x14087672d: mov rdi, rbx
    rdi = v6564;

    // 0x140876738: add r8, rdi
    r8 = v6768;

    // 0x14087673b: sub rcx, rdi
    rcx = v6736;

    // 0x14087673e: sub rdx, rdi
    rdx = v6722;

    // 0x140876745: add r8, rcx
    r8 = v6796;

    // 0x140876748: sub rdx, rcx
    rdx = v6788;

    // 0x14087674b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2837;

    // 0x140876755: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4345;

    // 0x14087675c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4377;

    // 0x140876760: sub rdi, rbx
    rdi = v6825;

    // 0x14087676c: mov r13, r14
    r13 = v6586;

    // 0x140876773: sub r9, rbx
    r9 = v6716;

    // 0x140876776: mov r14, rbx
    r14 = v6827;

    // 0x140876779: sub r9, rcx
    r9 = v6859;

    // 0x14087677c: mov r15, qword ptr [rbp - 0x10]
    r15 = v5133;

    // 0x140876784: sub rdi, rcx
    rdi = v6829;

    // 0x140876787: sub rdi, r9
    rdi = v6883;

    // 0x14087678a: mov rbx, r9
    rbx = v6879;

    // 0x14087678d: mov rax, qword ptr [rbp - 0x30]
    rax = v5745;

    // 0x140876795: mov r9, rdi
    r9 = v6903;

    // 0x140876798: or rax, r15
    rax = v6877;

    // 0x14087679f: add rdx, r8
    rdx = v6800;

    // 0x1408767ae: add rax, rbx
    rax = v6899;

    // 0x1408767b1: add r9, rax
    r9 = v6941;

    // 0x1408767bc: mov r9, qword ptr [rbp - 0x110]
    r9 = v4110;

    // 0x1408767c3: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4869;

    // 0x1408767de: lea rcx, [r9 + rax]
    rcx = v6968;

    // 0x1408767e2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5316;

    // 0x1408767e9: sub rdx, rcx
    rdx = t61;

    // 0x1408767f6: add rdi, rdx
    rdi = t62;

    // 0x1408767f9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5298;

    // 0x140876801: add rcx, rdi
    rcx = v6994;

    // 0x140876815: add r9, rax
    r9 = v7040;

    // 0x140876818: add r9, rdi
    r9 = v7048;

    // 0x140876828: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5480;

    // 0x140876830: add rax, r8
    rax = v7066;

    // 0x140876849: sub rsi, r11
    rsi = v6748;

    // 0x140876856: add rcx, rsi
    rcx = v7113;

    // 0x14087685d: sub rsi, rcx
    rsi = v7105;

    // 0x14087686a: add rdi, rsi
    rdi = v7135;

    // 0x140876871: sub rsi, rdi
    rsi = v7127;

    // 0x14087687e: add r8, rsi
    r8 = v7157;

    // 0x140876885: sub rsi, r8
    rsi = v7149;

    // 0x140876892: add r9, rsi
    r9 = v7179;

    // 0x140876899: sub rsi, r9
    rsi = v7171;

    // 0x1408768a6: add r10, rsi
    r10 = v7201;

    // 0x1408768ae: add rax, qword ptr [rbp - 0x88]
    rax = v2796;

    // 0x1408768b5: add rax, r11
    rax = v7215;

    // 0x1408768b8: add rax, rcx
    rax = v7223;

    // 0x1408768bb: add rax, rdi
    rax = v7231;

    // 0x1408768be: add rax, r8
    rax = v7239;

    // 0x1408768c1: add rax, r9
    rax = v7247;

    // 0x1408768c4: add rax, r10
    rax = v7255;

    // 0x1408768df: pop rbp
    rbp = v2057;

    // 0x14045f504: mov rsp, r12
    rsp = v6019;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5769;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6139;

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
    rsi = v6222;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6436;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6496;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6531;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6684;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6703;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6920;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6949;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7321;

    // 0x14014ff7b: mov rax, rcx
    rax = v7315;

    // 0x14014ff88: mov r10, rsi
    r10 = v7449;

    // 0x14014ff8b: imul r10, r8
    r10 = t63;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7457;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t64;

    // 0x14014ff96: mov rcx, r10
    rcx = v7457;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t65;

    // 0x14014ff9d: shr rbx, cl
    rbx = t66;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7371;

    // 0x14014ffa3: xor rbx, r10
    rbx = t67;

    // 0x14014ffa6: imul rbx, r8
    rbx = t68;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t69;

    // 0x14014ffb1: or rax, r9
    rax = v7345;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t70;

    // 0x14014ffc9: neg rcx
    rcx = t71;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t72;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t73;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t74;

    // 0x14014fff8: imul rdx, rbx
    rdx = t75;

    // 0x140150003: sub r9, rdx
    r9 = t76;

    // 0x140150006: mov rdx, rax
    rdx = v7513;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t77;
    *(uint8_t*)0x7fff001fee4e = t78;
    *(uint8_t*)0x7fff001fee4d = t79;
    *(uint8_t*)0x7fff001fee4c = t80;
    *(uint8_t*)0x7fff001fee4b = t81;
    *(uint8_t*)0x7fff001fee4a = t82;
    *(uint8_t*)0x7fff001fee49 = t83;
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
    *(uint8_t*)0x7fff001fee77 = t84;
    *(uint8_t*)0x7fff001fee76 = t85;
    *(uint8_t*)0x7fff001fee75 = t86;
    *(uint8_t*)0x7fff001fee74 = t87;
    *(uint8_t*)0x7fff001fee73 = t88;
    *(uint8_t*)0x7fff001fee72 = t89;
    *(uint8_t*)0x7fff001fee71 = t90;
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
    *(uint8_t*)0x7fff001fee97 = t91;
    *(uint8_t*)0x7fff001fee96 = t92;
    *(uint8_t*)0x7fff001fee95 = t93;
    *(uint8_t*)0x7fff001fee94 = t94;
    *(uint8_t*)0x7fff001fee93 = t95;
    *(uint8_t*)0x7fff001fee92 = t96;
    *(uint8_t*)0x7fff001fee91 = t97;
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
    *(uint8_t*)0x7fff001feecf = t98;
    *(uint8_t*)0x7fff001feece = t99;
    *(uint8_t*)0x7fff001feecd = t100;
    *(uint8_t*)0x7fff001feecc = t101;
    *(uint8_t*)0x7fff001feecb = t102;
    *(uint8_t*)0x7fff001feeca = t103;
    *(uint8_t*)0x7fff001feec9 = t104;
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
    *(uint8_t*)0x7fff001fee27 = t105;
    *(uint8_t*)0x7fff001fee26 = t106;
    *(uint8_t*)0x7fff001fee25 = t107;
    *(uint8_t*)0x7fff001fee24 = t108;
    *(uint8_t*)0x7fff001fee23 = t109;
    *(uint8_t*)0x7fff001fee22 = t110;
    *(uint8_t*)0x7fff001fee21 = t111;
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
    *(uint8_t*)0x7fff001fef2f = t112;
    *(uint8_t*)0x7fff001fef2e = t113;
    *(uint8_t*)0x7fff001fef2d = t114;
    *(uint8_t*)0x7fff001fef2c = t115;
    *(uint8_t*)0x7fff001fef2b = t116;
    *(uint8_t*)0x7fff001fef2a = t117;
    *(uint8_t*)0x7fff001fef29 = t118;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t119;
    *(uint8_t*)0x7fff001fef3e = t120;
    *(uint8_t*)0x7fff001fef3d = t121;
    *(uint8_t*)0x7fff001fef3c = t122;
    *(uint8_t*)0x7fff001fef3b = t123;
    *(uint8_t*)0x7fff001fef3a = t124;
    *(uint8_t*)0x7fff001fef39 = t125;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t126;
    *(uint8_t*)0x7fff001fef46 = t127;
    *(uint8_t*)0x7fff001fef45 = t128;
    *(uint8_t*)0x7fff001fef44 = t129;
    *(uint8_t*)0x7fff001fef43 = t130;
    *(uint8_t*)0x7fff001fef42 = t131;
    *(uint8_t*)0x7fff001fef41 = t132;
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
    *(uint8_t*)0x7fff001fef67 = t133;
    *(uint8_t*)0x7fff001fef66 = t134;
    *(uint8_t*)0x7fff001fef65 = t135;
    *(uint8_t*)0x7fff001fef64 = t136;
    *(uint8_t*)0x7fff001fef63 = t137;
    *(uint8_t*)0x7fff001fef62 = t138;
    *(uint8_t*)0x7fff001fef61 = t139;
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
    *(uint8_t*)0x7fff001fef97 = t140;
    *(uint8_t*)0x7fff001fef96 = t141;
    *(uint8_t*)0x7fff001fef95 = t142;
    *(uint8_t*)0x7fff001fef94 = t143;
    *(uint8_t*)0x7fff001fef93 = t144;
    *(uint8_t*)0x7fff001fef92 = t145;
    *(uint8_t*)0x7fff001fef91 = t146;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t147;
    *(uint8_t*)0x7fff001fef9e = t148;
    *(uint8_t*)0x7fff001fef9d = t149;
    *(uint8_t*)0x7fff001fef9c = t150;
    *(uint8_t*)0x7fff001fef9b = t151;
    *(uint8_t*)0x7fff001fef9a = t152;
    *(uint8_t*)0x7fff001fef99 = t153;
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
    *(uint8_t*)0x7fff001fefb7 = t154;
    *(uint8_t*)0x7fff001fefb6 = t155;
    *(uint8_t*)0x7fff001fefb5 = t156;
    *(uint8_t*)0x7fff001fefb4 = t157;
    *(uint8_t*)0x7fff001fefb3 = t158;
    *(uint8_t*)0x7fff001fefb2 = t159;
    *(uint8_t*)0x7fff001fefb1 = t160;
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

    // 0x1403d8740: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142697370: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142697381: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140875a49: push rbp
    *(uint8_t*)0x7fff001fee37 = t133;
    *(uint8_t*)0x7fff001fee36 = t134;
    *(uint8_t*)0x7fff001fee35 = t135;
    *(uint8_t*)0x7fff001fee34 = t136;
    *(uint8_t*)0x7fff001fee33 = t137;
    *(uint8_t*)0x7fff001fee32 = t138;
    *(uint8_t*)0x7fff001fee31 = t139;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140875a64: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x140875a8c: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf629807bae4d4559;

    // 0x140875a92: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2837;

    // 0x140875aa2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf629807bae4d455a;

    // 0x140875aab: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x140875ad9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x140875ae9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x69cc0128f3dcc759;

    // 0x140875afc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x69cc0128f3dcc75a;

    // 0x140875b03: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2981;

    // 0x140875b6c: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3045;

    // 0x140875bce: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3094;

    // 0x140875c0a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3297;

    // 0x140875c12: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3315;

    // 0x140875c1c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3328;

    // 0x140875c90: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t161;
    *(uint8_t*)0x7fff001fed16 = t162;
    *(uint8_t*)0x7fff001fed15 = t163;
    *(uint8_t*)0x7fff001fed14 = t164;
    *(uint8_t*)0x7fff001fed13 = t165;
    *(uint8_t*)0x7fff001fed12 = t166;
    *(uint8_t*)0x7fff001fed11 = t167;
    *(uint64_t*)0x7fff001fed10 = v3436;

    // 0x140875cac: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xdc1436518a2a182d;

    // 0x140875cb3: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3474;

    // 0x140875cc6: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xdc1436518a2a182e;

    // 0x140875d3a: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x140875d76: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3561;

    // 0x140875d9d: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x33;
    *(uint8_t*)0x7fff001feda6 = 0x52;
    *(uint8_t*)0x7fff001feda5 = 0xcf;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x48;
    *(uint8_t*)0x7fff001feda2 = 0x8b;
    *(uint8_t*)0x7fff001feda1 = 0xac;
    *(uint64_t*)0x7fff001feda0 = v3776;

    // 0x140875e3b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v3946;

    // 0x140875ec4: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xf3;
    *(uint8_t*)0x7fff001fed26 = 0xbf;
    *(uint8_t*)0x7fff001fed25 = 0xe1;
    *(uint8_t*)0x7fff001fed24 = 0xcc;
    *(uint8_t*)0x7fff001fed23 = 0xdd;
    *(uint8_t*)0x7fff001fed22 = 0xe0;
    *(uint8_t*)0x7fff001fed21 = 0x14;
    *(uint64_t*)0x7fff001fed20 = v4110;

    // 0x140875f1a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x66a8aec62b86c35b;

    // 0x140875f24: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xd0;
    *(uint8_t*)0x7fff001fedbe = 0xb2;
    *(uint8_t*)0x7fff001fedbd = 0x7a;
    *(uint8_t*)0x7fff001fedbc = 0x93;
    *(uint8_t*)0x7fff001fedbb = 0x79;
    *(uint8_t*)0x7fff001fedba = 0x4f;
    *(uint8_t*)0x7fff001fedb9 = 0xf7;
    *(uint64_t*)0x7fff001fedb8 = v4224;

    // 0x140875f30: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t168;
    *(uint8_t*)0x7fff001fedfe = t169;
    *(uint8_t*)0x7fff001fedfd = t170;
    *(uint8_t*)0x7fff001fedfc = t171;
    *(uint8_t*)0x7fff001fedfb = t172;
    *(uint8_t*)0x7fff001fedfa = t173;
    *(uint8_t*)0x7fff001fedf9 = t174;
    *(uint64_t*)0x7fff001fedf8 = v4239;

    // 0x140875f38: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t175;
    *(uint8_t*)0x7fff001fed5e = t176;
    *(uint8_t*)0x7fff001fed5d = t177;
    *(uint8_t*)0x7fff001fed5c = t178;
    *(uint8_t*)0x7fff001fed5b = t179;
    *(uint8_t*)0x7fff001fed5a = t180;
    *(uint8_t*)0x7fff001fed59 = t181;
    *(uint64_t*)0x7fff001fed58 = v4252;

    // 0x140875f46: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t182;
    *(uint8_t*)0x7fff001fed66 = t183;
    *(uint8_t*)0x7fff001fed65 = t184;
    *(uint8_t*)0x7fff001fed64 = t185;
    *(uint8_t*)0x7fff001fed63 = t186;
    *(uint8_t*)0x7fff001fed62 = t187;
    *(uint8_t*)0x7fff001fed61 = t188;
    *(uint64_t*)0x7fff001fed60 = v4265;

    // 0x140875f54: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t189;
    *(uint8_t*)0x7fff001fed56 = t190;
    *(uint8_t*)0x7fff001fed55 = t191;
    *(uint8_t*)0x7fff001fed54 = t192;
    *(uint8_t*)0x7fff001fed53 = t193;
    *(uint8_t*)0x7fff001fed52 = t194;
    *(uint8_t*)0x7fff001fed51 = t195;
    *(uint64_t*)0x7fff001fed50 = v4278;

    // 0x140875f62: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4291;

    // 0x140875f6d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t196;
    *(uint8_t*)0x7fff001fed46 = t197;
    *(uint8_t*)0x7fff001fed45 = t198;
    *(uint8_t*)0x7fff001fed44 = t199;
    *(uint8_t*)0x7fff001fed43 = t200;
    *(uint8_t*)0x7fff001fed42 = t201;
    *(uint8_t*)0x7fff001fed41 = t202;
    *(uint64_t*)0x7fff001fed40 = v4304;

    // 0x140875f7b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t203;
    *(uint8_t*)0x7fff001fed3e = t204;
    *(uint8_t*)0x7fff001fed3d = t205;
    *(uint8_t*)0x7fff001fed3c = t206;
    *(uint8_t*)0x7fff001fed3b = t207;
    *(uint8_t*)0x7fff001fed3a = t208;
    *(uint8_t*)0x7fff001fed39 = t209;
    *(uint64_t*)0x7fff001fed38 = v4317;

    // 0x140875f89: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t210;
    *(uint8_t*)0x7fff001fed86 = t211;
    *(uint8_t*)0x7fff001fed85 = t212;
    *(uint8_t*)0x7fff001fed84 = t213;
    *(uint8_t*)0x7fff001fed83 = t214;
    *(uint8_t*)0x7fff001fed82 = t215;
    *(uint8_t*)0x7fff001fed81 = t216;
    *(uint64_t*)0x7fff001fed80 = v4330;

    // 0x140875f9e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t217;
    *(uint8_t*)0x7fff001fed36 = t218;
    *(uint8_t*)0x7fff001fed35 = t219;
    *(uint8_t*)0x7fff001fed34 = t220;
    *(uint8_t*)0x7fff001fed33 = t221;
    *(uint8_t*)0x7fff001fed32 = t222;
    *(uint8_t*)0x7fff001fed31 = t223;
    *(uint64_t*)0x7fff001fed30 = v4345;

    // 0x140875fb7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4362;

    // 0x140875fd6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4383;

    // 0x14087603f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4513;

    // 0x140876069: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4568;

    // 0x1408760b1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4655;

    // 0x1408760cb: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4377;

    // 0x140876106: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbb73e6ecb0b7fee5;

    // 0x14087610d: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4779;

    // 0x140876148: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4840;

    // 0x140876156: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x3f;
    *(uint8_t*)0x7fff001fed4e = 0x62;
    *(uint8_t*)0x7fff001fed4d = 0x2e;
    *(uint8_t*)0x7fff001fed4c = 0x36;
    *(uint8_t*)0x7fff001fed4b = 0xfb;
    *(uint8_t*)0x7fff001fed4a = 0xc9;
    *(uint8_t*)0x7fff001fed49 = 0x6c;
    *(uint64_t*)0x7fff001fed48 = v4869;

    // 0x140876239: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5133;

    // 0x140876286: cmp r13, rax
    *(bytes<0>*)<sym> = t224;

    // 0x14087629c: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t225;
    *(uint8_t*)0x7fff001fed9e = t226;
    *(uint8_t*)0x7fff001fed9d = t227;
    *(uint8_t*)0x7fff001fed9c = t228;
    *(uint8_t*)0x7fff001fed9b = t229;
    *(uint8_t*)0x7fff001fed9a = t230;
    *(uint8_t*)0x7fff001fed99 = t231;
    *(uint64_t*)0x7fff001fed98 = v4343;

    // 0x1408762cc: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t232;
    *(uint8_t*)0x7fff001fed96 = t233;
    *(uint8_t*)0x7fff001fed95 = t234;
    *(uint8_t*)0x7fff001fed94 = t235;
    *(uint8_t*)0x7fff001fed93 = t236;
    *(uint8_t*)0x7fff001fed92 = t237;
    *(uint8_t*)0x7fff001fed91 = t238;
    *(uint64_t*)0x7fff001fed90 = v5316;

    // 0x140876321: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5298;

    // 0x140876353: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5480;

    // 0x14087639b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0xe6;
    *(uint8_t*)0x7fff001fee2e = 0xc4;
    *(uint8_t*)0x7fff001fee2d = 0x30;
    *(uint8_t*)0x7fff001fee2c = 0xc;
    *(uint8_t*)0x7fff001fee2b = 0x39;
    *(uint8_t*)0x7fff001fee2a = 0xca;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint64_t*)0x7fff001fee28 = v5587;

    // 0x1408763fa: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5745;

    // 0x140876434: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t239;
    *(uint8_t*)0x7fff001fedfe = t240;
    *(uint8_t*)0x7fff001fedfd = t241;
    *(uint8_t*)0x7fff001fedfc = t242;
    *(uint8_t*)0x7fff001fedfb = t243;
    *(uint8_t*)0x7fff001fedfa = t244;
    *(uint8_t*)0x7fff001fedf9 = t245;
    *(uint64_t*)0x7fff001fedf8 = v5815;

    // 0x14087647a: mov qword ptr [rdi + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5881;

    // 0x1408764c7: cmp rdi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408764d1: cmp r14, r13
    *(bytes<0>*)<sym> = v5959;

    // 0x1408764dc: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xe6;
    *(uint8_t*)0x7fff001fee46 = 0xc4;
    *(uint8_t*)0x7fff001fee45 = 0x30;
    *(uint8_t*)0x7fff001fee44 = 0xc;
    *(uint8_t*)0x7fff001fee43 = 0x39;
    *(uint8_t*)0x7fff001fee42 = 0xca;
    *(uint8_t*)0x7fff001fee41 = 0xf0;
    *(uint64_t*)0x7fff001fee40 = v6021;

    // 0x1408764e0: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5769;

    // 0x140876521: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t246;
    *(uint8_t*)0x7fff001fee76 = t247;
    *(uint8_t*)0x7fff001fee75 = t248;
    *(uint8_t*)0x7fff001fee74 = t249;
    *(uint8_t*)0x7fff001fee73 = t250;
    *(uint8_t*)0x7fff001fee72 = t251;
    *(uint8_t*)0x7fff001fee71 = t252;
    *(uint64_t*)0x7fff001fee70 = v6139;

    // 0x140876572: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t253;
    *(uint8_t*)0x7fff001feece = t254;
    *(uint8_t*)0x7fff001feecd = t255;
    *(uint8_t*)0x7fff001feecc = t256;
    *(uint8_t*)0x7fff001feecb = t257;
    *(uint8_t*)0x7fff001feeca = t258;
    *(uint8_t*)0x7fff001feec9 = t259;
    *(uint64_t*)0x7fff001feec8 = v6222;

    // 0x1408765b3: or r14d, esi
    *(bytes<0>*)<sym> = t260;

    // 0x1408765b6: cmp r9, r10
    *(bytes<0>*)<sym> = v6273;

    // 0x1408765b9: adc ebx, esi
    *(bytes<0>*)<sym> = t261;

    // 0x1408765be: cmp r9, rdi
    *(bytes<0>*)<sym> = v6273;

    // 0x1408765c1: sbb ebx, r14d
    *(bytes<0>*)<sym> = t262;

    // 0x140876608: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t263;
    *(uint8_t*)0x7fff001fef2e = t264;
    *(uint8_t*)0x7fff001fef2d = t265;
    *(uint8_t*)0x7fff001fef2c = t266;
    *(uint8_t*)0x7fff001fef2b = t267;
    *(uint8_t*)0x7fff001fef2a = t268;
    *(uint8_t*)0x7fff001fef29 = t269;
    *(uint64_t*)0x7fff001fef28 = v6436;

    // 0x140876638: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6496;

    // 0x140876663: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t270;
    *(uint8_t*)0x7fff001fef3e = t271;
    *(uint8_t*)0x7fff001fef3d = t272;
    *(uint8_t*)0x7fff001fef3c = t273;
    *(uint8_t*)0x7fff001fef3b = t274;
    *(uint8_t*)0x7fff001fef3a = t275;
    *(uint8_t*)0x7fff001fef39 = t276;
    *(uint64_t*)0x7fff001fef38 = v6531;

    // 0x1408766d6: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t277;
    *(uint8_t*)0x7fff001fef46 = t278;
    *(uint8_t*)0x7fff001fef45 = t279;
    *(uint8_t*)0x7fff001fef44 = t280;
    *(uint8_t*)0x7fff001fef43 = t281;
    *(uint8_t*)0x7fff001fef42 = t282;
    *(uint8_t*)0x7fff001fef41 = t283;
    *(uint64_t*)0x7fff001fef40 = v6684;

    // 0x1408766e5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
    *(uint64_t*)0x7fff001fef60 = v6703;

    // 0x1408767a2: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6920;

    // 0x1408767b4: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6949;

    // 0x140876833: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7080;

    // 0x14045f507: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x14045f50c;

    // 0x14045f514: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x14045f518;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t291;
    *(uint8_t*)0x7fff001feff6 = t292;
    *(uint8_t*)0x7fff001feff5 = t293;
    *(uint8_t*)0x7fff001feff4 = t294;
    *(uint8_t*)0x7fff001feff3 = t295;
    *(uint8_t*)0x7fff001feff2 = t296;
    *(uint8_t*)0x7fff001feff1 = t297;
    *(uint64_t*)0x7fff001feff0 = v7327;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t298;
    *(uint8_t*)0x7fff001fefee = t299;
    *(uint8_t*)0x7fff001fefed = t300;
    *(uint8_t*)0x7fff001fefec = t301;
    *(uint8_t*)0x7fff001fefeb = t302;
    *(uint8_t*)0x7fff001fefea = t303;
    *(uint8_t*)0x7fff001fefe9 = t304;
    *(uint64_t*)0x7fff001fefe8 = v7335;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v7367;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t305;
    *(uint8_t*)0x7fff001fefde = t306;
    *(uint8_t*)0x7fff001fefdd = t307;
    *(uint8_t*)0x7fff001fefdc = t308;
    *(uint8_t*)0x7fff001fefdb = t309;
    *(uint8_t*)0x7fff001fefda = t310;
    *(uint8_t*)0x7fff001fefd9 = t311;
    *(uint64_t*)0x7fff001fefd8 = v7365;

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
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;
```
