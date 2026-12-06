# Devirtualized pseudocode — chain bdll_1803f6a19

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f6a19` |
| seed | `0x2c9ec61e123665f5` |
| insns_emulated | `4000` |
| expected_insns | `1297` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681aef` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1244 |
| raw mem_writes | 6841 |
| stmts after lifting | 3029 |
| constant-only writes before fold | 1877 |
| constant-only writes after fold  | 1877 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 1136 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681af1
```

## CSE common sub-expressions

```
    t1 = (v2986 + v2967)
    t2 = (0x8 + v4757)
    t3 = (v4761 & v4759)
    t4 = (v4794 >> 0x29)
    t5 = zext<?>(v4811)
    t6 = (v4812 << 0x29)
    t7 = (v4820 | v4763)
    t8 = (v4836 + v4757)
    t9 = (v4845 - v4827)
   t10 = (v4861 + v4853)
   t11 = (v4873 + v4827)
   t12 = (v4905 - v4877)
   t13 = (v4898 - v4877)
   t14 = (v4963 + v4956)
   t15 = (v7065 ^ v7061)
   t16 = (v7067 * v7061)
   t17 = (v7078 >> 0x3c)
   t18 = (v7087 >> 0x20)
   t19 = (v7089 >> (zext<64>(extract<7:0>(v7080)) & 0x3f))
   t20 = (v7096 ^ v7074)
   t21 = (v7148 * v7061)
   t22 = (v7161 ^ v7159)
   t23 = (v7163 * v7159)
   t24 = (v7174 >> 0x3c)
   t25 = (v7183 >> 0x20)
   t26 = (v7185 >> (zext<64>(extract<7:0>(v7176)) & 0x3f))
   t27 = (v7192 ^ v7170)
   t28 = (v7199 * v7159)
   t29 = (v7155 ^ v7206)
   t30 = concat(0x0, ((v7260 == 1) ? 0x1 : 0x0))
   t31 = (v7279 ^ v7277)
   t32 = (v7281 * v7277)
   t33 = (v7292 >> 0x3c)
   t34 = (v7301 >> 0x20)
   t35 = (v7303 >> (zext<64>(extract<7:0>(v7294)) & 0x3f))
   t36 = (v7310 ^ v7288)
   t37 = (v7317 * v7277)
   t38 = (v7324 ^ v7206)
   t39 = concat(0x0, ((v7343 == 1) ? 0x1 : 0x0))
   t40 = (v7397 ^ v7395)
   t41 = (v7399 * v7395)
   t42 = (v7410 >> 0x3c)
   t43 = (v7419 >> 0x20)
   t44 = (v7421 >> (zext<64>(extract<7:0>(v7412)) & 0x3f))
   t45 = (v7428 ^ v7406)
   t46 = (v7452 * v7395)
   t47 = zext<?>(v7463)
   t48 = concat(extract<63:8>(v7464), (((v7260 == 1) ? 0x1 : 0x0) & ((v7343 == 1) ? 0x1 : 0x0)))
   t49 = concat(extract<63:8>(v7464), 0x0)
   t50 = (v7459 ^ v7206)
   t51 = concat(0x0, ((v7502 == 1) ? 0x1 : 0x0))
   t52 = (v7508 ^ v7506)
   t53 = (v7510 * v7506)
   t54 = (v7521 >> 0x3c)
   t55 = (v7530 >> 0x20)
   t56 = (v7532 >> (zext<64>(extract<7:0>(v7523)) & 0x3f))
   t57 = (v7539 ^ v7517)
   t58 = (v7546 * v7506)
   t59 = (v7553 ^ v7206)
   t60 = (v7575 - v6814)
   t61 = (v7609 + v7601)
   t62 = (v7724 - v7063)
   t63 = (v7740 - v7063)
   t64 = (v7896 + v7942)
   t65 = (v7944 - v7938)
   t66 = (v7952 - v7902)
   t67 = (v7972 - v7938)
   t68 = (v7974 - v7902)
   t69 = -(v8036)
   t70 = (v8073 - v8071)
   t71 = (v8105 - v8071)
   t72 = (v8157 - v7942)
   t73 = (v8358 - v8360)
   t74 = -(v8395)
   t75 = concat(0x0, (((v7502 == 1) ? 0x1 : 0x0) & ((v7343 == 1) ? 0x1 : 0x0)))
   t76 = (v9130 - v9128)
   t77 = (v9260 + v7557)
   t78 = (v9713 * v9711)
   t79 = (v9719 >> 0x20)
   t80 = (v9728 >> 0x3c)
   t81 = (v9721 >> (zext<64>(extract<7:0>(v9730)) & 0x3f))
   t82 = (v9715 ^ v9737)
   t83 = (v9775 * v9711)
   t84 = (v9782 ^ v9549)
   t85 = (v9837 * v9786)
   t86 = (v9843 ^ v9839)
   t87 = zext<?>(v9865)
   t88 = (v9875 * v9786)
   t89 = (v9881 ^ v9877)
   t90 = (((~(v9930) & ~(v9934)) == 1) ? v9883 : v9926)
   t91 = (v9938 * v9786)
   t92 = (v9944 ^ v9549)
   t93 = (v9957 ^ v9940)
   t94 = (v9971 * v9786)
   t95 = (v9977 - v9973)
   t96 = extract<63:56>(v2059)
   t97 = extract<55:48>(v2059)
   t98 = extract<47:40>(v2059)
   t99 = extract<39:32>(v2059)
  t100 = extract<31:24>(v2059)
  t101 = extract<23:16>(v2059)
  t102 = extract<15:8>(v2059)
  t103 = extract<63:56>(v2050)
  t104 = extract<55:48>(v2050)
  t105 = extract<47:40>(v2050)
  t106 = extract<39:32>(v2050)
  t107 = extract<31:24>(v2050)
  t108 = extract<23:16>(v2050)
  t109 = extract<15:8>(v2050)
  t110 = extract<63:56>(v2056)
  t111 = extract<55:48>(v2056)
  t112 = extract<47:40>(v2056)
  t113 = extract<39:32>(v2056)
  t114 = extract<31:24>(v2056)
  t115 = extract<23:16>(v2056)
  t116 = extract<15:8>(v2056)
  t117 = extract<63:56>(v2048)
  t118 = extract<55:48>(v2048)
  t119 = extract<47:40>(v2048)
  t120 = extract<39:32>(v2048)
  t121 = extract<31:24>(v2048)
  t122 = extract<23:16>(v2048)
  t123 = extract<15:8>(v2048)
  t124 = extract<63:56>(v2049)
  t125 = extract<55:48>(v2049)
  t126 = extract<47:40>(v2049)
  t127 = extract<39:32>(v2049)
  t128 = extract<31:24>(v2049)
  t129 = extract<23:16>(v2049)
  t130 = extract<15:8>(v2049)
  t131 = extract<63:56>(v2055)
  t132 = extract<55:48>(v2055)
  t133 = extract<47:40>(v2055)
  t134 = extract<39:32>(v2055)
  t135 = extract<31:24>(v2055)
  t136 = extract<23:16>(v2055)
  t137 = extract<15:8>(v2055)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2051)
  t146 = extract<55:48>(v2051)
  t147 = extract<47:40>(v2051)
  t148 = extract<39:32>(v2051)
  t149 = extract<31:24>(v2051)
  t150 = extract<23:16>(v2051)
  t151 = extract<15:8>(v2051)
  t152 = extract<63:56>(v2247)
  t153 = extract<55:48>(v2247)
  t154 = extract<47:40>(v2247)
  t155 = extract<39:32>(v2247)
  t156 = extract<31:24>(v2247)
  t157 = extract<23:16>(v2247)
  t158 = extract<15:8>(v2247)
  t159 = extract<63:56>(v2058)
  t160 = extract<55:48>(v2058)
  t161 = extract<47:40>(v2058)
  t162 = extract<39:32>(v2058)
  t163 = extract<31:24>(v2058)
  t164 = extract<23:16>(v2058)
  t165 = extract<15:8>(v2058)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2057)
  t174 = extract<55:48>(v2057)
  t175 = extract<47:40>(v2057)
  t176 = extract<39:32>(v2057)
  t177 = extract<31:24>(v2057)
  t178 = extract<23:16>(v2057)
  t179 = extract<15:8>(v2057)
  t180 = extract<63:56>(v2988)
  t181 = extract<55:48>(v2988)
  t182 = extract<47:40>(v2988)
  t183 = extract<39:32>(v2988)
  t184 = extract<31:24>(v2988)
  t185 = extract<23:16>(v2988)
  t186 = extract<15:8>(v2988)
  t187 = extract<63:56>(v3917)
  t188 = extract<55:48>(v3917)
  t189 = extract<47:40>(v3917)
  t190 = extract<39:32>(v3917)
  t191 = extract<31:24>(v3917)
  t192 = extract<23:16>(v3917)
  t193 = extract<15:8>(v3917)
  t194 = extract<63:56>(v3930)
  t195 = extract<55:48>(v3930)
  t196 = extract<47:40>(v3930)
  t197 = extract<39:32>(v3930)
  t198 = extract<31:24>(v3930)
  t199 = extract<23:16>(v3930)
  t200 = extract<15:8>(v3930)
  t201 = extract<63:56>(v3956)
  t202 = extract<55:48>(v3956)
  t203 = extract<47:40>(v3956)
  t204 = extract<39:32>(v3956)
  t205 = extract<31:24>(v3956)
  t206 = extract<23:16>(v3956)
  t207 = extract<15:8>(v3956)
  t208 = extract<63:56>(v3969)
  t209 = extract<55:48>(v3969)
  t210 = extract<47:40>(v3969)
  t211 = extract<39:32>(v3969)
  t212 = extract<31:24>(v3969)
  t213 = extract<23:16>(v3969)
  t214 = extract<15:8>(v3969)
  t215 = extract<63:56>(v3982)
  t216 = extract<55:48>(v3982)
  t217 = extract<47:40>(v3982)
  t218 = extract<39:32>(v3982)
  t219 = extract<31:24>(v3982)
  t220 = extract<23:16>(v3982)
  t221 = extract<15:8>(v3982)
  t222 = extract<63:56>(v3995)
  t223 = extract<55:48>(v3995)
  t224 = extract<47:40>(v3995)
  t225 = extract<39:32>(v3995)
  t226 = extract<31:24>(v3995)
  t227 = extract<23:16>(v3995)
  t228 = extract<15:8>(v3995)
  t229 = extract<63:56>(v4008)
  t230 = extract<55:48>(v4008)
  t231 = extract<47:40>(v4008)
  t232 = extract<39:32>(v4008)
  t233 = extract<31:24>(v4008)
  t234 = extract<23:16>(v4008)
  t235 = extract<15:8>(v4008)
  t236 = extract<63:56>(v4021)
  t237 = extract<55:48>(v4021)
  t238 = extract<47:40>(v4021)
  t239 = extract<39:32>(v4021)
  t240 = extract<31:24>(v4021)
  t241 = extract<23:16>(v4021)
  t242 = extract<15:8>(v4021)
  t243 = extract<63:56>(v4060)
  t244 = extract<55:48>(v4060)
  t245 = extract<47:40>(v4060)
  t246 = extract<39:32>(v4060)
  t247 = extract<31:24>(v4060)
  t248 = extract<23:16>(v4060)
  t249 = extract<15:8>(v4060)
  t250 = (v4763 - 0x8)
  t251 = (extract<31:0>(v4796) + zext<?>(v4805))
  t252 = extract<63:56>(v4877)
  t253 = extract<55:48>(v4877)
  t254 = extract<47:40>(v4877)
  t255 = extract<39:32>(v4877)
  t256 = extract<31:24>(v4877)
  t257 = extract<23:16>(v4877)
  t258 = extract<15:8>(v4877)
  t259 = (v7238 - v7245)
  t260 = (v7328 - v7335)
  t261 = extract<31:0>(v7264)
  t262 = (v7480 - v7487)
  t263 = extract<63:56>(v7557)
  t264 = extract<55:48>(v7557)
  t265 = extract<47:40>(v7557)
  t266 = extract<39:32>(v7557)
  t267 = extract<31:24>(v7557)
  t268 = extract<23:16>(v7557)
  t269 = extract<15:8>(v7557)
  t270 = extract<63:56>(v7783)
  t271 = extract<55:48>(v7783)
  t272 = extract<47:40>(v7783)
  t273 = extract<39:32>(v7783)
  t274 = extract<31:24>(v7783)
  t275 = extract<23:16>(v7783)
  t276 = extract<15:8>(v7783)
  t277 = extract<63:56>(v8052)
  t278 = extract<55:48>(v8052)
  t279 = extract<47:40>(v8052)
  t280 = extract<39:32>(v8052)
  t281 = extract<31:24>(v8052)
  t282 = extract<23:16>(v8052)
  t283 = extract<15:8>(v8052)
  t284 = extract<63:56>(v8119)
  t285 = extract<55:48>(v8119)
  t286 = extract<47:40>(v8119)
  t287 = extract<39:32>(v8119)
  t288 = extract<31:24>(v8119)
  t289 = extract<23:16>(v8119)
  t290 = extract<15:8>(v8119)
  t291 = extract<63:56>(v8138)
  t292 = extract<55:48>(v8138)
  t293 = extract<47:40>(v8138)
  t294 = extract<39:32>(v8138)
  t295 = extract<31:24>(v8138)
  t296 = extract<23:16>(v8138)
  t297 = extract<15:8>(v8138)
  t298 = extract<63:56>(v8175)
  t299 = extract<55:48>(v8175)
  t300 = extract<47:40>(v8175)
  t301 = extract<39:32>(v8175)
  t302 = extract<31:24>(v8175)
  t303 = extract<23:16>(v8175)
  t304 = extract<15:8>(v8175)
  t305 = extract<63:56>(v8374)
  t306 = extract<55:48>(v8374)
  t307 = extract<47:40>(v8374)
  t308 = extract<39:32>(v8374)
  t309 = extract<31:24>(v8374)
  t310 = extract<23:16>(v8374)
  t311 = extract<15:8>(v8374)
  t312 = extract<63:56>(v8409)
  t313 = extract<55:48>(v8409)
  t314 = extract<47:40>(v8409)
  t315 = extract<39:32>(v8409)
  t316 = extract<31:24>(v8409)
  t317 = extract<23:16>(v8409)
  t318 = extract<15:8>(v8409)
  t319 = extract<63:56>(v8896)
  t320 = extract<55:48>(v8896)
  t321 = extract<47:40>(v8896)
  t322 = extract<39:32>(v8896)
  t323 = extract<31:24>(v8896)
  t324 = extract<23:16>(v8896)
  t325 = extract<15:8>(v8896)
  t326 = extract<63:56>(v8909)
  t327 = extract<55:48>(v8909)
  t328 = extract<47:40>(v8909)
  t329 = extract<39:32>(v8909)
  t330 = extract<31:24>(v8909)
  t331 = extract<23:16>(v8909)
  t332 = extract<15:8>(v8909)
  t333 = extract<63:56>(v8946)
  t334 = extract<55:48>(v8946)
  t335 = extract<47:40>(v8946)
  t336 = extract<39:32>(v8946)
  t337 = extract<31:24>(v8946)
  t338 = extract<23:16>(v8946)
  t339 = extract<15:8>(v8946)
  t340 = extract<63:56>(v8959)
  t341 = extract<55:48>(v8959)
  t342 = extract<47:40>(v8959)
  t343 = extract<39:32>(v8959)
  t344 = extract<31:24>(v8959)
  t345 = extract<23:16>(v8959)
  t346 = extract<15:8>(v8959)
  t347 = extract<63:56>(v8972)
  t348 = extract<55:48>(v8972)
  t349 = extract<47:40>(v8972)
  t350 = extract<39:32>(v8972)
  t351 = extract<31:24>(v8972)
  t352 = extract<23:16>(v8972)
  t353 = extract<15:8>(v8972)
  t354 = extract<63:56>(v8998)
  t355 = extract<55:48>(v8998)
  t356 = extract<47:40>(v8998)
  t357 = extract<39:32>(v8998)
  t358 = extract<31:24>(v8998)
  t359 = extract<23:16>(v8998)
  t360 = extract<15:8>(v8998)
  t361 = extract<63:56>(v9011)
  t362 = extract<55:48>(v9011)
  t363 = extract<47:40>(v9011)
  t364 = extract<39:32>(v9011)
  t365 = extract<31:24>(v9011)
  t366 = extract<23:16>(v9011)
  t367 = extract<15:8>(v9011)
  t368 = extract<63:56>(v9144)
  t369 = extract<55:48>(v9144)
  t370 = extract<47:40>(v9144)
  t371 = extract<39:32>(v9144)
  t372 = extract<31:24>(v9144)
  t373 = extract<23:16>(v9144)
  t374 = extract<15:8>(v9144)
  t375 = extract<63:56>(v9543)
  t376 = extract<55:48>(v9543)
  t377 = extract<47:40>(v9543)
  t378 = extract<39:32>(v9543)
  t379 = extract<31:24>(v9543)
  t380 = extract<23:16>(v9543)
  t381 = extract<15:8>(v9543)
  t382 = extract<63:56>(v9547)
  t383 = extract<55:48>(v9547)
  t384 = extract<47:40>(v9547)
  t385 = extract<39:32>(v9547)
  t386 = extract<31:24>(v9547)
  t387 = extract<23:16>(v9547)
  t388 = extract<15:8>(v9547)
  t389 = extract<63:56>(v9567)
  t390 = extract<55:48>(v9567)
  t391 = extract<47:40>(v9567)
  t392 = extract<39:32>(v9567)
  t393 = extract<31:24>(v9567)
  t394 = extract<23:16>(v9567)
  t395 = extract<15:8>(v9567)
  t396 = extract<63:56>(v9563)
  t397 = extract<55:48>(v9563)
  t398 = extract<47:40>(v9563)
  t399 = extract<39:32>(v9563)
  t400 = extract<31:24>(v9563)
  t401 = extract<23:16>(v9563)
  t402 = extract<15:8>(v9563)
  t403 = extract<63:56>(v9521)
  t404 = extract<55:48>(v9521)
  t405 = extract<47:40>(v9521)
  t406 = extract<39:32>(v9521)
  t407 = extract<31:24>(v9521)
  t408 = extract<23:16>(v9521)
  t409 = extract<15:8>(v9521)
  t410 = extract<63:56>(v9577)
  t411 = extract<55:48>(v9577)
  t412 = extract<47:40>(v9577)
  t413 = extract<39:32>(v9577)
  t414 = extract<31:24>(v9577)
  t415 = extract<23:16>(v9577)
  t416 = extract<15:8>(v9577)
  t417 = extract<63:56>(v9555)
  t418 = extract<55:48>(v9555)
  t419 = extract<47:40>(v9555)
  t420 = extract<39:32>(v9555)
  t421 = extract<31:24>(v9555)
  t422 = extract<23:16>(v9555)
  t423 = extract<15:8>(v9555)
  t424 = extract<63:56>(v9703)
  t425 = extract<55:48>(v9703)
  t426 = extract<47:40>(v9703)
  t427 = extract<39:32>(v9703)
  t428 = extract<31:24>(v9703)
  t429 = extract<23:16>(v9703)
  t430 = extract<15:8>(v9703)
  t431 = extract<31:0>(v9845)
  t432 = -(v9892)
  t433 = extract<63:56>(v9549)
  t434 = extract<55:48>(v9549)
  t435 = extract<47:40>(v9549)
  t436 = extract<39:32>(v9549)
  t437 = extract<31:24>(v9549)
  t438 = extract<23:16>(v9549)
  t439 = extract<15:8>(v9549)
  t440 = extract<7:0>(v9973)
  t441 = (0x2 * extract<7:0>(v9973))
  t442 = (0x3 * extract<7:0>(v9973))
  t443 = (0x4 * extract<7:0>(v9973))
  t444 = (0x5 * extract<7:0>(v9973))
  t445 = (0x6 * extract<7:0>(v9973))
  t446 = (0x7 * extract<7:0>(v9973))
  t447 = (0x8 * extract<7:0>(v9973))
  t448 = (0x9 * extract<7:0>(v9973))
  t449 = (0xa * extract<7:0>(v9973))
  t450 = (0xb * extract<7:0>(v9973))
  t451 = (0xc * extract<7:0>(v9973))
  t452 = (0xd * extract<7:0>(v9973))
  t453 = (0xe * extract<7:0>(v9973))
  t454 = (0xf * extract<7:0>(v9973))
  t455 = (0x10 * extract<7:0>(v9973))
  t456 = (0x11 * extract<7:0>(v9973))
  t457 = (0x12 * extract<7:0>(v9973))
  t458 = (0x13 * extract<7:0>(v9973))
  t459 = (0x14 * extract<7:0>(v9973))
  t460 = (0x15 * extract<7:0>(v9973))
  t461 = (0x16 * extract<7:0>(v9973))
  t462 = (0x17 * extract<7:0>(v9973))
  t463 = (0x18 * extract<7:0>(v9973))
  t464 = (0x19 * extract<7:0>(v9973))
  t465 = (0x1a * extract<7:0>(v9973))
  t466 = (0x1b * extract<7:0>(v9973))
  t467 = (0x1c * extract<7:0>(v9973))
  t468 = (0x1d * extract<7:0>(v9973))
  t469 = (0x1e * extract<7:0>(v9973))
  t470 = (0x1f * extract<7:0>(v9973))
  t471 = (0x20 * extract<7:0>(v9973))
  t472 = (0x21 * extract<7:0>(v9973))
  t473 = (0x22 * extract<7:0>(v9973))
  t474 = (0x23 * extract<7:0>(v9973))
  t475 = (0x24 * extract<7:0>(v9973))
  t476 = (0x25 * extract<7:0>(v9973))
  t477 = (0x26 * extract<7:0>(v9973))
  t478 = (0x27 * extract<7:0>(v9973))
  t479 = (0x28 * extract<7:0>(v9973))
  t480 = (0x29 * extract<7:0>(v9973))
  t481 = (0x2a * extract<7:0>(v9973))
  t482 = (0x2b * extract<7:0>(v9973))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18109d3e6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806742bf: mov rbp, rsp
    rbp = v2770;

    // 0x1806742c9: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1806742e0: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18067432c: mov rcx, rdx
    rcx = v2875;

    // 0x18067432f: mov r9, rdx
    r9 = v2875;

    // 0x180674342: imul rdx, rdi
    rdx = v2891;

    // 0x18067436b: mov rcx, rax
    rcx = v2935;

    // 0x180674375: mov rdx, rsi
    rdx = v2944;

    // 0x180674382: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18067438a: add rax, rdx
    rax = t1;

    // 0x180674394: mov rax, r9
    rax = v2879;

    // 0x1806743a1: imul rsi, rdi
    rsi = v3028;

    // 0x1806743df: mov rax, r10
    rax = v2792;

    // 0x1806743e5: mov rsi, rax
    rsi = v3114;

    // 0x1806743e8: mov rdx, r10
    rdx = v2792;

    // 0x180674504: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180674520: mov rsi, rax
    rsi = v3627;

    // 0x180674523: mov r8, rax
    r8 = v3627;

    // 0x180674526: xor rsi, rdx
    rsi = v3629;

    // 0x18067452d: mov rcx, rsi
    rcx = v3642;

    // 0x180674534: mov rax, rsi
    rax = v3642;

    // 0x18067454f: mov r12, r8
    r12 = v3633;

    // 0x180674552: mov r9, r8
    r9 = v3633;

    // 0x180674559: xor r12, rdi
    r12 = v3671;

    // 0x180674560: mov rcx, r12
    rcx = v3706;

    // 0x180674567: mov r8, r12
    r8 = v3706;

    // 0x18067456e: shr r8, cl
    r8 = v3721;

    // 0x180674582: mov rdx, r8
    rdx = v3753;

    // 0x1806745a0: mov rsi, r9
    rsi = v3686;

    // 0x1806745a3: xor rsi, rax
    rsi = v3786;

    // 0x1806745aa: mov rcx, rsi
    rcx = v3797;

    // 0x1806745b1: mov rdi, rsi
    rdi = v3797;

    // 0x1806745fe: or rcx, r8
    rcx = v3779;

    // 0x180674601: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x18067460f: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180674619: mov rcx, qword ptr [rax + 8]
    rcx = v2059;

    // 0x180674624: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x18067462f: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18067463a: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180674645: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x180674653: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x180674661: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x18067466f: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x18067467d: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x1806746a7: mov rcx, qword ptr [rax + 0x178]
    rcx = v2057;

    // 0x1806746bf: mov rax, qword ptr [rbp - 0x18]
    rax = v2914;

    // 0x1806746cd: mov rax, qword ptr [rbp - 0x70]
    rax = v3061;

    // 0x1806746d1: mov rdx, qword ptr [rbp - 8]
    rdx = v3036;

    // 0x1806746e6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3633;

    // 0x1806746ea: xor rdx, r8
    rdx = v4103;

    // 0x1806746f1: mov rcx, rdx
    rcx = v4114;

    // 0x1806746f8: mov rax, rdx
    rax = v4114;

    // 0x180674709: mov r15, qword ptr [rbp - 0x60]
    r15 = v3193;

    // 0x18067473d: imul rax, rdx
    rax = v4215;

    // 0x18067474b: mov r14, qword ptr [rbp - 0x38]
    r14 = v2807;

    // 0x18067476f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2835;

    // 0x180674776: or r8, rcx
    r8 = v4254;

    // 0x180674779: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3009;

    // 0x180674788: mov r15, qword ptr [rbp - 0x40]
    r15 = v2792;

    // 0x1806747a4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3125;

    // 0x1806747c1: sub rsi, rdi
    rsi = v4354;

    // 0x1806747c4: add r12, rdi
    r12 = v4370;

    // 0x1806747c7: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3108;

    // 0x1806747cf: add r12, rsi
    r12 = v4386;

    // 0x1806747d9: mov rax, qword ptr [rbp - 0x30]
    rax = v3331;

    // 0x1806747dd: mov rax, qword ptr [rax + rdx]
    rax = v4145;

    // 0x1806747e8: mov rax, qword ptr [rbp - 0x68]
    rax = v3398;

    // 0x1806747ec: mov rax, qword ptr [rax + rdx]
    rax = v4145;

    // 0x1806747f7: mov rax, qword ptr [r13 + rdx]
    rax = v4145;

    // 0x180674803: mov rax, qword ptr [r11 + rdx]
    rax = v4145;

    // 0x18067480b: mov rax, qword ptr [r10 + rdx]
    rax = v4145;

    // 0x18067482f: mov r11, r14
    r11 = v4223;

    // 0x180674845: mov r14, qword ptr [rbp - 0x18]
    r14 = v4197;

    // 0x180674849: imul r9, r14
    r9 = v4515;

    // 0x18067486c: mov r12, qword ptr [rbp - 0x50]
    r12 = v3121;

    // 0x180674873: mov r10, qword ptr [rbp - 0x10]
    r10 = v3125;

    // 0x180674891: sub rax, rdi
    rax = v4605;

    // 0x180674894: add rdx, rdi
    rdx = v4621;

    // 0x18067489b: add rdx, rax
    rdx = v4637;

    // 0x1806748b2: mov rsi, r15
    rsi = v4292;

    // 0x1806748cf: imul rax, r14
    rax = v4699;

    // 0x1806748e1: mov rsi, r10
    rsi = v4722;

    // 0x1806748f2: mov rax, qword ptr [rbp - 0xb8]
    rax = v4008;

    // 0x1806748f9: lea rsi, [rax + 8]
    rsi = t2;

    // 0x180674907: and rdi, rsi
    rdi = t3;

    // 0x18067491f: mov rsi, rax
    rsi = v4757;

    // 0x180674922: shr rsi, 0x29
    rsi = t4;

    // 0x18067492a: adc esi, 0
    rsi = t5;

    // 0x18067492d: shl rsi, 0x29
    rsi = t6;

    // 0x180674931: or rsi, rdi
    rsi = t7;

    // 0x180674941: mov rbx, r11
    rbx = v4496;

    // 0x180674944: add rdi, rax
    rdi = t8;

    // 0x180674947: sub rdi, rsi
    rdi = t9;

    // 0x180674954: add rax, rdi
    rax = t10;

    // 0x180674957: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2865;

    // 0x18067495b: imul rax, rdi
    rax = v4863;

    // 0x18067495f: add rax, rsi
    rax = t11;

    // 0x180674973: mov r13, r10
    r13 = v4722;

    // 0x180674976: sub r13, rax
    r13 = t12;

    // 0x180674979: mov r8, qword ptr [rbp - 8]
    r8 = v4254;

    // 0x180674981: mov r14, r13
    r14 = v4917;

    // 0x18067498e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3125;

    // 0x1806749a7: sub r9, rax
    r9 = t13;

    // 0x1806749aa: add r9, rcx
    r9 = t14;

    // 0x1806749ad: mov r10, r9
    r10 = v4971;

    // 0x1806749bd: mov r12, qword ptr [rbp - 0x20]
    r12 = v3009;

    // 0x1806749c1: mov rsi, r12
    rsi = v4990;

    // 0x1806749da: mov r9, qword ptr [rbp - 0x78]
    r9 = v3108;

    // 0x1806749e4: imul rax, rcx
    rax = v5004;

    // 0x180674a0d: mov r13, rbx
    r13 = v4843;

    // 0x180674a30: imul rsi, rdi
    rsi = v5099;

    // 0x180674a58: mov rax, r12
    rax = v4990;

    // 0x180674a5e: sub rax, rdx
    rax = v5152;

    // 0x180674a71: add rsi, rdx
    rsi = v5178;

    // 0x180674a78: add rsi, rcx
    rsi = v5186;

    // 0x180674a82: sub r10, r14
    r10 = v4979;

    // 0x180674aa3: mov rcx, r11
    rcx = v4954;

    // 0x180674aae: mov r11, qword ptr [rbp - 0x30]
    r11 = v4481;

    // 0x180674ab8: mov rsi, r11
    rsi = v5264;

    // 0x180674ac1: mov r14, rcx
    r14 = v5251;

    // 0x180674ad2: mov rdi, rsi
    rdi = v5276;

    // 0x180674ad5: mov rax, rsi
    rax = v5276;

    // 0x180674b05: or rdx, r14
    rdx = v5399;

    // 0x180674b0e: mov r15, rax
    r15 = v5324;

    // 0x180674b63: or rsi, r8
    rsi = v5556;

    // 0x180674b7a: sub rax, rsi
    rax = v5583;

    // 0x180674b8a: mov rax, rsi
    rax = v5563;

    // 0x180674b9d: mov r15, qword ptr [rbp - 0x18]
    r15 = v4197;

    // 0x180674ba1: imul rdx, r15
    rdx = v5600;

    // 0x180674ba8: mov r14, qword ptr [rbp - 0x48]
    r14 = v2865;

    // 0x180674bac: imul rsi, r14
    rsi = v5634;

    // 0x180674be5: add rax, rdx
    rax = v5693;

    // 0x180674bf9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3614;

    // 0x180674c00: mov rax, rdx
    rax = v5726;

    // 0x180674c03: xor rax, rdi
    rax = v5724;

    // 0x180674c0a: mov rcx, rax
    rcx = v5737;

    // 0x180674c11: mov rsi, rax
    rsi = v5737;

    // 0x180674c28: mov r8, rdx
    r8 = v5726;

    // 0x180674c2b: mov r11, rdx
    r11 = v5726;

    // 0x180674c2e: xor r8, rax
    r8 = v5773;

    // 0x180674c35: mov rcx, r8
    rcx = v5786;

    // 0x180674c3c: mov rdx, r8
    rdx = v5786;

    // 0x180674c5e: mov rdi, r11
    rdi = v5777;

    // 0x180674c61: xor rdi, rax
    rdi = v5837;

    // 0x180674c68: mov rcx, rdi
    rcx = v5848;

    // 0x180674c6f: mov r8, rdi
    r8 = v5848;

    // 0x180674ca7: mov rdi, r11
    rdi = v5777;

    // 0x180674caa: xor rdi, rsi
    rdi = v5914;

    // 0x180674cb1: mov rcx, rdi
    rcx = v5925;

    // 0x180674cb8: mov r8, rdi
    r8 = v5925;

    // 0x180674ce5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4707;

    // 0x180674cfe: mov r8, r11
    r8 = v5777;

    // 0x180674d01: xor r8, rdi
    r8 = v6003;

    // 0x180674d08: mov rcx, r8
    rcx = v6014;

    // 0x180674d0f: mov r10, r8
    r10 = v6014;

    // 0x180674d1f: mov r9, qword ptr [rbp - 0x80]
    r9 = v4742;

    // 0x180674d44: mov r8, rcx
    r8 = v6087;

    // 0x180674d51: mov r9, qword ptr [rbp - 0x10]
    r9 = v5251;

    // 0x180674d55: mov rdx, r9
    rdx = v6093;

    // 0x180674d58: xor rdx, rax
    rdx = v6091;

    // 0x180674d5f: mov rcx, rdx
    rcx = v6104;

    // 0x180674d66: mov rdi, rdx
    rdi = v6104;

    // 0x180674d8b: mov rsi, r9
    rsi = v6093;

    // 0x180674d8e: xor rsi, rdx
    rsi = v6162;

    // 0x180674d95: mov rcx, rsi
    rcx = v6173;

    // 0x180674d9c: mov rax, rsi
    rax = v6173;

    // 0x180674dd4: mov rdi, r9
    rdi = v6093;

    // 0x180674dd7: mov r10, r9
    r10 = v6093;

    // 0x180674dda: xor rdi, rsi
    rdi = v6253;

    // 0x180674de1: mov rcx, rdi
    rcx = v6266;

    // 0x180674de8: mov r8, rdi
    r8 = v6266;

    // 0x180674e09: mov r9, rcx
    r9 = v6315;

    // 0x180674e1d: mov rdi, r10
    rdi = v6257;

    // 0x180674e20: xor rdi, rsi
    rdi = v6335;

    // 0x180674e27: mov rcx, rdi
    rcx = v6346;

    // 0x180674e2e: mov r8, rdi
    r8 = v6346;

    // 0x180674e61: mov rsi, rax
    rsi = v6434;

    // 0x180674e6e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3633;

    // 0x180674e72: xor rdi, rax
    rdi = v6438;

    // 0x180674e79: mov rcx, rdi
    rcx = v6449;

    // 0x180674e80: mov rdx, rdi
    rdx = v6449;

    // 0x180674e91: mov r9, r15
    r9 = v5628;

    // 0x180674eb4: sub rcx, r12
    rcx = v6534;

    // 0x180674eb7: imul rcx, rsi
    rcx = v6547;

    // 0x180674ec2: lea r14, [r12 + rcx]
    r14 = v6555;

    // 0x180674ee0: mov rdi, r11
    rdi = v5777;

    // 0x180674ee3: xor rdi, rdx
    rdi = v6590;

    // 0x180674eea: mov rcx, rdi
    rcx = v6601;

    // 0x180674ef1: mov rsi, rdi
    rsi = v6601;

    // 0x180674f05: mov r10, r11
    r10 = v5777;

    // 0x180674f08: xor r10, r8
    r10 = v6630;

    // 0x180674f0f: mov rcx, r10
    rcx = v6641;

    // 0x180674f16: mov rax, r10
    rax = v6641;

    // 0x180674f48: mov rdi, r11
    rdi = v5777;

    // 0x180674f4b: xor rdi, rsi
    rdi = v6708;

    // 0x180674f52: mov rcx, rdi
    rcx = v6719;

    // 0x180674f59: mov r8, rdi
    r8 = v6719;

    // 0x180674f7a: imul rbx, r9
    rbx = v6582;

    // 0x180674f85: mov r15, qword ptr [rbp - 0x38]
    r15 = v2807;

    // 0x180674f8c: mov r9, qword ptr [rbp - 8]
    r9 = v4254;

    // 0x180674fc2: mov rdi, r11
    rdi = v5777;

    // 0x180674fc5: xor rdi, rsi
    rdi = v6853;

    // 0x180674fcc: mov rcx, rdi
    rcx = v6864;

    // 0x180674fd3: mov r10, rdi
    r10 = v6864;

    // 0x180674fe4: mov rsi, r9
    rsi = v6794;

    // 0x180674fff: mov r9, rdx
    r9 = v6937;

    // 0x180675010: mov rdi, r11
    rdi = v5777;

    // 0x180675013: xor rdi, rsi
    rdi = v6943;

    // 0x18067501a: mov rcx, rdi
    rcx = v6954;

    // 0x180675021: mov r10, rdi
    r10 = v6954;

    // 0x180675043: mov rax, r10
    rax = v7012;

    // 0x180675046: mov rsi, r14
    rsi = v6814;

    // 0x180675053: sub rax, r12
    rax = v7045;

    // 0x180675060: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4008;

    // 0x180675067: mov r11, r14
    r11 = v7063;

    // 0x18067506a: xor r11, r10
    r11 = t15;

    // 0x18067506d: imul r11, r10
    r11 = t16;

    // 0x180675071: mov rcx, r11
    rcx = v7074;

    // 0x180675074: shr rcx, 0x3c
    rcx = t17;

    // 0x180675078: mov rdx, r11
    rdx = v7074;

    // 0x18067507b: shr rdx, 0x20
    rdx = t18;

    // 0x18067507f: shr rdx, cl
    rdx = t19;

    // 0x18067509e: add rax, rsi
    rax = v7032;

    // 0x1806750ae: xor rdx, r11
    rdx = t20;

    // 0x1806750b1: imul rdx, r10
    rdx = t21;

    // 0x1806750bf: mov r11, r14
    r11 = v7063;

    // 0x1806750c2: xor r11, r10
    r11 = t22;

    // 0x1806750c5: imul r11, r10
    r11 = t23;

    // 0x1806750c9: mov rcx, r11
    rcx = v7170;

    // 0x1806750cc: shr rcx, 0x3c
    rcx = t24;

    // 0x1806750d0: mov rax, r11
    rax = v7170;

    // 0x1806750d3: shr rax, 0x20
    rax = t25;

    // 0x1806750d7: shr rax, cl
    rax = t26;

    // 0x1806750da: xor rax, r11
    rax = t27;

    // 0x1806750dd: imul rax, r10
    rax = t28;

    // 0x1806750e4: mov r9, qword ptr [rbp - 0x78]
    r9 = v3108;

    // 0x1806750f6: xor rdx, rax
    rdx = t29;

    // 0x180675108: sete sil
    rsi = t30;

    // 0x18067510c: mov r10, rsi
    r10 = v7262;

    // 0x180675120: mov r11, r14
    r11 = v7063;

    // 0x180675123: xor r11, rdx
    r11 = t31;

    // 0x180675126: imul r11, rdx
    r11 = t32;

    // 0x18067512a: mov rcx, r11
    rcx = v7288;

    // 0x18067512d: shr rcx, 0x3c
    rcx = t33;

    // 0x180675131: mov r15, r11
    r15 = v7288;

    // 0x180675134: shr r15, 0x20
    r15 = t34;

    // 0x180675138: shr r15, cl
    r15 = t35;

    // 0x18067513b: xor r15, r11
    r15 = t36;

    // 0x18067513e: imul r15, rdx
    r15 = t37;

    // 0x180675142: xor r15, rax
    r15 = t38;

    // 0x180675152: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4877;

    // 0x180675159: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4917;

    // 0x180675160: lea rcx, [rcx + rdx]
    rcx = v7345;

    // 0x180675164: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5225;

    // 0x180675173: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5025;

    // 0x18067517a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5050;

    // 0x180675182: sete sil
    rsi = t39;

    // 0x180675197: mov r11, r14
    r11 = v7063;

    // 0x18067519a: xor r11, rdx
    r11 = t40;

    // 0x18067519d: imul r11, rdx
    r11 = t41;

    // 0x1806751a1: mov rcx, r11
    rcx = v7406;

    // 0x1806751a4: shr rcx, 0x3c
    rcx = t42;

    // 0x1806751a8: mov r15, r11
    r15 = v7406;

    // 0x1806751ab: shr r15, 0x20
    r15 = t43;

    // 0x1806751af: shr r15, cl
    r15 = t44;

    // 0x1806751bc: mov r13, qword ptr [rbp - 0x160]
    r13 = v5198;

    // 0x1806751c3: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5705;

    // 0x1806751ce: xor r15, r11
    r15 = t45;

    // 0x1806751d1: imul r15, rdx
    r15 = t46;

    // 0x1806751d5: mov edx, r10d
    rdx = t47;

    // 0x1806751d8: and dl, sil
    rdx = t48;

    // 0x1806751db: and dl, r9b
    rdx = t49;

    // 0x1806751de: xor r15, rax
    r15 = t50;

    // 0x1806751f1: sete r10b
    r10 = t51;

    // 0x1806751ff: mov r15, r14
    r15 = v7063;

    // 0x180675202: xor r15, r11
    r15 = t52;

    // 0x180675205: imul r15, r11
    r15 = t53;

    // 0x180675209: mov rcx, r15
    rcx = v7517;

    // 0x18067520c: shr rcx, 0x3c
    rcx = t54;

    // 0x180675210: mov rbx, r15
    rbx = v7517;

    // 0x180675213: shr rbx, 0x20
    rbx = t55;

    // 0x180675217: shr rbx, cl
    rbx = t56;

    // 0x18067521a: xor rbx, r15
    rbx = t57;

    // 0x18067521d: imul rbx, r11
    rbx = t58;

    // 0x180675221: xor rbx, rax
    rbx = t59;

    // 0x18067522b: mov rax, rbx
    rax = v7557;

    // 0x18067522e: sub rax, qword ptr [rbp - 0x118]
    rax = t60;

    // 0x180675235: sub rax, r12
    rax = v7577;

    // 0x180675238: sub rax, rdi
    rax = v7585;

    // 0x18067523b: sub rax, r8
    rax = v7593;

    // 0x180675248: add rcx, rax
    rcx = t61;

    // 0x18067524b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6213;

    // 0x18067524f: add rsi, qword ptr [rbp - 0xf0]
    rsi = v3904;

    // 0x180675264: add rsi, qword ptr [rbp - 0x120]
    rsi = v7637;

    // 0x18067526b: add rsi, r8
    rsi = v7645;

    // 0x18067527f: add rsi, rcx
    rsi = v7653;

    // 0x180675286: mov rdi, qword ptr [rbp - 8]
    rdi = v7221;

    // 0x18067528a: or rdi, rax
    rdi = v7663;

    // 0x180675291: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5050;

    // 0x180675295: sub rcx, r14
    rcx = t62;

    // 0x180675298: mov r9, qword ptr [rbp - 0x48]
    r9 = v6796;

    // 0x1806752a0: mov rax, qword ptr [rbp - 0xd0]
    rax = v3930;

    // 0x1806752a7: sub rax, r14
    rax = t63;

    // 0x1806752aa: sub rax, rcx
    rax = v7742;

    // 0x1806752ad: add rcx, r14
    rcx = v7063;

    // 0x1806752b0: mov rdx, rcx
    rdx = v7758;

    // 0x1806752b3: mov r14, qword ptr [rbp - 0x40]
    r14 = v6983;

    // 0x1806752b7: mov rcx, r14
    rcx = v7768;

    // 0x1806752ba: or rcx, rdi
    rcx = v7706;

    // 0x1806752c1: add rax, rdx
    rax = v7766;

    // 0x1806752e3: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v2794;

    // 0x1806752f0: mov rdx, rax
    rdx = v7823;

    // 0x1806752f3: mov r8, qword ptr [rbp - 0x58]
    r8 = v7353;

    // 0x1806752f7: sub rdx, r8
    rdx = v7831;

    // 0x1806752fe: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3956;

    // 0x180675305: sub rsi, r8
    rsi = v7847;

    // 0x180675308: sub rsi, rdx
    rsi = v7849;

    // 0x18067530b: add rdx, r8
    rdx = v7833;

    // 0x180675312: add rsi, rdx
    rsi = v7865;

    // 0x18067531c: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v2967;

    // 0x180675323: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4481;

    // 0x180675327: lea rbx, [rdi + rsi]
    rbx = v7896;

    // 0x18067532b: imul rbx, qword ptr [rbp - 0x28]
    rbx = v7900;

    // 0x180675330: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v2935;

    // 0x18067533a: mov r8, qword ptr [rbp - 0x168]
    r8 = v4659;

    // 0x180675351: mov r11, qword ptr [rbp - 0x18]
    r11 = v6498;

    // 0x180675355: imul rdx, r11
    rdx = v7928;

    // 0x180675359: mov r15, qword ptr [rbp - 0x170]
    r15 = v3995;

    // 0x180675360: add rdi, r15
    rdi = t64;

    // 0x180675363: sub rdi, rdx
    rdi = t65;

    // 0x180675366: sub rdi, rbx
    rdi = t66;

    // 0x18067536d: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v2988;

    // 0x180675374: sub r8, rdx
    r8 = t67;

    // 0x180675377: sub r8, rbx
    r8 = t68;

    // 0x18067537a: sub r8, rdi
    r8 = v7982;

    // 0x180675385: add rbx, rdx
    rbx = v7938;

    // 0x180675388: add rbx, rdi
    rbx = v8010;

    // 0x18067538b: add rbx, r8
    rbx = v8018;

    // 0x18067538e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5251;

    // 0x180675392: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3969;

    // 0x180675399: sub rcx, rdx
    rcx = t69;

    // 0x18067539c: mov rdi, qword ptr [rbp - 8]
    rdi = v7706;

    // 0x1806753a4: add rcx, rdx
    rcx = v8036;

    // 0x1806753ab: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3917;

    // 0x1806753b2: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3982;

    // 0x1806753b9: sub rcx, rdx
    rcx = t70;

    // 0x1806753bc: mov r12, r9
    r12 = v7734;

    // 0x1806753bf: mov r8, r14
    r8 = v7768;

    // 0x1806753c2: or r12, r14
    r12 = v7768;

    // 0x1806753c5: or r12, rdi
    r12 = v8046;

    // 0x1806753cc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4440;

    // 0x1806753d3: sub rcx, rdx
    rcx = t71;

    // 0x1806753da: add rcx, rdx
    rcx = v8071;

    // 0x1806753e4: add r12, rdx
    r12 = v8071;

    // 0x1806753eb: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4412;

    // 0x1806753f2: mov rdx, r15
    rdx = v7942;

    // 0x1806753f5: sub rcx, r15
    rcx = t72;

    // 0x1806753fc: mov r15, rdi
    r15 = v8046;

    // 0x1806753ff: add rcx, rdx
    rcx = v8159;

    // 0x180675409: mov rdi, rsi
    rdi = v7898;

    // 0x18067540c: sub r13, rsi
    r13 = v7813;

    // 0x180675411: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6395;

    // 0x180675422: mov r14, qword ptr [rbp - 0x80]
    r14 = v6240;

    // 0x180675429: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2835;

    // 0x180675430: or rsi, r11
    rsi = v7936;

    // 0x180675433: or rsi, r14
    rsi = v8233;

    // 0x180675436: imul rsi, r13
    rsi = v8196;

    // 0x18067543a: sub rax, rdi
    rax = v7823;

    // 0x180675444: lea rcx, [rsi + rdi]
    rcx = v8247;

    // 0x180675448: add rsi, rax
    rsi = v8247;

    // 0x18067544e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4466;

    // 0x180675455: add rcx, rax
    rcx = v8271;

    // 0x180675458: sub rsi, rax
    rsi = v8291;

    // 0x18067545f: add rcx, r13
    rcx = v8299;

    // 0x180675462: sub rsi, r13
    rsi = v8307;

    // 0x180675469: add rsi, rcx
    rsi = v8319;

    // 0x180675470: mov rax, qword ptr [rbp - 0x68]
    rax = v4453;

    // 0x180675474: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4008;

    // 0x18067547b: sub rax, rcx
    rax = t73;

    // 0x180675482: add rax, rcx
    rax = v8360;

    // 0x180675489: mov rax, rdi
    rax = v8194;

    // 0x18067548c: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4021;

    // 0x180675493: sub rax, rcx
    rax = t74;

    // 0x18067549a: add rax, rcx
    rax = v8395;

    // 0x1806754ab: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4034;

    // 0x1806754b2: sub r15, rdx
    r15 = v8430;

    // 0x1806754ba: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4047;

    // 0x1806754c1: sbb r14, rcx
    r14 = v8442;

    // 0x1806754c4: and r10b, byte ptr [rbp - 0x90]
    r10 = t75;

    // 0x1806754cb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3108;

    // 0x1806754d6: mov rdi, qword ptr [rbp - 0x130]
    rdi = v7262;

    // 0x1806754ee: add r15, rdx
    r15 = v8432;

    // 0x1806754f4: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4077;

    // 0x1806754fb: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5563;

    // 0x180675502: sub r12, rax
    r12 = v8523;

    // 0x18067550a: add r12, rax
    r12 = v8521;

    // 0x18067550d: mov rax, r11
    rax = v7936;

    // 0x180675510: or rax, r9
    rax = v8545;

    // 0x18067551d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3614;

    // 0x180675536: sub rdi, r12
    rdi = v8556;

    // 0x18067554b: mov r10, r9
    r10 = v8580;

    // 0x18067554e: xor r10, r13
    r10 = v8582;

    // 0x180675555: mov rcx, r10
    rcx = v8593;

    // 0x18067555c: mov rax, r10
    rax = v8593;

    // 0x180675573: mov r10, r9
    r10 = v8580;

    // 0x180675576: xor r10, r11
    r10 = v8629;

    // 0x18067557d: mov rcx, r10
    rcx = v8640;

    // 0x180675584: mov rdx, r10
    rdx = v8640;

    // 0x1806755a6: mov r11, r9
    r11 = v8580;

    // 0x1806755a9: xor r11, r10
    r11 = v8691;

    // 0x1806755b0: mov rcx, r11
    rcx = v8702;

    // 0x1806755b7: mov r13, r11
    r13 = v8702;

    // 0x1806755e5: or rax, rcx
    rax = v8733;

    // 0x1806755f2: xor r9, r10
    r9 = v8774;

    // 0x1806755f9: mov rcx, r9
    rcx = v8783;

    // 0x180675600: mov r11, r9
    r11 = v8783;

    // 0x180675621: mov r13, r12
    r13 = v8537;

    // 0x180675624: sub r8, r12
    r8 = v8558;

    // 0x180675627: sub r8, rdi
    r8 = v8841;

    // 0x18067562a: mov r11, qword ptr [rbp - 0x40]
    r11 = v6983;

    // 0x180675634: or rcx, rax
    rcx = v8767;

    // 0x180675641: mov rax, qword ptr [rbp - 0x20]
    rax = v7685;

    // 0x18067564d: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x180675658: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8119;

    // 0x180675664: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7783;

    // 0x180675670: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7877;

    // 0x180675684: mov r9, qword ptr [rbp - 0x10]
    r9 = v8052;

    // 0x180675690: mov r9, qword ptr [rbp - 0x70]
    r9 = v8138;

    // 0x18067569c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v8175;

    // 0x1806756ab: mov r9, qword ptr [rbp - 0x60]
    r9 = v8339;

    // 0x1806756b7: mov r9, qword ptr [rbp - 0x68]
    r9 = v8374;

    // 0x1806756c3: mov r9, qword ptr [rbp - 0x30]
    r9 = v8409;

    // 0x1806756e9: sub rsi, r13
    rsi = v9048;

    // 0x1806756ec: add rsi, rdx
    rsi = v9046;

    // 0x1806756ef: sub rsi, rdi
    rsi = v9063;

    // 0x1806756f2: add rdi, r13
    rdi = v8839;

    // 0x1806756f5: sub rsi, r8
    rsi = v9071;

    // 0x1806756f8: add rdi, r8
    rdi = v8859;

    // 0x1806756fb: mov rbx, qword ptr [rbp - 8]
    rbx = v7706;

    // 0x180675703: add rdi, rsi
    rdi = v9105;

    // 0x18067570e: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4060;

    // 0x180675715: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v4427;

    // 0x18067571c: sub rdx, rax
    rdx = t76;

    // 0x180675723: add rdx, rax
    rdx = v9128;

    // 0x18067572e: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3904;

    // 0x180675735: mov rax, qword ptr [rbp - 0x88]
    rax = v7012;

    // 0x18067573f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7353;

    // 0x180675746: mov rdi, rax
    rdi = v9167;

    // 0x180675767: add rdx, rax
    rdx = v9199;

    // 0x18067579f: add rax, qword ptr [rbp - 0xa0]
    rax = t77;

    // 0x1806757ae: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v3943;

    // 0x1806757c5: add rdx, rax
    rdx = v9286;

    // 0x1806757d0: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6133;

    // 0x1806757d7: mov rax, r8
    rax = v9313;

    // 0x1806757f2: add rdx, r8
    rdx = v9323;

    // 0x1806757f5: imul rdx, qword ptr [rbp - 0x28]
    rdx = v9325;

    // 0x18067580a: imul rsi, qword ptr [rbp - 0x18]
    rsi = v9347;

    // 0x180675828: sub r8, rdi
    r8 = v9365;

    // 0x180675832: sub r8, r10
    r8 = v9385;

    // 0x180675835: mov r11, r8
    r11 = v9405;

    // 0x180675849: add rax, r9
    rax = v9274;

    // 0x180675852: add rax, rdi
    rax = v9445;

    // 0x180675855: add rax, r10
    rax = v9453;

    // 0x180675858: add rax, r8
    rax = v9461;

    // 0x180675872: pop rbp
    rbp = v2057;

    // 0x1803bc234: mov rsp, r12
    rsp = v8883;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8896;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8909;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8922;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8026;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8946;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8959;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8972;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8985;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8998;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9011;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9109;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9144;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v9527;

    // 0x180019c53: mov rbp, rdx
    rbp = v9537;

    // 0x180019c56: mov rsi, rcx
    rsi = v9535;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v7439;

    // 0x180019c6b: mov rdi, r9
    rdi = v9549;

    // 0x180019c6e: imul rdi, rdx
    rdi = t78;

    // 0x180019c72: mov r8, rdi
    r8 = v9715;

    // 0x180019c75: shr r8, 0x20
    r8 = t79;

    // 0x180019c79: mov rcx, rdi
    rcx = v9715;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t80;

    // 0x180019c80: shr r8, cl
    r8 = t81;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v9754;

    // 0x180019c97: sub rcx, r12
    rcx = v9756;

    // 0x180019ca3: xor rdi, r8
    rdi = t82;

    // 0x180019ca6: imul rdi, rdx
    rdi = t83;

    // 0x180019caa: xor rdi, r9
    rdi = t84;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v9752;

    // 0x180019cb8: sub rcx, r13
    rcx = v9806;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v9709;

    // 0x180019cc4: sub rax, r13
    rax = v9754;

    // 0x180019cd1: imul rcx, rdi
    rcx = t85;

    // 0x180019cdf: xor r15, rcx
    r15 = t86;

    // 0x180019ce7: mov rbp, rax
    rbp = v9829;

    // 0x180019cea: mov ecx, r15d
    rcx = t87;

    // 0x180019cfa: imul rcx, rdi
    rcx = t88;

    // 0x180019d08: xor rdx, rcx
    rdx = t89;

    // 0x180019d0b: mov rcx, rdx
    rcx = v9883;

    // 0x180019d0e: xor rcx, rbp
    rcx = v9890;

    // 0x180019d11: add rbp, rax
    rbp = v9829;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v9827;

    // 0x180019d23: cmova rbp, rdx
    rbp = t90;

    // 0x180019d31: imul rax, rdi
    rax = t91;

    // 0x180019d44: xor rcx, r9
    rcx = t92;

    // 0x180019d47: xor rcx, rax
    rcx = t93;

    // 0x180019d54: imul rax, rdi
    rax = t94;

    // 0x180019d5f: sub r8, rax
    r8 = t95;

    // 0x180019d62: mov rdx, rbp
    rdx = v9936;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t96;
    *(uint8_t*)0x7fff001fee4e = t97;
    *(uint8_t*)0x7fff001fee4d = t98;
    *(uint8_t*)0x7fff001fee4c = t99;
    *(uint8_t*)0x7fff001fee4b = t100;
    *(uint8_t*)0x7fff001fee4a = t101;
    *(uint8_t*)0x7fff001fee49 = t102;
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
    *(uint8_t*)0x7fff001fee7f = t103;
    *(uint8_t*)0x7fff001fee7e = t104;
    *(uint8_t*)0x7fff001fee7d = t105;
    *(uint8_t*)0x7fff001fee7c = t106;
    *(uint8_t*)0x7fff001fee7b = t107;
    *(uint8_t*)0x7fff001fee7a = t108;
    *(uint8_t*)0x7fff001fee79 = t109;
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
    *(uint8_t*)0x7fff001fee27 = t110;
    *(uint8_t*)0x7fff001fee26 = t111;
    *(uint8_t*)0x7fff001fee25 = t112;
    *(uint8_t*)0x7fff001fee24 = t113;
    *(uint8_t*)0x7fff001fee23 = t114;
    *(uint8_t*)0x7fff001fee22 = t115;
    *(uint8_t*)0x7fff001fee21 = t116;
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
    *(uint8_t*)0x7fff001feebf = t117;
    *(uint8_t*)0x7fff001feebe = t118;
    *(uint8_t*)0x7fff001feebd = t119;
    *(uint8_t*)0x7fff001feebc = t120;
    *(uint8_t*)0x7fff001feebb = t121;
    *(uint8_t*)0x7fff001feeba = t122;
    *(uint8_t*)0x7fff001feeb9 = t123;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t124;
    *(uint8_t*)0x7fff001feec6 = t125;
    *(uint8_t*)0x7fff001feec5 = t126;
    *(uint8_t*)0x7fff001feec4 = t127;
    *(uint8_t*)0x7fff001feec3 = t128;
    *(uint8_t*)0x7fff001feec2 = t129;
    *(uint8_t*)0x7fff001feec1 = t130;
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
    *(uint8_t*)0x7fff001feee7 = t131;
    *(uint8_t*)0x7fff001feee6 = t132;
    *(uint8_t*)0x7fff001feee5 = t133;
    *(uint8_t*)0x7fff001feee4 = t134;
    *(uint8_t*)0x7fff001feee3 = t135;
    *(uint8_t*)0x7fff001feee2 = t136;
    *(uint8_t*)0x7fff001feee1 = t137;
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
    *(uint8_t*)0x7fff001feeff = t138;
    *(uint8_t*)0x7fff001feefe = t139;
    *(uint8_t*)0x7fff001feefd = t140;
    *(uint8_t*)0x7fff001feefc = t141;
    *(uint8_t*)0x7fff001feefb = t142;
    *(uint8_t*)0x7fff001feefa = t143;
    *(uint8_t*)0x7fff001feef9 = t144;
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
    *(uint8_t*)0x7fff001fef0f = t145;
    *(uint8_t*)0x7fff001fef0e = t146;
    *(uint8_t*)0x7fff001fef0d = t147;
    *(uint8_t*)0x7fff001fef0c = t148;
    *(uint8_t*)0x7fff001fef0b = t149;
    *(uint8_t*)0x7fff001fef0a = t150;
    *(uint8_t*)0x7fff001fef09 = t151;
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
    *(uint8_t*)0x7fff001fef37 = t152;
    *(uint8_t*)0x7fff001fef36 = t153;
    *(uint8_t*)0x7fff001fef35 = t154;
    *(uint8_t*)0x7fff001fef34 = t155;
    *(uint8_t*)0x7fff001fef33 = t156;
    *(uint8_t*)0x7fff001fef32 = t157;
    *(uint8_t*)0x7fff001fef31 = t158;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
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
    *(uint8_t*)0x7fff001fef7f = t166;
    *(uint8_t*)0x7fff001fef7e = t167;
    *(uint8_t*)0x7fff001fef7d = t168;
    *(uint8_t*)0x7fff001fef7c = t169;
    *(uint8_t*)0x7fff001fef7b = t170;
    *(uint8_t*)0x7fff001fef7a = t171;
    *(uint8_t*)0x7fff001fef79 = t172;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t173;
    *(uint8_t*)0x7fff001fefbe = t174;
    *(uint8_t*)0x7fff001fefbd = t175;
    *(uint8_t*)0x7fff001fefbc = t176;
    *(uint8_t*)0x7fff001fefbb = t177;
    *(uint8_t*)0x7fff001fefba = t178;
    *(uint8_t*)0x7fff001fefb9 = t179;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f6a30: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18109d3f7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18109d408: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806742be: push rbp
    *(uint8_t*)0x7fff001fee37 = t173;
    *(uint8_t*)0x7fff001fee36 = t174;
    *(uint8_t*)0x7fff001fee35 = t175;
    *(uint8_t*)0x7fff001fee34 = t176;
    *(uint8_t*)0x7fff001fee33 = t177;
    *(uint8_t*)0x7fff001fee32 = t178;
    *(uint8_t*)0x7fff001fee31 = t179;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806742d9: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x60;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x4;
    *(uint64_t*)0x7fff001fec68 = v2794;

    // 0x180674301: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xddab0327aa33cf9;

    // 0x180674308: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2835;

    // 0x18067431b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xddab0327aa33cfa;

    // 0x180674346: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x18067434d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2914;

    // 0x18067436e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x19;
    *(uint8_t*)0x7fff001fec7e = 0xc8;
    *(uint8_t*)0x7fff001fec7d = 0x34;
    *(uint8_t*)0x7fff001fec7c = 0x26;
    *(uint8_t*)0x7fff001fec7b = 0x61;
    *(uint8_t*)0x7fff001fec7a = 0xd;
    *(uint8_t*)0x7fff001fec79 = 0xce;
    *(uint64_t*)0x7fff001fec78 = v2935;

    // 0x18067437b: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x47;
    *(uint8_t*)0x7fff001fec76 = 0x14;
    *(uint8_t*)0x7fff001fec75 = 0x2e;
    *(uint8_t*)0x7fff001fec74 = 0xa5;
    *(uint8_t*)0x7fff001fec73 = 0xcc;
    *(uint8_t*)0x7fff001fec72 = 0x54;
    *(uint8_t*)0x7fff001fec71 = 0xa0;
    *(uint64_t*)0x7fff001fec70 = v2967;

    // 0x18067438d: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t180;
    *(uint8_t*)0x7fff001fec66 = t181;
    *(uint8_t*)0x7fff001fec65 = t182;
    *(uint8_t*)0x7fff001fec64 = t183;
    *(uint8_t*)0x7fff001fec63 = t184;
    *(uint8_t*)0x7fff001fec62 = t185;
    *(uint8_t*)0x7fff001fec61 = t186;
    *(uint64_t*)0x7fff001fec60 = v2988;

    // 0x18067439a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x1806743a5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3036;

    // 0x1806743b9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3061;

    // 0x1806743ca: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8cf7bc057fcd8812;

    // 0x1806743cd: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x64;
    *(uint8_t*)0x7fff001fedfe = 0xb7;
    *(uint8_t*)0x7fff001fedfd = 0xd1;
    *(uint8_t*)0x7fff001fedfc = 0xf2;
    *(uint8_t*)0x7fff001fedfb = 0xd5;
    *(uint8_t*)0x7fff001fedfa = 0x33;
    *(uint8_t*)0x7fff001fedf9 = 0xd2;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1806743f6: cmp r14, 0x78
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180674423: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3193;

    // 0x180674435: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x80;

    // 0x180674455: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x98;

    // 0x180674458: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3121;

    // 0x18067446f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3331;

    // 0x18067447f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180674495: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3398;

    // 0x1806744a5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1806744c2: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1806744c9: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xb0;

    // 0x1806744ce: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3125;

    // 0x1806744e3: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3108;

    // 0x1806744f2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x18067450c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3614;

    // 0x180674548: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x180674555: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3633;

    // 0x180674585: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3753;

    // 0x180674612: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x10;
    *(uint8_t*)0x7fff001fed46 = 0xd;
    *(uint8_t*)0x7fff001fed45 = 0xa4;
    *(uint8_t*)0x7fff001fed44 = 0x1b;
    *(uint8_t*)0x7fff001fed43 = 0xf6;
    *(uint8_t*)0x7fff001fed42 = 0x44;
    *(uint8_t*)0x7fff001fed41 = 0x59;
    *(uint64_t*)0x7fff001fed40 = v3904;

    // 0x18067461d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t187;
    *(uint8_t*)0x7fff001fecae = t188;
    *(uint8_t*)0x7fff001fecad = t189;
    *(uint8_t*)0x7fff001fecac = t190;
    *(uint8_t*)0x7fff001fecab = t191;
    *(uint8_t*)0x7fff001fecaa = t192;
    *(uint8_t*)0x7fff001feca9 = t193;
    *(uint64_t*)0x7fff001feca8 = v3917;

    // 0x180674628: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t194;
    *(uint8_t*)0x7fff001fed66 = t195;
    *(uint8_t*)0x7fff001fed65 = t196;
    *(uint8_t*)0x7fff001fed64 = t197;
    *(uint8_t*)0x7fff001fed63 = t198;
    *(uint8_t*)0x7fff001fed62 = t199;
    *(uint8_t*)0x7fff001fed61 = t200;
    *(uint64_t*)0x7fff001fed60 = v3930;

    // 0x180674633: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x7f;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xb6;
    *(uint64_t*)0x7fff001fec50 = v3943;

    // 0x18067463e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t201;
    *(uint8_t*)0x7fff001fed5e = t202;
    *(uint8_t*)0x7fff001fed5d = t203;
    *(uint8_t*)0x7fff001fed5c = t204;
    *(uint8_t*)0x7fff001fed5b = t205;
    *(uint8_t*)0x7fff001fed5a = t206;
    *(uint8_t*)0x7fff001fed59 = t207;
    *(uint64_t*)0x7fff001fed58 = v3956;

    // 0x18067464c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t208;
    *(uint8_t*)0x7fff001fecbe = t209;
    *(uint8_t*)0x7fff001fecbd = t210;
    *(uint8_t*)0x7fff001fecbc = t211;
    *(uint8_t*)0x7fff001fecbb = t212;
    *(uint8_t*)0x7fff001fecba = t213;
    *(uint8_t*)0x7fff001fecb9 = t214;
    *(uint64_t*)0x7fff001fecb8 = v3969;

    // 0x18067465a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t215;
    *(uint8_t*)0x7fff001fecb6 = t216;
    *(uint8_t*)0x7fff001fecb5 = t217;
    *(uint8_t*)0x7fff001fecb4 = t218;
    *(uint8_t*)0x7fff001fecb3 = t219;
    *(uint8_t*)0x7fff001fecb2 = t220;
    *(uint8_t*)0x7fff001fecb1 = t221;
    *(uint64_t*)0x7fff001fecb0 = v3982;

    // 0x180674668: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t222;
    *(uint8_t*)0x7fff001fecc6 = t223;
    *(uint8_t*)0x7fff001fecc5 = t224;
    *(uint8_t*)0x7fff001fecc4 = t225;
    *(uint8_t*)0x7fff001fecc3 = t226;
    *(uint8_t*)0x7fff001fecc2 = t227;
    *(uint8_t*)0x7fff001fecc1 = t228;
    *(uint64_t*)0x7fff001fecc0 = v3995;

    // 0x180674676: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t229;
    *(uint8_t*)0x7fff001fed7e = t230;
    *(uint8_t*)0x7fff001fed7d = t231;
    *(uint8_t*)0x7fff001fed7c = t232;
    *(uint8_t*)0x7fff001fed7b = t233;
    *(uint8_t*)0x7fff001fed7a = t234;
    *(uint8_t*)0x7fff001fed79 = t235;
    *(uint64_t*)0x7fff001fed78 = v4008;

    // 0x180674684: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t236;
    *(uint8_t*)0x7fff001feca6 = t237;
    *(uint8_t*)0x7fff001feca5 = t238;
    *(uint8_t*)0x7fff001feca4 = t239;
    *(uint8_t*)0x7fff001feca3 = t240;
    *(uint8_t*)0x7fff001feca2 = t241;
    *(uint8_t*)0x7fff001feca1 = t242;
    *(uint64_t*)0x7fff001feca0 = v4021;

    // 0x180674692: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4034;

    // 0x1806746a0: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4047;

    // 0x1806746ae: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t243;
    *(uint8_t*)0x7fff001fec5e = t244;
    *(uint8_t*)0x7fff001fec5d = t245;
    *(uint8_t*)0x7fff001fec5c = t246;
    *(uint8_t*)0x7fff001fec5b = t247;
    *(uint8_t*)0x7fff001fec5a = t248;
    *(uint8_t*)0x7fff001fec59 = t249;
    *(uint64_t*)0x7fff001fec58 = v4060;

    // 0x1806746c6: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4077;

    // 0x1806746d5: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x18067470d: mov qword ptr [r14 + rcx], r15
    *(uint64_t*)0x7fff001fed20 = v4145;

    // 0x180674728: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180674735: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4197;

    // 0x18067474f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xca38035a121a5c11;

    // 0x180674765: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xca38035a121a5c12;

    // 0x18067476b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4254;

    // 0x1806747a0: cmp rdx, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xc0;

    // 0x1806747e1: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4412;

    // 0x1806747f0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x76;
    *(uint8_t*)0x7fff001fec86 = 0x14;
    *(uint8_t*)0x7fff001fec85 = 0xa5;
    *(uint8_t*)0x7fff001fec84 = 0xbb;
    *(uint8_t*)0x7fff001fec83 = 0x19;
    *(uint8_t*)0x7fff001fec82 = 0x61;
    *(uint8_t*)0x7fff001fec81 = 0xf9;
    *(uint64_t*)0x7fff001fec80 = v4427;

    // 0x1806747fc: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4440;

    // 0x180674807: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4453;

    // 0x18067480f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4466;

    // 0x180674821: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4481;

    // 0x180674870: cmp rsi, r12
    *(bytes<0>*)<sym> = 0xc8;

    // 0x1806748ab: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x95;
    *(uint8_t*)0x7fff001fecce = 0xbe;
    *(uint8_t*)0x7fff001feccd = 0x42;
    *(uint8_t*)0x7fff001feccc = 0x98;
    *(uint8_t*)0x7fff001feccb = 0xf9;
    *(uint8_t*)0x7fff001fecca = 0xbe;
    *(uint8_t*)0x7fff001fecc9 = 0x30;
    *(uint64_t*)0x7fff001fecc8 = v4659;

    // 0x1806748d3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4707;

    // 0x1806748ee: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4742;

    // 0x180674919: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x2acc0000;

    // 0x180674926: cmp rdi, 8
    *(bytes<0>*)<sym> = t250;

    // 0x18067492a: adc esi, 0
    *(bytes<0>*)<sym> = t251;

    // 0x180674962: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t252;
    *(uint8_t*)0x7fff001fed96 = t253;
    *(uint8_t*)0x7fff001fed95 = t254;
    *(uint8_t*)0x7fff001fed94 = t255;
    *(uint8_t*)0x7fff001fed93 = t256;
    *(uint8_t*)0x7fff001fed92 = t257;
    *(uint8_t*)0x7fff001fed91 = t258;
    *(uint64_t*)0x7fff001fed90 = v4877;

    // 0x180674984: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4917;

    // 0x18067498b: cmp r9, r12
    *(bytes<0>*)<sym> = 0xd0;

    // 0x1806749e8: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5025;

    // 0x1806749ff: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xa2;
    *(uint8_t*)0x7fff001fede6 = 0x54;
    *(uint8_t*)0x7fff001fede5 = 0xd5;
    *(uint8_t*)0x7fff001fede4 = 0x75;
    *(uint8_t*)0x7fff001fede3 = 0xf5;
    *(uint8_t*)0x7fff001fede2 = 0x5;
    *(uint8_t*)0x7fff001fede1 = 0x5c;
    *(uint64_t*)0x7fff001fede0 = v5050;

    // 0x180674a7b: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xbc;
    *(uint8_t*)0x7fff001fecd6 = 0xd2;
    *(uint8_t*)0x7fff001fecd5 = 0xb;
    *(uint8_t*)0x7fff001fecd4 = 0x6e;
    *(uint8_t*)0x7fff001fecd3 = 0xaf;
    *(uint8_t*)0x7fff001fecd2 = 0x21;
    *(uint8_t*)0x7fff001fecd1 = 0x2;
    *(uint64_t*)0x7fff001fecd0 = v5198;

    // 0x180674a89: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5225;

    // 0x180674ac4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5251;

    // 0x180674ade: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180674aec: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180674b17: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180674b20: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180674b36: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180674b66: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5563;

    // 0x180674be8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5705;

    // 0x180674d23: mov word ptr [r9 + rax], cx
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint16_t*)0x7fff001ff030 = 0x0;

    // 0x180674d3e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3c0a13441d9b8c2c;

    // 0x180674d73: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6133;

    // 0x180674dc6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6240;

    // 0x180674e0c: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xbb;
    *(uint8_t*)0x7fff001fecee = 0xa3;
    *(uint8_t*)0x7fff001feced = 0x2d;
    *(uint8_t*)0x7fff001fecec = 0xe9;
    *(uint8_t*)0x7fff001feceb = 0xa3;
    *(uint8_t*)0x7fff001fecea = 0xef;
    *(uint8_t*)0x7fff001fece9 = 0x46;
    *(uint64_t*)0x7fff001fece8 = v6315;

    // 0x180674e4f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xba;
    *(uint8_t*)0x7fff001fecf6 = 0xe0;
    *(uint8_t*)0x7fff001fecf5 = 0x6c;
    *(uint8_t*)0x7fff001fecf4 = 0x4e;
    *(uint8_t*)0x7fff001fecf3 = 0x93;
    *(uint8_t*)0x7fff001fecf2 = 0x75;
    *(uint8_t*)0x7fff001fecf1 = 0x67;
    *(uint64_t*)0x7fff001fecf0 = v6395;

    // 0x180674e8d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6478;

    // 0x180674e97: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6498;

    // 0x180674eb0: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v6213;

    // 0x180674ebb: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x71;
    *(uint8_t*)0x7fff001fecfe = 0x8f;
    *(uint8_t*)0x7fff001fecfd = 0x32;
    *(uint8_t*)0x7fff001fecfc = 0x9e;
    *(uint8_t*)0x7fff001fecfb = 0xcc;
    *(uint8_t*)0x7fff001fecfa = 0xe1;
    *(uint8_t*)0x7fff001fecf9 = 0x35;
    *(uint64_t*)0x7fff001fecf8 = v6555;

    // 0x180674f7e: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x16;
    *(uint8_t*)0x7fff001fed0e = 0x49;
    *(uint8_t*)0x7fff001fed0d = 0x15;
    *(uint8_t*)0x7fff001fed0c = 0x74;
    *(uint8_t*)0x7fff001fed0b = 0x1d;
    *(uint8_t*)0x7fff001fed0a = 0x4c;
    *(uint8_t*)0x7fff001fed09 = 0xca;
    *(uint64_t*)0x7fff001fed08 = v6775;

    // 0x180674f93: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6796;

    // 0x180674ff9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x68c811127714179c;

    // 0x18067502e: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6983;

    // 0x18067503c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x52;
    *(uint8_t*)0x7fff001fedad = 0xc3;
    *(uint8_t*)0x7fff001fedac = 0x67;
    *(uint8_t*)0x7fff001fedab = 0x54;
    *(uint8_t*)0x7fff001fedaa = 0x5d;
    *(uint8_t*)0x7fff001feda9 = 0x4f;
    *(uint64_t*)0x7fff001feda8 = v7012;

    // 0x180675049: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x87;
    *(uint8_t*)0x7fff001fed1e = 0xd8;
    *(uint8_t*)0x7fff001fed1d = 0x48;
    *(uint8_t*)0x7fff001fed1c = 0x12;
    *(uint8_t*)0x7fff001fed1b = 0xea;
    *(uint8_t*)0x7fff001fed1a = 0x2d;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v6814;

    // 0x180675097: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7117;

    // 0x1806750ee: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7221;

    // 0x180675105: cmp rdx, rcx
    *(bytes<0>*)<sym> = t259;

    // 0x18067510f: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7262;

    // 0x18067514f: cmp r15, rcx
    *(bytes<0>*)<sym> = t260;

    // 0x18067516f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7353;

    // 0x18067517e: movups xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x1806751ca: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7439;

    // 0x1806751d5: mov edx, r10d
    *(bytes<0>*)<sym> = t261;

    // 0x1806751ee: cmp r15, rcx
    *(bytes<0>*)<sym> = t262;

    // 0x180675224: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t263;
    *(uint8_t*)0x7fff001fed96 = t264;
    *(uint8_t*)0x7fff001fed95 = t265;
    *(uint8_t*)0x7fff001fed94 = t266;
    *(uint8_t*)0x7fff001fed93 = t267;
    *(uint8_t*)0x7fff001fed92 = t268;
    *(uint8_t*)0x7fff001fed91 = t269;
    *(uint64_t*)0x7fff001fed90 = v7557;

    // 0x180675278: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7663;

    // 0x180675282: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x97;
    *(uint8_t*)0x7fff001fee16 = 0xe5;
    *(uint8_t*)0x7fff001fee15 = 0xec;
    *(uint8_t*)0x7fff001fee14 = 0x2e;
    *(uint8_t*)0x7fff001fee13 = 0xe0;
    *(uint8_t*)0x7fff001fee12 = 0x72;
    *(uint8_t*)0x7fff001fee11 = 0x59;
    *(uint64_t*)0x7fff001fee10 = v7685;

    // 0x18067528d: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7706;

    // 0x1806752c4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t270;
    *(uint8_t*)0x7fff001fed66 = t271;
    *(uint8_t*)0x7fff001fed65 = t272;
    *(uint8_t*)0x7fff001fed64 = t273;
    *(uint8_t*)0x7fff001fed63 = t274;
    *(uint8_t*)0x7fff001fed62 = t275;
    *(uint8_t*)0x7fff001fed61 = t276;
    *(uint64_t*)0x7fff001fed60 = v7783;

    // 0x180675315: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7877;

    // 0x1806753a7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
    *(uint64_t*)0x7fff001fee20 = v8052;

    // 0x1806753dd: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t284;
    *(uint8_t*)0x7fff001fed76 = t285;
    *(uint8_t*)0x7fff001fed75 = t286;
    *(uint8_t*)0x7fff001fed74 = t287;
    *(uint8_t*)0x7fff001fed73 = t288;
    *(uint8_t*)0x7fff001fed72 = t289;
    *(uint8_t*)0x7fff001fed71 = t290;
    *(uint64_t*)0x7fff001fed70 = v8119;

    // 0x1806753e7: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t291;
    *(uint8_t*)0x7fff001fedc6 = t292;
    *(uint8_t*)0x7fff001fedc5 = t293;
    *(uint8_t*)0x7fff001fedc4 = t294;
    *(uint8_t*)0x7fff001fedc3 = t295;
    *(uint8_t*)0x7fff001fedc2 = t296;
    *(uint8_t*)0x7fff001fedc1 = t297;
    *(uint64_t*)0x7fff001fedc0 = v8138;

    // 0x180675402: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t298;
    *(uint8_t*)0x7fff001fed6e = t299;
    *(uint8_t*)0x7fff001fed6d = t300;
    *(uint8_t*)0x7fff001fed6c = t301;
    *(uint8_t*)0x7fff001fed6b = t302;
    *(uint8_t*)0x7fff001fed6a = t303;
    *(uint8_t*)0x7fff001fed69 = t304;
    *(uint64_t*)0x7fff001fed68 = v8175;

    // 0x18067546c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v8339;

    // 0x180675485: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t305;
    *(uint8_t*)0x7fff001fedce = t306;
    *(uint8_t*)0x7fff001fedcd = t307;
    *(uint8_t*)0x7fff001fedcc = t308;
    *(uint8_t*)0x7fff001fedcb = t309;
    *(uint8_t*)0x7fff001fedca = t310;
    *(uint8_t*)0x7fff001fedc9 = t311;
    *(uint64_t*)0x7fff001fedc8 = v8374;

    // 0x18067549d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t312;
    *(uint8_t*)0x7fff001fee06 = t313;
    *(uint8_t*)0x7fff001fee05 = t314;
    *(uint8_t*)0x7fff001fee04 = t315;
    *(uint8_t*)0x7fff001fee03 = t316;
    *(uint8_t*)0x7fff001fee02 = t317;
    *(uint8_t*)0x7fff001fee01 = t318;
    *(uint64_t*)0x7fff001fee00 = v8409;

    // 0x180675654: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb5;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0x2b;
    *(uint8_t*)0x7fff001fee44 = 0x5f;
    *(uint8_t*)0x7fff001fee43 = 0x7;
    *(uint8_t*)0x7fff001fee42 = 0x14;
    *(uint8_t*)0x7fff001fee41 = 0xb9;
    *(uint64_t*)0x7fff001fee40 = v8881;

    // 0x18067565f: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
    *(uint64_t*)0x7fff001fee48 = v8896;

    // 0x18067566b: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t326;
    *(uint8_t*)0x7fff001fee7e = t327;
    *(uint8_t*)0x7fff001fee7d = t328;
    *(uint8_t*)0x7fff001fee7c = t329;
    *(uint8_t*)0x7fff001fee7b = t330;
    *(uint8_t*)0x7fff001fee7a = t331;
    *(uint8_t*)0x7fff001fee79 = t332;
    *(uint64_t*)0x7fff001fee78 = v8909;

    // 0x180675677: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8922;

    // 0x18067567c: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v8026;

    // 0x180675688: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t333;
    *(uint8_t*)0x7fff001feefe = t334;
    *(uint8_t*)0x7fff001feefd = t335;
    *(uint8_t*)0x7fff001feefc = t336;
    *(uint8_t*)0x7fff001feefb = t337;
    *(uint8_t*)0x7fff001feefa = t338;
    *(uint8_t*)0x7fff001feef9 = t339;
    *(uint64_t*)0x7fff001feef8 = v8946;

    // 0x180675694: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t340;
    *(uint8_t*)0x7fff001fef0e = t341;
    *(uint8_t*)0x7fff001fef0d = t342;
    *(uint8_t*)0x7fff001fef0c = t343;
    *(uint8_t*)0x7fff001fef0b = t344;
    *(uint8_t*)0x7fff001fef0a = t345;
    *(uint8_t*)0x7fff001fef09 = t346;
    *(uint64_t*)0x7fff001fef08 = v8959;

    // 0x1806756a3: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t347;
    *(uint8_t*)0x7fff001fef36 = t348;
    *(uint8_t*)0x7fff001fef35 = t349;
    *(uint8_t*)0x7fff001fef34 = t350;
    *(uint8_t*)0x7fff001fef33 = t351;
    *(uint8_t*)0x7fff001fef32 = t352;
    *(uint8_t*)0x7fff001fef31 = t353;
    *(uint64_t*)0x7fff001fef30 = v8972;

    // 0x1806756af: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8985;

    // 0x1806756bb: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
    *(uint64_t*)0x7fff001fef60 = v8998;

    // 0x1806756c7: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t361;
    *(uint8_t*)0x7fff001fef7e = t362;
    *(uint8_t*)0x7fff001fef7d = t363;
    *(uint8_t*)0x7fff001fef7c = t364;
    *(uint8_t*)0x7fff001fef7b = t365;
    *(uint8_t*)0x7fff001fef7a = t366;
    *(uint8_t*)0x7fff001fef79 = t367;
    *(uint64_t*)0x7fff001fef78 = v9011;

    // 0x1806756cf: mov qword ptr [r12 + 0x158], r14
    *(uint64_t*)0x7fff001fef98 = v8513;

    // 0x1806756d7: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8505;

    // 0x180675706: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v9109;

    // 0x180675726: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t368;
    *(uint8_t*)0x7fff001fefbe = t369;
    *(uint8_t*)0x7fff001fefbd = t370;
    *(uint8_t*)0x7fff001fefbc = t371;
    *(uint8_t*)0x7fff001fefbb = t372;
    *(uint8_t*)0x7fff001fefba = t373;
    *(uint8_t*)0x7fff001fefb9 = t374;
    *(uint64_t*)0x7fff001fefb8 = v9144;

    // 0x18067576a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9211;

    // 0x18067578d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9241;

    // 0x1806757c8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9294;

    // 0x1803bc237: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x1803bc23c;

    // 0x1803bc244: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x1803bc249;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t375;
    *(uint8_t*)0x7fff001feff6 = t376;
    *(uint8_t*)0x7fff001feff5 = t377;
    *(uint8_t*)0x7fff001feff4 = t378;
    *(uint8_t*)0x7fff001feff3 = t379;
    *(uint8_t*)0x7fff001feff2 = t380;
    *(uint8_t*)0x7fff001feff1 = t381;
    *(uint64_t*)0x7fff001feff0 = v9543;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t382;
    *(uint8_t*)0x7fff001fefee = t383;
    *(uint8_t*)0x7fff001fefed = t384;
    *(uint8_t*)0x7fff001fefec = t385;
    *(uint8_t*)0x7fff001fefeb = t386;
    *(uint8_t*)0x7fff001fefea = t387;
    *(uint8_t*)0x7fff001fefe9 = t388;
    *(uint64_t*)0x7fff001fefe8 = v9547;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t389;
    *(uint8_t*)0x7fff001fefe6 = t390;
    *(uint8_t*)0x7fff001fefe5 = t391;
    *(uint8_t*)0x7fff001fefe4 = t392;
    *(uint8_t*)0x7fff001fefe3 = t393;
    *(uint8_t*)0x7fff001fefe2 = t394;
    *(uint8_t*)0x7fff001fefe1 = t395;
    *(uint64_t*)0x7fff001fefe0 = v9567;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9557;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t396;
    *(uint8_t*)0x7fff001fefd6 = t397;
    *(uint8_t*)0x7fff001fefd5 = t398;
    *(uint8_t*)0x7fff001fefd4 = t399;
    *(uint8_t*)0x7fff001fefd3 = t400;
    *(uint8_t*)0x7fff001fefd2 = t401;
    *(uint8_t*)0x7fff001fefd1 = t402;
    *(uint64_t*)0x7fff001fefd0 = v9563;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t403;
    *(uint8_t*)0x7fff001fefce = t404;
    *(uint8_t*)0x7fff001fefcd = t405;
    *(uint8_t*)0x7fff001fefcc = t406;
    *(uint8_t*)0x7fff001fefcb = t407;
    *(uint8_t*)0x7fff001fefca = t408;
    *(uint8_t*)0x7fff001fefc9 = t409;
    *(uint64_t*)0x7fff001fefc8 = v9521;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t410;
    *(uint8_t*)0x7fff001fefc6 = t411;
    *(uint8_t*)0x7fff001fefc5 = t412;
    *(uint8_t*)0x7fff001fefc4 = t413;
    *(uint8_t*)0x7fff001fefc3 = t414;
    *(uint8_t*)0x7fff001fefc2 = t415;
    *(uint8_t*)0x7fff001fefc1 = t416;
    *(uint64_t*)0x7fff001fefc0 = v9577;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v9555;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v9709;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v9709;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t424;
    *(uint8_t*)0x7fff001fefb6 = t425;
    *(uint8_t*)0x7fff001fefb5 = t426;
    *(uint8_t*)0x7fff001fefb4 = t427;
    *(uint8_t*)0x7fff001fefb3 = t428;
    *(uint8_t*)0x7fff001fefb2 = t429;
    *(uint8_t*)0x7fff001fefb1 = t430;
    *(uint64_t*)0x7fff001fefb0 = v9703;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9808;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v9705;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t431;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9827;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t433;
    *(uint8_t*)0x7fff001fefa6 = t434;
    *(uint8_t*)0x7fff001fefa5 = t435;
    *(uint8_t*)0x7fff001fefa4 = t436;
    *(uint8_t*)0x7fff001fefa3 = t437;
    *(uint8_t*)0x7fff001fefa2 = t438;
    *(uint8_t*)0x7fff001fefa1 = t439;
    *(uint64_t*)0x7fff001fefa0 = v9549;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;
```
