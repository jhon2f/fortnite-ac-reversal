# Devirtualized pseudocode — chain bdll_1803bce90

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bce90` |
| seed | `0xf35d0c145186c2e` |
| insns_emulated | `3600` |
| expected_insns | `910` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x79466efd9594096e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 894 |
| raw mem_writes | 6290 |
| stmts after lifting | 2070 |
| constant-only writes before fold | 1140 |
| constant-only writes after fold  | 1140 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 576 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001fefd0
   rdx = 0x8ec14c497d38fde1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x79466efd95940970
```

## CSE common sub-expressions

```
    t1 = (v4930 ^ v4926)
    t2 = (v4932 * v4926)
    t3 = (v4943 >> 0x3c)
    t4 = (v4952 >> 0x20)
    t5 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
    t6 = (v4970 ^ v4968)
    t7 = (v4972 * v4968)
    t8 = (v4983 >> 0x3c)
    t9 = (v4992 >> 0x20)
   t10 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
   t11 = (v4961 ^ v4939)
   t12 = (v5008 * v4926)
   t13 = (v5001 ^ v4979)
   t14 = (v5019 * v4968)
   t15 = (v5026 ^ v5015)
   t16 = (v5037 ^ v5030)
   t17 = (v5048 ^ v5046)
   t18 = (v5050 * v5046)
   t19 = (v5061 >> 0x3c)
   t20 = (v5070 >> 0x20)
   t21 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t22 = (v5079 ^ v5057)
   t23 = (v5086 * v5046)
   t24 = (v5093 ^ v5015)
   t25 = (v5104 ^ v5097)
   t26 = (v5106 | v5039)
   t27 = concat(0x0, ((v5194 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v5194 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v5207 ^ v5205)
   t30 = (v5209 * v5205)
   t31 = (v5220 >> 0x3c)
   t32 = (v5229 >> 0x20)
   t33 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
   t34 = (v5238 ^ v5216)
   t35 = (v5245 * v5205)
   t36 = (v5252 ^ v5015)
   t37 = concat(0x0, ((v5271 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5278)
   t39 = zext<?>(v5281)
   t40 = (v5291 ^ v5289)
   t41 = (v5293 * v5289)
   t42 = (v5304 >> 0x3c)
   t43 = (v5313 >> 0x20)
   t44 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
   t45 = (v5322 ^ v5300)
   t46 = (v5329 * v5289)
   t47 = (v5336 ^ v5015)
   t48 = (v5340 - v4918)
   t49 = (v5347 - v5145)
   t50 = (v5371 + v5363)
   t51 = (v5373 * v5282)
   t52 = (v5401 + v5409)
   t53 = -(v5654)
   t54 = (v5644 - v5654)
   t55 = (v5749 - v5654)
   t56 = (v5757 - v5785)
   t57 = (v5781 - v5785)
   t58 = (v5805 + v5785)
   t59 = (v5833 * v5282)
   t60 = (v5841 + v5853)
   t61 = (v6000 & v6002)
   t62 = (v6004 + v6004)
   t63 = (v5992 + v6002)
   t64 = (v6019 - v6011)
   t65 = (v6044 >> 0x24)
   t66 = zext<?>(v6062)
   t67 = (v6070 & v6072)
   t68 = (v6034 & v6072)
   t69 = (v6088 >> 0x25)
   t70 = zext<?>(v6112)
   t71 = (v6036 & v6072)
   t72 = zext<?>(v6136)
   t73 = (v6137 << 0x25)
   t74 = (v6171 | v6121)
   t75 = (v6209 ^ v6002)
   t76 = (v6253 - v6185)
   t77 = (v6291 - v6272)
   t78 = (v6304 + v6336)
   t79 = -(v6272)
   t80 = (v6360 - v6272)
   t81 = (v6272 + v6348)
   t82 = (v6352 - v6348)
   t83 = (v6362 - v6348)
   t84 = (v6402 * v5282)
   t85 = (v6412 + v6394)
   t86 = (v6515 + v6539)
   t87 = (v6519 - v6543)
   t88 = (v6580 - v6539)
   t89 = (v6570 ^ v3057)
   t90 = (v6603 - v6539)
   t91 = (v6621 - v6539)
   t92 = (v6657 - v6683)
   t93 = (v6667 - v6683)
   t94 = (v6675 + v6683)
   t95 = (v6719 * v6410)
   t96 = (v6727 + v6748)
   t97 = (v6771 - v6289)
   t98 = (v6773 - v6282)
   t99 = (v6828 + v6781)
  t100 = (v6907 | v6735)
  t101 = -(v7007)
  t102 = (v7124 * v6830)
  t103 = (v7139 + v7131)
  t104 = (v6997 - v7007)
  t105 = (v7200 * v7122)
  t106 = (v7208 + v7216)
  t107 = (v7239 - v7241)
  t108 = (v7243 * v6943)
  t109 = (v7251 + v7241)
  t110 = (v7308 * v6914)
  t111 = (v7320 + v7316)
  t112 = (v7399 + v5413)
  t113 = (v7415 + v7407)
  t114 = (v7467 * v7589)
  t115 = (v7595 >> 0x20)
  t116 = (v7604 >> 0x3c)
  t117 = (v7597 >> (zext<64>(extract<7:0>(v7606)) & 0x3f))
  t118 = (v7613 ^ v7591)
  t119 = (v7620 * v7589)
  t120 = (v7627 ^ v7585)
  t121 = (v7638 * v7631)
  t122 = (v7644 ^ v7585)
  t123 = (v7646 ^ v7640)
  t124 = (v7660 * v7631)
  t125 = (v7666 - v7662)
  t126 = extract<63:56>(v2059)
  t127 = extract<55:48>(v2059)
  t128 = extract<47:40>(v2059)
  t129 = extract<39:32>(v2059)
  t130 = extract<31:24>(v2059)
  t131 = extract<23:16>(v2059)
  t132 = extract<15:8>(v2059)
  t133 = extract<63:56>(v2050)
  t134 = extract<55:48>(v2050)
  t135 = extract<47:40>(v2050)
  t136 = extract<39:32>(v2050)
  t137 = extract<31:24>(v2050)
  t138 = extract<23:16>(v2050)
  t139 = extract<15:8>(v2050)
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2049)
  t155 = extract<55:48>(v2049)
  t156 = extract<47:40>(v2049)
  t157 = extract<39:32>(v2049)
  t158 = extract<31:24>(v2049)
  t159 = extract<23:16>(v2049)
  t160 = extract<15:8>(v2049)
  t161 = extract<63:56>(v2055)
  t162 = extract<55:48>(v2055)
  t163 = extract<47:40>(v2055)
  t164 = extract<39:32>(v2055)
  t165 = extract<31:24>(v2055)
  t166 = extract<23:16>(v2055)
  t167 = extract<15:8>(v2055)
  t168 = extract<63:56>(v2054)
  t169 = extract<55:48>(v2054)
  t170 = extract<47:40>(v2054)
  t171 = extract<39:32>(v2054)
  t172 = extract<31:24>(v2054)
  t173 = extract<23:16>(v2054)
  t174 = extract<15:8>(v2054)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2247)
  t183 = extract<55:48>(v2247)
  t184 = extract<47:40>(v2247)
  t185 = extract<39:32>(v2247)
  t186 = extract<31:24>(v2247)
  t187 = extract<23:16>(v2247)
  t188 = extract<15:8>(v2247)
  t189 = extract<63:56>(v2058)
  t190 = extract<55:48>(v2058)
  t191 = extract<47:40>(v2058)
  t192 = extract<39:32>(v2058)
  t193 = extract<31:24>(v2058)
  t194 = extract<23:16>(v2058)
  t195 = extract<15:8>(v2058)
  t196 = extract<63:56>(v2053)
  t197 = extract<55:48>(v2053)
  t198 = extract<47:40>(v2053)
  t199 = extract<39:32>(v2053)
  t200 = extract<31:24>(v2053)
  t201 = extract<23:16>(v2053)
  t202 = extract<15:8>(v2053)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2818)
  t211 = extract<55:48>(v2818)
  t212 = extract<47:40>(v2818)
  t213 = extract<39:32>(v2818)
  t214 = extract<31:24>(v2818)
  t215 = extract<23:16>(v2818)
  t216 = extract<15:8>(v2818)
  t217 = extract<63:56>(v2831)
  t218 = extract<55:48>(v2831)
  t219 = extract<47:40>(v2831)
  t220 = extract<39:32>(v2831)
  t221 = extract<31:24>(v2831)
  t222 = extract<23:16>(v2831)
  t223 = extract<15:8>(v2831)
  t224 = extract<63:56>(v2979)
  t225 = extract<55:48>(v2979)
  t226 = extract<47:40>(v2979)
  t227 = extract<39:32>(v2979)
  t228 = extract<31:24>(v2979)
  t229 = extract<23:16>(v2979)
  t230 = extract<15:8>(v2979)
  t231 = extract<63:56>(v2992)
  t232 = extract<55:48>(v2992)
  t233 = extract<47:40>(v2992)
  t234 = extract<39:32>(v2992)
  t235 = extract<31:24>(v2992)
  t236 = extract<23:16>(v2992)
  t237 = extract<15:8>(v2992)
  t238 = extract<63:56>(v3005)
  t239 = extract<55:48>(v3005)
  t240 = extract<47:40>(v3005)
  t241 = extract<39:32>(v3005)
  t242 = extract<31:24>(v3005)
  t243 = extract<23:16>(v3005)
  t244 = extract<15:8>(v3005)
  t245 = extract<63:56>(v3018)
  t246 = extract<55:48>(v3018)
  t247 = extract<47:40>(v3018)
  t248 = extract<39:32>(v3018)
  t249 = extract<31:24>(v3018)
  t250 = extract<23:16>(v3018)
  t251 = extract<15:8>(v3018)
  t252 = extract<63:56>(v3031)
  t253 = extract<55:48>(v3031)
  t254 = extract<47:40>(v3031)
  t255 = extract<39:32>(v3031)
  t256 = extract<31:24>(v3031)
  t257 = extract<23:16>(v3031)
  t258 = extract<15:8>(v3031)
  t259 = extract<63:56>(v3044)
  t260 = extract<55:48>(v3044)
  t261 = extract<47:40>(v3044)
  t262 = extract<39:32>(v3044)
  t263 = extract<31:24>(v3044)
  t264 = extract<23:16>(v3044)
  t265 = extract<15:8>(v3044)
  t266 = extract<63:56>(v3057)
  t267 = extract<55:48>(v3057)
  t268 = extract<47:40>(v3057)
  t269 = extract<39:32>(v3057)
  t270 = extract<31:24>(v3057)
  t271 = extract<23:16>(v3057)
  t272 = extract<15:8>(v3057)
  t273 = extract<63:56>(v3083)
  t274 = extract<55:48>(v3083)
  t275 = extract<47:40>(v3083)
  t276 = extract<39:32>(v3083)
  t277 = extract<31:24>(v3083)
  t278 = extract<23:16>(v3083)
  t279 = extract<15:8>(v3083)
  t280 = extract<63:56>(v4775)
  t281 = extract<55:48>(v4775)
  t282 = extract<47:40>(v4775)
  t283 = extract<39:32>(v4775)
  t284 = extract<31:24>(v4775)
  t285 = extract<23:16>(v4775)
  t286 = extract<15:8>(v4775)
  t287 = (v5256 - v5263)
  t288 = (((v5194 == 1) ? 0x1 : 0x0) & 0x1)
  t289 = zext<?>(v5277)
  t290 = (extract<31:0>(v5275) & v5278)
  t291 = extract<63:56>(v5413)
  t292 = extract<55:48>(v5413)
  t293 = extract<47:40>(v5413)
  t294 = extract<39:32>(v5413)
  t295 = extract<31:24>(v5413)
  t296 = extract<23:16>(v5413)
  t297 = extract<15:8>(v5413)
  t298 = (extract<31:0>(v6046) & 0x50f663c)
  t299 = (v6081 - v6074)
  t300 = ((0x287b31e + extract<31:0>(v6090)) + zext<?>(v6106))
  t301 = (v6081 - v6121)
  t302 = (v6112 - (v6062 + zext<?>(v6130)))
  t303 = extract<63:56>(v6147)
  t304 = extract<55:48>(v6147)
  t305 = extract<47:40>(v6147)
  t306 = extract<39:32>(v6147)
  t307 = extract<31:24>(v6147)
  t308 = extract<23:16>(v6147)
  t309 = extract<15:8>(v6147)
  t310 = extract<63:56>(v5895)
  t311 = extract<55:48>(v5895)
  t312 = extract<47:40>(v5895)
  t313 = extract<39:32>(v5895)
  t314 = extract<31:24>(v5895)
  t315 = extract<23:16>(v5895)
  t316 = extract<15:8>(v5895)
  t317 = extract<63:56>(v6178)
  t318 = extract<55:48>(v6178)
  t319 = extract<47:40>(v6178)
  t320 = extract<39:32>(v6178)
  t321 = extract<31:24>(v6178)
  t322 = extract<23:16>(v6178)
  t323 = extract<15:8>(v6178)
  t324 = extract<63:56>(v6416)
  t325 = extract<55:48>(v6416)
  t326 = extract<47:40>(v6416)
  t327 = extract<39:32>(v6416)
  t328 = extract<31:24>(v6416)
  t329 = extract<23:16>(v6416)
  t330 = extract<15:8>(v6416)
  t331 = extract<63:56>(v6410)
  t332 = extract<55:48>(v6410)
  t333 = extract<47:40>(v6410)
  t334 = extract<39:32>(v6410)
  t335 = extract<31:24>(v5281)
  t336 = extract<23:16>(v5281)
  t337 = extract<15:8>(v5281)
  t338 = extract<63:56>(v6752)
  t339 = extract<55:48>(v6752)
  t340 = extract<47:40>(v6752)
  t341 = extract<39:32>(v6752)
  t342 = extract<31:24>(v6752)
  t343 = extract<23:16>(v6752)
  t344 = extract<15:8>(v6752)
  t345 = extract<63:56>(v6943)
  t346 = extract<55:48>(v6943)
  t347 = extract<47:40>(v6943)
  t348 = extract<39:32>(v6943)
  t349 = extract<31:24>(v6943)
  t350 = extract<23:16>(v6943)
  t351 = extract<15:8>(v6943)
  t352 = extract<63:56>(v7147)
  t353 = extract<55:48>(v7147)
  t354 = extract<47:40>(v7147)
  t355 = extract<39:32>(v7147)
  t356 = extract<31:24>(v7147)
  t357 = extract<23:16>(v7147)
  t358 = extract<15:8>(v7147)
  t359 = extract<63:56>(v7220)
  t360 = extract<55:48>(v7220)
  t361 = extract<47:40>(v7220)
  t362 = extract<39:32>(v7220)
  t363 = extract<31:24>(v7220)
  t364 = extract<23:16>(v7220)
  t365 = extract<15:8>(v7220)
  t366 = extract<63:56>(v7255)
  t367 = extract<55:48>(v7255)
  t368 = extract<47:40>(v7255)
  t369 = extract<39:32>(v7255)
  t370 = extract<31:24>(v7255)
  t371 = extract<23:16>(v7255)
  t372 = extract<15:8>(v7255)
  t373 = extract<63:56>(v7328)
  t374 = extract<55:48>(v7328)
  t375 = extract<47:40>(v7328)
  t376 = extract<39:32>(v7328)
  t377 = extract<31:24>(v7328)
  t378 = extract<23:16>(v7328)
  t379 = extract<15:8>(v7328)
  t380 = extract<63:56>(v7477)
  t381 = extract<55:48>(v7477)
  t382 = extract<47:40>(v7477)
  t383 = extract<39:32>(v7477)
  t384 = extract<31:24>(v7477)
  t385 = extract<23:16>(v7477)
  t386 = extract<15:8>(v7477)
  t387 = extract<63:56>(v7493)
  t388 = extract<55:48>(v7493)
  t389 = extract<47:40>(v7493)
  t390 = extract<39:32>(v7493)
  t391 = extract<31:24>(v7493)
  t392 = extract<23:16>(v7493)
  t393 = extract<15:8>(v7493)
  t394 = extract<63:56>(v7451)
  t395 = extract<55:48>(v7451)
  t396 = extract<47:40>(v7451)
  t397 = extract<39:32>(v7451)
  t398 = extract<31:24>(v7451)
  t399 = extract<23:16>(v7451)
  t400 = extract<15:8>(v7451)
  t401 = extract<63:56>(v7485)
  t402 = extract<55:48>(v7485)
  t403 = extract<47:40>(v7485)
  t404 = extract<39:32>(v7485)
  t405 = extract<31:24>(v7485)
  t406 = extract<23:16>(v7485)
  t407 = extract<15:8>(v7485)
  t408 = extract<7:0>(v7662)
  t409 = (0x2 * extract<7:0>(v7662))
  t410 = (0x3 * extract<7:0>(v7662))
  t411 = (0x4 * extract<7:0>(v7662))
  t412 = (0x5 * extract<7:0>(v7662))
  t413 = (0x6 * extract<7:0>(v7662))
  t414 = (0x7 * extract<7:0>(v7662))
  t415 = (0x8 * extract<7:0>(v7662))
  t416 = (0x9 * extract<7:0>(v7662))
  t417 = (0xa * extract<7:0>(v7662))
  t418 = (0xb * extract<7:0>(v7662))
  t419 = (0xc * extract<7:0>(v7662))
  t420 = (0xd * extract<7:0>(v7662))
  t421 = (0xe * extract<7:0>(v7662))
  t422 = (0xf * extract<7:0>(v7662))
  t423 = (0x10 * extract<7:0>(v7662))
  t424 = (0x11 * extract<7:0>(v7662))
  t425 = (0x12 * extract<7:0>(v7662))
  t426 = (0x13 * extract<7:0>(v7662))
  t427 = (0x14 * extract<7:0>(v7662))
  t428 = (0x15 * extract<7:0>(v7662))
  t429 = (0x16 * extract<7:0>(v7662))
  t430 = (0x17 * extract<7:0>(v7662))
  t431 = (0x18 * extract<7:0>(v7662))
  t432 = (0x19 * extract<7:0>(v7662))
  t433 = (0x1a * extract<7:0>(v7662))
  t434 = (0x1b * extract<7:0>(v7662))
  t435 = (0x1c * extract<7:0>(v7662))
  t436 = (0x1d * extract<7:0>(v7662))
  t437 = (0x1e * extract<7:0>(v7662))
  t438 = (0x1f * extract<7:0>(v7662))
  t439 = (0x20 * extract<7:0>(v7662))
  t440 = (0x21 * extract<7:0>(v7662))
  t441 = (0x22 * extract<7:0>(v7662))
  t442 = (0x23 * extract<7:0>(v7662))
  t443 = (0x24 * extract<7:0>(v7662))
  t444 = (0x25 * extract<7:0>(v7662))
  t445 = (0x26 * extract<7:0>(v7662))
  t446 = (0x27 * extract<7:0>(v7662))
  t447 = (0x28 * extract<7:0>(v7662))
  t448 = (0x29 * extract<7:0>(v7662))
  t449 = (0x2a * extract<7:0>(v7662))
  t450 = (0x2b * extract<7:0>(v7662))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021c0c5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814d8321: mov rbp, rsp
    rbp = v2783;

    // 0x1814d832b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1814d8333: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1814d833f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1814d8348: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1814d8385: mov r8, rsi
    r8 = v2897;

    // 0x1814d8388: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1814d839a: mov rdx, rax
    rdx = v2905;

    // 0x1814d83ad: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1814d83b9: imul rsi, r8
    rsi = v2925;

    // 0x1814d83bd: mov r13, r8
    r13 = v2899;

    // 0x1814d83ca: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1814d83d6: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1814d83e5: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1814d83f4: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1814d8403: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1814d8412: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1814d841e: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1814d842a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1814d8436: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1814d8442: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x1814d8469: mov rsi, r10
    rsi = v3111;

    // 0x1814d846c: xor rsi, rdx
    rsi = v3113;

    // 0x1814d8473: mov rcx, rsi
    rcx = v3124;

    // 0x1814d847a: mov r11, rsi
    r11 = v3124;

    // 0x1814d848e: mov r8, r10
    r8 = v3111;

    // 0x1814d8491: xor r8, rdi
    r8 = v3153;

    // 0x1814d8498: mov rcx, r8
    rcx = v3164;

    // 0x1814d849f: mov rbx, r8
    rbx = v3164;

    // 0x1814d84df: mov r15, r9
    r15 = v2901;

    // 0x1814d8509: mov rbx, r10
    rbx = v3111;

    // 0x1814d850c: xor rbx, r8
    rbx = v3295;

    // 0x1814d8513: mov rcx, rbx
    rcx = v3306;

    // 0x1814d851a: mov r14, rbx
    r14 = v3306;

    // 0x1814d854b: or rcx, r9
    rcx = v3275;

    // 0x1814d855b: mov r9, r10
    r9 = v3111;

    // 0x1814d855e: xor r9, r8
    r9 = v3398;

    // 0x1814d8565: mov rcx, r9
    rcx = v3409;

    // 0x1814d856c: mov r14, r9
    r14 = v3409;

    // 0x1814d85ac: imul rdi, rcx
    rdi = v3238;

    // 0x1814d85b9: imul rsi, r13
    rsi = v3520;

    // 0x1814d85ca: mov rax, r10
    rax = v3111;

    // 0x1814d85da: add rsi, r10
    rsi = v3567;

    // 0x1814d85e0: mov rcx, r10
    rcx = v3111;

    // 0x1814d8614: mov r14, r13
    r14 = v3613;

    // 0x1814d861b: mov rdx, r13
    rdx = v3613;

    // 0x1814d861e: mov rsi, rdi
    rsi = v3556;

    // 0x1814d8624: mov rdi, r13
    rdi = v3613;

    // 0x1814d862d: mov r8, r10
    r8 = v3111;

    // 0x1814d8630: sub r8, r13
    r8 = v3687;

    // 0x1814d8633: mov rax, r8
    rax = v3689;

    // 0x1814d8675: mov rdi, r10
    rdi = v3111;

    // 0x1814d867b: mov r8, rsi
    r8 = v3661;

    // 0x1814d8681: mov rsi, r13
    rsi = v3613;

    // 0x1814d8684: sub rsi, r10
    rsi = v3836;

    // 0x1814d86c7: or r9, rax
    r9 = v3699;

    // 0x1814d86d4: mov rdx, r9
    rdx = v3965;

    // 0x1814d86d7: xor rdx, r10
    rdx = v3972;

    // 0x1814d86de: mov rcx, rdx
    rcx = v3983;

    // 0x1814d86e5: mov r12, rdx
    r12 = v3983;

    // 0x1814d86f9: mov rsi, r9
    rsi = v3965;

    // 0x1814d86fc: xor rsi, r8
    rsi = v4012;

    // 0x1814d8703: mov rcx, rsi
    rcx = v4023;

    // 0x1814d870a: mov rax, rsi
    rax = v4023;

    // 0x1814d873c: mov r8, r9
    r8 = v3965;

    // 0x1814d873f: xor r8, rsi
    r8 = v4090;

    // 0x1814d8746: mov rcx, r8
    rcx = v4101;

    // 0x1814d874d: mov r10, r8
    r10 = v4101;

    // 0x1814d877b: xor r9, rdx
    r9 = v4164;

    // 0x1814d8782: mov rcx, r9
    rcx = v4173;

    // 0x1814d8789: mov r8, r9
    r8 = v4173;

    // 0x1814d87c4: mov r12, qword ptr [rbp - 0x28]
    r12 = v3490;

    // 0x1814d87cb: imul r15, rbx
    r15 = v3642;

    // 0x1814d87cf: mov rax, qword ptr [rbp - 0x70]
    rax = v2901;

    // 0x1814d87e7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2844;

    // 0x1814d881b: mov rax, qword ptr [rbp - 0x68]
    rax = v3070;

    // 0x1814d883e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3111;

    // 0x1814d8842: xor rsi, rax
    rsi = v4382;

    // 0x1814d8849: mov rcx, rsi
    rcx = v4393;

    // 0x1814d8850: mov rdi, rsi
    rdi = v4393;

    // 0x1814d885a: add rbx, r8
    rbx = v4374;

    // 0x1814d885d: add r14, r8
    r14 = v4374;

    // 0x1814d8881: mov rdi, r13
    rdi = v3613;

    // 0x1814d8884: xor rdi, rsi
    rdi = v4466;

    // 0x1814d888b: mov rcx, rdi
    rcx = v4477;

    // 0x1814d8892: mov rax, rdi
    rax = v4477;

    // 0x1814d88a9: mov r10, r13
    r10 = v3613;

    // 0x1814d88ac: xor r10, r9
    r10 = v4513;

    // 0x1814d88b3: mov rcx, r10
    rcx = v4524;

    // 0x1814d88ba: mov rdi, r10
    rdi = v4524;

    // 0x1814d88c1: shr rdi, cl
    rdi = v4539;

    // 0x1814d88dc: mov r9, r13
    r9 = v3613;

    // 0x1814d88df: xor r9, rsi
    r9 = v4575;

    // 0x1814d88e6: mov rcx, r9
    rcx = v4586;

    // 0x1814d88ed: mov r10, r9
    r10 = v4586;

    // 0x1814d8922: mov r9, r10
    r9 = v4651;

    // 0x1814d8925: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3622;

    // 0x1814d892f: mov r11, qword ptr [rbp - 0x38]
    r11 = v2899;

    // 0x1814d8933: imul r9, r11
    r9 = v4665;

    // 0x1814d8937: imul rbx, r11
    rbx = v4422;

    // 0x1814d893b: imul r14, r11
    r14 = v4430;

    // 0x1814d893f: imul r8, r12
    r8 = v4458;

    // 0x1814d896d: mov rdi, r13
    rdi = v3613;

    // 0x1814d8970: xor rdi, rdx
    rdi = v4735;

    // 0x1814d8977: mov rcx, rdi
    rcx = v4746;

    // 0x1814d897e: mov r9, rdi
    r9 = v4746;

    // 0x1814d8985: shr r9, cl
    r9 = v4761;

    // 0x1814d8988: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3044;

    // 0x1814d89b1: mov rdi, rcx
    rdi = v4820;

    // 0x1814d89c2: xor r13, rdx
    r13 = v4840;

    // 0x1814d89c9: mov rcx, r13
    rcx = v4849;

    // 0x1814d89d0: mov rsi, r13
    rsi = v4849;

    // 0x1814d89f8: add rax, r8
    rax = v4687;

    // 0x1814d8a05: mov r14, qword ptr [rbp - 0x40]
    r14 = v3083;

    // 0x1814d8a09: mov rdi, r14
    rdi = v4928;

    // 0x1814d8a0c: xor rdi, rdx
    rdi = t1;

    // 0x1814d8a0f: imul rdi, rdx
    rdi = t2;

    // 0x1814d8a13: mov rcx, rdi
    rcx = v4939;

    // 0x1814d8a16: shr rcx, 0x3c
    rcx = t3;

    // 0x1814d8a1a: mov rsi, rdi
    rsi = v4939;

    // 0x1814d8a1d: shr rsi, 0x20
    rsi = t4;

    // 0x1814d8a21: shr rsi, cl
    rsi = t5;

    // 0x1814d8a2e: mov r9, r14
    r9 = v4928;

    // 0x1814d8a31: xor r9, r8
    r9 = t6;

    // 0x1814d8a34: imul r9, r8
    r9 = t7;

    // 0x1814d8a38: mov rcx, r9
    rcx = v4979;

    // 0x1814d8a3b: shr rcx, 0x3c
    rcx = t8;

    // 0x1814d8a3f: mov r10, r9
    r10 = v4979;

    // 0x1814d8a42: shr r10, 0x20
    r10 = t9;

    // 0x1814d8a46: shr r10, cl
    r10 = t10;

    // 0x1814d8a49: xor rsi, rdi
    rsi = t11;

    // 0x1814d8a4c: imul rsi, rdx
    rsi = t12;

    // 0x1814d8a50: xor r10, r9
    r10 = t13;

    // 0x1814d8a53: imul r10, r8
    r10 = t14;

    // 0x1814d8a57: xor r10, rsi
    r10 = t15;

    // 0x1814d8a64: xor r9, r10
    r9 = t16;

    // 0x1814d8a71: mov rdi, r14
    rdi = v4928;

    // 0x1814d8a74: xor rdi, rdx
    rdi = t17;

    // 0x1814d8a77: imul rdi, rdx
    rdi = t18;

    // 0x1814d8a7b: mov rcx, rdi
    rcx = v5057;

    // 0x1814d8a7e: shr rcx, 0x3c
    rcx = t19;

    // 0x1814d8a82: mov r8, rdi
    r8 = v5057;

    // 0x1814d8a85: shr r8, 0x20
    r8 = t20;

    // 0x1814d8a89: shr r8, cl
    r8 = t21;

    // 0x1814d8a8c: xor r8, rdi
    r8 = t22;

    // 0x1814d8a8f: imul r8, rdx
    r8 = t23;

    // 0x1814d8a93: xor r8, rsi
    r8 = t24;

    // 0x1814d8aa0: xor rcx, r8
    rcx = t25;

    // 0x1814d8abd: imul rbx, rdx
    rbx = v5124;

    // 0x1814d8ac1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3070;

    // 0x1814d8aea: or rcx, r9
    rcx = t26;

    // 0x1814d8aed: sete dil
    rdi = t27;

    // 0x1814d8af1: and dil, r11b
    rdi = t28;

    // 0x1814d8afe: mov r10, r14
    r10 = v4928;

    // 0x1814d8b01: xor r10, r9
    r10 = t29;

    // 0x1814d8b04: imul r10, r9
    r10 = t30;

    // 0x1814d8b08: mov rcx, r10
    rcx = v5216;

    // 0x1814d8b0b: shr rcx, 0x3c
    rcx = t31;

    // 0x1814d8b0f: mov r11, r10
    r11 = v5216;

    // 0x1814d8b12: shr r11, 0x20
    r11 = t32;

    // 0x1814d8b16: shr r11, cl
    r11 = t33;

    // 0x1814d8b19: xor r11, r10
    r11 = t34;

    // 0x1814d8b1c: imul r11, r9
    r11 = t35;

    // 0x1814d8b20: xor r11, rsi
    r11 = t36;

    // 0x1814d8b36: sete r15b
    r15 = t37;

    // 0x1814d8b3a: movzx ecx, dil
    rcx = t38;

    // 0x1814d8b3e: and r15d, ecx
    r15 = t39;

    // 0x1814d8b4b: mov r10, r14
    r10 = v4928;

    // 0x1814d8b4e: xor r10, rdi
    r10 = t40;

    // 0x1814d8b51: imul r10, rdi
    r10 = t41;

    // 0x1814d8b55: mov rcx, r10
    rcx = v5300;

    // 0x1814d8b58: shr rcx, 0x3c
    rcx = t42;

    // 0x1814d8b5c: mov r9, r10
    r9 = v5300;

    // 0x1814d8b5f: shr r9, 0x20
    r9 = t43;

    // 0x1814d8b63: shr r9, cl
    r9 = t44;

    // 0x1814d8b66: xor r9, r10
    r9 = t45;

    // 0x1814d8b69: imul r9, rdi
    r9 = t46;

    // 0x1814d8b6d: xor r9, rsi
    r9 = t47;

    // 0x1814d8b70: sub r9, rax
    r9 = t48;

    // 0x1814d8b73: sub r9, rbx
    r9 = t49;

    // 0x1814d8b76: sub r9, rdx
    r9 = v5355;

    // 0x1814d8b83: add rax, r9
    rax = t50;

    // 0x1814d8b86: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2805;

    // 0x1814d8b8d: add rcx, rdx
    rcx = v5383;

    // 0x1814d8b9d: imul rax, r15
    rax = t51;

    // 0x1814d8ba1: add rdx, rax
    rdx = t52;

    // 0x1814d8bb0: mov rdx, rcx
    rdx = v5432;

    // 0x1814d8bb3: or rdx, rax
    rdx = v5434;

    // 0x1814d8bb9: lea rsi, [rcx + rax]
    rsi = v5434;

    // 0x1814d8bc6: add rcx, rdx
    rcx = v5445;

    // 0x1814d8be7: or rcx, rdi
    rcx = v5504;

    // 0x1814d8bea: mov r13, qword ptr [rbp - 0x58]
    r13 = v3111;

    // 0x1814d8bf1: mov rsi, rdx
    rsi = v5529;

    // 0x1814d8bf4: or rsi, rax
    rsi = v5434;

    // 0x1814d8bf7: add rax, rdx
    rax = v5434;

    // 0x1814d8c06: add rdx, rsi
    rdx = v5548;

    // 0x1814d8c1d: or rdx, rdi
    rdx = v5605;

    // 0x1814d8c20: sub rdx, rcx
    rdx = v5619;

    // 0x1814d8c23: mov r8, qword ptr [rbp - 0x60]
    r8 = v4261;

    // 0x1814d8c2f: mov r11, qword ptr [rbp - 0x48]
    r11 = v2831;

    // 0x1814d8c33: sub r11, r10
    r11 = v5642;

    // 0x1814d8c36: mov rsi, r11
    rsi = v5644;

    // 0x1814d8c39: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5652;

    // 0x1814d8c3e: sub rdx, r8
    rdx = v5626;

    // 0x1814d8c41: sub rdx, rsi
    rdx = t53;

    // 0x1814d8c49: sub r11, rsi
    r11 = t54;

    // 0x1814d8c4c: sub r11, rdx
    r11 = v5678;

    // 0x1814d8c59: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2844;

    // 0x1814d8c8e: sub r9, r10
    r9 = v5742;

    // 0x1814d8c91: sub r9, rsi
    r9 = t55;

    // 0x1814d8c94: add rsi, rcx
    rsi = v5654;

    // 0x1814d8c97: add rsi, r8
    rsi = v5765;

    // 0x1814d8c9a: mov rdi, r11
    rdi = v5686;

    // 0x1814d8c9d: mov rcx, r11
    rcx = v5686;

    // 0x1814d8ca0: imul rcx, qword ptr [rbp - 0x80]
    rcx = v5783;

    // 0x1814d8ca5: sub r9, rcx
    r9 = t56;

    // 0x1814d8ca8: sub r9, rdx
    r9 = v5789;

    // 0x1814d8cab: add rsi, rdx
    rsi = v5773;

    // 0x1814d8cae: sub rdi, rcx
    rdi = t57;

    // 0x1814d8cb1: add rsi, rcx
    rsi = t58;

    // 0x1814d8cbc: sub rdi, r9
    rdi = v5813;

    // 0x1814d8cbf: add rsi, r9
    rsi = v5821;

    // 0x1814d8cc2: imul rdi, r15
    rdi = t59;

    // 0x1814d8cc6: mov r10, rdi
    r10 = v5849;

    // 0x1814d8cd3: mov r8, r13
    r8 = v5527;

    // 0x1814d8cd6: xor r8, rdi
    r8 = v5855;

    // 0x1814d8cdd: mov rcx, r8
    rcx = v5866;

    // 0x1814d8ce4: mov rdx, r8
    rdx = v5866;

    // 0x1814d8cee: add rsi, r10
    rsi = t60;

    // 0x1814d8d02: xor r13, rdi
    r13 = v5914;

    // 0x1814d8d09: mov rcx, r13
    rcx = v5923;

    // 0x1814d8d10: mov r9, r13
    r9 = v5923;

    // 0x1814d8d42: mov rdi, rdx
    rdi = v5992;

    // 0x1814d8d45: mov r10, qword ptr [rbp - 0x78]
    r10 = v3057;

    // 0x1814d8d49: and rdi, r10
    rdi = t61;

    // 0x1814d8d4c: add rdi, rdi
    rdi = t62;

    // 0x1814d8d4f: lea rcx, [rdx + r10]
    rcx = t63;

    // 0x1814d8d53: mov r11, rdx
    r11 = v5992;

    // 0x1814d8d5a: mov rdx, rcx
    rdx = v6019;

    // 0x1814d8d5d: sub rcx, rdi
    rcx = t64;

    // 0x1814d8d60: mov rdi, r10
    rdi = v6002;

    // 0x1814d8d63: shr rdi, 0x24
    rdi = t65;

    // 0x1814d8d67: mov r8, r11
    r8 = v6021;

    // 0x1814d8d6e: and edi, r8d
    rdi = t66;

    // 0x1814d8d71: mov r8, r10
    r8 = v6002;

    // 0x1814d8d7e: and r8, r14
    r8 = t67;

    // 0x1814d8d81: and rdx, r14
    rdx = t68;

    // 0x1814d8d84: mov r9, r10
    r9 = v6002;

    // 0x1814d8d87: shr r9, 0x25
    r9 = t69;

    // 0x1814d8d92: adc r11d, r9d
    r11 = t70;

    // 0x1814d8d95: and rcx, r14
    rcx = t71;

    // 0x1814d8d9b: sbb r11d, edi
    r11 = t72;

    // 0x1814d8d9e: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x1814d8da5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5413;

    // 0x1814d8db0: shl r11, 0x25
    r11 = t73;

    // 0x1814d8db4: or r11, rcx
    r11 = t74;

    // 0x1814d8db7: mov rdx, r11
    rdx = v6178;

    // 0x1814d8ddb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3282;

    // 0x1814d8ddf: or rcx, qword ptr [rbp - 0x98]
    rcx = v3473;

    // 0x1814d8de6: or rcx, qword ptr [rbp - 0xa0]
    rcx = v3369;

    // 0x1814d8ded: mov r11, qword ptr [rbp - 0x10]
    r11 = v4820;

    // 0x1814d8df1: or rcx, r11
    rcx = v6233;

    // 0x1814d8df8: xor rsi, r10
    rsi = t75;

    // 0x1814d8dfb: sub rsi, rdx
    rsi = t76;

    // 0x1814d8e02: add rsi, rdx
    rsi = v6185;

    // 0x1814d8e12: mov r12, qword ptr [rbp - 0x70]
    r12 = v2901;

    // 0x1814d8e21: sub rdi, rsi
    rdi = t77;

    // 0x1814d8e39: add rdi, rcx
    rdi = t78;

    // 0x1814d8e3c: mov r13, qword ptr [rbp - 0x80]
    r13 = v5132;

    // 0x1814d8e40: imul rdi, r13
    rdi = v6338;

    // 0x1814d8e44: sub rax, rsi
    rax = t79;

    // 0x1814d8e47: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2979;

    // 0x1814d8e4e: sub r8, rsi
    r8 = t80;

    // 0x1814d8e51: lea rcx, [rsi + rdi]
    rcx = t81;

    // 0x1814d8e55: sub rax, rdi
    rax = t82;

    // 0x1814d8e58: sub r8, rdi
    r8 = t83;

    // 0x1814d8e5b: mov r10, qword ptr [rbp - 0x88]
    r10 = v5172;

    // 0x1814d8e66: add rcx, rax
    rcx = v6370;

    // 0x1814d8e69: sub r8, rax
    r8 = v6380;

    // 0x1814d8e6c: mov r9, r15
    r9 = v5282;

    // 0x1814d8e6f: imul r8, r15
    r8 = t84;

    // 0x1814d8e73: add r8, rcx
    r8 = t85;

    // 0x1814d8e7a: mov rax, qword ptr [rbp - 0xe0]
    rax = v3838;

    // 0x1814d8e96: mov rcx, rax
    rcx = v6447;

    // 0x1814d8e99: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3907;

    // 0x1814d8ea9: or rax, rcx
    rax = v6462;

    // 0x1814d8eb0: add rsi, qword ptr [rbp - 0xe8]
    rsi = v3857;

    // 0x1814d8eba: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4261;

    // 0x1814d8ebe: imul rcx, rsi
    rcx = v6505;

    // 0x1814d8ec2: mov r15, rsi
    r15 = v6505;

    // 0x1814d8ec8: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2818;

    // 0x1814d8ecf: sub rdi, rax
    rdi = v6529;

    // 0x1814d8ed2: imul rdi, qword ptr [rbp - 0x28]
    rdi = v6531;

    // 0x1814d8ed7: add rcx, rdi
    rcx = t86;

    // 0x1814d8eda: sub r15, rcx
    r15 = t87;

    // 0x1814d8ef7: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3018;

    // 0x1814d8efe: sub rsi, rax
    rsi = v6578;

    // 0x1814d8f01: sub rsi, rdi
    rsi = t88;

    // 0x1814d8f04: xor rcx, qword ptr [rbp - 0x78]
    rcx = t89;

    // 0x1814d8f08: sub rcx, rax
    rcx = v6596;

    // 0x1814d8f0b: sub rcx, rdi
    rcx = t90;

    // 0x1814d8f0e: mov r8, qword ptr [rbp - 0x100]
    r8 = v2992;

    // 0x1814d8f15: sub r8, rax
    r8 = v6619;

    // 0x1814d8f18: sub r8, rdi
    r8 = t91;

    // 0x1814d8f1b: add rdi, rax
    rdi = v6539;

    // 0x1814d8f22: sub rsi, r15
    rsi = v6588;

    // 0x1814d8f25: sub rcx, r15
    rcx = v6611;

    // 0x1814d8f28: mov rax, r8
    rax = v6629;

    // 0x1814d8f2b: sub rax, r15
    rax = v6665;

    // 0x1814d8f2e: add rdi, r15
    rdi = v6637;

    // 0x1814d8f31: imul rsi, r13
    rsi = v6649;

    // 0x1814d8f35: mov r11, r13
    r11 = v6346;

    // 0x1814d8f38: sub rcx, rsi
    rcx = t92;

    // 0x1814d8f3b: sub rax, rsi
    rax = t93;

    // 0x1814d8f3e: add rdi, rsi
    rdi = t94;

    // 0x1814d8f41: mov rsi, r10
    rsi = v6388;

    // 0x1814d8f48: sub rax, rcx
    rax = v6697;

    // 0x1814d8f4b: add rdi, rcx
    rdi = v6705;

    // 0x1814d8f4e: mov r15, r9
    r15 = v6410;

    // 0x1814d8f58: imul rax, r9
    rax = t95;

    // 0x1814d8f5c: add rdi, rax
    rdi = t96;

    // 0x1814d8f66: mov rax, qword ptr [rbp - 0x110]
    rax = v3005;

    // 0x1814d8f6d: sub rax, r12
    rax = t97;

    // 0x1814d8f70: sub rax, rdx
    rax = t98;

    // 0x1814d8f7e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4707;

    // 0x1814d8f85: mov r8, qword ptr [rbp - 0x58]
    r8 = v3111;

    // 0x1814d8f89: mov r10, r8
    r10 = v6817;

    // 0x1814d8f99: add r12, rax
    r12 = t99;

    // 0x1814d8f9c: mov rcx, rdx
    rcx = v6810;

    // 0x1814d8f9f: sub r10, rdx
    r10 = v6821;

    // 0x1814d8fa2: mov rax, qword ptr [rbp - 0x60]
    rax = v4261;

    // 0x1814d8faa: add rcx, rax
    rcx = v6850;

    // 0x1814d8fad: sub r8, rcx
    r8 = v6817;

    // 0x1814d8fb0: mov r9, rcx
    r9 = v6854;

    // 0x1814d8fb3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3490;

    // 0x1814d8fbb: add rax, r8
    rax = v6874;

    // 0x1814d8fbe: sub r10, rax
    r10 = v6840;

    // 0x1814d8fc1: mov rax, qword ptr [rbp - 0x30]
    rax = v3282;

    // 0x1814d8fc5: or rax, qword ptr [rbp - 0xa0]
    rax = v3369;

    // 0x1814d8fcc: mov rdi, r11
    rdi = v6687;

    // 0x1814d8fcf: mov rbx, rsi
    rbx = v6713;

    // 0x1814d8fd2: or r11, rsi
    r11 = v6687;

    // 0x1814d8fd5: or r11, r15
    r11 = t100;

    // 0x1814d8fd8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3473;

    // 0x1814d8fdf: or rdx, r11
    rdx = v6914;

    // 0x1814d8fe2: or rax, rdx
    rax = v6923;

    // 0x1814d8fe5: mov r14, qword ptr [rbp - 0x10]
    r14 = v4820;

    // 0x1814d8fed: or rax, r14
    rax = v6930;

    // 0x1814d8ff4: or r14, rcx
    r14 = v6872;

    // 0x1814d8ffb: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3031;

    // 0x1814d9002: sub rdx, r9
    rdx = v6979;

    // 0x1814d9005: sub rdx, r8
    rdx = v6981;

    // 0x1814d9008: sub rdx, r10
    rdx = v6989;

    // 0x1814d900b: mov rsi, rdx
    rsi = v6997;

    // 0x1814d900e: imul rsi, rdi
    rsi = v7005;

    // 0x1814d901c: imul rax, r14
    rax = v7011;

    // 0x1814d902d: imul rcx, rdi
    rcx = v7019;

    // 0x1814d9038: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4720;

    // 0x1814d903f: sub rdi, r9
    rdi = v7040;

    // 0x1814d9042: mov r14, r9
    r14 = v6870;

    // 0x1814d9045: sub rdi, r8
    rdi = v7042;

    // 0x1814d9048: sub rdi, r10
    rdi = v7052;

    // 0x1814d904b: sub rdi, rsi
    rdi = t101;

    // 0x1814d9052: mov r9, rdi
    r9 = v7076;

    // 0x1814d9076: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6410;

    // 0x1814d907d: or rbx, r15
    rbx = v7122;

    // 0x1814d9080: imul rbx, r12
    rbx = t102;

    // 0x1814d9084: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6291;

    // 0x1814d9098: add r13, rbx
    r13 = t103;

    // 0x1814d909b: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2673;

    // 0x1814d90a9: add r8, r14
    r8 = v7050;

    // 0x1814d90ac: add r8, r10
    r8 = v6939;

    // 0x1814d90af: sub rdx, rsi
    rdx = t104;

    // 0x1814d90b2: add r8, rsi
    r8 = v7007;

    // 0x1814d90b5: sub rdx, r9
    rdx = v7184;

    // 0x1814d90b8: add r8, r9
    r8 = v7192;

    // 0x1814d90bb: imul rdx, r15
    rdx = t105;

    // 0x1814d90bf: add r8, rdx
    r8 = t106;

    // 0x1814d90c9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3057;

    // 0x1814d90cd: mov r8, qword ptr [rbp - 0xc0]
    r8 = v6178;

    // 0x1814d90d4: sub rsi, r8
    rsi = t107;

    // 0x1814d90d7: imul rsi, qword ptr [rbp - 0x30]
    rsi = t108;

    // 0x1814d90dc: add rsi, r8
    rsi = t109;

    // 0x1814d90e6: mov r12, rbx
    r12 = v7155;

    // 0x1814d90f7: mov r8, qword ptr [rbp - 0x120]
    r8 = v3096;

    // 0x1814d9106: add rsi, qword ptr [rbp - 0x68]
    rsi = v7278;

    // 0x1814d910a: sub rsi, r8
    rsi = v7300;

    // 0x1814d910d: imul rsi, r11
    rsi = t110;

    // 0x1814d9111: add r8, qword ptr [rbp - 0x40]
    r8 = v5992;

    // 0x1814d9115: add r8, rsi
    r8 = t111;

    // 0x1814d9129: imul rsi, qword ptr [rbp - 0x10]
    rsi = v7347;

    // 0x1814d9135: sub rax, rdi
    rax = v7082;

    // 0x1814d914c: add rcx, rdi
    rcx = v7383;

    // 0x1814d914f: add rcx, rax
    rcx = v7391;

    // 0x1814d9152: add rcx, qword ptr [rbp - 0x18]
    rcx = t112;

    // 0x1814d9160: add rax, rcx
    rax = t113;

    // 0x1814d916a: pop rbp
    rbp = v2057;

    // 0x180408bcf: mov rsp, r12
    rsp = v7274;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5895;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6416;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6752;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7147;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7220;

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
    rsi = v7255;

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
    rax = v7328;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180014911: mov rdi, rdx
    rdi = v7467;

    // 0x180014914: mov rsi, rcx
    rsi = v7465;

    // 0x180014921: imul rdx, rax
    rdx = t114;

    // 0x180014925: mov r14, rdx
    r14 = v7591;

    // 0x180014928: shr r14, 0x20
    r14 = t115;

    // 0x18001492c: mov rcx, rdx
    rcx = v7591;

    // 0x18001492f: shr rcx, 0x3c
    rcx = t116;

    // 0x180014933: shr r14, cl
    r14 = t117;

    // 0x180014936: xor r14, rdx
    r14 = t118;

    // 0x180014939: imul r14, rax
    r14 = t119;

    // 0x18001493d: xor r14, rdi
    r14 = t120;

    // 0x18001494a: imul rax, r14
    rax = t121;

    // 0x180014958: xor rdx, rdi
    rdx = t122;

    // 0x18001495b: xor rdx, rax
    rdx = t123;

    // 0x180014968: imul rax, r14
    rax = t124;

    // 0x180014973: sub r8, rax
    r8 = t125;

    // 0x180014976: lea rbx, [rsp + 0x20]
    rbx = 0x7fff001fefd0;

    // 0x18001497b: mov rcx, rbx
    rcx = v7676;

    // 0x18001497e: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t126;
    *(uint8_t*)0x7fff001fee4e = t127;
    *(uint8_t*)0x7fff001fee4d = t128;
    *(uint8_t*)0x7fff001fee4c = t129;
    *(uint8_t*)0x7fff001fee4b = t130;
    *(uint8_t*)0x7fff001fee4a = t131;
    *(uint8_t*)0x7fff001fee49 = t132;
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
    *(uint8_t*)0x7fff001fee7f = t133;
    *(uint8_t*)0x7fff001fee7e = t134;
    *(uint8_t*)0x7fff001fee7d = t135;
    *(uint8_t*)0x7fff001fee7c = t136;
    *(uint8_t*)0x7fff001fee7b = t137;
    *(uint8_t*)0x7fff001fee7a = t138;
    *(uint8_t*)0x7fff001fee79 = t139;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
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
    *(uint8_t*)0x7fff001feebf = t147;
    *(uint8_t*)0x7fff001feebe = t148;
    *(uint8_t*)0x7fff001feebd = t149;
    *(uint8_t*)0x7fff001feebc = t150;
    *(uint8_t*)0x7fff001feebb = t151;
    *(uint8_t*)0x7fff001feeba = t152;
    *(uint8_t*)0x7fff001feeb9 = t153;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t154;
    *(uint8_t*)0x7fff001feec6 = t155;
    *(uint8_t*)0x7fff001feec5 = t156;
    *(uint8_t*)0x7fff001feec4 = t157;
    *(uint8_t*)0x7fff001feec3 = t158;
    *(uint8_t*)0x7fff001feec2 = t159;
    *(uint8_t*)0x7fff001feec1 = t160;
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
    *(uint8_t*)0x7fff001feee7 = t161;
    *(uint8_t*)0x7fff001feee6 = t162;
    *(uint8_t*)0x7fff001feee5 = t163;
    *(uint8_t*)0x7fff001feee4 = t164;
    *(uint8_t*)0x7fff001feee3 = t165;
    *(uint8_t*)0x7fff001feee2 = t166;
    *(uint8_t*)0x7fff001feee1 = t167;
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
    *(uint8_t*)0x7fff001feeff = t168;
    *(uint8_t*)0x7fff001feefe = t169;
    *(uint8_t*)0x7fff001feefd = t170;
    *(uint8_t*)0x7fff001feefc = t171;
    *(uint8_t*)0x7fff001feefb = t172;
    *(uint8_t*)0x7fff001feefa = t173;
    *(uint8_t*)0x7fff001feef9 = t174;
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
    *(uint8_t*)0x7fff001fef0f = t175;
    *(uint8_t*)0x7fff001fef0e = t176;
    *(uint8_t*)0x7fff001fef0d = t177;
    *(uint8_t*)0x7fff001fef0c = t178;
    *(uint8_t*)0x7fff001fef0b = t179;
    *(uint8_t*)0x7fff001fef0a = t180;
    *(uint8_t*)0x7fff001fef09 = t181;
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
    *(uint8_t*)0x7fff001fef37 = t182;
    *(uint8_t*)0x7fff001fef36 = t183;
    *(uint8_t*)0x7fff001fef35 = t184;
    *(uint8_t*)0x7fff001fef34 = t185;
    *(uint8_t*)0x7fff001fef33 = t186;
    *(uint8_t*)0x7fff001fef32 = t187;
    *(uint8_t*)0x7fff001fef31 = t188;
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
    *(uint8_t*)0x7fff001fef67 = t189;
    *(uint8_t*)0x7fff001fef66 = t190;
    *(uint8_t*)0x7fff001fef65 = t191;
    *(uint8_t*)0x7fff001fef64 = t192;
    *(uint8_t*)0x7fff001fef63 = t193;
    *(uint8_t*)0x7fff001fef62 = t194;
    *(uint8_t*)0x7fff001fef61 = t195;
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
    *(uint8_t*)0x7fff001fef7f = t196;
    *(uint8_t*)0x7fff001fef7e = t197;
    *(uint8_t*)0x7fff001fef7d = t198;
    *(uint8_t*)0x7fff001fef7c = t199;
    *(uint8_t*)0x7fff001fef7b = t200;
    *(uint8_t*)0x7fff001fef7a = t201;
    *(uint8_t*)0x7fff001fef79 = t202;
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
    *(uint8_t*)0x7fff001fefbf = t203;
    *(uint8_t*)0x7fff001fefbe = t204;
    *(uint8_t*)0x7fff001fefbd = t205;
    *(uint8_t*)0x7fff001fefbc = t206;
    *(uint8_t*)0x7fff001fefbb = t207;
    *(uint8_t*)0x7fff001fefba = t208;
    *(uint8_t*)0x7fff001fefb9 = t209;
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

    // 0x1803bcea7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021c0d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021c0e4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18021c0f9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1814d8320: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814d832f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1814d8338: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t210;
    *(uint8_t*)0x7fff001fed2e = t211;
    *(uint8_t*)0x7fff001fed2d = t212;
    *(uint8_t*)0x7fff001fed2c = t213;
    *(uint8_t*)0x7fff001fed2b = t214;
    *(uint8_t*)0x7fff001fed2a = t215;
    *(uint8_t*)0x7fff001fed29 = t216;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x1814d8344: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t217;
    *(uint8_t*)0x7fff001fedee = t218;
    *(uint8_t*)0x7fff001feded = t219;
    *(uint8_t*)0x7fff001fedec = t220;
    *(uint8_t*)0x7fff001fedeb = t221;
    *(uint8_t*)0x7fff001fedea = t222;
    *(uint8_t*)0x7fff001fede9 = t223;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x1814d8367: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5fd44dea638c94ad;

    // 0x1814d836a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814d837a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5fd44dea638c94ae;

    // 0x1814d837d: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xea;
    *(uint8_t*)0x7fff001fede6 = 0x59;
    *(uint8_t*)0x7fff001fede5 = 0xd4;
    *(uint8_t*)0x7fff001fede4 = 0x68;
    *(uint8_t*)0x7fff001fede3 = 0x32;
    *(uint8_t*)0x7fff001fede2 = 0x7;
    *(uint8_t*)0x7fff001fede1 = 0xb8;
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x1814d83b2: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v2933;

    // 0x1814d83c0: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2899;

    // 0x1814d83cf: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t224;
    *(uint8_t*)0x7fff001fed46 = t225;
    *(uint8_t*)0x7fff001fed45 = t226;
    *(uint8_t*)0x7fff001fed44 = t227;
    *(uint8_t*)0x7fff001fed43 = t228;
    *(uint8_t*)0x7fff001fed42 = t229;
    *(uint8_t*)0x7fff001fed41 = t230;
    *(uint64_t*)0x7fff001fed40 = v2979;

    // 0x1814d83de: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t231;
    *(uint8_t*)0x7fff001fed36 = t232;
    *(uint8_t*)0x7fff001fed35 = t233;
    *(uint8_t*)0x7fff001fed34 = t234;
    *(uint8_t*)0x7fff001fed33 = t235;
    *(uint8_t*)0x7fff001fed32 = t236;
    *(uint8_t*)0x7fff001fed31 = t237;
    *(uint64_t*)0x7fff001fed30 = v2992;

    // 0x1814d83ed: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t238;
    *(uint8_t*)0x7fff001fed26 = t239;
    *(uint8_t*)0x7fff001fed25 = t240;
    *(uint8_t*)0x7fff001fed24 = t241;
    *(uint8_t*)0x7fff001fed23 = t242;
    *(uint8_t*)0x7fff001fed22 = t243;
    *(uint8_t*)0x7fff001fed21 = t244;
    *(uint64_t*)0x7fff001fed20 = v3005;

    // 0x1814d83fc: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t245;
    *(uint8_t*)0x7fff001fed3e = t246;
    *(uint8_t*)0x7fff001fed3d = t247;
    *(uint8_t*)0x7fff001fed3c = t248;
    *(uint8_t*)0x7fff001fed3b = t249;
    *(uint8_t*)0x7fff001fed3a = t250;
    *(uint8_t*)0x7fff001fed39 = t251;
    *(uint64_t*)0x7fff001fed38 = v3018;

    // 0x1814d840b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t252;
    *(uint8_t*)0x7fff001fed1e = t253;
    *(uint8_t*)0x7fff001fed1d = t254;
    *(uint8_t*)0x7fff001fed1c = t255;
    *(uint8_t*)0x7fff001fed1b = t256;
    *(uint8_t*)0x7fff001fed1a = t257;
    *(uint8_t*)0x7fff001fed19 = t258;
    *(uint64_t*)0x7fff001fed18 = v3031;

    // 0x1814d841a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
    *(uint64_t*)0x7fff001fee20 = v3044;

    // 0x1814d8426: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t266;
    *(uint8_t*)0x7fff001fedbe = t267;
    *(uint8_t*)0x7fff001fedbd = t268;
    *(uint8_t*)0x7fff001fedbc = t269;
    *(uint8_t*)0x7fff001fedbb = t270;
    *(uint8_t*)0x7fff001fedba = t271;
    *(uint8_t*)0x7fff001fedb9 = t272;
    *(uint64_t*)0x7fff001fedb8 = v3057;

    // 0x1814d8432: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3070;

    // 0x1814d843e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t273;
    *(uint8_t*)0x7fff001fedf6 = t274;
    *(uint8_t*)0x7fff001fedf5 = t275;
    *(uint8_t*)0x7fff001fedf4 = t276;
    *(uint8_t*)0x7fff001fedf3 = t277;
    *(uint8_t*)0x7fff001fedf2 = t278;
    *(uint8_t*)0x7fff001fedf1 = t279;
    *(uint64_t*)0x7fff001fedf0 = v3083;

    // 0x1814d844a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x2f;
    *(uint8_t*)0x7fff001fed16 = 0x85;
    *(uint8_t*)0x7fff001fed15 = 0x69;
    *(uint8_t*)0x7fff001fed14 = 0xa6;
    *(uint8_t*)0x7fff001fed13 = 0x18;
    *(uint8_t*)0x7fff001fed12 = 0xca;
    *(uint8_t*)0x7fff001fed11 = 0x9a;
    *(uint64_t*)0x7fff001fed10 = v3096;

    // 0x1814d84e2: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2901;

    // 0x1814d84fb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3282;

    // 0x1814d8542: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3369;

    // 0x1814d858d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d8594: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3473;

    // 0x1814d85a5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3490;

    // 0x1814d85e7: cmp rsi, rax
    *(bytes<0>*)<sym> = v3577;

    // 0x1814d8606: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3622;

    // 0x1814d8639: cmp rax, rdi
    *(bytes<0>*)<sym> = v3699;

    // 0x1814d8643: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1814d8658: cmp r8, rax
    *(bytes<0>*)<sym> = v3756;

    // 0x1814d865b: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1814d8671: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3111;

    // 0x1814d8687: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3838;

    // 0x1814d8691: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3857;

    // 0x1814d8698: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3857;

    // 0x1814d869f: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1814d86aa: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3907;

    // 0x1814d87c0: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4261;

    // 0x1814d8950: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4707;

    // 0x1814d8958: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4720;

    // 0x1814d898c: mov qword ptr [r14 + r10], rcx
    *(uint8_t*)0x7fff001fed8f = t280;
    *(uint8_t*)0x7fff001fed8e = t281;
    *(uint8_t*)0x7fff001fed8d = t282;
    *(uint8_t*)0x7fff001fed8c = t283;
    *(uint8_t*)0x7fff001fed8b = t284;
    *(uint8_t*)0x7fff001fed8a = t285;
    *(uint8_t*)0x7fff001fed89 = t286;
    *(uint64_t*)0x7fff001fed88 = v4775;

    // 0x1814d89a4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x85535616a41606f8;

    // 0x1814d89b4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4820;

    // 0x1814d8ab9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5132;

    // 0x1814d8adf: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5172;

    // 0x1814d8b2d: cmp r11, rcx
    *(bytes<0>*)<sym> = t287;

    // 0x1814d8b3a: movzx ecx, dil
    *(bytes<0>*)<sym> = t288;
    *(bytes<0>*)<sym> = t289;

    // 0x1814d8b3e: and r15d, ecx
    *(bytes<0>*)<sym> = t290;

    // 0x1814d8ba4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t291;
    *(uint8_t*)0x7fff001fee1e = t292;
    *(uint8_t*)0x7fff001fee1d = t293;
    *(uint8_t*)0x7fff001fee1c = t294;
    *(uint8_t*)0x7fff001fee1b = t295;
    *(uint8_t*)0x7fff001fee1a = t296;
    *(uint8_t*)0x7fff001fee19 = t297;
    *(uint64_t*)0x7fff001fee18 = v5413;

    // 0x1814d8bbf: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1814d8bd0: cmp rsi, rcx
    *(bytes<0>*)<sym> = v5453;

    // 0x1814d8bff: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1814d8c10: cmp rax, rdx
    *(bytes<0>*)<sym> = v5540;

    // 0x1814d8d31: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x2c;
    *(uint8_t*)0x7fff001fedee = 0xa3;
    *(uint8_t*)0x7fff001feded = 0xe;
    *(uint8_t*)0x7fff001fedec = 0x7;
    *(uint8_t*)0x7fff001fedeb = 0x5;
    *(uint8_t*)0x7fff001fedea = 0xd1;
    *(uint8_t*)0x7fff001fede9 = 0xa;
    *(uint64_t*)0x7fff001fede8 = v5972;

    // 0x1814d8d56: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x50;
    *(uint8_t*)0x7fff001fedf6 = 0xf6;
    *(uint8_t*)0x7fff001fedf5 = 0x63;
    *(uint8_t*)0x7fff001fedf4 = 0xc3;
    *(uint8_t*)0x7fff001fedf3 = 0x66;
    *(uint8_t*)0x7fff001fedf2 = 0xb8;
    *(uint8_t*)0x7fff001fedf1 = 0x4f;
    *(uint64_t*)0x7fff001fedf0 = v5992;

    // 0x1814d8d6e: and edi, r8d
    *(bytes<0>*)<sym> = t298;

    // 0x1814d8d8f: cmp rdx, r8
    *(bytes<0>*)<sym> = t299;

    // 0x1814d8d92: adc r11d, r9d
    *(bytes<0>*)<sym> = t300;

    // 0x1814d8d98: cmp rdx, rcx
    *(bytes<0>*)<sym> = t301;

    // 0x1814d8d9b: sbb r11d, edi
    *(bytes<0>*)<sym> = t302;

    // 0x1814d8da9: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = t303;
    *(uint8_t*)0x7fff001fee46 = t304;
    *(uint8_t*)0x7fff001fee45 = t305;
    *(uint8_t*)0x7fff001fee44 = t306;
    *(uint8_t*)0x7fff001fee43 = t307;
    *(uint8_t*)0x7fff001fee42 = t308;
    *(uint8_t*)0x7fff001fee41 = t309;
    *(uint64_t*)0x7fff001fee40 = v6147;

    // 0x1814d8dac: mov qword ptr [r14 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t310;
    *(uint8_t*)0x7fff001fee7e = t311;
    *(uint8_t*)0x7fff001fee7d = t312;
    *(uint8_t*)0x7fff001fee7c = t313;
    *(uint8_t*)0x7fff001fee7b = t314;
    *(uint8_t*)0x7fff001fee7a = t315;
    *(uint8_t*)0x7fff001fee79 = t316;
    *(uint64_t*)0x7fff001fee78 = v5895;

    // 0x1814d8dba: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t317;
    *(uint8_t*)0x7fff001fed76 = t318;
    *(uint8_t*)0x7fff001fed75 = t319;
    *(uint8_t*)0x7fff001fed74 = t320;
    *(uint8_t*)0x7fff001fed73 = t321;
    *(uint8_t*)0x7fff001fed72 = t322;
    *(uint8_t*)0x7fff001fed71 = t323;
    *(uint64_t*)0x7fff001fed70 = v6178;

    // 0x1814d8df4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6235;

    // 0x1814d8e1a: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x57;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0xf0;
    *(uint8_t*)0x7fff001fed6c = 0x3f;
    *(uint8_t*)0x7fff001fed6b = 0x19;
    *(uint8_t*)0x7fff001fed6a = 0x72;
    *(uint8_t*)0x7fff001fed69 = 0x99;
    *(uint64_t*)0x7fff001fed68 = v6291;

    // 0x1814d8e76: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t324;
    *(uint8_t*)0x7fff001feebe = t325;
    *(uint8_t*)0x7fff001feebd = t326;
    *(uint8_t*)0x7fff001feebc = t327;
    *(uint8_t*)0x7fff001feebb = t328;
    *(uint8_t*)0x7fff001feeba = t329;
    *(uint8_t*)0x7fff001feeb9 = t330;
    *(uint64_t*)0x7fff001feeb8 = v6416;

    // 0x1814d8e92: cmp rax, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d8f51: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t331;
    *(uint8_t*)0x7fff001fed7e = t332;
    *(uint8_t*)0x7fff001fed7d = t333;
    *(uint8_t*)0x7fff001fed7c = t334;
    *(uint8_t*)0x7fff001fed7b = t335;
    *(uint8_t*)0x7fff001fed7a = t336;
    *(uint8_t*)0x7fff001fed79 = t337;
    *(uint64_t*)0x7fff001fed78 = v6410;

    // 0x1814d8f5f: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t338;
    *(uint8_t*)0x7fff001feec6 = t339;
    *(uint8_t*)0x7fff001feec5 = t340;
    *(uint8_t*)0x7fff001feec4 = t341;
    *(uint8_t*)0x7fff001feec3 = t342;
    *(uint8_t*)0x7fff001feec2 = t343;
    *(uint8_t*)0x7fff001feec1 = t344;
    *(uint64_t*)0x7fff001feec0 = v6752;

    // 0x1814d8ff0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t345;
    *(uint8_t*)0x7fff001fee06 = t346;
    *(uint8_t*)0x7fff001fee05 = t347;
    *(uint8_t*)0x7fff001fee04 = t348;
    *(uint8_t*)0x7fff001fee03 = t349;
    *(uint8_t*)0x7fff001fee02 = t350;
    *(uint8_t*)0x7fff001fee01 = t351;
    *(uint64_t*)0x7fff001fee00 = v6943;

    // 0x1814d8ff7: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6961;

    // 0x1814d90a2: mov qword ptr [rbx + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t352;
    *(uint8_t*)0x7fff001feee6 = t353;
    *(uint8_t*)0x7fff001feee5 = t354;
    *(uint8_t*)0x7fff001feee4 = t355;
    *(uint8_t*)0x7fff001feee3 = t356;
    *(uint8_t*)0x7fff001feee2 = t357;
    *(uint8_t*)0x7fff001feee1 = t358;
    *(uint64_t*)0x7fff001feee0 = v7147;

    // 0x1814d90c2: mov qword ptr [rbx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t359;
    *(uint8_t*)0x7fff001fef0e = t360;
    *(uint8_t*)0x7fff001fef0d = t361;
    *(uint8_t*)0x7fff001fef0c = t362;
    *(uint8_t*)0x7fff001fef0b = t363;
    *(uint8_t*)0x7fff001fef0a = t364;
    *(uint8_t*)0x7fff001fef09 = t365;
    *(uint64_t*)0x7fff001fef08 = v7220;

    // 0x1814d90df: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
    *(uint64_t*)0x7fff001fef60 = v7255;

    // 0x1814d9118: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
    *(uint64_t*)0x7fff001fefb0 = v7328;

    // 0x180408bd2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x180408bd7;

    // 0x180408bdf: call 0x180014908
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x180408be4;

    // 0x180014908: push r14
    *(uint8_t*)0x7fff001feff7 = t380;
    *(uint8_t*)0x7fff001feff6 = t381;
    *(uint8_t*)0x7fff001feff5 = t382;
    *(uint8_t*)0x7fff001feff4 = t383;
    *(uint8_t*)0x7fff001feff3 = t384;
    *(uint8_t*)0x7fff001feff2 = t385;
    *(uint8_t*)0x7fff001feff1 = t386;
    *(uint64_t*)0x7fff001feff0 = v7477;

    // 0x18001490a: push rsi
    *(uint8_t*)0x7fff001fefef = t387;
    *(uint8_t*)0x7fff001fefee = t388;
    *(uint8_t*)0x7fff001fefed = t389;
    *(uint8_t*)0x7fff001fefec = t390;
    *(uint8_t*)0x7fff001fefeb = t391;
    *(uint8_t*)0x7fff001fefea = t392;
    *(uint8_t*)0x7fff001fefe9 = t393;
    *(uint64_t*)0x7fff001fefe8 = v7493;

    // 0x18001490b: push rdi
    *(uint8_t*)0x7fff001fefe7 = t394;
    *(uint8_t*)0x7fff001fefe6 = t395;
    *(uint8_t*)0x7fff001fefe5 = t396;
    *(uint8_t*)0x7fff001fefe4 = t397;
    *(uint8_t*)0x7fff001fefe3 = t398;
    *(uint8_t*)0x7fff001fefe2 = t399;
    *(uint8_t*)0x7fff001fefe1 = t400;
    *(uint64_t*)0x7fff001fefe0 = v7451;

    // 0x18001490c: push rbx
    *(uint8_t*)0x7fff001fefdf = t401;
    *(uint8_t*)0x7fff001fefde = t402;
    *(uint8_t*)0x7fff001fefdd = t403;
    *(uint8_t*)0x7fff001fefdc = t404;
    *(uint8_t*)0x7fff001fefdb = t405;
    *(uint8_t*)0x7fff001fefda = t406;
    *(uint8_t*)0x7fff001fefd9 = t407;
    *(uint64_t*)0x7fff001fefd8 = v7485;

    // 0x18001497e: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x49;
    *(uint64_t*)0x7fff001fefa8 = 0x180014981;

    // 0x79466efd9593f520: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x79466efd9593f522: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x79466efd9593f524: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x79466efd9593f526: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x79466efd9593f528: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x79466efd9593f52a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x79466efd9593f52c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x79466efd9593f52e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x79466efd9593f530: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x79466efd9593f532: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x79466efd9593f534: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x79466efd9593f536: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x79466efd9593f538: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x79466efd9593f53a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x79466efd9593f53c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x79466efd9593f53e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x79466efd9593f540: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x79466efd9593f542: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x79466efd9593f544: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x79466efd9593f546: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x79466efd9593f548: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x79466efd9593f54a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x79466efd9593f54c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x79466efd9593f54e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x79466efd9593f550: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x79466efd9593f552: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x79466efd9593f554: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x79466efd9593f556: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x79466efd9593f558: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x79466efd9593f55a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x79466efd9593f55c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x79466efd9593f55e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x79466efd9593f560: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x79466efd9593f562: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x79466efd9593f564: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x79466efd9593f566: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x79466efd9593f568: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x79466efd9593f56a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x79466efd9593f56c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x79466efd9593f56e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x79466efd9593f570: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x79466efd9593f572: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x79466efd9593f574: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;
```
