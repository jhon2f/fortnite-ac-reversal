# Devirtualized pseudocode — chain bdll_1803b6ba0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b6ba0` |
| seed | `0x8c2702f46b00b77` |
| insns_emulated | `3365` |
| expected_insns | `886` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf74c582c874d4764` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 883 |
| raw mem_writes | 5947 |
| stmts after lifting | 2168 |
| constant-only writes before fold | 1310 |
| constant-only writes after fold  | 1310 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 702 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x5c5897c6460dd94c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf74c582c874d4766
```

## CSE common sub-expressions

```
    t1 = (v3259 - v3002)
    t2 = (v3252 + v3274)
    t3 = (v3301 + v3293)
    t4 = (v3315 - v3002)
    t5 = (v3416 + v3017)
    t6 = (v3431 - v3423)
    t7 = (v3542 - v3423)
    t8 = (v3557 + v3535)
    t9 = (v3433 + v3575)
   t10 = (v3565 - v3579)
   t11 = (v3604 + v3596)
   t12 = (v3433 + v3614)
   t13 = (v3616 - v3579)
   t14 = (v3579 + v3423)
   t15 = (v3709 - v3614)
   t16 = (v3711 + v3689)
   t17 = (v3727 + v3719)
   t18 = (v3696 - v3575)
   t19 = (v3743 + v3836)
   t20 = (v3891 + v3843)
   t21 = (v5749 - v5751)
   t22 = (v5892 + v5751)
   t23 = (v5960 ^ v5962)
   t24 = (v5971 - v5951)
   t25 = (v5973 + v5981)
   t26 = (v6002 + v5951)
   t27 = (v6072 - v6006)
   t28 = (v6074 + v5981)
   t29 = (v6092 ^ v5962)
   t30 = (v5964 - v5962)
   t31 = (v6167 - v6161)
   t32 = (v6055 ^ v5962)
   t33 = (v6198 + v6143)
   t34 = (v6226 - v6207)
   t35 = (v6353 - v6006)
   t36 = (v6363 + v6371)
   t37 = (v6418 - v6006)
   t38 = (v6420 + v6411)
   t39 = (v6460 + v6452)
   t40 = (v6494 + v6486)
   t41 = (v6543 - v6535)
   t42 = (v6593 - v6535)
   t43 = (v6411 + v3274)
   t44 = (v6662 + v6654)
   t45 = (v6585 - v6695)
   t46 = (v6736 - v6738)
   t47 = (v6748 + v6738)
   t48 = (v6868 - v6870)
   t49 = -(v6912)
   t50 = (v7458 * v7456)
   t51 = (v7464 >> 0x20)
   t52 = (v7473 >> 0x3c)
   t53 = (v7466 >> (zext<64>(extract<7:0>(v7475)) & 0x3f))
   t54 = (v7482 ^ v7460)
   t55 = (v7491 * v7456)
   t56 = (v7498 ^ v7454)
   t57 = (v7509 * v7502)
   t58 = -(v7511)
   t59 = (v7527 * v7502)
   t60 = -(v7529)
   t61 = (v7545 * v7502)
   t62 = -(v7547)
   t63 = (v7563 * v7502)
   t64 = (v7569 ^ v7454)
   t65 = (v7571 ^ v7565)
   t66 = (v7585 * v7502)
   t67 = (v7591 - v7587)
   t68 = extract<63:56>(v2059)
   t69 = extract<55:48>(v2059)
   t70 = extract<47:40>(v2059)
   t71 = extract<39:32>(v2059)
   t72 = extract<31:24>(v2059)
   t73 = extract<23:16>(v2059)
   t74 = extract<15:8>(v2059)
   t75 = extract<63:56>(v2050)
   t76 = extract<55:48>(v2050)
   t77 = extract<47:40>(v2050)
   t78 = extract<39:32>(v2050)
   t79 = extract<31:24>(v2050)
   t80 = extract<23:16>(v2050)
   t81 = extract<15:8>(v2050)
   t82 = extract<63:56>(v2056)
   t83 = extract<55:48>(v2056)
   t84 = extract<47:40>(v2056)
   t85 = extract<39:32>(v2056)
   t86 = extract<31:24>(v2056)
   t87 = extract<23:16>(v2056)
   t88 = extract<15:8>(v2056)
   t89 = extract<63:56>(v2048)
   t90 = extract<55:48>(v2048)
   t91 = extract<47:40>(v2048)
   t92 = extract<39:32>(v2048)
   t93 = extract<31:24>(v2048)
   t94 = extract<23:16>(v2048)
   t95 = extract<15:8>(v2048)
   t96 = extract<63:56>(v2049)
   t97 = extract<55:48>(v2049)
   t98 = extract<47:40>(v2049)
   t99 = extract<39:32>(v2049)
  t100 = extract<31:24>(v2049)
  t101 = extract<23:16>(v2049)
  t102 = extract<15:8>(v2049)
  t103 = extract<63:56>(v2055)
  t104 = extract<55:48>(v2055)
  t105 = extract<47:40>(v2055)
  t106 = extract<39:32>(v2055)
  t107 = extract<31:24>(v2055)
  t108 = extract<23:16>(v2055)
  t109 = extract<15:8>(v2055)
  t110 = extract<63:56>(v2054)
  t111 = extract<55:48>(v2054)
  t112 = extract<47:40>(v2054)
  t113 = extract<39:32>(v2054)
  t114 = extract<31:24>(v2054)
  t115 = extract<23:16>(v2054)
  t116 = extract<15:8>(v2054)
  t117 = extract<63:56>(v2051)
  t118 = extract<55:48>(v2051)
  t119 = extract<47:40>(v2051)
  t120 = extract<39:32>(v2051)
  t121 = extract<31:24>(v2051)
  t122 = extract<23:16>(v2051)
  t123 = extract<15:8>(v2051)
  t124 = extract<63:56>(v2247)
  t125 = extract<55:48>(v2247)
  t126 = extract<47:40>(v2247)
  t127 = extract<39:32>(v2247)
  t128 = extract<31:24>(v2247)
  t129 = extract<23:16>(v2247)
  t130 = extract<15:8>(v2247)
  t131 = extract<63:56>(v2058)
  t132 = extract<55:48>(v2058)
  t133 = extract<47:40>(v2058)
  t134 = extract<39:32>(v2058)
  t135 = extract<31:24>(v2058)
  t136 = extract<23:16>(v2058)
  t137 = extract<15:8>(v2058)
  t138 = extract<63:56>(v2053)
  t139 = extract<55:48>(v2053)
  t140 = extract<47:40>(v2053)
  t141 = extract<39:32>(v2053)
  t142 = extract<31:24>(v2053)
  t143 = extract<23:16>(v2053)
  t144 = extract<15:8>(v2053)
  t145 = extract<63:56>(v2057)
  t146 = extract<55:48>(v2057)
  t147 = extract<47:40>(v2057)
  t148 = extract<39:32>(v2057)
  t149 = extract<31:24>(v2057)
  t150 = extract<23:16>(v2057)
  t151 = extract<15:8>(v2057)
  t152 = extract<63:56>(v2950)
  t153 = extract<55:48>(v2950)
  t154 = extract<47:40>(v2950)
  t155 = extract<39:32>(v2950)
  t156 = extract<31:24>(v2950)
  t157 = extract<23:16>(v2950)
  t158 = extract<15:8>(v2950)
  t159 = extract<63:56>(v2976)
  t160 = extract<55:48>(v2976)
  t161 = extract<47:40>(v2976)
  t162 = extract<39:32>(v2976)
  t163 = extract<31:24>(v2976)
  t164 = extract<23:16>(v2976)
  t165 = extract<15:8>(v2976)
  t166 = extract<63:56>(v2989)
  t167 = extract<55:48>(v2989)
  t168 = extract<47:40>(v2989)
  t169 = extract<39:32>(v2989)
  t170 = extract<31:24>(v2989)
  t171 = extract<23:16>(v2989)
  t172 = extract<15:8>(v2989)
  t173 = extract<63:56>(v3004)
  t174 = extract<55:48>(v3004)
  t175 = extract<47:40>(v3004)
  t176 = extract<39:32>(v3004)
  t177 = extract<31:24>(v3004)
  t178 = extract<23:16>(v3004)
  t179 = extract<15:8>(v3004)
  t180 = extract<63:56>(v3021)
  t181 = extract<55:48>(v3021)
  t182 = extract<47:40>(v3021)
  t183 = extract<39:32>(v3021)
  t184 = extract<31:24>(v3021)
  t185 = extract<23:16>(v3021)
  t186 = extract<15:8>(v3021)
  t187 = extract<63:56>(v3002)
  t188 = extract<55:48>(v3002)
  t189 = extract<47:40>(v3002)
  t190 = extract<39:32>(v3002)
  t191 = extract<31:24>(v3002)
  t192 = extract<23:16>(v3002)
  t193 = extract<15:8>(v3002)
  t194 = extract<63:56>(v3274)
  t195 = extract<55:48>(v3274)
  t196 = extract<47:40>(v3274)
  t197 = extract<39:32>(v3274)
  t198 = extract<31:24>(v3274)
  t199 = extract<23:16>(v3274)
  t200 = extract<15:8>(v3274)
  t201 = extract<63:56>(v3017)
  t202 = extract<55:48>(v3017)
  t203 = extract<47:40>(v3017)
  t204 = extract<39:32>(v3017)
  t205 = extract<31:24>(v3017)
  t206 = extract<23:16>(v3017)
  t207 = extract<15:8>(v3017)
  t208 = extract<63:56>(v5834)
  t209 = extract<55:48>(v5834)
  t210 = extract<47:40>(v5834)
  t211 = extract<39:32>(v5834)
  t212 = extract<31:24>(v5834)
  t213 = extract<23:16>(v5834)
  t214 = extract<15:8>(v5834)
  t215 = extract<63:56>(v5896)
  t216 = extract<55:48>(v5896)
  t217 = extract<47:40>(v5896)
  t218 = extract<39:32>(v5896)
  t219 = extract<31:24>(v5896)
  t220 = extract<23:16>(v5896)
  t221 = extract<15:8>(v5896)
  t222 = extract<63:56>(v6094)
  t223 = extract<55:48>(v6094)
  t224 = extract<47:40>(v6094)
  t225 = extract<39:32>(v6094)
  t226 = extract<31:24>(v6094)
  t227 = extract<23:16>(v6094)
  t228 = extract<15:8>(v6094)
  t229 = extract<63:56>(v6116)
  t230 = extract<55:48>(v6116)
  t231 = extract<47:40>(v6116)
  t232 = extract<39:32>(v6116)
  t233 = extract<31:24>(v6116)
  t234 = extract<23:16>(v6116)
  t235 = extract<15:8>(v6116)
  t236 = extract<63:56>(v6175)
  t237 = extract<55:48>(v6175)
  t238 = extract<47:40>(v6175)
  t239 = extract<39:32>(v6175)
  t240 = extract<31:24>(v6175)
  t241 = extract<23:16>(v6175)
  t242 = extract<15:8>(v6175)
  t243 = extract<63:56>(v6207)
  t244 = extract<55:48>(v6207)
  t245 = extract<47:40>(v6207)
  t246 = extract<39:32>(v6207)
  t247 = extract<31:24>(v6207)
  t248 = extract<23:16>(v6207)
  t249 = extract<15:8>(v6207)
  t250 = extract<63:56>(v6510)
  t251 = extract<55:48>(v6510)
  t252 = extract<47:40>(v6510)
  t253 = extract<39:32>(v6510)
  t254 = extract<31:24>(v6510)
  t255 = extract<23:16>(v6510)
  t256 = extract<15:8>(v6510)
  t257 = extract<63:56>(v6635)
  t258 = extract<55:48>(v6635)
  t259 = extract<47:40>(v6635)
  t260 = extract<39:32>(v6635)
  t261 = extract<31:24>(v6635)
  t262 = extract<23:16>(v6635)
  t263 = extract<15:8>(v6635)
  t264 = extract<63:56>(v6676)
  t265 = extract<55:48>(v6676)
  t266 = extract<47:40>(v6676)
  t267 = extract<39:32>(v6676)
  t268 = extract<31:24>(v6676)
  t269 = extract<23:16>(v6676)
  t270 = extract<15:8>(v6676)
  t271 = extract<63:56>(v6717)
  t272 = extract<55:48>(v6717)
  t273 = extract<47:40>(v6717)
  t274 = extract<39:32>(v6717)
  t275 = extract<31:24>(v6717)
  t276 = extract<23:16>(v6717)
  t277 = extract<15:8>(v6717)
  t278 = extract<63:56>(v6752)
  t279 = extract<55:48>(v6752)
  t280 = extract<47:40>(v6752)
  t281 = extract<39:32>(v6752)
  t282 = extract<31:24>(v6752)
  t283 = extract<23:16>(v6752)
  t284 = extract<15:8>(v6752)
  t285 = extract<63:56>(v6940)
  t286 = extract<55:48>(v6940)
  t287 = extract<47:40>(v6940)
  t288 = extract<39:32>(v6940)
  t289 = extract<31:24>(v6940)
  t290 = extract<23:16>(v6940)
  t291 = extract<15:8>(v6940)
  t292 = extract<63:56>(v7330)
  t293 = extract<55:48>(v7330)
  t294 = extract<47:40>(v7330)
  t295 = extract<39:32>(v7330)
  t296 = extract<31:24>(v7330)
  t297 = extract<23:16>(v7330)
  t298 = extract<15:8>(v7330)
  t299 = extract<63:56>(v7334)
  t300 = extract<55:48>(v7334)
  t301 = extract<47:40>(v7334)
  t302 = extract<39:32>(v7334)
  t303 = extract<31:24>(v7334)
  t304 = extract<23:16>(v7334)
  t305 = extract<15:8>(v7334)
  t306 = extract<63:56>(v7350)
  t307 = extract<55:48>(v7350)
  t308 = extract<47:40>(v7350)
  t309 = extract<39:32>(v7350)
  t310 = extract<31:24>(v7350)
  t311 = extract<23:16>(v7350)
  t312 = extract<15:8>(v7350)
  t313 = extract<63:56>(v7308)
  t314 = extract<55:48>(v7308)
  t315 = extract<47:40>(v7308)
  t316 = extract<39:32>(v7308)
  t317 = extract<31:24>(v7308)
  t318 = extract<23:16>(v7308)
  t319 = extract<15:8>(v7308)
  t320 = extract<63:56>(v7342)
  t321 = extract<55:48>(v7342)
  t322 = extract<47:40>(v7342)
  t323 = extract<39:32>(v7342)
  t324 = extract<31:24>(v7342)
  t325 = extract<23:16>(v7342)
  t326 = extract<15:8>(v7342)
  t327 = extract<7:0>(v7587)
  t328 = (0x2 * extract<7:0>(v7587))
  t329 = (0x3 * extract<7:0>(v7587))
  t330 = (0x4 * extract<7:0>(v7587))
  t331 = (0x5 * extract<7:0>(v7587))
  t332 = (0x6 * extract<7:0>(v7587))
  t333 = (0x7 * extract<7:0>(v7587))
  t334 = (0x8 * extract<7:0>(v7587))
  t335 = (0x9 * extract<7:0>(v7587))
  t336 = (0xa * extract<7:0>(v7587))
  t337 = (0xb * extract<7:0>(v7587))
  t338 = (0xc * extract<7:0>(v7587))
  t339 = (0xd * extract<7:0>(v7587))
  t340 = (0xe * extract<7:0>(v7587))
  t341 = (0xf * extract<7:0>(v7587))
  t342 = (0x10 * extract<7:0>(v7587))
  t343 = (0x11 * extract<7:0>(v7587))
  t344 = (0x12 * extract<7:0>(v7587))
  t345 = (0x13 * extract<7:0>(v7587))
  t346 = (0x14 * extract<7:0>(v7587))
  t347 = (0x15 * extract<7:0>(v7587))
  t348 = (0x16 * extract<7:0>(v7587))
  t349 = (0x17 * extract<7:0>(v7587))
  t350 = (0x18 * extract<7:0>(v7587))
  t351 = (0x19 * extract<7:0>(v7587))
  t352 = (0x1a * extract<7:0>(v7587))
  t353 = (0x1b * extract<7:0>(v7587))
  t354 = (0x1c * extract<7:0>(v7587))
  t355 = (0x1d * extract<7:0>(v7587))
  t356 = (0x1e * extract<7:0>(v7587))
  t357 = (0x1f * extract<7:0>(v7587))
  t358 = (0x20 * extract<7:0>(v7587))
  t359 = (0x21 * extract<7:0>(v7587))
  t360 = (0x22 * extract<7:0>(v7587))
  t361 = (0x23 * extract<7:0>(v7587))
  t362 = (0x24 * extract<7:0>(v7587))
  t363 = (0x25 * extract<7:0>(v7587))
  t364 = (0x26 * extract<7:0>(v7587))
  t365 = (0x27 * extract<7:0>(v7587))
  t366 = (0x28 * extract<7:0>(v7587))
  t367 = (0x29 * extract<7:0>(v7587))
  t368 = (0x2a * extract<7:0>(v7587))
  t369 = (0x2b * extract<7:0>(v7587))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18016fefb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a80dd2: mov rbp, rsp
    rbp = v2770;

    // 0x180a80ddc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a80de7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180a80def: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180a80e0e: mov rdx, rcx
    rdx = v2820;

    // 0x180a80e62: imul rdi, rdx
    rdi = v2840;

    // 0x180a80e86: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a80e8f: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180a80e9b: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180a80ea4: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180a80eb3: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x180a80ebb: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180a80ec7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180a80ed7: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180a80ee3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180a80f0a: mov rdi, rcx
    rdi = v2820;

    // 0x180a80f1d: imul r8, rdx
    r8 = v3081;

    // 0x180a80f31: mov rsi, qword ptr [rdi + rsi]
    rsi = v2942;

    // 0x180a80f49: mov rdi, rcx
    rdi = v2820;

    // 0x180a80f5c: imul r8, rdx
    r8 = v3145;

    // 0x180a80f70: mov rsi, qword ptr [rdi + rsi]
    rsi = v2942;

    // 0x180a80f95: imul rdi, rdx
    rdi = v3207;

    // 0x180a80fa9: mov rcx, qword ptr [rcx + rsi]
    rcx = v2942;

    // 0x180a80fc1: mov rdx, r10
    rdx = v2805;

    // 0x180a80fc4: mov r14, r10
    r14 = v2805;

    // 0x180a80fce: sub rdx, rbx
    rdx = t1;

    // 0x180a80fd8: add rcx, rdx
    rcx = t2;

    // 0x180a80fe5: add rdx, rcx
    rdx = t3;

    // 0x180a80ff3: sub rcx, rbx
    rcx = t4;

    // 0x180a80ff6: sub rcx, rdx
    rcx = v3317;

    // 0x180a80ff9: add rdx, rbx
    rdx = v3002;

    // 0x180a81030: mov rdi, rsi
    rdi = v3345;

    // 0x180a81036: lea r8, [rsi + rcx]
    r8 = v3377;

    // 0x180a8103a: mov rbx, rsi
    rbx = v3345;

    // 0x180a81054: add rsi, rax
    rsi = t5;

    // 0x180a81061: sub rdx, rsi
    rdx = t6;

    // 0x180a81064: mov r10, rbx
    r10 = v3394;

    // 0x180a8107b: mov rdi, r9
    rdi = v3019;

    // 0x180a81082: mov r8, rbx
    r8 = v3394;

    // 0x180a810a2: mov rdi, r14
    rdi = v3261;

    // 0x180a810a5: mov r9, r14
    r9 = v3261;

    // 0x180a810af: sub rdi, rsi
    rdi = t7;

    // 0x180a810b2: add rdi, rcx
    rdi = t8;

    // 0x180a810c0: lea r8, [rdx + rcx]
    r8 = t9;

    // 0x180a810c4: imul r8, r10
    r8 = v3577;

    // 0x180a810c8: mov rbx, r10
    rbx = v3573;

    // 0x180a810cf: sub rdi, r8
    rdi = t10;

    // 0x180a810dc: add r10, rdi
    r10 = t11;

    // 0x180a810e6: add rdx, rdi
    rdx = t12;

    // 0x180a810e9: sub rdx, r8
    rdx = t13;

    // 0x180a810ec: add r8, rsi
    r8 = t14;

    // 0x180a810f3: sub rdx, r10
    rdx = v3624;

    // 0x180a810f6: add r8, r10
    r8 = v3632;

    // 0x180a81101: add r8, rdx
    r8 = v3652;

    // 0x180a8111f: mov r10, rax
    r10 = v3017;

    // 0x180a81129: mov rsi, rax
    rsi = v3017;

    // 0x180a8112c: sub rsi, rdi
    rsi = t15;

    // 0x180a8112f: add rsi, rdx
    rsi = t16;

    // 0x180a8113c: add rdx, rsi
    rdx = t17;

    // 0x180a81147: sub r10, rcx
    r10 = t18;

    // 0x180a8114a: mov rax, rcx
    rax = v3575;

    // 0x180a8114d: sub rax, r14
    rax = v3751;

    // 0x180a81150: mov rdx, rbx
    rdx = v3583;

    // 0x180a81153: imul rdx, rax
    rdx = v3753;

    // 0x180a8116b: sub rcx, r14
    rcx = v3787;

    // 0x180a8116e: mov r9, r14
    r9 = v3685;

    // 0x180a81195: add r10, rcx
    r10 = t19;

    // 0x180a811a2: mov r14, r8
    r14 = v3741;

    // 0x180a811ac: mov rcx, r14
    rcx = v3862;

    // 0x180a811b3: mov r11, r14
    r11 = v3862;

    // 0x180a811c7: add rdi, r10
    rdi = t20;

    // 0x180a811db: mov r14, r8
    r14 = v3741;

    // 0x180a811e5: mov rcx, r14
    rcx = v3923;

    // 0x180a811ec: mov r10, r14
    r10 = v3923;

    // 0x180a8120a: mov r14, r8
    r14 = v3741;

    // 0x180a8121b: mov rcx, r14
    rcx = v3992;

    // 0x180a81222: mov r15, r14
    r15 = v3992;

    // 0x180a81258: lea r10, [rdx + r9]
    r10 = v3763;

    // 0x180a8125c: add r10, rsi
    r10 = v4072;

    // 0x180a81271: mov r15, r8
    r15 = v3741;

    // 0x180a8127b: mov rcx, r15
    rcx = v4109;

    // 0x180a81289: mov r12, r15
    r12 = v4109;

    // 0x180a812bf: add rax, rdi
    rax = v4207;

    // 0x180a812c2: sub rax, rsi
    rax = v4211;

    // 0x180a812d8: mov rdi, r11
    rdi = v4231;

    // 0x180a812db: xor rdi, rax
    rdi = v4233;

    // 0x180a812e2: mov rcx, rdi
    rcx = v4244;

    // 0x180a812e9: mov rsi, rdi
    rsi = v4244;

    // 0x180a812f0: shr rsi, cl
    rsi = v4259;

    // 0x180a812fd: mov rbx, r11
    rbx = v4231;

    // 0x180a81300: xor rbx, r10
    rbx = v4273;

    // 0x180a81307: mov rcx, rbx
    rcx = v4284;

    // 0x180a8130e: mov rdx, rbx
    rdx = v4284;

    // 0x180a81340: mov rdi, r11
    rdi = v4231;

    // 0x180a81343: xor rdi, rsi
    rdi = v4352;

    // 0x180a8134a: mov rcx, rdi
    rcx = v4363;

    // 0x180a81351: mov r10, rdi
    r10 = v4363;

    // 0x180a8137c: mov r10, r11
    r10 = v4231;

    // 0x180a8137f: xor r10, rsi
    r10 = v4419;

    // 0x180a81386: mov rcx, r10
    rcx = v4430;

    // 0x180a8138d: mov rbx, r10
    rbx = v4430;

    // 0x180a813c1: mov r10, r11
    r10 = v4231;

    // 0x180a813c4: xor r10, rdi
    r10 = v4502;

    // 0x180a813cb: mov rcx, r10
    rcx = v4513;

    // 0x180a813d2: mov rbx, r10
    rbx = v4513;

    // 0x180a8140f: sub r15, rax
    r15 = v4596;

    // 0x180a81412: imul r15, qword ptr [rbp - 0x60]
    r15 = v4598;

    // 0x180a81417: add r15, rax
    r15 = v4606;

    // 0x180a81424: mov r9, qword ptr [rbp - 0x18]
    r9 = v3034;

    // 0x180a81428: mov rdx, r9
    rdx = v4620;

    // 0x180a8142b: xor rdx, rdi
    rdx = v4618;

    // 0x180a81432: mov rcx, rdx
    rcx = v4631;

    // 0x180a81439: mov rax, rdx
    rax = v4631;

    // 0x180a81450: mov r14, r9
    r14 = v4620;

    // 0x180a81453: xor r14, rbx
    r14 = v4667;

    // 0x180a8145a: mov rcx, r14
    rcx = v4678;

    // 0x180a81461: mov rdx, r14
    rdx = v4678;

    // 0x180a81483: mov rbx, r9
    rbx = v4620;

    // 0x180a81486: xor rbx, rdi
    rbx = v4729;

    // 0x180a8148d: mov rcx, rbx
    rcx = v4740;

    // 0x180a81494: mov r14, rbx
    r14 = v4740;

    // 0x180a814cd: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x180a814f9: mov r14, r9
    r14 = v4620;

    // 0x180a814fc: xor r14, rdi
    r14 = v4870;

    // 0x180a81503: mov rcx, r14
    rcx = v4881;

    // 0x180a8150a: mov r12, r14
    r12 = v4881;

    // 0x180a81541: xor r9, rdi
    r9 = v4955;

    // 0x180a81548: mov rcx, r9
    rcx = v4964;

    // 0x180a8154f: mov r12, r9
    r12 = v4964;

    // 0x180a81573: mov r9, r12
    r9 = v5022;

    // 0x180a81579: sub r9, r8
    r9 = v5042;

    // 0x180a81586: mov rdx, r11
    rdx = v4231;

    // 0x180a81589: mov r12, r11
    r12 = v4231;

    // 0x180a8158c: xor r12, r14
    r12 = v5058;

    // 0x180a81593: mov rcx, r12
    rcx = v5071;

    // 0x180a8159a: mov rbx, r12
    rbx = v5071;

    // 0x180a815c2: mov r12, r11
    r12 = v4231;

    // 0x180a815c5: xor r12, r9
    r12 = v5121;

    // 0x180a815cc: mov rcx, r12
    rcx = v5132;

    // 0x180a815d3: mov r14, r12
    r14 = v5132;

    // 0x180a815fe: mov r12, r11
    r12 = v4231;

    // 0x180a81601: xor r12, rbx
    r12 = v5188;

    // 0x180a81608: mov rcx, r12
    rcx = v5199;

    // 0x180a8160f: mov r13, r12
    r13 = v5199;

    // 0x180a81634: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x180a8163a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2865;

    // 0x180a81645: add r12, r15
    r12 = v4610;

    // 0x180a81673: mov rax, r11
    rax = v4231;

    // 0x180a8167d: xor rax, r9
    rax = v5318;

    // 0x180a81684: mov rcx, rax
    rcx = v5340;

    // 0x180a8168b: mov r11, rax
    r11 = v5340;

    // 0x180a816cd: xor rdx, rax
    rdx = v5428;

    // 0x180a816d4: mov rcx, rdx
    rcx = v5437;

    // 0x180a816db: mov r9, rdx
    r9 = v5437;

    // 0x180a816f6: mov rax, r9
    rax = v5477;

    // 0x180a816fc: sub rax, r8
    rax = v5497;

    // 0x180a816ff: sub rax, rsi
    rax = v5505;

    // 0x180a81702: sub rax, r13
    rax = v5513;

    // 0x180a81712: mov r9, qword ptr [rbp - 0x58]
    r9 = v4181;

    // 0x180a81723: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3741;

    // 0x180a81731: mov rcx, r11
    rcx = v5559;

    // 0x180a81738: mov rbx, r11
    rbx = v5559;

    // 0x180a81750: sub rbx, r8
    rbx = v5606;

    // 0x180a81753: sub rbx, rsi
    rbx = v5614;

    // 0x180a81756: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5410;

    // 0x180a81761: sub rbx, r13
    rbx = v5622;

    // 0x180a81764: sub rbx, r14
    rbx = v5636;

    // 0x180a8177b: add r12, r13
    r12 = v5662;

    // 0x180a8177e: add r12, r14
    r12 = v5670;

    // 0x180a81792: mov r11, r9
    r11 = v5541;

    // 0x180a81799: add rcx, rax
    rcx = v5688;

    // 0x180a8179c: mov rdi, rcx
    rdi = v5713;

    // 0x180a817aa: mov r13, qword ptr [rbp - 8]
    r13 = v2807;

    // 0x180a817b3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2950;

    // 0x180a817b7: mov rax, rbx
    rax = v5747;

    // 0x180a817ba: mov r8, qword ptr [rbp - 0x40]
    r8 = v3175;

    // 0x180a817be: sub rax, r8
    rax = t21;

    // 0x180a817c1: or rdx, qword ptr [rbp - 0xa8]
    rdx = v5292;

    // 0x180a817c8: mov r9, rdx
    r9 = v5761;

    // 0x180a817e5: or rsi, r9
    rsi = v5813;

    // 0x180a817e8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3004;

    // 0x180a817ec: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3685;

    // 0x180a817f3: sub rcx, r14
    rcx = v5822;

    // 0x180a817f6: imul rcx, rsi
    rcx = v5826;

    // 0x180a817fe: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3019;

    // 0x180a81802: sub rcx, qword ptr [rbp - 0xd0]
    rcx = v5849;

    // 0x180a81809: imul rcx, rsi
    rcx = v5851;

    // 0x180a81811: or rsi, r11
    rsi = v5815;

    // 0x180a81818: imul rax, rsi
    rax = v5753;

    // 0x180a8181c: add rax, r8
    rax = t22;

    // 0x180a8181f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x180a81837: mov rcx, r13
    rcx = v5741;

    // 0x180a81857: mov rdx, rcx
    rdx = v5930;

    // 0x180a8185a: mov r10, r13
    r10 = v5941;

    // 0x180a8185d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3021;

    // 0x180a81861: xor r10, rcx
    r10 = t23;

    // 0x180a81864: mov r9, r10
    r9 = v5964;

    // 0x180a81867: sub r9, rax
    r9 = t24;

    // 0x180a81874: add r9, r12
    r9 = t25;

    // 0x180a81877: mov r11, qword ptr [rbp - 0x60]
    r11 = v3573;

    // 0x180a8187b: mov r15, qword ptr [rbp - 0x38]
    r15 = v4574;

    // 0x180a8187f: or r15, r11
    r15 = v5991;

    // 0x180a81882: imul r9, r15
    r9 = v5983;

    // 0x180a81886: add r9, rax
    r9 = t26;

    // 0x180a818c1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4829;

    // 0x180a818c5: or rsi, qword ptr [rbp - 0xb0]
    rsi = v4993;

    // 0x180a818cc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2976;

    // 0x180a818d0: sub rdx, r9
    rdx = t27;

    // 0x180a818d3: add rdx, r12
    rdx = t28;

    // 0x180a818d6: mov r12, rdx
    r12 = v6082;

    // 0x180a818d9: mov rdx, rax
    rdx = v6025;

    // 0x180a818dc: xor rdx, rcx
    rdx = t29;

    // 0x180a818e3: mov rax, rbx
    rax = v5747;

    // 0x180a818e6: mov r8, r14
    r8 = v5824;

    // 0x180a818e9: sub rax, r14
    rax = v6112;

    // 0x180a818f0: sub r10, rcx
    r10 = t30;

    // 0x180a818f3: imul r10, r15
    r10 = v6135;

    // 0x180a818f7: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4231;

    // 0x180a818fe: sub r13, rbx
    r13 = v5941;

    // 0x180a81901: imul r13, r15
    r13 = v6149;

    // 0x180a81905: imul r15, rax
    r15 = v6116;

    // 0x180a81909: mov r14, qword ptr [rbp - 0x90]
    r14 = v2989;

    // 0x180a81910: sub r14, r8
    r14 = v6165;

    // 0x180a81913: sub r14, r15
    r14 = t31;

    // 0x180a81921: mov rax, rcx
    rax = v5962;

    // 0x180a81924: xor rdi, rcx
    rdi = t32;

    // 0x180a81927: add rax, r10
    rax = t33;

    // 0x180a8192e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3237;

    // 0x180a81935: sub rcx, rax
    rcx = t34;

    // 0x180a81943: add r13, rbx
    r13 = v6157;

    // 0x180a8194a: mov rax, qword ptr [rbp - 0x18]
    rax = v3034;

    // 0x180a81959: mov rcx, rsi
    rcx = v6065;

    // 0x180a8196c: imul rax, r11
    rax = v6299;

    // 0x180a81989: mov r11, rcx
    r11 = v6295;

    // 0x180a81990: mov r8, rdx
    r8 = v6094;

    // 0x180a81993: sub r8, r9
    r8 = t35;

    // 0x180a81996: sub r8, r11
    r8 = v6355;

    // 0x180a819a3: add r8, rcx
    r8 = t36;

    // 0x180a819a6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5292;

    // 0x180a819b1: sub r12, r11
    r12 = v6090;

    // 0x180a819b4: sub r12, r8
    r12 = v6387;

    // 0x180a819b7: mov r13, qword ptr [rbp - 0x98]
    r13 = v5410;

    // 0x180a819d0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3261;

    // 0x180a819d7: sub rdx, r9
    rdx = t37;

    // 0x180a819da: add rdx, rbx
    rdx = t38;

    // 0x180a819dd: sub rdx, r11
    rdx = v6428;

    // 0x180a819e0: sub rdx, r8
    rdx = v6436;

    // 0x180a819e3: sub rdx, r12
    rdx = v6444;

    // 0x180a819f0: add rax, rdx
    rax = t39;

    // 0x180a819f3: add r11, r9
    r11 = v6006;

    // 0x180a819f6: add r11, r8
    r11 = v6470;

    // 0x180a819f9: add r11, r12
    r11 = v6478;

    // 0x180a81a06: add rdx, r11
    rdx = t40;

    // 0x180a81a09: mov r9, qword ptr [rbp - 0x58]
    r9 = v5541;

    // 0x180a81a11: add rdx, rax
    rdx = v6496;

    // 0x180a81a14: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180a81a20: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3685;

    // 0x180a81a27: lea rax, [r15 + r8]
    rax = v6161;

    // 0x180a81a2b: add r15, r14
    r15 = v6161;

    // 0x180a81a2e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6116;

    // 0x180a81a32: sub rcx, r15
    rcx = t41;

    // 0x180a81a39: mov r11, rsi
    r11 = v6381;

    // 0x180a81a3c: add r14, rcx
    r14 = v6553;

    // 0x180a81a3f: add rax, r14
    rax = v6533;

    // 0x180a81a42: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6175;

    // 0x180a81a49: sub rsi, r14
    rsi = v6575;

    // 0x180a81a4c: sub rdi, r8
    rdi = v6200;

    // 0x180a81a4f: mov rdx, rdi
    rdx = v6585;

    // 0x180a81a52: sub rdx, r15
    rdx = t42;

    // 0x180a81a55: sub rdx, rcx
    rdx = v6595;

    // 0x180a81a5c: add rax, rsi
    rax = v6567;

    // 0x180a81a5f: sub rdx, rsi
    rdx = v6603;

    // 0x180a81a66: add rdx, rax
    rdx = v6615;

    // 0x180a81a71: add rbx, qword ptr [rbp - 0x118]
    rbx = t43;

    // 0x180a81a82: add rax, rbx
    rax = t44;

    // 0x180a81a89: add rax, qword ptr [rbp - 0x110]
    rax = v3002;

    // 0x180a81a98: mov rax, qword ptr [rbp - 0x78]
    rax = v5834;

    // 0x180a81a9c: add r8, rax
    r8 = v6695;

    // 0x180a81a9f: sub rdi, rax
    rdi = t45;

    // 0x180a81aa6: add rdi, r8
    rdi = v6697;

    // 0x180a81ab1: mov rax, qword ptr [rbp - 0x108]
    rax = v3017;

    // 0x180a81ab8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3111;

    // 0x180a81abf: sub rax, rcx
    rax = t46;

    // 0x180a81ac2: imul rax, qword ptr [rbp - 0x48]
    rax = v6740;

    // 0x180a81ac7: add rax, rcx
    rax = t47;

    // 0x180a81ad2: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2792;

    // 0x180a81ad9: mov rcx, r8
    rcx = v6771;

    // 0x180a81adc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4231;

    // 0x180a81ae3: sub rcx, rdx
    rcx = v6773;

    // 0x180a81afe: add rax, rdx
    rax = v6775;

    // 0x180a81b01: mov rcx, rdx
    rcx = v6775;

    // 0x180a81b04: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3345;

    // 0x180a81b0b: sub rcx, rdx
    rcx = v6815;

    // 0x180a81b0e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5859;

    // 0x180a81b12: add rdx, rsi
    rdx = v6827;

    // 0x180a81b1c: add rcx, rdx
    rcx = v6829;

    // 0x180a81b27: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6094;

    // 0x180a81b2b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6207;

    // 0x180a81b2f: sub rsi, rdx
    rsi = t48;

    // 0x180a81b32: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6236;

    // 0x180a81b39: sub rsi, rcx
    rsi = v6872;

    // 0x180a81b3c: add r10, rcx
    r10 = v6143;

    // 0x180a81b3f: add rcx, rdx
    rcx = v6870;

    // 0x180a81b42: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5761;

    // 0x180a81b4a: add r10, rsi
    r10 = v6890;

    // 0x180a81b4d: add rcx, rsi
    rcx = v6898;

    // 0x180a81b50: neg r10
    r10 = t49;

    // 0x180a81b57: add rcx, r10
    rcx = v6920;

    // 0x180a81b62: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6025;

    // 0x180a81b66: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6251;

    // 0x180a81b6d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6280;

    // 0x180a81b71: sub rsi, rcx
    rsi = v6963;

    // 0x180a81b78: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3741;

    // 0x180a81b82: sub rdx, rcx
    rdx = v6987;

    // 0x180a81b85: add rcx, rdi
    rcx = v6961;

    // 0x180a81b88: sub rdx, rsi
    rdx = v6995;

    // 0x180a81b8b: add rcx, rsi
    rcx = v7003;

    // 0x180a81b92: add rcx, rdx
    rcx = v7019;

    // 0x180a81be1: mov rdx, r8
    rdx = v6771;

    // 0x180a81be4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2963;

    // 0x180a81bfb: add rcx, rax
    rcx = v7119;

    // 0x180a81c10: mov rax, qword ptr [rbp - 0x60]
    rax = v3573;

    // 0x180a81c14: imul rax, rcx
    rax = v7146;

    // 0x180a81c18: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6307;

    // 0x180a81c1c: mov r10, qword ptr [rbp - 0x30]
    r10 = v6332;

    // 0x180a81c20: sub rsi, r10
    rsi = v7154;

    // 0x180a81c2a: sub rsi, rcx
    rsi = v7158;

    // 0x180a81c3e: sub rsi, rdx
    rsi = v7178;

    // 0x180a81c41: mov r8, rsi
    r8 = v7200;

    // 0x180a81c58: add rax, r10
    rax = v7224;

    // 0x180a81c5b: add rax, rcx
    rax = v7232;

    // 0x180a81c5e: add rax, rdx
    rax = v7240;

    // 0x180a81c61: add rax, rsi
    rax = v7248;

    // 0x180a81c7c: pop rbp
    rbp = v2057;

    // 0x1803b64e7: mov rsp, r12
    rsp = v6518;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5896;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6510;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6635;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6676;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6717;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6752;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6849;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6940;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7031;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v7322;

    // 0x180198970: mov r8, rcx
    r8 = v7322;

    // 0x180198973: imul r8, rax
    r8 = t50;

    // 0x180198977: mov r14, r8
    r14 = v7460;

    // 0x18019897a: shr r14, 0x20
    r14 = t51;

    // 0x18019897e: mov rcx, r8
    rcx = v7460;

    // 0x180198981: shr rcx, 0x3c
    rcx = t52;

    // 0x180198985: shr r14, cl
    r14 = t53;

    // 0x180198988: mov rsi, rdx
    rsi = v7324;

    // 0x18019898b: xor r14, r8
    r14 = t54;

    // 0x18019898e: imul r14, rax
    r14 = t55;

    // 0x180198992: xor r14, rdi
    r14 = t56;

    // 0x18019899f: imul rax, r14
    rax = t57;

    // 0x1801989aa: neg rax
    rax = t58;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t59;

    // 0x1801989c6: neg rax
    rax = t60;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t61;

    // 0x1801989e2: neg rax
    rax = t62;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t63;

    // 0x180198a01: xor r8, rdi
    r8 = t64;

    // 0x180198a04: xor r8, rax
    r8 = t65;

    // 0x180198a11: imul rax, r14
    rax = t66;

    // 0x180198a1c: sub r9, rax
    r9 = t67;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t68;
    *(uint8_t*)0x7fff001fee4e = t69;
    *(uint8_t*)0x7fff001fee4d = t70;
    *(uint8_t*)0x7fff001fee4c = t71;
    *(uint8_t*)0x7fff001fee4b = t72;
    *(uint8_t*)0x7fff001fee4a = t73;
    *(uint8_t*)0x7fff001fee49 = t74;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t75;
    *(uint8_t*)0x7fff001fee7e = t76;
    *(uint8_t*)0x7fff001fee7d = t77;
    *(uint8_t*)0x7fff001fee7c = t78;
    *(uint8_t*)0x7fff001fee7b = t79;
    *(uint8_t*)0x7fff001fee7a = t80;
    *(uint8_t*)0x7fff001fee79 = t81;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t82;
    *(uint8_t*)0x7fff001fee26 = t83;
    *(uint8_t*)0x7fff001fee25 = t84;
    *(uint8_t*)0x7fff001fee24 = t85;
    *(uint8_t*)0x7fff001fee23 = t86;
    *(uint8_t*)0x7fff001fee22 = t87;
    *(uint8_t*)0x7fff001fee21 = t88;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t89;
    *(uint8_t*)0x7fff001feebe = t90;
    *(uint8_t*)0x7fff001feebd = t91;
    *(uint8_t*)0x7fff001feebc = t92;
    *(uint8_t*)0x7fff001feebb = t93;
    *(uint8_t*)0x7fff001feeba = t94;
    *(uint8_t*)0x7fff001feeb9 = t95;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t96;
    *(uint8_t*)0x7fff001feec6 = t97;
    *(uint8_t*)0x7fff001feec5 = t98;
    *(uint8_t*)0x7fff001feec4 = t99;
    *(uint8_t*)0x7fff001feec3 = t100;
    *(uint8_t*)0x7fff001feec2 = t101;
    *(uint8_t*)0x7fff001feec1 = t102;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t103;
    *(uint8_t*)0x7fff001feee6 = t104;
    *(uint8_t*)0x7fff001feee5 = t105;
    *(uint8_t*)0x7fff001feee4 = t106;
    *(uint8_t*)0x7fff001feee3 = t107;
    *(uint8_t*)0x7fff001feee2 = t108;
    *(uint8_t*)0x7fff001feee1 = t109;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t110;
    *(uint8_t*)0x7fff001feefe = t111;
    *(uint8_t*)0x7fff001feefd = t112;
    *(uint8_t*)0x7fff001feefc = t113;
    *(uint8_t*)0x7fff001feefb = t114;
    *(uint8_t*)0x7fff001feefa = t115;
    *(uint8_t*)0x7fff001feef9 = t116;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t117;
    *(uint8_t*)0x7fff001fef0e = t118;
    *(uint8_t*)0x7fff001fef0d = t119;
    *(uint8_t*)0x7fff001fef0c = t120;
    *(uint8_t*)0x7fff001fef0b = t121;
    *(uint8_t*)0x7fff001fef0a = t122;
    *(uint8_t*)0x7fff001fef09 = t123;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t124;
    *(uint8_t*)0x7fff001fef36 = t125;
    *(uint8_t*)0x7fff001fef35 = t126;
    *(uint8_t*)0x7fff001fef34 = t127;
    *(uint8_t*)0x7fff001fef33 = t128;
    *(uint8_t*)0x7fff001fef32 = t129;
    *(uint8_t*)0x7fff001fef31 = t130;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t131;
    *(uint8_t*)0x7fff001fef66 = t132;
    *(uint8_t*)0x7fff001fef65 = t133;
    *(uint8_t*)0x7fff001fef64 = t134;
    *(uint8_t*)0x7fff001fef63 = t135;
    *(uint8_t*)0x7fff001fef62 = t136;
    *(uint8_t*)0x7fff001fef61 = t137;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t138;
    *(uint8_t*)0x7fff001fef7e = t139;
    *(uint8_t*)0x7fff001fef7d = t140;
    *(uint8_t*)0x7fff001fef7c = t141;
    *(uint8_t*)0x7fff001fef7b = t142;
    *(uint8_t*)0x7fff001fef7a = t143;
    *(uint8_t*)0x7fff001fef79 = t144;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t145;
    *(uint8_t*)0x7fff001fefbe = t146;
    *(uint8_t*)0x7fff001fefbd = t147;
    *(uint8_t*)0x7fff001fefbc = t148;
    *(uint8_t*)0x7fff001fefbb = t149;
    *(uint8_t*)0x7fff001fefba = t150;
    *(uint8_t*)0x7fff001fefb9 = t151;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b6bb7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18016ff0c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18016ff1d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a80dd1: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a80de0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xaf;
    *(uint8_t*)0x7fff001fed5e = 0x1d;
    *(uint8_t*)0x7fff001fed5d = 0xdc;
    *(uint8_t*)0x7fff001fed5c = 0x15;
    *(uint8_t*)0x7fff001fed5b = 0xf8;
    *(uint8_t*)0x7fff001fed5a = 0xe;
    *(uint8_t*)0x7fff001fed59 = 0xb9;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x180a80e2e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x4bbf540833cbafe6;

    // 0x180a80e42: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc0ab6bb6fff275a0;

    // 0x180a80e53: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc0ab6bb6fff2759f;

    // 0x180a80e8b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t152;
    *(uint8_t*)0x7fff001fedce = t153;
    *(uint8_t*)0x7fff001fedcd = t154;
    *(uint8_t*)0x7fff001fedcc = t155;
    *(uint8_t*)0x7fff001fedcb = t156;
    *(uint8_t*)0x7fff001fedca = t157;
    *(uint8_t*)0x7fff001fedc9 = t158;
    *(uint64_t*)0x7fff001fedc8 = v2950;

    // 0x180a80e94: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v2963;

    // 0x180a80ea0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t159;
    *(uint8_t*)0x7fff001fede6 = t160;
    *(uint8_t*)0x7fff001fede5 = t161;
    *(uint8_t*)0x7fff001fede4 = t162;
    *(uint8_t*)0x7fff001fede3 = t163;
    *(uint8_t*)0x7fff001fede2 = t164;
    *(uint8_t*)0x7fff001fede1 = t165;
    *(uint64_t*)0x7fff001fede0 = v2976;

    // 0x180a80eac: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t166;
    *(uint8_t*)0x7fff001feda6 = t167;
    *(uint8_t*)0x7fff001feda5 = t168;
    *(uint8_t*)0x7fff001feda4 = t169;
    *(uint8_t*)0x7fff001feda3 = t170;
    *(uint8_t*)0x7fff001feda2 = t171;
    *(uint8_t*)0x7fff001feda1 = t172;
    *(uint64_t*)0x7fff001feda0 = v2989;

    // 0x180a80ec3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t173;
    *(uint8_t*)0x7fff001fedbe = t174;
    *(uint8_t*)0x7fff001fedbd = t175;
    *(uint8_t*)0x7fff001fedbc = t176;
    *(uint8_t*)0x7fff001fedbb = t177;
    *(uint8_t*)0x7fff001fedba = t178;
    *(uint8_t*)0x7fff001fedb9 = t179;
    *(uint64_t*)0x7fff001fedb8 = v3004;

    // 0x180a80edf: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t180;
    *(uint8_t*)0x7fff001fedb6 = t181;
    *(uint8_t*)0x7fff001fedb5 = t182;
    *(uint8_t*)0x7fff001fedb4 = t183;
    *(uint8_t*)0x7fff001fedb3 = t184;
    *(uint8_t*)0x7fff001fedb2 = t185;
    *(uint8_t*)0x7fff001fedb1 = t186;
    *(uint64_t*)0x7fff001fedb0 = v3021;

    // 0x180a80eeb: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3034;

    // 0x180a80ef9: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fed57 = 0x63;
    *(uint8_t*)0x7fff001fed56 = 0xe8;
    *(uint8_t*)0x7fff001fed55 = 0x43;
    *(uint8_t*)0x7fff001fed54 = 0x4e;
    *(uint8_t*)0x7fff001fed53 = 0x81;
    *(uint8_t*)0x7fff001fed52 = 0xa3;
    *(uint8_t*)0x7fff001fed51 = 0x75;
    *(uint64_t*)0x7fff001fed50 = v2942;

    // 0x180a80f35: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x63;
    *(uint8_t*)0x7fff001fed16 = 0xe8;
    *(uint8_t*)0x7fff001fed15 = 0x43;
    *(uint8_t*)0x7fff001fed14 = 0x4e;
    *(uint8_t*)0x7fff001fed13 = 0x81;
    *(uint8_t*)0x7fff001fed12 = 0xa3;
    *(uint8_t*)0x7fff001fed11 = 0x75;
    *(uint64_t*)0x7fff001fed10 = v3111;

    // 0x180a80f74: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3175;

    // 0x180a80fad: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3237;

    // 0x180a80fc7: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t187;
    *(uint8_t*)0x7fff001fed26 = t188;
    *(uint8_t*)0x7fff001fed25 = t189;
    *(uint8_t*)0x7fff001fed24 = t190;
    *(uint8_t*)0x7fff001fed23 = t191;
    *(uint8_t*)0x7fff001fed22 = t192;
    *(uint8_t*)0x7fff001fed21 = t193;
    *(uint64_t*)0x7fff001fed20 = v3002;

    // 0x180a80fd1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t194;
    *(uint8_t*)0x7fff001fed1e = t195;
    *(uint8_t*)0x7fff001fed1d = t196;
    *(uint8_t*)0x7fff001fed1c = t197;
    *(uint8_t*)0x7fff001fed1b = t198;
    *(uint8_t*)0x7fff001fed1a = t199;
    *(uint8_t*)0x7fff001fed19 = t200;
    *(uint64_t*)0x7fff001fed18 = v3274;

    // 0x180a8101e: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3019;

    // 0x180a8103d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3345;

    // 0x180a8106f: cmp r8, rdi
    *(bytes<0>*)<sym> = v3407;

    // 0x180a810a8: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3261;

    // 0x180a810cb: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3573;

    // 0x180a810f9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x180a81122: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t201;
    *(uint8_t*)0x7fff001fed2e = t202;
    *(uint8_t*)0x7fff001fed2d = t203;
    *(uint8_t*)0x7fff001fed2c = t204;
    *(uint8_t*)0x7fff001fed2b = t205;
    *(uint8_t*)0x7fff001fed2a = t206;
    *(uint8_t*)0x7fff001fed29 = t207;
    *(uint64_t*)0x7fff001fed28 = v3017;

    // 0x180a81161: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x21;
    *(uint8_t*)0x7fff001fee2e = 0xe0;
    *(uint8_t*)0x7fff001fee2d = 0x9d;
    *(uint8_t*)0x7fff001fee2c = 0xbd;
    *(uint8_t*)0x7fff001fee2b = 0xf5;
    *(uint8_t*)0x7fff001fee2a = 0xab;
    *(uint8_t*)0x7fff001fee29 = 0x11;
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x180a81171: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3685;

    // 0x180a8120d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x81;
    *(uint8_t*)0x7fff001fed6a = 0xa3;
    *(uint8_t*)0x7fff001fed69 = 0x75;
    *(uint64_t*)0x7fff001fed68 = v3741;

    // 0x180a81243: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3908;

    // 0x180a81282: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180a812a7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x79a0991083f54022;

    // 0x180a812b4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4181;

    // 0x180a813f0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xee713c2cbc0885ba;

    // 0x180a813fd: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4574;

    // 0x180a814ab: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x22;
    *(uint8_t*)0x7fff001fed4e = 0xdc;
    *(uint8_t*)0x7fff001fed4d = 0xc1;
    *(uint8_t*)0x7fff001fed4c = 0xf;
    *(uint8_t*)0x7fff001fed4b = 0x55;
    *(uint8_t*)0x7fff001fed4a = 0xe;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v4771;

    // 0x180a814c9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4809;

    // 0x180a814d4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4829;

    // 0x180a8155b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4993;

    // 0x180a8156c: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x7b;
    *(uint8_t*)0x7fff001fed3e = 0xd0;
    *(uint8_t*)0x7fff001fed3d = 0x86;
    *(uint8_t*)0x7fff001fed3c = 0xd1;
    *(uint8_t*)0x7fff001fed3b = 0xf0;
    *(uint8_t*)0x7fff001fed3a = 0x44;
    *(uint8_t*)0x7fff001fed39 = 0xfb;
    *(uint64_t*)0x7fff001fed38 = v5022;

    // 0x180a81658: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5292;

    // 0x180a81676: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4231;

    // 0x180a816ac: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4b78293ea25169f3;

    // 0x180a816bc: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5410;

    // 0x180a816ef: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xc3;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xd9;
    *(uint8_t*)0x7fff001fed44 = 0xc;
    *(uint8_t*)0x7fff001fed43 = 0x4e;
    *(uint8_t*)0x7fff001fed42 = 0x29;
    *(uint8_t*)0x7fff001fed41 = 0xc9;
    *(uint64_t*)0x7fff001fed40 = v5477;

    // 0x180a81795: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5541;

    // 0x180a8179f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x46;
    *(uint8_t*)0x7fff001fee0e = 0x77;
    *(uint8_t*)0x7fff001fee0d = 0xa9;
    *(uint8_t*)0x7fff001fee0c = 0x67;
    *(uint8_t*)0x7fff001fee0b = 0xa0;
    *(uint8_t*)0x7fff001fee0a = 0x2a;
    *(uint8_t*)0x7fff001fee09 = 0x65;
    *(uint64_t*)0x7fff001fee08 = v5713;

    // 0x180a817cb: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5761;

    // 0x180a817fa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t208;
    *(uint8_t*)0x7fff001fedbe = t209;
    *(uint8_t*)0x7fff001fedbd = t210;
    *(uint8_t*)0x7fff001fedbc = t211;
    *(uint8_t*)0x7fff001fedbb = t212;
    *(uint8_t*)0x7fff001fedba = t213;
    *(uint8_t*)0x7fff001fedb9 = t214;
    *(uint64_t*)0x7fff001fedb8 = v5834;

    // 0x180a8180d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v5859;

    // 0x180a81814: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5874;

    // 0x180a81826: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0x46;
    *(uint8_t*)0x7fff001fee46 = 0x77;
    *(uint8_t*)0x7fff001fee45 = 0xa9;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0xa0;
    *(uint8_t*)0x7fff001fee42 = 0x2a;
    *(uint8_t*)0x7fff001fee41 = 0x65;
    *(uint64_t*)0x7fff001fee40 = v5721;

    // 0x180a81829: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v5896;

    // 0x180a818a3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xf;
    *(uint8_t*)0x7fff001fedf6 = 0xcb;
    *(uint8_t*)0x7fff001fedf5 = 0x68;
    *(uint8_t*)0x7fff001fedf4 = 0xd3;
    *(uint8_t*)0x7fff001fedf3 = 0x48;
    *(uint8_t*)0x7fff001fedf2 = 0x13;
    *(uint8_t*)0x7fff001fedf1 = 0xf1;
    *(uint64_t*)0x7fff001fedf0 = v6025;

    // 0x180a818df: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t222;
    *(uint8_t*)0x7fff001fee16 = t223;
    *(uint8_t*)0x7fff001fee15 = t224;
    *(uint8_t*)0x7fff001fee14 = t225;
    *(uint8_t*)0x7fff001fee13 = t226;
    *(uint8_t*)0x7fff001fee12 = t227;
    *(uint8_t*)0x7fff001fee11 = t228;
    *(uint64_t*)0x7fff001fee10 = v6094;

    // 0x180a818ec: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t229;
    *(uint8_t*)0x7fff001fedce = t230;
    *(uint8_t*)0x7fff001fedcd = t231;
    *(uint8_t*)0x7fff001fedcc = t232;
    *(uint8_t*)0x7fff001fedcb = t233;
    *(uint8_t*)0x7fff001fedca = t234;
    *(uint8_t*)0x7fff001fedc9 = t235;
    *(uint64_t*)0x7fff001fedc8 = v6116;

    // 0x180a81916: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t236;
    *(uint8_t*)0x7fff001feda6 = t237;
    *(uint8_t*)0x7fff001feda5 = t238;
    *(uint8_t*)0x7fff001feda4 = t239;
    *(uint8_t*)0x7fff001feda3 = t240;
    *(uint8_t*)0x7fff001feda2 = t241;
    *(uint8_t*)0x7fff001feda1 = t242;
    *(uint64_t*)0x7fff001feda0 = v6175;

    // 0x180a8192a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t243;
    *(uint8_t*)0x7fff001fedb6 = t244;
    *(uint8_t*)0x7fff001fedb5 = t245;
    *(uint8_t*)0x7fff001fedb4 = t246;
    *(uint8_t*)0x7fff001fedb3 = t247;
    *(uint8_t*)0x7fff001fedb2 = t248;
    *(uint8_t*)0x7fff001fedb1 = t249;
    *(uint64_t*)0x7fff001fedb0 = v6207;

    // 0x180a8193c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6236;

    // 0x180a81946: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x50;
    *(uint8_t*)0x7fff001fede6 = 0xf6;
    *(uint8_t*)0x7fff001fede5 = 0x63;
    *(uint8_t*)0x7fff001fede4 = 0xc3;
    *(uint8_t*)0x7fff001fede3 = 0x66;
    *(uint8_t*)0x7fff001fede2 = 0xb8;
    *(uint8_t*)0x7fff001fede1 = 0x4f;
    *(uint64_t*)0x7fff001fede0 = v6251;

    // 0x180a81955: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6280;

    // 0x180a81970: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xa2;
    *(uint8_t*)0x7fff001fedfe = 0xc;
    *(uint8_t*)0x7fff001fedfd = 0xeb;
    *(uint8_t*)0x7fff001fedfc = 0x73;
    *(uint8_t*)0x7fff001fedfb = 0x58;
    *(uint8_t*)0x7fff001fedfa = 0x9f;
    *(uint8_t*)0x7fff001fedf9 = 0x72;
    *(uint64_t*)0x7fff001fedf8 = v6307;

    // 0x180a81985: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6332;

    // 0x180a81a1b: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t250;
    *(uint8_t*)0x7fff001feebe = t251;
    *(uint8_t*)0x7fff001feebd = t252;
    *(uint8_t*)0x7fff001feebc = t253;
    *(uint8_t*)0x7fff001feebb = t254;
    *(uint8_t*)0x7fff001feeba = t255;
    *(uint8_t*)0x7fff001feeb9 = t256;
    *(uint64_t*)0x7fff001feeb8 = v6510;

    // 0x180a81a69: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t257;
    *(uint8_t*)0x7fff001feec6 = t258;
    *(uint8_t*)0x7fff001feec5 = t259;
    *(uint8_t*)0x7fff001feec4 = t260;
    *(uint8_t*)0x7fff001feec3 = t261;
    *(uint8_t*)0x7fff001feec2 = t262;
    *(uint8_t*)0x7fff001feec1 = t263;
    *(uint64_t*)0x7fff001feec0 = v6635;

    // 0x180a81a90: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t264;
    *(uint8_t*)0x7fff001feee6 = t265;
    *(uint8_t*)0x7fff001feee5 = t266;
    *(uint8_t*)0x7fff001feee4 = t267;
    *(uint8_t*)0x7fff001feee3 = t268;
    *(uint8_t*)0x7fff001feee2 = t269;
    *(uint8_t*)0x7fff001feee1 = t270;
    *(uint64_t*)0x7fff001feee0 = v6676;

    // 0x180a81aa9: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t271;
    *(uint8_t*)0x7fff001feefe = t272;
    *(uint8_t*)0x7fff001feefd = t273;
    *(uint8_t*)0x7fff001feefc = t274;
    *(uint8_t*)0x7fff001feefb = t275;
    *(uint8_t*)0x7fff001feefa = t276;
    *(uint8_t*)0x7fff001feef9 = t277;
    *(uint64_t*)0x7fff001feef8 = v6717;

    // 0x180a81aca: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t278;
    *(uint8_t*)0x7fff001fef36 = t279;
    *(uint8_t*)0x7fff001fef35 = t280;
    *(uint8_t*)0x7fff001fef34 = t281;
    *(uint8_t*)0x7fff001fef33 = t282;
    *(uint8_t*)0x7fff001fef32 = t283;
    *(uint8_t*)0x7fff001fef31 = t284;
    *(uint64_t*)0x7fff001fef30 = v6752;

    // 0x180a81b1f: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6849;

    // 0x180a81b5a: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
    *(uint64_t*)0x7fff001fef60 = v6940;

    // 0x180a81b95: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x50;
    *(uint8_t*)0x7fff001fefb6 = 0xf6;
    *(uint8_t*)0x7fff001fefb5 = 0x63;
    *(uint8_t*)0x7fff001fefb4 = 0xc3;
    *(uint8_t*)0x7fff001fefb3 = 0x66;
    *(uint8_t*)0x7fff001fefb2 = 0xb8;
    *(uint8_t*)0x7fff001fefb1 = 0x4f;
    *(uint64_t*)0x7fff001fefb0 = v7031;

    // 0x180a81b9d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6807;

    // 0x180a81bc0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7072;

    // 0x180a81bfe: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7127;

    // 0x1803b64ea: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1803b64ef;

    // 0x1803b64f7: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1803b64fc;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t292;
    *(uint8_t*)0x7fff001feff6 = t293;
    *(uint8_t*)0x7fff001feff5 = t294;
    *(uint8_t*)0x7fff001feff4 = t295;
    *(uint8_t*)0x7fff001feff3 = t296;
    *(uint8_t*)0x7fff001feff2 = t297;
    *(uint8_t*)0x7fff001feff1 = t298;
    *(uint64_t*)0x7fff001feff0 = v7330;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t299;
    *(uint8_t*)0x7fff001fefee = t300;
    *(uint8_t*)0x7fff001fefed = t301;
    *(uint8_t*)0x7fff001fefec = t302;
    *(uint8_t*)0x7fff001fefeb = t303;
    *(uint8_t*)0x7fff001fefea = t304;
    *(uint8_t*)0x7fff001fefe9 = t305;
    *(uint64_t*)0x7fff001fefe8 = v7334;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t306;
    *(uint8_t*)0x7fff001fefe6 = t307;
    *(uint8_t*)0x7fff001fefe5 = t308;
    *(uint8_t*)0x7fff001fefe4 = t309;
    *(uint8_t*)0x7fff001fefe3 = t310;
    *(uint8_t*)0x7fff001fefe2 = t311;
    *(uint8_t*)0x7fff001fefe1 = t312;
    *(uint64_t*)0x7fff001fefe0 = v7350;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t313;
    *(uint8_t*)0x7fff001fefde = t314;
    *(uint8_t*)0x7fff001fefdd = t315;
    *(uint8_t*)0x7fff001fefdc = t316;
    *(uint8_t*)0x7fff001fefdb = t317;
    *(uint8_t*)0x7fff001fefda = t318;
    *(uint8_t*)0x7fff001fefd9 = t319;
    *(uint64_t*)0x7fff001fefd8 = v7308;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t320;
    *(uint8_t*)0x7fff001fefd6 = t321;
    *(uint8_t*)0x7fff001fefd5 = t322;
    *(uint8_t*)0x7fff001fefd4 = t323;
    *(uint8_t*)0x7fff001fefd3 = t324;
    *(uint8_t*)0x7fff001fefd2 = t325;
    *(uint8_t*)0x7fff001fefd1 = t326;
    *(uint64_t*)0x7fff001fefd0 = v7342;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xf74c582c874d34da: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t327;
    *(uint8_t*)0x5c5897c6460dd94c = t327;

    // 0xf74c582c874d34dc: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t328;
    *(uint8_t*)0x5c5897c6460dd94c = t328;

    // 0xf74c582c874d34de: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t329;
    *(uint8_t*)0x5c5897c6460dd94c = t329;

    // 0xf74c582c874d34e0: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t330;
    *(uint8_t*)0x5c5897c6460dd94c = t330;

    // 0xf74c582c874d34e2: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t331;
    *(uint8_t*)0x5c5897c6460dd94c = t331;

    // 0xf74c582c874d34e4: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t332;
    *(uint8_t*)0x5c5897c6460dd94c = t332;

    // 0xf74c582c874d34e6: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t333;
    *(uint8_t*)0x5c5897c6460dd94c = t333;

    // 0xf74c582c874d34e8: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t334;
    *(uint8_t*)0x5c5897c6460dd94c = t334;

    // 0xf74c582c874d34ea: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t335;
    *(uint8_t*)0x5c5897c6460dd94c = t335;

    // 0xf74c582c874d34ec: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t336;
    *(uint8_t*)0x5c5897c6460dd94c = t336;

    // 0xf74c582c874d34ee: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t337;
    *(uint8_t*)0x5c5897c6460dd94c = t337;

    // 0xf74c582c874d34f0: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t338;
    *(uint8_t*)0x5c5897c6460dd94c = t338;

    // 0xf74c582c874d34f2: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t339;
    *(uint8_t*)0x5c5897c6460dd94c = t339;

    // 0xf74c582c874d34f4: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t340;
    *(uint8_t*)0x5c5897c6460dd94c = t340;

    // 0xf74c582c874d34f6: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t341;
    *(uint8_t*)0x5c5897c6460dd94c = t341;

    // 0xf74c582c874d34f8: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t342;
    *(uint8_t*)0x5c5897c6460dd94c = t342;

    // 0xf74c582c874d34fa: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t343;
    *(uint8_t*)0x5c5897c6460dd94c = t343;

    // 0xf74c582c874d34fc: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t344;
    *(uint8_t*)0x5c5897c6460dd94c = t344;

    // 0xf74c582c874d34fe: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t345;
    *(uint8_t*)0x5c5897c6460dd94c = t345;

    // 0xf74c582c874d3500: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t346;
    *(uint8_t*)0x5c5897c6460dd94c = t346;

    // 0xf74c582c874d3502: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t347;
    *(uint8_t*)0x5c5897c6460dd94c = t347;

    // 0xf74c582c874d3504: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t348;
    *(uint8_t*)0x5c5897c6460dd94c = t348;

    // 0xf74c582c874d3506: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t349;
    *(uint8_t*)0x5c5897c6460dd94c = t349;

    // 0xf74c582c874d3508: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t350;
    *(uint8_t*)0x5c5897c6460dd94c = t350;

    // 0xf74c582c874d350a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t351;
    *(uint8_t*)0x5c5897c6460dd94c = t351;

    // 0xf74c582c874d350c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t352;
    *(uint8_t*)0x5c5897c6460dd94c = t352;

    // 0xf74c582c874d350e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t353;
    *(uint8_t*)0x5c5897c6460dd94c = t353;

    // 0xf74c582c874d3510: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t354;
    *(uint8_t*)0x5c5897c6460dd94c = t354;

    // 0xf74c582c874d3512: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t355;
    *(uint8_t*)0x5c5897c6460dd94c = t355;

    // 0xf74c582c874d3514: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t356;
    *(uint8_t*)0x5c5897c6460dd94c = t356;

    // 0xf74c582c874d3516: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t357;
    *(uint8_t*)0x5c5897c6460dd94c = t357;

    // 0xf74c582c874d3518: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t358;
    *(uint8_t*)0x5c5897c6460dd94c = t358;

    // 0xf74c582c874d351a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t359;
    *(uint8_t*)0x5c5897c6460dd94c = t359;

    // 0xf74c582c874d351c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t360;
    *(uint8_t*)0x5c5897c6460dd94c = t360;

    // 0xf74c582c874d351e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t361;
    *(uint8_t*)0x5c5897c6460dd94c = t361;

    // 0xf74c582c874d3520: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t362;
    *(uint8_t*)0x5c5897c6460dd94c = t362;

    // 0xf74c582c874d3522: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t363;
    *(uint8_t*)0x5c5897c6460dd94c = t363;

    // 0xf74c582c874d3524: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t364;
    *(uint8_t*)0x5c5897c6460dd94c = t364;

    // 0xf74c582c874d3526: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t365;
    *(uint8_t*)0x5c5897c6460dd94c = t365;

    // 0xf74c582c874d3528: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t366;
    *(uint8_t*)0x5c5897c6460dd94c = t366;

    // 0xf74c582c874d352a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t367;
    *(uint8_t*)0x5c5897c6460dd94c = t367;

    // 0xf74c582c874d352c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t368;
    *(uint8_t*)0x5c5897c6460dd94c = t368;

    // 0xf74c582c874d352e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t369;
    *(uint8_t*)0x5c5897c6460dd94c = t369;
```
