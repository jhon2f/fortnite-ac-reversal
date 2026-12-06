# Devirtualized pseudocode — chain bdll_1803f61ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f61ea` |
| seed | `0x64f7df87a3b6d4b4` |
| insns_emulated | `808` |
| expected_insns | `714` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 716 |
| raw mem_writes | 983 |
| stmts after lifting | 1699 |
| constant-only writes before fold | 968 |
| constant-only writes after fold  | 968 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 482 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x238ff67e4a219010
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2907 ^ v2905)
    t2 = (v2909 * v2905)
    t3 = (v2920 >> 0x3c)
    t4 = (v2929 >> 0x20)
    t5 = (v2931 >> (zext<64>(extract<7:0>(v2922)) & 0x3f))
    t6 = (v2938 ^ v2916)
    t7 = (v2954 ^ v2952)
    t8 = (v2956 * v2952)
    t9 = (v2967 >> 0x3c)
   t10 = (v2976 >> 0x20)
   t11 = (v2978 >> (zext<64>(extract<7:0>(v2969)) & 0x3f))
   t12 = (v2945 * v2905)
   t13 = (v2985 ^ v2963)
   t14 = (v2996 * v2952)
   t15 = (v3003 ^ v2992)
   t16 = (v3016 ^ v3014)
   t17 = (v3020 * v3014)
   t18 = (v3031 >> 0x3c)
   t19 = (v3040 >> 0x20)
   t20 = (v3042 >> (zext<64>(extract<7:0>(v3033)) & 0x3f))
   t21 = (v3056 ^ v3007)
   t22 = (v3049 ^ v3027)
   t23 = (v3065 * v3014)
   t24 = (v3091 ^ v2992)
   t25 = (v3102 ^ v3095)
   t26 = (v3104 | v3058)
   t27 = concat(0x0, ((v3123 == 1) ? 0x1 : 0x0))
   t28 = (v3129 ^ v3127)
   t29 = (v3142 * v3127)
   t30 = (v3153 >> 0x3c)
   t31 = (v3162 >> 0x20)
   t32 = (v3164 >> (zext<64>(extract<7:0>(v3155)) & 0x3f))
   t33 = (v3171 ^ v3149)
   t34 = (v3178 * v3127)
   t35 = (v3185 ^ v2992)
   t36 = concat(0x0, ((v3204 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3210)
   t38 = (v3239 ^ v3237)
   t39 = (v3241 * v3237)
   t40 = (v3252 >> 0x3c)
   t41 = (v3261 >> 0x20)
   t42 = (v3263 >> (zext<64>(extract<7:0>(v3254)) & 0x3f))
   t43 = (v3270 ^ v3248)
   t44 = (v3287 * v3237)
   t45 = (v3294 ^ v2992)
   t46 = (v3298 - v3320)
   t47 = (v3338 + v3357)
   t48 = (v3359 * v3218)
   t49 = (v3357 - v3378)
   t50 = (v3401 + v3393)
   t51 = (v3540 + v3300)
   t52 = (v3542 * v3218)
   t53 = (v3722 - v3550)
   t54 = (v3732 + v3550)
   t55 = (v4029 - v4021)
   t56 = (v4039 + v4031)
   t57 = (v4551 - v4543)
   t58 = (v4601 + v4553)
   t59 = (v4775 - v4773)
   t60 = (v4955 - v4543)
   t61 = (v4970 - v4798)
   t62 = (v4986 + v4978)
   t63 = (v4773 + v3433)
   t64 = (v4996 + v4798)
   t65 = (v5012 + v5004)
   t66 = -(v5058)
   t67 = (v5075 + v5058)
   t68 = (v5111 & v5113)
   t69 = (v5115 + v5115)
   t70 = (v5130 + v5113)
   t71 = (v5132 - v5122)
   t72 = (v5134 & v5144)
   t73 = (v5153 >> 0x24)
   t74 = (v5162 >> 0x23)
   t75 = zext<?>(v5171)
   t76 = zext<?>(v5187)
   t77 = (v5136 & v5144)
   t78 = zext<?>(v5211)
   t79 = zext<?>(v5220)
   t80 = (v5221 << 0x24)
   t81 = (v5196 - v5236)
   t82 = (v5238 + v5229)
   t83 = (v5254 + v5236)
   t84 = concat(extract<63:8>(v4543), 0x0)
   t85 = (v5290 ^ v5113)
   t86 = (v5113 - v5406)
   t87 = (v5425 - v2805)
   t88 = (v5435 + v5427)
   t89 = (v5437 * v5445)
   t90 = (v5451 - v5447)
   t91 = (v5461 + v5453)
   t92 = (v5471 * v5406)
   t93 = (v5421 + v5406)
   t94 = (v5406 - v5496)
   t95 = (v5496 + v5508)
   t96 = (v5473 - v5512)
   t97 = (v5549 * v5445)
   t98 = (v5555 + v5551)
   t99 = (v5551 - v5565)
  t100 = (v5588 + v5580)
  t101 = (v5611 - v5609)
  t102 = (v5625 + v3338)
  t103 = (v5635 - v5609)
  t104 = (v5645 + v5609)
  t105 = (v5627 - v5621)
  t106 = (v5637 - v5621)
  t107 = (v5647 + v5621)
  t108 = (v5703 + v5701)
  t109 = (v5705 + v5713)
  t110 = -(v5512)
  t111 = -(v5748)
  t112 = (v5792 + v5776)
  t113 = (v5825 + v5817)
  t114 = (v5847 + v5839)
  t115 = (v6077 + v5447)
  t116 = (v6054 - v6085)
  t117 = (v6101 + v6093)
  t118 = (v5447 + v6065)
  t119 = (v6131 + v6123)
  t120 = (v6189 * v3218)
  t121 = (v5839 - v5859)
  t122 = (v6203 + v6195)
  t123 = (v6191 + v6061)
  t124 = (v6217 + v5565)
  t125 = (v6241 + v5859)
  t126 = (v6265 + v6257)
  t127 = (v6267 + v5039)
  t128 = (v6431 * v6429)
  t129 = (v6437 >> 0x20)
  t130 = (v6446 >> 0x3c)
  t131 = (v6439 >> (zext<64>(extract<7:0>(v6448)) & 0x3f))
  t132 = (v6455 ^ v6433)
  t133 = (v6462 * v6429)
  t134 = (v6469 ^ v6317)
  t135 = (v6480 * v6473)
  t136 = (v6486 ^ v6482)
  t137 = (v6495 * v6473)
  t138 = (v6501 ^ v6497)
  t139 = (v6510 * v6473)
  t140 = (v6516 ^ v6512)
  t141 = (v6535 * v6427)
  t142 = extract<127:64>((zext<?>(v6535) * zext<?>(v6427)))
  t143 = extract<63:0>(bvudiv(concat(v6538, v6537), zext<?>(v6425)))
  t144 = extract<63:0>(bvurem(concat(v6538, v6537), zext<?>(v6425)))
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2048)
  t167 = extract<55:48>(v2048)
  t168 = extract<47:40>(v2048)
  t169 = extract<39:32>(v2048)
  t170 = extract<31:24>(v2048)
  t171 = extract<23:16>(v2048)
  t172 = extract<15:8>(v2048)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2247)
  t202 = extract<55:48>(v2247)
  t203 = extract<47:40>(v2247)
  t204 = extract<39:32>(v2247)
  t205 = extract<31:24>(v2247)
  t206 = extract<23:16>(v2247)
  t207 = extract<15:8>(v2247)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v3018)
  t230 = extract<55:48>(v3018)
  t231 = extract<47:40>(v3018)
  t232 = extract<39:32>(v3018)
  t233 = extract<31:24>(v3018)
  t234 = extract<23:16>(v3018)
  t235 = extract<15:8>(v3018)
  t236 = (v3189 - v3196)
  t237 = (extract<31:0>(v3208) & extract<31:0>(v3125))
  t238 = extract<63:56>(v3300)
  t239 = extract<55:48>(v3300)
  t240 = extract<47:40>(v3300)
  t241 = extract<39:32>(v3300)
  t242 = extract<31:24>(v3300)
  t243 = extract<23:16>(v3300)
  t244 = extract<15:8>(v3300)
  t245 = extract<63:56>(v3338)
  t246 = extract<55:48>(v3338)
  t247 = extract<47:40>(v3338)
  t248 = extract<39:32>(v3338)
  t249 = extract<31:24>(v3338)
  t250 = extract<23:16>(v3338)
  t251 = extract<15:8>(v3338)
  t252 = extract<63:56>(v3218)
  t253 = extract<55:48>(v3218)
  t254 = extract<47:40>(v3218)
  t255 = extract<39:32>(v3218)
  t256 = extract<31:24>(v3210)
  t257 = extract<23:16>(v3210)
  t258 = extract<15:8>(v3210)
  t259 = extract<63:56>(v3378)
  t260 = extract<55:48>(v3378)
  t261 = extract<47:40>(v3378)
  t262 = extract<39:32>(v3378)
  t263 = extract<31:24>(v3378)
  t264 = extract<23:16>(v3378)
  t265 = extract<15:8>(v3378)
  t266 = extract<63:56>(v3403)
  t267 = extract<55:48>(v3403)
  t268 = extract<47:40>(v3403)
  t269 = extract<39:32>(v3403)
  t270 = extract<31:24>(v3403)
  t271 = extract<23:16>(v3403)
  t272 = extract<15:8>(v3403)
  t273 = extract<63:56>(v3393)
  t274 = extract<55:48>(v3393)
  t275 = extract<47:40>(v3393)
  t276 = extract<39:32>(v3393)
  t277 = extract<31:24>(v3393)
  t278 = extract<23:16>(v3393)
  t279 = extract<15:8>(v3393)
  t280 = extract<63:56>(v3446)
  t281 = extract<55:48>(v3446)
  t282 = extract<47:40>(v3446)
  t283 = extract<39:32>(v3446)
  t284 = extract<31:24>(v3446)
  t285 = extract<23:16>(v3446)
  t286 = extract<15:8>(v3446)
  t287 = extract<63:56>(v3459)
  t288 = extract<55:48>(v3459)
  t289 = extract<47:40>(v3459)
  t290 = extract<39:32>(v3459)
  t291 = extract<31:24>(v3459)
  t292 = extract<23:16>(v3459)
  t293 = extract<15:8>(v3459)
  t294 = extract<63:56>(v3472)
  t295 = extract<55:48>(v3472)
  t296 = extract<47:40>(v3472)
  t297 = extract<39:32>(v3472)
  t298 = extract<31:24>(v3472)
  t299 = extract<23:16>(v3472)
  t300 = extract<15:8>(v3472)
  t301 = extract<63:56>(v3485)
  t302 = extract<55:48>(v3485)
  t303 = extract<47:40>(v3485)
  t304 = extract<39:32>(v3485)
  t305 = extract<31:24>(v3485)
  t306 = extract<23:16>(v3485)
  t307 = extract<15:8>(v3485)
  t308 = extract<63:56>(v3517)
  t309 = extract<55:48>(v3517)
  t310 = extract<47:40>(v3517)
  t311 = extract<39:32>(v3517)
  t312 = extract<31:24>(v3517)
  t313 = extract<23:16>(v3517)
  t314 = extract<15:8>(v3517)
  t315 = extract<63:56>(v5039)
  t316 = extract<55:48>(v5039)
  t317 = extract<47:40>(v5039)
  t318 = extract<39:32>(v5039)
  t319 = extract<31:24>(v5039)
  t320 = extract<23:16>(v5039)
  t321 = extract<15:8>(v5039)
  t322 = extract<63:56>(v5079)
  t323 = extract<55:48>(v5079)
  t324 = extract<47:40>(v5079)
  t325 = extract<39:32>(v5079)
  t326 = extract<31:24>(v5079)
  t327 = extract<23:16>(v5079)
  t328 = extract<15:8>(v5079)
  t329 = (extract<31:0>(v5164) & 0x41a50f5)
  t330 = (v5146 - v5130)
  t331 = (extract<31:0>(v5155) + zext<?>(v5181))
  t332 = (v5146 - v5196)
  t333 = (v5187 - (v5171 + zext<?>(v5205)))
  t334 = (v5211 + 0x20d287a)
  t335 = extract<63:56>(v5258)
  t336 = extract<55:48>(v5258)
  t337 = extract<47:40>(v5258)
  t338 = extract<39:32>(v5258)
  t339 = extract<31:24>(v5258)
  t340 = extract<23:16>(v5258)
  t341 = extract<15:8>(v5258)
  t342 = extract<63:56>(v5477)
  t343 = extract<55:48>(v5477)
  t344 = extract<47:40>(v5477)
  t345 = extract<39:32>(v5477)
  t346 = extract<31:24>(v5477)
  t347 = extract<23:16>(v5477)
  t348 = extract<15:8>(v5477)
  t349 = extract<63:56>(v5565)
  t350 = extract<55:48>(v5565)
  t351 = extract<47:40>(v5565)
  t352 = extract<39:32>(v5565)
  t353 = extract<31:24>(v5565)
  t354 = extract<23:16>(v5565)
  t355 = extract<15:8>(v5565)
  t356 = extract<63:56>(v5717)
  t357 = extract<55:48>(v5717)
  t358 = extract<47:40>(v5717)
  t359 = extract<39:32>(v5717)
  t360 = extract<31:24>(v5717)
  t361 = extract<23:16>(v5717)
  t362 = extract<15:8>(v5717)
  t363 = extract<63:56>(v5796)
  t364 = extract<55:48>(v5796)
  t365 = extract<47:40>(v5796)
  t366 = extract<39:32>(v5796)
  t367 = extract<31:24>(v5796)
  t368 = extract<23:16>(v5796)
  t369 = extract<15:8>(v5796)
  t370 = extract<63:56>(v5904)
  t371 = extract<55:48>(v5904)
  t372 = extract<47:40>(v5904)
  t373 = extract<39:32>(v5904)
  t374 = extract<31:24>(v5904)
  t375 = extract<23:16>(v5904)
  t376 = extract<15:8>(v5904)
  t377 = extract<63:56>(v5919)
  t378 = extract<55:48>(v5919)
  t379 = extract<47:40>(v5919)
  t380 = extract<39:32>(v5919)
  t381 = extract<31:24>(v5919)
  t382 = extract<23:16>(v5919)
  t383 = extract<15:8>(v5919)
  t384 = extract<63:56>(v6141)
  t385 = extract<55:48>(v6141)
  t386 = extract<47:40>(v6141)
  t387 = extract<39:32>(v6141)
  t388 = extract<31:24>(v6141)
  t389 = extract<23:16>(v6141)
  t390 = extract<15:8>(v6141)
  t391 = extract<63:56>(v6353)
  t392 = extract<55:48>(v6353)
  t393 = extract<47:40>(v6353)
  t394 = extract<39:32>(v6353)
  t395 = extract<31:24>(v6353)
  t396 = extract<23:16>(v6353)
  t397 = extract<15:8>(v6353)
  t398 = extract<63:56>(v6311)
  t399 = extract<55:48>(v6311)
  t400 = extract<47:40>(v6311)
  t401 = extract<39:32>(v6311)
  t402 = extract<31:24>(v6311)
  t403 = extract<23:16>(v6311)
  t404 = extract<15:8>(v6311)
  t405 = extract<63:56>(v6345)
  t406 = extract<55:48>(v6345)
  t407 = extract<47:40>(v6345)
  t408 = extract<39:32>(v6345)
  t409 = extract<31:24>(v6345)
  t410 = extract<23:16>(v6345)
  t411 = extract<15:8>(v6345)
  t412 = (v6503 & v6488)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ded033: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180756d4c: mov rbp, rsp
    rbp = v2783;

    // 0x180756d56: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180756d5f: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x180756d67: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180756dce: mov r9, rbx
    r9 = v2818;

    // 0x180756dd1: xor r9, r8
    r9 = t1;

    // 0x180756dd4: imul r9, r8
    r9 = t2;

    // 0x180756dd8: mov rcx, r9
    rcx = v2916;

    // 0x180756ddb: shr rcx, 0x3c
    rcx = t3;

    // 0x180756ddf: mov rdi, r9
    rdi = v2916;

    // 0x180756de2: shr rdi, 0x20
    rdi = t4;

    // 0x180756de6: shr rdi, cl
    rdi = t5;

    // 0x180756de9: xor rdi, r9
    rdi = t6;

    // 0x180756df6: mov r11, rbx
    r11 = v2818;

    // 0x180756df9: xor r11, r10
    r11 = t7;

    // 0x180756dfc: imul r11, r10
    r11 = t8;

    // 0x180756e00: mov rcx, r11
    rcx = v2963;

    // 0x180756e03: shr rcx, 0x3c
    rcx = t9;

    // 0x180756e07: mov r9, r11
    r9 = v2963;

    // 0x180756e0a: shr r9, 0x20
    r9 = t10;

    // 0x180756e0e: shr r9, cl
    r9 = t11;

    // 0x180756e11: imul rdi, r8
    rdi = t12;

    // 0x180756e15: xor r9, r11
    r9 = t13;

    // 0x180756e18: imul r9, r10
    r9 = t14;

    // 0x180756e1c: xor r9, rdi
    r9 = t15;

    // 0x180756e29: mov r10, rbx
    r10 = v2818;

    // 0x180756e2c: mov r14, rbx
    r14 = v2818;

    // 0x180756e2f: xor r10, r8
    r10 = t16;

    // 0x180756e32: imul r10, r8
    r10 = t17;

    // 0x180756e36: mov rcx, r10
    rcx = v3027;

    // 0x180756e39: shr rcx, 0x3c
    rcx = t18;

    // 0x180756e3d: mov r11, r10
    r11 = v3027;

    // 0x180756e40: shr r11, 0x20
    r11 = t19;

    // 0x180756e44: shr r11, cl
    r11 = t20;

    // 0x180756e51: xor rcx, r9
    rcx = t21;

    // 0x180756e54: xor r11, r10
    r11 = t22;

    // 0x180756e57: imul rax, r13
    rax = v2870;

    // 0x180756e5b: imul rdx, r13
    rdx = v2897;

    // 0x180756e63: imul r11, r8
    r11 = t23;

    // 0x180756e67: xor r11, rdi
    r11 = t24;

    // 0x180756e74: xor r8, r11
    r8 = t25;

    // 0x180756e79: or r8, rcx
    r8 = t26;

    // 0x180756e7c: sete bl
    rbx = t27;

    // 0x180756e89: mov r9, r14
    r9 = v3018;

    // 0x180756e90: xor r9, r8
    r9 = t28;

    // 0x180756e93: imul r9, r8
    r9 = t29;

    // 0x180756e97: mov rcx, r9
    rcx = v3149;

    // 0x180756e9a: shr rcx, 0x3c
    rcx = t30;

    // 0x180756e9e: mov r10, r9
    r10 = v3149;

    // 0x180756ea1: shr r10, 0x20
    r10 = t31;

    // 0x180756ea5: shr r10, cl
    r10 = t32;

    // 0x180756ea8: xor r10, r9
    r10 = t33;

    // 0x180756eab: imul r10, r8
    r10 = t34;

    // 0x180756eaf: xor r10, rdi
    r10 = t35;

    // 0x180756ec4: sete cl
    rcx = t36;

    // 0x180756ec7: and ecx, ebx
    rcx = t37;

    // 0x180756ec9: mov r10, rcx
    r10 = v3211;

    // 0x180756ee6: mov r9, r14
    r9 = v3018;

    // 0x180756ee9: xor r9, rsi
    r9 = t38;

    // 0x180756eec: imul r9, rsi
    r9 = t39;

    // 0x180756ef0: mov rcx, r9
    rcx = v3248;

    // 0x180756ef3: shr rcx, 0x3c
    rcx = t40;

    // 0x180756ef7: mov r11, r9
    r11 = v3248;

    // 0x180756efa: shr r11, 0x20
    r11 = t41;

    // 0x180756efe: shr r11, cl
    r11 = t42;

    // 0x180756f0e: xor r11, r9
    r11 = t43;

    // 0x180756f11: imul r11, rsi
    r11 = t44;

    // 0x180756f15: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180756f1a: xor r11, rdi
    r11 = t45;

    // 0x180756f38: sub rcx, rsi
    rcx = t46;

    // 0x180756f4c: add rcx, rdi
    rcx = t47;

    // 0x180756f53: imul rcx, r10
    rcx = t48;

    // 0x180756f5e: sub rdi, rcx
    rdi = t49;

    // 0x180756f69: add rcx, rdi
    rcx = t50;

    // 0x180756f7a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180756f82: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180756f8b: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180756f97: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180756fa3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180756fb2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180756fbe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x180756fce: add rax, rdi
    rax = v3393;

    // 0x180756fd8: imul r14, r13
    r14 = v3279;

    // 0x180756fe6: add rax, r11
    rax = t51;

    // 0x180756fe9: imul rax, r10
    rax = t52;

    // 0x18075700e: mov rbx, r15
    rbx = v2820;

    // 0x180757023: mov r9, rsi
    r9 = v3511;

    // 0x18075702d: mov rcx, r9
    rcx = v3611;

    // 0x180757034: mov rdi, r9
    rdi = v3611;

    // 0x18075704b: mov r15, rsi
    r15 = v3511;

    // 0x180757055: mov rcx, r15
    rcx = v3658;

    // 0x18075705c: mov r9, r15
    r9 = v3658;

    // 0x180757087: sub r11, rax
    r11 = t53;

    // 0x18075708a: imul r11, rcx
    r11 = v3724;

    // 0x1807570ac: mov r15, rsi
    r15 = v3511;

    // 0x1807570b6: mov rcx, r15
    rcx = v3767;

    // 0x1807570c1: mov r12, r15
    r12 = v3767;

    // 0x1807570f7: mov r15, rsi
    r15 = v3511;

    // 0x180757101: mov rcx, r15
    rcx = v3858;

    // 0x180757108: mov r12, r15
    r12 = v3858;

    // 0x180757141: mov r15, r10
    r15 = v3932;

    // 0x180757155: mov r10, rsi
    r10 = v3511;

    // 0x18075715f: mov rcx, r10
    rcx = v3963;

    // 0x180757166: mov rbx, r10
    rbx = v3963;

    // 0x18075716d: shr rbx, cl
    rbx = v3978;

    // 0x18075717e: add r11, rax
    r11 = t54;

    // 0x180757181: mov rax, rbx
    rax = v4003;

    // 0x180757184: sub rax, r11
    rax = t55;

    // 0x180757191: add rbx, rax
    rbx = t56;

    // 0x1807571a2: mov r10, qword ptr [rbp - 0x10]
    r10 = v3498;

    // 0x1807571a6: mov rax, r10
    rax = v4055;

    // 0x1807571ac: mov rcx, rsi
    rcx = v3511;

    // 0x1807571b5: mov rdi, r10
    rdi = v4055;

    // 0x1807571e9: mov rdi, r10
    rdi = v4161;

    // 0x1807571f3: mov rcx, rdi
    rcx = v4179;

    // 0x1807571fa: mov rax, rdi
    rax = v4179;

    // 0x18075720e: mov r13, r10
    r13 = v4161;

    // 0x180757218: mov rcx, r13
    rcx = v4219;

    // 0x18075721f: mov r9, r13
    r9 = v4219;

    // 0x180757251: mov r9, r10
    r9 = v4161;

    // 0x18075725b: mov rcx, r9
    rcx = v4297;

    // 0x180757262: mov r12, r9
    r12 = v4297;

    // 0x180757269: shr r12, cl
    r12 = v4312;

    // 0x180757297: mov r8, r10
    r8 = v4161;

    // 0x1807572a1: mov rcx, r8
    rcx = v4380;

    // 0x1807572a8: mov r9, r8
    r9 = v4380;

    // 0x1807572dc: mov r14, r8
    r14 = v4450;

    // 0x1807572e9: mov r8, r10
    r8 = v4161;

    // 0x1807572f3: mov rcx, r8
    rcx = v4465;

    // 0x1807572fa: mov r9, r8
    r9 = v4465;

    // 0x180757320: add rbx, r11
    rbx = v4021;

    // 0x180757323: mov rax, r9
    rax = v4525;

    // 0x180757326: sub rax, rbx
    rax = t57;

    // 0x180757333: mov r9, r15
    r9 = v4448;

    // 0x180757336: xor r9, rsi
    r9 = v4561;

    // 0x18075733d: mov rcx, r9
    rcx = v4572;

    // 0x180757344: mov r8, r9
    r8 = v4572;

    // 0x180757358: add rdx, rax
    rdx = t58;

    // 0x18075736c: mov r9, r15
    r9 = v4448;

    // 0x18075736f: xor r9, rax
    r9 = v4622;

    // 0x180757376: mov rcx, r9
    rcx = v4633;

    // 0x18075737d: mov rsi, r9
    rsi = v4633;

    // 0x18075739b: mov rax, r15
    rax = v4448;

    // 0x18075739e: xor rax, r11
    rax = v4680;

    // 0x1807573a5: mov rcx, rax
    rcx = v4691;

    // 0x1807573ac: mov r9, rax
    r9 = v4691;

    // 0x1807573de: mov r8, qword ptr [rbp - 0x18]
    r8 = v2820;

    // 0x1807573e5: mov r12, qword ptr [rbp - 0x20]
    r12 = v2839;

    // 0x1807573ec: lea r8, [rbx + rdx]
    r8 = v4543;

    // 0x1807573fa: sub r11, r8
    r11 = t59;

    // 0x180757405: imul r11, r9
    r11 = v4777;

    // 0x180757419: mov r14, r15
    r14 = v4448;

    // 0x18075741c: xor r14, r9
    r14 = v4811;

    // 0x180757423: mov rcx, r14
    rcx = v4822;

    // 0x18075742a: mov r13, r14
    r13 = v4822;

    // 0x18075745f: mov r14, r15
    r14 = v4448;

    // 0x180757462: xor r14, r9
    r14 = v4895;

    // 0x180757469: mov rcx, r14
    rcx = v4906;

    // 0x180757470: mov r13, r14
    r13 = v4906;

    // 0x18075748a: sub r13, rbx
    r13 = t60;

    // 0x18075748d: sub r13, rdx
    r13 = v4962;

    // 0x180757490: sub r13, r11
    r13 = t61;

    // 0x18075749d: add rax, r13
    rax = t62;

    // 0x1807574a0: add r8, qword ptr [rbp - 0x58]
    r8 = t63;

    // 0x1807574a4: add r8, r11
    r8 = t64;

    // 0x1807574b1: add rdx, r8
    rdx = t65;

    // 0x1807574b4: mov r11, r12
    r11 = v4937;

    // 0x1807574bf: add rdx, rax
    rdx = v5014;

    // 0x1807574c6: mov rax, qword ptr [rbp - 0x78]
    rax = v3446;

    // 0x1807574ca: sub rdi, rax
    rdi = t66;

    // 0x1807574cd: or r11, qword ptr [rbp - 0x48]
    r11 = v4785;

    // 0x1807574d1: imul rdi, r11
    rdi = v5060;

    // 0x1807574d5: add rdi, rax
    rdi = t67;

    // 0x1807574d8: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x1807574ef: mov r13, qword ptr [rbp - 0x30]
    r13 = v3018;

    // 0x1807574f3: and rcx, r13
    rcx = t68;

    // 0x1807574f6: add rcx, rcx
    rcx = t69;

    // 0x180757503: lea rax, [rdx + r13]
    rax = t70;

    // 0x180757507: mov rsi, rax
    rsi = v5132;

    // 0x18075750a: sub rax, rcx
    rax = t71;

    // 0x180757517: and rsi, r8
    rsi = t72;

    // 0x18075751a: mov rcx, r13
    rcx = v5113;

    // 0x18075751d: shr rcx, 0x24
    rcx = t73;

    // 0x180757521: mov rdi, r13
    rdi = v5113;

    // 0x180757524: shr rdi, 0x23
    rdi = t74;

    // 0x180757528: and edi, 0x41a50f5
    rdi = t75;

    // 0x180757531: adc ecx, 0
    rcx = t76;

    // 0x180757534: and rax, r8
    rax = t77;

    // 0x18075753a: sbb ecx, edi
    rcx = t78;

    // 0x18075753c: add ecx, 0x20d287a
    rcx = t79;

    // 0x180757542: shl rcx, 0x24
    rcx = t80;

    // 0x180757546: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3459;

    // 0x18075754d: sub rax, rdx
    rax = t81;

    // 0x180757550: add rax, rcx
    rax = t82;

    // 0x180757553: imul rax, r11
    rax = v5246;

    // 0x180757557: add rax, rdx
    rax = t83;

    // 0x180757569: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2820;

    // 0x18075757d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3498;

    // 0x180757599: mov bl, byte ptr [rbp - 4]
    rbx = t84;

    // 0x1807575b2: or rcx, qword ptr [rbp - 0x38]
    rcx = v4496;

    // 0x1807575b6: or rcx, r11
    rcx = v5068;

    // 0x1807575b9: imul rdi, rcx
    rdi = v5310;

    // 0x1807575c4: xor r8, r13
    r8 = t85;

    // 0x1807575c7: sub r13, r8
    r13 = t86;

    // 0x1807575ca: imul r13, rcx
    r13 = v5413;

    // 0x1807575ce: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3300;

    // 0x1807575d5: sub rcx, qword ptr [rbp - 0x60]
    rcx = t87;

    // 0x1807575e3: add rbx, rcx
    rbx = t88;

    // 0x1807575e6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3218;

    // 0x1807575ea: imul rbx, rdx
    rbx = t89;

    // 0x1807575ee: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4003;

    // 0x1807575f2: sub rcx, rbx
    rcx = t90;

    // 0x1807575ff: add rsi, rcx
    rsi = t91;

    // 0x18075760c: imul r9, r8
    r9 = t92;

    // 0x180757610: add r13, r8
    r13 = t93;

    // 0x180757617: mov r13, qword ptr [rbp - 0x28]
    r13 = v3472;

    // 0x18075761b: sub r8, r13
    r8 = t94;

    // 0x18075761e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3704;

    // 0x180757625: imul r8, rax
    r8 = v5498;

    // 0x180757629: add r13, r8
    r13 = t95;

    // 0x18075762c: sub r9, r13
    r9 = t96;

    // 0x18075762f: mov r14, qword ptr [rbp - 0x88]
    r14 = v3932;

    // 0x18075764c: imul rdi, rdx
    rdi = t97;

    // 0x18075765a: add rcx, rdi
    rcx = t98;

    // 0x18075765d: imul rcx, rax
    rcx = v5557;

    // 0x180757665: sub rdi, rcx
    rdi = t99;

    // 0x180757672: add r12, rdi
    r12 = t100;

    // 0x180757679: or r14, rax
    r14 = v5506;

    // 0x18075767c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3320;

    // 0x180757683: mov rax, qword ptr [rbp - 0xc0]
    rax = v3403;

    // 0x18075768a: sub rax, rsi
    rax = t101;

    // 0x18075768d: imul rax, r14
    rax = v5613;

    // 0x180757691: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3393;

    // 0x180757698: add rdx, qword ptr [rbp - 0xd8]
    rdx = t102;

    // 0x18075769f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3517;

    // 0x1807576a6: sub rcx, rsi
    rcx = t103;

    // 0x1807576a9: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3378;

    // 0x1807576b0: add r14, rsi
    r14 = t104;

    // 0x1807576b3: sub rdx, rax
    rdx = t105;

    // 0x1807576b6: sub rcx, rax
    rcx = t106;

    // 0x1807576b9: add r14, rax
    r14 = t107;

    // 0x1807576bc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4496;

    // 0x1807576c4: sub rcx, rdx
    rcx = v5663;

    // 0x1807576c7: add r14, rdx
    r14 = v5671;

    // 0x1807576ca: mov rdx, r14
    rdx = v5693;

    // 0x1807576d7: add r14, rdx
    r14 = t108;

    // 0x1807576da: imul rcx, r11
    rcx = v5685;

    // 0x1807576de: add r14, rcx
    r14 = t109;

    // 0x1807576e1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2673;

    // 0x1807576e9: sub r15, r13
    r15 = t110;

    // 0x1807576ec: lea r14, [r9 + r13]
    r14 = v5512;

    // 0x1807576f0: add r8, r9
    r8 = v5508;

    // 0x1807576f3: sub r15, r9
    r15 = v5738;

    // 0x1807576f6: neg r8
    r8 = t111;

    // 0x1807576fd: add r14, r8
    r14 = v5746;

    // 0x180757700: sub r15, r8
    r15 = v5756;

    // 0x180757703: imul r15, r11
    r15 = v5784;

    // 0x180757707: add r15, r14
    r15 = t112;

    // 0x180757711: mov r8, rcx
    r8 = v5725;

    // 0x180757714: sub rdi, r12
    rdi = v5580;

    // 0x180757721: add rdx, rdi
    rdx = t113;

    // 0x180757728: sub rdi, rdx
    rdi = v5817;

    // 0x180757735: add r11, rdi
    r11 = t114;

    // 0x180757738: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4785;

    // 0x18075773c: imul r11, rcx
    r11 = v5849;

    // 0x180757746: or rcx, rsi
    rcx = v5870;

    // 0x180757749: mov rax, qword ptr [rbp - 0x70]
    rax = v4937;

    // 0x18075774d: or rcx, rax
    rcx = v5872;

    // 0x18075775a: imul r14, rcx
    r14 = v5888;

    // 0x18075776b: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v3485;

    // 0x18075777a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5477;

    // 0x18075778f: mov r15, r10
    r15 = v4161;

    // 0x180757799: mov rcx, r15
    rcx = v5943;

    // 0x1807577a0: mov r13, r15
    r13 = v5943;

    // 0x1807577aa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5387;

    // 0x1807577c9: mov rcx, r10
    rcx = v6001;

    // 0x1807577d0: mov r9, r10
    r9 = v6001;

    // 0x1807577f5: mov r14, qword ptr [rbp - 0x60]
    r14 = v2805;

    // 0x1807577f9: mov r15, qword ptr [rbp - 0x58]
    r15 = v3433;

    // 0x180757801: mov r13, qword ptr [rbp - 0x10]
    r13 = v5534;

    // 0x180757805: add r15, r13
    r15 = v6063;

    // 0x18075780b: add r15, rbx
    r15 = t115;

    // 0x18075780e: sub rcx, r15
    rcx = t116;

    // 0x18075781b: add r10, rcx
    r10 = t117;

    // 0x180757822: add rbx, r9
    rbx = t118;

    // 0x180757825: add rbx, r13
    rbx = v6115;

    // 0x180757832: add rcx, rbx
    rcx = t119;

    // 0x180757835: add rcx, r10
    rcx = v6133;

    // 0x180757864: imul rcx, qword ptr [rbp - 0x50]
    rcx = t120;

    // 0x180757869: sub rdi, r11
    rdi = t121;

    // 0x180757876: add rsi, rdi
    rsi = t122;

    // 0x18075787d: add rcx, r14
    rcx = t123;

    // 0x180757880: add rcx, qword ptr [rbp - 0x28]
    rcx = t124;

    // 0x180757884: add rcx, r12
    rcx = v6225;

    // 0x180757887: add rcx, rdx
    rcx = v6233;

    // 0x18075788a: add rcx, r11
    rcx = t125;

    // 0x18075788d: add rcx, rsi
    rcx = v6249;

    // 0x18075789a: add rax, rcx
    rax = t126;

    // 0x18075789d: add rax, qword ptr [rbp - 0x20]
    rax = t127;

    // 0x1807578a1: mov r12, r8
    r12 = v5815;

    // 0x1807578ab: pop rbp
    rbp = v2057;

    // 0x1803afc00: mov rsp, r12
    rsp = v6283;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5079;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5258;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5717;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5796;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5904;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5919;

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
    rax = v5972;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6327;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6325;

    // 0x18000fb89: mov rdx, r8
    rdx = v6317;

    // 0x18000fb8c: imul rdx, rax
    rdx = t128;

    // 0x18000fb90: mov r10, rdx
    r10 = v6433;

    // 0x18000fb93: shr r10, 0x20
    r10 = t129;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6433;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t130;

    // 0x18000fb9e: shr r10, cl
    r10 = t131;

    // 0x18000fba1: xor r10, rdx
    r10 = t132;

    // 0x18000fba4: imul r10, rax
    r10 = t133;

    // 0x18000fba8: xor r10, r8
    r10 = t134;

    // 0x18000fbb5: imul rax, r10
    rax = t135;

    // 0x18000fbc3: xor rcx, rax
    rcx = t136;

    // 0x18000fbd0: imul rax, r10
    rax = t137;

    // 0x18000fbde: xor r8, rax
    r8 = t138;

    // 0x18000fbeb: imul rax, r10
    rax = t139;

    // 0x18000fbf9: xor rsi, rax
    rsi = t140;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6488;

    // 0x18000fc04: mov rax, r10
    rax = v6525;

    // 0x18000fc07: mul r9
    rax = t141;
    rdx = t142;

    // 0x18000fc0a: div r11
    rax = t143;
    rdx = t144;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee7f = t152;
    *(uint8_t*)0x7fff001fee7e = t153;
    *(uint8_t*)0x7fff001fee7d = t154;
    *(uint8_t*)0x7fff001fee7c = t155;
    *(uint8_t*)0x7fff001fee7b = t156;
    *(uint8_t*)0x7fff001fee7a = t157;
    *(uint8_t*)0x7fff001fee79 = t158;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001feebf = t166;
    *(uint8_t*)0x7fff001feebe = t167;
    *(uint8_t*)0x7fff001feebd = t168;
    *(uint8_t*)0x7fff001feebc = t169;
    *(uint8_t*)0x7fff001feebb = t170;
    *(uint8_t*)0x7fff001feeba = t171;
    *(uint8_t*)0x7fff001feeb9 = t172;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t173;
    *(uint8_t*)0x7fff001feec6 = t174;
    *(uint8_t*)0x7fff001feec5 = t175;
    *(uint8_t*)0x7fff001feec4 = t176;
    *(uint8_t*)0x7fff001feec3 = t177;
    *(uint8_t*)0x7fff001feec2 = t178;
    *(uint8_t*)0x7fff001feec1 = t179;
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
    *(uint8_t*)0x7fff001feee7 = t180;
    *(uint8_t*)0x7fff001feee6 = t181;
    *(uint8_t*)0x7fff001feee5 = t182;
    *(uint8_t*)0x7fff001feee4 = t183;
    *(uint8_t*)0x7fff001feee3 = t184;
    *(uint8_t*)0x7fff001feee2 = t185;
    *(uint8_t*)0x7fff001feee1 = t186;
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
    *(uint8_t*)0x7fff001feeff = t187;
    *(uint8_t*)0x7fff001feefe = t188;
    *(uint8_t*)0x7fff001feefd = t189;
    *(uint8_t*)0x7fff001feefc = t190;
    *(uint8_t*)0x7fff001feefb = t191;
    *(uint8_t*)0x7fff001feefa = t192;
    *(uint8_t*)0x7fff001feef9 = t193;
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
    *(uint8_t*)0x7fff001fef0f = t194;
    *(uint8_t*)0x7fff001fef0e = t195;
    *(uint8_t*)0x7fff001fef0d = t196;
    *(uint8_t*)0x7fff001fef0c = t197;
    *(uint8_t*)0x7fff001fef0b = t198;
    *(uint8_t*)0x7fff001fef0a = t199;
    *(uint8_t*)0x7fff001fef09 = t200;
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
    *(uint8_t*)0x7fff001fef37 = t201;
    *(uint8_t*)0x7fff001fef36 = t202;
    *(uint8_t*)0x7fff001fef35 = t203;
    *(uint8_t*)0x7fff001fef34 = t204;
    *(uint8_t*)0x7fff001fef33 = t205;
    *(uint8_t*)0x7fff001fef32 = t206;
    *(uint8_t*)0x7fff001fef31 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef7f = t215;
    *(uint8_t*)0x7fff001fef7e = t216;
    *(uint8_t*)0x7fff001fef7d = t217;
    *(uint8_t*)0x7fff001fef7c = t218;
    *(uint8_t*)0x7fff001fef7b = t219;
    *(uint8_t*)0x7fff001fef7a = t220;
    *(uint8_t*)0x7fff001fef79 = t221;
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
    *(uint8_t*)0x7fff001fefbf = t222;
    *(uint8_t*)0x7fff001fefbe = t223;
    *(uint8_t*)0x7fff001fefbd = t224;
    *(uint8_t*)0x7fff001fefbc = t225;
    *(uint8_t*)0x7fff001fefbb = t226;
    *(uint8_t*)0x7fff001fefba = t227;
    *(uint8_t*)0x7fff001fefb9 = t228;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f6201: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ded044: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ded052: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180ded067: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180756d4b: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180756d5b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x180756d7c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x24ff12fcfe0727c;

    // 0x180756e5f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2839;

    // 0x180756e8c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t229;
    *(uint8_t*)0x7fff001fee06 = t230;
    *(uint8_t*)0x7fff001fee05 = t231;
    *(uint8_t*)0x7fff001fee04 = t232;
    *(uint8_t*)0x7fff001fee03 = t233;
    *(uint8_t*)0x7fff001fee02 = t234;
    *(uint8_t*)0x7fff001fee01 = t235;
    *(uint64_t*)0x7fff001fee00 = v3018;

    // 0x180756ebc: cmp r10, rcx
    *(bytes<0>*)<sym> = t236;

    // 0x180756ec7: and ecx, ebx
    *(bytes<0>*)<sym> = t237;

    // 0x180756f1d: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t238;
    *(uint8_t*)0x7fff001fed8e = t239;
    *(uint8_t*)0x7fff001fed8d = t240;
    *(uint8_t*)0x7fff001fed8c = t241;
    *(uint8_t*)0x7fff001fed8b = t242;
    *(uint8_t*)0x7fff001fed8a = t243;
    *(uint8_t*)0x7fff001fed89 = t244;
    *(uint64_t*)0x7fff001fed88 = v3300;

    // 0x180756f31: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x9a;
    *(uint8_t*)0x7fff001fed66 = 0x92;
    *(uint8_t*)0x7fff001fed65 = 0xd4;
    *(uint8_t*)0x7fff001fed64 = 0x14;
    *(uint8_t*)0x7fff001fed63 = 0x74;
    *(uint8_t*)0x7fff001fed62 = 0x27;
    *(uint8_t*)0x7fff001fed61 = 0x87;
    *(uint64_t*)0x7fff001fed60 = v3320;

    // 0x180756f3b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t245;
    *(uint8_t*)0x7fff001fed5e = t246;
    *(uint8_t*)0x7fff001fed5d = t247;
    *(uint8_t*)0x7fff001fed5c = t248;
    *(uint8_t*)0x7fff001fed5b = t249;
    *(uint8_t*)0x7fff001fed5a = t250;
    *(uint8_t*)0x7fff001fed59 = t251;
    *(uint64_t*)0x7fff001fed58 = v3338;

    // 0x180756f4f: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t252;
    *(uint8_t*)0x7fff001fede6 = t253;
    *(uint8_t*)0x7fff001fede5 = t254;
    *(uint8_t*)0x7fff001fede4 = t255;
    *(uint8_t*)0x7fff001fede3 = t256;
    *(uint8_t*)0x7fff001fede2 = t257;
    *(uint8_t*)0x7fff001fede1 = t258;
    *(uint64_t*)0x7fff001fede0 = v3218;

    // 0x180756f57: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t259;
    *(uint8_t*)0x7fff001fed6e = t260;
    *(uint8_t*)0x7fff001fed6d = t261;
    *(uint8_t*)0x7fff001fed6c = t262;
    *(uint8_t*)0x7fff001fed6b = t263;
    *(uint8_t*)0x7fff001fed6a = t264;
    *(uint8_t*)0x7fff001fed69 = t265;
    *(uint64_t*)0x7fff001fed68 = v3378;

    // 0x180756f6c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t266;
    *(uint8_t*)0x7fff001fed76 = t267;
    *(uint8_t*)0x7fff001fed75 = t268;
    *(uint8_t*)0x7fff001fed74 = t269;
    *(uint8_t*)0x7fff001fed73 = t270;
    *(uint8_t*)0x7fff001fed72 = t271;
    *(uint8_t*)0x7fff001fed71 = t272;
    *(uint64_t*)0x7fff001fed70 = v3403;

    // 0x180756f73: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t273;
    *(uint8_t*)0x7fff001fed86 = t274;
    *(uint8_t*)0x7fff001fed85 = t275;
    *(uint8_t*)0x7fff001fed84 = t276;
    *(uint8_t*)0x7fff001fed83 = t277;
    *(uint8_t*)0x7fff001fed82 = t278;
    *(uint8_t*)0x7fff001fed81 = t279;
    *(uint64_t*)0x7fff001fed80 = v3393;

    // 0x180756f7e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xe5;
    *(uint8_t*)0x7fff001fedde = 0x1d;
    *(uint8_t*)0x7fff001feddd = 0x24;
    *(uint8_t*)0x7fff001feddc = 0xb;
    *(uint8_t*)0x7fff001feddb = 0x80;
    *(uint8_t*)0x7fff001fedda = 0xe5;
    *(uint8_t*)0x7fff001fedd9 = 0xd2;
    *(uint64_t*)0x7fff001fedd8 = v3433;

    // 0x180756f87: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t280;
    *(uint8_t*)0x7fff001fedbe = t281;
    *(uint8_t*)0x7fff001fedbd = t282;
    *(uint8_t*)0x7fff001fedbc = t283;
    *(uint8_t*)0x7fff001fedbb = t284;
    *(uint8_t*)0x7fff001fedba = t285;
    *(uint8_t*)0x7fff001fedb9 = t286;
    *(uint64_t*)0x7fff001fedb8 = v3446;

    // 0x180756f90: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t287;
    *(uint8_t*)0x7fff001feda6 = t288;
    *(uint8_t*)0x7fff001feda5 = t289;
    *(uint8_t*)0x7fff001feda4 = t290;
    *(uint8_t*)0x7fff001feda3 = t291;
    *(uint8_t*)0x7fff001feda2 = t292;
    *(uint8_t*)0x7fff001feda1 = t293;
    *(uint64_t*)0x7fff001feda0 = v3459;

    // 0x180756f9f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t294;
    *(uint8_t*)0x7fff001fee0e = t295;
    *(uint8_t*)0x7fff001fee0d = t296;
    *(uint8_t*)0x7fff001fee0c = t297;
    *(uint8_t*)0x7fff001fee0b = t298;
    *(uint8_t*)0x7fff001fee0a = t299;
    *(uint8_t*)0x7fff001fee09 = t300;
    *(uint64_t*)0x7fff001fee08 = v3472;

    // 0x180756fab: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t301;
    *(uint8_t*)0x7fff001fed56 = t302;
    *(uint8_t*)0x7fff001fed55 = t303;
    *(uint8_t*)0x7fff001fed54 = t304;
    *(uint8_t*)0x7fff001fed53 = t305;
    *(uint8_t*)0x7fff001fed52 = t306;
    *(uint8_t*)0x7fff001fed51 = t307;
    *(uint64_t*)0x7fff001fed50 = v3485;

    // 0x180756fba: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3498;

    // 0x180756fd1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t308;
    *(uint8_t*)0x7fff001fed7e = t309;
    *(uint8_t*)0x7fff001fed7d = t310;
    *(uint8_t*)0x7fff001fed7c = t311;
    *(uint8_t*)0x7fff001fed7b = t312;
    *(uint8_t*)0x7fff001fed7a = t313;
    *(uint8_t*)0x7fff001fed79 = t314;
    *(uint64_t*)0x7fff001fed78 = v3517;

    // 0x180756ff7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x768e9beda3ea2d21;

    // 0x180756ffa: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18075700b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x768e9beda3ea2d22;

    // 0x180757011: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x180757076: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3704;

    // 0x18075709e: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1807570bd: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x180757129: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa344f4215cf4eaff;

    // 0x180757136: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180757144: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3932;

    // 0x18075717a: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0xb4;
    *(uint8_t*)0x7fff001fedb6 = 0xec;
    *(uint8_t*)0x7fff001fedb5 = 0x2f;
    *(uint8_t*)0x7fff001fedb4 = 0xda;
    *(uint8_t*)0x7fff001fedb3 = 0x59;
    *(uint8_t*)0x7fff001fedb2 = 0x64;
    *(uint8_t*)0x7fff001fedb1 = 0x8c;
    *(uint64_t*)0x7fff001fedb0 = v4003;

    // 0x1807571c6: cmp rdi, rax
    *(bytes<0>*)<sym> = v4107;

    // 0x1807571cd: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xda322ab1c;

    // 0x1807572c9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x224658adad37b10b;

    // 0x18075730b: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4496;

    // 0x180757319: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xc1;
    *(uint8_t*)0x7fff001fed9e = 0xd1;
    *(uint8_t*)0x7fff001fed9d = 0xe;
    *(uint8_t*)0x7fff001fed9c = 0x3e;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xe9;
    *(uint8_t*)0x7fff001fed99 = 0xfe;
    *(uint64_t*)0x7fff001fed98 = v4525;

    // 0x180757401: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4785;

    // 0x18075744e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2c58cf94b7097da7;

    // 0x1807574b7: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4937;

    // 0x1807574c2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t315;
    *(uint8_t*)0x7fff001fee16 = t316;
    *(uint8_t*)0x7fff001fee15 = t317;
    *(uint8_t*)0x7fff001fee14 = t318;
    *(uint8_t*)0x7fff001fee13 = t319;
    *(uint8_t*)0x7fff001fee12 = t320;
    *(uint8_t*)0x7fff001fee11 = t321;
    *(uint64_t*)0x7fff001fee10 = v5039;

    // 0x1807574dc: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t315;
    *(uint8_t*)0x7fff001fee46 = t316;
    *(uint8_t*)0x7fff001fee45 = t317;
    *(uint8_t*)0x7fff001fee44 = t318;
    *(uint8_t*)0x7fff001fee43 = t319;
    *(uint8_t*)0x7fff001fee42 = t320;
    *(uint8_t*)0x7fff001fee41 = t321;
    *(uint64_t*)0x7fff001fee40 = v5039;

    // 0x1807574e0: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v5079;

    // 0x180757528: and edi, 0x41a50f5
    *(bytes<0>*)<sym> = t329;

    // 0x18075752e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t330;

    // 0x180757531: adc ecx, 0
    *(bytes<0>*)<sym> = t331;

    // 0x180757537: cmp rsi, rax
    *(bytes<0>*)<sym> = t332;

    // 0x18075753a: sbb ecx, edi
    *(bytes<0>*)<sym> = t333;

    // 0x18075753c: add ecx, 0x20d287a
    *(bytes<0>*)<sym> = t334;

    // 0x18075755a: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t335;
    *(uint8_t*)0x7fff001fee7e = t336;
    *(uint8_t*)0x7fff001fee7d = t337;
    *(uint8_t*)0x7fff001fee7c = t338;
    *(uint8_t*)0x7fff001fee7b = t339;
    *(uint8_t*)0x7fff001fee7a = t340;
    *(uint8_t*)0x7fff001fee79 = t341;
    *(uint64_t*)0x7fff001fee78 = v5258;

    // 0x1807575a6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1807575c0: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5387;

    // 0x180757613: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t342;
    *(uint8_t*)0x7fff001fee06 = t343;
    *(uint8_t*)0x7fff001fee05 = t344;
    *(uint8_t*)0x7fff001fee04 = t345;
    *(uint8_t*)0x7fff001fee03 = t346;
    *(uint8_t*)0x7fff001fee02 = t347;
    *(uint8_t*)0x7fff001fee01 = t348;
    *(uint64_t*)0x7fff001fee00 = v5477;

    // 0x18075763e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5534;

    // 0x180757661: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t349;
    *(uint8_t*)0x7fff001fee0e = t350;
    *(uint8_t*)0x7fff001fee0d = t351;
    *(uint8_t*)0x7fff001fee0c = t352;
    *(uint8_t*)0x7fff001fee0b = t353;
    *(uint8_t*)0x7fff001fee0a = t354;
    *(uint8_t*)0x7fff001fee09 = t355;
    *(uint64_t*)0x7fff001fee08 = v5565;

    // 0x1807576e5: mov qword ptr [rcx + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t356;
    *(uint8_t*)0x7fff001feebe = t357;
    *(uint8_t*)0x7fff001feebd = t358;
    *(uint8_t*)0x7fff001feebc = t359;
    *(uint8_t*)0x7fff001feebb = t360;
    *(uint8_t*)0x7fff001feeba = t361;
    *(uint8_t*)0x7fff001feeb9 = t362;
    *(uint64_t*)0x7fff001feeb8 = v5717;

    // 0x18075770a: mov qword ptr [rcx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t363;
    *(uint8_t*)0x7fff001feec6 = t364;
    *(uint8_t*)0x7fff001feec5 = t365;
    *(uint8_t*)0x7fff001feec4 = t366;
    *(uint8_t*)0x7fff001feec3 = t367;
    *(uint8_t*)0x7fff001feec2 = t368;
    *(uint8_t*)0x7fff001feec1 = t369;
    *(uint64_t*)0x7fff001feec0 = v5796;

    // 0x180757773: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t370;
    *(uint8_t*)0x7fff001fef36 = t371;
    *(uint8_t*)0x7fff001fef35 = t372;
    *(uint8_t*)0x7fff001fef34 = t373;
    *(uint8_t*)0x7fff001fef33 = t374;
    *(uint8_t*)0x7fff001fef32 = t375;
    *(uint8_t*)0x7fff001fef31 = t376;
    *(uint64_t*)0x7fff001fef30 = v5904;

    // 0x18075777e: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t377;
    *(uint8_t*)0x7fff001fef66 = t378;
    *(uint8_t*)0x7fff001fef65 = t379;
    *(uint8_t*)0x7fff001fef64 = t380;
    *(uint8_t*)0x7fff001fef63 = t381;
    *(uint8_t*)0x7fff001fef62 = t382;
    *(uint8_t*)0x7fff001fef61 = t383;
    *(uint64_t*)0x7fff001fef60 = v5919;

    // 0x1807577ae: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5972;

    // 0x180757838: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t384;
    *(uint8_t*)0x7fff001fefde = t385;
    *(uint8_t*)0x7fff001fefdd = t386;
    *(uint8_t*)0x7fff001fefdc = t387;
    *(uint8_t*)0x7fff001fefdb = t388;
    *(uint8_t*)0x7fff001fefda = t389;
    *(uint8_t*)0x7fff001fefd9 = t390;
    *(uint64_t*)0x7fff001fefd8 = v6141;

    // 0x180757853: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6170;

    // 0x1803afc03: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xfc;
    *(uint64_t*)0x7fff001fee38 = 0x1803afc08;

    // 0x1803afc10: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xfc;
    *(uint64_t*)0x7fff001feff8 = 0x1803afc15;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t391;
    *(uint8_t*)0x7fff001feff6 = t392;
    *(uint8_t*)0x7fff001feff5 = t393;
    *(uint8_t*)0x7fff001feff4 = t394;
    *(uint8_t*)0x7fff001feff3 = t395;
    *(uint8_t*)0x7fff001feff2 = t396;
    *(uint8_t*)0x7fff001feff1 = t397;
    *(uint64_t*)0x7fff001feff0 = v6353;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t398;
    *(uint8_t*)0x7fff001fefee = t399;
    *(uint8_t*)0x7fff001fefed = t400;
    *(uint8_t*)0x7fff001fefec = t401;
    *(uint8_t*)0x7fff001fefeb = t402;
    *(uint8_t*)0x7fff001fefea = t403;
    *(uint8_t*)0x7fff001fefe9 = t404;
    *(uint64_t*)0x7fff001fefe8 = v6311;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t405;
    *(uint8_t*)0x7fff001fefe6 = t406;
    *(uint8_t*)0x7fff001fefe5 = t407;
    *(uint8_t*)0x7fff001fefe4 = t408;
    *(uint8_t*)0x7fff001fefe3 = t409;
    *(uint8_t*)0x7fff001fefe2 = t410;
    *(uint8_t*)0x7fff001fefe1 = t411;
    *(uint64_t*)0x7fff001fefe0 = v6345;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t412;
```
