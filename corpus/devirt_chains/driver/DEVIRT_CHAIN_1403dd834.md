# Devirtualized pseudocode — chain driver_1403dd834

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dd834` |
| seed | `0x96d8f961dbb2d570` |
| insns_emulated | `3509` |
| expected_insns | `905` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc776ea9533c5d72b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 871 |
| raw mem_writes | 6047 |
| stmts after lifting | 1918 |
| constant-only writes before fold | 1103 |
| constant-only writes after fold  | 1103 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 589 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0xc776ea9533c5c34f
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc776ea9533c5d72d
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v2943 + v2935)
    t3 = (v3042 - v2931)
    t4 = (v3057 + v3035)
    t5 = (v3065 - v2968)
    t6 = (v3073 - v2995)
    t7 = (v3089 + v3081)
    t8 = (v3993 - v3989)
    t9 = (v4955 ^ v4953)
   t10 = (v4957 * v4953)
   t11 = (v4968 >> 0x3c)
   t12 = (v4977 >> 0x20)
   t13 = (v4979 >> (zext<64>(extract<7:0>(v4970)) & 0x3f))
   t14 = (v4986 ^ v4964)
   t15 = (v5011 * v4953)
   t16 = (v5024 ^ v5022)
   t17 = (v5026 * v5022)
   t18 = (v5037 >> 0x3c)
   t19 = (v5046 >> 0x20)
   t20 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t21 = (v5055 ^ v5033)
   t22 = (v5062 * v5022)
   t23 = (v5069 ^ v5018)
   t24 = (v5080 ^ v5073)
   t25 = (v5091 ^ v5089)
   t26 = (v5093 * v5089)
   t27 = (v5104 >> 0x3c)
   t28 = (v5113 >> 0x20)
   t29 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
   t30 = (v5122 ^ v5100)
   t31 = (v5129 * v5089)
   t32 = (v5136 ^ v5018)
   t33 = (v5149 ^ v5147)
   t34 = (v5151 * v5147)
   t35 = (v5162 >> 0x3c)
   t36 = (v5171 >> 0x20)
   t37 = (v5173 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
   t38 = (v5187 ^ v5140)
   t39 = (v5189 | v5082)
   t40 = (v5180 ^ v5158)
   t41 = (v5203 * v5147)
   t42 = (v5210 ^ v5018)
   t43 = (v5221 ^ v5214)
   t44 = (v5223 | v5196)
   t45 = concat(0x0, ((v5284 == 1) ? 0x1 : 0x0))
   t46 = (v5292 ^ v5290)
   t47 = (v5294 * v5290)
   t48 = (v5305 >> 0x3c)
   t49 = (v5314 >> 0x20)
   t50 = (v5316 >> (zext<64>(extract<7:0>(v5307)) & 0x3f))
   t51 = zext<?>(v5330)
   t52 = (v5323 ^ v5301)
   t53 = (v5349 * v5290)
   t54 = (v5356 ^ v5018)
   t55 = (v5386 - v5378)
   t56 = (v5396 + v5388)
   t57 = (v5398 * v5331)
   t58 = (v5406 + v5378)
   t59 = (v5616 - v5410)
   t60 = (v5828 - v5410)
   t61 = (v5846 + v5838)
   t62 = (v5858 ^ v5856)
   t63 = (v5860 * v5856)
   t64 = (v5871 >> 0x3c)
   t65 = (v5880 >> 0x20)
   t66 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
   t67 = (v5889 ^ v5867)
   t68 = (v5905 ^ v5903)
   t69 = (v5907 * v5903)
   t70 = (v5918 >> 0x3c)
   t71 = (v5927 >> 0x20)
   t72 = (v5929 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
   t73 = (v5896 * v5856)
   t74 = (v5936 ^ v5914)
   t75 = (v5947 * v5903)
   t76 = (v5954 ^ v5943)
   t77 = (v5967 ^ v5965)
   t78 = (v5969 * v5965)
   t79 = (v5980 >> 0x3c)
   t80 = (v5989 >> 0x20)
   t81 = (v5991 >> (zext<64>(extract<7:0>(v5982)) & 0x3f))
   t82 = (v6005 ^ v5958)
   t83 = (v5998 ^ v5976)
   t84 = (v6014 * v5965)
   t85 = (v6021 ^ v5943)
   t86 = (v6032 ^ v6025)
   t87 = (v6034 | v6007)
   t88 = (v6050 ^ v6048)
   t89 = (v6052 * v6048)
   t90 = (v6063 >> 0x3c)
   t91 = (v6072 >> 0x20)
   t92 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
   t93 = (v6081 ^ v6059)
   t94 = (v6088 * v6048)
   t95 = (v6095 ^ v5943)
   t96 = (v6106 ^ v6099)
   t97 = (v6142 - v6134)
   t98 = (v6108 | v6041)
   t99 = concat(0x0, ((v6181 == 1) ? 0x1 : 0x0))
  t100 = (v4754 ^ v6185)
  t101 = (v6187 * v6185)
  t102 = (v6198 >> 0x3c)
  t103 = (v6207 >> 0x20)
  t104 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
  t105 = (v6216 ^ v6194)
  t106 = (v6230 * v6185)
  t107 = (v6237 ^ v5943)
  t108 = (v6241 - v5410)
  t109 = (v6280 + v6272)
  t110 = (v6134 + v4715)
  t111 = (v6306 + v6298)
  t112 = (v6379 | v5240)
  t113 = (v6388 * v6381)
  t114 = -(v6396)
  t115 = (v6420 - v6396)
  t116 = (v6390 - v6446)
  t117 = -(v6560)
  t118 = (v6562 * v6381)
  t119 = (v6574 - v6560)
  t120 = (v6570 + v6560)
  t121 = (v6576 - v6570)
  t122 = (v6655 & v6665)
  t123 = (v6644 >> 0x25)
  t124 = zext<?>(v6699)
  t125 = zext<?>(v6715)
  t126 = zext<?>(v6739)
  t127 = (v6740 << 0x25)
  t128 = -(v6755)
  t129 = (v6764 * v6381)
  t130 = (v6776 - v6755)
  t131 = (v6778 - v6772)
  t132 = (v6798 + v6755)
  t133 = (v6857 * v6865)
  t134 = (v6849 + v6867)
  t135 = (v6845 + v6867)
  t136 = (v6873 - v6867)
  t137 = -(v6889)
  t138 = (v7007 * v6381)
  t139 = (v7021 - v7015)
  t140 = (v5821 - v7068)
  t141 = (v7078 + v7070)
  t142 = (v7068 + v4715)
  t143 = (v7098 + v7096)
  t144 = (v7171 * v6865)
  t145 = (v7161 - v7179)
  t146 = (v7191 + v7183)
  t147 = (v7213 + v7205)
  t148 = (v7235 + v7227)
  t149 = (v7257 + v7249)
  t150 = (v7279 + v7179)
  t151 = (v7327 + v7319)
  t152 = (v7329 + v6320)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2947)
  t238 = extract<55:48>(v2947)
  t239 = extract<47:40>(v2947)
  t240 = extract<39:32>(v2947)
  t241 = extract<31:24>(v2947)
  t242 = extract<23:16>(v2947)
  t243 = extract<15:8>(v2947)
  t244 = extract<63:56>(v4728)
  t245 = extract<55:48>(v4728)
  t246 = extract<47:40>(v4728)
  t247 = extract<39:32>(v4728)
  t248 = extract<31:24>(v4728)
  t249 = extract<23:16>(v4728)
  t250 = extract<15:8>(v4728)
  t251 = extract<63:56>(v4741)
  t252 = extract<55:48>(v4741)
  t253 = extract<47:40>(v4741)
  t254 = extract<39:32>(v4741)
  t255 = extract<31:24>(v4741)
  t256 = extract<23:16>(v4741)
  t257 = extract<15:8>(v4741)
  t258 = extract<63:56>(v4756)
  t259 = extract<55:48>(v4756)
  t260 = extract<47:40>(v4756)
  t261 = extract<39:32>(v4756)
  t262 = extract<31:24>(v4756)
  t263 = extract<23:16>(v4756)
  t264 = extract<15:8>(v4756)
  t265 = extract<63:56>(v4769)
  t266 = extract<55:48>(v4769)
  t267 = extract<47:40>(v4769)
  t268 = extract<39:32>(v4769)
  t269 = extract<31:24>(v4769)
  t270 = extract<23:16>(v4769)
  t271 = extract<15:8>(v4769)
  t272 = extract<63:56>(v4782)
  t273 = extract<55:48>(v4782)
  t274 = extract<47:40>(v4782)
  t275 = extract<39:32>(v4782)
  t276 = extract<31:24>(v4782)
  t277 = extract<23:16>(v4782)
  t278 = extract<15:8>(v4782)
  t279 = extract<63:56>(v4795)
  t280 = extract<55:48>(v4795)
  t281 = extract<47:40>(v4795)
  t282 = extract<39:32>(v4795)
  t283 = extract<31:24>(v4795)
  t284 = extract<23:16>(v4795)
  t285 = extract<15:8>(v4795)
  t286 = extract<63:56>(v4808)
  t287 = extract<55:48>(v4808)
  t288 = extract<47:40>(v4808)
  t289 = extract<39:32>(v4808)
  t290 = extract<31:24>(v4808)
  t291 = extract<23:16>(v4808)
  t292 = extract<15:8>(v4808)
  t293 = (extract<31:0>(v5288) & 0x1)
  t294 = extract<63:56>(v5331)
  t295 = extract<55:48>(v5331)
  t296 = extract<47:40>(v5331)
  t297 = extract<39:32>(v5331)
  t298 = extract<31:24>(v5330)
  t299 = extract<23:16>(v5330)
  t300 = extract<15:8>(v5330)
  t301 = extract<63:56>(v5360)
  t302 = extract<55:48>(v5360)
  t303 = extract<47:40>(v5360)
  t304 = extract<39:32>(v5360)
  t305 = extract<31:24>(v5360)
  t306 = extract<23:16>(v5360)
  t307 = extract<15:8>(v5360)
  t308 = extract<63:56>(v6320)
  t309 = extract<55:48>(v6320)
  t310 = extract<47:40>(v6320)
  t311 = extract<39:32>(v6320)
  t312 = extract<31:24>(v6320)
  t313 = extract<23:16>(v6320)
  t314 = extract<15:8>(v6320)
  t315 = extract<63:56>(v6328)
  t316 = extract<55:48>(v6328)
  t317 = extract<47:40>(v6328)
  t318 = extract<39:32>(v6328)
  t319 = extract<31:24>(v6328)
  t320 = extract<23:16>(v6328)
  t321 = extract<15:8>(v6328)
  t322 = extract<63:56>(v6524)
  t323 = extract<55:48>(v6524)
  t324 = extract<47:40>(v6524)
  t325 = extract<39:32>(v6524)
  t326 = extract<31:24>(v6524)
  t327 = extract<23:16>(v6524)
  t328 = extract<15:8>(v6524)
  t329 = extract<63:56>(v6623)
  t330 = extract<55:48>(v6623)
  t331 = extract<47:40>(v6623)
  t332 = extract<39:32>(v6623)
  t333 = extract<31:24>(v6623)
  t334 = extract<23:16>(v6623)
  t335 = extract<15:8>(v6623)
  t336 = extract<31:0>(v6690)
  t337 = (extract<31:0>(v6690) + zext<?>(v6709))
  t338 = (v6715 - (v6699 + zext<?>(v6733)))
  t339 = extract<63:56>(v6806)
  t340 = extract<55:48>(v6806)
  t341 = extract<47:40>(v6806)
  t342 = extract<39:32>(v6806)
  t343 = extract<31:24>(v6806)
  t344 = extract<23:16>(v6806)
  t345 = extract<15:8>(v6806)
  t346 = extract<63:56>(v6967)
  t347 = extract<55:48>(v6967)
  t348 = extract<47:40>(v6967)
  t349 = extract<39:32>(v6967)
  t350 = extract<31:24>(v6967)
  t351 = extract<23:16>(v6967)
  t352 = extract<15:8>(v6967)
  t353 = extract<63:56>(v7049)
  t354 = extract<55:48>(v7049)
  t355 = extract<47:40>(v7049)
  t356 = extract<39:32>(v7049)
  t357 = extract<31:24>(v7049)
  t358 = extract<23:16>(v7049)
  t359 = extract<15:8>(v7049)
  t360 = extract<63:56>(v7114)
  t361 = extract<55:48>(v7114)
  t362 = extract<47:40>(v7114)
  t363 = extract<39:32>(v7114)
  t364 = extract<31:24>(v7114)
  t365 = extract<23:16>(v7114)
  t366 = extract<15:8>(v7114)
  t367 = extract<7:0>(v7405)
  t368 = (0x2 * extract<7:0>(v7405))
  t369 = (0x3 * extract<7:0>(v7405))
  t370 = (0x4 * extract<7:0>(v7405))
  t371 = (0x5 * extract<7:0>(v7405))
  t372 = (0x6 * extract<7:0>(v7405))
  t373 = (0x7 * extract<7:0>(v7405))
  t374 = (0x8 * extract<7:0>(v7405))
  t375 = (0x9 * extract<7:0>(v7405))
  t376 = (0xa * extract<7:0>(v7405))
  t377 = (0xb * extract<7:0>(v7405))
  t378 = (0xc * extract<7:0>(v7405))
  t379 = (0xd * extract<7:0>(v7405))
  t380 = (0xe * extract<7:0>(v7405))
  t381 = (0xf * extract<7:0>(v7405))
  t382 = (0x10 * extract<7:0>(v7405))
  t383 = (0x11 * extract<7:0>(v7405))
  t384 = (0x12 * extract<7:0>(v7405))
  t385 = (0x13 * extract<7:0>(v7405))
  t386 = (0x14 * extract<7:0>(v7405))
  t387 = (0x15 * extract<7:0>(v7405))
  t388 = (0x16 * extract<7:0>(v7405))
  t389 = (0x17 * extract<7:0>(v7405))
  t390 = (0x18 * extract<7:0>(v7405))
  t391 = (0x19 * extract<7:0>(v7405))
  t392 = (0x1a * extract<7:0>(v7405))
  t393 = (0x1b * extract<7:0>(v7405))
  t394 = (0x1c * extract<7:0>(v7405))
  t395 = (0x1d * extract<7:0>(v7405))
  t396 = (0x1e * extract<7:0>(v7405))
  t397 = (0x1f * extract<7:0>(v7405))
  t398 = (0x20 * extract<7:0>(v7405))
  t399 = (0x21 * extract<7:0>(v7405))
  t400 = (0x22 * extract<7:0>(v7405))
  t401 = (0x23 * extract<7:0>(v7405))
  t402 = (0x24 * extract<7:0>(v7405))
  t403 = (0x25 * extract<7:0>(v7405))
  t404 = (0x26 * extract<7:0>(v7405))
  t405 = (0x27 * extract<7:0>(v7405))
  t406 = (0x28 * extract<7:0>(v7405))
  t407 = (0x29 * extract<7:0>(v7405))
  t408 = (0x2a * extract<7:0>(v7405))
  t409 = (0x2b * extract<7:0>(v7405))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f2ea6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fc63fe: mov rbp, rsp
    rbp = v2770;

    // 0x140fc6408: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140fc6410: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140fc6432: setb r15b
    r15 = t1;

    // 0x140fc6449: mov r9, rsi
    r9 = v2834;

    // 0x140fc6453: mov rsi, rcx
    rsi = v2838;

    // 0x140fc6459: mov rdx, rsi
    rdx = v2842;

    // 0x140fc646c: imul rdi, r9
    rdi = v2862;

    // 0x140fc6470: mov r10, r9
    r10 = v2836;

    // 0x140fc6491: mov rdi, r8
    rdi = v2792;

    // 0x140fc64a1: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140fc64a6: mov r14, r12
    r14 = v2673;

    // 0x140fc64a9: add rax, r9
    rax = t2;

    // 0x140fc64cd: mov rsi, rdx
    rsi = v2985;

    // 0x140fc64d0: imul rsi, r10
    rsi = v2993;

    // 0x140fc64d4: mov r12, r10
    r12 = v2874;

    // 0x140fc64ef: mov rbx, r10
    rbx = v3029;

    // 0x140fc64ff: mov r10, qword ptr [r14 + 0x120]
    r10 = v2057;

    // 0x140fc6506: mov rax, r14
    rax = v2945;

    // 0x140fc6510: sub r10, rdi
    r10 = t3;

    // 0x140fc6513: add r10, r8
    r10 = t4;

    // 0x140fc6516: sub r10, r13
    r10 = t5;

    // 0x140fc6519: sub r10, rsi
    r10 = t6;

    // 0x140fc6526: add r8, r10
    r8 = t7;

    // 0x140fc652d: mov r14, rbx
    r14 = v3031;

    // 0x140fc654b: sub rdx, r8
    rdx = v3124;

    // 0x140fc654e: add r13, r8
    r13 = v3140;

    // 0x140fc6559: add r13, rdx
    r13 = v3156;

    // 0x140fc656d: mov r13, rax
    r13 = v3044;

    // 0x140fc6574: mov rdx, qword ptr [rax + 0xa8]
    rdx = v2315;

    // 0x140fc6592: or r15b, r14b
    r15 = t1;

    // 0x140fc659d: add rdi, rsi
    rdi = v3222;

    // 0x140fc65f0: imul rsi, r12
    rsi = v3360;

    // 0x140fc6628: sub rax, rcx
    rax = v3420;

    // 0x140fc663b: add rsi, rcx
    rsi = v3446;

    // 0x140fc663e: mov r10, rsi
    r10 = v3454;

    // 0x140fc6645: mov rdi, qword ptr [r13 + 0xf0]
    rdi = v2406;

    // 0x140fc664c: mov rsi, rdi
    rsi = v3468;

    // 0x140fc665d: mov rax, rsi
    rax = v3472;

    // 0x140fc6663: mov rcx, rax
    rcx = v3483;

    // 0x140fc6666: add r10, r8
    r10 = v3462;

    // 0x140fc6698: add rax, rcx
    rax = v3488;

    // 0x140fc66cb: mov rcx, rax
    rcx = v3562;

    // 0x140fc66d6: mov r14, rax
    r14 = v3562;

    // 0x140fc670d: mov r10, rax
    r10 = v3562;

    // 0x140fc676a: mov r8, rax
    r8 = v3918;

    // 0x140fc6778: mov rax, rdi
    rax = v3468;

    // 0x140fc67a8: add rcx, rsi
    rcx = v3960;

    // 0x140fc67af: imul rdi, qword ptr [rbp - 8]
    rdi = v3987;

    // 0x140fc67b4: mov r12, qword ptr [rbp - 0x48]
    r12 = v2947;

    // 0x140fc67b8: sub r12, rdi
    r12 = t8;

    // 0x140fc67e5: mov r14, rcx
    r14 = v3979;

    // 0x140fc67ec: mov r11, rcx
    r11 = v3979;

    // 0x140fc682f: mov r13, rcx
    r13 = v3979;

    // 0x140fc68ab: sub r9, r12
    r9 = v4390;

    // 0x140fc68ae: add rdi, r12
    rdi = v4398;

    // 0x140fc68c8: mov r13, qword ptr [rbp - 0x58]
    r13 = v3468;

    // 0x140fc68cc: mov rdi, r13
    rdi = v4434;

    // 0x140fc68cf: xor rdi, rdx
    rdi = v4432;

    // 0x140fc68d6: mov rcx, rdi
    rcx = v4445;

    // 0x140fc68dd: mov rsi, rdi
    rsi = v4445;

    // 0x140fc68ec: add rax, r9
    rax = v4424;

    // 0x140fc6900: mov r8, r13
    r8 = v4434;

    // 0x140fc6903: xor r8, rdx
    r8 = v4497;

    // 0x140fc690a: mov rcx, r8
    rcx = v4508;

    // 0x140fc6911: mov rdi, r8
    rdi = v4508;

    // 0x140fc692f: mov r10, r13
    r10 = v4434;

    // 0x140fc6932: xor r10, r9
    r10 = v4555;

    // 0x140fc6939: mov rcx, r10
    rcx = v4566;

    // 0x140fc6940: mov r8, r10
    r8 = v4566;

    // 0x140fc696b: mov r9, r13
    r9 = v4434;

    // 0x140fc696e: xor r9, rsi
    r9 = v4623;

    // 0x140fc6975: mov rcx, r9
    rcx = v4634;

    // 0x140fc697c: mov r10, r9
    r10 = v4634;

    // 0x140fc69b0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3044;

    // 0x140fc69b4: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x140fc69bb: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x140fc69c3: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x140fc69ce: mov rbx, qword ptr [rcx + 0x88]
    rbx = v2058;

    // 0x140fc69d5: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x140fc69e3: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x140fc69f1: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x140fc69ff: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x140fc6a0a: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x140fc6a22: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2884;

    // 0x140fc6a38: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3179;

    // 0x140fc6a52: mov r9, r13
    r9 = v4434;

    // 0x140fc6a55: xor r9, rsi
    r9 = v4857;

    // 0x140fc6a5c: mov rcx, r9
    rcx = v4868;

    // 0x140fc6a63: mov r11, r9
    r11 = v4868;

    // 0x140fc6a77: mov r10, qword ptr [rbp - 0x68]
    r10 = v3302;

    // 0x140fc6a7b: mov r14, qword ptr [rbp - 0x20]
    r14 = v3272;

    // 0x140fc6aa0: mov r10, rsi
    r10 = v4949;

    // 0x140fc6aad: mov r9, rbx
    r9 = v4754;

    // 0x140fc6ab0: xor r9, rsi
    r9 = t9;

    // 0x140fc6ab3: imul r9, rsi
    r9 = t10;

    // 0x140fc6ab7: mov rcx, r9
    rcx = v4964;

    // 0x140fc6aba: shr rcx, 0x3c
    rcx = t11;

    // 0x140fc6abe: mov rdi, r9
    rdi = v4964;

    // 0x140fc6ac1: shr rdi, 0x20
    rdi = t12;

    // 0x140fc6ac5: shr rdi, cl
    rdi = t13;

    // 0x140fc6ad2: xor rdi, r9
    rdi = t14;

    // 0x140fc6ad5: imul rdi, rsi
    rdi = t15;

    // 0x140fc6ae3: mov r8, rbx
    r8 = v4754;

    // 0x140fc6ae6: xor r8, rsi
    r8 = t16;

    // 0x140fc6ae9: imul r8, rsi
    r8 = t17;

    // 0x140fc6aed: mov rcx, r8
    rcx = v5033;

    // 0x140fc6af0: shr rcx, 0x3c
    rcx = t18;

    // 0x140fc6af4: mov r9, r8
    r9 = v5033;

    // 0x140fc6af7: shr r9, 0x20
    r9 = t19;

    // 0x140fc6afb: shr r9, cl
    r9 = t20;

    // 0x140fc6afe: xor r9, r8
    r9 = t21;

    // 0x140fc6b01: imul r9, rsi
    r9 = t22;

    // 0x140fc6b05: xor r9, rdi
    r9 = t23;

    // 0x140fc6b12: xor rsi, r9
    rsi = t24;

    // 0x140fc6b1f: mov r11, rbx
    r11 = v4754;

    // 0x140fc6b22: xor r11, r9
    r11 = t25;

    // 0x140fc6b25: imul r11, r9
    r11 = t26;

    // 0x140fc6b29: mov rcx, r11
    rcx = v5100;

    // 0x140fc6b2c: shr rcx, 0x3c
    rcx = t27;

    // 0x140fc6b30: mov r8, r11
    r8 = v5100;

    // 0x140fc6b33: shr r8, 0x20
    r8 = t28;

    // 0x140fc6b37: shr r8, cl
    r8 = t29;

    // 0x140fc6b3a: xor r8, r11
    r8 = t30;

    // 0x140fc6b3d: imul r8, r9
    r8 = t31;

    // 0x140fc6b41: xor r8, rdi
    r8 = t32;

    // 0x140fc6b4e: mov r11, rbx
    r11 = v4754;

    // 0x140fc6b51: xor r11, r9
    r11 = t33;

    // 0x140fc6b54: imul r11, r9
    r11 = t34;

    // 0x140fc6b58: mov rcx, r11
    rcx = v5158;

    // 0x140fc6b5b: shr rcx, 0x3c
    rcx = t35;

    // 0x140fc6b5f: mov r14, r11
    r14 = v5158;

    // 0x140fc6b62: shr r14, 0x20
    r14 = t36;

    // 0x140fc6b66: shr r14, cl
    r14 = t37;

    // 0x140fc6b73: xor rcx, r8
    rcx = t38;

    // 0x140fc6b76: or rcx, rsi
    rcx = t39;

    // 0x140fc6b79: xor r14, r11
    r14 = t40;

    // 0x140fc6b7c: imul r14, r9
    r14 = t41;

    // 0x140fc6b80: xor r14, rdi
    r14 = t42;

    // 0x140fc6b8d: xor r8, r14
    r8 = t43;

    // 0x140fc6b94: mov r10, qword ptr [rbp - 0x50]
    r10 = v2794;

    // 0x140fc6b9b: mov r11, qword ptr [rbp - 8]
    r11 = v2874;

    // 0x140fc6bb0: sub rsi, rdx
    rsi = v5258;

    // 0x140fc6bb3: imul rsi, r9
    rsi = v5260;

    // 0x140fc6bba: or r8, rcx
    r8 = t44;

    // 0x140fc6bbd: sete r9b
    r9 = t45;

    // 0x140fc6bc1: mov r14, r9
    r14 = v5286;

    // 0x140fc6bce: mov r9, rbx
    r9 = v4754;

    // 0x140fc6bd1: xor r9, r8
    r9 = t46;

    // 0x140fc6bd4: imul r9, r8
    r9 = t47;

    // 0x140fc6bd8: mov rcx, r9
    rcx = v5301;

    // 0x140fc6bdb: shr rcx, 0x3c
    rcx = t48;

    // 0x140fc6bdf: mov r15, r9
    r15 = v5301;

    // 0x140fc6be2: shr r15, 0x20
    r15 = t49;

    // 0x140fc6be6: shr r15, cl
    r15 = t50;

    // 0x140fc6be9: and r14d, r11d
    r14 = t51;

    // 0x140fc6bf0: xor r15, r9
    r15 = t52;

    // 0x140fc6bf3: imul r15, r8
    r15 = t53;

    // 0x140fc6bf7: xor r15, rdi
    r15 = t54;

    // 0x140fc6c01: add rsi, rdx
    rsi = v5268;

    // 0x140fc6c04: mov rcx, r15
    rcx = v5360;

    // 0x140fc6c07: sub rcx, rsi
    rcx = t55;

    // 0x140fc6c14: add r12, rcx
    r12 = t56;

    // 0x140fc6c17: imul r12, r14
    r12 = t57;

    // 0x140fc6c1b: add r12, rsi
    r12 = t58;

    // 0x140fc6c28: mov r14, r13
    r14 = v4434;

    // 0x140fc6c2b: mov rdx, r13
    rdx = v4434;

    // 0x140fc6c2e: xor rdx, rdi
    rdx = v5418;

    // 0x140fc6c35: mov rcx, rdx
    rcx = v5431;

    // 0x140fc6c3c: mov rsi, rdx
    rsi = v5431;

    // 0x140fc6c53: mov r9, r13
    r9 = v4434;

    // 0x140fc6c56: xor r9, r8
    r9 = v5467;

    // 0x140fc6c5d: mov rcx, r9
    rcx = v5478;

    // 0x140fc6c64: mov rdx, r9
    rdx = v5478;

    // 0x140fc6c86: mov r8, r13
    r8 = v4434;

    // 0x140fc6c89: xor r8, rdi
    r8 = v5529;

    // 0x140fc6c90: mov rcx, r8
    rcx = v5540;

    // 0x140fc6c97: mov r9, r8
    r9 = v5540;

    // 0x140fc6cc8: mov r10, qword ptr [rbp - 0x10]
    r10 = v3103;

    // 0x140fc6cd9: sub r13, r12
    r13 = t59;

    // 0x140fc6cf9: mov r8, r14
    r8 = v5420;

    // 0x140fc6cfc: mov r11, r14
    r11 = v5420;

    // 0x140fc6cff: xor r8, rdi
    r8 = v5652;

    // 0x140fc6d06: mov rcx, r8
    rcx = v5665;

    // 0x140fc6d0d: mov r9, r8
    r9 = v5665;

    // 0x140fc6d21: mov r14, qword ptr [rbp - 0x18]
    r14 = v3490;

    // 0x140fc6d51: mov r8, rcx
    r8 = v5750;

    // 0x140fc6d62: mov rsi, r11
    rsi = v5656;

    // 0x140fc6d65: xor rsi, rax
    rsi = v5770;

    // 0x140fc6d6c: mov rcx, rsi
    rcx = v5781;

    // 0x140fc6d73: mov r15, rsi
    r15 = v5781;

    // 0x140fc6d87: mov rax, r15
    rax = v5821;

    // 0x140fc6d8a: sub rax, r12
    rax = t60;

    // 0x140fc6d8d: sub rax, r13
    rax = v5830;

    // 0x140fc6d9a: add r11, rax
    r11 = t61;

    // 0x140fc6da7: mov rdx, rbx
    rdx = v4754;

    // 0x140fc6daa: xor rdx, rax
    rdx = t62;

    // 0x140fc6dad: imul rdx, rax
    rdx = t63;

    // 0x140fc6db1: mov rcx, rdx
    rcx = v5867;

    // 0x140fc6db4: shr rcx, 0x3c
    rcx = t64;

    // 0x140fc6db8: mov rdi, rdx
    rdi = v5867;

    // 0x140fc6dbb: shr rdi, 0x20
    rdi = t65;

    // 0x140fc6dbf: shr rdi, cl
    rdi = t66;

    // 0x140fc6dc2: xor rdi, rdx
    rdi = t67;

    // 0x140fc6dcf: mov r14, rbx
    r14 = v4754;

    // 0x140fc6dd2: xor r14, rsi
    r14 = t68;

    // 0x140fc6dd5: imul r14, rsi
    r14 = t69;

    // 0x140fc6dd9: mov rcx, r14
    rcx = v5914;

    // 0x140fc6ddc: shr rcx, 0x3c
    rcx = t70;

    // 0x140fc6de0: mov rdx, r14
    rdx = v5914;

    // 0x140fc6de3: shr rdx, 0x20
    rdx = t71;

    // 0x140fc6de7: shr rdx, cl
    rdx = t72;

    // 0x140fc6dea: imul rdi, rax
    rdi = t73;

    // 0x140fc6dee: xor rdx, r14
    rdx = t74;

    // 0x140fc6df1: imul rdx, rsi
    rdx = t75;

    // 0x140fc6df5: xor rdx, rdi
    rdx = t76;

    // 0x140fc6e02: mov rsi, rbx
    rsi = v4754;

    // 0x140fc6e05: xor rsi, rax
    rsi = t77;

    // 0x140fc6e08: imul rsi, rax
    rsi = t78;

    // 0x140fc6e0c: mov rcx, rsi
    rcx = v5976;

    // 0x140fc6e0f: shr rcx, 0x3c
    rcx = t79;

    // 0x140fc6e13: mov r14, rsi
    r14 = v5976;

    // 0x140fc6e16: shr r14, 0x20
    r14 = t80;

    // 0x140fc6e1a: shr r14, cl
    r14 = t81;

    // 0x140fc6e27: xor rcx, rdx
    rcx = t82;

    // 0x140fc6e2a: xor r14, rsi
    r14 = t83;

    // 0x140fc6e2d: imul r14, rax
    r14 = t84;

    // 0x140fc6e31: xor r14, rdi
    r14 = t85;

    // 0x140fc6e3e: xor rdx, r14
    rdx = t86;

    // 0x140fc6e41: or rdx, rcx
    rdx = t87;

    // 0x140fc6e4e: mov rsi, rbx
    rsi = v4754;

    // 0x140fc6e51: xor rsi, rax
    rsi = t88;

    // 0x140fc6e54: imul rsi, rax
    rsi = t89;

    // 0x140fc6e58: mov rcx, rsi
    rcx = v6059;

    // 0x140fc6e5b: shr rcx, 0x3c
    rcx = t90;

    // 0x140fc6e5f: mov r14, rsi
    r14 = v6059;

    // 0x140fc6e62: shr r14, 0x20
    r14 = t91;

    // 0x140fc6e66: shr r14, cl
    r14 = t92;

    // 0x140fc6e69: xor r14, rsi
    r14 = t93;

    // 0x140fc6e6c: imul r14, rax
    r14 = t94;

    // 0x140fc6e70: xor r14, rdi
    r14 = t95;

    // 0x140fc6e7d: xor rcx, r14
    rcx = t96;

    // 0x140fc6e84: mov r8, qword ptr [rbp - 0x40]
    r8 = v3122;

    // 0x140fc6e8b: mov r9, qword ptr [rbp - 0x50]
    r9 = v2794;

    // 0x140fc6e96: add rax, r12
    rax = v5410;

    // 0x140fc6ea3: sub rsi, rax
    rsi = t97;

    // 0x140fc6eb5: or rcx, rdx
    rcx = t98;

    // 0x140fc6eb8: sete r14b
    r14 = t99;

    // 0x140fc6ec6: xor rbx, rdx
    rbx = t100;

    // 0x140fc6ec9: imul rbx, rdx
    rbx = t101;

    // 0x140fc6ecd: mov rcx, rbx
    rcx = v6194;

    // 0x140fc6ed0: shr rcx, 0x3c
    rcx = t102;

    // 0x140fc6ed4: mov r10, rbx
    r10 = v6194;

    // 0x140fc6ed7: shr r10, 0x20
    r10 = t103;

    // 0x140fc6edb: shr r10, cl
    r10 = t104;

    // 0x140fc6ee1: xor r10, rbx
    r10 = t105;

    // 0x140fc6ee4: imul r10, rdx
    r10 = t106;

    // 0x140fc6ee8: xor r10, rdi
    r10 = t107;

    // 0x140fc6eeb: sub r10, r12
    r10 = t108;

    // 0x140fc6eee: sub r10, r13
    r10 = v6248;

    // 0x140fc6ef1: sub r10, r11
    r10 = v6256;

    // 0x140fc6ef4: sub r10, rsi
    r10 = v6264;

    // 0x140fc6f01: add rcx, r10
    rcx = t109;

    // 0x140fc6f04: add rax, qword ptr [rbp - 0x38]
    rax = t110;

    // 0x140fc6f08: add rax, rsi
    rax = v6290;

    // 0x140fc6f15: add rdx, rax
    rdx = t111;

    // 0x140fc6f1c: add rdx, rcx
    rdx = v6308;

    // 0x140fc6f1f: mov r13, rdx
    r13 = v6320;

    // 0x140fc6f2f: mov r12, qword ptr [rbp - 0x70]
    r12 = v4825;

    // 0x140fc6f33: mov rax, r12
    rax = v6358;

    // 0x140fc6f39: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4795;

    // 0x140fc6f3d: sub rsi, rax
    rsi = v6369;

    // 0x140fc6f40: mov rcx, qword ptr [rbp - 8]
    rcx = v5331;

    // 0x140fc6f44: or rcx, qword ptr [rbp - 0x28]
    rcx = t112;

    // 0x140fc6f48: mov rdx, rsi
    rdx = v6371;

    // 0x140fc6f4b: mov r8, rsi
    r8 = v6371;

    // 0x140fc6f4e: imul rdx, rcx
    rdx = t113;

    // 0x140fc6f52: add rax, rdx
    rax = v6392;

    // 0x140fc6f55: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4842;

    // 0x140fc6f59: sub rsi, rax
    rsi = t114;

    // 0x140fc6f5c: mov r10, qword ptr [rbp - 0x20]
    r10 = v5626;

    // 0x140fc6f64: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4728;

    // 0x140fc6f68: sub rdi, rax
    rdi = t115;

    // 0x140fc6f6b: add rax, rsi
    rax = v6396;

    // 0x140fc6f6e: sub rdi, rsi
    rdi = v6422;

    // 0x140fc6f71: add rsi, rdx
    rsi = v6392;

    // 0x140fc6f74: sub r8, rsi
    r8 = t116;

    // 0x140fc6f77: mov rdx, rdi
    rdx = v6438;

    // 0x140fc6f7a: mov r11, qword ptr [rbp - 0x10]
    r11 = v5750;

    // 0x140fc6f82: add rax, rdx
    rax = v6430;

    // 0x140fc6f85: mov rsi, r8
    rsi = v6454;

    // 0x140fc6f88: sub rsi, rdx
    rsi = v6478;

    // 0x140fc6f8b: sub rdi, rdx
    rdi = v6438;

    // 0x140fc6f8e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6152;

    // 0x140fc6f96: add rax, rsi
    rax = v6470;

    // 0x140fc6f99: mov rdx, rdi
    rdx = v6488;

    // 0x140fc6f9c: sub rdx, rsi
    rdx = v6510;

    // 0x140fc6fa3: add rdx, rax
    rdx = v6502;

    // 0x140fc6fa6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3044;

    // 0x140fc6fb1: mov r13, qword ptr [rbp - 0x68]
    r13 = v3302;

    // 0x140fc6fb5: mov rax, r13
    rax = v6556;

    // 0x140fc6fb8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4769;

    // 0x140fc6fbf: sub rax, rdx
    rax = t117;

    // 0x140fc6fc2: imul rax, rcx
    rax = t118;

    // 0x140fc6fc6: mov r9, qword ptr [rbp - 0x98]
    r9 = v4741;

    // 0x140fc6fcd: sub r9, rdx
    r9 = t119;

    // 0x140fc6fd0: lea r8, [rax + rdx]
    r8 = t120;

    // 0x140fc6fd4: sub r9, rax
    r9 = t121;

    // 0x140fc6fd7: mov rdx, r11
    rdx = v6464;

    // 0x140fc6fda: or rdx, r10
    rdx = v6414;

    // 0x140fc6fdd: mov rsi, rbx
    rsi = v6496;

    // 0x140fc6fe0: or rsi, r14
    rsi = v6223;

    // 0x140fc6fe3: or rsi, rdx
    rsi = v6596;

    // 0x140fc6fea: add r9, r8
    r9 = v6584;

    // 0x140fc6ff1: mov rax, r12
    rax = v6358;

    // 0x140fc6ff4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4782;

    // 0x140fc6ffb: or rax, r9
    rax = v6644;

    // 0x140fc6ffe: lea r8, [r12 + r9]
    r8 = v6644;

    // 0x140fc7002: mov r10, r8
    r10 = v6653;

    // 0x140fc7012: mov r11, r12
    r11 = v6358;

    // 0x140fc7018: and r10, rax
    r10 = t122;

    // 0x140fc701f: shr r9, 0x25
    r9 = t123;

    // 0x140fc7026: or ebx, r9d
    rbx = t124;

    // 0x140fc702c: adc r12d, r9d
    r12 = t125;

    // 0x140fc7035: sbb r12d, ebx
    r12 = t126;

    // 0x140fc7038: shl r12, 0x25
    r12 = t127;

    // 0x140fc703c: or r12, r8
    r12 = v6748;

    // 0x140fc703f: mov r8, r13
    r8 = v6556;

    // 0x140fc7042: sub r8, r12
    r8 = t128;

    // 0x140fc7045: imul r8, rcx
    r8 = t129;

    // 0x140fc7049: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4756;

    // 0x140fc7050: sub r9, r12
    r9 = t130;

    // 0x140fc7053: sub r9, r8
    r9 = t131;

    // 0x140fc705a: add r9, r8
    r9 = v6772;

    // 0x140fc705d: add r9, r12
    r9 = t132;

    // 0x140fc7071: mov rax, qword ptr [rbp - 0xc0]
    rax = v3918;

    // 0x140fc707c: mov r10, qword ptr [rbp - 0x58]
    r10 = v3468;

    // 0x140fc7080: sub rax, r10
    rax = v6827;

    // 0x140fc7083: mov r11, qword ptr [rbp - 0x28]
    r11 = v5240;

    // 0x140fc7087: imul rax, r11
    rax = v6835;

    // 0x140fc708b: add r10, rax
    r10 = v6845;

    // 0x140fc7091: mov rbx, qword ptr [rbp - 8]
    rbx = v5331;

    // 0x140fc7095: imul r8, rbx
    r8 = t133;

    // 0x140fc7099: mov r9, qword ptr [rbp - 0x48]
    r9 = v4364;

    // 0x140fc70a0: add r10, r8
    r10 = t134;

    // 0x140fc70a3: add rax, r8
    rax = t135;

    // 0x140fc70a6: sub r9, r8
    r9 = t136;

    // 0x140fc70a9: neg rax
    rax = t137;

    // 0x140fc70b0: add r10, rdx
    r10 = v6881;

    // 0x140fc70b3: sub r9, rdx
    r9 = v6897;

    // 0x140fc70b6: sub rax, rdx
    rax = v6905;

    // 0x140fc70b9: mov r12, qword ptr [rbp - 0x18]
    r12 = v6152;

    // 0x140fc70c1: add r10, r9
    r10 = v6917;

    // 0x140fc70c4: sub rax, r9
    rax = v6933;

    // 0x140fc70cb: add rax, r10
    rax = v6947;

    // 0x140fc70e3: mov r8, qword ptr [rbp - 0x30]
    r8 = v4842;

    // 0x140fc70e7: sub rax, r8
    rax = v6988;

    // 0x140fc70f7: imul rdx, rcx
    rdx = t138;

    // 0x140fc70fb: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4808;

    // 0x140fc7102: sub rcx, r8
    rcx = v7019;

    // 0x140fc7105: sub rcx, rdx
    rcx = t139;

    // 0x140fc710c: add rcx, rdx
    rcx = v7015;

    // 0x140fc710f: add rcx, r8
    rcx = v7041;

    // 0x140fc7119: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5360;

    // 0x140fc7120: sub r15, rcx
    r15 = t140;

    // 0x140fc712d: add rax, r15
    rax = t141;

    // 0x140fc7130: add rcx, qword ptr [rbp - 0x38]
    rcx = t142;

    // 0x140fc7134: mov rdx, rcx
    rdx = v7088;

    // 0x140fc7141: add rcx, rdx
    rcx = t143;

    // 0x140fc7144: mov r10, qword ptr [rbp - 0x10]
    r10 = v5750;

    // 0x140fc714c: add rcx, rax
    rcx = v7100;

    // 0x140fc7160: mov rax, qword ptr [rbp - 0xa0]
    rax = v4993;

    // 0x140fc7183: add rax, rdx
    rax = v7147;

    // 0x140fc7186: imul rax, r11
    rax = v7149;

    // 0x140fc719a: imul rsi, rbx
    rsi = t144;

    // 0x140fc719e: sub rdx, rsi
    rdx = t145;

    // 0x140fc71ab: add r8, rdx
    r8 = t146;

    // 0x140fc71b3: sub rdx, r8
    rdx = v7183;

    // 0x140fc71c0: add r9, rdx
    r9 = t147;

    // 0x140fc71c7: sub rdx, r9
    rdx = v7205;

    // 0x140fc71d4: add r10, rdx
    r10 = t148;

    // 0x140fc71db: sub rdx, r10
    rdx = v7227;

    // 0x140fc71e8: add r11, rdx
    r11 = t149;

    // 0x140fc71ef: add rcx, qword ptr [rbp - 0xc8]
    rcx = v2931;

    // 0x140fc71f9: add rcx, rsi
    rcx = t150;

    // 0x140fc71fc: add rcx, r8
    rcx = v7287;

    // 0x140fc71ff: add rcx, r9
    rcx = v7295;

    // 0x140fc7202: add rcx, r10
    rcx = v7303;

    // 0x140fc7205: add rcx, r11
    rcx = v7311;

    // 0x140fc7212: add rax, rcx
    rax = t151;

    // 0x140fc7215: add rax, qword ptr [rbp - 0x40]
    rax = t152;

    // 0x140fc7219: mov r12, rdi
    r12 = v6532;

    // 0x140fc7223: pop rbp
    rbp = v2057;

    // 0x14046acaa: mov rsp, r12
    rsp = v7345;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6524;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6623;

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
    r9 = v6806;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6967;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046acba: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x1403dd84b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f2eb7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f2ec8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fc63fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fc642f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x18aa6d99f089834f;

    // 0x140fc6442: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x18aa6d99f0898350;

    // 0x140fc6479: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2884;

    // 0x140fc648d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2912;

    // 0x140fc64ac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t237;
    *(uint8_t*)0x7fff001fedee = t238;
    *(uint8_t*)0x7fff001feded = t239;
    *(uint8_t*)0x7fff001fedec = t240;
    *(uint8_t*)0x7fff001fedeb = t241;
    *(uint8_t*)0x7fff001fedea = t242;
    *(uint8_t*)0x7fff001fede9 = t243;
    *(uint64_t*)0x7fff001fede8 = v2947;

    // 0x140fc64d7: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x140fc64e8: cmp r11, r8
    *(bytes<0>*)<sym> = 0xc7d371135eb3b08e;

    // 0x140fc6509: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2931;

    // 0x140fc653c: cmp r11, r10
    *(bytes<0>*)<sym> = 0x60b70d2174d5eab4;

    // 0x140fc6555: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3122;

    // 0x140fc655c: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3179;

    // 0x140fc6570: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v3044;

    // 0x140fc658e: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3103;

    // 0x140fc65a0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3272;

    // 0x140fc65be: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3302;

    // 0x140fc65dc: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x4a;
    *(uint8_t*)0x7fff001fede6 = 0xfd;
    *(uint8_t*)0x7fff001fede5 = 0x58;
    *(uint8_t*)0x7fff001fede4 = 0x59;
    *(uint8_t*)0x7fff001fede3 = 0x14;
    *(uint8_t*)0x7fff001fede2 = 0xe9;
    *(uint8_t*)0x7fff001fede1 = 0x12;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x140fc6669: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3490;

    // 0x140fc66e7: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc66ee: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x5c34f;

    // 0x140fc672d: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc673c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6746: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x2a54cf;

    // 0x140fc676d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xc7;
    *(uint8_t*)0x7fff001fed76 = 0x76;
    *(uint8_t*)0x7fff001fed75 = 0xea;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0xc5;
    *(uint8_t*)0x7fff001fed71 = 0xc3;
    *(uint64_t*)0x7fff001fed70 = v3918;

    // 0x140fc6774: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3468;

    // 0x140fc67fd: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6806: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6842: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6852: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6864: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6872: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc689d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x8c;
    *(uint8_t*)0x7fff001fedee = 0x6;
    *(uint8_t*)0x7fff001feded = 0x26;
    *(uint8_t*)0x7fff001fedec = 0xd6;
    *(uint8_t*)0x7fff001fedeb = 0x46;
    *(uint8_t*)0x7fff001fedea = 0x2b;
    *(uint8_t*)0x7fff001fede9 = 0xe5;
    *(uint64_t*)0x7fff001fede8 = v4364;

    // 0x140fc69b7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xc2;
    *(uint8_t*)0x7fff001fedfe = 0x95;
    *(uint8_t*)0x7fff001fedfd = 0x22;
    *(uint8_t*)0x7fff001fedfc = 0x2;
    *(uint8_t*)0x7fff001fedfb = 0xba;
    *(uint8_t*)0x7fff001fedfa = 0x6f;
    *(uint8_t*)0x7fff001fedf9 = 0x59;
    *(uint64_t*)0x7fff001fedf8 = v4715;

    // 0x140fc69bf: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t244;
    *(uint8_t*)0x7fff001fedb6 = t245;
    *(uint8_t*)0x7fff001fedb5 = t246;
    *(uint8_t*)0x7fff001fedb4 = t247;
    *(uint8_t*)0x7fff001fedb3 = t248;
    *(uint8_t*)0x7fff001fedb2 = t249;
    *(uint8_t*)0x7fff001fedb1 = t250;
    *(uint64_t*)0x7fff001fedb0 = v4728;

    // 0x140fc69c7: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t251;
    *(uint8_t*)0x7fff001fed9e = t252;
    *(uint8_t*)0x7fff001fed9d = t253;
    *(uint8_t*)0x7fff001fed9c = t254;
    *(uint8_t*)0x7fff001fed9b = t255;
    *(uint8_t*)0x7fff001fed9a = t256;
    *(uint8_t*)0x7fff001fed99 = t257;
    *(uint64_t*)0x7fff001fed98 = v4741;

    // 0x140fc69dc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v4756;

    // 0x140fc69ea: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t265;
    *(uint8_t*)0x7fff001feda6 = t266;
    *(uint8_t*)0x7fff001feda5 = t267;
    *(uint8_t*)0x7fff001feda4 = t268;
    *(uint8_t*)0x7fff001feda3 = t269;
    *(uint8_t*)0x7fff001feda2 = t270;
    *(uint8_t*)0x7fff001feda1 = t271;
    *(uint64_t*)0x7fff001feda0 = v4769;

    // 0x140fc69f8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t272;
    *(uint8_t*)0x7fff001fed8e = t273;
    *(uint8_t*)0x7fff001fed8d = t274;
    *(uint8_t*)0x7fff001fed8c = t275;
    *(uint8_t*)0x7fff001fed8b = t276;
    *(uint8_t*)0x7fff001fed8a = t277;
    *(uint8_t*)0x7fff001fed89 = t278;
    *(uint64_t*)0x7fff001fed88 = v4782;

    // 0x140fc6a06: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t279;
    *(uint8_t*)0x7fff001fedbe = t280;
    *(uint8_t*)0x7fff001fedbd = t281;
    *(uint8_t*)0x7fff001fedbc = t282;
    *(uint8_t*)0x7fff001fedbb = t283;
    *(uint8_t*)0x7fff001fedba = t284;
    *(uint8_t*)0x7fff001fedb9 = t285;
    *(uint64_t*)0x7fff001fedb8 = v4795;

    // 0x140fc6a11: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t286;
    *(uint8_t*)0x7fff001fed7e = t287;
    *(uint8_t*)0x7fff001fed7d = t288;
    *(uint8_t*)0x7fff001fed7c = t289;
    *(uint8_t*)0x7fff001fed7b = t290;
    *(uint8_t*)0x7fff001fed7a = t291;
    *(uint8_t*)0x7fff001fed79 = t292;
    *(uint64_t*)0x7fff001fed78 = v4808;

    // 0x140fc6a2a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4825;

    // 0x140fc6a40: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4842;

    // 0x140fc6a7f: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4899;

    // 0x140fc6a99: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc7411e9a80c10e74;

    // 0x140fc6acb: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4993;

    // 0x140fc6ba2: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5240;

    // 0x140fc6be9: and r14d, r11d
    *(bytes<0>*)<sym> = t293;

    // 0x140fc6bec: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t294;
    *(uint8_t*)0x7fff001fee2e = t295;
    *(uint8_t*)0x7fff001fee2d = t296;
    *(uint8_t*)0x7fff001fee2c = t297;
    *(uint8_t*)0x7fff001fee2b = t298;
    *(uint8_t*)0x7fff001fee2a = t299;
    *(uint8_t*)0x7fff001fee29 = t300;
    *(uint64_t*)0x7fff001fee28 = v5331;

    // 0x140fc6bfa: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t301;
    *(uint8_t*)0x7fff001fedae = t302;
    *(uint8_t*)0x7fff001fedad = t303;
    *(uint8_t*)0x7fff001fedac = t304;
    *(uint8_t*)0x7fff001fedab = t305;
    *(uint8_t*)0x7fff001fedaa = t306;
    *(uint8_t*)0x7fff001feda9 = t307;
    *(uint64_t*)0x7fff001feda8 = v5360;

    // 0x140fc6ce0: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5626;

    // 0x140fc6d25: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0xc7;
    *(uint8_t*)0x7fff001ff00e = 0x76;
    *(uint8_t*)0x7fff001ff00d = 0xea;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x33;
    *(uint8_t*)0x7fff001ff00a = 0xc5;
    *(uint8_t*)0x7fff001ff009 = 0xc3;
    *(uint64_t*)0x7fff001ff008 = v4478;

    // 0x140fc6d40: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7b6de716a2041d8;

    // 0x140fc6d54: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5750;

    // 0x140fc6eaa: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6152;

    // 0x140fc6f22: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t308;
    *(uint8_t*)0x7fff001fedf6 = t309;
    *(uint8_t*)0x7fff001fedf5 = t310;
    *(uint8_t*)0x7fff001fedf4 = t311;
    *(uint8_t*)0x7fff001fedf3 = t312;
    *(uint8_t*)0x7fff001fedf2 = t313;
    *(uint8_t*)0x7fff001fedf1 = t314;
    *(uint64_t*)0x7fff001fedf0 = v6320;

    // 0x140fc6faa: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = t315;
    *(uint8_t*)0x7fff001fee46 = t316;
    *(uint8_t*)0x7fff001fee45 = t317;
    *(uint8_t*)0x7fff001fee44 = t318;
    *(uint8_t*)0x7fff001fee43 = t319;
    *(uint8_t*)0x7fff001fee42 = t320;
    *(uint8_t*)0x7fff001fee41 = t321;
    *(uint64_t*)0x7fff001fee40 = v6328;

    // 0x140fc6fad: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v6524;

    // 0x140fc6fed: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
    *(uint64_t*)0x7fff001fee70 = v6623;

    // 0x140fc7026: or ebx, r9d
    *(bytes<0>*)<sym> = t336;

    // 0x140fc7029: cmp r10, r11
    *(bytes<0>*)<sym> = v6676;

    // 0x140fc702c: adc r12d, r9d
    *(bytes<0>*)<sym> = t337;

    // 0x140fc7032: cmp r10, r8
    *(bytes<0>*)<sym> = v6676;

    // 0x140fc7035: sbb r12d, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x140fc7060: mov qword ptr [rdi + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v6806;

    // 0x140fc70ce: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t346;
    *(uint8_t*)0x7fff001fef36 = t347;
    *(uint8_t*)0x7fff001fef35 = t348;
    *(uint8_t*)0x7fff001fef34 = t349;
    *(uint8_t*)0x7fff001fef33 = t350;
    *(uint8_t*)0x7fff001fef32 = t351;
    *(uint8_t*)0x7fff001fef31 = t352;
    *(uint64_t*)0x7fff001fef30 = v6967;

    // 0x140fc7112: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t353;
    *(uint8_t*)0x7fff001fefb6 = t354;
    *(uint8_t*)0x7fff001fefb5 = t355;
    *(uint8_t*)0x7fff001fefb4 = t356;
    *(uint8_t*)0x7fff001fefb3 = t357;
    *(uint8_t*)0x7fff001fefb2 = t358;
    *(uint8_t*)0x7fff001fefb1 = t359;
    *(uint64_t*)0x7fff001fefb0 = v7049;

    // 0x140fc714f: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t360;
    *(uint8_t*)0x7fff001fefde = t361;
    *(uint8_t*)0x7fff001fefdd = t362;
    *(uint8_t*)0x7fff001fefdc = t363;
    *(uint8_t*)0x7fff001fefdb = t364;
    *(uint8_t*)0x7fff001fefda = t365;
    *(uint8_t*)0x7fff001fefd9 = t366;
    *(uint64_t*)0x7fff001fefd8 = v7114;

    // 0x14046acad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x14046acb2;

    // 0x14046acba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x14046acbe;

    // 0xc776ea9533c5c34f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t367;
    *(uint8_t*)0xc776ea9533c5c34f = t367;

    // 0xc776ea9533c5c351: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t368;
    *(uint8_t*)0xc776ea9533c5c34f = t368;

    // 0xc776ea9533c5c353: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t369;
    *(uint8_t*)0xc776ea9533c5c34f = t369;

    // 0xc776ea9533c5c355: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t370;
    *(uint8_t*)0xc776ea9533c5c34f = t370;

    // 0xc776ea9533c5c357: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t371;
    *(uint8_t*)0xc776ea9533c5c34f = t371;

    // 0xc776ea9533c5c359: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t372;
    *(uint8_t*)0xc776ea9533c5c34f = t372;

    // 0xc776ea9533c5c35b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t373;
    *(uint8_t*)0xc776ea9533c5c34f = t373;

    // 0xc776ea9533c5c35d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t374;
    *(uint8_t*)0xc776ea9533c5c34f = t374;

    // 0xc776ea9533c5c35f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t375;
    *(uint8_t*)0xc776ea9533c5c34f = t375;

    // 0xc776ea9533c5c361: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t376;
    *(uint8_t*)0xc776ea9533c5c34f = t376;

    // 0xc776ea9533c5c363: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t377;
    *(uint8_t*)0xc776ea9533c5c34f = t377;

    // 0xc776ea9533c5c365: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t378;
    *(uint8_t*)0xc776ea9533c5c34f = t378;

    // 0xc776ea9533c5c367: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t379;
    *(uint8_t*)0xc776ea9533c5c34f = t379;

    // 0xc776ea9533c5c369: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t380;
    *(uint8_t*)0xc776ea9533c5c34f = t380;

    // 0xc776ea9533c5c36b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t381;
    *(uint8_t*)0xc776ea9533c5c34f = t381;

    // 0xc776ea9533c5c36d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t382;
    *(uint8_t*)0xc776ea9533c5c34f = t382;

    // 0xc776ea9533c5c36f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t383;
    *(uint8_t*)0xc776ea9533c5c34f = t383;

    // 0xc776ea9533c5c371: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t384;
    *(uint8_t*)0xc776ea9533c5c34f = t384;

    // 0xc776ea9533c5c373: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t385;
    *(uint8_t*)0xc776ea9533c5c34f = t385;

    // 0xc776ea9533c5c375: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t386;
    *(uint8_t*)0xc776ea9533c5c34f = t386;

    // 0xc776ea9533c5c377: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t387;
    *(uint8_t*)0xc776ea9533c5c34f = t387;

    // 0xc776ea9533c5c379: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t388;
    *(uint8_t*)0xc776ea9533c5c34f = t388;

    // 0xc776ea9533c5c37b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t389;
    *(uint8_t*)0xc776ea9533c5c34f = t389;

    // 0xc776ea9533c5c37d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t390;
    *(uint8_t*)0xc776ea9533c5c34f = t390;

    // 0xc776ea9533c5c37f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t391;
    *(uint8_t*)0xc776ea9533c5c34f = t391;

    // 0xc776ea9533c5c381: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t392;
    *(uint8_t*)0xc776ea9533c5c34f = t392;

    // 0xc776ea9533c5c383: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t393;
    *(uint8_t*)0xc776ea9533c5c34f = t393;

    // 0xc776ea9533c5c385: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t394;
    *(uint8_t*)0xc776ea9533c5c34f = t394;

    // 0xc776ea9533c5c387: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t395;
    *(uint8_t*)0xc776ea9533c5c34f = t395;

    // 0xc776ea9533c5c389: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t396;
    *(uint8_t*)0xc776ea9533c5c34f = t396;

    // 0xc776ea9533c5c38b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t397;
    *(uint8_t*)0xc776ea9533c5c34f = t397;

    // 0xc776ea9533c5c38d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t398;
    *(uint8_t*)0xc776ea9533c5c34f = t398;

    // 0xc776ea9533c5c38f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t399;
    *(uint8_t*)0xc776ea9533c5c34f = t399;

    // 0xc776ea9533c5c391: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t400;
    *(uint8_t*)0xc776ea9533c5c34f = t400;

    // 0xc776ea9533c5c393: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t401;
    *(uint8_t*)0xc776ea9533c5c34f = t401;

    // 0xc776ea9533c5c395: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t402;
    *(uint8_t*)0xc776ea9533c5c34f = t402;

    // 0xc776ea9533c5c397: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t403;
    *(uint8_t*)0xc776ea9533c5c34f = t403;

    // 0xc776ea9533c5c399: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t404;
    *(uint8_t*)0xc776ea9533c5c34f = t404;

    // 0xc776ea9533c5c39b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t405;
    *(uint8_t*)0xc776ea9533c5c34f = t405;

    // 0xc776ea9533c5c39d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t406;
    *(uint8_t*)0xc776ea9533c5c34f = t406;

    // 0xc776ea9533c5c39f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t407;
    *(uint8_t*)0xc776ea9533c5c34f = t407;

    // 0xc776ea9533c5c3a1: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t408;
    *(uint8_t*)0xc776ea9533c5c34f = t408;

    // 0xc776ea9533c5c3a3: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t409;
    *(uint8_t*)0xc776ea9533c5c34f = t409;
```
