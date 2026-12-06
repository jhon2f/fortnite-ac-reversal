# Devirtualized pseudocode — chain bdll_1803d60c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d60c3` |
| seed | `0x4c2a5b97195a75d2` |
| insns_emulated | `3510` |
| expected_insns | `886` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf74c582c874d4886` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 883 |
| raw mem_writes | 6237 |
| stmts after lifting | 2168 |
| constant-only writes before fold | 1300 |
| constant-only writes after fold  | 1300 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 699 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x5c5897c6460dd94c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf74c582c874d4888
```

## CSE common sub-expressions

```
    t1 = (v3259 - v3002)
    t2 = (v3252 + v3274)
    t3 = (v3301 + v3293)
    t4 = (v3315 - v3002)
    t5 = (v3317 - v3311)
    t6 = (v3311 + v3002)
    t7 = (v3416 + v3017)
    t8 = (v3431 - v3423)
    t9 = (v3542 - v3423)
   t10 = (v3557 + v3535)
   t11 = (v3433 + v3575)
   t12 = (v3565 - v3579)
   t13 = (v3604 + v3596)
   t14 = (v3433 + v3614)
   t15 = (v3616 - v3579)
   t16 = (v3579 + v3423)
   t17 = (v3624 - v3640)
   t18 = (v3632 + v3640)
   t19 = (v3652 + v3671)
   t20 = (v3709 - v3614)
   t21 = (v3711 + v3689)
   t22 = (v3727 + v3719)
   t23 = (v3696 - v3575)
   t24 = (v3743 + v3836)
   t25 = (v3891 + v3843)
   t26 = (v5749 - v5751)
   t27 = (v5822 - v5824)
   t28 = (v5892 + v5751)
   t29 = (v5960 ^ v5962)
   t30 = (v5971 - v5951)
   t31 = (v5973 + v5981)
   t32 = (v6002 + v5951)
   t33 = (v6072 - v6006)
   t34 = (v6074 + v5981)
   t35 = (v6092 ^ v5962)
   t36 = (v6112 - v5824)
   t37 = (v5964 - v5962)
   t38 = (v6165 - v6114)
   t39 = (v6167 - v6161)
   t40 = (v6055 ^ v5962)
   t41 = (v6198 + v6143)
   t42 = (v6226 - v6207)
   t43 = (v6353 - v6006)
   t44 = (v6355 - v6349)
   t45 = (v6363 + v6371)
   t46 = (v6090 - v6349)
   t47 = (v6387 - v6383)
   t48 = (v6418 - v6006)
   t49 = (v6420 + v6411)
   t50 = (v6428 - v6349)
   t51 = (v6436 - v6383)
   t52 = (v6460 + v6452)
   t53 = (v6349 + v6006)
   t54 = (v6470 + v6383)
   t55 = (v6494 + v6486)
   t56 = (v6161 + v6531)
   t57 = (v6161 + v6194)
   t58 = (v6543 - v6535)
   t59 = (v6194 + v6553)
   t60 = (v6533 + v6559)
   t61 = (v6575 - v6559)
   t62 = (v6200 - v6531)
   t63 = (v6593 - v6535)
   t64 = (v6595 - v6553)
   t65 = (v6411 + v3274)
   t66 = (v6662 + v6654)
   t67 = (v6531 + v6695)
   t68 = (v6585 - v6695)
   t69 = (v6736 - v6738)
   t70 = (v6748 + v6738)
   t71 = (v6868 - v6870)
   t72 = (v6872 - v6880)
   t73 = (v6143 + v6880)
   t74 = (v6880 + v6870)
   t75 = (v6890 + v6908)
   t76 = (v6898 + v6908)
   t77 = -(v6912)
   t78 = (v7458 * v7456)
   t79 = (v7464 >> 0x20)
   t80 = (v7473 >> 0x3c)
   t81 = (v7466 >> (zext<64>(extract<7:0>(v7475)) & 0x3f))
   t82 = (v7482 ^ v7460)
   t83 = (v7491 * v7456)
   t84 = (v7498 ^ v7454)
   t85 = (v7509 * v7502)
   t86 = -(v7511)
   t87 = (v7527 * v7502)
   t88 = -(v7529)
   t89 = (v7545 * v7502)
   t90 = -(v7547)
   t91 = (v7563 * v7502)
   t92 = (v7569 ^ v7454)
   t93 = (v7571 ^ v7565)
   t94 = (v7585 * v7502)
   t95 = (v7591 - v7587)
   t96 = extract<63:56>(v2059)
   t97 = extract<55:48>(v2059)
   t98 = extract<47:40>(v2059)
   t99 = extract<39:32>(v2059)
  t100 = extract<31:24>(v2059)
  t101 = extract<23:16>(v2059)
  t102 = extract<15:8>(v2059)
  t103 = extract<63:56>(v2050)
  t104 = extract<55:48>(v2050)
  t105 = extract<47:40>(v2050)
  t106 = extract<39:32>(v2050)
  t107 = extract<31:24>(v2050)
  t108 = extract<23:16>(v2050)
  t109 = extract<15:8>(v2050)
  t110 = extract<63:56>(v2056)
  t111 = extract<55:48>(v2056)
  t112 = extract<47:40>(v2056)
  t113 = extract<39:32>(v2056)
  t114 = extract<31:24>(v2056)
  t115 = extract<23:16>(v2056)
  t116 = extract<15:8>(v2056)
  t117 = extract<63:56>(v2048)
  t118 = extract<55:48>(v2048)
  t119 = extract<47:40>(v2048)
  t120 = extract<39:32>(v2048)
  t121 = extract<31:24>(v2048)
  t122 = extract<23:16>(v2048)
  t123 = extract<15:8>(v2048)
  t124 = extract<63:56>(v2049)
  t125 = extract<55:48>(v2049)
  t126 = extract<47:40>(v2049)
  t127 = extract<39:32>(v2049)
  t128 = extract<31:24>(v2049)
  t129 = extract<23:16>(v2049)
  t130 = extract<15:8>(v2049)
  t131 = extract<63:56>(v2055)
  t132 = extract<55:48>(v2055)
  t133 = extract<47:40>(v2055)
  t134 = extract<39:32>(v2055)
  t135 = extract<31:24>(v2055)
  t136 = extract<23:16>(v2055)
  t137 = extract<15:8>(v2055)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2051)
  t146 = extract<55:48>(v2051)
  t147 = extract<47:40>(v2051)
  t148 = extract<39:32>(v2051)
  t149 = extract<31:24>(v2051)
  t150 = extract<23:16>(v2051)
  t151 = extract<15:8>(v2051)
  t152 = extract<63:56>(v2247)
  t153 = extract<55:48>(v2247)
  t154 = extract<47:40>(v2247)
  t155 = extract<39:32>(v2247)
  t156 = extract<31:24>(v2247)
  t157 = extract<23:16>(v2247)
  t158 = extract<15:8>(v2247)
  t159 = extract<63:56>(v2058)
  t160 = extract<55:48>(v2058)
  t161 = extract<47:40>(v2058)
  t162 = extract<39:32>(v2058)
  t163 = extract<31:24>(v2058)
  t164 = extract<23:16>(v2058)
  t165 = extract<15:8>(v2058)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2057)
  t174 = extract<55:48>(v2057)
  t175 = extract<47:40>(v2057)
  t176 = extract<39:32>(v2057)
  t177 = extract<31:24>(v2057)
  t178 = extract<23:16>(v2057)
  t179 = extract<15:8>(v2057)
  t180 = extract<63:56>(v2950)
  t181 = extract<55:48>(v2950)
  t182 = extract<47:40>(v2950)
  t183 = extract<39:32>(v2950)
  t184 = extract<31:24>(v2950)
  t185 = extract<23:16>(v2950)
  t186 = extract<15:8>(v2950)
  t187 = extract<63:56>(v2976)
  t188 = extract<55:48>(v2976)
  t189 = extract<47:40>(v2976)
  t190 = extract<39:32>(v2976)
  t191 = extract<31:24>(v2976)
  t192 = extract<23:16>(v2976)
  t193 = extract<15:8>(v2976)
  t194 = extract<63:56>(v2989)
  t195 = extract<55:48>(v2989)
  t196 = extract<47:40>(v2989)
  t197 = extract<39:32>(v2989)
  t198 = extract<31:24>(v2989)
  t199 = extract<23:16>(v2989)
  t200 = extract<15:8>(v2989)
  t201 = extract<63:56>(v3004)
  t202 = extract<55:48>(v3004)
  t203 = extract<47:40>(v3004)
  t204 = extract<39:32>(v3004)
  t205 = extract<31:24>(v3004)
  t206 = extract<23:16>(v3004)
  t207 = extract<15:8>(v3004)
  t208 = extract<63:56>(v3021)
  t209 = extract<55:48>(v3021)
  t210 = extract<47:40>(v3021)
  t211 = extract<39:32>(v3021)
  t212 = extract<31:24>(v3021)
  t213 = extract<23:16>(v3021)
  t214 = extract<15:8>(v3021)
  t215 = extract<63:56>(v3002)
  t216 = extract<55:48>(v3002)
  t217 = extract<47:40>(v3002)
  t218 = extract<39:32>(v3002)
  t219 = extract<31:24>(v3002)
  t220 = extract<23:16>(v3002)
  t221 = extract<15:8>(v3002)
  t222 = extract<63:56>(v3274)
  t223 = extract<55:48>(v3274)
  t224 = extract<47:40>(v3274)
  t225 = extract<39:32>(v3274)
  t226 = extract<31:24>(v3274)
  t227 = extract<23:16>(v3274)
  t228 = extract<15:8>(v3274)
  t229 = extract<63:56>(v3017)
  t230 = extract<55:48>(v3017)
  t231 = extract<47:40>(v3017)
  t232 = extract<39:32>(v3017)
  t233 = extract<31:24>(v3017)
  t234 = extract<23:16>(v3017)
  t235 = extract<15:8>(v3017)
  t236 = extract<63:56>(v5834)
  t237 = extract<55:48>(v5834)
  t238 = extract<47:40>(v5834)
  t239 = extract<39:32>(v5834)
  t240 = extract<31:24>(v5834)
  t241 = extract<23:16>(v5834)
  t242 = extract<15:8>(v5834)
  t243 = extract<63:56>(v5896)
  t244 = extract<55:48>(v5896)
  t245 = extract<47:40>(v5896)
  t246 = extract<39:32>(v5896)
  t247 = extract<31:24>(v5896)
  t248 = extract<23:16>(v5896)
  t249 = extract<15:8>(v5896)
  t250 = extract<63:56>(v6094)
  t251 = extract<55:48>(v6094)
  t252 = extract<47:40>(v6094)
  t253 = extract<39:32>(v6094)
  t254 = extract<31:24>(v6094)
  t255 = extract<23:16>(v6094)
  t256 = extract<15:8>(v6094)
  t257 = extract<63:56>(v6116)
  t258 = extract<55:48>(v6116)
  t259 = extract<47:40>(v6116)
  t260 = extract<39:32>(v6116)
  t261 = extract<31:24>(v6116)
  t262 = extract<23:16>(v6116)
  t263 = extract<15:8>(v6116)
  t264 = extract<63:56>(v6175)
  t265 = extract<55:48>(v6175)
  t266 = extract<47:40>(v6175)
  t267 = extract<39:32>(v6175)
  t268 = extract<31:24>(v6175)
  t269 = extract<23:16>(v6175)
  t270 = extract<15:8>(v6175)
  t271 = extract<63:56>(v6207)
  t272 = extract<55:48>(v6207)
  t273 = extract<47:40>(v6207)
  t274 = extract<39:32>(v6207)
  t275 = extract<31:24>(v6207)
  t276 = extract<23:16>(v6207)
  t277 = extract<15:8>(v6207)
  t278 = extract<63:56>(v6236)
  t279 = extract<55:48>(v6236)
  t280 = extract<47:40>(v6236)
  t281 = extract<39:32>(v6236)
  t282 = extract<31:24>(v6236)
  t283 = extract<23:16>(v6236)
  t284 = extract<15:8>(v6236)
  t285 = extract<63:56>(v6510)
  t286 = extract<55:48>(v6510)
  t287 = extract<47:40>(v6510)
  t288 = extract<39:32>(v6510)
  t289 = extract<31:24>(v6510)
  t290 = extract<23:16>(v6510)
  t291 = extract<15:8>(v6510)
  t292 = extract<63:56>(v6635)
  t293 = extract<55:48>(v6635)
  t294 = extract<47:40>(v6635)
  t295 = extract<39:32>(v6635)
  t296 = extract<31:24>(v6635)
  t297 = extract<23:16>(v6635)
  t298 = extract<15:8>(v6635)
  t299 = extract<63:56>(v6676)
  t300 = extract<55:48>(v6676)
  t301 = extract<47:40>(v6676)
  t302 = extract<39:32>(v6676)
  t303 = extract<31:24>(v6676)
  t304 = extract<23:16>(v6676)
  t305 = extract<15:8>(v6676)
  t306 = extract<63:56>(v6717)
  t307 = extract<55:48>(v6717)
  t308 = extract<47:40>(v6717)
  t309 = extract<39:32>(v6717)
  t310 = extract<31:24>(v6717)
  t311 = extract<23:16>(v6717)
  t312 = extract<15:8>(v6717)
  t313 = extract<63:56>(v6752)
  t314 = extract<55:48>(v6752)
  t315 = extract<47:40>(v6752)
  t316 = extract<39:32>(v6752)
  t317 = extract<31:24>(v6752)
  t318 = extract<23:16>(v6752)
  t319 = extract<15:8>(v6752)
  t320 = extract<63:56>(v6940)
  t321 = extract<55:48>(v6940)
  t322 = extract<47:40>(v6940)
  t323 = extract<39:32>(v6940)
  t324 = extract<31:24>(v6940)
  t325 = extract<23:16>(v6940)
  t326 = extract<15:8>(v6940)
  t327 = extract<63:56>(v7330)
  t328 = extract<55:48>(v7330)
  t329 = extract<47:40>(v7330)
  t330 = extract<39:32>(v7330)
  t331 = extract<31:24>(v7330)
  t332 = extract<23:16>(v7330)
  t333 = extract<15:8>(v7330)
  t334 = extract<63:56>(v7334)
  t335 = extract<55:48>(v7334)
  t336 = extract<47:40>(v7334)
  t337 = extract<39:32>(v7334)
  t338 = extract<31:24>(v7334)
  t339 = extract<23:16>(v7334)
  t340 = extract<15:8>(v7334)
  t341 = extract<63:56>(v7350)
  t342 = extract<55:48>(v7350)
  t343 = extract<47:40>(v7350)
  t344 = extract<39:32>(v7350)
  t345 = extract<31:24>(v7350)
  t346 = extract<23:16>(v7350)
  t347 = extract<15:8>(v7350)
  t348 = extract<63:56>(v7308)
  t349 = extract<55:48>(v7308)
  t350 = extract<47:40>(v7308)
  t351 = extract<39:32>(v7308)
  t352 = extract<31:24>(v7308)
  t353 = extract<23:16>(v7308)
  t354 = extract<15:8>(v7308)
  t355 = extract<63:56>(v7342)
  t356 = extract<55:48>(v7342)
  t357 = extract<47:40>(v7342)
  t358 = extract<39:32>(v7342)
  t359 = extract<31:24>(v7342)
  t360 = extract<23:16>(v7342)
  t361 = extract<15:8>(v7342)
  t362 = extract<7:0>(v7587)
  t363 = (0x2 * extract<7:0>(v7587))
  t364 = (0x3 * extract<7:0>(v7587))
  t365 = (0x4 * extract<7:0>(v7587))
  t366 = (0x5 * extract<7:0>(v7587))
  t367 = (0x6 * extract<7:0>(v7587))
  t368 = (0x7 * extract<7:0>(v7587))
  t369 = (0x8 * extract<7:0>(v7587))
  t370 = (0x9 * extract<7:0>(v7587))
  t371 = (0xa * extract<7:0>(v7587))
  t372 = (0xb * extract<7:0>(v7587))
  t373 = (0xc * extract<7:0>(v7587))
  t374 = (0xd * extract<7:0>(v7587))
  t375 = (0xe * extract<7:0>(v7587))
  t376 = (0xf * extract<7:0>(v7587))
  t377 = (0x10 * extract<7:0>(v7587))
  t378 = (0x11 * extract<7:0>(v7587))
  t379 = (0x12 * extract<7:0>(v7587))
  t380 = (0x13 * extract<7:0>(v7587))
  t381 = (0x14 * extract<7:0>(v7587))
  t382 = (0x15 * extract<7:0>(v7587))
  t383 = (0x16 * extract<7:0>(v7587))
  t384 = (0x17 * extract<7:0>(v7587))
  t385 = (0x18 * extract<7:0>(v7587))
  t386 = (0x19 * extract<7:0>(v7587))
  t387 = (0x1a * extract<7:0>(v7587))
  t388 = (0x1b * extract<7:0>(v7587))
  t389 = (0x1c * extract<7:0>(v7587))
  t390 = (0x1d * extract<7:0>(v7587))
  t391 = (0x1e * extract<7:0>(v7587))
  t392 = (0x1f * extract<7:0>(v7587))
  t393 = (0x20 * extract<7:0>(v7587))
  t394 = (0x21 * extract<7:0>(v7587))
  t395 = (0x22 * extract<7:0>(v7587))
  t396 = (0x23 * extract<7:0>(v7587))
  t397 = (0x24 * extract<7:0>(v7587))
  t398 = (0x25 * extract<7:0>(v7587))
  t399 = (0x26 * extract<7:0>(v7587))
  t400 = (0x27 * extract<7:0>(v7587))
  t401 = (0x28 * extract<7:0>(v7587))
  t402 = (0x29 * extract<7:0>(v7587))
  t403 = (0x2a * extract<7:0>(v7587))
  t404 = (0x2b * extract<7:0>(v7587))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e08520: mov rax, qword ptr [r12]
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

    // 0x180a80fe8: imul rdx, r13
    rdx = v3303;

    // 0x180a80ff3: sub rcx, rbx
    rcx = t4;

    // 0x180a80ff6: sub rcx, rdx
    rcx = t5;

    // 0x180a80ff9: add rdx, rbx
    rdx = t6;

    // 0x180a80ffc: imul rcx, r11
    rcx = v3325;

    // 0x180a81000: mov rsi, qword ptr [rcx + rdx]
    rsi = v2942;

    // 0x180a81030: mov rdi, rsi
    rdi = v3345;

    // 0x180a8103a: mov rbx, rsi
    rbx = v3345;

    // 0x180a81054: add rsi, rax
    rsi = t7;

    // 0x180a81061: sub rdx, rsi
    rdx = t8;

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
    rdi = t9;

    // 0x180a810b2: add rdi, rcx
    rdi = t10;

    // 0x180a810c0: lea r8, [rdx + rcx]
    r8 = t11;

    // 0x180a810c4: imul r8, r10
    r8 = v3577;

    // 0x180a810c8: mov rbx, r10
    rbx = v3573;

    // 0x180a810cf: sub rdi, r8
    rdi = t12;

    // 0x180a810dc: add r10, rdi
    r10 = t13;

    // 0x180a810e6: add rdx, rdi
    rdx = t14;

    // 0x180a810e9: sub rdx, r8
    rdx = t15;

    // 0x180a810ec: add r8, rsi
    r8 = t16;

    // 0x180a810ef: imul r10, r13
    r10 = v3606;

    // 0x180a810f3: sub rdx, r10
    rdx = t17;

    // 0x180a810f6: add r8, r10
    r8 = t18;

    // 0x180a810fd: imul rdx, r11
    rdx = v3644;

    // 0x180a81101: add r8, rdx
    r8 = t19;

    // 0x180a8110e: mov r14, qword ptr [rdx + r8]
    r14 = v2942;

    // 0x180a8111f: mov r10, rax
    r10 = v3017;

    // 0x180a81129: mov rsi, rax
    rsi = v3017;

    // 0x180a8112c: sub rsi, rdi
    rsi = t20;

    // 0x180a8112f: add rsi, rdx
    rsi = t21;

    // 0x180a8113c: add rdx, rsi
    rdx = t22;

    // 0x180a8113f: imul rdx, r11
    rdx = v3729;

    // 0x180a81147: sub r10, rcx
    r10 = t23;

    // 0x180a8114a: mov rax, rcx
    rax = v3575;

    // 0x180a81150: mov rdx, rbx
    rdx = v3583;

    // 0x180a81153: imul rdx, rax
    rdx = v3753;

    // 0x180a8116e: mov r9, r14
    r9 = v3685;

    // 0x180a81195: add r10, rcx
    r10 = t24;

    // 0x180a811a2: mov r14, r8
    r14 = v3741;

    // 0x180a811a5: xor r14, rbx
    r14 = v3851;

    // 0x180a811ac: mov rcx, r14
    rcx = v3862;

    // 0x180a811b3: mov r11, r14
    r11 = v3862;

    // 0x180a811c7: add rdi, r10
    rdi = t25;

    // 0x180a811db: mov r14, r8
    r14 = v3741;

    // 0x180a811de: xor r14, rbx
    r14 = v3912;

    // 0x180a811e5: mov rcx, r14
    rcx = v3923;

    // 0x180a811ec: mov r10, r14
    r10 = v3923;

    // 0x180a8120a: mov r14, r8
    r14 = v3741;

    // 0x180a81214: xor r14, rbx
    r14 = v3970;

    // 0x180a8121b: mov rcx, r14
    rcx = v3992;

    // 0x180a81222: mov r15, r14
    r15 = v3992;

    // 0x180a81254: imul rsi, r13
    rsi = v3826;

    // 0x180a81271: mov r15, r8
    r15 = v3741;

    // 0x180a81274: xor r15, r14
    r15 = v4098;

    // 0x180a8127b: mov rcx, r15
    rcx = v4109;

    // 0x180a81289: mov r12, r15
    r12 = v4109;

    // 0x180a812bf: add rax, rdi
    rax = v4207;

    // 0x180a812c5: imul rax, qword ptr [rbp - 0x10]
    rax = v4219;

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

    // 0x180a814e5: imul r8, rax
    r8 = v4849;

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

    // 0x180a81641: lea r12, [r8 + rsi]
    r12 = v4857;

    // 0x180a8165f: imul r13, rax
    r13 = v5284;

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

    // 0x180a816ff: sub rax, rsi
    rax = v5505;

    // 0x180a81712: mov r9, qword ptr [rbp - 0x58]
    r9 = v4181;

    // 0x180a81723: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3741;

    // 0x180a8172a: xor r11, rax
    r11 = v5548;

    // 0x180a81731: mov rcx, r11
    rcx = v5559;

    // 0x180a81738: mov rbx, r11
    rbx = v5559;

    // 0x180a81753: sub rbx, rsi
    rbx = v5614;

    // 0x180a81756: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5410;

    // 0x180a81764: sub rbx, r14
    rbx = v5636;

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
    rax = t26;

    // 0x180a817c1: or rdx, qword ptr [rbp - 0xa8]
    rdx = v5292;

    // 0x180a817c8: mov r9, rdx
    r9 = v5761;

    // 0x180a817e5: or rsi, r9
    rsi = v5768;

    // 0x180a817e8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3004;

    // 0x180a817ec: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3685;

    // 0x180a817f3: sub rcx, r14
    rcx = t27;

    // 0x180a817f6: imul rcx, rsi
    rcx = v5826;

    // 0x180a817fe: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3019;

    // 0x180a81809: imul rcx, rsi
    rcx = v5851;

    // 0x180a81811: or rsi, r11
    rsi = v5815;

    // 0x180a81818: imul rax, rsi
    rax = v5753;

    // 0x180a8181c: add rax, r8
    rax = t28;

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
    r10 = t29;

    // 0x180a81864: mov r9, r10
    r9 = v5964;

    // 0x180a81867: sub r9, rax
    r9 = t30;

    // 0x180a81874: add r9, r12
    r9 = t31;

    // 0x180a81877: mov r11, qword ptr [rbp - 0x60]
    r11 = v3573;

    // 0x180a8187b: mov r15, qword ptr [rbp - 0x38]
    r15 = v4574;

    // 0x180a8187f: or r15, r11
    r15 = v5991;

    // 0x180a81882: imul r9, r15
    r9 = v5983;

    // 0x180a81886: add r9, rax
    r9 = t32;

    // 0x180a818c1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4829;

    // 0x180a818c5: or rsi, qword ptr [rbp - 0xb0]
    rsi = v6063;

    // 0x180a818cc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2976;

    // 0x180a818d0: sub rdx, r9
    rdx = t33;

    // 0x180a818d3: add rdx, r12
    rdx = t34;

    // 0x180a818d6: mov r12, rdx
    r12 = v6082;

    // 0x180a818d9: mov rdx, rax
    rdx = v6025;

    // 0x180a818dc: xor rdx, rcx
    rdx = t35;

    // 0x180a818e3: mov rax, rbx
    rax = v5747;

    // 0x180a818e6: mov r8, r14
    r8 = v5824;

    // 0x180a818e9: sub rax, r14
    rax = t36;

    // 0x180a818f0: sub r10, rcx
    r10 = t37;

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
    r14 = t38;

    // 0x180a81913: sub r14, r15
    r14 = t39;

    // 0x180a8191d: imul r14, rsi
    r14 = v6175;

    // 0x180a81921: mov rax, rcx
    rax = v5962;

    // 0x180a81924: xor rdi, rcx
    rdi = t40;

    // 0x180a81927: add rax, r10
    rax = t41;

    // 0x180a8192e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3237;

    // 0x180a81935: sub rcx, rax
    rcx = t42;

    // 0x180a81938: imul rcx, rsi
    rcx = v6228;

    // 0x180a81943: add r13, rbx
    r13 = v6157;

    // 0x180a8194a: mov rax, qword ptr [rbp - 0x18]
    rax = v3034;

    // 0x180a81951: imul rax, rsi
    rax = v6272;

    // 0x180a81959: mov rcx, rsi
    rcx = v6065;

    // 0x180a8196c: imul rax, r11
    rax = v6299;

    // 0x180a81981: imul rsi, rcx
    rsi = v6324;

    // 0x180a81989: mov r11, rcx
    r11 = v6295;

    // 0x180a8198c: imul r11, r12
    r11 = v6090;

    // 0x180a81990: mov r8, rdx
    r8 = v6094;

    // 0x180a81993: sub r8, r9
    r8 = t43;

    // 0x180a81996: sub r8, r11
    r8 = t44;

    // 0x180a819a3: add r8, rcx
    r8 = t45;

    // 0x180a819a6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5292;

    // 0x180a819ad: imul r8, rsi
    r8 = v6373;

    // 0x180a819b1: sub r12, r11
    r12 = t46;

    // 0x180a819b4: sub r12, r8
    r12 = t47;

    // 0x180a819b7: mov r13, qword ptr [rbp - 0x98]
    r13 = v5410;

    // 0x180a819d0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3261;

    // 0x180a819d7: sub rdx, r9
    rdx = t48;

    // 0x180a819da: add rdx, rbx
    rdx = t49;

    // 0x180a819dd: sub rdx, r11
    rdx = t50;

    // 0x180a819e0: sub rdx, r8
    rdx = t51;

    // 0x180a819e3: sub rdx, r12
    rdx = v6444;

    // 0x180a819f0: add rax, rdx
    rax = t52;

    // 0x180a819f3: add r11, r9
    r11 = t53;

    // 0x180a819f6: add r11, r8
    r11 = t54;

    // 0x180a819f9: add r11, r12
    r11 = v6478;

    // 0x180a81a06: add rdx, r11
    rdx = t55;

    // 0x180a81a09: mov r9, qword ptr [rbp - 0x58]
    r9 = v5541;

    // 0x180a81a11: add rdx, rax
    rdx = v6496;

    // 0x180a81a14: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180a81a20: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3685;

    // 0x180a81a27: lea rax, [r15 + r8]
    rax = t56;

    // 0x180a81a2b: add r15, r14
    r15 = t57;

    // 0x180a81a2e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6116;

    // 0x180a81a32: sub rcx, r15
    rcx = t58;

    // 0x180a81a35: imul rcx, rsi
    rcx = v6545;

    // 0x180a81a39: mov r11, rsi
    r11 = v6381;

    // 0x180a81a3c: add r14, rcx
    r14 = t59;

    // 0x180a81a3f: add rax, r14
    rax = t60;

    // 0x180a81a42: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6175;

    // 0x180a81a49: sub rsi, r14
    rsi = t61;

    // 0x180a81a4c: sub rdi, r8
    rdi = t62;

    // 0x180a81a4f: mov rdx, rdi
    rdx = v6585;

    // 0x180a81a52: sub rdx, r15
    rdx = t63;

    // 0x180a81a55: sub rdx, rcx
    rdx = t64;

    // 0x180a81a5c: add rax, rsi
    rax = v6567;

    // 0x180a81a5f: sub rdx, rsi
    rdx = v6603;

    // 0x180a81a66: add rdx, rax
    rdx = v6615;

    // 0x180a81a71: add rbx, qword ptr [rbp - 0x118]
    rbx = t65;

    // 0x180a81a82: add rax, rbx
    rax = t66;

    // 0x180a81a89: add rax, qword ptr [rbp - 0x110]
    rax = v3002;

    // 0x180a81a98: mov rax, qword ptr [rbp - 0x78]
    rax = v5834;

    // 0x180a81a9c: add r8, rax
    r8 = t67;

    // 0x180a81a9f: sub rdi, rax
    rdi = t68;

    // 0x180a81aa6: add rdi, r8
    rdi = v6697;

    // 0x180a81ab1: mov rax, qword ptr [rbp - 0x108]
    rax = v3017;

    // 0x180a81ab8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3111;

    // 0x180a81abf: sub rax, rcx
    rax = t69;

    // 0x180a81ac2: imul rax, qword ptr [rbp - 0x48]
    rax = v6740;

    // 0x180a81ac7: add rax, rcx
    rax = t70;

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

    // 0x180a81b0e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5859;

    // 0x180a81b1c: add rcx, rdx
    rcx = v6829;

    // 0x180a81b27: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6094;

    // 0x180a81b2b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6207;

    // 0x180a81b2f: sub rsi, rdx
    rsi = t71;

    // 0x180a81b32: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6236;

    // 0x180a81b39: sub rsi, rcx
    rsi = t72;

    // 0x180a81b3c: add r10, rcx
    r10 = t73;

    // 0x180a81b3f: add rcx, rdx
    rcx = t74;

    // 0x180a81b42: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5761;

    // 0x180a81b46: imul rsi, rdx
    rsi = v6882;

    // 0x180a81b4a: add r10, rsi
    r10 = t75;

    // 0x180a81b4d: add rcx, rsi
    rcx = t76;

    // 0x180a81b50: neg r10
    r10 = t77;

    // 0x180a81b57: add rcx, r10
    rcx = v6920;

    // 0x180a81b62: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6025;

    // 0x180a81b66: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6251;

    // 0x180a81b6d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6280;

    // 0x180a81b74: imul rsi, rdx
    rsi = v6973;

    // 0x180a81b78: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3741;

    // 0x180a81b8b: add rcx, rsi
    rcx = v6981;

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

    // 0x180a81c26: imul rcx, r11
    rcx = v7166;

    // 0x180a81c3e: sub rsi, rdx
    rsi = v7178;

    // 0x180a81c41: mov r8, rsi
    r8 = v7200;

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
    r8 = t78;

    // 0x180198977: mov r14, r8
    r14 = v7460;

    // 0x18019897a: shr r14, 0x20
    r14 = t79;

    // 0x18019897e: mov rcx, r8
    rcx = v7460;

    // 0x180198981: shr rcx, 0x3c
    rcx = t80;

    // 0x180198985: shr r14, cl
    r14 = t81;

    // 0x180198988: mov rsi, rdx
    rsi = v7324;

    // 0x18019898b: xor r14, r8
    r14 = t82;

    // 0x18019898e: imul r14, rax
    r14 = t83;

    // 0x180198992: xor r14, rdi
    r14 = t84;

    // 0x18019899f: imul rax, r14
    rax = t85;

    // 0x1801989aa: neg rax
    rax = t86;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t87;

    // 0x1801989c6: neg rax
    rax = t88;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t89;

    // 0x1801989e2: neg rax
    rax = t90;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t91;

    // 0x180198a01: xor r8, rdi
    r8 = t92;

    // 0x180198a04: xor r8, rax
    r8 = t93;

    // 0x180198a11: imul rax, r14
    rax = t94;

    // 0x180198a1c: sub r9, rax
    r9 = t95;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t96;
    *(uint8_t*)0x7fff001fee4e = t97;
    *(uint8_t*)0x7fff001fee4d = t98;
    *(uint8_t*)0x7fff001fee4c = t99;
    *(uint8_t*)0x7fff001fee4b = t100;
    *(uint8_t*)0x7fff001fee4a = t101;
    *(uint8_t*)0x7fff001fee49 = t102;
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
    *(uint8_t*)0x7fff001fee7f = t103;
    *(uint8_t*)0x7fff001fee7e = t104;
    *(uint8_t*)0x7fff001fee7d = t105;
    *(uint8_t*)0x7fff001fee7c = t106;
    *(uint8_t*)0x7fff001fee7b = t107;
    *(uint8_t*)0x7fff001fee7a = t108;
    *(uint8_t*)0x7fff001fee79 = t109;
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
    *(uint8_t*)0x7fff001fee27 = t110;
    *(uint8_t*)0x7fff001fee26 = t111;
    *(uint8_t*)0x7fff001fee25 = t112;
    *(uint8_t*)0x7fff001fee24 = t113;
    *(uint8_t*)0x7fff001fee23 = t114;
    *(uint8_t*)0x7fff001fee22 = t115;
    *(uint8_t*)0x7fff001fee21 = t116;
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
    *(uint8_t*)0x7fff001feebf = t117;
    *(uint8_t*)0x7fff001feebe = t118;
    *(uint8_t*)0x7fff001feebd = t119;
    *(uint8_t*)0x7fff001feebc = t120;
    *(uint8_t*)0x7fff001feebb = t121;
    *(uint8_t*)0x7fff001feeba = t122;
    *(uint8_t*)0x7fff001feeb9 = t123;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t124;
    *(uint8_t*)0x7fff001feec6 = t125;
    *(uint8_t*)0x7fff001feec5 = t126;
    *(uint8_t*)0x7fff001feec4 = t127;
    *(uint8_t*)0x7fff001feec3 = t128;
    *(uint8_t*)0x7fff001feec2 = t129;
    *(uint8_t*)0x7fff001feec1 = t130;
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
    *(uint8_t*)0x7fff001feee7 = t131;
    *(uint8_t*)0x7fff001feee6 = t132;
    *(uint8_t*)0x7fff001feee5 = t133;
    *(uint8_t*)0x7fff001feee4 = t134;
    *(uint8_t*)0x7fff001feee3 = t135;
    *(uint8_t*)0x7fff001feee2 = t136;
    *(uint8_t*)0x7fff001feee1 = t137;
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
    *(uint8_t*)0x7fff001feeff = t138;
    *(uint8_t*)0x7fff001feefe = t139;
    *(uint8_t*)0x7fff001feefd = t140;
    *(uint8_t*)0x7fff001feefc = t141;
    *(uint8_t*)0x7fff001feefb = t142;
    *(uint8_t*)0x7fff001feefa = t143;
    *(uint8_t*)0x7fff001feef9 = t144;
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
    *(uint8_t*)0x7fff001fef0f = t145;
    *(uint8_t*)0x7fff001fef0e = t146;
    *(uint8_t*)0x7fff001fef0d = t147;
    *(uint8_t*)0x7fff001fef0c = t148;
    *(uint8_t*)0x7fff001fef0b = t149;
    *(uint8_t*)0x7fff001fef0a = t150;
    *(uint8_t*)0x7fff001fef09 = t151;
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
    *(uint8_t*)0x7fff001fef37 = t152;
    *(uint8_t*)0x7fff001fef36 = t153;
    *(uint8_t*)0x7fff001fef35 = t154;
    *(uint8_t*)0x7fff001fef34 = t155;
    *(uint8_t*)0x7fff001fef33 = t156;
    *(uint8_t*)0x7fff001fef32 = t157;
    *(uint8_t*)0x7fff001fef31 = t158;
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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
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
    *(uint8_t*)0x7fff001fef7f = t166;
    *(uint8_t*)0x7fff001fef7e = t167;
    *(uint8_t*)0x7fff001fef7d = t168;
    *(uint8_t*)0x7fff001fef7c = t169;
    *(uint8_t*)0x7fff001fef7b = t170;
    *(uint8_t*)0x7fff001fef7a = t171;
    *(uint8_t*)0x7fff001fef79 = t172;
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
    *(uint8_t*)0x7fff001fefbf = t173;
    *(uint8_t*)0x7fff001fefbe = t174;
    *(uint8_t*)0x7fff001fefbd = t175;
    *(uint8_t*)0x7fff001fefbc = t176;
    *(uint8_t*)0x7fff001fefbb = t177;
    *(uint8_t*)0x7fff001fefba = t178;
    *(uint8_t*)0x7fff001fefb9 = t179;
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

    // 0x1803d60da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e08531: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e08542: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a80dd1: push rbp
    *(uint8_t*)0x7fff001fee37 = t173;
    *(uint8_t*)0x7fff001fee36 = t174;
    *(uint8_t*)0x7fff001fee35 = t175;
    *(uint8_t*)0x7fff001fee34 = t176;
    *(uint8_t*)0x7fff001fee33 = t177;
    *(uint8_t*)0x7fff001fee32 = t178;
    *(uint8_t*)0x7fff001fee31 = t179;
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
    *(bytes<0>*)<sym> = 0xa9a46d7d5284d2c;

    // 0x180a80e42: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x7f865e86a14f12e6;

    // 0x180a80e53: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x7f865e86a14f12e5;

    // 0x180a80e8b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t180;
    *(uint8_t*)0x7fff001fedce = t181;
    *(uint8_t*)0x7fff001fedcd = t182;
    *(uint8_t*)0x7fff001fedcc = t183;
    *(uint8_t*)0x7fff001fedcb = t184;
    *(uint8_t*)0x7fff001fedca = t185;
    *(uint8_t*)0x7fff001fedc9 = t186;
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
    *(uint8_t*)0x7fff001fede7 = t187;
    *(uint8_t*)0x7fff001fede6 = t188;
    *(uint8_t*)0x7fff001fede5 = t189;
    *(uint8_t*)0x7fff001fede4 = t190;
    *(uint8_t*)0x7fff001fede3 = t191;
    *(uint8_t*)0x7fff001fede2 = t192;
    *(uint8_t*)0x7fff001fede1 = t193;
    *(uint64_t*)0x7fff001fede0 = v2976;

    // 0x180a80eac: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t194;
    *(uint8_t*)0x7fff001feda6 = t195;
    *(uint8_t*)0x7fff001feda5 = t196;
    *(uint8_t*)0x7fff001feda4 = t197;
    *(uint8_t*)0x7fff001feda3 = t198;
    *(uint8_t*)0x7fff001feda2 = t199;
    *(uint8_t*)0x7fff001feda1 = t200;
    *(uint64_t*)0x7fff001feda0 = v2989;

    // 0x180a80ec3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t201;
    *(uint8_t*)0x7fff001fedbe = t202;
    *(uint8_t*)0x7fff001fedbd = t203;
    *(uint8_t*)0x7fff001fedbc = t204;
    *(uint8_t*)0x7fff001fedbb = t205;
    *(uint8_t*)0x7fff001fedba = t206;
    *(uint8_t*)0x7fff001fedb9 = t207;
    *(uint64_t*)0x7fff001fedb8 = v3004;

    // 0x180a80edf: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t208;
    *(uint8_t*)0x7fff001fedb6 = t209;
    *(uint8_t*)0x7fff001fedb5 = t210;
    *(uint8_t*)0x7fff001fedb4 = t211;
    *(uint8_t*)0x7fff001fedb3 = t212;
    *(uint8_t*)0x7fff001fedb2 = t213;
    *(uint8_t*)0x7fff001fedb1 = t214;
    *(uint64_t*)0x7fff001fedb0 = v3021;

    // 0x180a80eeb: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3034;

    // 0x180a80ef9: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fed57 = 0xa5;
    *(uint8_t*)0x7fff001fed56 = 0x1d;
    *(uint8_t*)0x7fff001fed55 = 0x46;
    *(uint8_t*)0x7fff001fed54 = 0x7e;
    *(uint8_t*)0x7fff001fed53 = 0xa4;
    *(uint8_t*)0x7fff001fed52 = 0x4f;
    *(uint8_t*)0x7fff001fed51 = 0xcf;
    *(uint64_t*)0x7fff001fed50 = v2942;

    // 0x180a80f35: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xa5;
    *(uint8_t*)0x7fff001fed16 = 0x1d;
    *(uint8_t*)0x7fff001fed15 = 0x46;
    *(uint8_t*)0x7fff001fed14 = 0x7e;
    *(uint8_t*)0x7fff001fed13 = 0xa4;
    *(uint8_t*)0x7fff001fed12 = 0x4f;
    *(uint8_t*)0x7fff001fed11 = 0xcf;
    *(uint64_t*)0x7fff001fed10 = v3111;

    // 0x180a80f74: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3175;

    // 0x180a80fad: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3237;

    // 0x180a80fc7: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t215;
    *(uint8_t*)0x7fff001fed26 = t216;
    *(uint8_t*)0x7fff001fed25 = t217;
    *(uint8_t*)0x7fff001fed24 = t218;
    *(uint8_t*)0x7fff001fed23 = t219;
    *(uint8_t*)0x7fff001fed22 = t220;
    *(uint8_t*)0x7fff001fed21 = t221;
    *(uint64_t*)0x7fff001fed20 = v3002;

    // 0x180a80fd1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t222;
    *(uint8_t*)0x7fff001fed1e = t223;
    *(uint8_t*)0x7fff001fed1d = t224;
    *(uint8_t*)0x7fff001fed1c = t225;
    *(uint8_t*)0x7fff001fed1b = t226;
    *(uint8_t*)0x7fff001fed1a = t227;
    *(uint8_t*)0x7fff001fed19 = t228;
    *(uint64_t*)0x7fff001fed18 = v3274;

    // 0x180a8101e: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3019;

    // 0x180a8103d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xa5;
    *(uint8_t*)0x7fff001fed66 = 0x1d;
    *(uint8_t*)0x7fff001fed65 = 0x46;
    *(uint8_t*)0x7fff001fed64 = 0x7e;
    *(uint8_t*)0x7fff001fed63 = 0xa4;
    *(uint8_t*)0x7fff001fed62 = 0x4f;
    *(uint8_t*)0x7fff001fed61 = 0xcf;
    *(uint64_t*)0x7fff001fed60 = v3345;

    // 0x180a8106f: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x8971db0400;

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
    *(uint8_t*)0x7fff001fed2f = t229;
    *(uint8_t*)0x7fff001fed2e = t230;
    *(uint8_t*)0x7fff001fed2d = t231;
    *(uint8_t*)0x7fff001fed2c = t232;
    *(uint8_t*)0x7fff001fed2b = t233;
    *(uint8_t*)0x7fff001fed2a = t234;
    *(uint8_t*)0x7fff001fed29 = t235;
    *(uint64_t*)0x7fff001fed28 = v3017;

    // 0x180a81161: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0xe0;
    *(uint8_t*)0x7fff001fee2e = 0xbb;
    *(uint8_t*)0x7fff001fee2d = 0x90;
    *(uint8_t*)0x7fff001fee2c = 0x8d;
    *(uint8_t*)0x7fff001fee2b = 0x97;
    *(uint8_t*)0x7fff001fee2a = 0x7;
    *(uint8_t*)0x7fff001fee29 = 0xae;
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x180a81171: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xa5;
    *(uint8_t*)0x7fff001fed7e = 0x1d;
    *(uint8_t*)0x7fff001fed7d = 0x46;
    *(uint8_t*)0x7fff001fed7c = 0x7e;
    *(uint8_t*)0x7fff001fed7b = 0xa4;
    *(uint8_t*)0x7fff001fed7a = 0x4f;
    *(uint8_t*)0x7fff001fed79 = 0xcf;
    *(uint64_t*)0x7fff001fed78 = v3685;

    // 0x180a8120d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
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
    *(bytes<0>*)<sym> = 0x3f3348363bc5d33f;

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
    *(uint8_t*)0x7fff001fedbf = t236;
    *(uint8_t*)0x7fff001fedbe = t237;
    *(uint8_t*)0x7fff001fedbd = t238;
    *(uint8_t*)0x7fff001fedbc = t239;
    *(uint8_t*)0x7fff001fedbb = t240;
    *(uint8_t*)0x7fff001fedba = t241;
    *(uint8_t*)0x7fff001fedb9 = t242;
    *(uint64_t*)0x7fff001fedb8 = v5834;

    // 0x180a8180d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x5a;
    *(uint8_t*)0x7fff001fedc6 = 0xe3;
    *(uint8_t*)0x7fff001fedc5 = 0x19;
    *(uint8_t*)0x7fff001fedc4 = 0x81;
    *(uint8_t*)0x7fff001fedc3 = 0x5b;
    *(uint8_t*)0x7fff001fedc2 = 0xb0;
    *(uint8_t*)0x7fff001fedc1 = 0x34;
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
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
    *(uint64_t*)0x7fff001fee48 = v5896;

    // 0x180a818a3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x50;
    *(uint8_t*)0x7fff001fedf6 = 0xf6;
    *(uint8_t*)0x7fff001fedf5 = 0x63;
    *(uint8_t*)0x7fff001fedf4 = 0xc3;
    *(uint8_t*)0x7fff001fedf3 = 0x66;
    *(uint8_t*)0x7fff001fedf2 = 0xb8;
    *(uint8_t*)0x7fff001fedf1 = 0x4f;
    *(uint64_t*)0x7fff001fedf0 = v6025;

    // 0x180a818df: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t250;
    *(uint8_t*)0x7fff001fee16 = t251;
    *(uint8_t*)0x7fff001fee15 = t252;
    *(uint8_t*)0x7fff001fee14 = t253;
    *(uint8_t*)0x7fff001fee13 = t254;
    *(uint8_t*)0x7fff001fee12 = t255;
    *(uint8_t*)0x7fff001fee11 = t256;
    *(uint64_t*)0x7fff001fee10 = v6094;

    // 0x180a818ec: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t257;
    *(uint8_t*)0x7fff001fedce = t258;
    *(uint8_t*)0x7fff001fedcd = t259;
    *(uint8_t*)0x7fff001fedcc = t260;
    *(uint8_t*)0x7fff001fedcb = t261;
    *(uint8_t*)0x7fff001fedca = t262;
    *(uint8_t*)0x7fff001fedc9 = t263;
    *(uint64_t*)0x7fff001fedc8 = v6116;

    // 0x180a81916: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t264;
    *(uint8_t*)0x7fff001feda6 = t265;
    *(uint8_t*)0x7fff001feda5 = t266;
    *(uint8_t*)0x7fff001feda4 = t267;
    *(uint8_t*)0x7fff001feda3 = t268;
    *(uint8_t*)0x7fff001feda2 = t269;
    *(uint8_t*)0x7fff001feda1 = t270;
    *(uint64_t*)0x7fff001feda0 = v6175;

    // 0x180a8192a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t271;
    *(uint8_t*)0x7fff001fedb6 = t272;
    *(uint8_t*)0x7fff001fedb5 = t273;
    *(uint8_t*)0x7fff001fedb4 = t274;
    *(uint8_t*)0x7fff001fedb3 = t275;
    *(uint8_t*)0x7fff001fedb2 = t276;
    *(uint8_t*)0x7fff001fedb1 = t277;
    *(uint64_t*)0x7fff001fedb0 = v6207;

    // 0x180a8193c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t278;
    *(uint8_t*)0x7fff001fedae = t279;
    *(uint8_t*)0x7fff001fedad = t280;
    *(uint8_t*)0x7fff001fedac = t281;
    *(uint8_t*)0x7fff001fedab = t282;
    *(uint8_t*)0x7fff001fedaa = t283;
    *(uint8_t*)0x7fff001feda9 = t284;
    *(uint64_t*)0x7fff001feda8 = v6236;

    // 0x180a81946: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x11;
    *(uint8_t*)0x7fff001fede6 = 0xcb;
    *(uint8_t*)0x7fff001fede5 = 0x58;
    *(uint8_t*)0x7fff001fede4 = 0x93;
    *(uint8_t*)0x7fff001fede3 = 0xc4;
    *(uint8_t*)0x7fff001fede2 = 0x15;
    *(uint8_t*)0x7fff001fede1 = 0x9;
    *(uint64_t*)0x7fff001fede0 = v6251;

    // 0x180a81955: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xee;
    *(uint8_t*)0x7fff001fee1e = 0x34;
    *(uint8_t*)0x7fff001fee1d = 0xa7;
    *(uint8_t*)0x7fff001fee1c = 0x6c;
    *(uint8_t*)0x7fff001fee1b = 0x3b;
    *(uint8_t*)0x7fff001fee1a = 0xea;
    *(uint8_t*)0x7fff001fee19 = 0xf6;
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
    *(uint8_t*)0x7fff001fee07 = 0x8c;
    *(uint8_t*)0x7fff001fee06 = 0xe0;
    *(uint8_t*)0x7fff001fee05 = 0x21;
    *(uint8_t*)0x7fff001fee04 = 0x51;
    *(uint8_t*)0x7fff001fee03 = 0xf6;
    *(uint8_t*)0x7fff001fee02 = 0x57;
    *(uint8_t*)0x7fff001fee01 = 0x25;
    *(uint64_t*)0x7fff001fee00 = v6332;

    // 0x180a81a1b: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t285;
    *(uint8_t*)0x7fff001feebe = t286;
    *(uint8_t*)0x7fff001feebd = t287;
    *(uint8_t*)0x7fff001feebc = t288;
    *(uint8_t*)0x7fff001feebb = t289;
    *(uint8_t*)0x7fff001feeba = t290;
    *(uint8_t*)0x7fff001feeb9 = t291;
    *(uint64_t*)0x7fff001feeb8 = v6510;

    // 0x180a81a69: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t292;
    *(uint8_t*)0x7fff001feec6 = t293;
    *(uint8_t*)0x7fff001feec5 = t294;
    *(uint8_t*)0x7fff001feec4 = t295;
    *(uint8_t*)0x7fff001feec3 = t296;
    *(uint8_t*)0x7fff001feec2 = t297;
    *(uint8_t*)0x7fff001feec1 = t298;
    *(uint64_t*)0x7fff001feec0 = v6635;

    // 0x180a81a90: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t299;
    *(uint8_t*)0x7fff001feee6 = t300;
    *(uint8_t*)0x7fff001feee5 = t301;
    *(uint8_t*)0x7fff001feee4 = t302;
    *(uint8_t*)0x7fff001feee3 = t303;
    *(uint8_t*)0x7fff001feee2 = t304;
    *(uint8_t*)0x7fff001feee1 = t305;
    *(uint64_t*)0x7fff001feee0 = v6676;

    // 0x180a81aa9: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t306;
    *(uint8_t*)0x7fff001feefe = t307;
    *(uint8_t*)0x7fff001feefd = t308;
    *(uint8_t*)0x7fff001feefc = t309;
    *(uint8_t*)0x7fff001feefb = t310;
    *(uint8_t*)0x7fff001feefa = t311;
    *(uint8_t*)0x7fff001feef9 = t312;
    *(uint64_t*)0x7fff001feef8 = v6717;

    // 0x180a81aca: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t313;
    *(uint8_t*)0x7fff001fef36 = t314;
    *(uint8_t*)0x7fff001fef35 = t315;
    *(uint8_t*)0x7fff001fef34 = t316;
    *(uint8_t*)0x7fff001fef33 = t317;
    *(uint8_t*)0x7fff001fef32 = t318;
    *(uint8_t*)0x7fff001fef31 = t319;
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
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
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
    *(uint8_t*)0x7fff001feff7 = t327;
    *(uint8_t*)0x7fff001feff6 = t328;
    *(uint8_t*)0x7fff001feff5 = t329;
    *(uint8_t*)0x7fff001feff4 = t330;
    *(uint8_t*)0x7fff001feff3 = t331;
    *(uint8_t*)0x7fff001feff2 = t332;
    *(uint8_t*)0x7fff001feff1 = t333;
    *(uint64_t*)0x7fff001feff0 = v7330;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t334;
    *(uint8_t*)0x7fff001fefee = t335;
    *(uint8_t*)0x7fff001fefed = t336;
    *(uint8_t*)0x7fff001fefec = t337;
    *(uint8_t*)0x7fff001fefeb = t338;
    *(uint8_t*)0x7fff001fefea = t339;
    *(uint8_t*)0x7fff001fefe9 = t340;
    *(uint64_t*)0x7fff001fefe8 = v7334;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t341;
    *(uint8_t*)0x7fff001fefe6 = t342;
    *(uint8_t*)0x7fff001fefe5 = t343;
    *(uint8_t*)0x7fff001fefe4 = t344;
    *(uint8_t*)0x7fff001fefe3 = t345;
    *(uint8_t*)0x7fff001fefe2 = t346;
    *(uint8_t*)0x7fff001fefe1 = t347;
    *(uint64_t*)0x7fff001fefe0 = v7350;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t348;
    *(uint8_t*)0x7fff001fefde = t349;
    *(uint8_t*)0x7fff001fefdd = t350;
    *(uint8_t*)0x7fff001fefdc = t351;
    *(uint8_t*)0x7fff001fefdb = t352;
    *(uint8_t*)0x7fff001fefda = t353;
    *(uint8_t*)0x7fff001fefd9 = t354;
    *(uint64_t*)0x7fff001fefd8 = v7308;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t355;
    *(uint8_t*)0x7fff001fefd6 = t356;
    *(uint8_t*)0x7fff001fefd5 = t357;
    *(uint8_t*)0x7fff001fefd4 = t358;
    *(uint8_t*)0x7fff001fefd3 = t359;
    *(uint8_t*)0x7fff001fefd2 = t360;
    *(uint8_t*)0x7fff001fefd1 = t361;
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
    *(uint8_t*)0x5c5897c6460dd94c = t362;
    *(uint8_t*)0x5c5897c6460dd94c = t362;

    // 0xf74c582c874d34dc: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t363;
    *(uint8_t*)0x5c5897c6460dd94c = t363;

    // 0xf74c582c874d34de: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t364;
    *(uint8_t*)0x5c5897c6460dd94c = t364;

    // 0xf74c582c874d34e0: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t365;
    *(uint8_t*)0x5c5897c6460dd94c = t365;

    // 0xf74c582c874d34e2: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t366;
    *(uint8_t*)0x5c5897c6460dd94c = t366;

    // 0xf74c582c874d34e4: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t367;
    *(uint8_t*)0x5c5897c6460dd94c = t367;

    // 0xf74c582c874d34e6: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t368;
    *(uint8_t*)0x5c5897c6460dd94c = t368;

    // 0xf74c582c874d34e8: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t369;
    *(uint8_t*)0x5c5897c6460dd94c = t369;

    // 0xf74c582c874d34ea: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t370;
    *(uint8_t*)0x5c5897c6460dd94c = t370;

    // 0xf74c582c874d34ec: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t371;
    *(uint8_t*)0x5c5897c6460dd94c = t371;

    // 0xf74c582c874d34ee: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t372;
    *(uint8_t*)0x5c5897c6460dd94c = t372;

    // 0xf74c582c874d34f0: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t373;
    *(uint8_t*)0x5c5897c6460dd94c = t373;

    // 0xf74c582c874d34f2: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t374;
    *(uint8_t*)0x5c5897c6460dd94c = t374;

    // 0xf74c582c874d34f4: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t375;
    *(uint8_t*)0x5c5897c6460dd94c = t375;

    // 0xf74c582c874d34f6: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t376;
    *(uint8_t*)0x5c5897c6460dd94c = t376;

    // 0xf74c582c874d34f8: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t377;
    *(uint8_t*)0x5c5897c6460dd94c = t377;

    // 0xf74c582c874d34fa: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t378;
    *(uint8_t*)0x5c5897c6460dd94c = t378;

    // 0xf74c582c874d34fc: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t379;
    *(uint8_t*)0x5c5897c6460dd94c = t379;

    // 0xf74c582c874d34fe: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t380;
    *(uint8_t*)0x5c5897c6460dd94c = t380;

    // 0xf74c582c874d3500: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t381;
    *(uint8_t*)0x5c5897c6460dd94c = t381;

    // 0xf74c582c874d3502: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t382;
    *(uint8_t*)0x5c5897c6460dd94c = t382;

    // 0xf74c582c874d3504: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t383;
    *(uint8_t*)0x5c5897c6460dd94c = t383;

    // 0xf74c582c874d3506: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t384;
    *(uint8_t*)0x5c5897c6460dd94c = t384;

    // 0xf74c582c874d3508: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t385;
    *(uint8_t*)0x5c5897c6460dd94c = t385;

    // 0xf74c582c874d350a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t386;
    *(uint8_t*)0x5c5897c6460dd94c = t386;

    // 0xf74c582c874d350c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t387;
    *(uint8_t*)0x5c5897c6460dd94c = t387;

    // 0xf74c582c874d350e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t388;
    *(uint8_t*)0x5c5897c6460dd94c = t388;

    // 0xf74c582c874d3510: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t389;
    *(uint8_t*)0x5c5897c6460dd94c = t389;

    // 0xf74c582c874d3512: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t390;
    *(uint8_t*)0x5c5897c6460dd94c = t390;

    // 0xf74c582c874d3514: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t391;
    *(uint8_t*)0x5c5897c6460dd94c = t391;

    // 0xf74c582c874d3516: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t392;
    *(uint8_t*)0x5c5897c6460dd94c = t392;

    // 0xf74c582c874d3518: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t393;
    *(uint8_t*)0x5c5897c6460dd94c = t393;

    // 0xf74c582c874d351a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t394;
    *(uint8_t*)0x5c5897c6460dd94c = t394;

    // 0xf74c582c874d351c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t395;
    *(uint8_t*)0x5c5897c6460dd94c = t395;

    // 0xf74c582c874d351e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t396;
    *(uint8_t*)0x5c5897c6460dd94c = t396;

    // 0xf74c582c874d3520: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t397;
    *(uint8_t*)0x5c5897c6460dd94c = t397;

    // 0xf74c582c874d3522: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t398;
    *(uint8_t*)0x5c5897c6460dd94c = t398;

    // 0xf74c582c874d3524: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t399;
    *(uint8_t*)0x5c5897c6460dd94c = t399;

    // 0xf74c582c874d3526: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t400;
    *(uint8_t*)0x5c5897c6460dd94c = t400;

    // 0xf74c582c874d3528: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t401;
    *(uint8_t*)0x5c5897c6460dd94c = t401;

    // 0xf74c582c874d352a: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t402;
    *(uint8_t*)0x5c5897c6460dd94c = t402;

    // 0xf74c582c874d352c: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t403;
    *(uint8_t*)0x5c5897c6460dd94c = t403;

    // 0xf74c582c874d352e: add byte ptr [rax], al
    *(uint8_t*)0x5c5897c6460dd94c = t404;
    *(uint8_t*)0x5c5897c6460dd94c = t404;
```
