# Devirtualized pseudocode — chain driver_1403f5aad

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f5aad` |
| seed | `0xe668f7564e867aa` |
| insns_emulated | `4000` |
| expected_insns | `1456` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2592c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1391 |
| raw mem_writes | 6399 |
| stmts after lifting | 2980 |
| constant-only writes before fold | 1709 |
| constant-only writes after fold  | 1709 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 979 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2592e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v3229)
    t3 = concat(extract<63:8>(v3230), 0x1)
    t4 = zext<?>(v3828)
    t5 = (v3818 * v3829)
    t6 = (v3853 + v3836)
    t7 = (v3861 - v3871)
    t8 = (v3883 + v3875)
    t9 = (v3903 + v3913)
   t10 = (v3977 * v3840)
   t11 = (v3989 + v3985)
   t12 = (v3997 - v4005)
   t13 = (v4017 + v4009)
   t14 = (v4035 + v4043)
   t15 = (v4478 * v4514)
   t16 = (v4506 + v4516)
   t17 = (v4549 * v4514)
   t18 = (v4567 + v4575)
   t19 = (v5119 * v3829)
   t20 = (v5131 + v5127)
   t21 = (v5139 - v5149)
   t22 = (v5161 + v5153)
   t23 = (v5179 + v5189)
   t24 = concat(0x0, (0x1 & v3850))
   t25 = zext<?>(v6352)
   t26 = (v6226 * v6353)
   t27 = (v6705 - v6366)
   t28 = (v6721 + v6713)
   t29 = (v6755 + v6366)
   t30 = (v6771 + v6763)
   t31 = (v6865 * v6847)
   t32 = -(v6889)
   t33 = zext<?>(v6905)
   t34 = zext<?>(v6908)
   t35 = zext<?>(v6918)
   t36 = zext<?>(v6921)
   t37 = zext<?>(v6929)
   t38 = zext<?>(v6938)
   t39 = zext<?>(v6947)
   t40 = zext<?>(v6955)
   t41 = zext<?>(v6964)
   t42 = zext<?>(v6967)
   t43 = zext<?>(v6976)
   t44 = (v6984 >> 0x18)
   t45 = zext<?>(v6993)
   t46 = zext<?>(v6996)
   t47 = (v7004 >> 0x17)
   t48 = zext<?>(v7013)
   t49 = concat(0x0, (((~(v7030) & ~(v7034)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v7046)
   t51 = zext<?>(v7057)
   t52 = zext<?>(v7066)
   t53 = (v7067 << 0x18)
   t54 = (v6977 | v7077)
   t55 = zext<?>(v7091)
   t56 = zext<?>(v7099)
   t57 = (v7109 >> 0x30)
   t58 = (v7107 >> 0x2f)
   t59 = zext<?>(v7125)
   t60 = concat(0x0, (((~(v7142) & ~(v7146)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v7150)
   t62 = zext<?>(v7158)
   t63 = concat(0x0, ((v7179 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v7183)
   t65 = zext<?>(v7191)
   t66 = zext<?>(v7199)
   t67 = concat(extract<63:16>(v7111), (extract<15:0>(v7111) + zext<?>(v7210)))
   t68 = zext<?>(v7224)
   t69 = (v7233 & v7084)
   t70 = zext<?>(v7242)
   t71 = (v7243 << 0x30)
   t72 = (v7235 | v7251)
   t73 = (v6893 + v7258)
   t74 = (v6879 - v6889)
   t75 = (v7284 - v7280)
   t76 = (v7300 - v6889)
   t77 = (v7344 * v2805)
   t78 = (v7346 + v6893)
   t79 = (v7350 - v7384)
   t80 = (v7388 - v7280)
   t81 = (v7308 - v7384)
   t82 = (v7404 - v7280)
   t83 = (v7358 - v7384)
   t84 = (v7420 - v7280)
   t85 = (v7374 + v7280)
   t86 = (v7436 + v7384)
   t87 = (v7412 - v7454)
   t88 = (v7428 - v7454)
   t89 = (v7444 + v7454)
   t90 = (v7458 * v7482)
   t91 = (v7466 - v7484)
   t92 = (v7474 + v7484)
   t93 = (v7577 * v7579)
   t94 = (v7585 * v7579)
   t95 = (v7579 + v7548)
   t96 = (v7581 + v7548)
   t97 = (v7548 + v7656)
   t98 = (v7660 - v7650)
   t99 = (v7587 + v7548)
  t100 = (v7684 - v7650)
  t101 = (v7700 - v7650)
  t102 = (v7716 + v7650)
  t103 = (v7692 - v7736)
  t104 = (v7708 - v7736)
  t105 = (v7732 + v7736)
  t106 = (v7740 * v7482)
  t107 = (v7748 - v7764)
  t108 = (v7756 + v7764)
  t109 = concat(extract<63:8>(v7809), (extract<7:0>(v3828) ^ 0x1))
  t110 = zext<?>(v7826)
  t111 = (v7838 * v7829)
  t112 = (v7844 + v7840)
  t113 = (v7846 * v3012)
  t114 = (v7869 * v7656)
  t115 = (v7875 * v7656)
  t116 = (v7883 - v7934)
  t117 = (v7958 - v7917)
  t118 = (v7942 + v7976)
  t119 = (v7966 - v7976)
  t120 = (v7950 - v7976)
  t121 = (v7988 * v7768)
  t122 = (v7980 + v8006)
  t123 = (v7996 - v8006)
  t124 = (v8040 * v8042)
  t125 = (v8048 * v8042)
  t126 = (v8054 * v8042)
  t127 = (v7548 + v8042)
  t128 = (v8044 + v7548)
  t129 = (v8050 + v7548)
  t130 = (v8056 + v7548)
  t131 = (v8102 - v8134)
  t132 = (v8110 - v8134)
  t133 = (v8118 - v8134)
  t134 = (v8126 + v8134)
  t135 = (v8146 - v8170)
  t136 = (v8154 - v8170)
  t137 = (v8162 + v8170)
  t138 = (v8174 * v8004)
  t139 = (v8182 - v8198)
  t140 = (v8190 + v8198)
  t141 = (v8306 - v8299)
  t142 = (v8308 + v8316)
  t143 = (v8299 + v8353)
  t144 = -(v8604)
  t145 = (v8596 + v8612)
  t146 = (v8318 - v8353)
  t147 = (v8628 - v8638)
  t148 = (v8638 + v8604)
  t149 = (v8658 + v8650)
  t150 = (v8642 * v8674)
  t151 = (v8660 + v8681)
  t152 = (v8904 * v8672)
  t153 = (v8912 + v8928)
  t154 = (v8920 - v8928)
  t155 = concat(extract<63:8>(v8672), 0x0)
  t156 = (v8674 | v9074)
  t157 = (v9090 * v9083)
  t158 = (v9096 + v9092)
  t159 = (v9098 * v3090)
  t160 = (v9149 - v9141)
  t161 = (v9137 + v9159)
  t162 = (v9127 - v9163)
  t163 = -(v9141)
  t164 = (v9141 + v9159)
  t165 = (v9187 - v9159)
  t166 = (v9195 - v9159)
  t167 = (v9211 - v9229)
  t168 = (v9219 - v9229)
  t169 = (v9229 + v9241)
  t170 = (v9245 - v9241)
  t171 = (v9203 + v9253)
  t172 = (v9277 - v9253)
  t173 = (v9261 * v9287)
  t174 = (v9269 + v9289)
  t175 = (v9279 - v9289)
  t176 = (v9029 | v9287)
  t177 = concat(extract<63:8>(v9287), 0x0)
  t178 = (v9574 * v9567)
  t179 = (v9582 * v9580)
  t180 = extract<127:64>((zext<?>(v9582) * 0x3b5587bab1f2258a))
  t181 = (v9585 + v9576)
  t182 = (v9584 + v9597)
  t183 = ((v9607 + v9589) + zext<?>(v9601))
  t184 = (v9683 * v9685)
  t185 = (v9691 * v9685)
  t186 = (v9685 - v9697)
  t187 = (v9687 - v9715)
  t188 = (v9715 + v9727)
  t189 = (v9747 - v9739)
  t190 = -(v9739)
  t191 = (v9699 - v9739)
  t192 = (v9693 - v9739)
  t193 = (v9763 - v9697)
  t194 = (v9779 - v9697)
  t195 = (v9731 + v9757)
  t196 = (v9787 - v9757)
  t197 = (v9771 - v9757)
  t198 = (v9795 - v9757)
  t199 = (v9803 + v9835)
  t200 = (v9819 - v9835)
  t201 = (v9827 - v9835)
  t202 = (v9847 * v9474)
  t203 = (v9839 + v9863)
  t204 = (v9855 - v9863)
  t205 = (v9906 * v9567)
  t206 = (v9914 * v9912)
  t207 = extract<127:64>((zext<?>(v9914) * 0x97c5e247c3bce322))
  t208 = (v9917 + v9908)
  t209 = (v9921 + v9931)
  t210 = ((v9941 + v9923) + zext<?>(v9935))
  t211 = (v10076 * v9474)
  t212 = (v10084 + v10088)
  t213 = (v10090 + v10066)
  t214 = (v10100 - v10092)
  t215 = (v10110 + v10084)
  t216 = (v10126 + v10118)
  t217 = (v10282 * v9474)
  t218 = (v10272 - v10290)
  t219 = (v10302 + v10294)
  t220 = (v10348 + v10290)
  t221 = (v10372 + v10364)
  t222 = (v10374 + v6805)
  t223 = (v10556 * v10554)
  t224 = (v10562 >> 0x20)
  t225 = (v10571 >> 0x3c)
  t226 = (v10564 >> (zext<64>(extract<7:0>(v10573)) & 0x3f))
  t227 = (v10580 ^ v10558)
  t228 = (v10589 * v10554)
  t229 = (v10596 ^ v10550)
  t230 = (v10552 << 0x30)
  t231 = (v10607 | v10446)
  t232 = (v10621 * v10600)
  t233 = -(v10623)
  t234 = (v10639 * v10600)
  t235 = (v10645 ^ v10550)
  t236 = (v10647 ^ v10641)
  t237 = (v10661 * v10600)
  t238 = (v10667 - v10663)
  t239 = extract<63:56>(v2048)
  t240 = extract<55:48>(v2048)
  t241 = extract<47:40>(v2048)
  t242 = extract<39:32>(v2048)
  t243 = extract<31:24>(v2048)
  t244 = extract<23:16>(v2048)
  t245 = extract<15:8>(v2048)
  t246 = extract<63:56>(v2050)
  t247 = extract<55:48>(v2050)
  t248 = extract<47:40>(v2050)
  t249 = extract<39:32>(v2050)
  t250 = extract<31:24>(v2050)
  t251 = extract<23:16>(v2050)
  t252 = extract<15:8>(v2050)
  t253 = extract<63:56>(v2054)
  t254 = extract<55:48>(v2054)
  t255 = extract<47:40>(v2054)
  t256 = extract<39:32>(v2054)
  t257 = extract<31:24>(v2054)
  t258 = extract<23:16>(v2054)
  t259 = extract<15:8>(v2054)
  t260 = extract<63:56>(v2058)
  t261 = extract<55:48>(v2058)
  t262 = extract<47:40>(v2058)
  t263 = extract<39:32>(v2058)
  t264 = extract<31:24>(v2058)
  t265 = extract<23:16>(v2058)
  t266 = extract<15:8>(v2058)
  t267 = extract<63:56>(v2056)
  t268 = extract<55:48>(v2056)
  t269 = extract<47:40>(v2056)
  t270 = extract<39:32>(v2056)
  t271 = extract<31:24>(v2056)
  t272 = extract<23:16>(v2056)
  t273 = extract<15:8>(v2056)
  t274 = extract<63:56>(v2051)
  t275 = extract<55:48>(v2051)
  t276 = extract<47:40>(v2051)
  t277 = extract<39:32>(v2051)
  t278 = extract<31:24>(v2051)
  t279 = extract<23:16>(v2051)
  t280 = extract<15:8>(v2051)
  t281 = extract<63:56>(v2053)
  t282 = extract<55:48>(v2053)
  t283 = extract<47:40>(v2053)
  t284 = extract<39:32>(v2053)
  t285 = extract<31:24>(v2053)
  t286 = extract<23:16>(v2053)
  t287 = extract<15:8>(v2053)
  t288 = extract<63:56>(v2055)
  t289 = extract<55:48>(v2055)
  t290 = extract<47:40>(v2055)
  t291 = extract<39:32>(v2055)
  t292 = extract<31:24>(v2055)
  t293 = extract<23:16>(v2055)
  t294 = extract<15:8>(v2055)
  t295 = extract<63:56>(v2057)
  t296 = extract<55:48>(v2057)
  t297 = extract<47:40>(v2057)
  t298 = extract<39:32>(v2057)
  t299 = extract<31:24>(v2057)
  t300 = extract<23:16>(v2057)
  t301 = extract<15:8>(v2057)
  t302 = extract<63:56>(v2403)
  t303 = extract<55:48>(v2403)
  t304 = extract<47:40>(v2403)
  t305 = extract<39:32>(v2403)
  t306 = extract<31:24>(v2403)
  t307 = extract<23:16>(v2403)
  t308 = extract<15:8>(v2403)
  t309 = extract<63:56>(v2059)
  t310 = extract<55:48>(v2059)
  t311 = extract<47:40>(v2059)
  t312 = extract<39:32>(v2059)
  t313 = extract<31:24>(v2059)
  t314 = extract<23:16>(v2059)
  t315 = extract<15:8>(v2059)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v2805)
  t324 = extract<55:48>(v2805)
  t325 = extract<47:40>(v2805)
  t326 = extract<39:32>(v2805)
  t327 = extract<31:24>(v2805)
  t328 = extract<23:16>(v2805)
  t329 = extract<15:8>(v2805)
  t330 = extract<63:56>(v2999)
  t331 = extract<55:48>(v2999)
  t332 = extract<47:40>(v2999)
  t333 = extract<39:32>(v2999)
  t334 = extract<31:24>(v2999)
  t335 = extract<23:16>(v2999)
  t336 = extract<15:8>(v2999)
  t337 = extract<63:56>(v3025)
  t338 = extract<55:48>(v3025)
  t339 = extract<47:40>(v3025)
  t340 = extract<39:32>(v3025)
  t341 = extract<31:24>(v3025)
  t342 = extract<23:16>(v3025)
  t343 = extract<15:8>(v3025)
  t344 = extract<63:56>(v3038)
  t345 = extract<55:48>(v3038)
  t346 = extract<47:40>(v3038)
  t347 = extract<39:32>(v3038)
  t348 = extract<31:24>(v3038)
  t349 = extract<23:16>(v3038)
  t350 = extract<15:8>(v3038)
  t351 = extract<63:56>(v3064)
  t352 = extract<55:48>(v3064)
  t353 = extract<47:40>(v3064)
  t354 = extract<39:32>(v3064)
  t355 = extract<31:24>(v3064)
  t356 = extract<23:16>(v3064)
  t357 = extract<15:8>(v3064)
  t358 = extract<63:56>(v3090)
  t359 = extract<55:48>(v3090)
  t360 = extract<47:40>(v3090)
  t361 = extract<39:32>(v3090)
  t362 = extract<31:24>(v3090)
  t363 = extract<23:16>(v3090)
  t364 = extract<15:8>(v3090)
  t365 = extract<63:56>(v3103)
  t366 = extract<55:48>(v3103)
  t367 = extract<47:40>(v3103)
  t368 = extract<39:32>(v3103)
  t369 = extract<31:24>(v3103)
  t370 = extract<23:16>(v3103)
  t371 = extract<15:8>(v3103)
  t372 = extract<63:56>(v3155)
  t373 = extract<55:48>(v3155)
  t374 = extract<47:40>(v3155)
  t375 = extract<39:32>(v3155)
  t376 = extract<31:24>(v3155)
  t377 = extract<23:16>(v3155)
  t378 = extract<15:8>(v3155)
  t379 = extract<31:0>(v2841)
  t380 = (extract<31:0>(v3826) >> 0x1f)
  t381 = extract<63:56>(v3829)
  t382 = extract<55:48>(v3829)
  t383 = extract<47:40>(v3829)
  t384 = extract<39:32>(v3829)
  t385 = extract<31:24>(v3828)
  t386 = extract<23:16>(v3828)
  t387 = extract<15:8>(v3828)
  t388 = extract<63:56>(v4047)
  t389 = extract<55:48>(v4047)
  t390 = extract<47:40>(v4047)
  t391 = extract<39:32>(v4047)
  t392 = extract<31:24>(v4047)
  t393 = extract<23:16>(v4047)
  t394 = extract<15:8>(v4047)
  t395 = extract<63:56>(v4766)
  t396 = extract<55:48>(v4766)
  t397 = extract<47:40>(v4766)
  t398 = extract<39:32>(v4766)
  t399 = extract<31:24>(v4766)
  t400 = extract<23:16>(v4766)
  t401 = extract<15:8>(v4766)
  t402 = extract<63:56>(v4781)
  t403 = extract<55:48>(v4781)
  t404 = extract<47:40>(v4781)
  t405 = extract<39:32>(v4781)
  t406 = extract<31:24>(v4781)
  t407 = extract<23:16>(v4781)
  t408 = extract<15:8>(v4781)
  t409 = extract<63:56>(v5193)
  t410 = extract<55:48>(v5193)
  t411 = extract<47:40>(v5193)
  t412 = extract<39:32>(v5193)
  t413 = extract<31:24>(v5193)
  t414 = extract<23:16>(v5193)
  t415 = extract<15:8>(v5193)
  t416 = (0x1 & v3850)
  t417 = zext<?>(v6351)
  t418 = extract<63:56>(v6353)
  t419 = extract<55:48>(v6353)
  t420 = extract<47:40>(v6353)
  t421 = extract<39:32>(v6353)
  t422 = extract<31:24>(v6352)
  t423 = extract<23:16>(v6352)
  t424 = extract<15:8>(v6352)
  t425 = extract<63:56>(v6805)
  t426 = extract<55:48>(v6805)
  t427 = extract<47:40>(v6805)
  t428 = extract<39:32>(v6805)
  t429 = extract<31:24>(v6805)
  t430 = extract<23:16>(v6805)
  t431 = extract<15:8>(v6805)
  t432 = extract<31:0>(v6903)
  t433 = (v6905 & 0xffffff)
  t434 = (v6918 & 0x2cc8bd)
  t435 = (v6921 + v6921)
  t436 = (0x2cc8bd + extract<31:0>(v6903))
  t437 = (v6938 & 0xffffff)
  t438 = -(v6929)
  t439 = extract<31:0>((v6903 + v6956))
  t440 = (v6964 + 0x2cc8bd)
  t441 = (v6967 & 0xffffff)
  t442 = extract<31:0>(v6986)
  t443 = (v6993 & 0xffffff)
  t444 = (extract<31:0>(v7006) & 0xfff23582)
  t445 = (v6976 - v6947)
  t446 = (v6947 - v6908)
  t447 = ((extract<31:0>(v6986) + 0xfff91ac1) + zext<?>(v7040))
  t448 = (v7046 - v7013)
  t449 = (v7057 - extract<31:0>(v7036))
  t450 = (v7066 & 0xffffff)
  t451 = (v7046 & 0xffffff)
  t452 = (extract<31:0>(v7118) & 0x47b3)
  t453 = (v7091 - v7099)
  t454 = (v7013 | extract<31:0>(v7036))
  t455 = -(v7150)
  t456 = (v7158 & 0xffffff)
  t457 = (extract<31:0>(v7181) & extract<31:0>(v7036))
  t458 = (v7183 | extract<31:0>(v7148))
  t459 = (v7191 + v7125)
  t460 = (v7099 - v6996)
  t461 = (extract<31:0>(v7216) - v7199)
  t462 = (v7224 + 0xffffa3d9)
  t463 = extract<63:56>(v7258)
  t464 = extract<55:48>(v7258)
  t465 = extract<47:40>(v7258)
  t466 = extract<39:32>(v7258)
  t467 = extract<31:24>(v7258)
  t468 = extract<23:16>(v7258)
  t469 = extract<15:8>(v7258)
  t470 = extract<63:56>(v7510)
  t471 = extract<55:48>(v7510)
  t472 = extract<47:40>(v7510)
  t473 = extract<39:32>(v7510)
  t474 = extract<31:24>(v7510)
  t475 = extract<23:16>(v7510)
  t476 = extract<15:8>(v7510)
  t477 = extract<63:56>(v7790)
  t478 = extract<55:48>(v7790)
  t479 = extract<47:40>(v7790)
  t480 = extract<39:32>(v7790)
  t481 = extract<31:24>(v7790)
  t482 = extract<23:16>(v7790)
  t483 = extract<15:8>(v7790)
  t484 = (extract<7:0>(v3828) ^ 0x1)
  t485 = zext<?>(v7825)
  t486 = extract<63:56>(v7854)
  t487 = extract<55:48>(v7854)
  t488 = extract<47:40>(v7854)
  t489 = extract<39:32>(v7854)
  t490 = extract<31:24>(v7854)
  t491 = extract<23:16>(v7854)
  t492 = extract<15:8>(v7854)
  t493 = extract<63:56>(v8488)
  t494 = extract<55:48>(v8488)
  t495 = extract<47:40>(v8488)
  t496 = extract<39:32>(v8488)
  t497 = extract<31:24>(v8488)
  t498 = extract<23:16>(v8488)
  t499 = extract<15:8>(v8488)
  t500 = extract<63:56>(v8501)
  t501 = extract<55:48>(v8501)
  t502 = extract<47:40>(v8501)
  t503 = extract<39:32>(v8501)
  t504 = extract<31:24>(v8501)
  t505 = extract<23:16>(v8501)
  t506 = extract<15:8>(v8501)
  t507 = extract<63:56>(v8514)
  t508 = extract<55:48>(v8514)
  t509 = extract<47:40>(v8514)
  t510 = extract<39:32>(v8514)
  t511 = extract<31:24>(v8514)
  t512 = extract<23:16>(v8514)
  t513 = extract<15:8>(v8514)
  t514 = extract<63:56>(v8527)
  t515 = extract<55:48>(v8527)
  t516 = extract<47:40>(v8527)
  t517 = extract<39:32>(v8527)
  t518 = extract<31:24>(v8527)
  t519 = extract<23:16>(v8527)
  t520 = extract<15:8>(v8527)
  t521 = extract<63:56>(v8032)
  t522 = extract<55:48>(v8032)
  t523 = extract<47:40>(v8032)
  t524 = extract<39:32>(v8032)
  t525 = extract<31:24>(v8032)
  t526 = extract<23:16>(v8032)
  t527 = extract<15:8>(v8032)
  t528 = extract<63:56>(v8222)
  t529 = extract<55:48>(v8222)
  t530 = extract<47:40>(v8222)
  t531 = extract<39:32>(v8222)
  t532 = extract<31:24>(v8222)
  t533 = extract<23:16>(v8222)
  t534 = extract<15:8>(v8222)
  t535 = extract<63:56>(v8685)
  t536 = extract<55:48>(v8685)
  t537 = extract<47:40>(v8685)
  t538 = extract<39:32>(v8685)
  t539 = extract<31:24>(v8685)
  t540 = extract<23:16>(v8685)
  t541 = extract<15:8>(v8685)
  t542 = extract<63:56>(v8954)
  t543 = extract<55:48>(v8954)
  t544 = extract<47:40>(v8954)
  t545 = extract<39:32>(v8954)
  t546 = extract<31:24>(v8954)
  t547 = extract<23:16>(v8954)
  t548 = extract<15:8>(v8954)
  t549 = extract<63:56>(v9106)
  t550 = extract<55:48>(v9106)
  t551 = extract<47:40>(v9106)
  t552 = extract<39:32>(v9106)
  t553 = extract<31:24>(v9106)
  t554 = extract<23:16>(v9106)
  t555 = extract<15:8>(v9106)
  t556 = extract<63:56>(v9315)
  t557 = extract<55:48>(v9315)
  t558 = extract<47:40>(v9315)
  t559 = extract<39:32>(v9315)
  t560 = extract<31:24>(v9315)
  t561 = extract<23:16>(v9315)
  t562 = extract<15:8>(v9315)
  t563 = extract<63:56>(v9887)
  t564 = extract<55:48>(v9887)
  t565 = extract<47:40>(v9887)
  t566 = extract<39:32>(v9887)
  t567 = extract<31:24>(v9887)
  t568 = extract<23:16>(v9887)
  t569 = extract<15:8>(v9887)
  t570 = extract<63:56>(v10140)
  t571 = extract<55:48>(v10140)
  t572 = extract<47:40>(v10140)
  t573 = extract<39:32>(v10140)
  t574 = extract<31:24>(v10140)
  t575 = extract<23:16>(v10140)
  t576 = extract<15:8>(v10140)
  t577 = extract<63:56>(v10428)
  t578 = extract<55:48>(v10428)
  t579 = extract<47:40>(v10428)
  t580 = extract<39:32>(v10428)
  t581 = extract<31:24>(v10428)
  t582 = extract<23:16>(v10428)
  t583 = extract<15:8>(v10428)
  t584 = extract<63:56>(v10436)
  t585 = extract<55:48>(v10436)
  t586 = extract<47:40>(v10436)
  t587 = extract<39:32>(v10436)
  t588 = extract<31:24>(v10436)
  t589 = extract<23:16>(v10436)
  t590 = extract<15:8>(v10436)
  t591 = extract<63:56>(v10468)
  t592 = extract<55:48>(v10468)
  t593 = extract<47:40>(v10468)
  t594 = extract<39:32>(v10468)
  t595 = extract<31:24>(v10468)
  t596 = extract<23:16>(v10468)
  t597 = extract<15:8>(v10468)
  t598 = extract<63:56>(v10466)
  t599 = extract<55:48>(v10466)
  t600 = extract<47:40>(v10466)
  t601 = extract<39:32>(v10466)
  t602 = extract<31:24>(v10466)
  t603 = extract<23:16>(v10466)
  t604 = extract<15:8>(v10466)
  t605 = extract<7:0>(v10614)
  t606 = (0x2 * extract<7:0>(v10614))
  t607 = (0x3 * extract<7:0>(v10614))
  t608 = (0x4 * extract<7:0>(v10614))
  t609 = (0x5 * extract<7:0>(v10614))
  t610 = (0x6 * extract<7:0>(v10614))
  t611 = (0x7 * extract<7:0>(v10614))
  t612 = (0x8 * extract<7:0>(v10614))
  t613 = (0x9 * extract<7:0>(v10614))
  t614 = (0xa * extract<7:0>(v10614))
  t615 = (0xb * extract<7:0>(v10614))
  t616 = (0xc * extract<7:0>(v10614))
  t617 = (0xd * extract<7:0>(v10614))
  t618 = (0xe * extract<7:0>(v10614))
  t619 = (0xf * extract<7:0>(v10614))
  t620 = (0x10 * extract<7:0>(v10614))
  t621 = (0x11 * extract<7:0>(v10614))
  t622 = (0x12 * extract<7:0>(v10614))
  t623 = (0x13 * extract<7:0>(v10614))
  t624 = (0x14 * extract<7:0>(v10614))
  t625 = (0x15 * extract<7:0>(v10614))
  t626 = (0x16 * extract<7:0>(v10614))
  t627 = (0x17 * extract<7:0>(v10614))
  t628 = (0x18 * extract<7:0>(v10614))
  t629 = (0x19 * extract<7:0>(v10614))
  t630 = (0x1a * extract<7:0>(v10614))
  t631 = (0x1b * extract<7:0>(v10614))
  t632 = (0x1c * extract<7:0>(v10614))
  t633 = (0x1d * extract<7:0>(v10614))
  t634 = (0x1e * extract<7:0>(v10614))
  t635 = (0x1f * extract<7:0>(v10614))
  t636 = (0x20 * extract<7:0>(v10614))
  t637 = (0x21 * extract<7:0>(v10614))
  t638 = (0x22 * extract<7:0>(v10614))
  t639 = (0x23 * extract<7:0>(v10614))
  t640 = (0x24 * extract<7:0>(v10614))
  t641 = (0x25 * extract<7:0>(v10614))
  t642 = (0x26 * extract<7:0>(v10614))
  t643 = (0x27 * extract<7:0>(v10614))
  t644 = (0x28 * extract<7:0>(v10614))
  t645 = (0x29 * extract<7:0>(v10614))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411f9b2c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ae1d51: mov rbp, rsp
    rbp = v2770;

    // 0x142ae1d5b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142ae1d66: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142ae1d6f: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142ae1d77: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x142ae1d99: setb bl
    rbx = t1;

    // 0x142ae1db1: mov rsi, rdx
    rsi = v2864;

    // 0x142ae1dbf: mov rdx, rcx
    rdx = v2879;

    // 0x142ae1dc2: mov r10, rcx
    r10 = v2879;

    // 0x142ae1dc8: mov rcx, rdx
    rcx = v2885;

    // 0x142ae1dcb: mov r9, rdx
    r9 = v2885;

    // 0x142ae1de2: imul rdx, rsi
    rdx = v2918;

    // 0x142ae1e21: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142ae1e39: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142ae1e45: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142ae1e54: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142ae1e63: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142ae1e72: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142ae1e81: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142ae1e90: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142ae1ecc: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142ae1f0e: mov rax, r9
    rax = v2895;

    // 0x142ae1f21: mov eax, ebx
    rax = t2;

    // 0x142ae1f23: or al, sil
    rax = t3;

    // 0x142ae1f29: imul rdx, rax
    rdx = v3221;

    // 0x142ae1f4f: mov rsi, r8
    rsi = v2818;

    // 0x142ae1f52: mov rcx, r8
    rcx = v2818;

    // 0x142ae1fa1: mov r9, r15
    r9 = v3263;

    // 0x142ae1fa4: xor r9, r8
    r9 = v3363;

    // 0x142ae1fab: mov rcx, r9
    rcx = v3374;

    // 0x142ae1fb2: mov r13, r9
    r13 = v3374;

    // 0x142ae1fc6: mov r11, r15
    r11 = v3263;

    // 0x142ae1fc9: xor r11, r10
    r11 = v3403;

    // 0x142ae1fd0: mov rcx, r11
    rcx = v3414;

    // 0x142ae1fd7: mov rbx, r11
    rbx = v3414;

    // 0x142ae1fde: shr rbx, cl
    rbx = v3429;

    // 0x142ae1fef: imul rdx, qword ptr [rbp - 0x40]
    rdx = v3296;

    // 0x142ae203c: mov r10, r15
    r10 = v3263;

    // 0x142ae203f: xor r10, r8
    r10 = v3536;

    // 0x142ae2046: mov rcx, r10
    rcx = v3558;

    // 0x142ae204d: mov rbx, r10
    rbx = v3558;

    // 0x142ae2061: mov rdi, r13
    rdi = v3450;

    // 0x142ae2094: xor r15, r8
    r15 = v3650;

    // 0x142ae209b: mov rcx, r15
    rcx = v3659;

    // 0x142ae20a2: mov rbx, r15
    rbx = v3659;

    // 0x142ae20d8: mov r8, r11
    r8 = v3491;

    // 0x142ae20f2: imul r14, r10
    r14 = v3355;

    // 0x142ae2103: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2820;

    // 0x142ae210a: mov r8, r11
    r8 = v3491;

    // 0x142ae211d: mov rax, qword ptr [rbp - 0xc0]
    rax = v3103;

    // 0x142ae2124: shr eax, 0x1f
    rax = t4;

    // 0x142ae2127: imul r10, rax
    r10 = t5;

    // 0x142ae212b: mov r15, rax
    r15 = v3829;

    // 0x142ae2135: add rsi, r10
    rsi = t6;

    // 0x142ae2138: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2864;

    // 0x142ae213c: imul rcx, rdx
    rcx = v3787;

    // 0x142ae2140: sub rsi, rcx
    rsi = t7;

    // 0x142ae214d: add r8, rsi
    r8 = t8;

    // 0x142ae2150: mov r14, qword ptr [rbp - 0x28]
    r14 = v2818;

    // 0x142ae215a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2986;

    // 0x142ae215e: imul r8, rbx
    r8 = v3885;

    // 0x142ae2162: add r9, r8
    r9 = t9;

    // 0x142ae216f: mov rax, rdi
    rax = v3797;

    // 0x142ae2175: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2885;

    // 0x142ae2196: mov r8, r11
    r8 = v3491;

    // 0x142ae21a9: imul r10, r15
    r10 = t10;

    // 0x142ae21b0: add rdi, r10
    rdi = t11;

    // 0x142ae21b3: imul rcx, rdx
    rcx = v3948;

    // 0x142ae21b7: sub rdi, rcx
    rdi = t12;

    // 0x142ae21c4: add r8, rdi
    r8 = t13;

    // 0x142ae21cd: imul r8, rbx
    r8 = v4019;

    // 0x142ae21d1: add rsi, r8
    rsi = t14;

    // 0x142ae21de: mov rax, qword ptr [rbp - 0xe8]
    rax = v3196;

    // 0x142ae220b: mov rdi, rax
    rdi = v4068;

    // 0x142ae2217: mov r14, rax
    r14 = v4068;

    // 0x142ae2258: mov r8, rax
    r8 = v4068;

    // 0x142ae225b: mov r10, rax
    r10 = v4068;

    // 0x142ae229b: mov rax, qword ptr [rbp - 0x18]
    rax = v3465;

    // 0x142ae22e5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2820;

    // 0x142ae22ec: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3051;

    // 0x142ae22fd: mov rcx, rdi
    rcx = v4456;

    // 0x142ae2300: mov r9, rdi
    r9 = v4456;

    // 0x142ae2313: mov rcx, r8
    rcx = v4452;

    // 0x142ae2329: mov r8, qword ptr [rbp - 0x30]
    r8 = v3829;

    // 0x142ae232d: imul rdi, r8
    rdi = t15;

    // 0x142ae2331: add rdx, rdi
    rdx = t16;

    // 0x142ae2334: mov r13, rdx
    r13 = v4520;

    // 0x142ae2364: imul rdi, r8
    rdi = t17;

    // 0x142ae2368: add rcx, rdi
    rcx = t18;

    // 0x142ae236b: mov r14, rcx
    r14 = v4579;

    // 0x142ae237b: mov rax, r11
    rax = v3491;

    // 0x142ae238b: mov r9, r15
    r9 = v4400;

    // 0x142ae238e: xor r9, r8
    r9 = v4608;

    // 0x142ae2395: mov rcx, r9
    rcx = v4619;

    // 0x142ae239c: mov r12, r9
    r12 = v4619;

    // 0x142ae23c4: mov r9, r15
    r9 = v4400;

    // 0x142ae23c7: xor r9, rax
    r9 = v4669;

    // 0x142ae23ce: mov rcx, r9
    rcx = v4680;

    // 0x142ae23d5: mov r8, r9
    r8 = v4680;

    // 0x142ae23dc: shr r8, cl
    r8 = v4695;

    // 0x142ae23e6: mov r10, r15
    r10 = v4400;

    // 0x142ae23fa: mov rax, qword ptr [rbp - 0x40]
    rax = v2986;

    // 0x142ae23fe: imul r10, rax
    r10 = v4733;

    // 0x142ae2405: imul r13, rax
    r13 = v4528;

    // 0x142ae240d: imul r14, rax
    r14 = v4587;

    // 0x142ae2445: mov r14, r15
    r14 = v4400;

    // 0x142ae2448: mov r12, r15
    r12 = v4400;

    // 0x142ae244b: xor r14, rax
    r14 = v4835;

    // 0x142ae2452: mov rcx, r14
    rcx = v4848;

    // 0x142ae2459: mov r15, r14
    r15 = v4848;

    // 0x142ae247f: mov r13, rcx
    r13 = v4912;

    // 0x142ae2494: mov r14, r12
    r14 = v4839;

    // 0x142ae2497: xor r14, rax
    r14 = v4931;

    // 0x142ae249e: mov rcx, r14
    rcx = v4942;

    // 0x142ae24a5: mov r15, r14
    r15 = v4942;

    // 0x142ae24f2: or rax, rcx
    rax = v5036;

    // 0x142ae24f5: imul rax, rdx
    rax = v4650;

    // 0x142ae2529: imul rdx, qword ptr [rbp - 0x30]
    rdx = t19;

    // 0x142ae2531: add rax, rdx
    rax = t20;

    // 0x142ae2534: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2864;

    // 0x142ae2538: imul rcx, rdi
    rcx = v5092;

    // 0x142ae253c: sub rax, rcx
    rax = t21;

    // 0x142ae2549: add rdx, rax
    rdx = t22;

    // 0x142ae2553: mov r14, qword ptr [rbp - 0x40]
    r14 = v2986;

    // 0x142ae2557: imul rdx, r14
    rdx = v5163;

    // 0x142ae255b: add r9, rdx
    r9 = t23;

    // 0x142ae258f: imul rdx, rdi
    rdx = v5240;

    // 0x142ae25a0: mov r9, rsi
    r9 = v4443;

    // 0x142ae25cd: mov rsi, rdx
    rsi = v5307;

    // 0x142ae25da: mov r11, r12
    r11 = v4839;

    // 0x142ae25dd: xor r11, rdi
    r11 = v5317;

    // 0x142ae25e4: mov rcx, r11
    rcx = v5328;

    // 0x142ae25eb: mov rdx, r11
    rdx = v5328;

    // 0x142ae25f5: imul rax, r14
    rax = v5281;

    // 0x142ae2611: mov rsi, r12
    rsi = v4839;

    // 0x142ae2614: xor r12, rdi
    r12 = v5391;

    // 0x142ae261b: mov rcx, r12
    rcx = v5402;

    // 0x142ae2622: mov r15, r12
    r15 = v5402;

    // 0x142ae2636: mov r11, rsi
    r11 = v5393;

    // 0x142ae2639: xor r11, rax
    r11 = v5431;

    // 0x142ae2640: mov rcx, r11
    rcx = v5442;

    // 0x142ae2647: mov r14, r11
    r14 = v5442;

    // 0x142ae269c: mov r14, rsi
    r14 = v5393;

    // 0x142ae269f: xor r14, r11
    r14 = v5557;

    // 0x142ae26a6: mov rcx, r14
    rcx = v5568;

    // 0x142ae26ad: mov r15, r14
    r15 = v5568;

    // 0x142ae26f0: mov r11, rsi
    r11 = v5393;

    // 0x142ae26f3: mov r15, rsi
    r15 = v5393;

    // 0x142ae26fd: xor r11, rax
    r11 = v5660;

    // 0x142ae2704: mov rcx, r11
    rcx = v5684;

    // 0x142ae270b: mov r14, r11
    r14 = v5684;

    // 0x142ae271f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4047;

    // 0x142ae2755: mov rdx, rax
    rdx = v5780;

    // 0x142ae2766: mov r10, qword ptr [rbp - 0x20]
    r10 = v3263;

    // 0x142ae276a: xor r10, rax
    r10 = v5800;

    // 0x142ae2771: mov rcx, r10
    rcx = v5811;

    // 0x142ae2778: mov rsi, r10
    rsi = v5811;

    // 0x142ae278d: mov r10, rsi
    r10 = v5851;

    // 0x142ae2794: mov r14, r9
    r14 = v5261;

    // 0x142ae279a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2864;

    // 0x142ae27ae: sub rsi, rdi
    rsi = v5888;

    // 0x142ae27b1: imul rsi, rax
    rsi = v5890;

    // 0x142ae27b5: add rsi, rdi
    rsi = v5898;

    // 0x142ae27b8: mov rax, r10
    rax = v5858;

    // 0x142ae27cb: mov r12, rdx
    r12 = v5922;

    // 0x142ae27ce: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4912;

    // 0x142ae27d5: mov rax, qword ptr [rbp - 0x58]
    rax = v3765;

    // 0x142ae27dd: mov r9, rax
    r9 = v5943;

    // 0x142ae27ee: mov rdx, r15
    rdx = v5664;

    // 0x142ae27f1: xor rdx, rax
    rdx = v5970;

    // 0x142ae27f8: mov rcx, rdx
    rcx = v5981;

    // 0x142ae27ff: mov r11, rdx
    r11 = v5981;

    // 0x142ae2820: imul r12, r9
    r12 = v5930;

    // 0x142ae2824: mov rax, r14
    rax = v5864;

    // 0x142ae283c: mov rcx, r11
    rcx = v6039;

    // 0x142ae285c: imul rdx, rdi
    rdx = v6134;

    // 0x142ae2869: mov r13, qword ptr [rbp - 0x40]
    r13 = v2986;

    // 0x142ae2892: imul rbx, rax
    rbx = v6191;

    // 0x142ae28ad: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4766;

    // 0x142ae28bf: mov r11, rdx
    r11 = v6238;

    // 0x142ae28c2: xor r11, r8
    r11 = v6240;

    // 0x142ae28c9: mov rcx, r11
    rcx = v6251;

    // 0x142ae28d0: mov r10, r11
    r10 = v6251;

    // 0x142ae28dd: mov r14, rdx
    r14 = v6238;

    // 0x142ae28ea: xor r14, r12
    r14 = v6289;

    // 0x142ae28f1: mov rcx, r14
    rcx = v6298;

    // 0x142ae28f8: mov r11, r14
    r11 = v6298;

    // 0x142ae2910: and cl, byte ptr [rbp - 0x30]
    rcx = t24;

    // 0x142ae2913: movzx ecx, cl
    rcx = t25;

    // 0x142ae291a: imul r15, rcx
    r15 = t26;

    // 0x142ae2935: mov r12, r8
    r12 = v6394;

    // 0x142ae293f: mov r8, rdx
    r8 = v6238;

    // 0x142ae294c: xor r8, r10
    r8 = v6411;

    // 0x142ae2953: mov rcx, r8
    rcx = v6420;

    // 0x142ae295a: mov r14, r8
    r14 = v6420;

    // 0x142ae297b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4781;

    // 0x142ae2990: mov r8, rdx
    r8 = v6238;

    // 0x142ae29a1: xor r8, r10
    r8 = v6511;

    // 0x142ae29a8: mov rcx, r8
    rcx = v6520;

    // 0x142ae29af: mov r14, r8
    r14 = v6520;

    // 0x142ae29c3: mov r9, qword ptr [rbp - 0x60]
    r9 = v5361;

    // 0x142ae29c7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5193;

    // 0x142ae2a0a: xor rdx, r10
    rdx = v6628;

    // 0x142ae2a11: mov rcx, rdx
    rcx = v6637;

    // 0x142ae2a18: mov r14, rdx
    r14 = v6637;

    // 0x142ae2a33: mov rcx, r14
    rcx = v6677;

    // 0x142ae2a40: sub rcx, r15
    rcx = t27;

    // 0x142ae2a4d: add rdi, rcx
    rdi = t28;

    // 0x142ae2a68: add rsi, r15
    rsi = t29;

    // 0x142ae2a75: add rax, rsi
    rax = t30;

    // 0x142ae2a87: add rax, rdi
    rax = v6773;

    // 0x142ae2a8e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5393;

    // 0x142ae2a95: mov r15, rcx
    r15 = v6824;

    // 0x142ae2aa2: mov rax, qword ptr [rbp - 0x70]
    rax = v2805;

    // 0x142ae2aa6: mov r9, rax
    r9 = v6847;

    // 0x142ae2aa9: sub r9, rcx
    r9 = v6849;

    // 0x142ae2aac: mov r8, qword ptr [rbp - 0x50]
    r8 = v5780;

    // 0x142ae2abe: imul r11, rax
    r11 = t31;

    // 0x142ae2ac2: sub r15, r8
    r15 = v6828;

    // 0x142ae2ac5: add r11, r15
    r11 = v6867;

    // 0x142ae2ac8: mov r10, r11
    r10 = v6879;

    // 0x142ae2acb: imul r10, qword ptr [rbp - 0x20]
    r10 = v6887;

    // 0x142ae2ad0: sub r15, r10
    r15 = t32;

    // 0x142ae2ad9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3103;

    // 0x142ae2ae0: mov r12d, ecx
    r12 = t33;

    // 0x142ae2ae3: and r12d, r13d
    r12 = t34;

    // 0x142ae2aec: mov eax, ecx
    rax = t35;

    // 0x142ae2aee: and eax, r14d
    rax = t36;

    // 0x142ae2af1: add eax, eax
    rax = t37;

    // 0x142ae2af3: add r14d, ecx
    r14 = t38;

    // 0x142ae2af6: and r14d, r13d
    r14 = t39;

    // 0x142ae2af9: neg eax
    rax = t40;

    // 0x142ae2afb: lea edi, [rcx + rax]
    rdi = t41;

    // 0x142ae2afe: add edi, 0x2cc8bd
    rdi = t42;

    // 0x142ae2b04: and edi, r13d
    rdi = t43;

    // 0x142ae2b07: mov rsi, rcx
    rsi = v6903;

    // 0x142ae2b0a: shr rsi, 0x18
    rsi = t44;

    // 0x142ae2b0e: mov ebx, esi
    rbx = t45;

    // 0x142ae2b10: and ebx, r13d
    rbx = t46;

    // 0x142ae2b13: mov rax, rcx
    rax = v6903;

    // 0x142ae2b16: shr rax, 0x17
    rax = t47;

    // 0x142ae2b1a: and eax, 0xfff23582
    rax = t48;

    // 0x142ae2b24: seta dl
    rdx = t49;

    // 0x142ae2b2a: adc esi, 0xfff91ac1
    rsi = t50;

    // 0x142ae2b30: mov r14d, esi
    r14 = t50;

    // 0x142ae2b33: sub r14d, eax
    r14 = t51;

    // 0x142ae2b36: sub r14d, edx
    r14 = t52;

    // 0x142ae2b39: mov r12d, r14d
    r12 = t52;

    // 0x142ae2b3c: shl r14, 0x18
    r14 = t53;

    // 0x142ae2b40: or rdi, r14
    rdi = t54;

    // 0x142ae2b43: and r12d, r13d
    r12 = t55;

    // 0x142ae2b46: and esi, r13d
    rsi = t56;

    // 0x142ae2b49: mov r14, rcx
    r14 = v6903;

    // 0x142ae2b4c: mov r13, rcx
    r13 = v6903;

    // 0x142ae2b4f: shr r13, 0x30
    r13 = t57;

    // 0x142ae2b53: shr r14, 0x2f
    r14 = t58;

    // 0x142ae2b57: and r14d, 0x47b3
    r14 = t59;

    // 0x142ae2b63: seta cl
    rcx = t60;

    // 0x142ae2b66: or eax, edx
    rax = t61;

    // 0x142ae2b68: neg eax
    rax = t62;

    // 0x142ae2b72: sete r12b
    r12 = t63;

    // 0x142ae2b76: and r12d, edx
    r12 = t64;

    // 0x142ae2b79: or r12d, ecx
    r12 = t65;

    // 0x142ae2b7c: add r12d, r14d
    r12 = t66;

    // 0x142ae2b81: adc r13w, 0
    r13 = t67;

    // 0x142ae2b86: sub r13d, r12d
    r13 = t68;

    // 0x142ae2b93: and rax, rdi
    rax = t69;

    // 0x142ae2b96: add r13d, 0xffffa3d9
    r13 = t70;

    // 0x142ae2b9d: shl r13, 0x30
    r13 = t71;

    // 0x142ae2ba1: or rax, r13
    rax = t72;

    // 0x142ae2bab: lea rdi, [r15 + rax]
    rdi = t73;

    // 0x142ae2baf: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5943;

    // 0x142ae2bb3: imul rdi, rbx
    rdi = v7276;

    // 0x142ae2bb7: sub r11, r10
    r11 = t74;

    // 0x142ae2bba: sub r11, rdi
    r11 = t75;

    // 0x142ae2bbd: sub r9, r8
    r9 = v6851;

    // 0x142ae2bc0: sub r9, r10
    r9 = t76;

    // 0x142ae2bc3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2820;

    // 0x142ae2bcf: mov rax, qword ptr [rbp - 0x68]
    rax = v6238;

    // 0x142ae2be0: imul rcx, qword ptr [rbp - 0x70]
    rcx = t77;

    // 0x142ae2be5: add rax, r15
    rax = v6893;

    // 0x142ae2be8: add rcx, r15
    rcx = t78;

    // 0x142ae2beb: add r8, qword ptr [rbp - 0xb8]
    r8 = v5393;

    // 0x142ae2bf2: add r8, r10
    r8 = v6889;

    // 0x142ae2bf5: mov r10, qword ptr [rbp - 0x18]
    r10 = v6010;

    // 0x142ae2bf9: imul r11, r10
    r11 = v7292;

    // 0x142ae2bfd: sub rax, r11
    rax = t79;

    // 0x142ae2c00: sub rax, rdi
    rax = t80;

    // 0x142ae2c03: sub r9, r11
    r9 = t81;

    // 0x142ae2c06: sub r9, rdi
    r9 = t82;

    // 0x142ae2c09: sub rcx, r11
    rcx = t83;

    // 0x142ae2c0c: sub rcx, rdi
    rcx = t84;

    // 0x142ae2c0f: add r8, rdi
    r8 = t85;

    // 0x142ae2c12: add r8, r11
    r8 = t86;

    // 0x142ae2c15: mov r14, qword ptr [rbp - 0x48]
    r14 = v6199;

    // 0x142ae2c19: imul rax, r14
    rax = v7396;

    // 0x142ae2c1d: sub r9, rax
    r9 = t87;

    // 0x142ae2c20: sub rcx, rax
    rcx = t88;

    // 0x142ae2c23: add r8, rax
    r8 = t89;

    // 0x142ae2c26: mov r11, qword ptr [rbp - 0x10]
    r11 = v6353;

    // 0x142ae2c2a: imul r9, r11
    r9 = t90;

    // 0x142ae2c2e: sub rcx, r9
    rcx = t91;

    // 0x142ae2c31: add r8, r9
    r8 = t92;

    // 0x142ae2c34: mov r13, qword ptr [rbp - 0x60]
    r13 = v6783;

    // 0x142ae2c3c: add r8, rcx
    r8 = v7496;

    // 0x142ae2c82: mov rax, qword ptr [rbp - 0xa8]
    rax = v2999;

    // 0x142ae2c89: imul rsi, rax
    rsi = t93;

    // 0x142ae2c97: imul rdx, rax
    rdx = t94;

    // 0x142ae2c9b: add rax, r15
    rax = t95;

    // 0x142ae2c9e: mov r8, qword ptr [rbp - 0x50]
    r8 = v5780;

    // 0x142ae2ca2: mov r9, r8
    r9 = v7599;

    // 0x142ae2ca9: add rsi, r15
    rsi = t96;

    // 0x142ae2cac: sub rsi, r9
    rsi = v7607;

    // 0x142ae2caf: mov rdi, r10
    rdi = v7382;

    // 0x142ae2cb9: or rdi, qword ptr [rbp - 0x20]
    rdi = v7625;

    // 0x142ae2cbd: imul rsi, rdi
    rsi = v7615;

    // 0x142ae2cc1: mov r12, rdi
    r12 = v7643;

    // 0x142ae2cc4: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3025;

    // 0x142ae2ccb: lea rdi, [r15 + rbx]
    rdi = t97;

    // 0x142ae2ccf: sub rdi, r9
    rdi = v7658;

    // 0x142ae2cd2: sub rdi, rsi
    rdi = t98;

    // 0x142ae2cd5: add rdx, r15
    rdx = t99;

    // 0x142ae2cd8: sub rdx, r9
    rdx = v7676;

    // 0x142ae2cdb: sub rdx, rsi
    rdx = t100;

    // 0x142ae2cde: sub rax, r9
    rax = v7591;

    // 0x142ae2ce1: sub rax, rsi
    rax = t101;

    // 0x142ae2ce4: add r9, rcx
    r9 = v7558;

    // 0x142ae2ce7: add r9, rsi
    r9 = t102;

    // 0x142ae2cea: mov rsi, r9
    rsi = v7724;

    // 0x142ae2ced: mov rcx, r14
    rcx = v7452;

    // 0x142ae2cf0: imul rdi, r14
    rdi = v7668;

    // 0x142ae2cf4: sub rdx, rdi
    rdx = t103;

    // 0x142ae2cf7: sub rax, rdi
    rax = t104;

    // 0x142ae2cfa: add rsi, rdi
    rsi = t105;

    // 0x142ae2cfd: imul rdx, r11
    rdx = t106;

    // 0x142ae2d01: mov r10, r11
    r10 = v7482;

    // 0x142ae2d04: sub rax, rdx
    rax = t107;

    // 0x142ae2d07: add rsi, rdx
    rsi = t108;

    // 0x142ae2d0e: add rsi, rax
    rsi = v7778;

    // 0x142ae2d18: mov rax, qword ptr [rbp - 0x30]
    rax = v3829;

    // 0x142ae2d1c: xor al, 1
    rax = t109;

    // 0x142ae2d1e: or al, byte ptr [rbp - 8]
    rax = t109;

    // 0x142ae2d21: movzx eax, al
    rax = t110;

    // 0x142ae2d24: or rax, r13
    rax = v7827;

    // 0x142ae2d27: mov r14, r13
    r14 = v7504;

    // 0x142ae2d34: imul rdx, rax
    rdx = t111;

    // 0x142ae2d42: add rax, rdx
    rax = t112;

    // 0x142ae2d45: imul rax, qword ptr [rbp - 0xb0]
    rax = t113;

    // 0x142ae2d5e: imul rax, rbx
    rax = t114;

    // 0x142ae2d6c: imul rsi, rbx
    rsi = t115;

    // 0x142ae2d70: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5393;

    // 0x142ae2d77: sub rbx, rdx
    rbx = v7656;

    // 0x142ae2d7a: mov rdi, r8
    rdi = v7599;

    // 0x142ae2d7d: mov r11, r8
    r11 = v7599;

    // 0x142ae2d84: mov r8, qword ptr [rbp - 0x88]
    r8 = v6828;

    // 0x142ae2d8b: sub r8, rdi
    r8 = v7899;

    // 0x142ae2d8e: add rax, r8
    rax = v7871;

    // 0x142ae2d91: imul rax, r12
    rax = v7909;

    // 0x142ae2d95: mov r13, r12
    r13 = v7654;

    // 0x142ae2d9c: add rdi, rax
    rdi = v7917;

    // 0x142ae2d9f: add rdx, rdi
    rdx = v7934;

    // 0x142ae2da2: sub rbx, rdi
    rbx = t116;

    // 0x142ae2da5: add rsi, r8
    rsi = v7877;

    // 0x142ae2da8: sub rsi, rax
    rsi = t117;

    // 0x142ae2dab: mov rax, rbx
    rax = v7950;

    // 0x142ae2dae: imul rax, rcx
    rax = v7974;

    // 0x142ae2db2: add rdx, rax
    rdx = t118;

    // 0x142ae2db5: sub rsi, rax
    rsi = t119;

    // 0x142ae2db8: sub rbx, rax
    rbx = t120;

    // 0x142ae2dbb: mov r9, r10
    r9 = v7768;

    // 0x142ae2dbe: imul rsi, r10
    rsi = t121;

    // 0x142ae2dc2: add rdx, rsi
    rdx = t122;

    // 0x142ae2dc5: sub rbx, rsi
    rbx = t123;

    // 0x142ae2dc8: mov r12, r14
    r12 = v7836;

    // 0x142ae2dcf: add rbx, rdx
    rbx = v8010;

    // 0x142ae2ddc: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3038;

    // 0x142ae2de3: imul rdi, rdx
    rdi = t124;

    // 0x142ae2df1: imul r10, rdx
    r10 = t125;

    // 0x142ae2dff: imul rax, rdx
    rax = t126;

    // 0x142ae2e03: lea rsi, [r15 + rdx]
    rsi = t127;

    // 0x142ae2e07: add rdi, r15
    rdi = t128;

    // 0x142ae2e0a: add r10, r15
    r10 = t129;

    // 0x142ae2e0d: add rax, r15
    rax = t130;

    // 0x142ae2e10: mov r8, r11
    r8 = v7893;

    // 0x142ae2e13: mov r14, r11
    r14 = v7893;

    // 0x142ae2e1a: sub rdi, r8
    rdi = v8062;

    // 0x142ae2e1d: sub rsi, r8
    rsi = v8060;

    // 0x142ae2e20: sub r10, r8
    r10 = v8070;

    // 0x142ae2e23: sub rax, r8
    rax = v8078;

    // 0x142ae2e26: add r8, qword ptr [rbp - 0x100]
    r8 = v7558;

    // 0x142ae2e2d: imul rdi, r13
    rdi = v8094;

    // 0x142ae2e31: sub rsi, rdi
    rsi = t131;

    // 0x142ae2e34: sub r10, rdi
    r10 = t132;

    // 0x142ae2e37: sub rax, rdi
    rax = t133;

    // 0x142ae2e3a: add r8, rdi
    r8 = t134;

    // 0x142ae2e3d: imul rsi, rcx
    rsi = v8138;

    // 0x142ae2e41: sub r10, rsi
    r10 = t135;

    // 0x142ae2e44: sub rax, rsi
    rax = t136;

    // 0x142ae2e47: add r8, rsi
    r8 = t137;

    // 0x142ae2e4a: imul r10, r9
    r10 = t138;

    // 0x142ae2e4e: sub rax, r10
    rax = t139;

    // 0x142ae2e51: add r8, r10
    r8 = t140;

    // 0x142ae2e58: add r8, rax
    r8 = v8210;

    // 0x142ae2e5b: mov rax, qword ptr [rbp - 0x68]
    rax = v6238;

    // 0x142ae2e5f: mov r13, rax
    r13 = v8230;

    // 0x142ae2e86: or r15, rcx
    r15 = v8270;

    // 0x142ae2e9d: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3064;

    // 0x142ae2ea4: sub rdi, r11
    rdi = t141;

    // 0x142ae2eb1: add rdi, rax
    rdi = t142;

    // 0x142ae2eb4: or r14, qword ptr [rbp - 0x20]
    r14 = v5870;

    // 0x142ae2ebc: mov r10, qword ptr [rbp - 0x28]
    r10 = v7625;

    // 0x142ae2ec0: or r10, r14
    r10 = v8344;

    // 0x142ae2ec3: imul r10, rdi
    r10 = v8318;

    // 0x142ae2f0e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2673;

    // 0x142ae2f15: mov rax, qword ptr [rbp - 0x78]
    rax = v6805;

    // 0x142ae2f1c: mov rax, qword ptr [rbp - 0x90]
    rax = v7510;

    // 0x142ae2f27: mov rax, qword ptr [rbp - 0xa8]
    rax = v7790;

    // 0x142ae2f32: mov rax, qword ptr [rbp - 0xb0]
    rax = v7854;

    // 0x142ae2f6b: add r13, rcx
    r13 = v8594;

    // 0x142ae2f6e: add r11, r10
    r11 = t143;

    // 0x142ae2f71: sub rax, r11
    rax = t144;

    // 0x142ae2f74: add r13, rax
    r13 = t145;

    // 0x142ae2f77: sub rdi, r10
    rdi = t146;

    // 0x142ae2f7a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6199;

    // 0x142ae2f7e: imul r13, rbx
    r13 = v8620;

    // 0x142ae2f82: sub rdi, r13
    rdi = t147;

    // 0x142ae2f85: add r13, r11
    r13 = t148;

    // 0x142ae2f92: add rcx, r13
    rcx = t149;

    // 0x142ae2f95: mov r14, qword ptr [rbp - 0x60]
    r14 = v6783;

    // 0x142ae2f99: mov r12, r14
    r12 = v8668;

    // 0x142ae2f9c: mov rax, qword ptr [rbp - 0x10]
    rax = v6353;

    // 0x142ae2fa0: or r12, rax
    r12 = v8672;

    // 0x142ae2fa3: imul rdi, r12
    rdi = t150;

    // 0x142ae2fa7: add rcx, rdi
    rcx = t151;

    // 0x142ae2fb1: mov r15, rdx
    r15 = v8486;

    // 0x142ae2fc2: mov r10, qword ptr [rbp - 0x188]
    r10 = v3077;

    // 0x142ae2fcd: mov r8, qword ptr [rbp - 0x20]
    r8 = v5870;

    // 0x142ae2fdf: mov rdx, r8
    rdx = v8718;

    // 0x142ae2fe6: add rdx, rdi
    rdx = v8712;

    // 0x142ae2ff7: mov r11, qword ptr [rbp - 0x38]
    r11 = v2820;

    // 0x142ae3006: add rsi, rdi
    rsi = v8746;

    // 0x142ae3016: add r9, r8
    r9 = v8769;

    // 0x142ae3019: mov r13, qword ptr [rbp - 0x58]
    r13 = v5943;

    // 0x142ae301d: imul r9, r13
    r9 = v8777;

    // 0x142ae3021: add rdx, r9
    rdx = v8787;

    // 0x142ae3034: add rsi, rdi
    rsi = v8809;

    // 0x142ae303b: add rcx, r8
    rcx = v8799;

    // 0x142ae303e: mov r11, qword ptr [rbp - 0x18]
    r11 = v6010;

    // 0x142ae3042: mov rdi, r11
    rdi = v8836;

    // 0x142ae3045: imul rdi, rcx
    rdi = v8828;

    // 0x142ae306a: add rsi, r8
    rsi = v8799;

    // 0x142ae306d: imul r9, rbx
    r9 = v8862;

    // 0x142ae3080: imul rsi, rax
    rsi = t152;

    // 0x142ae3084: add rdx, rsi
    rdx = t153;

    // 0x142ae3087: sub rcx, rsi
    rcx = t154;

    // 0x142ae308e: mov r9, r14
    r9 = v8668;

    // 0x142ae3091: add rcx, rdx
    rcx = v8932;

    // 0x142ae309b: mov al, byte ptr [rbp - 5]
    rax = t155;

    // 0x142ae309e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5050;

    // 0x142ae30aa: mov rdx, rcx
    rdx = v8984;

    // 0x142ae30c0: mov r8, qword ptr [rbp - 0x40]
    r8 = v2986;

    // 0x142ae30c7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2820;

    // 0x142ae30d8: mov r14, r13
    r14 = v8785;

    // 0x142ae30e5: mov r13, qword ptr [rbp - 0x48]
    r13 = v6199;

    // 0x142ae30e9: or r12, r13
    r12 = t156;

    // 0x142ae30ec: or r12, rcx
    r12 = v9076;

    // 0x142ae30f9: imul rcx, r12
    rcx = t157;

    // 0x142ae3107: add rax, rcx
    rax = t158;

    // 0x142ae310a: imul rax, qword ptr [rbp - 0x190]
    rax = t159;

    // 0x142ae3112: mov r12, r15
    r12 = v8704;

    // 0x142ae311c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3196;

    // 0x142ae3123: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3103;

    // 0x142ae312a: sub rdx, rsi
    rdx = v9125;

    // 0x142ae312d: mov rax, qword ptr [rbp - 0x30]
    rax = v8326;

    // 0x142ae3131: imul rax, rdx
    rax = v9127;

    // 0x142ae3135: add rsi, rax
    rsi = v9137;

    // 0x142ae3138: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7258;

    // 0x142ae313f: sub rdi, rsi
    rdi = t160;

    // 0x142ae3142: imul rdi, r14
    rdi = v9151;

    // 0x142ae3146: add rax, rdi
    rax = t161;

    // 0x142ae3149: sub rdx, rax
    rdx = t162;

    // 0x142ae3156: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4377;

    // 0x142ae3161: sub rcx, rsi
    rcx = t163;

    // 0x142ae3164: sub rax, rsi
    rax = t163;

    // 0x142ae3167: add rsi, rdi
    rsi = t164;

    // 0x142ae316a: sub rcx, rdi
    rcx = t165;

    // 0x142ae316d: sub rax, rdi
    rax = t166;

    // 0x142ae3170: mov rdi, rdx
    rdi = v9171;

    // 0x142ae3173: imul rdi, r11
    rdi = v9227;

    // 0x142ae3177: sub rcx, rdi
    rcx = t167;

    // 0x142ae317a: imul rcx, r13
    rcx = v9233;

    // 0x142ae317e: sub rax, rdi
    rax = t168;

    // 0x142ae3181: add rdi, rcx
    rdi = t169;

    // 0x142ae3184: sub rax, rcx
    rax = t170;

    // 0x142ae3187: add rsi, rdi
    rsi = t171;

    // 0x142ae318a: mov rcx, rdx
    rcx = v9171;

    // 0x142ae318d: sub rcx, rdi
    rcx = t172;

    // 0x142ae3190: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6353;

    // 0x142ae3194: imul rax, rdx
    rax = t173;

    // 0x142ae3198: add rsi, rax
    rsi = t174;

    // 0x142ae319b: sub rcx, rax
    rcx = t175;

    // 0x142ae319e: mov r15, r9
    r15 = v8952;

    // 0x142ae31a5: add rcx, rsi
    rcx = v9293;

    // 0x142ae31b0: mov r11, qword ptr [rbp - 0x118]
    r11 = v5763;

    // 0x142ae31b7: or r11, r13
    r11 = v9334;

    // 0x142ae31c1: or r11, qword ptr [rbp - 0x130]
    r11 = v9343;

    // 0x142ae31da: mov r9, qword ptr [rbp - 0x198]
    r9 = v3116;

    // 0x142ae31f3: mov rdi, r11
    rdi = v9374;

    // 0x142ae31fa: add rdi, rcx
    rdi = v9370;

    // 0x142ae3213: add rax, r11
    rax = v9394;

    // 0x142ae3216: add r9, r11
    r9 = v9394;

    // 0x142ae321d: add rdi, rax
    rdi = v9424;

    // 0x142ae3220: sub r9, rax
    r9 = v9416;

    // 0x142ae3227: add r9, rdi
    r9 = v9428;

    // 0x142ae322e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6394;

    // 0x142ae3237: or r8, rdx
    r8 = t176;

    // 0x142ae323a: mov r11, rdx
    r11 = v9287;

    // 0x142ae323d: or rcx, r8
    rcx = v9467;

    // 0x142ae3240: mov rsi, rcx
    rsi = v9476;

    // 0x142ae324f: mov rax, qword ptr [rbp - 0x80]
    rax = v2864;

    // 0x142ae326c: mov dl, byte ptr [rbp - 2]
    rdx = t177;

    // 0x142ae326f: or dl, byte ptr [rbp - 4]
    rdx = t177;

    // 0x142ae3272: or dl, cl
    rdx = t177;

    // 0x142ae3279: or rcx, rsi
    rcx = v9483;

    // 0x142ae3286: imul rsi, rcx
    rsi = t178;

    // 0x142ae3294: mov rax, rcx
    rax = v9567;

    // 0x142ae3297: mul rdx
    rax = t179;
    rdx = t180;

    // 0x142ae329a: add rdx, rsi
    rdx = t181;

    // 0x142ae32a7: add rax, rsi
    rax = t182;

    // 0x142ae32b4: adc rsi, rdx
    rsi = t183;

    // 0x142ae32bf: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3142;

    // 0x142ae32ca: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3129;

    // 0x142ae32d8: add rdx, rdi
    rdx = v9636;

    // 0x142ae32db: add rdx, rsi
    rdx = v9630;

    // 0x142ae32f8: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3155;

    // 0x142ae32ff: imul rax, rdi
    rax = t184;

    // 0x142ae330d: imul rdx, rdi
    rdx = t185;

    // 0x142ae3311: mov r9, qword ptr [rbp - 0x178]
    r9 = v4434;

    // 0x142ae3318: sub rdi, r9
    rdi = t186;

    // 0x142ae331b: mov r8, rdi
    r8 = v9699;

    // 0x142ae331e: mov r14, qword ptr [rbp - 0x50]
    r14 = v5780;

    // 0x142ae3326: lea rsi, [r8 + r9]
    rsi = v9697;

    // 0x142ae332a: sub rax, rsi
    rax = t187;

    // 0x142ae332d: mov r10, qword ptr [rbp - 0x20]
    r10 = v5870;

    // 0x142ae3331: imul rax, r10
    rax = v9717;

    // 0x142ae3335: add rsi, rax
    rsi = t188;

    // 0x142ae3338: add rax, r8
    rax = v9727;

    // 0x142ae333b: mov r8, qword ptr [rbp - 0x180]
    r8 = v4733;

    // 0x142ae3342: sub r8, rax
    r8 = t189;

    // 0x142ae3345: imul r8, qword ptr [rbp - 0x28]
    r8 = v9749;

    // 0x142ae334a: mov rbx, qword ptr [rbp - 0x110]
    rbx = v6479;

    // 0x142ae3351: sub rbx, rax
    rbx = t190;

    // 0x142ae3354: sub rdi, rax
    rdi = t191;

    // 0x142ae3357: sub rdx, rax
    rdx = t192;

    // 0x142ae335a: sub rbx, r9
    rbx = t193;

    // 0x142ae335d: sub rdx, r9
    rdx = t194;

    // 0x142ae3360: add rsi, r8
    rsi = t195;

    // 0x142ae3363: sub rbx, r8
    rbx = t196;

    // 0x142ae3366: sub rdi, r8
    rdi = t197;

    // 0x142ae3369: sub rdx, r8
    rdx = t198;

    // 0x142ae336c: imul rbx, r13
    rbx = v9811;

    // 0x142ae3370: add rsi, rbx
    rsi = t199;

    // 0x142ae3373: sub rdi, rbx
    rdi = t200;

    // 0x142ae3376: sub rdx, rbx
    rdx = t201;

    // 0x142ae3379: imul rdi, r11
    rdi = t202;

    // 0x142ae337d: add rsi, rdi
    rsi = t203;

    // 0x142ae3380: sub rdx, rdi
    rdx = t204;

    // 0x142ae3387: add rdx, rsi
    rdx = v9867;

    // 0x142ae339c: imul rsi, rcx
    rsi = t205;

    // 0x142ae33aa: mov rax, rcx
    rax = v9567;

    // 0x142ae33ad: mul rdx
    rax = t206;
    rdx = t207;

    // 0x142ae33b0: mov rcx, rax
    rcx = v9916;

    // 0x142ae33b3: add rdx, rsi
    rdx = t208;

    // 0x142ae33c0: add rcx, rax
    rcx = t209;

    // 0x142ae33cd: adc rsi, rdx
    rsi = t210;

    // 0x142ae33d0: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3181;

    // 0x142ae33db: mov rax, rcx
    rax = v9933;

    // 0x142ae33e1: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3168;

    // 0x142ae33ec: add rdx, rdi
    rdx = v9966;

    // 0x142ae33ef: add rdx, rsi
    rdx = v9953;

    // 0x142ae340c: mov rax, qword ptr [rbp - 0x160]
    rax = v5493;

    // 0x142ae3416: imul rcx, r10
    rcx = v10012;

    // 0x142ae342e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6039;

    // 0x142ae343b: mov r8, qword ptr [rbp - 0x18]
    r8 = v6010;

    // 0x142ae343f: imul rax, r8
    rax = v10052;

    // 0x142ae3453: imul rcx, r11
    rcx = t211;

    // 0x142ae3457: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2792;

    // 0x142ae345e: lea rdx, [rcx + rdi]
    rdx = t212;

    // 0x142ae3462: add rdx, rax
    rdx = t213;

    // 0x142ae346f: sub rsi, rdx
    rsi = t214;

    // 0x142ae3475: add rax, rcx
    rax = t215;

    // 0x142ae3482: add rcx, rax
    rcx = t216;

    // 0x142ae3489: add rcx, rsi
    rcx = v10128;

    // 0x142ae34d6: lea rdx, [rsi + rcx]
    rdx = v10200;

    // 0x142ae34da: imul rdx, r10
    rdx = v10202;

    // 0x142ae34ee: imul rdi, qword ptr [rbp - 0x58]
    rdi = v10218;

    // 0x142ae34f9: imul rcx, r8
    rcx = v10238;

    // 0x142ae350d: imul r8, r13
    r8 = v10260;

    // 0x142ae3521: imul r9, r11
    r9 = t217;

    // 0x142ae3525: sub rsi, r9
    rsi = t218;

    // 0x142ae3532: add r10, rsi
    r10 = t219;

    // 0x142ae3539: add rax, qword ptr [rbp - 0xc8]
    rax = v3051;

    // 0x142ae354c: add rax, r9
    rax = t220;

    // 0x142ae354f: add rax, r10
    rax = v10356;

    // 0x142ae355c: add rcx, rax
    rcx = t221;

    // 0x142ae355f: add rcx, qword ptr [rbp - 0x78]
    rcx = t222;

    // 0x142ae356a: pop rbp
    rbp = v2057;

    // 0x1403e1ae8: mov rsp, r12
    rsp = v9110;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8501;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8514;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8527;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8032;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8222;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8685;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8954;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9106;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9315;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9448;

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
    rdx = v9887;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10422;

    // 0x14014ff7b: mov rax, rcx
    rax = v10416;

    // 0x14014ff88: mov r10, rsi
    r10 = v10550;

    // 0x14014ff8b: imul r10, r8
    r10 = t223;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10558;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t224;

    // 0x14014ff96: mov rcx, r10
    rcx = v10558;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t225;

    // 0x14014ff9d: shr rbx, cl
    rbx = t226;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10472;

    // 0x14014ffa3: xor rbx, r10
    rbx = t227;

    // 0x14014ffa6: imul rbx, r8
    rbx = t228;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t229;

    // 0x14014ffad: shl rax, 0x30
    rax = t230;

    // 0x14014ffb1: or rax, r9
    rax = t231;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t232;

    // 0x14014ffc9: neg rcx
    rcx = t233;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t234;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t235;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t236;

    // 0x14014fff8: imul rdx, rbx
    rdx = t237;

    // 0x140150003: sub r9, rdx
    r9 = t238;

    // 0x140150006: mov rdx, rax
    rdx = v10614;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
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
    *(uint8_t*)0x7fff001fee77 = t246;
    *(uint8_t*)0x7fff001fee76 = t247;
    *(uint8_t*)0x7fff001fee75 = t248;
    *(uint8_t*)0x7fff001fee74 = t249;
    *(uint8_t*)0x7fff001fee73 = t250;
    *(uint8_t*)0x7fff001fee72 = t251;
    *(uint8_t*)0x7fff001fee71 = t252;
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
    *(uint8_t*)0x7fff001fee97 = t253;
    *(uint8_t*)0x7fff001fee96 = t254;
    *(uint8_t*)0x7fff001fee95 = t255;
    *(uint8_t*)0x7fff001fee94 = t256;
    *(uint8_t*)0x7fff001fee93 = t257;
    *(uint8_t*)0x7fff001fee92 = t258;
    *(uint8_t*)0x7fff001fee91 = t259;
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
    *(uint8_t*)0x7fff001feecf = t260;
    *(uint8_t*)0x7fff001feece = t261;
    *(uint8_t*)0x7fff001feecd = t262;
    *(uint8_t*)0x7fff001feecc = t263;
    *(uint8_t*)0x7fff001feecb = t264;
    *(uint8_t*)0x7fff001feeca = t265;
    *(uint8_t*)0x7fff001feec9 = t266;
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
    *(uint8_t*)0x7fff001fee27 = t267;
    *(uint8_t*)0x7fff001fee26 = t268;
    *(uint8_t*)0x7fff001fee25 = t269;
    *(uint8_t*)0x7fff001fee24 = t270;
    *(uint8_t*)0x7fff001fee23 = t271;
    *(uint8_t*)0x7fff001fee22 = t272;
    *(uint8_t*)0x7fff001fee21 = t273;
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
    *(uint8_t*)0x7fff001fef2f = t274;
    *(uint8_t*)0x7fff001fef2e = t275;
    *(uint8_t*)0x7fff001fef2d = t276;
    *(uint8_t*)0x7fff001fef2c = t277;
    *(uint8_t*)0x7fff001fef2b = t278;
    *(uint8_t*)0x7fff001fef2a = t279;
    *(uint8_t*)0x7fff001fef29 = t280;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t281;
    *(uint8_t*)0x7fff001fef3e = t282;
    *(uint8_t*)0x7fff001fef3d = t283;
    *(uint8_t*)0x7fff001fef3c = t284;
    *(uint8_t*)0x7fff001fef3b = t285;
    *(uint8_t*)0x7fff001fef3a = t286;
    *(uint8_t*)0x7fff001fef39 = t287;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t288;
    *(uint8_t*)0x7fff001fef46 = t289;
    *(uint8_t*)0x7fff001fef45 = t290;
    *(uint8_t*)0x7fff001fef44 = t291;
    *(uint8_t*)0x7fff001fef43 = t292;
    *(uint8_t*)0x7fff001fef42 = t293;
    *(uint8_t*)0x7fff001fef41 = t294;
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
    *(uint8_t*)0x7fff001fef67 = t295;
    *(uint8_t*)0x7fff001fef66 = t296;
    *(uint8_t*)0x7fff001fef65 = t297;
    *(uint8_t*)0x7fff001fef64 = t298;
    *(uint8_t*)0x7fff001fef63 = t299;
    *(uint8_t*)0x7fff001fef62 = t300;
    *(uint8_t*)0x7fff001fef61 = t301;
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
    *(uint8_t*)0x7fff001fef97 = t302;
    *(uint8_t*)0x7fff001fef96 = t303;
    *(uint8_t*)0x7fff001fef95 = t304;
    *(uint8_t*)0x7fff001fef94 = t305;
    *(uint8_t*)0x7fff001fef93 = t306;
    *(uint8_t*)0x7fff001fef92 = t307;
    *(uint8_t*)0x7fff001fef91 = t308;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t309;
    *(uint8_t*)0x7fff001fef9e = t310;
    *(uint8_t*)0x7fff001fef9d = t311;
    *(uint8_t*)0x7fff001fef9c = t312;
    *(uint8_t*)0x7fff001fef9b = t313;
    *(uint8_t*)0x7fff001fef9a = t314;
    *(uint8_t*)0x7fff001fef99 = t315;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t316;
    *(uint8_t*)0x7fff001fefb6 = t317;
    *(uint8_t*)0x7fff001fefb5 = t318;
    *(uint8_t*)0x7fff001fefb4 = t319;
    *(uint8_t*)0x7fff001fefb3 = t320;
    *(uint8_t*)0x7fff001fefb2 = t321;
    *(uint8_t*)0x7fff001fefb1 = t322;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403f5ac4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411f9b3d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411f9b4e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ae1d50: push rbp
    *(uint8_t*)0x7fff001fee37 = t295;
    *(uint8_t*)0x7fff001fee36 = t296;
    *(uint8_t*)0x7fff001fee35 = t297;
    *(uint8_t*)0x7fff001fee34 = t298;
    *(uint8_t*)0x7fff001fee33 = t299;
    *(uint8_t*)0x7fff001fee32 = t300;
    *(uint8_t*)0x7fff001fee31 = t301;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ae1d5f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xb8;
    *(uint8_t*)0x7fff001fed46 = 0x44;
    *(uint8_t*)0x7fff001fed45 = 0xa9;
    *(uint8_t*)0x7fff001fed44 = 0x9b;
    *(uint8_t*)0x7fff001fed43 = 0x36;
    *(uint8_t*)0x7fff001fed42 = 0x5c;
    *(uint8_t*)0x7fff001fed41 = 0x93;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x142ae1d6b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t323;
    *(uint8_t*)0x7fff001fedc6 = t324;
    *(uint8_t*)0x7fff001fedc5 = t325;
    *(uint8_t*)0x7fff001fedc4 = t326;
    *(uint8_t*)0x7fff001fedc3 = t327;
    *(uint8_t*)0x7fff001fedc2 = t328;
    *(uint8_t*)0x7fff001fedc1 = t329;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x142ae1d96: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x75150a85bc5a54a7;

    // 0x142ae1d9c: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142ae1dab: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x75150a85bc5a54a8;

    // 0x142ae1db4: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2864;

    // 0x142ae1dce: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x142ae1e03: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x45b1f6c1b733b701;

    // 0x142ae1e16: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x45b1f6c1b733b702;

    // 0x142ae1e1d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2986;

    // 0x142ae1e26: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t330;
    *(uint8_t*)0x7fff001fed8e = t331;
    *(uint8_t*)0x7fff001fed8d = t332;
    *(uint8_t*)0x7fff001fed8c = t333;
    *(uint8_t*)0x7fff001fed8b = t334;
    *(uint8_t*)0x7fff001fed8a = t335;
    *(uint8_t*)0x7fff001fed89 = t336;
    *(uint64_t*)0x7fff001fed88 = v2999;

    // 0x142ae1e32: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3012;

    // 0x142ae1e3e: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t337;
    *(uint8_t*)0x7fff001fece6 = t338;
    *(uint8_t*)0x7fff001fece5 = t339;
    *(uint8_t*)0x7fff001fece4 = t340;
    *(uint8_t*)0x7fff001fece3 = t341;
    *(uint8_t*)0x7fff001fece2 = t342;
    *(uint8_t*)0x7fff001fece1 = t343;
    *(uint64_t*)0x7fff001fece0 = v3025;

    // 0x142ae1e4d: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t344;
    *(uint8_t*)0x7fff001fecde = t345;
    *(uint8_t*)0x7fff001fecdd = t346;
    *(uint8_t*)0x7fff001fecdc = t347;
    *(uint8_t*)0x7fff001fecdb = t348;
    *(uint8_t*)0x7fff001fecda = t349;
    *(uint8_t*)0x7fff001fecd9 = t350;
    *(uint64_t*)0x7fff001fecd8 = v3038;

    // 0x142ae1e5c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3051;

    // 0x142ae1e6b: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t351;
    *(uint8_t*)0x7fff001fecc6 = t352;
    *(uint8_t*)0x7fff001fecc5 = t353;
    *(uint8_t*)0x7fff001fecc4 = t354;
    *(uint8_t*)0x7fff001fecc3 = t355;
    *(uint8_t*)0x7fff001fecc2 = t356;
    *(uint8_t*)0x7fff001fecc1 = t357;
    *(uint64_t*)0x7fff001fecc0 = v3064;

    // 0x142ae1e7a: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3077;

    // 0x142ae1e89: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t358;
    *(uint8_t*)0x7fff001feca6 = t359;
    *(uint8_t*)0x7fff001feca5 = t360;
    *(uint8_t*)0x7fff001feca4 = t361;
    *(uint8_t*)0x7fff001feca3 = t362;
    *(uint8_t*)0x7fff001feca2 = t363;
    *(uint8_t*)0x7fff001feca1 = t364;
    *(uint64_t*)0x7fff001feca0 = v3090;

    // 0x142ae1e98: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t365;
    *(uint8_t*)0x7fff001fed76 = t366;
    *(uint8_t*)0x7fff001fed75 = t367;
    *(uint8_t*)0x7fff001fed74 = t368;
    *(uint8_t*)0x7fff001fed73 = t369;
    *(uint8_t*)0x7fff001fed72 = t370;
    *(uint8_t*)0x7fff001fed71 = t371;
    *(uint64_t*)0x7fff001fed70 = v3103;

    // 0x142ae1ea7: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3116;

    // 0x142ae1eb6: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3129;

    // 0x142ae1ec5: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3142;

    // 0x142ae1ed4: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t372;
    *(uint8_t*)0x7fff001fec86 = t373;
    *(uint8_t*)0x7fff001fec85 = t374;
    *(uint8_t*)0x7fff001fec84 = t375;
    *(uint8_t*)0x7fff001fec83 = t376;
    *(uint8_t*)0x7fff001fec82 = t377;
    *(uint8_t*)0x7fff001fec81 = t378;
    *(uint64_t*)0x7fff001fec80 = v3155;

    // 0x142ae1ee3: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3168;

    // 0x142ae1ef2: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3181;

    // 0x142ae1f07: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3196;

    // 0x142ae1f21: mov eax, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x142ae1f75: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xe4;
    *(uint8_t*)0x7fff001fedfe = 0x5f;
    *(uint8_t*)0x7fff001fedfd = 0xae;
    *(uint8_t*)0x7fff001fedfc = 0x3;
    *(uint8_t*)0x7fff001fedfb = 0xae;
    *(uint8_t*)0x7fff001fedfa = 0x4e;
    *(uint8_t*)0x7fff001fedf9 = 0xa9;
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x142ae1f80: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x142ae1ff4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3465;

    // 0x142ae201e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae2024: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x1;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x142ae202a: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x142ae2038: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3263;

    // 0x142ae2064: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3450;

    // 0x142ae2075: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae207f: mov dword ptr [rbp - 0xdc], r8d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x142ae20c8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae20ce: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x1;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x142ae20ee: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3765;

    // 0x142ae2124: shr eax, 0x1f
    *(bytes<0>*)<sym> = t380;

    // 0x142ae212e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t381;
    *(uint8_t*)0x7fff001fee06 = t382;
    *(uint8_t*)0x7fff001fee05 = t383;
    *(uint8_t*)0x7fff001fee04 = t384;
    *(uint8_t*)0x7fff001fee03 = t385;
    *(uint8_t*)0x7fff001fee02 = t386;
    *(uint8_t*)0x7fff001fee01 = t387;
    *(uint64_t*)0x7fff001fee00 = v3829;

    // 0x142ae21d4: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t388;
    *(uint8_t*)0x7fff001fedce = t389;
    *(uint8_t*)0x7fff001fedcd = t390;
    *(uint8_t*)0x7fff001fedcc = t391;
    *(uint8_t*)0x7fff001fedcb = t392;
    *(uint8_t*)0x7fff001fedca = t393;
    *(uint8_t*)0x7fff001fedc9 = t394;
    *(uint64_t*)0x7fff001fedc8 = v4047;

    // 0x142ae2225: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x142ae222f: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae2236: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x8452c5;

    // 0x142ae2275: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae2285: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae2292: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x1d4cccf;

    // 0x142ae22a3: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4377;

    // 0x142ae23e9: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x5f;
    *(uint8_t*)0x7fff001fecbe = 0xa3;
    *(uint8_t*)0x7fff001fecbd = 0xa9;
    *(uint8_t*)0x7fff001fecbc = 0x99;
    *(uint8_t*)0x7fff001fecbb = 0x9e;
    *(uint8_t*)0x7fff001fecba = 0x84;
    *(uint8_t*)0x7fff001fecb9 = 0x52;
    *(uint64_t*)0x7fff001fecb8 = v4434;

    // 0x142ae23f3: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0xa0;
    *(uint8_t*)0x7fff001fecb6 = 0x5c;
    *(uint8_t*)0x7fff001fecb5 = 0x56;
    *(uint8_t*)0x7fff001fecb4 = 0x66;
    *(uint8_t*)0x7fff001fecb3 = 0x61;
    *(uint8_t*)0x7fff001fecb2 = 0x7b;
    *(uint8_t*)0x7fff001fecb1 = 0xad;
    *(uint64_t*)0x7fff001fecb0 = v4733;

    // 0x142ae2409: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
    *(uint64_t*)0x7fff001fee20 = v4766;

    // 0x142ae2411: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t402;
    *(uint8_t*)0x7fff001fedbe = t403;
    *(uint8_t*)0x7fff001fedbd = t404;
    *(uint8_t*)0x7fff001fedbc = t405;
    *(uint8_t*)0x7fff001fedbb = t406;
    *(uint8_t*)0x7fff001fedba = t407;
    *(uint8_t*)0x7fff001fedb9 = t408;
    *(uint64_t*)0x7fff001fedb8 = v4781;

    // 0x142ae2431: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae2437: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142ae2479: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae2482: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4912;

    // 0x142ae2486: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142ae24cb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae24d2: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142ae24dc: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142ae24eb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5050;

    // 0x142ae255e: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t409;
    *(uint8_t*)0x7fff001fed96 = t410;
    *(uint8_t*)0x7fff001fed95 = t411;
    *(uint8_t*)0x7fff001fed94 = t412;
    *(uint8_t*)0x7fff001fed93 = t413;
    *(uint8_t*)0x7fff001fed92 = t414;
    *(uint8_t*)0x7fff001fed91 = t415;
    *(uint64_t*)0x7fff001fed90 = v5193;

    // 0x142ae25fc: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v5361;

    // 0x142ae2662: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x27;
    *(uint8_t*)0x7fff001fecd6 = 0xcb;
    *(uint8_t*)0x7fff001fecd5 = 0x4c;
    *(uint8_t*)0x7fff001fecd4 = 0x85;
    *(uint8_t*)0x7fff001fecd3 = 0x5c;
    *(uint8_t*)0x7fff001fecd2 = 0x89;
    *(uint8_t*)0x7fff001fecd1 = 0x47;
    *(uint64_t*)0x7fff001fecd0 = v5493;

    // 0x142ae268b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5544;

    // 0x142ae26d5: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5631;

    // 0x142ae26f6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5393;

    // 0x142ae2723: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v4758;

    // 0x142ae273d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xaec3ba169c68d499;

    // 0x142ae2743: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5763;

    // 0x142ae2758: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5780;

    // 0x142ae27a0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5870;

    // 0x142ae27e0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5943;

    // 0x142ae280b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6010;

    // 0x142ae2819: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xca;
    *(uint8_t*)0x7fff001fecf6 = 0x73;
    *(uint8_t*)0x7fff001fecf5 = 0xdd;
    *(uint8_t*)0x7fff001fecf4 = 0xe6;
    *(uint8_t*)0x7fff001fecf3 = 0x9c;
    *(uint8_t*)0x7fff001fecf2 = 0x43;
    *(uint8_t*)0x7fff001fecf1 = 0x1c;
    *(uint64_t*)0x7fff001fecf0 = v6039;

    // 0x142ae2835: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0xf6;
    *(uint8_t*)0x7fff001fecfe = 0xe0;
    *(uint8_t*)0x7fff001fecfd = 0x86;
    *(uint8_t*)0x7fff001fecfc = 0x81;
    *(uint8_t*)0x7fff001fecfb = 0x1c;
    *(uint8_t*)0x7fff001fecfa = 0x4f;
    *(uint8_t*)0x7fff001fecf9 = 0xec;
    *(uint64_t*)0x7fff001fecf8 = v6080;

    // 0x142ae2845: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v6057;

    // 0x142ae2860: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6142;

    // 0x142ae2877: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6170;

    // 0x142ae288e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6199;

    // 0x142ae2913: movzx ecx, cl
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x142ae2916: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t418;
    *(uint8_t*)0x7fff001fee26 = t419;
    *(uint8_t*)0x7fff001fee25 = t420;
    *(uint8_t*)0x7fff001fee24 = t421;
    *(uint8_t*)0x7fff001fee23 = t422;
    *(uint8_t*)0x7fff001fee22 = t423;
    *(uint8_t*)0x7fff001fee21 = t424;
    *(uint64_t*)0x7fff001fee20 = v6353;

    // 0x142ae292e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc3d9096d1cc8f0c1;

    // 0x142ae2938: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6394;

    // 0x142ae2978: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe15808602c52b4a6;

    // 0x142ae2983: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6479;

    // 0x142ae298d: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142ae2993: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6238;

    // 0x142ae29ce: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6551;

    // 0x142ae29f1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c73387d39a596c7;

    // 0x142ae29fa: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x142ae2a2c: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xf8;
    *(uint8_t*)0x7fff001fed96 = 0x1e;
    *(uint8_t*)0x7fff001fed95 = 0x5d;
    *(uint8_t*)0x7fff001fed94 = 0xea;
    *(uint8_t*)0x7fff001fed93 = 0x23;
    *(uint8_t*)0x7fff001fed92 = 0xb4;
    *(uint8_t*)0x7fff001fed91 = 0x38;
    *(uint64_t*)0x7fff001fed90 = v6677;

    // 0x142ae2a7f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6783;

    // 0x142ae2a8a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t425;
    *(uint8_t*)0x7fff001fedbe = t426;
    *(uint8_t*)0x7fff001fedbd = t427;
    *(uint8_t*)0x7fff001fedbc = t428;
    *(uint8_t*)0x7fff001fedbb = t429;
    *(uint8_t*)0x7fff001fedba = t430;
    *(uint8_t*)0x7fff001fedb9 = t431;
    *(uint64_t*)0x7fff001fedb8 = v6805;

    // 0x142ae2a9b: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6828;

    // 0x142ae2ae0: mov r12d, ecx
    *(bytes<0>*)<sym> = t432;

    // 0x142ae2ae3: and r12d, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x142ae2aec: mov eax, ecx
    *(bytes<0>*)<sym> = t432;

    // 0x142ae2aee: and eax, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x142ae2af1: add eax, eax
    *(bytes<0>*)<sym> = t435;

    // 0x142ae2af3: add r14d, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x142ae2af6: and r14d, r13d
    *(bytes<0>*)<sym> = t437;

    // 0x142ae2af9: neg eax
    *(bytes<0>*)<sym> = t438;

    // 0x142ae2afb: lea edi, [rcx + rax]
    *(bytes<0>*)<sym> = t439;

    // 0x142ae2afe: add edi, 0x2cc8bd
    *(bytes<0>*)<sym> = t440;

    // 0x142ae2b04: and edi, r13d
    *(bytes<0>*)<sym> = t441;

    // 0x142ae2b0e: mov ebx, esi
    *(bytes<0>*)<sym> = t442;

    // 0x142ae2b10: and ebx, r13d
    *(bytes<0>*)<sym> = t443;

    // 0x142ae2b1a: and eax, 0xfff23582
    *(bytes<0>*)<sym> = t444;

    // 0x142ae2b21: cmp edi, r14d
    *(bytes<0>*)<sym> = t445;

    // 0x142ae2b27: cmp r14d, r12d
    *(bytes<0>*)<sym> = t446;

    // 0x142ae2b2a: adc esi, 0xfff91ac1
    *(bytes<0>*)<sym> = t447;

    // 0x142ae2b33: sub r14d, eax
    *(bytes<0>*)<sym> = t448;

    // 0x142ae2b36: sub r14d, edx
    *(bytes<0>*)<sym> = t449;

    // 0x142ae2b43: and r12d, r13d
    *(bytes<0>*)<sym> = t450;

    // 0x142ae2b46: and esi, r13d
    *(bytes<0>*)<sym> = t451;

    // 0x142ae2b57: and r14d, 0x47b3
    *(bytes<0>*)<sym> = t452;

    // 0x142ae2b60: cmp r12d, esi
    *(bytes<0>*)<sym> = t453;

    // 0x142ae2b66: or eax, edx
    *(bytes<0>*)<sym> = t454;

    // 0x142ae2b68: neg eax
    *(bytes<0>*)<sym> = t455;

    // 0x142ae2b6d: test eax, 0xffffff
    *(bytes<0>*)<sym> = t456;

    // 0x142ae2b76: and r12d, edx
    *(bytes<0>*)<sym> = t457;

    // 0x142ae2b79: or r12d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x142ae2b7c: add r12d, r14d
    *(bytes<0>*)<sym> = t459;

    // 0x142ae2b7f: cmp esi, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x142ae2b86: sub r13d, r12d
    *(bytes<0>*)<sym> = t461;

    // 0x142ae2b96: add r13d, 0xffffa3d9
    *(bytes<0>*)<sym> = t462;

    // 0x142ae2ba4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t463;
    *(uint8_t*)0x7fff001fed9e = t464;
    *(uint8_t*)0x7fff001fed9d = t465;
    *(uint8_t*)0x7fff001fed9c = t466;
    *(uint8_t*)0x7fff001fed9b = t467;
    *(uint8_t*)0x7fff001fed9a = t468;
    *(uint8_t*)0x7fff001fed99 = t469;
    *(uint64_t*)0x7fff001fed98 = v7258;

    // 0x142ae2c3f: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t470;
    *(uint8_t*)0x7fff001feda6 = t471;
    *(uint8_t*)0x7fff001feda5 = t472;
    *(uint8_t*)0x7fff001feda4 = t473;
    *(uint8_t*)0x7fff001feda3 = t474;
    *(uint8_t*)0x7fff001feda2 = t475;
    *(uint8_t*)0x7fff001feda1 = t476;
    *(uint64_t*)0x7fff001feda0 = v7510;

    // 0x142ae2c71: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xaa;
    *(uint8_t*)0x7fff001fed36 = 0x19;
    *(uint8_t*)0x7fff001fed35 = 0xca;
    *(uint8_t*)0x7fff001fed34 = 0x39;
    *(uint8_t*)0x7fff001fed33 = 0x77;
    *(uint8_t*)0x7fff001fed32 = 0x77;
    *(uint8_t*)0x7fff001fed31 = 0x3f;
    *(uint64_t*)0x7fff001fed30 = v7558;

    // 0x142ae2cb5: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7625;

    // 0x142ae2d11: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t477;
    *(uint8_t*)0x7fff001fed8e = t478;
    *(uint8_t*)0x7fff001fed8d = t479;
    *(uint8_t*)0x7fff001fed8c = t480;
    *(uint8_t*)0x7fff001fed8b = t481;
    *(uint8_t*)0x7fff001fed8a = t482;
    *(uint8_t*)0x7fff001fed89 = t483;
    *(uint64_t*)0x7fff001fed88 = v7790;

    // 0x142ae2d21: movzx eax, al
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x142ae2d4d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t486;
    *(uint8_t*)0x7fff001fed86 = t487;
    *(uint8_t*)0x7fff001fed85 = t488;
    *(uint8_t*)0x7fff001fed84 = t489;
    *(uint8_t*)0x7fff001fed83 = t490;
    *(uint8_t*)0x7fff001fed82 = t491;
    *(uint8_t*)0x7fff001fed81 = t492;
    *(uint64_t*)0x7fff001fed80 = v7854;

    // 0x142ae2d98: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7654;

    // 0x142ae2eb8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8326;

    // 0x142ae2edc: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x142ae2ef2: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x142ae2f01: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x142ae2f0b: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x142ae2f19: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t493;
    *(uint8_t*)0x7fff001fee46 = t494;
    *(uint8_t*)0x7fff001fee45 = t495;
    *(uint8_t*)0x7fff001fee44 = t496;
    *(uint8_t*)0x7fff001fee43 = t497;
    *(uint8_t*)0x7fff001fee42 = t498;
    *(uint8_t*)0x7fff001fee41 = t499;
    *(uint64_t*)0x7fff001fee40 = v8488;

    // 0x142ae2f23: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v8501;

    // 0x142ae2f2e: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t507;
    *(uint8_t*)0x7fff001fee76 = t508;
    *(uint8_t*)0x7fff001fee75 = t509;
    *(uint8_t*)0x7fff001fee74 = t510;
    *(uint8_t*)0x7fff001fee73 = t511;
    *(uint8_t*)0x7fff001fee72 = t512;
    *(uint8_t*)0x7fff001fee71 = t513;
    *(uint64_t*)0x7fff001fee70 = v8514;

    // 0x142ae2f39: mov qword ptr [rdx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t514;
    *(uint8_t*)0x7fff001fee8e = t515;
    *(uint8_t*)0x7fff001fee8d = t516;
    *(uint8_t*)0x7fff001fee8c = t517;
    *(uint8_t*)0x7fff001fee8b = t518;
    *(uint8_t*)0x7fff001fee8a = t519;
    *(uint8_t*)0x7fff001fee89 = t520;
    *(uint64_t*)0x7fff001fee88 = v8527;

    // 0x142ae2f3d: mov qword ptr [rdx + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t521;
    *(uint8_t*)0x7fff001fee96 = t522;
    *(uint8_t*)0x7fff001fee95 = t523;
    *(uint8_t*)0x7fff001fee94 = t524;
    *(uint8_t*)0x7fff001fee93 = t525;
    *(uint8_t*)0x7fff001fee92 = t526;
    *(uint8_t*)0x7fff001fee91 = t527;
    *(uint64_t*)0x7fff001fee90 = v8032;

    // 0x142ae2f41: mov qword ptr [rdx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t528;
    *(uint8_t*)0x7fff001feece = t529;
    *(uint8_t*)0x7fff001feecd = t530;
    *(uint8_t*)0x7fff001feecc = t531;
    *(uint8_t*)0x7fff001feecb = t532;
    *(uint8_t*)0x7fff001feeca = t533;
    *(uint8_t*)0x7fff001feec9 = t534;
    *(uint64_t*)0x7fff001feec8 = v8222;

    // 0x142ae2faa: mov qword ptr [rdx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t535;
    *(uint8_t*)0x7fff001fef2e = t536;
    *(uint8_t*)0x7fff001fef2d = t537;
    *(uint8_t*)0x7fff001fef2c = t538;
    *(uint8_t*)0x7fff001fef2b = t539;
    *(uint8_t*)0x7fff001fef2a = t540;
    *(uint8_t*)0x7fff001fef29 = t541;
    *(uint64_t*)0x7fff001fef28 = v8685;

    // 0x142ae3094: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t542;
    *(uint8_t*)0x7fff001fef36 = t543;
    *(uint8_t*)0x7fff001fef35 = t544;
    *(uint8_t*)0x7fff001fef34 = t545;
    *(uint8_t*)0x7fff001fef33 = t546;
    *(uint8_t*)0x7fff001fef32 = t547;
    *(uint8_t*)0x7fff001fef31 = t548;
    *(uint64_t*)0x7fff001fef30 = v8954;

    // 0x142ae3115: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t549;
    *(uint8_t*)0x7fff001fef3e = t550;
    *(uint8_t*)0x7fff001fef3d = t551;
    *(uint8_t*)0x7fff001fef3c = t552;
    *(uint8_t*)0x7fff001fef3b = t553;
    *(uint8_t*)0x7fff001fef3a = t554;
    *(uint8_t*)0x7fff001fef39 = t555;
    *(uint64_t*)0x7fff001fef38 = v9106;

    // 0x142ae31a8: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
    *(uint64_t*)0x7fff001fef60 = v9315;

    // 0x142ae32b7: mov qword ptr [r12 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9448;

    // 0x142ae32de: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9640;

    // 0x142ae32e6: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9653;

    // 0x142ae338a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t563;
    *(uint8_t*)0x7fff001fefb6 = t564;
    *(uint8_t*)0x7fff001fefb5 = t565;
    *(uint8_t*)0x7fff001fefb4 = t566;
    *(uint8_t*)0x7fff001fefb3 = t567;
    *(uint8_t*)0x7fff001fefb2 = t568;
    *(uint8_t*)0x7fff001fefb1 = t569;
    *(uint64_t*)0x7fff001fefb0 = v9887;

    // 0x142ae33f2: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9959;

    // 0x142ae33fa: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9978;

    // 0x142ae348c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t570;
    *(uint8_t*)0x7fff001fefde = t571;
    *(uint8_t*)0x7fff001fefdd = t572;
    *(uint8_t*)0x7fff001fefdc = t573;
    *(uint8_t*)0x7fff001fefdb = t574;
    *(uint8_t*)0x7fff001fefda = t575;
    *(uint8_t*)0x7fff001fefd9 = t576;
    *(uint64_t*)0x7fff001fefd8 = v10140;

    // 0x142ae34a8: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10169;

    // 0x1403e1aeb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e1af0;

    // 0x1403e1af8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e1afc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t577;
    *(uint8_t*)0x7fff001feff6 = t578;
    *(uint8_t*)0x7fff001feff5 = t579;
    *(uint8_t*)0x7fff001feff4 = t580;
    *(uint8_t*)0x7fff001feff3 = t581;
    *(uint8_t*)0x7fff001feff2 = t582;
    *(uint8_t*)0x7fff001feff1 = t583;
    *(uint64_t*)0x7fff001feff0 = v10428;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t584;
    *(uint8_t*)0x7fff001fefee = t585;
    *(uint8_t*)0x7fff001fefed = t586;
    *(uint8_t*)0x7fff001fefec = t587;
    *(uint8_t*)0x7fff001fefeb = t588;
    *(uint8_t*)0x7fff001fefea = t589;
    *(uint8_t*)0x7fff001fefe9 = t590;
    *(uint64_t*)0x7fff001fefe8 = v10436;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v10468;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefde = t599;
    *(uint8_t*)0x7fff001fefdd = t600;
    *(uint8_t*)0x7fff001fefdc = t601;
    *(uint8_t*)0x7fff001fefdb = t602;
    *(uint8_t*)0x7fff001fefda = t603;
    *(uint8_t*)0x7fff001fefd9 = t604;
    *(uint64_t*)0x7fff001fefd8 = v10466;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;
```
