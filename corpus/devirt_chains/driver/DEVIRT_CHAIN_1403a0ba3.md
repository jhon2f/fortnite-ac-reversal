# Devirtualized pseudocode — chain driver_1403a0ba3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0ba3` |
| seed | `0xbcad8d7feeb0fafc` |
| insns_emulated | `10000` |
| expected_insns | `1746` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd285c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1653 |
| raw mem_writes | 17792 |
| stmts after lifting | 19445 |
| constant-only writes before fold | 18576 |
| constant-only writes after fold  | 18576 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 17792 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd285ca
```

## CSE common sub-expressions

```
    t1 = (v2851 * v2805)
    t2 = (v2908 - v2792)
    t3 = (v2910 - v2874)
    t4 = (v2937 - v2822)
    t5 = (v2947 + v2939)
    t6 = (v2874 + v2792)
    t7 = (v2822 + v2961)
    t8 = (v7286 - v7279)
    t9 = (v7296 + v7288)
   t10 = (v7279 + v2961)
   t11 = (v7428 - v7350)
   t12 = (v7419 + v7430)
   t13 = (v7448 + v7440)
   t14 = (v7467 - v7426)
   t15 = (v7477 - v7460)
   t16 = (v7489 + v7481)
   t17 = (v7460 + v7430)
   t18 = (v7817 + v7809)
   t19 = (v7819 + v7827)
   t20 = (v7479 - v7860)
   t21 = (v7875 + v7867)
   t22 = (v8196 - v8198)
   t23 = (v8200 + v7860)
   t24 = (v8208 - v8072)
   t25 = (v8224 + v8216)
   t26 = (v8226 + v8192)
   t27 = (v10170 - v10172)
   t28 = zext<?>(v10231)
   t29 = zext<?>(v10236)
   t30 = zext<?>(v10244)
   t31 = zext<?>(v10247)
   t32 = (v10255 >> 0x18)
   t33 = zext<?>(v10264)
   t34 = zext<?>(v10267)
   t35 = concat(0x0, ((v10296 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v10300)
   t37 = (v10303 << 0x18)
   t38 = (v10248 | v10305)
   t39 = (v10319 >> 0x30)
   t40 = concat(0x0, ((v10340 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v10344)
   t42 = zext<?>(v10352)
   t43 = (v10353 << 0x30)
   t44 = (v10312 & v10368)
   t45 = (v10370 | v10361)
   t46 = (v10377 * v10390)
   t47 = -(v10205)
   t48 = (v10403 + v10409)
   t49 = zext<?>(v10565)
   t50 = zext<?>(v10568)
   t51 = concat(0x0, (((~(v10594) & ~(v10598)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v10602)
   t53 = zext<?>(v10611)
   t54 = zext<?>(v10620)
   t55 = (v10612 << 0x18)
   t56 = (v10569 | v10628)
   t57 = zext<?>(v10649)
   t58 = concat(0x0, (((~(v10667) & ~(v10671)) == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, ((v10687 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v10691)
   t61 = zext<?>(v10699)
   t62 = zext<?>(v10707)
   t63 = (v10635 & v10716)
   t64 = (v10708 << 0x30)
   t65 = (v10718 | v10725)
   t66 = (v10732 * v10390)
   t67 = (v10739 + v10409)
   t68 = (v10205 * v10751)
   t69 = (v11163 * v11165)
   t70 = (v11183 - v2792)
   t71 = (v11185 - v2870)
   t72 = concat(extract<63:8>(v11175), 0x1)
   t73 = (v12007 * v12005)
   t74 = (v12013 >> 0x20)
   t75 = (v12022 >> 0x3c)
   t76 = (v12015 >> (zext<64>(extract<7:0>(v12024)) & 0x3f))
   t77 = (v12031 ^ v12009)
   t78 = (v12040 * v12005)
   t79 = (v12047 ^ v12001)
   t80 = (v12072 * v12051)
   t81 = -(v12074)
   t82 = (v12090 * v12051)
   t83 = (v12096 ^ v12001)
   t84 = (v12098 ^ v12092)
   t85 = (v12112 * v12051)
   t86 = (v12118 - v12114)
   t87 = extract<63:56>(v2048)
   t88 = extract<55:48>(v2048)
   t89 = extract<47:40>(v2048)
   t90 = extract<39:32>(v2048)
   t91 = extract<31:24>(v2048)
   t92 = extract<23:16>(v2048)
   t93 = extract<15:8>(v2048)
   t94 = extract<63:56>(v2050)
   t95 = extract<55:48>(v2050)
   t96 = extract<47:40>(v2050)
   t97 = extract<39:32>(v2050)
   t98 = extract<31:24>(v2050)
   t99 = extract<23:16>(v2050)
  t100 = extract<15:8>(v2050)
  t101 = extract<63:56>(v2054)
  t102 = extract<55:48>(v2054)
  t103 = extract<47:40>(v2054)
  t104 = extract<39:32>(v2054)
  t105 = extract<31:24>(v2054)
  t106 = extract<23:16>(v2054)
  t107 = extract<15:8>(v2054)
  t108 = extract<63:56>(v2058)
  t109 = extract<55:48>(v2058)
  t110 = extract<47:40>(v2058)
  t111 = extract<39:32>(v2058)
  t112 = extract<31:24>(v2058)
  t113 = extract<23:16>(v2058)
  t114 = extract<15:8>(v2058)
  t115 = extract<63:56>(v2056)
  t116 = extract<55:48>(v2056)
  t117 = extract<47:40>(v2056)
  t118 = extract<39:32>(v2056)
  t119 = extract<31:24>(v2056)
  t120 = extract<23:16>(v2056)
  t121 = extract<15:8>(v2056)
  t122 = extract<63:56>(v2051)
  t123 = extract<55:48>(v2051)
  t124 = extract<47:40>(v2051)
  t125 = extract<39:32>(v2051)
  t126 = extract<31:24>(v2051)
  t127 = extract<23:16>(v2051)
  t128 = extract<15:8>(v2051)
  t129 = extract<63:56>(v2053)
  t130 = extract<55:48>(v2053)
  t131 = extract<47:40>(v2053)
  t132 = extract<39:32>(v2053)
  t133 = extract<31:24>(v2053)
  t134 = extract<23:16>(v2053)
  t135 = extract<15:8>(v2053)
  t136 = extract<63:56>(v2055)
  t137 = extract<55:48>(v2055)
  t138 = extract<47:40>(v2055)
  t139 = extract<39:32>(v2055)
  t140 = extract<31:24>(v2055)
  t141 = extract<23:16>(v2055)
  t142 = extract<15:8>(v2055)
  t143 = extract<63:56>(v2057)
  t144 = extract<55:48>(v2057)
  t145 = extract<47:40>(v2057)
  t146 = extract<39:32>(v2057)
  t147 = extract<31:24>(v2057)
  t148 = extract<23:16>(v2057)
  t149 = extract<15:8>(v2057)
  t150 = extract<63:56>(v2403)
  t151 = extract<55:48>(v2403)
  t152 = extract<47:40>(v2403)
  t153 = extract<39:32>(v2403)
  t154 = extract<31:24>(v2403)
  t155 = extract<23:16>(v2403)
  t156 = extract<15:8>(v2403)
  t157 = extract<63:56>(v2059)
  t158 = extract<55:48>(v2059)
  t159 = extract<47:40>(v2059)
  t160 = extract<39:32>(v2059)
  t161 = extract<31:24>(v2059)
  t162 = extract<23:16>(v2059)
  t163 = extract<15:8>(v2059)
  t164 = extract<63:56>(v2049)
  t165 = extract<55:48>(v2049)
  t166 = extract<47:40>(v2049)
  t167 = extract<39:32>(v2049)
  t168 = extract<31:24>(v2049)
  t169 = extract<23:16>(v2049)
  t170 = extract<15:8>(v2049)
  t171 = extract<63:56>(v2792)
  t172 = extract<55:48>(v2792)
  t173 = extract<47:40>(v2792)
  t174 = extract<39:32>(v2792)
  t175 = extract<31:24>(v2792)
  t176 = extract<23:16>(v2792)
  t177 = extract<15:8>(v2792)
  t178 = extract<63:56>(v2805)
  t179 = extract<55:48>(v2805)
  t180 = extract<47:40>(v2805)
  t181 = extract<39:32>(v2805)
  t182 = extract<31:24>(v2805)
  t183 = extract<23:16>(v2805)
  t184 = extract<15:8>(v2805)
  t185 = extract<63:56>(v2870)
  t186 = extract<55:48>(v2870)
  t187 = extract<47:40>(v2870)
  t188 = extract<39:32>(v2870)
  t189 = extract<31:24>(v2870)
  t190 = extract<23:16>(v2870)
  t191 = extract<15:8>(v2870)
  t192 = extract<63:56>(v2918)
  t193 = extract<55:48>(v2918)
  t194 = extract<47:40>(v2918)
  t195 = extract<39:32>(v2918)
  t196 = extract<31:24>(v2918)
  t197 = extract<23:16>(v2918)
  t198 = extract<15:8>(v2918)
  t199 = extract<63:56>(v2961)
  t200 = extract<55:48>(v2961)
  t201 = extract<47:40>(v2961)
  t202 = extract<39:32>(v2961)
  t203 = extract<31:24>(v2961)
  t204 = extract<23:16>(v2961)
  t205 = extract<15:8>(v2961)
  t206 = extract<63:56>(v3003)
  t207 = extract<55:48>(v3003)
  t208 = extract<47:40>(v3003)
  t209 = extract<39:32>(v3003)
  t210 = extract<31:24>(v3003)
  t211 = extract<23:16>(v3003)
  t212 = extract<15:8>(v3003)
  t213 = extract<63:56>(v3016)
  t214 = extract<55:48>(v3016)
  t215 = extract<47:40>(v3016)
  t216 = extract<39:32>(v3016)
  t217 = extract<31:24>(v3016)
  t218 = extract<23:16>(v3016)
  t219 = extract<15:8>(v3016)
  t220 = extract<63:56>(v3029)
  t221 = extract<55:48>(v3029)
  t222 = extract<47:40>(v3029)
  t223 = extract<39:32>(v3029)
  t224 = extract<31:24>(v3029)
  t225 = extract<23:16>(v3029)
  t226 = extract<15:8>(v3029)
  t227 = extract<63:56>(v3057)
  t228 = extract<55:48>(v3057)
  t229 = extract<47:40>(v3057)
  t230 = extract<39:32>(v3057)
  t231 = extract<31:24>(v3057)
  t232 = extract<23:16>(v3057)
  t233 = extract<15:8>(v3057)
  t234 = extract<63:56>(v3083)
  t235 = extract<55:48>(v3083)
  t236 = extract<47:40>(v3083)
  t237 = extract<39:32>(v3083)
  t238 = extract<31:24>(v3083)
  t239 = extract<23:16>(v3083)
  t240 = extract<15:8>(v3083)
  t241 = extract<63:56>(v3096)
  t242 = extract<55:48>(v3096)
  t243 = extract<47:40>(v3096)
  t244 = extract<39:32>(v3096)
  t245 = extract<31:24>(v3096)
  t246 = extract<23:16>(v3096)
  t247 = extract<15:8>(v3096)
  t248 = extract<63:56>(v3122)
  t249 = extract<55:48>(v3122)
  t250 = extract<47:40>(v3122)
  t251 = extract<39:32>(v3122)
  t252 = extract<31:24>(v3122)
  t253 = extract<23:16>(v3122)
  t254 = extract<15:8>(v3122)
  t255 = extract<63:56>(v3135)
  t256 = extract<55:48>(v3135)
  t257 = extract<47:40>(v3135)
  t258 = extract<39:32>(v3135)
  t259 = extract<31:24>(v3135)
  t260 = extract<23:16>(v3135)
  t261 = extract<15:8>(v3135)
  t262 = extract<63:56>(v10186)
  t263 = extract<55:48>(v10186)
  t264 = extract<47:40>(v10186)
  t265 = extract<39:32>(v10186)
  t266 = extract<31:24>(v10186)
  t267 = extract<23:16>(v10186)
  t268 = extract<15:8>(v10186)
  t269 = extract<31:0>(v10205)
  t270 = (v10231 & 0xffffff)
  t271 = extract<31:0>((0x1 + v10205))
  t272 = (v10244 & 0xffffff)
  t273 = extract<31:0>(v10257)
  t274 = (v10264 & 0xffffff)
  t275 = extract<31:24>(v10267)
  t276 = extract<23:16>(v10267)
  t277 = extract<15:8>(v10267)
  t278 = extract<31:0>((v10298 + v10257))
  t279 = (v10300 & 0xffffff)
  t280 = (extract<31:0>(v10342) & extract<31:0>(v10298))
  t281 = (v10344 + extract<31:0>(v10321))
  t282 = extract<31:0>((v10549 + v10205))
  t283 = (v10565 & 0xffffff)
  t284 = (v10236 - v10568)
  t285 = extract<31:0>(v10600)
  t286 = (extract<31:0>(v10257) + v10602)
  t287 = (0xffffff & v10611)
  t288 = extract<31:0>(v10321)
  t289 = (v10267 - v10620)
  t290 = (v10602 & 0xffffff)
  t291 = (extract<31:0>(v10689) & extract<31:0>(v10600))
  t292 = (v10691 | extract<31:0>(v10673))
  t293 = (v10699 + v10649)
  t294 = extract<63:56>(v11435)
  t295 = extract<55:48>(v11435)
  t296 = extract<47:40>(v11435)
  t297 = extract<39:32>(v11435)
  t298 = extract<31:24>(v11435)
  t299 = extract<23:16>(v11435)
  t300 = extract<15:8>(v11435)
  t301 = extract<63:56>(v10805)
  t302 = extract<55:48>(v10805)
  t303 = extract<47:40>(v10805)
  t304 = extract<39:32>(v10805)
  t305 = extract<31:24>(v10805)
  t306 = extract<23:16>(v10805)
  t307 = extract<15:8>(v10805)
  t308 = extract<63:56>(v11175)
  t309 = extract<55:48>(v11175)
  t310 = extract<47:40>(v11175)
  t311 = extract<39:32>(v11175)
  t312 = extract<31:24>(v11175)
  t313 = extract<23:16>(v11175)
  t314 = extract<15:8>(v11175)
  t315 = extract<63:56>(v11205)
  t316 = extract<55:48>(v11205)
  t317 = extract<47:40>(v11205)
  t318 = extract<39:32>(v11205)
  t319 = extract<31:24>(v11205)
  t320 = extract<23:16>(v11205)
  t321 = extract<15:8>(v11205)
  t322 = extract<63:56>(v11879)
  t323 = extract<55:48>(v11879)
  t324 = extract<47:40>(v11879)
  t325 = extract<39:32>(v11879)
  t326 = extract<31:24>(v11879)
  t327 = extract<23:16>(v11879)
  t328 = extract<15:8>(v11879)
  t329 = extract<63:56>(v11887)
  t330 = extract<55:48>(v11887)
  t331 = extract<47:40>(v11887)
  t332 = extract<39:32>(v11887)
  t333 = extract<31:24>(v11887)
  t334 = extract<23:16>(v11887)
  t335 = extract<15:8>(v11887)
  t336 = extract<63:56>(v11919)
  t337 = extract<55:48>(v11919)
  t338 = extract<47:40>(v11919)
  t339 = extract<39:32>(v11919)
  t340 = extract<31:24>(v11919)
  t341 = extract<23:16>(v11919)
  t342 = extract<15:8>(v11919)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400b7341: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bdb2d8: mov rbp, rsp
    rbp = v2770;

    // 0x140bdb2e2: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140bdb2f1: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140bdb300: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140bdb33d: imul rdx, rcx
    rdx = t1;

    // 0x140bdb341: mov rdi, rdx
    rdi = v2870;

    // 0x140bdb366: mov rdx, r15
    rdx = v2906;

    // 0x140bdb369: sub rdx, rsi
    rdx = t2;

    // 0x140bdb36c: sub rdx, rdi
    rdx = t3;

    // 0x140bdb373: mov rcx, rdx
    rcx = v2918;

    // 0x140bdb376: sub rcx, rax
    rcx = t4;

    // 0x140bdb383: add rdx, rcx
    rdx = t5;

    // 0x140bdb38a: lea rcx, [rdi + rsi]
    rcx = t6;

    // 0x140bdb395: add rax, rcx
    rax = t7;

    // 0x140bdb398: add rax, rdx
    rax = v2974;

    // 0x140bdb39b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140bdb3a6: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140bdb3b2: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140bdb3be: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140bdb3cd: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140bdb3d5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140bdb3e4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140bdb3f3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140bdb402: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140bdb411: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140bdb42f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140bdb43e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140bdb46b: mov r11, r9
    r11 = v2818;

    // 0x140bdb475: mov rcx, r15
    rcx = v3185;

    // 0x140bdb493: add rax, rdx
    rax = v3228;

    // 0x140bdb4ae: mov rdi, r10
    rdi = v3246;

    // 0x140bdb4b1: xor rdi, rsi
    rdi = v3248;

    // 0x140bdb4b8: mov rcx, rdi
    rcx = v3259;

    // 0x140bdb4bf: mov rdx, rdi
    rdx = v3259;

    // 0x140bdb4d3: mov r9, r10
    r9 = v3246;

    // 0x140bdb4d6: xor r9, r8
    r9 = v3288;

    // 0x140bdb4dd: mov rcx, r9
    rcx = v3299;

    // 0x140bdb4e4: mov rax, r9
    rax = v3299;

    // 0x140bdb516: mov rsi, r10
    rsi = v3246;

    // 0x140bdb51d: xor rsi, rdx
    rsi = v3366;

    // 0x140bdb524: mov rcx, rsi
    rcx = v3388;

    // 0x140bdb52b: mov rdi, rsi
    rdi = v3388;

    // 0x140bdb563: mov rdi, rdx
    rdi = v3455;

    // 0x140bdb57f: or rcx, r8
    rcx = v3359;

    // 0x140bdb596: mov r9, r10
    r9 = v3246;

    // 0x140bdb599: xor r9, r8
    r9 = v3521;

    // 0x140bdb5a0: mov rcx, r9
    rcx = v3532;

    // 0x140bdb5a7: mov r10, r9
    r10 = v3532;

    // 0x140bdb5fb: mov rax, r8
    rax = v3608;

    // 0x140bdb5fe: imul rax, rdi
    rax = v3475;

    // 0x140bdb61e: mov rdi, rbx
    rdi = v3719;

    // 0x140bdb621: xor rdi, rsi
    rdi = v3721;

    // 0x140bdb628: mov rcx, rdi
    rcx = v3732;

    // 0x140bdb62f: mov rax, rdi
    rax = v3732;

    // 0x140bdb646: mov r10, rbx
    r10 = v3719;

    // 0x140bdb649: xor r10, r9
    r10 = v3768;

    // 0x140bdb650: mov rcx, r10
    rcx = v3779;

    // 0x140bdb657: mov rdi, r10
    rdi = v3779;

    // 0x140bdb679: mov r9, rbx
    r9 = v3719;

    // 0x140bdb67c: xor r9, rsi
    r9 = v3830;

    // 0x140bdb683: mov rcx, r9
    rcx = v3841;

    // 0x140bdb68a: mov r10, r9
    r10 = v3841;

    // 0x140bdb6c5: mov r9, rbx
    r9 = v3719;

    // 0x140bdb6c8: xor r9, rsi
    r9 = v3913;

    // 0x140bdb6cf: mov rcx, r9
    rcx = v3924;

    // 0x140bdb6d6: mov r10, r9
    r10 = v3924;

    // 0x140bdb6dd: shr r10, cl
    r10 = v3939;

    // 0x140bdb77a: or rcx, r8
    rcx = v3608;

    // 0x140bdb781: imul rdx, rcx
    rdx = v3999;

    // 0x140bdb796: add r11, rax
    r11 = v4212;

    // 0x140bdb82d: mov rdi, r9
    rdi = v4245;

    // 0x140bdb83a: mov r8, rcx
    r8 = v4462;

    // 0x140bdb84e: mov r9, rcx
    r9 = v4508;

    // 0x140bdbb1a: mov rax, qword ptr [rbp - 0x18]
    rax = v3246;

    // 0x140bdbb1e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3719;

    // 0x140bdbb2d: mov rdx, rax
    rdx = v5720;

    // 0x140bdbb30: mov rdi, rax
    rdi = v5720;

    // 0x140bdbb41: mov r8, qword ptr [rbp - 0x40]
    r8 = v4064;

    // 0x140bdbb50: or r9, rcx
    r9 = v5728;

    // 0x140bdbb83: or r9, rax
    r9 = v5848;

    // 0x140bdbb91: sub rcx, r9
    rcx = v5882;

    // 0x140bdbb94: imul rcx, qword ptr [rbp - 0x58]
    rcx = v5884;

    // 0x140bdbba4: sub rax, r9
    rax = v5907;

    // 0x140bdbbb3: mov r13, qword ptr [rbp - 0x78]
    r13 = v3150;

    // 0x140bdbc07: mov r8, r13
    r8 = v5940;

    // 0x140bdbc0a: xor r8, rdi
    r8 = v6062;

    // 0x140bdbc11: mov rcx, r8
    rcx = v6073;

    // 0x140bdbc18: mov rdx, r8
    rdx = v6073;

    // 0x140bdbc1f: shr rdx, cl
    rdx = v6088;

    // 0x140bdbc36: mov rdi, r13
    rdi = v5940;

    // 0x140bdbc39: xor rdi, rsi
    rdi = v6120;

    // 0x140bdbc40: mov rcx, rdi
    rcx = v6131;

    // 0x140bdbc47: mov r8, rdi
    r8 = v6131;

    // 0x140bdbc72: mov r9, r13
    r9 = v5940;

    // 0x140bdbc75: xor r9, r8
    r9 = v6187;

    // 0x140bdbc7c: mov rcx, r9
    rcx = v6198;

    // 0x140bdbc83: mov rdi, r9
    rdi = v6198;

    // 0x140bdbc8a: shr rdi, cl
    rdi = v6213;

    // 0x140bdbca1: mov r9, r13
    r9 = v5940;

    // 0x140bdbca4: xor r9, r8
    r9 = v6245;

    // 0x140bdbcab: mov rcx, r9
    rcx = v6256;

    // 0x140bdbcb2: mov r10, r9
    r10 = v6256;

    // 0x140bdbcf3: mov rsi, r11
    rsi = v5722;

    // 0x140bdbd37: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4224;

    // 0x140bdbe23: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5864;

    // 0x140bdbe27: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5892;

    // 0x140bdbe2b: lea rcx, [rsi + rcx]
    rcx = v6913;

    // 0x140bdbe4d: mov rax, qword ptr [rbp - 0x10]
    rax = v5925;

    // 0x140bdbe7d: mov r10, qword ptr [rbp - 0x20]
    r10 = v4224;

    // 0x140bdbedd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3475;

    // 0x140bdbee4: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7186;

    // 0x140bdbee9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3623;

    // 0x140bdbef4: mov r15, qword ptr [rbp - 0x30]
    r15 = v2904;

    // 0x140bdbeff: mov rsi, rdx
    rsi = v7212;

    // 0x140bdbf02: mov rdx, rcx
    rdx = v7202;

    // 0x140bdbf26: mov r14, qword ptr [rbp - 0x60]
    r14 = v2818;

    // 0x140bdbf2d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2918;

    // 0x140bdbf31: sub rdx, rax
    rdx = t8;

    // 0x140bdbf3e: add rcx, rdx
    rcx = t9;

    // 0x140bdbf45: add rax, qword ptr [rbp - 0xe8]
    rax = t10;

    // 0x140bdbf4c: add rax, rcx
    rax = v7310;

    // 0x140bdbf78: mov rcx, rdi
    rcx = v7350;

    // 0x140bdbf7b: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3044;

    // 0x140bdbf9c: add rax, rdx
    rax = v7386;

    // 0x140bdbfbe: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3083;

    // 0x140bdbfc5: mov rax, r8
    rax = v7426;

    // 0x140bdbfc8: sub rax, rdi
    rax = t11;

    // 0x140bdbfcb: mov r9, rdi
    r9 = v7350;

    // 0x140bdbfce: add rcx, rax
    rcx = t12;

    // 0x140bdbfdb: add rdi, rcx
    rdi = t13;

    // 0x140bdbff2: sub rsi, r8
    rsi = t14;

    // 0x140bdbff5: mov rcx, rsi
    rcx = v7469;

    // 0x140bdbff8: mov r12, rsi
    r12 = v7469;

    // 0x140bdbffb: sub rcx, rdx
    rcx = t15;

    // 0x140bdc008: add rsi, rcx
    rsi = t16;

    // 0x140bdc01e: mov r10, rcx
    r10 = v7503;

    // 0x140bdc021: mov rdi, rcx
    rdi = v7503;

    // 0x140bdc024: xor r10, r9
    r10 = v7505;

    // 0x140bdc02b: mov rcx, r10
    rcx = v7518;

    // 0x140bdc032: mov r8, r10
    r8 = v7518;

    // 0x140bdc046: mov rbx, rdi
    rbx = v7509;

    // 0x140bdc049: xor rbx, r11
    rbx = v7547;

    // 0x140bdc050: mov rcx, rbx
    rcx = v7558;

    // 0x140bdc057: mov r13, rbx
    r13 = v7558;

    // 0x140bdc089: mov r10, rdi
    r10 = v7509;

    // 0x140bdc090: xor r10, r8
    r10 = v7625;

    // 0x140bdc097: mov rcx, r10
    rcx = v7647;

    // 0x140bdc09e: mov r11, r10
    r11 = v7647;

    // 0x140bdc0a5: shr r11, cl
    r11 = v7662;

    // 0x140bdc0c5: or rcx, r9
    rcx = v7618;

    // 0x140bdc0d5: mov r9, rdi
    r9 = v7509;

    // 0x140bdc0d8: xor r9, r8
    r9 = v7730;

    // 0x140bdc0df: mov rcx, r9
    rcx = v7741;

    // 0x140bdc0e6: mov r10, r9
    r10 = v7741;

    // 0x140bdc112: add rdx, rax
    rdx = t17;

    // 0x140bdc11f: add rax, rdx
    rax = t18;

    // 0x140bdc122: imul rsi, rdi
    rsi = v7491;

    // 0x140bdc12a: add rax, rsi
    rax = t19;

    // 0x140bdc14a: sub r12, rax
    r12 = t20;

    // 0x140bdc157: add rdx, r12
    rdx = t21;

    // 0x140bdc164: mov r9, r13
    r9 = v7856;

    // 0x140bdc167: xor r9, rsi
    r9 = v7885;

    // 0x140bdc16e: mov rcx, r9
    rcx = v7896;

    // 0x140bdc175: mov r8, r9
    r8 = v7896;

    // 0x140bdc18c: mov r11, r13
    r11 = v7856;

    // 0x140bdc18f: xor r11, r10
    r11 = v7932;

    // 0x140bdc196: mov rcx, r11
    rcx = v7943;

    // 0x140bdc19d: mov r9, r11
    r9 = v7943;

    // 0x140bdc1bf: mov r10, r13
    r10 = v7856;

    // 0x140bdc1c2: xor r10, rsi
    r10 = v7994;

    // 0x140bdc1c9: mov rcx, r10
    rcx = v8005;

    // 0x140bdc1d0: mov r11, r10
    r11 = v8005;

    // 0x140bdc1d7: shr r11, cl
    r11 = v8020;

    // 0x140bdc20d: or r9, rcx
    r9 = v8036;

    // 0x140bdc21d: mov r10, r13
    r10 = v7856;

    // 0x140bdc220: xor r10, r9
    r10 = v8095;

    // 0x140bdc227: mov rcx, r10
    rcx = v8106;

    // 0x140bdc22e: mov r11, r10
    r11 = v8106;

    // 0x140bdc25f: imul rcx, rdx
    rcx = v7877;

    // 0x140bdc263: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3083;

    // 0x140bdc26a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3044;

    // 0x140bdc271: sub rdx, r9
    rdx = t22;

    // 0x140bdc274: add rdx, rax
    rdx = t23;

    // 0x140bdc277: sub rdx, rsi
    rdx = t24;

    // 0x140bdc284: add rax, rdx
    rax = t25;

    // 0x140bdc287: add rax, rcx
    rax = t26;

    // 0x140bdc28a: mov rdi, r15
    rdi = v7210;

    // 0x140bdc294: add rsi, rax
    rsi = v8248;

    // 0x140bdc297: mov rax, qword ptr [rbp - 0x28]
    rax = v3185;

    // 0x140bdc2af: mov r15, rcx
    r15 = v8276;

    // 0x140bdc2b2: mov rax, qword ptr [rbp - 0x80]
    rax = v3042;

    // 0x140bdc2eb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7404;

    // 0x140bdc2ef: mov r9, rbx
    r9 = v8345;

    // 0x140bdc2f2: xor r9, rdx
    r9 = v8343;

    // 0x140bdc2f9: mov rcx, r9
    rcx = v8356;

    // 0x140bdc300: mov rax, r9
    rax = v8356;

    // 0x140bdc317: mov r11, rbx
    r11 = v8345;

    // 0x140bdc31a: xor r11, r10
    r11 = v8392;

    // 0x140bdc321: mov rcx, r11
    rcx = v8403;

    // 0x140bdc328: mov r9, r11
    r9 = v8403;

    // 0x140bdc347: mov r10, rbx
    r10 = v8345;

    // 0x140bdc34a: xor r10, rdx
    r10 = v8447;

    // 0x140bdc351: mov rcx, r10
    rcx = v8458;

    // 0x140bdc358: mov r11, r10
    r11 = v8458;

    // 0x140bdc3ac: mov r12, rbx
    r12 = v8345;

    // 0x140bdc3af: xor rbx, r11
    rbx = v8576;

    // 0x140bdc3b6: mov rcx, rbx
    rcx = v8587;

    // 0x140bdc3bd: mov r14, rbx
    r14 = v8587;

    // 0x140bdc3f3: mov rbx, r12
    rbx = v8578;

    // 0x140bdc3f6: xor rbx, r11
    rbx = v8663;

    // 0x140bdc3fd: mov rcx, rbx
    rcx = v8674;

    // 0x140bdc404: mov r14, rbx
    r14 = v8674;

    // 0x140bdc431: or r15, r10
    r15 = v8661;

    // 0x140bdc43f: imul rdx, r15
    rdx = v8522;

    // 0x140bdc450: mov r10, r13
    r10 = v7856;

    // 0x140bdc453: xor r10, r9
    r10 = v8794;

    // 0x140bdc45a: mov rcx, r10
    rcx = v8805;

    // 0x140bdc461: mov rax, r10
    rax = v8805;

    // 0x140bdc478: mov rbx, r13
    rbx = v7856;

    // 0x140bdc47b: xor rbx, r11
    rbx = v8841;

    // 0x140bdc482: mov rcx, rbx
    rcx = v8852;

    // 0x140bdc489: mov r10, rbx
    r10 = v8852;

    // 0x140bdc4ab: mov r11, r13
    r11 = v7856;

    // 0x140bdc4b2: xor r11, r9
    r11 = v8903;

    // 0x140bdc4b9: mov rcx, r11
    rcx = v8925;

    // 0x140bdc4c0: mov rbx, r11
    rbx = v8925;

    // 0x140bdc4fb: xor r13, r10
    r13 = v8997;

    // 0x140bdc502: mov rcx, r13
    rcx = v9006;

    // 0x140bdc509: mov rbx, r13
    rbx = v9006;

    // 0x140bdc559: mov r9, rdi
    r9 = v9088;

    // 0x140bdc55c: xor r9, rsi
    r9 = v9092;

    // 0x140bdc563: mov rcx, r9
    rcx = v9103;

    // 0x140bdc56a: mov r10, r9
    r10 = v9103;

    // 0x140bdc585: mov r11, rdi
    r11 = v9088;

    // 0x140bdc588: xor r11, r9
    r11 = v9143;

    // 0x140bdc58f: mov rcx, r11
    rcx = v9154;

    // 0x140bdc596: mov rsi, r11
    rsi = v9154;

    // 0x140bdc5b4: mov r11, rdi
    r11 = v9088;

    // 0x140bdc5b7: xor r11, r9
    r11 = v9201;

    // 0x140bdc5be: mov rcx, r11
    rcx = v9212;

    // 0x140bdc5c5: mov rbx, r11
    rbx = v9212;

    // 0x140bdc600: mov r11, rdi
    r11 = v9088;

    // 0x140bdc603: xor r11, r10
    r11 = v9284;

    // 0x140bdc60a: mov rcx, r11
    rcx = v9295;

    // 0x140bdc611: mov rbx, r11
    rbx = v9295;

    // 0x140bdc618: shr rbx, cl
    rbx = v9310;

    // 0x140bdc632: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2904;

    // 0x140bdc640: mov rcx, rdi
    rcx = v9088;

    // 0x140bdc647: mov r11, rdi
    r11 = v9088;

    // 0x140bdc6bd: mov r11, rdi
    r11 = v9088;

    // 0x140bdc6d4: mov r15, qword ptr [rbp - 0x50]
    r15 = v7856;

    // 0x140bdc6d8: xor r15, r9
    r15 = v9604;

    // 0x140bdc6df: mov rcx, r15
    rcx = v9615;

    // 0x140bdc6e6: mov rdi, r15
    rdi = v9615;

    // 0x140bdc6fd: mov rcx, rdi
    rcx = v9662;

    // 0x140bdc715: mov r8, rbx
    r8 = v9351;

    // 0x140bdc722: or rsi, r13
    rsi = v9353;

    // 0x140bdc729: mov r11, rsi
    r11 = v9732;

    // 0x140bdc736: sub rcx, r12
    rcx = v9756;

    // 0x140bdc746: mov r9, qword ptr [rbp - 0x38]
    r9 = v8167;

    // 0x140bdc74d: mov r10, qword ptr [rbp - 0x20]
    r10 = v7802;

    // 0x140bdc75e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7509;

    // 0x140bdc762: xor rdi, r8
    rdi = v9800;

    // 0x140bdc769: mov rcx, rdi
    rcx = v9811;

    // 0x140bdc770: mov rax, rdi
    rax = v9811;

    // 0x140bdc791: mov rcx, rax
    rcx = v9851;

    // 0x140bdc797: sub rcx, r12
    rcx = v9886;

    // 0x140bdc79a: sub rcx, rsi
    rcx = v9894;

    // 0x140bdc7b1: add rdx, r12
    rdx = v9920;

    // 0x140bdc7b4: add rdx, rsi
    rdx = v9928;

    // 0x140bdc7cc: add rax, rdi
    rax = v9946;

    // 0x140bdc7d3: mov rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x140bdc7df: mov rax, qword ptr [rbp - 0x48]
    rax = v7404;

    // 0x140bdc7e6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3003;

    // 0x140bdc7ed: sub rdx, rax
    rdx = v10016;

    // 0x140bdc7f0: mov r8, r9
    r8 = v9784;

    // 0x140bdc7f3: or r8, r10
    r8 = v9793;

    // 0x140bdc7f8: mov rsi, qword ptr [rbp - 0x110]
    rsi = v8730;

    // 0x140bdc806: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8561;

    // 0x140bdc810: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3588;

    // 0x140bdc817: or rcx, qword ptr [rbp - 0xa0]
    rcx = v3501;

    // 0x140bdc835: or r8, r11
    r8 = v9743;

    // 0x140bdc83c: or rsi, r8
    rsi = v10109;

    // 0x140bdc846: mov rcx, rdx
    rcx = v10018;

    // 0x140bdc84d: add rcx, rax
    rcx = v10009;

    // 0x140bdc857: mov rax, qword ptr [rbp - 0xc8]
    rax = v3016;

    // 0x140bdc85e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3122;

    // 0x140bdc865: sub rax, rcx
    rax = t27;

    // 0x140bdc86c: add rax, rcx
    rax = v10172;

    // 0x140bdc876: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3029;

    // 0x140bdc87d: mov rax, r13
    rax = v9353;

    // 0x140bdc88e: mov r13, rax
    r13 = v10209;

    // 0x140bdc891: mov r8, rax
    r8 = v10209;

    // 0x140bdc898: add r13, rbx
    r13 = v10205;

    // 0x140bdc89b: mov r15d, ebx
    r15 = t28;

    // 0x140bdc8a3: and r15d, eax
    r15 = t29;

    // 0x140bdc8a6: lea edx, [rbx + 1]
    rdx = t30;

    // 0x140bdc8a9: and edx, eax
    rdx = t31;

    // 0x140bdc8ab: mov rdi, rbx
    rdi = v10205;

    // 0x140bdc8ae: shr rdi, 0x18
    rdi = t32;

    // 0x140bdc8b2: mov ecx, edi
    rcx = t33;

    // 0x140bdc8b4: and ecx, eax
    rcx = t34;

    // 0x140bdc8c6: sete al
    rax = t35;

    // 0x140bdc8c9: lea ecx, [rax + rdi]
    rcx = t36;

    // 0x140bdc8cc: mov rsi, rcx
    rsi = v10301;

    // 0x140bdc8cf: shl rsi, 0x18
    rsi = t37;

    // 0x140bdc8d3: or rdx, rsi
    rdx = t38;

    // 0x140bdc8d6: mov r11, rbx
    r11 = v10205;

    // 0x140bdc8d9: shr r11, 0x30
    r11 = t39;

    // 0x140bdc8e5: sete sil
    rsi = t40;

    // 0x140bdc8e9: and esi, eax
    rsi = t41;

    // 0x140bdc8eb: add esi, r11d
    rsi = t42;

    // 0x140bdc8ee: shl rsi, 0x30
    rsi = t43;

    // 0x140bdc8fc: and rdx, rax
    rdx = t44;

    // 0x140bdc8ff: or rdx, rsi
    rdx = t45;

    // 0x140bdc91b: imul rdx, rax
    rdx = t46;

    // 0x140bdc91f: mov r10, r9
    r10 = v10386;

    // 0x140bdc922: sub r10, rbx
    r10 = t47;

    // 0x140bdc925: add rdx, r10
    rdx = t48;

    // 0x140bdc93a: mov rax, qword ptr [rbp - 0x50]
    rax = v7856;

    // 0x140bdc93e: mov rsi, rax
    rsi = v10431;

    // 0x140bdc941: xor rsi, r8
    rsi = v10429;

    // 0x140bdc948: mov rcx, rsi
    rcx = v10442;

    // 0x140bdc94f: mov r12, rsi
    r12 = v10442;

    // 0x140bdc96a: xor rax, r8
    rax = v10482;

    // 0x140bdc971: mov rcx, rax
    rcx = v10491;

    // 0x140bdc978: mov rsi, rax
    rsi = v10491;

    // 0x140bdc9a6: add r13, rdx
    r13 = v10223;

    // 0x140bdc9a9: lea ecx, [r12 + rbx]
    rcx = t49;

    // 0x140bdc9ad: and ecx, r14d
    rcx = t50;

    // 0x140bdc9b0: mov rax, r12
    rax = v10549;

    // 0x140bdc9bc: seta sil
    rsi = t51;

    // 0x140bdc9c0: add eax, esi
    rax = t52;

    // 0x140bdc9c2: add edi, eax
    rdi = t53;

    // 0x140bdc9c4: and r14d, edi
    r14 = t54;

    // 0x140bdc9c7: shl rdi, 0x18
    rdi = t55;

    // 0x140bdc9cb: or rcx, rdi
    rcx = t56;

    // 0x140bdc9d2: add r12d, r11d
    r12 = t57;

    // 0x140bdc9de: seta dil
    rdi = t58;

    // 0x140bdc9ea: sete r8b
    r8 = t59;

    // 0x140bdc9ee: and r8d, esi
    r8 = t60;

    // 0x140bdc9f1: or r8d, edi
    r8 = t61;

    // 0x140bdc9f4: add r8d, r12d
    r8 = t62;

    // 0x140bdca01: and rcx, rax
    rcx = t63;

    // 0x140bdca04: shl r8, 0x30
    r8 = t64;

    // 0x140bdca08: or rcx, r8
    rcx = t65;

    // 0x140bdca0b: imul rcx, qword ptr [rbp - 0x98]
    rcx = t66;

    // 0x140bdca13: add rcx, r10
    rcx = t67;

    // 0x140bdca20: imul rbx, rax
    rbx = t68;

    // 0x140bdca24: sub rcx, rdx
    rcx = v10743;

    // 0x140bdca27: sub r9, rdx
    r9 = v10386;

    // 0x140bdca2a: add r9, rbx
    r9 = v10753;

    // 0x140bdca32: add r13, rcx
    r13 = v10557;

    // 0x140bdca35: sub r9, rcx
    r9 = v10773;

    // 0x140bdca3d: add r9, r13
    r9 = v10785;

    // 0x140bdca40: mov r11, qword ptr [rbp - 0x48]
    r11 = v7404;

    // 0x140bdca4e: mov rdi, r11
    rdi = v10813;

    // 0x140bdca93: or r11, rsi
    r11 = v10921;

    // 0x140bdcae7: mov rdx, r11
    rdx = v10935;

    // 0x140bdcaed: or rdx, rax
    rdx = v11052;

    // 0x140bdcaf0: mov rax, qword ptr [rbp - 0xd0]
    rax = v3057;

    // 0x140bdcaf7: sub rax, rdx
    rax = v11077;

    // 0x140bdcafa: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10127;

    // 0x140bdcb05: add rax, rdx
    rax = v11070;

    // 0x140bdcb1d: mov rax, qword ptr [rbp - 0x158]
    rax = v3070;

    // 0x140bdcb45: add rax, rdx
    rax = v11143;

    // 0x140bdcb52: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3083;

    // 0x140bdcb59: imul rcx, rdx
    rcx = t69;

    // 0x140bdcb62: add rcx, rdx
    rcx = v11165;

    // 0x140bdcb65: mov r14, qword ptr [rbp - 0x160]
    r14 = v3096;

    // 0x140bdcb6c: sub r14, qword ptr [rbp - 0x168]
    r14 = t70;

    // 0x140bdcb73: sub r14, qword ptr [rbp - 0x170]
    r14 = t71;

    // 0x140bdcb7e: add r14, qword ptr [rbp - 0xe8]
    r14 = v2961;

    // 0x140bdcb85: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4245;

    // 0x140bdcb9b: mov r13, qword ptr [rbp - 0x130]
    r13 = v4508;

    // 0x140bdcba8: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4442;

    // 0x140bdcbbc: mov r12, rdi
    r12 = v11275;

    // 0x140bdcbbf: mov r10, qword ptr [rbp - 0x148]
    r10 = v4462;

    // 0x140bdcbda: mov r8, qword ptr [rbp - 0x90]
    r8 = v8324;

    // 0x140bdcbe1: mov r11, qword ptr [rbp - 0x78]
    r11 = v8498;

    // 0x140bdcbf6: mov r11, r10
    r11 = v11328;

    // 0x140bdcbf9: mov r10, r8
    r10 = v11340;

    // 0x140bdcc00: or r13, r10
    r13 = v11352;

    // 0x140bdcc17: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x140bdcc1e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9969;

    // 0x140bdcc26: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10151;

    // 0x140bdcc32: mov r8, qword ptr [rbp - 0xc8]
    r8 = v10186;

    // 0x140bdcc46: mov r8, qword ptr [rbp - 0xd0]
    r8 = v11093;

    // 0x140bdcc73: sete cl
    rcx = t72;

    // 0x140bdcc7f: mov rcx, r13
    rcx = v11359;

    // 0x140bdcc96: or rcx, rax
    rcx = v11551;

    // 0x140bdcc99: mov rax, qword ptr [rbp - 0x28]
    rax = v10055;

    // 0x140bdcc9d: or rax, qword ptr [rbp - 0x58]
    rax = v4166;

    // 0x140bdcca1: mov r8, qword ptr [rbp - 0x20]
    r8 = v9793;

    // 0x140bdcca5: or rax, r8
    rax = v11567;

    // 0x140bdcca8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9784;

    // 0x140bdccac: or rax, rdi
    rax = v11576;

    // 0x140bdccaf: or rax, qword ptr [rbp - 0x118]
    rax = v11585;

    // 0x140bdccb6: mov rdx, rax
    rdx = v11592;

    // 0x140bdccb9: mov rax, qword ptr [rbp - 0x178]
    rax = v3109;

    // 0x140bdccc0: sub rax, rcx
    rax = v11601;

    // 0x140bdccc7: add rax, rcx
    rax = v11558;

    // 0x140bdccd2: mov rax, qword ptr [rbp - 0x188]
    rax = v2805;

    // 0x140bdccd9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7328;

    // 0x140bdcce0: sub rax, rcx
    rax = v11634;

    // 0x140bdcce7: add rax, rcx
    rax = v11636;

    // 0x140bdccf2: mov rax, qword ptr [rbp - 0x180]
    rax = v3135;

    // 0x140bdccf9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9088;

    // 0x140bdccfd: sub rax, rcx
    rax = v11669;

    // 0x140bdcd04: add rax, rcx
    rax = v11671;

    // 0x140bdcd21: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9851;

    // 0x140bdcd25: sub rdx, rax
    rdx = v11718;

    // 0x140bdcd39: add rax, qword ptr [rbp - 0xf8]
    rax = v2990;

    // 0x140bdcd4d: add rdx, rcx
    rdx = v11752;

    // 0x140bdcd62: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8764;

    // 0x140bdcd66: imul rax, rdx
    rax = v11779;

    // 0x140bdcd74: imul rcx, rdx
    rcx = v11787;

    // 0x140bdcd91: add rax, rdx
    rax = v11807;

    // 0x140bdcdab: pop rbp
    rbp = v2057;

    // 0x140463363: mov rsp, r12
    rsp = v11407;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11422;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11435;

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
    rsi = v10805;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11459;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11155;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11175;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11205;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11615;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11650;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11685;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11873;

    // 0x14014ff7b: mov rax, rcx
    rax = v11867;

    // 0x14014ff88: mov r10, rsi
    r10 = v12001;

    // 0x14014ff8b: imul r10, r8
    r10 = t73;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12009;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t74;

    // 0x14014ff96: mov rcx, r10
    rcx = v12009;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t75;

    // 0x14014ff9d: shr rbx, cl
    rbx = t76;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11923;

    // 0x14014ffa3: xor rbx, r10
    rbx = t77;

    // 0x14014ffa6: imul rbx, r8
    rbx = t78;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t79;

    // 0x14014ffb1: or rax, r9
    rax = v11897;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t80;

    // 0x14014ffc9: neg rcx
    rcx = t81;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t82;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t83;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t84;

    // 0x14014fff8: imul rdx, rbx
    rdx = t85;

    // 0x140150003: sub r9, rdx
    r9 = t86;

    // 0x140150006: mov rdx, rax
    rdx = v12065;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t87;
    *(uint8_t*)0x7fff001fee4e = t88;
    *(uint8_t*)0x7fff001fee4d = t89;
    *(uint8_t*)0x7fff001fee4c = t90;
    *(uint8_t*)0x7fff001fee4b = t91;
    *(uint8_t*)0x7fff001fee4a = t92;
    *(uint8_t*)0x7fff001fee49 = t93;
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
    *(uint8_t*)0x7fff001fee77 = t94;
    *(uint8_t*)0x7fff001fee76 = t95;
    *(uint8_t*)0x7fff001fee75 = t96;
    *(uint8_t*)0x7fff001fee74 = t97;
    *(uint8_t*)0x7fff001fee73 = t98;
    *(uint8_t*)0x7fff001fee72 = t99;
    *(uint8_t*)0x7fff001fee71 = t100;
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
    *(uint8_t*)0x7fff001fee97 = t101;
    *(uint8_t*)0x7fff001fee96 = t102;
    *(uint8_t*)0x7fff001fee95 = t103;
    *(uint8_t*)0x7fff001fee94 = t104;
    *(uint8_t*)0x7fff001fee93 = t105;
    *(uint8_t*)0x7fff001fee92 = t106;
    *(uint8_t*)0x7fff001fee91 = t107;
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
    *(uint8_t*)0x7fff001feecf = t108;
    *(uint8_t*)0x7fff001feece = t109;
    *(uint8_t*)0x7fff001feecd = t110;
    *(uint8_t*)0x7fff001feecc = t111;
    *(uint8_t*)0x7fff001feecb = t112;
    *(uint8_t*)0x7fff001feeca = t113;
    *(uint8_t*)0x7fff001feec9 = t114;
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
    *(uint8_t*)0x7fff001fee27 = t115;
    *(uint8_t*)0x7fff001fee26 = t116;
    *(uint8_t*)0x7fff001fee25 = t117;
    *(uint8_t*)0x7fff001fee24 = t118;
    *(uint8_t*)0x7fff001fee23 = t119;
    *(uint8_t*)0x7fff001fee22 = t120;
    *(uint8_t*)0x7fff001fee21 = t121;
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
    *(uint8_t*)0x7fff001fef2f = t122;
    *(uint8_t*)0x7fff001fef2e = t123;
    *(uint8_t*)0x7fff001fef2d = t124;
    *(uint8_t*)0x7fff001fef2c = t125;
    *(uint8_t*)0x7fff001fef2b = t126;
    *(uint8_t*)0x7fff001fef2a = t127;
    *(uint8_t*)0x7fff001fef29 = t128;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t129;
    *(uint8_t*)0x7fff001fef3e = t130;
    *(uint8_t*)0x7fff001fef3d = t131;
    *(uint8_t*)0x7fff001fef3c = t132;
    *(uint8_t*)0x7fff001fef3b = t133;
    *(uint8_t*)0x7fff001fef3a = t134;
    *(uint8_t*)0x7fff001fef39 = t135;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t136;
    *(uint8_t*)0x7fff001fef46 = t137;
    *(uint8_t*)0x7fff001fef45 = t138;
    *(uint8_t*)0x7fff001fef44 = t139;
    *(uint8_t*)0x7fff001fef43 = t140;
    *(uint8_t*)0x7fff001fef42 = t141;
    *(uint8_t*)0x7fff001fef41 = t142;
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
    *(uint8_t*)0x7fff001fef67 = t143;
    *(uint8_t*)0x7fff001fef66 = t144;
    *(uint8_t*)0x7fff001fef65 = t145;
    *(uint8_t*)0x7fff001fef64 = t146;
    *(uint8_t*)0x7fff001fef63 = t147;
    *(uint8_t*)0x7fff001fef62 = t148;
    *(uint8_t*)0x7fff001fef61 = t149;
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
    *(uint8_t*)0x7fff001fef97 = t150;
    *(uint8_t*)0x7fff001fef96 = t151;
    *(uint8_t*)0x7fff001fef95 = t152;
    *(uint8_t*)0x7fff001fef94 = t153;
    *(uint8_t*)0x7fff001fef93 = t154;
    *(uint8_t*)0x7fff001fef92 = t155;
    *(uint8_t*)0x7fff001fef91 = t156;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t157;
    *(uint8_t*)0x7fff001fef9e = t158;
    *(uint8_t*)0x7fff001fef9d = t159;
    *(uint8_t*)0x7fff001fef9c = t160;
    *(uint8_t*)0x7fff001fef9b = t161;
    *(uint8_t*)0x7fff001fef9a = t162;
    *(uint8_t*)0x7fff001fef99 = t163;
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
    *(uint8_t*)0x7fff001fefb7 = t164;
    *(uint8_t*)0x7fff001fefb6 = t165;
    *(uint8_t*)0x7fff001fefb5 = t166;
    *(uint8_t*)0x7fff001fefb4 = t167;
    *(uint8_t*)0x7fff001fefb3 = t168;
    *(uint8_t*)0x7fff001fefb2 = t169;
    *(uint8_t*)0x7fff001fefb1 = t170;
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

    // 0x1403a0bba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400b7352: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400b7363: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bdb2d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t143;
    *(uint8_t*)0x7fff001fee36 = t144;
    *(uint8_t*)0x7fff001fee35 = t145;
    *(uint8_t*)0x7fff001fee34 = t146;
    *(uint8_t*)0x7fff001fee33 = t147;
    *(uint8_t*)0x7fff001fee32 = t148;
    *(uint8_t*)0x7fff001fee31 = t149;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bdb2ea: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t171;
    *(uint8_t*)0x7fff001fecce = t172;
    *(uint8_t*)0x7fff001feccd = t173;
    *(uint8_t*)0x7fff001feccc = t174;
    *(uint8_t*)0x7fff001feccb = t175;
    *(uint8_t*)0x7fff001fecca = t176;
    *(uint8_t*)0x7fff001fecc9 = t177;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x140bdb2f9: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t178;
    *(uint8_t*)0x7fff001fecae = t179;
    *(uint8_t*)0x7fff001fecad = t180;
    *(uint8_t*)0x7fff001fecac = t181;
    *(uint8_t*)0x7fff001fecab = t182;
    *(uint8_t*)0x7fff001fecaa = t183;
    *(uint8_t*)0x7fff001feca9 = t184;
    *(uint64_t*)0x7fff001feca8 = v2805;

    // 0x140bdb322: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x140bdb336: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v2851;

    // 0x140bdb344: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t185;
    *(uint8_t*)0x7fff001fecc6 = t186;
    *(uint8_t*)0x7fff001fecc5 = t187;
    *(uint8_t*)0x7fff001fecc4 = t188;
    *(uint8_t*)0x7fff001fecc3 = t189;
    *(uint8_t*)0x7fff001fecc2 = t190;
    *(uint8_t*)0x7fff001fecc1 = t191;
    *(uint64_t*)0x7fff001fecc0 = v2870;

    // 0x140bdb358: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x88f55037ba3b9634;

    // 0x140bdb36f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t192;
    *(uint8_t*)0x7fff001fedfe = t193;
    *(uint8_t*)0x7fff001fedfd = t194;
    *(uint8_t*)0x7fff001fedfc = t195;
    *(uint8_t*)0x7fff001fedfb = t196;
    *(uint8_t*)0x7fff001fedfa = t197;
    *(uint8_t*)0x7fff001fedf9 = t198;
    *(uint64_t*)0x7fff001fedf8 = v2918;

    // 0x140bdb38e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t199;
    *(uint8_t*)0x7fff001fed4e = t200;
    *(uint8_t*)0x7fff001fed4d = t201;
    *(uint8_t*)0x7fff001fed4c = t202;
    *(uint8_t*)0x7fff001fed4b = t203;
    *(uint8_t*)0x7fff001fed4a = t204;
    *(uint8_t*)0x7fff001fed49 = t205;
    *(uint64_t*)0x7fff001fed48 = v2961;

    // 0x140bdb39f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xdc;
    *(uint8_t*)0x7fff001fed3e = 0x7b;
    *(uint8_t*)0x7fff001fed3d = 0xd7;
    *(uint8_t*)0x7fff001fed3c = 0xc5;
    *(uint8_t*)0x7fff001fed3b = 0xb9;
    *(uint8_t*)0x7fff001fed3a = 0x69;
    *(uint8_t*)0x7fff001fed39 = 0x8e;
    *(uint64_t*)0x7fff001fed38 = v2990;

    // 0x140bdb3ab: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t206;
    *(uint8_t*)0x7fff001fed76 = t207;
    *(uint8_t*)0x7fff001fed75 = t208;
    *(uint8_t*)0x7fff001fed74 = t209;
    *(uint8_t*)0x7fff001fed73 = t210;
    *(uint8_t*)0x7fff001fed72 = t211;
    *(uint8_t*)0x7fff001fed71 = t212;
    *(uint64_t*)0x7fff001fed70 = v3003;

    // 0x140bdb3b7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t213;
    *(uint8_t*)0x7fff001fed6e = t214;
    *(uint8_t*)0x7fff001fed6d = t215;
    *(uint8_t*)0x7fff001fed6c = t216;
    *(uint8_t*)0x7fff001fed6b = t217;
    *(uint8_t*)0x7fff001fed6a = t218;
    *(uint8_t*)0x7fff001fed69 = t219;
    *(uint64_t*)0x7fff001fed68 = v3016;

    // 0x140bdb3c6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t220;
    *(uint8_t*)0x7fff001fece6 = t221;
    *(uint8_t*)0x7fff001fece5 = t222;
    *(uint8_t*)0x7fff001fece4 = t223;
    *(uint8_t*)0x7fff001fece3 = t224;
    *(uint8_t*)0x7fff001fece2 = t225;
    *(uint8_t*)0x7fff001fece1 = t226;
    *(uint64_t*)0x7fff001fece0 = v3029;

    // 0x140bdb3dd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3044;

    // 0x140bdb3ec: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t227;
    *(uint8_t*)0x7fff001fed66 = t228;
    *(uint8_t*)0x7fff001fed65 = t229;
    *(uint8_t*)0x7fff001fed64 = t230;
    *(uint8_t*)0x7fff001fed63 = t231;
    *(uint8_t*)0x7fff001fed62 = t232;
    *(uint8_t*)0x7fff001fed61 = t233;
    *(uint64_t*)0x7fff001fed60 = v3057;

    // 0x140bdb3fb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3070;

    // 0x140bdb40a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t234;
    *(uint8_t*)0x7fff001fed7e = t235;
    *(uint8_t*)0x7fff001fed7d = t236;
    *(uint8_t*)0x7fff001fed7c = t237;
    *(uint8_t*)0x7fff001fed7b = t238;
    *(uint8_t*)0x7fff001fed7a = t239;
    *(uint8_t*)0x7fff001fed79 = t240;
    *(uint64_t*)0x7fff001fed78 = v3083;

    // 0x140bdb419: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t241;
    *(uint8_t*)0x7fff001fecd6 = t242;
    *(uint8_t*)0x7fff001fecd5 = t243;
    *(uint8_t*)0x7fff001fecd4 = t244;
    *(uint8_t*)0x7fff001fecd3 = t245;
    *(uint8_t*)0x7fff001fecd2 = t246;
    *(uint8_t*)0x7fff001fecd1 = t247;
    *(uint64_t*)0x7fff001fecd0 = v3096;

    // 0x140bdb428: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3109;

    // 0x140bdb437: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t248;
    *(uint8_t*)0x7fff001fed8e = t249;
    *(uint8_t*)0x7fff001fed8d = t250;
    *(uint8_t*)0x7fff001fed8c = t251;
    *(uint8_t*)0x7fff001fed8b = t252;
    *(uint8_t*)0x7fff001fed8a = t253;
    *(uint8_t*)0x7fff001fed89 = t254;
    *(uint64_t*)0x7fff001fed88 = v3122;

    // 0x140bdb446: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t255;
    *(uint8_t*)0x7fff001fecb6 = t256;
    *(uint8_t*)0x7fff001fecb5 = t257;
    *(uint8_t*)0x7fff001fecb4 = t258;
    *(uint8_t*)0x7fff001fecb3 = t259;
    *(uint8_t*)0x7fff001fecb2 = t260;
    *(uint8_t*)0x7fff001fecb1 = t261;
    *(uint64_t*)0x7fff001fecb0 = v3135;

    // 0x140bdb45a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3150;

    // 0x140bdb46e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x4e;
    *(uint8_t*)0x7fff001fedd6 = 0x43;
    *(uint8_t*)0x7fff001fedd5 = 0xf6;
    *(uint8_t*)0x7fff001fedd4 = 0xbb;
    *(uint8_t*)0x7fff001fedd3 = 0xc7;
    *(uint8_t*)0x7fff001fedd2 = 0x94;
    *(uint8_t*)0x7fff001fedd1 = 0x2d;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x140bdb478: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3185;

    // 0x140bdb519: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3246;

    // 0x140bdb576: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3475;

    // 0x140bdb582: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3501;

    // 0x140bdb5cb: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3588;

    // 0x140bdb5df: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3623;

    // 0x140bdb5f0: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v3042;

    // 0x140bdb5f7: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3663;

    // 0x140bdb609: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x140bdb721: mov dword ptr [rbp - 0x10], r15d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140bdb72b: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3719;

    // 0x140bdb735: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xf0007fff;

    // 0x140bdb743: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4064;

    // 0x140bdb750: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x140bdb75c: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4115;

    // 0x140bdb774: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140bdb77d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4166;

    // 0x140bdb799: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4224;

    // 0x140bdb7b4: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfa;

    // 0x140bdb7bd: cmp sil, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x140bdb7c6: cmp sil, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140bdb7e3: cmp bl, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x140bdb7ea: test dil, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x140bdb7f7: cmp r8b, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140bdb801: test dl, 5
    *(bytes<0>*)<sym> = 0x4;

    // 0x140bdb81d: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4442;

    // 0x140bdb830: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4245;

    // 0x140bdb83d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4462;

    // 0x140bdb844: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x140bdb851: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4508;

    // 0x140bdb881: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdb887: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdb8f3: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x140bdb91d: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdb924: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdb941: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdb9b7: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x6006;

    // 0x140bdb9be: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x77203;

    // 0x140bdb9f3: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x1b;

    // 0x140bdb9fc: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x20;

    // 0x140bdba9a: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0xfa294000;

    // 0x140bdbaa3: cmp r11d, esi
    *(bytes<0>*)<sym> = 0xf7594000;

    // 0x140bdbabe: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x2cac7;

    // 0x140bdbb0c: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbb39: cmp dword ptr [rbp - 0x10], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbb59: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbb5f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbb86: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5864;

    // 0x140bdbb99: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5892;

    // 0x140bdbbaf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5925;

    // 0x140bdbbbf: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140bdbbd6: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140bdbbe2: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbd0e: cmp cl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbd14: cmp cl, al
    *(bytes<0>*)<sym> = 0x3;

    // 0x140bdbd98: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbda2: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbdf5: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbe02: cmp dil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbe16: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbe20: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbec2: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdbec9: cmp esi, eax
    *(bytes<0>*)<sym> = 0x9b66;

    // 0x140bdbf0d: cmp ecx, 1
    *(bytes<0>*)<sym> = 0x9b66;

    // 0x140bdbf19: mov dword ptr [rsi + rdx], eax
    *(uint8_t*)0x7fff001fed33 = 0x61;
    *(uint8_t*)0x7fff001fed32 = 0x80;
    *(uint8_t*)0x7fff001fed31 = 0x9b;
    *(uint8_t*)0x7fff001fed30 = 0x67;
    *(uint32_t*)0x7fff001fed30 = 0x61809b67;

    // 0x140bdbf5d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7328;

    // 0x140bdbfad: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7404;

    // 0x140bdc08c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7509;

    // 0x140bdc0b2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v7605;

    // 0x140bdc104: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdc126: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7802;

    // 0x140bdc24c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdc259: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8167;

    // 0x140bdc2b6: add qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = 0x7fff001ff008;

    // 0x140bdc2da: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x14;
    *(uint8_t*)0x7fff001feda1 = 0xff;
    *(uint64_t*)0x7fff001feda0 = v8324;

    // 0x140bdc36d: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8498;

    // 0x140bdc393: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xed90e0f89d8a600;

    // 0x140bdc39a: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8561;

    // 0x140bdc3e1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x3f;
    *(uint8_t*)0x7fff001fedce = 0xfd;
    *(uint8_t*)0x7fff001fedcd = 0x48;
    *(uint8_t*)0x7fff001fedcc = 0xeb;
    *(uint8_t*)0x7fff001fedcb = 0x8a;
    *(uint8_t*)0x7fff001fedca = 0xeb;
    *(uint8_t*)0x7fff001fedc9 = 0xe8;
    *(uint64_t*)0x7fff001fedc8 = v8643;

    // 0x140bdc427: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xdb;
    *(uint8_t*)0x7fff001fed26 = 0x35;
    *(uint8_t*)0x7fff001fed25 = 0x90;
    *(uint8_t*)0x7fff001fed24 = 0x73;
    *(uint8_t*)0x7fff001fed23 = 0xcb;
    *(uint8_t*)0x7fff001fed22 = 0xd;
    *(uint8_t*)0x7fff001fed21 = 0x46;
    *(uint64_t*)0x7fff001fed20 = v8730;

    // 0x140bdc43b: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8764;

    // 0x140bdc4ae: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7856;

    // 0x140bdc678: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9088;

    // 0x140bdc67f: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0xc;

    // 0x140bdc692: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdc6a6: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdc700: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x93;
    *(uint8_t*)0x7fff001fedc6 = 0x7a;
    *(uint8_t*)0x7fff001fedc5 = 0xbf;
    *(uint8_t*)0x7fff001fedc4 = 0x83;
    *(uint8_t*)0x7fff001fedc3 = 0xc4;
    *(uint8_t*)0x7fff001fedc2 = 0xe9;
    *(uint8_t*)0x7fff001fedc1 = 0xec;
    *(uint64_t*)0x7fff001fedc0 = v9662;

    // 0x140bdc71b: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9714;

    // 0x140bdc72c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9732;

    // 0x140bdc785: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xdc;
    *(uint8_t*)0x7fff001fee26 = 0xec;
    *(uint8_t*)0x7fff001fee25 = 0xbd;
    *(uint8_t*)0x7fff001fee24 = 0x18;
    *(uint8_t*)0x7fff001fee23 = 0x65;
    *(uint8_t*)0x7fff001fee22 = 0xba;
    *(uint8_t*)0x7fff001fee21 = 0x35;
    *(uint64_t*)0x7fff001fee20 = v9851;

    // 0x140bdc78d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9784;

    // 0x140bdc7c4: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9793;

    // 0x140bdc7cf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x8a;
    *(uint8_t*)0x7fff001fee1e = 0x30;
    *(uint8_t*)0x7fff001fee1d = 0x93;
    *(uint8_t*)0x7fff001fee1c = 0x17;
    *(uint8_t*)0x7fff001fee1b = 0x3d;
    *(uint8_t*)0x7fff001fee1a = 0x33;
    *(uint8_t*)0x7fff001fee19 = 0x57;
    *(uint64_t*)0x7fff001fee18 = v9969;

    // 0x140bdc80c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10055;

    // 0x140bdc838: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10109;

    // 0x140bdc83f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10127;

    // 0x140bdc850: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10151;

    // 0x140bdc86f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t262;
    *(uint8_t*)0x7fff001fed6e = t263;
    *(uint8_t*)0x7fff001fed6d = t264;
    *(uint8_t*)0x7fff001fed6c = t265;
    *(uint8_t*)0x7fff001fed6b = t266;
    *(uint8_t*)0x7fff001fed6a = t267;
    *(uint8_t*)0x7fff001fed69 = t268;
    *(uint64_t*)0x7fff001fed68 = v10186;

    // 0x140bdc89b: mov r15d, ebx
    *(bytes<0>*)<sym> = t269;

    // 0x140bdc8a3: and r15d, eax
    *(bytes<0>*)<sym> = t270;

    // 0x140bdc8a6: lea edx, [rbx + 1]
    *(bytes<0>*)<sym> = t271;

    // 0x140bdc8a9: and edx, eax
    *(bytes<0>*)<sym> = t272;

    // 0x140bdc8b2: mov ecx, edi
    *(bytes<0>*)<sym> = t273;

    // 0x140bdc8b4: and ecx, eax
    *(bytes<0>*)<sym> = t274;

    // 0x140bdc8b6: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t275;
    *(uint8_t*)0x7fff001fed8a = t276;
    *(uint8_t*)0x7fff001fed89 = t277;
    *(uint32_t*)0x7fff001fed88 = v10267;

    // 0x140bdc8c4: test edx, edx
    *(bytes<0>*)<sym> = v10247;

    // 0x140bdc8c9: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t278;

    // 0x140bdc8df: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t279;

    // 0x140bdc8e9: and esi, eax
    *(bytes<0>*)<sym> = t280;

    // 0x140bdc8eb: add esi, r11d
    *(bytes<0>*)<sym> = t281;

    // 0x140bdc914: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xeb;
    *(uint8_t*)0x7fff001fed9e = 0x36;
    *(uint8_t*)0x7fff001fed9d = 0xfa;
    *(uint8_t*)0x7fff001fed9c = 0xfd;
    *(uint8_t*)0x7fff001fed9b = 0x94;
    *(uint8_t*)0x7fff001fed9a = 0xc5;
    *(uint8_t*)0x7fff001fed99 = 0xec;
    *(uint64_t*)0x7fff001fed98 = v10390;

    // 0x140bdc9a9: lea ecx, [r12 + rbx]
    *(bytes<0>*)<sym> = t282;

    // 0x140bdc9ad: and ecx, r14d
    *(bytes<0>*)<sym> = t283;

    // 0x140bdc9b9: cmp r15d, ecx
    *(bytes<0>*)<sym> = t284;

    // 0x140bdc9c0: add eax, esi
    *(bytes<0>*)<sym> = t285;

    // 0x140bdc9c2: add edi, eax
    *(bytes<0>*)<sym> = t286;

    // 0x140bdc9c4: and r14d, edi
    *(bytes<0>*)<sym> = t287;

    // 0x140bdc9d2: add r12d, r11d
    *(bytes<0>*)<sym> = t288;

    // 0x140bdc9d7: cmp dword ptr [rbp - 0xa8], r14d
    *(bytes<0>*)<sym> = t289;

    // 0x140bdc9e5: test eax, 0xffffff
    *(bytes<0>*)<sym> = t290;

    // 0x140bdc9ee: and r8d, esi
    *(bytes<0>*)<sym> = t291;

    // 0x140bdc9f1: or r8d, edi
    *(bytes<0>*)<sym> = t292;

    // 0x140bdc9f4: add r8d, r12d
    *(bytes<0>*)<sym> = t293;

    // 0x140bdca6d: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdca74: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x140bdcaa6: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdcaad: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdcabd: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x140bdcac7: test ecx, 0xff00001
    *(bytes<0>*)<sym> = 0xff00001;

    // 0x140bdcb08: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11093;

    // 0x140bdcbb4: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdcbcc: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdcbe5: mov qword ptr [r11 + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11313;

    // 0x140bdcc03: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdcc08: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdcc14: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdcc22: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x8a;
    *(uint8_t*)0x7fff001fee46 = 0x30;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0x3d;
    *(uint8_t*)0x7fff001fee42 = 0x33;
    *(uint8_t*)0x7fff001fee41 = 0x57;
    *(uint64_t*)0x7fff001fee40 = v11409;

    // 0x140bdcc2d: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11422;

    // 0x140bdcc39: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
    *(uint64_t*)0x7fff001fee70 = v11435;

    // 0x140bdcc3e: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
    *(uint64_t*)0x7fff001feec8 = v10805;

    // 0x140bdcc4d: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11459;

    // 0x140bdcc55: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v11155;

    // 0x140bdcc5d: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v11175;

    // 0x140bdcc65: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
    *(uint64_t*)0x7fff001fef60 = v11205;

    // 0x140bdcc70: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bdccca: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11615;

    // 0x140bdccea: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11650;

    // 0x140bdcd07: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11685;

    // 0x140bdcd50: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11760;

    // 0x140463366: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x14046336b;

    // 0x140463373: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x140463377;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t322;
    *(uint8_t*)0x7fff001feff6 = t323;
    *(uint8_t*)0x7fff001feff5 = t324;
    *(uint8_t*)0x7fff001feff4 = t325;
    *(uint8_t*)0x7fff001feff3 = t326;
    *(uint8_t*)0x7fff001feff2 = t327;
    *(uint8_t*)0x7fff001feff1 = t328;
    *(uint64_t*)0x7fff001feff0 = v11879;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t329;
    *(uint8_t*)0x7fff001fefee = t330;
    *(uint8_t*)0x7fff001fefed = t331;
    *(uint8_t*)0x7fff001fefec = t332;
    *(uint8_t*)0x7fff001fefeb = t333;
    *(uint8_t*)0x7fff001fefea = t334;
    *(uint8_t*)0x7fff001fefe9 = t335;
    *(uint64_t*)0x7fff001fefe8 = v11887;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t336;
    *(uint8_t*)0x7fff001fefe6 = t337;
    *(uint8_t*)0x7fff001fefe5 = t338;
    *(uint8_t*)0x7fff001fefe4 = t339;
    *(uint8_t*)0x7fff001fefe3 = t340;
    *(uint8_t*)0x7fff001fefe2 = t341;
    *(uint8_t*)0x7fff001fefe1 = t342;
    *(uint64_t*)0x7fff001fefe0 = v11919;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v11917;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd285c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
