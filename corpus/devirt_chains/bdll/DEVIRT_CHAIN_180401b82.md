# Devirtualized pseudocode — chain bdll_180401b82

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401b82` |
| seed | `0x1ae8a4b8e3804b79` |
| insns_emulated | `4000` |
| expected_insns | `1204` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dcfa2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2127 |
| raw mem_writes | 5268 |
| stmts after lifting | 4203 |
| constant-only writes before fold | 2860 |
| constant-only writes after fold  | 2860 |
| byte-stores coalesced | 218 |
| stmts killed by DCE | 2071 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dcfa4
```

## CSE common sub-expressions

```
    t1 = (v3003 + v2053)
    t2 = (v3614 - v3585)
    t3 = (v3604 + v3616)
    t4 = -(v3666)
    t5 = (v3612 - v4212)
    t6 = (v4233 + v4241)
    t7 = (v4813 - v4786)
    t8 = (v4805 + v4815)
    t9 = (v5656 + v5663)
   t10 = (v5665 - v5160)
   t11 = (v5673 - v5245)
   t12 = (v5724 + v5716)
   t13 = (v5777 - v5775)
   t14 = (v5756 + v5779)
   t15 = (v5901 - v5903)
   t16 = (v5905 + v5894)
   t17 = (v5921 + v5913)
   t18 = (v7823 - v7825)
   t19 = (v7889 + v7825)
   t20 = (v7934 - v7927)
   t21 = (v7944 + v7936)
   t22 = (v8076 * v8078)
   t23 = (v8147 * v8113)
   t24 = (v8149 - v8119)
   t25 = (v8153 - v8109)
   t26 = (v8276 + v8268)
   t27 = (v9560 - v9377)
   t28 = (v9586 + v9578)
   t29 = (v9596 + v9377)
   t30 = (v12324 - v12306)
   t31 = (v12334 + v12326)
   t32 = (v12405 - v12376)
   t33 = (v12421 + v12413)
   t34 = (v12518 + v12395)
   t35 = (v12639 - v12632)
   t36 = (v12641 + v12649)
   t37 = (v12651 - v12695)
   t38 = (v12824 + v12818)
   t39 = (v12868 - v12860)
   t40 = (v12878 + v12870)
   t41 = (v12886 - v12860)
   t42 = (v12896 + v12878)
   t43 = (v12918 - v12914)
   t44 = (v12926 + v12878)
   t45 = (v12904 - v12914)
   t46 = (v12968 + v12914)
   t47 = (v12984 - v12964)
   t48 = (v12992 + v12964)
   t49 = (v13016 + v13008)
   t50 = (v13112 - v12764)
   t51 = (v14334 * v14332)
   t52 = (v14340 >> 0x20)
   t53 = (v14349 >> 0x3c)
   t54 = (v14342 >> (zext<64>(extract<7:0>(v14351)) & 0x3f))
   t55 = (v14358 ^ v14336)
   t56 = (v14365 * v14332)
   t57 = (v14372 ^ v14330)
   t58 = (v14383 * v14376)
   t59 = -(v14385)
   t60 = (v14401 * v14376)
   t61 = -(v14403)
   t62 = (v14419 * v14376)
   t63 = -(v14421)
   t64 = (v14437 * v14376)
   t65 = -(v14439)
   t66 = (v14455 * v14376)
   t67 = (v14461 ^ v14330)
   t68 = (v14463 ^ v14457)
   t69 = (v14477 * v14376)
   t70 = (v14483 - v14479)
   t71 = extract<63:56>(v2059)
   t72 = extract<55:48>(v2059)
   t73 = extract<47:40>(v2059)
   t74 = extract<39:32>(v2059)
   t75 = extract<31:24>(v2059)
   t76 = extract<23:16>(v2059)
   t77 = extract<15:8>(v2059)
   t78 = extract<63:56>(v2050)
   t79 = extract<55:48>(v2050)
   t80 = extract<47:40>(v2050)
   t81 = extract<39:32>(v2050)
   t82 = extract<31:24>(v2050)
   t83 = extract<23:16>(v2050)
   t84 = extract<15:8>(v2050)
   t85 = extract<63:56>(v2056)
   t86 = extract<55:48>(v2056)
   t87 = extract<47:40>(v2056)
   t88 = extract<39:32>(v2056)
   t89 = extract<31:24>(v2056)
   t90 = extract<23:16>(v2056)
   t91 = extract<15:8>(v2056)
   t92 = extract<63:56>(v2048)
   t93 = extract<55:48>(v2048)
   t94 = extract<47:40>(v2048)
   t95 = extract<39:32>(v2048)
   t96 = extract<31:24>(v2048)
   t97 = extract<23:16>(v2048)
   t98 = extract<15:8>(v2048)
   t99 = extract<63:56>(v2049)
  t100 = extract<55:48>(v2049)
  t101 = extract<47:40>(v2049)
  t102 = extract<39:32>(v2049)
  t103 = extract<31:24>(v2049)
  t104 = extract<23:16>(v2049)
  t105 = extract<15:8>(v2049)
  t106 = extract<63:56>(v2055)
  t107 = extract<55:48>(v2055)
  t108 = extract<47:40>(v2055)
  t109 = extract<39:32>(v2055)
  t110 = extract<31:24>(v2055)
  t111 = extract<23:16>(v2055)
  t112 = extract<15:8>(v2055)
  t113 = extract<63:56>(v2054)
  t114 = extract<55:48>(v2054)
  t115 = extract<47:40>(v2054)
  t116 = extract<39:32>(v2054)
  t117 = extract<31:24>(v2054)
  t118 = extract<23:16>(v2054)
  t119 = extract<15:8>(v2054)
  t120 = extract<63:56>(v2051)
  t121 = extract<55:48>(v2051)
  t122 = extract<47:40>(v2051)
  t123 = extract<39:32>(v2051)
  t124 = extract<31:24>(v2051)
  t125 = extract<23:16>(v2051)
  t126 = extract<15:8>(v2051)
  t127 = extract<63:56>(v2247)
  t128 = extract<55:48>(v2247)
  t129 = extract<47:40>(v2247)
  t130 = extract<39:32>(v2247)
  t131 = extract<31:24>(v2247)
  t132 = extract<23:16>(v2247)
  t133 = extract<15:8>(v2247)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2053)
  t142 = extract<55:48>(v2053)
  t143 = extract<47:40>(v2053)
  t144 = extract<39:32>(v2053)
  t145 = extract<31:24>(v2053)
  t146 = extract<23:16>(v2053)
  t147 = extract<15:8>(v2053)
  t148 = extract<63:56>(v2057)
  t149 = extract<55:48>(v2057)
  t150 = extract<47:40>(v2057)
  t151 = extract<39:32>(v2057)
  t152 = extract<31:24>(v2057)
  t153 = extract<23:16>(v2057)
  t154 = extract<15:8>(v2057)
  t155 = extract<63:56>(v3032)
  t156 = extract<55:48>(v3032)
  t157 = extract<47:40>(v3032)
  t158 = extract<39:32>(v3032)
  t159 = extract<31:24>(v3032)
  t160 = extract<23:16>(v3032)
  t161 = extract<15:8>(v3032)
  t162 = extract<63:56>(v3045)
  t163 = extract<55:48>(v3045)
  t164 = extract<47:40>(v3045)
  t165 = extract<39:32>(v3045)
  t166 = extract<31:24>(v3045)
  t167 = extract<23:16>(v3045)
  t168 = extract<15:8>(v3045)
  t169 = extract<63:56>(v3058)
  t170 = extract<55:48>(v3058)
  t171 = extract<47:40>(v3058)
  t172 = extract<39:32>(v3058)
  t173 = extract<31:24>(v3058)
  t174 = extract<23:16>(v3058)
  t175 = extract<15:8>(v3058)
  t176 = extract<63:56>(v3071)
  t177 = extract<55:48>(v3071)
  t178 = extract<47:40>(v3071)
  t179 = extract<39:32>(v3071)
  t180 = extract<31:24>(v3071)
  t181 = extract<23:16>(v3071)
  t182 = extract<15:8>(v3071)
  t183 = extract<63:56>(v3084)
  t184 = extract<55:48>(v3084)
  t185 = extract<47:40>(v3084)
  t186 = extract<39:32>(v3084)
  t187 = extract<31:24>(v3084)
  t188 = extract<23:16>(v3084)
  t189 = extract<15:8>(v3084)
  t190 = extract<63:56>(v3110)
  t191 = extract<55:48>(v3110)
  t192 = extract<47:40>(v3110)
  t193 = extract<39:32>(v3110)
  t194 = extract<31:24>(v3110)
  t195 = extract<23:16>(v3110)
  t196 = extract<15:8>(v3110)
  t197 = extract<63:56>(v3680)
  t198 = extract<55:48>(v3680)
  t199 = extract<47:40>(v3680)
  t200 = extract<39:32>(v3680)
  t201 = extract<31:24>(v3680)
  t202 = extract<23:16>(v3680)
  t203 = extract<15:8>(v3680)
  t204 = extract<63:56>(v5726)
  t205 = extract<55:48>(v5726)
  t206 = extract<47:40>(v5726)
  t207 = extract<39:32>(v5726)
  t208 = extract<31:24>(v5726)
  t209 = extract<23:16>(v5726)
  t210 = extract<15:8>(v5726)
  t211 = extract<63:56>(v7893)
  t212 = extract<55:48>(v7893)
  t213 = extract<47:40>(v7893)
  t214 = extract<39:32>(v7893)
  t215 = extract<31:24>(v7893)
  t216 = extract<23:16>(v7893)
  t217 = extract<15:8>(v7893)
  t218 = extract<63:56>(v7968)
  t219 = extract<55:48>(v7968)
  t220 = extract<47:40>(v7968)
  t221 = extract<39:32>(v7968)
  t222 = extract<31:24>(v7968)
  t223 = extract<23:16>(v7968)
  t224 = extract<15:8>(v7968)
  t225 = extract<63:56>(v8088)
  t226 = extract<55:48>(v8088)
  t227 = extract<47:40>(v8088)
  t228 = extract<39:32>(v8088)
  t229 = extract<31:24>(v8088)
  t230 = extract<23:16>(v8088)
  t231 = extract<15:8>(v8088)
  t232 = extract<63:56>(v8692)
  t233 = extract<55:48>(v8692)
  t234 = extract<47:40>(v8692)
  t235 = extract<39:32>(v8692)
  t236 = extract<31:24>(v8692)
  t237 = extract<23:16>(v8692)
  t238 = extract<15:8>(v8692)
  t239 = extract<63:56>(v9338)
  t240 = extract<55:48>(v9338)
  t241 = extract<47:40>(v9338)
  t242 = extract<39:32>(v9338)
  t243 = extract<31:24>(v9338)
  t244 = extract<23:16>(v9338)
  t245 = extract<15:8>(v9338)
  t246 = extract<63:56>(v9351)
  t247 = extract<55:48>(v9351)
  t248 = extract<47:40>(v9351)
  t249 = extract<39:32>(v9351)
  t250 = extract<31:24>(v9351)
  t251 = extract<23:16>(v9351)
  t252 = extract<15:8>(v9351)
  t253 = extract<63:56>(v9364)
  t254 = extract<55:48>(v9364)
  t255 = extract<47:40>(v9364)
  t256 = extract<39:32>(v9364)
  t257 = extract<31:24>(v9364)
  t258 = extract<23:16>(v9364)
  t259 = extract<15:8>(v9364)
  t260 = extract<63:56>(v9394)
  t261 = extract<55:48>(v9394)
  t262 = extract<47:40>(v9394)
  t263 = extract<39:32>(v9394)
  t264 = extract<31:24>(v9394)
  t265 = extract<23:16>(v9394)
  t266 = extract<15:8>(v9394)
  t267 = extract<63:56>(v9377)
  t268 = extract<55:48>(v9377)
  t269 = extract<47:40>(v9377)
  t270 = extract<39:32>(v9377)
  t271 = extract<31:24>(v9377)
  t272 = extract<23:16>(v9377)
  t273 = extract<15:8>(v9377)
  t274 = extract<63:56>(v9600)
  t275 = extract<55:48>(v9600)
  t276 = extract<47:40>(v9600)
  t277 = extract<39:32>(v9600)
  t278 = extract<31:24>(v9600)
  t279 = extract<23:16>(v9600)
  t280 = extract<15:8>(v9600)
  t281 = extract<63:56>(v12336)
  t282 = extract<55:48>(v12336)
  t283 = extract<47:40>(v12336)
  t284 = extract<39:32>(v12336)
  t285 = extract<31:24>(v12336)
  t286 = extract<23:16>(v12336)
  t287 = extract<15:8>(v12336)
  t288 = extract<63:56>(v12548)
  t289 = extract<55:48>(v12548)
  t290 = extract<47:40>(v12548)
  t291 = extract<39:32>(v12548)
  t292 = extract<31:24>(v12548)
  t293 = extract<23:16>(v12548)
  t294 = extract<15:8>(v12548)
  t295 = extract<63:56>(v12832)
  t296 = extract<55:48>(v12832)
  t297 = extract<47:40>(v12832)
  t298 = extract<39:32>(v12832)
  t299 = extract<31:24>(v12832)
  t300 = extract<23:16>(v12832)
  t301 = extract<15:8>(v12832)
  t302 = extract<63:56>(v13032)
  t303 = extract<55:48>(v13032)
  t304 = extract<47:40>(v13032)
  t305 = extract<39:32>(v13032)
  t306 = extract<31:24>(v13032)
  t307 = extract<23:16>(v13032)
  t308 = extract<15:8>(v13032)
  t309 = extract<63:56>(v13666)
  t310 = extract<55:48>(v13666)
  t311 = extract<47:40>(v13666)
  t312 = extract<39:32>(v13666)
  t313 = extract<31:24>(v13666)
  t314 = extract<23:16>(v13666)
  t315 = extract<15:8>(v13666)
  t316 = extract<63:56>(v13679)
  t317 = extract<55:48>(v13679)
  t318 = extract<47:40>(v13679)
  t319 = extract<39:32>(v13679)
  t320 = extract<31:24>(v13679)
  t321 = extract<23:16>(v13679)
  t322 = extract<15:8>(v13679)
  t323 = extract<63:56>(v13703)
  t324 = extract<55:48>(v13703)
  t325 = extract<47:40>(v13703)
  t326 = extract<39:32>(v13703)
  t327 = extract<31:24>(v13703)
  t328 = extract<23:16>(v13703)
  t329 = extract<15:8>(v13703)
  t330 = extract<63:56>(v14192)
  t331 = extract<55:48>(v14192)
  t332 = extract<47:40>(v14192)
  t333 = extract<39:32>(v14192)
  t334 = extract<31:24>(v14192)
  t335 = extract<23:16>(v14192)
  t336 = extract<15:8>(v14192)
  t337 = extract<63:56>(v14212)
  t338 = extract<55:48>(v14212)
  t339 = extract<47:40>(v14212)
  t340 = extract<39:32>(v14212)
  t341 = extract<31:24>(v14212)
  t342 = extract<23:16>(v14212)
  t343 = extract<15:8>(v14212)
  t344 = extract<63:56>(v14170)
  t345 = extract<55:48>(v14170)
  t346 = extract<47:40>(v14170)
  t347 = extract<39:32>(v14170)
  t348 = extract<31:24>(v14170)
  t349 = extract<23:16>(v14170)
  t350 = extract<15:8>(v14170)
  t351 = extract<63:56>(v14204)
  t352 = extract<55:48>(v14204)
  t353 = extract<47:40>(v14204)
  t354 = extract<39:32>(v14204)
  t355 = extract<31:24>(v14204)
  t356 = extract<23:16>(v14204)
  t357 = extract<15:8>(v14204)
  t358 = extract<7:0>(v14479)
  t359 = (0x2 * extract<7:0>(v14479))
  t360 = (0x3 * extract<7:0>(v14479))
  t361 = (0x4 * extract<7:0>(v14479))
  t362 = (0x5 * extract<7:0>(v14479))
  t363 = (0x6 * extract<7:0>(v14479))
  t364 = (0x7 * extract<7:0>(v14479))
  t365 = (0x8 * extract<7:0>(v14479))
  t366 = (0x9 * extract<7:0>(v14479))
  t367 = (0xa * extract<7:0>(v14479))
  t368 = (0xb * extract<7:0>(v14479))
  t369 = (0xc * extract<7:0>(v14479))
  t370 = (0xd * extract<7:0>(v14479))
  t371 = (0xe * extract<7:0>(v14479))
  t372 = (0xf * extract<7:0>(v14479))
  t373 = (0x10 * extract<7:0>(v14479))
  t374 = (0x11 * extract<7:0>(v14479))
  t375 = (0x12 * extract<7:0>(v14479))
  t376 = (0x13 * extract<7:0>(v14479))
  t377 = (0x14 * extract<7:0>(v14479))
  t378 = (0x15 * extract<7:0>(v14479))
  t379 = (0x16 * extract<7:0>(v14479))
  t380 = (0x17 * extract<7:0>(v14479))
  t381 = (0x18 * extract<7:0>(v14479))
  t382 = (0x19 * extract<7:0>(v14479))
  t383 = (0x1a * extract<7:0>(v14479))
  t384 = (0x1b * extract<7:0>(v14479))
  t385 = (0x1c * extract<7:0>(v14479))
  t386 = (0x1d * extract<7:0>(v14479))
  t387 = (0x1e * extract<7:0>(v14479))
  t388 = (0x1f * extract<7:0>(v14479))
  t389 = (0x20 * extract<7:0>(v14479))
  t390 = (0x21 * extract<7:0>(v14479))
  t391 = (0x22 * extract<7:0>(v14479))
  t392 = (0x23 * extract<7:0>(v14479))
  t393 = (0x24 * extract<7:0>(v14479))
  t394 = (0x25 * extract<7:0>(v14479))
  t395 = (0x26 * extract<7:0>(v14479))
  t396 = (0x27 * extract<7:0>(v14479))
  t397 = (0x28 * extract<7:0>(v14479))
  t398 = (0x29 * extract<7:0>(v14479))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816e153d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810151e8: mov rbp, rsp
    rbp = v2770;

    // 0x1810151f2: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1810151fe: mov rcx, r10
    rcx = v2792;

    // 0x18101520f: mov rdx, rax
    rdx = v2794;

    // 0x18101521c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x181015228: or rcx, rdx
    rcx = v2809;

    // 0x18101523e: mov r9, rdi
    r9 = v2865;

    // 0x181015280: imul rdx, rdi
    rdx = v2944;

    // 0x181015291: mov r14, r8
    r14 = v2832;

    // 0x1810152a5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1810152ae: mov r8, r15
    r8 = v2980;

    // 0x1810152b4: add r8, qword ptr [r12 + 0x138]
    r8 = t1;

    // 0x1810152bc: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1810152c7: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1810152d3: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1810152e2: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1810152ee: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1810152fd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181015318: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x181015339: mov rcx, r10
    rcx = v2792;

    // 0x181015343: mov rbx, r10
    rbx = v2792;

    // 0x181015346: mov r13, r10
    r13 = v2792;

    // 0x18101535f: or rbx, rax
    rbx = v3189;

    // 0x18101536c: mov r11, r10
    r11 = v2792;

    // 0x18101536f: xor r11, rdi
    r11 = v3226;

    // 0x181015376: mov rax, r11
    rax = v3237;

    // 0x181015388: mov rdx, r11
    rdx = v3237;

    // 0x1810153a7: mov r11, r10
    r11 = v2792;

    // 0x1810153aa: xor r11, rdi
    r11 = v3298;

    // 0x1810153b1: mov rax, r11
    rax = v3309;

    // 0x1810153b8: mov rsi, r11
    rsi = v3309;

    // 0x1810153d0: mov r10, rsi
    r10 = v3349;

    // 0x1810153ea: mov rax, r13
    rax = v3169;

    // 0x1810153ed: xor rax, rsi
    rax = v3371;

    // 0x1810153f4: mov rdx, rax
    rdx = v3382;

    // 0x1810153fb: mov r11, rax
    r11 = v3382;

    // 0x181015435: mov r14, r13
    r14 = v3169;

    // 0x181015438: xor r14, rsi
    r14 = v3457;

    // 0x18101543f: mov rax, r14
    rax = v3468;

    // 0x181015446: mov r11, r14
    r11 = v3468;

    // 0x181015484: or rdx, rdi
    rdx = v3364;

    // 0x181015496: imul rcx, r10
    rcx = v3514;

    // 0x1810154b8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3058;

    // 0x1810154bc: mov rdx, rbx
    rdx = v3612;

    // 0x1810154bf: sub rdx, rcx
    rdx = t2;

    // 0x1810154c2: add rsi, rdx
    rsi = t3;

    // 0x1810154c5: mov r10, qword ptr [rbp - 0x30]
    r10 = v2897;

    // 0x1810154cd: mov rdx, r13
    rdx = v3169;

    // 0x1810154d3: sub rdx, rsi
    rdx = v3640;

    // 0x1810154d6: add rsi, rcx
    rsi = v3585;

    // 0x1810154d9: mov rcx, r13
    rcx = v3169;

    // 0x1810154dc: mov r14, qword ptr [rbp - 0x28]
    r14 = v3110;

    // 0x1810154e0: sub rcx, r14
    rcx = t4;

    // 0x1810154e7: add rcx, r14
    rcx = v3666;

    // 0x1810154ea: mov r12, qword ptr [rbp - 0x48]
    r12 = v2865;

    // 0x1810154fd: mov rax, r13
    rax = v3169;

    // 0x181015524: mov r11, r13
    r11 = v3169;

    // 0x181015543: or rax, rdx
    rax = v3756;

    // 0x181015549: mov rdx, r13
    rdx = v3169;

    // 0x18101556e: mov rdi, r14
    rdi = v3720;

    // 0x181015574: add rax, rdx
    rax = v3889;

    // 0x18101557b: mov rsi, r13
    rsi = v3169;

    // 0x18101557e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2988;

    // 0x18101558c: sub r15, r8
    r15 = v3932;

    // 0x181015592: add r9, r8
    r9 = v3948;

    // 0x1810155a2: mov r14, r12
    r14 = v3688;

    // 0x1810155a9: add rdx, r15
    rdx = v3966;

    // 0x1810155ac: sub rax, rcx
    rax = v3897;

    // 0x1810155af: add rcx, rdi
    rcx = v3887;

    // 0x1810155ba: mov r15, r13
    r15 = v3169;

    // 0x1810155ce: mov r12, qword ptr [rbp - 0x38]
    r12 = v3171;

    // 0x1810155e1: or r8, rsi
    r8 = v4014;

    // 0x1810155e4: mov rax, rdi
    rax = v3887;

    // 0x1810155ea: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3563;

    // 0x1810155ee: imul rax, rsi
    rax = v4068;

    // 0x1810155f6: mov rcx, r11
    rcx = v4082;

    // 0x181015606: mov r13, qword ptr [rbp - 0x20]
    r13 = v2832;

    // 0x181015637: or r9, rax
    r9 = v4138;

    // 0x18101563a: mov rcx, rdi
    rcx = v3887;

    // 0x181015640: imul rcx, rsi
    rcx = v4198;

    // 0x181015644: mov rdx, rsi
    rdx = v4076;

    // 0x181015654: mov rsi, r13
    rsi = v4114;

    // 0x181015667: sub rbx, rcx
    rbx = t5;

    // 0x18101566a: add rax, rbx
    rax = t6;

    // 0x18101566d: mov r13, r10
    r13 = v3632;

    // 0x181015674: mov r8, r11
    r8 = v4082;

    // 0x18101567a: sub r8, rax
    r8 = v4265;

    // 0x18101567d: add rax, rcx
    rax = v4212;

    // 0x181015688: mov r9, qword ptr [rbp - 0x40]
    r9 = v3097;

    // 0x1810156ab: mov rsi, r15
    rsi = v4010;

    // 0x1810156cd: or rcx, rax
    rcx = v4353;

    // 0x1810156d0: mov r15, rdi
    r15 = v3887;

    // 0x1810156d6: imul r15, rdx
    r15 = v4394;

    // 0x1810156dd: mov rax, r11
    rax = v4082;

    // 0x1810156fb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3765;

    // 0x181015703: mov r11, r9
    r11 = v4458;

    // 0x18101570a: or rcx, r11
    rcx = v4432;

    // 0x181015737: add rcx, r8
    rcx = v4518;

    // 0x18101573a: sub rcx, rax
    rcx = v4526;

    // 0x18101573d: add rax, r15
    rax = v4406;

    // 0x18101574a: mov r10, qword ptr [rbp - 0x20]
    r10 = v2832;

    // 0x181015751: mov r9, qword ptr [rbp - 0x28]
    r9 = v3913;

    // 0x181015765: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2988;

    // 0x18101577d: add r9, r11
    r9 = v4593;

    // 0x181015784: mov r15, r14
    r15 = v3974;

    // 0x1810157a0: mov r9, r12
    r9 = v4029;

    // 0x1810157ad: or rcx, rax
    rcx = v4634;

    // 0x1810157b7: mov rax, rdi
    rax = v4675;

    // 0x1810157bd: mov r12, qword ptr [rbp - 0x68]
    r12 = v3563;

    // 0x1810157c1: imul rax, r12
    rax = v4679;

    // 0x1810157c9: mov r8, r14
    r8 = v4693;

    // 0x1810157f5: or rcx, rax
    rcx = v4733;

    // 0x1810157f8: mov rax, rdi
    rax = v4675;

    // 0x1810157fe: imul rax, r12
    rax = v4774;

    // 0x18101581f: mov r8, qword ptr [rbp - 0x78]
    r8 = v3058;

    // 0x181015823: sub r8, rax
    r8 = t7;

    // 0x181015826: add rcx, r8
    rcx = t8;

    // 0x18101582d: mov r8, r14
    r8 = v4693;

    // 0x181015833: sub r8, rcx
    r8 = v4837;

    // 0x181015836: add rcx, rax
    rcx = v4786;

    // 0x181015839: mov r11, qword ptr [rbp - 0x40]
    r11 = v3097;

    // 0x181015862: mov rdx, r14
    rdx = v4693;

    // 0x181015878: imul rdi, qword ptr [rbp - 0xb0]
    rdi = v4930;

    // 0x181015890: mov rax, rsi
    rax = v4347;

    // 0x1810158af: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3765;

    // 0x1810158b5: mov rsi, rbx
    rsi = v5003;

    // 0x1810158bc: or r8, rsi
    r8 = v4977;

    // 0x1810158e4: add r8, rcx
    r8 = v5069;

    // 0x181015919: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3171;

    // 0x181015924: or rbx, rcx
    rbx = v5089;

    // 0x181015934: mov r13, r10
    r13 = v4552;

    // 0x181015948: mov rdi, qword ptr [rdi + rdx]
    rdi = v3097;

    // 0x18101594c: mov rax, rdi
    rax = v5192;

    // 0x181015977: mov r10, r12
    r10 = v4687;

    // 0x18101597a: imul r10, r14
    r10 = v5235;

    // 0x181015981: mov rsi, rdi
    rsi = v5192;

    // 0x1810159a3: mov r11, r9
    r11 = v5296;

    // 0x1810159ad: mov rsi, r11
    rsi = v5314;

    // 0x1810159bf: mov rdi, r11
    rdi = v5314;

    // 0x1810159de: mov r15, r9
    r15 = v5296;

    // 0x1810159e8: mov rsi, r15
    rsi = v5386;

    // 0x1810159ef: mov rax, r15
    rax = v5386;

    // 0x1810159fa: shr rax, cl
    rax = v5403;

    // 0x181015a1e: mov r12, r9
    r12 = v5296;

    // 0x181015a28: mov rsi, r12
    rsi = v5457;

    // 0x181015a2f: mov r11, r12
    r11 = v5457;

    // 0x181015a72: mov r15, r9
    r15 = v5296;

    // 0x181015a7c: mov rsi, r15
    rsi = v5559;

    // 0x181015a83: mov r12, r15
    r12 = v5559;

    // 0x181015aba: add rdx, r14
    rdx = v5249;

    // 0x181015aca: mov r11, qword ptr [rbp - 0x78]
    r11 = v3058;

    // 0x181015ace: add rcx, r11
    rcx = t9;

    // 0x181015ad1: sub rcx, rbx
    rcx = t10;

    // 0x181015ad8: sub rcx, r10
    rcx = t11;

    // 0x181015adb: mov r8, qword ptr [rbp - 0x30]
    r8 = v2897;

    // 0x181015ae3: add rsi, rdx
    rsi = v5681;

    // 0x181015aed: sub rcx, rdx
    rcx = v5683;

    // 0x181015afa: add rdx, rcx
    rdx = t12;

    // 0x181015b28: mov rax, qword ptr [rbp - 0x80]
    rax = v2988;

    // 0x181015b30: mov rdx, r11
    rdx = v5663;

    // 0x181015b33: sub rdx, rsi
    rdx = t13;

    // 0x181015b3d: add r10, rdx
    r10 = t14;

    // 0x181015b40: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3913;

    // 0x181015b5c: mov rcx, rdx
    rcx = v5822;

    // 0x181015b5f: sub rcx, r10
    rcx = v5841;

    // 0x181015b7b: add r10, rdx
    r10 = v5857;

    // 0x181015b7e: add r10, rcx
    r10 = v5876;

    // 0x181015b8e: mov rdx, r11
    rdx = v5663;

    // 0x181015b95: sub rdx, rax
    rdx = t15;

    // 0x181015b98: add rdx, rcx
    rdx = t16;

    // 0x181015ba5: add r12, rdx
    r12 = t17;

    // 0x181015bb2: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4347;

    // 0x181015bb9: mov rdi, r8
    rdi = v5933;

    // 0x181015bbc: xor rdi, rdx
    rdi = v5931;

    // 0x181015bc3: mov rsi, rdi
    rsi = v5944;

    // 0x181015bca: mov rax, rdi
    rax = v5944;

    // 0x181015bf2: mov r11, r8
    r11 = v5933;

    // 0x181015bf5: xor r11, rdi
    r11 = v6001;

    // 0x181015bfc: mov rsi, r11
    rsi = v6012;

    // 0x181015c03: mov rdx, r11
    rdx = v6012;

    // 0x181015c1d: mov r15, r8
    r15 = v5933;

    // 0x181015c20: xor r15, r14
    r15 = v6052;

    // 0x181015c27: mov rsi, r15
    rsi = v6063;

    // 0x181015c2e: mov r11, r15
    r11 = v6063;

    // 0x181015c53: mov r14, r8
    r14 = v5933;

    // 0x181015c56: xor r14, rdi
    r14 = v6118;

    // 0x181015c5d: mov rsi, r14
    rsi = v6129;

    // 0x181015c64: mov r15, r14
    r15 = v6129;

    // 0x181015c95: mov rax, qword ptr [rbp - 0x48]
    rax = v2865;

    // 0x181015c99: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5726;

    // 0x181015cc3: mov r12, qword ptr [rbp - 0x18]
    r12 = v5986;

    // 0x181015cee: mov rsi, r8
    rsi = v5933;

    // 0x181015cf1: xor rsi, r14
    rsi = v6302;

    // 0x181015cf8: mov rax, rsi
    rax = v6313;

    // 0x181015cff: mov r12, rsi
    r12 = v6313;

    // 0x181015d2d: mov rdi, rax
    rdi = v6378;

    // 0x181015d3e: xor r8, rax
    r8 = v6398;

    // 0x181015d45: mov rsi, r8
    rsi = v6407;

    // 0x181015d4c: mov r11, r8
    r11 = v6407;

    // 0x181015d6c: mov rax, r11
    rax = v6451;

    // 0x181015d6f: sub rax, r15
    rax = v6473;

    // 0x181015d7f: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6485;

    // 0x181015d84: add rcx, r15
    rcx = v6493;

    // 0x181015d87: mov r8, rcx
    r8 = v6497;

    // 0x181015d9b: mov r14, qword ptr [rbp - 0x90]
    r14 = v5192;

    // 0x181015da2: mov rax, r14
    rax = v6520;

    // 0x181015dac: mov rdx, rax
    rdx = v6531;

    // 0x181015db3: mov r15, rax
    r15 = v6531;

    // 0x181015dd2: mov rdx, r14
    rdx = v6520;

    // 0x181015ddc: mov rdi, rdx
    rdi = v6584;

    // 0x181015de3: mov r12, rdx
    r12 = v6584;

    // 0x181015dfc: mov rax, qword ptr [rbp - 0x20]
    rax = v2832;

    // 0x181015e00: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2897;

    // 0x181015e3a: mov rdi, r14
    rdi = v6520;

    // 0x181015e44: mov rdx, rdi
    rdx = v6705;

    // 0x181015e4b: mov r12, rdi
    r12 = v6705;

    // 0x181015e60: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5096;

    // 0x181015e96: mov rdi, r14
    rdi = v6520;

    // 0x181015ea0: mov rdx, rdi
    rdx = v6804;

    // 0x181015ea7: mov r12, rdi
    r12 = v6804;

    // 0x181015eb5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5697;

    // 0x181015ebc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6202;

    // 0x181015ec4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6217;

    // 0x181015efb: mov r10, rax
    r10 = v6895;

    // 0x181015f0f: mov rdx, r14
    rdx = v6913;

    // 0x181015f16: mov rdi, r14
    rdi = v6913;

    // 0x181015f27: mov r12, r10
    r12 = v6946;

    // 0x181015f38: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6497;

    // 0x181015f3f: lea r14, [r8 + r11]
    r14 = v6984;

    // 0x181015f57: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5624;

    // 0x181015f73: mov rdx, r9
    rdx = v7046;

    // 0x181015f7a: mov rdi, r9
    rdi = v7046;

    // 0x181015fa1: mov rax, rdi
    rax = v7090;

    // 0x181015fa7: sub rax, r10
    rax = v7114;

    // 0x181015fc2: add r11, r10
    r11 = v7108;

    // 0x181015fcc: lea rax, [r11 + r8]
    rax = v6984;

    // 0x181015fd0: mov r13, r8
    r13 = v6984;

    // 0x181015fd3: add rax, r12
    rax = v7174;

    // 0x181015fed: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4347;

    // 0x181015ff4: mov rdi, r10
    rdi = v7198;

    // 0x181015ff7: xor rdi, rsi
    rdi = v7196;

    // 0x181015ffe: mov rdx, rdi
    rdx = v7209;

    // 0x181016005: mov r15, qword ptr [rbp - 0x20]
    r15 = v2832;

    // 0x181016010: mov r9, rdi
    r9 = v7209;

    // 0x18101602a: mov r11, r10
    r11 = v7198;

    // 0x18101602d: xor r11, rdi
    r11 = v7268;

    // 0x181016034: mov rdx, r11
    rdx = v7279;

    // 0x18101603b: mov r8, r11
    r8 = v7279;

    // 0x181016060: mov rdi, r10
    rdi = v7198;

    // 0x181016063: xor rdi, rsi
    rdi = v7334;

    // 0x18101606a: mov rdx, rdi
    rdx = v7345;

    // 0x181016071: mov r11, rdi
    r11 = v7345;

    // 0x18101607b: shr r11, cl
    r11 = v7362;

    // 0x1810160a2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2865;

    // 0x1810160c9: mov rdi, r10
    rdi = v7198;

    // 0x1810160cc: xor rdi, rsi
    rdi = v7458;

    // 0x1810160d3: mov rdx, rdi
    rdx = v7469;

    // 0x1810160da: mov r8, rdi
    r8 = v7469;

    // 0x18101610b: mov r8, rdx
    r8 = v7536;

    // 0x181016118: xor r10, rsi
    r10 = v7545;

    // 0x18101611f: mov rdx, r10
    rdx = v7554;

    // 0x181016126: mov r11, r10
    r11 = v7554;

    // 0x181016147: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3019;

    // 0x181016158: mov r10, qword ptr [rbp - 0x68]
    r10 = v3563;

    // 0x18101615c: imul r15, r10
    r15 = v7617;

    // 0x18101616a: mov rax, qword ptr [rbp - 0x18]
    rax = v6258;

    // 0x181016197: sub r11, qword ptr [rbp - 0x90]
    r11 = v7718;

    // 0x18101619e: sub r11, r12
    r11 = v7726;

    // 0x1810161a1: sub r11, r14
    r11 = v7734;

    // 0x1810161b1: mov rdx, r13
    rdx = v7625;

    // 0x1810161b4: add rdx, qword ptr [rbp - 0x98]
    rdx = v7760;

    // 0x1810161bb: add rdx, r12
    rdx = v7762;

    // 0x1810161be: add rdx, r14
    rdx = v7770;

    // 0x1810161ce: mov rsi, r8
    rsi = v7543;

    // 0x1810161d5: add r9, rax
    r9 = v7788;

    // 0x1810161d8: mov r14, r9
    r14 = v7802;

    // 0x1810161e2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3032;

    // 0x1810161e9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3084;

    // 0x1810161f0: sub r8, r11
    r8 = t18;

    // 0x1810161f3: mov rax, qword ptr [rbp - 0x60]
    rax = v6636;

    // 0x1810161f7: or rax, qword ptr [rbp - 0x30]
    rax = v7425;

    // 0x1810161fb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6378;

    // 0x1810161ff: or r10, rdx
    r10 = v7633;

    // 0x181016202: mov rcx, r10
    rcx = v7846;

    // 0x181016205: or rcx, rax
    rcx = v7853;

    // 0x181016208: or rcx, rsi
    rcx = v7855;

    // 0x18101620b: mov r13, rsi
    r13 = v7796;

    // 0x18101620e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6946;

    // 0x181016212: or rcx, rsi
    rcx = v7862;

    // 0x181016215: mov r9, qword ptr [rbp - 0x38]
    r9 = v7019;

    // 0x181016219: or rcx, r9
    rcx = v7873;

    // 0x18101621c: imul r8, rcx
    r8 = v7827;

    // 0x181016220: add r8, r11
    r8 = t19;

    // 0x181016223: mov r11, qword ptr [rbp - 0x100]
    r11 = v2673;

    // 0x18101623f: mov r12, qword ptr [rbp - 0x108]
    r12 = v3045;

    // 0x181016246: sub r12, r8
    r12 = t20;

    // 0x181016253: add r14, r12
    r14 = t21;

    // 0x181016256: imul r14, rcx
    r14 = v7946;

    // 0x181016267: add rcx, r14
    rcx = v7954;

    // 0x181016277: mov rdx, r13
    rdx = v7869;

    // 0x181016281: or rax, r13
    rax = v7869;

    // 0x181016284: or rax, rcx
    rax = v7989;

    // 0x181016287: mov r8, qword ptr [rbp - 0x78]
    r8 = v3058;

    // 0x18101628b: mov rcx, r8
    rcx = v8023;

    // 0x18101628e: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4347;

    // 0x181016295: sub rcx, r13
    rcx = v8025;

    // 0x181016298: or rax, rsi
    rax = v7871;

    // 0x18101629b: or rax, r9
    rax = v7880;

    // 0x18101629e: mov rsi, r9
    rsi = v7880;

    // 0x1810162a5: add rax, r13
    rax = v8027;

    // 0x1810162b9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3071;

    // 0x1810162c0: imul rax, rcx
    rax = t22;

    // 0x1810162c8: add rax, rcx
    rax = v8078;

    // 0x1810162d2: mov r14, qword ptr [rbp - 0x28]
    r14 = v5822;

    // 0x1810162d6: imul r10, r14
    r10 = v8107;

    // 0x1810162e8: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5775;

    // 0x181016302: mov rcx, r8
    rcx = v8023;

    // 0x181016305: imul rcx, rax
    rcx = t23;

    // 0x181016309: sub rcx, r12
    rcx = t24;

    // 0x18101630c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6636;

    // 0x181016314: sub rcx, r10
    rcx = t25;

    // 0x181016317: lea r9, [r10 + r13]
    r9 = v8109;

    // 0x18101631f: sub rcx, r13
    rcx = v8167;

    // 0x181016322: mov rax, qword ptr [rbp - 0x68]
    rax = v3563;

    // 0x181016326: or rax, rdx
    rax = v8196;

    // 0x181016342: lea r10, [r12 + r8]
    r10 = v8211;

    // 0x181016346: imul r10, rax
    r10 = v8213;

    // 0x18101634a: mov rax, r14
    rax = v8107;

    // 0x181016364: mov r13, qword ptr [rbp - 0x10]
    r13 = v6946;

    // 0x181016370: sub rcx, r13
    rcx = v8188;

    // 0x18101637d: add rax, rcx
    rax = t26;

    // 0x181016384: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7681;

    // 0x181016388: sub rdx, rbx
    rdx = v8290;

    // 0x18101639f: add r15, rbx
    r15 = v7635;

    // 0x1810163a2: sub rdi, rbx
    rdi = v7710;

    // 0x1810163a9: add r15, rcx
    r15 = v8318;

    // 0x1810163ac: sub rdi, rcx
    rdi = v8326;

    // 0x1810163bc: mov rbx, r15
    rbx = v8338;

    // 0x1810163bf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7425;

    // 0x1810163c7: sub rdi, r9
    rdi = v8346;

    // 0x1810163db: sub r12, r14
    r12 = v8240;

    // 0x1810163e5: sub r12, r8
    r12 = v8394;

    // 0x1810163f9: sub r12, rsi
    r12 = v8414;

    // 0x181016409: mov r15, qword ptr [rbp - 0x88]
    r15 = v7869;

    // 0x181016418: or r15, rdx
    r15 = v8366;

    // 0x18101641b: mov r12, qword ptr [rbp - 0x28]
    r12 = v8221;

    // 0x18101641f: sub r12, r13
    r12 = v8471;

    // 0x181016422: sub r12, rax
    r12 = v8473;

    // 0x181016429: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5857;

    // 0x181016434: add r15, r13
    r15 = v8264;

    // 0x181016437: add r15, rax
    r15 = v8390;

    // 0x18101643a: add r15, r12
    r15 = v8489;

    // 0x181016444: add r9, rbx
    r9 = v8364;

    // 0x181016454: add rax, rcx
    rax = v8548;

    // 0x18101645e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7643;

    // 0x181016474: add rax, rcx
    rax = v8583;

    // 0x18101648d: add rax, qword ptr [rbp - 0x80]
    rax = v2988;

    // 0x181016494: add rax, r14
    rax = v8624;

    // 0x181016497: add rax, r8
    rax = v8632;

    // 0x18101649a: add rax, rsi
    rax = v8640;

    // 0x18101649d: add rax, rdi
    rax = v8648;

    // 0x1810164b4: mov r12, r11
    r12 = v7901;

    // 0x1810164be: pop rbp
    rbp = v2057;

    // 0x1814b9697: mov rbp, rsp
    rbp = v8697;

    // 0x1814b96a1: mov r8, qword ptr [r12 + 0xb8]
    r8 = v8057;

    // 0x1814b96ad: mov r14, qword ptr [r12 + 0x170]
    r14 = v8519;

    // 0x1814b96b5: mov r15, qword ptr [r12 + 0x198]
    r15 = v8556;

    // 0x1814b96fc: sub rax, r8
    rax = v8794;

    // 0x1814b9713: imul rcx, rdx
    rcx = v8825;

    // 0x1814b9717: mov r11, rdx
    r11 = v8792;

    // 0x1814b971a: add rdi, r8
    rdi = v8738;

    // 0x1814b972a: mov r8, r14
    r8 = v8732;

    // 0x1814b972d: xor r8, rax
    r8 = v8855;

    // 0x1814b9734: mov rdx, r8
    rdx = v8866;

    // 0x1814b9744: mov r9, r8
    r9 = v8866;

    // 0x1814b9762: mov r8, r14
    r8 = v8732;

    // 0x1814b9765: xor r8, rax
    r8 = v8927;

    // 0x1814b976c: mov rdx, r8
    rdx = v8938;

    // 0x1814b9773: mov r10, r8
    r10 = v8938;

    // 0x1814b97a3: mov r10, r14
    r10 = v8732;

    // 0x1814b97a6: xor r10, rax
    r10 = v9000;

    // 0x1814b97ad: mov rdx, r10
    rdx = v9011;

    // 0x1814b97b4: mov rbx, r10
    rbx = v9011;

    // 0x1814b97f2: mov r10, r14
    r10 = v8732;

    // 0x1814b97fc: xor r10, r8
    r10 = v9102;

    // 0x1814b9803: mov rdx, r10
    rdx = v9124;

    // 0x1814b980a: mov rbx, r10
    rbx = v9124;

    // 0x1814b9838: mov rdx, rcx
    rdx = v9189;

    // 0x1814b9859: mov r13, r15
    r13 = v8734;

    // 0x1814b987a: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1814b9886: mov r8, r11
    r8 = v8837;

    // 0x1814b9889: imul rax, r11
    rax = v9239;

    // 0x1814b98c0: mov rcx, qword ptr [r12]
    rcx = v7810;

    // 0x1814b98cb: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1814b98d4: mov rcx, qword ptr [r12 + 0x78]
    rcx = v7893;

    // 0x1814b98e0: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1814b98ef: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v7968;

    // 0x1814b98f7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1814b990b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814b997c: mov r9, qword ptr [rbp - 0x20]
    r9 = v8796;

    // 0x1814b9980: mov rdi, r9
    rdi = v9498;

    // 0x1814b9996: mov r14, qword ptr [rbp - 0x40]
    r14 = v8719;

    // 0x1814b999a: add rbx, r14
    rbx = v9211;

    // 0x1814b99a0: imul r10, rdx
    r10 = v9520;

    // 0x1814b99b8: sub rax, rsi
    rax = t27;

    // 0x1814b99c5: add rdi, rax
    rdi = t28;

    // 0x1814b99c8: imul rdi, r8
    rdi = v9588;

    // 0x1814b99cc: add rdi, rsi
    rdi = t29;

    // 0x1814b99ea: mov rdi, r9
    rdi = v9498;

    // 0x1814b99fd: imul r10, r8
    r10 = v9642;

    // 0x1814b9a01: add rax, r14
    rax = v9623;

    // 0x1814b9a22: mov rdi, r9
    rdi = v9498;

    // 0x1814b9a35: imul r10, r8
    r10 = v9700;

    // 0x1814b9a39: add rax, r14
    rax = v9681;

    // 0x1814b9a5a: mov rax, r9
    rax = v9498;

    // 0x1814b9a5d: mov r10, r9
    r10 = v9498;

    // 0x1814b9a74: imul rdi, r8
    rdi = v9772;

    // 0x1814b9a78: add r15, r14
    r15 = v9751;

    // 0x1814b9a9b: imul rax, r8
    rax = v9830;

    // 0x1814b9aac: sub r11, r14
    r11 = v9379;

    // 0x1814b9ac5: imul r10, rdx
    r10 = v9885;

    // 0x1814b9b1e: add rdi, r14
    rdi = v9813;

    // 0x1814b9b2b: add rdi, r8
    rdi = v10020;

    // 0x1814b9b3e: mov r10, r14
    r10 = v9528;

    // 0x1814b9b41: mov r13, r14
    r13 = v9528;

    // 0x1814b9b53: mov r14, r10
    r14 = v10090;

    // 0x1814b9b5a: or rax, r14
    rax = v10055;

    // 0x1814b9b5d: mov r14, r13
    r14 = v10064;

    // 0x1814b9b89: or r14, rax
    r14 = v10149;

    // 0x1814b9b93: mov r11, qword ptr [rbp - 0x18]
    r11 = v9433;

    // 0x1814b9b97: sub r14, r11
    r14 = v10165;

    // 0x1814b9b9a: mov rcx, r13
    rcx = v10064;

    // 0x1814b9b9d: mov r9, qword ptr [rbp - 0x48]
    r9 = v9446;

    // 0x1814b9ba1: sbb r13, r9
    r13 = v10064;

    // 0x1814b9baf: imul r14, rdx
    r14 = v10185;

    // 0x1814b9bb3: mov rdx, r14
    rdx = v10220;

    // 0x1814b9bb6: add rdx, r11
    rdx = v10224;

    // 0x1814b9bc0: mov r12, r13
    r12 = v10216;

    // 0x1814b9bd4: mov rax, rcx
    rax = v10193;

    // 0x1814b9bd7: mov rdi, rcx
    rdi = v10193;

    // 0x1814b9bee: or r8, rax
    r8 = v10266;

    // 0x1814b9bf1: mov rax, rdi
    rax = v10275;

    // 0x1814b9c12: or rcx, rax
    rcx = v10357;

    // 0x1814b9c1c: mov r8, rcx
    r8 = v10373;

    // 0x1814b9c1f: sub r8, r11
    r8 = v10391;

    // 0x1814b9c22: mov rbx, rdi
    rbx = v10275;

    // 0x1814b9c25: sbb rbx, r9
    rbx = v10401;

    // 0x1814b9c2b: sbb rbx, r13
    rbx = v10403;

    // 0x1814b9c38: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9381;

    // 0x1814b9c4f: add r8, rdx
    r8 = v10226;

    // 0x1814b9c5f: mov r13, qword ptr [rbp - 0x38]
    r13 = v9227;

    // 0x1814b9c66: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8796;

    // 0x1814b9c7a: imul rax, qword ptr [rbp - 0x10]
    rax = v10493;

    // 0x1814b9c7f: add rcx, rdi
    rcx = v10474;

    // 0x1814b9c82: mov rdi, rcx
    rdi = v10505;

    // 0x1814b9c8f: mov r15, qword ptr [rbp - 0x98]
    r15 = v8732;

    // 0x1814b9c96: mov r9, r15
    r9 = v10517;

    // 0x1814b9c99: xor r9, r14
    r9 = v10515;

    // 0x1814b9ca0: mov rdx, r9
    rdx = v10528;

    // 0x1814b9ca7: mov rsi, r9
    rsi = v10528;

    // 0x1814b9cbf: mov r12, rsi
    r12 = v10580;

    // 0x1814b9ccc: mov r10, r15
    r10 = v10517;

    // 0x1814b9ccf: mov rdi, r15
    rdi = v10517;

    // 0x1814b9cd2: xor r10, rsi
    r10 = v10589;

    // 0x1814b9cd9: mov rdx, r10
    rdx = v10602;

    // 0x1814b9ce7: mov r9, r10
    r9 = v10602;

    // 0x1814b9d14: mov r10, r15
    r10 = v10517;

    // 0x1814b9d17: xor r10, rsi
    r10 = v10685;

    // 0x1814b9d1e: mov rdx, r10
    rdx = v10696;

    // 0x1814b9d25: mov r11, r10
    r11 = v10696;

    // 0x1814b9d53: mov r11, r15
    r11 = v10517;

    // 0x1814b9d56: xor r11, r10
    r11 = v10756;

    // 0x1814b9d5d: mov rdx, r11
    rdx = v10767;

    // 0x1814b9d64: mov r14, r11
    r14 = v10767;

    // 0x1814b9d9a: mov r10, qword ptr [rbp - 0x10]
    r10 = v9272;

    // 0x1814b9dae: sub r11, r14
    r11 = v10852;

    // 0x1814b9db8: imul r11, rdx
    r11 = v10854;

    // 0x1814b9dd0: xor r15, r10
    r15 = v10895;

    // 0x1814b9dd7: mov rdx, r15
    rdx = v10904;

    // 0x1814b9dde: mov r12, r15
    r12 = v10904;

    // 0x1814b9e10: mov r15, rdx
    r15 = v10971;

    // 0x1814b9e21: mov r10, rdi
    r10 = v10593;

    // 0x1814b9e24: xor r10, rsi
    r10 = v10991;

    // 0x1814b9e2b: mov rdx, r10
    rdx = v11002;

    // 0x1814b9e32: mov rdi, r10
    rdi = v11002;

    // 0x1814b9e3c: shr rdi, cl
    rdi = v11019;

    // 0x1814b9e50: add r11, r14
    r11 = v10875;

    // 0x1814b9e53: mov rax, rdi
    rax = v11046;

    // 0x1814b9e6a: add r13, r11
    r13 = v11064;

    // 0x1814b9e77: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8719;

    // 0x1814b9e7b: mov r11, rsi
    r11 = v11106;

    // 0x1814b9e7e: xor r11, r10
    r11 = v11104;

    // 0x1814b9e85: mov rdx, r11
    rdx = v11117;

    // 0x1814b9e8c: mov r15, qword ptr [rbp - 0x38]
    r15 = v9227;

    // 0x1814b9e97: mov r9, r11
    r9 = v11117;

    // 0x1814b9eb5: mov r14, rsi
    r14 = v11106;

    // 0x1814b9eb8: xor r14, r10
    r14 = v11180;

    // 0x1814b9ebf: mov rdx, r14
    rdx = v11191;

    // 0x1814b9ec6: mov r11, r14
    r11 = v11191;

    // 0x1814b9edd: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9321;

    // 0x1814b9efb: imul r14, rcx
    r14 = v11248;

    // 0x1814b9f1b: mov rdi, rdx
    rdi = v11307;

    // 0x1814b9f2f: mov r10, rsi
    r10 = v11106;

    // 0x1814b9f32: xor r10, r9
    r10 = v11322;

    // 0x1814b9f39: mov rdx, r10
    rdx = v11333;

    // 0x1814b9f40: mov r15, r10
    r15 = v11333;

    // 0x1814b9f89: mov r9, rsi
    r9 = v11106;

    // 0x1814b9f8c: xor r9, r8
    r9 = v11416;

    // 0x1814b9f93: mov rdx, r9
    rdx = v11427;

    // 0x1814b9f9a: mov r10, r9
    r10 = v11427;

    // 0x1814b9fb1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10032;

    // 0x1814b9ff3: xor rsi, rdi
    rsi = v11553;

    // 0x1814b9ffa: mov rdx, rsi
    rdx = v11562;

    // 0x1814ba001: mov r9, rsi
    r9 = v11562;

    // 0x1814ba018: mov r12, r13
    r12 = v11096;

    // 0x1814ba022: mov rbx, r14
    rbx = v11269;

    // 0x1814ba048: mov r11, rax
    r11 = v11657;

    // 0x1814ba04b: mov r15, rax
    r15 = v11657;

    // 0x1814ba04e: xor r11, r10
    r11 = v11661;

    // 0x1814ba055: mov rdx, r11
    rdx = v11674;

    // 0x1814ba05c: mov r13, qword ptr [rbp - 0x38]
    r13 = v9227;

    // 0x1814ba067: mov rdi, r11
    rdi = v11674;

    // 0x1814ba092: mov r10, r15
    r10 = v11665;

    // 0x1814ba095: mov rsi, r15
    rsi = v11665;

    // 0x1814ba098: xor r10, r9
    r10 = v11747;

    // 0x1814ba09f: mov rdx, r10
    rdx = v11760;

    // 0x1814ba0a6: mov r11, r10
    r11 = v11760;

    // 0x1814ba0b0: shr r11, cl
    r11 = v11777;

    // 0x1814ba0cc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9951;

    // 0x1814ba0d6: lea r13, [rbx + r14]
    r13 = v11634;

    // 0x1814ba117: mov r10, rsi
    r10 = v11751;

    // 0x1814ba11a: mov rbx, rsi
    rbx = v11751;

    // 0x1814ba11d: xor r10, r8
    r10 = v11899;

    // 0x1814ba124: mov rdx, r10
    rdx = v11912;

    // 0x1814ba12b: mov r11, r10
    r11 = v11912;

    // 0x1814ba142: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9381;

    // 0x1814ba146: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10561;

    // 0x1814ba17b: mov r10, rbx
    r10 = v11903;

    // 0x1814ba185: xor r10, r8
    r10 = v12003;

    // 0x1814ba18c: mov rdx, r10
    rdx = v12025;

    // 0x1814ba193: mov r11, r10
    r11 = v12025;

    // 0x1814ba1d5: xor rbx, r10
    rbx = v12118;

    // 0x1814ba1dc: mov rdx, rbx
    rdx = v12127;

    // 0x1814ba1e3: mov rsi, rbx
    rsi = v12127;

    // 0x1814ba201: mov rax, rsi
    rax = v12171;

    // 0x1814ba20c: sub rax, r14
    rax = v12199;

    // 0x1814ba20f: sub rax, r9
    rax = v12207;

    // 0x1814ba226: add r13, r9
    r13 = v12233;

    // 0x1814ba245: add rax, rcx
    rax = v12251;

    // 0x1814ba256: mov r13, qword ptr [rbp - 0x38]
    r13 = v9227;

    // 0x1814ba261: mov rax, qword ptr [rbp - 0x78]
    rax = v9338;

    // 0x1814ba265: sub rax, rcx
    rax = t30;

    // 0x1814ba272: add rcx, rax
    rcx = t31;

    // 0x1814ba2aa: mov r8, qword ptr [rbp - 0x40]
    r8 = v8719;

    // 0x1814ba2ae: add rdi, r8
    rdi = v12383;

    // 0x1814ba2b4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9377;

    // 0x1814ba2b8: sub rcx, r8
    rcx = v12403;

    // 0x1814ba2bb: sub rcx, rax
    rcx = t32;

    // 0x1814ba2c8: add rax, rcx
    rax = t33;

    // 0x1814ba2d0: mov r10, qword ptr [rbp - 0x50]
    r10 = v11806;

    // 0x1814ba2d4: or r10, qword ptr [rbp - 0x58]
    r10 = v11256;

    // 0x1814ba2e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8762;

    // 0x1814ba2eb: or rcx, r8
    rcx = v12446;

    // 0x1814ba2ee: mov r11, qword ptr [rbp - 0x30]
    r11 = v10971;

    // 0x1814ba2f2: or rcx, r11
    rcx = v12473;

    // 0x1814ba2f5: or rcx, r10
    rcx = v12437;

    // 0x1814ba2ff: mov r8, rcx
    r8 = v12482;

    // 0x1814ba302: mov r12, qword ptr [rbp - 0x10]
    r12 = v11859;

    // 0x1814ba306: or r8, r12
    r8 = v12500;

    // 0x1814ba309: or r8, qword ptr [rbp - 0x18]
    r8 = v12504;

    // 0x1814ba30d: imul r8, rax
    r8 = v12423;

    // 0x1814ba323: add r8, rdi
    r8 = t34;

    // 0x1814ba35f: mov r8, qword ptr [rbp - 0x88]
    r8 = v9364;

    // 0x1814ba366: sub r8, r9
    r8 = t35;

    // 0x1814ba373: add r8, rdi
    r8 = t36;

    // 0x1814ba376: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9189;

    // 0x1814ba37e: add r9, rsi
    r9 = v12632;

    // 0x1814ba387: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10862;

    // 0x1814ba38b: imul rax, rdx
    rax = v12681;

    // 0x1814ba38f: add rsi, rax
    rsi = v12691;

    // 0x1814ba392: sub r8, rsi
    r8 = t37;

    // 0x1814ba395: mov r14, r8
    r14 = v12703;

    // 0x1814ba398: mov rsi, r8
    rsi = v12703;

    // 0x1814ba39f: mov rcx, r11
    rcx = v12473;

    // 0x1814ba3b5: sub rdi, r14
    rdi = v12738;

    // 0x1814ba3c5: imul r11, r10
    r11 = v12756;

    // 0x1814ba3c9: mov r15, qword ptr [rbp - 0xc8]
    r15 = v10165;

    // 0x1814ba3d0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8719;

    // 0x1814ba3d4: sub r15, rbx
    r15 = v12768;

    // 0x1814ba3d7: imul r15, r10
    r15 = v12772;

    // 0x1814ba3db: mov rdi, r10
    rdi = v12437;

    // 0x1814ba3de: or rdi, r12
    rdi = v12784;

    // 0x1814ba3e1: mov r8, rdx
    r8 = v12689;

    // 0x1814ba3e4: or r8, rcx
    r8 = v12793;

    // 0x1814ba3e7: or r8, rdi
    r8 = v12795;

    // 0x1814ba3ea: mov r12, qword ptr [rbp - 0x18]
    r12 = v12261;

    // 0x1814ba3ee: or r8, r12
    r8 = v12802;

    // 0x1814ba3f1: imul r8, qword ptr [rbp - 0x78]
    r8 = v12336;

    // 0x1814ba404: add rcx, r8
    rcx = t38;

    // 0x1814ba41b: add r8, rbx
    r8 = v12853;

    // 0x1814ba41e: mov r13, qword ptr [rbp - 0x90]
    r13 = v9351;

    // 0x1814ba425: sub r13, r8
    r13 = t39;

    // 0x1814ba432: lea r10, [rbx + r13]
    r10 = t40;

    // 0x1814ba43b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9394;

    // 0x1814ba442: sub rcx, r8
    rcx = t41;

    // 0x1814ba445: sub rcx, r10
    rcx = v12888;

    // 0x1814ba448: add rcx, rbx
    rcx = t42;

    // 0x1814ba44b: mov rdx, rcx
    rdx = v12904;

    // 0x1814ba44e: imul rdx, qword ptr [rbp - 0x20]
    rdx = v12912;

    // 0x1814ba453: sub r13, r10
    r13 = v12870;

    // 0x1814ba456: sub r13, rdx
    r13 = t43;

    // 0x1814ba459: add r13, rbx
    r13 = t44;

    // 0x1814ba45c: mov rbx, r13
    rbx = v12934;

    // 0x1814ba464: sub rcx, rdx
    rcx = t45;

    // 0x1814ba467: sub rcx, rbx
    rcx = v12948;

    // 0x1814ba46a: imul rcx, rdi
    rcx = v12956;

    // 0x1814ba46e: add r10, r8
    r10 = v12860;

    // 0x1814ba471: add r10, rdx
    r10 = t46;

    // 0x1814ba474: sub r13, rbx
    r13 = v12934;

    // 0x1814ba477: add r10, rbx
    r10 = v12976;

    // 0x1814ba47a: sub r13, rcx
    r13 = t47;

    // 0x1814ba47d: add r10, rcx
    r10 = t48;

    // 0x1814ba48a: add rcx, r10
    rcx = t49;

    // 0x1814ba491: mov rdx, r12
    rdx = v12809;

    // 0x1814ba494: add rcx, r13
    rcx = v13018;

    // 0x1814ba4a8: mov r12, qword ptr [rbp - 0x38]
    r12 = v9227;

    // 0x1814ba4b5: sub rcx, r14
    rcx = v13070;

    // 0x1814ba4cb: sub rsi, r14
    rsi = v12713;

    // 0x1814ba4ce: add rax, r14
    rax = v13104;

    // 0x1814ba4d1: sub rsi, r11
    rsi = t50;

    // 0x1814ba4d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v11859;

    // 0x1814ba4df: sub rsi, rdi
    rsi = v13128;

    // 0x1814ba4e2: add rax, rdi
    rax = v13136;

    // 0x1814ba4f6: add r10, rsi
    r10 = v13168;

    // 0x1814ba4f9: mov r14, qword ptr [rbp - 0x120]
    r14 = v10373;

    // 0x1814ba500: mov rcx, r14
    rcx = v13188;

    // 0x1814ba503: mov r13, qword ptr [rbp - 0x40]
    r13 = v8719;

    // 0x1814ba507: sub rcx, r13
    rcx = v13190;

    // 0x1814ba511: add rcx, r15
    rcx = v12780;

    // 0x1814ba514: lea rax, [rcx + r13]
    rax = v13214;

    // 0x1814ba51f: mov r11, rdx
    r11 = v13030;

    // 0x1814ba522: add rcx, rax
    rcx = v13222;

    // 0x1814ba525: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9420;

    // 0x1814ba52c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v10165;

    // 0x1814ba533: sub r8, rdi
    r8 = v13248;

    // 0x1814ba536: mov rsi, r13
    rsi = v13192;

    // 0x1814ba539: mov rdx, qword ptr [rbp - 0x148]
    rdx = v9407;

    // 0x1814ba540: sbb rsi, rdx
    rsi = v13258;

    // 0x1814ba549: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v9321;

    // 0x1814ba555: mov r15, qword ptr [rbp - 0xf8]
    r15 = v11307;

    // 0x1814ba55f: mov r9, r12
    r9 = v13053;

    // 0x1814ba572: mov rax, r8
    rax = v13250;

    // 0x1814ba575: imul rax, r15
    rax = v13328;

    // 0x1814ba579: mov r8, rax
    r8 = v13330;

    // 0x1814ba57c: mov rbx, rax
    rbx = v13330;

    // 0x1814ba57f: mov rax, rdi
    rax = v13246;

    // 0x1814ba582: add r8, rdi
    r8 = v13334;

    // 0x1814ba585: mov rdi, rsi
    rdi = v13324;

    // 0x1814ba58b: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9951;

    // 0x1814ba595: mov r15, r14
    r15 = v13188;

    // 0x1814ba598: sub r15, rax
    r15 = v13367;

    // 0x1814ba59b: mov rax, r13
    rax = v13192;

    // 0x1814ba59e: sbb rax, rdx
    rax = v13377;

    // 0x1814ba5a3: mov r14, rbx
    r14 = v13336;

    // 0x1814ba5af: sbb rax, rsi
    rax = v13379;

    // 0x1814ba5ba: add r8, r15
    r8 = v13340;

    // 0x1814ba5d1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v11990;

    // 0x1814ba5db: sub r14, r15
    r14 = v13396;

    // 0x1814ba5de: sbb rdx, rax
    rdx = v13404;

    // 0x1814ba5e9: mov r15, r9
    r15 = v13472;

    // 0x1814ba5ec: add r14, r8
    r14 = v13436;

    // 0x1814ba5f2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8732;

    // 0x1814ba5f9: mov rax, qword ptr [rbp - 0xd8]
    rax = v12567;

    // 0x1814ba603: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v13525;

    // 0x1814ba60b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v11903;

    // 0x1814ba61b: mov rsi, r11
    rsi = v13236;

    // 0x1814ba61e: or rsi, qword ptr [rbp - 0x10]
    rsi = v11859;

    // 0x1814ba626: add rdi, rax
    rdi = v13547;

    // 0x1814ba629: mov r9, rdi
    r9 = v13576;

    // 0x1814ba62c: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9472;

    // 0x1814ba633: sub rdi, r13
    rdi = v13586;

    // 0x1814ba636: mov r8, qword ptr [rbp - 0x158]
    r8 = v9459;

    // 0x1814ba63d: sbb r8, 0
    r8 = v13596;

    // 0x1814ba647: mov rbx, qword ptr [rbp - 0x80]
    rbx = v12446;

    // 0x1814ba657: mov r12, rbx
    r12 = v13626;

    // 0x1814ba65a: mov rax, qword ptr [rbp - 0x100]
    rax = v11526;

    // 0x1814ba66f: mov rax, qword ptr [rbp - 0x130]
    rax = v8682;

    // 0x1814ba676: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12283;

    // 0x1814ba67d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v12832;

    // 0x1814ba688: mov rbx, qword ptr [rbp - 0x90]
    rbx = v13032;

    // 0x1814ba69a: mov r10, qword ptr [rbp - 0x68]
    r10 = v12548;

    // 0x1814ba6c1: mov r10, rax
    r10 = v13651;

    // 0x1814ba6d4: mov rcx, r8
    rcx = v13598;

    // 0x1814ba6db: mov rdx, rdi
    rdx = v13588;

    // 0x1814ba6e2: add rdx, r13
    rdx = v13192;

    // 0x1814ba6f7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10656;

    // 0x1814ba6fe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11046;

    // 0x1814ba715: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10971;

    // 0x1814ba71d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12171;

    // 0x1814ba727: sub rcx, rax
    rcx = v13869;

    // 0x1814ba72a: mov rsi, rcx
    rsi = v13877;

    // 0x1814ba741: add rdx, rax
    rdx = v13897;

    // 0x1814ba755: add rax, rcx
    rax = v13915;

    // 0x1814ba778: add rax, rcx
    rax = v13952;

    // 0x1814ba77b: imul rax, qword ptr [rbp - 0x20]
    rax = v13954;

    // 0x1814ba794: sub rcx, rdx
    rcx = v13966;

    // 0x1814ba7a4: imul rsi, qword ptr [rbp - 0x58]
    rsi = v13998;

    // 0x1814ba7be: sub rcx, rdi
    rcx = v14010;

    // 0x1814ba7d3: sub rcx, r8
    rcx = v14032;

    // 0x1814ba7ee: add rax, rdx
    rax = v14076;

    // 0x1814ba7f4: add rax, rdi
    rax = v14092;

    // 0x1814ba7f7: add rax, r8
    rax = v14100;

    // 0x1814ba7fa: add rax, r9
    rax = v14108;

    // 0x1814ba80e: mov r12, r10
    r12 = v13760;

    // 0x1814ba818: pop rbp
    rbp = v8692;

    // 0x1803edc25: mov rsp, r12
    rsp = v14142;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13666;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13679;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13180;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13703;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13238;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8088;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13584;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v14186;

    // 0x180185aa0: mov rbx, rcx
    rbx = v14184;

    // 0x180185aad: mov rdx, rcx
    rdx = v14184;

    // 0x180185ab0: imul rdx, rax
    rdx = t51;

    // 0x180185ab4: mov r15, rdx
    r15 = v14336;

    // 0x180185ab7: shr r15, 0x20
    r15 = t52;

    // 0x180185abb: mov rcx, rdx
    rcx = v14336;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t53;

    // 0x180185ac2: shr r15, cl
    r15 = t54;

    // 0x180185ac5: xor r15, rdx
    r15 = t55;

    // 0x180185ac8: imul r15, rax
    r15 = t56;

    // 0x180185acc: xor r15, rbx
    r15 = t57;

    // 0x180185ad9: imul rax, r15
    rax = t58;

    // 0x180185ae4: neg rax
    rax = t59;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t60;

    // 0x180185b00: neg rax
    rax = t61;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t62;

    // 0x180185b1c: neg rax
    rax = t63;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t64;

    // 0x180185b38: neg rax
    rax = t65;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t66;

    // 0x180185b57: xor r8, rbx
    r8 = t67;

    // 0x180185b5a: xor r8, rax
    r8 = t68;

    // 0x180185b67: imul rax, r15
    rax = t69;

    // 0x180185b72: sub r9, rax
    r9 = t70;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t71;
    *(uint8_t*)0x7fff001fee4e = t72;
    *(uint8_t*)0x7fff001fee4d = t73;
    *(uint8_t*)0x7fff001fee4c = t74;
    *(uint8_t*)0x7fff001fee4b = t75;
    *(uint8_t*)0x7fff001fee4a = t76;
    *(uint8_t*)0x7fff001fee49 = t77;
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
    *(uint8_t*)0x7fff001fee7f = t78;
    *(uint8_t*)0x7fff001fee7e = t79;
    *(uint8_t*)0x7fff001fee7d = t80;
    *(uint8_t*)0x7fff001fee7c = t81;
    *(uint8_t*)0x7fff001fee7b = t82;
    *(uint8_t*)0x7fff001fee7a = t83;
    *(uint8_t*)0x7fff001fee79 = t84;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t85;
    *(uint8_t*)0x7fff001fee26 = t86;
    *(uint8_t*)0x7fff001fee25 = t87;
    *(uint8_t*)0x7fff001fee24 = t88;
    *(uint8_t*)0x7fff001fee23 = t89;
    *(uint8_t*)0x7fff001fee22 = t90;
    *(uint8_t*)0x7fff001fee21 = t91;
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
    *(uint8_t*)0x7fff001feebf = t92;
    *(uint8_t*)0x7fff001feebe = t93;
    *(uint8_t*)0x7fff001feebd = t94;
    *(uint8_t*)0x7fff001feebc = t95;
    *(uint8_t*)0x7fff001feebb = t96;
    *(uint8_t*)0x7fff001feeba = t97;
    *(uint8_t*)0x7fff001feeb9 = t98;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t99;
    *(uint8_t*)0x7fff001feec6 = t100;
    *(uint8_t*)0x7fff001feec5 = t101;
    *(uint8_t*)0x7fff001feec4 = t102;
    *(uint8_t*)0x7fff001feec3 = t103;
    *(uint8_t*)0x7fff001feec2 = t104;
    *(uint8_t*)0x7fff001feec1 = t105;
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
    *(uint8_t*)0x7fff001feee7 = t106;
    *(uint8_t*)0x7fff001feee6 = t107;
    *(uint8_t*)0x7fff001feee5 = t108;
    *(uint8_t*)0x7fff001feee4 = t109;
    *(uint8_t*)0x7fff001feee3 = t110;
    *(uint8_t*)0x7fff001feee2 = t111;
    *(uint8_t*)0x7fff001feee1 = t112;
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
    *(uint8_t*)0x7fff001feeff = t113;
    *(uint8_t*)0x7fff001feefe = t114;
    *(uint8_t*)0x7fff001feefd = t115;
    *(uint8_t*)0x7fff001feefc = t116;
    *(uint8_t*)0x7fff001feefb = t117;
    *(uint8_t*)0x7fff001feefa = t118;
    *(uint8_t*)0x7fff001feef9 = t119;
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
    *(uint8_t*)0x7fff001fef0f = t120;
    *(uint8_t*)0x7fff001fef0e = t121;
    *(uint8_t*)0x7fff001fef0d = t122;
    *(uint8_t*)0x7fff001fef0c = t123;
    *(uint8_t*)0x7fff001fef0b = t124;
    *(uint8_t*)0x7fff001fef0a = t125;
    *(uint8_t*)0x7fff001fef09 = t126;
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
    *(uint8_t*)0x7fff001fef37 = t127;
    *(uint8_t*)0x7fff001fef36 = t128;
    *(uint8_t*)0x7fff001fef35 = t129;
    *(uint8_t*)0x7fff001fef34 = t130;
    *(uint8_t*)0x7fff001fef33 = t131;
    *(uint8_t*)0x7fff001fef32 = t132;
    *(uint8_t*)0x7fff001fef31 = t133;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t134;
    *(uint8_t*)0x7fff001fef66 = t135;
    *(uint8_t*)0x7fff001fef65 = t136;
    *(uint8_t*)0x7fff001fef64 = t137;
    *(uint8_t*)0x7fff001fef63 = t138;
    *(uint8_t*)0x7fff001fef62 = t139;
    *(uint8_t*)0x7fff001fef61 = t140;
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
    *(uint8_t*)0x7fff001fef7f = t141;
    *(uint8_t*)0x7fff001fef7e = t142;
    *(uint8_t*)0x7fff001fef7d = t143;
    *(uint8_t*)0x7fff001fef7c = t144;
    *(uint8_t*)0x7fff001fef7b = t145;
    *(uint8_t*)0x7fff001fef7a = t146;
    *(uint8_t*)0x7fff001fef79 = t147;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t148;
    *(uint8_t*)0x7fff001fefbe = t149;
    *(uint8_t*)0x7fff001fefbd = t150;
    *(uint8_t*)0x7fff001fefbc = t151;
    *(uint8_t*)0x7fff001fefbb = t152;
    *(uint8_t*)0x7fff001fefba = t153;
    *(uint8_t*)0x7fff001fefb9 = t154;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180401b99: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816e154e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816e155f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810151e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t148;
    *(uint8_t*)0x7fff001fee36 = t149;
    *(uint8_t*)0x7fff001fee35 = t150;
    *(uint8_t*)0x7fff001fee34 = t151;
    *(uint8_t*)0x7fff001fee33 = t152;
    *(uint8_t*)0x7fff001fee32 = t153;
    *(uint8_t*)0x7fff001fee31 = t154;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181015215: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015237: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x8d2990e56105f58c;

    // 0x181015241: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x181015251: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf79bda282d724632;

    // 0x181015258: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2897;

    // 0x181015266: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf79bda282d724631;

    // 0x181015272: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v2929;

    // 0x181015294: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2832;

    // 0x1810152aa: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2988;

    // 0x1810152c0: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3019;

    // 0x1810152cc: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t155;
    *(uint8_t*)0x7fff001fed3e = t156;
    *(uint8_t*)0x7fff001fed3d = t157;
    *(uint8_t*)0x7fff001fed3c = t158;
    *(uint8_t*)0x7fff001fed3b = t159;
    *(uint8_t*)0x7fff001fed3a = t160;
    *(uint8_t*)0x7fff001fed39 = t161;
    *(uint64_t*)0x7fff001fed38 = v3032;

    // 0x1810152db: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t162;
    *(uint8_t*)0x7fff001fed2e = t163;
    *(uint8_t*)0x7fff001fed2d = t164;
    *(uint8_t*)0x7fff001fed2c = t165;
    *(uint8_t*)0x7fff001fed2b = t166;
    *(uint8_t*)0x7fff001fed2a = t167;
    *(uint8_t*)0x7fff001fed29 = t168;
    *(uint64_t*)0x7fff001fed28 = v3045;

    // 0x1810152ea: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t169;
    *(uint8_t*)0x7fff001fedbe = t170;
    *(uint8_t*)0x7fff001fedbd = t171;
    *(uint8_t*)0x7fff001fedbc = t172;
    *(uint8_t*)0x7fff001fedbb = t173;
    *(uint8_t*)0x7fff001fedba = t174;
    *(uint8_t*)0x7fff001fedb9 = t175;
    *(uint64_t*)0x7fff001fedb8 = v3058;

    // 0x1810152f6: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t176;
    *(uint8_t*)0x7fff001fed26 = t177;
    *(uint8_t*)0x7fff001fed25 = t178;
    *(uint8_t*)0x7fff001fed24 = t179;
    *(uint8_t*)0x7fff001fed23 = t180;
    *(uint8_t*)0x7fff001fed22 = t181;
    *(uint8_t*)0x7fff001fed21 = t182;
    *(uint64_t*)0x7fff001fed20 = v3071;

    // 0x181015305: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t183;
    *(uint8_t*)0x7fff001fed46 = t184;
    *(uint8_t*)0x7fff001fed45 = t185;
    *(uint8_t*)0x7fff001fed44 = t186;
    *(uint8_t*)0x7fff001fed43 = t187;
    *(uint8_t*)0x7fff001fed42 = t188;
    *(uint8_t*)0x7fff001fed41 = t189;
    *(uint64_t*)0x7fff001fed40 = v3084;

    // 0x181015314: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3097;

    // 0x181015320: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t190;
    *(uint8_t*)0x7fff001fee0e = t191;
    *(uint8_t*)0x7fff001fee0d = t192;
    *(uint8_t*)0x7fff001fee0c = t193;
    *(uint8_t*)0x7fff001fee0b = t194;
    *(uint8_t*)0x7fff001fee0a = t195;
    *(uint8_t*)0x7fff001fee09 = t196;
    *(uint64_t*)0x7fff001fee08 = v3110;

    // 0x181015324: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fedc0 = v3097;

    // 0x181015332: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x18101533f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3149;

    // 0x18101534d: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3171;

    // 0x181015354: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18101541a: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3360;

    // 0x181015472: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015492: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3563;

    // 0x1810154f2: mov qword ptr [rdx + rsi], rcx
    *(uint8_t*)0x7fff001fed6f = t197;
    *(uint8_t*)0x7fff001fed6e = t198;
    *(uint8_t*)0x7fff001fed6d = t199;
    *(uint8_t*)0x7fff001fed6c = t200;
    *(uint8_t*)0x7fff001fed6b = t201;
    *(uint8_t*)0x7fff001fed6a = t202;
    *(uint8_t*)0x7fff001fed69 = t203;
    *(uint64_t*)0x7fff001fed68 = v3680;

    // 0x18101552b: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3765;

    // 0x181015534: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x181015550: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3835;

    // 0x181015554: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015585: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3913;

    // 0x1810155ca: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810155d9: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed68 = v3980;

    // 0x181015610: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4118;

    // 0x18101561e: cmp rax, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v4138;

    // 0x1810156a7: mov dword ptr [r8 + rax], ecx
    *(uint32_t*)0x7fff001fed68 = 0x3a;

    // 0x1810156bf: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810156f4: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18101570d: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015787: mov qword ptr [rcx + rax], r9
    *(uint64_t*)0x7fff001fed68 = v4605;

    // 0x18101579c: cmp rax, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v4634;

    // 0x1810157e7: cmp rax, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015893: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4347;

    // 0x1810158a8: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810158bf: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810158fc: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5096;

    // 0x181015912: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x173ceb4b;

    // 0x181015915: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v5089;

    // 0x181015960: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5192;

    // 0x18101598c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe7f13c00;

    // 0x181015a4b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5426;

    // 0x181015aa5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xecc55e3a30642b22;

    // 0x181015ab2: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5624;

    // 0x181015ae6: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5697;

    // 0x181015afd: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
    *(uint64_t*)0x7fff001fee20 = v5726;

    // 0x181015b36: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5775;

    // 0x181015b58: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5822;

    // 0x181015b74: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed83 = 0x80;
    *(uint8_t*)0x7fff001fed82 = 0x2e;
    *(uint8_t*)0x7fff001fed81 = 0x9e;
    *(uint64_t*)0x7fff001fed80 = v5857;

    // 0x181015be4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5986;

    // 0x181015ca1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6202;

    // 0x181015ca9: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v6217;

    // 0x181015cbd: mov dword ptr [rbp - 0xcc], eax
    *(uint32_t*)0x7fff001fed64 = 0xe8c2e5c6;

    // 0x181015cca: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6258;

    // 0x181015d20: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6a1c298638c1df5a;

    // 0x181015d30: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6378;

    // 0x181015d64: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v6451;

    // 0x181015d8a: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6497;

    // 0x181015e06: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6636;

    // 0x181015e2a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7841811e87ac79b4;

    // 0x181015e85: cmp r12, rax
    *(bytes<0>*)<sym> = 0x28c03555c36dab6;

    // 0x181015ec0: mov qword ptr [rdx + rcx], r10
    *(uint64_t*)0x7fff001fed68 = v5884;

    // 0x181015ed5: mov word ptr [rcx + rsi], dx
    *(uint16_t*)0x7fff001fedc0 = 0xe5c6;

    // 0x181015eed: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa64a3fa71624add2;

    // 0x181015f2a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6946;

    // 0x181015f46: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6986;

    // 0x181015f5e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7019;

    // 0x181015f96: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v7090;

    // 0x181015faa: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v7108;

    // 0x181015fc5: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v7155;

    // 0x1810160ae: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7425;

    // 0x1810160fb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x71b208b80ebbf687;

    // 0x181016171: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7643;

    // 0x181016178: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7662;

    // 0x18101618c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v7681;

    // 0x1810161db: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v7802;

    // 0x18101622a: mov qword ptr [r11], r14
    *(uint64_t*)0x7fff001fee40 = v7810;

    // 0x18101622d: mov qword ptr [r11 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t211;
    *(uint8_t*)0x7fff001feebe = t212;
    *(uint8_t*)0x7fff001feebd = t213;
    *(uint8_t*)0x7fff001feebc = t214;
    *(uint8_t*)0x7fff001feebb = t215;
    *(uint8_t*)0x7fff001feeba = t216;
    *(uint8_t*)0x7fff001feeb9 = t217;
    *(uint64_t*)0x7fff001feeb8 = v7893;

    // 0x18101626a: mov qword ptr [r11 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t218;
    *(uint8_t*)0x7fff001feee6 = t219;
    *(uint8_t*)0x7fff001feee5 = t220;
    *(uint8_t*)0x7fff001feee4 = t221;
    *(uint8_t*)0x7fff001feee3 = t222;
    *(uint8_t*)0x7fff001feee2 = t223;
    *(uint8_t*)0x7fff001feee1 = t224;
    *(uint64_t*)0x7fff001feee0 = v7968;

    // 0x18101627a: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v7869;

    // 0x1810162a8: mov qword ptr [r11 + 0xb8], rax
    *(uint64_t*)0x7fff001feef8 = v8057;

    // 0x1810162cb: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t225;
    *(uint8_t*)0x7fff001fef0e = t226;
    *(uint8_t*)0x7fff001fef0d = t227;
    *(uint8_t*)0x7fff001fef0c = t228;
    *(uint8_t*)0x7fff001fef0b = t229;
    *(uint8_t*)0x7fff001fef0a = t230;
    *(uint8_t*)0x7fff001fef09 = t231;
    *(uint64_t*)0x7fff001fef08 = v8088;

    // 0x18101631b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v8175;

    // 0x181016350: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8221;

    // 0x18101643d: mov qword ptr [r11 + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v8519;

    // 0x181016457: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8556;

    // 0x181016477: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8591;

    // 0x1814b9696: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v8692;

    // 0x1814b96a9: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8719;

    // 0x1814b96d6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x34dbb652430c4ceb;

    // 0x1814b96dc: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8762;

    // 0x1814b96ef: cmp r15, rax
    *(bytes<0>*)<sym> = 0x34dbb652430c4cec;

    // 0x1814b96ff: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8796;

    // 0x1814b97cf: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v8923;

    // 0x1814b97f5: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8732;

    // 0x1814b982b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x94fcdbcb594ac404;

    // 0x1814b983b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9189;

    // 0x1814b987f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v9253;

    // 0x1814b9899: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x173315aa1820f11d;

    // 0x1814b989f: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1814b98b1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x173315aa1820f11e;

    // 0x1814b98c4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x92;
    *(uint8_t*)0x7fff001fed66 = 0x8f;
    *(uint8_t*)0x7fff001fed65 = 0x2;
    *(uint8_t*)0x7fff001fed64 = 0xd1;
    *(uint8_t*)0x7fff001fed63 = 0xcd;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xa7;
    *(uint64_t*)0x7fff001fed60 = v9325;

    // 0x1814b98d0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t239;
    *(uint8_t*)0x7fff001fedbe = t240;
    *(uint8_t*)0x7fff001fedbd = t241;
    *(uint8_t*)0x7fff001fedbc = t242;
    *(uint8_t*)0x7fff001fedbb = t243;
    *(uint8_t*)0x7fff001fedba = t244;
    *(uint8_t*)0x7fff001fedb9 = t245;
    *(uint64_t*)0x7fff001fedb8 = v9338;

    // 0x1814b98d9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t246;
    *(uint8_t*)0x7fff001feda6 = t247;
    *(uint8_t*)0x7fff001feda5 = t248;
    *(uint8_t*)0x7fff001feda4 = t249;
    *(uint8_t*)0x7fff001feda3 = t250;
    *(uint8_t*)0x7fff001feda2 = t251;
    *(uint8_t*)0x7fff001feda1 = t252;
    *(uint64_t*)0x7fff001feda0 = v9351;

    // 0x1814b98e8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t253;
    *(uint8_t*)0x7fff001fedae = t254;
    *(uint8_t*)0x7fff001fedad = t255;
    *(uint8_t*)0x7fff001fedac = t256;
    *(uint8_t*)0x7fff001fedab = t257;
    *(uint8_t*)0x7fff001fedaa = t258;
    *(uint8_t*)0x7fff001feda9 = t259;
    *(uint64_t*)0x7fff001feda8 = v9364;

    // 0x1814b9907: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v9381;

    // 0x1814b9913: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t260;
    *(uint8_t*)0x7fff001fecfe = t261;
    *(uint8_t*)0x7fff001fecfd = t262;
    *(uint8_t*)0x7fff001fecfc = t263;
    *(uint8_t*)0x7fff001fecfb = t264;
    *(uint8_t*)0x7fff001fecfa = t265;
    *(uint8_t*)0x7fff001fecf9 = t266;
    *(uint64_t*)0x7fff001fecf8 = v9394;

    // 0x1814b9922: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9407;

    // 0x1814b9931: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9420;

    // 0x1814b9940: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9433;

    // 0x1814b994c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9446;

    // 0x1814b9958: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9459;

    // 0x1814b9967: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9472;

    // 0x1814b9978: mov qword ptr [r10 + rdi], r14
    *(uint64_t*)0x7fff001fecc0 = v8732;

    // 0x1814b99b4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t267;
    *(uint8_t*)0x7fff001fedb6 = t268;
    *(uint8_t*)0x7fff001fedb5 = t269;
    *(uint8_t*)0x7fff001fedb4 = t270;
    *(uint8_t*)0x7fff001fedb3 = t271;
    *(uint8_t*)0x7fff001fedb2 = t272;
    *(uint8_t*)0x7fff001fedb1 = t273;
    *(uint64_t*)0x7fff001fedb0 = v9377;

    // 0x1814b99d9: mov qword ptr [rax + rbx], rdi
    *(uint8_t*)0x7fff001fecc7 = t274;
    *(uint8_t*)0x7fff001fecc6 = t275;
    *(uint8_t*)0x7fff001fecc5 = t276;
    *(uint8_t*)0x7fff001fecc4 = t277;
    *(uint8_t*)0x7fff001fecc3 = t278;
    *(uint8_t*)0x7fff001fecc2 = t279;
    *(uint8_t*)0x7fff001fecc1 = t280;
    *(uint64_t*)0x7fff001fecc0 = v9600;

    // 0x1814b9a11: mov dword ptr [rdi + rax], r15d
    *(uint32_t*)0x7fff001fecc0 = 0x400;

    // 0x1814b9a49: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1814b9a70: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9272;

    // 0x1814b9ad5: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xf57ced9de1a4b4f3;

    // 0x1814b9adb: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1814b9aed: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0xa3;
    *(uint8_t*)0x7fff001fedfe = 0xa6;
    *(uint8_t*)0x7fff001fedfd = 0x37;
    *(uint8_t*)0x7fff001fedfc = 0x31;
    *(uint8_t*)0x7fff001fedfb = 0x95;
    *(uint8_t*)0x7fff001fedfa = 0x5a;
    *(uint8_t*)0x7fff001fedf9 = 0xc1;
    *(uint64_t*)0x7fff001fedf8 = v9227;

    // 0x1814b9af1: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xf57ced9de1a4b4f4;

    // 0x1814b9b2e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10032;

    // 0x1814b9b4a: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814b9b64: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814b9b8c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10165;

    // 0x1814b9ba4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9321;

    // 0x1814b9bb9: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v8682;

    // 0x1814b9be2: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1814b9bf8: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814b9c15: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10373;

    // 0x1814b9c40: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9951;

    // 0x1814b9cb8: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10561;

    // 0x1814b9cfc: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0xa2;
    *(uint8_t*)0x7fff001fed0e = 0x18;
    *(uint8_t*)0x7fff001fed0d = 0xdf;
    *(uint8_t*)0x7fff001fed0c = 0x1c;
    *(uint8_t*)0x7fff001fed0b = 0x32;
    *(uint8_t*)0x7fff001fed0a = 0x3c;
    *(uint8_t*)0x7fff001fed09 = 0x9c;
    *(uint64_t*)0x7fff001fed08 = v10656;

    // 0x1814b9db4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10862;

    // 0x1814b9dff: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x188c15f4e44f4159;

    // 0x1814b9e13: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10971;

    // 0x1814b9e49: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x2d;
    *(uint8_t*)0x7fff001fed1e = 0x52;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0x82;
    *(uint8_t*)0x7fff001fed1b = 0xf9;
    *(uint8_t*)0x7fff001fed1a = 0x84;
    *(uint8_t*)0x7fff001fed19 = 0x8c;
    *(uint64_t*)0x7fff001fed18 = v11046;

    // 0x1814b9ef7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11256;

    // 0x1814b9f11: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x63;
    *(uint8_t*)0x7fff001fed26 = 0xa;
    *(uint8_t*)0x7fff001fed25 = 0x1d;
    *(uint8_t*)0x7fff001fed24 = 0x4d;
    *(uint8_t*)0x7fff001fed23 = 0xab;
    *(uint8_t*)0x7fff001fed22 = 0x62;
    *(uint8_t*)0x7fff001fed21 = 0x90;
    *(uint64_t*)0x7fff001fed20 = v11289;

    // 0x1814b9f1e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11307;

    // 0x1814b9f6e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x9c;
    *(uint8_t*)0x7fff001fed2e = 0xdf;
    *(uint8_t*)0x7fff001fed2d = 0x1e;
    *(uint8_t*)0x7fff001fed2c = 0xc5;
    *(uint8_t*)0x7fff001fed2b = 0xc6;
    *(uint8_t*)0x7fff001fed2a = 0x4a;
    *(uint8_t*)0x7fff001fed29 = 0xf;
    *(uint64_t*)0x7fff001fed28 = v11390;

    // 0x1814b9f7c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1814b9fb5: movdqu xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x10;

    // 0x1814b9fdc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x5c;
    *(uint8_t*)0x7fff001fed36 = 0xea;
    *(uint8_t*)0x7fff001fed35 = 0x8e;
    *(uint8_t*)0x7fff001fed34 = 0x5f;
    *(uint8_t*)0x7fff001fed33 = 0xea;
    *(uint8_t*)0x7fff001fed32 = 0xc8;
    *(uint8_t*)0x7fff001fed31 = 0x8c;
    *(uint64_t*)0x7fff001fed30 = v11526;

    // 0x1814b9fe6: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1814ba01b: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v11096;

    // 0x1814ba025: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v11269;

    // 0x1814ba0c1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11806;

    // 0x1814ba0ed: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11859;

    // 0x1814ba102: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5762bc1b00a7a4b4;

    // 0x1814ba109: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814ba163: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xebe956d0b2ef0755;

    // 0x1814ba16a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11990;

    // 0x1814ba17e: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11903;

    // 0x1814ba1bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x16a426004867a2bb;

    // 0x1814ba1c5: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1814ba1fa: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x95;
    *(uint8_t*)0x7fff001fed46 = 0x7f;
    *(uint8_t*)0x7fff001fed45 = 0x86;
    *(uint8_t*)0x7fff001fed44 = 0x8a;
    *(uint8_t*)0x7fff001fed43 = 0xe9;
    *(uint8_t*)0x7fff001fed42 = 0x73;
    *(uint8_t*)0x7fff001fed41 = 0x6d;
    *(uint64_t*)0x7fff001fed40 = v12171;

    // 0x1814ba23d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12261;

    // 0x1814ba248: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x26;
    *(uint8_t*)0x7fff001fee0e = 0x75;
    *(uint8_t*)0x7fff001fee0d = 0xc7;
    *(uint8_t*)0x7fff001fee0c = 0xb1;
    *(uint8_t*)0x7fff001fee0b = 0x27;
    *(uint8_t*)0x7fff001fee0a = 0x5f;
    *(uint8_t*)0x7fff001fee09 = 0xc8;
    *(uint64_t*)0x7fff001fee08 = v12283;

    // 0x1814ba25d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xad;
    *(uint8_t*)0x7fff001fedc6 = 0xf3;
    *(uint8_t*)0x7fff001fedc5 = 0x1f;
    *(uint8_t*)0x7fff001fedc4 = 0x4d;
    *(uint8_t*)0x7fff001fedc3 = 0x45;
    *(uint8_t*)0x7fff001fedc2 = 0x5d;
    *(uint8_t*)0x7fff001fedc1 = 0x9c;
    *(uint64_t*)0x7fff001fedc0 = v12306;

    // 0x1814ba275: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t281;
    *(uint8_t*)0x7fff001fedbe = t282;
    *(uint8_t*)0x7fff001fedbd = t283;
    *(uint8_t*)0x7fff001fedbc = t284;
    *(uint8_t*)0x7fff001fedbb = t285;
    *(uint8_t*)0x7fff001fedba = t286;
    *(uint8_t*)0x7fff001fedb9 = t287;
    *(uint64_t*)0x7fff001fedb8 = v12336;

    // 0x1814ba2e0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12446;

    // 0x1814ba2f8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12482;

    // 0x1814ba326: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t288;
    *(uint8_t*)0x7fff001fedce = t289;
    *(uint8_t*)0x7fff001fedcd = t290;
    *(uint8_t*)0x7fff001fedcc = t291;
    *(uint8_t*)0x7fff001fedcb = t292;
    *(uint8_t*)0x7fff001fedca = t293;
    *(uint8_t*)0x7fff001fedc9 = t294;
    *(uint64_t*)0x7fff001fedc8 = v12548;

    // 0x1814ba32c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x17;
    *(uint64_t*)0x7fff001fed58 = v12567;

    // 0x1814ba407: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t295;
    *(uint8_t*)0x7fff001fedae = t296;
    *(uint8_t*)0x7fff001fedad = t297;
    *(uint8_t*)0x7fff001fedac = t298;
    *(uint8_t*)0x7fff001fedab = t299;
    *(uint8_t*)0x7fff001fedaa = t300;
    *(uint8_t*)0x7fff001feda9 = t301;
    *(uint64_t*)0x7fff001feda8 = v12832;

    // 0x1814ba497: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t302;
    *(uint8_t*)0x7fff001feda6 = t303;
    *(uint8_t*)0x7fff001feda5 = t304;
    *(uint8_t*)0x7fff001feda4 = t305;
    *(uint8_t*)0x7fff001feda3 = t306;
    *(uint8_t*)0x7fff001feda2 = t307;
    *(uint8_t*)0x7fff001feda1 = t308;
    *(uint64_t*)0x7fff001feda0 = v13032;

    // 0x1814ba67a: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0x26;
    *(uint8_t*)0x7fff001fee46 = 0x75;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0xb1;
    *(uint8_t*)0x7fff001fee43 = 0x27;
    *(uint8_t*)0x7fff001fee42 = 0x5f;
    *(uint8_t*)0x7fff001fee41 = 0xc8;
    *(uint64_t*)0x7fff001fee40 = v13653;

    // 0x1814ba684: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t309;
    *(uint8_t*)0x7fff001fee7e = t310;
    *(uint8_t*)0x7fff001fee7d = t311;
    *(uint8_t*)0x7fff001fee7c = t312;
    *(uint8_t*)0x7fff001fee7b = t313;
    *(uint8_t*)0x7fff001fee7a = t314;
    *(uint8_t*)0x7fff001fee79 = t315;
    *(uint64_t*)0x7fff001fee78 = v13666;

    // 0x1814ba68f: mov qword ptr [rax + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t316;
    *(uint8_t*)0x7fff001feebe = t317;
    *(uint8_t*)0x7fff001feebd = t318;
    *(uint8_t*)0x7fff001feebc = t319;
    *(uint8_t*)0x7fff001feebb = t320;
    *(uint8_t*)0x7fff001feeba = t321;
    *(uint8_t*)0x7fff001feeb9 = t322;
    *(uint64_t*)0x7fff001feeb8 = v13679;

    // 0x1814ba693: mov qword ptr [rax + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v13180;

    // 0x1814ba69e: mov qword ptr [rax + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t323;
    *(uint8_t*)0x7fff001feee6 = t324;
    *(uint8_t*)0x7fff001feee5 = t325;
    *(uint8_t*)0x7fff001feee4 = t326;
    *(uint8_t*)0x7fff001feee3 = t327;
    *(uint8_t*)0x7fff001feee2 = t328;
    *(uint8_t*)0x7fff001feee1 = t329;
    *(uint64_t*)0x7fff001feee0 = v13703;

    // 0x1814ba6a5: mov qword ptr [rax + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v13238;

    // 0x1814ba6ac: mov qword ptr [rax + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v13513;

    // 0x1814ba6b3: mov qword ptr [rax + 0x140], r14
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v13505;

    // 0x1814ba6ba: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13584;

    // 0x1814ba6e9: mov qword ptr [r10 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v13809;

    // 0x1814ba6f0: mov qword ptr [r10 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v13801;

    // 0x1814ba758: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13927;

    // 0x1803edc28: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x1803edc2d;

    // 0x1803edc35: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x1803edc3a;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t330;
    *(uint8_t*)0x7fff001feff6 = t331;
    *(uint8_t*)0x7fff001feff5 = t332;
    *(uint8_t*)0x7fff001feff4 = t333;
    *(uint8_t*)0x7fff001feff3 = t334;
    *(uint8_t*)0x7fff001feff2 = t335;
    *(uint8_t*)0x7fff001feff1 = t336;
    *(uint64_t*)0x7fff001feff0 = v14192;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v14196;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v14206;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t337;
    *(uint8_t*)0x7fff001fefde = t338;
    *(uint8_t*)0x7fff001fefdd = t339;
    *(uint8_t*)0x7fff001fefdc = t340;
    *(uint8_t*)0x7fff001fefdb = t341;
    *(uint8_t*)0x7fff001fefda = t342;
    *(uint8_t*)0x7fff001fefd9 = t343;
    *(uint64_t*)0x7fff001fefd8 = v14212;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t344;
    *(uint8_t*)0x7fff001fefd6 = t345;
    *(uint8_t*)0x7fff001fefd5 = t346;
    *(uint8_t*)0x7fff001fefd4 = t347;
    *(uint8_t*)0x7fff001fefd3 = t348;
    *(uint8_t*)0x7fff001fefd2 = t349;
    *(uint8_t*)0x7fff001fefd1 = t350;
    *(uint64_t*)0x7fff001fefd0 = v14170;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t351;
    *(uint8_t*)0x7fff001fefce = t352;
    *(uint8_t*)0x7fff001fefcd = t353;
    *(uint8_t*)0x7fff001fefcc = t354;
    *(uint8_t*)0x7fff001fefcb = t355;
    *(uint8_t*)0x7fff001fefca = t356;
    *(uint8_t*)0x7fff001fefc9 = t357;
    *(uint64_t*)0x7fff001fefc8 = v14204;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;
```
