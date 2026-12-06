# Devirtualized pseudocode — chain bdll_1803df38d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803df38d` |
| seed | `0x6cc06d43b1f6c548` |
| insns_emulated | `4000` |
| expected_insns | `1951` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6815d3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1852 |
| raw mem_writes | 5549 |
| stmts after lifting | 3649 |
| constant-only writes before fold | 2363 |
| constant-only writes after fold  | 2363 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 1602 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6815d5
```

## CSE common sub-expressions

```
    t1 = (v3157 - v3025)
    t2 = (v3169 - v3131)
    t3 = (v3190 + v3182)
    t4 = (v3131 + v3159)
    t5 = (v3255 - v3248)
    t6 = (v3265 + v3257)
    t7 = (v3285 + v3221)
    t8 = (v3946 - v3786)
    t9 = (v3939 + v3948)
   t10 = (v3964 + v3956)
   t11 = (v3948 + v3976)
   t12 = (v3991 + v3983)
   t13 = (v4152 - v4089)
   t14 = (v4154 + v4143)
   t15 = (v4170 + v4162)
   t16 = (v4235 - v4231)
   t17 = (v4231 + v4135)
   t18 = (v4283 + v4150)
   t19 = (v4318 - v4001)
   t20 = (v4320 - v4274)
   t21 = (v4336 + v4328)
   t22 = (v4350 - v4346)
   t23 = (v4366 + v4358)
   t24 = (v4376 + v4346)
   t25 = (v4455 - v4316)
   t26 = (v6343 + v3161)
   t27 = (v6345 - v6339)
   t28 = (v6339 + v4290)
   t29 = concat(extract<63:8>(v8472), 0x0)
   t30 = (v9701 ^ v9697)
   t31 = (v9703 * v9697)
   t32 = (v9714 >> 0x3c)
   t33 = (v9723 >> 0x20)
   t34 = (v9725 >> (zext<64>(extract<7:0>(v9716)) & 0x3f))
   t35 = (v9732 ^ v9710)
   t36 = (v9749 * v9697)
   t37 = (v9762 ^ v9760)
   t38 = (v9764 * v9760)
   t39 = (v9775 >> 0x3c)
   t40 = (v9784 >> 0x20)
   t41 = (v9786 >> (zext<64>(extract<7:0>(v9777)) & 0x3f))
   t42 = (v9793 ^ v9771)
   t43 = (v9800 * v9760)
   t44 = (v9756 ^ v9807)
   t45 = (v9818 ^ v9811)
   t46 = (v9829 ^ v9827)
   t47 = (v9831 * v9827)
   t48 = (v9842 >> 0x3c)
   t49 = (v9851 >> 0x20)
   t50 = (v9853 >> (zext<64>(extract<7:0>(v9844)) & 0x3f))
   t51 = (v9860 ^ v9838)
   t52 = (v9867 * v9827)
   t53 = (v9874 ^ v9807)
   t54 = (v9885 ^ v9878)
   t55 = (v9887 | v9820)
   t56 = concat(extract<63:8>(v9820), ((v9951 == 1) ? 0x1 : 0x0))
   t57 = (v9957 ^ v9955)
   t58 = (v9959 * v9955)
   t59 = (v9970 >> 0x3c)
   t60 = (v9979 >> 0x20)
   t61 = (v9981 >> (zext<64>(extract<7:0>(v9972)) & 0x3f))
   t62 = (v9988 ^ v9966)
   t63 = (v9995 * v9955)
   t64 = concat(extract<63:8>(v9820), 0x0)
   t65 = (v10002 ^ v9807)
   t66 = concat(0x0, ((v10037 == 1) ? 0x1 : 0x0))
   t67 = (v10045 ^ v10043)
   t68 = (v10047 * v10043)
   t69 = (v10058 >> 0x3c)
   t70 = (v10067 >> 0x20)
   t71 = (v10069 >> (zext<64>(extract<7:0>(v10060)) & 0x3f))
   t72 = (v10076 ^ v10054)
   t73 = (v10094 * v10043)
   t74 = (v10101 ^ v9807)
   t75 = (v10125 - v9487)
   t76 = (v10157 + v10149)
   t77 = (v10677 + v10669)
   t78 = (v10687 + v10669)
   t79 = (v10746 - v10733)
   t80 = (v10716 - v10733)
   t81 = (v10789 + v10779)
   t82 = (v10799 + v10653)
   t83 = (v10919 - v10934)
   t84 = -(v10948)
   t85 = -(v10972)
   t86 = (v10980 + v10966)
   t87 = (v10882 - v11065)
   t88 = (v11088 + v11081)
   t89 = (v11147 - v11176)
   t90 = (v11178 + v6454)
   t91 = (v11194 - v11176)
   t92 = (v11219 + v11227)
   t93 = -(v11237)
   t94 = (v11237 + v11239)
   t95 = (v11245 - v11239)
   t96 = -(v11291)
   t97 = (v11487 + v11511)
   t98 = (v11519 * v11511)
   t99 = (v11521 + v11487)
  t100 = (v11525 - v11515)
  t101 = (v11515 + v11149)
  t102 = (v11562 + v11554)
  t103 = concat(extract<63:8>(v11511), 0x1)
  t104 = (v11718 - v11714)
  t105 = (v11748 - v11714)
  t106 = (v11772 + v11764)
  t107 = (v11788 + v11714)
  t108 = (v11812 + v11804)
  t109 = (v11836 - v10891)
  t110 = (v11846 + v11838)
  t111 = (v12001 + v12005)
  t112 = (v12434 + v10105)
  t113 = (v12504 + v12496)
  t114 = (v13108 * v13106)
  t115 = (v13114 >> 0x20)
  t116 = (v13123 >> 0x3c)
  t117 = (v13116 >> (zext<64>(extract<7:0>(v13125)) & 0x3f))
  t118 = (v13110 ^ v13132)
  t119 = (v13170 * v13106)
  t120 = (v13177 ^ v12944)
  t121 = (v13232 * v13181)
  t122 = (v13238 ^ v13234)
  t123 = zext<?>(v13260)
  t124 = (v13270 * v13181)
  t125 = (v13276 ^ v13272)
  t126 = (((~(v13325) & ~(v13329)) == 1) ? v13278 : v13321)
  t127 = (v13333 * v13181)
  t128 = (v13339 ^ v12944)
  t129 = (v13352 ^ v13335)
  t130 = (v13366 * v13181)
  t131 = (v13372 - v13368)
  t132 = extract<63:56>(v2059)
  t133 = extract<55:48>(v2059)
  t134 = extract<47:40>(v2059)
  t135 = extract<39:32>(v2059)
  t136 = extract<31:24>(v2059)
  t137 = extract<23:16>(v2059)
  t138 = extract<15:8>(v2059)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2247)
  t189 = extract<55:48>(v2247)
  t190 = extract<47:40>(v2247)
  t191 = extract<39:32>(v2247)
  t192 = extract<31:24>(v2247)
  t193 = extract<23:16>(v2247)
  t194 = extract<15:8>(v2247)
  t195 = extract<63:56>(v2058)
  t196 = extract<55:48>(v2058)
  t197 = extract<47:40>(v2058)
  t198 = extract<39:32>(v2058)
  t199 = extract<31:24>(v2058)
  t200 = extract<23:16>(v2058)
  t201 = extract<15:8>(v2058)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2805)
  t217 = extract<55:48>(v2805)
  t218 = extract<47:40>(v2805)
  t219 = extract<39:32>(v2805)
  t220 = extract<31:24>(v2805)
  t221 = extract<23:16>(v2805)
  t222 = extract<15:8>(v2805)
  t223 = extract<63:56>(v2942)
  t224 = extract<55:48>(v2942)
  t225 = extract<47:40>(v2942)
  t226 = extract<39:32>(v2942)
  t227 = extract<31:24>(v2942)
  t228 = extract<23:16>(v2942)
  t229 = extract<15:8>(v2942)
  t230 = extract<63:56>(v2986)
  t231 = extract<55:48>(v2986)
  t232 = extract<47:40>(v2986)
  t233 = extract<39:32>(v2986)
  t234 = extract<31:24>(v2986)
  t235 = extract<23:16>(v2986)
  t236 = extract<15:8>(v2986)
  t237 = extract<63:56>(v3012)
  t238 = extract<55:48>(v3012)
  t239 = extract<47:40>(v3012)
  t240 = extract<39:32>(v3012)
  t241 = extract<31:24>(v3012)
  t242 = extract<23:16>(v3012)
  t243 = extract<15:8>(v3012)
  t244 = extract<63:56>(v3027)
  t245 = extract<55:48>(v3027)
  t246 = extract<47:40>(v3027)
  t247 = extract<39:32>(v3027)
  t248 = extract<31:24>(v3027)
  t249 = extract<23:16>(v3027)
  t250 = extract<15:8>(v3027)
  t251 = extract<63:56>(v3040)
  t252 = extract<55:48>(v3040)
  t253 = extract<47:40>(v3040)
  t254 = extract<39:32>(v3040)
  t255 = extract<31:24>(v3040)
  t256 = extract<23:16>(v3040)
  t257 = extract<15:8>(v3040)
  t258 = extract<63:56>(v3053)
  t259 = extract<55:48>(v3053)
  t260 = extract<47:40>(v3053)
  t261 = extract<39:32>(v3053)
  t262 = extract<31:24>(v3053)
  t263 = extract<23:16>(v3053)
  t264 = extract<15:8>(v3053)
  t265 = extract<63:56>(v3066)
  t266 = extract<55:48>(v3066)
  t267 = extract<47:40>(v3066)
  t268 = extract<39:32>(v3066)
  t269 = extract<31:24>(v3066)
  t270 = extract<23:16>(v3066)
  t271 = extract<15:8>(v3066)
  t272 = extract<63:56>(v3092)
  t273 = extract<55:48>(v3092)
  t274 = extract<47:40>(v3092)
  t275 = extract<39:32>(v3092)
  t276 = extract<31:24>(v3092)
  t277 = extract<23:16>(v3092)
  t278 = extract<15:8>(v3092)
  t279 = extract<63:56>(v3161)
  t280 = extract<55:48>(v3161)
  t281 = extract<47:40>(v3161)
  t282 = extract<39:32>(v3161)
  t283 = extract<31:24>(v3161)
  t284 = extract<23:16>(v3161)
  t285 = extract<15:8>(v3161)
  t286 = extract<63:56>(v3159)
  t287 = extract<55:48>(v3159)
  t288 = extract<47:40>(v3159)
  t289 = extract<39:32>(v3159)
  t290 = extract<31:24>(v3159)
  t291 = extract<23:16>(v3159)
  t292 = extract<15:8>(v3159)
  t293 = extract<63:56>(v4290)
  t294 = extract<55:48>(v4290)
  t295 = extract<47:40>(v4290)
  t296 = extract<39:32>(v4290)
  t297 = extract<31:24>(v4290)
  t298 = extract<23:16>(v4290)
  t299 = extract<15:8>(v4290)
  t300 = extract<63:56>(v4463)
  t301 = extract<55:48>(v4463)
  t302 = extract<47:40>(v4463)
  t303 = extract<39:32>(v4463)
  t304 = extract<31:24>(v4463)
  t305 = extract<23:16>(v4463)
  t306 = extract<15:8>(v4463)
  t307 = extract<63:56>(v6373)
  t308 = extract<55:48>(v6373)
  t309 = extract<47:40>(v6373)
  t310 = extract<39:32>(v6373)
  t311 = extract<31:24>(v6373)
  t312 = extract<23:16>(v6373)
  t313 = extract<15:8>(v6373)
  t314 = (v10015 - v10022)
  t315 = extract<63:56>(v10105)
  t316 = extract<55:48>(v10105)
  t317 = extract<47:40>(v10105)
  t318 = extract<39:32>(v10105)
  t319 = extract<31:24>(v10105)
  t320 = extract<23:16>(v10105)
  t321 = extract<15:8>(v10105)
  t322 = extract<63:56>(v10823)
  t323 = extract<55:48>(v10823)
  t324 = extract<47:40>(v10823)
  t325 = extract<39:32>(v10823)
  t326 = extract<31:24>(v10823)
  t327 = extract<23:16>(v10823)
  t328 = extract<15:8>(v10823)
  t329 = extract<63:56>(v11126)
  t330 = extract<55:48>(v11126)
  t331 = extract<47:40>(v11126)
  t332 = extract<39:32>(v11126)
  t333 = extract<31:24>(v11126)
  t334 = extract<23:16>(v11126)
  t335 = extract<15:8>(v11126)
  t336 = extract<63:56>(v11894)
  t337 = extract<55:48>(v11894)
  t338 = extract<47:40>(v11894)
  t339 = extract<39:32>(v11894)
  t340 = extract<31:24>(v11894)
  t341 = extract<23:16>(v11894)
  t342 = extract<15:8>(v11894)
  t343 = extract<63:56>(v11907)
  t344 = extract<55:48>(v11907)
  t345 = extract<47:40>(v11907)
  t346 = extract<39:32>(v11907)
  t347 = extract<31:24>(v11907)
  t348 = extract<23:16>(v11907)
  t349 = extract<15:8>(v11907)
  t350 = extract<63:56>(v11341)
  t351 = extract<55:48>(v11341)
  t352 = extract<47:40>(v11341)
  t353 = extract<39:32>(v11341)
  t354 = extract<31:24>(v11341)
  t355 = extract<23:16>(v11341)
  t356 = extract<15:8>(v11341)
  t357 = extract<63:56>(v11477)
  t358 = extract<55:48>(v11477)
  t359 = extract<47:40>(v11477)
  t360 = extract<39:32>(v11477)
  t361 = extract<31:24>(v11477)
  t362 = extract<23:16>(v11477)
  t363 = extract<15:8>(v11477)
  t364 = extract<63:56>(v11572)
  t365 = extract<55:48>(v11572)
  t366 = extract<47:40>(v11572)
  t367 = extract<39:32>(v11572)
  t368 = extract<31:24>(v11572)
  t369 = extract<23:16>(v11572)
  t370 = extract<15:8>(v11572)
  t371 = extract<63:56>(v11828)
  t372 = extract<55:48>(v11828)
  t373 = extract<47:40>(v11828)
  t374 = extract<39:32>(v11828)
  t375 = extract<31:24>(v11828)
  t376 = extract<23:16>(v11828)
  t377 = extract<15:8>(v11828)
  t378 = extract<63:56>(v12007)
  t379 = extract<55:48>(v12007)
  t380 = extract<47:40>(v12007)
  t381 = extract<39:32>(v12007)
  t382 = extract<31:24>(v12007)
  t383 = extract<23:16>(v12007)
  t384 = extract<15:8>(v12007)
  t385 = extract<63:56>(v12337)
  t386 = extract<55:48>(v12337)
  t387 = extract<47:40>(v12337)
  t388 = extract<39:32>(v12337)
  t389 = extract<31:24>(v12337)
  t390 = extract<23:16>(v12337)
  t391 = extract<15:8>(v12337)
  t392 = extract<63:56>(v12938)
  t393 = extract<55:48>(v12938)
  t394 = extract<47:40>(v12938)
  t395 = extract<39:32>(v12938)
  t396 = extract<31:24>(v12938)
  t397 = extract<23:16>(v12938)
  t398 = extract<15:8>(v12938)
  t399 = extract<63:56>(v12942)
  t400 = extract<55:48>(v12942)
  t401 = extract<47:40>(v12942)
  t402 = extract<39:32>(v12942)
  t403 = extract<31:24>(v12942)
  t404 = extract<23:16>(v12942)
  t405 = extract<15:8>(v12942)
  t406 = extract<63:56>(v12962)
  t407 = extract<55:48>(v12962)
  t408 = extract<47:40>(v12962)
  t409 = extract<39:32>(v12962)
  t410 = extract<31:24>(v12962)
  t411 = extract<23:16>(v12962)
  t412 = extract<15:8>(v12962)
  t413 = extract<63:56>(v12958)
  t414 = extract<55:48>(v12958)
  t415 = extract<47:40>(v12958)
  t416 = extract<39:32>(v12958)
  t417 = extract<31:24>(v12958)
  t418 = extract<23:16>(v12958)
  t419 = extract<15:8>(v12958)
  t420 = extract<63:56>(v12916)
  t421 = extract<55:48>(v12916)
  t422 = extract<47:40>(v12916)
  t423 = extract<39:32>(v12916)
  t424 = extract<31:24>(v12916)
  t425 = extract<23:16>(v12916)
  t426 = extract<15:8>(v12916)
  t427 = extract<63:56>(v12972)
  t428 = extract<55:48>(v12972)
  t429 = extract<47:40>(v12972)
  t430 = extract<39:32>(v12972)
  t431 = extract<31:24>(v12972)
  t432 = extract<23:16>(v12972)
  t433 = extract<15:8>(v12972)
  t434 = extract<63:56>(v12950)
  t435 = extract<55:48>(v12950)
  t436 = extract<47:40>(v12950)
  t437 = extract<39:32>(v12950)
  t438 = extract<31:24>(v12950)
  t439 = extract<23:16>(v12950)
  t440 = extract<15:8>(v12950)
  t441 = extract<63:56>(v13098)
  t442 = extract<55:48>(v13098)
  t443 = extract<47:40>(v13098)
  t444 = extract<39:32>(v13098)
  t445 = extract<31:24>(v13098)
  t446 = extract<23:16>(v13098)
  t447 = extract<15:8>(v13098)
  t448 = extract<63:56>(v13100)
  t449 = extract<55:48>(v13100)
  t450 = extract<47:40>(v13100)
  t451 = extract<39:32>(v13100)
  t452 = extract<31:24>(v13100)
  t453 = extract<23:16>(v13100)
  t454 = extract<15:8>(v13100)
  t455 = extract<31:0>(v13240)
  t456 = -(v13287)
  t457 = extract<63:56>(v12944)
  t458 = extract<55:48>(v12944)
  t459 = extract<47:40>(v12944)
  t460 = extract<39:32>(v12944)
  t461 = extract<31:24>(v12944)
  t462 = extract<23:16>(v12944)
  t463 = extract<15:8>(v12944)
  t464 = extract<7:0>(v13368)
  t465 = (0x2 * extract<7:0>(v13368))
  t466 = (0x3 * extract<7:0>(v13368))
  t467 = (0x4 * extract<7:0>(v13368))
  t468 = (0x5 * extract<7:0>(v13368))
  t469 = (0x6 * extract<7:0>(v13368))
  t470 = (0x7 * extract<7:0>(v13368))
  t471 = (0x8 * extract<7:0>(v13368))
  t472 = (0x9 * extract<7:0>(v13368))
  t473 = (0xa * extract<7:0>(v13368))
  t474 = (0xb * extract<7:0>(v13368))
  t475 = (0xc * extract<7:0>(v13368))
  t476 = (0xd * extract<7:0>(v13368))
  t477 = (0xe * extract<7:0>(v13368))
  t478 = (0xf * extract<7:0>(v13368))
  t479 = (0x10 * extract<7:0>(v13368))
  t480 = (0x11 * extract<7:0>(v13368))
  t481 = (0x12 * extract<7:0>(v13368))
  t482 = (0x13 * extract<7:0>(v13368))
  t483 = (0x14 * extract<7:0>(v13368))
  t484 = (0x15 * extract<7:0>(v13368))
  t485 = (0x16 * extract<7:0>(v13368))
  t486 = (0x17 * extract<7:0>(v13368))
  t487 = (0x18 * extract<7:0>(v13368))
  t488 = (0x19 * extract<7:0>(v13368))
  t489 = (0x1a * extract<7:0>(v13368))
  t490 = (0x1b * extract<7:0>(v13368))
  t491 = (0x1c * extract<7:0>(v13368))
  t492 = (0x1d * extract<7:0>(v13368))
  t493 = (0x1e * extract<7:0>(v13368))
  t494 = (0x1f * extract<7:0>(v13368))
  t495 = (0x20 * extract<7:0>(v13368))
  t496 = (0x21 * extract<7:0>(v13368))
  t497 = (0x22 * extract<7:0>(v13368))
  t498 = (0x23 * extract<7:0>(v13368))
  t499 = (0x24 * extract<7:0>(v13368))
  t500 = (0x25 * extract<7:0>(v13368))
  t501 = (0x26 * extract<7:0>(v13368))
  t502 = (0x27 * extract<7:0>(v13368))
  t503 = (0x28 * extract<7:0>(v13368))
  t504 = (0x29 * extract<7:0>(v13368))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18151c6c2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810d4fb8: mov rbp, rsp
    rbp = v2770;

    // 0x1810d4fc2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810d4fcd: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1810d4fd9: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1810d4fe5: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1810d4fed: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1810d5031: mov rsi, rdx
    rsi = v2886;

    // 0x1810d5034: mov r11, rdx
    r11 = v2886;

    // 0x1810d5042: mov rdx, rsi
    rdx = v2903;

    // 0x1810d5055: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1810d5061: imul rsi, r8
    rsi = v2934;

    // 0x1810d5072: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1810d5090: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1810d509f: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1810d50a7: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1810d50b6: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1810d50c5: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1810d50d4: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1810d50e3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1810d50f2: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1810d5144: mov r8, r11
    r8 = v2890;

    // 0x1810d5147: mov rdi, rsi
    rdi = v3025;

    // 0x1810d514a: sub r8, rsi
    r8 = t1;

    // 0x1810d514d: mov rdx, r8
    rdx = v3161;

    // 0x1810d5154: sub rdx, rcx
    rdx = t2;

    // 0x1810d5161: add rsi, rdx
    rsi = t3;

    // 0x1810d516f: add rcx, rdi
    rcx = t4;

    // 0x1810d5172: mov r11, rdi
    r11 = v3159;

    // 0x1810d517c: add rcx, rsi
    rcx = v3213;

    // 0x1810d519a: mov rdx, r8
    rdx = v3161;

    // 0x1810d519d: sub rdx, rax
    rdx = t5;

    // 0x1810d51aa: add r8, rdx
    r8 = t6;

    // 0x1810d51ba: mov rax, rdx
    rax = v3277;

    // 0x1810d51d2: mov r9, rcx
    r9 = v3244;

    // 0x1810d51d8: mov rdi, rcx
    rdi = v3244;

    // 0x1810d51ef: add rax, r11
    rax = t7;

    // 0x1810d51fa: or rsi, rdx
    rsi = v3324;

    // 0x1810d5207: mov r11, rax
    r11 = v3357;

    // 0x1810d5210: sub rcx, rax
    rcx = v3244;

    // 0x1810d5213: mov rdx, rax
    rdx = v3357;

    // 0x1810d5230: or rdi, rcx
    rdi = v3417;

    // 0x1810d523d: mov rbx, rdi
    rbx = v3471;

    // 0x1810d5240: xor rbx, r11
    rbx = v3478;

    // 0x1810d5247: mov rcx, rbx
    rcx = v3489;

    // 0x1810d524e: mov r9, rbx
    r9 = v3489;

    // 0x1810d5265: mov r14, rdi
    r14 = v3471;

    // 0x1810d5268: xor r14, rbx
    r14 = v3525;

    // 0x1810d526f: mov rcx, r14
    rcx = v3536;

    // 0x1810d5276: mov r15, r14
    r15 = v3536;

    // 0x1810d52a8: mov r14, rdi
    r14 = v3471;

    // 0x1810d52ab: xor r14, r11
    r14 = v3599;

    // 0x1810d52b2: mov rcx, r14
    rcx = v3610;

    // 0x1810d52b9: mov r15, r14
    r15 = v3610;

    // 0x1810d52c0: shr r15, cl
    r15 = v3625;

    // 0x1810d52e8: xor rdi, r14
    rdi = v3669;

    // 0x1810d52ef: mov rcx, rdi
    rcx = v3678;

    // 0x1810d52f6: mov r15, rdi
    r15 = v3678;

    // 0x1810d5334: imul r8, rdi
    r8 = v3375;

    // 0x1810d5338: mov r9, rdi
    r9 = v3762;

    // 0x1810d5346: mov rcx, rbx
    rcx = v3786;

    // 0x1810d5367: add rax, rdi
    rax = v3829;

    // 0x1810d5396: imul rax, r9
    rax = v3893;

    // 0x1810d539a: mov rcx, rbx
    rcx = v3786;

    // 0x1810d53bc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3040;

    // 0x1810d53c3: sub rcx, rbx
    rcx = t8;

    // 0x1810d53c6: add rax, rcx
    rax = t9;

    // 0x1810d53d3: add rdx, rax
    rdx = t10;

    // 0x1810d53e3: add rcx, rax
    rcx = t11;

    // 0x1810d53f0: add rdi, rcx
    rdi = t12;

    // 0x1810d53f3: mov r11, qword ptr [rbp - 0x38]
    r11 = v2831;

    // 0x1810d53f7: mov r8, r11
    r8 = v4001;

    // 0x1810d5414: mov r9, r8
    r9 = v4005;

    // 0x1810d5428: mov rsi, r13
    rsi = v3155;

    // 0x1810d5440: mov r14, rbx
    r14 = v3786;

    // 0x1810d5462: mov r13, r14
    r13 = v4089;

    // 0x1810d5476: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3159;

    // 0x1810d547d: mov rdx, rdi
    rdx = v4150;

    // 0x1810d5480: sub rdx, r14
    rdx = t13;

    // 0x1810d5483: add rdx, rcx
    rdx = t14;

    // 0x1810d5490: add rcx, rdx
    rcx = t15;

    // 0x1810d54bb: mov r14, qword ptr [rbp - 0x18]
    r14 = v2873;

    // 0x1810d54bf: imul rcx, r14
    rcx = v4172;

    // 0x1810d54c3: mov rdx, r8
    rdx = v4210;

    // 0x1810d54c6: sub rdx, rcx
    rdx = t16;

    // 0x1810d54c9: add rcx, r13
    rcx = t17;

    // 0x1810d54e2: mov r8, r10
    r8 = v2833;

    // 0x1810d54f5: lea r10, [rdx + rdi]
    r10 = t18;

    // 0x1810d5500: mov r13, rdx
    r13 = v4283;

    // 0x1810d550a: mov r9, rdi
    r9 = v4150;

    // 0x1810d550d: mov rdx, r10
    rdx = v4290;

    // 0x1810d5510: sub rdx, r11
    rdx = t19;

    // 0x1810d5513: sub rdx, rcx
    rdx = t20;

    // 0x1810d5520: add rdi, rdx
    rdi = t21;

    // 0x1810d5523: imul rdi, r14
    rdi = v4338;

    // 0x1810d552a: sub rax, rdi
    rax = t22;

    // 0x1810d5537: add rdx, rax
    rdx = t23;

    // 0x1810d553d: add rcx, rdi
    rcx = t24;

    // 0x1810d5544: add rcx, rdx
    rcx = v4384;

    // 0x1810d557f: sub rax, r9
    rax = t25;

    // 0x1810d5589: mov rsi, r8
    rsi = v4272;

    // 0x1810d559f: mov rax, r12
    rax = v4268;

    // 0x1810d55b3: mov rax, r12
    rax = v4268;

    // 0x1810d55c3: mov rdx, rdi
    rdx = v4406;

    // 0x1810d55c6: sub rdx, r12
    rdx = v4573;

    // 0x1810d55c9: mov r8, rdi
    r8 = v4406;

    // 0x1810d55f8: or r8, rdx
    r8 = v4621;

    // 0x1810d5606: mov rdx, r8
    rdx = v4698;

    // 0x1810d560d: mov rax, qword ptr [rbp - 0x50]
    rax = v3864;

    // 0x1810d5611: sub r15, rax
    r15 = v3935;

    // 0x1810d5629: mov rax, r15
    rax = v4765;

    // 0x1810d5630: mov r10, rbx
    r10 = v4757;

    // 0x1810d5637: or r10, rax
    r10 = v4774;

    // 0x1810d5648: mov rax, r10
    rax = v4790;

    // 0x1810d5656: sub rcx, r10
    rcx = v4830;

    // 0x1810d567f: or rbx, r15
    rbx = v4765;

    // 0x1810d5697: mov rdi, rbx
    rdi = v4925;

    // 0x1810d569a: xor rdi, rax
    rdi = v4932;

    // 0x1810d56a1: mov rcx, rdi
    rcx = v4943;

    // 0x1810d56a8: mov rsi, rdi
    rsi = v4943;

    // 0x1810d56bf: mov r15, rbx
    r15 = v4925;

    // 0x1810d56c2: xor r15, rdi
    r15 = v4979;

    // 0x1810d56c9: mov rcx, r15
    rcx = v4990;

    // 0x1810d56d0: mov r9, r15
    r9 = v4990;

    // 0x1810d5703: mov r9, rbx
    r9 = v4925;

    // 0x1810d5706: xor r9, rax
    r9 = v5053;

    // 0x1810d570d: mov rcx, r9
    rcx = v5064;

    // 0x1810d5714: mov r15, r9
    r15 = v5064;

    // 0x1810d5742: xor rbx, r9
    rbx = v5123;

    // 0x1810d5749: mov rcx, rbx
    rcx = v5132;

    // 0x1810d5750: mov r15, rbx
    r15 = v5132;

    // 0x1810d5798: add r10, rcx
    r10 = v5241;

    // 0x1810d579e: imul rax, r10
    rax = v5243;

    // 0x1810d57a2: mov rsi, rcx
    rsi = v5241;

    // 0x1810d57fb: mov r8, r15
    r8 = v5374;

    // 0x1810d57fe: mov r12, r11
    r12 = v4525;

    // 0x1810d581e: or rdx, rcx
    rdx = v5290;

    // 0x1810d582b: mov r10, rdx
    r10 = v5464;

    // 0x1810d582e: xor r10, rdi
    r10 = v5471;

    // 0x1810d5835: mov rcx, r10
    rcx = v5482;

    // 0x1810d583c: mov rsi, r10
    rsi = v5482;

    // 0x1810d5853: mov rbx, rdx
    rbx = v5464;

    // 0x1810d5856: xor rbx, r10
    rbx = v5518;

    // 0x1810d585d: mov rcx, rbx
    rcx = v5529;

    // 0x1810d5864: mov r11, rbx
    r11 = v5529;

    // 0x1810d5886: mov r10, rdx
    r10 = v5464;

    // 0x1810d5889: xor r10, rdi
    r10 = v5580;

    // 0x1810d5890: mov rcx, r10
    rcx = v5591;

    // 0x1810d5897: mov rbx, r10
    rbx = v5591;

    // 0x1810d58d2: xor rdx, r10
    rdx = v5663;

    // 0x1810d58d9: mov rcx, rdx
    rcx = v5672;

    // 0x1810d58e0: mov r11, rdx
    r11 = v5672;

    // 0x1810d594f: or r8, rax
    r8 = v5821;

    // 0x1810d595f: mov r15, qword ptr [rbp - 0x60]
    r15 = v3762;

    // 0x1810d5966: mov rax, qword ptr [rbp - 0xb0]
    rax = v4406;

    // 0x1810d596d: mov rsi, rax
    rsi = v5901;

    // 0x1810d5973: mov rcx, rsi
    rcx = v5905;

    // 0x1810d5979: mov r13, qword ptr [rbp - 0x88]
    r13 = v4268;

    // 0x1810d5980: sub r13, rax
    r13 = v5922;

    // 0x1810d5983: mov rax, r13
    rax = v5924;

    // 0x1810d5996: lea rdi, [r8 + r13]
    rdi = v5856;

    // 0x1810d59a6: mov r12, qword ptr [rbp - 0x58]
    r12 = v4603;

    // 0x1810d59c1: or rax, rdi
    rax = v5952;

    // 0x1810d59ce: mov r10, rax
    r10 = v6033;

    // 0x1810d59d8: mov rcx, r10
    rcx = v6051;

    // 0x1810d59df: mov rdx, r10
    rdx = v6051;

    // 0x1810d59f6: mov r11, rax
    r11 = v6033;

    // 0x1810d5a00: mov rcx, r11
    rcx = v6098;

    // 0x1810d5a07: mov r14, r11
    r14 = v6098;

    // 0x1810d5a3e: mov r10, rax
    r10 = v6033;

    // 0x1810d5a48: mov rcx, r10
    rcx = v6176;

    // 0x1810d5a4f: mov r11, r10
    r11 = v6176;

    // 0x1810d5a89: mov rcx, rax
    rcx = v6248;

    // 0x1810d5a90: mov r10, rax
    r10 = v6248;

    // 0x1810d5ac1: or rax, r15
    rax = v5894;

    // 0x1810d5ac4: imul rax, qword ptr [rbp - 0xd0]
    rax = v4463;

    // 0x1810d5acc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4434;

    // 0x1810d5ad0: add rcx, qword ptr [rbp - 0x28]
    rcx = t26;

    // 0x1810d5ad4: sub rcx, rax
    rcx = t27;

    // 0x1810d5adf: add rax, qword ptr [rbp - 0xd8]
    rax = t28;

    // 0x1810d5ae6: add rax, rcx
    rax = v6365;

    // 0x1810d5aed: mov r14, qword ptr [rbp - 0x88]
    r14 = v4268;

    // 0x1810d5af4: add r8, r14
    r8 = v5856;

    // 0x1810d5b0f: or r9, rax
    r9 = v6404;

    // 0x1810d5b2b: mov rax, qword ptr [rbp - 0x10]
    rax = v4005;

    // 0x1810d5b40: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6478;

    // 0x1810d5b4f: mov r12, rdi
    r12 = v6492;

    // 0x1810d5b60: sub rdi, r14
    rdi = v6513;

    // 0x1810d5b6d: mov rcx, r14
    rcx = v6392;

    // 0x1810d5b7a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4406;

    // 0x1810d5b9f: or rax, r13
    rax = v6557;

    // 0x1810d5bac: mov r10, rax
    r10 = v6613;

    // 0x1810d5baf: xor r10, rsi
    r10 = v6620;

    // 0x1810d5bb6: mov rcx, r10
    rcx = v6631;

    // 0x1810d5bbd: mov r9, r10
    r9 = v6631;

    // 0x1810d5bd1: mov r11, rax
    r11 = v6613;

    // 0x1810d5bd4: xor r11, r15
    r11 = v6660;

    // 0x1810d5bdb: mov rcx, r11
    rcx = v6671;

    // 0x1810d5be2: mov r13, r11
    r13 = v6671;

    // 0x1810d5c18: mov r11, rax
    r11 = v6613;

    // 0x1810d5c1b: xor r11, rsi
    r11 = v6738;

    // 0x1810d5c22: mov rcx, r11
    rcx = v6760;

    // 0x1810d5c29: mov r15, r11
    r15 = v6760;

    // 0x1810d5c50: or rcx, r10
    rcx = v6731;

    // 0x1810d5c61: xor rax, r10
    rax = v6843;

    // 0x1810d5c68: mov rcx, rax
    rcx = v6852;

    // 0x1810d5c6f: mov r15, rax
    r15 = v6852;

    // 0x1810d5c9a: imul rdi, rcx
    rdi = v6515;

    // 0x1810d5c9e: mov r10, rcx
    r10 = v6913;

    // 0x1810d5ca1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4268;

    // 0x1810d5ca8: mov r15, rsi
    r15 = v6926;

    // 0x1810d5cbd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5879;

    // 0x1810d5cd4: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4406;

    // 0x1810d5ce0: mov r11, rsi
    r11 = v6926;

    // 0x1810d5cfe: mov r13, qword ptr [rbp - 0x78]
    r13 = v4064;

    // 0x1810d5d14: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4272;

    // 0x1810d5d1b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4283;

    // 0x1810d5d32: mov r8, qword ptr [rbp - 0x18]
    r8 = v2873;

    // 0x1810d5d36: imul rax, r8
    rax = v7105;

    // 0x1810d5d3a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2903;

    // 0x1810d5d44: mov rdx, rcx
    rdx = v7129;

    // 0x1810d5d54: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2831;

    // 0x1810d5d62: add rdi, rcx
    rdi = v7159;

    // 0x1810d5d69: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4005;

    // 0x1810d5d7b: mov rax, r9
    rax = v7200;

    // 0x1810d5d81: mov rdi, rdx
    rdi = v7149;

    // 0x1810d5d98: imul rbx, r8
    rbx = v7192;

    // 0x1810d5d9c: imul rcx, r10
    rcx = v7224;

    // 0x1810d5da4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4210;

    // 0x1810d5e02: add rdx, r14
    rdx = v7363;

    // 0x1810d5e16: add rcx, rdx
    rcx = v7380;

    // 0x1810d5e2a: mov rcx, rdi
    rcx = v7212;

    // 0x1810d5e2d: mov rdx, r9
    rdx = v7200;

    // 0x1810d5e46: mov r11, rdx
    r11 = v7450;

    // 0x1810d5e53: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3079;

    // 0x1810d5e5a: mov rdx, rdi
    rdx = v7462;

    // 0x1810d5e5d: xor rdx, rax
    rdx = v7460;

    // 0x1810d5e64: mov rcx, rdx
    rcx = v7473;

    // 0x1810d5e6b: mov rsi, rdx
    rsi = v7473;

    // 0x1810d5e75: imul r9, r10
    r9 = v7442;

    // 0x1810d5e83: mov rbx, rsi
    rbx = v7521;

    // 0x1810d5e90: mov rsi, rdi
    rsi = v7462;

    // 0x1810d5e93: mov r10, rdi
    r10 = v7462;

    // 0x1810d5e96: xor rsi, rax
    rsi = v7527;

    // 0x1810d5e9d: mov rcx, rsi
    rcx = v7540;

    // 0x1810d5ea4: mov rdx, rsi
    rdx = v7540;

    // 0x1810d5eb8: mov r8, r10
    r8 = v7531;

    // 0x1810d5ebb: xor r8, rdi
    r8 = v7569;

    // 0x1810d5ec2: mov rcx, r8
    rcx = v7580;

    // 0x1810d5ec9: mov r11, r8
    r11 = v7580;

    // 0x1810d5ef1: mov r8, rax
    r8 = v7640;

    // 0x1810d5f05: mov rsi, r10
    rsi = v7531;

    // 0x1810d5f08: xor rsi, rax
    rsi = v7660;

    // 0x1810d5f0f: mov rcx, rsi
    rcx = v7671;

    // 0x1810d5f16: mov rdi, rsi
    rdi = v7671;

    // 0x1810d5f6f: mov rdi, r10
    rdi = v7531;

    // 0x1810d5f72: xor rdi, rsi
    rdi = v7797;

    // 0x1810d5f79: mov rcx, rdi
    rcx = v7808;

    // 0x1810d5f80: mov r8, rdi
    r8 = v7808;

    // 0x1810d5fcb: sub rax, r9
    rax = v7912;

    // 0x1810d5fd5: mov rax, r12
    rax = v7007;

    // 0x1810d5ffd: mov r11, r12
    r11 = v7007;

    // 0x1810d6091: mov rbx, r10
    rbx = v8224;

    // 0x1810d6094: xor rbx, rdi
    rbx = v8231;

    // 0x1810d609b: mov rcx, rbx
    rcx = v8242;

    // 0x1810d60a2: mov rdx, rbx
    rdx = v8242;

    // 0x1810d60a9: shr rdx, cl
    rdx = v8257;

    // 0x1810d60b6: mov r8, r10
    r8 = v8224;

    // 0x1810d60b9: xor r8, r11
    r8 = v8271;

    // 0x1810d60c0: mov rcx, r8
    rcx = v8282;

    // 0x1810d60c7: mov rax, r8
    rax = v8282;

    // 0x1810d6102: mov rdi, r10
    rdi = v8224;

    // 0x1810d6105: xor rdi, rdx
    rdi = v8356;

    // 0x1810d610c: mov rcx, rdi
    rcx = v8367;

    // 0x1810d6113: mov r8, rdi
    r8 = v8367;

    // 0x1810d6149: mov rdi, r10
    rdi = v8224;

    // 0x1810d614c: xor rdi, rdx
    rdi = v8430;

    // 0x1810d6153: mov rcx, rdi
    rcx = v8441;

    // 0x1810d615a: mov r8, rdi
    r8 = v8441;

    // 0x1810d616e: mov r11, qword ptr [rbp - 0x70]
    r11 = v6373;

    // 0x1810d6172: mov r12, qword ptr [rbp - 0x60]
    r12 = v6434;

    // 0x1810d617a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6492;

    // 0x1810d6181: mov r11b, byte ptr [rbp - 4]
    r11 = t29;

    // 0x1810d62d8: mov r10, qword ptr [rbp - 0x20]
    r10 = v7171;

    // 0x1810d62ea: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7275;

    // 0x1810d62ee: mov r10, qword ptr [rbp - 0x30]
    r10 = v7294;

    // 0x1810d62f2: mov r11, qword ptr [rbp - 0x48]
    r11 = v7392;

    // 0x1810d6371: mov r13, qword ptr [rbp - 0x158]
    r13 = v7914;

    // 0x1810d637c: add r13, qword ptr [rbp - 0x160]
    r13 = v7897;

    // 0x1810d638d: mov r9, qword ptr [rbp - 0x118]
    r9 = v3079;

    // 0x1810d6394: mov rsi, r9
    rsi = v9266;

    // 0x1810d6397: xor rsi, rdx
    rsi = v9264;

    // 0x1810d639e: mov rcx, rsi
    rcx = v9277;

    // 0x1810d63a5: mov rax, rsi
    rax = v9277;

    // 0x1810d63b9: mov r8, r9
    r8 = v9266;

    // 0x1810d63bc: mov r10, r9
    r10 = v9266;

    // 0x1810d63bf: xor r8, rdi
    r8 = v9306;

    // 0x1810d63c6: mov rcx, r8
    rcx = v9319;

    // 0x1810d63cd: mov r9, r8
    r9 = v9319;

    // 0x1810d63ff: mov rdi, r10
    rdi = v9310;

    // 0x1810d6402: xor rdi, rdx
    rdi = v9386;

    // 0x1810d6409: mov rcx, rdi
    rcx = v9397;

    // 0x1810d6410: mov r8, rdi
    r8 = v9397;

    // 0x1810d6431: mov r15, qword ptr [rbp - 0x40]
    r15 = v4272;

    // 0x1810d6438: mov r11, qword ptr [rbp - 0x18]
    r11 = v2873;

    // 0x1810d644d: sub rdx, r13
    rdx = v9477;

    // 0x1810d6450: imul rdx, rdi
    rdx = v9479;

    // 0x1810d6464: mov rdi, r10
    rdi = v9310;

    // 0x1810d6467: xor rdi, rsi
    rdi = v9500;

    // 0x1810d646e: mov rcx, rdi
    rcx = v9511;

    // 0x1810d6475: mov r8, rdi
    r8 = v9511;

    // 0x1810d6486: mov rsi, r11
    rsi = v9457;

    // 0x1810d64a2: mov r9, rdi
    r9 = v9584;

    // 0x1810d64b3: mov r8, r10
    r8 = v9310;

    // 0x1810d64b6: xor r8, rdi
    r8 = v9590;

    // 0x1810d64bd: mov rcx, r8
    rcx = v9601;

    // 0x1810d64c4: mov r11, r8
    r11 = v9601;

    // 0x1810d64d1: mov r10, r9
    r10 = v9630;

    // 0x1810d64e9: mov rax, r11
    rax = v9661;

    // 0x1810d64ec: sub rax, r13
    rax = v9679;

    // 0x1810d64fc: mov r14, qword ptr [rbp - 0x98]
    r14 = v3066;

    // 0x1810d6503: mov r8, r14
    r8 = v9699;

    // 0x1810d6506: xor r8, rsi
    r8 = t30;

    // 0x1810d6509: imul r8, rsi
    r8 = t31;

    // 0x1810d650d: mov rcx, r8
    rcx = v9710;

    // 0x1810d6510: shr rcx, 0x3c
    rcx = t32;

    // 0x1810d6514: mov r9, r8
    r9 = v9710;

    // 0x1810d6517: shr r9, 0x20
    r9 = t33;

    // 0x1810d651b: shr r9, cl
    r9 = t34;

    // 0x1810d652b: xor r9, r8
    r9 = t35;

    // 0x1810d652e: imul r9, rsi
    r9 = t36;

    // 0x1810d653c: mov rsi, r14
    rsi = v9699;

    // 0x1810d653f: xor rsi, rax
    rsi = t37;

    // 0x1810d6542: imul rsi, rax
    rsi = t38;

    // 0x1810d6546: mov rcx, rsi
    rcx = v9771;

    // 0x1810d6549: shr rcx, 0x3c
    rcx = t39;

    // 0x1810d654d: mov r12, rsi
    r12 = v9771;

    // 0x1810d6550: shr r12, 0x20
    r12 = t40;

    // 0x1810d6554: shr r12, cl
    r12 = t41;

    // 0x1810d6557: xor r12, rsi
    r12 = t42;

    // 0x1810d655a: imul r12, rax
    r12 = t43;

    // 0x1810d655e: xor r9, r12
    r9 = t44;

    // 0x1810d656b: xor rsi, r9
    rsi = t45;

    // 0x1810d6578: mov r8, r14
    r8 = v9699;

    // 0x1810d657b: xor r8, rax
    r8 = t46;

    // 0x1810d657e: imul r8, rax
    r8 = t47;

    // 0x1810d6582: mov rcx, r8
    rcx = v9838;

    // 0x1810d6585: shr rcx, 0x3c
    rcx = t48;

    // 0x1810d6589: mov r9, r8
    r9 = v9838;

    // 0x1810d658c: shr r9, 0x20
    r9 = t49;

    // 0x1810d6590: shr r9, cl
    r9 = t50;

    // 0x1810d6593: xor r9, r8
    r9 = t51;

    // 0x1810d6596: imul r9, rax
    r9 = t52;

    // 0x1810d659a: xor r9, r12
    r9 = t53;

    // 0x1810d65a7: xor rcx, r9
    rcx = t54;

    // 0x1810d65b1: mov r15, qword ptr [rbp - 0x78]
    r15 = v4064;

    // 0x1810d65b8: lea rax, [rdx + rdi]
    rax = v9487;

    // 0x1810d65bc: add rax, r13
    rax = v9909;

    // 0x1810d65d8: or rcx, rsi
    rcx = t55;

    // 0x1810d65db: sete sil
    rsi = t56;

    // 0x1810d65e9: mov r10, r14
    r10 = v9699;

    // 0x1810d65ec: xor r10, r8
    r10 = t57;

    // 0x1810d65ef: imul r10, r8
    r10 = t58;

    // 0x1810d65f3: mov rcx, r10
    rcx = v9966;

    // 0x1810d65f6: shr rcx, 0x3c
    rcx = t59;

    // 0x1810d65fa: mov r11, r10
    r11 = v9966;

    // 0x1810d65fd: shr r11, 0x20
    r11 = t60;

    // 0x1810d6601: shr r11, cl
    r11 = t61;

    // 0x1810d6604: xor r11, r10
    r11 = t62;

    // 0x1810d6607: imul r11, r8
    r11 = t63;

    // 0x1810d660b: and sil, r15b
    rsi = t64;

    // 0x1810d660e: mov rbx, r15
    rbx = v9900;

    // 0x1810d6611: xor r11, r12
    r11 = t65;

    // 0x1810d6624: sete r8b
    r8 = t66;

    // 0x1810d6628: mov r11, r8
    r11 = v10039;

    // 0x1810d6635: mov r10, r14
    r10 = v9699;

    // 0x1810d6638: xor r10, r8
    r10 = t67;

    // 0x1810d663b: imul r10, r8
    r10 = t68;

    // 0x1810d663f: mov rcx, r10
    rcx = v10054;

    // 0x1810d6642: shr rcx, 0x3c
    rcx = t69;

    // 0x1810d6646: mov r15, r10
    r15 = v10054;

    // 0x1810d6649: shr r15, 0x20
    r15 = t70;

    // 0x1810d664d: shr r15, cl
    r15 = t71;

    // 0x1810d6657: mov r14, r11
    r14 = v10085;

    // 0x1810d665a: xor r15, r10
    r15 = t72;

    // 0x1810d665d: imul r15, r8
    r15 = t73;

    // 0x1810d6661: xor r15, r12
    r15 = t74;

    // 0x1810d6668: mov rcx, r15
    rcx = v10105;

    // 0x1810d666b: sub rcx, r13
    rcx = v10123;

    // 0x1810d666e: sub rcx, rdx
    rcx = t75;

    // 0x1810d6671: sub rcx, rdi
    rcx = v10133;

    // 0x1810d6674: sub rcx, r9
    rcx = v10141;

    // 0x1810d6681: add rsi, rcx
    rsi = t76;

    // 0x1810d6684: mov r11, qword ptr [rbp - 0x50]
    r11 = v6924;

    // 0x1810d6695: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6613;

    // 0x1810d6699: xor rbx, r8
    rbx = v10176;

    // 0x1810d66a0: mov rcx, rbx
    rcx = v10187;

    // 0x1810d66a7: mov r10, rbx
    r10 = v10187;

    // 0x1810d66bc: sub r10, r13
    r10 = v10227;

    // 0x1810d66c2: sub r10, rdi
    r10 = v10242;

    // 0x1810d66d0: sub r10, r9
    r10 = v10250;

    // 0x1810d66d3: sub r10, rsi
    r10 = v10273;

    // 0x1810d66ea: add rax, r9
    rax = v10299;

    // 0x1810d66ed: add rax, rsi
    rax = v10307;

    // 0x1810d6701: mov r10, r11
    r10 = v10169;

    // 0x1810d6704: add rdx, rcx
    rdx = v10325;

    // 0x1810d670b: mov rax, qword ptr [rbp - 0x168]
    rax = v8777;

    // 0x1810d6719: mov rcx, qword ptr [rbp - 0x170]
    rcx = v8762;

    // 0x1810d6750: mov rdi, rsi
    rdi = v10449;

    // 0x1810d6757: or rax, rdi
    rax = v10404;

    // 0x1810d679f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7738;

    // 0x1810d67ba: or rdx, rsi
    rdx = v10593;

    // 0x1810d67cf: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9237;

    // 0x1810d67d3: or rbx, qword ptr [rbp - 0x80]
    rbx = v7879;

    // 0x1810d67d7: mov rcx, rbx
    rcx = v10632;

    // 0x1810d67f0: add rax, rdi
    rax = v10626;

    // 0x1810d67fb: add rcx, rdx
    rcx = v10661;

    // 0x1810d67fe: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3053;

    // 0x1810d6805: add rdi, rcx
    rdi = t77;

    // 0x1810d6808: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2805;

    // 0x1810d680f: add rsi, rcx
    rsi = t78;

    // 0x1810d681c: mov r8, qword ptr [rbp - 0x40]
    r8 = v4272;

    // 0x1810d682a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9630;

    // 0x1810d6831: or r11, qword ptr [rbp - 0x30]
    r11 = v9459;

    // 0x1810d6835: imul rdi, r11
    rdi = v10679;

    // 0x1810d6839: mov r9, r14
    r9 = v10092;

    // 0x1810d683c: or r9, qword ptr [rbp - 0x18]
    r9 = v9929;

    // 0x1810d6840: mov rcx, rsi
    rcx = v10689;

    // 0x1810d6843: sub rcx, rdi
    rcx = t79;

    // 0x1810d6851: sub rdx, rdi
    rdx = t80;

    // 0x1810d6854: sub rdx, rcx
    rdx = v10771;

    // 0x1810d6857: mov rsi, rcx
    rsi = v10756;

    // 0x1810d6864: add rcx, rdx
    rcx = t81;

    // 0x1810d6867: mov rdx, rdi
    rdx = v10733;

    // 0x1810d686a: add rdx, rax
    rdx = t82;

    // 0x1810d686d: add rdx, rsi
    rdx = v10801;

    // 0x1810d6870: mov rdi, r10
    rdi = v10337;

    // 0x1810d6877: add rdx, rcx
    rdx = v10809;

    // 0x1810d688b: mov rdx, r15
    rdx = v10589;

    // 0x1810d6891: add rdx, rdx
    rdx = v10846;

    // 0x1810d6894: lea rax, [r15 + rcx]
    rax = v10842;

    // 0x1810d6898: mov r12, rax
    r12 = v10861;

    // 0x1810d689b: sub rax, rdx
    rax = v10861;

    // 0x1810d68cc: mov r10, rdx
    r10 = v10911;

    // 0x1810d68cf: mov r14, rdx
    r14 = v10911;

    // 0x1810d68d6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2942;

    // 0x1810d68dd: sub r10, rdx
    r10 = t83;

    // 0x1810d68e4: add rdx, r10
    rdx = v10934;

    // 0x1810d68e7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9002;

    // 0x1810d68ee: sub r8, rdx
    r8 = t84;

    // 0x1810d68f1: mov rsi, rdx
    rsi = v10948;

    // 0x1810d68f4: imul r8, r11
    r8 = v10958;

    // 0x1810d68f8: add r10, r8
    r10 = v10968;

    // 0x1810d68fb: mov r13, r8
    r13 = v10968;

    // 0x1810d68fe: neg r10
    r10 = t85;

    // 0x1810d6905: mov rdx, r15
    rdx = v10589;

    // 0x1810d692d: add r13, rsi
    r13 = t86;

    // 0x1810d693a: sub rax, r13
    rax = t87;

    // 0x1810d693d: add rax, rdx
    rax = t88;

    // 0x1810d6940: sub rax, r10
    rax = v11096;

    // 0x1810d6943: add r13, r10
    r13 = v11065;

    // 0x1810d694a: mov r12, rdi
    r12 = v10817;

    // 0x1810d694d: add r13, rax
    r13 = v11112;

    // 0x1810d6961: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2831;

    // 0x1810d697e: mov rax, qword ptr [rbp - 0x180]
    rax = v2986;

    // 0x1810d6985: sub rcx, rax
    rcx = t89;

    // 0x1810d6988: add rcx, qword ptr [rbp - 0x108]
    rcx = t90;

    // 0x1810d698f: mov rdx, r14
    rdx = v10921;

    // 0x1810d6992: sub rdx, rax
    rdx = t91;

    // 0x1810d699d: sub rcx, rdx
    rcx = v11186;

    // 0x1810d69aa: add rcx, rsi
    rcx = t92;

    // 0x1810d69ad: lea r8, [rdx + rax]
    r8 = v11176;

    // 0x1810d69b1: imul rcx, r11
    rcx = v11229;

    // 0x1810d69b5: mov r10, qword ptr [rbp - 0x88]
    r10 = v4268;

    // 0x1810d69bc: sub r10, r8
    r10 = t93;

    // 0x1810d69bf: add r8, rcx
    r8 = t94;

    // 0x1810d69c2: sub r10, rcx
    r10 = t95;

    // 0x1810d69c5: add rcx, rdx
    rcx = v11239;

    // 0x1810d69c8: mov rdx, r10
    rdx = v11261;

    // 0x1810d69d0: add r8, rdx
    r8 = v11253;

    // 0x1810d69d3: add rcx, rdx
    rcx = v11269;

    // 0x1810d69d6: sub r10, rdx
    r10 = v11261;

    // 0x1810d69d9: neg rcx
    rcx = t96;

    // 0x1810d69e4: add r8, rcx
    r8 = v11283;

    // 0x1810d69e7: sub r10, rcx
    r10 = v11299;

    // 0x1810d69ea: mov rsi, r12
    rsi = v11124;

    // 0x1810d69f1: add r10, r8
    r10 = v11319;

    // 0x1810d6a02: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8224;

    // 0x1810d6a0d: mov r12, rbx
    r12 = v10632;

    // 0x1810d6a26: add rax, rdx
    rax = v11355;

    // 0x1810d6a2d: mov rbx, r9
    rbx = v11353;

    // 0x1810d6a30: add r8, qword ptr [rbp - 0x188]
    r8 = v2999;

    // 0x1810d6a3b: add r12, r8
    r12 = v11387;

    // 0x1810d6a42: mov rcx, r11
    rcx = v10726;

    // 0x1810d6a45: mov r9, qword ptr [rbp - 0x90]
    r9 = v10739;

    // 0x1810d6a4c: or rcx, r9
    rcx = v11418;

    // 0x1810d6a4f: or rcx, rsi
    rcx = v11422;

    // 0x1810d6a5a: add r12, rax
    r12 = v11373;

    // 0x1810d6a5d: mov r15, qword ptr [rbp - 0x190]
    r15 = v3012;

    // 0x1810d6a64: mov r14, r15
    r14 = v11459;

    // 0x1810d6a67: mov rax, qword ptr [rbp - 0xa0]
    rax = v9002;

    // 0x1810d6a6e: sub r14, rax
    r14 = v11461;

    // 0x1810d6a71: imul r14, rcx
    r14 = v11465;

    // 0x1810d6a75: add r14, rax
    r14 = v11473;

    // 0x1810d6a85: mov rdi, r11
    rdi = v10726;

    // 0x1810d6a88: or rdi, qword ptr [rbp - 0x80]
    rdi = v11495;

    // 0x1810d6a8c: or rdi, qword ptr [rbp - 0x10]
    rdi = v11497;

    // 0x1810d6a90: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3159;

    // 0x1810d6a97: lea rdx, [rax + rcx]
    rdx = t97;

    // 0x1810d6a9b: imul rdi, rdx
    rdi = v11513;

    // 0x1810d6aa9: imul r8, rcx
    r8 = t98;

    // 0x1810d6aad: add r8, rax
    r8 = t99;

    // 0x1810d6ab0: mov rax, rsi
    rax = v11335;

    // 0x1810d6ab3: or rax, r9
    rax = v11420;

    // 0x1810d6ab6: sub r8, rdi
    r8 = t100;

    // 0x1810d6abd: add rdi, r13
    rdi = t101;

    // 0x1810d6aca: add r11, rdi
    r11 = t102;

    // 0x1810d6acd: add r11, r8
    r11 = v11564;

    // 0x1810d6aee: mov cl, byte ptr [rbp - 0xd8]
    rcx = t103;

    // 0x1810d6af4: or cl, byte ptr [rbp - 0x70]
    rcx = t103;

    // 0x1810d6af7: or cl, byte ptr [rbp - 0xe0]
    rcx = t103;

    // 0x1810d6b05: imul r8, rdi
    r8 = v11599;

    // 0x1810d6b44: add r15, rax
    r15 = v11459;

    // 0x1810d6b47: add rax, qword ptr [rbp - 0x198]
    rax = v3027;

    // 0x1810d6b4e: mov r9, qword ptr [rbp - 0x28]
    r9 = v10632;

    // 0x1810d6b56: sub r15, r13
    r15 = v11682;

    // 0x1810d6b59: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10726;

    // 0x1810d6b5d: imul r15, rbx
    r15 = v11704;

    // 0x1810d6b61: sub rax, r13
    rax = v11690;

    // 0x1810d6b64: sub rax, r15
    rax = t104;

    // 0x1810d6b79: sub rdx, r13
    rdx = v11740;

    // 0x1810d6b7c: sub rdx, r15
    rdx = t105;

    // 0x1810d6b7f: sub rdx, rax
    rdx = v11756;

    // 0x1810d6b8c: add rcx, rdx
    rcx = t106;

    // 0x1810d6b9d: add rdx, r13
    rdx = v11784;

    // 0x1810d6ba0: add rdx, r15
    rdx = t107;

    // 0x1810d6ba3: add rdx, rax
    rdx = v11796;

    // 0x1810d6bb0: add rdi, rdx
    rdi = t108;

    // 0x1810d6bb7: mov r13, rsi
    r13 = v11335;

    // 0x1810d6bba: add rdi, rcx
    rdi = v11814;

    // 0x1810d6bbd: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3040;

    // 0x1810d6bc4: sub rcx, qword ptr [rbp - 0x68]
    rcx = t109;

    // 0x1810d6bd2: add rax, rcx
    rax = t110;

    // 0x1810d6bd5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7857;

    // 0x1810d6bed: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v2673;

    // 0x1810d6bf4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10339;

    // 0x1810d6bfb: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10823;

    // 0x1810d6c06: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11126;

    // 0x1810d6c34: mov r12, rcx
    r12 = v11879;

    // 0x1810d6c3b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9237;

    // 0x1810d6c47: mov r15, qword ptr [rbp - 0x38]
    r15 = v11429;

    // 0x1810d6c4e: imul r8, rax
    r8 = v11848;

    // 0x1810d6c52: mov r14, qword ptr [rbp - 0x58]
    r14 = v10911;

    // 0x1810d6c56: add r8, r14
    r8 = t111;

    // 0x1810d6c59: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3079;

    // 0x1810d6c60: sub r14, rsi
    r14 = v12005;

    // 0x1810d6c67: add rsi, r14
    rsi = v12025;

    // 0x1810d6c6a: mov r11, qword ptr [rbp - 0x88]
    r11 = v4268;

    // 0x1810d6c71: sub r11, rsi
    r11 = v12037;

    // 0x1810d6c78: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4272;

    // 0x1810d6c84: mov rax, qword ptr [rbp - 0x178]
    rax = v4070;

    // 0x1810d6ccd: mov rcx, rax
    rcx = v12166;

    // 0x1810d6cde: mov rcx, r11
    rcx = v12047;

    // 0x1810d6ce1: add rsi, r11
    rsi = v12047;

    // 0x1810d6ce4: add rcx, r14
    rcx = v12025;

    // 0x1810d6ce7: sub rax, rsi
    rax = v12177;

    // 0x1810d6cea: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9929;

    // 0x1810d6cf2: add rcx, rax
    rcx = v12209;

    // 0x1810d6cf8: mov r11, qword ptr [rbp - 0x98]
    r11 = v10092;

    // 0x1810d6d03: mov r8, rcx
    r8 = v12231;

    // 0x1810d6d13: mov rdi, rdx
    rdi = v12051;

    // 0x1810d6d16: sub rcx, rsi
    rcx = v12239;

    // 0x1810d6d19: sub rcx, rax
    rcx = v12248;

    // 0x1810d6d1c: sub rcx, r8
    rcx = v12256;

    // 0x1810d6d2c: add rax, rsi
    rax = v12183;

    // 0x1810d6d2f: add rax, r8
    rax = v12235;

    // 0x1810d6d36: add rax, rdx
    rax = v12298;

    // 0x1810d6d4b: imul rax, r15
    rax = v12321;

    // 0x1810d6d5c: imul rcx, qword ptr [rbp - 0x1a8]
    rcx = v3092;

    // 0x1810d6d6c: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3105;

    // 0x1810d6d73: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4406;

    // 0x1810d6d7a: sub rax, rcx
    rax = v12352;

    // 0x1810d6d81: add rax, rcx
    rax = v12354;

    // 0x1810d6da3: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v2818;

    // 0x1810d6dc3: mov r9, qword ptr [rbp - 0x150]
    r9 = v2792;

    // 0x1810d6dca: mov rdx, r9
    rdx = v12430;

    // 0x1810d6dcd: sub rdx, rax
    rdx = v12432;

    // 0x1810d6dd3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9630;

    // 0x1810d6dde: mov rsi, rdx
    rsi = v12434;

    // 0x1810d6de1: sub rsi, rcx
    rsi = v12456;

    // 0x1810d6df1: add rdx, qword ptr [rbp - 0x48]
    rdx = t112;

    // 0x1810d6df9: sub rdx, rcx
    rdx = v12476;

    // 0x1810d6dfc: sub rdx, rdi
    rdx = v12488;

    // 0x1810d6e09: add rsi, rdx
    rsi = t113;

    // 0x1810d6e0c: add rcx, rax
    rcx = v12416;

    // 0x1810d6e0f: add rcx, rdi
    rcx = v12484;

    // 0x1810d6e1c: add rax, rcx
    rax = v12530;

    // 0x1810d6e23: mov r15, r11
    r15 = v12229;

    // 0x1810d6e26: add rax, rsi
    rax = v12532;

    // 0x1810d6e42: mov r11, r8
    r11 = v12398;

    // 0x1810d6e59: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7879;

    // 0x1810d6e61: sub rcx, rdx
    rcx = v12575;

    // 0x1810d6e7b: add rcx, rdx
    rcx = v12621;

    // 0x1810d6e7e: mov r8, qword ptr [rbp - 0x10]
    r8 = v9237;

    // 0x1810d6e86: add rcx, rsi
    rcx = v12623;

    // 0x1810d6ed1: add rcx, rdx
    rcx = v12692;

    // 0x1810d6ed8: sub rdx, rcx
    rdx = v12688;

    // 0x1810d6ee5: add rsi, rdx
    rsi = v12714;

    // 0x1810d6ee8: imul rsi, qword ptr [rbp - 0x30]
    rsi = v12716;

    // 0x1810d6f01: sub rdx, rdi
    rdx = v12728;

    // 0x1810d6f15: sub rdx, r8
    rdx = v12750;

    // 0x1810d6f29: sub rdx, r9
    rdx = v12772;

    // 0x1810d6f3d: add rax, r11
    rax = v12577;

    // 0x1810d6f40: add rax, rcx
    rax = v12816;

    // 0x1810d6f46: add rax, rdi
    rax = v12832;

    // 0x1810d6f49: add rax, r8
    rax = v12840;

    // 0x1810d6f4c: add rax, r9
    rax = v12848;

    // 0x1810d6f4f: add rax, r10
    rax = v12856;

    // 0x1810d6f6a: pop rbp
    rbp = v2057;

    // 0x1803ad08a: mov rsp, r12
    rsp = v11975;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11894;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11907;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11341;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11451;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11477;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11572;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11828;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12007;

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
    rax = v12302;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12337;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12368;

    // 0x180019c50: mov r15, r8
    r15 = v12922;

    // 0x180019c53: mov rbp, rdx
    rbp = v12932;

    // 0x180019c56: mov rsi, rcx
    rsi = v12930;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v9021;

    // 0x180019c6b: mov rdi, r9
    rdi = v12944;

    // 0x180019c6e: imul rdi, rdx
    rdi = t114;

    // 0x180019c72: mov r8, rdi
    r8 = v13110;

    // 0x180019c75: shr r8, 0x20
    r8 = t115;

    // 0x180019c79: mov rcx, rdi
    rcx = v13110;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t116;

    // 0x180019c80: shr r8, cl
    r8 = t117;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v13149;

    // 0x180019c97: sub rcx, r12
    rcx = v13151;

    // 0x180019ca3: xor rdi, r8
    rdi = t118;

    // 0x180019ca6: imul rdi, rdx
    rdi = t119;

    // 0x180019caa: xor rdi, r9
    rdi = t120;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v13147;

    // 0x180019cb8: sub rcx, r13
    rcx = v13201;

    // 0x180019cc4: sub rax, r13
    rax = v13149;

    // 0x180019cd1: imul rcx, rdi
    rcx = t121;

    // 0x180019cdf: xor r15, rcx
    r15 = t122;

    // 0x180019ce7: mov rbp, rax
    rbp = v13224;

    // 0x180019cea: mov ecx, r15d
    rcx = t123;

    // 0x180019cfa: imul rcx, rdi
    rcx = t124;

    // 0x180019d08: xor rdx, rcx
    rdx = t125;

    // 0x180019d0b: mov rcx, rdx
    rcx = v13278;

    // 0x180019d0e: xor rcx, rbp
    rcx = v13285;

    // 0x180019d11: add rbp, rax
    rbp = v13224;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v13222;

    // 0x180019d23: cmova rbp, rdx
    rbp = t126;

    // 0x180019d31: imul rax, rdi
    rax = t127;

    // 0x180019d44: xor rcx, r9
    rcx = t128;

    // 0x180019d47: xor rcx, rax
    rcx = t129;

    // 0x180019d54: imul rax, rdi
    rax = t130;

    // 0x180019d5f: sub r8, rax
    r8 = t131;

    // 0x180019d62: mov rdx, rbp
    rdx = v13331;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee7f = t139;
    *(uint8_t*)0x7fff001fee7e = t140;
    *(uint8_t*)0x7fff001fee7d = t141;
    *(uint8_t*)0x7fff001fee7c = t142;
    *(uint8_t*)0x7fff001fee7b = t143;
    *(uint8_t*)0x7fff001fee7a = t144;
    *(uint8_t*)0x7fff001fee79 = t145;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint8_t*)0x7fff001feebf = t153;
    *(uint8_t*)0x7fff001feebe = t154;
    *(uint8_t*)0x7fff001feebd = t155;
    *(uint8_t*)0x7fff001feebc = t156;
    *(uint8_t*)0x7fff001feebb = t157;
    *(uint8_t*)0x7fff001feeba = t158;
    *(uint8_t*)0x7fff001feeb9 = t159;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t160;
    *(uint8_t*)0x7fff001feec6 = t161;
    *(uint8_t*)0x7fff001feec5 = t162;
    *(uint8_t*)0x7fff001feec4 = t163;
    *(uint8_t*)0x7fff001feec3 = t164;
    *(uint8_t*)0x7fff001feec2 = t165;
    *(uint8_t*)0x7fff001feec1 = t166;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t167;
    *(uint8_t*)0x7fff001feee6 = t168;
    *(uint8_t*)0x7fff001feee5 = t169;
    *(uint8_t*)0x7fff001feee4 = t170;
    *(uint8_t*)0x7fff001feee3 = t171;
    *(uint8_t*)0x7fff001feee2 = t172;
    *(uint8_t*)0x7fff001feee1 = t173;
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
    *(uint8_t*)0x7fff001feeff = t174;
    *(uint8_t*)0x7fff001feefe = t175;
    *(uint8_t*)0x7fff001feefd = t176;
    *(uint8_t*)0x7fff001feefc = t177;
    *(uint8_t*)0x7fff001feefb = t178;
    *(uint8_t*)0x7fff001feefa = t179;
    *(uint8_t*)0x7fff001feef9 = t180;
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
    *(uint8_t*)0x7fff001fef0f = t181;
    *(uint8_t*)0x7fff001fef0e = t182;
    *(uint8_t*)0x7fff001fef0d = t183;
    *(uint8_t*)0x7fff001fef0c = t184;
    *(uint8_t*)0x7fff001fef0b = t185;
    *(uint8_t*)0x7fff001fef0a = t186;
    *(uint8_t*)0x7fff001fef09 = t187;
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
    *(uint8_t*)0x7fff001fef37 = t188;
    *(uint8_t*)0x7fff001fef36 = t189;
    *(uint8_t*)0x7fff001fef35 = t190;
    *(uint8_t*)0x7fff001fef34 = t191;
    *(uint8_t*)0x7fff001fef33 = t192;
    *(uint8_t*)0x7fff001fef32 = t193;
    *(uint8_t*)0x7fff001fef31 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef7f = t202;
    *(uint8_t*)0x7fff001fef7e = t203;
    *(uint8_t*)0x7fff001fef7d = t204;
    *(uint8_t*)0x7fff001fef7c = t205;
    *(uint8_t*)0x7fff001fef7b = t206;
    *(uint8_t*)0x7fff001fef7a = t207;
    *(uint8_t*)0x7fff001fef79 = t208;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t209;
    *(uint8_t*)0x7fff001fefbe = t210;
    *(uint8_t*)0x7fff001fefbd = t211;
    *(uint8_t*)0x7fff001fefbc = t212;
    *(uint8_t*)0x7fff001fefbb = t213;
    *(uint8_t*)0x7fff001fefba = t214;
    *(uint8_t*)0x7fff001fefb9 = t215;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803df3a4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18151c6d3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18151c6e4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810d4fb7: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810d4fc6: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xe4;
    *(uint8_t*)0x7fff001fece6 = 0x99;
    *(uint8_t*)0x7fff001fece5 = 0x26;
    *(uint8_t*)0x7fff001fece4 = 0x11;
    *(uint8_t*)0x7fff001fece3 = 0xd6;
    *(uint8_t*)0x7fff001fece2 = 0x4;
    *(uint8_t*)0x7fff001fece1 = 0xec;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x1810d4fd2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t216;
    *(uint8_t*)0x7fff001feda6 = t217;
    *(uint8_t*)0x7fff001feda5 = t218;
    *(uint8_t*)0x7fff001feda4 = t219;
    *(uint8_t*)0x7fff001feda3 = t220;
    *(uint8_t*)0x7fff001feda2 = t221;
    *(uint8_t*)0x7fff001feda1 = t222;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1810d4fde: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x7f;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xb6;
    *(uint64_t*)0x7fff001fec78 = v2818;

    // 0x1810d500c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x379498a9586e2101;

    // 0x1810d501f: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x379498a9586e2102;

    // 0x1810d5026: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x1810d5037: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x1810d503e: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2903;

    // 0x1810d505a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t223;
    *(uint8_t*)0x7fff001fed26 = t224;
    *(uint8_t*)0x7fff001fed25 = t225;
    *(uint8_t*)0x7fff001fed24 = t226;
    *(uint8_t*)0x7fff001fed23 = t227;
    *(uint8_t*)0x7fff001fed22 = t228;
    *(uint8_t*)0x7fff001fed21 = t229;
    *(uint64_t*)0x7fff001fed20 = v2942;

    // 0x1810d506b: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x1810d507a: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t230;
    *(uint8_t*)0x7fff001fecb6 = t231;
    *(uint8_t*)0x7fff001fecb5 = t232;
    *(uint8_t*)0x7fff001fecb4 = t233;
    *(uint8_t*)0x7fff001fecb3 = t234;
    *(uint8_t*)0x7fff001fecb2 = t235;
    *(uint8_t*)0x7fff001fecb1 = t236;
    *(uint64_t*)0x7fff001fecb0 = v2986;

    // 0x1810d5089: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2999;

    // 0x1810d5098: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t237;
    *(uint8_t*)0x7fff001feca6 = t238;
    *(uint8_t*)0x7fff001feca5 = t239;
    *(uint8_t*)0x7fff001feca4 = t240;
    *(uint8_t*)0x7fff001feca3 = t241;
    *(uint8_t*)0x7fff001feca2 = t242;
    *(uint8_t*)0x7fff001feca1 = t243;
    *(uint64_t*)0x7fff001feca0 = v3012;

    // 0x1810d50af: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t244;
    *(uint8_t*)0x7fff001fec9e = t245;
    *(uint8_t*)0x7fff001fec9d = t246;
    *(uint8_t*)0x7fff001fec9c = t247;
    *(uint8_t*)0x7fff001fec9b = t248;
    *(uint8_t*)0x7fff001fec9a = t249;
    *(uint8_t*)0x7fff001fec99 = t250;
    *(uint64_t*)0x7fff001fec98 = v3027;

    // 0x1810d50be: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t251;
    *(uint8_t*)0x7fff001fecee = t252;
    *(uint8_t*)0x7fff001feced = t253;
    *(uint8_t*)0x7fff001fecec = t254;
    *(uint8_t*)0x7fff001feceb = t255;
    *(uint8_t*)0x7fff001fecea = t256;
    *(uint8_t*)0x7fff001fece9 = t257;
    *(uint64_t*)0x7fff001fece8 = v3040;

    // 0x1810d50cd: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t258;
    *(uint8_t*)0x7fff001fed16 = t259;
    *(uint8_t*)0x7fff001fed15 = t260;
    *(uint8_t*)0x7fff001fed14 = t261;
    *(uint8_t*)0x7fff001fed13 = t262;
    *(uint8_t*)0x7fff001fed12 = t263;
    *(uint8_t*)0x7fff001fed11 = t264;
    *(uint64_t*)0x7fff001fed10 = v3053;

    // 0x1810d50dc: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t265;
    *(uint8_t*)0x7fff001fed9e = t266;
    *(uint8_t*)0x7fff001fed9d = t267;
    *(uint8_t*)0x7fff001fed9c = t268;
    *(uint8_t*)0x7fff001fed9b = t269;
    *(uint8_t*)0x7fff001fed9a = t270;
    *(uint8_t*)0x7fff001fed99 = t271;
    *(uint64_t*)0x7fff001fed98 = v3066;

    // 0x1810d50eb: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3079;

    // 0x1810d50fa: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t272;
    *(uint8_t*)0x7fff001fec8e = t273;
    *(uint8_t*)0x7fff001fec8d = t274;
    *(uint8_t*)0x7fff001fec8c = t275;
    *(uint8_t*)0x7fff001fec8b = t276;
    *(uint8_t*)0x7fff001fec8a = t277;
    *(uint8_t*)0x7fff001fec89 = t278;
    *(uint64_t*)0x7fff001fec88 = v3092;

    // 0x1810d5109: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3105;

    // 0x1810d511d: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1810d513d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8d833feb8dc459c8;

    // 0x1810d5150: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t279;
    *(uint8_t*)0x7fff001fee0e = t280;
    *(uint8_t*)0x7fff001fee0d = t281;
    *(uint8_t*)0x7fff001fee0c = t282;
    *(uint8_t*)0x7fff001fee0b = t283;
    *(uint8_t*)0x7fff001fee0a = t284;
    *(uint8_t*)0x7fff001fee09 = t285;
    *(uint64_t*)0x7fff001fee08 = v3161;

    // 0x1810d5175: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t286;
    *(uint8_t*)0x7fff001fecfe = t287;
    *(uint8_t*)0x7fff001fecfd = t288;
    *(uint8_t*)0x7fff001fecfc = t289;
    *(uint8_t*)0x7fff001fecfb = t290;
    *(uint8_t*)0x7fff001fecfa = t291;
    *(uint8_t*)0x7fff001fecf9 = t292;
    *(uint64_t*)0x7fff001fecf8 = v3159;

    // 0x1810d51bd: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3277;

    // 0x1810d51e6: cmp rdx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d521d: cmp rcx, r9
    *(bytes<0>*)<sym> = v3417;

    // 0x1810d5223: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810d5298: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d52d7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d5317: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d5322: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x1810d532c: mov dword ptr [rbp - 0x100], edi
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x1810d533b: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3762;

    // 0x1810d5352: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v3207;

    // 0x1810d5377: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d5381: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3864;

    // 0x1810d540a: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4015;

    // 0x1810d5417: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4005;

    // 0x1810d5432: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4070;

    // 0x1810d544b: mov dword ptr [rbp - 0x130], edi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1810d5453: mov dword ptr [rbp - 0x12c], ecx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1810d545c: mov dword ptr [rbp - 0xe8], edi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1810d5465: mov byte ptr [r8 + r14], dil
    *(uint8_t*)0x7fff001fed70 = 0x0;

    // 0x1810d54a0: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v4182;

    // 0x1810d54b7: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4210;

    // 0x1810d54cc: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4064;

    // 0x1810d54f9: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t293;
    *(uint8_t*)0x7fff001fed5e = t294;
    *(uint8_t*)0x7fff001fed5d = t295;
    *(uint8_t*)0x7fff001fed5c = t296;
    *(uint8_t*)0x7fff001fed5b = t297;
    *(uint8_t*)0x7fff001fed5a = t298;
    *(uint8_t*)0x7fff001fed59 = t299;
    *(uint64_t*)0x7fff001fed58 = v4290;

    // 0x1810d5503: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x69;
    *(uint8_t*)0x7fff001fed56 = 0x3d;
    *(uint8_t*)0x7fff001fed55 = 0x6d;
    *(uint8_t*)0x7fff001fed54 = 0xd8;
    *(uint8_t*)0x7fff001fed53 = 0xd9;
    *(uint8_t*)0x7fff001fed52 = 0x8b;
    *(uint8_t*)0x7fff001fed51 = 0x2;
    *(uint64_t*)0x7fff001fed50 = v4283;

    // 0x1810d555e: mov dword ptr [rbp - 0x128], ebx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1810d5571: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4434;

    // 0x1810d5582: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t300;
    *(uint8_t*)0x7fff001fed66 = t301;
    *(uint8_t*)0x7fff001fed65 = t302;
    *(uint8_t*)0x7fff001fed64 = t303;
    *(uint8_t*)0x7fff001fed63 = t304;
    *(uint8_t*)0x7fff001fed62 = t305;
    *(uint8_t*)0x7fff001fed61 = t306;
    *(uint64_t*)0x7fff001fed60 = v4463;

    // 0x1810d558c: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x71;
    *(uint8_t*)0x7fff001fedf6 = 0x41;
    *(uint8_t*)0x7fff001fedf5 = 0xee;
    *(uint8_t*)0x7fff001fedf4 = 0x54;
    *(uint8_t*)0x7fff001fedf3 = 0x5;
    *(uint8_t*)0x7fff001fedf2 = 0xde;
    *(uint8_t*)0x7fff001fedf1 = 0x9e;
    *(uint64_t*)0x7fff001fedf0 = v4272;

    // 0x1810d5598: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4268;

    // 0x1810d55af: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4527;

    // 0x1810d55bc: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4406;

    // 0x1810d55d0: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4585;

    // 0x1810d55d8: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4603;

    // 0x1810d55df: cmp rdx, rax
    *(bytes<0>*)<sym> = v4621;

    // 0x1810d55e6: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810d5619: cmp rax, r15
    *(bytes<0>*)<sym> = v4724;

    // 0x1810d561f: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810d5664: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d566b: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810d5675: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d56f2: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe9cb2676f9b72999;

    // 0x1810d5732: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1ab06f1b4fc7e22d;

    // 0x1810d5773: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x496ac5ebaa8815b7;

    // 0x1810d57b4: cmp rcx, rsi
    *(bytes<0>*)<sym> = v5290;

    // 0x1810d57ba: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810d57de: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d5807: cmp r8, rax
    *(bytes<0>*)<sym> = v5404;

    // 0x1810d595b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5879;

    // 0x1810d59a0: cmp rax, rcx
    *(bytes<0>*)<sym> = v5934;

    // 0x1810d59ad: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810d59b7: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d5a29: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x787836921e61f44d;

    // 0x1810d5a6d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1add97a48e8e1f8c;

    // 0x1810d5ab6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe17b251b648cea8b;

    // 0x1810d5ae9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t307;
    *(uint8_t*)0x7fff001fedc6 = t308;
    *(uint8_t*)0x7fff001fedc5 = t309;
    *(uint8_t*)0x7fff001fedc4 = t310;
    *(uint8_t*)0x7fff001fedc3 = t311;
    *(uint8_t*)0x7fff001fedc2 = t312;
    *(uint8_t*)0x7fff001fedc1 = t313;
    *(uint64_t*)0x7fff001fedc0 = v6373;

    // 0x1810d5b04: cmp rax, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = v6404;

    // 0x1810d5b12: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6434;

    // 0x1810d5b24: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x96;
    *(uint8_t*)0x7fff001fed2e = 0x15;
    *(uint8_t*)0x7fff001fed2d = 0x28;
    *(uint8_t*)0x7fff001fed2c = 0x7b;
    *(uint8_t*)0x7fff001fed2b = 0xd7;
    *(uint8_t*)0x7fff001fed2a = 0xcc;
    *(uint8_t*)0x7fff001fed29 = 0xc1;
    *(uint64_t*)0x7fff001fed28 = v6454;

    // 0x1810d5b52: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v6492;

    // 0x1810d5b88: cmp r13, rcx
    *(bytes<0>*)<sym> = v6557;

    // 0x1810d5b91: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810d5c14: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6613;

    // 0x1810d5c3a: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v6707;

    // 0x1810d5c8d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d5d65: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7171;

    // 0x1810d5da0: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v6924;

    // 0x1810d5dbc: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7275;

    // 0x1810d5dc4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7294;

    // 0x1810d5de6: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d5e19: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7392;

    // 0x1810d5ef4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x73;
    *(uint8_t*)0x7fff001fed46 = 0x31;
    *(uint8_t*)0x7fff001fed45 = 0x5d;
    *(uint8_t*)0x7fff001fed44 = 0x3f;
    *(uint8_t*)0x7fff001fed43 = 0x11;
    *(uint8_t*)0x7fff001fed42 = 0x72;
    *(uint8_t*)0x7fff001fed41 = 0x2e;
    *(uint64_t*)0x7fff001fed40 = v7640;

    // 0x1810d5f37: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc0;
    *(uint8_t*)0x7fff001fed3e = 0x46;
    *(uint8_t*)0x7fff001fed3d = 0x98;
    *(uint8_t*)0x7fff001fed3c = 0x89;
    *(uint8_t*)0x7fff001fed3b = 0xb;
    *(uint8_t*)0x7fff001fed3a = 0x5c;
    *(uint8_t*)0x7fff001fed39 = 0x8d;
    *(uint64_t*)0x7fff001fed38 = v7720;

    // 0x1810d5f42: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v7738;

    // 0x1810d5f49: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x2;
    *(uint8_t*)0x7fff001fed36 = 0x42;
    *(uint8_t*)0x7fff001fed35 = 0x30;
    *(uint8_t*)0x7fff001fed34 = 0xf;
    *(uint8_t*)0x7fff001fed33 = 0x93;
    *(uint8_t*)0x7fff001fed32 = 0x7d;
    *(uint8_t*)0x7fff001fed31 = 0x23;
    *(uint64_t*)0x7fff001fed30 = v7753;

    // 0x1810d5fa1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x59;
    *(uint8_t*)0x7fff001fed4e = 0xc1;
    *(uint8_t*)0x7fff001fed4d = 0x5a;
    *(uint8_t*)0x7fff001fed4c = 0x7a;
    *(uint8_t*)0x7fff001fed4b = 0x70;
    *(uint8_t*)0x7fff001fed4a = 0x69;
    *(uint8_t*)0x7fff001fed49 = 0x60;
    *(uint64_t*)0x7fff001fed48 = v7857;

    // 0x1810d5fb2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7879;

    // 0x1810d5fba: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7897;

    // 0x1810d5fce: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x1b;
    *(uint8_t*)0x7fff001fecde = 0x84;
    *(uint8_t*)0x7fff001fecdd = 0xd1;
    *(uint8_t*)0x7fff001fecdc = 0x90;
    *(uint8_t*)0x7fff001fecdb = 0xba;
    *(uint8_t*)0x7fff001fecda = 0xf0;
    *(uint8_t*)0x7fff001fecd9 = 0xcc;
    *(uint64_t*)0x7fff001fecd8 = v7914;

    // 0x1810d6005: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d600d: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d603d: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d6043: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d6053: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d60ec: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe363cbd1d298ab87;

    // 0x1810d6131: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5886364436513169;

    // 0x1810d6176: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x1;
    *(uint64_t*)0x7fff001fed78 = v8474;

    // 0x1810d6185: mov byte ptr [r15 + rcx], r11b
    *(uint8_t*)0x7fff001ff02c = 0x0;

    // 0x1810d61a2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7cec5b2778b988b9;

    // 0x1810d61b6: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8224;

    // 0x1810d61d5: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d61dc: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d61e6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8625;

    // 0x1810d61f6: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d6220: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1810d6228: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint32_t*)0x7fff001fee2c = 0x1;

    // 0x1810d622f: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x7;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0x80;
    *(uint64_t*)0x7fff001fecc0 = v8762;

    // 0x1810d6245: mov dword ptr [rbp - 0x124], eax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x63;
    *(uint32_t*)0x7fff001fed0c = 0x63;

    // 0x1810d625f: cmp esi, eax
    *(bytes<0>*)<sym> = 0xfffff063;

    // 0x1810d626f: test edx, 0xfff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810d628c: cmp di, 0xf
    *(bytes<0>*)<sym> = 0x1;

    // 0x1810d62a0: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x8;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8777;

    // 0x1810d62ca: cmp r15w, si
    *(bytes<0>*)<sym> = 0x1d;

    // 0x1810d62e0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9002;

    // 0x1810d62f6: mov qword ptr [r10 + rsi], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v9021;

    // 0x1810d6300: cmp r8w, ax
    *(bytes<0>*)<sym> = 0xf201;

    // 0x1810d6325: test r8d, 0xff1
    *(bytes<0>*)<sym> = 0xff0;

    // 0x1810d633c: cmp r12w, di
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x1810d6347: cmp si, 0xf
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1810d6350: test r14d, r14d
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1810d635a: cmp ax, r14w
    *(bytes<0>*)<sym> = 0xf001;

    // 0x1810d636d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9237;

    // 0x1810d643f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9459;

    // 0x1810d649b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x730e5b351fecc6c;

    // 0x1810d64d4: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9630;

    // 0x1810d64e5: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x4f;
    *(uint8_t*)0x7fff001fee16 = 0xb7;
    *(uint8_t*)0x7fff001fee15 = 0x12;
    *(uint8_t*)0x7fff001fee14 = 0x4b;
    *(uint8_t*)0x7fff001fee13 = 0xd6;
    *(uint8_t*)0x7fff001fee12 = 0x1b;
    *(uint8_t*)0x7fff001fee11 = 0x7b;
    *(uint64_t*)0x7fff001fee10 = v9661;

    // 0x1810d65d0: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9929;

    // 0x1810d6621: cmp r11, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x1810d6664: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t315;
    *(uint8_t*)0x7fff001fedee = t316;
    *(uint8_t*)0x7fff001feded = t317;
    *(uint8_t*)0x7fff001fedec = t318;
    *(uint8_t*)0x7fff001fedeb = t319;
    *(uint8_t*)0x7fff001fedea = t320;
    *(uint8_t*)0x7fff001fede9 = t321;
    *(uint64_t*)0x7fff001fede8 = v10105;

    // 0x1810d66c9: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10092;

    // 0x1810d6707: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xe5;
    *(uint8_t*)0x7fff001fedbe = 0xca;
    *(uint8_t*)0x7fff001fedbd = 0xdf;
    *(uint8_t*)0x7fff001fedbc = 0xb6;
    *(uint8_t*)0x7fff001fedbb = 0xe8;
    *(uint8_t*)0x7fff001fedba = 0x69;
    *(uint8_t*)0x7fff001fedb9 = 0xb5;
    *(uint64_t*)0x7fff001fedb8 = v10339;

    // 0x1810d673f: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xffff0040;

    // 0x1810d6747: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x1810d6768: cmp r9d, 0x63
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d677b: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d6792: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d684a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10739;

    // 0x1810d687a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t322;
    *(uint8_t*)0x7fff001fed16 = t323;
    *(uint8_t*)0x7fff001fed15 = t324;
    *(uint8_t*)0x7fff001fed14 = t325;
    *(uint8_t*)0x7fff001fed13 = t326;
    *(uint8_t*)0x7fff001fed12 = t327;
    *(uint8_t*)0x7fff001fed11 = t328;
    *(uint64_t*)0x7fff001fed10 = v10823;

    // 0x1810d68bb: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x1;
    *(uint8_t*)0x7fff001fedce = 0x8f;
    *(uint8_t*)0x7fff001fedcd = 0xb0;
    *(uint8_t*)0x7fff001fedcc = 0xda;
    *(uint8_t*)0x7fff001fedcb = 0xf0;
    *(uint8_t*)0x7fff001fedca = 0xd4;
    *(uint8_t*)0x7fff001fedc9 = 0xd5;
    *(uint64_t*)0x7fff001fedc8 = v10891;

    // 0x1810d68d2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x8a;
    *(uint8_t*)0x7fff001fedde = 0x92;
    *(uint8_t*)0x7fff001feddd = 0x49;
    *(uint8_t*)0x7fff001feddc = 0x8b;
    *(uint8_t*)0x7fff001feddb = 0x5f;
    *(uint8_t*)0x7fff001fedda = 0x93;
    *(uint8_t*)0x7fff001fedd9 = 0x67;
    *(uint64_t*)0x7fff001fedd8 = v10911;

    // 0x1810d691a: cmp rax, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d6924: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d6950: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t329;
    *(uint8_t*)0x7fff001fed26 = t330;
    *(uint8_t*)0x7fff001fed25 = t331;
    *(uint8_t*)0x7fff001fed24 = t332;
    *(uint8_t*)0x7fff001fed23 = t333;
    *(uint8_t*)0x7fff001fed22 = t334;
    *(uint8_t*)0x7fff001fed21 = t335;
    *(uint64_t*)0x7fff001fed20 = v11126;

    // 0x1810d6977: add qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xe4;
    *(uint8_t*)0x7fff001fecf6 = 0x8a;
    *(uint8_t*)0x7fff001fecf5 = 0xce;
    *(uint8_t*)0x7fff001fecf4 = 0x57;
    *(uint8_t*)0x7fff001fecf3 = 0x36;
    *(uint8_t*)0x7fff001fecf2 = 0xca;
    *(uint8_t*)0x7fff001fecf1 = 0x92;
    *(uint64_t*)0x7fff001fecf0 = 0xe48ace5736ca927a;

    // 0x1810d6995: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10632;

    // 0x1810d6a3e: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10726;

    // 0x1810d6a52: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11429;

    // 0x1810d6bf8: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0xe5;
    *(uint8_t*)0x7fff001fee46 = 0xca;
    *(uint8_t*)0x7fff001fee45 = 0xdf;
    *(uint8_t*)0x7fff001fee44 = 0xb6;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0xb5;
    *(uint64_t*)0x7fff001fee40 = v11881;

    // 0x1810d6c02: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t336;
    *(uint8_t*)0x7fff001fee7e = t337;
    *(uint8_t*)0x7fff001fee7d = t338;
    *(uint8_t*)0x7fff001fee7c = t339;
    *(uint8_t*)0x7fff001fee7b = t340;
    *(uint8_t*)0x7fff001fee7a = t341;
    *(uint8_t*)0x7fff001fee79 = t342;
    *(uint64_t*)0x7fff001fee78 = v11894;

    // 0x1810d6c0d: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t343;
    *(uint8_t*)0x7fff001feebe = t344;
    *(uint8_t*)0x7fff001feebd = t345;
    *(uint8_t*)0x7fff001feebc = t346;
    *(uint8_t*)0x7fff001feebb = t347;
    *(uint8_t*)0x7fff001feeba = t348;
    *(uint8_t*)0x7fff001feeb9 = t349;
    *(uint64_t*)0x7fff001feeb8 = v11907;

    // 0x1810d6c11: mov qword ptr [rcx + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t350;
    *(uint8_t*)0x7fff001feec6 = t351;
    *(uint8_t*)0x7fff001feec5 = t352;
    *(uint8_t*)0x7fff001feec4 = t353;
    *(uint8_t*)0x7fff001feec3 = t354;
    *(uint8_t*)0x7fff001feec2 = t355;
    *(uint8_t*)0x7fff001feec1 = t356;
    *(uint64_t*)0x7fff001feec0 = v11341;

    // 0x1810d6c18: mov qword ptr [rcx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11451;

    // 0x1810d6c1f: mov qword ptr [rcx + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t357;
    *(uint8_t*)0x7fff001feee6 = t358;
    *(uint8_t*)0x7fff001feee5 = t359;
    *(uint8_t*)0x7fff001feee4 = t360;
    *(uint8_t*)0x7fff001feee3 = t361;
    *(uint8_t*)0x7fff001feee2 = t362;
    *(uint8_t*)0x7fff001feee1 = t363;
    *(uint64_t*)0x7fff001feee0 = v11477;

    // 0x1810d6c26: mov qword ptr [rcx + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t364;
    *(uint8_t*)0x7fff001feefe = t365;
    *(uint8_t*)0x7fff001feefd = t366;
    *(uint8_t*)0x7fff001feefc = t367;
    *(uint8_t*)0x7fff001feefb = t368;
    *(uint8_t*)0x7fff001feefa = t369;
    *(uint8_t*)0x7fff001feef9 = t370;
    *(uint64_t*)0x7fff001feef8 = v11572;

    // 0x1810d6c2d: mov qword ptr [rcx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t371;
    *(uint8_t*)0x7fff001fef0e = t372;
    *(uint8_t*)0x7fff001fef0d = t373;
    *(uint8_t*)0x7fff001fef0c = t374;
    *(uint8_t*)0x7fff001fef0b = t375;
    *(uint8_t*)0x7fff001fef0a = t376;
    *(uint8_t*)0x7fff001fef09 = t377;
    *(uint64_t*)0x7fff001fef08 = v11828;

    // 0x1810d6c9e: cmp r9d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1810d6cb5: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d6cbc: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t378;
    *(uint8_t*)0x7fff001fef36 = t379;
    *(uint8_t*)0x7fff001fef35 = t380;
    *(uint8_t*)0x7fff001fef34 = t381;
    *(uint8_t*)0x7fff001fef33 = t382;
    *(uint8_t*)0x7fff001fef32 = t383;
    *(uint8_t*)0x7fff001fef31 = t384;
    *(uint64_t*)0x7fff001fef30 = v12007;

    // 0x1810d6d39: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v12302;

    // 0x1810d6d64: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v12337;

    // 0x1810d6d84: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v12368;

    // 0x1810d6e29: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12546;

    // 0x1810d6e89: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12637;

    // 0x1810d6e9b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12656;

    // 0x1810d6ea3: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v12567;

    // 0x1803ad08d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x1803ad092;

    // 0x1803ad09a: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x1803ad09f;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t392;
    *(uint8_t*)0x7fff001feff6 = t393;
    *(uint8_t*)0x7fff001feff5 = t394;
    *(uint8_t*)0x7fff001feff4 = t395;
    *(uint8_t*)0x7fff001feff3 = t396;
    *(uint8_t*)0x7fff001feff2 = t397;
    *(uint8_t*)0x7fff001feff1 = t398;
    *(uint64_t*)0x7fff001feff0 = v12938;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t399;
    *(uint8_t*)0x7fff001fefee = t400;
    *(uint8_t*)0x7fff001fefed = t401;
    *(uint8_t*)0x7fff001fefec = t402;
    *(uint8_t*)0x7fff001fefeb = t403;
    *(uint8_t*)0x7fff001fefea = t404;
    *(uint8_t*)0x7fff001fefe9 = t405;
    *(uint64_t*)0x7fff001fefe8 = v12942;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t406;
    *(uint8_t*)0x7fff001fefe6 = t407;
    *(uint8_t*)0x7fff001fefe5 = t408;
    *(uint8_t*)0x7fff001fefe4 = t409;
    *(uint8_t*)0x7fff001fefe3 = t410;
    *(uint8_t*)0x7fff001fefe2 = t411;
    *(uint8_t*)0x7fff001fefe1 = t412;
    *(uint64_t*)0x7fff001fefe0 = v12962;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12952;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t413;
    *(uint8_t*)0x7fff001fefd6 = t414;
    *(uint8_t*)0x7fff001fefd5 = t415;
    *(uint8_t*)0x7fff001fefd4 = t416;
    *(uint8_t*)0x7fff001fefd3 = t417;
    *(uint8_t*)0x7fff001fefd2 = t418;
    *(uint8_t*)0x7fff001fefd1 = t419;
    *(uint64_t*)0x7fff001fefd0 = v12958;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t420;
    *(uint8_t*)0x7fff001fefce = t421;
    *(uint8_t*)0x7fff001fefcd = t422;
    *(uint8_t*)0x7fff001fefcc = t423;
    *(uint8_t*)0x7fff001fefcb = t424;
    *(uint8_t*)0x7fff001fefca = t425;
    *(uint8_t*)0x7fff001fefc9 = t426;
    *(uint64_t*)0x7fff001fefc8 = v12916;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t427;
    *(uint8_t*)0x7fff001fefc6 = t428;
    *(uint8_t*)0x7fff001fefc5 = t429;
    *(uint8_t*)0x7fff001fefc4 = t430;
    *(uint8_t*)0x7fff001fefc3 = t431;
    *(uint8_t*)0x7fff001fefc2 = t432;
    *(uint8_t*)0x7fff001fefc1 = t433;
    *(uint64_t*)0x7fff001fefc0 = v12972;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t434;
    *(uint8_t*)0x7fff001fefbe = t435;
    *(uint8_t*)0x7fff001fefbd = t436;
    *(uint8_t*)0x7fff001fefbc = t437;
    *(uint8_t*)0x7fff001fefbb = t438;
    *(uint8_t*)0x7fff001fefba = t439;
    *(uint8_t*)0x7fff001fefb9 = t440;
    *(uint64_t*)0x7fff001fefb8 = v12950;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v13104;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v13104;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
    *(uint64_t*)0x7fff001fefb0 = v13098;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13203;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t448;
    *(uint8_t*)0x7fff001fef86 = t449;
    *(uint8_t*)0x7fff001fef85 = t450;
    *(uint8_t*)0x7fff001fef84 = t451;
    *(uint8_t*)0x7fff001fef83 = t452;
    *(uint8_t*)0x7fff001fef82 = t453;
    *(uint8_t*)0x7fff001fef81 = t454;
    *(uint64_t*)0x7fff001fef80 = v13100;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t455;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v13222;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t457;
    *(uint8_t*)0x7fff001fefa6 = t458;
    *(uint8_t*)0x7fff001fefa5 = t459;
    *(uint8_t*)0x7fff001fefa4 = t460;
    *(uint8_t*)0x7fff001fefa3 = t461;
    *(uint8_t*)0x7fff001fefa2 = t462;
    *(uint8_t*)0x7fff001fefa1 = t463;
    *(uint64_t*)0x7fff001fefa0 = v12944;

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
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;
```
