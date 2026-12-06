# Devirtualized pseudocode — chain bdll_1803fc999

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fc999` |
| seed | `0xdee29bec98efedb9` |
| insns_emulated | `4000` |
| expected_insns | `1307` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd795f54806dc5896` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1226 |
| raw mem_writes | 6539 |
| stmts after lifting | 7765 |
| constant-only writes before fold | 6798 |
| constant-only writes after fold  | 6798 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 6139 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xd795f54806dc4408
   rcx = 0xe8
   rdx = 0x88
   r12 = 0x88
   r13 = 0x23847e0d32a8f994
   rsp = 0x7fff001feff8
   rip = 0xd795f54806dc5898
```

## CSE common sub-expressions

```
    t1 = (v2893 - v2870)
    t2 = (v2998 - v2991)
    t3 = (v3008 + v3000)
    t4 = (v2991 + v2870)
    t5 = (v3095 - v2870)
    t6 = (v3097 + v3107)
    t7 = (v3125 - v3088)
    t8 = (v3152 + v3144)
    t9 = (v3203 - v2937)
   t10 = (v2978 + v3205)
   t11 = (v3320 - v3318)
   t12 = (v3322 + v3311)
   t13 = (v3338 + v3330)
   t14 = (v3572 - v3088)
   t15 = (v3587 + v3595)
   t16 = (v3619 + v2870)
   t17 = (v3621 + v3574)
   t18 = (v3709 - v3711)
   t19 = (v3847 + v3853)
   t20 = (v3861 + v3713)
   t21 = (v3883 - v3711)
   t22 = (v3853 + v3885)
   t23 = (v3702 + v3711)
   t24 = (v3956 - v3954)
   t25 = (v3958 - v3088)
   t26 = (v3977 + v4025)
   t27 = (v3597 - v4280)
   t28 = (v4280 + v3629)
   t29 = (v4343 + v4351)
   t30 = (v4343 + v3885)
   t31 = (v4359 - v4355)
   t32 = (v4334 + v3928)
   t33 = (v4375 + v4355)
   t34 = (v4428 + v4420)
   t35 = (v4420 + v4442)
   t36 = (v4444 - v4438)
   t37 = (v4411 + v3954)
   t38 = (v4460 + v4438)
   t39 = (v4506 - v4499)
   t40 = (v4516 + v4508)
   t41 = (v4499 + v3954)
   t42 = (v4581 - v4574)
   t43 = (v4591 + v4583)
   t44 = (v4574 + v3954)
   t45 = (v4649 - v3107)
   t46 = (v4715 + v4651)
   t47 = (v5036 - v4789)
   t48 = (v5046 + v5038)
   t49 = (v4442 - v4789)
   t50 = (v5084 + v5076)
   t51 = (v4789 + v4613)
   t52 = (v5200 - v5191)
   t53 = (v5210 + v5202)
   t54 = (v5191 + v5224)
   t55 = (v5266 - v5259)
   t56 = (v5278 + v5270)
   t57 = (v5259 + v5224)
   t58 = (v5573 + v5571)
   t59 = (v5268 + v5571)
   t60 = (v5899 + v5901)
   t61 = (v5903 + v3164)
   t62 = (v5901 + v5932)
   t63 = (v5936 & v5934)
   t64 = (v5891 - v5986)
   t65 = (v5986 + v5919)
   t66 = (v6034 >> 0x28)
   t67 = zext<?>(v6051)
   t68 = (v6052 << 0x28)
   t69 = (v5938 - v6067)
   t70 = (v6069 + v6060)
   t71 = (v6493 ^ v6489)
   t72 = (v6495 * v6489)
   t73 = (v6506 >> 0x3c)
   t74 = (v6515 >> 0x20)
   t75 = (v6517 >> (zext<64>(extract<7:0>(v6508)) & 0x3f))
   t76 = (v6524 ^ v6502)
   t77 = (v6549 * v6489)
   t78 = (v6562 ^ v6560)
   t79 = (v6564 * v6560)
   t80 = (v6575 >> 0x3c)
   t81 = (v6584 >> 0x20)
   t82 = (v6586 >> (zext<64>(extract<7:0>(v6577)) & 0x3f))
   t83 = (v6593 ^ v6571)
   t84 = (v6600 * v6560)
   t85 = (v6556 ^ v6607)
   t86 = (v6618 ^ v6611)
   t87 = (v6629 ^ v6627)
   t88 = (v6631 * v6627)
   t89 = (v6642 >> 0x3c)
   t90 = (v6651 >> 0x20)
   t91 = (v6653 >> (zext<64>(extract<7:0>(v6644)) & 0x3f))
   t92 = (v6660 ^ v6638)
   t93 = (v6667 * v6627)
   t94 = (v6674 ^ v6607)
   t95 = (v6685 ^ v6678)
   t96 = (v6696 ^ v6694)
   t97 = (v6698 * v6694)
   t98 = (v6709 >> 0x3c)
   t99 = (v6705 >> 0x20)
  t100 = (v6720 >> (zext<64>(extract<7:0>(v6713)) & 0x3f))
  t101 = (v6687 | v6620)
  t102 = (v6727 ^ v6711)
  t103 = (v6741 * v6694)
  t104 = (v6748 ^ v6607)
  t105 = (v6759 ^ v6752)
  t106 = (v6761 | v6734)
  t107 = concat(extract<63:8>(v6620), ((v6777 == 0) ? 0x1 : 0x0))
  t108 = concat(extract<63:8>(v6620), 0x0)
  t109 = (v7068 ^ v7064)
  t110 = (v7070 * v7064)
  t111 = (v7081 >> 0x3c)
  t112 = (v7090 >> 0x20)
  t113 = (v7092 >> (zext<64>(extract<7:0>(v7083)) & 0x3f))
  t114 = (v7099 ^ v7077)
  t115 = (v7115 ^ v7113)
  t116 = (v7117 * v7113)
  t117 = (v7128 >> 0x3c)
  t118 = (v7137 >> 0x20)
  t119 = (v7139 >> (zext<64>(extract<7:0>(v7130)) & 0x3f))
  t120 = (v7106 * v7064)
  t121 = (v7146 ^ v7124)
  t122 = (v7157 * v7113)
  t123 = (v7164 ^ v7153)
  t124 = (v7177 ^ v7175)
  t125 = (v7179 * v7175)
  t126 = (v7190 >> 0x3c)
  t127 = (v7199 >> 0x20)
  t128 = (v7201 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
  t129 = (v7215 ^ v7168)
  t130 = (v7208 ^ v7186)
  t131 = (v7224 * v7175)
  t132 = (v7231 ^ v7153)
  t133 = (v7242 ^ v7235)
  t134 = (v7244 | v7217)
  t135 = concat(extract<63:8>(v7302), ((v7307 == 1) ? 0x1 : 0x0))
  t136 = (v7313 ^ v7311)
  t137 = (v7315 * v7311)
  t138 = (v7326 >> 0x3c)
  t139 = (v7335 >> 0x20)
  t140 = (v7337 >> (zext<64>(extract<7:0>(v7328)) & 0x3f))
  t141 = (v7344 ^ v7322)
  t142 = (v7351 * v7311)
  t143 = (v7358 ^ v7153)
  t144 = concat(0x0, ((v7384 == 1) ? 0x1 : 0x0))
  t145 = (v7407 - v7066)
  t146 = (v7409 ^ v7485)
  t147 = (v7487 * v7485)
  t148 = (v7498 >> 0x3c)
  t149 = (v7507 >> 0x20)
  t150 = (v7509 >> (zext<64>(extract<7:0>(v7500)) & 0x3f))
  t151 = (v7516 ^ v7494)
  t152 = (v7523 * v7485)
  t153 = (v7530 ^ v7153)
  t154 = (v7578 + v7570)
  t155 = (v7639 - v7390)
  t156 = (v7664 - v7390)
  t157 = (v7666 - v7660)
  t158 = (v7686 + v7390)
  t159 = (v7724 - v7717)
  t160 = (v7734 + v7726)
  t161 = (v7763 - v7756)
  t162 = (v7809 + v2924)
  t163 = (v7819 + v7821)
  t164 = (v7823 + v7756)
  t165 = (v7811 - v7756)
  t166 = (v7889 - v7821)
  t167 = (v7942 - v7935)
  t168 = (v7952 + v7944)
  t169 = (v9139 - v9132)
  t170 = (v9149 + v9141)
  t171 = (v9206 - v9042)
  t172 = (v9234 + v9232)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2048)
  t195 = extract<55:48>(v2048)
  t196 = extract<47:40>(v2048)
  t197 = extract<39:32>(v2048)
  t198 = extract<31:24>(v2048)
  t199 = extract<23:16>(v2048)
  t200 = extract<15:8>(v2048)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2247)
  t230 = extract<55:48>(v2247)
  t231 = extract<47:40>(v2247)
  t232 = extract<39:32>(v2247)
  t233 = extract<31:24>(v2247)
  t234 = extract<23:16>(v2247)
  t235 = extract<15:8>(v2247)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2057)
  t251 = extract<55:48>(v2057)
  t252 = extract<47:40>(v2057)
  t253 = extract<39:32>(v2057)
  t254 = extract<31:24>(v2057)
  t255 = extract<23:16>(v2057)
  t256 = extract<15:8>(v2057)
  t257 = extract<63:56>(v2805)
  t258 = extract<55:48>(v2805)
  t259 = extract<47:40>(v2805)
  t260 = extract<39:32>(v2805)
  t261 = extract<31:24>(v2805)
  t262 = extract<23:16>(v2805)
  t263 = extract<15:8>(v2805)
  t264 = extract<63:56>(v2818)
  t265 = extract<55:48>(v2818)
  t266 = extract<47:40>(v2818)
  t267 = extract<39:32>(v2818)
  t268 = extract<31:24>(v2818)
  t269 = extract<23:16>(v2818)
  t270 = extract<15:8>(v2818)
  t271 = extract<63:56>(v2844)
  t272 = extract<55:48>(v2844)
  t273 = extract<47:40>(v2844)
  t274 = extract<39:32>(v2844)
  t275 = extract<31:24>(v2844)
  t276 = extract<23:16>(v2844)
  t277 = extract<15:8>(v2844)
  t278 = extract<63:56>(v2857)
  t279 = extract<55:48>(v2857)
  t280 = extract<47:40>(v2857)
  t281 = extract<39:32>(v2857)
  t282 = extract<31:24>(v2857)
  t283 = extract<23:16>(v2857)
  t284 = extract<15:8>(v2857)
  t285 = extract<63:56>(v2895)
  t286 = extract<55:48>(v2895)
  t287 = extract<47:40>(v2895)
  t288 = extract<39:32>(v2895)
  t289 = extract<31:24>(v2895)
  t290 = extract<23:16>(v2895)
  t291 = extract<15:8>(v2895)
  t292 = extract<63:56>(v2924)
  t293 = extract<55:48>(v2924)
  t294 = extract<47:40>(v2924)
  t295 = extract<39:32>(v2924)
  t296 = extract<31:24>(v2924)
  t297 = extract<23:16>(v2924)
  t298 = extract<15:8>(v2924)
  t299 = extract<63:56>(v2939)
  t300 = extract<55:48>(v2939)
  t301 = extract<47:40>(v2939)
  t302 = extract<39:32>(v2939)
  t303 = extract<31:24>(v2939)
  t304 = extract<23:16>(v2939)
  t305 = extract<15:8>(v2939)
  t306 = extract<63:56>(v2954)
  t307 = extract<55:48>(v2954)
  t308 = extract<47:40>(v2954)
  t309 = extract<39:32>(v2954)
  t310 = extract<31:24>(v2954)
  t311 = extract<23:16>(v2954)
  t312 = extract<15:8>(v2954)
  t313 = extract<7:0>(v2924)
  t314 = extract<31:0>(v2924)
  t315 = extract<63:56>(v2870)
  t316 = extract<55:48>(v2870)
  t317 = extract<47:40>(v2870)
  t318 = extract<39:32>(v2870)
  t319 = extract<31:24>(v2870)
  t320 = extract<23:16>(v2870)
  t321 = extract<15:8>(v2870)
  t322 = extract<63:56>(v3125)
  t323 = extract<55:48>(v3125)
  t324 = extract<47:40>(v3125)
  t325 = extract<39:32>(v3125)
  t326 = extract<31:24>(v3125)
  t327 = extract<23:16>(v3125)
  t328 = extract<15:8>(v3125)
  t329 = extract<63:56>(v2937)
  t330 = extract<55:48>(v2937)
  t331 = extract<47:40>(v2937)
  t332 = extract<39:32>(v2937)
  t333 = extract<31:24>(v2937)
  t334 = extract<23:16>(v2937)
  t335 = extract<15:8>(v2937)
  t336 = extract<63:56>(v3205)
  t337 = extract<55:48>(v3205)
  t338 = extract<47:40>(v3205)
  t339 = extract<39:32>(v3205)
  t340 = extract<31:24>(v3205)
  t341 = extract<23:16>(v3205)
  t342 = extract<15:8>(v3205)
  t343 = extract<63:56>(v3235)
  t344 = extract<55:48>(v3235)
  t345 = extract<47:40>(v3235)
  t346 = extract<39:32>(v3235)
  t347 = extract<31:24>(v3235)
  t348 = extract<23:16>(v3235)
  t349 = extract<15:8>(v3235)
  t350 = extract<63:56>(v3629)
  t351 = extract<55:48>(v3629)
  t352 = extract<47:40>(v3629)
  t353 = extract<39:32>(v3629)
  t354 = extract<31:24>(v3629)
  t355 = extract<23:16>(v3629)
  t356 = extract<15:8>(v3629)
  t357 = extract<63:56>(v3713)
  t358 = extract<55:48>(v3713)
  t359 = extract<47:40>(v3713)
  t360 = extract<39:32>(v3713)
  t361 = extract<31:24>(v3713)
  t362 = extract<23:16>(v3713)
  t363 = extract<15:8>(v3713)
  t364 = extract<63:56>(v3885)
  t365 = extract<55:48>(v3885)
  t366 = extract<47:40>(v3885)
  t367 = extract<39:32>(v3885)
  t368 = extract<31:24>(v3885)
  t369 = extract<23:16>(v3885)
  t370 = extract<15:8>(v3885)
  t371 = extract<63:56>(v3958)
  t372 = extract<55:48>(v3958)
  t373 = extract<47:40>(v3958)
  t374 = extract<39:32>(v3958)
  t375 = extract<31:24>(v3958)
  t376 = extract<23:16>(v3958)
  t377 = extract<15:8>(v3958)
  t378 = extract<63:56>(v5911)
  t379 = extract<55:48>(v5911)
  t380 = extract<47:40>(v5911)
  t381 = extract<39:32>(v5911)
  t382 = extract<31:24>(v5911)
  t383 = extract<23:16>(v5911)
  t384 = extract<15:8>(v5911)
  t385 = extract<63:56>(v6015)
  t386 = extract<55:48>(v6015)
  t387 = extract<47:40>(v6015)
  t388 = extract<39:32>(v6015)
  t389 = extract<31:24>(v6015)
  t390 = extract<23:16>(v6015)
  t391 = extract<15:8>(v6015)
  t392 = (v5938 - v5932)
  t393 = (extract<31:0>(v6036) + zext<?>(v6045))
  t394 = (v7369 - v7376)
  t395 = extract<63:56>(v7466)
  t396 = extract<55:48>(v7466)
  t397 = extract<47:40>(v7466)
  t398 = extract<39:32>(v7466)
  t399 = extract<31:24>(v7466)
  t400 = extract<23:16>(v7466)
  t401 = extract<15:8>(v7466)
  t402 = extract<63:56>(v7534)
  t403 = extract<55:48>(v7534)
  t404 = extract<47:40>(v7534)
  t405 = extract<39:32>(v7534)
  t406 = extract<31:24>(v7534)
  t407 = extract<23:16>(v7534)
  t408 = extract<15:8>(v7534)
  t409 = extract<63:56>(v7694)
  t410 = extract<55:48>(v7694)
  t411 = extract<47:40>(v7694)
  t412 = extract<39:32>(v7694)
  t413 = extract<31:24>(v7694)
  t414 = extract<23:16>(v7694)
  t415 = extract<15:8>(v7694)
  t416 = extract<63:56>(v7847)
  t417 = extract<55:48>(v7847)
  t418 = extract<47:40>(v7847)
  t419 = extract<39:32>(v7847)
  t420 = extract<31:24>(v7847)
  t421 = extract<23:16>(v7847)
  t422 = extract<15:8>(v7847)
  t423 = extract<63:56>(v7870)
  t424 = extract<55:48>(v7870)
  t425 = extract<47:40>(v7870)
  t426 = extract<39:32>(v7870)
  t427 = extract<31:24>(v7870)
  t428 = extract<23:16>(v7870)
  t429 = extract<15:8>(v7870)
  t430 = extract<63:56>(v7914)
  t431 = extract<55:48>(v7914)
  t432 = extract<47:40>(v7914)
  t433 = extract<39:32>(v7914)
  t434 = extract<31:24>(v7914)
  t435 = extract<23:16>(v7914)
  t436 = extract<15:8>(v7914)
  t437 = extract<63:56>(v8748)
  t438 = extract<55:48>(v8748)
  t439 = extract<47:40>(v8748)
  t440 = extract<39:32>(v8748)
  t441 = extract<31:24>(v8748)
  t442 = extract<23:16>(v8748)
  t443 = extract<15:8>(v8748)
  t444 = extract<63:56>(v8761)
  t445 = extract<55:48>(v8761)
  t446 = extract<47:40>(v8761)
  t447 = extract<39:32>(v8761)
  t448 = extract<31:24>(v8761)
  t449 = extract<23:16>(v8761)
  t450 = extract<15:8>(v8761)
  t451 = extract<63:56>(v8774)
  t452 = extract<55:48>(v8774)
  t453 = extract<47:40>(v8774)
  t454 = extract<39:32>(v8774)
  t455 = extract<31:24>(v8774)
  t456 = extract<23:16>(v8774)
  t457 = extract<15:8>(v8774)
  t458 = extract<63:56>(v8800)
  t459 = extract<55:48>(v8800)
  t460 = extract<47:40>(v8800)
  t461 = extract<39:32>(v8800)
  t462 = extract<31:24>(v8800)
  t463 = extract<23:16>(v8800)
  t464 = extract<15:8>(v8800)
  t465 = extract<63:56>(v8813)
  t466 = extract<55:48>(v8813)
  t467 = extract<47:40>(v8813)
  t468 = extract<39:32>(v8813)
  t469 = extract<31:24>(v8813)
  t470 = extract<23:16>(v8813)
  t471 = extract<15:8>(v8813)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181591fc4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805aff31: mov rbp, rsp
    rbp = v2770;

    // 0x1805aff3b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805aff46: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805aff52: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805aff5e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805aff6a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1805aff79: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1805aff88: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1805aff90: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1805affb1: sub rdx, r9
    rdx = t1;

    // 0x1805affb4: mov rax, rcx
    rax = v2891;

    // 0x1805affb7: mov rbx, rcx
    rbx = v2891;

    // 0x1805affbe: mov r11, rdx
    r11 = v2895;

    // 0x1805affc5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1805affd4: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x1805affdc: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1805affeb: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1805afff3: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1805b0009: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1805b0027: mov rcx, r11
    rcx = v2911;

    // 0x1805b002a: sub rcx, rax
    rcx = t2;

    // 0x1805b0037: add rdx, rcx
    rdx = t3;

    // 0x1805b0042: add rax, r9
    rax = t4;

    // 0x1805b0049: add rax, rdx
    rax = v3033;

    // 0x1805b0075: mov rax, r14
    rax = v2937;

    // 0x1805b0078: sub rax, r9
    rax = t5;

    // 0x1805b008c: add rax, rcx
    rax = t6;

    // 0x1805b0096: sub rax, r15
    rax = t7;

    // 0x1805b00a3: add r11, rax
    r11 = t8;

    // 0x1805b00d2: sub rax, r14
    rax = t9;

    // 0x1805b00e0: add r8, rax
    r8 = t10;

    // 0x1805b0107: mov r12, r10
    r12 = v2872;

    // 0x1805b0125: mov rcx, r14
    rcx = v2937;

    // 0x1805b0128: sub rcx, rdi
    rcx = t11;

    // 0x1805b012b: add rcx, rax
    rcx = t12;

    // 0x1805b0138: add r9, rcx
    r9 = t13;

    // 0x1805b013d: mov rbx, rsi
    rbx = v2952;

    // 0x1805b0151: mov rdx, rcx
    rdx = v3348;

    // 0x1805b0154: mov r8, rcx
    r8 = v3348;

    // 0x1805b0157: xor rdx, rax
    rdx = v3363;

    // 0x1805b015e: mov rcx, rdx
    rcx = v3376;

    // 0x1805b0165: mov r13, rdx
    r13 = v3376;

    // 0x1805b017c: mov r10, r8
    r10 = v3367;

    // 0x1805b0183: xor r10, rdi
    r10 = v3412;

    // 0x1805b018a: mov rcx, r10
    rcx = v3434;

    // 0x1805b0191: mov rdx, r10
    rdx = v3434;

    // 0x1805b01b3: mov rdi, r8
    rdi = v3367;

    // 0x1805b01b6: xor rdi, rax
    rdi = v3485;

    // 0x1805b01bd: mov rcx, rdi
    rcx = v3496;

    // 0x1805b01c4: mov r10, rdi
    r10 = v3496;

    // 0x1805b01f9: mov r14, qword ptr [rbp - 0x28]
    r14 = v2895;

    // 0x1805b01fd: mov rax, r15
    rax = v3088;

    // 0x1805b0204: sub r14, r15
    r14 = t14;

    // 0x1805b0211: add r14, rcx
    r14 = t15;

    // 0x1805b0214: mov r15, r14
    r15 = v3597;

    // 0x1805b0217: sub r15, r11
    r15 = v3605;

    // 0x1805b0229: add rcx, qword ptr [rbp - 0x40]
    rcx = t16;

    // 0x1805b022d: add rcx, rax
    rcx = t17;

    // 0x1805b0234: add r11, rcx
    r11 = v3629;

    // 0x1805b0237: mov rdi, r12
    rdi = v3294;

    // 0x1805b0267: mov r12, qword ptr [rbp - 0x20]
    r12 = v2937;

    // 0x1805b026b: sub r10, r12
    r10 = t18;

    // 0x1805b0274: or rsi, r8
    rsi = v3527;

    // 0x1805b028c: mov rax, qword ptr [rbp - 0x10]
    rax = v3367;

    // 0x1805b0290: xor rax, rsi
    rax = v3750;

    // 0x1805b0297: mov rcx, rax
    rcx = v3761;

    // 0x1805b029e: mov r8, rax
    r8 = v3761;

    // 0x1805b02d1: imul r9, rax
    r9 = v3340;

    // 0x1805b02e2: add r9, rax
    r9 = t19;

    // 0x1805b02e5: add r9, r10
    r9 = t20;

    // 0x1805b02e8: mov r13, qword ptr [rbp - 0x30]
    r13 = v2905;

    // 0x1805b02f7: sub rbx, r12
    rbx = t21;

    // 0x1805b02fa: add rax, rbx
    rax = t22;

    // 0x1805b0301: sub rax, r9
    rax = v3893;

    // 0x1805b0304: add rdx, r12
    rdx = t23;

    // 0x1805b0307: mov r15, r12
    r15 = v3711;

    // 0x1805b030a: add rdx, r9
    rdx = v3920;

    // 0x1805b0312: add rdx, rax
    rdx = v3930;

    // 0x1805b0324: mov r10, qword ptr [rbp - 0x40]
    r10 = v2870;

    // 0x1805b032f: sub r9, r10
    r9 = t24;

    // 0x1805b0336: sub r9, qword ptr [rbp - 0x60]
    r9 = t25;

    // 0x1805b0344: mov rdi, r12
    rdi = v3952;

    // 0x1805b0347: xor rdi, rdx
    rdi = v3985;

    // 0x1805b034e: mov rcx, rdi
    rcx = v3996;

    // 0x1805b0355: mov rsi, rdi
    rsi = v3996;

    // 0x1805b0369: add r9, rax
    r9 = t26;

    // 0x1805b037d: mov r8, r12
    r8 = v3952;

    // 0x1805b0380: xor r8, rdi
    r8 = v4046;

    // 0x1805b0387: mov rcx, r8
    rcx = v4057;

    // 0x1805b038e: mov rdx, r8
    rdx = v4057;

    // 0x1805b03b9: mov r8, r12
    r8 = v3952;

    // 0x1805b03bc: xor r8, rsi
    r8 = v4113;

    // 0x1805b03c3: mov rcx, r8
    rcx = v4124;

    // 0x1805b03ca: mov r11, r8
    r11 = v4124;

    // 0x1805b03ed: or rcx, rdi
    rcx = v4106;

    // 0x1805b03fe: mov r8, r12
    r8 = v3952;

    // 0x1805b0401: xor r8, rdi
    r8 = v4196;

    // 0x1805b0408: mov rcx, r8
    rcx = v4207;

    // 0x1805b040f: mov r11, r8
    r11 = v4207;

    // 0x1805b0437: imul r9, rcx
    r9 = v4027;

    // 0x1805b043b: sub r14, r9
    r14 = t27;

    // 0x1805b043e: add r9, qword ptr [rbp - 0x70]
    r9 = t28;

    // 0x1805b0442: mov rax, r13
    rax = v3877;

    // 0x1805b0449: mov r13, qword ptr [rbp - 0x50]
    r13 = v3294;

    // 0x1805b047a: mov r9, qword ptr [rbp - 0x18]
    r9 = v3713;

    // 0x1805b047e: lea rdi, [rsi + r9]
    rdi = t29;

    // 0x1805b0482: imul rdi, rcx
    rdi = v4353;

    // 0x1805b0486: add rsi, rbx
    rsi = t30;

    // 0x1805b0489: sub rsi, rdi
    rsi = t31;

    // 0x1805b048c: add rdx, r15
    rdx = t32;

    // 0x1805b048f: add rdx, rdi
    rdx = t33;

    // 0x1805b0496: mov r14, rax
    r14 = v4300;

    // 0x1805b0499: add rdx, rsi
    rdx = v4383;

    // 0x1805b04c3: mov rax, qword ptr [rbp - 0x68]
    rax = v3958;

    // 0x1805b04c7: add rax, rdi
    rax = t34;

    // 0x1805b04ca: imul rax, rcx
    rax = v4430;

    // 0x1805b04ce: mov r15, qword ptr [rbp - 0x28]
    r15 = v2895;

    // 0x1805b04d2: add rdi, r15
    rdi = t35;

    // 0x1805b04d5: sub rdi, rax
    rdi = t36;

    // 0x1805b04d8: add rsi, r10
    rsi = t37;

    // 0x1805b04db: add rsi, rax
    rsi = t38;

    // 0x1805b04e2: add rsi, rdi
    rsi = v4468;

    // 0x1805b04ff: mov rdx, r15
    rdx = v4442;

    // 0x1805b0502: sub rdx, rcx
    rdx = t39;

    // 0x1805b050f: add rsi, rdx
    rsi = t40;

    // 0x1805b0516: add rcx, r10
    rcx = t41;

    // 0x1805b0519: add rcx, rsi
    rcx = v4530;

    // 0x1805b0545: mov rdx, r15
    rdx = v4442;

    // 0x1805b0548: sub rdx, rcx
    rdx = t42;

    // 0x1805b0555: add rsi, rdx
    rsi = t43;

    // 0x1805b055c: add rcx, r10
    rcx = t44;

    // 0x1805b055f: mov rax, r10
    rax = v3954;

    // 0x1805b0562: add rcx, rsi
    rcx = v4605;

    // 0x1805b0581: mov rdx, r9
    rdx = v4351;

    // 0x1805b0584: sub rdx, qword ptr [rbp - 0x48]
    rdx = t45;

    // 0x1805b0588: mov r9, qword ptr [rbp - 0x10]
    r9 = v3367;

    // 0x1805b0590: or r9, r12
    r9 = v3952;

    // 0x1805b059d: mov rdi, r9
    rdi = v4668;

    // 0x1805b05a0: xor rdi, rsi
    rdi = v4675;

    // 0x1805b05a7: mov rcx, rdi
    rcx = v4686;

    // 0x1805b05ae: mov r8, rdi
    r8 = v4686;

    // 0x1805b05c2: add r10, rdx
    r10 = t46;

    // 0x1805b05d6: mov rsi, r9
    rsi = v4668;

    // 0x1805b05d9: xor rsi, rdx
    rsi = v4736;

    // 0x1805b05e0: mov rcx, rsi
    rcx = v4747;

    // 0x1805b05e7: mov r11, rsi
    r11 = v4747;

    // 0x1805b0628: mov r11, r9
    r11 = v4668;

    // 0x1805b062b: xor r11, rsi
    r11 = v4832;

    // 0x1805b0632: mov rcx, r11
    rcx = v4843;

    // 0x1805b0639: mov rbx, r11
    rbx = v4843;

    // 0x1805b0669: or rsi, rdi
    rsi = v4812;

    // 0x1805b0676: mov r11, r9
    r11 = v4668;

    // 0x1805b0679: xor r11, rdi
    r11 = v4933;

    // 0x1805b0680: mov rcx, r11
    rcx = v4944;

    // 0x1805b0687: mov rbx, r11
    rbx = v4944;

    // 0x1805b06b3: or rcx, rsi
    rcx = v4926;

    // 0x1805b06be: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3125;

    // 0x1805b06c5: sub rsi, rdx
    rsi = t47;

    // 0x1805b06d2: add rcx, rsi
    rcx = t48;

    // 0x1805b06d5: add rcx, rdi
    rcx = v5048;

    // 0x1805b06dc: sub r15, rdx
    r15 = t49;

    // 0x1805b06df: sub r15, rcx
    r15 = v5068;

    // 0x1805b06ec: add rsi, r15
    rsi = t50;

    // 0x1805b06ef: add rdx, rax
    rdx = t51;

    // 0x1805b06f2: add rdx, rcx
    rdx = v5094;

    // 0x1805b06fa: add rdx, rsi
    rdx = v5102;

    // 0x1805b0709: mov rdi, r13
    rdi = v4306;

    // 0x1805b071a: mov r13, r14
    r13 = v4395;

    // 0x1805b0743: mov rax, qword ptr [rbp - 0x38]
    rax = v3885;

    // 0x1805b0747: mov rdx, rax
    rdx = v5198;

    // 0x1805b074a: sub rdx, rcx
    rdx = t52;

    // 0x1805b0757: add rsi, rdx
    rsi = t53;

    // 0x1805b075e: mov r10, qword ptr [rbp - 0x20]
    r10 = v2937;

    // 0x1805b0762: add rcx, r10
    rcx = t54;

    // 0x1805b0765: add rcx, rsi
    rcx = v5226;

    // 0x1805b078a: mov rdx, rax
    rdx = v5198;

    // 0x1805b078d: mov r13, rax
    r13 = v5198;

    // 0x1805b0790: sub rdx, rcx
    rdx = t55;

    // 0x1805b079d: add rsi, rdx
    rsi = t56;

    // 0x1805b07a4: add rcx, r10
    rcx = t57;

    // 0x1805b07a7: add rcx, rsi
    rcx = v5292;

    // 0x1805b07c2: mov r10, rdx
    r10 = v5310;

    // 0x1805b07c5: xor r10, rsi
    r10 = v5312;

    // 0x1805b07cc: mov rcx, r10
    rcx = v5323;

    // 0x1805b07d3: mov rdi, r10
    rdi = v5323;

    // 0x1805b07ee: mov r11, rdx
    r11 = v5310;

    // 0x1805b07f1: xor r11, r10
    r11 = v5363;

    // 0x1805b07f8: mov rcx, r11
    rcx = v5374;

    // 0x1805b07ff: mov rsi, r11
    rsi = v5374;

    // 0x1805b0806: shr rsi, cl
    rsi = v5389;

    // 0x1805b081d: mov r11, rdx
    r11 = v5310;

    // 0x1805b0820: xor r11, r10
    r11 = v5421;

    // 0x1805b0827: mov rcx, r11
    rcx = v5432;

    // 0x1805b082e: mov rbx, r11
    rbx = v5432;

    // 0x1805b0869: mov r11, rdx
    r11 = v5310;

    // 0x1805b086c: xor r11, r10
    r11 = v5504;

    // 0x1805b0873: mov rcx, r11
    rcx = v5515;

    // 0x1805b087a: mov rbx, r11
    rbx = v5515;

    // 0x1805b089b: mov rax, qword ptr [rbp - 0x78]
    rax = v3184;

    // 0x1805b089f: mov r8, qword ptr [rbp - 0x18]
    r8 = v3713;

    // 0x1805b08a3: add r8, rax
    r8 = t58;

    // 0x1805b08ad: mov rcx, rdx
    rcx = v5310;

    // 0x1805b08b4: mov r10, rdx
    r10 = v5310;

    // 0x1805b08bb: mov rsi, rdx
    rsi = v5310;

    // 0x1805b0969: add r13, rax
    r13 = t59;

    // 0x1805b0976: mov r11, qword ptr [rbp - 0x20]
    r11 = v2937;

    // 0x1805b097a: add rax, r11
    rax = t60;

    // 0x1805b097d: add rax, qword ptr [rbp - 0x80]
    rax = t61;

    // 0x1805b0981: mov rbx, rax
    rbx = v5911;

    // 0x1805b0990: lea r10, [r11 + rsi]
    r10 = t62;

    // 0x1805b099e: and rax, r10
    rax = t63;

    // 0x1805b09b5: imul r8, rdx
    r8 = v5575;

    // 0x1805b09b9: sub r13, r8
    r13 = t64;

    // 0x1805b09bc: mov r15, qword ptr [rbp - 0x30]
    r15 = v2905;

    // 0x1805b09c8: add r8, rbx
    r8 = t65;

    // 0x1805b09cf: mov rcx, r11
    rcx = v5901;

    // 0x1805b09d2: shr rcx, 0x28
    rcx = t66;

    // 0x1805b09d9: adc ecx, 0
    rcx = t67;

    // 0x1805b09dc: shl rcx, 0x28
    rcx = t68;

    // 0x1805b09e7: sub rax, rdx
    rax = t69;

    // 0x1805b09ea: add rax, rcx
    rax = t70;

    // 0x1805b09f7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3294;

    // 0x1805b0a19: mov rdi, r12
    rdi = v3952;

    // 0x1805b0a1c: xor rdi, rsi
    rdi = v6117;

    // 0x1805b0a23: mov rcx, rdi
    rcx = v6128;

    // 0x1805b0a2a: mov rdx, rdi
    rdx = v6128;

    // 0x1805b0a3e: mov r11, r12
    r11 = v3952;

    // 0x1805b0a41: xor r11, r10
    r11 = v6157;

    // 0x1805b0a48: mov rcx, r11
    rcx = v6168;

    // 0x1805b0a4f: mov r14, r11
    r14 = v6168;

    // 0x1805b0a71: mov r10, r12
    r10 = v3952;

    // 0x1805b0a74: xor r10, rdi
    r10 = v6219;

    // 0x1805b0a7b: mov rcx, r10
    rcx = v6230;

    // 0x1805b0a82: mov rsi, r10
    rsi = v6230;

    // 0x1805b0aa0: mov r10, r12
    r10 = v3952;

    // 0x1805b0aa3: xor r10, rdi
    r10 = v6277;

    // 0x1805b0aaa: mov rcx, r10
    rcx = v6288;

    // 0x1805b0ab1: mov r11, r10
    r11 = v6288;

    // 0x1805b0b0f: xor r12, r10
    r12 = v6412;

    // 0x1805b0b16: mov rcx, r12
    rcx = v6421;

    // 0x1805b0b1d: mov r11, r12
    r11 = v6421;

    // 0x1805b0b43: mov r8, rcx
    r8 = v6485;

    // 0x1805b0b50: mov r14, qword ptr [rbp - 0x98]
    r14 = v2805;

    // 0x1805b0b57: mov rdx, r14
    rdx = v6491;

    // 0x1805b0b5a: xor rdx, rax
    rdx = t71;

    // 0x1805b0b5d: imul rdx, rax
    rdx = t72;

    // 0x1805b0b61: mov rcx, rdx
    rcx = v6502;

    // 0x1805b0b64: shr rcx, 0x3c
    rcx = t73;

    // 0x1805b0b68: mov r10, rdx
    r10 = v6502;

    // 0x1805b0b6b: shr r10, 0x20
    r10 = t74;

    // 0x1805b0b6f: shr r10, cl
    r10 = t75;

    // 0x1805b0b79: xor r10, rdx
    r10 = t76;

    // 0x1805b0b7c: imul r10, rax
    r10 = t77;

    // 0x1805b0b8a: mov rsi, r14
    rsi = v6491;

    // 0x1805b0b8d: xor rsi, rdx
    rsi = t78;

    // 0x1805b0b90: imul rsi, rdx
    rsi = t79;

    // 0x1805b0b94: mov rcx, rsi
    rcx = v6571;

    // 0x1805b0b97: shr rcx, 0x3c
    rcx = t80;

    // 0x1805b0b9b: mov rax, rsi
    rax = v6571;

    // 0x1805b0b9e: shr rax, 0x20
    rax = t81;

    // 0x1805b0ba2: shr rax, cl
    rax = t82;

    // 0x1805b0ba5: xor rax, rsi
    rax = t83;

    // 0x1805b0ba8: imul rax, rdx
    rax = t84;

    // 0x1805b0bac: xor r10, rax
    r10 = t85;

    // 0x1805b0bb9: xor rdx, r10
    rdx = t86;

    // 0x1805b0bc6: mov r10, r14
    r10 = v6491;

    // 0x1805b0bc9: xor r10, rsi
    r10 = t87;

    // 0x1805b0bcc: imul r10, rsi
    r10 = t88;

    // 0x1805b0bd0: mov rcx, r10
    rcx = v6638;

    // 0x1805b0bd3: shr rcx, 0x3c
    rcx = t89;

    // 0x1805b0bd7: mov r11, r10
    r11 = v6638;

    // 0x1805b0bda: shr r11, 0x20
    r11 = t90;

    // 0x1805b0bde: shr r11, cl
    r11 = t91;

    // 0x1805b0be1: xor r11, r10
    r11 = t92;

    // 0x1805b0be4: imul r11, rsi
    r11 = t93;

    // 0x1805b0be8: xor r11, rax
    r11 = t94;

    // 0x1805b0bf5: xor rsi, r11
    rsi = t95;

    // 0x1805b0c02: mov r11, r14
    r11 = v6491;

    // 0x1805b0c05: xor r11, r10
    r11 = t96;

    // 0x1805b0c08: imul r11, r10
    r11 = t97;

    // 0x1805b0c0c: mov rcx, r11
    rcx = v6705;

    // 0x1805b0c0f: mov r14, r11
    r14 = v6705;

    // 0x1805b0c12: shr rcx, 0x3c
    rcx = t98;

    // 0x1805b0c16: shr r11, 0x20
    r11 = t99;

    // 0x1805b0c1a: shr r11, cl
    r11 = t100;

    // 0x1805b0c1d: or rsi, rdx
    rsi = t101;

    // 0x1805b0c20: xor r11, r14
    r11 = t102;

    // 0x1805b0c23: imul r11, r10
    r11 = t103;

    // 0x1805b0c27: xor r11, rax
    r11 = t104;

    // 0x1805b0c34: xor rax, r11
    rax = t105;

    // 0x1805b0c3b: or rax, rsi
    rax = t106;

    // 0x1805b0c3e: setne dl
    rdx = t107;

    // 0x1805b0c4b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3367;

    // 0x1805b0c4f: xor rsi, rax
    rsi = v6781;

    // 0x1805b0c56: mov rcx, rsi
    rcx = v6792;

    // 0x1805b0c5d: mov r10, rsi
    r10 = v6792;

    // 0x1805b0c75: mov rsi, r10
    rsi = v6832;

    // 0x1805b0c7f: mov r10, r15
    r10 = v5998;

    // 0x1805b0c82: and dl, r10b
    rdx = t108;

    // 0x1805b0c8f: mov rax, rcx
    rax = v6861;

    // 0x1805b0c92: mov r14, rcx
    r14 = v6861;

    // 0x1805b0c95: sub rax, rdi
    rax = v6863;

    // 0x1805b0ca3: add rax, rdi
    rax = v6768;

    // 0x1805b0ca6: mov rcx, rsi
    rcx = v6839;

    // 0x1805b0ca9: sub rcx, rax
    rcx = v6900;

    // 0x1805b0cb9: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3829;

    // 0x1805b0cd5: xor r9, rdx
    r9 = v6949;

    // 0x1805b0cdc: mov rcx, r9
    rcx = v6958;

    // 0x1805b0ce3: mov r10, r9
    r10 = v6958;

    // 0x1805b0ced: mov r13, qword ptr [rbp - 0x48]
    r13 = v4819;

    // 0x1805b0d0e: add rsi, rax
    rsi = v6892;

    // 0x1805b0d11: mov rax, r10
    rax = v7014;

    // 0x1805b0d14: sub rax, rsi
    rax = v7044;

    // 0x1805b0d2e: mov r15, qword ptr [rbp - 0x40]
    r15 = v2870;

    // 0x1805b0d32: mov rdi, r15
    rdi = v7066;

    // 0x1805b0d35: xor rdi, rdx
    rdi = t109;

    // 0x1805b0d38: imul rdi, rdx
    rdi = t110;

    // 0x1805b0d3c: mov rcx, rdi
    rcx = v7077;

    // 0x1805b0d3f: shr rcx, 0x3c
    rcx = t111;

    // 0x1805b0d43: mov rax, rdi
    rax = v7077;

    // 0x1805b0d46: shr rax, 0x20
    rax = t112;

    // 0x1805b0d4a: shr rax, cl
    rax = t113;

    // 0x1805b0d4d: xor rax, rdi
    rax = t114;

    // 0x1805b0d5a: mov r10, r15
    r10 = v7066;

    // 0x1805b0d5d: xor r10, r8
    r10 = t115;

    // 0x1805b0d60: imul r10, r8
    r10 = t116;

    // 0x1805b0d64: mov rcx, r10
    rcx = v7124;

    // 0x1805b0d67: shr rcx, 0x3c
    rcx = t117;

    // 0x1805b0d6b: mov rdi, r10
    rdi = v7124;

    // 0x1805b0d6e: shr rdi, 0x20
    rdi = t118;

    // 0x1805b0d72: shr rdi, cl
    rdi = t119;

    // 0x1805b0d75: imul rax, rdx
    rax = t120;

    // 0x1805b0d79: xor rdi, r10
    rdi = t121;

    // 0x1805b0d7c: imul rdi, r8
    rdi = t122;

    // 0x1805b0d80: xor rdi, rax
    rdi = t123;

    // 0x1805b0d8d: mov r8, r15
    r8 = v7066;

    // 0x1805b0d90: xor r8, rdx
    r8 = t124;

    // 0x1805b0d93: imul r8, rdx
    r8 = t125;

    // 0x1805b0d97: mov rcx, r8
    rcx = v7186;

    // 0x1805b0d9a: shr rcx, 0x3c
    rcx = t126;

    // 0x1805b0d9e: mov r10, r8
    r10 = v7186;

    // 0x1805b0da1: shr r10, 0x20
    r10 = t127;

    // 0x1805b0da5: shr r10, cl
    r10 = t128;

    // 0x1805b0db2: xor rcx, rdi
    rcx = t129;

    // 0x1805b0db5: xor r10, r8
    r10 = t130;

    // 0x1805b0db8: imul r10, rdx
    r10 = t131;

    // 0x1805b0dbc: xor r10, rax
    r10 = t132;

    // 0x1805b0dc9: xor rdi, r10
    rdi = t133;

    // 0x1805b0dd4: mov r12, qword ptr [rbp - 8]
    r12 = v3296;

    // 0x1805b0ddf: mov r11, r14
    r11 = v6865;

    // 0x1805b0de2: sub r11, rdx
    r11 = v7277;

    // 0x1805b0df0: or rdi, rcx
    rdi = t134;

    // 0x1805b0df3: sete dil
    rdi = t135;

    // 0x1805b0e01: mov r10, r15
    r10 = v7066;

    // 0x1805b0e04: xor r10, r8
    r10 = t136;

    // 0x1805b0e07: imul r10, r8
    r10 = t137;

    // 0x1805b0e0b: mov rcx, r10
    rcx = v7322;

    // 0x1805b0e0e: shr rcx, 0x3c
    rcx = t138;

    // 0x1805b0e12: mov r14, r10
    r14 = v7322;

    // 0x1805b0e15: shr r14, 0x20
    r14 = t139;

    // 0x1805b0e19: shr r14, cl
    r14 = t140;

    // 0x1805b0e1c: xor r14, r10
    r14 = t141;

    // 0x1805b0e1f: imul r14, r8
    r14 = t142;

    // 0x1805b0e26: xor r14, rax
    r14 = t143;

    // 0x1805b0e36: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6000;

    // 0x1805b0e3a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6015;

    // 0x1805b0e47: sete dil
    rdi = t144;

    // 0x1805b0e51: mov r8, rdi
    r8 = v7398;

    // 0x1805b0e54: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2818;

    // 0x1805b0e5b: mov rdi, r15
    rdi = v7066;

    // 0x1805b0e5e: sub rcx, r15
    rcx = t145;

    // 0x1805b0e61: mov r14, r8
    r14 = v7405;

    // 0x1805b0e64: mov r15, r8
    r15 = v7405;

    // 0x1805b0e6b: or r14, rbx
    r14 = v7268;

    // 0x1805b0e6e: or r14, qword ptr [rbp - 0x10]
    r14 = v6875;

    // 0x1805b0e72: or r14, qword ptr [rbp - 0x58]
    r14 = v6922;

    // 0x1805b0e76: or r14, r13
    r14 = v6996;

    // 0x1805b0e7d: add rcx, rdi
    rcx = v7409;

    // 0x1805b0e91: xor rdi, r8
    rdi = t146;

    // 0x1805b0e94: imul rdi, r8
    rdi = t147;

    // 0x1805b0e98: mov rcx, rdi
    rcx = v7494;

    // 0x1805b0e9b: shr rcx, 0x3c
    rcx = t148;

    // 0x1805b0e9f: mov rbx, rdi
    rbx = v7494;

    // 0x1805b0ea2: shr rbx, 0x20
    rbx = t149;

    // 0x1805b0ea6: shr rbx, cl
    rbx = t150;

    // 0x1805b0ea9: xor rbx, rdi
    rbx = t151;

    // 0x1805b0eac: imul rbx, r8
    rbx = t152;

    // 0x1805b0eb0: xor rbx, rax
    rbx = t153;

    // 0x1805b0eb7: mov rax, rbx
    rax = v7534;

    // 0x1805b0eba: sub rax, rsi
    rax = v7552;

    // 0x1805b0ebd: sub rax, r9
    rax = v7554;

    // 0x1805b0ec0: sub rax, r11
    rax = v7562;

    // 0x1805b0ecd: add rcx, rax
    rcx = t154;

    // 0x1805b0ed0: add rdx, qword ptr [rbp - 0xd8]
    rdx = v2792;

    // 0x1805b0ed7: add rdx, r11
    rdx = v7588;

    // 0x1805b0eeb: add rax, rcx
    rax = v7606;

    // 0x1805b0ef2: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5911;

    // 0x1805b0ef9: mov rax, r8
    rax = v7637;

    // 0x1805b0efc: sub rax, r10
    rax = t155;

    // 0x1805b0eff: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6531;

    // 0x1805b0f03: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5973;

    // 0x1805b0f0a: or rdx, rdi
    rdx = v7651;

    // 0x1805b0f0d: imul rdx, rax
    rdx = v7641;

    // 0x1805b0f11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2844;

    // 0x1805b0f18: sub rcx, r10
    rcx = t156;

    // 0x1805b0f1b: sub rcx, rdx
    rcx = t157;

    // 0x1805b0f22: add rcx, rdx
    rcx = v7660;

    // 0x1805b0f25: add rcx, r10
    rcx = t158;

    // 0x1805b0f39: mov r9, qword ptr [rbp - 0x50]
    r9 = v3294;

    // 0x1805b0f40: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2857;

    // 0x1805b0f47: sub rdx, rax
    rdx = t159;

    // 0x1805b0f54: add rcx, rdx
    rcx = t160;

    // 0x1805b0f71: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3235;

    // 0x1805b0f78: sub rdx, rax
    rdx = t161;

    // 0x1805b0f7f: mov r11, rdx
    r11 = v7773;

    // 0x1805b0f82: or r14, rdi
    r14 = v7649;

    // 0x1805b0f89: add r10, rcx
    r10 = v7746;

    // 0x1805b0f93: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3205;

    // 0x1805b0f9a: add rdx, qword ptr [rbp - 0x100]
    rdx = t162;

    // 0x1805b0fab: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2937;

    // 0x1805b0faf: add rcx, rsi
    rcx = t163;

    // 0x1805b0fb2: add rcx, rax
    rcx = t164;

    // 0x1805b0fb5: sub rdx, rax
    rdx = t165;

    // 0x1805b0fb8: add r11, rcx
    r11 = v7831;

    // 0x1805b0fc6: add rdx, rcx
    rdx = v7831;

    // 0x1805b0fd0: mov rax, qword ptr [rbp - 0xc0]
    rax = v3254;

    // 0x1805b0fd7: sub rax, rsi
    rax = t166;

    // 0x1805b0fe2: add rax, r8
    rax = v7637;

    // 0x1805b0ff9: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2939;

    // 0x1805b1000: sub rdx, rax
    rdx = t167;

    // 0x1805b100d: add rcx, rdx
    rcx = t168;

    // 0x1805b1021: add rdx, rcx
    rdx = v7964;

    // 0x1805b1028: mov r15, qword ptr [rbp - 0x88]
    r15 = v5244;

    // 0x1805b105d: mov rdx, r15
    rdx = v7995;

    // 0x1805b106a: mov rax, r15
    rax = v7995;

    // 0x1805b109e: mov r9, r15
    r9 = v7995;

    // 0x1805b10aa: mov r10, r15
    r10 = v7995;

    // 0x1805b111a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6098;

    // 0x1805b111e: mov r13, qword ptr [rbp - 0x68]
    r13 = v6353;

    // 0x1805b1151: btr rsi, 0x3f
    rsi = v8323;

    // 0x1805b1156: or rsi, rax
    rsi = v8465;

    // 0x1805b1159: mov r13, qword ptr [rbp - 0x50]
    r13 = v3294;

    // 0x1805b1197: mov rdi, rsi
    rdi = v8538;

    // 0x1805b11c0: mov r14, rsi
    r14 = v8538;

    // 0x1805b120f: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2673;

    // 0x1805b1216: mov r12, qword ptr [rbp - 0x38]
    r12 = v7618;

    // 0x1805b121d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7466;

    // 0x1805b1228: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7847;

    // 0x1805b1233: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7694;

    // 0x1805b1241: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7790;

    // 0x1805b124f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7870;

    // 0x1805b125d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7914;

    // 0x1805b126b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7976;

    // 0x1805b12aa: mov r9, qword ptr [rbp - 0x110]
    r9 = v2952;

    // 0x1805b12b8: mov rdx, rax
    rdx = v8912;

    // 0x1805b12bb: mov r10, qword ptr [rbp - 0x10]
    r10 = v6875;

    // 0x1805b12c6: add rcx, rdx
    rcx = v8897;

    // 0x1805b12c9: sub r9, rdx
    r9 = v8928;

    // 0x1805b12cc: sub rax, rdx
    rax = v8912;

    // 0x1805b12cf: mov rdx, r9
    rdx = v8944;

    // 0x1805b12d2: mov r11, qword ptr [rbp - 0x58]
    r11 = v6922;

    // 0x1805b12da: add rcx, rdx
    rcx = v8936;

    // 0x1805b12dd: sub rax, rdx
    rax = v8952;

    // 0x1805b12e0: sub r9, rdx
    r9 = v8944;

    // 0x1805b12ed: mov rdx, rsi
    rdx = v8992;

    // 0x1805b12f0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6368;

    // 0x1805b12fb: add rdx, rdi
    rdx = v8996;

    // 0x1805b12fe: mov r8, qword ptr [rbp - 0x98]
    r8 = v6832;

    // 0x1805b1319: add rdi, rdx
    rdi = v9010;

    // 0x1805b131c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7014;

    // 0x1805b1330: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6996;

    // 0x1805b1338: mov r15, qword ptr [rbp - 0x90]
    r15 = v7268;

    // 0x1805b133f: or rdx, r15
    rdx = v9076;

    // 0x1805b1346: add rcx, rax
    rcx = v8968;

    // 0x1805b1349: sub r9, rax
    r9 = v8984;

    // 0x1805b134c: mov r14, qword ptr [rbp - 0x18]
    r14 = v7405;

    // 0x1805b1354: add r9, rcx
    r9 = v9089;

    // 0x1805b136b: mov r9, qword ptr [rbp - 0x120]
    r9 = v2954;

    // 0x1805b1372: sub r9, rax
    r9 = t169;

    // 0x1805b137f: add rcx, r9
    rcx = t170;

    // 0x1805b1394: add r9, rcx
    r9 = v9165;

    // 0x1805b139e: lea rax, [rdi + r8]
    rax = v9042;

    // 0x1805b13a9: mov rcx, qword ptr [rbp - 8]
    rcx = v7534;

    // 0x1805b13ad: sub rcx, rdi
    rcx = t171;

    // 0x1805b13b0: sub rcx, r8
    rcx = v9208;

    // 0x1805b13b3: sub rcx, rsi
    rcx = v9216;

    // 0x1805b13b6: mov rdi, rcx
    rdi = v9224;

    // 0x1805b13c3: add rcx, rdi
    rcx = t172;

    // 0x1805b13cd: add rax, rsi
    rax = v9244;

    // 0x1805b13e1: add rsi, rcx
    rsi = v9262;

    // 0x1805b13eb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6531;

    // 0x1805b13ef: or rcx, r10
    rcx = v8922;

    // 0x1805b1415: add rcx, qword ptr [rbp - 0x128]
    rcx = v2831;

    // 0x1805b1426: add rsi, rdi
    rsi = v9330;

    // 0x1805b142d: sub rdi, rsi
    rdi = v9314;

    // 0x1805b1430: add rax, rdi
    rax = v9302;

    // 0x1805b1437: sub rdi, rax
    rdi = v9344;

    // 0x1805b1444: add rdx, rdi
    rdx = v9372;

    // 0x1805b144b: add rsi, rcx
    rsi = v9322;

    // 0x1805b144e: add rsi, rax
    rsi = v9386;

    // 0x1805b1451: add rsi, rdx
    rsi = v9394;

    // 0x1805b1464: mov r12, rbx
    r12 = v8733;

    // 0x1805b146e: pop rbp
    rbp = v2057;

    // 0x1803aafe3: mov rsp, r12
    rsp = v9428;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8748;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8761;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8774;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8787;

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
    rbx = v8800;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8813;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8826;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9111;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9173;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803aaff3: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee7f = t180;
    *(uint8_t*)0x7fff001fee7e = t181;
    *(uint8_t*)0x7fff001fee7d = t182;
    *(uint8_t*)0x7fff001fee7c = t183;
    *(uint8_t*)0x7fff001fee7b = t184;
    *(uint8_t*)0x7fff001fee7a = t185;
    *(uint8_t*)0x7fff001fee79 = t186;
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
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001feebf = t194;
    *(uint8_t*)0x7fff001feebe = t195;
    *(uint8_t*)0x7fff001feebd = t196;
    *(uint8_t*)0x7fff001feebc = t197;
    *(uint8_t*)0x7fff001feebb = t198;
    *(uint8_t*)0x7fff001feeba = t199;
    *(uint8_t*)0x7fff001feeb9 = t200;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t201;
    *(uint8_t*)0x7fff001feec6 = t202;
    *(uint8_t*)0x7fff001feec5 = t203;
    *(uint8_t*)0x7fff001feec4 = t204;
    *(uint8_t*)0x7fff001feec3 = t205;
    *(uint8_t*)0x7fff001feec2 = t206;
    *(uint8_t*)0x7fff001feec1 = t207;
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
    *(uint8_t*)0x7fff001feee7 = t208;
    *(uint8_t*)0x7fff001feee6 = t209;
    *(uint8_t*)0x7fff001feee5 = t210;
    *(uint8_t*)0x7fff001feee4 = t211;
    *(uint8_t*)0x7fff001feee3 = t212;
    *(uint8_t*)0x7fff001feee2 = t213;
    *(uint8_t*)0x7fff001feee1 = t214;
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
    *(uint8_t*)0x7fff001feeff = t215;
    *(uint8_t*)0x7fff001feefe = t216;
    *(uint8_t*)0x7fff001feefd = t217;
    *(uint8_t*)0x7fff001feefc = t218;
    *(uint8_t*)0x7fff001feefb = t219;
    *(uint8_t*)0x7fff001feefa = t220;
    *(uint8_t*)0x7fff001feef9 = t221;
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
    *(uint8_t*)0x7fff001fef0f = t222;
    *(uint8_t*)0x7fff001fef0e = t223;
    *(uint8_t*)0x7fff001fef0d = t224;
    *(uint8_t*)0x7fff001fef0c = t225;
    *(uint8_t*)0x7fff001fef0b = t226;
    *(uint8_t*)0x7fff001fef0a = t227;
    *(uint8_t*)0x7fff001fef09 = t228;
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
    *(uint8_t*)0x7fff001fef37 = t229;
    *(uint8_t*)0x7fff001fef36 = t230;
    *(uint8_t*)0x7fff001fef35 = t231;
    *(uint8_t*)0x7fff001fef34 = t232;
    *(uint8_t*)0x7fff001fef33 = t233;
    *(uint8_t*)0x7fff001fef32 = t234;
    *(uint8_t*)0x7fff001fef31 = t235;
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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef7f = t243;
    *(uint8_t*)0x7fff001fef7e = t244;
    *(uint8_t*)0x7fff001fef7d = t245;
    *(uint8_t*)0x7fff001fef7c = t246;
    *(uint8_t*)0x7fff001fef7b = t247;
    *(uint8_t*)0x7fff001fef7a = t248;
    *(uint8_t*)0x7fff001fef79 = t249;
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
    *(uint8_t*)0x7fff001fefbf = t250;
    *(uint8_t*)0x7fff001fefbe = t251;
    *(uint8_t*)0x7fff001fefbd = t252;
    *(uint8_t*)0x7fff001fefbc = t253;
    *(uint8_t*)0x7fff001fefbb = t254;
    *(uint8_t*)0x7fff001fefba = t255;
    *(uint8_t*)0x7fff001fefb9 = t256;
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

    // 0x1803fc9b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181591fd5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181591fe6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805aff30: push rbp
    *(uint8_t*)0x7fff001fee37 = t250;
    *(uint8_t*)0x7fff001fee36 = t251;
    *(uint8_t*)0x7fff001fee35 = t252;
    *(uint8_t*)0x7fff001fee34 = t253;
    *(uint8_t*)0x7fff001fee33 = t254;
    *(uint8_t*)0x7fff001fee32 = t255;
    *(uint8_t*)0x7fff001fee31 = t256;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805aff3f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x94;
    *(uint8_t*)0x7fff001fed5e = 0x6e;
    *(uint8_t*)0x7fff001fed5d = 0x44;
    *(uint8_t*)0x7fff001fed5c = 0x4c;
    *(uint8_t*)0x7fff001fed5b = 0xaf;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0xef;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1805aff4b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t257;
    *(uint8_t*)0x7fff001fed9e = t258;
    *(uint8_t*)0x7fff001fed9d = t259;
    *(uint8_t*)0x7fff001fed9c = t260;
    *(uint8_t*)0x7fff001fed9b = t261;
    *(uint8_t*)0x7fff001fed9a = t262;
    *(uint8_t*)0x7fff001fed99 = t263;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1805aff57: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t264;
    *(uint8_t*)0x7fff001fed8e = t265;
    *(uint8_t*)0x7fff001fed8d = t266;
    *(uint8_t*)0x7fff001fed8c = t267;
    *(uint8_t*)0x7fff001fed8b = t268;
    *(uint8_t*)0x7fff001fed8a = t269;
    *(uint8_t*)0x7fff001fed89 = t270;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x1805aff63: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v2831;

    // 0x1805aff72: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t271;
    *(uint8_t*)0x7fff001fed6e = t272;
    *(uint8_t*)0x7fff001fed6d = t273;
    *(uint8_t*)0x7fff001fed6c = t274;
    *(uint8_t*)0x7fff001fed6b = t275;
    *(uint8_t*)0x7fff001fed6a = t276;
    *(uint8_t*)0x7fff001fed69 = t277;
    *(uint64_t*)0x7fff001fed68 = v2844;

    // 0x1805aff81: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t278;
    *(uint8_t*)0x7fff001fed96 = t279;
    *(uint8_t*)0x7fff001fed95 = t280;
    *(uint8_t*)0x7fff001fed94 = t281;
    *(uint8_t*)0x7fff001fed93 = t282;
    *(uint8_t*)0x7fff001fed92 = t283;
    *(uint8_t*)0x7fff001fed91 = t284;
    *(uint64_t*)0x7fff001fed90 = v2857;

    // 0x1805affa4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x73955977d3890afa;

    // 0x1805affc1: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t285;
    *(uint8_t*)0x7fff001fee0e = t286;
    *(uint8_t*)0x7fff001fee0d = t287;
    *(uint8_t*)0x7fff001fee0c = t288;
    *(uint8_t*)0x7fff001fee0b = t289;
    *(uint8_t*)0x7fff001fee0a = t290;
    *(uint8_t*)0x7fff001fee09 = t291;
    *(uint64_t*)0x7fff001fee08 = v2895;

    // 0x1805affcd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t292;
    *(uint8_t*)0x7fff001fed36 = t293;
    *(uint8_t*)0x7fff001fed35 = t294;
    *(uint8_t*)0x7fff001fed34 = t295;
    *(uint8_t*)0x7fff001fed33 = t296;
    *(uint8_t*)0x7fff001fed32 = t297;
    *(uint8_t*)0x7fff001fed31 = t298;
    *(uint64_t*)0x7fff001fed30 = v2924;

    // 0x1805affe4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t299;
    *(uint8_t*)0x7fff001fed2e = t300;
    *(uint8_t*)0x7fff001fed2d = t301;
    *(uint8_t*)0x7fff001fed2c = t302;
    *(uint8_t*)0x7fff001fed2b = t303;
    *(uint8_t*)0x7fff001fed2a = t304;
    *(uint8_t*)0x7fff001fed29 = t305;
    *(uint64_t*)0x7fff001fed28 = v2939;

    // 0x1805afffb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t306;
    *(uint8_t*)0x7fff001fed16 = t307;
    *(uint8_t*)0x7fff001fed15 = t308;
    *(uint8_t*)0x7fff001fed14 = t309;
    *(uint8_t*)0x7fff001fed13 = t310;
    *(uint8_t*)0x7fff001fed12 = t311;
    *(uint8_t*)0x7fff001fed11 = t312;
    *(uint64_t*)0x7fff001fed10 = v2954;

    // 0x1805b0002: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1805b0016: mov dword ptr [rax + r9], edx
    *(uint8_t*)0x3 = t296;
    *(uint8_t*)0x2 = t297;
    *(uint8_t*)0x1 = t298;
    *(uint8_t*)0x0 = t313;
    *(uint32_t*)0x0 = t314;

    // 0x1805b003a: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2905;

    // 0x1805b0045: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t315;
    *(uint8_t*)0x7fff001fedf6 = t316;
    *(uint8_t*)0x7fff001fedf5 = t317;
    *(uint8_t*)0x7fff001fedf4 = t318;
    *(uint8_t*)0x7fff001fedf3 = t319;
    *(uint8_t*)0x7fff001fedf2 = t320;
    *(uint8_t*)0x7fff001fedf1 = t321;
    *(uint64_t*)0x7fff001fedf0 = v2870;

    // 0x1805b0065: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x1;
    *(uint32_t*)0x28 = 0x1;

    // 0x1805b0088: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3107;

    // 0x1805b008f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t322;
    *(uint8_t*)0x7fff001fedae = t323;
    *(uint8_t*)0x7fff001fedad = t324;
    *(uint8_t*)0x7fff001fedac = t325;
    *(uint8_t*)0x7fff001fedab = t326;
    *(uint8_t*)0x7fff001fedaa = t327;
    *(uint8_t*)0x7fff001feda9 = t328;
    *(uint64_t*)0x7fff001feda8 = v3125;

    // 0x1805b00b3: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3164;

    // 0x1805b00c4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3184;

    // 0x1805b00d5: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t329;
    *(uint8_t*)0x7fff001fee16 = t330;
    *(uint8_t*)0x7fff001fee15 = t331;
    *(uint8_t*)0x7fff001fee14 = t332;
    *(uint8_t*)0x7fff001fee13 = t333;
    *(uint8_t*)0x7fff001fee12 = t334;
    *(uint8_t*)0x7fff001fee11 = t335;
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x1805b00d9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t336;
    *(uint8_t*)0x7fff001fed7e = t337;
    *(uint8_t*)0x7fff001fed7d = t338;
    *(uint8_t*)0x7fff001fed7c = t339;
    *(uint8_t*)0x7fff001fed7b = t340;
    *(uint8_t*)0x7fff001fed7a = t341;
    *(uint8_t*)0x7fff001fed79 = t342;
    *(uint64_t*)0x7fff001fed78 = v3205;

    // 0x1805b00e3: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t343;
    *(uint8_t*)0x7fff001fed86 = t344;
    *(uint8_t*)0x7fff001fed85 = t345;
    *(uint8_t*)0x7fff001fed84 = t346;
    *(uint8_t*)0x7fff001fed83 = t347;
    *(uint8_t*)0x7fff001fed82 = t348;
    *(uint8_t*)0x7fff001fed81 = t349;
    *(uint64_t*)0x7fff001fed80 = v3235;

    // 0x1805b00ed: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3254;

    // 0x1805b0104: cmp r10, rax
    *(bytes<0>*)<sym> = 0x478e80639d16d702;

    // 0x1805b010d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3296;

    // 0x1805b0140: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2952;

    // 0x1805b017f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3367;

    // 0x1805b01e5: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v3463;

    // 0x1805b0200: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x3b;
    *(uint8_t*)0x7fff001fedd6 = 0x62;
    *(uint8_t*)0x7fff001fedd5 = 0xc2;
    *(uint8_t*)0x7fff001fedd4 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v3088;

    // 0x1805b0230: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v3629;

    // 0x1805b023a: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x28;
    *(uint8_t*)0x7fff001fede6 = 0x95;
    *(uint8_t*)0x7fff001fede5 = 0x7e;
    *(uint8_t*)0x7fff001fede4 = 0xf3;
    *(uint8_t*)0x7fff001fede3 = 0xd;
    *(uint8_t*)0x7fff001fede2 = 0x2c;
    *(uint8_t*)0x7fff001fede1 = 0x80;
    *(uint64_t*)0x7fff001fede0 = v3294;

    // 0x1805b026e: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t357;
    *(uint8_t*)0x7fff001fee1e = t358;
    *(uint8_t*)0x7fff001fee1d = t359;
    *(uint8_t*)0x7fff001fee1c = t360;
    *(uint8_t*)0x7fff001fee1b = t361;
    *(uint8_t*)0x7fff001fee1a = t362;
    *(uint8_t*)0x7fff001fee19 = t363;
    *(uint64_t*)0x7fff001fee18 = v3713;

    // 0x1805b02a8: mov dword ptr [r15 + r11], ebx
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x1;
    *(uint8_t*)0x40 = 0x0;
    *(uint32_t*)0x40 = 0x100;

    // 0x1805b02c0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b02cd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3829;

    // 0x1805b02fd: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t364;
    *(uint8_t*)0x7fff001fedfe = t365;
    *(uint8_t*)0x7fff001fedfd = t366;
    *(uint8_t*)0x7fff001fedfc = t367;
    *(uint8_t*)0x7fff001fedfb = t368;
    *(uint8_t*)0x7fff001fedfa = t369;
    *(uint8_t*)0x7fff001fedf9 = t370;
    *(uint64_t*)0x7fff001fedf8 = v3885;

    // 0x1805b0332: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v3958;

    // 0x1805b042f: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b04ef: mov dword ptr [rcx + rsi], edx
    *(uint8_t*)0x7fff001fed53 = 0x2;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x1;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x2000100;

    // 0x1805b0535: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x77 = 0x0;
    *(uint8_t*)0x76 = 0x0;
    *(uint8_t*)0x75 = 0x0;
    *(uint8_t*)0x74 = 0x78;
    *(uint32_t*)0x74 = 0x78;

    // 0x1805b057e: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1805b061a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4819;

    // 0x1805b064d: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x30;
    *(uint8_t*)0x7fff001fed4e = 0xbe;
    *(uint8_t*)0x7fff001fed4d = 0x37;
    *(uint8_t*)0x7fff001fed4c = 0xc4;
    *(uint8_t*)0x7fff001fed4b = 0xf;
    *(uint8_t*)0x7fff001fed4a = 0x84;
    *(uint8_t*)0x7fff001fed49 = 0x58;
    *(uint64_t*)0x7fff001fed48 = v4732;

    // 0x1805b0666: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1805b06ae: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1805b0733: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0xc8;
    *(uint32_t*)0x38 = 0xc8;

    // 0x1805b0776: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5244;

    // 0x1805b08c9: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b08e0: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0906: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0932: cmp r11d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0941: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0952: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b0984: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t378;
    *(uint8_t*)0x7fff001fed46 = t379;
    *(uint8_t*)0x7fff001fed45 = t380;
    *(uint8_t*)0x7fff001fed44 = t381;
    *(uint8_t*)0x7fff001fed43 = t382;
    *(uint8_t*)0x7fff001fed42 = t383;
    *(uint8_t*)0x7fff001fed41 = t384;
    *(uint64_t*)0x7fff001fed40 = v5911;

    // 0x1805b09ae: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5973;

    // 0x1805b09c4: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v6000;

    // 0x1805b09cb: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t385;
    *(uint8_t*)0x7fff001fee1e = t386;
    *(uint8_t*)0x7fff001fee1d = t387;
    *(uint8_t*)0x7fff001fee1c = t388;
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint64_t*)0x7fff001fee18 = v6015;

    // 0x1805b09d6: cmp rax, rsi
    *(bytes<0>*)<sym> = t392;

    // 0x1805b09d9: adc ecx, 0
    *(bytes<0>*)<sym> = t393;

    // 0x1805b0a0b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xd1;
    *(uint8_t*)0x7fff001fedbe = 0xcc;
    *(uint8_t*)0x7fff001fedbd = 0x8a;
    *(uint8_t*)0x7fff001fedbc = 0xeb;
    *(uint8_t*)0x7fff001fedbb = 0xf4;
    *(uint8_t*)0x7fff001fedba = 0x73;
    *(uint8_t*)0x7fff001fedb9 = 0xcb;
    *(uint64_t*)0x7fff001fedb8 = v6098;

    // 0x1805b0ae4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6353;

    // 0x1805b0aeb: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x35;
    *(uint8_t*)0x7fff001fedb6 = 0xb3;
    *(uint8_t*)0x7fff001fedb5 = 0x25;
    *(uint8_t*)0x7fff001fedb4 = 0x57;
    *(uint8_t*)0x7fff001fedb3 = 0x1;
    *(uint8_t*)0x7fff001fedb2 = 0xdb;
    *(uint8_t*)0x7fff001fedb1 = 0x80;
    *(uint64_t*)0x7fff001fedb0 = v6368;

    // 0x1805b0b3d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6dfe57564129934d;

    // 0x1805b0b75: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6531;

    // 0x1805b0c78: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x2;
    *(uint8_t*)0x7fff001fed9e = 0xc;
    *(uint8_t*)0x7fff001fed9d = 0x51;
    *(uint8_t*)0x7fff001fed9c = 0xdf;
    *(uint8_t*)0x7fff001fed9b = 0x4e;
    *(uint8_t*)0x7fff001fed9a = 0x15;
    *(uint8_t*)0x7fff001fed99 = 0xaf;
    *(uint64_t*)0x7fff001fed98 = v6832;

    // 0x1805b0c9b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6875;

    // 0x1805b0cc0: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6922;

    // 0x1805b0d06: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x20;
    *(uint8_t*)0x7fff001fee06 = 0x43;
    *(uint8_t*)0x7fff001fee05 = 0xe0;
    *(uint8_t*)0x7fff001fee04 = 0xcb;
    *(uint8_t*)0x7fff001fee03 = 0x7a;
    *(uint8_t*)0x7fff001fee02 = 0x41;
    *(uint8_t*)0x7fff001fee01 = 0x88;
    *(uint64_t*)0x7fff001fee00 = v7014;

    // 0x1805b0dd0: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6996;

    // 0x1805b0de9: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7268;

    // 0x1805b0e33: cmp r14, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x1805b0e67: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7405;

    // 0x1805b0e80: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t395;
    *(uint8_t*)0x7fff001fed8e = t396;
    *(uint8_t*)0x7fff001fed8d = t397;
    *(uint8_t*)0x7fff001fed8c = t398;
    *(uint8_t*)0x7fff001fed8b = t399;
    *(uint8_t*)0x7fff001fed8a = t400;
    *(uint8_t*)0x7fff001fed89 = t401;
    *(uint64_t*)0x7fff001fed88 = v7466;

    // 0x1805b0eb3: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t402;
    *(uint8_t*)0x7fff001fee2e = t403;
    *(uint8_t*)0x7fff001fee2d = t404;
    *(uint8_t*)0x7fff001fee2c = t405;
    *(uint8_t*)0x7fff001fee2b = t406;
    *(uint8_t*)0x7fff001fee2a = t407;
    *(uint8_t*)0x7fff001fee29 = t408;
    *(uint64_t*)0x7fff001fee28 = v7534;

    // 0x1805b0eee: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x87;
    *(uint8_t*)0x7fff001fedfe = 0x9d;
    *(uint8_t*)0x7fff001fedfd = 0xc3;
    *(uint8_t*)0x7fff001fedfc = 0x2d;
    *(uint8_t*)0x7fff001fedfb = 0xfb;
    *(uint8_t*)0x7fff001fedfa = 0x72;
    *(uint8_t*)0x7fff001fedf9 = 0x43;
    *(uint64_t*)0x7fff001fedf8 = v7618;

    // 0x1805b0f28: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t409;
    *(uint8_t*)0x7fff001fed6e = t410;
    *(uint8_t*)0x7fff001fed6d = t411;
    *(uint8_t*)0x7fff001fed6c = t412;
    *(uint8_t*)0x7fff001fed6b = t413;
    *(uint8_t*)0x7fff001fed6a = t414;
    *(uint8_t*)0x7fff001fed69 = t415;
    *(uint64_t*)0x7fff001fed68 = v7694;

    // 0x1805b0f8c: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x47;
    *(uint8_t*)0x7fff001fed96 = 0x51;
    *(uint8_t*)0x7fff001fed95 = 0x56;
    *(uint8_t*)0x7fff001fed94 = 0x45;
    *(uint8_t*)0x7fff001fed93 = 0xae;
    *(uint8_t*)0x7fff001fed92 = 0x8e;
    *(uint8_t*)0x7fff001fed91 = 0x82;
    *(uint64_t*)0x7fff001fed90 = v7790;

    // 0x1805b0fbb: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t416;
    *(uint8_t*)0x7fff001fed86 = t417;
    *(uint8_t*)0x7fff001fed85 = t418;
    *(uint8_t*)0x7fff001fed84 = t419;
    *(uint8_t*)0x7fff001fed83 = t420;
    *(uint8_t*)0x7fff001fed82 = t421;
    *(uint8_t*)0x7fff001fed81 = t422;
    *(uint64_t*)0x7fff001fed80 = v7847;

    // 0x1805b0fc9: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t423;
    *(uint8_t*)0x7fff001fed7e = t424;
    *(uint8_t*)0x7fff001fed7d = t425;
    *(uint8_t*)0x7fff001fed7c = t426;
    *(uint8_t*)0x7fff001fed7b = t427;
    *(uint8_t*)0x7fff001fed7a = t428;
    *(uint8_t*)0x7fff001fed79 = t429;
    *(uint64_t*)0x7fff001fed78 = v7870;

    // 0x1805b0fde: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7779;

    // 0x1805b0fe5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t430;
    *(uint8_t*)0x7fff001fed76 = t431;
    *(uint8_t*)0x7fff001fed75 = t432;
    *(uint8_t*)0x7fff001fed74 = t433;
    *(uint8_t*)0x7fff001fed73 = t434;
    *(uint8_t*)0x7fff001fed72 = t435;
    *(uint8_t*)0x7fff001fed71 = t436;
    *(uint64_t*)0x7fff001fed70 = v7914;

    // 0x1805b1024: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x23;
    *(uint8_t*)0x7fff001fee16 = 0x84;
    *(uint8_t*)0x7fff001fee15 = 0x7e;
    *(uint8_t*)0x7fff001fee14 = 0xd;
    *(uint8_t*)0x7fff001fee13 = 0x32;
    *(uint8_t*)0x7fff001fee12 = 0xa8;
    *(uint8_t*)0x7fff001fee11 = 0xf9;
    *(uint64_t*)0x7fff001fee10 = v7976;

    // 0x1805b1079: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b107f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x8f994;

    // 0x1805b10c3: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b10d9: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x106995;

    // 0x1805b110d: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xfff71ee1;

    // 0x1805b1122: mov qword ptr [r13 + r14], rdx
    *(uint8_t*)0x7fff001fed67 = 0xd1;
    *(uint8_t*)0x7fff001fed66 = 0xcc;
    *(uint8_t*)0x7fff001fed65 = 0x8a;
    *(uint8_t*)0x7fff001fed64 = 0xeb;
    *(uint8_t*)0x7fff001fed63 = 0xf4;
    *(uint8_t*)0x7fff001fed62 = 0x73;
    *(uint8_t*)0x7fff001fed61 = 0xcb;
    *(uint64_t*)0x7fff001fed60 = v8363;

    // 0x1805b1135: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b1140: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805b11a1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffe0464;

    // 0x1805b11c9: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x13e3ee;

    // 0x1805b11db: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfff3e3ee;

    // 0x1805b120c: cmp r12d, edx
    *(bytes<0>*)<sym> = 0xffffd7f9;

    // 0x1805b121a: mov qword ptr [rbx], r12
    *(uint8_t*)0x7fff001fee47 = 0x87;
    *(uint8_t*)0x7fff001fee46 = 0x9d;
    *(uint8_t*)0x7fff001fee45 = 0xc3;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0xfb;
    *(uint8_t*)0x7fff001fee42 = 0x72;
    *(uint8_t*)0x7fff001fee41 = 0x43;
    *(uint64_t*)0x7fff001fee40 = v8735;

    // 0x1805b1224: mov qword ptr [rbx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t437;
    *(uint8_t*)0x7fff001fee7e = t438;
    *(uint8_t*)0x7fff001fee7d = t439;
    *(uint8_t*)0x7fff001fee7c = t440;
    *(uint8_t*)0x7fff001fee7b = t441;
    *(uint8_t*)0x7fff001fee7a = t442;
    *(uint8_t*)0x7fff001fee79 = t443;
    *(uint64_t*)0x7fff001fee78 = v8748;

    // 0x1805b122f: mov qword ptr [rbx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t444;
    *(uint8_t*)0x7fff001feebe = t445;
    *(uint8_t*)0x7fff001feebd = t446;
    *(uint8_t*)0x7fff001feebc = t447;
    *(uint8_t*)0x7fff001feebb = t448;
    *(uint8_t*)0x7fff001feeba = t449;
    *(uint8_t*)0x7fff001feeb9 = t450;
    *(uint64_t*)0x7fff001feeb8 = v8761;

    // 0x1805b123a: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t451;
    *(uint8_t*)0x7fff001feec6 = t452;
    *(uint8_t*)0x7fff001feec5 = t453;
    *(uint8_t*)0x7fff001feec4 = t454;
    *(uint8_t*)0x7fff001feec3 = t455;
    *(uint8_t*)0x7fff001feec2 = t456;
    *(uint8_t*)0x7fff001feec1 = t457;
    *(uint64_t*)0x7fff001feec0 = v8774;

    // 0x1805b1248: mov qword ptr [rbx + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = 0x47;
    *(uint8_t*)0x7fff001feee6 = 0x51;
    *(uint8_t*)0x7fff001feee5 = 0x56;
    *(uint8_t*)0x7fff001feee4 = 0x45;
    *(uint8_t*)0x7fff001feee3 = 0xae;
    *(uint8_t*)0x7fff001feee2 = 0x8e;
    *(uint8_t*)0x7fff001feee1 = 0x82;
    *(uint64_t*)0x7fff001feee0 = v8787;

    // 0x1805b1256: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t458;
    *(uint8_t*)0x7fff001fef36 = t459;
    *(uint8_t*)0x7fff001fef35 = t460;
    *(uint8_t*)0x7fff001fef34 = t461;
    *(uint8_t*)0x7fff001fef33 = t462;
    *(uint8_t*)0x7fff001fef32 = t463;
    *(uint8_t*)0x7fff001fef31 = t464;
    *(uint64_t*)0x7fff001fef30 = v8800;

    // 0x1805b1264: mov qword ptr [rbx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v8813;

    // 0x1805b126f: mov qword ptr [rbx + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = 0x23;
    *(uint8_t*)0x7fff001fef7e = 0x84;
    *(uint8_t*)0x7fff001fef7d = 0x7e;
    *(uint8_t*)0x7fff001fef7c = 0xd;
    *(uint8_t*)0x7fff001fef7b = 0x32;
    *(uint8_t*)0x7fff001fef7a = 0xa8;
    *(uint8_t*)0x7fff001fef79 = 0xf9;
    *(uint64_t*)0x7fff001fef78 = v8826;

    // 0x1805b127f: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fd7f9;

    // 0x1805b1357: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0xd7;
    *(uint8_t*)0x7fff001fefb6 = 0x95;
    *(uint8_t*)0x7fff001fefb5 = 0xf5;
    *(uint8_t*)0x7fff001fefb4 = 0x48;
    *(uint8_t*)0x7fff001fefb3 = 0x6;
    *(uint8_t*)0x7fff001fefb2 = 0xdc;
    *(uint8_t*)0x7fff001fefb1 = 0x44;
    *(uint64_t*)0x7fff001fefb0 = v9111;

    // 0x1805b1397: mov qword ptr [rbx + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = 0x58;
    *(uint8_t*)0x7fff001fefbe = 0x36;
    *(uint8_t*)0x7fff001fefbd = 0x12;
    *(uint8_t*)0x7fff001fefbc = 0xcb;
    *(uint8_t*)0x7fff001fefbb = 0x89;
    *(uint8_t*)0x7fff001fefba = 0x1e;
    *(uint8_t*)0x7fff001fefb9 = 0x3f;
    *(uint64_t*)0x7fff001fefb8 = v9173;

    // 0x1805b13e4: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x4b;
    *(uint8_t*)0x7fff001fefde = 0xcb;
    *(uint8_t*)0x7fff001fefdd = 0x41;
    *(uint8_t*)0x7fff001fefdc = 0xc7;
    *(uint8_t*)0x7fff001fefdb = 0x5;
    *(uint8_t*)0x7fff001fefda = 0x4e;
    *(uint8_t*)0x7fff001fefd9 = 0x31;
    *(uint64_t*)0x7fff001fefd8 = v9274;

    // 0x1803aafe6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x1803aafeb;

    // 0x1803aaff3: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x1803aaff5;

    // 0xd795f54806dc5896: add byte ptr [rax], al
    *(uint8_t*)0xd795f54806dc4408 = 0x40;
```
