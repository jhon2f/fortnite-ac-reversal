# Devirtualized pseudocode — chain driver_1404651ce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404651ce` |
| seed | `0x7eeddd23f84c9ec9` |
| insns_emulated | `4000` |
| expected_insns | `1236` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbb7ba0adc37bbf3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1151 |
| raw mem_writes | 6744 |
| stmts after lifting | 7895 |
| constant-only writes before fold | 6967 |
| constant-only writes after fold  | 6967 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 6227 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xbb7ba0adc37baa20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbb7ba0adc37bbf3e
```

## CSE common sub-expressions

```
    t1 = (v3707 - v3588)
    t2 = (v3717 - v3120)
    t3 = (v3985 + v3709)
    t4 = (v5559 * v2805)
    t5 = zext<?>(v5576)
    t6 = (v5581 ^ v5579)
    t7 = (v5583 * v5579)
    t8 = (v5594 >> 0x3c)
    t9 = (v5603 >> 0x20)
   t10 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
   t11 = (v5621 ^ v5619)
   t12 = (v5623 * v5619)
   t13 = (v5634 >> 0x3c)
   t14 = (v5643 >> 0x20)
   t15 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
   t16 = (v5612 ^ v5590)
   t17 = (v5659 * v5579)
   t18 = (v5652 ^ v5630)
   t19 = (v5670 * v5619)
   t20 = (v5666 ^ v5677)
   t21 = concat(0x5688f2536d93ba, ((v5747 == 1) ? 0x1 : 0x0))
   t22 = (v5757 ^ v5755)
   t23 = (v5759 * v5755)
   t24 = (v5770 >> 0x3c)
   t25 = (v5779 >> 0x20)
   t26 = (v5781 >> (zext<64>(extract<7:0>(v5772)) & 0x3f))
   t27 = (v5788 ^ v5766)
   t28 = (v5795 * v5755)
   t29 = (v5802 ^ v5677)
   t30 = concat(0x0, ((v5821 == 1) ? 0x1 : 0x0))
   t31 = (v5831 ^ v5829)
   t32 = (v5833 * v5829)
   t33 = (v5844 >> 0x3c)
   t34 = (v5853 >> 0x20)
   t35 = (v5855 >> (zext<64>(extract<7:0>(v5846)) & 0x3f))
   t36 = (v5862 ^ v5840)
   t37 = (v5869 * v5829)
   t38 = (v5876 ^ v5677)
   t39 = concat(0x4c7d339a498988, ((v5895 == 1) ? 0x1 : 0x0))
   t40 = (v5577 ^ v5903)
   t41 = (v5905 * v5903)
   t42 = (v5916 >> 0x3c)
   t43 = (v5925 >> 0x20)
   t44 = (v5927 >> (zext<64>(extract<7:0>(v5918)) & 0x3f))
   t45 = (v5934 ^ v5912)
   t46 = (v5941 * v5903)
   t47 = (v5948 ^ v5677)
   t48 = (v5988 + v5980)
   t49 = (v6002 ^ v5998)
   t50 = (v6004 * v5998)
   t51 = (v6015 >> 0x3c)
   t52 = (v6024 >> 0x20)
   t53 = (v6026 >> (zext<64>(extract<7:0>(v6017)) & 0x3f))
   t54 = (v6033 ^ v6011)
   t55 = (v6049 ^ v6047)
   t56 = (v6051 * v6047)
   t57 = (v6062 >> 0x3c)
   t58 = (v6071 >> 0x20)
   t59 = (v6073 >> (zext<64>(extract<7:0>(v6064)) & 0x3f))
   t60 = (v6040 * v5998)
   t61 = (v6080 ^ v6058)
   t62 = (v6091 * v6047)
   t63 = (v6098 ^ v6087)
   t64 = (v6111 ^ v6109)
   t65 = (v6115 * v6109)
   t66 = (v6126 >> 0x3c)
   t67 = (v6135 >> 0x20)
   t68 = (v6137 >> (zext<64>(extract<7:0>(v6128)) & 0x3f))
   t69 = (v6151 ^ v6102)
   t70 = (v6144 ^ v6122)
   t71 = (v6160 * v6109)
   t72 = (v6167 ^ v6087)
   t73 = (v6178 ^ v6171)
   t74 = concat(0x0, (((v5821 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, ((((v5821 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5895 == 1) ? 0x1 : 0x0)))
   t76 = zext<?>(v6202)
   t77 = (v6180 | v6153)
   t78 = concat(extract<63:8>(v6229), ((v6234 == 1) ? 0x1 : 0x0))
   t79 = (v6240 ^ v6238)
   t80 = (v6242 * v6238)
   t81 = (v6253 >> 0x3c)
   t82 = (v6262 >> 0x20)
   t83 = (v6264 >> (zext<64>(extract<7:0>(v6255)) & 0x3f))
   t84 = (v6271 ^ v6249)
   t85 = (v6278 * v6238)
   t86 = (v6285 ^ v6087)
   t87 = concat(0x0, ((v6320 == 1) ? 0x1 : 0x0))
   t88 = (v6326 ^ v6324)
   t89 = (v6328 * v6324)
   t90 = (v6339 >> 0x3c)
   t91 = (v6348 >> 0x20)
   t92 = (v6350 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
   t93 = (v6357 ^ v6335)
   t94 = (v6364 * v6324)
   t95 = (v6371 ^ v6087)
   t96 = (v6411 + v6403)
   t97 = (v7182 * v7184)
   t98 = concat(0x0, ((v5895 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((v5895 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, ((((v5895 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5821 == 1) ? 0x1 : 0x0)))
  t101 = zext<?>(v7486)
  t102 = (v7813 + v7832)
  t103 = (v7840 * v7832)
  t104 = (v7842 + v7813)
  t105 = (v7846 - v7836)
  t106 = (v7854 + v7804)
  t107 = (v7872 + v7864)
  t108 = (v8050 & v8062)
  t109 = (v8039 >> 0x28)
  t110 = zext<?>(v8094)
  t111 = zext<?>(v8110)
  t112 = zext<?>(v8134)
  t113 = (v8135 << 0x28)
  t114 = (v8157 - v8150)
  t115 = (v8169 + v8150)
  t116 = (v8275 - v8268)
  t117 = (v8285 + v8277)
  t118 = (v8297 + v8305)
  t119 = (v8328 * v8330)
  t120 = (v8368 - v8361)
  t121 = (v8378 + v8370)
  t122 = (v8390 + v8398)
  t123 = (v8622 + v5952)
  t124 = (v8648 + v8640)
  t125 = extract<63:56>(v2048)
  t126 = extract<55:48>(v2048)
  t127 = extract<47:40>(v2048)
  t128 = extract<39:32>(v2048)
  t129 = extract<31:24>(v2048)
  t130 = extract<23:16>(v2048)
  t131 = extract<15:8>(v2048)
  t132 = extract<63:56>(v2050)
  t133 = extract<55:48>(v2050)
  t134 = extract<47:40>(v2050)
  t135 = extract<39:32>(v2050)
  t136 = extract<31:24>(v2050)
  t137 = extract<23:16>(v2050)
  t138 = extract<15:8>(v2050)
  t139 = extract<63:56>(v2054)
  t140 = extract<55:48>(v2054)
  t141 = extract<47:40>(v2054)
  t142 = extract<39:32>(v2054)
  t143 = extract<31:24>(v2054)
  t144 = extract<23:16>(v2054)
  t145 = extract<15:8>(v2054)
  t146 = extract<63:56>(v2058)
  t147 = extract<55:48>(v2058)
  t148 = extract<47:40>(v2058)
  t149 = extract<39:32>(v2058)
  t150 = extract<31:24>(v2058)
  t151 = extract<23:16>(v2058)
  t152 = extract<15:8>(v2058)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2053)
  t168 = extract<55:48>(v2053)
  t169 = extract<47:40>(v2053)
  t170 = extract<39:32>(v2053)
  t171 = extract<31:24>(v2053)
  t172 = extract<23:16>(v2053)
  t173 = extract<15:8>(v2053)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2057)
  t182 = extract<55:48>(v2057)
  t183 = extract<47:40>(v2057)
  t184 = extract<39:32>(v2057)
  t185 = extract<31:24>(v2057)
  t186 = extract<23:16>(v2057)
  t187 = extract<15:8>(v2057)
  t188 = extract<63:56>(v2403)
  t189 = extract<55:48>(v2403)
  t190 = extract<47:40>(v2403)
  t191 = extract<39:32>(v2403)
  t192 = extract<31:24>(v2403)
  t193 = extract<23:16>(v2403)
  t194 = extract<15:8>(v2403)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2049)
  t203 = extract<55:48>(v2049)
  t204 = extract<47:40>(v2049)
  t205 = extract<39:32>(v2049)
  t206 = extract<31:24>(v2049)
  t207 = extract<23:16>(v2049)
  t208 = extract<15:8>(v2049)
  t209 = extract<63:56>(v2805)
  t210 = extract<55:48>(v2805)
  t211 = extract<47:40>(v2805)
  t212 = extract<39:32>(v2805)
  t213 = extract<31:24>(v2805)
  t214 = extract<23:16>(v2805)
  t215 = extract<15:8>(v2805)
  t216 = extract<63:56>(v3003)
  t217 = extract<55:48>(v3003)
  t218 = extract<47:40>(v3003)
  t219 = extract<39:32>(v3003)
  t220 = extract<31:24>(v3003)
  t221 = extract<23:16>(v3003)
  t222 = extract<15:8>(v3003)
  t223 = extract<63:56>(v3016)
  t224 = extract<55:48>(v3016)
  t225 = extract<47:40>(v3016)
  t226 = extract<39:32>(v3016)
  t227 = extract<31:24>(v3016)
  t228 = extract<23:16>(v3016)
  t229 = extract<15:8>(v3016)
  t230 = extract<63:56>(v3029)
  t231 = extract<55:48>(v3029)
  t232 = extract<47:40>(v3029)
  t233 = extract<39:32>(v3029)
  t234 = extract<31:24>(v3029)
  t235 = extract<23:16>(v3029)
  t236 = extract<15:8>(v3029)
  t237 = extract<63:56>(v3068)
  t238 = extract<55:48>(v3068)
  t239 = extract<47:40>(v3068)
  t240 = extract<39:32>(v3068)
  t241 = extract<31:24>(v3068)
  t242 = extract<23:16>(v3068)
  t243 = extract<15:8>(v3068)
  t244 = extract<63:56>(v3094)
  t245 = extract<55:48>(v3094)
  t246 = extract<47:40>(v3094)
  t247 = extract<39:32>(v3094)
  t248 = extract<31:24>(v3094)
  t249 = extract<23:16>(v3094)
  t250 = extract<15:8>(v3094)
  t251 = extract<63:56>(v3107)
  t252 = extract<55:48>(v3107)
  t253 = extract<47:40>(v3107)
  t254 = extract<39:32>(v3107)
  t255 = extract<31:24>(v3107)
  t256 = extract<23:16>(v3107)
  t257 = extract<15:8>(v3107)
  t258 = extract<63:56>(v3135)
  t259 = extract<55:48>(v3135)
  t260 = extract<47:40>(v3135)
  t261 = extract<39:32>(v3135)
  t262 = extract<31:24>(v3135)
  t263 = extract<23:16>(v3135)
  t264 = extract<15:8>(v3135)
  t265 = extract<63:56>(v3148)
  t266 = extract<55:48>(v3148)
  t267 = extract<47:40>(v3148)
  t268 = extract<39:32>(v3148)
  t269 = extract<31:24>(v3148)
  t270 = extract<23:16>(v3148)
  t271 = extract<15:8>(v3148)
  t272 = extract<63:56>(v3187)
  t273 = extract<55:48>(v3187)
  t274 = extract<47:40>(v3187)
  t275 = extract<39:32>(v3187)
  t276 = extract<31:24>(v3187)
  t277 = extract<23:16>(v3187)
  t278 = extract<15:8>(v3187)
  t279 = extract<63:56>(v3120)
  t280 = extract<55:48>(v3120)
  t281 = extract<47:40>(v3120)
  t282 = extract<39:32>(v3120)
  t283 = extract<31:24>(v3120)
  t284 = extract<23:16>(v3120)
  t285 = extract<15:8>(v3120)
  t286 = extract<63:56>(v5561)
  t287 = extract<55:48>(v5561)
  t288 = extract<47:40>(v5561)
  t289 = extract<39:32>(v5561)
  t290 = extract<31:24>(v5561)
  t291 = extract<23:16>(v5561)
  t292 = extract<15:8>(v5561)
  t293 = extract<31:0>(v5561)
  t294 = (v5732 - v5739)
  t295 = ((v5747 == 1) ? 0x1 : 0x0)
  t296 = (v5806 - v5813)
  t297 = ((v5821 == 1) ? 0x1 : 0x0)
  t298 = (v5880 - v5887)
  t299 = ((v5895 == 1) ? 0x1 : 0x0)
  t300 = extract<63:56>(v5952)
  t301 = extract<55:48>(v5952)
  t302 = extract<47:40>(v5952)
  t303 = extract<39:32>(v5952)
  t304 = extract<31:24>(v5952)
  t305 = extract<23:16>(v5952)
  t306 = extract<15:8>(v5952)
  t307 = ((((v5821 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5895 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v6201)
  t309 = (v6298 - v6305)
  t310 = extract<63:56>(v6375)
  t311 = extract<55:48>(v6375)
  t312 = extract<47:40>(v6375)
  t313 = extract<39:32>(v6375)
  t314 = extract<31:24>(v6375)
  t315 = extract<23:16>(v6375)
  t316 = extract<15:8>(v6375)
  t317 = ((((v5895 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5821 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v7485)
  t319 = extract<63:56>(v7709)
  t320 = extract<55:48>(v7709)
  t321 = extract<47:40>(v7709)
  t322 = extract<39:32>(v7709)
  t323 = extract<31:24>(v7709)
  t324 = extract<23:16>(v7709)
  t325 = extract<15:8>(v7709)
  t326 = extract<63:56>(v7973)
  t327 = extract<55:48>(v7973)
  t328 = extract<47:40>(v7973)
  t329 = extract<39:32>(v7973)
  t330 = extract<31:24>(v7973)
  t331 = extract<23:16>(v7973)
  t332 = extract<15:8>(v7973)
  t333 = extract<31:0>(v8085)
  t334 = (extract<31:0>(v8085) + zext<?>(v8104))
  t335 = (v8110 - (v8094 + zext<?>(v8128)))
  t336 = extract<63:56>(v8173)
  t337 = extract<55:48>(v8173)
  t338 = extract<47:40>(v8173)
  t339 = extract<39:32>(v8173)
  t340 = extract<31:24>(v8173)
  t341 = extract<23:16>(v8173)
  t342 = extract<15:8>(v8173)
  t343 = extract<63:56>(v8309)
  t344 = extract<55:48>(v8309)
  t345 = extract<47:40>(v8309)
  t346 = extract<39:32>(v8309)
  t347 = extract<31:24>(v8309)
  t348 = extract<23:16>(v8309)
  t349 = extract<15:8>(v8309)
  t350 = extract<63:56>(v8340)
  t351 = extract<55:48>(v8340)
  t352 = extract<47:40>(v8340)
  t353 = extract<39:32>(v8340)
  t354 = extract<31:24>(v8340)
  t355 = extract<23:16>(v8340)
  t356 = extract<15:8>(v8340)
  t357 = extract<63:56>(v8402)
  t358 = extract<55:48>(v8402)
  t359 = extract<47:40>(v8402)
  t360 = extract<39:32>(v8402)
  t361 = extract<31:24>(v8402)
  t362 = extract<23:16>(v8402)
  t363 = extract<15:8>(v8402)
  t364 = extract<63:56>(v8466)
  t365 = extract<55:48>(v8466)
  t366 = extract<47:40>(v8466)
  t367 = extract<39:32>(v8466)
  t368 = extract<31:24>(v8466)
  t369 = extract<23:16>(v8466)
  t370 = extract<15:8>(v8466)
  t371 = extract<63:56>(v8603)
  t372 = extract<55:48>(v8603)
  t373 = extract<47:40>(v8603)
  t374 = extract<39:32>(v8603)
  t375 = extract<31:24>(v8603)
  t376 = extract<23:16>(v8603)
  t377 = extract<15:8>(v8603)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424a85a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409ba2a1: mov rbp, rsp
    rbp = v2770;

    // 0x1409ba2ab: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409ba2b6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409ba2c8: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1409ba2db: mov rcx, r8
    rcx = v2818;

    // 0x1409ba31a: mov rdx, r8
    rdx = v2818;

    // 0x1409ba358: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1409ba364: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1409ba370: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1409ba37f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1409ba38b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1409ba39a: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1409ba3a9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1409ba3b8: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1409ba3c7: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1409ba3d6: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x1409ba3ed: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1409ba3fc: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1409ba429: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1409ba438: mov rdx, r9
    rdx = v2844;

    // 0x1409ba449: mov rdi, rax
    rdi = v3202;

    // 0x1409ba44c: mov r10, rax
    r10 = v3202;

    // 0x1409ba44f: xor rdi, rsi
    rdi = v3204;

    // 0x1409ba456: mov rcx, rdi
    rcx = v3217;

    // 0x1409ba45d: mov rax, rdi
    rax = v3217;

    // 0x1409ba474: mov r9, r10
    r9 = v3208;

    // 0x1409ba477: mov rbx, r10
    rbx = v3208;

    // 0x1409ba47a: xor r9, rdi
    r9 = v3253;

    // 0x1409ba481: mov rcx, r9
    rcx = v3266;

    // 0x1409ba488: mov r10, r9
    r10 = v3266;

    // 0x1409ba4a4: mov r9, rcx
    r9 = v3310;

    // 0x1409ba4a7: mov r12, rcx
    r12 = v3310;

    // 0x1409ba4b3: mov rsi, rax
    rsi = v3295;

    // 0x1409ba4d3: mov r11, rbx
    r11 = v3257;

    // 0x1409ba4d6: mov rdx, rbx
    rdx = v3257;

    // 0x1409ba4dd: xor r11, r10
    r11 = v3360;

    // 0x1409ba4e4: mov rcx, r11
    rcx = v3384;

    // 0x1409ba4eb: mov rbx, r11
    rbx = v3384;

    // 0x1409ba51f: xor rdx, r10
    rdx = v3461;

    // 0x1409ba526: mov rcx, rdx
    rcx = v3470;

    // 0x1409ba52d: mov rbx, rdx
    rbx = v3470;

    // 0x1409ba567: imul r9, r14
    r9 = v3316;

    // 0x1409ba58c: mov r9, rax
    r9 = v3590;

    // 0x1409ba58f: mov rdx, rax
    rdx = v3590;

    // 0x1409ba592: xor r9, r8
    r9 = v3592;

    // 0x1409ba599: mov rcx, r9
    rcx = v3605;

    // 0x1409ba5a0: mov r11, r9
    r11 = v3605;

    // 0x1409ba5b7: mov r10, rax
    r10 = v3590;

    // 0x1409ba5ba: xor r10, r9
    r10 = v3641;

    // 0x1409ba5c1: mov rcx, r10
    rcx = v3652;

    // 0x1409ba5c8: mov rax, r10
    rax = v3652;

    // 0x1409ba5e4: mov r10, r13
    r10 = v3120;

    // 0x1409ba5e7: sub r10, rsi
    r10 = t1;

    // 0x1409ba5ea: mov r8, r12
    r8 = v3314;

    // 0x1409ba5ed: sub r8, r13
    r8 = t2;

    // 0x1409ba5f3: mov r13, rax
    r13 = v3692;

    // 0x1409ba618: mov rsi, rdx
    rsi = v3596;

    // 0x1409ba61f: mov r11, rdx
    r11 = v3596;

    // 0x1409ba622: xor r11, r9
    r11 = v3762;

    // 0x1409ba629: mov rcx, r11
    rcx = v3786;

    // 0x1409ba630: mov rbx, r11
    rbx = v3786;

    // 0x1409ba66b: mov r11, rsi
    r11 = v3764;

    // 0x1409ba66e: xor r11, r9
    r11 = v3874;

    // 0x1409ba675: mov rcx, r11
    rcx = v3885;

    // 0x1409ba67c: mov rbx, r11
    rbx = v3885;

    // 0x1409ba6b6: imul r8, r14
    r8 = v3719;

    // 0x1409ba6ba: add r8, r10
    r8 = t3;

    // 0x1409ba6cd: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2831;

    // 0x1409ba6f0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3042;

    // 0x1409ba728: mov r10, r12
    r10 = v3314;

    // 0x1409ba72b: mov r15, qword ptr [rbp - 0x88]
    r15 = v3055;

    // 0x1409ba735: mov r11, r10
    r11 = v4104;

    // 0x1409ba74c: mov r11, r15
    r11 = v4102;

    // 0x1409ba755: sub r9, rdx
    r9 = v4146;

    // 0x1409ba758: mov r12, rdx
    r12 = v4132;

    // 0x1409ba768: imul rbx, r14
    rbx = v4124;

    // 0x1409ba7b0: mov rsi, rax
    rsi = v4050;

    // 0x1409ba7b7: sub rcx, rdx
    rcx = v4251;

    // 0x1409ba7ba: mov r15, rdx
    r15 = v4261;

    // 0x1409ba7ca: imul r9, r14
    r9 = v4243;

    // 0x1409ba7d1: mov r13, rdx
    r13 = v4289;

    // 0x1409ba7de: mov rdx, rdi
    rdx = v4010;

    // 0x1409ba80e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3042;

    // 0x1409ba81c: mov r10, rbx
    r10 = v4350;

    // 0x1409ba83a: sub r9, rcx
    r9 = v4393;

    // 0x1409ba84a: imul r11, r14
    r11 = v4370;

    // 0x1409ba854: add rax, rcx
    rax = v4431;

    // 0x1409ba857: mov r11, qword ptr [rbp - 0x68]
    r11 = v2903;

    // 0x1409ba85f: add rax, r10
    rax = v4439;

    // 0x1409ba878: add r12, rcx
    r12 = v4472;

    // 0x1409ba882: add r15, rcx
    r15 = v4472;

    // 0x1409ba896: mov r12, rdx
    r12 = v4301;

    // 0x1409ba8a2: mov rax, rcx
    rax = v4544;

    // 0x1409ba8cf: imul r8, r14
    r8 = v4583;

    // 0x1409ba8da: sub rax, rcx
    rax = v4599;

    // 0x1409ba8f0: add r9, rcx
    r9 = v4633;

    // 0x1409ba8f7: add r9, rsi
    r9 = v4641;

    // 0x1409ba901: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3081;

    // 0x1409ba908: mov rcx, rdi
    rcx = v4672;

    // 0x1409ba919: mov rax, rcx
    rax = v4676;

    // 0x1409ba91f: mov rsi, rax
    rsi = v4687;

    // 0x1409ba92a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4178;

    // 0x1409ba941: mov r14, r11
    r14 = v4447;

    // 0x1409ba95e: add rax, rsi
    rax = v4692;

    // 0x1409ba98b: mov r8, rax
    r8 = v4756;

    // 0x1409ba992: mov rdi, rax
    rdi = v4756;

    // 0x1409ba9d3: mov r11, rax
    r11 = v4756;

    // 0x1409baa45: mov r13, r12
    r13 = v4527;

    // 0x1409baa55: mov r10, rdx
    r10 = v5114;

    // 0x1409baa69: mov r8, qword ptr [rbp - 0x78]
    r8 = v2818;

    // 0x1409baa6d: mov rdi, r8
    rdi = v5163;

    // 0x1409baa77: mov rcx, rdi
    rcx = v5174;

    // 0x1409baa7e: mov rsi, rdi
    rsi = v5174;

    // 0x1409baaa6: mov rdi, r8
    rdi = v5163;

    // 0x1409baaa9: mov rbx, r8
    rbx = v5163;

    // 0x1409baab3: mov rcx, rdi
    rcx = v5237;

    // 0x1409baaba: mov rdx, rdi
    rdx = v5237;

    // 0x1409baad8: mov r9, rbx
    r9 = v5228;

    // 0x1409baae2: mov rcx, r9
    rcx = v5295;

    // 0x1409baae9: mov rdi, r9
    rdi = v5295;

    // 0x1409bab14: mov r8, rbx
    r8 = v5228;

    // 0x1409bab1e: mov rcx, r8
    rcx = v5363;

    // 0x1409bab25: mov r9, r8
    r9 = v5363;

    // 0x1409bab57: add r11, r10
    r11 = v5148;

    // 0x1409bab74: mov r8, rbx
    r8 = v5228;

    // 0x1409bab7e: mov rcx, r8
    rcx = v5478;

    // 0x1409bab85: mov r9, r8
    r9 = v5478;

    // 0x1409babb0: mov r14, rcx
    r14 = v5539;

    // 0x1409babc4: imul rcx, qword ptr [rbp - 0x20]
    rcx = t4;

    // 0x1409babd0: mov edx, ecx
    rdx = t5;

    // 0x1409babdc: mov r9, rdx
    r9 = v5577;

    // 0x1409babdf: xor r9, rdi
    r9 = t6;

    // 0x1409babe2: imul r9, rdi
    r9 = t7;

    // 0x1409babe6: mov rcx, r9
    rcx = v5590;

    // 0x1409babe9: shr rcx, 0x3c
    rcx = t8;

    // 0x1409babed: mov rsi, r9
    rsi = v5590;

    // 0x1409babf0: shr rsi, 0x20
    rsi = t9;

    // 0x1409babf4: shr rsi, cl
    rsi = t10;

    // 0x1409bac01: mov rbx, rdx
    rbx = v5577;

    // 0x1409bac04: xor rbx, r11
    rbx = t11;

    // 0x1409bac07: imul rbx, r11
    rbx = t12;

    // 0x1409bac0b: mov rcx, rbx
    rcx = v5630;

    // 0x1409bac0e: shr rcx, 0x3c
    rcx = t13;

    // 0x1409bac12: mov r10, rbx
    r10 = v5630;

    // 0x1409bac15: shr r10, 0x20
    r10 = t14;

    // 0x1409bac19: shr r10, cl
    r10 = t15;

    // 0x1409bac1c: xor rsi, r9
    rsi = t16;

    // 0x1409bac1f: imul rsi, rdi
    rsi = t17;

    // 0x1409bac23: xor r10, rbx
    r10 = t18;

    // 0x1409bac26: imul r10, r11
    r10 = t19;

    // 0x1409bac4e: sub rdi, rax
    rdi = v5718;

    // 0x1409bac55: xor rsi, r10
    rsi = t20;

    // 0x1409bac65: sete r12b
    r12 = t21;

    // 0x1409bac77: mov r9, rdx
    r9 = v5577;

    // 0x1409bac7a: xor r9, rsi
    r9 = t22;

    // 0x1409bac7d: imul r9, rsi
    r9 = t23;

    // 0x1409bac81: mov rcx, r9
    rcx = v5766;

    // 0x1409bac84: shr rcx, 0x3c
    rcx = t24;

    // 0x1409bac88: mov r11, r9
    r11 = v5766;

    // 0x1409bac8b: shr r11, 0x20
    r11 = t25;

    // 0x1409bac8f: shr r11, cl
    r11 = t26;

    // 0x1409bac92: xor r11, r9
    r11 = t27;

    // 0x1409bac95: imul r11, rsi
    r11 = t28;

    // 0x1409bac99: xor r11, r10
    r11 = t29;

    // 0x1409baca9: sete r14b
    r14 = t30;

    // 0x1409bacbb: mov r9, rdx
    r9 = v5577;

    // 0x1409bacbe: xor r9, rsi
    r9 = t31;

    // 0x1409bacc1: imul r9, rsi
    r9 = t32;

    // 0x1409bacc5: mov rcx, r9
    rcx = v5840;

    // 0x1409bacc8: shr rcx, 0x3c
    rcx = t33;

    // 0x1409baccc: mov r11, r9
    r11 = v5840;

    // 0x1409baccf: shr r11, 0x20
    r11 = t34;

    // 0x1409bacd3: shr r11, cl
    r11 = t35;

    // 0x1409bacd6: xor r11, r9
    r11 = t36;

    // 0x1409bacd9: imul r11, rsi
    r11 = t37;

    // 0x1409bacdd: xor r11, r10
    r11 = t38;

    // 0x1409baced: sete r8b
    r8 = t39;

    // 0x1409bacff: xor rdx, rsi
    rdx = t40;

    // 0x1409bad02: imul rdx, rsi
    rdx = t41;

    // 0x1409bad06: mov rcx, rdx
    rcx = v5912;

    // 0x1409bad09: shr rcx, 0x3c
    rcx = t42;

    // 0x1409bad0d: mov r9, rdx
    r9 = v5912;

    // 0x1409bad10: shr r9, 0x20
    r9 = t43;

    // 0x1409bad14: shr r9, cl
    r9 = t44;

    // 0x1409bad17: xor r9, rdx
    r9 = t45;

    // 0x1409bad1a: imul r9, rsi
    r9 = t46;

    // 0x1409bad1e: xor r9, r10
    r9 = t47;

    // 0x1409bad28: add rdi, rax
    rdi = v5681;

    // 0x1409bad2b: mov rax, r9
    rax = v5952;

    // 0x1409bad2e: sub rax, rdi
    rax = v5978;

    // 0x1409bad3b: add rsi, rax
    rsi = t48;

    // 0x1409bad48: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3187;

    // 0x1409bad4f: mov r9, rbx
    r9 = v6000;

    // 0x1409bad52: xor r9, rax
    r9 = t49;

    // 0x1409bad55: imul r9, rax
    r9 = t50;

    // 0x1409bad59: mov rcx, r9
    rcx = v6011;

    // 0x1409bad5c: shr rcx, 0x3c
    rcx = t51;

    // 0x1409bad60: mov rdx, r9
    rdx = v6011;

    // 0x1409bad63: shr rdx, 0x20
    rdx = t52;

    // 0x1409bad67: shr rdx, cl
    rdx = t53;

    // 0x1409bad6a: xor rdx, r9
    rdx = t54;

    // 0x1409bad77: mov r11, rbx
    r11 = v6000;

    // 0x1409bad7a: xor r11, r10
    r11 = t55;

    // 0x1409bad7d: imul r11, r10
    r11 = t56;

    // 0x1409bad81: mov rcx, r11
    rcx = v6058;

    // 0x1409bad84: shr rcx, 0x3c
    rcx = t57;

    // 0x1409bad88: mov r9, r11
    r9 = v6058;

    // 0x1409bad8b: shr r9, 0x20
    r9 = t58;

    // 0x1409bad8f: shr r9, cl
    r9 = t59;

    // 0x1409bad92: imul rdx, rax
    rdx = t60;

    // 0x1409bad96: xor r9, r11
    r9 = t61;

    // 0x1409bad99: imul r9, r10
    r9 = t62;

    // 0x1409bad9d: xor r9, rdx
    r9 = t63;

    // 0x1409badaa: mov r10, rbx
    r10 = v6000;

    // 0x1409badad: mov r15, rbx
    r15 = v6000;

    // 0x1409badb0: xor r10, rax
    r10 = t64;

    // 0x1409badb3: imul r10, rax
    r10 = t65;

    // 0x1409badb7: mov rcx, r10
    rcx = v6122;

    // 0x1409badba: shr rcx, 0x3c
    rcx = t66;

    // 0x1409badbe: mov r11, r10
    r11 = v6122;

    // 0x1409badc1: shr r11, 0x20
    r11 = t67;

    // 0x1409badc5: shr r11, cl
    r11 = t68;

    // 0x1409badd2: xor rcx, r9
    rcx = t69;

    // 0x1409badd5: xor r11, r10
    r11 = t70;

    // 0x1409badd8: imul r11, rax
    r11 = t71;

    // 0x1409baddc: xor r11, rdx
    r11 = t72;

    // 0x1409bade9: xor rax, r11
    rax = t73;

    // 0x1409badec: and r14b, r12b
    r14 = t74;

    // 0x1409badef: and r14b, r8b
    r14 = t75;

    // 0x1409badf2: movzx r9d, r14b
    r9 = t76;

    // 0x1409badf6: mov r8, qword ptr [rbp - 0x70]
    r8 = v4259;

    // 0x1409bae05: or rax, rcx
    rax = t77;

    // 0x1409bae08: sete al
    rax = t78;

    // 0x1409bae15: mov r10, rbx
    r10 = v6000;

    // 0x1409bae18: xor r10, r9
    r10 = t79;

    // 0x1409bae1b: imul r10, r9
    r10 = t80;

    // 0x1409bae1f: mov rcx, r10
    rcx = v6249;

    // 0x1409bae22: shr rcx, 0x3c
    rcx = t81;

    // 0x1409bae26: mov r11, r10
    r11 = v6249;

    // 0x1409bae29: shr r11, 0x20
    r11 = t82;

    // 0x1409bae2d: shr r11, cl
    r11 = t83;

    // 0x1409bae30: xor r11, r10
    r11 = t84;

    // 0x1409bae33: imul r11, r9
    r11 = t85;

    // 0x1409bae3c: xor r11, rdx
    r11 = t86;

    // 0x1409bae4f: sete r10b
    r10 = t87;

    // 0x1409bae5d: mov r9, r15
    r9 = v6113;

    // 0x1409bae60: xor r9, rax
    r9 = t88;

    // 0x1409bae63: imul r9, rax
    r9 = t89;

    // 0x1409bae67: mov rcx, r9
    rcx = v6335;

    // 0x1409bae6a: shr rcx, 0x3c
    rcx = t90;

    // 0x1409bae6e: mov r11, r9
    r11 = v6335;

    // 0x1409bae71: shr r11, 0x20
    r11 = t91;

    // 0x1409bae75: shr r11, cl
    r11 = t92;

    // 0x1409bae78: xor r11, r9
    r11 = t93;

    // 0x1409bae7b: imul r11, rax
    r11 = t94;

    // 0x1409bae7f: xor r11, rdx
    r11 = t95;

    // 0x1409bae89: add rsi, rdi
    rsi = v5970;

    // 0x1409bae8c: mov rax, r11
    rax = v6375;

    // 0x1409bae8f: sub rax, rsi
    rax = v6401;

    // 0x1409bae9c: add r11, rax
    r11 = t96;

    // 0x1409baea9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3596;

    // 0x1409baead: xor rdx, rax
    rdx = v6421;

    // 0x1409baeb4: mov rcx, rdx
    rcx = v6432;

    // 0x1409baebb: mov rdi, rdx
    rdi = v6432;

    // 0x1409baee0: sub r15, rsi
    r15 = v6485;

    // 0x1409baee3: sub r15, r11
    r15 = v6487;

    // 0x1409baef8: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2903;

    // 0x1409baf0c: mov rax, rdi
    rax = v6514;

    // 0x1409baf0f: sub rax, rsi
    rax = v6560;

    // 0x1409baf12: sub rax, r11
    rax = v6562;

    // 0x1409baf15: sub rax, r15
    rax = v6570;

    // 0x1409baf22: mov r13, qword ptr [rbp - 0x78]
    r13 = v2818;

    // 0x1409baf26: mov r10, r13
    r10 = v6588;

    // 0x1409baf30: mov rcx, r10
    rcx = v6599;

    // 0x1409baf37: mov rdx, r10
    rdx = v6599;

    // 0x1409baf5f: mov rdi, r13
    rdi = v6588;

    // 0x1409baf69: mov rcx, rdi
    rcx = v6660;

    // 0x1409baf70: mov r10, rdi
    r10 = v6660;

    // 0x1409baf81: mov rax, qword ptr [rbp - 0x48]
    rax = v3960;

    // 0x1409baf8b: mov r14, rbx
    r14 = v6532;

    // 0x1409bafb2: mov rdi, r13
    rdi = v6588;

    // 0x1409bafbc: mov rcx, rdi
    rcx = v6760;

    // 0x1409bafc3: mov r10, rdi
    r10 = v6760;

    // 0x1409baff6: mov rdi, r13
    rdi = v6588;

    // 0x1409bb000: mov rcx, rdi
    rcx = v6834;

    // 0x1409bb007: mov r10, rdi
    r10 = v6834;

    // 0x1409bb02d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4487;

    // 0x1409bb034: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4708;

    // 0x1409bb03c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4506;

    // 0x1409bb043: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4723;

    // 0x1409bb05c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4453;

    // 0x1409bb075: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3257;

    // 0x1409bb079: xor rdi, r10
    rdi = v6942;

    // 0x1409bb080: mov rcx, rdi
    rcx = v6953;

    // 0x1409bb087: mov rbx, rdi
    rbx = v6953;

    // 0x1409bb08e: shr rbx, cl
    rbx = v6968;

    // 0x1409bb09b: mov r13, qword ptr [rbp - 0x100]
    r13 = v4653;

    // 0x1409bb0a2: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5432;

    // 0x1409bb0bc: mov rcx, rbx
    rcx = v7010;

    // 0x1409bb0bf: sub rcx, rsi
    rcx = v7028;

    // 0x1409bb0c2: sub rcx, r11
    rcx = v7030;

    // 0x1409bb0c5: sub rcx, r15
    rcx = v7038;

    // 0x1409bb0c8: sub rcx, r9
    rcx = v7046;

    // 0x1409bb0d8: add rsi, qword ptr [rbp - 0xd0]
    rsi = v2792;

    // 0x1409bb0df: add rsi, r11
    rsi = v7072;

    // 0x1409bb0e2: add rsi, r15
    rsi = v7080;

    // 0x1409bb0e5: add rsi, r9
    rsi = v7088;

    // 0x1409bb112: add rcx, r10
    rcx = v7106;

    // 0x1409bb115: mov r14, rcx
    r14 = v7161;

    // 0x1409bb126: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x1409bb12a: imul rax, rdi
    rax = t97;

    // 0x1409bb12e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6927;

    // 0x1409bb132: mov r9, rcx
    r9 = v7190;

    // 0x1409bb138: sub rax, rcx
    rax = v7186;

    // 0x1409bb13b: mov r8, rcx
    r8 = v7190;

    // 0x1409bb146: mov rsi, r9
    rsi = v7194;

    // 0x1409bb149: sub rsi, rax
    rsi = v7216;

    // 0x1409bb14c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2831;

    // 0x1409bb156: mov r10, r12
    r10 = v6904;

    // 0x1409bb15c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5561;

    // 0x1409bb163: add rcx, rsi
    rcx = v7252;

    // 0x1409bb166: add r10, rsi
    r10 = v7218;

    // 0x1409bb169: add rsi, rdi
    rsi = v7184;

    // 0x1409bb16c: add rax, r8
    rax = v7210;

    // 0x1409bb16f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6463;

    // 0x1409bb176: mov rdi, r8
    rdi = v7286;

    // 0x1409bb179: or rdi, qword ptr [rbp - 0x18]
    rdi = v6207;

    // 0x1409bb185: add rax, rcx
    rax = v7308;

    // 0x1409bb188: sub r10, rcx
    r10 = v7262;

    // 0x1409bb18b: sub rsi, rcx
    rsi = v7270;

    // 0x1409bb18e: mov r11, qword ptr [rbp - 0x28]
    r11 = v6543;

    // 0x1409bb196: add rax, r10
    rax = v7338;

    // 0x1409bb199: sub rsi, r10
    rsi = v7328;

    // 0x1409bb19c: mov r15, qword ptr [rbp - 0x48]
    r15 = v6702;

    // 0x1409bb1a0: or r15, rbx
    r15 = v7139;

    // 0x1409bb1a7: add rsi, rax
    rsi = v7342;

    // 0x1409bb1aa: mov rax, qword ptr [rbp - 0x140]
    rax = v2673;

    // 0x1409bb1b8: mov r14, rax
    r14 = v7379;

    // 0x1409bb1bb: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3861;

    // 0x1409bb1ce: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2903;

    // 0x1409bb1e7: mov cl, byte ptr [rbp - 3]
    rcx = t98;

    // 0x1409bb1ea: and cl, byte ptr [rbp - 4]
    rcx = t99;

    // 0x1409bb1ed: and cl, byte ptr [rbp - 5]
    rcx = t100;

    // 0x1409bb1f0: movzx ecx, cl
    rcx = t101;

    // 0x1409bb210: or rbx, r8
    rbx = v7518;

    // 0x1409bb213: or rbx, rcx
    rbx = v7525;

    // 0x1409bb216: or rbx, rax
    rbx = v7532;

    // 0x1409bb219: or rbx, rdi
    rbx = v7539;

    // 0x1409bb226: imul rcx, rbx
    rcx = v7553;

    // 0x1409bb234: mov rax, rbx
    rax = v7546;

    // 0x1409bb237: mul rdx
    rax = v7559;

    // 0x1409bb23a: mov rsi, rax
    rsi = v7563;

    // 0x1409bb23d: add rdx, rcx
    rdx = v7555;

    // 0x1409bb25a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2990;

    // 0x1409bb265: mov rax, rsi
    rax = v7580;

    // 0x1409bb26b: mov rdi, qword ptr [rbp - 0x150]
    rdi = v2955;

    // 0x1409bb276: add rdx, rdi
    rdx = v7613;

    // 0x1409bb279: add rdx, rcx
    rdx = v7600;

    // 0x1409bb284: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3003;

    // 0x1409bb28b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6927;

    // 0x1409bb28f: sub rsi, rdi
    rsi = v7655;

    // 0x1409bb299: mov rax, r15
    rax = v7360;

    // 0x1409bb29c: or rax, rdx
    rax = v7669;

    // 0x1409bb29f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2873;

    // 0x1409bb2a3: or rcx, rax
    rcx = v7685;

    // 0x1409bb2aa: imul rsi, rcx
    rsi = v7659;

    // 0x1409bb2ae: add rsi, rdi
    rsi = v7705;

    // 0x1409bb2b1: mov r13, rdi
    r13 = v7657;

    // 0x1409bb2b8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4020;

    // 0x1409bb2bf: mov r10, rcx
    r10 = v7730;

    // 0x1409bb2c2: or r10, r11
    r10 = v7732;

    // 0x1409bb2c5: or r10, qword ptr [rbp - 0x18]
    r10 = v7734;

    // 0x1409bb2c9: or r10, r8
    r10 = v7741;

    // 0x1409bb2cc: or r10, rax
    r10 = v7748;

    // 0x1409bb2cf: mov rax, qword ptr [rbp - 0x78]
    rax = v2818;

    // 0x1409bb2d3: sub rax, r12
    rax = v7762;

    // 0x1409bb2d6: imul rax, r10
    rax = v7764;

    // 0x1409bb2da: add rax, r12
    rax = v7772;

    // 0x1409bb2e1: or rcx, rdx
    rcx = v7730;

    // 0x1409bb2ff: mov r8, qword ptr [rbp - 0x20]
    r8 = v7290;

    // 0x1409bb303: or rcx, r8
    rcx = v7795;

    // 0x1409bb306: mov r11, rcx
    r11 = v7823;

    // 0x1409bb309: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3016;

    // 0x1409bb310: lea rdx, [rsi + rcx]
    rdx = t102;

    // 0x1409bb314: imul r11, rdx
    r11 = v7834;

    // 0x1409bb322: imul rdx, rcx
    rdx = t103;

    // 0x1409bb326: add rdx, rsi
    rdx = t104;

    // 0x1409bb329: mov rcx, r11
    rcx = v7836;

    // 0x1409bb32c: sub rdx, r11
    rdx = t105;

    // 0x1409bb32f: add rcx, rax
    rcx = t106;

    // 0x1409bb33c: add rdi, rcx
    rdi = t107;

    // 0x1409bb33f: mov rax, qword ptr [rbp - 0x38]
    rax = v6910;

    // 0x1409bb343: sub rax, r13
    rax = v7882;

    // 0x1409bb346: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5700;

    // 0x1409bb351: sub r9, rax
    r9 = v7194;

    // 0x1409bb354: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3029;

    // 0x1409bb35b: add rcx, r9
    rcx = v7906;

    // 0x1409bb35e: add r9, qword ptr [rbp - 0x138]
    r9 = v4474;

    // 0x1409bb369: sub r9, r8
    r9 = v7916;

    // 0x1409bb36c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6543;

    // 0x1409bb374: sub rcx, r8
    rcx = v7908;

    // 0x1409bb377: sub rcx, r9
    rcx = v7942;

    // 0x1409bb37e: or r15, rsi
    r15 = v7936;

    // 0x1409bb385: add rdi, rdx
    rdi = v7874;

    // 0x1409bb38c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6927;

    // 0x1409bb390: add rax, rdi
    rax = v7992;

    // 0x1409bb393: add rax, r8
    rax = v7924;

    // 0x1409bb396: add rax, r9
    rax = v7938;

    // 0x1409bb399: add rcx, rax
    rcx = v8010;

    // 0x1409bb3a3: mov rax, r12
    rax = v6904;

    // 0x1409bb3a6: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3148;

    // 0x1409bb3ad: or rax, rsi
    rax = v8039;

    // 0x1409bb3b0: lea rdx, [r12 + rsi]
    rdx = v8039;

    // 0x1409bb3b4: mov rcx, rdx
    rcx = v8048;

    // 0x1409bb3ba: mov rax, r12
    rax = v6904;

    // 0x1409bb3ca: and rcx, r11
    rcx = t108;

    // 0x1409bb3d1: shr rsi, 0x28
    rsi = t109;

    // 0x1409bb3d8: or r9d, esi
    r9 = t110;

    // 0x1409bb3de: adc r12d, esi
    r12 = t111;

    // 0x1409bb3e7: sbb r12d, r9d
    r12 = t112;

    // 0x1409bb3ea: shl r12, 0x28
    r12 = t113;

    // 0x1409bb3ee: or r12, rdx
    r12 = v8143;

    // 0x1409bb3f1: mov rax, qword ptr [rbp - 0x180]
    rax = v3068;

    // 0x1409bb3f8: sub rax, r12
    rax = t114;

    // 0x1409bb3fb: mov r8, qword ptr [rbp - 0x80]
    r8 = v7687;

    // 0x1409bb3ff: imul rax, r8
    rax = v8159;

    // 0x1409bb403: add rax, r12
    rax = t115;

    // 0x1409bb417: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3081;

    // 0x1409bb422: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5114;

    // 0x1409bb433: lea rdx, [rax + rcx]
    rdx = v8200;

    // 0x1409bb437: sub rsi, rax
    rsi = v8214;

    // 0x1409bb43a: mov rax, qword ptr [rbp - 0x20]
    rax = v7290;

    // 0x1409bb43e: or rax, r15
    rax = v7962;

    // 0x1409bb445: add rsi, rdx
    rsi = v8222;

    // 0x1409bb459: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2831;

    // 0x1409bb460: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3094;

    // 0x1409bb467: sub rsi, rax
    rsi = t116;

    // 0x1409bb474: add rdx, rsi
    rdx = t117;

    // 0x1409bb484: imul rdx, r10
    rdx = v8287;

    // 0x1409bb488: add rsi, rdx
    rsi = t118;

    // 0x1409bb49c: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3107;

    // 0x1409bb4a3: imul rax, rdx
    rax = t119;

    // 0x1409bb4ab: add rax, rdx
    rax = v8330;

    // 0x1409bb4c2: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3120;

    // 0x1409bb4c9: sub rcx, rax
    rcx = t120;

    // 0x1409bb4d6: add rdx, rcx
    rdx = t121;

    // 0x1409bb4e6: imul rdx, r10
    rdx = v8380;

    // 0x1409bb4ea: add rsi, rdx
    rsi = t122;

    // 0x1409bb4fe: imul rax, r10
    rax = v8421;

    // 0x1409bb51e: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3135;

    // 0x1409bb525: sub rax, rdi
    rax = v8452;

    // 0x1409bb528: imul rax, r10
    rax = v8454;

    // 0x1409bb52c: add rax, rdi
    rax = v8462;

    // 0x1409bb540: imul rsi, rbx
    rsi = v8485;

    // 0x1409bb54e: mov rax, rbx
    rax = v7546;

    // 0x1409bb551: mul rcx
    rax = v8491;

    // 0x1409bb554: mov rcx, rax
    rcx = v8495;

    // 0x1409bb557: add rdx, rsi
    rdx = v8487;

    // 0x1409bb574: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3174;

    // 0x1409bb57f: mov rax, rcx
    rax = v8512;

    // 0x1409bb585: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3161;

    // 0x1409bb590: add rdx, rdi
    rdx = v8545;

    // 0x1409bb593: add rdx, rsi
    rdx = v8532;

    // 0x1409bb5a4: mov rax, qword ptr [rbp - 0xb8]
    rax = v3187;

    // 0x1409bb5ab: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6910;

    // 0x1409bb5af: sub rax, rcx
    rax = v8587;

    // 0x1409bb5b2: imul rax, r8
    rax = v8591;

    // 0x1409bb5b6: add rax, rcx
    rax = v8599;

    // 0x1409bb5ca: add rcx, qword ptr [rbp - 0x118]
    rcx = t123;

    // 0x1409bb5d1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6207;

    // 0x1409bb5d9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6375;

    // 0x1409bb5e0: sub rdx, rcx
    rdx = v8638;

    // 0x1409bb5ed: add rax, rdx
    rax = t124;

    // 0x1409bb5f0: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6463;

    // 0x1409bb5fb: add rax, rcx
    rax = v8634;

    // 0x1409bb5fe: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6514;

    // 0x1409bb605: sub rdx, rax
    rdx = v8672;

    // 0x1409bb615: mov r10, qword ptr [rbp - 0x48]
    r10 = v6702;

    // 0x1409bb61d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7010;

    // 0x1409bb621: sub rdx, rax
    rdx = v8698;

    // 0x1409bb624: sub rdx, rcx
    rdx = v8700;

    // 0x1409bb627: mov rsi, rdx
    rsi = v8708;

    // 0x1409bb637: add rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x1409bb63e: add rax, rcx
    rax = v8728;

    // 0x1409bb64e: mov r11, qword ptr [rbp - 0x50]
    r11 = v7139;

    // 0x1409bb656: add rcx, rdx
    rcx = v8746;

    // 0x1409bb66a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5539;

    // 0x1409bb68d: add rcx, rdx
    rcx = v8793;

    // 0x1409bb694: sub rdx, rcx
    rdx = v8789;

    // 0x1409bb6a1: add rsi, rdx
    rsi = v8815;

    // 0x1409bb6a8: sub rdx, rsi
    rdx = v8807;

    // 0x1409bb6b5: add rdi, rdx
    rdi = v8837;

    // 0x1409bb6bc: sub rdx, rdi
    rdx = v8829;

    // 0x1409bb6c9: add r8, rdx
    r8 = v8859;

    // 0x1409bb6d1: sub rdx, r8
    rdx = v8851;

    // 0x1409bb6de: add r9, rdx
    r9 = v8881;

    // 0x1409bb6e5: sub rdx, r9
    rdx = v8873;

    // 0x1409bb6f2: add r10, rdx
    r10 = v8903;

    // 0x1409bb6f9: add rax, qword ptr [rbp - 0x88]
    rax = v3055;

    // 0x1409bb700: add rax, rcx
    rax = v8917;

    // 0x1409bb703: add rax, rsi
    rax = v8925;

    // 0x1409bb706: add rax, rdi
    rax = v8933;

    // 0x1409bb709: add rax, r8
    rax = v8941;

    // 0x1409bb70c: add rax, r9
    rax = v8949;

    // 0x1409bb70f: add rax, r10
    rax = v8957;

    // 0x1409bb723: mov r12, r14
    r12 = v7403;

    // 0x1409bb72d: pop rbp
    rbp = v2057;

    // 0x1403d15dc: mov rsp, r12
    rsp = v8991;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7371;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7709;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7776;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7973;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8018;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8173;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8245;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8309;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8340;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8402;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8437;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8466;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8603;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d15ec: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t125;
    *(uint8_t*)0x7fff001fee4e = t126;
    *(uint8_t*)0x7fff001fee4d = t127;
    *(uint8_t*)0x7fff001fee4c = t128;
    *(uint8_t*)0x7fff001fee4b = t129;
    *(uint8_t*)0x7fff001fee4a = t130;
    *(uint8_t*)0x7fff001fee49 = t131;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t132;
    *(uint8_t*)0x7fff001fee76 = t133;
    *(uint8_t*)0x7fff001fee75 = t134;
    *(uint8_t*)0x7fff001fee74 = t135;
    *(uint8_t*)0x7fff001fee73 = t136;
    *(uint8_t*)0x7fff001fee72 = t137;
    *(uint8_t*)0x7fff001fee71 = t138;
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
    *(uint8_t*)0x7fff001fee97 = t139;
    *(uint8_t*)0x7fff001fee96 = t140;
    *(uint8_t*)0x7fff001fee95 = t141;
    *(uint8_t*)0x7fff001fee94 = t142;
    *(uint8_t*)0x7fff001fee93 = t143;
    *(uint8_t*)0x7fff001fee92 = t144;
    *(uint8_t*)0x7fff001fee91 = t145;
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
    *(uint8_t*)0x7fff001feecf = t146;
    *(uint8_t*)0x7fff001feece = t147;
    *(uint8_t*)0x7fff001feecd = t148;
    *(uint8_t*)0x7fff001feecc = t149;
    *(uint8_t*)0x7fff001feecb = t150;
    *(uint8_t*)0x7fff001feeca = t151;
    *(uint8_t*)0x7fff001feec9 = t152;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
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
    *(uint8_t*)0x7fff001fef2f = t160;
    *(uint8_t*)0x7fff001fef2e = t161;
    *(uint8_t*)0x7fff001fef2d = t162;
    *(uint8_t*)0x7fff001fef2c = t163;
    *(uint8_t*)0x7fff001fef2b = t164;
    *(uint8_t*)0x7fff001fef2a = t165;
    *(uint8_t*)0x7fff001fef29 = t166;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t167;
    *(uint8_t*)0x7fff001fef3e = t168;
    *(uint8_t*)0x7fff001fef3d = t169;
    *(uint8_t*)0x7fff001fef3c = t170;
    *(uint8_t*)0x7fff001fef3b = t171;
    *(uint8_t*)0x7fff001fef3a = t172;
    *(uint8_t*)0x7fff001fef39 = t173;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t174;
    *(uint8_t*)0x7fff001fef46 = t175;
    *(uint8_t*)0x7fff001fef45 = t176;
    *(uint8_t*)0x7fff001fef44 = t177;
    *(uint8_t*)0x7fff001fef43 = t178;
    *(uint8_t*)0x7fff001fef42 = t179;
    *(uint8_t*)0x7fff001fef41 = t180;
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
    *(uint8_t*)0x7fff001fef67 = t181;
    *(uint8_t*)0x7fff001fef66 = t182;
    *(uint8_t*)0x7fff001fef65 = t183;
    *(uint8_t*)0x7fff001fef64 = t184;
    *(uint8_t*)0x7fff001fef63 = t185;
    *(uint8_t*)0x7fff001fef62 = t186;
    *(uint8_t*)0x7fff001fef61 = t187;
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
    *(uint8_t*)0x7fff001fef97 = t188;
    *(uint8_t*)0x7fff001fef96 = t189;
    *(uint8_t*)0x7fff001fef95 = t190;
    *(uint8_t*)0x7fff001fef94 = t191;
    *(uint8_t*)0x7fff001fef93 = t192;
    *(uint8_t*)0x7fff001fef92 = t193;
    *(uint8_t*)0x7fff001fef91 = t194;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t195;
    *(uint8_t*)0x7fff001fef9e = t196;
    *(uint8_t*)0x7fff001fef9d = t197;
    *(uint8_t*)0x7fff001fef9c = t198;
    *(uint8_t*)0x7fff001fef9b = t199;
    *(uint8_t*)0x7fff001fef9a = t200;
    *(uint8_t*)0x7fff001fef99 = t201;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t202;
    *(uint8_t*)0x7fff001fefb6 = t203;
    *(uint8_t*)0x7fff001fefb5 = t204;
    *(uint8_t*)0x7fff001fefb4 = t205;
    *(uint8_t*)0x7fff001fefb3 = t206;
    *(uint8_t*)0x7fff001fefb2 = t207;
    *(uint8_t*)0x7fff001fefb1 = t208;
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

    // 0x1404651e5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424a85b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424a85c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409ba2a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t181;
    *(uint8_t*)0x7fff001fee36 = t182;
    *(uint8_t*)0x7fff001fee35 = t183;
    *(uint8_t*)0x7fff001fee34 = t184;
    *(uint8_t*)0x7fff001fee33 = t185;
    *(uint8_t*)0x7fff001fee32 = t186;
    *(uint8_t*)0x7fff001fee31 = t187;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409ba2af: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xe4;
    *(uint8_t*)0x7fff001fed66 = 0xd0;
    *(uint8_t*)0x7fff001fed65 = 0xfe;
    *(uint8_t*)0x7fff001fed64 = 0x25;
    *(uint8_t*)0x7fff001fed63 = 0xe8;
    *(uint8_t*)0x7fff001fed62 = 0x23;
    *(uint8_t*)0x7fff001fed61 = 0x1c;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1409ba2bb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t209;
    *(uint8_t*)0x7fff001fee16 = t210;
    *(uint8_t*)0x7fff001fee15 = t211;
    *(uint8_t*)0x7fff001fee14 = t212;
    *(uint8_t*)0x7fff001fee13 = t213;
    *(uint8_t*)0x7fff001fee12 = t214;
    *(uint8_t*)0x7fff001fee11 = t215;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1409ba2c4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1409ba2d0: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x56;
    *(uint8_t*)0x7fff001fedf6 = 0x88;
    *(uint8_t*)0x7fff001fedf5 = 0xf2;
    *(uint8_t*)0x7fff001fedf4 = 0x53;
    *(uint8_t*)0x7fff001fedf3 = 0x6d;
    *(uint8_t*)0x7fff001fedf2 = 0x93;
    *(uint8_t*)0x7fff001fedf1 = 0xba;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1409ba2ed: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xac509d3bd2b28821;

    // 0x1409ba2f4: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2873;

    // 0x1409ba305: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xac509d3bd2b28822;

    // 0x1409ba32b: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x31;

    // 0x1409ba32e: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x1409ba33a: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2955;

    // 0x1409ba351: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2990;

    // 0x1409ba35d: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t216;
    *(uint8_t*)0x7fff001fecde = t217;
    *(uint8_t*)0x7fff001fecdd = t218;
    *(uint8_t*)0x7fff001fecdc = t219;
    *(uint8_t*)0x7fff001fecdb = t220;
    *(uint8_t*)0x7fff001fecda = t221;
    *(uint8_t*)0x7fff001fecd9 = t222;
    *(uint64_t*)0x7fff001fecd8 = v3003;

    // 0x1409ba369: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t223;
    *(uint8_t*)0x7fff001fecce = t224;
    *(uint8_t*)0x7fff001feccd = t225;
    *(uint8_t*)0x7fff001feccc = t226;
    *(uint8_t*)0x7fff001feccb = t227;
    *(uint8_t*)0x7fff001fecca = t228;
    *(uint8_t*)0x7fff001fecc9 = t229;
    *(uint64_t*)0x7fff001fecc8 = v3016;

    // 0x1409ba378: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t230;
    *(uint8_t*)0x7fff001fecc6 = t231;
    *(uint8_t*)0x7fff001fecc5 = t232;
    *(uint8_t*)0x7fff001fecc4 = t233;
    *(uint8_t*)0x7fff001fecc3 = t234;
    *(uint8_t*)0x7fff001fecc2 = t235;
    *(uint8_t*)0x7fff001fecc1 = t236;
    *(uint64_t*)0x7fff001fecc0 = v3029;

    // 0x1409ba387: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3042;

    // 0x1409ba393: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3055;

    // 0x1409ba3a2: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t237;
    *(uint8_t*)0x7fff001fecb6 = t238;
    *(uint8_t*)0x7fff001fecb5 = t239;
    *(uint8_t*)0x7fff001fecb4 = t240;
    *(uint8_t*)0x7fff001fecb3 = t241;
    *(uint8_t*)0x7fff001fecb2 = t242;
    *(uint8_t*)0x7fff001fecb1 = t243;
    *(uint64_t*)0x7fff001fecb0 = v3068;

    // 0x1409ba3b1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3081;

    // 0x1409ba3c0: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t244;
    *(uint8_t*)0x7fff001fecae = t245;
    *(uint8_t*)0x7fff001fecad = t246;
    *(uint8_t*)0x7fff001fecac = t247;
    *(uint8_t*)0x7fff001fecab = t248;
    *(uint8_t*)0x7fff001fecaa = t249;
    *(uint8_t*)0x7fff001feca9 = t250;
    *(uint64_t*)0x7fff001feca8 = v3094;

    // 0x1409ba3cf: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t251;
    *(uint8_t*)0x7fff001feca6 = t252;
    *(uint8_t*)0x7fff001feca5 = t253;
    *(uint8_t*)0x7fff001feca4 = t254;
    *(uint8_t*)0x7fff001feca3 = t255;
    *(uint8_t*)0x7fff001feca2 = t256;
    *(uint8_t*)0x7fff001feca1 = t257;
    *(uint64_t*)0x7fff001feca0 = v3107;

    // 0x1409ba3e6: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3122;

    // 0x1409ba3f5: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t258;
    *(uint8_t*)0x7fff001fec96 = t259;
    *(uint8_t*)0x7fff001fec95 = t260;
    *(uint8_t*)0x7fff001fec94 = t261;
    *(uint8_t*)0x7fff001fec93 = t262;
    *(uint8_t*)0x7fff001fec92 = t263;
    *(uint8_t*)0x7fff001fec91 = t264;
    *(uint64_t*)0x7fff001fec90 = v3135;

    // 0x1409ba404: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t265;
    *(uint8_t*)0x7fff001fecbe = t266;
    *(uint8_t*)0x7fff001fecbd = t267;
    *(uint8_t*)0x7fff001fecbc = t268;
    *(uint8_t*)0x7fff001fecbb = t269;
    *(uint8_t*)0x7fff001fecba = t270;
    *(uint8_t*)0x7fff001fecb9 = t271;
    *(uint64_t*)0x7fff001fecb8 = v3148;

    // 0x1409ba413: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3161;

    // 0x1409ba422: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3174;

    // 0x1409ba431: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t272;
    *(uint8_t*)0x7fff001fed7e = t273;
    *(uint8_t*)0x7fff001fed7d = t274;
    *(uint8_t*)0x7fff001fed7c = t275;
    *(uint8_t*)0x7fff001fed7b = t276;
    *(uint8_t*)0x7fff001fed7a = t277;
    *(uint8_t*)0x7fff001fed79 = t278;
    *(uint64_t*)0x7fff001fed78 = v3187;

    // 0x1409ba4c2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ba4d9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3257;

    // 0x1409ba4ff: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3295;

    // 0x1409ba50f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ba539: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x1409ba550: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ba55b: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1409ba56e: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2903;

    // 0x1409ba5dd: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t279;
    *(uint8_t*)0x7fff001fecd6 = t280;
    *(uint8_t*)0x7fff001fecd5 = t281;
    *(uint8_t*)0x7fff001fecd4 = t282;
    *(uint8_t*)0x7fff001fecd3 = t283;
    *(uint8_t*)0x7fff001fecd2 = t284;
    *(uint8_t*)0x7fff001fecd1 = t285;
    *(uint64_t*)0x7fff001fecd0 = v3120;

    // 0x1409ba602: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ba608: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x1409ba61b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3596;

    // 0x1409ba644: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3734;

    // 0x1409ba654: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ba65a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3861;

    // 0x1409ba69c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ba6a7: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x1409ba6af: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3960;

    // 0x1409ba6d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfcf410ccc5d21d07;

    // 0x1409ba6d7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4020;

    // 0x1409ba6ea: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfcf410ccc5d21d08;

    // 0x1409ba76f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4178;

    // 0x1409ba833: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4259;

    // 0x1409ba862: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4453;

    // 0x1409ba871: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4474;

    // 0x1409ba87b: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xed;
    *(uint64_t*)0x7fff001fed20 = v4487;

    // 0x1409ba885: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xed;
    *(uint64_t*)0x7fff001fed28 = v4506;

    // 0x1409ba8fa: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x7f;
    *(uint8_t*)0x7fff001fed36 = 0x2;
    *(uint8_t*)0x7fff001fed35 = 0x8;
    *(uint8_t*)0x7fff001fed34 = 0xe5;
    *(uint8_t*)0x7fff001fed33 = 0x96;
    *(uint8_t*)0x7fff001fed32 = 0x3a;
    *(uint8_t*)0x7fff001fed31 = 0xab;
    *(uint64_t*)0x7fff001fed30 = v4653;

    // 0x1409ba932: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4708;

    // 0x1409ba93a: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4723;

    // 0x1409ba9a1: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ba9a9: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ba9e6: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ba9ed: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409baa02: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409baa0f: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409baa58: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xbb;
    *(uint8_t*)0x7fff001fed16 = 0x7b;
    *(uint8_t*)0x7fff001fed15 = 0xa0;
    *(uint8_t*)0x7fff001fed14 = 0xad;
    *(uint8_t*)0x7fff001fed13 = 0xc3;
    *(uint8_t*)0x7fff001fed12 = 0x7b;
    *(uint8_t*)0x7fff001fed11 = 0xaa;
    *(uint64_t*)0x7fff001fed10 = v5114;

    // 0x1409bab5a: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xbb;
    *(uint8_t*)0x7fff001fed5e = 0x7b;
    *(uint8_t*)0x7fff001fed5d = 0xa0;
    *(uint8_t*)0x7fff001fed5c = 0xad;
    *(uint8_t*)0x7fff001fed5b = 0xc3;
    *(uint8_t*)0x7fff001fed5a = 0x7b;
    *(uint8_t*)0x7fff001fed59 = 0xaa;
    *(uint64_t*)0x7fff001fed58 = v5432;

    // 0x1409baba3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x700b45cb37a8433b;

    // 0x1409babb3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5539;

    // 0x1409babc9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t286;
    *(uint8_t*)0x7fff001fed56 = t287;
    *(uint8_t*)0x7fff001fed55 = t288;
    *(uint8_t*)0x7fff001fed54 = t289;
    *(uint8_t*)0x7fff001fed53 = t290;
    *(uint8_t*)0x7fff001fed52 = t291;
    *(uint8_t*)0x7fff001fed51 = t292;
    *(uint64_t*)0x7fff001fed50 = v5561;

    // 0x1409babd0: mov edx, ecx
    *(bytes<0>*)<sym> = t293;

    // 0x1409bac34: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x52;

    // 0x1409bac3d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5700;

    // 0x1409bac62: cmp rsi, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x1409bac69: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t295;
    *(uint8_t*)0x7fff001fee2c = t295;

    // 0x1409baca6: cmp r11, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x1409bacad: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t297;
    *(uint8_t*)0x7fff001fee2b = t297;

    // 0x1409bacea: cmp r11, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x1409bacf1: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t299;
    *(uint8_t*)0x7fff001fee2d = t299;

    // 0x1409bad21: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t300;
    *(uint8_t*)0x7fff001fed1e = t301;
    *(uint8_t*)0x7fff001fed1d = t302;
    *(uint8_t*)0x7fff001fed1c = t303;
    *(uint8_t*)0x7fff001fed1b = t304;
    *(uint8_t*)0x7fff001fed1a = t305;
    *(uint8_t*)0x7fff001fed19 = t306;
    *(uint64_t*)0x7fff001fed18 = v5952;

    // 0x1409badf2: movzx r9d, r14b
    *(bytes<0>*)<sym> = t307;
    *(bytes<0>*)<sym> = t308;

    // 0x1409badfd: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6207;

    // 0x1409bae4c: cmp r11, rax
    *(bytes<0>*)<sym> = t309;

    // 0x1409bae82: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t310;
    *(uint8_t*)0x7fff001fed46 = t311;
    *(uint8_t*)0x7fff001fed45 = t312;
    *(uint8_t*)0x7fff001fed44 = t313;
    *(uint8_t*)0x7fff001fed43 = t314;
    *(uint8_t*)0x7fff001fed42 = t315;
    *(uint8_t*)0x7fff001fed41 = t316;
    *(uint64_t*)0x7fff001fed40 = v6375;

    // 0x1409baecb: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6463;

    // 0x1409baef1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xb6;
    *(uint8_t*)0x7fff001fed4e = 0xd2;
    *(uint8_t*)0x7fff001fed4d = 0xd4;
    *(uint8_t*)0x7fff001fed4c = 0xb3;
    *(uint8_t*)0x7fff001fed4b = 0x8;
    *(uint8_t*)0x7fff001fed4a = 0x60;
    *(uint8_t*)0x7fff001fed49 = 0xb8;
    *(uint64_t*)0x7fff001fed48 = v6514;

    // 0x1409baf04: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6543;

    // 0x1409baf87: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6702;

    // 0x1409baf9f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xed7b656dffee410a;

    // 0x1409bafa5: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1409bafe1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3685a6fcb43d92d;

    // 0x1409bafe8: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1409bb02a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9939adb495ecd1ed;

    // 0x1409bb04e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6910;

    // 0x1409bb064: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6927;

    // 0x1409bb0a9: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001ff00f = 0xbb;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0xc3;
    *(uint8_t*)0x7fff001ff00a = 0x7b;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
    *(uint64_t*)0x7fff001ff008 = v6986;

    // 0x1409bb0b8: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x67;
    *(uint8_t*)0x7fff001fedde = 0xab;
    *(uint8_t*)0x7fff001feddd = 0x24;
    *(uint8_t*)0x7fff001feddc = 0x8d;
    *(uint8_t*)0x7fff001feddb = 0x87;
    *(uint8_t*)0x7fff001fedda = 0x2e;
    *(uint8_t*)0x7fff001fedd9 = 0x80;
    *(uint64_t*)0x7fff001fedd8 = v7010;

    // 0x1409bb10e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7139;

    // 0x1409bb118: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x21;
    *(uint8_t*)0x7fff001fedd6 = 0xf0;
    *(uint8_t*)0x7fff001fedd5 = 0xe6;
    *(uint8_t*)0x7fff001fedd4 = 0xb1;
    *(uint8_t*)0x7fff001fedd3 = 0xc5;
    *(uint8_t*)0x7fff001fedd2 = 0x4e;
    *(uint8_t*)0x7fff001fedd1 = 0x29;
    *(uint64_t*)0x7fff001fedd0 = v7161;

    // 0x1409bb17d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7290;

    // 0x1409bb1b1: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = 0x21;
    *(uint8_t*)0x7fff001fee46 = 0xf0;
    *(uint8_t*)0x7fff001fee45 = 0xe6;
    *(uint8_t*)0x7fff001fee44 = 0xb1;
    *(uint8_t*)0x7fff001fee43 = 0xc5;
    *(uint8_t*)0x7fff001fee42 = 0x4e;
    *(uint8_t*)0x7fff001fee41 = 0x29;
    *(uint64_t*)0x7fff001fee40 = v7169;

    // 0x1409bb1b4: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7371;

    // 0x1409bb1f0: movzx ecx, cl
    *(bytes<0>*)<sym> = t317;
    *(bytes<0>*)<sym> = t318;

    // 0x1409bb27c: mov qword ptr [r14 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7625;

    // 0x1409bb280: mov qword ptr [r14 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7606;

    // 0x1409bb2a6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7687;

    // 0x1409bb2b4: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t319;
    *(uint8_t*)0x7fff001fee76 = t320;
    *(uint8_t*)0x7fff001fee75 = t321;
    *(uint8_t*)0x7fff001fee74 = t322;
    *(uint8_t*)0x7fff001fee73 = t323;
    *(uint8_t*)0x7fff001fee72 = t324;
    *(uint8_t*)0x7fff001fee71 = t325;
    *(uint64_t*)0x7fff001fee70 = v7709;

    // 0x1409bb2dd: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7776;

    // 0x1409bb388: mov qword ptr [r14 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t326;
    *(uint8_t*)0x7fff001fee96 = t327;
    *(uint8_t*)0x7fff001fee95 = t328;
    *(uint8_t*)0x7fff001fee94 = t329;
    *(uint8_t*)0x7fff001fee93 = t330;
    *(uint8_t*)0x7fff001fee92 = t331;
    *(uint8_t*)0x7fff001fee91 = t332;
    *(uint64_t*)0x7fff001fee90 = v7973;

    // 0x1409bb39c: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8018;

    // 0x1409bb3d8: or r9d, esi
    *(bytes<0>*)<sym> = t333;

    // 0x1409bb3db: cmp rcx, rax
    *(bytes<0>*)<sym> = v8071;

    // 0x1409bb3de: adc r12d, esi
    *(bytes<0>*)<sym> = t334;

    // 0x1409bb3e4: cmp rcx, rdx
    *(bytes<0>*)<sym> = v8071;

    // 0x1409bb3e7: sbb r12d, r9d
    *(bytes<0>*)<sym> = t335;

    // 0x1409bb406: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t336;
    *(uint8_t*)0x7fff001fef2e = t337;
    *(uint8_t*)0x7fff001fef2d = t338;
    *(uint8_t*)0x7fff001fef2c = t339;
    *(uint8_t*)0x7fff001fef2b = t340;
    *(uint8_t*)0x7fff001fef2a = t341;
    *(uint8_t*)0x7fff001fef29 = t342;
    *(uint64_t*)0x7fff001fef28 = v8173;

    // 0x1409bb448: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0xbb;
    *(uint8_t*)0x7fff001fef36 = 0x7b;
    *(uint8_t*)0x7fff001fef35 = 0xa0;
    *(uint8_t*)0x7fff001fef34 = 0xad;
    *(uint8_t*)0x7fff001fef33 = 0xc3;
    *(uint8_t*)0x7fff001fef32 = 0x7b;
    *(uint8_t*)0x7fff001fef31 = 0xaa;
    *(uint64_t*)0x7fff001fef30 = v8245;

    // 0x1409bb48b: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t343;
    *(uint8_t*)0x7fff001fef3e = t344;
    *(uint8_t*)0x7fff001fef3d = t345;
    *(uint8_t*)0x7fff001fef3c = t346;
    *(uint8_t*)0x7fff001fef3b = t347;
    *(uint8_t*)0x7fff001fef3a = t348;
    *(uint8_t*)0x7fff001fef39 = t349;
    *(uint64_t*)0x7fff001fef38 = v8309;

    // 0x1409bb4ae: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t350;
    *(uint8_t*)0x7fff001fef46 = t351;
    *(uint8_t*)0x7fff001fef45 = t352;
    *(uint8_t*)0x7fff001fef44 = t353;
    *(uint8_t*)0x7fff001fef43 = t354;
    *(uint8_t*)0x7fff001fef42 = t355;
    *(uint8_t*)0x7fff001fef41 = t356;
    *(uint64_t*)0x7fff001fef40 = v8340;

    // 0x1409bb4ed: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t357;
    *(uint8_t*)0x7fff001fef66 = t358;
    *(uint8_t*)0x7fff001fef65 = t359;
    *(uint8_t*)0x7fff001fef64 = t360;
    *(uint8_t*)0x7fff001fef63 = t361;
    *(uint8_t*)0x7fff001fef62 = t362;
    *(uint8_t*)0x7fff001fef61 = t363;
    *(uint64_t*)0x7fff001fef60 = v8402;

    // 0x1409bb517: mov qword ptr [r14 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8437;

    // 0x1409bb52f: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t364;
    *(uint8_t*)0x7fff001fef96 = t365;
    *(uint8_t*)0x7fff001fef95 = t366;
    *(uint8_t*)0x7fff001fef94 = t367;
    *(uint8_t*)0x7fff001fef93 = t368;
    *(uint8_t*)0x7fff001fef92 = t369;
    *(uint8_t*)0x7fff001fef91 = t370;
    *(uint64_t*)0x7fff001fef90 = v8466;

    // 0x1409bb596: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8557;

    // 0x1409bb59d: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8538;

    // 0x1409bb5b9: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
    *(uint64_t*)0x7fff001fefb0 = v8603;

    // 0x1409bb659: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x12;
    *(uint8_t*)0x7fff001fefde = 0x45;
    *(uint8_t*)0x7fff001fefdd = 0xec;
    *(uint8_t*)0x7fff001fefdc = 0x26;
    *(uint8_t*)0x7fff001fefdb = 0x50;
    *(uint8_t*)0x7fff001fefda = 0x86;
    *(uint8_t*)0x7fff001fefd9 = 0x3c;
    *(uint64_t*)0x7fff001fefd8 = v8760;

    // 0x1403d15df: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1403d15e4;

    // 0x1403d15ec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1403d15f0;

    // 0xbb7ba0adc37bbf3c: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = 0xe0;
```
