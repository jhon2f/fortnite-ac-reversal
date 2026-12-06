# Devirtualized pseudocode — chain driver_14041bc2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041bc2b` |
| seed | `0x4be092396fe5681e` |
| insns_emulated | `3689` |
| expected_insns | `1042` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1432` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 977 |
| raw mem_writes | 6444 |
| stmts after lifting | 2335 |
| constant-only writes before fold | 1429 |
| constant-only writes after fold  | 1429 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 751 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff058
   rdx = 0x100081
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1434
```

## CSE common sub-expressions

```
    t1 = (v3337 - v3037)
    t2 = (v3363 + v3355)
    t3 = (v4798 ^ v4794)
    t4 = (v4800 * v4794)
    t5 = (v4811 >> 0x3c)
    t6 = (v4837 >> 0x3c)
    t7 = zext<?>(v4848)
    t8 = (v4841 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
    t9 = (v4851 ^ v4807)
   t10 = (v4867 ^ v4865)
   t11 = (v4869 * v4865)
   t12 = (v4880 >> 0x3c)
   t13 = (v4889 >> 0x3c)
   t14 = zext<?>(v4900)
   t15 = (v4893 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
   t16 = (v4858 * v4794)
   t17 = (v4903 ^ v4876)
   t18 = (v4914 * v4865)
   t19 = (v4921 ^ v4910)
   t20 = (v4934 ^ v4932)
   t21 = (v4936 * v4932)
   t22 = (v4947 >> 0x3c)
   t23 = (v4956 >> 0x3c)
   t24 = zext<?>(v4967)
   t25 = (v4960 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
   t26 = (v4977 ^ v4925)
   t27 = (v4970 ^ v4943)
   t28 = (v4999 * v4932)
   t29 = (v5006 ^ v4910)
   t30 = (v5017 ^ v5010)
   t31 = (v5092 | v5019)
   t32 = concat(0x431c187ca671e0, ((v5099 == 1) ? 0x1 : 0x0))
   t33 = (v5105 ^ v5103)
   t34 = (v5107 * v5103)
   t35 = (v5118 >> 0x3c)
   t36 = (v5127 >> 0x3c)
   t37 = zext<?>(v5138)
   t38 = (v5131 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t39 = (v5141 ^ v5114)
   t40 = (v5148 * v5103)
   t41 = (v5155 ^ v4910)
   t42 = (v5175 ^ v5168)
   t43 = concat(0x0, ((v5182 == 1) ? 0x1 : 0x0))
   t44 = (v5223 ^ v5221)
   t45 = (v5225 * v5221)
   t46 = (v5236 >> 0x3c)
   t47 = (v5245 >> 0x3c)
   t48 = zext<?>(v5256)
   t49 = (v5249 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t50 = (v5259 ^ v5232)
   t51 = (v5266 * v5221)
   t52 = (v5273 ^ v4910)
   t53 = (v5324 + v5305)
   t54 = (v6420 - v6412)
   t55 = (v6422 + v6430)
   t56 = -(v6495)
   t57 = (v6495 - v6412)
   t58 = (v6538 + v6430)
   t59 = -(v6671)
   t60 = (v6710 - v6708)
   t61 = (v6850 - v6848)
   t62 = (v6852 - v6839)
   t63 = (v6870 + v6868)
   t64 = (v6945 | v4979)
   t65 = concat(extract<63:8>(v6708), 0x1)
   t66 = (v6947 | v5019)
   t67 = concat(0x0, ((v6995 == 0) ? 0x1 : 0x0))
   t68 = concat(0x0, (((v6995 == 0) ? 0x1 : 0x0) | 0x1))
   t69 = concat(0x0, ((((v6995 == 0) ? 0x1 : 0x0) | 0x1) & 0xf3))
   t70 = zext<?>(v7181)
   t71 = (v7182 * v7186)
   t72 = (v6956 - v7188)
   t73 = (v7188 + v6964)
   t74 = -(v7279)
   t75 = concat(extract<63:8>(v7295), 0xf2)
   t76 = concat(extract<63:8>(v7295), 0xf3)
   t77 = -(v7351)
   t78 = -(v6769)
   t79 = -(v7437)
   t80 = (v7483 - v7476)
   t81 = (v7485 + v7493)
   t82 = (v7600 + v5277)
   t83 = extract<63:56>(v2048)
   t84 = extract<55:48>(v2048)
   t85 = extract<47:40>(v2048)
   t86 = extract<39:32>(v2048)
   t87 = extract<31:24>(v2048)
   t88 = extract<23:16>(v2048)
   t89 = extract<15:8>(v2048)
   t90 = extract<63:56>(v2050)
   t91 = extract<55:48>(v2050)
   t92 = extract<47:40>(v2050)
   t93 = extract<39:32>(v2050)
   t94 = extract<31:24>(v2050)
   t95 = extract<23:16>(v2050)
   t96 = extract<15:8>(v2050)
   t97 = extract<63:56>(v2054)
   t98 = extract<55:48>(v2054)
   t99 = extract<47:40>(v2054)
  t100 = extract<39:32>(v2054)
  t101 = extract<31:24>(v2054)
  t102 = extract<23:16>(v2054)
  t103 = extract<15:8>(v2054)
  t104 = extract<63:56>(v2058)
  t105 = extract<55:48>(v2058)
  t106 = extract<47:40>(v2058)
  t107 = extract<39:32>(v2058)
  t108 = extract<31:24>(v2058)
  t109 = extract<23:16>(v2058)
  t110 = extract<15:8>(v2058)
  t111 = extract<63:56>(v2056)
  t112 = extract<55:48>(v2056)
  t113 = extract<47:40>(v2056)
  t114 = extract<39:32>(v2056)
  t115 = extract<31:24>(v2056)
  t116 = extract<23:16>(v2056)
  t117 = extract<15:8>(v2056)
  t118 = extract<63:56>(v2051)
  t119 = extract<55:48>(v2051)
  t120 = extract<47:40>(v2051)
  t121 = extract<39:32>(v2051)
  t122 = extract<31:24>(v2051)
  t123 = extract<23:16>(v2051)
  t124 = extract<15:8>(v2051)
  t125 = extract<63:56>(v2053)
  t126 = extract<55:48>(v2053)
  t127 = extract<47:40>(v2053)
  t128 = extract<39:32>(v2053)
  t129 = extract<31:24>(v2053)
  t130 = extract<23:16>(v2053)
  t131 = extract<15:8>(v2053)
  t132 = extract<63:56>(v2055)
  t133 = extract<55:48>(v2055)
  t134 = extract<47:40>(v2055)
  t135 = extract<39:32>(v2055)
  t136 = extract<31:24>(v2055)
  t137 = extract<23:16>(v2055)
  t138 = extract<15:8>(v2055)
  t139 = extract<63:56>(v2057)
  t140 = extract<55:48>(v2057)
  t141 = extract<47:40>(v2057)
  t142 = extract<39:32>(v2057)
  t143 = extract<31:24>(v2057)
  t144 = extract<23:16>(v2057)
  t145 = extract<15:8>(v2057)
  t146 = extract<63:56>(v2403)
  t147 = extract<55:48>(v2403)
  t148 = extract<47:40>(v2403)
  t149 = extract<39:32>(v2403)
  t150 = extract<31:24>(v2403)
  t151 = extract<23:16>(v2403)
  t152 = extract<15:8>(v2403)
  t153 = extract<63:56>(v2059)
  t154 = extract<55:48>(v2059)
  t155 = extract<47:40>(v2059)
  t156 = extract<39:32>(v2059)
  t157 = extract<31:24>(v2059)
  t158 = extract<23:16>(v2059)
  t159 = extract<15:8>(v2059)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v2805)
  t168 = extract<55:48>(v2805)
  t169 = extract<47:40>(v2805)
  t170 = extract<39:32>(v2805)
  t171 = extract<31:24>(v2805)
  t172 = extract<23:16>(v2805)
  t173 = extract<15:8>(v2805)
  t174 = extract<63:56>(v2818)
  t175 = extract<55:48>(v2818)
  t176 = extract<47:40>(v2818)
  t177 = extract<39:32>(v2818)
  t178 = extract<31:24>(v2818)
  t179 = extract<23:16>(v2818)
  t180 = extract<15:8>(v2818)
  t181 = extract<63:56>(v2946)
  t182 = extract<55:48>(v2946)
  t183 = extract<47:40>(v2946)
  t184 = extract<39:32>(v2946)
  t185 = extract<31:24>(v2946)
  t186 = extract<23:16>(v2946)
  t187 = extract<15:8>(v2946)
  t188 = extract<63:56>(v2959)
  t189 = extract<55:48>(v2959)
  t190 = extract<47:40>(v2959)
  t191 = extract<39:32>(v2959)
  t192 = extract<31:24>(v2959)
  t193 = extract<23:16>(v2959)
  t194 = extract<15:8>(v2959)
  t195 = extract<63:56>(v3011)
  t196 = extract<55:48>(v3011)
  t197 = extract<47:40>(v3011)
  t198 = extract<39:32>(v3011)
  t199 = extract<31:24>(v3011)
  t200 = extract<23:16>(v3011)
  t201 = extract<15:8>(v3011)
  t202 = extract<63:56>(v3039)
  t203 = extract<55:48>(v3039)
  t204 = extract<47:40>(v3039)
  t205 = extract<39:32>(v3039)
  t206 = extract<31:24>(v3039)
  t207 = extract<23:16>(v3039)
  t208 = extract<15:8>(v3039)
  t209 = extract<63:56>(v3052)
  t210 = extract<55:48>(v3052)
  t211 = extract<47:40>(v3052)
  t212 = extract<39:32>(v3052)
  t213 = extract<31:24>(v3052)
  t214 = extract<23:16>(v3052)
  t215 = extract<15:8>(v3052)
  t216 = extract<63:56>(v3065)
  t217 = extract<55:48>(v3065)
  t218 = extract<47:40>(v3065)
  t219 = extract<39:32>(v3065)
  t220 = extract<31:24>(v3065)
  t221 = extract<23:16>(v3065)
  t222 = extract<15:8>(v3065)
  t223 = extract<63:56>(v3078)
  t224 = extract<55:48>(v3078)
  t225 = extract<47:40>(v3078)
  t226 = extract<39:32>(v3078)
  t227 = extract<31:24>(v3078)
  t228 = extract<23:16>(v3078)
  t229 = extract<15:8>(v3078)
  t230 = extract<31:24>(v3037)
  t231 = extract<23:16>(v3037)
  t232 = extract<15:8>(v3037)
  t233 = extract<7:0>(v3037)
  t234 = extract<31:0>(v3037)
  t235 = extract<63:56>(v3037)
  t236 = extract<55:48>(v3037)
  t237 = extract<47:40>(v3037)
  t238 = extract<39:32>(v3037)
  t239 = extract<63:56>(v3377)
  t240 = extract<55:48>(v3377)
  t241 = extract<47:40>(v3377)
  t242 = extract<39:32>(v3377)
  t243 = extract<31:24>(v3377)
  t244 = extract<23:16>(v3377)
  t245 = extract<15:8>(v3377)
  t246 = extract<31:0>(v4813)
  t247 = extract<31:0>(v4882)
  t248 = extract<31:0>(v4949)
  t249 = extract<63:56>(v4979)
  t250 = extract<55:48>(v4979)
  t251 = extract<47:40>(v4979)
  t252 = extract<39:32>(v4979)
  t253 = extract<31:24>(v4979)
  t254 = extract<23:16>(v4979)
  t255 = extract<15:8>(v4979)
  t256 = extract<63:56>(v5019)
  t257 = extract<55:48>(v5019)
  t258 = extract<47:40>(v5019)
  t259 = extract<39:32>(v5019)
  t260 = extract<31:24>(v5019)
  t261 = extract<23:16>(v5019)
  t262 = extract<15:8>(v5019)
  t263 = extract<31:0>(v5120)
  t264 = extract<63:56>(v5177)
  t265 = extract<55:48>(v5177)
  t266 = extract<47:40>(v5177)
  t267 = extract<39:32>(v5177)
  t268 = extract<31:24>(v5177)
  t269 = extract<23:16>(v5177)
  t270 = extract<15:8>(v5177)
  t271 = extract<31:0>(v5238)
  t272 = extract<63:56>(v5277)
  t273 = extract<55:48>(v5277)
  t274 = extract<47:40>(v5277)
  t275 = extract<39:32>(v5277)
  t276 = extract<31:24>(v5277)
  t277 = extract<23:16>(v5277)
  t278 = extract<15:8>(v5277)
  t279 = extract<63:56>(v6511)
  t280 = extract<55:48>(v6511)
  t281 = extract<47:40>(v6511)
  t282 = extract<39:32>(v6511)
  t283 = extract<31:24>(v6511)
  t284 = extract<23:16>(v6511)
  t285 = extract<15:8>(v6511)
  t286 = extract<63:56>(v6687)
  t287 = extract<55:48>(v6687)
  t288 = extract<47:40>(v6687)
  t289 = extract<39:32>(v6687)
  t290 = extract<31:24>(v6687)
  t291 = extract<23:16>(v6687)
  t292 = extract<15:8>(v6687)
  t293 = extract<63:56>(v6761)
  t294 = extract<55:48>(v6761)
  t295 = extract<47:40>(v6761)
  t296 = extract<39:32>(v6761)
  t297 = extract<31:24>(v6761)
  t298 = extract<23:16>(v6761)
  t299 = extract<15:8>(v6761)
  t300 = extract<63:56>(v7060)
  t301 = extract<55:48>(v7060)
  t302 = extract<47:40>(v7060)
  t303 = extract<39:32>(v7060)
  t304 = extract<31:24>(v7060)
  t305 = extract<23:16>(v7060)
  t306 = extract<15:8>(v7060)
  t307 = extract<63:56>(v7073)
  t308 = extract<55:48>(v7073)
  t309 = extract<47:40>(v7073)
  t310 = extract<39:32>(v7073)
  t311 = extract<31:24>(v7073)
  t312 = extract<23:16>(v7073)
  t313 = extract<15:8>(v7073)
  t314 = ((((v6995 == 0) ? 0x1 : 0x0) | 0x1) & 0xf3)
  t315 = zext<?>(v7180)
  t316 = extract<63:56>(v7260)
  t317 = extract<55:48>(v7260)
  t318 = extract<47:40>(v7260)
  t319 = extract<39:32>(v7260)
  t320 = extract<31:24>(v7260)
  t321 = extract<23:16>(v7260)
  t322 = extract<15:8>(v7260)
  t323 = extract<63:56>(v7295)
  t324 = extract<55:48>(v7295)
  t325 = extract<47:40>(v7295)
  t326 = extract<39:32>(v7295)
  t327 = extract<31:24>(v7295)
  t328 = extract<23:16>(v7295)
  t329 = extract<15:8>(v7295)
  t330 = extract<63:56>(v7385)
  t331 = extract<55:48>(v7385)
  t332 = extract<47:40>(v7385)
  t333 = extract<39:32>(v7385)
  t334 = extract<31:24>(v7385)
  t335 = extract<23:16>(v7385)
  t336 = extract<15:8>(v7385)
  t337 = extract<63:56>(v7418)
  t338 = extract<55:48>(v7418)
  t339 = extract<47:40>(v7418)
  t340 = extract<39:32>(v7418)
  t341 = extract<31:24>(v7418)
  t342 = extract<23:16>(v7418)
  t343 = extract<15:8>(v7418)
  t344 = extract<63:56>(v7453)
  t345 = extract<55:48>(v7453)
  t346 = extract<47:40>(v7453)
  t347 = extract<39:32>(v7453)
  t348 = extract<31:24>(v7453)
  t349 = extract<23:16>(v7453)
  t350 = extract<15:8>(v7453)
  t351 = extract<7:0>(v7970)
  t352 = (0x2 * extract<7:0>(v7970))
  t353 = (0x3 * extract<7:0>(v7970))
  t354 = (0x4 * extract<7:0>(v7970))
  t355 = (0x5 * extract<7:0>(v7970))
  t356 = (0x6 * extract<7:0>(v7970))
  t357 = (0x7 * extract<7:0>(v7970))
  t358 = (0x8 * extract<7:0>(v7970))
  t359 = (0x9 * extract<7:0>(v7970))
  t360 = (0xa * extract<7:0>(v7970))
  t361 = (0xb * extract<7:0>(v7970))
  t362 = (0xc * extract<7:0>(v7970))
  t363 = (0xd * extract<7:0>(v7970))
  t364 = (0xe * extract<7:0>(v7970))
  t365 = (0xf * extract<7:0>(v7970))
  t366 = (0x10 * extract<7:0>(v7970))
  t367 = (0x11 * extract<7:0>(v7970))
  t368 = (0x12 * extract<7:0>(v7970))
  t369 = (0x13 * extract<7:0>(v7970))
  t370 = (0x14 * extract<7:0>(v7970))
  t371 = (0x15 * extract<7:0>(v7970))
  t372 = (0x16 * extract<7:0>(v7970))
  t373 = (0x17 * extract<7:0>(v7970))
  t374 = (0x18 * extract<7:0>(v7970))
  t375 = (0x19 * extract<7:0>(v7970))
  t376 = (0x1a * extract<7:0>(v7970))
  t377 = (0x1b * extract<7:0>(v7970))
  t378 = (0x1c * extract<7:0>(v7970))
  t379 = (0x1d * extract<7:0>(v7970))
  t380 = (0x1e * extract<7:0>(v7970))
  t381 = (0x1f * extract<7:0>(v7970))
  t382 = (0x20 * extract<7:0>(v7970))
  t383 = (0x21 * extract<7:0>(v7970))
  t384 = (0x22 * extract<7:0>(v7970))
  t385 = (0x23 * extract<7:0>(v7970))
  t386 = (0x24 * extract<7:0>(v7970))
  t387 = (0x25 * extract<7:0>(v7970))
  t388 = (0x26 * extract<7:0>(v7970))
  t389 = (0x27 * extract<7:0>(v7970))
  t390 = (0x28 * extract<7:0>(v7970))
  t391 = (0x29 * extract<7:0>(v7970))
  t392 = (0x2a * extract<7:0>(v7970))
  t393 = (0x2b * extract<7:0>(v7970))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410ea328: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14197f761: mov rbp, rsp
    rbp = v2770;

    // 0x14197f76b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14197f776: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14197f782: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14197f78e: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14197f796: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14197f7d0: mov rbx, r8
    rbx = v2875;

    // 0x14197f7da: mov rax, r13
    rax = v2879;

    // 0x14197f7e0: mov rdi, rax
    rdi = v2883;

    // 0x14197f806: mov r11, r9
    r11 = v2831;

    // 0x14197f809: add rdx, r8
    rdx = v2928;

    // 0x14197f80c: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14197f815: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14197f824: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14197f851: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14197f860: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14197f86c: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x14197f874: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14197f883: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14197f892: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14197f8a1: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14197f8cb: mov rdi, rax
    rdi = v2883;

    // 0x14197f8e5: add rdx, r8
    rdx = v3133;

    // 0x14197f903: mov rdx, rax
    rdx = v2883;

    // 0x14197f91d: add rdi, r8
    rdi = v3195;

    // 0x14197f92d: mov r9, rax
    r9 = v2883;

    // 0x14197f974: sub rdi, r8
    rdi = v3281;

    // 0x14197f987: add rdx, r8
    rdx = v3307;

    // 0x14197f98e: add rdx, r9
    rdx = v3315;

    // 0x14197f9a5: sub rdi, r10
    rdi = t1;

    // 0x14197f9b2: add r8, rdi
    r8 = t2;

    // 0x14197f9b9: add r8, r10
    r8 = v3037;

    // 0x14197f9d7: mov rdi, rax
    rdi = v2883;

    // 0x14197f9f1: add rdx, r8
    rdx = v3431;

    // 0x14197fa1d: mov rdi, rax
    rdi = v2883;

    // 0x14197fa3b: add rdx, r8
    rdx = v3506;

    // 0x14197fa67: mov rdi, rax
    rdi = v2883;

    // 0x14197fa7e: mov r14, rbx
    r14 = v2877;

    // 0x14197fa84: add rdx, r8
    rdx = v3594;

    // 0x14197fab0: mov rdx, r11
    rdx = v2936;

    // 0x14197fbf3: mov r11, rcx
    r11 = v3261;

    // 0x14197fc0b: mov rdi, rax
    rdi = v2883;

    // 0x14197fc4b: add rcx, rdx
    rcx = v3991;

    // 0x14197fc6f: mov rbx, r8
    rbx = v4064;

    // 0x14197fc86: sub rdx, rdi
    rdx = v4127;

    // 0x14197fc96: mov r8, qword ptr [rbp - 0x18]
    r8 = v2936;

    // 0x14197fc9d: add rcx, rdi
    rcx = v4155;

    // 0x14197fca8: add rcx, r9
    rcx = v4163;

    // 0x14197fcd6: mov rax, rcx
    rax = v4217;

    // 0x14197fced: sub rdx, rax
    rdx = v4240;

    // 0x14197fcfd: sub rcx, rax
    rcx = v4217;

    // 0x14197fd03: add r10, rax
    r10 = v4274;

    // 0x14197fd0a: sub rcx, rdi
    rcx = v4266;

    // 0x14197fd0d: add r10, rdi
    r10 = v4282;

    // 0x14197fd14: add r10, rcx
    r10 = v4302;

    // 0x14197fd2f: sub rdi, r13
    rdi = v4342;

    // 0x14197fd43: mov r8, qword ptr [rbp - 0x38]
    r8 = v3024;

    // 0x14197fd47: mov r11, r8
    r11 = v4371;

    // 0x14197fd4a: xor r11, r10
    r11 = v4369;

    // 0x14197fd51: mov rdx, r11
    rdx = v4382;

    // 0x14197fd5c: mov r9, r11
    r9 = v4382;

    // 0x14197fd87: mov r10, r8
    r10 = v4371;

    // 0x14197fd8a: xor r10, rdi
    r10 = v4445;

    // 0x14197fd91: mov rdx, r10
    rdx = v4456;

    // 0x14197fd98: mov r11, r10
    r11 = v4456;

    // 0x14197fdc6: mov r11, r8
    r11 = v4371;

    // 0x14197fdc9: xor r11, r10
    r11 = v4517;

    // 0x14197fdd0: mov rdx, r11
    rdx = v4528;

    // 0x14197fdd7: mov rbx, r11
    rbx = v4528;

    // 0x14197fe05: mov rbx, r8
    rbx = v4371;

    // 0x14197fe08: xor rbx, r10
    rbx = v4588;

    // 0x14197fe0f: mov rdx, rbx
    rdx = v4599;

    // 0x14197fe16: mov r15, rbx
    r15 = v4599;

    // 0x14197fe3f: add r14, r13
    r14 = v4196;

    // 0x14197fe5d: mov rbx, r8
    rbx = v4371;

    // 0x14197fe60: xor rbx, r11
    rbx = v4698;

    // 0x14197fe67: mov rdx, rbx
    rdx = v4709;

    // 0x14197fe6e: mov r15, rbx
    r15 = v4709;

    // 0x14197fe9d: mov r8, rax
    r8 = v4774;

    // 0x14197feae: mov r13, qword ptr [rbp - 0x90]
    r13 = v3065;

    // 0x14197feb5: mov r11, r13
    r11 = v4796;

    // 0x14197feb8: xor r11, r10
    r11 = t3;

    // 0x14197febb: imul r11, r10
    r11 = t4;

    // 0x14197febf: mov rdx, r11
    rdx = v4807;

    // 0x14197fec2: shr rdx, 0x3c
    rdx = t5;

    // 0x14197fecc: mov r9, r11
    r9 = v4807;

    // 0x14197fed1: shr r9, cl
    r9 = t6;

    // 0x14197fed4: mov ecx, edx
    rcx = t7;

    // 0x14197fed6: shr r9, cl
    r9 = t8;

    // 0x14197fed9: xor r9, r11
    r9 = t9;

    // 0x14197fee6: mov r15, r13
    r15 = v4796;

    // 0x14197fee9: xor r15, rbx
    r15 = t10;

    // 0x14197feec: imul r15, rbx
    r15 = t11;

    // 0x14197fef0: mov rdx, r15
    rdx = v4876;

    // 0x14197fef3: shr rdx, 0x3c
    rdx = t12;

    // 0x14197fef7: mov r11, r15
    r11 = v4876;

    // 0x14197fefc: shr r11, cl
    r11 = t13;

    // 0x14197feff: mov ecx, edx
    rcx = t14;

    // 0x14197ff01: shr r11, cl
    r11 = t15;

    // 0x14197ff04: imul r9, r10
    r9 = t16;

    // 0x14197ff08: xor r11, r15
    r11 = t17;

    // 0x14197ff0b: imul r11, rbx
    r11 = t18;

    // 0x14197ff0f: xor r11, r9
    r11 = t19;

    // 0x14197ff1c: mov rbx, r13
    rbx = v4796;

    // 0x14197ff1f: xor rbx, r10
    rbx = t20;

    // 0x14197ff22: imul rbx, r10
    rbx = t21;

    // 0x14197ff26: mov rdx, rbx
    rdx = v4943;

    // 0x14197ff29: shr rdx, 0x3c
    rdx = t22;

    // 0x14197ff2d: mov r15, rbx
    r15 = v4943;

    // 0x14197ff32: shr r15, cl
    r15 = t23;

    // 0x14197ff35: mov ecx, edx
    rcx = t24;

    // 0x14197ff37: shr r15, cl
    r15 = t25;

    // 0x14197ff44: xor rcx, r11
    rcx = t26;

    // 0x14197ff47: mov r11, rcx
    r11 = v4979;

    // 0x14197ff51: xor r15, rbx
    r15 = t27;

    // 0x14197ff54: imul r15, r10
    r15 = t28;

    // 0x14197ff58: xor r15, r9
    r15 = t29;

    // 0x14197ff65: xor rdx, r15
    rdx = t30;

    // 0x14197ff73: mov r8, rsi
    r8 = v2833;

    // 0x14197ff82: mov r14, qword ptr [rbp - 0x30]
    r14 = v3592;

    // 0x14197ff97: sub r10, rdi
    r10 = v5078;

    // 0x14197ff9e: mov rcx, r11
    rcx = v4986;

    // 0x14197ffa1: or rcx, rdx
    rcx = t31;

    // 0x14197ffa4: sete sil
    rsi = t32;

    // 0x14197ffb2: mov rdx, r13
    rdx = v4796;

    // 0x14197ffb5: xor rdx, r11
    rdx = t33;

    // 0x14197ffb8: imul rdx, r11
    rdx = t34;

    // 0x14197ffbc: mov rbx, rdx
    rbx = v5114;

    // 0x14197ffbf: shr rbx, 0x3c
    rbx = t35;

    // 0x14197ffc3: mov r15, rdx
    r15 = v5114;

    // 0x14197ffc8: shr r15, cl
    r15 = t36;

    // 0x14197ffcb: mov ecx, ebx
    rcx = t37;

    // 0x14197ffcd: shr r15, cl
    r15 = t38;

    // 0x14197ffd0: xor r15, rdx
    r15 = t39;

    // 0x14197ffd3: imul r15, r11
    r15 = t40;

    // 0x14197ffd7: mov r11, r14
    r11 = v5058;

    // 0x14197ffdd: xor r15, r9
    r15 = t41;

    // 0x14197ffea: xor rcx, r15
    rcx = t42;

    // 0x14197fff9: sete dl
    rdx = t43;

    // 0x141980002: mov rbx, rdx
    rbx = v5201;

    // 0x141980013: mov r11, r13
    r11 = v4796;

    // 0x141980016: xor r11, rsi
    r11 = t44;

    // 0x141980019: imul r11, rsi
    r11 = t45;

    // 0x14198001d: mov rdx, r11
    rdx = v5232;

    // 0x141980020: shr rdx, 0x3c
    rdx = t46;

    // 0x141980024: mov r14, r11
    r14 = v5232;

    // 0x141980029: shr r14, cl
    r14 = t47;

    // 0x14198002c: mov ecx, edx
    rcx = t48;

    // 0x14198002e: shr r14, cl
    r14 = t49;

    // 0x141980031: xor r14, r11
    r14 = t50;

    // 0x141980034: imul r14, rsi
    r14 = t51;

    // 0x141980038: xor r14, r9
    r14 = t52;

    // 0x141980042: add r10, rdi
    r10 = v5037;

    // 0x141980045: mov rax, r14
    rax = v5277;

    // 0x141980048: sub rax, r10
    rax = v5303;

    // 0x14198005c: add rcx, rax
    rcx = t53;

    // 0x141980063: add rcx, r10
    rcx = v5295;

    // 0x141980066: mov r15, rcx
    r15 = v5338;

    // 0x141980073: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3024;

    // 0x141980077: mov r10, rdi
    r10 = v5350;

    // 0x14198007a: xor r10, r9
    r10 = v5348;

    // 0x141980081: mov rdx, r10
    rdx = v5361;

    // 0x14198008f: mov rsi, r10
    rsi = v5361;

    // 0x14198009c: xor rsi, r10
    rsi = v5361;

    // 0x1419800ad: mov r10, rdi
    r10 = v5350;

    // 0x1419800b0: xor r10, r9
    r10 = v5421;

    // 0x1419800b7: mov rdx, r10
    rdx = v5432;

    // 0x1419800be: mov r11, r10
    r11 = v5432;

    // 0x1419800ec: mov r11, rdi
    r11 = v5350;

    // 0x1419800ef: xor r11, r10
    r11 = v5492;

    // 0x1419800f6: mov rdx, r11
    rdx = v5503;

    // 0x1419800fd: mov rbx, r11
    rbx = v5503;

    // 0x141980124: mov rbx, r8
    rbx = v5041;

    // 0x141980127: mov r8, qword ptr [rbp - 0x10]
    r8 = v4064;

    // 0x141980138: sub r10, r15
    r10 = v5576;

    // 0x141980149: mov r13, r10
    r13 = v5599;

    // 0x141980161: mov r11, rdi
    r11 = v5350;

    // 0x141980164: xor r11, r10
    r11 = v5625;

    // 0x14198016b: mov rdx, r11
    rdx = v5636;

    // 0x141980172: mov r14, r11
    r14 = v5636;

    // 0x14198019e: mov r11, rdx
    r11 = v5711;

    // 0x1419801ab: mov r10, rdi
    r10 = v5350;

    // 0x1419801ae: xor r10, r8
    r10 = v5715;

    // 0x1419801b5: mov rdx, r10
    rdx = v5726;

    // 0x1419801bc: mov rdi, r10
    rdi = v5726;

    // 0x1419801d0: mov r12, r11
    r12 = v5761;

    // 0x1419801e8: mov rax, rdi
    rax = v5792;

    // 0x1419801eb: mov r14, r15
    r14 = v5346;

    // 0x1419801f5: sub rax, r15
    rax = v5810;

    // 0x1419801f8: sub rax, r13
    rax = v5825;

    // 0x141980212: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3940;

    // 0x141980216: mov r8, rdi
    r8 = v5853;

    // 0x141980219: xor r8, rsi
    r8 = v5851;

    // 0x141980220: mov rdx, r8
    rdx = v5864;

    // 0x141980227: mov rax, rbx
    rax = v5565;

    // 0x141980234: mov r9, r8
    r9 = v5864;

    // 0x14198024e: mov r11, rdi
    r11 = v5853;

    // 0x141980251: xor r11, r10
    r11 = v5932;

    // 0x141980258: mov rdx, r11
    rdx = v5943;

    // 0x14198025f: mov r8, r11
    r8 = v5943;

    // 0x141980284: mov r10, rdi
    r10 = v5853;

    // 0x141980287: mov r13, rdi
    r13 = v5853;

    // 0x14198028a: xor r10, rsi
    r10 = v5998;

    // 0x141980291: mov rdx, r10
    rdx = v6011;

    // 0x141980298: mov r11, r10
    r11 = v6011;

    // 0x1419802d0: mov rax, qword ptr [rbp - 0x28]
    rax = v3974;

    // 0x1419802d7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5599;

    // 0x1419802df: add r12, r14
    r12 = v5812;

    // 0x1419802ec: sub r10, r12
    r10 = v6107;

    // 0x141980308: mov r14, r13
    r14 = v6002;

    // 0x14198030b: xor r14, rdi
    r14 = v6132;

    // 0x141980312: mov rsi, r14
    rsi = v6143;

    // 0x141980319: mov rdx, r14
    rdx = v6143;

    // 0x141980330: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4314;

    // 0x141980334: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4663;

    // 0x141980367: mov r14, rax
    r14 = v6234;

    // 0x141980374: mov r13, qword ptr [rbp - 0x40]
    r13 = v3940;

    // 0x141980378: mov r11, r13
    r11 = v6245;

    // 0x14198037b: xor r11, rdi
    r11 = v6243;

    // 0x141980382: mov rdx, r11
    rdx = v6256;

    // 0x141980389: mov rax, r11
    rax = v6256;

    // 0x1419803a4: sub rax, qword ptr [rbp - 0xa8]
    rax = v6300;

    // 0x1419803ab: sub rax, qword ptr [rbp - 0x20]
    rax = v6318;

    // 0x1419803af: sub rax, r15
    rax = v6326;

    // 0x1419803b2: sub rax, r10
    rax = v6334;

    // 0x1419803c2: add r12, qword ptr [rbp - 0xa0]
    r12 = v2792;

    // 0x1419803c9: add r12, r10
    r12 = v6360;

    // 0x1419803cc: mov rbx, r14
    rbx = v6241;

    // 0x1419803d7: add r12, rcx
    r12 = v6368;

    // 0x1419803e4: mov r15, qword ptr [rbp - 0x78]
    r15 = v5565;

    // 0x1419803ef: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2805;

    // 0x1419803f6: sub rcx, rax
    rcx = t54;

    // 0x141980403: add rcx, rdi
    rcx = t55;

    // 0x141980406: mov r10, qword ptr [rbp - 0x58]
    r10 = v5060;

    // 0x14198040a: or r10, qword ptr [rbp - 0x30]
    r10 = v5201;

    // 0x14198040e: mov rsi, r10
    rsi = v6442;

    // 0x141980415: mov r11, qword ptr [rbp - 0x60]
    r11 = v4774;

    // 0x141980419: or rsi, r11
    rsi = v6462;

    // 0x141980420: mov rdx, rsi
    rdx = v6464;

    // 0x141980427: or rbx, r8
    rbx = v6117;

    // 0x14198042a: mov r9, qword ptr [rbp - 0x50]
    r9 = v2946;

    // 0x14198042e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3976;

    // 0x141980432: sub rsi, r9
    rsi = t56;

    // 0x141980439: add rsi, r9
    rsi = v6495;

    // 0x141980440: sub r9, rax
    r9 = t57;

    // 0x141980443: sub r9, rdx
    r9 = v6530;

    // 0x141980446: add r9, rdi
    r9 = t58;

    // 0x141980449: sub rcx, rdx
    rcx = v6432;

    // 0x14198044c: add rdx, rax
    rdx = v6412;

    // 0x14198044f: mov r14, qword ptr [rbp - 0x80]
    r14 = v5761;

    // 0x141980453: mov rax, r14
    rax = v6570;

    // 0x141980456: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5586;

    // 0x14198045d: or rax, rdi
    rax = v6574;

    // 0x141980468: sub rcx, r9
    rcx = v6554;

    // 0x14198046b: add rdx, r9
    rdx = v6562;

    // 0x14198047f: add rsi, rcx
    rsi = v6616;

    // 0x141980482: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2911;

    // 0x141980489: mov rax, r13
    rax = v6245;

    // 0x141980493: add rax, rcx
    rax = v6636;

    // 0x14198049a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2959;

    // 0x1419804a1: mov rax, qword ptr [rbp - 0x70]
    rax = v3923;

    // 0x1419804a5: sub rax, rcx
    rax = t59;

    // 0x1419804ac: add rax, rcx
    rax = v6671;

    // 0x1419804b8: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3052;

    // 0x1419804bf: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2818;

    // 0x1419804c6: sub rcx, r13
    rcx = t60;

    // 0x1419804c9: or r8, rdi
    r8 = v6574;

    // 0x1419804cc: or r8, r11
    r8 = v6462;

    // 0x1419804cf: or r8, r14
    r8 = v6570;

    // 0x1419804d2: or r8, r10
    r8 = v6442;

    // 0x1419804d5: mov rax, qword ptr [rbp - 0x10]
    rax = v6241;

    // 0x1419804d9: or r8, rax
    r8 = v6748;

    // 0x1419804e0: add rcx, r13
    rcx = v6708;

    // 0x1419804e3: mov r10, r13
    r10 = v6708;

    // 0x1419804eb: mov r9, qword ptr [rbp - 0x110]
    r9 = v2998;

    // 0x1419804f2: sub rdx, r9
    rdx = v6771;

    // 0x1419804fa: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2985;

    // 0x141980501: sbb r11, rdi
    r11 = v6783;

    // 0x141980504: mov r14, r15
    r14 = v6403;

    // 0x141980507: mov r15, qword ptr [rbp - 0x28]
    r15 = v3974;

    // 0x141980519: add rdx, r9
    rdx = v6773;

    // 0x14198052c: mov rax, r14
    rax = v6795;

    // 0x14198052f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2936;

    // 0x141980533: mov r9, qword ptr [rbp - 0x120]
    r9 = v3011;

    // 0x14198053a: sub r9, r14
    r9 = t61;

    // 0x14198053d: sub r9, rdi
    r9 = t62;

    // 0x141980540: mov r15, r9
    r15 = v6860;

    // 0x14198054d: add r9, r15
    r9 = t63;

    // 0x141980564: add r14, r9
    r14 = v6894;

    // 0x141980571: mov r8, qword ptr [rbp - 0x38]
    r8 = v3024;

    // 0x141980580: or rdi, r8
    rdi = v6936;

    // 0x141980583: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5177;

    // 0x14198058a: or r15, qword ptr [rbp - 0xc8]
    r15 = t64;

    // 0x14198059f: mov rax, rdi
    rax = v6938;

    // 0x1419805b8: mov r13b, byte ptr [rbp - 3]
    r13 = t65;

    // 0x1419805bf: or r15, qword ptr [rbp - 0xd0]
    r15 = t66;

    // 0x1419805dc: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x1419805f1: mov rax, qword ptr [rbp - 0x40]
    rax = v6652;

    // 0x1419805fa: mov rax, qword ptr [rbp - 0x68]
    rax = v6511;

    // 0x141980603: mov rax, qword ptr [rbp - 0x70]
    rax = v6687;

    // 0x141980627: setne dl
    rdx = t67;

    // 0x141980639: lea r14, [rcx + r15]
    r14 = v6997;

    // 0x141980642: or dl, r13b
    rdx = t68;

    // 0x141980645: and dl, r9b
    rdx = t69;

    // 0x141980648: sub rcx, r14
    rcx = v7123;

    // 0x141980655: add r9, rcx
    r9 = v7155;

    // 0x141980658: mov rax, qword ptr [rbp - 0x88]
    rax = v5586;

    // 0x141980666: or r11b, dl
    r11 = t69;

    // 0x141980669: movzx edx, r11b
    rdx = t70;

    // 0x14198066d: mov rax, qword ptr [rbp - 0x38]
    rax = v3024;

    // 0x141980671: lea r11, [r8 + rax]
    r11 = v6956;

    // 0x141980675: imul rdx, r11
    rdx = t71;

    // 0x14198067d: sub r8, rdx
    r8 = t72;

    // 0x141980680: add rdi, r8
    rdi = v7196;

    // 0x141980691: add r11, r8
    r11 = v7196;

    // 0x141980694: add rdx, qword ptr [rbp - 0x28]
    rdx = t73;

    // 0x141980698: mov r13, qword ptr [rbp - 0x80]
    r13 = v5761;

    // 0x1419806a0: sub r11, rdi
    r11 = v7218;

    // 0x1419806a3: add rdx, rdi
    rdx = v7226;

    // 0x1419806aa: add rdx, r11
    rdx = v7248;

    // 0x1419806b5: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3037;

    // 0x1419806bc: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3957;

    // 0x1419806c3: sub rdi, rdx
    rdi = t74;

    // 0x1419806ca: add rdi, rdx
    rdi = v7279;

    // 0x1419806d5: mov dil, byte ptr [rbp - 1]
    rdi = t75;

    // 0x1419806d9: or dil, byte ptr [rbp - 2]
    rdi = t76;

    // 0x1419806df: mov r8, qword ptr [rbp - 0x158]
    r8 = v3039;

    // 0x1419806e6: sub r8, rdx
    r8 = v7325;

    // 0x1419806f0: or rdi, r13
    rdi = v7337;

    // 0x1419806f3: imul rdi, r8
    rdi = v7327;

    // 0x1419806f7: mov rax, qword ptr [rbp - 0x138]
    rax = v3889;

    // 0x1419806fe: sub rax, rdx
    rax = v7355;

    // 0x141980701: add rdx, rdi
    rdx = v7351;

    // 0x141980704: sub rax, rdi
    rax = t77;

    // 0x14198070b: add rax, rdx
    rax = v7365;

    // 0x141980716: mov rax, qword ptr [rbp - 0x140]
    rax = v3872;

    // 0x14198071d: sub rax, r10
    rax = t78;

    // 0x141980724: add rax, r10
    rax = v6769;

    // 0x14198072f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3065;

    // 0x141980736: mov rax, qword ptr [rbp - 0x148]
    rax = v3906;

    // 0x14198073d: sub rax, rdx
    rax = t79;

    // 0x141980744: add rax, rdx
    rax = v7437;

    // 0x141980759: mov r10, qword ptr [rbp - 0x78]
    r10 = v5565;

    // 0x141980760: mov r11, qword ptr [rbp - 0x160]
    r11 = v3078;

    // 0x141980767: sub r11, rdx
    r11 = t80;

    // 0x141980774: add r11, rdi
    r11 = t81;

    // 0x141980777: mov rax, qword ptr [rbp - 0x20]
    rax = v6464;

    // 0x14198077f: add rdx, rax
    rdx = v7476;

    // 0x141980782: mov rsi, rax
    rsi = v7505;

    // 0x141980785: mov rax, qword ptr [rbp - 0xe8]
    rax = v4196;

    // 0x14198078c: mov r8, rax
    r8 = v7519;

    // 0x14198079a: sub r11, rsi
    r11 = v7495;

    // 0x14198079d: sub r11, r8
    r11 = v7543;

    // 0x1419807a0: add r8, rdx
    r8 = v7509;

    // 0x1419807b4: add rdx, r11
    rdx = v7569;

    // 0x1419807c9: add rdx, qword ptr [rbp - 0xe0]
    rdx = t82;

    // 0x1419807d5: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5792;

    // 0x1419807dc: sub r8, rdx
    r8 = v7614;

    // 0x1419807f0: sub rax, rdx
    rax = v7519;

    // 0x1419807f3: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2792;

    // 0x1419807fa: sub rax, rdi
    rax = v7638;

    // 0x14198080d: add rdx, r11
    rdx = v7646;

    // 0x141980810: add rdx, rdi
    rdx = v7674;

    // 0x141980824: add rdi, r8
    rdi = v7692;

    // 0x141980864: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2972;

    // 0x14198087b: add rsi, rdx
    rsi = v7779;

    // 0x141980895: sub rcx, r9
    rcx = v7147;

    // 0x141980898: add r15, rcx
    r15 = v6997;

    // 0x14198089f: sub rcx, r15
    rcx = v7812;

    // 0x1419808ac: add rsi, rcx
    rsi = v7840;

    // 0x1419808b3: add rdx, rdi
    rdx = v7767;

    // 0x1419808b6: add rdx, r14
    rdx = v7854;

    // 0x1419808b9: add rdx, r9
    rdx = v7862;

    // 0x1419808bc: add rdx, r15
    rdx = v7870;

    // 0x1419808bf: add rdx, rsi
    rdx = v7878;

    // 0x1419808da: pop rbp
    rbp = v2057;

    // 0x1404446d1: mov rsp, r12
    rsp = v7012;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6628;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6761;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7047;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7060;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7073;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6902;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7260;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7295;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7385;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7418;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7453;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7581;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404446e1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t83;
    *(uint8_t*)0x7fff001fee4e = t84;
    *(uint8_t*)0x7fff001fee4d = t85;
    *(uint8_t*)0x7fff001fee4c = t86;
    *(uint8_t*)0x7fff001fee4b = t87;
    *(uint8_t*)0x7fff001fee4a = t88;
    *(uint8_t*)0x7fff001fee49 = t89;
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
    *(uint8_t*)0x7fff001fee77 = t90;
    *(uint8_t*)0x7fff001fee76 = t91;
    *(uint8_t*)0x7fff001fee75 = t92;
    *(uint8_t*)0x7fff001fee74 = t93;
    *(uint8_t*)0x7fff001fee73 = t94;
    *(uint8_t*)0x7fff001fee72 = t95;
    *(uint8_t*)0x7fff001fee71 = t96;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t97;
    *(uint8_t*)0x7fff001fee96 = t98;
    *(uint8_t*)0x7fff001fee95 = t99;
    *(uint8_t*)0x7fff001fee94 = t100;
    *(uint8_t*)0x7fff001fee93 = t101;
    *(uint8_t*)0x7fff001fee92 = t102;
    *(uint8_t*)0x7fff001fee91 = t103;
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
    *(uint8_t*)0x7fff001feecf = t104;
    *(uint8_t*)0x7fff001feece = t105;
    *(uint8_t*)0x7fff001feecd = t106;
    *(uint8_t*)0x7fff001feecc = t107;
    *(uint8_t*)0x7fff001feecb = t108;
    *(uint8_t*)0x7fff001feeca = t109;
    *(uint8_t*)0x7fff001feec9 = t110;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t111;
    *(uint8_t*)0x7fff001fee26 = t112;
    *(uint8_t*)0x7fff001fee25 = t113;
    *(uint8_t*)0x7fff001fee24 = t114;
    *(uint8_t*)0x7fff001fee23 = t115;
    *(uint8_t*)0x7fff001fee22 = t116;
    *(uint8_t*)0x7fff001fee21 = t117;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t118;
    *(uint8_t*)0x7fff001fef2e = t119;
    *(uint8_t*)0x7fff001fef2d = t120;
    *(uint8_t*)0x7fff001fef2c = t121;
    *(uint8_t*)0x7fff001fef2b = t122;
    *(uint8_t*)0x7fff001fef2a = t123;
    *(uint8_t*)0x7fff001fef29 = t124;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t125;
    *(uint8_t*)0x7fff001fef3e = t126;
    *(uint8_t*)0x7fff001fef3d = t127;
    *(uint8_t*)0x7fff001fef3c = t128;
    *(uint8_t*)0x7fff001fef3b = t129;
    *(uint8_t*)0x7fff001fef3a = t130;
    *(uint8_t*)0x7fff001fef39 = t131;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t132;
    *(uint8_t*)0x7fff001fef46 = t133;
    *(uint8_t*)0x7fff001fef45 = t134;
    *(uint8_t*)0x7fff001fef44 = t135;
    *(uint8_t*)0x7fff001fef43 = t136;
    *(uint8_t*)0x7fff001fef42 = t137;
    *(uint8_t*)0x7fff001fef41 = t138;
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
    *(uint8_t*)0x7fff001fef67 = t139;
    *(uint8_t*)0x7fff001fef66 = t140;
    *(uint8_t*)0x7fff001fef65 = t141;
    *(uint8_t*)0x7fff001fef64 = t142;
    *(uint8_t*)0x7fff001fef63 = t143;
    *(uint8_t*)0x7fff001fef62 = t144;
    *(uint8_t*)0x7fff001fef61 = t145;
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
    *(uint8_t*)0x7fff001fef97 = t146;
    *(uint8_t*)0x7fff001fef96 = t147;
    *(uint8_t*)0x7fff001fef95 = t148;
    *(uint8_t*)0x7fff001fef94 = t149;
    *(uint8_t*)0x7fff001fef93 = t150;
    *(uint8_t*)0x7fff001fef92 = t151;
    *(uint8_t*)0x7fff001fef91 = t152;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t153;
    *(uint8_t*)0x7fff001fef9e = t154;
    *(uint8_t*)0x7fff001fef9d = t155;
    *(uint8_t*)0x7fff001fef9c = t156;
    *(uint8_t*)0x7fff001fef9b = t157;
    *(uint8_t*)0x7fff001fef9a = t158;
    *(uint8_t*)0x7fff001fef99 = t159;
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
    *(uint8_t*)0x7fff001fefb7 = t160;
    *(uint8_t*)0x7fff001fefb6 = t161;
    *(uint8_t*)0x7fff001fefb5 = t162;
    *(uint8_t*)0x7fff001fefb4 = t163;
    *(uint8_t*)0x7fff001fefb3 = t164;
    *(uint8_t*)0x7fff001fefb2 = t165;
    *(uint8_t*)0x7fff001fefb1 = t166;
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

    // 0x14041bc42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410ea339: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410ea34a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14197f760: push rbp
    *(uint8_t*)0x7fff001fee37 = t139;
    *(uint8_t*)0x7fff001fee36 = t140;
    *(uint8_t*)0x7fff001fee35 = t141;
    *(uint8_t*)0x7fff001fee34 = t142;
    *(uint8_t*)0x7fff001fee33 = t143;
    *(uint8_t*)0x7fff001fee32 = t144;
    *(uint8_t*)0x7fff001fee31 = t145;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14197f76f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xc6;
    *(uint8_t*)0x7fff001fed96 = 0xb0;
    *(uint8_t*)0x7fff001fed95 = 0x34;
    *(uint8_t*)0x7fff001fed94 = 0x20;
    *(uint8_t*)0x7fff001fed93 = 0x31;
    *(uint8_t*)0x7fff001fed92 = 0x72;
    *(uint8_t*)0x7fff001fed91 = 0xde;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14197f77b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t167;
    *(uint8_t*)0x7fff001fed46 = t168;
    *(uint8_t*)0x7fff001fed45 = t169;
    *(uint8_t*)0x7fff001fed44 = t170;
    *(uint8_t*)0x7fff001fed43 = t171;
    *(uint8_t*)0x7fff001fed42 = t172;
    *(uint8_t*)0x7fff001fed41 = t173;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x14197f787: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t174;
    *(uint8_t*)0x7fff001fed06 = t175;
    *(uint8_t*)0x7fff001fed05 = t176;
    *(uint8_t*)0x7fff001fed04 = t177;
    *(uint8_t*)0x7fff001fed03 = t178;
    *(uint8_t*)0x7fff001fed02 = t179;
    *(uint8_t*)0x7fff001fed01 = t180;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x14197f7b5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xde173c3ff1c88e59;

    // 0x14197f7b8: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14197f7c9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xde173c3ff1c88e5a;

    // 0x14197f7f8: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2911;

    // 0x14197f811: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t181;
    *(uint8_t*)0x7fff001fede6 = t182;
    *(uint8_t*)0x7fff001fede5 = t183;
    *(uint8_t*)0x7fff001fede4 = t184;
    *(uint8_t*)0x7fff001fede3 = t185;
    *(uint8_t*)0x7fff001fede2 = t186;
    *(uint8_t*)0x7fff001fede1 = t187;
    *(uint64_t*)0x7fff001fede0 = v2946;

    // 0x14197f81d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t188;
    *(uint8_t*)0x7fff001fed36 = t189;
    *(uint8_t*)0x7fff001fed35 = t190;
    *(uint8_t*)0x7fff001fed34 = t191;
    *(uint8_t*)0x7fff001fed33 = t192;
    *(uint8_t*)0x7fff001fed32 = t193;
    *(uint8_t*)0x7fff001fed31 = t194;
    *(uint64_t*)0x7fff001fed30 = v2959;

    // 0x14197f82c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2972;

    // 0x14197f83b: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2985;

    // 0x14197f84a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2998;

    // 0x14197f859: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t195;
    *(uint8_t*)0x7fff001fed16 = t196;
    *(uint8_t*)0x7fff001fed15 = t197;
    *(uint8_t*)0x7fff001fed14 = t198;
    *(uint8_t*)0x7fff001fed13 = t199;
    *(uint8_t*)0x7fff001fed12 = t200;
    *(uint8_t*)0x7fff001fed11 = t201;
    *(uint64_t*)0x7fff001fed10 = v3011;

    // 0x14197f868: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3024;

    // 0x14197f87c: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t202;
    *(uint8_t*)0x7fff001fecde = t203;
    *(uint8_t*)0x7fff001fecdd = t204;
    *(uint8_t*)0x7fff001fecdc = t205;
    *(uint8_t*)0x7fff001fecdb = t206;
    *(uint8_t*)0x7fff001fecda = t207;
    *(uint8_t*)0x7fff001fecd9 = t208;
    *(uint64_t*)0x7fff001fecd8 = v3039;

    // 0x14197f88b: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t209;
    *(uint8_t*)0x7fff001fed3e = t210;
    *(uint8_t*)0x7fff001fed3d = t211;
    *(uint8_t*)0x7fff001fed3c = t212;
    *(uint8_t*)0x7fff001fed3b = t213;
    *(uint8_t*)0x7fff001fed3a = t214;
    *(uint8_t*)0x7fff001fed39 = t215;
    *(uint64_t*)0x7fff001fed38 = v3052;

    // 0x14197f89a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t216;
    *(uint8_t*)0x7fff001feda6 = t217;
    *(uint8_t*)0x7fff001feda5 = t218;
    *(uint8_t*)0x7fff001feda4 = t219;
    *(uint8_t*)0x7fff001feda3 = t220;
    *(uint8_t*)0x7fff001feda2 = t221;
    *(uint8_t*)0x7fff001feda1 = t222;
    *(uint64_t*)0x7fff001feda0 = v3065;

    // 0x14197f8a9: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t223;
    *(uint8_t*)0x7fff001fecd6 = t224;
    *(uint8_t*)0x7fff001fecd5 = t225;
    *(uint8_t*)0x7fff001fecd4 = t226;
    *(uint8_t*)0x7fff001fecd3 = t227;
    *(uint8_t*)0x7fff001fecd2 = t228;
    *(uint8_t*)0x7fff001fecd1 = t229;
    *(uint64_t*)0x7fff001fecd0 = v3078;

    // 0x14197f8ba: mov dword ptr [rdi + rdx], r10d
    *(uint8_t*)0x7fff001ff053 = t230;
    *(uint8_t*)0x7fff001ff052 = t231;
    *(uint8_t*)0x7fff001ff051 = t232;
    *(uint8_t*)0x7fff001ff050 = t233;
    *(uint32_t*)0x7fff001ff050 = t234;

    // 0x14197f8f2: mov qword ptr [rdi + rdx], r10
    *(uint8_t*)0x7fff001ff04f = t235;
    *(uint8_t*)0x7fff001ff04e = t236;
    *(uint8_t*)0x7fff001ff04d = t237;
    *(uint8_t*)0x7fff001ff04c = t238;
    *(uint8_t*)0x7fff001ff04b = t230;
    *(uint8_t*)0x7fff001ff04a = t231;
    *(uint8_t*)0x7fff001ff049 = t232;
    *(uint64_t*)0x7fff001ff048 = v3037;

    // 0x14197f950: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x77dc67f2119a54c0;

    // 0x14197f960: mov dword ptr [r9 + rdi], r10d
    *(uint8_t*)0x7fff001ff02b = t230;
    *(uint8_t*)0x7fff001ff02a = t231;
    *(uint8_t*)0x7fff001ff029 = t232;
    *(uint8_t*)0x7fff001ff028 = t233;
    *(uint32_t*)0x7fff001ff028 = t234;

    // 0x14197f99e: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t235;
    *(uint8_t*)0x7fff001fece6 = t236;
    *(uint8_t*)0x7fff001fece5 = t237;
    *(uint8_t*)0x7fff001fece4 = t238;
    *(uint8_t*)0x7fff001fece3 = t230;
    *(uint8_t*)0x7fff001fece2 = t231;
    *(uint8_t*)0x7fff001fece1 = t232;
    *(uint64_t*)0x7fff001fece0 = v3037;

    // 0x14197f9c6: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff027 = t239;
    *(uint8_t*)0x7fff001ff026 = t240;
    *(uint8_t*)0x7fff001ff025 = t241;
    *(uint8_t*)0x7fff001ff024 = t242;
    *(uint8_t*)0x7fff001ff023 = t243;
    *(uint8_t*)0x7fff001ff022 = t244;
    *(uint8_t*)0x7fff001ff021 = t245;
    *(uint64_t*)0x7fff001ff020 = v3377;

    // 0x14197fa0c: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x28;
    *(uint32_t*)0x7fff001ff040 = 0x28;

    // 0x14197fa37: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x14197fa56: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x14197fa9f: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x3;
    *(uint32_t*)0x7fff001ff030 = 0x3;

    // 0x14197fba3: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3872;

    // 0x14197fbb2: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3889;

    // 0x14197fbc1: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3906;

    // 0x14197fbd0: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3923;

    // 0x14197fbdc: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3940;

    // 0x14197fbe8: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3957;

    // 0x14197fbfa: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3976;

    // 0x14197fc1e: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3592;

    // 0x14197fc30: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xba9af8938a5b2c2f;

    // 0x14197fc33: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14197fc44: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xba9af8938a5b2c30;

    // 0x14197fc72: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4064;

    // 0x14197fca4: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3974;

    // 0x14197fd17: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4314;

    // 0x14197fd32: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4196;

    // 0x14197fe42: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4663;

    // 0x14197fe8f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x11f238e1b2f3cd3e;

    // 0x14197fea0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4774;

    // 0x14197fed4: mov ecx, edx
    *(bytes<0>*)<sym> = t246;

    // 0x14197feff: mov ecx, edx
    *(bytes<0>*)<sym> = t247;

    // 0x14197ff35: mov ecx, edx
    *(bytes<0>*)<sym> = t248;

    // 0x14197ff4a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t249;
    *(uint8_t*)0x7fff001fed6e = t250;
    *(uint8_t*)0x7fff001fed6d = t251;
    *(uint8_t*)0x7fff001fed6c = t252;
    *(uint8_t*)0x7fff001fed6b = t253;
    *(uint8_t*)0x7fff001fed6a = t254;
    *(uint8_t*)0x7fff001fed69 = t255;
    *(uint64_t*)0x7fff001fed68 = v4979;

    // 0x14197ff68: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t256;
    *(uint8_t*)0x7fff001fed66 = t257;
    *(uint8_t*)0x7fff001fed65 = t258;
    *(uint8_t*)0x7fff001fed64 = t259;
    *(uint8_t*)0x7fff001fed63 = t260;
    *(uint8_t*)0x7fff001fed62 = t261;
    *(uint8_t*)0x7fff001fed61 = t262;
    *(uint64_t*)0x7fff001fed60 = v5019;

    // 0x14197ff7c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xf2;

    // 0x14197ff89: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5060;

    // 0x14197ffcb: mov ecx, ebx
    *(bytes<0>*)<sym> = t263;

    // 0x14197ffed: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t264;
    *(uint8_t*)0x7fff001fed76 = t265;
    *(uint8_t*)0x7fff001fed75 = t266;
    *(uint8_t*)0x7fff001fed74 = t267;
    *(uint8_t*)0x7fff001fed73 = t268;
    *(uint8_t*)0x7fff001fed72 = t269;
    *(uint8_t*)0x7fff001fed71 = t270;
    *(uint64_t*)0x7fff001fed70 = v5177;

    // 0x141980005: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5201;

    // 0x14198002c: mov ecx, edx
    *(bytes<0>*)<sym> = t271;

    // 0x14198003b: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t272;
    *(uint8_t*)0x7fff001fed56 = t273;
    *(uint8_t*)0x7fff001fed55 = t274;
    *(uint8_t*)0x7fff001fed54 = t275;
    *(uint8_t*)0x7fff001fed53 = t276;
    *(uint8_t*)0x7fff001fed52 = t277;
    *(uint8_t*)0x7fff001fed51 = t278;
    *(uint64_t*)0x7fff001fed50 = v5277;

    // 0x14198004b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x14198013e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5586;

    // 0x14198014c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5599;

    // 0x141980198: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf1a0117712d4ef98;

    // 0x1419801d3: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5761;

    // 0x1419801e1: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xee;
    *(uint8_t*)0x7fff001fed5e = 0x54;
    *(uint8_t*)0x7fff001fed5d = 0xc9;
    *(uint8_t*)0x7fff001fed5c = 0xc6;
    *(uint8_t*)0x7fff001fed5b = 0xf6;
    *(uint8_t*)0x7fff001fed5a = 0xd7;
    *(uint8_t*)0x7fff001fed59 = 0x11;
    *(uint64_t*)0x7fff001fed58 = v5792;

    // 0x1419801ee: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5346;

    // 0x14198022a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x43;
    *(uint8_t*)0x7fff001fedbe = 0x1c;
    *(uint8_t*)0x7fff001fedbd = 0x18;
    *(uint8_t*)0x7fff001fedbc = 0x7c;
    *(uint8_t*)0x7fff001fedbb = 0xa6;
    *(uint8_t*)0x7fff001fedba = 0x71;
    *(uint8_t*)0x7fff001fedb9 = 0xe0;
    *(uint64_t*)0x7fff001fedb8 = v5565;

    // 0x14198033b: mov qword ptr [rcx + rsi], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6180;

    // 0x141980356: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6694e4189dde706c;

    // 0x1419803a0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xed;
    *(uint8_t*)0x7fff001fedee = 0xd8;
    *(uint8_t*)0x7fff001feded = 0xed;
    *(uint8_t*)0x7fff001fedec = 0x4e;
    *(uint8_t*)0x7fff001fedeb = 0x5b;
    *(uint8_t*)0x7fff001fedea = 0x5e;
    *(uint8_t*)0x7fff001fede9 = 0xed;
    *(uint64_t*)0x7fff001fede8 = v6300;

    // 0x1419803cf: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6241;

    // 0x141980411: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6442;

    // 0x14198041c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6464;

    // 0x14198043c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t279;
    *(uint8_t*)0x7fff001fedce = t280;
    *(uint8_t*)0x7fff001fedcd = t281;
    *(uint8_t*)0x7fff001fedcc = t282;
    *(uint8_t*)0x7fff001fedcb = t283;
    *(uint8_t*)0x7fff001fedca = t284;
    *(uint8_t*)0x7fff001fedc9 = t285;
    *(uint64_t*)0x7fff001fedc8 = v6511;

    // 0x141980460: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6576;

    // 0x141980496: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v6652;

    // 0x1419804af: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t286;
    *(uint8_t*)0x7fff001fedc6 = t287;
    *(uint8_t*)0x7fff001fedc5 = t288;
    *(uint8_t*)0x7fff001fedc4 = t289;
    *(uint8_t*)0x7fff001fedc3 = t290;
    *(uint8_t*)0x7fff001fedc2 = t291;
    *(uint8_t*)0x7fff001fedc1 = t292;
    *(uint64_t*)0x7fff001fedc0 = v6687;

    // 0x1419805b0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x26;
    *(uint8_t*)0x7fff001fee0e = 0x5e;
    *(uint8_t*)0x7fff001fee0d = 0xe6;
    *(uint8_t*)0x7fff001fee0c = 0x31;
    *(uint8_t*)0x7fff001fee0b = 0xd0;
    *(uint8_t*)0x7fff001fee0a = 0x70;
    *(uint8_t*)0x7fff001fee09 = 0x12;
    *(uint64_t*)0x7fff001fee08 = v6964;

    // 0x1419805d8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0x76;
    *(uint8_t*)0x7fff001fee1d = 0xe2;
    *(uint8_t*)0x7fff001fee1c = 0x6a;
    *(uint8_t*)0x7fff001fee1b = 0x94;
    *(uint8_t*)0x7fff001fee1a = 0xef;
    *(uint8_t*)0x7fff001fee19 = 0xae;
    *(uint64_t*)0x7fff001fee18 = v6999;

    // 0x1419805e3: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xbf;
    *(uint8_t*)0x7fff001fee46 = 0x76;
    *(uint8_t*)0x7fff001fee45 = 0xe2;
    *(uint8_t*)0x7fff001fee44 = 0x6a;
    *(uint8_t*)0x7fff001fee43 = 0x94;
    *(uint8_t*)0x7fff001fee42 = 0xef;
    *(uint8_t*)0x7fff001fee41 = 0xae;
    *(uint64_t*)0x7fff001fee40 = v6999;

    // 0x1419805e7: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v6628;

    // 0x1419805ec: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
    *(uint64_t*)0x7fff001fee70 = v6761;

    // 0x1419805f5: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7047;

    // 0x1419805fe: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
    *(uint64_t*)0x7fff001fee90 = v7060;

    // 0x141980607: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
    *(uint64_t*)0x7fff001feec8 = v7073;

    // 0x14198060f: mov qword ptr [r12 + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6821;

    // 0x141980617: mov qword ptr [r12 + 0xe0], r11
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6829;

    // 0x14198061f: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v6902;

    // 0x141980669: movzx edx, r11b
    *(bytes<0>*)<sym> = t314;
    *(bytes<0>*)<sym> = t315;

    // 0x1419806ad: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t316;
    *(uint8_t*)0x7fff001fef36 = t317;
    *(uint8_t*)0x7fff001fef35 = t318;
    *(uint8_t*)0x7fff001fef34 = t319;
    *(uint8_t*)0x7fff001fef33 = t320;
    *(uint8_t*)0x7fff001fef32 = t321;
    *(uint8_t*)0x7fff001fef31 = t322;
    *(uint64_t*)0x7fff001fef30 = v7260;

    // 0x1419806cd: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t323;
    *(uint8_t*)0x7fff001fef3e = t324;
    *(uint8_t*)0x7fff001fef3d = t325;
    *(uint8_t*)0x7fff001fef3c = t326;
    *(uint8_t*)0x7fff001fef3b = t327;
    *(uint8_t*)0x7fff001fef3a = t328;
    *(uint8_t*)0x7fff001fef39 = t329;
    *(uint64_t*)0x7fff001fef38 = v7295;

    // 0x14198070e: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
    *(uint64_t*)0x7fff001fef60 = v7385;

    // 0x141980727: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v7418;

    // 0x141980747: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
    *(uint64_t*)0x7fff001fef98 = v7453;

    // 0x1419807b7: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x10;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7581;

    // 0x141980827: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xf0;
    *(uint8_t*)0x7fff001fefde = 0xf0;
    *(uint8_t*)0x7fff001fefdd = 0x62;
    *(uint8_t*)0x7fff001fefdc = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0xf8;
    *(uint8_t*)0x7fff001fefda = 0xe8;
    *(uint8_t*)0x7fff001fefd9 = 0x37;
    *(uint64_t*)0x7fff001fefd8 = v7704;

    // 0x141980849: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x6c;
    *(uint8_t*)0x7fff001fefe6 = 0x9b;
    *(uint8_t*)0x7fff001fefe5 = 0xc6;
    *(uint8_t*)0x7fff001fefe4 = 0x1b;
    *(uint8_t*)0x7fff001fefe3 = 0xdd;
    *(uint8_t*)0x7fff001fefe2 = 0x78;
    *(uint8_t*)0x7fff001fefe1 = 0x37;
    *(uint64_t*)0x7fff001fefe0 = v7734;

    // 0x14198087e: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x42;
    *(uint8_t*)0x7fff001fefe9 = 0x25;
    *(uint64_t*)0x7fff001fefe8 = v7787;

    // 0x1404446d4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1404446d9;

    // 0x1404446e1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1404446e5;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;
```
