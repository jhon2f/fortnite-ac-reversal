# Devirtualized pseudocode — chain bdll_1803baf45

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803baf45` |
| seed | `0x7e44d67e1adeae87` |
| insns_emulated | `3811` |
| expected_insns | `1011` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ce5eb68a7759d9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 998 |
| raw mem_writes | 6660 |
| stmts after lifting | 2354 |
| constant-only writes before fold | 1419 |
| constant-only writes after fold  | 1419 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 767 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0x26bf048a25e58594
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2ce5eb68a7759da0
```

## CSE common sub-expressions

```
    t1 = (v3044 - v3599)
    t2 = (v3614 + v3606)
    t3 = (v5210 ^ v5206)
    t4 = (v5212 * v5206)
    t5 = (v5223 >> 0x3c)
    t6 = (v5232 >> 0x20)
    t7 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
    t8 = (v5241 ^ v5219)
    t9 = (v5257 ^ v5255)
   t10 = (v5259 * v5255)
   t11 = (v5270 >> 0x3c)
   t12 = (v5279 >> 0x20)
   t13 = (v5281 >> (zext<64>(extract<7:0>(v5272)) & 0x3f))
   t14 = (v5248 * v5206)
   t15 = (v5288 ^ v5266)
   t16 = (v5299 * v5255)
   t17 = (v5295 ^ v5306)
   t18 = (v5319 ^ v5317)
   t19 = (v5321 * v5317)
   t20 = (v5332 >> 0x3c)
   t21 = (v5341 >> 0x20)
   t22 = (v5343 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
   t23 = (v5357 ^ v5310)
   t24 = (v5350 ^ v5328)
   t25 = (v5366 * v5317)
   t26 = (v5373 ^ v5306)
   t27 = (v5384 ^ v5377)
   t28 = (v5386 | v5359)
   t29 = (v5402 ^ v5400)
   t30 = (v5406 * v5400)
   t31 = (v5417 >> 0x3c)
   t32 = (v5426 >> 0x20)
   t33 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t34 = (v5435 ^ v5413)
   t35 = (v5442 * v5400)
   t36 = (v5449 ^ v5306)
   t37 = (v5460 ^ v5453)
   t38 = (v5462 | v5393)
   t39 = concat(0x0, ((v5542 == 1) ? 0x1 : 0x0))
   t40 = (v5548 ^ v5546)
   t41 = (v5550 * v5546)
   t42 = (v5561 >> 0x3c)
   t43 = (v5570 >> 0x20)
   t44 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
   t45 = (v5579 ^ v5557)
   t46 = (v5604 * v5546)
   t47 = (v5611 ^ v5306)
   t48 = (v5633 - v5495)
   t49 = (v5693 + v5643)
   t50 = (v6200 >> 0x29)
   t51 = zext<?>(v6211)
   t52 = zext<?>(v6214)
   t53 = zext<?>(v6222)
   t54 = zext<?>(v6225)
   t55 = zext<?>(v6233)
   t56 = (v6234 << 0x29)
   t57 = (v6198 & v6249)
   t58 = (v6251 | v6242)
   t59 = (v6265 - v6267)
   t60 = (v6258 - v6267)
   t61 = (v6267 + v6290)
   t62 = (v6294 - v6290)
   t63 = (v6269 - v6290)
   t64 = (v6488 ^ v3070)
   t65 = (v6514 - v6507)
   t66 = (v6446 - v6707)
   t67 = (v6711 + v6700)
   t68 = (v6795 - v6793)
   t69 = (v6797 - v6786)
   t70 = (v6815 + v6813)
   t71 = (v6943 * v6945)
   t72 = (v6945 - v6951)
   t73 = (v6947 - v6951)
   t74 = (v6951 + v6981)
   t75 = (v6985 - v6981)
   t76 = (v6953 - v6981)
   t77 = (v7077 - v7079)
   t78 = (v7093 - v7089)
   t79 = (v7109 + v7101)
   t80 = (v7089 + v7079)
   t81 = (v7081 - v7089)
   t82 = (v7182 + v5615)
   t83 = (v7184 + v7216)
   t84 = (v6709 - v3840)
   t85 = (v7270 + v3840)
   t86 = (v7469 - v7461)
   t87 = (v7485 - v7461)
   t88 = (v7564 - v7566)
   t89 = (v7576 + v7566)
   t90 = (v8130 * v8128)
   t91 = (v8136 >> 0x20)
   t92 = (v8145 >> 0x3c)
   t93 = (v8138 >> (zext<64>(extract<7:0>(v8147)) & 0x3f))
   t94 = (v8154 ^ v8132)
   t95 = (v8163 * v8128)
   t96 = (v8170 ^ v8126)
   t97 = (v8181 * v8174)
   t98 = -(v8183)
   t99 = (v8199 * v8174)
  t100 = -(v8201)
  t101 = (v8217 * v8174)
  t102 = -(v8219)
  t103 = (v8235 * v8174)
  t104 = (v8241 ^ v8126)
  t105 = (v8243 ^ v8237)
  t106 = (v8257 * v8174)
  t107 = (v8263 - v8259)
  t108 = extract<63:56>(v2059)
  t109 = extract<55:48>(v2059)
  t110 = extract<47:40>(v2059)
  t111 = extract<39:32>(v2059)
  t112 = extract<31:24>(v2059)
  t113 = extract<23:16>(v2059)
  t114 = extract<15:8>(v2059)
  t115 = extract<63:56>(v2050)
  t116 = extract<55:48>(v2050)
  t117 = extract<47:40>(v2050)
  t118 = extract<39:32>(v2050)
  t119 = extract<31:24>(v2050)
  t120 = extract<23:16>(v2050)
  t121 = extract<15:8>(v2050)
  t122 = extract<63:56>(v2056)
  t123 = extract<55:48>(v2056)
  t124 = extract<47:40>(v2056)
  t125 = extract<39:32>(v2056)
  t126 = extract<31:24>(v2056)
  t127 = extract<23:16>(v2056)
  t128 = extract<15:8>(v2056)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2049)
  t137 = extract<55:48>(v2049)
  t138 = extract<47:40>(v2049)
  t139 = extract<39:32>(v2049)
  t140 = extract<31:24>(v2049)
  t141 = extract<23:16>(v2049)
  t142 = extract<15:8>(v2049)
  t143 = extract<63:56>(v2055)
  t144 = extract<55:48>(v2055)
  t145 = extract<47:40>(v2055)
  t146 = extract<39:32>(v2055)
  t147 = extract<31:24>(v2055)
  t148 = extract<23:16>(v2055)
  t149 = extract<15:8>(v2055)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2051)
  t158 = extract<55:48>(v2051)
  t159 = extract<47:40>(v2051)
  t160 = extract<39:32>(v2051)
  t161 = extract<31:24>(v2051)
  t162 = extract<23:16>(v2051)
  t163 = extract<15:8>(v2051)
  t164 = extract<63:56>(v2247)
  t165 = extract<55:48>(v2247)
  t166 = extract<47:40>(v2247)
  t167 = extract<39:32>(v2247)
  t168 = extract<31:24>(v2247)
  t169 = extract<23:16>(v2247)
  t170 = extract<15:8>(v2247)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2805)
  t193 = extract<55:48>(v2805)
  t194 = extract<47:40>(v2805)
  t195 = extract<39:32>(v2805)
  t196 = extract<31:24>(v2805)
  t197 = extract<23:16>(v2805)
  t198 = extract<15:8>(v2805)
  t199 = extract<63:56>(v2937)
  t200 = extract<55:48>(v2937)
  t201 = extract<47:40>(v2937)
  t202 = extract<39:32>(v2937)
  t203 = extract<31:24>(v2937)
  t204 = extract<23:16>(v2937)
  t205 = extract<15:8>(v2937)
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
  t220 = extract<63:56>(v3031)
  t221 = extract<55:48>(v3031)
  t222 = extract<47:40>(v3031)
  t223 = extract<39:32>(v3031)
  t224 = extract<31:24>(v3031)
  t225 = extract<23:16>(v3031)
  t226 = extract<15:8>(v3031)
  t227 = extract<63:56>(v3044)
  t228 = extract<55:48>(v3044)
  t229 = extract<47:40>(v3044)
  t230 = extract<39:32>(v3044)
  t231 = extract<31:24>(v3044)
  t232 = extract<23:16>(v3044)
  t233 = extract<15:8>(v3044)
  t234 = extract<63:56>(v3070)
  t235 = extract<55:48>(v3070)
  t236 = extract<47:40>(v3070)
  t237 = extract<39:32>(v3070)
  t238 = extract<31:24>(v3070)
  t239 = extract<23:16>(v3070)
  t240 = extract<15:8>(v3070)
  t241 = extract<63:56>(v3083)
  t242 = extract<55:48>(v3083)
  t243 = extract<47:40>(v3083)
  t244 = extract<39:32>(v3083)
  t245 = extract<31:24>(v3083)
  t246 = extract<23:16>(v3083)
  t247 = extract<15:8>(v3083)
  t248 = extract<63:56>(v3029)
  t249 = extract<55:48>(v3029)
  t250 = extract<47:40>(v3029)
  t251 = extract<39:32>(v3029)
  t252 = extract<31:24>(v3029)
  t253 = extract<23:16>(v3029)
  t254 = extract<15:8>(v3029)
  t255 = extract<63:56>(v3463)
  t256 = extract<55:48>(v3463)
  t257 = extract<47:40>(v3463)
  t258 = extract<39:32>(v3463)
  t259 = extract<31:24>(v3463)
  t260 = extract<23:16>(v3463)
  t261 = extract<15:8>(v3463)
  t262 = extract<63:56>(v5615)
  t263 = extract<55:48>(v5615)
  t264 = extract<47:40>(v5615)
  t265 = extract<39:32>(v5615)
  t266 = extract<31:24>(v5615)
  t267 = extract<23:16>(v5615)
  t268 = extract<15:8>(v5615)
  t269 = extract<31:0>(v6209)
  t270 = (v6211 << 0x10)
  t271 = extract<31:0>((v6215 + v6202))
  t272 = (v6214 & extract<31:0>(v6202))
  t273 = (v6222 - v6225)
  t274 = extract<63:56>(v6381)
  t275 = extract<55:48>(v6381)
  t276 = extract<47:40>(v6381)
  t277 = extract<39:32>(v6381)
  t278 = extract<31:24>(v6381)
  t279 = extract<23:16>(v6381)
  t280 = extract<15:8>(v6381)
  t281 = extract<63:56>(v6671)
  t282 = extract<55:48>(v6671)
  t283 = extract<47:40>(v6671)
  t284 = extract<39:32>(v6671)
  t285 = extract<31:24>(v6671)
  t286 = extract<23:16>(v6671)
  t287 = extract<15:8>(v6671)
  t288 = extract<63:56>(v6763)
  t289 = extract<55:48>(v6763)
  t290 = extract<47:40>(v6763)
  t291 = extract<39:32>(v6763)
  t292 = extract<31:24>(v6763)
  t293 = extract<23:16>(v6763)
  t294 = extract<15:8>(v6763)
  t295 = extract<63:56>(v7041)
  t296 = extract<55:48>(v7041)
  t297 = extract<47:40>(v7041)
  t298 = extract<39:32>(v7041)
  t299 = extract<31:24>(v7041)
  t300 = extract<23:16>(v7041)
  t301 = extract<15:8>(v7041)
  t302 = extract<63:56>(v7153)
  t303 = extract<55:48>(v7153)
  t304 = extract<47:40>(v7153)
  t305 = extract<39:32>(v7153)
  t306 = extract<31:24>(v7153)
  t307 = extract<23:16>(v7153)
  t308 = extract<15:8>(v7153)
  t309 = extract<63:56>(v7545)
  t310 = extract<55:48>(v7545)
  t311 = extract<47:40>(v7545)
  t312 = extract<39:32>(v7545)
  t313 = extract<31:24>(v7545)
  t314 = extract<23:16>(v7545)
  t315 = extract<15:8>(v7545)
  t316 = extract<63:56>(v7580)
  t317 = extract<55:48>(v7580)
  t318 = extract<47:40>(v7580)
  t319 = extract<39:32>(v7580)
  t320 = extract<31:24>(v7580)
  t321 = extract<23:16>(v7580)
  t322 = extract<15:8>(v7580)
  t323 = extract<63:56>(v8002)
  t324 = extract<55:48>(v8002)
  t325 = extract<47:40>(v8002)
  t326 = extract<39:32>(v8002)
  t327 = extract<31:24>(v8002)
  t328 = extract<23:16>(v8002)
  t329 = extract<15:8>(v8002)
  t330 = extract<63:56>(v8006)
  t331 = extract<55:48>(v8006)
  t332 = extract<47:40>(v8006)
  t333 = extract<39:32>(v8006)
  t334 = extract<31:24>(v8006)
  t335 = extract<23:16>(v8006)
  t336 = extract<15:8>(v8006)
  t337 = extract<63:56>(v8022)
  t338 = extract<55:48>(v8022)
  t339 = extract<47:40>(v8022)
  t340 = extract<39:32>(v8022)
  t341 = extract<31:24>(v8022)
  t342 = extract<23:16>(v8022)
  t343 = extract<15:8>(v8022)
  t344 = extract<63:56>(v7980)
  t345 = extract<55:48>(v7980)
  t346 = extract<47:40>(v7980)
  t347 = extract<39:32>(v7980)
  t348 = extract<31:24>(v7980)
  t349 = extract<23:16>(v7980)
  t350 = extract<15:8>(v7980)
  t351 = extract<63:56>(v8014)
  t352 = extract<55:48>(v8014)
  t353 = extract<47:40>(v8014)
  t354 = extract<39:32>(v8014)
  t355 = extract<31:24>(v8014)
  t356 = extract<23:16>(v8014)
  t357 = extract<15:8>(v8014)
  t358 = extract<7:0>(v8259)
  t359 = (0x2 * extract<7:0>(v8259))
  t360 = (0x3 * extract<7:0>(v8259))
  t361 = (0x4 * extract<7:0>(v8259))
  t362 = (0x5 * extract<7:0>(v8259))
  t363 = (0x6 * extract<7:0>(v8259))
  t364 = (0x7 * extract<7:0>(v8259))
  t365 = (0x8 * extract<7:0>(v8259))
  t366 = (0x9 * extract<7:0>(v8259))
  t367 = (0xa * extract<7:0>(v8259))
  t368 = (0xb * extract<7:0>(v8259))
  t369 = (0xc * extract<7:0>(v8259))
  t370 = (0xd * extract<7:0>(v8259))
  t371 = (0xe * extract<7:0>(v8259))
  t372 = (0xf * extract<7:0>(v8259))
  t373 = (0x10 * extract<7:0>(v8259))
  t374 = (0x11 * extract<7:0>(v8259))
  t375 = (0x12 * extract<7:0>(v8259))
  t376 = (0x13 * extract<7:0>(v8259))
  t377 = (0x14 * extract<7:0>(v8259))
  t378 = (0x15 * extract<7:0>(v8259))
  t379 = (0x16 * extract<7:0>(v8259))
  t380 = (0x17 * extract<7:0>(v8259))
  t381 = (0x18 * extract<7:0>(v8259))
  t382 = (0x19 * extract<7:0>(v8259))
  t383 = (0x1a * extract<7:0>(v8259))
  t384 = (0x1b * extract<7:0>(v8259))
  t385 = (0x1c * extract<7:0>(v8259))
  t386 = (0x1d * extract<7:0>(v8259))
  t387 = (0x1e * extract<7:0>(v8259))
  t388 = (0x1f * extract<7:0>(v8259))
  t389 = (0x20 * extract<7:0>(v8259))
  t390 = (0x21 * extract<7:0>(v8259))
  t391 = (0x22 * extract<7:0>(v8259))
  t392 = (0x23 * extract<7:0>(v8259))
  t393 = (0x24 * extract<7:0>(v8259))
  t394 = (0x25 * extract<7:0>(v8259))
  t395 = (0x26 * extract<7:0>(v8259))
  t396 = (0x27 * extract<7:0>(v8259))
  t397 = (0x28 * extract<7:0>(v8259))
  t398 = (0x29 * extract<7:0>(v8259))
  t399 = (0x2a * extract<7:0>(v8259))
  t400 = (0x2b * extract<7:0>(v8259))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180eba0f2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181079fe4: mov rbp, rsp
    rbp = v2770;

    // 0x181079fee: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181079ff6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181079fff: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18107a007: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18107a02e: mov r9, rdx
    r9 = v2848;

    // 0x18107a062: mov rdx, r13
    rdx = v2905;

    // 0x18107a068: mov rdi, rdx
    rdi = v2909;

    // 0x18107a07b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18107a08a: imul r8, rcx
    r8 = v2929;

    // 0x18107a09b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18107a0a4: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18107a0ad: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18107a0bc: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x18107a0c4: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18107a0d3: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x18107a0f1: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x18107a100: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x18107a10f: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x18107a139: mov rdi, rdx
    rdi = v2909;

    // 0x18107a14c: imul r8, rcx
    r8 = v3143;

    // 0x18107a171: mov rdi, rdx
    rdi = v2909;

    // 0x18107a184: imul r8, rcx
    r8 = v3205;

    // 0x18107a1a9: mov rdi, rdx
    rdi = v2909;

    // 0x18107a1bc: imul r8, rcx
    r8 = v3267;

    // 0x18107a1e1: mov rdi, rdx
    rdi = v2909;

    // 0x18107a1f4: imul r8, rcx
    r8 = v3329;

    // 0x18107a219: mov rsi, rdx
    rsi = v2909;

    // 0x18107a22c: imul r8, rcx
    r8 = v3391;

    // 0x18107a272: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x18107a27a: mov r8, rdx
    r8 = v2909;

    // 0x18107a28d: mov r8, rdi
    r8 = v3488;

    // 0x18107a290: imul r8, r12
    r8 = v3496;

    // 0x18107a2bd: mov rax, qword ptr [rbp - 0x18]
    rax = v2880;

    // 0x18107a2c5: sub rdi, r11
    rdi = v3537;

    // 0x18107a2c8: add rsi, r11
    rsi = v3553;

    // 0x18107a2cb: mov r15, qword ptr [rbp - 8]
    r15 = v2848;

    // 0x18107a2d3: add rsi, rdi
    rsi = v3575;

    // 0x18107a2e3: sub rbx, rdi
    rbx = t1;

    // 0x18107a2f0: add r9, rbx
    r9 = t2;

    // 0x18107a304: mov rbx, rax
    rbx = v3561;

    // 0x18107a307: add r8, r9
    r8 = v3626;

    // 0x18107a325: mov rdi, rdx
    rdi = v2909;

    // 0x18107a338: imul r8, r12
    r8 = v3682;

    // 0x18107a34c: mov rax, qword ptr [rdi + rsi]
    rax = v3640;

    // 0x18107a364: mov rdi, rdx
    rdi = v2909;

    // 0x18107a377: imul r8, r12
    r8 = v3746;

    // 0x18107a38b: mov rax, qword ptr [rdi + rsi]
    rax = v3640;

    // 0x18107a3a0: mov rdi, rdx
    rdi = v2909;

    // 0x18107a3b3: imul r8, r12
    r8 = v3810;

    // 0x18107a3c7: mov rax, qword ptr [rdi + rsi]
    rax = v3640;

    // 0x18107a3df: mov rdi, rdx
    rdi = v2909;

    // 0x18107a3f2: imul r8, r12
    r8 = v3874;

    // 0x18107a406: mov rsi, qword ptr [rdi + rsi]
    rsi = v3640;

    // 0x18107a41e: mov rdi, rdx
    rdi = v2909;

    // 0x18107a431: imul r8, r12
    r8 = v3938;

    // 0x18107a445: mov rsi, qword ptr [rdi + rsi]
    rsi = v3640;

    // 0x18107a45d: mov rdi, rdx
    rdi = v2909;

    // 0x18107a470: imul r8, r12
    r8 = v4002;

    // 0x18107a488: mov rax, qword ptr [rdi + rsi]
    rax = v3640;

    // 0x18107a499: mov r8, rdx
    r8 = v2909;

    // 0x18107a4ac: mov r8, rdi
    r8 = v4066;

    // 0x18107a4af: imul r8, r12
    r8 = v4074;

    // 0x18107a4e0: sub rdi, r11
    rdi = v4115;

    // 0x18107a4e3: add rsi, r11
    rsi = v4131;

    // 0x18107a4ea: add rsi, rdi
    rsi = v4151;

    // 0x18107a535: mov r9, qword ptr [rbp - 0x80]
    r9 = v2990;

    // 0x18107a54c: imul r8, rcx
    r8 = v4201;

    // 0x18107a550: imul rdi, rcx
    rdi = v4257;

    // 0x18107a56b: mov r11, rax
    r11 = v4043;

    // 0x18107a575: mov rcx, r11
    rcx = v4311;

    // 0x18107a57c: mov r9, r11
    r9 = v4311;

    // 0x18107a590: mov r14, rax
    r14 = v4043;

    // 0x18107a593: mov r10, rax
    r10 = v4043;

    // 0x18107a59d: mov rcx, r14
    rcx = v4353;

    // 0x18107a5a4: mov rax, r14
    rax = v4353;

    // 0x18107a5d6: mov r11, r10
    r11 = v4344;

    // 0x18107a5e0: mov rcx, r11
    rcx = v4432;

    // 0x18107a5e7: mov rbx, r11
    rbx = v4432;

    // 0x18107a612: mov rbx, r10
    rbx = v4344;

    // 0x18107a623: mov rcx, rbx
    rcx = v4510;

    // 0x18107a62a: mov r14, rbx
    r14 = v4510;

    // 0x18107a663: mov r15, r11
    r15 = v4587;

    // 0x18107a67f: mov r11, r10
    r11 = v4344;

    // 0x18107a689: mov rcx, r11
    rcx = v4635;

    // 0x18107a690: mov r14, r11
    r14 = v4635;

    // 0x18107a6a4: mov rcx, qword ptr [rcx + rsi]
    rcx = v3640;

    // 0x18107a6df: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3096;

    // 0x18107a6e6: mov rax, rsi
    rax = v4740;

    // 0x18107a6e9: xor rax, rdi
    rax = v4738;

    // 0x18107a6f0: mov rcx, rax
    rcx = v4751;

    // 0x18107a6f7: mov rdx, rax
    rdx = v4751;

    // 0x18107a70e: mov r9, rsi
    r9 = v4740;

    // 0x18107a711: mov r13, rsi
    r13 = v4740;

    // 0x18107a714: xor r9, r8
    r9 = v4787;

    // 0x18107a71b: mov rcx, r9
    rcx = v4800;

    // 0x18107a722: mov rax, r9
    rax = v4800;

    // 0x18107a744: mov r8, rsi
    r8 = v4740;

    // 0x18107a747: xor r8, rdi
    r8 = v4851;

    // 0x18107a74e: mov rcx, r8
    rcx = v4862;

    // 0x18107a755: mov r9, r8
    r9 = v4862;

    // 0x18107a783: mov r14, qword ptr [rbp - 0x38]
    r14 = v2820;

    // 0x18107a79b: sub rbx, r15
    rbx = v4949;

    // 0x18107a7a5: imul rbx, rsi
    rbx = v4959;

    // 0x18107a7b9: mov r9, r13
    r9 = v4791;

    // 0x18107a7bc: xor r9, r8
    r9 = v4980;

    // 0x18107a7c3: mov rcx, r9
    rcx = v4991;

    // 0x18107a7ca: mov r11, r9
    r11 = v4991;

    // 0x18107a7f3: mov rsi, rdx
    rsi = v5062;

    // 0x18107a800: mov r8, r13
    r8 = v4791;

    // 0x18107a803: xor r8, rdx
    r8 = v5066;

    // 0x18107a80a: mov rcx, r8
    rcx = v5077;

    // 0x18107a811: mov r9, r8
    r9 = v5077;

    // 0x18107a821: mov r11, rsi
    r11 = v5108;

    // 0x18107a83c: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x18107a840: add rax, r15
    rax = v5157;

    // 0x18107a84a: add r15, rbx
    r15 = v4967;

    // 0x18107a84d: mov rax, r9
    rax = v5139;

    // 0x18107a86a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3016;

    // 0x18107a871: mov rax, rsi
    rax = v5208;

    // 0x18107a874: xor rax, r8
    rax = t3;

    // 0x18107a877: imul rax, r8
    rax = t4;

    // 0x18107a87b: mov rcx, rax
    rcx = v5219;

    // 0x18107a87e: shr rcx, 0x3c
    rcx = t5;

    // 0x18107a882: mov rdx, rax
    rdx = v5219;

    // 0x18107a885: shr rdx, 0x20
    rdx = t6;

    // 0x18107a889: shr rdx, cl
    rdx = t7;

    // 0x18107a88c: xor rdx, rax
    rdx = t8;

    // 0x18107a899: mov r10, rsi
    r10 = v5208;

    // 0x18107a89c: xor r10, r9
    r10 = t9;

    // 0x18107a89f: imul r10, r9
    r10 = t10;

    // 0x18107a8a3: mov rcx, r10
    rcx = v5266;

    // 0x18107a8a6: shr rcx, 0x3c
    rcx = t11;

    // 0x18107a8aa: mov rax, r10
    rax = v5266;

    // 0x18107a8ad: shr rax, 0x20
    rax = t12;

    // 0x18107a8b1: shr rax, cl
    rax = t13;

    // 0x18107a8b4: imul rdx, r8
    rdx = t14;

    // 0x18107a8b8: xor rax, r10
    rax = t15;

    // 0x18107a8bb: imul rax, r9
    rax = t16;

    // 0x18107a8bf: xor rdx, rax
    rdx = t17;

    // 0x18107a8cc: mov r9, rsi
    r9 = v5208;

    // 0x18107a8cf: xor r9, r8
    r9 = t18;

    // 0x18107a8d2: imul r9, r8
    r9 = t19;

    // 0x18107a8d6: mov rcx, r9
    rcx = v5328;

    // 0x18107a8d9: shr rcx, 0x3c
    rcx = t20;

    // 0x18107a8dd: mov r10, r9
    r10 = v5328;

    // 0x18107a8e0: shr r10, 0x20
    r10 = t21;

    // 0x18107a8e4: shr r10, cl
    r10 = t22;

    // 0x18107a8f1: xor rcx, rdx
    rcx = t23;

    // 0x18107a8f4: xor r10, r9
    r10 = t24;

    // 0x18107a8f7: imul r10, r8
    r10 = t25;

    // 0x18107a8fb: xor r10, rax
    r10 = t26;

    // 0x18107a908: xor rdx, r10
    rdx = t27;

    // 0x18107a90b: or rdx, rcx
    rdx = t28;

    // 0x18107a918: mov r9, rsi
    r9 = v5208;

    // 0x18107a91b: mov rdi, rsi
    rdi = v5208;

    // 0x18107a91e: xor r9, r8
    r9 = t29;

    // 0x18107a921: imul r9, r8
    r9 = t30;

    // 0x18107a925: mov rcx, r9
    rcx = v5413;

    // 0x18107a928: shr rcx, 0x3c
    rcx = t31;

    // 0x18107a92c: mov r10, r9
    r10 = v5413;

    // 0x18107a92f: shr r10, 0x20
    r10 = t32;

    // 0x18107a933: shr r10, cl
    r10 = t33;

    // 0x18107a936: xor r10, r9
    r10 = t34;

    // 0x18107a939: imul r10, r8
    r10 = t35;

    // 0x18107a93d: xor r10, rax
    r10 = t36;

    // 0x18107a94a: xor rcx, r10
    rcx = t37;

    // 0x18107a955: mov r9, qword ptr [rbp - 0x18]
    r9 = v2880;

    // 0x18107a95f: add r15, r12
    r15 = v5178;

    // 0x18107a97d: or rcx, rdx
    rcx = t38;

    // 0x18107a980: sete sil
    rsi = t39;

    // 0x18107a98e: mov r8, rdi
    r8 = v5404;

    // 0x18107a991: xor r8, rdx
    r8 = t40;

    // 0x18107a994: imul r8, rdx
    r8 = t41;

    // 0x18107a998: mov rcx, r8
    rcx = v5557;

    // 0x18107a99b: shr rcx, 0x3c
    rcx = t42;

    // 0x18107a99f: mov rdi, r8
    rdi = v5557;

    // 0x18107a9a2: shr rdi, 0x20
    rdi = t43;

    // 0x18107a9a6: shr rdi, cl
    rdi = t44;

    // 0x18107a9b3: xor rdi, r8
    rdi = t45;

    // 0x18107a9b6: imul rdi, rdx
    rdi = t46;

    // 0x18107a9ba: xor rdi, rax
    rdi = t47;

    // 0x18107a9c4: mov r8, rdi
    r8 = v5615;

    // 0x18107a9c7: sub r8, r15
    r8 = t48;

    // 0x18107a9ca: sub r8, r11
    r8 = v5635;

    // 0x18107a9d7: mov rax, r13
    rax = v4791;

    // 0x18107a9da: mov r10, r13
    r10 = v4791;

    // 0x18107a9dd: xor r10, r9
    r10 = v5651;

    // 0x18107a9e4: mov rcx, r10
    rcx = v5664;

    // 0x18107a9eb: mov rdx, r10
    rdx = v5664;

    // 0x18107a9ff: add rdi, r8
    rdi = t49;

    // 0x18107aa0e: add rcx, r15
    rcx = v5495;

    // 0x18107aa2f: mov r10, rax
    r10 = v5653;

    // 0x18107aa32: mov rsi, rax
    rsi = v5653;

    // 0x18107aa35: xor r10, r9
    r10 = v5749;

    // 0x18107aa3c: mov rcx, r10
    rcx = v5762;

    // 0x18107aa43: mov r8, r10
    r8 = v5762;

    // 0x18107aa61: xor rax, r9
    rax = v5809;

    // 0x18107aa68: mov rcx, rax
    rcx = v5818;

    // 0x18107aa6f: mov r10, rax
    r10 = v5818;

    // 0x18107aaa0: mov r12, qword ptr [rbp - 8]
    r12 = v2848;

    // 0x18107aac4: mov r9, rsi
    r9 = v5753;

    // 0x18107aac7: xor r9, rax
    r9 = v5920;

    // 0x18107aace: mov rcx, r9
    rcx = v5931;

    // 0x18107aad5: mov r10, r9
    r10 = v5931;

    // 0x18107aafe: mov r10, rcx
    r10 = v6002;

    // 0x18107ab0b: mov r9, rsi
    r9 = v5753;

    // 0x18107ab0e: xor r9, rax
    r9 = v6006;

    // 0x18107ab15: mov rcx, r9
    rcx = v6017;

    // 0x18107ab1c: mov r12, r9
    r12 = v6017;

    // 0x18107ab2a: mov rsi, r10
    rsi = v6004;

    // 0x18107ab40: mov rax, r12
    rax = v6068;

    // 0x18107ab46: sub rax, r11
    rax = v6088;

    // 0x18107ab49: sub rax, rdi
    rax = v6096;

    // 0x18107ab4c: sub rax, r13
    rax = v6104;

    // 0x18107ab63: add rbx, qword ptr [rbp - 0x58]
    rbx = v6130;

    // 0x18107ab67: add rbx, qword ptr [rbp - 0x50]
    rbx = v6138;

    // 0x18107ab6b: add rbx, r13
    rbx = v6146;

    // 0x18107ab72: mov r15, rsi
    r15 = v6050;

    // 0x18107ab79: add rbx, rcx
    rbx = v6154;

    // 0x18107ab80: mov r10, qword ptr [rbp - 0x20]
    r10 = v2937;

    // 0x18107ab84: mov rax, r10
    rax = v6198;

    // 0x18107ab87: shr rax, 0x29
    rax = t50;

    // 0x18107ab8b: mov r8, qword ptr [rbp - 0x70]
    r8 = v3003;

    // 0x18107ab8f: mov ecx, r8d
    rcx = t51;

    // 0x18107ab92: shl ecx, 0x10
    rcx = t52;

    // 0x18107ab95: lea edx, [rcx + rax]
    rdx = t53;

    // 0x18107ab98: and ecx, eax
    rcx = t54;

    // 0x18107ab9a: sub edx, ecx
    rdx = t55;

    // 0x18107ab9c: shl rdx, 0x29
    rdx = t56;

    // 0x18107abaa: and r10, rax
    r10 = t57;

    // 0x18107abad: or r10, rdx
    r10 = t58;

    // 0x18107abb0: mov r9, qword ptr [rbp - 0x10]
    r9 = v2805;

    // 0x18107abb4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3776;

    // 0x18107abb8: sub r9, rsi
    r9 = t59;

    // 0x18107abbb: mov r11, qword ptr [rbp - 0x88]
    r11 = v5108;

    // 0x18107abc2: mov rdx, r11
    rdx = v6277;

    // 0x18107abc5: or rdx, qword ptr [rbp - 0x48]
    rdx = v4931;

    // 0x18107abc9: mov rcx, rdx
    rcx = v6281;

    // 0x18107abcc: imul rcx, r9
    rcx = v6269;

    // 0x18107abd0: sub r10, rsi
    r10 = t60;

    // 0x18107abd3: add rsi, rcx
    rsi = t61;

    // 0x18107abd6: sub r10, rcx
    r10 = t62;

    // 0x18107abd9: sub r9, rcx
    r9 = t63;

    // 0x18107abdc: mov rcx, r10
    rcx = v6310;

    // 0x18107abe4: add rsi, rcx
    rsi = v6302;

    // 0x18107abe7: sub r9, rcx
    r9 = v6318;

    // 0x18107abea: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x18107abf1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5586;

    // 0x18107abf8: or rcx, r14
    rcx = v5894;

    // 0x18107abfb: or rcx, r15
    rcx = v6166;

    // 0x18107ac06: add r9, rsi
    r9 = v6332;

    // 0x18107ac17: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4666;

    // 0x18107ac1b: mov rsi, rbx
    rsi = v6402;

    // 0x18107ac27: mov r10, rcx
    r10 = v6421;

    // 0x18107ac33: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2820;

    // 0x18107ac60: xor rsi, qword ptr [rbp - 0xc0]
    rsi = t64;

    // 0x18107ac67: mov r9, r8
    r9 = v6209;

    // 0x18107ac6a: sub r9, rsi
    r9 = t65;

    // 0x18107ac75: or r12, r11
    r12 = v6277;

    // 0x18107ac78: mov r8, r12
    r8 = v6533;

    // 0x18107ac83: mov r11, rbx
    r11 = v6402;

    // 0x18107ac86: mov r15, rbx
    r15 = v6402;

    // 0x18107acaa: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4281;

    // 0x18107acb1: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4587;

    // 0x18107acd7: mov r10, qword ptr [rbp - 0x50]
    r10 = v6179;

    // 0x18107ace7: mov r14, rdi
    r14 = v6348;

    // 0x18107acf1: mov r10, qword ptr [rbp - 0x10]
    r10 = v6381;

    // 0x18107ad07: lea rax, [r8 + rsi]
    rax = v6507;

    // 0x18107ad0b: mov r13, rsi
    r13 = v6507;

    // 0x18107ad0e: sub rcx, rax
    rcx = t66;

    // 0x18107ad11: add rcx, r15
    rcx = t67;

    // 0x18107ad14: sub r9, r8
    r9 = v6516;

    // 0x18107ad17: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5513;

    // 0x18107ad1f: add rax, rcx
    rax = v6707;

    // 0x18107ad22: sub r9, rcx
    r9 = v6727;

    // 0x18107ad25: mov r11, qword ptr [rbp - 0x20]
    r11 = v6359;

    // 0x18107ad2d: add r9, rax
    r9 = v6741;

    // 0x18107ad3e: mov r15, qword ptr [rbp - 0x38]
    r15 = v2820;

    // 0x18107ad45: mov r9, qword ptr [rbp - 0x80]
    r9 = v2990;

    // 0x18107ad49: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3016;

    // 0x18107ad50: sub rcx, r9
    rcx = t68;

    // 0x18107ad53: sub rcx, rax
    rcx = t69;

    // 0x18107ad56: mov rdi, rcx
    rdi = v6805;

    // 0x18107ad63: add rcx, rdi
    rcx = t70;

    // 0x18107ad7a: sub r8, r12
    r8 = v6838;

    // 0x18107ad8a: sub rcx, r12
    rcx = v6817;

    // 0x18107ad90: add rax, r12
    rax = v6872;

    // 0x18107ad93: mov r9, rbx
    r9 = v6735;

    // 0x18107ad9a: sub rcx, r10
    rcx = v6864;

    // 0x18107ad9d: add rax, r10
    rax = v6880;

    // 0x18107adb1: add rdi, rcx
    rdi = v6912;

    // 0x18107adc5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3031;

    // 0x18107adcc: imul rax, rcx
    rax = t71;

    // 0x18107add0: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4344;

    // 0x18107add7: sub rcx, r8
    rcx = t72;

    // 0x18107adda: mov r10, rbx
    r10 = v6735;

    // 0x18107addd: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5586;

    // 0x18107ade4: or r10, rbx
    r10 = v6963;

    // 0x18107ade7: or r10, rdx
    r10 = v6281;

    // 0x18107adea: mov rdi, rcx
    rdi = v6953;

    // 0x18107aded: imul rdi, r10
    rdi = v6979;

    // 0x18107adf1: sub rax, r8
    rax = t73;

    // 0x18107adf4: add r8, rdi
    r8 = t74;

    // 0x18107adf7: sub rax, rdi
    rax = t75;

    // 0x18107adfa: sub rcx, rdi
    rcx = t76;

    // 0x18107ae02: add r8, rax
    r8 = v6993;

    // 0x18107ae05: sub rcx, rax
    rcx = v7009;

    // 0x18107ae0d: add rcx, r8
    rcx = v7021;

    // 0x18107ae28: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3044;

    // 0x18107ae2f: mov r8, qword ptr [rbp - 0x100]
    r8 = v3712;

    // 0x18107ae36: sub rdi, r8
    rdi = t77;

    // 0x18107ae39: imul rdx, rdi
    rdx = v7081;

    // 0x18107ae40: sub rax, rdx
    rax = t78;

    // 0x18107ae4d: add rcx, rax
    rcx = t79;

    // 0x18107ae50: lea rax, [rdx + r8]
    rax = t80;

    // 0x18107ae54: sub rdi, rdx
    rdi = t81;

    // 0x18107ae5b: add rax, rcx
    rax = v7119;

    // 0x18107ae5e: sub rdi, rcx
    rdi = v7121;

    // 0x18107ae65: add rdi, rax
    rdi = v7133;

    // 0x18107ae8a: add r15, qword ptr [rbp - 0xd0]
    r15 = t82;

    // 0x18107ae91: mov r8, qword ptr [rbp - 0x30]
    r8 = v2792;

    // 0x18107ae9c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5108;

    // 0x18107aea7: sub r8, r12
    r8 = v7194;

    // 0x18107aeaa: add r15, r8
    r15 = t83;

    // 0x18107aeb1: mov rax, r8
    rax = v7216;

    // 0x18107aeb4: sub rax, r15
    rax = v7236;

    // 0x18107aec4: sub r13, qword ptr [rbp - 0xb8]
    r13 = t84;

    // 0x18107aecb: mov r11, qword ptr [rbp - 0x48]
    r11 = v4931;

    // 0x18107aecf: imul r13, r11
    r13 = v7256;

    // 0x18107aed3: mov rcx, r13
    rcx = v7266;

    // 0x18107aee0: imul r14, r11
    r14 = v7272;

    // 0x18107aeee: imul r11, rax
    r11 = v7278;

    // 0x18107af08: mov r13, rdi
    r13 = v7210;

    // 0x18107af0b: sub r11, rdx
    r11 = v7280;

    // 0x18107af1b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5513;

    // 0x18107af23: sub r11, r9
    r11 = v7305;

    // 0x18107af31: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5894;

    // 0x18107af3d: sub r11, rax
    r11 = v7329;

    // 0x18107af55: or rbx, qword ptr [rbp - 8]
    rbx = v6050;

    // 0x18107af59: or rbx, r10
    rbx = v6972;

    // 0x18107af5c: mov rax, qword ptr [rbp - 0x128]
    rax = v3057;

    // 0x18107af63: mov r10, qword ptr [rbp - 0x118]
    r10 = v3904;

    // 0x18107af6d: imul rax, rbx
    rax = v7428;

    // 0x18107af74: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x18107af82: add rcx, qword ptr [rbp - 0xb8]
    rcx = t85;

    // 0x18107af89: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3070;

    // 0x18107af90: sub r10, rcx
    r10 = t86;

    // 0x18107af93: mov rax, r10
    rax = v7471;

    // 0x18107af9a: mov r13, qword ptr [rbp - 0x40]
    r13 = v4666;

    // 0x18107af9e: sub r13, rcx
    r13 = t87;

    // 0x18107afa1: add rcx, rax
    rcx = v7461;

    // 0x18107afa4: sub r13, rax
    r13 = v7487;

    // 0x18107afa7: sub r10, rax
    r10 = v7471;

    // 0x18107afae: add rcx, r13
    rcx = v7495;

    // 0x18107afb1: sub r10, r13
    r10 = v7511;

    // 0x18107afb4: mov r13, qword ptr [rbp - 0x20]
    r13 = v6359;

    // 0x18107afbc: add r10, rcx
    r10 = v7523;

    // 0x18107afc6: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3083;

    // 0x18107afcd: mov rax, qword ptr [rbp - 0x120]
    rax = v3968;

    // 0x18107afd4: sub rsi, rax
    rsi = t88;

    // 0x18107afd7: imul rsi, rbx
    rsi = v7568;

    // 0x18107afdb: add rsi, rax
    rsi = t89;

    // 0x18107afe5: mov r10, qword ptr [rbp - 0x98]
    r10 = v3096;

    // 0x18107afec: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6468;

    // 0x18107b000: mov rax, qword ptr [rbp - 0xf8]
    rax = v4566;

    // 0x18107b00a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6533;

    // 0x18107b012: sub rax, rbx
    rax = v7623;

    // 0x18107b026: sub rsi, rbx
    rsi = v7613;

    // 0x18107b029: sub rsi, r10
    rsi = v7659;

    // 0x18107b030: add rbx, qword ptr [rbp - 0x68]
    rbx = v6488;

    // 0x18107b034: add rbx, r10
    rbx = v7679;

    // 0x18107b037: add rbx, rsi
    rbx = v7687;

    // 0x18107b041: mov rax, qword ptr [rbp - 0x40]
    rax = v4666;

    // 0x18107b045: add rax, r12
    rax = v7714;

    // 0x18107b04f: add rax, r15
    rax = v7716;

    // 0x18107b052: sub r8, r15
    r8 = v7724;

    // 0x18107b055: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7362;

    // 0x18107b059: add rax, rcx
    rax = v7732;

    // 0x18107b05c: sub r8, rcx
    r8 = v7740;

    // 0x18107b06c: mov r8, qword ptr [rbp - 8]
    r8 = v6050;

    // 0x18107b074: add rdx, rax
    rdx = v7750;

    // 0x18107b0aa: mov rax, qword ptr [rbp - 0x80]
    rax = v2990;

    // 0x18107b0bf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7377;

    // 0x18107b0c3: sub rcx, rdi
    rcx = v7862;

    // 0x18107b0da: add r14, qword ptr [rbp - 0x10]
    r14 = v7886;

    // 0x18107b0de: add r14, r9
    r14 = v7894;

    // 0x18107b0e1: add r14, qword ptr [rbp - 0x30]
    r14 = v7902;

    // 0x18107b0e5: add r14, rdi
    r14 = v7910;

    // 0x18107b0e8: add r14, rdx
    r14 = v7918;

    // 0x18107b0fc: mov r12, r11
    r12 = v7448;

    // 0x18107b106: pop rbp
    rbp = v2057;

    // 0x1803d859a: mov rsp, r12
    rsp = v7952;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6671;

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
    rcx = v6763;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6924;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7041;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7153;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7440;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7545;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7580;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7695;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v7994;

    // 0x180198970: mov r8, rcx
    r8 = v7994;

    // 0x180198973: imul r8, rax
    r8 = t90;

    // 0x180198977: mov r14, r8
    r14 = v8132;

    // 0x18019897a: shr r14, 0x20
    r14 = t91;

    // 0x18019897e: mov rcx, r8
    rcx = v8132;

    // 0x180198981: shr rcx, 0x3c
    rcx = t92;

    // 0x180198985: shr r14, cl
    r14 = t93;

    // 0x180198988: mov rsi, rdx
    rsi = v7996;

    // 0x18019898b: xor r14, r8
    r14 = t94;

    // 0x18019898e: imul r14, rax
    r14 = t95;

    // 0x180198992: xor r14, rdi
    r14 = t96;

    // 0x18019899f: imul rax, r14
    rax = t97;

    // 0x1801989aa: neg rax
    rax = t98;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t99;

    // 0x1801989c6: neg rax
    rax = t100;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t101;

    // 0x1801989e2: neg rax
    rax = t102;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t103;

    // 0x180198a01: xor r8, rdi
    r8 = t104;

    // 0x180198a04: xor r8, rax
    r8 = t105;

    // 0x180198a11: imul rax, r14
    rax = t106;

    // 0x180198a1c: sub r9, rax
    r9 = t107;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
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
    *(uint8_t*)0x7fff001fee7f = t115;
    *(uint8_t*)0x7fff001fee7e = t116;
    *(uint8_t*)0x7fff001fee7d = t117;
    *(uint8_t*)0x7fff001fee7c = t118;
    *(uint8_t*)0x7fff001fee7b = t119;
    *(uint8_t*)0x7fff001fee7a = t120;
    *(uint8_t*)0x7fff001fee79 = t121;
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
    *(uint8_t*)0x7fff001fee27 = t122;
    *(uint8_t*)0x7fff001fee26 = t123;
    *(uint8_t*)0x7fff001fee25 = t124;
    *(uint8_t*)0x7fff001fee24 = t125;
    *(uint8_t*)0x7fff001fee23 = t126;
    *(uint8_t*)0x7fff001fee22 = t127;
    *(uint8_t*)0x7fff001fee21 = t128;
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
    *(uint8_t*)0x7fff001feebf = t129;
    *(uint8_t*)0x7fff001feebe = t130;
    *(uint8_t*)0x7fff001feebd = t131;
    *(uint8_t*)0x7fff001feebc = t132;
    *(uint8_t*)0x7fff001feebb = t133;
    *(uint8_t*)0x7fff001feeba = t134;
    *(uint8_t*)0x7fff001feeb9 = t135;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t136;
    *(uint8_t*)0x7fff001feec6 = t137;
    *(uint8_t*)0x7fff001feec5 = t138;
    *(uint8_t*)0x7fff001feec4 = t139;
    *(uint8_t*)0x7fff001feec3 = t140;
    *(uint8_t*)0x7fff001feec2 = t141;
    *(uint8_t*)0x7fff001feec1 = t142;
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
    *(uint8_t*)0x7fff001feee7 = t143;
    *(uint8_t*)0x7fff001feee6 = t144;
    *(uint8_t*)0x7fff001feee5 = t145;
    *(uint8_t*)0x7fff001feee4 = t146;
    *(uint8_t*)0x7fff001feee3 = t147;
    *(uint8_t*)0x7fff001feee2 = t148;
    *(uint8_t*)0x7fff001feee1 = t149;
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
    *(uint8_t*)0x7fff001feeff = t150;
    *(uint8_t*)0x7fff001feefe = t151;
    *(uint8_t*)0x7fff001feefd = t152;
    *(uint8_t*)0x7fff001feefc = t153;
    *(uint8_t*)0x7fff001feefb = t154;
    *(uint8_t*)0x7fff001feefa = t155;
    *(uint8_t*)0x7fff001feef9 = t156;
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
    *(uint8_t*)0x7fff001fef0f = t157;
    *(uint8_t*)0x7fff001fef0e = t158;
    *(uint8_t*)0x7fff001fef0d = t159;
    *(uint8_t*)0x7fff001fef0c = t160;
    *(uint8_t*)0x7fff001fef0b = t161;
    *(uint8_t*)0x7fff001fef0a = t162;
    *(uint8_t*)0x7fff001fef09 = t163;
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
    *(uint8_t*)0x7fff001fef37 = t164;
    *(uint8_t*)0x7fff001fef36 = t165;
    *(uint8_t*)0x7fff001fef35 = t166;
    *(uint8_t*)0x7fff001fef34 = t167;
    *(uint8_t*)0x7fff001fef33 = t168;
    *(uint8_t*)0x7fff001fef32 = t169;
    *(uint8_t*)0x7fff001fef31 = t170;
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
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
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
    *(uint8_t*)0x7fff001fef7f = t178;
    *(uint8_t*)0x7fff001fef7e = t179;
    *(uint8_t*)0x7fff001fef7d = t180;
    *(uint8_t*)0x7fff001fef7c = t181;
    *(uint8_t*)0x7fff001fef7b = t182;
    *(uint8_t*)0x7fff001fef7a = t183;
    *(uint8_t*)0x7fff001fef79 = t184;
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
    *(uint8_t*)0x7fff001fefbf = t185;
    *(uint8_t*)0x7fff001fefbe = t186;
    *(uint8_t*)0x7fff001fefbd = t187;
    *(uint8_t*)0x7fff001fefbc = t188;
    *(uint8_t*)0x7fff001fefbb = t189;
    *(uint8_t*)0x7fff001fefba = t190;
    *(uint8_t*)0x7fff001fefb9 = t191;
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

    // 0x1803baf5c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180eba103: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180eba114: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181079fe3: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181079ff2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x181079ffb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x18107a028: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd6096ca3057c2b0e;

    // 0x18107a031: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2848;

    // 0x18107a041: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf6731ab380735236;

    // 0x18107a047: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x18107a055: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf6731ab380735235;

    // 0x18107a080: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t199;
    *(uint8_t*)0x7fff001fee16 = t200;
    *(uint8_t*)0x7fff001fee15 = t201;
    *(uint8_t*)0x7fff001fee14 = t202;
    *(uint8_t*)0x7fff001fee13 = t203;
    *(uint8_t*)0x7fff001fee12 = t204;
    *(uint8_t*)0x7fff001fee11 = t205;
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x18107a094: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x18107a0a0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v2990;

    // 0x18107a0a9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t206;
    *(uint8_t*)0x7fff001fedc6 = t207;
    *(uint8_t*)0x7fff001fedc5 = t208;
    *(uint8_t*)0x7fff001fedc4 = t209;
    *(uint8_t*)0x7fff001fedc3 = t210;
    *(uint8_t*)0x7fff001fedc2 = t211;
    *(uint8_t*)0x7fff001fedc1 = t212;
    *(uint64_t*)0x7fff001fedc0 = v3003;

    // 0x18107a0b5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t213;
    *(uint8_t*)0x7fff001fed96 = t214;
    *(uint8_t*)0x7fff001fed95 = t215;
    *(uint8_t*)0x7fff001fed94 = t216;
    *(uint8_t*)0x7fff001fed93 = t217;
    *(uint8_t*)0x7fff001fed92 = t218;
    *(uint8_t*)0x7fff001fed91 = t219;
    *(uint64_t*)0x7fff001fed90 = v3016;

    // 0x18107a0cc: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t220;
    *(uint8_t*)0x7fff001fed26 = t221;
    *(uint8_t*)0x7fff001fed25 = t222;
    *(uint8_t*)0x7fff001fed24 = t223;
    *(uint8_t*)0x7fff001fed23 = t224;
    *(uint8_t*)0x7fff001fed22 = t225;
    *(uint8_t*)0x7fff001fed21 = t226;
    *(uint64_t*)0x7fff001fed20 = v3031;

    // 0x18107a0db: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t227;
    *(uint8_t*)0x7fff001fed2e = t228;
    *(uint8_t*)0x7fff001fed2d = t229;
    *(uint8_t*)0x7fff001fed2c = t230;
    *(uint8_t*)0x7fff001fed2b = t231;
    *(uint8_t*)0x7fff001fed2a = t232;
    *(uint8_t*)0x7fff001fed29 = t233;
    *(uint64_t*)0x7fff001fed28 = v3044;

    // 0x18107a0ea: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3057;

    // 0x18107a0f9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t234;
    *(uint8_t*)0x7fff001fed76 = t235;
    *(uint8_t*)0x7fff001fed75 = t236;
    *(uint8_t*)0x7fff001fed74 = t237;
    *(uint8_t*)0x7fff001fed73 = t238;
    *(uint8_t*)0x7fff001fed72 = t239;
    *(uint8_t*)0x7fff001fed71 = t240;
    *(uint64_t*)0x7fff001fed70 = v3070;

    // 0x18107a108: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t241;
    *(uint8_t*)0x7fff001fed06 = t242;
    *(uint8_t*)0x7fff001fed05 = t243;
    *(uint8_t*)0x7fff001fed04 = t244;
    *(uint8_t*)0x7fff001fed03 = t245;
    *(uint8_t*)0x7fff001fed02 = t246;
    *(uint8_t*)0x7fff001fed01 = t247;
    *(uint64_t*)0x7fff001fed00 = v3083;

    // 0x18107a117: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3096;

    // 0x18107a128: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fecff = t248;
    *(uint8_t*)0x7fff001fecfe = t249;
    *(uint8_t*)0x7fff001fecfd = t250;
    *(uint8_t*)0x7fff001fecfc = t251;
    *(uint8_t*)0x7fff001fecfb = t252;
    *(uint8_t*)0x7fff001fecfa = t253;
    *(uint8_t*)0x7fff001fecf9 = t254;
    *(uint64_t*)0x7fff001fecf8 = v3029;

    // 0x18107a160: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecff = t220;
    *(uint8_t*)0x7fff001fecfe = t221;
    *(uint8_t*)0x7fff001fecfd = t222;
    *(uint8_t*)0x7fff001fecfc = t223;
    *(uint8_t*)0x7fff001fecfb = t224;
    *(uint8_t*)0x7fff001fecfa = t225;
    *(uint8_t*)0x7fff001fecf9 = t226;
    *(uint64_t*)0x7fff001fecf8 = v3031;

    // 0x18107a198: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fecff = t241;
    *(uint8_t*)0x7fff001fecfe = t242;
    *(uint8_t*)0x7fff001fecfd = t243;
    *(uint8_t*)0x7fff001fecfc = t244;
    *(uint8_t*)0x7fff001fecfb = t245;
    *(uint8_t*)0x7fff001fecfa = t246;
    *(uint8_t*)0x7fff001fecf9 = t247;
    *(uint64_t*)0x7fff001fecf8 = v3083;

    // 0x18107a1d0: mov qword ptr [rdi + rsi], r11
    *(uint64_t*)0x7fff001fecf8 = v3057;

    // 0x18107a208: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fecff = t234;
    *(uint8_t*)0x7fff001fecfe = t235;
    *(uint8_t*)0x7fff001fecfd = t236;
    *(uint8_t*)0x7fff001fecfc = t237;
    *(uint8_t*)0x7fff001fecfb = t238;
    *(uint8_t*)0x7fff001fecfa = t239;
    *(uint8_t*)0x7fff001fecf9 = t240;
    *(uint64_t*)0x7fff001fecf8 = v3070;

    // 0x18107a24d: cmp r10, r8
    *(bytes<0>*)<sym> = 0x2b0dc2ea6e60457;

    // 0x18107a261: cmp r10, r8
    *(bytes<0>*)<sym> = 0x2b0dc2ea6e60458;

    // 0x18107a276: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fecff = t255;
    *(uint8_t*)0x7fff001fecfe = t256;
    *(uint8_t*)0x7fff001fecfd = t257;
    *(uint8_t*)0x7fff001fecfc = t258;
    *(uint8_t*)0x7fff001fecfb = t259;
    *(uint8_t*)0x7fff001fecfa = t260;
    *(uint8_t*)0x7fff001fecf9 = t261;
    *(uint64_t*)0x7fff001fecf8 = v3463;

    // 0x18107a314: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fecf8 = v3640;

    // 0x18107a350: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x12;
    *(uint8_t*)0x7fff001fed36 = 0x83;
    *(uint8_t*)0x7fff001fed35 = 0xbf;
    *(uint8_t*)0x7fff001fed34 = 0xc2;
    *(uint8_t*)0x7fff001fed33 = 0x5a;
    *(uint8_t*)0x7fff001fed32 = 0x6a;
    *(uint8_t*)0x7fff001fed31 = 0x54;
    *(uint64_t*)0x7fff001fed30 = v3712;

    // 0x18107a38f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3776;

    // 0x18107a3cb: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x12;
    *(uint8_t*)0x7fff001fed7e = 0x83;
    *(uint8_t*)0x7fff001fed7d = 0xbf;
    *(uint8_t*)0x7fff001fed7c = 0xc2;
    *(uint8_t*)0x7fff001fed7b = 0x5a;
    *(uint8_t*)0x7fff001fed7a = 0x6a;
    *(uint8_t*)0x7fff001fed79 = 0x54;
    *(uint64_t*)0x7fff001fed78 = v3840;

    // 0x18107a40a: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x12;
    *(uint8_t*)0x7fff001fed1e = 0x83;
    *(uint8_t*)0x7fff001fed1d = 0xbf;
    *(uint8_t*)0x7fff001fed1c = 0xc2;
    *(uint8_t*)0x7fff001fed1b = 0x5a;
    *(uint8_t*)0x7fff001fed1a = 0x6a;
    *(uint8_t*)0x7fff001fed19 = 0x54;
    *(uint64_t*)0x7fff001fed18 = v3904;

    // 0x18107a449: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x12;
    *(uint8_t*)0x7fff001fed16 = 0x83;
    *(uint8_t*)0x7fff001fed15 = 0xbf;
    *(uint8_t*)0x7fff001fed14 = 0xc2;
    *(uint8_t*)0x7fff001fed13 = 0x5a;
    *(uint8_t*)0x7fff001fed12 = 0x6a;
    *(uint8_t*)0x7fff001fed11 = 0x54;
    *(uint64_t*)0x7fff001fed10 = v3968;

    // 0x18107a477: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x18107a4f7: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x9d;
    *(uint8_t*)0x7fff001fedfe = 0x96;
    *(uint8_t*)0x7fff001fedfd = 0xbd;
    *(uint8_t*)0x7fff001fedfc = 0x96;
    *(uint8_t*)0x7fff001fedfb = 0xc3;
    *(uint8_t*)0x7fff001fedfa = 0x70;
    *(uint8_t*)0x7fff001fedf9 = 0xa0;
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x18107a55a: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xef;
    *(uint8_t*)0x7fff001fed4e = 0x19;
    *(uint8_t*)0x7fff001fed4d = 0x13;
    *(uint8_t*)0x7fff001fed4c = 0x85;
    *(uint8_t*)0x7fff001fed4b = 0x99;
    *(uint8_t*)0x7fff001fed4a = 0x98;
    *(uint8_t*)0x7fff001fed49 = 0xbc;
    *(uint64_t*)0x7fff001fed48 = v4281;

    // 0x18107a615: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x12;
    *(uint8_t*)0x7fff001fed46 = 0x83;
    *(uint8_t*)0x7fff001fed45 = 0xbf;
    *(uint8_t*)0x7fff001fed44 = 0xc2;
    *(uint8_t*)0x7fff001fed43 = 0x5a;
    *(uint8_t*)0x7fff001fed42 = 0x6a;
    *(uint8_t*)0x7fff001fed41 = 0x54;
    *(uint64_t*)0x7fff001fed40 = v4344;

    // 0x18107a64f: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x95;
    *(uint8_t*)0x7fff001fed3e = 0xb3;
    *(uint8_t*)0x7fff001fed3d = 0xe9;
    *(uint8_t*)0x7fff001fed3c = 0xb8;
    *(uint8_t*)0x7fff001fed3b = 0xd5;
    *(uint8_t*)0x7fff001fed3a = 0x69;
    *(uint8_t*)0x7fff001fed39 = 0xc0;
    *(uint64_t*)0x7fff001fed38 = v4566;

    // 0x18107a666: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xee;
    *(uint8_t*)0x7fff001fed5e = 0x60;
    *(uint8_t*)0x7fff001fed5d = 0x5a;
    *(uint8_t*)0x7fff001fed5c = 0xf6;
    *(uint8_t*)0x7fff001fed5b = 0x34;
    *(uint8_t*)0x7fff001fed5a = 0xb4;
    *(uint8_t*)0x7fff001fed59 = 0xdf;
    *(uint64_t*)0x7fff001fed58 = v4587;

    // 0x18107a6a8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x12;
    *(uint8_t*)0x7fff001fedf6 = 0x83;
    *(uint8_t*)0x7fff001fedf5 = 0xbf;
    *(uint8_t*)0x7fff001fedf4 = 0xc2;
    *(uint8_t*)0x7fff001fedf3 = 0x5a;
    *(uint8_t*)0x7fff001fedf2 = 0x6a;
    *(uint8_t*)0x7fff001fedf1 = 0x54;
    *(uint64_t*)0x7fff001fedf0 = v4666;

    // 0x18107a6ac: mov qword ptr [r8 + r15], rdx
    *(uint64_t*)0x7fff001fecf8 = v4220;

    // 0x18107a6c7: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb1cacd03fc86ee80;

    // 0x18107a78d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4931;

    // 0x18107a7ed: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x72f99ce9a9bf65d7;

    // 0x18107a824: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5108;

    // 0x18107a835: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xab;
    *(uint8_t*)0x7fff001fed56 = 0x24;
    *(uint8_t*)0x7fff001fed55 = 0x93;
    *(uint8_t*)0x7fff001fed54 = 0x92;
    *(uint8_t*)0x7fff001fed53 = 0x4a;
    *(uint8_t*)0x7fff001fed52 = 0xe8;
    *(uint8_t*)0x7fff001fed51 = 0x2d;
    *(uint64_t*)0x7fff001fed50 = v5139;

    // 0x18107a843: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb5;
    *(uint8_t*)0x7fff001fed8e = 0x3d;
    *(uint8_t*)0x7fff001fed8d = 0xf0;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0xe0;
    *(uint8_t*)0x7fff001fed8a = 0x2e;
    *(uint8_t*)0x7fff001fed89 = 0xf4;
    *(uint64_t*)0x7fff001fed88 = v5159;

    // 0x18107a951: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v5469;

    // 0x18107a973: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5513;

    // 0x18107a9ac: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5586;

    // 0x18107a9bd: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t262;
    *(uint8_t*)0x7fff001fed66 = t263;
    *(uint8_t*)0x7fff001fed65 = t264;
    *(uint8_t*)0x7fff001fed64 = t265;
    *(uint8_t*)0x7fff001fed63 = t266;
    *(uint8_t*)0x7fff001fed62 = t267;
    *(uint8_t*)0x7fff001fed61 = t268;
    *(uint64_t*)0x7fff001fed60 = v5615;

    // 0x18107aa0a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5707;

    // 0x18107aaaf: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5894;

    // 0x18107aaf8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8e77b9aa671fd2f6;

    // 0x18107ab39: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x3b;
    *(uint8_t*)0x7fff001fed6e = 0xd8;
    *(uint8_t*)0x7fff001fed6d = 0xe6;
    *(uint8_t*)0x7fff001fed6c = 0x75;
    *(uint8_t*)0x7fff001fed6b = 0xf1;
    *(uint8_t*)0x7fff001fed6a = 0x32;
    *(uint8_t*)0x7fff001fed69 = 0x1f;
    *(uint64_t*)0x7fff001fed68 = v6068;

    // 0x18107ab75: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6050;

    // 0x18107ab7c: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x34;
    *(uint8_t*)0x7fff001fede6 = 0x55;
    *(uint8_t*)0x7fff001fede5 = 0xaa;
    *(uint8_t*)0x7fff001fede4 = 0x22;
    *(uint8_t*)0x7fff001fede3 = 0xe6;
    *(uint8_t*)0x7fff001fede2 = 0x16;
    *(uint8_t*)0x7fff001fede1 = 0xf3;
    *(uint64_t*)0x7fff001fede0 = v6179;

    // 0x18107ab8f: mov ecx, r8d
    *(bytes<0>*)<sym> = t269;

    // 0x18107ab92: shl ecx, 0x10
    *(bytes<0>*)<sym> = t270;

    // 0x18107ab95: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t271;

    // 0x18107ab98: and ecx, eax
    *(bytes<0>*)<sym> = t272;

    // 0x18107ab9a: sub edx, ecx
    *(bytes<0>*)<sym> = t273;

    // 0x18107abfe: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6359;

    // 0x18107ac09: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
    *(uint64_t*)0x7fff001fee20 = v6381;

    // 0x18107ac4b: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xc7;
    *(uint8_t*)0x7fff001fedd6 = 0x6a;
    *(uint8_t*)0x7fff001fedd5 = 0xf5;
    *(uint8_t*)0x7fff001fedd4 = 0xe5;
    *(uint8_t*)0x7fff001fedd3 = 0x58;
    *(uint8_t*)0x7fff001fedd2 = 0x6b;
    *(uint8_t*)0x7fff001fedd1 = 0x93;
    *(uint64_t*)0x7fff001fedd0 = v6468;

    // 0x18107ac5c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x92;
    *(uint8_t*)0x7fff001fedce = 0xd2;
    *(uint8_t*)0x7fff001fedcd = 0xcf;
    *(uint8_t*)0x7fff001fedcc = 0x55;
    *(uint8_t*)0x7fff001fedcb = 0xa7;
    *(uint8_t*)0x7fff001fedca = 0x74;
    *(uint8_t*)0x7fff001fedc9 = 0xf8;
    *(uint64_t*)0x7fff001fedc8 = v6488;

    // 0x18107ac7b: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6533;

    // 0x18107ac9a: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x7beb2b6000;

    // 0x18107acb8: mov qword ptr [r13 + r14], rbx
    *(uint8_t*)0x7fff001fecff = 0xee;
    *(uint8_t*)0x7fff001fecfe = 0x60;
    *(uint8_t*)0x7fff001fecfd = 0x5a;
    *(uint8_t*)0x7fff001fecfc = 0xf6;
    *(uint8_t*)0x7fff001fecfb = 0x34;
    *(uint8_t*)0x7fff001fecfa = 0xb4;
    *(uint8_t*)0x7fff001fecf9 = 0xdf;
    *(uint64_t*)0x7fff001fecf8 = v6603;

    // 0x18107acca: cmp r10, r11
    *(bytes<0>*)<sym> = 0xffffffc25a6a5432;

    // 0x18107ace3: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x48;
    *(uint8_t*)0x7fff001fedc6 = 0x9b;
    *(uint8_t*)0x7fff001fedc5 = 0xc6;
    *(uint8_t*)0x7fff001fedc4 = 0x17;
    *(uint8_t*)0x7fff001fedc3 = 0xe0;
    *(uint8_t*)0x7fff001fedc2 = 0x74;
    *(uint8_t*)0x7fff001fedc1 = 0x93;
    *(uint64_t*)0x7fff001fedc0 = v6637;

    // 0x18107acea: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0x9b;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0xe0;
    *(uint8_t*)0x7fff001fee42 = 0x74;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v6637;

    // 0x18107acf5: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t281;
    *(uint8_t*)0x7fff001fee4e = t282;
    *(uint8_t*)0x7fff001fee4d = t283;
    *(uint8_t*)0x7fff001fee4c = t284;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
    *(uint64_t*)0x7fff001fee48 = v6671;

    // 0x18107ad30: mov qword ptr [rdi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t288;
    *(uint8_t*)0x7fff001feebe = t289;
    *(uint8_t*)0x7fff001feebd = t290;
    *(uint8_t*)0x7fff001feebc = t291;
    *(uint8_t*)0x7fff001feebb = t292;
    *(uint8_t*)0x7fff001feeba = t293;
    *(uint8_t*)0x7fff001feeb9 = t294;
    *(uint64_t*)0x7fff001feeb8 = v6763;

    // 0x18107adb4: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0xfb;
    *(uint64_t*)0x7fff001feec0 = v6924;

    // 0x18107ae10: mov qword ptr [r14 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t295;
    *(uint8_t*)0x7fff001feefe = t296;
    *(uint8_t*)0x7fff001feefd = t297;
    *(uint8_t*)0x7fff001feefc = t298;
    *(uint8_t*)0x7fff001feefb = t299;
    *(uint8_t*)0x7fff001feefa = t300;
    *(uint8_t*)0x7fff001feef9 = t301;
    *(uint64_t*)0x7fff001feef8 = v7041;

    // 0x18107ae68: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t302;
    *(uint8_t*)0x7fff001fef36 = t303;
    *(uint8_t*)0x7fff001fef35 = t304;
    *(uint8_t*)0x7fff001fef34 = t305;
    *(uint8_t*)0x7fff001fef33 = t306;
    *(uint8_t*)0x7fff001fef32 = t307;
    *(uint8_t*)0x7fff001fef31 = t308;
    *(uint64_t*)0x7fff001fef30 = v7153;

    // 0x18107af04: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7288;

    // 0x18107af2d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7345;

    // 0x18107af39: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7362;

    // 0x18107af40: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x7f;
    *(uint8_t*)0x7fff001fedee = 0x17;
    *(uint8_t*)0x7fff001feded = 0xb9;
    *(uint8_t*)0x7fff001fedec = 0xa8;
    *(uint8_t*)0x7fff001fedeb = 0x5;
    *(uint8_t*)0x7fff001fedea = 0xe3;
    *(uint8_t*)0x7fff001fede9 = 0x85;
    *(uint64_t*)0x7fff001fede8 = v7377;

    // 0x18107af7b: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7440;

    // 0x18107afbf: mov qword ptr [r11 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
    *(uint64_t*)0x7fff001fef60 = v7545;

    // 0x18107afde: mov qword ptr [r11 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t316;
    *(uint8_t*)0x7fff001fef7e = t317;
    *(uint8_t*)0x7fff001fef7d = t318;
    *(uint8_t*)0x7fff001fef7c = t319;
    *(uint8_t*)0x7fff001fef7b = t320;
    *(uint8_t*)0x7fff001fef7a = t321;
    *(uint8_t*)0x7fff001fef79 = t322;
    *(uint64_t*)0x7fff001fef78 = v7580;

    // 0x18107b03a: mov qword ptr [r11 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x92;
    *(uint8_t*)0x7fff001fefb6 = 0xd2;
    *(uint8_t*)0x7fff001fefb5 = 0xcf;
    *(uint8_t*)0x7fff001fefb4 = 0x55;
    *(uint8_t*)0x7fff001fefb3 = 0xa7;
    *(uint8_t*)0x7fff001fefb2 = 0x74;
    *(uint8_t*)0x7fff001fefb1 = 0xf8;
    *(uint64_t*)0x7fff001fefb0 = v7695;

    // 0x18107b077: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7782;

    // 0x18107b099: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7812;

    // 0x18107b0b8: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7843;

    // 0x1803d859d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1803d85a2;

    // 0x1803d85aa: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1803d85af;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t323;
    *(uint8_t*)0x7fff001feff6 = t324;
    *(uint8_t*)0x7fff001feff5 = t325;
    *(uint8_t*)0x7fff001feff4 = t326;
    *(uint8_t*)0x7fff001feff3 = t327;
    *(uint8_t*)0x7fff001feff2 = t328;
    *(uint8_t*)0x7fff001feff1 = t329;
    *(uint64_t*)0x7fff001feff0 = v8002;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t330;
    *(uint8_t*)0x7fff001fefee = t331;
    *(uint8_t*)0x7fff001fefed = t332;
    *(uint8_t*)0x7fff001fefec = t333;
    *(uint8_t*)0x7fff001fefeb = t334;
    *(uint8_t*)0x7fff001fefea = t335;
    *(uint8_t*)0x7fff001fefe9 = t336;
    *(uint64_t*)0x7fff001fefe8 = v8006;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t337;
    *(uint8_t*)0x7fff001fefe6 = t338;
    *(uint8_t*)0x7fff001fefe5 = t339;
    *(uint8_t*)0x7fff001fefe4 = t340;
    *(uint8_t*)0x7fff001fefe3 = t341;
    *(uint8_t*)0x7fff001fefe2 = t342;
    *(uint8_t*)0x7fff001fefe1 = t343;
    *(uint64_t*)0x7fff001fefe0 = v8022;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t344;
    *(uint8_t*)0x7fff001fefde = t345;
    *(uint8_t*)0x7fff001fefdd = t346;
    *(uint8_t*)0x7fff001fefdc = t347;
    *(uint8_t*)0x7fff001fefdb = t348;
    *(uint8_t*)0x7fff001fefda = t349;
    *(uint8_t*)0x7fff001fefd9 = t350;
    *(uint64_t*)0x7fff001fefd8 = v7980;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t351;
    *(uint8_t*)0x7fff001fefd6 = t352;
    *(uint8_t*)0x7fff001fefd5 = t353;
    *(uint8_t*)0x7fff001fefd4 = t354;
    *(uint8_t*)0x7fff001fefd3 = t355;
    *(uint8_t*)0x7fff001fefd2 = t356;
    *(uint8_t*)0x7fff001fefd1 = t357;
    *(uint64_t*)0x7fff001fefd0 = v8014;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x2ce5eb68a7758892: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t358;
    *(uint8_t*)0x26bf048a25e58594 = t358;

    // 0x2ce5eb68a7758894: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t359;
    *(uint8_t*)0x26bf048a25e58594 = t359;

    // 0x2ce5eb68a7758896: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t360;
    *(uint8_t*)0x26bf048a25e58594 = t360;

    // 0x2ce5eb68a7758898: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t361;
    *(uint8_t*)0x26bf048a25e58594 = t361;

    // 0x2ce5eb68a775889a: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t362;
    *(uint8_t*)0x26bf048a25e58594 = t362;

    // 0x2ce5eb68a775889c: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t363;
    *(uint8_t*)0x26bf048a25e58594 = t363;

    // 0x2ce5eb68a775889e: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t364;
    *(uint8_t*)0x26bf048a25e58594 = t364;

    // 0x2ce5eb68a77588a0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t365;
    *(uint8_t*)0x26bf048a25e58594 = t365;

    // 0x2ce5eb68a77588a2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t366;
    *(uint8_t*)0x26bf048a25e58594 = t366;

    // 0x2ce5eb68a77588a4: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t367;
    *(uint8_t*)0x26bf048a25e58594 = t367;

    // 0x2ce5eb68a77588a6: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t368;
    *(uint8_t*)0x26bf048a25e58594 = t368;

    // 0x2ce5eb68a77588a8: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t369;
    *(uint8_t*)0x26bf048a25e58594 = t369;

    // 0x2ce5eb68a77588aa: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t370;
    *(uint8_t*)0x26bf048a25e58594 = t370;

    // 0x2ce5eb68a77588ac: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t371;
    *(uint8_t*)0x26bf048a25e58594 = t371;

    // 0x2ce5eb68a77588ae: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t372;
    *(uint8_t*)0x26bf048a25e58594 = t372;

    // 0x2ce5eb68a77588b0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t373;
    *(uint8_t*)0x26bf048a25e58594 = t373;

    // 0x2ce5eb68a77588b2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t374;
    *(uint8_t*)0x26bf048a25e58594 = t374;

    // 0x2ce5eb68a77588b4: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t375;
    *(uint8_t*)0x26bf048a25e58594 = t375;

    // 0x2ce5eb68a77588b6: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t376;
    *(uint8_t*)0x26bf048a25e58594 = t376;

    // 0x2ce5eb68a77588b8: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t377;
    *(uint8_t*)0x26bf048a25e58594 = t377;

    // 0x2ce5eb68a77588ba: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t378;
    *(uint8_t*)0x26bf048a25e58594 = t378;

    // 0x2ce5eb68a77588bc: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t379;
    *(uint8_t*)0x26bf048a25e58594 = t379;

    // 0x2ce5eb68a77588be: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t380;
    *(uint8_t*)0x26bf048a25e58594 = t380;

    // 0x2ce5eb68a77588c0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t381;
    *(uint8_t*)0x26bf048a25e58594 = t381;

    // 0x2ce5eb68a77588c2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t382;
    *(uint8_t*)0x26bf048a25e58594 = t382;

    // 0x2ce5eb68a77588c4: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t383;
    *(uint8_t*)0x26bf048a25e58594 = t383;

    // 0x2ce5eb68a77588c6: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t384;
    *(uint8_t*)0x26bf048a25e58594 = t384;

    // 0x2ce5eb68a77588c8: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t385;
    *(uint8_t*)0x26bf048a25e58594 = t385;

    // 0x2ce5eb68a77588ca: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t386;
    *(uint8_t*)0x26bf048a25e58594 = t386;

    // 0x2ce5eb68a77588cc: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t387;
    *(uint8_t*)0x26bf048a25e58594 = t387;

    // 0x2ce5eb68a77588ce: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t388;
    *(uint8_t*)0x26bf048a25e58594 = t388;

    // 0x2ce5eb68a77588d0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t389;
    *(uint8_t*)0x26bf048a25e58594 = t389;

    // 0x2ce5eb68a77588d2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t390;
    *(uint8_t*)0x26bf048a25e58594 = t390;

    // 0x2ce5eb68a77588d4: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t391;
    *(uint8_t*)0x26bf048a25e58594 = t391;

    // 0x2ce5eb68a77588d6: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t392;
    *(uint8_t*)0x26bf048a25e58594 = t392;

    // 0x2ce5eb68a77588d8: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t393;
    *(uint8_t*)0x26bf048a25e58594 = t393;

    // 0x2ce5eb68a77588da: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t394;
    *(uint8_t*)0x26bf048a25e58594 = t394;

    // 0x2ce5eb68a77588dc: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t395;
    *(uint8_t*)0x26bf048a25e58594 = t395;

    // 0x2ce5eb68a77588de: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t396;
    *(uint8_t*)0x26bf048a25e58594 = t396;

    // 0x2ce5eb68a77588e0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t397;
    *(uint8_t*)0x26bf048a25e58594 = t397;

    // 0x2ce5eb68a77588e2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t398;
    *(uint8_t*)0x26bf048a25e58594 = t398;

    // 0x2ce5eb68a77588e4: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t399;
    *(uint8_t*)0x26bf048a25e58594 = t399;

    // 0x2ce5eb68a77588e6: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t400;
    *(uint8_t*)0x26bf048a25e58594 = t400;
```
