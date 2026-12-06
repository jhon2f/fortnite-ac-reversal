# Devirtualized pseudocode — chain bdll_1803c4cea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4cea` |
| seed | `0xc023ffe5fafbd8d1` |
| insns_emulated | `938` |
| expected_insns | `846` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 830 |
| raw mem_writes | 1173 |
| stmts after lifting | 2003 |
| constant-only writes before fold | 1077 |
| constant-only writes after fold  | 1077 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 488 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v3103 ^ v3101)
    t2 = (v3105 * v3101)
    t3 = (v3116 >> 0x3c)
    t4 = (v3125 >> 0x20)
    t5 = (v3127 >> (zext<64>(extract<7:0>(v3118)) & 0x3f))
    t6 = (v3143 ^ v3141)
    t7 = (v3145 * v3141)
    t8 = (v3156 >> 0x3c)
    t9 = (v3165 >> 0x20)
   t10 = (v3167 >> (zext<64>(extract<7:0>(v3158)) & 0x3f))
   t11 = (v3134 ^ v3112)
   t12 = (v3181 * v3101)
   t13 = (v3174 ^ v3152)
   t14 = (v3192 * v3141)
   t15 = (v3205 ^ v3203)
   t16 = (v3207 * v3203)
   t17 = (v3218 >> 0x3c)
   t18 = (v3227 >> 0x20)
   t19 = (v3229 >> (zext<64>(extract<7:0>(v3220)) & 0x3f))
   t20 = (v3236 ^ v3214)
   t21 = (v3243 * v3203)
   t22 = (v3250 ^ v3188)
   t23 = (v3263 ^ v3261)
   t24 = (v3276 * v3261)
   t25 = (v3287 >> 0x3c)
   t26 = (v3296 >> 0x20)
   t27 = (v3298 >> (zext<64>(extract<7:0>(v3289)) & 0x3f))
   t28 = (v3312 ^ v3254)
   t29 = (v3305 ^ v3283)
   t30 = (v3321 * v3261)
   t31 = (v3328 ^ v3188)
   t32 = (v3339 ^ v3332)
   t33 = (v3199 ^ v3188)
   t34 = (v3366 + v3348)
   t35 = (v3341 | v3314)
   t36 = concat(0x0, ((v3388 == 1) ? 0x1 : 0x0))
   t37 = (v3394 ^ v3392)
   t38 = (v3396 * v3392)
   t39 = (v3407 >> 0x3c)
   t40 = (v3416 >> 0x20)
   t41 = (v3418 >> (zext<64>(extract<7:0>(v3409)) & 0x3f))
   t42 = (v3425 ^ v3403)
   t43 = (v3432 * v3392)
   t44 = (v3439 ^ v3188)
   t45 = concat(0x0, ((v3458 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3464)
   t47 = (v3368 * v3472)
   t48 = (v3696 - v3672)
   t49 = (v3902 - v3894)
   t50 = (v3912 + v3904)
   t51 = (v4139 - v3926)
   t52 = (v4330 - v3926)
   t53 = (v4364 + v4345)
   t54 = (v4584 - v4576)
   t55 = (v4967 - v3926)
   t56 = (v5001 + v4993)
   t57 = (v4576 + v4662)
   t58 = (v5027 + v5019)
   t59 = (v5062 - v5060)
   t60 = (v5085 * v5106)
   t61 = (v5123 * v5106)
   t62 = (v5140 * v5106)
   t63 = (v5106 * v5064)
   t64 = (v5060 + v5150)
   t65 = (v5162 - v5164)
   t66 = (v5185 - v5164)
   t67 = (v5164 - v5154)
   t68 = (v5203 - v5205)
   t69 = (v5146 * v5207)
   t70 = (v5205 + v5226)
   t71 = (v5262 - v5230)
   t72 = (v5281 + v5289)
   t73 = (v5352 - v5305)
   t74 = (v5354 + v5362)
   t75 = (v5148 * v5166)
   t76 = (v5187 - v5409)
   t77 = (v5458 + v5142)
   t78 = (v5495 - v5487)
   t79 = (v5549 - v5154)
   t80 = (v5707 - v5699)
   t81 = (v5744 - v5746)
   t82 = (v5764 + v5772)
   t83 = (v5825 - v5746)
   t84 = (v5873 + v5889)
   t85 = (v5956 - v5948)
   t86 = (v5993 - v5995)
   t87 = (v6013 + v6021)
   t88 = (v6074 - v6037)
   t89 = (v6124 + v6140)
   t90 = (v6195 - v6193)
   t91 = (v6197 + v6205)
   t92 = (v5985 - v6193)
   t93 = (v6238 + v6246)
   t94 = (v6258 + v6256)
   t95 = (v6262 - v6258)
   t96 = (v6274 - v6272)
   t97 = (v6284 + v6276)
   t98 = (v6311 - v6272)
   t99 = (v6329 + v6321)
  t100 = (v6358 + v6350)
  t101 = (v6393 + v6385)
  t102 = (v6428 + v6420)
  t103 = (v6461 + v6453)
  t104 = (v6496 + v6488)
  t105 = (v6066 - v6659)
  t106 = (v6719 + v6727)
  t107 = (v6823 - v6821)
  t108 = (v6825 + v6833)
  t109 = (v5736 - v6821)
  t110 = (v6855 + v6863)
  t111 = (v5817 - v6821)
  t112 = (v6927 + v6935)
  t113 = (v6970 + v4662)
  t114 = (v6990 + v6988)
  t115 = (v7019 + v2822)
  t116 = (v7079 + v7077)
  t117 = (v7081 + v5041)
  t118 = (v7243 * v7241)
  t119 = (v7249 >> 0x20)
  t120 = (v7258 >> 0x3c)
  t121 = (v7251 >> (zext<64>(extract<7:0>(v7260)) & 0x3f))
  t122 = (v7267 ^ v7245)
  t123 = (v7274 * v7241)
  t124 = (v7281 ^ v7239)
  t125 = (v7292 * v7285)
  t126 = (v7298 ^ v7294)
  t127 = (v7285 * v7315)
  t128 = (v7321 ^ v7317)
  t129 = (v7340 * v7237)
  t130 = extract<127:64>((zext<?>(v7340) * zext<?>(v7237)))
  t131 = extract<63:0>(bvudiv(concat(v7343, v7342), zext<?>(v7129)))
  t132 = extract<63:0>(bvurem(concat(v7343, v7342), zext<?>(v7129)))
  t133 = extract<63:56>(v2059)
  t134 = extract<55:48>(v2059)
  t135 = extract<47:40>(v2059)
  t136 = extract<39:32>(v2059)
  t137 = extract<31:24>(v2059)
  t138 = extract<23:16>(v2059)
  t139 = extract<15:8>(v2059)
  t140 = extract<63:56>(v2050)
  t141 = extract<55:48>(v2050)
  t142 = extract<47:40>(v2050)
  t143 = extract<39:32>(v2050)
  t144 = extract<31:24>(v2050)
  t145 = extract<23:16>(v2050)
  t146 = extract<15:8>(v2050)
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2048)
  t155 = extract<55:48>(v2048)
  t156 = extract<47:40>(v2048)
  t157 = extract<39:32>(v2048)
  t158 = extract<31:24>(v2048)
  t159 = extract<23:16>(v2048)
  t160 = extract<15:8>(v2048)
  t161 = extract<63:56>(v2049)
  t162 = extract<55:48>(v2049)
  t163 = extract<47:40>(v2049)
  t164 = extract<39:32>(v2049)
  t165 = extract<31:24>(v2049)
  t166 = extract<23:16>(v2049)
  t167 = extract<15:8>(v2049)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2054)
  t176 = extract<55:48>(v2054)
  t177 = extract<47:40>(v2054)
  t178 = extract<39:32>(v2054)
  t179 = extract<31:24>(v2054)
  t180 = extract<23:16>(v2054)
  t181 = extract<15:8>(v2054)
  t182 = extract<63:56>(v2051)
  t183 = extract<55:48>(v2051)
  t184 = extract<47:40>(v2051)
  t185 = extract<39:32>(v2051)
  t186 = extract<31:24>(v2051)
  t187 = extract<23:16>(v2051)
  t188 = extract<15:8>(v2051)
  t189 = extract<63:56>(v2247)
  t190 = extract<55:48>(v2247)
  t191 = extract<47:40>(v2247)
  t192 = extract<39:32>(v2247)
  t193 = extract<31:24>(v2247)
  t194 = extract<23:16>(v2247)
  t195 = extract<15:8>(v2247)
  t196 = extract<63:56>(v2058)
  t197 = extract<55:48>(v2058)
  t198 = extract<47:40>(v2058)
  t199 = extract<39:32>(v2058)
  t200 = extract<31:24>(v2058)
  t201 = extract<23:16>(v2058)
  t202 = extract<15:8>(v2058)
  t203 = extract<63:56>(v2053)
  t204 = extract<55:48>(v2053)
  t205 = extract<47:40>(v2053)
  t206 = extract<39:32>(v2053)
  t207 = extract<31:24>(v2053)
  t208 = extract<23:16>(v2053)
  t209 = extract<15:8>(v2053)
  t210 = extract<63:56>(v2057)
  t211 = extract<55:48>(v2057)
  t212 = extract<47:40>(v2057)
  t213 = extract<39:32>(v2057)
  t214 = extract<31:24>(v2057)
  t215 = extract<23:16>(v2057)
  t216 = extract<15:8>(v2057)
  t217 = extract<63:56>(v2943)
  t218 = extract<55:48>(v2943)
  t219 = extract<47:40>(v2943)
  t220 = extract<39:32>(v2943)
  t221 = extract<31:24>(v2943)
  t222 = extract<23:16>(v2943)
  t223 = extract<15:8>(v2943)
  t224 = extract<63:56>(v3348)
  t225 = extract<55:48>(v3348)
  t226 = extract<47:40>(v3348)
  t227 = extract<39:32>(v3348)
  t228 = extract<31:24>(v3348)
  t229 = extract<23:16>(v3348)
  t230 = extract<15:8>(v3348)
  t231 = (v3443 - v3450)
  t232 = (extract<31:0>(v3462) & extract<31:0>(v3390))
  t233 = extract<63:56>(v3465)
  t234 = extract<55:48>(v3465)
  t235 = extract<47:40>(v3465)
  t236 = extract<39:32>(v3465)
  t237 = extract<31:24>(v3464)
  t238 = extract<23:16>(v3464)
  t239 = extract<15:8>(v3464)
  t240 = extract<63:56>(v4675)
  t241 = extract<55:48>(v4675)
  t242 = extract<47:40>(v4675)
  t243 = extract<39:32>(v4675)
  t244 = extract<31:24>(v4675)
  t245 = extract<23:16>(v4675)
  t246 = extract<15:8>(v4675)
  t247 = extract<63:56>(v4688)
  t248 = extract<55:48>(v4688)
  t249 = extract<47:40>(v4688)
  t250 = extract<39:32>(v4688)
  t251 = extract<31:24>(v4688)
  t252 = extract<23:16>(v4688)
  t253 = extract<15:8>(v4688)
  t254 = extract<63:56>(v4701)
  t255 = extract<55:48>(v4701)
  t256 = extract<47:40>(v4701)
  t257 = extract<39:32>(v4701)
  t258 = extract<31:24>(v4701)
  t259 = extract<23:16>(v4701)
  t260 = extract<15:8>(v4701)
  t261 = extract<63:56>(v4714)
  t262 = extract<55:48>(v4714)
  t263 = extract<47:40>(v4714)
  t264 = extract<39:32>(v4714)
  t265 = extract<31:24>(v4714)
  t266 = extract<23:16>(v4714)
  t267 = extract<15:8>(v4714)
  t268 = extract<63:56>(v4727)
  t269 = extract<55:48>(v4727)
  t270 = extract<47:40>(v4727)
  t271 = extract<39:32>(v4727)
  t272 = extract<31:24>(v4727)
  t273 = extract<23:16>(v4727)
  t274 = extract<15:8>(v4727)
  t275 = extract<63:56>(v4753)
  t276 = extract<55:48>(v4753)
  t277 = extract<47:40>(v4753)
  t278 = extract<39:32>(v4753)
  t279 = extract<31:24>(v4753)
  t280 = extract<23:16>(v4753)
  t281 = extract<15:8>(v4753)
  t282 = extract<63:56>(v4766)
  t283 = extract<55:48>(v4766)
  t284 = extract<47:40>(v4766)
  t285 = extract<39:32>(v4766)
  t286 = extract<31:24>(v4766)
  t287 = extract<23:16>(v4766)
  t288 = extract<15:8>(v4766)
  t289 = extract<63:56>(v4792)
  t290 = extract<55:48>(v4792)
  t291 = extract<47:40>(v4792)
  t292 = extract<39:32>(v4792)
  t293 = extract<31:24>(v4792)
  t294 = extract<23:16>(v4792)
  t295 = extract<15:8>(v4792)
  t296 = extract<63:56>(v4805)
  t297 = extract<55:48>(v4805)
  t298 = extract<47:40>(v4805)
  t299 = extract<39:32>(v4805)
  t300 = extract<31:24>(v4805)
  t301 = extract<23:16>(v4805)
  t302 = extract<15:8>(v4805)
  t303 = extract<63:56>(v5041)
  t304 = extract<55:48>(v5041)
  t305 = extract<47:40>(v5041)
  t306 = extract<39:32>(v5041)
  t307 = extract<31:24>(v5041)
  t308 = extract<23:16>(v5041)
  t309 = extract<15:8>(v5041)
  t310 = extract<63:56>(v5064)
  t311 = extract<55:48>(v5064)
  t312 = extract<47:40>(v5064)
  t313 = extract<39:32>(v5064)
  t314 = extract<31:24>(v5064)
  t315 = extract<23:16>(v5064)
  t316 = extract<15:8>(v5064)
  t317 = extract<63:56>(v5085)
  t318 = extract<55:48>(v5085)
  t319 = extract<47:40>(v5085)
  t320 = extract<39:32>(v5085)
  t321 = extract<31:24>(v5085)
  t322 = extract<23:16>(v5085)
  t323 = extract<15:8>(v5085)
  t324 = extract<63:56>(v5108)
  t325 = extract<55:48>(v5108)
  t326 = extract<47:40>(v5108)
  t327 = extract<39:32>(v5108)
  t328 = extract<31:24>(v5108)
  t329 = extract<23:16>(v5108)
  t330 = extract<15:8>(v5108)
  t331 = extract<63:56>(v5125)
  t332 = extract<55:48>(v5125)
  t333 = extract<47:40>(v5125)
  t334 = extract<39:32>(v5125)
  t335 = extract<31:24>(v5125)
  t336 = extract<23:16>(v5125)
  t337 = extract<15:8>(v5125)
  t338 = extract<63:56>(v5166)
  t339 = extract<55:48>(v5166)
  t340 = extract<47:40>(v5166)
  t341 = extract<39:32>(v5166)
  t342 = extract<31:24>(v5166)
  t343 = extract<23:16>(v5166)
  t344 = extract<15:8>(v5166)
  t345 = extract<63:56>(v5207)
  t346 = extract<55:48>(v5207)
  t347 = extract<47:40>(v5207)
  t348 = extract<39:32>(v5207)
  t349 = extract<31:24>(v5207)
  t350 = extract<23:16>(v5207)
  t351 = extract<15:8>(v5207)
  t352 = extract<63:56>(v5230)
  t353 = extract<55:48>(v5230)
  t354 = extract<47:40>(v5230)
  t355 = extract<39:32>(v5230)
  t356 = extract<31:24>(v5230)
  t357 = extract<23:16>(v5230)
  t358 = extract<15:8>(v5230)
  t359 = extract<63:56>(v5305)
  t360 = extract<55:48>(v5305)
  t361 = extract<47:40>(v5305)
  t362 = extract<39:32>(v5305)
  t363 = extract<31:24>(v5305)
  t364 = extract<23:16>(v5305)
  t365 = extract<15:8>(v5305)
  t366 = extract<63:56>(v5409)
  t367 = extract<55:48>(v5409)
  t368 = extract<47:40>(v5409)
  t369 = extract<39:32>(v5409)
  t370 = extract<31:24>(v5409)
  t371 = extract<23:16>(v5409)
  t372 = extract<15:8>(v5409)
  t373 = extract<63:56>(v5424)
  t374 = extract<55:48>(v5424)
  t375 = extract<47:40>(v5424)
  t376 = extract<39:32>(v5424)
  t377 = extract<31:24>(v5424)
  t378 = extract<23:16>(v5424)
  t379 = extract<15:8>(v5424)
  t380 = extract<63:56>(v5675)
  t381 = extract<55:48>(v5675)
  t382 = extract<47:40>(v5675)
  t383 = extract<39:32>(v5675)
  t384 = extract<31:24>(v5675)
  t385 = extract<23:16>(v5675)
  t386 = extract<15:8>(v5675)
  t387 = extract<63:56>(v5665)
  t388 = extract<55:48>(v5665)
  t389 = extract<47:40>(v5665)
  t390 = extract<39:32>(v5665)
  t391 = extract<31:24>(v5665)
  t392 = extract<23:16>(v5665)
  t393 = extract<15:8>(v5665)
  t394 = extract<63:56>(v5923)
  t395 = extract<55:48>(v5923)
  t396 = extract<47:40>(v5923)
  t397 = extract<39:32>(v5923)
  t398 = extract<31:24>(v5923)
  t399 = extract<23:16>(v5923)
  t400 = extract<15:8>(v5923)
  t401 = extract<63:56>(v6174)
  t402 = extract<55:48>(v6174)
  t403 = extract<47:40>(v6174)
  t404 = extract<39:32>(v6174)
  t405 = extract<31:24>(v6174)
  t406 = extract<23:16>(v6174)
  t407 = extract<15:8>(v6174)
  t408 = extract<63:56>(v6331)
  t409 = extract<55:48>(v6331)
  t410 = extract<47:40>(v6331)
  t411 = extract<39:32>(v6331)
  t412 = extract<31:24>(v6331)
  t413 = extract<23:16>(v6331)
  t414 = extract<15:8>(v6331)
  t415 = extract<63:56>(v6741)
  t416 = extract<55:48>(v6741)
  t417 = extract<47:40>(v6741)
  t418 = extract<39:32>(v6741)
  t419 = extract<31:24>(v6741)
  t420 = extract<23:16>(v6741)
  t421 = extract<15:8>(v6741)
  t422 = extract<63:56>(v6802)
  t423 = extract<55:48>(v6802)
  t424 = extract<47:40>(v6802)
  t425 = extract<39:32>(v6802)
  t426 = extract<31:24>(v6802)
  t427 = extract<23:16>(v6802)
  t428 = extract<15:8>(v6802)
  t429 = extract<63:56>(v6949)
  t430 = extract<55:48>(v6949)
  t431 = extract<47:40>(v6949)
  t432 = extract<39:32>(v6949)
  t433 = extract<31:24>(v6949)
  t434 = extract<23:16>(v6949)
  t435 = extract<15:8>(v6949)
  t436 = extract<63:56>(v7000)
  t437 = extract<55:48>(v7000)
  t438 = extract<47:40>(v7000)
  t439 = extract<39:32>(v7000)
  t440 = extract<31:24>(v7000)
  t441 = extract<23:16>(v7000)
  t442 = extract<15:8>(v7000)
  t443 = extract<63:56>(v7165)
  t444 = extract<55:48>(v7165)
  t445 = extract<47:40>(v7165)
  t446 = extract<39:32>(v7165)
  t447 = extract<31:24>(v7165)
  t448 = extract<23:16>(v7165)
  t449 = extract<15:8>(v7165)
  t450 = extract<63:56>(v7123)
  t451 = extract<55:48>(v7123)
  t452 = extract<47:40>(v7123)
  t453 = extract<39:32>(v7123)
  t454 = extract<31:24>(v7123)
  t455 = extract<23:16>(v7123)
  t456 = extract<15:8>(v7123)
  t457 = extract<63:56>(v7157)
  t458 = extract<55:48>(v7157)
  t459 = extract<47:40>(v7157)
  t460 = extract<39:32>(v7157)
  t461 = extract<31:24>(v7157)
  t462 = extract<23:16>(v7157)
  t463 = extract<15:8>(v7157)
  t464 = (v7151 & v7300)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b57a29: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180cb74af: mov rbp, rsp
    rbp = v2770;

    // 0x180cb74b9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180cb74e0: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180cb7526: add r10, rax
    r10 = v2796;

    // 0x180cb7555: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x180cb7571: sub rcx, rax
    rcx = v2965;

    // 0x180cb758f: add r10, rax
    r10 = v3006;

    // 0x180cb7592: add r10, rdi
    r10 = v3014;

    // 0x180cb75c4: add rdi, rax
    rdi = v3050;

    // 0x180cb75d5: mov rdi, rbx
    rdi = v2943;

    // 0x180cb75d8: xor rdi, rax
    rdi = t1;

    // 0x180cb75db: imul rdi, rax
    rdi = t2;

    // 0x180cb75df: mov rcx, rdi
    rcx = v3112;

    // 0x180cb75e2: shr rcx, 0x3c
    rcx = t3;

    // 0x180cb75e6: mov r8, rdi
    r8 = v3112;

    // 0x180cb75e9: shr r8, 0x20
    r8 = t4;

    // 0x180cb75ed: shr r8, cl
    r8 = t5;

    // 0x180cb75fa: mov r10, rbx
    r10 = v2943;

    // 0x180cb75fd: xor r10, r9
    r10 = t6;

    // 0x180cb7600: imul r10, r9
    r10 = t7;

    // 0x180cb7604: mov rcx, r10
    rcx = v3152;

    // 0x180cb7607: shr rcx, 0x3c
    rcx = t8;

    // 0x180cb760b: mov r11, r10
    r11 = v3152;

    // 0x180cb760e: shr r11, 0x20
    r11 = t9;

    // 0x180cb7612: shr r11, cl
    r11 = t10;

    // 0x180cb7615: xor r8, rdi
    r8 = t11;

    // 0x180cb7618: imul r8, rax
    r8 = t12;

    // 0x180cb761c: xor r11, r10
    r11 = t13;

    // 0x180cb761f: imul r11, r9
    r11 = t14;

    // 0x180cb762d: mov r9, rbx
    r9 = v2943;

    // 0x180cb7630: xor r9, rdi
    r9 = t15;

    // 0x180cb7633: imul r9, rdi
    r9 = t16;

    // 0x180cb7637: mov rcx, r9
    rcx = v3214;

    // 0x180cb763a: shr rcx, 0x3c
    rcx = t17;

    // 0x180cb763e: mov rax, r9
    rax = v3214;

    // 0x180cb7641: shr rax, 0x20
    rax = t18;

    // 0x180cb7645: shr rax, cl
    rax = t19;

    // 0x180cb7648: xor rax, r9
    rax = t20;

    // 0x180cb764b: imul rax, rdi
    rax = t21;

    // 0x180cb764f: xor rax, r8
    rax = t22;

    // 0x180cb765c: mov r9, rbx
    r9 = v2943;

    // 0x180cb7663: xor r9, rdi
    r9 = t23;

    // 0x180cb7666: imul r9, rdi
    r9 = t24;

    // 0x180cb766a: mov rcx, r9
    rcx = v3283;

    // 0x180cb766d: shr rcx, 0x3c
    rcx = t25;

    // 0x180cb7671: mov r10, r9
    r10 = v3283;

    // 0x180cb7674: shr r10, 0x20
    r10 = t26;

    // 0x180cb7678: shr r10, cl
    r10 = t27;

    // 0x180cb7685: xor rcx, rax
    rcx = t28;

    // 0x180cb7688: xor r10, r9
    r10 = t29;

    // 0x180cb768b: imul r10, rdi
    r10 = t30;

    // 0x180cb768f: xor r10, r8
    r10 = t31;

    // 0x180cb769c: xor r9, r10
    r9 = t32;

    // 0x180cb769f: xor r11, r8
    r11 = t33;

    // 0x180cb76b3: add rax, r11
    rax = t34;

    // 0x180cb76b8: or r9, rcx
    r9 = t35;

    // 0x180cb76bb: sete dil
    rdi = t36;

    // 0x180cb76c9: mov r10, rbx
    r10 = v2943;

    // 0x180cb76cc: xor r10, r9
    r10 = t37;

    // 0x180cb76cf: imul r10, r9
    r10 = t38;

    // 0x180cb76d3: mov rcx, r10
    rcx = v3403;

    // 0x180cb76d6: shr rcx, 0x3c
    rcx = t39;

    // 0x180cb76da: mov r11, r10
    r11 = v3403;

    // 0x180cb76dd: shr r11, 0x20
    r11 = t40;

    // 0x180cb76e1: shr r11, cl
    r11 = t41;

    // 0x180cb76e4: xor r11, r10
    r11 = t42;

    // 0x180cb76e7: imul r11, r9
    r11 = t43;

    // 0x180cb76eb: xor r11, r8
    r11 = t44;

    // 0x180cb7700: sete cl
    rcx = t45;

    // 0x180cb7703: and ecx, edi
    rcx = t46;

    // 0x180cb7705: mov r8, rcx
    r8 = v3465;

    // 0x180cb770c: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180cb771e: mov r10, r15
    r10 = v3485;

    // 0x180cb7721: xor r10, rdi
    r10 = v3487;

    // 0x180cb7728: mov rcx, r10
    rcx = v3498;

    // 0x180cb772f: mov r9, r10
    r9 = v3498;

    // 0x180cb7746: mov rbx, r15
    rbx = v3485;

    // 0x180cb7749: xor rbx, r11
    rbx = v3534;

    // 0x180cb7750: mov rcx, rbx
    rcx = v3545;

    // 0x180cb7757: mov r10, rbx
    r10 = v3545;

    // 0x180cb7779: mov r11, r15
    r11 = v3485;

    // 0x180cb777c: xor r11, rdi
    r11 = v3596;

    // 0x180cb7783: mov rcx, r11
    rcx = v3607;

    // 0x180cb778a: mov rbx, r11
    rbx = v3607;

    // 0x180cb77b8: imul rax, r8
    rax = t47;

    // 0x180cb77d3: sub rdi, rax
    rdi = t48;

    // 0x180cb77ea: mov r11, r15
    r11 = v3485;

    // 0x180cb77ed: xor r11, r10
    r11 = v3719;

    // 0x180cb77f4: mov rcx, r11
    rcx = v3730;

    // 0x180cb77fb: mov r14, r11
    r14 = v3730;

    // 0x180cb7825: mov r14, r10
    r14 = v3801;

    // 0x180cb7835: mov r11, r15
    r11 = v3485;

    // 0x180cb7838: xor r11, r10
    r11 = v3807;

    // 0x180cb783f: mov rcx, r11
    rcx = v3818;

    // 0x180cb7846: mov rbx, r11
    rbx = v3818;

    // 0x180cb786b: add rdi, rax
    rdi = v3672;

    // 0x180cb786e: mov rax, rbx
    rax = v3876;

    // 0x180cb7871: sub rax, rdi
    rax = t49;

    // 0x180cb787e: add r12, rax
    r12 = t50;

    // 0x180cb7885: add r12, rdi
    r12 = v3894;

    // 0x180cb7892: mov rdi, r15
    rdi = v3485;

    // 0x180cb7895: xor rdi, rax
    rdi = v3934;

    // 0x180cb789c: mov rcx, rdi
    rcx = v3945;

    // 0x180cb78a3: mov rdx, rdi
    rdx = v3945;

    // 0x180cb78ba: mov r11, r15
    r11 = v3485;

    // 0x180cb78bd: xor r11, r10
    r11 = v3981;

    // 0x180cb78c4: mov rcx, r11
    rcx = v3992;

    // 0x180cb78cb: mov rdi, r11
    rdi = v3992;

    // 0x180cb78ed: mov r10, r15
    r10 = v3485;

    // 0x180cb78f0: xor r10, rax
    r10 = v4043;

    // 0x180cb78f7: mov rcx, r10
    rcx = v4054;

    // 0x180cb78fe: mov r11, r10
    r11 = v4054;

    // 0x180cb7940: sub r8, r12
    r8 = t51;

    // 0x180cb7964: mov rdi, r15
    rdi = v3485;

    // 0x180cb7967: xor rdi, rsi
    rdi = v4182;

    // 0x180cb796e: mov rcx, rdi
    rcx = v4193;

    // 0x180cb7975: mov r11, rdi
    r11 = v4193;

    // 0x180cb79a7: mov rdi, r15
    rdi = v3485;

    // 0x180cb79aa: xor rdi, rsi
    rdi = v4259;

    // 0x180cb79b1: mov rcx, rdi
    rcx = v4270;

    // 0x180cb79b8: mov r11, rdi
    r11 = v4270;

    // 0x180cb79d6: sub r11, r12
    r11 = t52;

    // 0x180cb79d9: sub r11, r8
    r11 = v4337;

    // 0x180cb79ea: add r9, r11
    r9 = t53;

    // 0x180cb79f7: mov rdi, r15
    rdi = v3485;

    // 0x180cb79fa: xor rdi, rax
    rdi = v4374;

    // 0x180cb7a01: mov rcx, rdi
    rcx = v4385;

    // 0x180cb7a08: mov rsi, rdi
    rsi = v4385;

    // 0x180cb7a1c: mov rbx, r15
    rbx = v3485;

    // 0x180cb7a1f: xor rbx, r11
    rbx = v4414;

    // 0x180cb7a26: mov rcx, rbx
    rcx = v4425;

    // 0x180cb7a2d: mov r14, rbx
    r14 = v4425;

    // 0x180cb7a5f: mov rdi, r15
    rdi = v3485;

    // 0x180cb7a62: xor rdi, rax
    rdi = v4492;

    // 0x180cb7a69: mov rcx, rdi
    rcx = v4503;

    // 0x180cb7a70: mov rbx, rdi
    rbx = v4503;

    // 0x180cb7a95: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2930;

    // 0x180cb7aa2: add rdi, r12
    rdi = v3926;

    // 0x180cb7aaf: sub rax, rdi
    rax = t54;

    // 0x180cb7ace: mov r8, r15
    r8 = v3485;

    // 0x180cb7ad1: xor r8, r11
    r8 = v4620;

    // 0x180cb7ad8: mov rcx, r8
    rcx = v4631;

    // 0x180cb7adf: mov r13, r8
    r13 = v4631;

    // 0x180cb7ae9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x180cb7aed: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x180cb7af7: mov r14, qword ptr [rcx + 8]
    r14 = v2059;

    // 0x180cb7aff: mov r14, qword ptr [rcx + 0x38]
    r14 = v2050;

    // 0x180cb7b07: mov r14, qword ptr [rcx + 0x78]
    r14 = v2048;

    // 0x180cb7b0f: mov r14, qword ptr [rcx + 0x80]
    r14 = v2049;

    // 0x180cb7b1a: mov r14, qword ptr [rcx + 0xa0]
    r14 = v2055;

    // 0x180cb7b28: mov r14, qword ptr [rcx + 0xc0]
    r14 = v2398;

    // 0x180cb7b36: mov r14, qword ptr [rcx + 0xc8]
    r14 = v2051;

    // 0x180cb7b41: mov r14, qword ptr [rcx + 0xf0]
    r14 = v2247;

    // 0x180cb7b5d: mov r14, qword ptr [rcx + 0x120]
    r14 = v2058;

    // 0x180cb7b6b: mov rcx, qword ptr [rcx + 0x138]
    rcx = v2053;

    // 0x180cb7b80: mov r14, qword ptr [rbp - 0x10]
    r14 = v3022;

    // 0x180cb7bab: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3082;

    // 0x180cb7bc3: mov rbx, r8
    rbx = v4880;

    // 0x180cb7bd4: xor r15, r8
    r15 = v4900;

    // 0x180cb7bdb: mov rcx, r15
    rcx = v4909;

    // 0x180cb7be2: mov r11, r15
    r11 = v4909;

    // 0x180cb7bfd: mov rcx, r11
    rcx = v4949;

    // 0x180cb7c00: sub rcx, r12
    rcx = t55;

    // 0x180cb7c03: sub rcx, qword ptr [rbp - 0x60]
    rcx = v4969;

    // 0x180cb7c07: sub rcx, r9
    rcx = v4977;

    // 0x180cb7c0a: sub rcx, rax
    rcx = v4985;

    // 0x180cb7c17: add rdx, rcx
    rdx = t56;

    // 0x180cb7c1a: add rdi, r10
    rdi = t57;

    // 0x180cb7c1d: add rdi, rax
    rdi = v5011;

    // 0x180cb7c2a: add rax, rdi
    rax = t58;

    // 0x180cb7c31: add rax, rdx
    rax = v5029;

    // 0x180cb7c38: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2943;

    // 0x180cb7c3c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4688;

    // 0x180cb7c40: sub rdx, rcx
    rdx = t59;

    // 0x180cb7c47: mov rax, qword ptr [rbp - 0x28]
    rax = v4714;

    // 0x180cb7c4b: sub rax, r14
    rax = v5083;

    // 0x180cb7c4e: mov rbx, r14
    rbx = v4872;

    // 0x180cb7c55: mov r10, qword ptr [rbp - 0x58]
    r10 = v3465;

    // 0x180cb7c59: imul rax, r10
    rax = t60;

    // 0x180cb7c6b: imul rax, r10
    rax = t61;

    // 0x180cb7c80: imul r13, r10
    r13 = t62;

    // 0x180cb7c84: mov r14, r10
    r14 = v5106;

    // 0x180cb7c87: mov r12, r10
    r12 = v5106;

    // 0x180cb7c8a: imul r10, rdx
    r10 = t63;

    // 0x180cb7c8e: add rcx, r10
    rcx = t64;

    // 0x180cb7c91: mov r15, qword ptr [rbp - 0x30]
    r15 = v4753;

    // 0x180cb7c95: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4779;

    // 0x180cb7c9c: sub r15, r9
    r15 = t65;

    // 0x180cb7ca3: mov r8, qword ptr [rbp - 0x48]
    r8 = v4675;

    // 0x180cb7ca7: sub r8, r9
    r8 = t66;

    // 0x180cb7caa: sub r9, rcx
    r9 = t67;

    // 0x180cb7cad: mov rax, qword ptr [rbp - 0x40]
    rax = v4701;

    // 0x180cb7cb1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4805;

    // 0x180cb7cb5: sub rax, rdx
    rax = t68;

    // 0x180cb7cbc: imul r14, rax
    r14 = t69;

    // 0x180cb7cc0: add rdx, r14
    rdx = t70;

    // 0x180cb7cd1: mov rsi, qword ptr [rbp - 8]
    rsi = v2792;

    // 0x180cb7cd8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4740;

    // 0x180cb7ce9: sub r11, rdx
    r11 = t71;

    // 0x180cb7cf6: add r11, rax
    r11 = t72;

    // 0x180cb7cf9: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3678;

    // 0x180cb7d04: add rbx, qword ptr [rbp - 0x60]
    rbx = v5108;

    // 0x180cb7d23: mov rsi, rax
    rsi = v5333;

    // 0x180cb7d26: sub rsi, rbx
    rsi = t73;

    // 0x180cb7d33: add rsi, rax
    rsi = t74;

    // 0x180cb7d41: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3847;

    // 0x180cb7d48: mov rax, rbx
    rax = v5387;

    // 0x180cb7d4b: or rax, rdx
    rax = v5299;

    // 0x180cb7d52: imul r12, r15
    r12 = t75;

    // 0x180cb7d5d: sub r8, r12
    r8 = t76;

    // 0x180cb7d79: add rax, r13
    rax = t77;

    // 0x180cb7d88: add r10, rdx
    r10 = v5150;

    // 0x180cb7d8b: mov r15, qword ptr [rbp - 0x18]
    r15 = v5064;

    // 0x180cb7d8f: sub r15, r10
    r15 = t78;

    // 0x180cb7d92: mov r10, rbx
    r10 = v5387;

    // 0x180cb7d95: mov rax, rbx
    rax = v5387;

    // 0x180cb7d9c: sub r9, rdx
    r9 = v5195;

    // 0x180cb7d9f: sub r9, r10
    r9 = v5513;

    // 0x180cb7daa: sub r15, r10
    r15 = v5497;

    // 0x180cb7dad: sub r15, r9
    r15 = v5533;

    // 0x180cb7db0: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4792;

    // 0x180cb7db7: sub r12, rcx
    r12 = t79;

    // 0x180cb7dba: add rcx, rdx
    rcx = v5154;

    // 0x180cb7dbd: sub r12, rdx
    r12 = v5551;

    // 0x180cb7dc0: sub r12, r9
    r12 = v5567;

    // 0x180cb7dc3: sub r12, r10
    r12 = v5575;

    // 0x180cb7dc6: add rcx, r10
    rcx = v5559;

    // 0x180cb7dc9: add rcx, r9
    rcx = v5591;

    // 0x180cb7dcc: mov r9, r15
    r9 = v5541;

    // 0x180cb7dcf: mov rdx, r15
    rdx = v5541;

    // 0x180cb7dd2: mov r15, qword ptr [rbp - 0x80]
    r15 = v4301;

    // 0x180cb7dda: sub r12, rdx
    r12 = v5583;

    // 0x180cb7ddd: sub r9, rdx
    r9 = v5607;

    // 0x180cb7de0: add rcx, rdx
    rcx = v5599;

    // 0x180cb7de8: sub r9, r12
    r9 = v5625;

    // 0x180cb7deb: add rcx, r12
    rcx = v5633;

    // 0x180cb7df3: add rcx, r9
    rcx = v5653;

    // 0x180cb7df6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x180cb7dfa: mov r8, qword ptr [rbp - 0x68]
    r8 = v5041;

    // 0x180cb7e05: add r14, r11
    r14 = v5226;

    // 0x180cb7e08: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5207;

    // 0x180cb7e0c: sub rsi, r14
    rsi = t80;

    // 0x180cb7e0f: mov rdx, rax
    rdx = v5507;

    // 0x180cb7e20: mov rax, qword ptr [rbp - 8]
    rax = v2792;

    // 0x180cb7e27: mov rcx, rdi
    rcx = v5260;

    // 0x180cb7e2d: mov r8, r12
    r8 = v5736;

    // 0x180cb7e30: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5230;

    // 0x180cb7e34: sub r8, rdi
    r8 = t81;

    // 0x180cb7e37: sub r8, r11
    r8 = v5748;

    // 0x180cb7e3a: sub r8, rdx
    r8 = v5756;

    // 0x180cb7e47: add r8, r9
    r8 = t82;

    // 0x180cb7e4a: mov r10, qword ptr [rbp - 0x88]
    r10 = v4149;

    // 0x180cb7e55: lea r9, [rdi + r11]
    r9 = v5746;

    // 0x180cb7e5d: add r9, rbx
    r9 = v5788;

    // 0x180cb7e60: sub rsi, rbx
    rsi = v5709;

    // 0x180cb7e73: mov rbx, r14
    rbx = v5817;

    // 0x180cb7e76: sub rbx, rdi
    rbx = t83;

    // 0x180cb7e79: sub rbx, r11
    rbx = v5827;

    // 0x180cb7e7c: sub rbx, rdx
    rbx = v5835;

    // 0x180cb7e7f: sub rbx, r8
    rbx = v5843;

    // 0x180cb7e82: mov rax, rsi
    rax = v5800;

    // 0x180cb7e89: add r9, rax
    r9 = v5792;

    // 0x180cb7e8c: sub rbx, rax
    rbx = v5851;

    // 0x180cb7e8f: sub rsi, rax
    rsi = v5800;

    // 0x180cb7e9c: add rbx, rax
    rbx = t84;

    // 0x180cb7ea4: add r9, rbx
    r9 = v5865;

    // 0x180cb7ea7: sub rsi, rbx
    rsi = v5881;

    // 0x180cb7eaf: add rsi, r9
    rsi = v5903;

    // 0x180cb7eb2: mov r11, qword ptr [rbp - 0x70]
    r11 = v2673;

    // 0x180cb7eba: mov rax, qword ptr [rbp - 0x60]
    rax = v5108;

    // 0x180cb7ebe: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5372;

    // 0x180cb7ec5: add rax, rcx
    rax = v5944;

    // 0x180cb7ec8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5085;

    // 0x180cb7ecc: sub rdi, rax
    rdi = t85;

    // 0x180cb7ecf: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3847;

    // 0x180cb7ee4: mov rsi, qword ptr [rbp - 8]
    rsi = v2792;

    // 0x180cb7eeb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4740;

    // 0x180cb7ef5: mov rbx, r9
    rbx = v5985;

    // 0x180cb7ef8: mov rax, qword ptr [rbp - 0xc8]
    rax = v5305;

    // 0x180cb7eff: sub rbx, rax
    rbx = t86;

    // 0x180cb7f02: sub rbx, rcx
    rbx = v5997;

    // 0x180cb7f05: sub rbx, rdx
    rbx = v6005;

    // 0x180cb7f12: add rbx, r15
    rbx = t87;

    // 0x180cb7f19: lea r15, [rax + rcx]
    r15 = v5995;

    // 0x180cb7f1d: mov r10, rax
    r10 = v5995;

    // 0x180cb7f24: add r15, rax
    r15 = v6035;

    // 0x180cb7f27: sub rdi, rax
    rdi = v5958;

    // 0x180cb7f3a: mov rax, rcx
    rax = v6066;

    // 0x180cb7f3d: sub rax, r10
    rax = t88;

    // 0x180cb7f40: sub rax, qword ptr [rbp - 0x98]
    rax = v6076;

    // 0x180cb7f47: sub rax, rdx
    rax = v6084;

    // 0x180cb7f4a: sub rax, rbx
    rax = v6092;

    // 0x180cb7f4d: mov rdx, rdi
    rdx = v6049;

    // 0x180cb7f50: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4301;

    // 0x180cb7f58: add r15, rdx
    r15 = v6041;

    // 0x180cb7f5b: sub rax, rdx
    rax = v6100;

    // 0x180cb7f5e: sub rdi, rdx
    rdi = v6049;

    // 0x180cb7f6b: add rax, rdx
    rax = t89;

    // 0x180cb7f73: add r15, rax
    r15 = v6116;

    // 0x180cb7f76: sub rdi, rax
    rdi = v6132;

    // 0x180cb7f7e: add rdi, r15
    rdi = v6154;

    // 0x180cb7f88: mov rax, qword ptr [rbp - 0xb8]
    rax = v4727;

    // 0x180cb7f8f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5333;

    // 0x180cb7f93: sub rsi, rax
    rsi = t90;

    // 0x180cb7fa0: add rsi, rdx
    rsi = t91;

    // 0x180cb7fac: sub r9, rax
    r9 = t92;

    // 0x180cb7faf: sub r9, rsi
    r9 = v6230;

    // 0x180cb7fbc: add r9, rax
    r9 = t93;

    // 0x180cb7fbf: mov rax, qword ptr [rbp - 0xa8]
    rax = v4779;

    // 0x180cb7fc6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5409;

    // 0x180cb7fcd: lea rdi, [rdx + rax]
    rdi = t94;

    // 0x180cb7fd1: mov r8, qword ptr [rbp - 0x30]
    r8 = v5166;

    // 0x180cb7fd5: sub r8, rdx
    r8 = t95;

    // 0x180cb7fd8: mov rax, qword ptr [rbp - 0xc0]
    rax = v3348;

    // 0x180cb7fdf: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3876;

    // 0x180cb7fe6: sub rsi, rax
    rsi = t96;

    // 0x180cb7ff3: add r10, rsi
    r10 = t97;

    // 0x180cb7ff6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3847;

    // 0x180cb8005: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4949;

    // 0x180cb800c: sub rdx, rax
    rdx = t98;

    // 0x180cb800f: sub rdx, r10
    rdx = v6313;

    // 0x180cb801c: add rax, rdx
    rax = t99;

    // 0x180cb8023: sub r13, qword ptr [rbp - 0x58]
    r13 = v5142;

    // 0x180cb8031: add rax, r13
    rax = t100;

    // 0x180cb803c: mov r10, rsi
    r10 = v6294;

    // 0x180cb803f: sub r13, rax
    r13 = v6350;

    // 0x180cb804c: add rax, r13
    rax = t101;

    // 0x180cb804f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4149;

    // 0x180cb805e: sub r13, rax
    r13 = v6385;

    // 0x180cb806b: add rax, r13
    rax = t102;

    // 0x180cb8076: sub r13, rax
    r13 = v6420;

    // 0x180cb8083: add rax, r13
    rax = t103;

    // 0x180cb8086: mov r15, qword ptr [rbp - 0x78]
    r15 = v4594;

    // 0x180cb8092: sub r13, rax
    r13 = v6453;

    // 0x180cb809f: add r11, r13
    r11 = t104;

    // 0x180cb80a2: mov rax, r8
    rax = v6264;

    // 0x180cb80a5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5443;

    // 0x180cb80ac: sub rax, r8
    rax = v6506;

    // 0x180cb80b3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5424;

    // 0x180cb80b7: sub rsi, r8
    rsi = v6522;

    // 0x180cb80ba: sub rsi, r10
    rsi = v6524;

    // 0x180cb80bd: mov r8, rsi
    r8 = v6532;

    // 0x180cb80c4: mov r13, rdx
    r13 = v6403;

    // 0x180cb80c7: sub rax, r10
    rax = v6510;

    // 0x180cb80ca: sub rax, r8
    rax = v6548;

    // 0x180cb80cd: mov rdx, rax
    rdx = v6556;

    // 0x180cb80d4: sub rsi, r8
    rsi = v6532;

    // 0x180cb80d7: sub rsi, rdx
    rsi = v6570;

    // 0x180cb80e2: mov rbx, r15
    rbx = v6471;

    // 0x180cb80e5: sub rax, rdx
    rax = v6556;

    // 0x180cb80e8: sub rax, rsi
    rax = v6603;

    // 0x180cb80eb: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4880;

    // 0x180cb80f3: mov r15, qword ptr [rbp - 8]
    r15 = v6331;

    // 0x180cb8103: mov r15, r11
    r15 = v6642;

    // 0x180cb8106: or rsi, rbx
    rsi = v6601;

    // 0x180cb810d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4727;

    // 0x180cb8114: sub rcx, rbx
    rcx = t105;

    // 0x180cb8117: mov r11, qword ptr [rbp - 0x20]
    r11 = v6215;

    // 0x180cb811b: sub rcx, r11
    rcx = v6661;

    // 0x180cb811e: add r11, r9
    r11 = v6655;

    // 0x180cb8121: sub rcx, r9
    rcx = v6671;

    // 0x180cb8124: lea r9, [r11 + rbx]
    r9 = v6659;

    // 0x180cb812b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4301;

    // 0x180cb8133: add r9, r11
    r9 = v6695;

    // 0x180cb8136: sub rcx, r11
    rcx = v6687;

    // 0x180cb8143: add rcx, r11
    rcx = t106;

    // 0x180cb814a: add rcx, r9
    rcx = v6711;

    // 0x180cb814d: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x180cb8158: add rdi, qword ptr [rbp - 0xa0]
    rdi = v6260;

    // 0x180cb815f: add rdi, r10
    rdi = v6762;

    // 0x180cb8162: add rdi, r8
    rdi = v6770;

    // 0x180cb8165: add rdi, rdx
    rdi = v6778;

    // 0x180cb8168: add rdi, qword ptr [rbp - 0x48]
    rdi = v6786;

    // 0x180cb816c: add rax, rdi
    rax = v6794;

    // 0x180cb8176: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4766;

    // 0x180cb817d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5262;

    // 0x180cb8184: sub rcx, rdx
    rcx = t107;

    // 0x180cb8191: add rcx, rax
    rcx = t108;

    // 0x180cb8199: sub r12, rdx
    r12 = t109;

    // 0x180cb819c: sub r12, rcx
    r12 = v6847;

    // 0x180cb81a9: add r12, rax
    r12 = t110;

    // 0x180cb81b4: mov rdi, rcx
    rdi = v6843;

    // 0x180cb81b7: lea rcx, [rax + rdx]
    rcx = v6821;

    // 0x180cb81c2: sub r14, rdx
    r14 = t111;

    // 0x180cb81c5: sub r14, rdi
    r14 = v6895;

    // 0x180cb81c8: sub r14, r12
    r14 = v6903;

    // 0x180cb81cb: add rcx, rax
    rcx = v6881;

    // 0x180cb81ce: sub r14, rax
    r14 = v6911;

    // 0x180cb81db: add r14, rax
    r14 = t112;

    // 0x180cb81e2: add r14, rcx
    r14 = v6919;

    // 0x180cb81e5: mov r12, r9
    r12 = v6749;

    // 0x180cb81ef: mov rax, qword ptr [rbp - 0xc0]
    rax = v3348;

    // 0x180cb81f6: add rax, qword ptr [rbp - 0xf8]
    rax = t113;

    // 0x180cb81fd: add rax, qword ptr [rbp - 0x40]
    rax = v6972;

    // 0x180cb8201: mov rcx, rax
    rcx = v6980;

    // 0x180cb820e: add rax, rcx
    rax = t114;

    // 0x180cb8211: add rax, qword ptr [rbp - 8]
    rax = v6992;

    // 0x180cb821c: mov rax, qword ptr [rbp - 0xe0]
    rax = v5125;

    // 0x180cb8223: add rax, qword ptr [rbp - 0x118]
    rax = t115;

    // 0x180cb822a: add rax, qword ptr [rbp - 0x58]
    rax = v7021;

    // 0x180cb822e: add rax, qword ptr [rbp - 0x38]
    rax = v7029;

    // 0x180cb8232: add rax, qword ptr [rbp - 0x30]
    rax = v7037;

    // 0x180cb8236: add rax, qword ptr [rbp - 0x28]
    rax = v7045;

    // 0x180cb823a: add rax, qword ptr [rbp - 0x18]
    rax = v7053;

    // 0x180cb823e: add rax, r15
    rax = v7061;

    // 0x180cb8241: mov rcx, rax
    rcx = v7069;

    // 0x180cb824e: add rax, rcx
    rax = t116;

    // 0x180cb8251: add rax, qword ptr [rbp - 0x68]
    rax = t117;

    // 0x180cb825c: pop rbp
    rbp = v2057;

    // 0x1803e9407: mov rsp, r12
    rsp = v6957;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5665;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5923;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6174;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6741;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6802;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6949;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7139;

    // 0x18014a178: mov rax, rcx
    rax = v7137;

    // 0x18014a185: mov rsi, rcx
    rsi = v7137;

    // 0x18014a188: imul rsi, r11
    rsi = t118;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7245;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t119;

    // 0x18014a193: mov rcx, rsi
    rcx = v7245;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t120;

    // 0x18014a19a: shr rdx, cl
    rdx = t121;

    // 0x18014a19d: xor rdx, rsi
    rdx = t122;

    // 0x18014a1a0: imul rdx, r11
    rdx = t123;

    // 0x18014a1a4: xor rdx, rax
    rdx = t124;

    // 0x18014a1b1: imul rax, rdx
    rax = t125;

    // 0x18014a1bf: xor rcx, rax
    rcx = t126;

    // 0x18014a1d1: imul rdx, rax
    rdx = t127;

    // 0x18014a1df: xor rsi, rdx
    rsi = t128;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7300;

    // 0x18014a1ea: mov rax, r11
    rax = v7330;

    // 0x18014a1ed: mul r10
    rax = t129;
    rdx = t130;

    // 0x18014a1f0: div r8
    rax = t131;
    rdx = t132;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t133;
    *(uint8_t*)0x7fff001fee4e = t134;
    *(uint8_t*)0x7fff001fee4d = t135;
    *(uint8_t*)0x7fff001fee4c = t136;
    *(uint8_t*)0x7fff001fee4b = t137;
    *(uint8_t*)0x7fff001fee4a = t138;
    *(uint8_t*)0x7fff001fee49 = t139;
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
    *(uint8_t*)0x7fff001fee7f = t140;
    *(uint8_t*)0x7fff001fee7e = t141;
    *(uint8_t*)0x7fff001fee7d = t142;
    *(uint8_t*)0x7fff001fee7c = t143;
    *(uint8_t*)0x7fff001fee7b = t144;
    *(uint8_t*)0x7fff001fee7a = t145;
    *(uint8_t*)0x7fff001fee79 = t146;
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
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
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
    *(uint8_t*)0x7fff001feebf = t154;
    *(uint8_t*)0x7fff001feebe = t155;
    *(uint8_t*)0x7fff001feebd = t156;
    *(uint8_t*)0x7fff001feebc = t157;
    *(uint8_t*)0x7fff001feebb = t158;
    *(uint8_t*)0x7fff001feeba = t159;
    *(uint8_t*)0x7fff001feeb9 = t160;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t161;
    *(uint8_t*)0x7fff001feec6 = t162;
    *(uint8_t*)0x7fff001feec5 = t163;
    *(uint8_t*)0x7fff001feec4 = t164;
    *(uint8_t*)0x7fff001feec3 = t165;
    *(uint8_t*)0x7fff001feec2 = t166;
    *(uint8_t*)0x7fff001feec1 = t167;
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
    *(uint8_t*)0x7fff001feee7 = t168;
    *(uint8_t*)0x7fff001feee6 = t169;
    *(uint8_t*)0x7fff001feee5 = t170;
    *(uint8_t*)0x7fff001feee4 = t171;
    *(uint8_t*)0x7fff001feee3 = t172;
    *(uint8_t*)0x7fff001feee2 = t173;
    *(uint8_t*)0x7fff001feee1 = t174;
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
    *(uint8_t*)0x7fff001feeff = t175;
    *(uint8_t*)0x7fff001feefe = t176;
    *(uint8_t*)0x7fff001feefd = t177;
    *(uint8_t*)0x7fff001feefc = t178;
    *(uint8_t*)0x7fff001feefb = t179;
    *(uint8_t*)0x7fff001feefa = t180;
    *(uint8_t*)0x7fff001feef9 = t181;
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
    *(uint8_t*)0x7fff001fef0f = t182;
    *(uint8_t*)0x7fff001fef0e = t183;
    *(uint8_t*)0x7fff001fef0d = t184;
    *(uint8_t*)0x7fff001fef0c = t185;
    *(uint8_t*)0x7fff001fef0b = t186;
    *(uint8_t*)0x7fff001fef0a = t187;
    *(uint8_t*)0x7fff001fef09 = t188;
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
    *(uint8_t*)0x7fff001fef37 = t189;
    *(uint8_t*)0x7fff001fef36 = t190;
    *(uint8_t*)0x7fff001fef35 = t191;
    *(uint8_t*)0x7fff001fef34 = t192;
    *(uint8_t*)0x7fff001fef33 = t193;
    *(uint8_t*)0x7fff001fef32 = t194;
    *(uint8_t*)0x7fff001fef31 = t195;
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
    *(uint8_t*)0x7fff001fef67 = t196;
    *(uint8_t*)0x7fff001fef66 = t197;
    *(uint8_t*)0x7fff001fef65 = t198;
    *(uint8_t*)0x7fff001fef64 = t199;
    *(uint8_t*)0x7fff001fef63 = t200;
    *(uint8_t*)0x7fff001fef62 = t201;
    *(uint8_t*)0x7fff001fef61 = t202;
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
    *(uint8_t*)0x7fff001fef7f = t203;
    *(uint8_t*)0x7fff001fef7e = t204;
    *(uint8_t*)0x7fff001fef7d = t205;
    *(uint8_t*)0x7fff001fef7c = t206;
    *(uint8_t*)0x7fff001fef7b = t207;
    *(uint8_t*)0x7fff001fef7a = t208;
    *(uint8_t*)0x7fff001fef79 = t209;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t210;
    *(uint8_t*)0x7fff001fefbe = t211;
    *(uint8_t*)0x7fff001fefbd = t212;
    *(uint8_t*)0x7fff001fefbc = t213;
    *(uint8_t*)0x7fff001fefbb = t214;
    *(uint8_t*)0x7fff001fefba = t215;
    *(uint8_t*)0x7fff001fefb9 = t216;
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

    // 0x1803c4d01: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b57a3a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b57a4b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180cb74ae: push rbp
    *(uint8_t*)0x7fff001fee37 = t210;
    *(uint8_t*)0x7fff001fee36 = t211;
    *(uint8_t*)0x7fff001fee35 = t212;
    *(uint8_t*)0x7fff001fee34 = t213;
    *(uint8_t*)0x7fff001fee33 = t214;
    *(uint8_t*)0x7fff001fee32 = t215;
    *(uint8_t*)0x7fff001fee31 = t216;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180cb74da: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb927472c49185ba8;

    // 0x180cb7512: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x82d77cac7847aaee;

    // 0x180cb754a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6e0ef96bbb566acc;

    // 0x180cb7551: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2930;

    // 0x180cb755d: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x180cb7585: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v2822;

    // 0x180cb7595: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3022;

    // 0x180cb75c7: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3082;

    // 0x180cb765f: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t217;
    *(uint8_t*)0x7fff001fede6 = t218;
    *(uint8_t*)0x7fff001fede5 = t219;
    *(uint8_t*)0x7fff001fede4 = t220;
    *(uint8_t*)0x7fff001fede3 = t221;
    *(uint8_t*)0x7fff001fede2 = t222;
    *(uint8_t*)0x7fff001fede1 = t223;
    *(uint64_t*)0x7fff001fede0 = v2943;

    // 0x180cb76a2: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t224;
    *(uint8_t*)0x7fff001fed76 = t225;
    *(uint8_t*)0x7fff001fed75 = t226;
    *(uint8_t*)0x7fff001fed74 = t227;
    *(uint8_t*)0x7fff001fed73 = t228;
    *(uint8_t*)0x7fff001fed72 = t229;
    *(uint8_t*)0x7fff001fed71 = t230;
    *(uint64_t*)0x7fff001fed70 = v3348;

    // 0x180cb76f8: cmp r11, rcx
    *(bytes<0>*)<sym> = t231;

    // 0x180cb7703: and ecx, edi
    *(bytes<0>*)<sym> = t232;

    // 0x180cb7708: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t233;
    *(uint8_t*)0x7fff001fedde = t234;
    *(uint8_t*)0x7fff001feddd = t235;
    *(uint8_t*)0x7fff001feddc = t236;
    *(uint8_t*)0x7fff001feddb = t237;
    *(uint8_t*)0x7fff001fedda = t238;
    *(uint8_t*)0x7fff001fedd9 = t239;
    *(uint64_t*)0x7fff001fedd8 = v3465;

    // 0x180cb77c2: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3678;

    // 0x180cb781e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf2c914a33ad66d24;

    // 0x180cb7853: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3847;

    // 0x180cb7864: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0xe3;
    *(uint8_t*)0x7fff001fed26 = 0x6b;
    *(uint8_t*)0x7fff001fed25 = 0xc1;
    *(uint8_t*)0x7fff001fed24 = 0xf7;
    *(uint8_t*)0x7fff001fed23 = 0xf6;
    *(uint8_t*)0x7fff001fed22 = 0x7e;
    *(uint8_t*)0x7fff001fed21 = 0x3a;
    *(uint64_t*)0x7fff001fed20 = v3876;

    // 0x180cb792f: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x180cb7946: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4149;

    // 0x180cb7996: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2271c35b7c07f194;

    // 0x180cb79c8: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4301;

    // 0x180cb79dc: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4162;

    // 0x180cb7ab6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4594;

    // 0x180cb7af0: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xec;
    *(uint8_t*)0x7fff001fed3e = 0xcd;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0x13;
    *(uint8_t*)0x7fff001fed3b = 0xc;
    *(uint8_t*)0x7fff001fed3a = 0xda;
    *(uint8_t*)0x7fff001fed39 = 0xbc;
    *(uint64_t*)0x7fff001fed38 = v4662;

    // 0x180cb7afb: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t240;
    *(uint8_t*)0x7fff001fedee = t241;
    *(uint8_t*)0x7fff001feded = t242;
    *(uint8_t*)0x7fff001fedec = t243;
    *(uint8_t*)0x7fff001fedeb = t244;
    *(uint8_t*)0x7fff001fedea = t245;
    *(uint8_t*)0x7fff001fede9 = t246;
    *(uint64_t*)0x7fff001fede8 = v4675;

    // 0x180cb7b03: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t247;
    *(uint8_t*)0x7fff001fee1e = t248;
    *(uint8_t*)0x7fff001fee1d = t249;
    *(uint8_t*)0x7fff001fee1c = t250;
    *(uint8_t*)0x7fff001fee1b = t251;
    *(uint8_t*)0x7fff001fee1a = t252;
    *(uint8_t*)0x7fff001fee19 = t253;
    *(uint64_t*)0x7fff001fee18 = v4688;

    // 0x180cb7b0b: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t254;
    *(uint8_t*)0x7fff001fedf6 = t255;
    *(uint8_t*)0x7fff001fedf5 = t256;
    *(uint8_t*)0x7fff001fedf4 = t257;
    *(uint8_t*)0x7fff001fedf3 = t258;
    *(uint8_t*)0x7fff001fedf2 = t259;
    *(uint8_t*)0x7fff001fedf1 = t260;
    *(uint64_t*)0x7fff001fedf0 = v4701;

    // 0x180cb7b16: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t261;
    *(uint8_t*)0x7fff001fee0e = t262;
    *(uint8_t*)0x7fff001fee0d = t263;
    *(uint8_t*)0x7fff001fee0c = t264;
    *(uint8_t*)0x7fff001fee0b = t265;
    *(uint8_t*)0x7fff001fee0a = t266;
    *(uint8_t*)0x7fff001fee09 = t267;
    *(uint64_t*)0x7fff001fee08 = v4714;

    // 0x180cb7b21: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t268;
    *(uint8_t*)0x7fff001fed7e = t269;
    *(uint8_t*)0x7fff001fed7d = t270;
    *(uint8_t*)0x7fff001fed7c = t271;
    *(uint8_t*)0x7fff001fed7b = t272;
    *(uint8_t*)0x7fff001fed7a = t273;
    *(uint8_t*)0x7fff001fed79 = t274;
    *(uint64_t*)0x7fff001fed78 = v4727;

    // 0x180cb7b2f: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v4740;

    // 0x180cb7b3d: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t275;
    *(uint8_t*)0x7fff001fee06 = t276;
    *(uint8_t*)0x7fff001fee05 = t277;
    *(uint8_t*)0x7fff001fee04 = t278;
    *(uint8_t*)0x7fff001fee03 = t279;
    *(uint8_t*)0x7fff001fee02 = t280;
    *(uint8_t*)0x7fff001fee01 = t281;
    *(uint64_t*)0x7fff001fee00 = v4753;

    // 0x180cb7b48: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t282;
    *(uint8_t*)0x7fff001fed36 = t283;
    *(uint8_t*)0x7fff001fed35 = t284;
    *(uint8_t*)0x7fff001fed34 = t285;
    *(uint8_t*)0x7fff001fed33 = t286;
    *(uint8_t*)0x7fff001fed32 = t287;
    *(uint8_t*)0x7fff001fed31 = t288;
    *(uint64_t*)0x7fff001fed30 = v4766;

    // 0x180cb7b56: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4779;

    // 0x180cb7b64: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t289;
    *(uint8_t*)0x7fff001fed4e = t290;
    *(uint8_t*)0x7fff001fed4d = t291;
    *(uint8_t*)0x7fff001fed4c = t292;
    *(uint8_t*)0x7fff001fed4b = t293;
    *(uint8_t*)0x7fff001fed4a = t294;
    *(uint8_t*)0x7fff001fed49 = t295;
    *(uint64_t*)0x7fff001fed48 = v4792;

    // 0x180cb7b72: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t296;
    *(uint8_t*)0x7fff001fedfe = t297;
    *(uint8_t*)0x7fff001fedfd = t298;
    *(uint8_t*)0x7fff001fedfc = t299;
    *(uint8_t*)0x7fff001fedfb = t300;
    *(uint8_t*)0x7fff001fedfa = t301;
    *(uint8_t*)0x7fff001fedf9 = t302;
    *(uint64_t*)0x7fff001fedf8 = v4805;

    // 0x180cb7b84: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x180320a8f = 0x0;
    *(uint8_t*)0x180320a8e = 0x0;
    *(uint8_t*)0x180320a8d = 0x0;
    *(uint8_t*)0x180320a8c = 0x0;
    *(uint8_t*)0x180320a8b = 0x0;
    *(uint8_t*)0x180320a8a = 0x0;
    *(uint8_t*)0x180320a89 = 0x0;
    *(uint64_t*)0x180320a88 = v3485;

    // 0x180cb7b9e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb4120207bc1f3cf3;

    // 0x180cb7bc6: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4880;

    // 0x180cb7bf6: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xf;
    *(uint8_t*)0x7fff001fed46 = 0x89;
    *(uint8_t*)0x7fff001fed45 = 0xa5;
    *(uint8_t*)0x7fff001fed44 = 0x43;
    *(uint8_t*)0x7fff001fed43 = 0xb6;
    *(uint8_t*)0x7fff001fed42 = 0xf2;
    *(uint8_t*)0x7fff001fed41 = 0xcf;
    *(uint64_t*)0x7fff001fed40 = v4949;

    // 0x180cb7c34: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t303;
    *(uint8_t*)0x7fff001fedce = t304;
    *(uint8_t*)0x7fff001fedcd = t305;
    *(uint8_t*)0x7fff001fedcc = t306;
    *(uint8_t*)0x7fff001fedcb = t307;
    *(uint8_t*)0x7fff001fedca = t308;
    *(uint8_t*)0x7fff001fedc9 = t309;
    *(uint64_t*)0x7fff001fedc8 = v5041;

    // 0x180cb7c43: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t310;
    *(uint8_t*)0x7fff001fee1e = t311;
    *(uint8_t*)0x7fff001fee1d = t312;
    *(uint8_t*)0x7fff001fee1c = t313;
    *(uint8_t*)0x7fff001fee1b = t314;
    *(uint8_t*)0x7fff001fee1a = t315;
    *(uint8_t*)0x7fff001fee19 = t316;
    *(uint64_t*)0x7fff001fee18 = v5064;

    // 0x180cb7c51: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t317;
    *(uint8_t*)0x7fff001fee0e = t318;
    *(uint8_t*)0x7fff001fee0d = t319;
    *(uint8_t*)0x7fff001fee0c = t320;
    *(uint8_t*)0x7fff001fee0b = t321;
    *(uint8_t*)0x7fff001fee0a = t322;
    *(uint8_t*)0x7fff001fee09 = t323;
    *(uint64_t*)0x7fff001fee08 = v5085;

    // 0x180cb7c5d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t324;
    *(uint8_t*)0x7fff001fedd6 = t325;
    *(uint8_t*)0x7fff001fedd5 = t326;
    *(uint8_t*)0x7fff001fedd4 = t327;
    *(uint8_t*)0x7fff001fedd3 = t328;
    *(uint8_t*)0x7fff001fedd2 = t329;
    *(uint8_t*)0x7fff001fedd1 = t330;
    *(uint64_t*)0x7fff001fedd0 = v5108;

    // 0x180cb7c6f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t331;
    *(uint8_t*)0x7fff001fed56 = t332;
    *(uint8_t*)0x7fff001fed55 = t333;
    *(uint8_t*)0x7fff001fed54 = t334;
    *(uint8_t*)0x7fff001fed53 = t335;
    *(uint8_t*)0x7fff001fed52 = t336;
    *(uint8_t*)0x7fff001fed51 = t337;
    *(uint64_t*)0x7fff001fed50 = v5125;

    // 0x180cb7c9f: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t338;
    *(uint8_t*)0x7fff001fee06 = t339;
    *(uint8_t*)0x7fff001fee05 = t340;
    *(uint8_t*)0x7fff001fee04 = t341;
    *(uint8_t*)0x7fff001fee03 = t342;
    *(uint8_t*)0x7fff001fee02 = t343;
    *(uint8_t*)0x7fff001fee01 = t344;
    *(uint64_t*)0x7fff001fee00 = v5166;

    // 0x180cb7cb8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t345;
    *(uint8_t*)0x7fff001fedf6 = t346;
    *(uint8_t*)0x7fff001fedf5 = t347;
    *(uint8_t*)0x7fff001fedf4 = t348;
    *(uint8_t*)0x7fff001fedf3 = t349;
    *(uint8_t*)0x7fff001fedf2 = t350;
    *(uint8_t*)0x7fff001fedf1 = t351;
    *(uint64_t*)0x7fff001fedf0 = v5207;

    // 0x180cb7cc3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t352;
    *(uint8_t*)0x7fff001fedfe = t353;
    *(uint8_t*)0x7fff001fedfd = t354;
    *(uint8_t*)0x7fff001fedfc = t355;
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint64_t*)0x7fff001fedf8 = v5230;

    // 0x180cb7ce2: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x54;
    *(uint8_t*)0x7fff001fed5e = 0x24;
    *(uint8_t*)0x7fff001fed5d = 0x32;
    *(uint8_t*)0x7fff001fed5c = 0xaf;
    *(uint8_t*)0x7fff001fed5b = 0x8a;
    *(uint8_t*)0x7fff001fed5a = 0x9a;
    *(uint8_t*)0x7fff001fed59 = 0x86;
    *(uint64_t*)0x7fff001fed58 = v5262;

    // 0x180cb7d08: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t359;
    *(uint8_t*)0x7fff001fed6e = t360;
    *(uint8_t*)0x7fff001fed6d = t361;
    *(uint8_t*)0x7fff001fed6c = t362;
    *(uint8_t*)0x7fff001fed6b = t363;
    *(uint8_t*)0x7fff001fed6a = t364;
    *(uint8_t*)0x7fff001fed69 = t365;
    *(uint64_t*)0x7fff001fed68 = v5305;

    // 0x180cb7d1f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5333;

    // 0x180cb7d3a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5372;

    // 0x180cb7d4e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5391;

    // 0x180cb7d56: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t366;
    *(uint8_t*)0x7fff001fed66 = t367;
    *(uint8_t*)0x7fff001fed65 = t368;
    *(uint8_t*)0x7fff001fed64 = t369;
    *(uint8_t*)0x7fff001fed63 = t370;
    *(uint8_t*)0x7fff001fed62 = t371;
    *(uint8_t*)0x7fff001fed61 = t372;
    *(uint64_t*)0x7fff001fed60 = v5409;

    // 0x180cb7d60: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t373;
    *(uint8_t*)0x7fff001fedee = t374;
    *(uint8_t*)0x7fff001feded = t375;
    *(uint8_t*)0x7fff001fedec = t376;
    *(uint8_t*)0x7fff001fedeb = t377;
    *(uint8_t*)0x7fff001fedea = t378;
    *(uint8_t*)0x7fff001fede9 = t379;
    *(uint64_t*)0x7fff001fede8 = v5424;

    // 0x180cb7d68: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5443;

    // 0x180cb7d80: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5468;

    // 0x180cb7dfe: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t380;
    *(uint8_t*)0x7fff001fee46 = t381;
    *(uint8_t*)0x7fff001fee45 = t382;
    *(uint8_t*)0x7fff001fee44 = t383;
    *(uint8_t*)0x7fff001fee43 = t384;
    *(uint8_t*)0x7fff001fee42 = t385;
    *(uint8_t*)0x7fff001fee41 = t386;
    *(uint64_t*)0x7fff001fee40 = v5675;

    // 0x180cb7e01: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t387;
    *(uint8_t*)0x7fff001fee7e = t388;
    *(uint8_t*)0x7fff001fee7d = t389;
    *(uint8_t*)0x7fff001fee7c = t390;
    *(uint8_t*)0x7fff001fee7b = t391;
    *(uint8_t*)0x7fff001fee7a = t392;
    *(uint8_t*)0x7fff001fee79 = t393;
    *(uint64_t*)0x7fff001fee78 = v5665;

    // 0x180cb7eb6: mov qword ptr [r11 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t394;
    *(uint8_t*)0x7fff001feebe = t395;
    *(uint8_t*)0x7fff001feebd = t396;
    *(uint8_t*)0x7fff001feebc = t397;
    *(uint8_t*)0x7fff001feebb = t398;
    *(uint8_t*)0x7fff001feeba = t399;
    *(uint8_t*)0x7fff001feeb9 = t400;
    *(uint64_t*)0x7fff001feeb8 = v5923;

    // 0x180cb7f81: mov qword ptr [r11 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t401;
    *(uint8_t*)0x7fff001feec6 = t402;
    *(uint8_t*)0x7fff001feec5 = t403;
    *(uint8_t*)0x7fff001feec4 = t404;
    *(uint8_t*)0x7fff001feec3 = t405;
    *(uint8_t*)0x7fff001feec2 = t406;
    *(uint8_t*)0x7fff001feec1 = t407;
    *(uint64_t*)0x7fff001feec0 = v6174;

    // 0x180cb7fa8: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6215;

    // 0x180cb8001: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6296;

    // 0x180cb801f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t408;
    *(uint8_t*)0x7fff001fee2e = t409;
    *(uint8_t*)0x7fff001fee2d = t410;
    *(uint8_t*)0x7fff001fee2c = t411;
    *(uint8_t*)0x7fff001fee2b = t412;
    *(uint8_t*)0x7fff001fee2a = t413;
    *(uint8_t*)0x7fff001fee29 = t414;
    *(uint64_t*)0x7fff001fee28 = v6331;

    // 0x180cb8038: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6368;

    // 0x180cb805a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6405;

    // 0x180cb8072: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6438;

    // 0x180cb808e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6473;

    // 0x180cb80de: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6586;

    // 0x180cb80fb: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6627;

    // 0x180cb8151: mov qword ptr [r9 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t415;
    *(uint8_t*)0x7fff001feee6 = t416;
    *(uint8_t*)0x7fff001feee5 = t417;
    *(uint8_t*)0x7fff001feee4 = t418;
    *(uint8_t*)0x7fff001feee3 = t419;
    *(uint8_t*)0x7fff001feee2 = t420;
    *(uint8_t*)0x7fff001feee1 = t421;
    *(uint64_t*)0x7fff001feee0 = v6741;

    // 0x180cb816f: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t422;
    *(uint8_t*)0x7fff001fef0e = t423;
    *(uint8_t*)0x7fff001fef0d = t424;
    *(uint8_t*)0x7fff001fef0c = t425;
    *(uint8_t*)0x7fff001fef0b = t426;
    *(uint8_t*)0x7fff001fef0a = t427;
    *(uint8_t*)0x7fff001fef09 = t428;
    *(uint64_t*)0x7fff001fef08 = v6802;

    // 0x180cb81e8: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t429;
    *(uint8_t*)0x7fff001fef36 = t430;
    *(uint8_t*)0x7fff001fef35 = t431;
    *(uint8_t*)0x7fff001fef34 = t432;
    *(uint8_t*)0x7fff001fef33 = t433;
    *(uint8_t*)0x7fff001fef32 = t434;
    *(uint8_t*)0x7fff001fef31 = t435;
    *(uint64_t*)0x7fff001fef30 = v6949;

    // 0x180cb8215: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t436;
    *(uint8_t*)0x7fff001fefde = t437;
    *(uint8_t*)0x7fff001fefdd = t438;
    *(uint8_t*)0x7fff001fefdc = t439;
    *(uint8_t*)0x7fff001fefdb = t440;
    *(uint8_t*)0x7fff001fefda = t441;
    *(uint8_t*)0x7fff001fefd9 = t442;
    *(uint64_t*)0x7fff001fefd8 = v7000;

    // 0x1803e940a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x1803e940f;

    // 0x1803e9417: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x1803e941c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t443;
    *(uint8_t*)0x7fff001feff6 = t444;
    *(uint8_t*)0x7fff001feff5 = t445;
    *(uint8_t*)0x7fff001feff4 = t446;
    *(uint8_t*)0x7fff001feff3 = t447;
    *(uint8_t*)0x7fff001feff2 = t448;
    *(uint8_t*)0x7fff001feff1 = t449;
    *(uint64_t*)0x7fff001feff0 = v7165;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t450;
    *(uint8_t*)0x7fff001fefee = t451;
    *(uint8_t*)0x7fff001fefed = t452;
    *(uint8_t*)0x7fff001fefec = t453;
    *(uint8_t*)0x7fff001fefeb = t454;
    *(uint8_t*)0x7fff001fefea = t455;
    *(uint8_t*)0x7fff001fefe9 = t456;
    *(uint64_t*)0x7fff001fefe8 = v7123;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t457;
    *(uint8_t*)0x7fff001fefe6 = t458;
    *(uint8_t*)0x7fff001fefe5 = t459;
    *(uint8_t*)0x7fff001fefe4 = t460;
    *(uint8_t*)0x7fff001fefe3 = t461;
    *(uint8_t*)0x7fff001fefe2 = t462;
    *(uint8_t*)0x7fff001fefe1 = t463;
    *(uint64_t*)0x7fff001fefe0 = v7157;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7151;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t464;
```
