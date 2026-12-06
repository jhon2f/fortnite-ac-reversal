# Devirtualized pseudocode — chain driver_140467d62

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140467d62` |
| seed | `0x56bf9b05732ab220` |
| insns_emulated | `4000` |
| expected_insns | `1078` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6ca9ea8187211cf8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1017 |
| raw mem_writes | 6898 |
| stmts after lifting | 7915 |
| constant-only writes before fold | 7025 |
| constant-only writes after fold  | 7025 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 6336 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x6ca9ea81872106a0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6ca9ea8187211cfa
```

## CSE common sub-expressions

```
    t1 = (v2886 - v2884)
    t2 = (v2898 + v2888)
    t3 = (v2913 + v2905)
    t4 = (v2929 + v2888)
    t5 = (v2946 * v2871)
    t6 = (v3090 + v2936)
    t7 = (v3169 + v2818)
    t8 = (v3171 + v3162)
    t9 = (v3234 - v2818)
   t10 = (v3244 - v3227)
   t11 = (v3254 + v3246)
   t12 = (v3415 - v3402)
   t13 = (v3431 + v3423)
   t14 = (v3227 + v2818)
   t15 = (v3441 + v3402)
   t16 = (v3236 - v3475)
   t17 = (v3490 + v3482)
   t18 = (v3513 - v3500)
   t19 = (v3529 + v3521)
   t20 = (v3475 + v2818)
   t21 = (v3539 + v3500)
   t22 = (v2818 - v3608)
   t23 = (v3591 + v3616)
   t24 = (v4745 * v2805)
   t25 = (v4753 ^ v4751)
   t26 = (v4757 * v4751)
   t27 = (v4768 >> 0x3c)
   t28 = (v4794 >> 0x3e)
   t29 = zext<?>(v4805)
   t30 = (v4798 >> (zext<64>(extract<7:0>(v4770)) & 0x3f))
   t31 = (v4808 ^ v4764)
   t32 = (v4815 * v4751)
   t33 = (v4828 ^ v4826)
   t34 = (v4830 * v4826)
   t35 = (v4841 >> 0x3c)
   t36 = (v4850 >> 0x3e)
   t37 = zext<?>(v4861)
   t38 = (v4854 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t39 = (v4864 ^ v4837)
   t40 = (v4871 * v4826)
   t41 = (v4822 ^ v4878)
   t42 = (v4940 ^ v4933)
   t43 = concat(0x0, ((v4954 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4969)
   t45 = (v4981 ^ v4979)
   t46 = (v4983 * v4979)
   t47 = (v4994 >> 0x3c)
   t48 = (v5003 >> 0x3e)
   t49 = zext<?>(v5014)
   t50 = (v5007 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
   t51 = (v5017 ^ v4990)
   t52 = (v5024 * v4979)
   t53 = (v5031 ^ v4878)
   t54 = (v5051 ^ v5044)
   t55 = concat(0x0, ((v5065 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5080)
   t57 = (v5105 ^ v5090)
   t58 = (v5107 * v5090)
   t59 = (v5118 >> 0x3c)
   t60 = (v5127 >> 0x3e)
   t61 = zext<?>(v5138)
   t62 = (v5131 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t63 = (v5141 ^ v5114)
   t64 = (v5148 * v5090)
   t65 = (v5155 ^ v4878)
   t66 = (v5166 ^ v5159)
   t67 = concat(0x0, ((v5173 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v5199)
   t69 = (v5229 ^ v5227)
   t70 = (v5231 * v5227)
   t71 = (v5242 >> 0x3c)
   t72 = (v5251 >> 0x3e)
   t73 = zext<?>(v5262)
   t74 = (v5255 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
   t75 = (v5265 ^ v5238)
   t76 = (v5272 * v5227)
   t77 = (v5279 ^ v4878)
   t78 = (v5319 + v5311)
   t79 = (v5347 ^ v5343)
   t80 = (v5349 * v5343)
   t81 = (v5360 >> 0x3c)
   t82 = (v5388 >> 0x32)
   t83 = zext<?>(v5399)
   t84 = (v5392 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
   t85 = (v5402 ^ v5356)
   t86 = (v5418 ^ v5416)
   t87 = (v5422 * v5416)
   t88 = (v5433 >> 0x3c)
   t89 = (v5442 >> 0x32)
   t90 = zext<?>(v5453)
   t91 = (v5446 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
   t92 = (v5456 ^ v5429)
   t93 = (v5463 * v5416)
   t94 = (v5409 * v5343)
   t95 = (v5512 ^ v5470)
   t96 = concat(0x0, ((v5538 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v5542)
   t98 = (v5554 ^ v5552)
   t99 = (v5556 * v5552)
  t100 = (v5567 >> 0x3c)
  t101 = (v5576 >> 0x32)
  t102 = zext<?>(v5587)
  t103 = (v5580 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
  t104 = (v5590 ^ v5563)
  t105 = (v5597 * v5552)
  t106 = (v5604 ^ v5470)
  t107 = concat(0x0, ((v5639 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v5643)
  t109 = (v5657 ^ v5653)
  t110 = (v5659 * v5653)
  t111 = (v5670 >> 0x3c)
  t112 = (v5679 >> 0x32)
  t113 = zext<?>(v5690)
  t114 = (v5683 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
  t115 = (v5693 ^ v5666)
  t116 = (v5713 * v5653)
  t117 = (v5720 ^ v5470)
  t118 = concat(0x0, ((v5739 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v5754)
  t120 = (v5784 ^ v5782)
  t121 = (v5786 * v5782)
  t122 = (v5797 >> 0x3c)
  t123 = (v5806 >> 0x32)
  t124 = zext<?>(v5817)
  t125 = (v5810 >> (zext<64>(extract<7:0>(v5799)) & 0x3f))
  t126 = (v5820 ^ v5793)
  t127 = (v5827 * v5782)
  t128 = (v5834 ^ v5470)
  t129 = (v5887 + v5879)
  t130 = (v6470 - v6472)
  t131 = (v6507 - v6488)
  t132 = (v7186 - v7188)
  t133 = (v7255 + v7188)
  t134 = (v7267 | v5060)
  t135 = (v7278 * v7280)
  t136 = (v7269 | v4949)
  t137 = concat(0x6ca9ea81872106, ((v7291 == 0) ? 0x1 : 0x0))
  t138 = concat(0x0, (0x1 | ((v7291 == 0) ? 0x1 : 0x0)))
  t139 = zext<?>(v7392)
  t140 = zext<?>(v7395)
  t141 = (v7403 * v7280)
  t142 = (v7416 * v7418)
  t143 = (v7420 + v7282)
  t144 = (v7412 * v7276)
  t145 = (v7410 * v7418)
  t146 = (v7440 + v7432)
  t147 = (v7436 + v7432)
  t148 = (v7507 + v5283)
  t149 = zext<?>(v7523)
  t150 = zext<?>(v7533)
  t151 = zext<?>(v7536)
  t152 = zext<?>(v7551)
  t153 = zext<?>(v7561)
  t154 = zext<?>(v7564)
  t155 = (v7581 + v5838)
  t156 = zext<?>(v7650)
  t157 = zext<?>(v7653)
  t158 = zext<?>(v7690)
  t159 = zext<?>(v7693)
  t160 = (v7515 >> 0x20)
  t161 = zext<?>(v7789)
  t162 = (v7589 >> 0x20)
  t163 = zext<?>(v7831)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2805)
  t249 = extract<55:48>(v2805)
  t250 = extract<47:40>(v2805)
  t251 = extract<39:32>(v2805)
  t252 = extract<31:24>(v2805)
  t253 = extract<23:16>(v2805)
  t254 = extract<15:8>(v2805)
  t255 = extract<63:56>(v2871)
  t256 = extract<55:48>(v2871)
  t257 = extract<47:40>(v2871)
  t258 = extract<39:32>(v2871)
  t259 = extract<31:24>(v2871)
  t260 = extract<23:16>(v2871)
  t261 = extract<15:8>(v2871)
  t262 = extract<63:56>(v2965)
  t263 = extract<55:48>(v2965)
  t264 = extract<47:40>(v2965)
  t265 = extract<39:32>(v2965)
  t266 = extract<31:24>(v2965)
  t267 = extract<23:16>(v2965)
  t268 = extract<15:8>(v2965)
  t269 = extract<63:56>(v2991)
  t270 = extract<55:48>(v2991)
  t271 = extract<47:40>(v2991)
  t272 = extract<39:32>(v2991)
  t273 = extract<31:24>(v2991)
  t274 = extract<23:16>(v2991)
  t275 = extract<15:8>(v2991)
  t276 = extract<63:56>(v3019)
  t277 = extract<55:48>(v3019)
  t278 = extract<47:40>(v3019)
  t279 = extract<39:32>(v3019)
  t280 = extract<31:24>(v3019)
  t281 = extract<23:16>(v3019)
  t282 = extract<15:8>(v3019)
  t283 = extract<63:56>(v3045)
  t284 = extract<55:48>(v3045)
  t285 = extract<47:40>(v3045)
  t286 = extract<39:32>(v3045)
  t287 = extract<31:24>(v3045)
  t288 = extract<23:16>(v3045)
  t289 = extract<15:8>(v3045)
  t290 = extract<63:56>(v3058)
  t291 = extract<55:48>(v3058)
  t292 = extract<47:40>(v3058)
  t293 = extract<39:32>(v3058)
  t294 = extract<31:24>(v3058)
  t295 = extract<23:16>(v3058)
  t296 = extract<15:8>(v3058)
  t297 = extract<63:56>(v3071)
  t298 = extract<55:48>(v3071)
  t299 = extract<47:40>(v3071)
  t300 = extract<39:32>(v3071)
  t301 = extract<31:24>(v3071)
  t302 = extract<23:16>(v3071)
  t303 = extract<15:8>(v3071)
  t304 = extract<63:56>(v3179)
  t305 = extract<55:48>(v3179)
  t306 = extract<47:40>(v3179)
  t307 = extract<39:32>(v3179)
  t308 = extract<31:24>(v3179)
  t309 = extract<23:16>(v3179)
  t310 = extract<15:8>(v3179)
  t311 = extract<31:0>(v4770)
  t312 = extract<31:0>(v4843)
  t313 = extract<63:56>(v4949)
  t314 = extract<55:48>(v4949)
  t315 = extract<47:40>(v4949)
  t316 = extract<39:32>(v4949)
  t317 = extract<31:24>(v4949)
  t318 = extract<23:16>(v4949)
  t319 = extract<15:8>(v4949)
  t320 = extract<31:0>(v4967)
  t321 = ((v4954 == 1) ? 0x1 : 0x0)
  t322 = extract<31:0>(v4996)
  t323 = extract<63:56>(v5060)
  t324 = extract<55:48>(v5060)
  t325 = extract<47:40>(v5060)
  t326 = extract<39:32>(v5060)
  t327 = extract<31:24>(v5060)
  t328 = extract<23:16>(v5060)
  t329 = extract<15:8>(v5060)
  t330 = extract<31:0>(v5078)
  t331 = ((v5065 == 1) ? 0x1 : 0x0)
  t332 = extract<63:56>(v4755)
  t333 = extract<55:48>(v4755)
  t334 = extract<47:40>(v4755)
  t335 = extract<39:32>(v4755)
  t336 = extract<31:24>(v4755)
  t337 = extract<23:16>(v4755)
  t338 = extract<15:8>(v4755)
  t339 = extract<31:0>(v5120)
  t340 = extract<63:56>(v5168)
  t341 = extract<55:48>(v5168)
  t342 = extract<47:40>(v5168)
  t343 = extract<39:32>(v5168)
  t344 = extract<31:24>(v5168)
  t345 = extract<23:16>(v5168)
  t346 = extract<15:8>(v5168)
  t347 = ((v5173 == 1) ? 0x1 : 0x0)
  t348 = extract<31:0>(v5188)
  t349 = (v5080 & extract<31:0>(v5188))
  t350 = extract<31:0>(v5244)
  t351 = extract<63:56>(v5283)
  t352 = extract<55:48>(v5283)
  t353 = extract<47:40>(v5283)
  t354 = extract<39:32>(v5283)
  t355 = extract<31:24>(v5283)
  t356 = extract<23:16>(v5283)
  t357 = extract<15:8>(v5283)
  t358 = extract<31:0>(v5362)
  t359 = extract<31:0>(v5435)
  t360 = (v5516 - v5523)
  t361 = extract<31:0>(v5540)
  t362 = ((v5538 == 1) ? 0x1 : 0x0)
  t363 = extract<31:0>(v5569)
  t364 = (v5617 - v5624)
  t365 = extract<31:0>(v5641)
  t366 = ((v5639 == 1) ? 0x1 : 0x0)
  t367 = extract<31:0>(v5672)
  t368 = (v5724 - v5731)
  t369 = ((v5739 == 1) ? 0x1 : 0x0)
  t370 = extract<31:0>(v5743)
  t371 = (v5643 & extract<31:0>(v5743))
  t372 = extract<31:0>(v5799)
  t373 = extract<63:56>(v5838)
  t374 = extract<55:48>(v5838)
  t375 = extract<47:40>(v5838)
  t376 = extract<39:32>(v5838)
  t377 = extract<31:24>(v5838)
  t378 = extract<23:16>(v5838)
  t379 = extract<15:8>(v5838)
  t380 = extract<63:56>(v6806)
  t381 = extract<55:48>(v6806)
  t382 = extract<47:40>(v6806)
  t383 = extract<39:32>(v6806)
  t384 = extract<31:24>(v6806)
  t385 = extract<23:16>(v6806)
  t386 = extract<15:8>(v6806)
  t387 = extract<63:56>(v6841)
  t388 = extract<55:48>(v6841)
  t389 = extract<47:40>(v6841)
  t390 = extract<39:32>(v6841)
  t391 = extract<31:24>(v6841)
  t392 = extract<23:16>(v6841)
  t393 = extract<15:8>(v6841)
  t394 = extract<63:56>(v7321)
  t395 = extract<55:48>(v7321)
  t396 = extract<47:40>(v7321)
  t397 = extract<39:32>(v7321)
  t398 = extract<31:24>(v7321)
  t399 = extract<23:16>(v7321)
  t400 = extract<15:8>(v7321)
  t401 = extract<63:56>(v7334)
  t402 = extract<55:48>(v7334)
  t403 = extract<47:40>(v7334)
  t404 = extract<39:32>(v7334)
  t405 = extract<31:24>(v7334)
  t406 = extract<23:16>(v7334)
  t407 = extract<15:8>(v7334)
  t408 = extract<63:56>(v7184)
  t409 = extract<55:48>(v7184)
  t410 = extract<47:40>(v7184)
  t411 = extract<39:32>(v7184)
  t412 = extract<31:24>(v7184)
  t413 = extract<23:16>(v7184)
  t414 = extract<15:8>(v7184)
  t415 = extract<63:56>(v7259)
  t416 = extract<55:48>(v7259)
  t417 = extract<47:40>(v7259)
  t418 = extract<39:32>(v7259)
  t419 = extract<31:24>(v7259)
  t420 = extract<23:16>(v7259)
  t421 = extract<15:8>(v7259)
  t422 = (0x1 | ((v7291 == 0) ? 0x1 : 0x0))
  t423 = zext<?>(v7391)
  t424 = (0x1 & v7392)
  t425 = extract<63:56>(v7482)
  t426 = extract<55:48>(v7482)
  t427 = extract<47:40>(v7482)
  t428 = extract<39:32>(v7482)
  t429 = extract<31:24>(v7482)
  t430 = extract<23:16>(v7482)
  t431 = extract<15:8>(v7482)
  t432 = (v7533 & extract<31:0>(v5078))
  t433 = (v7561 & extract<31:0>(v5641))
  t434 = extract<31:0>(v7515)
  t435 = (v7650 - 0x318332b5)
  t436 = extract<31:0>(v7589)
  t437 = (v7690 - 0x318332b5)
  t438 = (extract<31:0>(v7782) - 0x53fb6b19)
  t439 = (extract<31:0>(v7824) - 0x53fb6b19)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14168c3bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14220cd95: mov rbp, rsp
    rbp = v2770;

    // 0x14220cd9f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14220cdaa: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14220cdb3: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14220cdbb: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14220cdf0: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14220ce06: mov rdi, rax
    rdi = v2818;

    // 0x14220ce09: sub rdi, rdx
    rdi = t1;

    // 0x14220ce19: add r8, rdi
    r8 = t2;

    // 0x14220ce26: add rcx, r8
    rcx = t3;

    // 0x14220ce3a: add r8, rdi
    r8 = t4;

    // 0x14220ce4b: imul rdi, r9
    rdi = t5;

    // 0x14220ce4f: mov r9, rdi
    r9 = v2948;

    // 0x14220ce59: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14220ce6b: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14220ce7a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14220ce82: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14220ce91: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14220ce9d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14220cea9: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14220ceb8: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14220cec7: add r9, qword ptr [rcx + rdx]
    r9 = v2952;

    // 0x14220cedc: add rcx, r8
    rcx = t6;

    // 0x14220ceec: mov r9, rdi
    r9 = v3004;

    // 0x14220cf15: mov r15, r10
    r15 = v2869;

    // 0x14220cf2f: add rcx, rax
    rcx = t7;

    // 0x14220cf32: add rcx, r10
    rcx = t8;

    // 0x14220cf63: mov r9, rdx
    r9 = v2884;

    // 0x14220cf66: sub r9, rax
    r9 = t9;

    // 0x14220cf69: mov rcx, r9
    rcx = v3236;

    // 0x14220cf6c: sub rcx, r8
    rcx = t10;

    // 0x14220cf79: add r11, rcx
    r11 = t11;

    // 0x14220cfd7: mov rcx, rbx
    rcx = v3369;

    // 0x14220cfda: or rcx, r12
    rcx = v3382;

    // 0x14220cfe4: imul r11, rcx
    r11 = v3256;

    // 0x14220cff8: sub rbx, r11
    rbx = t12;

    // 0x14220d005: add r14, rbx
    r14 = t13;

    // 0x14220d008: add r8, rax
    r8 = t14;

    // 0x14220d00b: add r8, r11
    r8 = t15;

    // 0x14220d012: add r8, r14
    r8 = v3449;

    // 0x14220d01f: mov r14, qword ptr [r11 + r8]
    r14 = v3285;

    // 0x14220d030: sub r9, r8
    r9 = t16;

    // 0x14220d03d: add r11, r9
    r11 = t17;

    // 0x14220d040: imul r11, rcx
    r11 = v3492;

    // 0x14220d054: sub rcx, r11
    rcx = t18;

    // 0x14220d061: add r9, rcx
    r9 = t19;

    // 0x14220d064: add r8, rax
    r8 = t20;

    // 0x14220d067: add r8, r11
    r8 = t21;

    // 0x14220d06e: add r8, r9
    r8 = v3547;

    // 0x14220d07b: mov r9, r13
    r9 = v2820;

    // 0x14220d0a2: sub rax, rdi
    rax = t22;

    // 0x14220d0a5: add r13, rax
    r13 = t23;

    // 0x14220d0af: sub rdx, r13
    rdx = v3636;

    // 0x14220d0bf: add rcx, r13
    rcx = v3601;

    // 0x14220d0c9: sub r10, rax
    r10 = v3670;

    // 0x14220d0d9: add r13, rdi
    r13 = v3608;

    // 0x14220d0dc: add r13, rax
    r13 = v3700;

    // 0x14220d0ea: add r13, rcx
    r13 = v3708;

    // 0x14220d0ed: mov r9, qword ptr [rbp - 0x48]
    r9 = v3032;

    // 0x14220d0f1: mov rdi, r9
    rdi = v3739;

    // 0x14220d102: mov rax, rdi
    rax = v3743;

    // 0x14220d108: mov rcx, rax
    rcx = v3754;

    // 0x14220d11d: mov rdx, r9
    rdx = v3739;

    // 0x14220d139: add rax, rcx
    rax = v3759;

    // 0x14220d148: lea r9, [rax + rdi]
    r9 = v3832;

    // 0x14220d14f: add rdi, rdi
    rdi = v3836;

    // 0x14220d152: mov rcx, r9
    rcx = v3834;

    // 0x14220d155: sub rcx, rdi
    rcx = v3851;

    // 0x14220d15b: mov rdi, rax
    rdi = v3816;

    // 0x14220d16e: mov r10, r9
    r10 = v3834;

    // 0x14220d1a2: mov rax, qword ptr [rax + r8]
    rax = v3285;

    // 0x14220d1b5: mov r11, rdi
    r11 = v3990;

    // 0x14220d1bd: mov rdx, rax
    rdx = v3965;

    // 0x14220d1c9: mov r10, rdx
    r10 = v4001;

    // 0x14220d1ce: mov rdx, r14
    rdx = v3471;

    // 0x14220d1d1: mov rdi, r14
    rdi = v3471;

    // 0x14220d1df: mov r9, r10
    r9 = v4020;

    // 0x14220d1e2: mov r14, r10
    r14 = v4020;

    // 0x14220d20a: or rax, r9
    rax = v4122;

    // 0x14220d20d: mov r8, rdi
    r8 = v4031;

    // 0x14220d214: mov r9, r14
    r9 = v4053;

    // 0x14220d24c: or rdx, rcx
    rdx = v4226;

    // 0x14220d256: mov rax, rdx
    rax = v4233;

    // 0x14220d259: mov rdx, r11
    rdx = v3997;

    // 0x14220d26a: mov r12, rsi
    r12 = v3350;

    // 0x14220d277: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2820;

    // 0x14220d288: sub rcx, rax
    rcx = v4299;

    // 0x14220d298: add rax, rdx
    rax = v4253;

    // 0x14220d29f: add r11, rax
    r11 = v4325;

    // 0x14220d2ac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2978;

    // 0x14220d2b0: mov r10, rdi
    r10 = v4347;

    // 0x14220d2ba: mov rdx, r10
    rdx = v4358;

    // 0x14220d2c7: mov r9, r10
    r9 = v4358;

    // 0x14220d2e5: mov r10, rdi
    r10 = v4347;

    // 0x14220d2ef: mov rdx, r10
    rdx = v4430;

    // 0x14220d2f6: mov rbx, r10
    rbx = v4430;

    // 0x14220d324: mov rbx, rdi
    rbx = v4347;

    // 0x14220d32e: mov rdx, rbx
    rdx = v4502;

    // 0x14220d335: mov r14, rbx
    r14 = v4502;

    // 0x14220d33f: shr r14, cl
    r14 = v4519;

    // 0x14220d363: mov r14, rdi
    r14 = v4347;

    // 0x14220d36d: mov rdx, r14
    rdx = v4573;

    // 0x14220d374: mov r15, r14
    r15 = v4573;

    // 0x14220d3aa: mov r14, rdi
    r14 = v4347;

    // 0x14220d3b4: mov rdx, r14
    rdx = v4660;

    // 0x14220d3bb: mov r15, r14
    r15 = v4660;

    // 0x14220d3e9: mov rdi, rax
    rdi = v4725;

    // 0x14220d3fa: imul rax, qword ptr [rbp - 0x28]
    rax = t24;

    // 0x14220d409: mov r10, rax
    r10 = v4747;

    // 0x14220d40c: mov r15, rax
    r15 = v4747;

    // 0x14220d40f: xor r10, r9
    r10 = t25;

    // 0x14220d412: imul r10, r9
    r10 = t26;

    // 0x14220d416: mov rdx, r10
    rdx = v4764;

    // 0x14220d419: shr rdx, 0x3c
    rdx = t27;

    // 0x14220d423: mov rbx, r10
    rbx = v4764;

    // 0x14220d428: shr rbx, cl
    rbx = t28;

    // 0x14220d42b: mov ecx, edx
    rcx = t29;

    // 0x14220d42d: shr rbx, cl
    rbx = t30;

    // 0x14220d430: xor rbx, r10
    rbx = t31;

    // 0x14220d433: imul rbx, r9
    rbx = t32;

    // 0x14220d441: mov r14, r15
    r14 = v4755;

    // 0x14220d444: xor r14, r9
    r14 = t33;

    // 0x14220d447: imul r14, r9
    r14 = t34;

    // 0x14220d44b: mov rdx, r14
    rdx = v4837;

    // 0x14220d44e: shr rdx, 0x3c
    rdx = t35;

    // 0x14220d452: mov r10, r14
    r10 = v4837;

    // 0x14220d457: shr r10, cl
    r10 = t36;

    // 0x14220d45a: mov ecx, edx
    rcx = t37;

    // 0x14220d45c: shr r10, cl
    r10 = t38;

    // 0x14220d45f: xor r10, r14
    r10 = t39;

    // 0x14220d462: imul r10, r9
    r10 = t40;

    // 0x14220d46c: mov rsi, r12
    rsi = v4278;

    // 0x14220d489: sub r9, r8
    r9 = v4919;

    // 0x14220d490: xor rbx, r10
    rbx = t41;

    // 0x14220d49f: xor rdx, rbx
    rdx = t42;

    // 0x14220d4a9: sete cl
    rcx = t43;

    // 0x14220d4ac: mov edi, ecx
    rdi = t44;

    // 0x14220d4be: mov r14, r15
    r14 = v4755;

    // 0x14220d4c1: xor r14, rbx
    r14 = t45;

    // 0x14220d4c4: imul r14, rbx
    r14 = t46;

    // 0x14220d4c8: mov rdx, r14
    rdx = v4990;

    // 0x14220d4cb: shr rdx, 0x3c
    rdx = t47;

    // 0x14220d4cf: mov r12, r14
    r12 = v4990;

    // 0x14220d4d4: shr r12, cl
    r12 = t48;

    // 0x14220d4d7: mov ecx, edx
    rcx = t49;

    // 0x14220d4d9: shr r12, cl
    r12 = t50;

    // 0x14220d4dc: xor r12, r14
    r12 = t51;

    // 0x14220d4df: imul r12, rbx
    r12 = t52;

    // 0x14220d4e3: mov ebx, edi
    rbx = t44;

    // 0x14220d4e7: xor r12, r10
    r12 = t53;

    // 0x14220d4f6: xor rdx, r12
    rdx = t54;

    // 0x14220d500: sete cl
    rcx = t55;

    // 0x14220d503: mov esi, ecx
    rsi = t56;

    // 0x14220d512: mov rdi, r15
    rdi = v4755;

    // 0x14220d51c: mov rdx, r15
    rdx = v4755;

    // 0x14220d51f: xor rdx, r14
    rdx = t57;

    // 0x14220d522: imul rdx, r14
    rdx = t58;

    // 0x14220d526: mov r15, rdx
    r15 = v5114;

    // 0x14220d529: shr r15, 0x3c
    r15 = t59;

    // 0x14220d52d: mov r12, rdx
    r12 = v5114;

    // 0x14220d532: shr r12, cl
    r12 = t60;

    // 0x14220d535: mov ecx, r15d
    rcx = t61;

    // 0x14220d538: shr r12, cl
    r12 = t62;

    // 0x14220d53b: xor r12, rdx
    r12 = t63;

    // 0x14220d53e: imul r12, r14
    r12 = t64;

    // 0x14220d542: xor r12, r10
    r12 = t65;

    // 0x14220d54f: xor rcx, r12
    rcx = t66;

    // 0x14220d55e: sete dl
    rdx = t67;

    // 0x14220d564: mov ecx, esi
    rcx = t56;

    // 0x14220d566: and ecx, edx
    rcx = t68;

    // 0x14220d56a: mov rsi, rcx
    rsi = v5207;

    // 0x14220d57b: mov r14, rdi
    r14 = v5092;

    // 0x14220d57e: xor r14, rbx
    r14 = t69;

    // 0x14220d581: imul r14, rbx
    r14 = t70;

    // 0x14220d585: mov rdx, r14
    rdx = v5238;

    // 0x14220d588: shr rdx, 0x3c
    rdx = t71;

    // 0x14220d58c: mov rdi, r14
    rdi = v5238;

    // 0x14220d591: shr rdi, cl
    rdi = t72;

    // 0x14220d594: mov ecx, edx
    rcx = t73;

    // 0x14220d596: shr rdi, cl
    rdi = t74;

    // 0x14220d599: xor rdi, r14
    rdi = t75;

    // 0x14220d59c: imul rdi, rbx
    rdi = t76;

    // 0x14220d5a0: xor rdi, r10
    rdi = t77;

    // 0x14220d5aa: add r9, r8
    r9 = v4882;

    // 0x14220d5ad: mov rax, rdi
    rax = v5283;

    // 0x14220d5b0: sub rax, r9
    rax = v5309;

    // 0x14220d5bd: add rcx, rax
    rcx = t78;

    // 0x14220d5c4: add rcx, r9
    rcx = v5301;

    // 0x14220d5c7: mov rbx, rcx
    rbx = v5333;

    // 0x14220d5d4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2991;

    // 0x14220d5db: mov r8, rsi
    r8 = v5345;

    // 0x14220d5de: xor r8, r15
    r8 = t79;

    // 0x14220d5e1: imul r8, r15
    r8 = t80;

    // 0x14220d5e5: mov rdx, r8
    rdx = v5356;

    // 0x14220d5e8: shr rdx, 0x3c
    rdx = t81;

    // 0x14220d5ec: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2820;

    // 0x14220d5f6: mov r9, r8
    r9 = v5356;

    // 0x14220d5fb: shr r9, cl
    r9 = t82;

    // 0x14220d5fe: mov ecx, edx
    rcx = t83;

    // 0x14220d600: shr r9, cl
    r9 = t84;

    // 0x14220d603: xor r9, r8
    r9 = t85;

    // 0x14220d610: mov r14, rsi
    r14 = v5345;

    // 0x14220d613: mov r12, rsi
    r12 = v5345;

    // 0x14220d616: xor r14, r10
    r14 = t86;

    // 0x14220d619: imul r14, r10
    r14 = t87;

    // 0x14220d61d: mov rdx, r14
    rdx = v5429;

    // 0x14220d620: shr rdx, 0x3c
    rdx = t88;

    // 0x14220d624: mov r8, r14
    r8 = v5429;

    // 0x14220d629: shr r8, cl
    r8 = t89;

    // 0x14220d62c: mov ecx, edx
    rcx = t90;

    // 0x14220d62e: shr r8, cl
    r8 = t91;

    // 0x14220d631: xor r8, r14
    r8 = t92;

    // 0x14220d634: imul r8, r10
    r8 = t93;

    // 0x14220d638: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3320;

    // 0x14220d64e: sub r14, rbx
    r14 = v5485;

    // 0x14220d65c: imul r9, r15
    r9 = t94;

    // 0x14220d660: xor r9, r8
    r9 = t95;

    // 0x14220d672: sete dl
    rdx = t96;

    // 0x14220d675: mov edi, edx
    rdi = t97;

    // 0x14220d684: mov r10, r12
    r10 = v5420;

    // 0x14220d687: xor r10, r9
    r10 = t98;

    // 0x14220d68a: imul r10, r9
    r10 = t99;

    // 0x14220d68e: mov rdx, r10
    rdx = v5563;

    // 0x14220d691: shr rdx, 0x3c
    rdx = t100;

    // 0x14220d695: mov r15, r10
    r15 = v5563;

    // 0x14220d69a: shr r15, cl
    r15 = t101;

    // 0x14220d69d: mov ecx, edx
    rcx = t102;

    // 0x14220d69f: shr r15, cl
    r15 = t103;

    // 0x14220d6a2: xor r15, r10
    r15 = t104;

    // 0x14220d6a5: imul r15, r9
    r15 = t105;

    // 0x14220d6a9: mov r9d, edi
    r9 = t97;

    // 0x14220d6af: xor r15, r8
    r15 = t106;

    // 0x14220d6c1: sete dl
    rdx = t107;

    // 0x14220d6c4: mov esi, edx
    rsi = t108;

    // 0x14220d6d3: mov rdi, r12
    rdi = v5420;

    // 0x14220d6d6: mov r15, r12
    r15 = v5420;

    // 0x14220d6d9: xor r15, r10
    r15 = t109;

    // 0x14220d6dc: imul r15, r10
    r15 = t110;

    // 0x14220d6e0: mov rdx, r15
    rdx = v5666;

    // 0x14220d6e3: shr rdx, 0x3c
    rdx = t111;

    // 0x14220d6e7: mov r12, r15
    r12 = v5666;

    // 0x14220d6ec: shr r12, cl
    r12 = t112;

    // 0x14220d6ef: mov ecx, edx
    rcx = t113;

    // 0x14220d6f1: shr r12, cl
    r12 = t114;

    // 0x14220d702: xor r12, r15
    r12 = t115;

    // 0x14220d705: imul r12, r10
    r12 = t116;

    // 0x14220d709: xor r12, r8
    r12 = t117;

    // 0x14220d71e: sete dl
    rdx = t118;

    // 0x14220d724: mov ecx, esi
    rcx = t108;

    // 0x14220d726: and ecx, edx
    rcx = t119;

    // 0x14220d72b: mov r12, rcx
    r12 = v5762;

    // 0x14220d73c: mov r10, rdi
    r10 = v5655;

    // 0x14220d73f: xor r10, r9
    r10 = t120;

    // 0x14220d742: imul r10, r9
    r10 = t121;

    // 0x14220d746: mov rdx, r10
    rdx = v5793;

    // 0x14220d749: shr rdx, 0x3c
    rdx = t122;

    // 0x14220d74d: mov rsi, r10
    rsi = v5793;

    // 0x14220d752: shr rsi, cl
    rsi = t123;

    // 0x14220d755: mov ecx, edx
    rcx = t124;

    // 0x14220d757: shr rsi, cl
    rsi = t125;

    // 0x14220d75a: xor rsi, r10
    rsi = t126;

    // 0x14220d75d: imul rsi, r9
    rsi = t127;

    // 0x14220d761: xor rsi, r8
    rsi = t128;

    // 0x14220d76b: mov rax, rsi
    rax = v5838;

    // 0x14220d76e: mov rsi, rbx
    rsi = v5341;

    // 0x14220d775: sub rax, rbx
    rax = v5856;

    // 0x14220d778: sub rax, r14
    rax = v5871;

    // 0x14220d785: add rbx, rax
    rbx = t129;

    // 0x14220d788: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3158;

    // 0x14220d792: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2820;

    // 0x14220d7a3: mov r15, qword ptr [rbp - 0x48]
    r15 = v3032;

    // 0x14220d7a7: mov r9, r15
    r9 = v5912;

    // 0x14220d7aa: xor r9, r8
    r9 = v5910;

    // 0x14220d7b1: mov rax, r9
    rax = v5923;

    // 0x14220d7c1: mov r11, r9
    r11 = v5923;

    // 0x14220d7c4: mov rdi, rcx
    rdi = v5947;

    // 0x14220d7e0: mov r9, r15
    r9 = v5912;

    // 0x14220d7e3: xor r9, r8
    r9 = v5986;

    // 0x14220d7ea: mov rax, r9
    rax = v5997;

    // 0x14220d7f1: mov r10, r9
    r10 = v5997;

    // 0x14220d80d: add r8, rsi
    r8 = v5858;

    // 0x14220d81a: sub r9, r8
    r9 = v6055;

    // 0x14220d844: mov r13, r15
    r13 = v5912;

    // 0x14220d847: mov r11, r15
    r11 = v5912;

    // 0x14220d854: xor r11, rsi
    r11 = v6121;

    // 0x14220d85b: mov rax, r11
    rax = v6130;

    // 0x14220d862: mov r15, r11
    r15 = v6130;

    // 0x14220d86c: shr r15, cl
    r15 = v6147;

    // 0x14220d8a1: mov rax, r13
    rax = v6117;

    // 0x14220d8a4: mov rsi, r13
    rsi = v6117;

    // 0x14220d8a7: xor rax, r15
    rax = v6218;

    // 0x14220d8ae: mov rdx, rax
    rdx = v6231;

    // 0x14220d8b5: mov r13, rax
    r13 = v6231;

    // 0x14220d8f1: xor rsi, rdx
    rsi = v6310;

    // 0x14220d8f8: mov rax, rsi
    rax = v6319;

    // 0x14220d8ff: mov r13, rsi
    r13 = v6319;

    // 0x14220d919: mov rax, r13
    rax = v6370;

    // 0x14220d91c: sub rax, qword ptr [rbp - 0x18]
    rax = v6377;

    // 0x14220d920: sub rax, r14
    rax = v6379;

    // 0x14220d923: sub rax, rbx
    rax = v6387;

    // 0x14220d926: sub rax, r9
    rax = v6395;

    // 0x14220d936: add r8, qword ptr [rbp - 0xc0]
    r8 = v2792;

    // 0x14220d93d: add r8, r9
    r8 = v6421;

    // 0x14220d951: add rax, rcx
    rax = v6439;

    // 0x14220d958: mov r15, qword ptr [rbp - 0x28]
    r15 = v2805;

    // 0x14220d95c: mov rax, qword ptr [rbp - 0x20]
    rax = v2978;

    // 0x14220d960: sub r15, rax
    r15 = t130;

    // 0x14220d963: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4725;

    // 0x14220d96b: add rax, rcx
    rax = v6472;

    // 0x14220d96e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5207;

    // 0x14220d972: mov r14, qword ptr [rbp - 0x90]
    r14 = v4901;

    // 0x14220d979: or rdx, r14
    rdx = v6498;

    // 0x14220d97c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4755;

    // 0x14220d983: sub rsi, rax
    rsi = t131;

    // 0x14220d98a: add rcx, rsi
    rcx = v6517;

    // 0x14220d98d: mov rdi, rsi
    rdi = v6517;

    // 0x14220d990: sub r15, rcx
    r15 = v6474;

    // 0x14220d993: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3471;

    // 0x14220d99d: add rsi, rax
    rsi = v6488;

    // 0x14220d9a0: sub rdx, rdi
    rdx = v6541;

    // 0x14220d9a3: mov rax, qword ptr [rbp - 0x30]
    rax = v5762;

    // 0x14220d9a7: or rax, qword ptr [rbp - 0x38]
    rax = v5495;

    // 0x14220d9af: mov r8, r15
    r8 = v6531;

    // 0x14220d9b6: add rsi, r8
    rsi = v6549;

    // 0x14220d9b9: sub rdx, r8
    rdx = v6557;

    // 0x14220d9bc: sub r15, r8
    r15 = v6531;

    // 0x14220d9c4: add rsi, rdx
    rsi = v6591;

    // 0x14220d9c7: mov rax, r15
    rax = v6607;

    // 0x14220d9ca: sub rax, rdx
    rax = v6627;

    // 0x14220d9d1: add rax, rsi
    rax = v6619;

    // 0x14220d9d8: mov rax, qword ptr [rbp - 0x128]
    rax = v3141;

    // 0x14220d9df: mov rsi, rax
    rsi = v6660;

    // 0x14220d9ff: and r9, r10
    r9 = v6684;

    // 0x14220da1b: or rdx, rax
    rdx = v6718;

    // 0x14220da23: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2965;

    // 0x14220da27: sub rdi, rdx
    rdi = v6767;

    // 0x14220da30: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2839;

    // 0x14220da37: or rcx, rsi
    rcx = v6786;

    // 0x14220da3a: or rcx, r12
    rcx = v6788;

    // 0x14220da3d: imul rdi, rcx
    rdi = v6769;

    // 0x14220da41: add rdi, rdx
    rdi = v6802;

    // 0x14220da48: mov rax, qword ptr [rbp - 0x60]
    rax = v3019;

    // 0x14220da4c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4020;

    // 0x14220da53: sub rax, rdx
    rax = v6825;

    // 0x14220da56: imul rax, rcx
    rax = v6829;

    // 0x14220da5a: add rax, rdx
    rax = v6837;

    // 0x14220da7d: mov r11, qword ptr [rbp - 0x48]
    r11 = v3032;

    // 0x14220daa1: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3997;

    // 0x14220daab: mov rbx, r11
    rbx = v6888;

    // 0x14220dab3: add rdi, rbx
    rdi = v6886;

    // 0x14220dabd: add rbx, r8
    rbx = v6918;

    // 0x14220dac0: sub r11, rbx
    r11 = v6888;

    // 0x14220dac9: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3285;

    // 0x14220dad6: add rdi, r8
    rdi = v6902;

    // 0x14220dad9: sub r9, r8
    r9 = v6938;

    // 0x14220dadc: sub r10, r8
    r10 = v6946;

    // 0x14220dadf: sub rbx, r8
    rbx = v6956;

    // 0x14220dae2: sub rdx, r8
    rdx = v6964;

    // 0x14220dae5: mov r14, qword ptr [rbp - 0x40]
    r14 = v5207;

    // 0x14220daed: add rdi, r9
    rdi = v6972;

    // 0x14220daf0: sub r10, r9
    r10 = v6988;

    // 0x14220daf3: sub r11, r9
    r11 = v6930;

    // 0x14220daf6: sub rbx, r9
    rbx = v6996;

    // 0x14220daf9: sub rdx, r9
    rdx = v7004;

    // 0x14220dafc: mov r9, qword ptr [rbp - 0x38]
    r9 = v5495;

    // 0x14220db04: add rdi, r10
    rdi = v7018;

    // 0x14220db07: sub r11, r10
    r11 = v7034;

    // 0x14220db0a: sub rbx, r10
    rbx = v7042;

    // 0x14220db0d: sub rdx, r10
    rdx = v7050;

    // 0x14220db10: mov r10, qword ptr [rbp - 0x30]
    r10 = v5762;

    // 0x14220db18: add rdi, r11
    rdi = v7064;

    // 0x14220db1b: sub rbx, r11
    rbx = v7080;

    // 0x14220db1e: sub rdx, r11
    rdx = v7088;

    // 0x14220db21: mov r15, qword ptr [rbp - 0x10]
    r15 = v6065;

    // 0x14220db29: add rdi, rbx
    rdi = v7102;

    // 0x14220db2c: sub rdx, rbx
    rdx = v7118;

    // 0x14220db33: add rdx, rdi
    rdx = v7132;

    // 0x14220db36: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3045;

    // 0x14220db3d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3471;

    // 0x14220db44: sub rdi, r8
    rdi = v7160;

    // 0x14220db47: imul rdi, rcx
    rdi = v7164;

    // 0x14220db4b: add rdi, r8
    rdi = v7172;

    // 0x14220db4e: mov rcx, rdi
    rcx = v7176;

    // 0x14220db51: mov r8, qword ptr [rbp - 0x150]
    r8 = v3058;

    // 0x14220db58: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2991;

    // 0x14220db5f: sub r8, rbx
    r8 = t132;

    // 0x14220db62: mov r11, qword ptr [rbp - 0x140]
    r11 = v3369;

    // 0x14220db69: or rsi, r11
    rsi = v7198;

    // 0x14220db6c: mov rdi, rsi
    rdi = v7200;

    // 0x14220db6f: or rdi, r9
    rdi = v7207;

    // 0x14220db72: or rdi, r15
    rdi = v7209;

    // 0x14220db75: or rdi, r10
    rdi = v7216;

    // 0x14220db78: or rdi, r12
    rdi = v7223;

    // 0x14220db82: or rdi, r14
    rdi = v7230;

    // 0x14220db85: imul rdi, r8
    rdi = v7190;

    // 0x14220db89: add rdi, rbx
    rdi = t133;

    // 0x14220db8c: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5168;

    // 0x14220db93: or rbx, qword ptr [rbp - 0xe8]
    rbx = t134;

    // 0x14220dba8: mov r10, qword ptr [rbp - 0x158]
    r10 = v2871;

    // 0x14220dbaf: imul r9, r10
    r9 = t135;

    // 0x14220dbb3: or rbx, qword ptr [rbp - 0x100]
    rbx = t136;

    // 0x14220dbba: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2673;

    // 0x14220dbc1: mov rax, qword ptr [rbp - 0x18]
    rax = v6451;

    // 0x14220dbc8: mov rax, qword ptr [rbp - 0x28]
    rax = v6641;

    // 0x14220dbd0: mov rax, qword ptr [rbp - 0x58]
    rax = v6806;

    // 0x14220dbd8: mov rax, qword ptr [rbp - 0x60]
    rax = v6841;

    // 0x14220dbf8: setne dl
    rdx = t137;

    // 0x14220dbfb: mov rax, r11
    rax = v7198;

    // 0x14220dbfe: or al, dl
    rax = t138;

    // 0x14220dc00: movzx edx, al
    rdx = t139;

    // 0x14220dc03: and esi, edx
    rsi = t140;

    // 0x14220dc05: or rsi, qword ptr [rbp - 0x20]
    rsi = v7396;

    // 0x14220dc09: mov rdx, r10
    rdx = v7280;

    // 0x14220dc0c: imul rsi, r10
    rsi = t141;

    // 0x14220dc10: mov rcx, rsi
    rcx = v7412;

    // 0x14220dc1d: imul rcx, rdi
    rcx = t142;

    // 0x14220dc21: add rcx, r9
    rcx = t143;

    // 0x14220dc24: imul rsi, r8
    rsi = t144;

    // 0x14220dc28: imul rdx, rdi
    rdx = t145;

    // 0x14220dc2c: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3071;

    // 0x14220dc33: add rdi, rsi
    rdi = t146;

    // 0x14220dc36: add rdx, rsi
    rdx = t147;

    // 0x14220dc3d: add rcx, rdi
    rcx = v7424;

    // 0x14220dc40: sub rdx, rdi
    rdx = v7450;

    // 0x14220dc47: add rdx, rcx
    rdx = v7462;

    // 0x14220dc51: mov r15, rbx
    r15 = v7293;

    // 0x14220dc5e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2792;

    // 0x14220dc68: add rcx, qword ptr [rbp - 0xf0]
    rcx = t148;

    // 0x14220dc6f: mov edx, dword ptr [rbp - 0x7c]
    rdx = t149;

    // 0x14220dc78: mov r12d, dword ptr [rbp - 0x84]
    r12 = t150;

    // 0x14220dc7f: and r12d, dword ptr [rbp - 0x80]
    r12 = t151;

    // 0x14220dc86: mov edx, dword ptr [rbp - 0x70]
    rdx = t152;

    // 0x14220dc8f: mov r14d, dword ptr [rbp - 0x78]
    r14 = t153;

    // 0x14220dc93: and r14d, dword ptr [rbp - 0x74]
    r14 = t154;

    // 0x14220dca7: add rdx, qword ptr [rbp - 0xd8]
    rdx = t155;

    // 0x14220dcdc: mov r8d, ecx
    r8 = t156;

    // 0x14220dcdf: sub r8d, edi
    r8 = t157;

    // 0x14220dcf2: mov r13, qword ptr [rbp - 0x38]
    r13 = v5495;

    // 0x14220dcfa: mov ebx, edx
    rbx = t158;

    // 0x14220dcfc: sub ebx, r8d
    rbx = t159;

    // 0x14220dd08: sub ebx, r9d
    rbx = t159;

    // 0x14220dd2a: shr rcx, 0x20
    rcx = t160;

    // 0x14220dd2e: sub ecx, edi
    rcx = t161;

    // 0x14220dd41: shr rdx, 0x20
    rdx = t162;

    // 0x14220dd45: sub edx, ecx
    rdx = t163;

    // 0x14220dd47: sub edx, edi
    rdx = t163;

    // 0x14220dda1: mov rax, qword ptr [rbp - 0x50]
    rax = v4725;

    // 0x14220ddc1: add rdx, rsi
    rdx = v7973;

    // 0x14220ddcc: sub rsi, rdx
    rsi = v7969;

    // 0x14220ddd9: add rdi, rsi
    rdi = v7995;

    // 0x14220dde1: sub rsi, rdi
    rsi = v7987;

    // 0x14220ddee: add r8, rsi
    r8 = v8017;

    // 0x14220ddf5: sub rsi, r8
    rsi = v8009;

    // 0x14220de02: add r9, rsi
    r9 = v8039;

    // 0x14220de0a: sub rsi, r9
    rsi = v8031;

    // 0x14220de17: add r10, rsi
    r10 = v8061;

    // 0x14220de1f: sub rsi, r10
    rsi = v8053;

    // 0x14220de2c: add r11, rsi
    r11 = v8083;

    // 0x14220de37: add rcx, qword ptr [rbp - 0xb8]
    rcx = v3006;

    // 0x14220de3e: add rcx, rdx
    rcx = v8097;

    // 0x14220de41: add rcx, rdi
    rcx = v8105;

    // 0x14220de44: add rcx, r8
    rcx = v8113;

    // 0x14220de47: add rcx, r9
    rcx = v8121;

    // 0x14220de4a: add rcx, r10
    rcx = v8129;

    // 0x14220de4d: add rcx, r11
    rcx = v8137;

    // 0x14220de61: mov r12, r15
    r12 = v7501;

    // 0x14220de6b: pop rbp
    rbp = v2057;

    // 0x14043e2cb: mov rsp, r12
    rsp = v8171;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7308;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7321;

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
    r9 = v7334;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7152;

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
    rbx = v7184;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7259;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7482;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043e2db: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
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
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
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

    // 0x140467d79: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14168c3ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14168c3df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14220cd94: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14220cda3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x35;
    *(uint8_t*)0x7fff001fed76 = 0xa7;
    *(uint8_t*)0x7fff001fed75 = 0x92;
    *(uint8_t*)0x7fff001fed74 = 0x56;
    *(uint8_t*)0x7fff001fed73 = 0x9d;
    *(uint8_t*)0x7fff001fed72 = 0x3a;
    *(uint8_t*)0x7fff001fed71 = 0x57;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x14220cdaf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t248;
    *(uint8_t*)0x7fff001fee0e = t249;
    *(uint8_t*)0x7fff001fee0d = t250;
    *(uint8_t*)0x7fff001fee0c = t251;
    *(uint8_t*)0x7fff001fee0b = t252;
    *(uint8_t*)0x7fff001fee0a = t253;
    *(uint8_t*)0x7fff001fee09 = t254;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x14220cdcf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6f981cbd2aacde5f;

    // 0x14220cdd5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2839;

    // 0x14220cde9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6f981cbd2aacde60;

    // 0x14220cdf8: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t255;
    *(uint8_t*)0x7fff001fecde = t256;
    *(uint8_t*)0x7fff001fecdd = t257;
    *(uint8_t*)0x7fff001fecdc = t258;
    *(uint8_t*)0x7fff001fecdb = t259;
    *(uint8_t*)0x7fff001fecda = t260;
    *(uint8_t*)0x7fff001fecd9 = t261;
    *(uint64_t*)0x7fff001fecd8 = v2871;

    // 0x14220ce52: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14220ce5e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t262;
    *(uint8_t*)0x7fff001fedde = t263;
    *(uint8_t*)0x7fff001feddd = t264;
    *(uint8_t*)0x7fff001feddc = t265;
    *(uint8_t*)0x7fff001feddb = t266;
    *(uint8_t*)0x7fff001fedda = t267;
    *(uint8_t*)0x7fff001fedd9 = t268;
    *(uint64_t*)0x7fff001fedd8 = v2965;

    // 0x14220ce67: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2978;

    // 0x14220ce73: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t269;
    *(uint8_t*)0x7fff001fed8e = t270;
    *(uint8_t*)0x7fff001fed8d = t271;
    *(uint8_t*)0x7fff001fed8c = t272;
    *(uint8_t*)0x7fff001fed8b = t273;
    *(uint8_t*)0x7fff001fed8a = t274;
    *(uint8_t*)0x7fff001fed89 = t275;
    *(uint64_t*)0x7fff001fed88 = v2991;

    // 0x14220ce8a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3006;

    // 0x14220ce99: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t276;
    *(uint8_t*)0x7fff001fedd6 = t277;
    *(uint8_t*)0x7fff001fedd5 = t278;
    *(uint8_t*)0x7fff001fedd4 = t279;
    *(uint8_t*)0x7fff001fedd3 = t280;
    *(uint8_t*)0x7fff001fedd2 = t281;
    *(uint8_t*)0x7fff001fedd1 = t282;
    *(uint64_t*)0x7fff001fedd0 = v3019;

    // 0x14220cea5: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3032;

    // 0x14220ceb1: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t283;
    *(uint8_t*)0x7fff001fecee = t284;
    *(uint8_t*)0x7fff001feced = t285;
    *(uint8_t*)0x7fff001fecec = t286;
    *(uint8_t*)0x7fff001feceb = t287;
    *(uint8_t*)0x7fff001fecea = t288;
    *(uint8_t*)0x7fff001fece9 = t289;
    *(uint64_t*)0x7fff001fece8 = v3045;

    // 0x14220cec0: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t290;
    *(uint8_t*)0x7fff001fece6 = t291;
    *(uint8_t*)0x7fff001fece5 = t292;
    *(uint8_t*)0x7fff001fece4 = t293;
    *(uint8_t*)0x7fff001fece3 = t294;
    *(uint8_t*)0x7fff001fece2 = t295;
    *(uint8_t*)0x7fff001fece1 = t296;
    *(uint64_t*)0x7fff001fece0 = v3058;

    // 0x14220cecb: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t297;
    *(uint8_t*)0x7fff001fecd6 = t298;
    *(uint8_t*)0x7fff001fecd5 = t299;
    *(uint8_t*)0x7fff001fecd4 = t300;
    *(uint8_t*)0x7fff001fecd3 = t301;
    *(uint8_t*)0x7fff001fecd2 = t302;
    *(uint8_t*)0x7fff001fecd1 = t303;
    *(uint64_t*)0x7fff001fecd0 = v3071;

    // 0x14220cf0a: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3141;

    // 0x14220cf35: mov qword ptr [r11 + rdx], rcx
    *(uint8_t*)0x7fff001feccf = t304;
    *(uint8_t*)0x7fff001fecce = t305;
    *(uint8_t*)0x7fff001feccd = t306;
    *(uint8_t*)0x7fff001feccc = t307;
    *(uint8_t*)0x7fff001feccb = t308;
    *(uint8_t*)0x7fff001fecca = t309;
    *(uint8_t*)0x7fff001fecc9 = t310;
    *(uint64_t*)0x7fff001fecc8 = v3179;

    // 0x14220cf8c: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3285;

    // 0x14220cfa0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8a10d240b6840766;

    // 0x14220cfa7: mov qword ptr [rbx + rdx], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3285;

    // 0x14220cfb7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdf7c31dcd8cc572;

    // 0x14220cfca: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdf7c31dcd8cc571;

    // 0x14220cfd0: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3369;

    // 0x14220cfdd: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3320;

    // 0x14220d07e: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x14220d0e3: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3158;

    // 0x14220d186: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220d18e: cmp r9d, 0xc390835
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220d1d4: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3471;

    // 0x14220d1e5: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4020;

    // 0x14220d1f8: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220d221: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220d22a: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220d24f: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4233;

    // 0x14220d25c: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x6c;
    *(uint8_t*)0x7fff001fed16 = 0xa9;
    *(uint8_t*)0x7fff001fed15 = 0xea;
    *(uint8_t*)0x7fff001fed14 = 0x81;
    *(uint8_t*)0x7fff001fed13 = 0x87;
    *(uint8_t*)0x7fff001fed12 = 0x21;
    *(uint8_t*)0x7fff001fed11 = 0x6;
    *(uint64_t*)0x7fff001fed10 = v3997;

    // 0x14220d3dc: cmp r15, rax
    *(bytes<0>*)<sym> = 0x94d15c34814a4f4;

    // 0x14220d3ec: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4725;

    // 0x14220d42b: mov ecx, edx
    *(bytes<0>*)<sym> = t311;

    // 0x14220d45a: mov ecx, edx
    *(bytes<0>*)<sym> = t312;

    // 0x14220d46f: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4278;

    // 0x14220d478: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4901;

    // 0x14220d4a2: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t313;
    *(uint8_t*)0x7fff001fed36 = t314;
    *(uint8_t*)0x7fff001fed35 = t315;
    *(uint8_t*)0x7fff001fed34 = t316;
    *(uint8_t*)0x7fff001fed33 = t317;
    *(uint8_t*)0x7fff001fed32 = t318;
    *(uint8_t*)0x7fff001fed31 = t319;
    *(uint64_t*)0x7fff001fed30 = v4949;

    // 0x14220d4ac: mov edi, ecx
    *(bytes<0>*)<sym> = t320;

    // 0x14220d4ae: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t321;
    *(uint32_t*)0x7fff001fedac = t320;

    // 0x14220d4d7: mov ecx, edx
    *(bytes<0>*)<sym> = t322;

    // 0x14220d4f9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t323;
    *(uint8_t*)0x7fff001fed4e = t324;
    *(uint8_t*)0x7fff001fed4d = t325;
    *(uint8_t*)0x7fff001fed4c = t326;
    *(uint8_t*)0x7fff001fed4b = t327;
    *(uint8_t*)0x7fff001fed4a = t328;
    *(uint8_t*)0x7fff001fed49 = t329;
    *(uint64_t*)0x7fff001fed48 = v5060;

    // 0x14220d503: mov esi, ecx
    *(bytes<0>*)<sym> = t330;

    // 0x14220d505: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = t331;
    *(uint32_t*)0x7fff001fedb0 = t330;

    // 0x14220d515: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t332;
    *(uint8_t*)0x7fff001fed66 = t333;
    *(uint8_t*)0x7fff001fed65 = t334;
    *(uint8_t*)0x7fff001fed64 = t335;
    *(uint8_t*)0x7fff001fed63 = t336;
    *(uint8_t*)0x7fff001fed62 = t337;
    *(uint8_t*)0x7fff001fed61 = t338;
    *(uint64_t*)0x7fff001fed60 = v4755;

    // 0x14220d535: mov ecx, r15d
    *(bytes<0>*)<sym> = t339;

    // 0x14220d552: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t340;
    *(uint8_t*)0x7fff001fed56 = t341;
    *(uint8_t*)0x7fff001fed55 = t342;
    *(uint8_t*)0x7fff001fed54 = t343;
    *(uint8_t*)0x7fff001fed53 = t344;
    *(uint8_t*)0x7fff001fed52 = t345;
    *(uint8_t*)0x7fff001fed51 = t346;
    *(uint64_t*)0x7fff001fed50 = v5168;

    // 0x14220d561: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t347;
    *(uint32_t*)0x7fff001fedb4 = t348;

    // 0x14220d566: and ecx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x14220d56d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5207;

    // 0x14220d594: mov ecx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x14220d5a3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t351;
    *(uint8_t*)0x7fff001fed46 = t352;
    *(uint8_t*)0x7fff001fed45 = t353;
    *(uint8_t*)0x7fff001fed44 = t354;
    *(uint8_t*)0x7fff001fed43 = t355;
    *(uint8_t*)0x7fff001fed42 = t356;
    *(uint8_t*)0x7fff001fed41 = t357;
    *(uint64_t*)0x7fff001fed40 = v5283;

    // 0x14220d5fe: mov ecx, edx
    *(bytes<0>*)<sym> = t358;

    // 0x14220d62c: mov ecx, edx
    *(bytes<0>*)<sym> = t359;

    // 0x14220d654: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5495;

    // 0x14220d66f: cmp r9, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x14220d675: mov edi, edx
    *(bytes<0>*)<sym> = t361;

    // 0x14220d677: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = t362;
    *(uint32_t*)0x7fff001fedb8 = t361;

    // 0x14220d69d: mov ecx, edx
    *(bytes<0>*)<sym> = t363;

    // 0x14220d6be: cmp r15, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x14220d6c4: mov esi, edx
    *(bytes<0>*)<sym> = t365;

    // 0x14220d6c6: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t366;
    *(uint32_t*)0x7fff001fedbc = t365;

    // 0x14220d6ef: mov ecx, edx
    *(bytes<0>*)<sym> = t367;

    // 0x14220d6fe: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001ff00f = 0x6c;
    *(uint8_t*)0x7fff001ff00e = 0xa9;
    *(uint8_t*)0x7fff001ff00d = 0xea;
    *(uint8_t*)0x7fff001ff00c = 0x81;
    *(uint8_t*)0x7fff001ff00b = 0x87;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x6;
    *(uint64_t*)0x7fff001ff008 = v4337;

    // 0x14220d716: cmp r12, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x14220d721: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t369;
    *(uint32_t*)0x7fff001fedc0 = t370;

    // 0x14220d726: and ecx, edx
    *(bytes<0>*)<sym> = t371;

    // 0x14220d72e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5762;

    // 0x14220d755: mov ecx, edx
    *(bytes<0>*)<sym> = t372;

    // 0x14220d764: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t373;
    *(uint8_t*)0x7fff001fed5e = t374;
    *(uint8_t*)0x7fff001fed5d = t375;
    *(uint8_t*)0x7fff001fed5c = t376;
    *(uint8_t*)0x7fff001fed5b = t377;
    *(uint8_t*)0x7fff001fed5a = t378;
    *(uint8_t*)0x7fff001fed59 = t379;
    *(uint64_t*)0x7fff001fed58 = v5838;

    // 0x14220d771: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5341;

    // 0x14220d7b8: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xdb;

    // 0x14220d821: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6065;

    // 0x14220d838: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9605a6b8ed93234a;

    // 0x14220d841: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x14220d88b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x52b7a5d14fcbc422;

    // 0x14220d894: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14220d8d6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5c1ef2a0acb7b106;

    // 0x14220d8e1: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x14220d954: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x21;
    *(uint8_t*)0x7fff001fee1e = 0xb9;
    *(uint8_t*)0x7fff001fee1d = 0xa2;
    *(uint8_t*)0x7fff001fee1c = 0xe8;
    *(uint8_t*)0x7fff001fee1b = 0x5f;
    *(uint8_t*)0x7fff001fee1a = 0xf5;
    *(uint8_t*)0x7fff001fee19 = 0x86;
    *(uint64_t*)0x7fff001fee18 = v6451;

    // 0x14220d9ab: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6567;

    // 0x14220d9d4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v6641;

    // 0x14220da04: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14220da0f: cmp r9, rax
    *(bytes<0>*)<sym> = v6686;

    // 0x14220da44: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t380;
    *(uint8_t*)0x7fff001fedde = t381;
    *(uint8_t*)0x7fff001feddd = t382;
    *(uint8_t*)0x7fff001feddc = t383;
    *(uint8_t*)0x7fff001feddb = t384;
    *(uint8_t*)0x7fff001fedda = t385;
    *(uint8_t*)0x7fff001fedd9 = t386;
    *(uint64_t*)0x7fff001fedd8 = v6806;

    // 0x14220da5d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t387;
    *(uint8_t*)0x7fff001fedd6 = t388;
    *(uint8_t*)0x7fff001fedd5 = t389;
    *(uint8_t*)0x7fff001fedd4 = t390;
    *(uint8_t*)0x7fff001fedd3 = t391;
    *(uint8_t*)0x7fff001fedd2 = t392;
    *(uint8_t*)0x7fff001fedd1 = t393;
    *(uint64_t*)0x7fff001fedd0 = v6841;

    // 0x14220db7b: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6352;

    // 0x14220dbc5: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = 0x21;
    *(uint8_t*)0x7fff001fee46 = 0xb9;
    *(uint8_t*)0x7fff001fee45 = 0xa2;
    *(uint8_t*)0x7fff001fee44 = 0xe8;
    *(uint8_t*)0x7fff001fee43 = 0x5f;
    *(uint8_t*)0x7fff001fee42 = 0xf5;
    *(uint8_t*)0x7fff001fee41 = 0x86;
    *(uint64_t*)0x7fff001fee40 = v7295;

    // 0x14220dbcc: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v7308;

    // 0x14220dbd4: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
    *(uint64_t*)0x7fff001fee70 = v7321;

    // 0x14220dbdc: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t401;
    *(uint8_t*)0x7fff001fef2e = t402;
    *(uint8_t*)0x7fff001fef2d = t403;
    *(uint8_t*)0x7fff001fef2c = t404;
    *(uint8_t*)0x7fff001fef2b = t405;
    *(uint8_t*)0x7fff001fef2a = t406;
    *(uint8_t*)0x7fff001fef29 = t407;
    *(uint64_t*)0x7fff001fef28 = v7334;

    // 0x14220dbe3: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x6c;
    *(uint8_t*)0x7fff001fef36 = 0xa9;
    *(uint8_t*)0x7fff001fef35 = 0xea;
    *(uint8_t*)0x7fff001fef34 = 0x81;
    *(uint8_t*)0x7fff001fef33 = 0x87;
    *(uint8_t*)0x7fff001fef32 = 0x21;
    *(uint8_t*)0x7fff001fef31 = 0x6;
    *(uint64_t*)0x7fff001fef30 = v7152;

    // 0x14220dbea: mov qword ptr [rbx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v7184;

    // 0x14220dbf1: mov qword ptr [rbx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
    *(uint64_t*)0x7fff001fef98 = v7259;

    // 0x14220dc00: movzx edx, al
    *(bytes<0>*)<sym> = t422;
    *(bytes<0>*)<sym> = t423;

    // 0x14220dc03: and esi, edx
    *(bytes<0>*)<sym> = t424;

    // 0x14220dc4a: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v7482;

    // 0x14220dc6f: mov edx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t348;

    // 0x14220dc78: mov r12d, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t320;

    // 0x14220dc7f: and r12d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t432;

    // 0x14220dc86: mov edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t370;

    // 0x14220dc8f: mov r14d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t361;

    // 0x14220dc93: and r14d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t433;

    // 0x14220dcdc: mov r8d, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14220dcdf: sub r8d, edi
    *(bytes<0>*)<sym> = t435;

    // 0x14220dcfa: mov ebx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x14220dcfc: sub ebx, r8d
    *(bytes<0>*)<sym> = t437;

    // 0x14220dd1f: mov dword ptr [r15 + 0x198], r10d
    *(uint8_t*)0x7fff001fefdb = 0x31;
    *(uint8_t*)0x7fff001fefda = 0x83;
    *(uint8_t*)0x7fff001fefd9 = 0x32;
    *(uint32_t*)0x7fff001fefd8 = 0x318332b5;

    // 0x14220dd2e: sub ecx, edi
    *(bytes<0>*)<sym> = t438;

    // 0x14220dd45: sub edx, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x14220dd60: mov dword ptr [r15 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = 0x53;
    *(uint8_t*)0x7fff001fefde = 0xfb;
    *(uint8_t*)0x7fff001fefdd = 0x6b;
    *(uint8_t*)0x7fff001fefdc = 0x19;
    *(uint32_t*)0x7fff001fefdc = 0x53fb6b19;

    // 0x14220dd67: mov dword ptr [r15 + 0x1a0], 0x4ed57412
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0xd5;
    *(uint8_t*)0x7fff001fefe1 = 0x74;
    *(uint8_t*)0x7fff001fefe0 = 0x12;
    *(uint32_t*)0x7fff001fefe0 = 0x4ed57412;

    // 0x14220dd7c: mov qword ptr [r15 + 0x1a4], rcx
    *(uint8_t*)0x7fff001fefeb = 0x27;
    *(uint8_t*)0x7fff001fefea = 0x9b;
    *(uint8_t*)0x7fff001fefe9 = 0xa3;
    *(uint8_t*)0x7fff001fefe8 = 0x46;
    *(uint8_t*)0x7fff001fefe7 = 0xfb;
    *(uint8_t*)0x7fff001fefe6 = 0xae;
    *(uint8_t*)0x7fff001fefe5 = 0x12;
    *(uint64_t*)0x7fff001fefe4 = v7925;

    // 0x14220dd90: mov qword ptr [r15 + 0x1ac], rcx
    *(uint8_t*)0x7fff001feff3 = 0xbd;
    *(uint8_t*)0x7fff001feff2 = 0xb1;
    *(uint8_t*)0x7fff001feff1 = 0xad;
    *(uint8_t*)0x7fff001feff0 = 0x3f;
    *(uint8_t*)0x7fff001fefef = 0x17;
    *(uint8_t*)0x7fff001fefee = 0x32;
    *(uint8_t*)0x7fff001fefed = 0xf6;
    *(uint64_t*)0x7fff001fefec = v7940;

    // 0x14043e2ce: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x14043e2d3;

    // 0x14043e2db: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x14043e2df;

    // 0x6ca9ea8187211cf8: add byte ptr [rax], al
    *(uint8_t*)0x6ca9ea81872106a0 = 0x20;
```
