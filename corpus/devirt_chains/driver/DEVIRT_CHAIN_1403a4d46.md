# Devirtualized pseudocode — chain driver_1403a4d46

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a4d46` |
| seed | `0x7bbae10a928bd522` |
| insns_emulated | `3058` |
| expected_insns | `1091` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xee2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1013 |
| raw mem_writes | 5109 |
| stmts after lifting | 2396 |
| constant-only writes before fold | 1350 |
| constant-only writes after fold  | 1350 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 691 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 6.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x140312688
   r12 = 0x7fff001ff084
   r13 = 0x7fff001ff04c
   rsp = 0x7fff001feff8
   rip = 0xee4
```

## CSE common sub-expressions

```
    t1 = (v3561 & v3546)
    t2 = (v3548 >> 0x1f)
    t3 = (v3608 & v3546)
    t4 = (v3772 >> 0x3e)
    t5 = (v3735 & v3902)
    t6 = (v3918 >> 0x25)
    t7 = (v3992 >> 0x24)
    t8 = zext<?>(v4023)
    t9 = (v3737 & v3902)
   t10 = (v4055 << 0x25)
   t11 = (v4078 | v4040)
   t12 = zext<?>(v4211)
   t13 = (v4250 >> 0x16)
   t14 = zext<?>(v4277)
   t15 = zext<?>(v4280)
   t16 = zext<?>(v4306)
   t17 = zext<?>(v4314)
   t18 = (v4322 >> 0x17)
   t19 = zext<?>(v4340)
   t20 = zext<?>(v4343)
   t21 = concat(0x0, (((~(v4360) & ~(v4364)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v4385)
   t23 = zext<?>(v4396)
   t24 = zext<?>(v4420)
   t25 = (v4412 << 0x17)
   t26 = (v4315 | v4428)
   t27 = (v4442 >> 0x2e)
   t28 = concat(0x0, (((~(v4460) & ~(v4464)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4468)
   t30 = concat(0x0, ((v4489 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4493)
   t32 = zext<?>(v4501)
   t33 = (v4221 >> 0x2d)
   t34 = zext<?>(v4711)
   t35 = zext<?>(v4720)
   t36 = (v4435 & v4737)
   t37 = (v4729 << 0x2e)
   t38 = (v4739 - v4753)
   t39 = (v4755 + v4746)
   t40 = (v5226 ^ v5222)
   t41 = (v5228 * v5222)
   t42 = (v5239 >> 0x3c)
   t43 = (v5248 >> 0x20)
   t44 = (v5250 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
   t45 = (v5266 ^ v5264)
   t46 = (v5268 * v5264)
   t47 = (v5279 >> 0x3c)
   t48 = (v5288 >> 0x20)
   t49 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
   t50 = (v5257 ^ v5235)
   t51 = (v5304 * v5222)
   t52 = (v5297 ^ v5275)
   t53 = (v5315 * v5264)
   t54 = (v5328 ^ v5326)
   t55 = (v5330 * v5326)
   t56 = (v5341 >> 0x3c)
   t57 = (v5350 >> 0x20)
   t58 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
   t59 = (v5359 ^ v5337)
   t60 = (v5366 * v5326)
   t61 = (v5311 ^ v5322)
   t62 = (v5401 + v5383)
   t63 = (v5373 ^ v5322)
   t64 = (v5418 ^ v5411)
   t65 = concat(0x0, ((v5432 == 0) ? 0x1 : 0x0))
   t66 = (v5449 ^ v5447)
   t67 = (v5451 * v5447)
   t68 = (v5462 >> 0x3c)
   t69 = (v5471 >> 0x20)
   t70 = (v5473 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
   t71 = (v5480 ^ v5458)
   t72 = (v5487 * v5447)
   t73 = (v5494 ^ v5322)
   t74 = (v5505 ^ v5498)
   t75 = concat(0x0, ((v5519 == 0) ? 0x1 : 0x0))
   t76 = (v5514 | v5427)
   t77 = concat(0x0, ((v5546 == 1) ? 0x1 : 0x0))
   t78 = (v5224 ^ v5550)
   t79 = (v5552 * v5550)
   t80 = (v5563 >> 0x3c)
   t81 = (v5572 >> 0x20)
   t82 = (v5576 >> (zext<64>(extract<7:0>(v5565)) & 0x3f))
   t83 = (v5583 ^ v5574)
   t84 = (v5603 * v5550)
   t85 = (v5610 ^ v5322)
   t86 = concat(0x0, ((v5643 == 0) ? 0x1 : 0x0))
   t87 = concat(0x0, ((v5643 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5719)
   t89 = (v5403 * v5720)
   t90 = (v5974 - v5957)
   t91 = (v6085 - v6092)
   t92 = (v6108 + v6100)
   t93 = (v6122 - v6092)
   t94 = (v6566 - v6092)
   t95 = (v6592 + v6584)
   t96 = (v6686 - v6092)
   t97 = (v6720 + v6712)
   t98 = (v6092 + v2792)
   t99 = (v6762 + v6754)
  t100 = (v6806 - v6804)
  t101 = (v6818 * v6808)
  t102 = (v6804 + v6820)
  t103 = (v6839 - v6837)
  t104 = (v6808 - v6853)
  t105 = -(v6837)
  t106 = (v6962 * v6964)
  t107 = (v6972 * v6816)
  t108 = (v7013 - v6980)
  t109 = (v7027 * v6964)
  t110 = (v7033 - v6980)
  t111 = (v7134 * v6984)
  t112 = (v7116 - v7142)
  t113 = (v7146 + v7096)
  t114 = (v7162 - v7132)
  t115 = (v7100 + v7164)
  t116 = (v7183 - v7142)
  t117 = (v7142 + v2970)
  t118 = (v7300 | v5521)
  t119 = (v7309 | v7302)
  t120 = (v7343 * v7334)
  t121 = (v7349 + v7345)
  t122 = (v7351 * v3030)
  t123 = (v7606 * v7599)
  t124 = -(v7639)
  t125 = (v7641 * v7590)
  t126 = (v7639 + v7649)
  t127 = (v7661 - v7649)
  t128 = -(v7653)
  t129 = (v7762 - v3831)
  t130 = (v7772 + v7764)
  t131 = (v7774 * v7599)
  t132 = (v7782 + v3859)
  t133 = (v7805 * v7807)
  t134 = (v7838 * v7840)
  t135 = (v7325 * v7840)
  t136 = (v7852 * v7846)
  t137 = (v7854 + v7842)
  t138 = (v7840 * v7850)
  t139 = (v7866 + v7874)
  t140 = (v7846 * v7836)
  t141 = (v7893 + v7881)
  t142 = (v7895 + v7889)
  t143 = (v7953 * v7955)
  t144 = (v7955 - v7945)
  t145 = (v7961 + v7969)
  t146 = (v7981 * v7971)
  t147 = (v7957 - v7945)
  t148 = (v7992 - v7988)
  t149 = (v8000 + v7969)
  t150 = (v7971 - v7988)
  t151 = (v7988 + v7945)
  t152 = (v8056 + v8048)
  t153 = (v8085 - v8087)
  t154 = (v6653 - v8101)
  t155 = (v8101 + v8117)
  t156 = (v8127 - v8119)
  t157 = (v8151 + v8143)
  t158 = (v8169 + v8161)
  t159 = (v8231 * v7979)
  t160 = (v8237 * v7979)
  t161 = (v8243 + v8239)
  t162 = (v8265 + v8257)
  t163 = (v8287 + v8279)
  t164 = (v8309 + v8301)
  t165 = (v8331 + v8323)
  t166 = (v8233 + v7943)
  t167 = (v8385 + v6785)
  t168 = (v8401 + v8393)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2050)
  t177 = extract<55:48>(v2050)
  t178 = extract<47:40>(v2050)
  t179 = extract<39:32>(v2050)
  t180 = extract<31:24>(v2050)
  t181 = extract<23:16>(v2050)
  t182 = extract<15:8>(v2050)
  t183 = extract<63:56>(v2054)
  t184 = extract<55:48>(v2054)
  t185 = extract<47:40>(v2054)
  t186 = extract<39:32>(v2054)
  t187 = extract<31:24>(v2054)
  t188 = extract<23:16>(v2054)
  t189 = extract<15:8>(v2054)
  t190 = extract<63:56>(v2058)
  t191 = extract<55:48>(v2058)
  t192 = extract<47:40>(v2058)
  t193 = extract<39:32>(v2058)
  t194 = extract<31:24>(v2058)
  t195 = extract<23:16>(v2058)
  t196 = extract<15:8>(v2058)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2053)
  t212 = extract<55:48>(v2053)
  t213 = extract<47:40>(v2053)
  t214 = extract<39:32>(v2053)
  t215 = extract<31:24>(v2053)
  t216 = extract<23:16>(v2053)
  t217 = extract<15:8>(v2053)
  t218 = extract<63:56>(v2055)
  t219 = extract<55:48>(v2055)
  t220 = extract<47:40>(v2055)
  t221 = extract<39:32>(v2055)
  t222 = extract<31:24>(v2055)
  t223 = extract<23:16>(v2055)
  t224 = extract<15:8>(v2055)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v2403)
  t233 = extract<55:48>(v2403)
  t234 = extract<47:40>(v2403)
  t235 = extract<39:32>(v2403)
  t236 = extract<31:24>(v2403)
  t237 = extract<23:16>(v2403)
  t238 = extract<15:8>(v2403)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v2991)
  t254 = extract<55:48>(v2991)
  t255 = extract<47:40>(v2991)
  t256 = extract<39:32>(v2991)
  t257 = extract<31:24>(v2991)
  t258 = extract<23:16>(v2991)
  t259 = extract<15:8>(v2991)
  t260 = extract<63:56>(v3004)
  t261 = extract<55:48>(v3004)
  t262 = extract<47:40>(v3004)
  t263 = extract<39:32>(v3004)
  t264 = extract<31:24>(v3004)
  t265 = extract<23:16>(v3004)
  t266 = extract<15:8>(v3004)
  t267 = extract<63:56>(v3030)
  t268 = extract<55:48>(v3030)
  t269 = extract<47:40>(v3030)
  t270 = extract<39:32>(v3030)
  t271 = extract<31:24>(v3030)
  t272 = extract<23:16>(v3030)
  t273 = extract<15:8>(v3030)
  t274 = extract<63:56>(v3043)
  t275 = extract<55:48>(v3043)
  t276 = extract<47:40>(v3043)
  t277 = extract<39:32>(v3043)
  t278 = extract<31:24>(v3043)
  t279 = extract<23:16>(v3043)
  t280 = extract<15:8>(v3043)
  t281 = extract<63:56>(v3097)
  t282 = extract<55:48>(v3097)
  t283 = extract<47:40>(v3097)
  t284 = extract<39:32>(v3097)
  t285 = extract<31:24>(v3097)
  t286 = extract<23:16>(v3097)
  t287 = extract<15:8>(v3097)
  t288 = extract<63:56>(v3112)
  t289 = extract<55:48>(v3112)
  t290 = extract<47:40>(v3112)
  t291 = extract<39:32>(v3112)
  t292 = extract<31:24>(v3112)
  t293 = extract<23:16>(v3112)
  t294 = extract<15:8>(v3112)
  t295 = extract<63:56>(v3125)
  t296 = extract<55:48>(v3125)
  t297 = extract<47:40>(v3125)
  t298 = extract<39:32>(v3125)
  t299 = extract<31:24>(v3125)
  t300 = extract<23:16>(v3125)
  t301 = extract<15:8>(v3125)
  t302 = extract<63:56>(v3138)
  t303 = extract<55:48>(v3138)
  t304 = extract<47:40>(v3138)
  t305 = extract<39:32>(v3138)
  t306 = extract<31:24>(v3138)
  t307 = extract<23:16>(v3138)
  t308 = extract<15:8>(v3138)
  t309 = extract<63:56>(v3151)
  t310 = extract<55:48>(v3151)
  t311 = extract<47:40>(v3151)
  t312 = extract<39:32>(v3151)
  t313 = extract<31:24>(v3151)
  t314 = extract<23:16>(v3151)
  t315 = extract<15:8>(v3151)
  t316 = extract<63:56>(v3110)
  t317 = extract<55:48>(v3110)
  t318 = extract<47:40>(v3110)
  t319 = extract<39:32>(v3110)
  t320 = extract<31:24>(v3110)
  t321 = extract<23:16>(v3110)
  t322 = extract<15:8>(v3110)
  t323 = (extract<31:0>(v3920) + zext<?>(v4017))
  t324 = extract<63:56>(v4085)
  t325 = extract<55:48>(v4085)
  t326 = extract<47:40>(v4085)
  t327 = extract<39:32>(v4085)
  t328 = extract<31:24>(v4085)
  t329 = extract<23:16>(v4085)
  t330 = extract<15:8>(v4085)
  t331 = extract<31:0>(v3716)
  t332 = extract<31:0>(v4221)
  t333 = (v4277 & 0x7fffff)
  t334 = (v4211 & 0x7fffff)
  t335 = extract<31:0>(v4324)
  t336 = (extract<31:0>(v4324) & 0x7fffff)
  t337 = (v4280 - v4306)
  t338 = (v4340 + extract<31:0>(v4366))
  t339 = (v4385 & 0x7fffff)
  t340 = (0x7fffff & v4385)
  t341 = (v4343 - v4396)
  t342 = extract<31:0>(v4366)
  t343 = (v4468 & 0x7fffff)
  t344 = (extract<31:0>(v4491) & extract<31:0>(v4366))
  t345 = (v4493 | extract<31:0>(v4466))
  t346 = extract<31:0>(v4444)
  t347 = (v4711 + v4501)
  t348 = extract<63:56>(v4763)
  t349 = extract<55:48>(v4763)
  t350 = extract<47:40>(v4763)
  t351 = extract<39:32>(v4763)
  t352 = extract<31:24>(v4763)
  t353 = extract<23:16>(v4763)
  t354 = extract<15:8>(v4763)
  t355 = extract<63:56>(v5383)
  t356 = extract<55:48>(v5383)
  t357 = extract<47:40>(v5383)
  t358 = extract<39:32>(v5383)
  t359 = extract<31:24>(v5383)
  t360 = extract<23:16>(v5383)
  t361 = extract<15:8>(v5383)
  t362 = (v5614 - v5621)
  t363 = extract<63:56>(v4931)
  t364 = extract<55:48>(v4931)
  t365 = extract<47:40>(v4931)
  t366 = extract<39:32>(v4931)
  t367 = extract<31:24>(v4931)
  t368 = extract<23:16>(v4931)
  t369 = extract<15:8>(v4931)
  t370 = (extract<31:0>(v5660) & extract<31:0>(v5548))
  t371 = extract<63:56>(v5720)
  t372 = extract<55:48>(v5720)
  t373 = extract<47:40>(v5720)
  t374 = extract<39:32>(v5720)
  t375 = extract<31:24>(v5719)
  t376 = extract<23:16>(v5719)
  t377 = extract<15:8>(v5719)
  t378 = extract<63:56>(v6785)
  t379 = extract<55:48>(v6785)
  t380 = extract<47:40>(v6785)
  t381 = extract<39:32>(v6785)
  t382 = extract<31:24>(v6785)
  t383 = extract<23:16>(v6785)
  t384 = extract<15:8>(v6785)
  t385 = extract<63:56>(v6930)
  t386 = extract<55:48>(v6930)
  t387 = extract<47:40>(v6930)
  t388 = extract<39:32>(v6930)
  t389 = extract<31:24>(v6930)
  t390 = extract<23:16>(v6930)
  t391 = extract<15:8>(v6930)
  t392 = extract<63:56>(v7077)
  t393 = extract<55:48>(v7077)
  t394 = extract<47:40>(v7077)
  t395 = extract<39:32>(v7077)
  t396 = extract<31:24>(v7077)
  t397 = extract<23:16>(v7077)
  t398 = extract<15:8>(v7077)
  t399 = extract<63:56>(v7164)
  t400 = extract<55:48>(v7164)
  t401 = extract<47:40>(v7164)
  t402 = extract<39:32>(v7164)
  t403 = extract<31:24>(v7164)
  t404 = extract<23:16>(v7164)
  t405 = extract<15:8>(v7164)
  t406 = extract<63:56>(v7281)
  t407 = extract<55:48>(v7281)
  t408 = extract<47:40>(v7281)
  t409 = extract<39:32>(v7281)
  t410 = extract<31:24>(v7281)
  t411 = extract<23:16>(v7281)
  t412 = extract<15:8>(v7281)
  t413 = extract<63:56>(v7359)
  t414 = extract<55:48>(v7359)
  t415 = extract<47:40>(v7359)
  t416 = extract<39:32>(v7359)
  t417 = extract<31:24>(v7359)
  t418 = extract<23:16>(v7359)
  t419 = extract<15:8>(v7359)
  t420 = extract<63:56>(v7612)
  t421 = extract<55:48>(v7612)
  t422 = extract<47:40>(v7612)
  t423 = extract<39:32>(v7612)
  t424 = extract<31:24>(v7612)
  t425 = extract<23:16>(v7612)
  t426 = extract<15:8>(v7612)
  t427 = extract<63:56>(v7743)
  t428 = extract<55:48>(v7743)
  t429 = extract<47:40>(v7743)
  t430 = extract<39:32>(v7743)
  t431 = extract<31:24>(v7743)
  t432 = extract<23:16>(v7743)
  t433 = extract<15:8>(v7743)
  t434 = extract<63:56>(v7786)
  t435 = extract<55:48>(v7786)
  t436 = extract<47:40>(v7786)
  t437 = extract<39:32>(v7786)
  t438 = extract<31:24>(v7786)
  t439 = extract<23:16>(v7786)
  t440 = extract<15:8>(v7786)
  t441 = extract<63:56>(v7817)
  t442 = extract<55:48>(v7817)
  t443 = extract<47:40>(v7817)
  t444 = extract<39:32>(v7817)
  t445 = extract<31:24>(v7817)
  t446 = extract<23:16>(v7817)
  t447 = extract<15:8>(v7817)
  t448 = extract<63:56>(v7915)
  t449 = extract<55:48>(v7915)
  t450 = extract<47:40>(v7915)
  t451 = extract<39:32>(v7915)
  t452 = extract<31:24>(v7915)
  t453 = extract<23:16>(v7915)
  t454 = extract<15:8>(v7915)
  t455 = extract<63:56>(v8066)
  t456 = extract<55:48>(v8066)
  t457 = extract<47:40>(v8066)
  t458 = extract<39:32>(v8066)
  t459 = extract<31:24>(v8066)
  t460 = extract<23:16>(v8066)
  t461 = extract<15:8>(v8066)
  t462 = extract<63:56>(v8183)
  t463 = extract<55:48>(v8183)
  t464 = extract<47:40>(v8183)
  t465 = extract<39:32>(v8183)
  t466 = extract<31:24>(v8183)
  t467 = extract<23:16>(v8183)
  t468 = extract<15:8>(v8183)
  t469 = extract<7:0>(v8469)
  t470 = (0x2 * extract<7:0>(v8469))
  t471 = (0x3 * extract<7:0>(v8469))
  t472 = (0x4 * extract<7:0>(v8469))
  t473 = (0x5 * extract<7:0>(v8469))
  t474 = (0x6 * extract<7:0>(v8469))
  t475 = (0x7 * extract<7:0>(v8469))
  t476 = (0x8 * extract<7:0>(v8469))
  t477 = (0x9 * extract<7:0>(v8469))
  t478 = (0xa * extract<7:0>(v8469))
  t479 = (0xb * extract<7:0>(v8469))
  t480 = (0xc * extract<7:0>(v8469))
  t481 = (0xd * extract<7:0>(v8469))
  t482 = (0xe * extract<7:0>(v8469))
  t483 = (0xf * extract<7:0>(v8469))
  t484 = (0x10 * extract<7:0>(v8469))
  t485 = (0x11 * extract<7:0>(v8469))
  t486 = (0x12 * extract<7:0>(v8469))
  t487 = (0x13 * extract<7:0>(v8469))
  t488 = (0x14 * extract<7:0>(v8469))
  t489 = (0x15 * extract<7:0>(v8469))
  t490 = (0x16 * extract<7:0>(v8469))
  t491 = (0x17 * extract<7:0>(v8469))
  t492 = (0x18 * extract<7:0>(v8469))
  t493 = (0x19 * extract<7:0>(v8469))
  t494 = (0x1a * extract<7:0>(v8469))
  t495 = (0x1b * extract<7:0>(v8469))
  t496 = (0x1c * extract<7:0>(v8469))
  t497 = (0x1d * extract<7:0>(v8469))
  t498 = (0x1e * extract<7:0>(v8469))
  t499 = (0x1f * extract<7:0>(v8469))
  t500 = (0x20 * extract<7:0>(v8469))
  t501 = (0x21 * extract<7:0>(v8469))
  t502 = (0x22 * extract<7:0>(v8469))
  t503 = (0x23 * extract<7:0>(v8469))
  t504 = (0x24 * extract<7:0>(v8469))
  t505 = (0x25 * extract<7:0>(v8469))
  t506 = (0x26 * extract<7:0>(v8469))
  t507 = (0x27 * extract<7:0>(v8469))
  t508 = (0x28 * extract<7:0>(v8469))
  t509 = (0x29 * extract<7:0>(v8469))
  t510 = (0x2a * extract<7:0>(v8469))
  t511 = (0x2b * extract<7:0>(v8469))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413be664: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14196ae0a: mov rbp, rsp
    rbp = v2770;

    // 0x14196ae14: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14196ae1f: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14196ae27: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14196ae52: mov r11, rdx
    r11 = v2840;

    // 0x14196ae6e: mov rbx, rdx
    rbx = v2872;

    // 0x14196ae88: mov rcx, rdi
    rcx = v2887;

    // 0x14196aea2: add rax, rdx
    rax = v2919;

    // 0x14196aed1: mov rdx, rcx
    rdx = v2970;

    // 0x14196aedb: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14196aee7: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14196aeff: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14196af0b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14196af17: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14196af44: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14196af4c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14196af5b: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x14196af63: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14196af72: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14196af7e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14196af8d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14196afb7: mov rax, rdi
    rax = v2887;

    // 0x14196afd1: add rdx, rcx
    rdx = v3210;

    // 0x14196afe5: mov rax, rdi
    rax = v2887;

    // 0x14196afff: add rdx, rcx
    rdx = v3270;

    // 0x14196b048: mov rax, rdi
    rax = v2887;

    // 0x14196b06a: add rdx, rcx
    rdx = v3392;

    // 0x14196b0a6: sub rdi, rcx
    rdi = v3481;

    // 0x14196b0b9: add rdx, rcx
    rdx = v3507;

    // 0x14196b0c0: add rdx, rax
    rdx = v3515;

    // 0x14196b0cc: mov r10, r9
    r10 = v3110;

    // 0x14196b0d6: mov rcx, r9
    rcx = v3110;

    // 0x14196b0d9: and rcx, rdx
    rcx = t1;

    // 0x14196b0dc: mov rax, r14
    rax = v3095;

    // 0x14196b0e2: mov rdi, r14
    rdi = v3095;

    // 0x14196b0e5: mov r15, r14
    r15 = v3095;

    // 0x14196b0f6: shr r10, 0x1f
    r10 = t2;

    // 0x14196b0fa: and r10, rdx
    r10 = t3;

    // 0x14196b10c: mov r12, rcx
    r12 = v3563;

    // 0x14196b10f: mov rbx, rcx
    rbx = v3563;

    // 0x14196b11a: mov rcx, r12
    rcx = v3652;

    // 0x14196b121: mov r11, r10
    r11 = v3615;

    // 0x14196b128: mov r13, r11
    r13 = v3667;

    // 0x14196b12f: add r13, rbx
    r13 = v3648;

    // 0x14196b132: mov r14, r13
    r14 = v3680;

    // 0x14196b135: add r13, rcx
    r13 = v3658;

    // 0x14196b148: mov r9, r13
    r9 = v3690;

    // 0x14196b14b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3043;

    // 0x14196b14f: lea rcx, [rsi + r13]
    rcx = v3716;

    // 0x14196b156: add r13, r13
    r13 = v3720;

    // 0x14196b159: mov r8, rcx
    r8 = v3718;

    // 0x14196b15c: sub rcx, r13
    rcx = v3718;

    // 0x14196b16d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3110;

    // 0x14196b174: shr rdi, 0x3e
    rdi = t4;

    // 0x14196b185: mov rax, qword ptr [rbp - 0xb8]
    rax = v3308;

    // 0x14196b19d: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x14196b1bc: mov r15, rdi
    r15 = v3859;

    // 0x14196b1e0: and r8, rax
    r8 = t5;

    // 0x14196b1e3: mov rdi, rsi
    rdi = v3716;

    // 0x14196b1e6: shr rdi, 0x25
    rdi = t6;

    // 0x14196b1ea: mov r12, rdx
    r12 = v3707;

    // 0x14196b20f: mov r10, rsi
    r10 = v3716;

    // 0x14196b212: shr r10, 0x24
    r10 = t7;

    // 0x14196b21f: adc r12d, edi
    r12 = t8;

    // 0x14196b222: add r12d, ebx
    r12 = t8;

    // 0x14196b225: and rcx, rax
    rcx = t9;

    // 0x14196b22b: sbb r12d, edx
    r12 = t8;

    // 0x14196b238: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3218;

    // 0x14196b240: shl r12, 0x25
    r12 = t10;

    // 0x14196b244: or r12, rcx
    r12 = t11;

    // 0x14196b250: mov r10, qword ptr [rbp - 0x90]
    r10 = v3095;

    // 0x14196b257: mov rdx, r10
    rdx = v4105;

    // 0x14196b26f: mov rax, r11
    rax = v4141;

    // 0x14196b290: add rcx, rdx
    rcx = v4176;

    // 0x14196b293: mov rdx, rcx
    rdx = v4191;

    // 0x14196b296: add rcx, rax
    rcx = v4147;

    // 0x14196b299: mov rdi, rcx
    rdi = v4201;

    // 0x14196b29c: lea r14d, [rcx + rsi]
    r14 = t12;

    // 0x14196b2a2: mov r13, rsi
    r13 = v3716;

    // 0x14196b2a7: mov ebx, r14d
    rbx = t12;

    // 0x14196b2aa: sub r14d, ecx
    r14 = t12;

    // 0x14196b2ba: mov rax, rsi
    rax = v3716;

    // 0x14196b2bd: shr rax, 0x16
    rax = t13;

    // 0x14196b2c1: mov r9, rdi
    r9 = v4243;

    // 0x14196b2d0: mov r8d, r13d
    r8 = t14;

    // 0x14196b2d3: and r8d, esi
    r8 = t15;

    // 0x14196b2dd: and ebx, esi
    rbx = t16;

    // 0x14196b2df: and r14d, esi
    r14 = t17;

    // 0x14196b2e2: mov rax, r13
    rax = v4221;

    // 0x14196b2e5: shr rax, 0x17
    rax = t18;

    // 0x14196b2e9: mov rdx, rdi
    rdx = v4243;

    // 0x14196b2f0: lea r15d, [rdx + rax]
    r15 = t19;

    // 0x14196b2f4: and eax, esi
    rax = t20;

    // 0x14196b2fc: seta r12b
    r12 = t21;

    // 0x14196b30a: add r15d, r12d
    r15 = t22;

    // 0x14196b30d: mov ebx, r15d
    rbx = t22;

    // 0x14196b310: and ebx, esi
    rbx = t23;

    // 0x14196b312: sub r15d, r9d
    r15 = t22;

    // 0x14196b315: sub r15d, r8d
    r15 = t22;

    // 0x14196b318: and esi, r15d
    rsi = t24;

    // 0x14196b31b: shl r15, 0x17
    r15 = t25;

    // 0x14196b31f: or r14, r15
    r14 = t26;

    // 0x14196b322: mov r15, r13
    r15 = v4221;

    // 0x14196b325: shr r15, 0x2e
    r15 = t27;

    // 0x14196b32d: seta cl
    rcx = t28;

    // 0x14196b330: add edx, r12d
    rdx = t29;

    // 0x14196b33b: sete al
    rax = t30;

    // 0x14196b33e: and eax, r12d
    rax = t31;

    // 0x14196b341: or eax, ecx
    rax = t32;

    // 0x14196b353: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4154;

    // 0x14196b35d: mov rdx, rcx
    rdx = v4534;

    // 0x14196b360: mov r12, qword ptr [rbp - 0x90]
    r12 = v3095;

    // 0x14196b367: mov rcx, r12
    rcx = v4544;

    // 0x14196b381: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4288;

    // 0x14196b393: shr r13, 0x2d
    r13 = t33;

    // 0x14196b3c3: add r10d, r15d
    r10 = t34;

    // 0x14196b3c6: add r10d, eax
    r10 = t35;

    // 0x14196b3c9: sub r10d, esi
    r10 = t35;

    // 0x14196b3d6: and r14, rax
    r14 = t36;

    // 0x14196b3d9: shl r10, 0x2e
    r10 = t37;

    // 0x14196b3dd: mov r11, qword ptr [rbp - 0x48]
    r11 = v4085;

    // 0x14196b3e1: sub r14, r11
    r14 = t38;

    // 0x14196b3e4: add r14, r10
    r14 = t39;

    // 0x14196b400: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2805;

    // 0x14196b418: mov r8, rax
    r8 = v4811;

    // 0x14196b41b: mov r10, rax
    r10 = v4811;

    // 0x14196b41e: xor r8, rsi
    r8 = v4813;

    // 0x14196b425: mov rcx, r8
    rcx = v4826;

    // 0x14196b42c: mov rax, r8
    rax = v4826;

    // 0x14196b454: mov rsi, r10
    rsi = v4817;

    // 0x14196b457: xor rsi, rdx
    rsi = v4876;

    // 0x14196b45e: mov rcx, rsi
    rcx = v4887;

    // 0x14196b465: mov r12, rsi
    r12 = v4887;

    // 0x14196b47b: add r14, r11
    r14 = v4753;

    // 0x14196b4ac: mov rdx, r10
    rdx = v4817;

    // 0x14196b4af: mov r13, r10
    r13 = v4817;

    // 0x14196b4b9: xor rdx, rax
    rdx = v4984;

    // 0x14196b4c0: mov rcx, rdx
    rcx = v5008;

    // 0x14196b4c7: mov r8, rdx
    r8 = v5008;

    // 0x14196b4db: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3329;

    // 0x14196b4e2: mov r10, qword ptr [rbp - 0x30]
    r10 = v3278;

    // 0x14196b515: mov rdx, r13
    rdx = v4988;

    // 0x14196b518: xor rdx, rax
    rdx = v5100;

    // 0x14196b51f: mov rcx, rdx
    rcx = v5111;

    // 0x14196b526: mov r8, rdx
    r8 = v5111;

    // 0x14196b55d: imul r9, rcx
    r9 = v4857;

    // 0x14196b56e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3125;

    // 0x14196b572: mov rdi, rsi
    rdi = v5224;

    // 0x14196b575: xor rdi, rdx
    rdi = t40;

    // 0x14196b578: imul rdi, rdx
    rdi = t41;

    // 0x14196b57c: mov rcx, rdi
    rcx = v5235;

    // 0x14196b57f: shr rcx, 0x3c
    rcx = t42;

    // 0x14196b583: mov rbx, rdi
    rbx = v5235;

    // 0x14196b586: shr rbx, 0x20
    rbx = t43;

    // 0x14196b58a: shr rbx, cl
    rbx = t44;

    // 0x14196b597: mov r11, rsi
    r11 = v5224;

    // 0x14196b59a: xor r11, r8
    r11 = t45;

    // 0x14196b59d: imul r11, r8
    r11 = t46;

    // 0x14196b5a1: mov rcx, r11
    rcx = v5275;

    // 0x14196b5a4: shr rcx, 0x3c
    rcx = t47;

    // 0x14196b5a8: mov rax, r11
    rax = v5275;

    // 0x14196b5ab: shr rax, 0x20
    rax = t48;

    // 0x14196b5af: shr rax, cl
    rax = t49;

    // 0x14196b5b2: xor rbx, rdi
    rbx = t50;

    // 0x14196b5b5: imul rbx, rdx
    rbx = t51;

    // 0x14196b5b9: xor rax, r11
    rax = t52;

    // 0x14196b5bc: imul rax, r8
    rax = t53;

    // 0x14196b5ca: mov rdi, rsi
    rdi = v5224;

    // 0x14196b5cd: xor rdi, rdx
    rdi = t54;

    // 0x14196b5d0: imul rdi, rdx
    rdi = t55;

    // 0x14196b5d4: mov rcx, rdi
    rcx = v5337;

    // 0x14196b5d7: shr rcx, 0x3c
    rcx = t56;

    // 0x14196b5db: mov r11, rdi
    r11 = v5337;

    // 0x14196b5de: shr r11, 0x20
    r11 = t57;

    // 0x14196b5e2: shr r11, cl
    r11 = t58;

    // 0x14196b5e5: xor r11, rdi
    r11 = t59;

    // 0x14196b5e8: imul r11, rdx
    r11 = t60;

    // 0x14196b5ec: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2840;

    // 0x14196b5f7: xor rbx, rax
    rbx = t61;

    // 0x14196b608: add r15, rbx
    r15 = t62;

    // 0x14196b60b: xor r11, rax
    r11 = t63;

    // 0x14196b61a: xor rdi, r11
    rdi = t64;

    // 0x14196b61d: setne cl
    rcx = t65;

    // 0x14196b631: mov r11, rsi
    r11 = v5224;

    // 0x14196b634: xor r11, rdx
    r11 = t66;

    // 0x14196b637: imul r11, rdx
    r11 = t67;

    // 0x14196b63b: mov rcx, r11
    rcx = v5458;

    // 0x14196b63e: shr rcx, 0x3c
    rcx = t68;

    // 0x14196b642: mov rbx, r11
    rbx = v5458;

    // 0x14196b645: shr rbx, 0x20
    rbx = t69;

    // 0x14196b649: shr rbx, cl
    rbx = t70;

    // 0x14196b64c: xor rbx, r11
    rbx = t71;

    // 0x14196b64f: imul rbx, rdx
    rbx = t72;

    // 0x14196b653: xor rbx, rax
    rbx = t73;

    // 0x14196b662: xor rcx, rbx
    rcx = t74;

    // 0x14196b665: setne dl
    rdx = t75;

    // 0x14196b671: or rcx, rdi
    rcx = t76;

    // 0x14196b674: sete dl
    rdx = t77;

    // 0x14196b681: xor rsi, rdi
    rsi = t78;

    // 0x14196b684: imul rsi, rdi
    rsi = t79;

    // 0x14196b688: mov rcx, rsi
    rcx = v5559;

    // 0x14196b68b: shr rcx, 0x3c
    rcx = t80;

    // 0x14196b68f: mov r11, rsi
    r11 = v5559;

    // 0x14196b692: mov rbx, rsi
    rbx = v5559;

    // 0x14196b695: shr r11, 0x20
    r11 = t81;

    // 0x14196b699: shr r11, cl
    r11 = t82;

    // 0x14196b6a6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3411;

    // 0x14196b6b2: xor r11, rbx
    r11 = t83;

    // 0x14196b6b5: imul r11, rdi
    r11 = t84;

    // 0x14196b6b9: xor r11, rax
    r11 = t85;

    // 0x14196b6cd: setne sil
    rsi = t86;

    // 0x14196b6d5: sete cl
    rcx = t87;

    // 0x14196b6d8: mov r10, rcx
    r10 = v5658;

    // 0x14196b6e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v3017;

    // 0x14196b6ec: mov r11, r8
    r11 = v5664;

    // 0x14196b6f6: mov rcx, r11
    rcx = v5675;

    // 0x14196b6fd: mov rax, r11
    rax = v5675;

    // 0x14196b711: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3527;

    // 0x14196b719: and r10d, edx
    r10 = t88;

    // 0x14196b731: mov rdi, r8
    rdi = v5664;

    // 0x14196b73b: mov rcx, rdi
    rcx = v5760;

    // 0x14196b742: mov rsi, rdi
    rsi = v5760;

    // 0x14196b760: mov rdi, r8
    rdi = v5664;

    // 0x14196b76a: mov rcx, rdi
    rcx = v5818;

    // 0x14196b771: mov r11, rdi
    r11 = v5818;

    // 0x14196b7ac: mov rdi, r8
    rdi = v5664;

    // 0x14196b7b6: mov rcx, rdi
    rcx = v5901;

    // 0x14196b7bd: mov r11, rdi
    r11 = v5901;

    // 0x14196b7de: imul r15, r10
    r15 = t89;

    // 0x14196b7e2: mov r11, qword ptr [rbp - 0x10]
    r11 = v2874;

    // 0x14196b7e9: mov r10, qword ptr [rbp - 0x28]
    r10 = v2807;

    // 0x14196b7fa: sub rdx, r15
    rdx = t90;

    // 0x14196b821: mov rdi, rax
    rdi = v6016;

    // 0x14196b839: mov rcx, r8
    rcx = v6045;

    // 0x14196b840: mov r11, r8
    r11 = v6045;

    // 0x14196b854: add rdx, r15
    rdx = v5957;

    // 0x14196b857: sub r11, rdx
    r11 = t91;

    // 0x14196b864: add rsi, r11
    rsi = t92;

    // 0x14196b875: sub r8, rdx
    r8 = t93;

    // 0x14196b878: sub r8, rsi
    r8 = v6124;

    // 0x14196b885: mov r11, r14
    r11 = v6010;

    // 0x14196b888: xor r11, rax
    r11 = v6140;

    // 0x14196b88f: mov rcx, r11
    rcx = v6151;

    // 0x14196b896: mov r9, r11
    r9 = v6151;

    // 0x14196b8ad: mov rbx, r14
    rbx = v6010;

    // 0x14196b8b0: xor rbx, r11
    rbx = v6187;

    // 0x14196b8b7: mov rcx, rbx
    rcx = v6198;

    // 0x14196b8be: mov r15, rbx
    r15 = v6198;

    // 0x14196b8c5: shr r15, cl
    r15 = v6213;

    // 0x14196b8d6: mov rbx, r13
    rbx = v5377;

    // 0x14196b90d: mov r11, r14
    r11 = v6010;

    // 0x14196b910: xor r11, rax
    r11 = v6305;

    // 0x14196b917: mov rcx, r11
    rcx = v6316;

    // 0x14196b91e: mov r15, r11
    r15 = v6316;

    // 0x14196b944: mov r10, rcx
    r10 = v6380;

    // 0x14196b958: mov r15, r14
    r15 = v6010;

    // 0x14196b95b: xor r15, rax
    r15 = v6395;

    // 0x14196b962: mov rcx, r15
    rcx = v6406;

    // 0x14196b969: mov r11, r15
    r11 = v6406;

    // 0x14196b9ab: mov r11, r14
    r11 = v6010;

    // 0x14196b9ae: xor r11, rax
    r11 = v6497;

    // 0x14196b9b5: mov rcx, r11
    rcx = v6508;

    // 0x14196b9bc: mov rdi, r11
    rdi = v6508;

    // 0x14196b9d7: mov rcx, rdi
    rcx = v6548;

    // 0x14196b9da: sub rcx, rdx
    rcx = t94;

    // 0x14196b9dd: sub rcx, rsi
    rcx = v6568;

    // 0x14196b9e0: sub rcx, r8
    rcx = v6576;

    // 0x14196b9ed: add rax, rcx
    rax = t95;

    // 0x14196b9fa: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4817;

    // 0x14196ba01: xor r9, r11
    r9 = v6602;

    // 0x14196ba08: mov rcx, r9
    rcx = v6613;

    // 0x14196ba0f: mov r13, r9
    r13 = v6613;

    // 0x14196ba2e: mov r9, rcx
    r9 = v6662;

    // 0x14196ba35: mov r10, r13
    r10 = v6653;

    // 0x14196ba38: sub r10, rdx
    r10 = t96;

    // 0x14196ba3b: sub r10, rsi
    r10 = v6688;

    // 0x14196ba3e: sub r10, r8
    r10 = v6696;

    // 0x14196ba41: sub r10, rax
    r10 = v6704;

    // 0x14196ba4e: add r11, r10
    r11 = t97;

    // 0x14196ba51: add rdx, qword ptr [rbp - 0xd8]
    rdx = t98;

    // 0x14196ba58: add rdx, rsi
    rdx = v6730;

    // 0x14196ba5b: add rdx, r8
    rdx = v6738;

    // 0x14196ba5e: add rdx, rax
    rdx = v6746;

    // 0x14196ba6b: add r10, rdx
    r10 = t99;

    // 0x14196ba6e: mov r12, qword ptr [rbp - 0x50]
    r12 = v5192;

    // 0x14196ba79: add r10, r11
    r10 = v6764;

    // 0x14196ba80: mov rax, qword ptr [rbp - 0xc0]
    rax = v3030;

    // 0x14196ba87: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2991;

    // 0x14196ba8e: sub rcx, rax
    rcx = t100;

    // 0x14196ba91: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5720;

    // 0x14196ba95: mov rdx, rdi
    rdx = v6816;

    // 0x14196ba98: imul rdx, rcx
    rdx = t101;

    // 0x14196ba9c: mov r15, qword ptr [rbp - 0x40]
    r15 = v6016;

    // 0x14196baa0: mov rbx, r15
    rbx = v6824;

    // 0x14196baa3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5984;

    // 0x14196baa7: or rbx, rsi
    rbx = v6828;

    // 0x14196baaa: lea r8, [rax + rdx]
    r8 = t102;

    // 0x14196baae: mov rax, qword ptr [rbp - 0x88]
    rax = v3017;

    // 0x14196bab5: sub rax, r8
    rax = t103;

    // 0x14196babc: add rdx, rax
    rdx = v6820;

    // 0x14196babf: sub rcx, rdx
    rcx = t104;

    // 0x14196bac2: mov rdx, r9
    rdx = v6673;

    // 0x14196bac5: mov r9, qword ptr [rbp - 0x30]
    r9 = v6253;

    // 0x14196bac9: or rdx, r9
    rdx = v6871;

    // 0x14196bad0: sub r14, r8
    r14 = t105;

    // 0x14196bad3: sub r14, rax
    r14 = v6884;

    // 0x14196bad6: add rax, r8
    rax = v6837;

    // 0x14196bad9: sub r14, rcx
    r14 = v6892;

    // 0x14196badc: add rax, rcx
    rax = v6900;

    // 0x14196bae3: mov r11, r12
    r11 = v6774;

    // 0x14196bae6: add rax, r14
    rax = v6916;

    // 0x14196bae9: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x14196bb03: mov rax, qword ptr [rbp - 0x128]
    rax = v3004;

    // 0x14196bb0a: imul rdx, rax
    rdx = t106;

    // 0x14196bb0e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3308;

    // 0x14196bb15: add rdx, rcx
    rdx = v6966;

    // 0x14196bb18: imul rdx, rdi
    rdx = t107;

    // 0x14196bb1c: mov r10, rdi
    r10 = v6816;

    // 0x14196bb1f: mov r14, r9
    r14 = v6871;

    // 0x14196bb22: or r14, rsi
    r14 = v6828;

    // 0x14196bb25: or r14, r15
    r14 = v6824;

    // 0x14196bb28: mov rdi, r14
    rdi = v6995;

    // 0x14196bb2b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6662;

    // 0x14196bb2f: or rdi, rsi
    rdi = v7004;

    // 0x14196bb32: lea r8, [rcx + rax]
    r8 = v6964;

    // 0x14196bb36: sub r8, rdx
    r8 = t108;

    // 0x14196bb47: imul rdi, rax
    rdi = t109;

    // 0x14196bb4b: add rdi, rcx
    rdi = v7029;

    // 0x14196bb4e: sub rdi, rdx
    rdi = t110;

    // 0x14196bb51: sub rdi, r8
    rdi = v7041;

    // 0x14196bb54: add rdx, qword ptr [rbp - 0xa0]
    rdx = v6980;

    // 0x14196bb5b: add rdx, r8
    rdx = v7057;

    // 0x14196bb62: add rdx, rdi
    rdx = v7065;

    // 0x14196bb74: mov rdx, r8
    rdx = v7096;

    // 0x14196bb88: mov rax, qword ptr [rbp - 0x88]
    rax = v3017;

    // 0x14196bb9d: mov r15, qword ptr [rbp - 0x20]
    r15 = v2805;

    // 0x14196bba4: imul rdi, r10
    rdi = t111;

    // 0x14196bba8: sub rax, rdi
    rax = t112;

    // 0x14196bbab: add rax, r8
    rax = t113;

    // 0x14196bbae: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3097;

    // 0x14196bbb5: sub rcx, r15
    rcx = t114;

    // 0x14196bbbf: add rdx, rcx
    rdx = t115;

    // 0x14196bbc2: sub rdx, rdi
    rdx = t116;

    // 0x14196bbc5: add rdi, qword ptr [rbp - 0x148]
    rdi = t117;

    // 0x14196bbcc: mov r8, rax
    r8 = v7154;

    // 0x14196bbd3: sub rdx, r8
    rdx = v7191;

    // 0x14196bbd6: sub rax, r8
    rax = v7154;

    // 0x14196bbd9: add rdi, r8
    rdi = v7199;

    // 0x14196bbe0: sub rax, rdx
    rax = v7221;

    // 0x14196bbe3: add rdi, rdx
    rdi = v7229;

    // 0x14196bbe6: mov rcx, rsi
    rcx = v7004;

    // 0x14196bbe9: or rcx, r11
    rcx = v6928;

    // 0x14196bbf4: add rdi, rax
    rdi = v7249;

    // 0x14196bbfc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5645;

    // 0x14196bc00: or rcx, qword ptr [rbp - 0x100]
    rcx = t118;

    // 0x14196bc07: mov r9, qword ptr [rbp - 0x108]
    r9 = v5434;

    // 0x14196bc0e: or r9, rcx
    r9 = t119;

    // 0x14196bc11: or r9, r14
    r9 = v7311;

    // 0x14196bc14: or r9, rsi
    r9 = v7318;

    // 0x14196bc17: mov rdi, r9
    rdi = v7325;

    // 0x14196bc1a: or rdi, r11
    rdi = v7332;

    // 0x14196bc1d: mov r10, r11
    r10 = v6928;

    // 0x14196bc2a: imul r8, rdi
    r8 = t120;

    // 0x14196bc38: add rdi, r8
    rdi = t121;

    // 0x14196bc3b: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t122;

    // 0x14196bc52: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2807;

    // 0x14196bc59: mov r11, qword ptr [rbp - 0x150]
    r11 = v3082;

    // 0x14196bc6d: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3069;

    // 0x14196bc87: mov rax, qword ptr [rbp - 0xe8]
    rax = v6380;

    // 0x14196bc94: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2840;

    // 0x14196bca6: mov rsi, rax
    rsi = v7445;

    // 0x14196bcaf: mov r11, qword ptr [rbp - 0x60]
    r11 = v5179;

    // 0x14196bcba: mov rax, r11
    rax = v7472;

    // 0x14196bccf: or rax, r11
    rax = v7494;

    // 0x14196bcd2: or rax, rsi
    rax = v7501;

    // 0x14196bcd9: imul rax, r8
    rax = v7409;

    // 0x14196bce0: adc rcx, r15
    rcx = v7395;

    // 0x14196bd0d: mov r15, r10
    r15 = v7341;

    // 0x14196bd10: or r14, r10
    r14 = v7341;

    // 0x14196bd13: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5720;

    // 0x14196bd17: or r14, rcx
    r14 = v7590;

    // 0x14196bd1a: or r14, qword ptr [rbp - 0x10]
    r14 = v7592;

    // 0x14196bd1e: mov rax, qword ptr [rbp - 0xd0]
    rax = v3151;

    // 0x14196bd25: imul rax, r14
    rax = t123;

    // 0x14196bd29: add rax, qword ptr [rbp - 0xa0]
    rax = v7608;

    // 0x14196bd42: mov r11, qword ptr [rbp - 0x90]
    r11 = v3095;

    // 0x14196bd4d: mov rax, qword ptr [rbp - 0x48]
    rax = v4085;

    // 0x14196bd51: sub rdi, rax
    rdi = t124;

    // 0x14196bd54: imul rdi, rcx
    rdi = t125;

    // 0x14196bd58: add rax, rdi
    rax = t126;

    // 0x14196bd5b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4763;

    // 0x14196bd5f: sub rcx, rdi
    rcx = t127;

    // 0x14196bd74: sub rdi, rax
    rdi = t128;

    // 0x14196bd77: sub r11, rax
    r11 = t128;

    // 0x14196bd7a: lea r8, [rax + rcx]
    r8 = v7653;

    // 0x14196bd7e: sub rdi, rcx
    rdi = v7681;

    // 0x14196bd81: sub r11, rcx
    r11 = v7689;

    // 0x14196bd84: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6253;

    // 0x14196bd8c: add r8, rdi
    r8 = v7697;

    // 0x14196bd8f: sub r11, rdi
    r11 = v7707;

    // 0x14196bd92: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7259;

    // 0x14196bd9a: add r11, r8
    r11 = v7721;

    // 0x14196bda5: mov rax, qword ptr [rbp - 0x98]
    rax = v7164;

    // 0x14196bdac: sub rax, qword ptr [rbp - 0x130]
    rax = t129;

    // 0x14196bdbd: add rdi, rax
    rdi = t130;

    // 0x14196bdc0: imul rdi, r14
    rdi = t131;

    // 0x14196bdc4: add rdi, qword ptr [rbp - 0x120]
    rdi = t132;

    // 0x14196bddd: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3110;

    // 0x14196bde4: imul rax, rdi
    rax = t133;

    // 0x14196bdec: add rax, rdi
    rax = v7807;

    // 0x14196be05: mov r14, qword ptr [rbp - 0x160]
    r14 = v3112;

    // 0x14196be0c: imul rdi, r14
    rdi = t134;

    // 0x14196be10: imul r9, r14
    r9 = t135;

    // 0x14196be22: imul r11, r9
    r11 = t136;

    // 0x14196be26: add r11, rdi
    r11 = t137;

    // 0x14196be29: imul r14, r8
    r14 = t138;

    // 0x14196be37: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2807;

    // 0x14196be3e: add r14, rdi
    r14 = t139;

    // 0x14196be41: imul r9, rax
    r9 = t140;

    // 0x14196be4f: add rax, r14
    rax = t141;

    // 0x14196be52: add rax, r9
    rax = t142;

    // 0x14196be59: add rax, r11
    rax = v7858;

    // 0x14196be71: mov r14, qword ptr [rbp - 0x168]
    r14 = v3056;

    // 0x14196be85: mov r8, qword ptr [rbp - 0x170]
    r8 = v3138;

    // 0x14196be8c: imul rdi, r8
    rdi = t143;

    // 0x14196be90: sub r8, rax
    r8 = t144;

    // 0x14196be9d: add r8, r11
    r8 = t145;

    // 0x14196bea0: mov r9, qword ptr [rbp - 0x18]
    r9 = v5720;

    // 0x14196bea4: or rbx, r9
    rbx = v7979;

    // 0x14196bea7: imul rbx, r8
    rbx = t146;

    // 0x14196beab: sub rdi, rax
    rdi = t147;

    // 0x14196beae: sub rdi, rbx
    rdi = t148;

    // 0x14196beb1: add rdi, r11
    rdi = t149;

    // 0x14196beb8: sub r8, rbx
    r8 = t150;

    // 0x14196bebb: sub r8, rdi
    r8 = v8020;

    // 0x14196bec2: add rbx, rax
    rbx = t151;

    // 0x14196bec5: add rbx, rdi
    rbx = v8040;

    // 0x14196bed2: add rax, rbx
    rax = t152;

    // 0x14196bed5: add rax, r8
    rax = v8058;

    // 0x14196beea: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5383;

    // 0x14196beee: sub rax, rcx
    rax = t153;

    // 0x14196bef5: add rax, rcx
    rax = v8087;

    // 0x14196bef8: sub r13, rax
    r13 = t154;

    // 0x14196befb: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2792;

    // 0x14196bf02: add rax, r8
    rax = t155;

    // 0x14196bf0f: sub rdx, rax
    rdx = t156;

    // 0x14196bf12: mov r11, qword ptr [rbp - 0x10]
    r11 = v6662;

    // 0x14196bf1a: sub r13, rdx
    r13 = v8109;

    // 0x14196bf27: add rdi, r13
    rdi = t157;

    // 0x14196bf2a: add rdx, rax
    rdx = v8119;

    // 0x14196bf37: add rax, rdx
    rax = t158;

    // 0x14196bf3e: add rax, rdi
    rax = v8171;

    // 0x14196bf6f: imul rax, r9
    rax = t159;

    // 0x14196bf7d: imul rdi, r9
    rdi = t160;

    // 0x14196bf8b: add rdx, rdi
    rdx = t161;

    // 0x14196bf93: sub rdi, rdx
    rdi = v8239;

    // 0x14196bfa0: add r8, rdi
    r8 = t162;

    // 0x14196bfa8: sub rdi, r8
    rdi = v8257;

    // 0x14196bfb5: add r9, rdi
    r9 = t163;

    // 0x14196bfbc: sub rdi, r9
    rdi = v8279;

    // 0x14196bfc9: add r10, rdi
    r10 = t164;

    // 0x14196bfd0: sub rdi, r10
    rdi = v8301;

    // 0x14196bfdd: add rcx, rdi
    rcx = t165;

    // 0x14196bfe4: add rax, r14
    rax = t166;

    // 0x14196bfe7: add rax, rdx
    rax = v8345;

    // 0x14196bfea: add rax, r8
    rax = v8353;

    // 0x14196bfed: add rax, r9
    rax = v8361;

    // 0x14196bff0: add rax, r10
    rax = v8369;

    // 0x14196bff3: add rax, rcx
    rax = v8377;

    // 0x14196bff6: add rax, qword ptr [rbp - 0x50]
    rax = t167;

    // 0x14196c004: add rcx, rax
    rcx = t168;

    // 0x14196c00e: pop rbp
    rbp = v2057;

    // 0x1403f29b9: mov rsp, r12
    rsp = v6938;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6930;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7077;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7281;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7359;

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
    r9 = v7612;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7743;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7786;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7817;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7915;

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
    rdx = v8066;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f29c9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t169;
    *(uint8_t*)0x7fff001fee4e = t170;
    *(uint8_t*)0x7fff001fee4d = t171;
    *(uint8_t*)0x7fff001fee4c = t172;
    *(uint8_t*)0x7fff001fee4b = t173;
    *(uint8_t*)0x7fff001fee4a = t174;
    *(uint8_t*)0x7fff001fee49 = t175;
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
    *(uint8_t*)0x7fff001fee77 = t176;
    *(uint8_t*)0x7fff001fee76 = t177;
    *(uint8_t*)0x7fff001fee75 = t178;
    *(uint8_t*)0x7fff001fee74 = t179;
    *(uint8_t*)0x7fff001fee73 = t180;
    *(uint8_t*)0x7fff001fee72 = t181;
    *(uint8_t*)0x7fff001fee71 = t182;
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
    *(uint8_t*)0x7fff001fee97 = t183;
    *(uint8_t*)0x7fff001fee96 = t184;
    *(uint8_t*)0x7fff001fee95 = t185;
    *(uint8_t*)0x7fff001fee94 = t186;
    *(uint8_t*)0x7fff001fee93 = t187;
    *(uint8_t*)0x7fff001fee92 = t188;
    *(uint8_t*)0x7fff001fee91 = t189;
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
    *(uint8_t*)0x7fff001feecf = t190;
    *(uint8_t*)0x7fff001feece = t191;
    *(uint8_t*)0x7fff001feecd = t192;
    *(uint8_t*)0x7fff001feecc = t193;
    *(uint8_t*)0x7fff001feecb = t194;
    *(uint8_t*)0x7fff001feeca = t195;
    *(uint8_t*)0x7fff001feec9 = t196;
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
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t204;
    *(uint8_t*)0x7fff001fef2e = t205;
    *(uint8_t*)0x7fff001fef2d = t206;
    *(uint8_t*)0x7fff001fef2c = t207;
    *(uint8_t*)0x7fff001fef2b = t208;
    *(uint8_t*)0x7fff001fef2a = t209;
    *(uint8_t*)0x7fff001fef29 = t210;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t211;
    *(uint8_t*)0x7fff001fef3e = t212;
    *(uint8_t*)0x7fff001fef3d = t213;
    *(uint8_t*)0x7fff001fef3c = t214;
    *(uint8_t*)0x7fff001fef3b = t215;
    *(uint8_t*)0x7fff001fef3a = t216;
    *(uint8_t*)0x7fff001fef39 = t217;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t218;
    *(uint8_t*)0x7fff001fef46 = t219;
    *(uint8_t*)0x7fff001fef45 = t220;
    *(uint8_t*)0x7fff001fef44 = t221;
    *(uint8_t*)0x7fff001fef43 = t222;
    *(uint8_t*)0x7fff001fef42 = t223;
    *(uint8_t*)0x7fff001fef41 = t224;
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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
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
    *(uint8_t*)0x7fff001fef97 = t232;
    *(uint8_t*)0x7fff001fef96 = t233;
    *(uint8_t*)0x7fff001fef95 = t234;
    *(uint8_t*)0x7fff001fef94 = t235;
    *(uint8_t*)0x7fff001fef93 = t236;
    *(uint8_t*)0x7fff001fef92 = t237;
    *(uint8_t*)0x7fff001fef91 = t238;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t239;
    *(uint8_t*)0x7fff001fef9e = t240;
    *(uint8_t*)0x7fff001fef9d = t241;
    *(uint8_t*)0x7fff001fef9c = t242;
    *(uint8_t*)0x7fff001fef9b = t243;
    *(uint8_t*)0x7fff001fef9a = t244;
    *(uint8_t*)0x7fff001fef99 = t245;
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
    *(uint8_t*)0x7fff001fefb7 = t246;
    *(uint8_t*)0x7fff001fefb6 = t247;
    *(uint8_t*)0x7fff001fefb5 = t248;
    *(uint8_t*)0x7fff001fefb4 = t249;
    *(uint8_t*)0x7fff001fefb3 = t250;
    *(uint8_t*)0x7fff001fefb2 = t251;
    *(uint8_t*)0x7fff001fefb1 = t252;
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

    // 0x1403a4d5d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413be675: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413be686: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14196ae09: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14196ae18: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x78;
    *(uint8_t*)0x7fff001fed5e = 0xc0;
    *(uint8_t*)0x7fff001fed5d = 0xf5;
    *(uint8_t*)0x7fff001fed5c = 0x2;
    *(uint8_t*)0x7fff001fed5b = 0x62;
    *(uint8_t*)0x7fff001fed5a = 0x86;
    *(uint8_t*)0x7fff001fed59 = 0x45;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x14196ae39: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6518d2ac840e38c1;

    // 0x14196ae3c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14196ae4c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6518d2ac840e38c2;

    // 0x14196ae55: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2840;

    // 0x14196ae68: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc70648d148703cde;

    // 0x14196aeb2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x68;
    *(uint8_t*)0x7fff001fecfe = 0x8e;
    *(uint8_t*)0x7fff001fecfd = 0x43;
    *(uint8_t*)0x7fff001fecfc = 0xee;
    *(uint8_t*)0x7fff001fecfb = 0x74;
    *(uint8_t*)0x7fff001fecfa = 0x1a;
    *(uint8_t*)0x7fff001fecf9 = 0x34;
    *(uint64_t*)0x7fff001fecf8 = v2937;

    // 0x14196aebd: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x68;
    *(uint8_t*)0x7fff001fecf6 = 0x8e;
    *(uint8_t*)0x7fff001fecf5 = 0xc3;
    *(uint8_t*)0x7fff001fecf4 = 0xed;
    *(uint8_t*)0x7fff001fecf3 = 0x74;
    *(uint8_t*)0x7fff001fecf2 = 0x3a;
    *(uint8_t*)0x7fff001fecf1 = 0x24;
    *(uint64_t*)0x7fff001fecf0 = v2955;

    // 0x14196aed4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2970;

    // 0x14196aee0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t253;
    *(uint8_t*)0x7fff001fed1e = t254;
    *(uint8_t*)0x7fff001fed1d = t255;
    *(uint8_t*)0x7fff001fed1c = t256;
    *(uint8_t*)0x7fff001fed1b = t257;
    *(uint8_t*)0x7fff001fed1a = t258;
    *(uint8_t*)0x7fff001fed19 = t259;
    *(uint64_t*)0x7fff001fed18 = v2991;

    // 0x14196aeec: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t260;
    *(uint8_t*)0x7fff001fed0e = t261;
    *(uint8_t*)0x7fff001fed0d = t262;
    *(uint8_t*)0x7fff001fed0c = t263;
    *(uint8_t*)0x7fff001fed0b = t264;
    *(uint8_t*)0x7fff001fed0a = t265;
    *(uint8_t*)0x7fff001fed09 = t266;
    *(uint64_t*)0x7fff001fed08 = v3004;

    // 0x14196aef8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3017;

    // 0x14196af04: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t267;
    *(uint8_t*)0x7fff001fed76 = t268;
    *(uint8_t*)0x7fff001fed75 = t269;
    *(uint8_t*)0x7fff001fed74 = t270;
    *(uint8_t*)0x7fff001fed73 = t271;
    *(uint8_t*)0x7fff001fed72 = t272;
    *(uint8_t*)0x7fff001fed71 = t273;
    *(uint64_t*)0x7fff001fed70 = v3030;

    // 0x14196af13: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t274;
    *(uint8_t*)0x7fff001fedb6 = t275;
    *(uint8_t*)0x7fff001fedb5 = t276;
    *(uint8_t*)0x7fff001fedb4 = t277;
    *(uint8_t*)0x7fff001fedb3 = t278;
    *(uint8_t*)0x7fff001fedb2 = t279;
    *(uint8_t*)0x7fff001fedb1 = t280;
    *(uint64_t*)0x7fff001fedb0 = v3043;

    // 0x14196af1f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v3056;

    // 0x14196af2e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3069;

    // 0x14196af3d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3082;

    // 0x14196af54: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t281;
    *(uint8_t*)0x7fff001fed9e = t282;
    *(uint8_t*)0x7fff001fed9d = t283;
    *(uint8_t*)0x7fff001fed9c = t284;
    *(uint8_t*)0x7fff001fed9b = t285;
    *(uint8_t*)0x7fff001fed9a = t286;
    *(uint8_t*)0x7fff001fed99 = t287;
    *(uint64_t*)0x7fff001fed98 = v3097;

    // 0x14196af6b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t288;
    *(uint8_t*)0x7fff001fecd6 = t289;
    *(uint8_t*)0x7fff001fecd5 = t290;
    *(uint8_t*)0x7fff001fecd4 = t291;
    *(uint8_t*)0x7fff001fecd3 = t292;
    *(uint8_t*)0x7fff001fecd2 = t293;
    *(uint8_t*)0x7fff001fecd1 = t294;
    *(uint64_t*)0x7fff001fecd0 = v3112;

    // 0x14196af7a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t295;
    *(uint8_t*)0x7fff001fedfe = t296;
    *(uint8_t*)0x7fff001fedfd = t297;
    *(uint8_t*)0x7fff001fedfc = t298;
    *(uint8_t*)0x7fff001fedfb = t299;
    *(uint8_t*)0x7fff001fedfa = t300;
    *(uint8_t*)0x7fff001fedf9 = t301;
    *(uint64_t*)0x7fff001fedf8 = v3125;

    // 0x14196af86: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t302;
    *(uint8_t*)0x7fff001fecc6 = t303;
    *(uint8_t*)0x7fff001fecc5 = t304;
    *(uint8_t*)0x7fff001fecc4 = t305;
    *(uint8_t*)0x7fff001fecc3 = t306;
    *(uint8_t*)0x7fff001fecc2 = t307;
    *(uint8_t*)0x7fff001fecc1 = t308;
    *(uint64_t*)0x7fff001fecc0 = v3138;

    // 0x14196af95: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t309;
    *(uint8_t*)0x7fff001fed66 = t310;
    *(uint8_t*)0x7fff001fed65 = t311;
    *(uint8_t*)0x7fff001fed64 = t312;
    *(uint8_t*)0x7fff001fed63 = t313;
    *(uint8_t*)0x7fff001fed62 = t314;
    *(uint8_t*)0x7fff001fed61 = t315;
    *(uint64_t*)0x7fff001fed60 = v3151;

    // 0x14196afa6: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x7f;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x1f;
    *(uint8_t*)0x7fff001ff039 = 0xf0;
    *(uint64_t*)0x7fff001ff038 = v2978;

    // 0x14196afd4: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3218;

    // 0x14196b002: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3278;

    // 0x14196b020: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3308;

    // 0x14196b034: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3329;

    // 0x14196b05f: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x14196b066: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14196b06d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3411;

    // 0x14196b07b: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x7;
    *(uint8_t*)0x7fff001fee0e = 0x1;
    *(uint8_t*)0x7fff001fee0d = 0x4b;
    *(uint8_t*)0x7fff001fee0c = 0xfe;
    *(uint8_t*)0x7fff001fee0b = 0x7c;
    *(uint8_t*)0x7fff001fee0a = 0xbb;
    *(uint8_t*)0x7fff001fee09 = 0x15;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x14196b0c3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3527;

    // 0x14196b0cf: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t316;
    *(uint8_t*)0x7fff001fed6e = t317;
    *(uint8_t*)0x7fff001fed6d = t318;
    *(uint8_t*)0x7fff001fed6c = t319;
    *(uint8_t*)0x7fff001fed6b = t320;
    *(uint8_t*)0x7fff001fed6a = t321;
    *(uint8_t*)0x7fff001fed69 = t322;
    *(uint64_t*)0x7fff001fed68 = v3110;

    // 0x14196b0e8: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3095;

    // 0x14196b105: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14196b18c: add qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t309;
    *(uint8_t*)0x7fff001fed66 = t310;
    *(uint8_t*)0x7fff001fed65 = t311;
    *(uint8_t*)0x7fff001fed64 = t312;
    *(uint8_t*)0x7fff001fed63 = t313;
    *(uint8_t*)0x7fff001fed62 = t314;
    *(uint8_t*)0x7fff001fed61 = t315;
    *(uint64_t*)0x7fff001fed60 = v3151;

    // 0x14196b1a4: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0xd6;
    *(uint8_t*)0x7fff001fed06 = 0xd5;
    *(uint8_t*)0x7fff001fed05 = 0x6f;
    *(uint8_t*)0x7fff001fed04 = 0x95;
    *(uint8_t*)0x7fff001fed03 = 0xdb;
    *(uint8_t*)0x7fff001fed02 = 0x8a;
    *(uint8_t*)0x7fff001fed01 = 0x5e;
    *(uint64_t*)0x7fff001fed00 = v3831;

    // 0x14196b1bf: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3859;

    // 0x14196b1d0: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14196b1f4: cmp rbx, r14
    *(bytes<0>*)<sym> = v3648;

    // 0x14196b1fb: cmp rdx, r14
    *(bytes<0>*)<sym> = v3707;

    // 0x14196b21c: cmp r8, r9
    *(bytes<0>*)<sym> = v3911;

    // 0x14196b21f: adc r12d, edi
    *(bytes<0>*)<sym> = t323;

    // 0x14196b228: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196b23c: mov qword ptr [rax + rdx], r15
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3867;

    // 0x14196b247: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t324;
    *(uint8_t*)0x7fff001fedee = t325;
    *(uint8_t*)0x7fff001feded = t326;
    *(uint8_t*)0x7fff001fedec = t327;
    *(uint8_t*)0x7fff001fedeb = t328;
    *(uint8_t*)0x7fff001fedea = t329;
    *(uint8_t*)0x7fff001fede9 = t330;
    *(uint64_t*)0x7fff001fede8 = v4085;

    // 0x14196b25d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4109;

    // 0x14196b27d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4154;

    // 0x14196b28c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4176;

    // 0x14196b29c: lea r14d, [rcx + rsi]
    *(bytes<0>*)<sym> = t331;

    // 0x14196b2d0: mov r8d, r13d
    *(bytes<0>*)<sym> = t332;

    // 0x14196b2d3: and r8d, esi
    *(bytes<0>*)<sym> = t333;

    // 0x14196b2d9: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4288;

    // 0x14196b2dd: and ebx, esi
    *(bytes<0>*)<sym> = t334;

    // 0x14196b2df: and r14d, esi
    *(bytes<0>*)<sym> = t334;

    // 0x14196b2f0: lea r15d, [rdx + rax]
    *(bytes<0>*)<sym> = t335;

    // 0x14196b2f4: and eax, esi
    *(bytes<0>*)<sym> = t336;

    // 0x14196b2f9: cmp r8d, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x14196b303: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196b30a: add r15d, r12d
    *(bytes<0>*)<sym> = t338;

    // 0x14196b310: and ebx, esi
    *(bytes<0>*)<sym> = t339;

    // 0x14196b318: and esi, r15d
    *(bytes<0>*)<sym> = t340;

    // 0x14196b32b: cmp eax, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x14196b330: add edx, r12d
    *(bytes<0>*)<sym> = t342;

    // 0x14196b335: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t343;

    // 0x14196b33e: and eax, r12d
    *(bytes<0>*)<sym> = t344;

    // 0x14196b341: or eax, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x14196b385: cmp qword ptr [rbp - 0x78], rcx
    *(bytes<0>*)<sym> = v4176;

    // 0x14196b38d: cmp rdi, rcx
    *(bytes<0>*)<sym> = v4243;

    // 0x14196b3a4: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196b3b1: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196b3c3: add r10d, r15d
    *(bytes<0>*)<sym> = t346;

    // 0x14196b3c6: add r10d, eax
    *(bytes<0>*)<sym> = t347;

    // 0x14196b3e7: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t348;
    *(uint8_t*)0x7fff001fedb6 = t349;
    *(uint8_t*)0x7fff001fedb5 = t350;
    *(uint8_t*)0x7fff001fedb4 = t351;
    *(uint8_t*)0x7fff001fedb3 = t352;
    *(uint8_t*)0x7fff001fedb2 = t353;
    *(uint8_t*)0x7fff001fedb1 = t354;
    *(uint64_t*)0x7fff001fedb0 = v4763;

    // 0x14196b497: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196b49f: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x14196b4b2: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4817;

    // 0x14196b4e6: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v5039;

    // 0x14196b500: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196b508: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x14196b548: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196b553: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5179;

    // 0x14196b559: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5192;

    // 0x14196b5fa: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t355;
    *(uint8_t*)0x7fff001fedbe = t356;
    *(uint8_t*)0x7fff001fedbd = t357;
    *(uint8_t*)0x7fff001fedbc = t358;
    *(uint8_t*)0x7fff001fedbb = t359;
    *(uint8_t*)0x7fff001fedba = t360;
    *(uint8_t*)0x7fff001fedb9 = t361;
    *(uint64_t*)0x7fff001fedb8 = v5383;

    // 0x14196b620: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5434;

    // 0x14196b668: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5521;

    // 0x14196b6ae: mov dword ptr [rcx + rsi], r10d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x14196b6ca: cmp r11, rax
    *(bytes<0>*)<sym> = t362;

    // 0x14196b6d1: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5645;

    // 0x14196b715: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001ff00f = t363;
    *(uint8_t*)0x7fff001ff00e = t364;
    *(uint8_t*)0x7fff001ff00d = t365;
    *(uint8_t*)0x7fff001ff00c = t366;
    *(uint8_t*)0x7fff001ff00b = t367;
    *(uint8_t*)0x7fff001ff00a = t368;
    *(uint8_t*)0x7fff001ff009 = t369;
    *(uint64_t*)0x7fff001ff008 = v4931;

    // 0x14196b719: and r10d, edx
    *(bytes<0>*)<sym> = t370;

    // 0x14196b71c: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t371;
    *(uint8_t*)0x7fff001fee1e = t372;
    *(uint8_t*)0x7fff001fee1d = t373;
    *(uint8_t*)0x7fff001fee1c = t374;
    *(uint8_t*)0x7fff001fee1b = t375;
    *(uint8_t*)0x7fff001fee1a = t376;
    *(uint8_t*)0x7fff001fee19 = t377;
    *(uint64_t*)0x7fff001fee18 = v5720;

    // 0x14196b800: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5984;

    // 0x14196b824: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6016;

    // 0x14196b8de: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6253;

    // 0x14196b8f5: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd45d4acf1ebc37d9;

    // 0x14196b8fd: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14196b93e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd0a50f3f42123513;

    // 0x14196b947: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6380;

    // 0x14196b992: cmp r11, rax
    *(bytes<0>*)<sym> = 0x39de1638242931b6;

    // 0x14196b99b: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14196b9d0: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x3d;
    *(uint8_t*)0x7fff001fed3e = 0x40;
    *(uint8_t*)0x7fff001fed3d = 0xd8;
    *(uint8_t*)0x7fff001fed3c = 0xf8;
    *(uint8_t*)0x7fff001fed3b = 0xb5;
    *(uint8_t*)0x7fff001fed3a = 0x98;
    *(uint8_t*)0x7fff001fed39 = 0x21;
    *(uint64_t*)0x7fff001fed38 = v6548;

    // 0x14196ba31: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6662;

    // 0x14196ba7c: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t378;
    *(uint8_t*)0x7fff001fede6 = t379;
    *(uint8_t*)0x7fff001fede5 = t380;
    *(uint8_t*)0x7fff001fede4 = t381;
    *(uint8_t*)0x7fff001fede3 = t382;
    *(uint8_t*)0x7fff001fede2 = t383;
    *(uint8_t*)0x7fff001fede1 = t384;
    *(uint64_t*)0x7fff001fede0 = v6785;

    // 0x14196baf0: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t378;
    *(uint8_t*)0x7fff001fee46 = t379;
    *(uint8_t*)0x7fff001fee45 = t380;
    *(uint8_t*)0x7fff001fee44 = t381;
    *(uint8_t*)0x7fff001fee43 = t382;
    *(uint8_t*)0x7fff001fee42 = t383;
    *(uint8_t*)0x7fff001fee41 = t384;
    *(uint64_t*)0x7fff001fee40 = v6785;

    // 0x14196baf4: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v6930;

    // 0x14196bb65: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t392;
    *(uint8_t*)0x7fff001fee76 = t393;
    *(uint8_t*)0x7fff001fee75 = t394;
    *(uint8_t*)0x7fff001fee74 = t395;
    *(uint8_t*)0x7fff001fee73 = t396;
    *(uint8_t*)0x7fff001fee72 = t397;
    *(uint8_t*)0x7fff001fee71 = t398;
    *(uint64_t*)0x7fff001fee70 = v7077;

    // 0x14196bbb8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v7164;

    // 0x14196bbec: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7259;

    // 0x14196bbf7: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t406;
    *(uint8_t*)0x7fff001fee8e = t407;
    *(uint8_t*)0x7fff001fee8d = t408;
    *(uint8_t*)0x7fff001fee8c = t409;
    *(uint8_t*)0x7fff001fee8b = t410;
    *(uint8_t*)0x7fff001fee8a = t411;
    *(uint8_t*)0x7fff001fee89 = t412;
    *(uint64_t*)0x7fff001fee88 = v7281;

    // 0x14196bc43: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
    *(uint64_t*)0x7fff001fee90 = v7359;

    // 0x14196bcfd: mov qword ptr [r12 + 0xd8], rdi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7541;

    // 0x14196bd05: mov qword ptr [r12 + 0xe0], r8
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7551;

    // 0x14196bd30: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t420;
    *(uint8_t*)0x7fff001fef2e = t421;
    *(uint8_t*)0x7fff001fef2d = t422;
    *(uint8_t*)0x7fff001fef2c = t423;
    *(uint8_t*)0x7fff001fef2b = t424;
    *(uint8_t*)0x7fff001fef2a = t425;
    *(uint8_t*)0x7fff001fef29 = t426;
    *(uint64_t*)0x7fff001fef28 = v7612;

    // 0x14196bd9d: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t427;
    *(uint8_t*)0x7fff001fef36 = t428;
    *(uint8_t*)0x7fff001fef35 = t429;
    *(uint8_t*)0x7fff001fef34 = t430;
    *(uint8_t*)0x7fff001fef33 = t431;
    *(uint8_t*)0x7fff001fef32 = t432;
    *(uint8_t*)0x7fff001fef31 = t433;
    *(uint64_t*)0x7fff001fef30 = v7743;

    // 0x14196bdcb: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t434;
    *(uint8_t*)0x7fff001fef3e = t435;
    *(uint8_t*)0x7fff001fef3d = t436;
    *(uint8_t*)0x7fff001fef3c = t437;
    *(uint8_t*)0x7fff001fef3b = t438;
    *(uint8_t*)0x7fff001fef3a = t439;
    *(uint8_t*)0x7fff001fef39 = t440;
    *(uint64_t*)0x7fff001fef38 = v7786;

    // 0x14196bdef: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t441;
    *(uint8_t*)0x7fff001fef46 = t442;
    *(uint8_t*)0x7fff001fef45 = t443;
    *(uint8_t*)0x7fff001fef44 = t444;
    *(uint8_t*)0x7fff001fef43 = t445;
    *(uint8_t*)0x7fff001fef42 = t446;
    *(uint8_t*)0x7fff001fef41 = t447;
    *(uint64_t*)0x7fff001fef40 = v7817;

    // 0x14196be5c: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t448;
    *(uint8_t*)0x7fff001fef66 = t449;
    *(uint8_t*)0x7fff001fef65 = t450;
    *(uint8_t*)0x7fff001fef64 = t451;
    *(uint8_t*)0x7fff001fef63 = t452;
    *(uint8_t*)0x7fff001fef62 = t453;
    *(uint8_t*)0x7fff001fef61 = t454;
    *(uint64_t*)0x7fff001fef60 = v7915;

    // 0x14196bed8: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
    *(uint64_t*)0x7fff001fefb0 = v8066;

    // 0x14196bf41: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t462;
    *(uint8_t*)0x7fff001fefde = t463;
    *(uint8_t*)0x7fff001fefdd = t464;
    *(uint8_t*)0x7fff001fefdc = t465;
    *(uint8_t*)0x7fff001fefdb = t466;
    *(uint8_t*)0x7fff001fefda = t467;
    *(uint8_t*)0x7fff001fefd9 = t468;
    *(uint64_t*)0x7fff001fefd8 = v8183;

    // 0x14196bf5d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3f;
    *(uint8_t*)0x7fff001fefe6 = 0xb2;
    *(uint8_t*)0x7fff001fefe5 = 0xa3;
    *(uint8_t*)0x7fff001fefe4 = 0x8c;
    *(uint8_t*)0x7fff001fefe3 = 0x92;
    *(uint8_t*)0x7fff001fefe2 = 0x9c;
    *(uint8_t*)0x7fff001fefe1 = 0x3b;
    *(uint64_t*)0x7fff001fefe0 = v8212;

    // 0x1403f29bc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403f29c1;

    // 0x1403f29c9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1403f29cd;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;
```
