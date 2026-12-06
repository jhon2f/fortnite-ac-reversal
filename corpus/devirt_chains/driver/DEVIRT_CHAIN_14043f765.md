# Devirtualized pseudocode — chain driver_14043f765

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043f765` |
| seed | `0x3b6d995f9160b178` |
| insns_emulated | `4000` |
| expected_insns | `1951` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2554e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1840 |
| raw mem_writes | 5817 |
| stmts after lifting | 3837 |
| constant-only writes before fold | 2226 |
| constant-only writes after fold  | 2226 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 1541 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25550
```

## CSE common sub-expressions

```
    t1 = (v2893 - v2792)
    t2 = (v2905 - v2798)
    t3 = (v2915 + v2907)
    t4 = (v2798 + v2792)
    t5 = (v2929 + v2925)
    t6 = (v2975 + v2967)
    t7 = (v2967 + v2057)
    t8 = (v3158 - v3151)
    t9 = (v3168 + v3160)
   t10 = (v3151 + v2792)
   t11 = (v3193 + v3178)
   t12 = (v2897 - v3211)
   t13 = (v3226 + v3218)
   t14 = (v3211 + v2792)
   t15 = (v3240 + v3236)
   t16 = (v4799 ^ v4797)
   t17 = (v4801 * v4797)
   t18 = (v4812 >> 0x3c)
   t19 = (v4821 >> 0x20)
   t20 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t21 = (v4830 ^ v4808)
   t22 = (v4846 ^ v4844)
   t23 = (v4848 * v4844)
   t24 = (v4859 >> 0x3c)
   t25 = (v4868 >> 0x20)
   t26 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
   t27 = (v4837 * v4797)
   t28 = (v4877 ^ v4855)
   t29 = (v4888 * v4844)
   t30 = (v4895 ^ v4884)
   t31 = (v4908 ^ v4906)
   t32 = (v4910 * v4906)
   t33 = (v4921 >> 0x3c)
   t34 = (v4930 >> 0x20)
   t35 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
   t36 = (v4946 ^ v4899)
   t37 = (v4939 ^ v4917)
   t38 = (v4955 * v4906)
   t39 = (v4962 ^ v4884)
   t40 = (v4973 ^ v4966)
   t41 = (v4975 | v4948)
   t42 = (v4991 ^ v4989)
   t43 = (v4993 * v4989)
   t44 = (v5004 >> 0x3c)
   t45 = (v5013 >> 0x20)
   t46 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t47 = (v5022 ^ v5000)
   t48 = (v5029 * v4989)
   t49 = (v5036 ^ v4884)
   t50 = (v5047 ^ v5040)
   t51 = (v5049 | v4982)
   t52 = concat(0x0, ((v5110 == 1) ? 0x1 : 0x0))
   t53 = (v5138 ^ v5136)
   t54 = (v5140 * v5136)
   t55 = (v5151 >> 0x3c)
   t56 = (v5160 >> 0x20)
   t57 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t58 = (v5169 ^ v5147)
   t59 = (v5176 * v5136)
   t60 = (v5183 ^ v4884)
   t61 = (v5236 + v5228)
   t62 = (v5784 & v5780)
   t63 = (v5786 + v5786)
   t64 = (v5780 + v5782)
   t65 = (v5801 - v5793)
   t66 = (v5821 & v5819)
   t67 = (v5809 & v5819)
   t68 = (v5811 & v5819)
   t69 = (v5887 ^ v3097)
   t70 = (v5889 - v5907)
   t71 = (v5951 >> 0x22)
   t72 = (v5960 >> 0x21)
   t73 = zext<?>(v5969)
   t74 = concat(0x0, (((~(v5986) & ~(v5990)) == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5994)
   t76 = zext<?>(v6010)
   t77 = zext<?>(v6019)
   t78 = zext<?>(v6028)
   t79 = (v6029 << 0x22)
   t80 = (v5837 - v5943)
   t81 = (v6044 + v6037)
   t82 = (v6064 - v5943)
   t83 = (v6262 + v6203)
   t84 = (v6307 - v2792)
   t85 = (v6309 - v6289)
   t86 = (v6325 + v6317)
   t87 = (v6327 + v4737)
   t88 = (v6317 + v5187)
   t89 = (v6365 + v6357)
   t90 = (v6524 - v6522)
   t91 = (v6540 - v6522)
   t92 = (v6567 + v6557)
   t93 = (v6788 - v6790)
   t94 = (v6781 - v6790)
   t95 = (v6804 - v6800)
   t96 = (v6820 + v6812)
   t97 = (v6800 + v6790)
   t98 = (v6792 - v6800)
   t99 = (v6887 + v6203)
  t100 = (v6919 - v6917)
  t101 = (v6203 - v6917)
  t102 = (v7002 + v2792)
  t103 = (v7022 + v7020)
  t104 = (v7519 - v7412)
  t105 = (v7540 - v7418)
  t106 = (v7550 + v7542)
  t107 = (v7418 + v7412)
  t108 = (v7588 + v7571)
  t109 = zext<?>(v7688)
  t110 = (v8279 - v8225)
  t111 = (v8289 + v8281)
  t112 = concat(extract<63:8>(v8281), 0x1)
  t113 = (v8225 + v8314)
  t114 = (v8316 + v8310)
  t115 = (v8341 - v8334)
  t116 = (v8351 + v8343)
  t117 = (v8334 + v8314)
  t118 = (v8365 + v8361)
  t119 = (v7532 - v8462)
  t120 = (v8488 + v8480)
  t121 = (v8847 + v7412)
  t122 = (v8849 + v8462)
  t123 = zext<?>(v10484)
  t124 = (v10933 & v10935)
  t125 = (v10937 + v10937)
  t126 = (v10952 + v10935)
  t127 = (v10954 - v10944)
  t128 = (v10999 & v10997)
  t129 = (v10962 & v10997)
  t130 = (v11015 >> 0x2a)
  t131 = (v10935 >> 0x29)
  t132 = zext<?>(v11031)
  t133 = zext<?>(v11047)
  t134 = (v10964 & v10997)
  t135 = zext<?>(v11071)
  t136 = zext<?>(v11080)
  t137 = (v11081 << 0x2a)
  t138 = (v11096 + v11089)
  t139 = (v11234 - v11124)
  t140 = (v11271 - v11273)
  t141 = (v11275 - v11262)
  t142 = (v11262 + v11273)
  t143 = (v11273 - v11252)
  t144 = (v11317 + v11309)
  t145 = (v11336 - v11252)
  t146 = (v11338 + v11329)
  t147 = (v11379 + v11371)
  t148 = (v11471 + v11283)
  t149 = (v11293 - v11508)
  t150 = (v11520 + v11512)
  t151 = (v11473 - v11508)
  t152 = (v11301 + v11508)
  t153 = (v11566 + v11558)
  t154 = (v11644 & v11642)
  t155 = (v11632 & v11642)
  t156 = (v11669 >> 0x27)
  t157 = zext<?>(v11680)
  t158 = zext<?>(v11696)
  t159 = zext<?>(v11720)
  t160 = (v11721 << 0x27)
  t161 = zext<?>(v11745)
  t162 = zext<?>(v11753)
  t163 = zext<?>(v11777)
  t164 = (v11810 >> 0x1a)
  t165 = zext<?>(v11819)
  t166 = zext<?>(v11822)
  t167 = concat(0x0, (((~(v11839) & ~(v11843)) == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, (((~(v11856) & ~(v11860)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v11864)
  t170 = zext<?>(v11875)
  t171 = zext<?>(v11883)
  t172 = zext<?>(v11892)
  t173 = zext<?>(v11901)
  t174 = (v11893 << 0x1a)
  t175 = (v11621 >> 0x34)
  t176 = zext<?>(v11939)
  t177 = concat(0x0, (((~(v11956) & ~(v11960)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v11964)
  t179 = concat(0x0, ((v11985 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v11989)
  t181 = zext<?>(v11997)
  t182 = concat(0x0, (((~(v12014) & ~(v12018)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v12062)
  t184 = zext<?>(v12071)
  t185 = concat(0x0, ((v12092 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v12096)
  t187 = zext<?>(v12104)
  t188 = zext<?>(v12112)
  t189 = zext<?>(v12121)
  t190 = zext<?>(v12130)
  t191 = zext<?>(v12139)
  t192 = (v12148 & v11916)
  t193 = (v12140 << 0x34)
  t194 = (v12150 - v11736)
  t195 = (v12164 + v12157)
  t196 = (v12186 - v11736)
  t197 = zext<?>(v12320)
  t198 = extract<63:0>(v10484)
  t199 = -(v12323)
  t200 = extract<63:0>(v12320)
  t201 = -((v12335 + zext<?>(v12329)))
  t202 = concat(extract<63:8>(v11916), 0x0)
  t203 = concat(extract<63:8>(v11916), 0x1)
  t204 = concat(extract<63:8>(v12451), 0x1)
  t205 = extract<127:64>(zext<?>(v12327))
  t206 = (v12513 | v12518)
  t207 = (v12517 + v12323)
  t208 = ((v12522 + v12335) + zext<?>(v12531))
  t209 = zext<?>(v13090)
  t210 = (v13177 * v13175)
  t211 = (v13183 >> 0x20)
  t212 = (v13192 >> 0x3c)
  t213 = (v13185 >> (zext<64>(extract<7:0>(v13194)) & 0x3f))
  t214 = (v13201 ^ v13179)
  t215 = (v13210 * v13175)
  t216 = (v13217 ^ v13171)
  t217 = (v13242 * v13221)
  t218 = -(v13244)
  t219 = (v13260 * v13221)
  t220 = (v13266 ^ v13171)
  t221 = (v13268 ^ v13262)
  t222 = (v13282 * v13221)
  t223 = (v13288 - v13284)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2054)
  t239 = extract<55:48>(v2054)
  t240 = extract<47:40>(v2054)
  t241 = extract<39:32>(v2054)
  t242 = extract<31:24>(v2054)
  t243 = extract<23:16>(v2054)
  t244 = extract<15:8>(v2054)
  t245 = extract<63:56>(v2058)
  t246 = extract<55:48>(v2058)
  t247 = extract<47:40>(v2058)
  t248 = extract<39:32>(v2058)
  t249 = extract<31:24>(v2058)
  t250 = extract<23:16>(v2058)
  t251 = extract<15:8>(v2058)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2053)
  t267 = extract<55:48>(v2053)
  t268 = extract<47:40>(v2053)
  t269 = extract<39:32>(v2053)
  t270 = extract<31:24>(v2053)
  t271 = extract<23:16>(v2053)
  t272 = extract<15:8>(v2053)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2057)
  t281 = extract<55:48>(v2057)
  t282 = extract<47:40>(v2057)
  t283 = extract<39:32>(v2057)
  t284 = extract<31:24>(v2057)
  t285 = extract<23:16>(v2057)
  t286 = extract<15:8>(v2057)
  t287 = extract<63:56>(v2403)
  t288 = extract<55:48>(v2403)
  t289 = extract<47:40>(v2403)
  t290 = extract<39:32>(v2403)
  t291 = extract<31:24>(v2403)
  t292 = extract<23:16>(v2403)
  t293 = extract<15:8>(v2403)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v2977)
  t309 = extract<55:48>(v2977)
  t310 = extract<47:40>(v2977)
  t311 = extract<39:32>(v2977)
  t312 = extract<31:24>(v2977)
  t313 = extract<23:16>(v2977)
  t314 = extract<15:8>(v2977)
  t315 = extract<63:56>(v2996)
  t316 = extract<55:48>(v2996)
  t317 = extract<47:40>(v2996)
  t318 = extract<39:32>(v2996)
  t319 = extract<31:24>(v2996)
  t320 = extract<23:16>(v2996)
  t321 = extract<15:8>(v2996)
  t322 = extract<63:56>(v3028)
  t323 = extract<55:48>(v3028)
  t324 = extract<47:40>(v3028)
  t325 = extract<39:32>(v3028)
  t326 = extract<31:24>(v3028)
  t327 = extract<23:16>(v3028)
  t328 = extract<15:8>(v3028)
  t329 = extract<63:56>(v3054)
  t330 = extract<55:48>(v3054)
  t331 = extract<47:40>(v3054)
  t332 = extract<39:32>(v3054)
  t333 = extract<31:24>(v3054)
  t334 = extract<23:16>(v3054)
  t335 = extract<15:8>(v3054)
  t336 = extract<63:56>(v3097)
  t337 = extract<55:48>(v3097)
  t338 = extract<47:40>(v3097)
  t339 = extract<39:32>(v3097)
  t340 = extract<31:24>(v3097)
  t341 = extract<23:16>(v3097)
  t342 = extract<15:8>(v3097)
  t343 = extract<63:56>(v3110)
  t344 = extract<55:48>(v3110)
  t345 = extract<47:40>(v3110)
  t346 = extract<39:32>(v3110)
  t347 = extract<31:24>(v3110)
  t348 = extract<23:16>(v3110)
  t349 = extract<15:8>(v3110)
  t350 = extract<63:56>(v3123)
  t351 = extract<55:48>(v3123)
  t352 = extract<47:40>(v3123)
  t353 = extract<39:32>(v3123)
  t354 = extract<31:24>(v3123)
  t355 = extract<23:16>(v3123)
  t356 = extract<15:8>(v3123)
  t357 = extract<63:56>(v2792)
  t358 = extract<55:48>(v2792)
  t359 = extract<47:40>(v2792)
  t360 = extract<39:32>(v2792)
  t361 = extract<31:24>(v2792)
  t362 = extract<23:16>(v2792)
  t363 = extract<15:8>(v2792)
  t364 = extract<63:56>(v4259)
  t365 = extract<55:48>(v4259)
  t366 = extract<47:40>(v4259)
  t367 = extract<39:32>(v4259)
  t368 = extract<31:24>(v4259)
  t369 = extract<23:16>(v4259)
  t370 = extract<15:8>(v4259)
  t371 = extract<63:56>(v5187)
  t372 = extract<55:48>(v5187)
  t373 = extract<47:40>(v5187)
  t374 = extract<39:32>(v5187)
  t375 = extract<31:24>(v5187)
  t376 = extract<23:16>(v5187)
  t377 = extract<15:8>(v5187)
  t378 = extract<63:56>(v5494)
  t379 = extract<55:48>(v5494)
  t380 = extract<47:40>(v5494)
  t381 = extract<39:32>(v5494)
  t382 = extract<31:24>(v5494)
  t383 = extract<23:16>(v5494)
  t384 = extract<15:8>(v5494)
  t385 = extract<63:56>(v5889)
  t386 = extract<55:48>(v5889)
  t387 = extract<47:40>(v5889)
  t388 = extract<39:32>(v5889)
  t389 = extract<31:24>(v5889)
  t390 = extract<23:16>(v5889)
  t391 = extract<15:8>(v5889)
  t392 = (extract<31:0>(v5962) & 0x147d79e)
  t393 = (v5837 - v5830)
  t394 = (extract<31:0>(v5992) | v5969)
  t395 = (v5830 - v5823)
  t396 = (extract<31:0>(v5953) + zext<?>(v6004))
  t397 = (v6010 - v5994)
  t398 = (v6019 + 0x20a3ebcf)
  t399 = extract<63:56>(v6167)
  t400 = extract<55:48>(v6167)
  t401 = extract<47:40>(v6167)
  t402 = extract<39:32>(v6167)
  t403 = extract<31:24>(v6167)
  t404 = extract<23:16>(v6167)
  t405 = extract<15:8>(v6167)
  t406 = extract<63:56>(v6266)
  t407 = extract<55:48>(v6266)
  t408 = extract<47:40>(v6266)
  t409 = extract<39:32>(v6266)
  t410 = extract<31:24>(v6266)
  t411 = extract<23:16>(v6266)
  t412 = extract<15:8>(v6266)
  t413 = extract<63:56>(v6613)
  t414 = extract<55:48>(v6613)
  t415 = extract<47:40>(v6613)
  t416 = extract<39:32>(v6613)
  t417 = extract<31:24>(v6613)
  t418 = extract<23:16>(v6613)
  t419 = extract<15:8>(v6613)
  t420 = extract<63:56>(v6866)
  t421 = extract<55:48>(v6866)
  t422 = extract<47:40>(v6866)
  t423 = extract<39:32>(v6866)
  t424 = extract<31:24>(v6866)
  t425 = extract<23:16>(v6866)
  t426 = extract<15:8>(v6866)
  t427 = extract<63:56>(v6891)
  t428 = extract<55:48>(v6891)
  t429 = extract<47:40>(v6891)
  t430 = extract<39:32>(v6891)
  t431 = extract<31:24>(v6891)
  t432 = extract<23:16>(v6891)
  t433 = extract<15:8>(v6891)
  t434 = extract<63:56>(v6983)
  t435 = extract<55:48>(v6983)
  t436 = extract<47:40>(v6983)
  t437 = extract<39:32>(v6983)
  t438 = extract<31:24>(v6983)
  t439 = extract<23:16>(v6983)
  t440 = extract<15:8>(v6983)
  t441 = extract<63:56>(v7032)
  t442 = extract<55:48>(v7032)
  t443 = extract<47:40>(v7032)
  t444 = extract<39:32>(v7032)
  t445 = extract<31:24>(v7032)
  t446 = extract<23:16>(v7032)
  t447 = extract<15:8>(v7032)
  t448 = extract<63:56>(v7399)
  t449 = extract<55:48>(v7399)
  t450 = extract<47:40>(v7399)
  t451 = extract<39:32>(v7399)
  t452 = extract<31:24>(v7399)
  t453 = extract<23:16>(v7399)
  t454 = extract<15:8>(v7399)
  t455 = extract<63:56>(v7412)
  t456 = extract<55:48>(v7412)
  t457 = extract<47:40>(v7412)
  t458 = extract<39:32>(v7412)
  t459 = extract<31:24>(v7412)
  t460 = extract<23:16>(v7412)
  t461 = extract<15:8>(v7412)
  t462 = extract<63:56>(v7575)
  t463 = extract<55:48>(v7575)
  t464 = extract<47:40>(v7575)
  t465 = extract<39:32>(v7575)
  t466 = extract<31:24>(v7575)
  t467 = extract<23:16>(v7575)
  t468 = extract<15:8>(v7575)
  t469 = extract<63:56>(v7619)
  t470 = extract<55:48>(v7619)
  t471 = extract<47:40>(v7619)
  t472 = extract<39:32>(v7619)
  t473 = extract<31:24>(v7619)
  t474 = extract<23:16>(v7619)
  t475 = extract<15:8>(v7619)
  t476 = extract<63:56>(v7632)
  t477 = extract<55:48>(v7632)
  t478 = extract<47:40>(v7632)
  t479 = extract<39:32>(v7632)
  t480 = extract<31:24>(v7632)
  t481 = extract<23:16>(v7632)
  t482 = extract<15:8>(v7632)
  t483 = extract<63:56>(v7660)
  t484 = extract<55:48>(v7660)
  t485 = extract<47:40>(v7660)
  t486 = extract<39:32>(v7660)
  t487 = extract<31:24>(v7660)
  t488 = extract<23:16>(v7660)
  t489 = extract<15:8>(v7660)
  t490 = extract<63:56>(v7675)
  t491 = extract<55:48>(v7675)
  t492 = extract<47:40>(v7675)
  t493 = extract<39:32>(v7675)
  t494 = extract<31:24>(v7675)
  t495 = extract<23:16>(v7675)
  t496 = extract<15:8>(v7675)
  t497 = extract<31:0>(v6891)
  t498 = extract<63:56>(v7724)
  t499 = extract<55:48>(v7724)
  t500 = extract<47:40>(v7724)
  t501 = extract<39:32>(v7724)
  t502 = extract<31:24>(v7724)
  t503 = extract<23:16>(v7724)
  t504 = extract<15:8>(v7724)
  t505 = extract<63:56>(v8373)
  t506 = extract<55:48>(v8373)
  t507 = extract<47:40>(v8373)
  t508 = extract<39:32>(v8373)
  t509 = extract<31:24>(v8373)
  t510 = extract<23:16>(v8373)
  t511 = extract<15:8>(v8373)
  t512 = extract<63:56>(v8498)
  t513 = extract<55:48>(v8498)
  t514 = extract<47:40>(v8498)
  t515 = extract<39:32>(v8498)
  t516 = extract<31:24>(v8498)
  t517 = extract<23:16>(v8498)
  t518 = extract<15:8>(v8498)
  t519 = extract<63:56>(v8857)
  t520 = extract<55:48>(v8857)
  t521 = extract<47:40>(v8857)
  t522 = extract<39:32>(v8857)
  t523 = extract<31:24>(v8857)
  t524 = extract<23:16>(v8857)
  t525 = extract<15:8>(v8857)
  t526 = concat(v8967, v8968, v8969, v8970, v8971, v8972, v8973, v8974, v8975, v8976, v8977, v8978, v9698, v9699, v9700, v9701)
  t527 = (extract<31:0>(v11024) & 0x24d5a7)
  t528 = (v11008 - v11001)
  t529 = (extract<31:0>(v11017) + zext<?>(v11041))
  t530 = (v11008 - v11056)
  t531 = (v11047 - (v11031 + zext<?>(v11065)))
  t532 = (v11071 + 0x126ad3)
  t533 = extract<63:56>(v11452)
  t534 = extract<55:48>(v11452)
  t535 = extract<47:40>(v11452)
  t536 = extract<39:32>(v11452)
  t537 = extract<31:24>(v11452)
  t538 = extract<23:16>(v11452)
  t539 = extract<15:8>(v11452)
  t540 = extract<63:56>(v11598)
  t541 = extract<55:48>(v11598)
  t542 = extract<47:40>(v11598)
  t543 = extract<39:32>(v11598)
  t544 = extract<31:24>(v11598)
  t545 = extract<23:16>(v11598)
  t546 = extract<15:8>(v11598)
  t547 = extract<31:0>(v11671)
  t548 = (v11653 - v11646)
  t549 = (extract<31:0>(v11671) + zext<?>(v11690))
  t550 = (v11696 - (v11680 + zext<?>(v11714)))
  t551 = extract<31:0>(v11621)
  t552 = (v11753 & 0x3ffffff)
  t553 = extract<31:0>(v11812)
  t554 = -(v11777)
  t555 = (v11819 + extract<31:0>(v11845))
  t556 = (v11864 & 0x3ffffff)
  t557 = (v11864 - v11822)
  t558 = (v11883 - extract<31:0>(v11862))
  t559 = (0x3ffffff & v11892)
  t560 = extract<31:0>(v11923)
  t561 = -(v11875)
  t562 = (extract<31:0>(v11812) + extract<31:0>(v11845))
  t563 = (v11964 & 0x3ffffff)
  t564 = (extract<31:0>(v11987) & extract<31:0>(v11845))
  t565 = (v11989 | extract<31:0>(v11962))
  t566 = (v11901 - v11875)
  t567 = (v11822 + extract<31:0>(v11862))
  t568 = -(v12062)
  t569 = (v12071 & 0x3ffffff)
  t570 = (extract<31:0>(v12094) & extract<31:0>(v11862))
  t571 = (v12096 | extract<31:0>(v12043))
  t572 = (v12104 + v11939)
  t573 = (v12121 + v11997)
  t574 = (v12130 - v12112)
  t575 = concat(extract<31:0>((v10484 >> 0x60)), extract<31:0>((v10484 >> 0x40)), extract<31:0>((v10484 >> 0x60)), extract<31:0>((v10484 >> 0x40)))
  t576 = extract<63:56>(v12438)
  t577 = extract<55:48>(v12438)
  t578 = extract<47:40>(v12438)
  t579 = extract<39:32>(v12438)
  t580 = extract<31:24>(v12438)
  t581 = extract<23:16>(v12438)
  t582 = extract<15:8>(v12438)
  t583 = extract<63:56>(v12451)
  t584 = extract<55:48>(v12451)
  t585 = extract<47:40>(v12451)
  t586 = extract<39:32>(v12451)
  t587 = extract<31:24>(v12451)
  t588 = extract<23:16>(v12451)
  t589 = extract<15:8>(v12451)
  t590 = extract<63:56>(v12230)
  t591 = extract<55:48>(v12230)
  t592 = extract<47:40>(v12230)
  t593 = extract<39:32>(v12230)
  t594 = extract<31:24>(v12230)
  t595 = extract<23:16>(v12230)
  t596 = extract<15:8>(v12230)
  t597 = extract<63:56>(v12529)
  t598 = extract<55:48>(v12529)
  t599 = extract<47:40>(v12529)
  t600 = extract<39:32>(v12529)
  t601 = extract<31:24>(v12529)
  t602 = extract<23:16>(v12529)
  t603 = extract<15:8>(v12529)
  t604 = extract<63:56>(v12537)
  t605 = extract<55:48>(v12537)
  t606 = extract<47:40>(v12537)
  t607 = extract<39:32>(v12537)
  t608 = extract<31:24>(v12537)
  t609 = extract<23:16>(v12537)
  t610 = extract<15:8>(v12537)
  t611 = concat(v12557, v12558, v12559, v12560, v12561, v12562, v12563, v12564, v12546, v12547, v12548, v12549, v12550, v12551, v12552, v12553)
  t612 = extract<63:56>(v13048)
  t613 = extract<55:48>(v13048)
  t614 = extract<47:40>(v13048)
  t615 = extract<39:32>(v13048)
  t616 = extract<31:24>(v13048)
  t617 = extract<23:16>(v13048)
  t618 = extract<15:8>(v13048)
  t619 = extract<63:56>(v13056)
  t620 = extract<55:48>(v13056)
  t621 = extract<47:40>(v13056)
  t622 = extract<39:32>(v13056)
  t623 = extract<31:24>(v13056)
  t624 = extract<23:16>(v13056)
  t625 = extract<15:8>(v13056)
  t626 = extract<63:56>(v13088)
  t627 = extract<55:48>(v13088)
  t628 = extract<47:40>(v13088)
  t629 = extract<39:32>(v13088)
  t630 = extract<31:24>(v13088)
  t631 = extract<23:16>(v13088)
  t632 = extract<15:8>(v13088)
  t633 = extract<63:56>(v13086)
  t634 = extract<55:48>(v13086)
  t635 = extract<47:40>(v13086)
  t636 = extract<39:32>(v13086)
  t637 = extract<31:24>(v13086)
  t638 = extract<23:16>(v13086)
  t639 = extract<15:8>(v13086)
  t640 = extract<7:0>(v13235)
  t641 = (0x2 * extract<7:0>(v13235))
  t642 = (0x3 * extract<7:0>(v13235))
  t643 = (0x4 * extract<7:0>(v13235))
  t644 = (0x5 * extract<7:0>(v13235))
  t645 = (0x6 * extract<7:0>(v13235))
  t646 = (0x7 * extract<7:0>(v13235))
  t647 = (0x8 * extract<7:0>(v13235))
  t648 = (0x9 * extract<7:0>(v13235))
  t649 = (0xa * extract<7:0>(v13235))
  t650 = (0xb * extract<7:0>(v13235))
  t651 = (0xc * extract<7:0>(v13235))
  t652 = (0xd * extract<7:0>(v13235))
  t653 = (0xe * extract<7:0>(v13235))
  t654 = (0xf * extract<7:0>(v13235))
  t655 = (0x10 * extract<7:0>(v13235))
  t656 = (0x11 * extract<7:0>(v13235))
  t657 = (0x12 * extract<7:0>(v13235))
  t658 = (0x13 * extract<7:0>(v13235))
  t659 = (0x14 * extract<7:0>(v13235))
  t660 = (0x15 * extract<7:0>(v13235))
  t661 = (0x16 * extract<7:0>(v13235))
  t662 = (0x17 * extract<7:0>(v13235))
  t663 = (0x18 * extract<7:0>(v13235))
  t664 = (0x19 * extract<7:0>(v13235))
  t665 = (0x1a * extract<7:0>(v13235))
  t666 = (0x1b * extract<7:0>(v13235))
  t667 = (0x1c * extract<7:0>(v13235))
  t668 = (0x1d * extract<7:0>(v13235))
  t669 = (0x1e * extract<7:0>(v13235))
  t670 = (0x1f * extract<7:0>(v13235))
  t671 = (0x20 * extract<7:0>(v13235))
  t672 = (0x21 * extract<7:0>(v13235))
  t673 = (0x22 * extract<7:0>(v13235))
  t674 = (0x23 * extract<7:0>(v13235))
  t675 = (0x24 * extract<7:0>(v13235))
  t676 = (0x25 * extract<7:0>(v13235))
  t677 = (0x26 * extract<7:0>(v13235))
  t678 = (0x27 * extract<7:0>(v13235))
  t679 = (0x28 * extract<7:0>(v13235))
  t680 = (0x29 * extract<7:0>(v13235))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd79c8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14073af37: mov rbp, rsp
    rbp = v2770;

    // 0x14073af41: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14073af49: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14073af99: mov rbx, rdi
    rbx = v2866;

    // 0x14073afb9: mov rsi, rax
    rsi = v2891;

    // 0x14073afbc: mov r10, rax
    r10 = v2891;

    // 0x14073afbf: sub rsi, r8
    rsi = t1;

    // 0x14073afc2: mov rax, rsi
    rax = v2897;

    // 0x14073afc5: sub rax, rdx
    rax = t2;

    // 0x14073afd2: add rdi, rax
    rdi = t3;

    // 0x14073afd5: imul rdi, rcx
    rdi = v2917;

    // 0x14073afd9: add rdx, r8
    rdx = t4;

    // 0x14073afdc: add rdx, rdi
    rdx = t5;

    // 0x14073affd: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14073b002: add rdi, rax
    rdi = t6;

    // 0x14073b009: add rax, qword ptr [r12 + 0x120]
    rax = t7;

    // 0x14073b018: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14073b023: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14073b035: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14073b044: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14073b04c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14073b05b: mov rdi, r12
    rdi = v2673;

    // 0x14073b065: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x14073b06d: mov r9, qword ptr [rdi + 0xf8]
    r9 = v2053;

    // 0x14073b07b: mov r9, qword ptr [rdi + 0x158]
    r9 = v2059;

    // 0x14073b089: mov r9, qword ptr [rdi + 0x170]
    r9 = v2049;

    // 0x14073b0b2: mov rdx, rsi
    rdx = v2897;

    // 0x14073b0b5: sub rdx, r11
    rdx = t8;

    // 0x14073b0c2: add rdi, rdx
    rdi = t9;

    // 0x14073b0c5: imul rdi, rcx
    rdi = v3170;

    // 0x14073b0d0: add r11, r8
    r11 = t10;

    // 0x14073b0d3: add r11, rdi
    r11 = t11;

    // 0x14073b0e3: sub rsi, r13
    rsi = t12;

    // 0x14073b0f0: add rdx, rsi
    rdx = t13;

    // 0x14073b0f3: imul rdx, rcx
    rdx = v3228;

    // 0x14073b0f7: add r13, r8
    r13 = t14;

    // 0x14073b0fa: add r13, rdx
    r13 = t15;

    // 0x14073b10d: mov rsi, r10
    rsi = v2895;

    // 0x14073b120: imul rdi, rcx
    rdi = v3285;

    // 0x14073b156: mov rsi, rdx
    rsi = v3363;

    // 0x14073b181: add r10, rdx
    r10 = v2895;

    // 0x14073b184: sub rax, rdx
    rax = v3387;

    // 0x14073b1b4: mov rdi, rbx
    rdi = v2868;

    // 0x14073b1bf: add r10, rdx
    r10 = v3417;

    // 0x14073b1c6: sub rcx, rdx
    rcx = v3469;

    // 0x14073b1d6: mov rcx, rax
    rcx = v3523;

    // 0x14073b1f6: mov rsi, r12
    rsi = v3095;

    // 0x14073b207: mov rax, rsi
    rax = v3561;

    // 0x14073b20d: mov r14, rax
    r14 = v3572;

    // 0x14073b24c: mov r8, qword ptr [rbp - 0x28]
    r8 = v2836;

    // 0x14073b25c: add rax, r14
    rax = v3577;

    // 0x14073b26b: lea rsi, [rax + r9]
    rsi = v3679;

    // 0x14073b272: add r9, r9
    r9 = v3683;

    // 0x14073b275: mov rdi, rsi
    rdi = v3681;

    // 0x14073b278: sub rsi, r9
    rsi = v3681;

    // 0x14073b27e: mov rcx, rax
    rcx = v3663;

    // 0x14073b291: mov r9, rax
    r9 = v3663;

    // 0x14073b2c0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3041;

    // 0x14073b2e5: add r10, rbx
    r10 = v3866;

    // 0x14073b2e8: mov rax, rcx
    rax = v3848;

    // 0x14073b30c: add rax, rcx
    rax = v3904;

    // 0x14073b31d: mov rsi, r12
    rsi = v3095;

    // 0x14073b320: xor rsi, rax
    rsi = v3935;

    // 0x14073b327: mov rcx, rsi
    rcx = v3946;

    // 0x14073b32e: mov rdx, rsi
    rdx = v3946;

    // 0x14073b345: mov r9, r12
    r9 = v3095;

    // 0x14073b348: mov rbx, r12
    rbx = v3095;

    // 0x14073b34b: xor r9, rsi
    r9 = v3982;

    // 0x14073b352: mov rcx, r9
    rcx = v3995;

    // 0x14073b359: mov rdi, r9
    rdi = v3995;

    // 0x14073b378: mov rsi, r12
    rsi = v3095;

    // 0x14073b37b: xor rsi, rax
    rsi = v4039;

    // 0x14073b382: mov rcx, rsi
    rcx = v4050;

    // 0x14073b389: mov r10, rsi
    r10 = v4050;

    // 0x14073b3b4: mov rsi, r12
    rsi = v3095;

    // 0x14073b3b7: xor rsi, rax
    rsi = v4106;

    // 0x14073b3be: mov rcx, rsi
    rcx = v4117;

    // 0x14073b3c5: mov r10, rsi
    r10 = v4117;

    // 0x14073b410: mov r10, r12
    r10 = v3095;

    // 0x14073b413: xor r10, r9
    r10 = v4217;

    // 0x14073b41a: mov rcx, r10
    rcx = v4228;

    // 0x14073b421: mov r11, r10
    r11 = v4228;

    // 0x14073b435: mov r12, qword ptr [rbp - 0x88]
    r12 = v3054;

    // 0x14073b45c: mov rdi, rdx
    rdi = v4307;

    // 0x14073b469: mov r9, rbx
    r9 = v3986;

    // 0x14073b46c: xor r9, r8
    r9 = v4311;

    // 0x14073b473: mov rcx, r9
    rcx = v4322;

    // 0x14073b47a: mov rdx, r9
    rdx = v4322;

    // 0x14073b49e: mov r8, rbx
    r8 = v3986;

    // 0x14073b4a1: mov r13, rbx
    r13 = v3986;

    // 0x14073b4a4: xor r8, rsi
    r8 = v4380;

    // 0x14073b4ab: mov rcx, r8
    rcx = v4393;

    // 0x14073b4b2: mov r9, r8
    r9 = v4393;

    // 0x14073b4dd: mov r9, rbx
    r9 = v3986;

    // 0x14073b4e0: xor r9, rsi
    r9 = v4449;

    // 0x14073b4e7: mov rcx, r9
    rcx = v4460;

    // 0x14073b4ee: mov r10, r9
    r10 = v4460;

    // 0x14073b51f: mov r11, qword ptr [rbp - 0x10]
    r11 = v3363;

    // 0x14073b534: sub rsi, rax
    rsi = v4555;

    // 0x14073b54b: mov r9, r13
    r9 = v4384;

    // 0x14073b54e: xor r9, r8
    r9 = v4578;

    // 0x14073b555: mov rcx, r9
    rcx = v4589;

    // 0x14073b55c: mov r10, r9
    r10 = v4589;

    // 0x14073b56d: mov r8, r11
    r8 = v4535;

    // 0x14073b589: mov r10, rdi
    r10 = v4662;

    // 0x14073b59a: mov r9, r13
    r9 = v4384;

    // 0x14073b59d: xor r9, r8
    r9 = v4668;

    // 0x14073b5a4: mov rcx, r9
    rcx = v4679;

    // 0x14073b5ab: mov rbx, r9
    rbx = v4679;

    // 0x14073b5cd: add rsi, rax
    rsi = v4516;

    // 0x14073b5d0: mov rax, rbx
    rax = v4737;

    // 0x14073b5d3: sub rax, rsi
    rax = v4763;

    // 0x14073b5e7: add rcx, rsi
    rcx = v4755;

    // 0x14073b5ea: mov r10, rcx
    r10 = v4787;

    // 0x14073b5f7: mov rsi, r12
    rsi = v4259;

    // 0x14073b5fa: xor rsi, rax
    rsi = t16;

    // 0x14073b5fd: imul rsi, rax
    rsi = t17;

    // 0x14073b601: mov rcx, rsi
    rcx = v4808;

    // 0x14073b604: shr rcx, 0x3c
    rcx = t18;

    // 0x14073b608: mov rdx, rsi
    rdx = v4808;

    // 0x14073b60b: shr rdx, 0x20
    rdx = t19;

    // 0x14073b60f: shr rdx, cl
    rdx = t20;

    // 0x14073b612: xor rdx, rsi
    rdx = t21;

    // 0x14073b61f: mov r8, r12
    r8 = v4259;

    // 0x14073b622: xor r8, rdi
    r8 = t22;

    // 0x14073b625: imul r8, rdi
    r8 = t23;

    // 0x14073b629: mov rcx, r8
    rcx = v4855;

    // 0x14073b62c: shr rcx, 0x3c
    rcx = t24;

    // 0x14073b630: mov rsi, r8
    rsi = v4855;

    // 0x14073b633: shr rsi, 0x20
    rsi = t25;

    // 0x14073b637: shr rsi, cl
    rsi = t26;

    // 0x14073b63a: imul rdx, rax
    rdx = t27;

    // 0x14073b63e: xor rsi, r8
    rsi = t28;

    // 0x14073b641: imul rsi, rdi
    rsi = t29;

    // 0x14073b645: xor rsi, rdx
    rsi = t30;

    // 0x14073b652: mov rdi, r12
    rdi = v4259;

    // 0x14073b655: xor rdi, rax
    rdi = t31;

    // 0x14073b658: imul rdi, rax
    rdi = t32;

    // 0x14073b65c: mov rcx, rdi
    rcx = v4917;

    // 0x14073b65f: shr rcx, 0x3c
    rcx = t33;

    // 0x14073b663: mov r8, rdi
    r8 = v4917;

    // 0x14073b666: shr r8, 0x20
    r8 = t34;

    // 0x14073b66a: shr r8, cl
    r8 = t35;

    // 0x14073b677: xor rcx, rsi
    rcx = t36;

    // 0x14073b67a: xor r8, rdi
    r8 = t37;

    // 0x14073b67d: imul r8, rax
    r8 = t38;

    // 0x14073b681: xor r8, rdx
    r8 = t39;

    // 0x14073b68e: xor rsi, r8
    rsi = t40;

    // 0x14073b691: or rsi, rcx
    rsi = t41;

    // 0x14073b69e: mov rdi, r12
    rdi = v4259;

    // 0x14073b6a1: xor rdi, rax
    rdi = t42;

    // 0x14073b6a4: imul rdi, rax
    rdi = t43;

    // 0x14073b6a8: mov rcx, rdi
    rcx = v5000;

    // 0x14073b6ab: shr rcx, 0x3c
    rcx = t44;

    // 0x14073b6af: mov r8, rdi
    r8 = v5000;

    // 0x14073b6b2: shr r8, 0x20
    r8 = t45;

    // 0x14073b6b6: shr r8, cl
    r8 = t46;

    // 0x14073b6b9: xor r8, rdi
    r8 = t47;

    // 0x14073b6bc: imul r8, rax
    r8 = t48;

    // 0x14073b6c0: xor r8, rdx
    r8 = t49;

    // 0x14073b6cd: xor rcx, r8
    rcx = t50;

    // 0x14073b6d0: mov r8, qword ptr [rbp - 0x20]
    r8 = v2868;

    // 0x14073b6e8: sub rbx, r10
    rbx = v5078;

    // 0x14073b6f7: or rcx, rsi
    rcx = t51;

    // 0x14073b6ff: sete cl
    rcx = t52;

    // 0x14073b705: mov r11, rcx
    r11 = v5116;

    // 0x14073b719: mov rdi, r12
    rdi = v4259;

    // 0x14073b71c: xor rdi, rsi
    rdi = t53;

    // 0x14073b71f: imul rdi, rsi
    rdi = t54;

    // 0x14073b723: mov rcx, rdi
    rcx = v5147;

    // 0x14073b726: shr rcx, 0x3c
    rcx = t55;

    // 0x14073b72a: mov r8, rdi
    r8 = v5147;

    // 0x14073b72d: shr r8, 0x20
    r8 = t56;

    // 0x14073b731: shr r8, cl
    r8 = t57;

    // 0x14073b734: xor r8, rdi
    r8 = t58;

    // 0x14073b737: imul r8, rsi
    r8 = t59;

    // 0x14073b73b: xor r8, rdx
    r8 = t60;

    // 0x14073b745: mov rcx, r8
    rcx = v5187;

    // 0x14073b748: mov rax, r10
    rax = v4795;

    // 0x14073b752: sub rcx, r10
    rcx = v5205;

    // 0x14073b755: sub rcx, rbx
    rcx = v5220;

    // 0x14073b762: add rdx, rcx
    rdx = t61;

    // 0x14073b76f: mov r8, r13
    r8 = v4384;

    // 0x14073b772: xor r8, rdi
    r8 = v5246;

    // 0x14073b779: mov rcx, r8
    rcx = v5257;

    // 0x14073b780: mov rsi, r8
    rsi = v5257;

    // 0x14073b797: mov r14, r13
    r14 = v4384;

    // 0x14073b79a: xor r14, r10
    r14 = v5293;

    // 0x14073b7a1: mov rcx, r14
    rcx = v5304;

    // 0x14073b7a8: mov r8, r14
    r8 = v5304;

    // 0x14073b7ca: mov r10, r13
    r10 = v4384;

    // 0x14073b7cd: xor r10, rdi
    r10 = v5355;

    // 0x14073b7d4: mov rcx, r10
    rcx = v5366;

    // 0x14073b7db: mov r14, r10
    r14 = v5366;

    // 0x14073b80d: mov r9, qword ptr [rbp - 0x28]
    r9 = v2836;

    // 0x14073b81b: add rdi, rax
    rdi = v5207;

    // 0x14073b828: sub r10, rdi
    r10 = v5456;

    // 0x14073b844: mov r8, qword ptr [rbp - 0x58]
    r8 = v3297;

    // 0x14073b848: mov rax, qword ptr [rcx + r8]
    rax = v4259;

    // 0x14073b861: mov r15, r13
    r15 = v4384;

    // 0x14073b864: mov rax, r13
    rax = v4384;

    // 0x14073b86e: xor r15, r14
    r15 = v5509;

    // 0x14073b875: mov rcx, r15
    rcx = v5533;

    // 0x14073b87c: mov r13, r15
    r13 = v5533;

    // 0x14073b886: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3494;

    // 0x14073b88a: mov r11, qword ptr [rbp - 0x40]
    r11 = v3644;

    // 0x14073b88e: mov r12, qword ptr [rbp - 0x38]
    r12 = v3916;

    // 0x14073b8c1: mov r12, r9
    r12 = v5620;

    // 0x14073b8ce: xor rax, r8
    rax = v5629;

    // 0x14073b8d5: mov rcx, rax
    rcx = v5638;

    // 0x14073b8dc: mov r13, rax
    r13 = v5638;

    // 0x14073b8f0: sub r13, qword ptr [rbp - 0xc0]
    r13 = v5678;

    // 0x14073b8f7: sub r13, rbx
    r13 = v5685;

    // 0x14073b8fa: sub r13, rdx
    r13 = v5693;

    // 0x14073b8fd: sub r13, r10
    r13 = v5701;

    // 0x14073b90d: mov r15, qword ptr [rbp - 0x98]
    r15 = v3015;

    // 0x14073b914: add rdi, r15
    rdi = v5727;

    // 0x14073b917: add rdi, r10
    rdi = v5729;

    // 0x14073b92b: add rcx, rax
    rcx = v5747;

    // 0x14073b92e: mov r11, rcx
    r11 = v5759;

    // 0x14073b93f: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5494;

    // 0x14073b946: mov rcx, r13
    rcx = v5782;

    // 0x14073b949: and rcx, rax
    rcx = t62;

    // 0x14073b94c: add rcx, rcx
    rcx = t63;

    // 0x14073b94f: add rax, r13
    rax = t64;

    // 0x14073b952: mov rdx, rax
    rdx = v5801;

    // 0x14073b955: sub rax, rcx
    rax = t65;

    // 0x14073b962: mov rsi, r13
    rsi = v5782;

    // 0x14073b965: and rsi, rcx
    rsi = t66;

    // 0x14073b968: and rdx, rcx
    rdx = t67;

    // 0x14073b96b: and rax, rcx
    rax = t68;

    // 0x14073b978: mov r10, qword ptr [rbp - 0x80]
    r10 = v2794;

    // 0x14073b994: mov rcx, rdi
    rcx = v5868;

    // 0x14073b997: xor rcx, qword ptr [rbp - 0xb8]
    rcx = t69;

    // 0x14073b9a2: mov r9, qword ptr [rbp - 0x60]
    r9 = v3028;

    // 0x14073b9a6: sub rcx, r9
    rcx = t70;

    // 0x14073b9a9: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4708;

    // 0x14073b9b0: mov rdi, r14
    rdi = v5917;

    // 0x14073b9b3: or rdi, qword ptr [rbp - 0x18]
    rdi = v4537;

    // 0x14073b9bf: add r9, rcx
    r9 = v5907;

    // 0x14073b9c2: mov rdi, r13
    rdi = v5782;

    // 0x14073b9c5: shr rdi, 0x22
    rdi = t71;

    // 0x14073b9c9: mov r8, r13
    r8 = v5782;

    // 0x14073b9cc: shr r8, 0x21
    r8 = t72;

    // 0x14073b9d0: and r8d, 0x147d79e
    r8 = t73;

    // 0x14073b9dc: seta bl
    rbx = t74;

    // 0x14073b9df: or ebx, r8d
    rbx = t75;

    // 0x14073b9e5: adc edi, 0
    rdi = t76;

    // 0x14073b9e8: sub edi, ebx
    rdi = t77;

    // 0x14073b9ea: add edi, 0x20a3ebcf
    rdi = t78;

    // 0x14073b9f0: shl rdi, 0x22
    rdi = t79;

    // 0x14073b9f4: sub rax, r9
    rax = t80;

    // 0x14073b9f7: add rax, rdi
    rax = t81;

    // 0x14073b9ff: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3041;

    // 0x14073ba03: sub rsi, r9
    rsi = t82;

    // 0x14073ba06: lea rdx, [r9 + rax]
    rdx = v5943;

    // 0x14073ba0a: add rcx, rax
    rcx = v6060;

    // 0x14073ba0d: sub rsi, rax
    rsi = v6066;

    // 0x14073ba13: mov rax, rcx
    rax = v6092;

    // 0x14073ba16: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5116;

    // 0x14073ba21: add rdx, rax
    rdx = v6074;

    // 0x14073ba24: sub rsi, rax
    rsi = v6084;

    // 0x14073ba27: sub rcx, rax
    rcx = v6092;

    // 0x14073ba2f: add rdx, rsi
    rdx = v6108;

    // 0x14073ba32: sub rcx, rsi
    rcx = v6124;

    // 0x14073ba40: add rcx, rdx
    rcx = v6136;

    // 0x14073ba43: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x14073ba51: mov rcx, rax
    rcx = v6175;

    // 0x14073ba75: or rdx, r12
    rdx = v6235;

    // 0x14073ba7c: mov rax, qword ptr [rbp - 0x70]
    rax = v2977;

    // 0x14073ba80: imul rax, rdx
    rax = v6260;

    // 0x14073ba84: add rax, r9
    rax = t83;

    // 0x14073ba95: mov rsi, r10
    rsi = v5846;

    // 0x14073ba9f: mov rax, r15
    rax = v5727;

    // 0x14073baa2: sub rax, qword ptr [rbp - 0xb0]
    rax = t84;

    // 0x14073baa9: sub rax, rcx
    rax = t85;

    // 0x14073bab6: add r11, rax
    r11 = t86;

    // 0x14073bab9: add r11, qword ptr [rbp - 0x48]
    r11 = t87;

    // 0x14073babd: add rax, qword ptr [rbp - 0xf0]
    rax = t88;

    // 0x14073bac4: mov rcx, r14
    rcx = v5917;

    // 0x14073bacb: sub rax, r11
    rax = v6343;

    // 0x14073bad8: add rdx, rax
    rdx = t89;

    // 0x14073badb: mov rax, rdx
    rax = v6367;

    // 0x14073bafa: add r10, rdi
    r10 = v6383;

    // 0x14073bb06: mov rdx, r8
    rdx = v6102;

    // 0x14073bb11: sub rdi, r10
    rdi = v6379;

    // 0x14073bb1e: add rax, rdi
    rax = v6433;

    // 0x14073bb29: sub rdi, rax
    rdi = v6425;

    // 0x14073bb36: add r8, rdi
    r8 = v6466;

    // 0x14073bb39: mov rax, qword ptr [rbp - 0x10]
    rax = v5088;

    // 0x14073bb45: sub rdi, r8
    rdi = v6458;

    // 0x14073bb52: add rbx, rdi
    rbx = v6501;

    // 0x14073bb59: or rdx, rax
    rdx = v6476;

    // 0x14073bb5c: mov rax, qword ptr [rbp - 0x88]
    rax = v3054;

    // 0x14073bb63: mov r14, r13
    r14 = v5782;

    // 0x14073bb66: sub r14, rax
    r14 = t90;

    // 0x14073bb7a: sub r13, rax
    r13 = t91;

    // 0x14073bb7d: mov rsi, rax
    rsi = v6522;

    // 0x14073bb80: sub r13, r14
    r13 = v6547;

    // 0x14073bb83: mov r12, r14
    r12 = v6534;

    // 0x14073bb90: add rax, r13
    rax = t92;

    // 0x14073bb93: mov r14, qword ptr [rbp - 0x20]
    r14 = v5466;

    // 0x14073bb9b: add rax, r12
    rax = v6565;

    // 0x14073bb9e: add rsi, rax
    rsi = v6555;

    // 0x14073bba4: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5627;

    // 0x14073bbaf: add rax, rsi
    rax = v6591;

    // 0x14073bbb2: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x14073bbc0: mov rax, qword ptr [rbp - 0x68]
    rax = v6213;

    // 0x14073bbc7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3333;

    // 0x14073bbce: or rsi, rax
    rsi = v6643;

    // 0x14073bbd1: or rsi, rcx
    rsi = v6645;

    // 0x14073bbd4: mov rax, qword ptr [rbp - 0xe8]
    rax = v4384;

    // 0x14073bbdb: mov r8, qword ptr [rbp - 0x38]
    r8 = v5848;

    // 0x14073bbef: or rsi, rdx
    rsi = v6652;

    // 0x14073bbf2: mov r13, rsi
    r13 = v6681;

    // 0x14073bbf5: imul r13, rax
    r13 = v6673;

    // 0x14073bbfc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3848;

    // 0x14073bc14: sub rax, rcx
    rax = v6720;

    // 0x14073bc17: add r13, rcx
    r13 = v6736;

    // 0x14073bc1e: add r13, rax
    r13 = v6756;

    // 0x14073bc36: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3097;

    // 0x14073bc3d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5889;

    // 0x14073bc41: sub r13, rcx
    r13 = t93;

    // 0x14073bc44: imul rsi, r13
    rsi = v6792;

    // 0x14073bc48: sub rax, rcx
    rax = t94;

    // 0x14073bc4b: sub rax, rsi
    rax = t95;

    // 0x14073bc58: add r12, rax
    r12 = t96;

    // 0x14073bc5b: lea rax, [rsi + rcx]
    rax = t97;

    // 0x14073bc5f: sub r13, rsi
    r13 = t98;

    // 0x14073bc62: mov rcx, r14
    rcx = v6577;

    // 0x14073bc69: add rax, r12
    rax = v6830;

    // 0x14073bc6c: sub r13, r12
    r13 = v6832;

    // 0x14073bc73: add r13, rax
    r13 = v6846;

    // 0x14073bc7d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6242;

    // 0x14073bc81: imul rsi, qword ptr [rbp - 0x120]
    rsi = v2996;

    // 0x14073bc89: add rsi, r9
    rsi = t99;

    // 0x14073bc93: or rdx, qword ptr [rbp - 0x28]
    rdx = v5921;

    // 0x14073bc97: mov rax, qword ptr [rbp - 0x110]
    rax = v3123;

    // 0x14073bc9e: mov r14, qword ptr [rbp - 0x118]
    r14 = v3110;

    // 0x14073bca5: sub r14, rax
    r14 = t100;

    // 0x14073bcac: sub r9, rax
    r9 = t101;

    // 0x14073bcaf: sub r9, rdx
    r9 = v6933;

    // 0x14073bcb6: mov r14, rcx
    r14 = v6840;

    // 0x14073bcb9: add r9, rdx
    r9 = v6929;

    // 0x14073bcbc: add rax, r9
    rax = v6917;

    // 0x14073bcc6: add r9, rax
    r9 = v6963;

    // 0x14073bcd0: mov rax, qword ptr [rbp - 0x78]
    rax = v6289;

    // 0x14073bcd4: add rax, qword ptr [rbp - 0xb0]
    rax = t102;

    // 0x14073bcdb: add rax, r11
    rax = v7004;

    // 0x14073bcde: mov rcx, rax
    rcx = v7012;

    // 0x14073bceb: add rax, rcx
    rax = t103;

    // 0x14073bcee: add rax, qword ptr [rbp - 0x48]
    rax = v7024;

    // 0x14073bcf9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3069;

    // 0x14073bd00: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4173;

    // 0x14073bd17: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3015;

    // 0x14073bd2e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4351;

    // 0x14073bd39: add rcx, rax
    rcx = v7085;

    // 0x14073bd51: sub rdi, rbx
    rdi = v6493;

    // 0x14073bd5e: add rcx, rdi
    rcx = v7132;

    // 0x14073bd65: sub rdi, rcx
    rdi = v7124;

    // 0x14073bd72: add rsi, rdi
    rsi = v7154;

    // 0x14073bd79: add rax, rdx
    rax = v7051;

    // 0x14073bd7c: add rax, qword ptr [rbp - 0x18]
    rax = v7168;

    // 0x14073bd80: add rax, qword ptr [rbp - 0x70]
    rax = v7176;

    // 0x14073bd84: add rax, qword ptr [rbp - 0x60]
    rax = v7184;

    // 0x14073bd88: add rax, rbx
    rax = v7192;

    // 0x14073bd8b: add rax, rcx
    rax = v7200;

    // 0x14073bd8e: add rax, rsi
    rax = v7208;

    // 0x14073bda2: mov r12, r10
    r12 = v6621;

    // 0x14073bdac: pop rbp
    rbp = v2057;

    // 0x1403a46a4: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v7099;

    // 0x1403a46ac: mov rax, qword ptr [r12 + 0x198]
    rax = v7032;

    // 0x1416501c4: mov rax, qword ptr [r12]
    rax = v5767;

    // 0x140cfd709: mov rbp, rsp
    rbp = v7364;

    // 0x140cfd713: mov rax, qword ptr [r12]
    rax = v7304;

    // 0x140cfd71e: mov rax, qword ptr [r12 + 8]
    rax = v6167;

    // 0x140cfd727: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140cfd72f: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v7325;

    // 0x140cfd767: mov r8, rdx
    r8 = v7456;

    // 0x140cfd79e: mov rcx, rsi
    rcx = v7517;

    // 0x140cfd7a5: sub rcx, rdi
    rcx = t104;

    // 0x140cfd7a8: mov rax, rcx
    rax = v7532;

    // 0x140cfd7ab: sub rax, r9
    rax = t105;

    // 0x140cfd7b8: add rdx, rax
    rdx = t106;

    // 0x140cfd7c3: imul rdx, rax
    rdx = v7552;

    // 0x140cfd7c7: mov rax, qword ptr [r12 + 0x30]
    rax = v6266;

    // 0x140cfd7d3: add r9, rdi
    r9 = t107;

    // 0x140cfd7d6: add r9, rdx
    r9 = t108;

    // 0x140cfd7ee: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140cfd7fa: mov rax, qword ptr [r12 + 0x88]
    rax = v6613;

    // 0x140cfd809: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140cfd815: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140cfd81d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140cfd82c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v6760;

    // 0x140cfd834: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140cfd843: mov eax, dword ptr [r12 + 0x120]
    rax = t109;

    // 0x140cfd86c: mov rax, qword ptr [r12 + 0x170]
    rax = v6983;

    // 0x140cfd88f: mov r11, rdi
    r11 = v7739;

    // 0x140cfd895: mov rax, r10
    rax = v7673;

    // 0x140cfd898: mov rbx, r10
    rbx = v7673;

    // 0x140cfd8a2: mov r10, rdi
    r10 = v7739;

    // 0x140cfd8af: mov r8, r10
    r8 = v7783;

    // 0x140cfd8ba: mov r15, r11
    r15 = v7745;

    // 0x140cfd8c1: mov r13, rbx
    r13 = v7803;

    // 0x140cfd8cc: mov r11, r8
    r11 = v7822;

    // 0x140cfd8d3: add r11, r15
    r11 = v7809;

    // 0x140cfd8dd: mov r12, r11
    r12 = v7835;

    // 0x140cfd8e0: add r11, r13
    r11 = v7815;

    // 0x140cfd923: or rdi, r11
    rdi = v7873;

    // 0x140cfd926: mov r13, rdi
    r13 = v7986;

    // 0x140cfd95a: mov r12, qword ptr [rbp - 0x10]
    r12 = v7488;

    // 0x140cfd962: mov rdi, rsi
    rdi = v7517;

    // 0x140cfd968: mov rax, rdi
    rax = v8050;

    // 0x140cfd96e: sub rax, r10
    rax = v8060;

    // 0x140cfd985: add rbx, r10
    rbx = v8086;

    // 0x140cfd988: mov r15, qword ptr [rbp - 0x18]
    r15 = v7456;

    // 0x140cfd990: add rbx, r11
    rbx = v8105;

    // 0x140cfd9ad: mov rax, r14
    rax = v7414;

    // 0x140cfd9c7: sub rdi, r11
    rdi = v8169;

    // 0x140cfd9da: add r8, r11
    r8 = v8195;

    // 0x140cfd9e1: add r8, r10
    r8 = v8203;

    // 0x140cfda00: mov r10, rax
    r10 = v8145;

    // 0x140cfda06: mov rax, rdx
    rax = v8251;

    // 0x140cfda1b: mov rdx, rcx
    rdx = v7532;

    // 0x140cfda1e: sub rdx, r14
    rdx = t110;

    // 0x140cfda2b: add rdi, rdx
    rdi = t111;

    // 0x140cfda2e: mov dl, byte ptr [rbp - 1]
    rdx = t112;

    // 0x140cfda31: or dl, al
    rdx = t112;

    // 0x140cfda36: imul rdi, rdx
    rdi = v8291;

    // 0x140cfda3a: mov r11, qword ptr [rbp - 0x20]
    r11 = v7412;

    // 0x140cfda3e: add r14, r11
    r14 = t113;

    // 0x140cfda41: add r14, rdi
    r14 = t114;

    // 0x140cfda51: mov rdi, rcx
    rdi = v7532;

    // 0x140cfda54: sub rdi, rax
    rdi = t115;

    // 0x140cfda61: add r9, rdi
    r9 = t116;

    // 0x140cfda64: imul r9, rdx
    r9 = v8353;

    // 0x140cfda68: add rax, r11
    rax = t117;

    // 0x140cfda6b: add rax, r9
    rax = t118;

    // 0x140cfda7f: mov r9, qword ptr [rbp - 0x80]
    r9 = v7645;

    // 0x140cfda96: imul rdi, rdx
    rdi = v8421;

    // 0x140cfdab5: sub rcx, rax
    rcx = t119;

    // 0x140cfdac2: add rsi, rcx
    rsi = t120;

    // 0x140cfdac5: imul rsi, rdx
    rsi = v8490;

    // 0x140cfdaea: mov rax, r10
    rax = v8249;

    // 0x140cfdb08: add rsi, rcx
    rsi = v8515;

    // 0x140cfdb54: mov r15, rsi
    r15 = v8639;

    // 0x140cfdb57: xor r15, r13
    r15 = v8641;

    // 0x140cfdb5e: mov rcx, r15
    rcx = v8652;

    // 0x140cfdb65: mov r11, r15
    r11 = v8652;

    // 0x140cfdb8d: mov r12, rsi
    r12 = v8639;

    // 0x140cfdb90: xor r12, r15
    r12 = v8702;

    // 0x140cfdb97: mov rcx, r12
    rcx = v8713;

    // 0x140cfdb9e: mov r13, r12
    r13 = v8713;

    // 0x140cfdbc9: mov r9, rsi
    r9 = v8639;

    // 0x140cfdbd0: xor r9, r11
    r9 = v8769;

    // 0x140cfdbd7: mov rcx, r9
    rcx = v8791;

    // 0x140cfdbde: mov r15, r9
    r15 = v8791;

    // 0x140cfdc09: add r9, qword ptr [rbp - 0x20]
    r9 = t121;

    // 0x140cfdc0d: add r9, qword ptr [rbp - 0x38]
    r9 = t122;

    // 0x140cfdc18: mov r15, qword ptr [rbp - 0x18]
    r15 = v7456;

    // 0x140cfdc23: or rcx, r12
    rcx = v8762;

    // 0x140cfdc61: xor rsi, rax
    rsi = v8926;

    // 0x140cfdc68: mov rcx, rsi
    rcx = v8935;

    // 0x140cfdc6f: mov r9, rsi
    r9 = v8935;

    // 0x140cfdcad: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8566;

    // 0x140cfdcb4: sub rdx, r10
    rdx = v9033;

    // 0x140cfdcce: imul rdi, rcx
    rdi = v8683;

    // 0x140cfdcd5: mov rcx, rsi
    rcx = v9031;

    // 0x140cfdcdc: add rcx, r10
    rcx = v9093;

    // 0x140cfdcdf: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8251;

    // 0x140cfdce7: add rcx, rax
    rcx = v9101;

    // 0x140cfdcf8: mov r12, qword ptr [rbp - 0x98]
    r12 = v8249;

    // 0x140cfdd24: add rax, rcx
    rax = v9138;

    // 0x140cfdd58: sub rcx, rdx
    rcx = v9224;

    // 0x140cfdd6c: add rax, rdx
    rax = v9250;

    // 0x140cfdd80: add rcx, rsi
    rcx = v9268;

    // 0x140cfdd94: mov r11, qword ptr [rbp - 0x60]
    r11 = v7673;

    // 0x140cfdd98: mov rdi, r11
    rdi = v9301;

    // 0x140cfdd9b: xor rdi, rax
    rdi = v9299;

    // 0x140cfdda2: mov rcx, rdi
    rcx = v9312;

    // 0x140cfdda9: mov rsi, rdi
    rsi = v9312;

    // 0x140cfddbd: mov r9, r11
    r9 = v9301;

    // 0x140cfddc0: xor r9, r8
    r9 = v9341;

    // 0x140cfddc7: mov rcx, r9
    rcx = v9352;

    // 0x140cfddce: mov rdx, r9
    rdx = v9352;

    // 0x140cfde00: mov rdi, r11
    rdi = v9301;

    // 0x140cfde03: xor rdi, rsi
    rdi = v9420;

    // 0x140cfde0a: mov rcx, rdi
    rcx = v9431;

    // 0x140cfde11: mov r8, rdi
    r8 = v9431;

    // 0x140cfde3c: mov r8, r11
    r8 = v9301;

    // 0x140cfde3f: xor r8, rsi
    r8 = v9487;

    // 0x140cfde46: mov rcx, r8
    rcx = v9498;

    // 0x140cfde4d: mov r9, r8
    r9 = v9498;

    // 0x140cfde81: mov r8, r11
    r8 = v9301;

    // 0x140cfde84: xor r8, rdi
    r8 = v9570;

    // 0x140cfde8b: mov rcx, r8
    rcx = v9581;

    // 0x140cfde92: mov r9, r8
    r9 = v9581;

    // 0x140cfdeb8: mov r9, rdx
    r9 = v9645;

    // 0x140cfdec5: mov r15, rbx
    r15 = v8898;

    // 0x140cfdec8: mov r8, rbx
    r8 = v8898;

    // 0x140cfdecb: xor r8, rdi
    r8 = v9649;

    // 0x140cfded2: mov rcx, r8
    rcx = v9662;

    // 0x140cfded9: mov rdx, r8
    rdx = v9662;

    // 0x140cfdeed: mov ebx, dword ptr [rbp - 8]
    rbx = t109;

    // 0x140cfdef0: mov r10, qword ptr [rbp - 0x30]
    r10 = v8373;

    // 0x140cfdefb: mov r10, r9
    r10 = v9704;

    // 0x140cfdf16: mov r8, r15
    r8 = v9651;

    // 0x140cfdf19: xor r8, rdi
    r8 = v9735;

    // 0x140cfdf20: mov rcx, r8
    rcx = v9746;

    // 0x140cfdf27: mov rsi, r8
    rsi = v9746;

    // 0x140cfdf45: mov r8, r15
    r8 = v9651;

    // 0x140cfdf48: xor r8, rdi
    r8 = v9793;

    // 0x140cfdf4f: mov rcx, r8
    rcx = v9804;

    // 0x140cfdf56: mov r9, r8
    r9 = v9804;

    // 0x140cfdf94: mov r8, rsi
    r8 = v9886;

    // 0x140cfdf97: mov r10, qword ptr [rbp - 0x10]
    r10 = v7488;

    // 0x140cfdfac: sub rsi, rax
    rsi = v9910;

    // 0x140cfdfca: mov r8, r15
    r8 = v9651;

    // 0x140cfdfcd: xor r8, rdi
    r8 = v9933;

    // 0x140cfdfd4: mov rcx, r8
    rcx = v9955;

    // 0x140cfdfdb: mov r9, r8
    r9 = v9955;

    // 0x140cfdfef: mov rbx, r10
    rbx = v9995;

    // 0x140cfe008: mov r10, rdi
    r10 = v10028;

    // 0x140cfe015: mov r8, r15
    r8 = v9651;

    // 0x140cfe018: xor r8, rdi
    r8 = v10032;

    // 0x140cfe01f: mov rcx, r8
    rcx = v10043;

    // 0x140cfe026: mov r9, r8
    r9 = v10043;

    // 0x140cfe04b: add rsi, rax
    rsi = v9869;

    // 0x140cfe04e: mov rax, r9
    rax = v10103;

    // 0x140cfe051: sub rax, rsi
    rax = v10129;

    // 0x140cfe079: mov rdi, rcx
    rdi = v10151;

    // 0x140cfe07c: mov r8, rcx
    r8 = v10151;

    // 0x140cfe07f: xor rdi, rax
    rdi = v10155;

    // 0x140cfe086: mov rcx, rdi
    rcx = v10168;

    // 0x140cfe08d: mov rdx, rdi
    rdx = v10168;

    // 0x140cfe09b: add r14, rsi
    r14 = v10121;

    // 0x140cfe0af: mov rdi, r8
    rdi = v10159;

    // 0x140cfe0b2: xor rdi, rsi
    rdi = v10220;

    // 0x140cfe0b9: mov rcx, rdi
    rcx = v10231;

    // 0x140cfe0c0: mov rax, rdi
    rax = v10231;

    // 0x140cfe0de: mov rdi, r8
    rdi = v10159;

    // 0x140cfe0e1: mov rbx, r8
    rbx = v10159;

    // 0x140cfe0e4: xor rdi, rsi
    rdi = v10278;

    // 0x140cfe0eb: mov rcx, rdi
    rcx = v10291;

    // 0x140cfe0f2: mov r8, rdi
    r8 = v10291;

    // 0x140cfe12e: mov r11, qword ptr [rbp - 0x18]
    r11 = v7456;

    // 0x140cfe142: sub r10, r14
    r10 = v10389;

    // 0x140cfe153: mov rax, rcx
    rax = v10322;

    // 0x140cfe166: mov rdi, rbx
    rdi = v10282;

    // 0x140cfe169: mov rsi, rbx
    rsi = v10282;

    // 0x140cfe173: xor rdi, r9
    rdi = v10427;

    // 0x140cfe17a: mov rcx, rdi
    rcx = v10451;

    // 0x140cfe181: mov r8, rdi
    r8 = v10451;

    // 0x140cfe195: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8441;

    // 0x140cfe199: movdqu xmm0, xmmword ptr [rcx + rbx]
    zmm0 = t123;

    // 0x140cfe1cc: mov r8, rcx
    r8 = v10538;

    // 0x140cfe1d9: xor rsi, r9
    rsi = v10547;

    // 0x140cfe1e0: mov rcx, rsi
    rcx = v10556;

    // 0x140cfe1e7: mov rax, rsi
    rax = v10556;

    // 0x140cfe1fb: sub rax, r14
    rax = v10596;

    // 0x140cfe1fe: sub rax, r10
    rax = v10603;

    // 0x140cfe20b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8639;

    // 0x140cfe20f: xor rsi, rdx
    rsi = v10619;

    // 0x140cfe216: mov rcx, rsi
    rcx = v10630;

    // 0x140cfe21d: mov rdi, rsi
    rdi = v10630;

    // 0x140cfe246: mov r13, r8
    r13 = v10545;

    // 0x140cfe254: add rdx, r14
    rdx = v10201;

    // 0x140cfe257: mov rsi, rdi
    rsi = v10680;

    // 0x140cfe25a: sub rsi, r14
    rsi = v10725;

    // 0x140cfe25d: sub rsi, r10
    rsi = v10727;

    // 0x140cfe260: sub rsi, rcx
    rsi = v10735;

    // 0x140cfe266: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8251;

    // 0x140cfe277: sub rcx, rdx
    rcx = v10762;

    // 0x140cfe286: sub rsi, rcx
    rsi = v10743;

    // 0x140cfe296: add rdx, qword ptr [rbp - 0xb0]
    rdx = v7386;

    // 0x140cfe29d: add rdx, rcx
    rdx = v10807;

    // 0x140cfe2ad: mov r8, rcx
    r8 = v10825;

    // 0x140cfe2b9: mov r9, qword ptr [rbp - 0x90]
    r9 = v9651;

    // 0x140cfe2c0: mov rsi, r9
    rsi = v10852;

    // 0x140cfe2c6: mov r15, qword ptr [rbp - 0x58]
    r15 = v9061;

    // 0x140cfe2d3: mov rdx, r9
    rdx = v10852;

    // 0x140cfe2dd: add r8, rax
    r8 = v10833;

    // 0x140cfe2e7: sub rdx, rsi
    rdx = v10883;

    // 0x140cfe2ef: add rdx, rsi
    rdx = v10856;

    // 0x140cfe2fc: mov r11, qword ptr [rbp - 0x100]
    r11 = v7632;

    // 0x140cfe303: and rcx, r11
    rcx = t124;

    // 0x140cfe306: add rcx, rcx
    rcx = t125;

    // 0x140cfe313: add rax, r11
    rax = t126;

    // 0x140cfe316: mov rsi, rax
    rsi = v10954;

    // 0x140cfe319: sub rax, rcx
    rax = t127;

    // 0x140cfe31c: mov r10, qword ptr [rbp - 0x78]
    r10 = v7399;

    // 0x140cfe320: sub r10, rdx
    r10 = v10972;

    // 0x140cfe323: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10074;

    // 0x140cfe327: mov rcx, rbx
    rcx = v10982;

    // 0x140cfe32e: or r13, qword ptr [rbp - 0xa0]
    r13 = v10399;

    // 0x140cfe33f: mov r8, r11
    r8 = v10935;

    // 0x140cfe342: and r8, rdi
    r8 = t128;

    // 0x140cfe345: and rsi, rdi
    rsi = t129;

    // 0x140cfe348: mov r9, r11
    r9 = v10935;

    // 0x140cfe34b: shr r9, 0x2a
    r9 = t130;

    // 0x140cfe34f: shr r11, 0x29
    r11 = t131;

    // 0x140cfe353: and r11d, 0x24d5a7
    r11 = t132;

    // 0x140cfe35d: adc r9d, 0
    r9 = t133;

    // 0x140cfe361: and rax, rdi
    rax = t134;

    // 0x140cfe367: sbb r9d, r11d
    r9 = t135;

    // 0x140cfe36a: add r9d, 0x126ad3
    r9 = t136;

    // 0x140cfe371: shl r9, 0x2a
    r9 = t137;

    // 0x140cfe375: sub rax, rdx
    rax = v11056;

    // 0x140cfe378: add rax, r9
    rax = t138;

    // 0x140cfe37b: sub rax, rcx
    rax = v11104;

    // 0x140cfe382: mov r8, qword ptr [rbp - 0x108]
    r8 = v7675;

    // 0x140cfe389: mov rsi, r8
    rsi = v11124;

    // 0x140cfe38c: sub rsi, rdx
    rsi = v11126;

    // 0x140cfe38f: sub rsi, rcx
    rsi = v11128;

    // 0x140cfe392: add rcx, rax
    rcx = v11120;

    // 0x140cfe395: sub rsi, rax
    rsi = v11136;

    // 0x140cfe39c: mov rdx, r10
    rdx = v10974;

    // 0x140cfe39f: sub rdx, rcx
    rdx = v11162;

    // 0x140cfe3a6: add rax, rsi
    rax = v11172;

    // 0x140cfe3a9: sub rdx, rsi
    rdx = v11164;

    // 0x140cfe3b0: add rdx, rax
    rdx = v11176;

    // 0x140cfe3d1: mov rdi, qword ptr [rbp - 0x118]
    rdi = v7575;

    // 0x140cfe3d8: sub rdi, r8
    rdi = t139;

    // 0x140cfe3db: mov rdx, rbx
    rdx = v10982;

    // 0x140cfe3de: mov r11, rbx
    r11 = v10982;

    // 0x140cfe3e5: add r8, rdx
    r8 = v11124;

    // 0x140cfe3f5: mov r14, r12
    r14 = v9136;

    // 0x140cfe3f8: mov rsi, qword ptr [rbp - 0x120]
    rsi = v7604;

    // 0x140cfe3ff: mov rax, qword ptr [rbp - 0x20]
    rax = v7412;

    // 0x140cfe403: sub rsi, rax
    rsi = t140;

    // 0x140cfe406: sub rsi, rbx
    rsi = t141;

    // 0x140cfe409: mov r9, qword ptr [rbp - 0x38]
    r9 = v8462;

    // 0x140cfe410: add rbx, rax
    rbx = t142;

    // 0x140cfe413: sub rax, r8
    rax = t143;

    // 0x140cfe416: mov r12, rcx
    r12 = v11226;

    // 0x140cfe419: add r12, rax
    r12 = t144;

    // 0x140cfe429: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7658;

    // 0x140cfe42d: sub rcx, r8
    rcx = t145;

    // 0x140cfe430: add rcx, rax
    rcx = t146;

    // 0x140cfe433: mov r10, r13
    r10 = v10990;

    // 0x140cfe43e: sub rcx, r12
    rcx = v11346;

    // 0x140cfe44b: add rax, rcx
    rax = t147;

    // 0x140cfe44e: add rdx, r12
    rdx = v11367;

    // 0x140cfe451: mov rcx, rdi
    rcx = v11236;

    // 0x140cfe454: sub rcx, rdx
    rcx = v11397;

    // 0x140cfe457: add r12, r8
    r12 = v11252;

    // 0x140cfe45a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10772;

    // 0x140cfe462: sub rcx, rax
    rcx = v11399;

    // 0x140cfe465: add r12, rax
    r12 = v11407;

    // 0x140cfe470: add r12, rcx
    r12 = v11429;

    // 0x140cfe481: add rax, rsi
    rax = t148;

    // 0x140cfe492: or r13, r11
    r13 = v11492;

    // 0x140cfe495: mov rcx, r13
    rcx = v11499;

    // 0x140cfe498: imul rcx, rax
    rcx = v11473;

    // 0x140cfe49c: sub r9, rcx
    r9 = t149;

    // 0x140cfe4a9: add rdx, r9
    rdx = t150;

    // 0x140cfe4ac: sub rax, rcx
    rax = t151;

    // 0x140cfe4af: add rbx, rcx
    rbx = t152;

    // 0x140cfe4b6: sub rax, rdx
    rax = v11530;

    // 0x140cfe4b9: add rbx, rdx
    rbx = v11538;

    // 0x140cfe4c6: add rcx, rbx
    rcx = t153;

    // 0x140cfe4c9: or r15, rdi
    r15 = v11415;

    // 0x140cfe4d4: add rcx, rax
    rcx = v11568;

    // 0x140cfe4db: mov r14, qword ptr [rbp - 0x90]
    r14 = v9651;

    // 0x140cfe4e2: mov rax, r14
    rax = v11617;

    // 0x140cfe4e5: mov r11, qword ptr [rbp - 0x138]
    r11 = v7619;

    // 0x140cfe4ec: or rax, r11
    rax = v11621;

    // 0x140cfe4ef: lea rcx, [r14 + r11]
    rcx = v11621;

    // 0x140cfe4f3: mov rsi, rcx
    rsi = v11630;

    // 0x140cfe503: mov rdi, r11
    rdi = v11621;

    // 0x140cfe506: and rdi, rax
    rdi = t154;

    // 0x140cfe509: and rsi, rax
    rsi = t155;

    // 0x140cfe50c: mov r12, r14
    r12 = v11617;

    // 0x140cfe513: mov r8, r11
    r8 = v11621;

    // 0x140cfe516: shr r8, 0x27
    r8 = t156;

    // 0x140cfe51d: or ebx, r8d
    rbx = t157;

    // 0x140cfe523: adc r12d, r8d
    r12 = t158;

    // 0x140cfe52c: sbb r12d, ebx
    r12 = t159;

    // 0x140cfe52f: shl r12, 0x27
    r12 = t160;

    // 0x140cfe533: or r12, rcx
    r12 = v11729;

    // 0x140cfe539: or eax, r11d
    rax = t161;

    // 0x140cfe53c: lea ebx, [r14 + r11]
    rbx = t162;

    // 0x140cfe540: mov edi, ebx
    rdi = t162;

    // 0x140cfe54f: and edi, edx
    rdi = t163;

    // 0x140cfe553: mov r15, r14
    r15 = v11617;

    // 0x140cfe560: mov rax, r11
    rax = v11621;

    // 0x140cfe563: shr rax, 0x1a
    rax = t164;

    // 0x140cfe567: lea r9d, [r15 + rax]
    r9 = t165;

    // 0x140cfe56b: or r15d, eax
    r15 = t166;

    // 0x140cfe573: seta sil
    rsi = t167;

    // 0x140cfe57c: seta r8b
    r8 = t168;

    // 0x140cfe580: add r9d, esi
    r9 = t169;

    // 0x140cfe583: mov edi, r9d
    rdi = t169;

    // 0x140cfe586: and edi, edx
    rdi = t170;

    // 0x140cfe588: sub r9d, r15d
    r9 = t171;

    // 0x140cfe58b: sub r9d, r8d
    r9 = t172;

    // 0x140cfe58e: and edx, r9d
    rdx = t173;

    // 0x140cfe591: shl r9, 0x1a
    r9 = t174;

    // 0x140cfe595: or rbx, r9
    rbx = v11909;

    // 0x140cfe598: shr r11, 0x34
    r11 = t175;

    // 0x140cfe5a3: or r9d, r11d
    r9 = t176;

    // 0x140cfe5ab: seta cl
    rcx = t177;

    // 0x140cfe5ae: add eax, esi
    rax = t178;

    // 0x140cfe5b8: sete r10b
    r10 = t179;

    // 0x140cfe5bc: and r10d, esi
    r10 = t180;

    // 0x140cfe5bf: or r10d, ecx
    r10 = t181;

    // 0x140cfe5c6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8857;

    // 0x140cfe5cd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8498;

    // 0x140cfe5d9: seta al
    rax = t182;

    // 0x140cfe5e6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9115;

    // 0x140cfe5ea: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9280;

    // 0x140cfe5f5: add r15d, r8d
    r15 = t183;

    // 0x140cfe5f8: neg r15d
    r15 = t184;

    // 0x140cfe604: sete cl
    rcx = t185;

    // 0x140cfe607: and ecx, r8d
    rcx = t186;

    // 0x140cfe60a: or ecx, eax
    rcx = t187;

    // 0x140cfe60c: add ecx, r9d
    rcx = t188;

    // 0x140cfe60f: add r14d, r11d
    r14 = t189;

    // 0x140cfe612: add r14d, r10d
    r14 = t190;

    // 0x140cfe615: sub r14d, ecx
    r14 = t191;

    // 0x140cfe622: and rax, rbx
    rax = t192;

    // 0x140cfe625: shl r14, 0x34
    r14 = t193;

    // 0x140cfe629: sub rax, r12
    rax = t194;

    // 0x140cfe62c: add rax, r14
    rax = t195;

    // 0x140cfe62f: mov r15, qword ptr [rbp - 0x30]
    r15 = v9892;

    // 0x140cfe637: mov r9, qword ptr [rbp - 0x140]
    r9 = v7660;

    // 0x140cfe63e: sub r9, r12
    r9 = t196;

    // 0x140cfe641: lea rcx, [rax + r12]
    rcx = v11736;

    // 0x140cfe645: sub r9, rax
    r9 = v12188;

    // 0x140cfe648: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10990;

    // 0x140cfe64c: mov rax, rdx
    rax = v12206;

    // 0x140cfe64f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11576;

    // 0x140cfe653: or rax, rsi
    rax = v12210;

    // 0x140cfe656: or rax, qword ptr [rbp - 0x10]
    rax = v10074;

    // 0x140cfe65e: add r9, rcx
    r9 = v12196;

    // 0x140cfe661: mov r10, qword ptr [rbp - 0x60]
    r10 = v7673;

    // 0x140cfe665: mov rax, qword ptr [rbp - 0x130]
    rax = v7986;

    // 0x140cfe66c: sub r10, rax
    r10 = v12238;

    // 0x140cfe673: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10282;

    // 0x140cfe67a: sub rcx, rax
    rcx = v12254;

    // 0x140cfe67d: add rax, r13
    rax = v12250;

    // 0x140cfe680: sub rcx, r13
    rcx = v12256;

    // 0x140cfe683: sub r10, r13
    r10 = v12242;

    // 0x140cfe68a: add rax, rcx
    rax = v12288;

    // 0x140cfe68d: sub r10, rcx
    r10 = v12280;

    // 0x140cfe694: add r10, rax
    r10 = v12292;

    // 0x140cfe697: pshufd xmm1, xmm0, 0xee
    zmm1 = t197;

    // 0x140cfe69c: movq rsi, xmm0
    rsi = t198;

    // 0x140cfe6a1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v7698;

    // 0x140cfe6a8: sub rdx, rsi
    rdx = t199;

    // 0x140cfe6ab: movq rdi, xmm1
    rdi = t200;

    // 0x140cfe6b0: mov r8, qword ptr [rbp - 0x158]
    r8 = v7711;

    // 0x140cfe6b7: sbb r8, rdi
    r8 = t201;

    // 0x140cfe6ba: mov r14, qword ptr [rbp - 0x98]
    r14 = v8249;

    // 0x140cfe6c4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8251;

    // 0x140cfe6d8: mov r11, rcx
    r11 = v12374;

    // 0x140cfe6db: mov rax, qword ptr [rbp - 0xc8]
    rax = v10514;

    // 0x140cfe6ec: mov bl, byte ptr [rbp - 8]
    rbx = t202;

    // 0x140cfe6ef: or bl, cl
    rbx = t203;

    // 0x140cfe6f8: mov r12, qword ptr [rbp - 0x148]
    r12 = v7242;

    // 0x140cfe6ff: mov r13, qword ptr [rbp - 0xb8]
    r13 = v10894;

    // 0x140cfe70a: mov rax, qword ptr [rbp - 0x78]
    rax = v11196;

    // 0x140cfe713: mov rax, qword ptr [rbp - 0x20]
    rax = v11452;

    // 0x140cfe71c: mov rax, qword ptr [rbp - 0x38]
    rax = v11598;

    // 0x140cfe735: setne al
    rax = t204;

    // 0x140cfe738: or al, cl
    rax = t204;

    // 0x140cfe73a: and al, bl
    rax = t204;

    // 0x140cfe73f: or rcx, r11
    rcx = v12502;

    // 0x140cfe742: mov rax, rcx
    rax = v12504;

    // 0x140cfe745: imul rcx, r8
    rcx = v12339;

    // 0x140cfe749: mul rdx
    rax = v12327;
    rdx = t205;

    // 0x140cfe74c: or rcx, rdx
    rcx = t206;

    // 0x140cfe74f: add rax, rsi
    rax = t207;

    // 0x140cfe752: adc rcx, rdi
    rcx = t208;

    // 0x140cfe76f: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v9704;

    // 0x140cfe784: add rax, rcx
    rax = v12575;

    // 0x140cfe78b: mov r10, qword ptr [rbp - 0x160]
    r10 = v7724;

    // 0x140cfe792: mov r8, qword ptr [rbp - 0x128]
    r8 = v8902;

    // 0x140cfe799: sub r10, r8
    r10 = v12589;

    // 0x140cfe79c: sub rcx, rax
    rcx = v12571;

    // 0x140cfe7a9: add rdx, rcx
    rdx = v12609;

    // 0x140cfe7ac: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10074;

    // 0x140cfe7b8: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8857;

    // 0x140cfe7bf: sub r11, r8
    r11 = v12629;

    // 0x140cfe7c2: sub r11, rsi
    r11 = v12631;

    // 0x140cfe7d7: add r8, rsi
    r8 = v12625;

    // 0x140cfe7da: mov r9, qword ptr [rbp - 0x80]
    r9 = v7645;

    // 0x140cfe7de: sub r9, r8
    r9 = v12668;

    // 0x140cfe7e4: sub r9, r11
    r9 = v12678;

    // 0x140cfe7f4: add r8, r11
    r8 = v12647;

    // 0x140cfe7f7: add r11, rsi
    r11 = v12625;

    // 0x140cfe7fa: mov rsi, r10
    rsi = v12593;

    // 0x140cfe7fd: sub rsi, r11
    rsi = v12720;

    // 0x140cfe800: mov r10, qword ptr [rbp - 0x18]
    r10 = v10772;

    // 0x140cfe808: add r8, rdi
    r8 = v12732;

    // 0x140cfe80b: sub rsi, rdi
    rsi = v12722;

    // 0x140cfe80e: mov r11, qword ptr [rbp - 0x58]
    r11 = v10865;

    // 0x140cfe816: add rsi, r8
    rsi = v12736;

    // 0x140cfe821: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10103;

    // 0x140cfe828: mov r8, qword ptr [rbp - 0x40]
    r8 = v10680;

    // 0x140cfe843: mov r8, rdi
    r8 = v12799;

    // 0x140cfe857: add rdi, rsi
    rdi = v12811;

    // 0x140cfe862: sub rcx, rdx
    rcx = v12601;

    // 0x140cfe86f: add rdi, rcx
    rdi = v12850;

    // 0x140cfe884: mov rsi, rbx
    rsi = v12569;

    // 0x140cfe88b: sub rcx, rdi
    rcx = v12842;

    // 0x140cfe88e: add r8, rcx
    r8 = v12864;

    // 0x140cfe899: sub rcx, r8
    rcx = v12872;

    // 0x140cfe8a6: add r9, rcx
    r9 = v12900;

    // 0x140cfe8ad: sub rcx, r9
    rcx = v12892;

    // 0x140cfe8ba: add r10, rcx
    r10 = v12922;

    // 0x140cfe8c1: add rsi, qword ptr [rbp - 0x68]
    rsi = v7658;

    // 0x140cfe8c5: add rsi, rax
    rsi = v12936;

    // 0x140cfe8c8: add rsi, rdx
    rsi = v12944;

    // 0x140cfe8cb: add rsi, rdi
    rsi = v12952;

    // 0x140cfe8ce: add rsi, r8
    rsi = v12960;

    // 0x140cfe8d1: add rsi, r9
    rsi = v12968;

    // 0x140cfe8d4: add rsi, r10
    rsi = v12976;

    // 0x140cfe8ee: pop rbp
    rbp = v7256;

    // 0x1403af71f: mov rsp, r12
    rsp = v12410;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12425;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12438;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12451;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6613;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12230;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12312;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6866;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6891;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t209;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12758;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13042;

    // 0x14014ff7b: mov rax, rcx
    rax = v13036;

    // 0x14014ff88: mov r10, rsi
    r10 = v13171;

    // 0x14014ff8b: imul r10, r8
    r10 = t210;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13179;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t211;

    // 0x14014ff96: mov rcx, r10
    rcx = v13179;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t212;

    // 0x14014ff9d: shr rbx, cl
    rbx = t213;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13093;

    // 0x14014ffa3: xor rbx, r10
    rbx = t214;

    // 0x14014ffa6: imul rbx, r8
    rbx = t215;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t216;

    // 0x14014ffb1: or rax, r9
    rax = v13066;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t217;

    // 0x14014ffc9: neg rcx
    rcx = t218;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t219;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t220;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t221;

    // 0x14014fff8: imul rdx, rbx
    rdx = t222;

    // 0x140150003: sub r9, rdx
    r9 = t223;

    // 0x140150006: mov rdx, rax
    rdx = v13235;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee77 = t231;
    *(uint8_t*)0x7fff001fee76 = t232;
    *(uint8_t*)0x7fff001fee75 = t233;
    *(uint8_t*)0x7fff001fee74 = t234;
    *(uint8_t*)0x7fff001fee73 = t235;
    *(uint8_t*)0x7fff001fee72 = t236;
    *(uint8_t*)0x7fff001fee71 = t237;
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
    *(uint8_t*)0x7fff001fee97 = t238;
    *(uint8_t*)0x7fff001fee96 = t239;
    *(uint8_t*)0x7fff001fee95 = t240;
    *(uint8_t*)0x7fff001fee94 = t241;
    *(uint8_t*)0x7fff001fee93 = t242;
    *(uint8_t*)0x7fff001fee92 = t243;
    *(uint8_t*)0x7fff001fee91 = t244;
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
    *(uint8_t*)0x7fff001feecf = t245;
    *(uint8_t*)0x7fff001feece = t246;
    *(uint8_t*)0x7fff001feecd = t247;
    *(uint8_t*)0x7fff001feecc = t248;
    *(uint8_t*)0x7fff001feecb = t249;
    *(uint8_t*)0x7fff001feeca = t250;
    *(uint8_t*)0x7fff001feec9 = t251;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001fef2f = t259;
    *(uint8_t*)0x7fff001fef2e = t260;
    *(uint8_t*)0x7fff001fef2d = t261;
    *(uint8_t*)0x7fff001fef2c = t262;
    *(uint8_t*)0x7fff001fef2b = t263;
    *(uint8_t*)0x7fff001fef2a = t264;
    *(uint8_t*)0x7fff001fef29 = t265;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t266;
    *(uint8_t*)0x7fff001fef3e = t267;
    *(uint8_t*)0x7fff001fef3d = t268;
    *(uint8_t*)0x7fff001fef3c = t269;
    *(uint8_t*)0x7fff001fef3b = t270;
    *(uint8_t*)0x7fff001fef3a = t271;
    *(uint8_t*)0x7fff001fef39 = t272;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t273;
    *(uint8_t*)0x7fff001fef46 = t274;
    *(uint8_t*)0x7fff001fef45 = t275;
    *(uint8_t*)0x7fff001fef44 = t276;
    *(uint8_t*)0x7fff001fef43 = t277;
    *(uint8_t*)0x7fff001fef42 = t278;
    *(uint8_t*)0x7fff001fef41 = t279;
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
    *(uint8_t*)0x7fff001fef67 = t280;
    *(uint8_t*)0x7fff001fef66 = t281;
    *(uint8_t*)0x7fff001fef65 = t282;
    *(uint8_t*)0x7fff001fef64 = t283;
    *(uint8_t*)0x7fff001fef63 = t284;
    *(uint8_t*)0x7fff001fef62 = t285;
    *(uint8_t*)0x7fff001fef61 = t286;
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
    *(uint8_t*)0x7fff001fef97 = t287;
    *(uint8_t*)0x7fff001fef96 = t288;
    *(uint8_t*)0x7fff001fef95 = t289;
    *(uint8_t*)0x7fff001fef94 = t290;
    *(uint8_t*)0x7fff001fef93 = t291;
    *(uint8_t*)0x7fff001fef92 = t292;
    *(uint8_t*)0x7fff001fef91 = t293;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t294;
    *(uint8_t*)0x7fff001fef9e = t295;
    *(uint8_t*)0x7fff001fef9d = t296;
    *(uint8_t*)0x7fff001fef9c = t297;
    *(uint8_t*)0x7fff001fef9b = t298;
    *(uint8_t*)0x7fff001fef9a = t299;
    *(uint8_t*)0x7fff001fef99 = t300;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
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

    // 0x14043f77c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd79d9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd79ea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14073af36: push rbp
    *(uint8_t*)0x7fff001fee37 = t280;
    *(uint8_t*)0x7fff001fee36 = t281;
    *(uint8_t*)0x7fff001fee35 = t282;
    *(uint8_t*)0x7fff001fee34 = t283;
    *(uint8_t*)0x7fff001fee33 = t284;
    *(uint8_t*)0x7fff001fee32 = t285;
    *(uint8_t*)0x7fff001fee31 = t286;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14073af68: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7456a38051ec20c9;

    // 0x14073af7b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7456a38051ec20ca;

    // 0x14073af82: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2836;

    // 0x14073af92: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc443c5465aa734a4;

    // 0x14073afa6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc443c5465aa734a3;

    // 0x14073afec: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2947;

    // 0x14073b005: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t308;
    *(uint8_t*)0x7fff001fedc6 = t309;
    *(uint8_t*)0x7fff001fedc5 = t310;
    *(uint8_t*)0x7fff001fedc4 = t311;
    *(uint8_t*)0x7fff001fedc3 = t312;
    *(uint8_t*)0x7fff001fedc2 = t313;
    *(uint8_t*)0x7fff001fedc1 = t314;
    *(uint64_t*)0x7fff001fedc0 = v2977;

    // 0x14073b011: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t315;
    *(uint8_t*)0x7fff001fed16 = t316;
    *(uint8_t*)0x7fff001fed15 = t317;
    *(uint8_t*)0x7fff001fed14 = t318;
    *(uint8_t*)0x7fff001fed13 = t319;
    *(uint8_t*)0x7fff001fed12 = t320;
    *(uint8_t*)0x7fff001fed11 = t321;
    *(uint64_t*)0x7fff001fed10 = v2996;

    // 0x14073b01c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3015;

    // 0x14073b028: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t322;
    *(uint8_t*)0x7fff001fedd6 = t323;
    *(uint8_t*)0x7fff001fedd5 = t324;
    *(uint8_t*)0x7fff001fedd4 = t325;
    *(uint8_t*)0x7fff001fedd3 = t326;
    *(uint8_t*)0x7fff001fedd2 = t327;
    *(uint8_t*)0x7fff001fedd1 = t328;
    *(uint64_t*)0x7fff001fedd0 = v3028;

    // 0x14073b031: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3041;

    // 0x14073b03d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t329;
    *(uint8_t*)0x7fff001fedae = t330;
    *(uint8_t*)0x7fff001fedad = t331;
    *(uint8_t*)0x7fff001fedac = t332;
    *(uint8_t*)0x7fff001fedab = t333;
    *(uint8_t*)0x7fff001fedaa = t334;
    *(uint8_t*)0x7fff001feda9 = t335;
    *(uint64_t*)0x7fff001feda8 = v3054;

    // 0x14073b054: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3069;

    // 0x14073b05e: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x14073b074: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t336;
    *(uint8_t*)0x7fff001fed7e = t337;
    *(uint8_t*)0x7fff001fed7d = t338;
    *(uint8_t*)0x7fff001fed7c = t339;
    *(uint8_t*)0x7fff001fed7b = t340;
    *(uint8_t*)0x7fff001fed7a = t341;
    *(uint8_t*)0x7fff001fed79 = t342;
    *(uint64_t*)0x7fff001fed78 = v3097;

    // 0x14073b082: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t343;
    *(uint8_t*)0x7fff001fed1e = t344;
    *(uint8_t*)0x7fff001fed1d = t345;
    *(uint8_t*)0x7fff001fed1c = t346;
    *(uint8_t*)0x7fff001fed1b = t347;
    *(uint8_t*)0x7fff001fed1a = t348;
    *(uint8_t*)0x7fff001fed19 = t349;
    *(uint64_t*)0x7fff001fed18 = v3110;

    // 0x14073b090: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t350;
    *(uint8_t*)0x7fff001fed26 = t351;
    *(uint8_t*)0x7fff001fed25 = t352;
    *(uint8_t*)0x7fff001fed24 = t353;
    *(uint8_t*)0x7fff001fed23 = t354;
    *(uint8_t*)0x7fff001fed22 = t355;
    *(uint8_t*)0x7fff001fed21 = t356;
    *(uint64_t*)0x7fff001fed20 = v3123;

    // 0x14073b0a1: mov qword ptr [rdi + rdx], r12
    *(uint64_t*)0x7fff001fed08 = v3095;

    // 0x14073b0c9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t357;
    *(uint8_t*)0x7fff001fed86 = t358;
    *(uint8_t*)0x7fff001fed85 = t359;
    *(uint8_t*)0x7fff001fed84 = t360;
    *(uint8_t*)0x7fff001fed83 = t361;
    *(uint8_t*)0x7fff001fed82 = t362;
    *(uint8_t*)0x7fff001fed81 = t363;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14073b127: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3297;

    // 0x14073b137: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd64c58ff01b11571;

    // 0x14073b13d: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3333;

    // 0x14073b150: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd64c58ff01b11572;

    // 0x14073b159: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3363;

    // 0x14073b1b7: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2868;

    // 0x14073b1c2: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3494;

    // 0x14073b254: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3644;

    // 0x14073b2a8: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073b2b0: cmp rdi, r9
    *(bytes<0>*)<sym> = v3742;

    // 0x14073b2c4: mov qword ptr [rax + r11], rdi
    *(uint64_t*)0x7fff001fed08 = v3812;

    // 0x14073b2d7: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3848;

    // 0x14073b30f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3916;

    // 0x14073b3e9: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v4173;

    // 0x14073b43c: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001fed0f = t364;
    *(uint8_t*)0x7fff001fed0e = t365;
    *(uint8_t*)0x7fff001fed0d = t366;
    *(uint8_t*)0x7fff001fed0c = t367;
    *(uint8_t*)0x7fff001fed0b = t368;
    *(uint8_t*)0x7fff001fed0a = t369;
    *(uint8_t*)0x7fff001fed09 = t370;
    *(uint64_t*)0x7fff001fed08 = v4259;

    // 0x14073b456: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x33867cfe35d877fd;

    // 0x14073b486: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4351;

    // 0x14073b526: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4537;

    // 0x14073b582: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5113aded0c7803cf;

    // 0x14073b5b8: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v4708;

    // 0x14073b5c9: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v4737;

    // 0x14073b6da: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x14073b6ef: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5088;

    // 0x14073b708: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5116;

    // 0x14073b73e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t371;
    *(uint8_t*)0x7fff001fed46 = t372;
    *(uint8_t*)0x7fff001fed45 = t373;
    *(uint8_t*)0x7fff001fed44 = t374;
    *(uint8_t*)0x7fff001fed43 = t375;
    *(uint8_t*)0x7fff001fed42 = t376;
    *(uint8_t*)0x7fff001fed41 = t377;
    *(uint64_t*)0x7fff001fed40 = v5187;

    // 0x14073b74b: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v4795;

    // 0x14073b82f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5466;

    // 0x14073b84c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t378;
    *(uint8_t*)0x7fff001fed6e = t379;
    *(uint8_t*)0x7fff001fed6d = t380;
    *(uint8_t*)0x7fff001fed6c = t381;
    *(uint8_t*)0x7fff001fed6b = t382;
    *(uint8_t*)0x7fff001fed6a = t383;
    *(uint8_t*)0x7fff001fed69 = t384;
    *(uint64_t*)0x7fff001fed68 = v5494;

    // 0x14073b867: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v4384;

    // 0x14073b892: mov qword ptr [r11 + rcx], r12
    *(uint64_t*)0x7fff001fed08 = v5566;

    // 0x14073b8ad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcb87fef3e7c96f85;

    // 0x14073b931: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5759;

    // 0x14073b97f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5848;

    // 0x14073b990: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5868;

    // 0x14073b99e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t385;
    *(uint8_t*)0x7fff001fede6 = t386;
    *(uint8_t*)0x7fff001fede5 = t387;
    *(uint8_t*)0x7fff001fede4 = t388;
    *(uint8_t*)0x7fff001fede3 = t389;
    *(uint8_t*)0x7fff001fede2 = t390;
    *(uint8_t*)0x7fff001fede1 = t391;
    *(uint64_t*)0x7fff001fede0 = v5889;

    // 0x14073b9b7: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5921;

    // 0x14073b9d0: and r8d, 0x147d79e
    *(bytes<0>*)<sym> = t392;

    // 0x14073b9d9: cmp rax, rdx
    *(bytes<0>*)<sym> = t393;

    // 0x14073b9df: or ebx, r8d
    *(bytes<0>*)<sym> = t394;

    // 0x14073b9e2: cmp rdx, rsi
    *(bytes<0>*)<sym> = t395;

    // 0x14073b9e5: adc edi, 0
    *(bytes<0>*)<sym> = t396;

    // 0x14073b9e8: sub edi, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x14073b9ea: add edi, 0x20a3ebcf
    *(bytes<0>*)<sym> = t398;

    // 0x14073ba35: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v5627;

    // 0x14073ba4a: mov qword ptr [rax], r11
    *(uint64_t*)0x7fff001fee40 = v5767;

    // 0x14073ba4d: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v6167;

    // 0x14073ba68: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6213;

    // 0x14073ba78: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6242;

    // 0x14073ba87: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
    *(uint64_t*)0x7fff001fee70 = v6266;

    // 0x14073ba9b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6289;

    // 0x14073bb02: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6393;

    // 0x14073bb0d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6410;

    // 0x14073bb25: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6443;

    // 0x14073bb41: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6478;

    // 0x14073bbb9: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t413;
    *(uint8_t*)0x7fff001feece = t414;
    *(uint8_t*)0x7fff001feecd = t415;
    *(uint8_t*)0x7fff001feecc = t416;
    *(uint8_t*)0x7fff001feecb = t417;
    *(uint8_t*)0x7fff001feeca = t418;
    *(uint8_t*)0x7fff001feec9 = t419;
    *(uint64_t*)0x7fff001feec8 = v6613;

    // 0x14073bc21: mov qword ptr [r10 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v6760;

    // 0x14073bc76: mov qword ptr [r10 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t420;
    *(uint8_t*)0x7fff001fef3e = t421;
    *(uint8_t*)0x7fff001fef3d = t422;
    *(uint8_t*)0x7fff001fef3c = t423;
    *(uint8_t*)0x7fff001fef3b = t424;
    *(uint8_t*)0x7fff001fef3a = t425;
    *(uint8_t*)0x7fff001fef39 = t426;
    *(uint64_t*)0x7fff001fef38 = v6866;

    // 0x14073bc8c: mov qword ptr [r10 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t427;
    *(uint8_t*)0x7fff001fef66 = t428;
    *(uint8_t*)0x7fff001fef65 = t429;
    *(uint8_t*)0x7fff001fef64 = t430;
    *(uint8_t*)0x7fff001fef63 = t431;
    *(uint8_t*)0x7fff001fef62 = t432;
    *(uint8_t*)0x7fff001fef61 = t433;
    *(uint64_t*)0x7fff001fef60 = v6891;

    // 0x14073bcc9: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
    *(uint64_t*)0x7fff001fefb0 = v6983;

    // 0x14073bcf2: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t441;
    *(uint8_t*)0x7fff001fefde = t442;
    *(uint8_t*)0x7fff001fefdd = t443;
    *(uint8_t*)0x7fff001fefdc = t444;
    *(uint8_t*)0x7fff001fefdb = t445;
    *(uint8_t*)0x7fff001fefda = t446;
    *(uint8_t*)0x7fff001fefd9 = t447;
    *(uint64_t*)0x7fff001fefd8 = v7032;

    // 0x14073bd3c: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7099;

    // 0x1403a46b4: lock inc dword ptr [rax]
    *(uint8_t*)0x6bb = 0x0;
    *(uint8_t*)0x6ba = 0x0;
    *(uint8_t*)0x6b9 = 0x0;
    *(uint8_t*)0x6b8 = 0x1;
    *(uint32_t*)0x6b8 = 0x1;

    // 0x1403a46b9: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7284;

    // 0x1416501d5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7304;

    // 0x1416501e6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7325;

    // 0x140cfd708: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x41;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v7256;

    // 0x140cfd717: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xb1;
    *(uint8_t*)0x7fff001fed86 = 0xe5;
    *(uint8_t*)0x7fff001fed85 = 0xdb;
    *(uint8_t*)0x7fff001fed84 = 0xa6;
    *(uint8_t*)0x7fff001fed83 = 0x9a;
    *(uint8_t*)0x7fff001fed82 = 0x80;
    *(uint8_t*)0x7fff001fed81 = 0xfa;
    *(uint64_t*)0x7fff001fed80 = v7386;

    // 0x140cfd723: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t448;
    *(uint8_t*)0x7fff001fedbe = t449;
    *(uint8_t*)0x7fff001fedbd = t450;
    *(uint8_t*)0x7fff001fedbc = t451;
    *(uint8_t*)0x7fff001fedbb = t452;
    *(uint8_t*)0x7fff001fedba = t453;
    *(uint8_t*)0x7fff001fedb9 = t454;
    *(uint64_t*)0x7fff001fedb8 = v7399;

    // 0x140cfd74e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x71ea0f1ccaf9104d;

    // 0x140cfd751: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140cfd761: cmp r14, rax
    *(bytes<0>*)<sym> = 0x71ea0f1ccaf9104e;

    // 0x140cfd76a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7456;

    // 0x140cfd77a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf9c68428ed73a7ba;

    // 0x140cfd780: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7488;

    // 0x140cfd78e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf9c68428ed73a7b9;

    // 0x140cfd7a1: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t455;
    *(uint8_t*)0x7fff001fee16 = t456;
    *(uint8_t*)0x7fff001fee15 = t457;
    *(uint8_t*)0x7fff001fee14 = t458;
    *(uint8_t*)0x7fff001fee13 = t459;
    *(uint8_t*)0x7fff001fee12 = t460;
    *(uint8_t*)0x7fff001fee11 = t461;
    *(uint64_t*)0x7fff001fee10 = v7412;

    // 0x140cfd7cc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t462;
    *(uint8_t*)0x7fff001fed1e = t463;
    *(uint8_t*)0x7fff001fed1d = t464;
    *(uint8_t*)0x7fff001fed1c = t465;
    *(uint8_t*)0x7fff001fed1b = t466;
    *(uint8_t*)0x7fff001fed1a = t467;
    *(uint8_t*)0x7fff001fed19 = t468;
    *(uint64_t*)0x7fff001fed18 = v7575;

    // 0x140cfd7de: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v7604;

    // 0x140cfd7f3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t469;
    *(uint8_t*)0x7fff001fecfe = t470;
    *(uint8_t*)0x7fff001fecfd = t471;
    *(uint8_t*)0x7fff001fecfc = t472;
    *(uint8_t*)0x7fff001fecfb = t473;
    *(uint8_t*)0x7fff001fecfa = t474;
    *(uint8_t*)0x7fff001fecf9 = t475;
    *(uint64_t*)0x7fff001fecf8 = v7619;

    // 0x140cfd802: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t476;
    *(uint8_t*)0x7fff001fed36 = t477;
    *(uint8_t*)0x7fff001fed35 = t478;
    *(uint8_t*)0x7fff001fed34 = t479;
    *(uint8_t*)0x7fff001fed33 = t480;
    *(uint8_t*)0x7fff001fed32 = t481;
    *(uint8_t*)0x7fff001fed31 = t482;
    *(uint64_t*)0x7fff001fed30 = v7632;

    // 0x140cfd811: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v7645;

    // 0x140cfd825: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t483;
    *(uint8_t*)0x7fff001fecf6 = t484;
    *(uint8_t*)0x7fff001fecf5 = t485;
    *(uint8_t*)0x7fff001fecf4 = t486;
    *(uint8_t*)0x7fff001fecf3 = t487;
    *(uint8_t*)0x7fff001fecf2 = t488;
    *(uint8_t*)0x7fff001fecf1 = t489;
    *(uint64_t*)0x7fff001fecf0 = v7660;

    // 0x140cfd83c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t490;
    *(uint8_t*)0x7fff001fed2e = t491;
    *(uint8_t*)0x7fff001fed2d = t492;
    *(uint8_t*)0x7fff001fed2c = t493;
    *(uint8_t*)0x7fff001fed2b = t494;
    *(uint8_t*)0x7fff001fed2a = t495;
    *(uint8_t*)0x7fff001fed29 = t496;
    *(uint64_t*)0x7fff001fed28 = v7675;

    // 0x140cfd843: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t497;

    // 0x140cfd84b: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t431;
    *(uint8_t*)0x7fff001fee2a = t432;
    *(uint8_t*)0x7fff001fee29 = t433;
    *(uint32_t*)0x7fff001fee28 = v7688;

    // 0x140cfd856: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7698;

    // 0x140cfd865: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7711;

    // 0x140cfd874: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t498;
    *(uint8_t*)0x7fff001fecd6 = t499;
    *(uint8_t*)0x7fff001fecd5 = t500;
    *(uint8_t*)0x7fff001fecd4 = t501;
    *(uint8_t*)0x7fff001fecd3 = t502;
    *(uint8_t*)0x7fff001fecd2 = t503;
    *(uint8_t*)0x7fff001fecd1 = t504;
    *(uint64_t*)0x7fff001fecd0 = v7724;

    // 0x140cfd89b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7673;

    // 0x140cfd8d6: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v7242;

    // 0x140cfd90c: cmp r15, r12
    *(bytes<0>*)<sym> = v7809;

    // 0x140cfd916: cmp r12, r11
    *(bytes<0>*)<sym> = v7866;

    // 0x140cfd929: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7986;

    // 0x140cfd981: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v7658;

    // 0x140cfd9fd: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x7047c353bbf294e4;

    // 0x140cfda09: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8251;

    // 0x140cfda17: mov qword ptr [rdx + r9], r13
    *(uint64_t*)0x7fff001fecb0 = v7993;

    // 0x140cfda6e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t505;
    *(uint8_t*)0x7fff001fee06 = t506;
    *(uint8_t*)0x7fff001fee05 = t507;
    *(uint8_t*)0x7fff001fee04 = t508;
    *(uint8_t*)0x7fff001fee03 = t509;
    *(uint8_t*)0x7fff001fee02 = t510;
    *(uint8_t*)0x7fff001fee01 = t511;
    *(uint64_t*)0x7fff001fee00 = v8373;

    // 0x140cfdaa0: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v8441;

    // 0x140cfdab1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8462;

    // 0x140cfdac9: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t512;
    *(uint8_t*)0x7fff001fed26 = t513;
    *(uint8_t*)0x7fff001fed25 = t514;
    *(uint8_t*)0x7fff001fed24 = t515;
    *(uint8_t*)0x7fff001fed23 = t516;
    *(uint8_t*)0x7fff001fed22 = t517;
    *(uint8_t*)0x7fff001fed21 = t518;
    *(uint64_t*)0x7fff001fed20 = v8498;

    // 0x140cfdaed: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x46;
    *(uint8_t*)0x7fff001fed9e = 0xc3;
    *(uint8_t*)0x7fff001fed9d = 0x98;
    *(uint8_t*)0x7fff001fed9c = 0xc9;
    *(uint8_t*)0x7fff001fed9b = 0xe8;
    *(uint8_t*)0x7fff001fed9a = 0xb6;
    *(uint8_t*)0x7fff001fed99 = 0x67;
    *(uint64_t*)0x7fff001fed98 = v8249;

    // 0x140cfdb0b: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v8566;

    // 0x140cfdbcc: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8639;

    // 0x140cfdc11: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t519;
    *(uint8_t*)0x7fff001fed8e = t520;
    *(uint8_t*)0x7fff001fed8d = t521;
    *(uint8_t*)0x7fff001fed8c = t522;
    *(uint8_t*)0x7fff001fed8b = t523;
    *(uint8_t*)0x7fff001fed8a = t524;
    *(uint8_t*)0x7fff001fed89 = t525;
    *(uint64_t*)0x7fff001fed88 = v8857;

    // 0x140cfdc42: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8902;

    // 0x140cfdc50: mov dword ptr [rbp - 0x88], r9d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x140cfdc9e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cfdca7: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x140cfdcca: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9061;

    // 0x140cfdcea: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xb4;
    *(uint8_t*)0x7fff001fedc6 = 0x8a;
    *(uint8_t*)0x7fff001fedc5 = 0xd5;
    *(uint8_t*)0x7fff001fedc4 = 0x84;
    *(uint8_t*)0x7fff001fedc3 = 0x63;
    *(uint8_t*)0x7fff001fedc2 = 0x6a;
    *(uint8_t*)0x7fff001fedc1 = 0xa7;
    *(uint64_t*)0x7fff001fedc0 = v9115;

    // 0x140cfdd83: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v9280;

    // 0x140cfdeb2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd6929f26142facc5;

    // 0x140cfdef4: mov dword ptr [rcx + r10], ebx
    *(uint8_t*)0x7fff001fecb3 = t431;
    *(uint8_t*)0x7fff001fecb2 = t432;
    *(uint8_t*)0x7fff001fecb1 = t433;
    *(uint32_t*)0x7fff001fecb0 = v7688;

    // 0x140cfdefe: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9704;

    // 0x140cfdf9e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9892;

    // 0x140cfdfc3: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9651;

    // 0x140cfe001: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe45a51682789fb4b;

    // 0x140cfe036: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10074;

    // 0x140cfe044: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x32;
    *(uint8_t*)0x7fff001fed4e = 0x69;
    *(uint8_t*)0x7fff001fed4d = 0x56;
    *(uint8_t*)0x7fff001fed4c = 0xb3;
    *(uint8_t*)0x7fff001fed4b = 0xbb;
    *(uint8_t*)0x7fff001fed4a = 0x17;
    *(uint8_t*)0x7fff001fed49 = 0xa;
    *(uint64_t*)0x7fff001fed48 = v10103;

    // 0x140cfe109: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x48;
    *(uint8_t*)0x7fff001fed56 = 0x64;
    *(uint8_t*)0x7fff001fed55 = 0xf2;
    *(uint8_t*)0x7fff001fed54 = 0x99;
    *(uint8_t*)0x7fff001fed53 = 0x80;
    *(uint8_t*)0x7fff001fed52 = 0x8b;
    *(uint8_t*)0x7fff001fed51 = 0x9;
    *(uint64_t*)0x7fff001fed50 = v10322;

    // 0x140cfe127: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xe9;
    *(uint8_t*)0x7fff001fed5e = 0x1e;
    *(uint8_t*)0x7fff001fed5d = 0x1c;
    *(uint8_t*)0x7fff001fed5c = 0xf4;
    *(uint8_t*)0x7fff001fed5b = 0x9a;
    *(uint8_t*)0x7fff001fed5a = 0xd3;
    *(uint8_t*)0x7fff001fed59 = 0x65;
    *(uint64_t*)0x7fff001fed58 = v10360;

    // 0x140cfe148: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10399;

    // 0x140cfe16c: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10282;

    // 0x140cfe199: movdqu xmm0, xmmword ptr [rcx + rbx]
    *(bytes<0>*)<sym> = t526;

    // 0x140cfe1b8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x14;
    *(uint8_t*)0x7fff001fed6e = 0x1c;
    *(uint8_t*)0x7fff001fed6d = 0xf2;
    *(uint8_t*)0x7fff001fed6c = 0xf4;
    *(uint8_t*)0x7fff001fed6b = 0xc8;
    *(uint8_t*)0x7fff001fed6a = 0x43;
    *(uint8_t*)0x7fff001fed69 = 0x19;
    *(uint64_t*)0x7fff001fed68 = v10514;

    // 0x140cfe23e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x11;
    *(uint8_t*)0x7fff001fedf6 = 0x33;
    *(uint8_t*)0x7fff001fedf5 = 0x2f;
    *(uint8_t*)0x7fff001fedf4 = 0xb4;
    *(uint8_t*)0x7fff001fedf3 = 0x25;
    *(uint8_t*)0x7fff001fedf2 = 0xf;
    *(uint8_t*)0x7fff001fedf1 = 0xa3;
    *(uint64_t*)0x7fff001fedf0 = v10680;

    // 0x140cfe249: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10545;

    // 0x140cfe282: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10772;

    // 0x140cfe2e0: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x4d;
    *(uint8_t*)0x7fff001fed7e = 0xe7;
    *(uint8_t*)0x7fff001fed7d = 0xd2;
    *(uint8_t*)0x7fff001fed7c = 0x11;
    *(uint8_t*)0x7fff001fed7b = 0xe0;
    *(uint8_t*)0x7fff001fed7a = 0x44;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v10894;

    // 0x140cfe353: and r11d, 0x24d5a7
    *(bytes<0>*)<sym> = t527;

    // 0x140cfe35a: cmp rsi, r8
    *(bytes<0>*)<sym> = t528;

    // 0x140cfe35d: adc r9d, 0
    *(bytes<0>*)<sym> = t529;

    // 0x140cfe364: cmp rsi, rax
    *(bytes<0>*)<sym> = t530;

    // 0x140cfe367: sbb r9d, r11d
    *(bytes<0>*)<sym> = t531;

    // 0x140cfe36a: add r9d, 0x126ad3
    *(bytes<0>*)<sym> = t532;

    // 0x140cfe3b3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11196;

    // 0x140cfe436: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10990;

    // 0x140cfe468: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10865;

    // 0x140cfe473: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t533;
    *(uint8_t*)0x7fff001fee16 = t534;
    *(uint8_t*)0x7fff001fee15 = t535;
    *(uint8_t*)0x7fff001fee14 = t536;
    *(uint8_t*)0x7fff001fee13 = t537;
    *(uint8_t*)0x7fff001fee12 = t538;
    *(uint8_t*)0x7fff001fee11 = t539;
    *(uint64_t*)0x7fff001fee10 = v11452;

    // 0x140cfe4cc: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11576;

    // 0x140cfe4d7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t540;
    *(uint8_t*)0x7fff001fedfe = t541;
    *(uint8_t*)0x7fff001fedfd = t542;
    *(uint8_t*)0x7fff001fedfc = t543;
    *(uint8_t*)0x7fff001fedfb = t544;
    *(uint8_t*)0x7fff001fedfa = t545;
    *(uint8_t*)0x7fff001fedf9 = t546;
    *(uint64_t*)0x7fff001fedf8 = v11598;

    // 0x140cfe51d: or ebx, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x140cfe520: cmp rsi, rdi
    *(bytes<0>*)<sym> = t548;

    // 0x140cfe523: adc r12d, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x140cfe529: cmp rsi, rcx
    *(bytes<0>*)<sym> = v11653;

    // 0x140cfe52c: sbb r12d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x140cfe539: or eax, r11d
    *(bytes<0>*)<sym> = t551;

    // 0x140cfe53c: lea ebx, [r14 + r11]
    *(bytes<0>*)<sym> = t551;

    // 0x140cfe54f: and edi, edx
    *(bytes<0>*)<sym> = t552;

    // 0x140cfe567: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t553;

    // 0x140cfe56b: or r15d, eax
    *(bytes<0>*)<sym> = t553;

    // 0x140cfe570: cmp r8d, edi
    *(bytes<0>*)<sym> = t554;

    // 0x140cfe57a: cmp ebx, edi
    *(bytes<0>*)<sym> = t554;

    // 0x140cfe580: add r9d, esi
    *(bytes<0>*)<sym> = t555;

    // 0x140cfe586: and edi, edx
    *(bytes<0>*)<sym> = t556;

    // 0x140cfe588: sub r9d, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x140cfe58b: sub r9d, r8d
    *(bytes<0>*)<sym> = t558;

    // 0x140cfe58e: and edx, r9d
    *(bytes<0>*)<sym> = t559;

    // 0x140cfe5a3: or r9d, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x140cfe5a8: cmp r10d, edi
    *(bytes<0>*)<sym> = t561;

    // 0x140cfe5ae: add eax, esi
    *(bytes<0>*)<sym> = t562;

    // 0x140cfe5b3: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t563;

    // 0x140cfe5bc: and r10d, esi
    *(bytes<0>*)<sym> = t564;

    // 0x140cfe5bf: or r10d, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x140cfe5c4: cmp edx, edi
    *(bytes<0>*)<sym> = t566;

    // 0x140cfe5d4: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecbf = v8967;
    *(uint8_t*)0x7fff001fecbe = v8968;
    *(uint8_t*)0x7fff001fecbd = v8969;
    *(uint8_t*)0x7fff001fecbc = v8970;
    *(uint8_t*)0x7fff001fecbb = v8971;
    *(uint8_t*)0x7fff001fecba = v8972;
    *(uint8_t*)0x7fff001fecb9 = v8973;
    *(uint8_t*)0x7fff001fecb8 = v8974;
    *(uint8_t*)0x7fff001fecb7 = v8975;
    *(uint8_t*)0x7fff001fecb6 = v8976;
    *(uint8_t*)0x7fff001fecb5 = v8977;
    *(uint8_t*)0x7fff001fecb4 = v8978;
    *(uint8_t*)0x7fff001fecb3 = v9698;
    *(uint8_t*)0x7fff001fecb2 = v9699;
    *(uint8_t*)0x7fff001fecb1 = v9700;
    *(uint128_t*)0x7fff001fecb0 = v10484;

    // 0x140cfe5f1: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12049;

    // 0x140cfe5f5: add r15d, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x140cfe5f8: neg r15d
    *(bytes<0>*)<sym> = t568;

    // 0x140cfe5fd: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t569;

    // 0x140cfe607: and ecx, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x140cfe60a: or ecx, eax
    *(bytes<0>*)<sym> = t571;

    // 0x140cfe60c: add ecx, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x140cfe60f: add r14d, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x140cfe612: add r14d, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x140cfe615: sub r14d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x140cfe697: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t575;

    // 0x140cfe706: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x4d;
    *(uint8_t*)0x7fff001fee46 = 0xe7;
    *(uint8_t*)0x7fff001fee45 = 0xd2;
    *(uint8_t*)0x7fff001fee44 = 0x11;
    *(uint8_t*)0x7fff001fee43 = 0xe0;
    *(uint8_t*)0x7fff001fee42 = 0x44;
    *(uint8_t*)0x7fff001fee41 = 0x4;
    *(uint64_t*)0x7fff001fee40 = v12412;

    // 0x140cfe70e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12425;

    // 0x140cfe717: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t576;
    *(uint8_t*)0x7fff001fee76 = t577;
    *(uint8_t*)0x7fff001fee75 = t578;
    *(uint8_t*)0x7fff001fee74 = t579;
    *(uint8_t*)0x7fff001fee73 = t580;
    *(uint8_t*)0x7fff001fee72 = t581;
    *(uint8_t*)0x7fff001fee71 = t582;
    *(uint64_t*)0x7fff001fee70 = v12438;

    // 0x140cfe720: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t583;
    *(uint8_t*)0x7fff001fee8e = t584;
    *(uint8_t*)0x7fff001fee8d = t585;
    *(uint8_t*)0x7fff001fee8c = t586;
    *(uint8_t*)0x7fff001fee8b = t587;
    *(uint8_t*)0x7fff001fee8a = t588;
    *(uint8_t*)0x7fff001fee89 = t589;
    *(uint64_t*)0x7fff001fee88 = v12451;

    // 0x140cfe725: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t590;
    *(uint8_t*)0x7fff001fef2e = t591;
    *(uint8_t*)0x7fff001fef2d = t592;
    *(uint8_t*)0x7fff001fef2c = t593;
    *(uint8_t*)0x7fff001fef2b = t594;
    *(uint8_t*)0x7fff001fef2a = t595;
    *(uint8_t*)0x7fff001fef29 = t596;
    *(uint64_t*)0x7fff001fef28 = v12230;

    // 0x140cfe72d: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12312;

    // 0x140cfe755: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t597;
    *(uint8_t*)0x7fff001fefa6 = t598;
    *(uint8_t*)0x7fff001fefa5 = t599;
    *(uint8_t*)0x7fff001fefa4 = t600;
    *(uint8_t*)0x7fff001fefa3 = t601;
    *(uint8_t*)0x7fff001fefa2 = t602;
    *(uint8_t*)0x7fff001fefa1 = t603;
    *(uint64_t*)0x7fff001fefa0 = v12529;

    // 0x140cfe75d: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t604;
    *(uint8_t*)0x7fff001fefae = t605;
    *(uint8_t*)0x7fff001fefad = t606;
    *(uint8_t*)0x7fff001fefac = t607;
    *(uint8_t*)0x7fff001fefab = t608;
    *(uint8_t*)0x7fff001fefaa = t609;
    *(uint8_t*)0x7fff001fefa9 = t610;
    *(uint64_t*)0x7fff001fefa8 = v12537;

    // 0x140cfe819: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12758;

    // 0x140cfe85a: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v12823;

    // 0x1403af722: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1403af727;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t611;

    // 0x1403af72f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x1403af733;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t612;
    *(uint8_t*)0x7fff001feff6 = t613;
    *(uint8_t*)0x7fff001feff5 = t614;
    *(uint8_t*)0x7fff001feff4 = t615;
    *(uint8_t*)0x7fff001feff3 = t616;
    *(uint8_t*)0x7fff001feff2 = t617;
    *(uint8_t*)0x7fff001feff1 = t618;
    *(uint64_t*)0x7fff001feff0 = v13048;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t619;
    *(uint8_t*)0x7fff001fefee = t620;
    *(uint8_t*)0x7fff001fefed = t621;
    *(uint8_t*)0x7fff001fefec = t622;
    *(uint8_t*)0x7fff001fefeb = t623;
    *(uint8_t*)0x7fff001fefea = t624;
    *(uint8_t*)0x7fff001fefe9 = t625;
    *(uint64_t*)0x7fff001fefe8 = v13056;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t626;
    *(uint8_t*)0x7fff001fefe6 = t627;
    *(uint8_t*)0x7fff001fefe5 = t628;
    *(uint8_t*)0x7fff001fefe4 = t629;
    *(uint8_t*)0x7fff001fefe3 = t630;
    *(uint8_t*)0x7fff001fefe2 = t631;
    *(uint8_t*)0x7fff001fefe1 = t632;
    *(uint64_t*)0x7fff001fefe0 = v13088;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t633;
    *(uint8_t*)0x7fff001fefde = t634;
    *(uint8_t*)0x7fff001fefdd = t635;
    *(uint8_t*)0x7fff001fefdc = t636;
    *(uint8_t*)0x7fff001fefdb = t637;
    *(uint8_t*)0x7fff001fefda = t638;
    *(uint8_t*)0x7fff001fefd9 = t639;
    *(uint64_t*)0x7fff001fefd8 = v13086;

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
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;
```
