# Devirtualized pseudocode — chain driver_1403cf515

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cf515` |
| seed | `0xf543c553a0165c2c` |
| insns_emulated | `4000` |
| expected_insns | `2160` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74ed77ed19d42ff` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2010 |
| raw mem_writes | 5154 |
| stmts after lifting | 3688 |
| constant-only writes before fold | 2324 |
| constant-only writes after fold  | 2324 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 1558 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.72 |

## Final register state (meta.final_regs)

```
   rax = 0x74ed77ed19d351b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x74ed77ed19d4301
```

## CSE common sub-expressions

```
    t1 = (v7413 ^ v7409)
    t2 = (v7415 * v7409)
    t3 = (v7426 >> 0x3c)
    t4 = (v7435 >> 0x20)
    t5 = (v7437 >> (zext<64>(extract<7:0>(v7428)) & 0x3f))
    t6 = (v7444 ^ v7422)
    t7 = (v7460 ^ v7458)
    t8 = (v7464 * v7458)
    t9 = (v7475 >> 0x3c)
   t10 = (v7484 >> 0x20)
   t11 = (v7486 >> (zext<64>(extract<7:0>(v7477)) & 0x3f))
   t12 = (v7451 * v7409)
   t13 = (v7493 ^ v7471)
   t14 = (v7504 * v7458)
   t15 = (v7519 ^ v7517)
   t16 = (v7521 * v7517)
   t17 = (v7532 >> 0x3c)
   t18 = (v7541 >> 0x20)
   t19 = (v7543 >> (zext<64>(extract<7:0>(v7534)) & 0x3f))
   t20 = (v7550 ^ v7528)
   t21 = (v7557 * v7517)
   t22 = (v7564 ^ v7500)
   t23 = (v7575 ^ v7568)
   t24 = (v7586 ^ v7584)
   t25 = (v7588 * v7584)
   t26 = (v7599 >> 0x3c)
   t27 = (v7608 >> 0x20)
   t28 = (v7610 >> (zext<64>(extract<7:0>(v7601)) & 0x3f))
   t29 = (v7617 ^ v7595)
   t30 = (v7624 * v7584)
   t31 = (v7631 ^ v7500)
   t32 = (v7642 ^ v7635)
   t33 = (v7515 ^ v7500)
   t34 = (v7684 + v7666)
   t35 = (v7644 | v7577)
   t36 = concat(0x0, ((v7706 == 1) ? 0x1 : 0x0))
   t37 = (v7712 ^ v7710)
   t38 = (v7714 * v7710)
   t39 = (v7725 >> 0x3c)
   t40 = (v7734 >> 0x20)
   t41 = (v7736 >> (zext<64>(extract<7:0>(v7727)) & 0x3f))
   t42 = (v7743 ^ v7721)
   t43 = (v7750 * v7710)
   t44 = (v7757 ^ v7500)
   t45 = concat(0x0, ((v7783 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v7829)
   t47 = (v7686 * v7830)
   t48 = (v8041 - v8017)
   t49 = (v8256 - v8248)
   t50 = (v8266 + v8258)
   t51 = (v8437 - v8413)
   t52 = (v8447 + v8439)
   t53 = (v9288 - v8248)
   t54 = (v9290 + v9270)
   t55 = (v9322 + v9314)
   t56 = (v10286 - v10293)
   t57 = (v10295 + v10282)
   t58 = (v10331 + v10323)
   t59 = (v10350 + v2989)
   t60 = -(v10293)
   t61 = (v10412 + v10430)
   t62 = (v10465 * v10467)
   t63 = (v10469 - v10473)
   t64 = (v10485 * v10475)
   t65 = (v10503 + v10473)
   t66 = (v10467 - v10507)
   t67 = -(v10507)
   t68 = (v10475 - v10600)
   t69 = (v10696 - v10698)
   t70 = concat(extract<63:8>(v10633), 0x1)
   t71 = concat(extract<63:8>(v10503), 0x1)
   t72 = concat(extract<63:8>(v10655), 0x1)
   t73 = (v10807 + v10698)
   t74 = concat(extract<63:8>(v10698), 0x0)
   t75 = concat(extract<63:8>(v10698), 0x1)
   t76 = zext<?>(v10885)
   t77 = zext<?>(v10997)
   t78 = zext<?>(v11005)
   t79 = zext<?>(v11064)
   t80 = (v11083 * v11072)
   t81 = (v11087 + v11081)
   t82 = zext<?>(v11114)
   t83 = zext<?>(v11122)
   t84 = zext<?>(v11137)
   t85 = zext<?>(v11140)
   t86 = zext<?>(v11148)
   t87 = (v11163 >> 0x1f)
   t88 = zext<?>(v11174)
   t89 = zext<?>(v11177)
   t90 = zext<?>(v11194)
   t91 = zext<?>(v11197)
   t92 = concat(0x0, (((~(v11231) & ~(v11235)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v11257)
   t94 = (v11258 << 0x1f)
   t95 = zext<?>(v11284)
   t96 = zext<?>(v11292)
   t97 = (v11300 >> 0x3e)
   t98 = concat(0x0, extract<7:0>(v11302))
   t99 = concat(extract<63:8>(v11178), 0x0)
  t100 = concat(0x0, (((~(v11368) & ~(v11372)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v11382)
  t102 = zext<?>(v11391)
  t103 = concat(extract<63:8>(v11392), ((v11405 == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, ((((~(v11231) & ~(v11235)) == 1) ? 0x1 : 0x0) & ((v11405 == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, (((((~(v11231) & ~(v11235)) == 1) ? 0x1 : 0x0) & ((v11405 == 1) ? 0x1 : 0x0)) | (((~(v11368) & ~(v11372)) == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, ((((((~(v11231) & ~(v11235)) == 1) ? 0x1 : 0x0) & ((v11405 == 1) ? 0x1 : 0x0)) | (((~(v11368) & ~(v11372)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11302)))
  t107 = concat(0x0, (extract<7:0>(v11302) - ((((((~(v11231) & ~(v11235)) == 1) ? 0x1 : 0x0) & ((v11405 == 1) ? 0x1 : 0x0)) | (((~(v11368) & ~(v11372)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11302))))
  t108 = zext<?>(v11456)
  t109 = (v11457 << 0x3e)
  t110 = (v11275 & v11466)
  t111 = (v11468 | v11459)
  t112 = (v11745 - v11482)
  t113 = (v11766 + v11482)
  t114 = (v11791 * v11804)
  t115 = (v11802 + v11812)
  t116 = -(v11816)
  t117 = (v12407 + v12415)
  t118 = (v11804 - v12427)
  t119 = zext<?>(v12488)
  t120 = zext<?>(v12493)
  t121 = (v12501 >> 0x1f)
  t122 = concat(0x0, (((~(v12519) & ~(v12523)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v12527)
  t124 = (v12536 << 0x1f)
  t125 = (v12494 | v12538)
  t126 = (v12552 >> 0x3e)
  t127 = concat(extract<63:8>(v12528), ((v12566 == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, ((((~(v12519) & ~(v12523)) == 1) ? 0x1 : 0x0) & ((v12566 == 1) ? 0x1 : 0x0)))
  t129 = concat(0x0, (((((~(v12519) & ~(v12523)) == 1) ? 0x1 : 0x0) & ((v12566 == 1) ? 0x1 : 0x0)) + extract<7:0>(v12554)))
  t130 = zext<?>(v12586)
  t131 = (v12587 << 0x3e)
  t132 = (v12545 & v12596)
  t133 = (v12598 | v12589)
  t134 = (v12612 * v12605)
  t135 = (v12618 * v12605)
  t136 = (v12620 + v12486)
  t137 = (v12632 + v12614)
  t138 = (v12653 * v12655)
  t139 = (v12661 * v12657)
  t140 = (v12667 * v12657)
  t141 = (v12663 + v12655)
  t142 = (v12681 - v12655)
  t143 = (v12693 + v12683)
  t144 = (0x970d7 + (v13001 + v13003))
  t145 = (v13241 - v13243)
  t146 = (v13255 + v13243)
  t147 = (v13315 - v13317)
  t148 = (v13339 - v13331)
  t149 = (v13349 + v13341)
  t150 = -(v13373)
  t151 = (v13383 - v13385)
  t152 = (v13395 + v13387)
  t153 = (v13411 + v13313)
  t154 = (v13365 + v13385)
  t155 = (v13443 + v13435)
  t156 = (v13553 * v13561)
  t157 = (v13001 + v13563)
  t158 = (v13587 + v13579)
  t159 = (v13609 + v13601)
  t160 = (v13561 * v13623)
  t161 = (v13629 + v13623)
  t162 = (v13625 + v3058)
  t163 = (v13689 + v13681)
  t164 = (v13691 + v13005)
  t165 = extract<63:56>(v2048)
  t166 = extract<55:48>(v2048)
  t167 = extract<47:40>(v2048)
  t168 = extract<39:32>(v2048)
  t169 = extract<31:24>(v2048)
  t170 = extract<23:16>(v2048)
  t171 = extract<15:8>(v2048)
  t172 = extract<63:56>(v2050)
  t173 = extract<55:48>(v2050)
  t174 = extract<47:40>(v2050)
  t175 = extract<39:32>(v2050)
  t176 = extract<31:24>(v2050)
  t177 = extract<23:16>(v2050)
  t178 = extract<15:8>(v2050)
  t179 = extract<63:56>(v2054)
  t180 = extract<55:48>(v2054)
  t181 = extract<47:40>(v2054)
  t182 = extract<39:32>(v2054)
  t183 = extract<31:24>(v2054)
  t184 = extract<23:16>(v2054)
  t185 = extract<15:8>(v2054)
  t186 = extract<63:56>(v2058)
  t187 = extract<55:48>(v2058)
  t188 = extract<47:40>(v2058)
  t189 = extract<39:32>(v2058)
  t190 = extract<31:24>(v2058)
  t191 = extract<23:16>(v2058)
  t192 = extract<15:8>(v2058)
  t193 = extract<63:56>(v2056)
  t194 = extract<55:48>(v2056)
  t195 = extract<47:40>(v2056)
  t196 = extract<39:32>(v2056)
  t197 = extract<31:24>(v2056)
  t198 = extract<23:16>(v2056)
  t199 = extract<15:8>(v2056)
  t200 = extract<63:56>(v2051)
  t201 = extract<55:48>(v2051)
  t202 = extract<47:40>(v2051)
  t203 = extract<39:32>(v2051)
  t204 = extract<31:24>(v2051)
  t205 = extract<23:16>(v2051)
  t206 = extract<15:8>(v2051)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2055)
  t215 = extract<55:48>(v2055)
  t216 = extract<47:40>(v2055)
  t217 = extract<39:32>(v2055)
  t218 = extract<31:24>(v2055)
  t219 = extract<23:16>(v2055)
  t220 = extract<15:8>(v2055)
  t221 = extract<63:56>(v2057)
  t222 = extract<55:48>(v2057)
  t223 = extract<47:40>(v2057)
  t224 = extract<39:32>(v2057)
  t225 = extract<31:24>(v2057)
  t226 = extract<23:16>(v2057)
  t227 = extract<15:8>(v2057)
  t228 = extract<63:56>(v2403)
  t229 = extract<55:48>(v2403)
  t230 = extract<47:40>(v2403)
  t231 = extract<39:32>(v2403)
  t232 = extract<31:24>(v2403)
  t233 = extract<23:16>(v2403)
  t234 = extract<15:8>(v2403)
  t235 = extract<63:56>(v2059)
  t236 = extract<55:48>(v2059)
  t237 = extract<47:40>(v2059)
  t238 = extract<39:32>(v2059)
  t239 = extract<31:24>(v2059)
  t240 = extract<23:16>(v2059)
  t241 = extract<15:8>(v2059)
  t242 = extract<63:56>(v2049)
  t243 = extract<55:48>(v2049)
  t244 = extract<47:40>(v2049)
  t245 = extract<39:32>(v2049)
  t246 = extract<31:24>(v2049)
  t247 = extract<23:16>(v2049)
  t248 = extract<15:8>(v2049)
  t249 = extract<63:56>(v3006)
  t250 = extract<55:48>(v3006)
  t251 = extract<47:40>(v3006)
  t252 = extract<39:32>(v3006)
  t253 = extract<31:24>(v3006)
  t254 = extract<23:16>(v3006)
  t255 = extract<15:8>(v3006)
  t256 = extract<63:56>(v3019)
  t257 = extract<55:48>(v3019)
  t258 = extract<47:40>(v3019)
  t259 = extract<39:32>(v3019)
  t260 = extract<31:24>(v3019)
  t261 = extract<23:16>(v3019)
  t262 = extract<15:8>(v3019)
  t263 = extract<63:56>(v3045)
  t264 = extract<55:48>(v3045)
  t265 = extract<47:40>(v3045)
  t266 = extract<39:32>(v3045)
  t267 = extract<31:24>(v3045)
  t268 = extract<23:16>(v3045)
  t269 = extract<15:8>(v3045)
  t270 = extract<63:56>(v3071)
  t271 = extract<55:48>(v3071)
  t272 = extract<47:40>(v3071)
  t273 = extract<39:32>(v3071)
  t274 = extract<31:24>(v3071)
  t275 = extract<23:16>(v3071)
  t276 = extract<15:8>(v3071)
  t277 = extract<63:56>(v3084)
  t278 = extract<55:48>(v3084)
  t279 = extract<47:40>(v3084)
  t280 = extract<39:32>(v3084)
  t281 = extract<31:24>(v3084)
  t282 = extract<23:16>(v3084)
  t283 = extract<15:8>(v3084)
  t284 = extract<63:56>(v3097)
  t285 = extract<55:48>(v3097)
  t286 = extract<47:40>(v3097)
  t287 = extract<39:32>(v3097)
  t288 = extract<31:24>(v3097)
  t289 = extract<23:16>(v3097)
  t290 = extract<15:8>(v3097)
  t291 = extract<63:56>(v3110)
  t292 = extract<55:48>(v3110)
  t293 = extract<47:40>(v3110)
  t294 = extract<39:32>(v3110)
  t295 = extract<31:24>(v3110)
  t296 = extract<23:16>(v3110)
  t297 = extract<15:8>(v3110)
  t298 = extract<63:56>(v3123)
  t299 = extract<55:48>(v3123)
  t300 = extract<47:40>(v3123)
  t301 = extract<39:32>(v3123)
  t302 = extract<31:24>(v3123)
  t303 = extract<23:16>(v3123)
  t304 = extract<15:8>(v3123)
  t305 = extract<63:56>(v7666)
  t306 = extract<55:48>(v7666)
  t307 = extract<47:40>(v7666)
  t308 = extract<39:32>(v7666)
  t309 = extract<31:24>(v7666)
  t310 = extract<23:16>(v7666)
  t311 = extract<15:8>(v7666)
  t312 = (v7761 - v7768)
  t313 = (extract<31:0>(v7787) & extract<31:0>(v7708))
  t314 = extract<63:56>(v7830)
  t315 = extract<55:48>(v7830)
  t316 = extract<47:40>(v7830)
  t317 = extract<39:32>(v7830)
  t318 = extract<31:24>(v7829)
  t319 = extract<23:16>(v7829)
  t320 = extract<15:8>(v7829)
  t321 = extract<63:56>(v8413)
  t322 = extract<55:48>(v8413)
  t323 = extract<47:40>(v8413)
  t324 = extract<39:32>(v8413)
  t325 = extract<31:24>(v8413)
  t326 = extract<23:16>(v8413)
  t327 = extract<15:8>(v8413)
  t328 = extract<63:56>(v8248)
  t329 = extract<55:48>(v8248)
  t330 = extract<47:40>(v8248)
  t331 = extract<39:32>(v8248)
  t332 = extract<31:24>(v8248)
  t333 = extract<23:16>(v8248)
  t334 = extract<15:8>(v8248)
  t335 = extract<63:56>(v10446)
  t336 = extract<55:48>(v10446)
  t337 = extract<47:40>(v10446)
  t338 = extract<39:32>(v10446)
  t339 = extract<31:24>(v10446)
  t340 = extract<23:16>(v10446)
  t341 = extract<15:8>(v10446)
  t342 = extract<63:56>(v10485)
  t343 = extract<55:48>(v10485)
  t344 = extract<47:40>(v10485)
  t345 = extract<39:32>(v10485)
  t346 = extract<63:56>(v10655)
  t347 = extract<55:48>(v10655)
  t348 = extract<47:40>(v10655)
  t349 = extract<39:32>(v10655)
  t350 = extract<31:24>(v10655)
  t351 = extract<23:16>(v10655)
  t352 = extract<15:8>(v10655)
  t353 = extract<63:56>(v10811)
  t354 = extract<55:48>(v10811)
  t355 = extract<47:40>(v10811)
  t356 = extract<39:32>(v10811)
  t357 = extract<31:24>(v10811)
  t358 = extract<23:16>(v10811)
  t359 = extract<15:8>(v10811)
  t360 = extract<31:0>(v10710)
  t361 = (0x1 & v7829)
  t362 = (v10997 & 0x1)
  t363 = (v11005 & 0x1)
  t364 = extract<63:56>(v11091)
  t365 = extract<55:48>(v11091)
  t366 = extract<47:40>(v11091)
  t367 = extract<39:32>(v11091)
  t368 = extract<31:24>(v11091)
  t369 = extract<23:16>(v11091)
  t370 = extract<15:8>(v11091)
  t371 = extract<31:0>(v11112)
  t372 = (v11137 & 0x7fffffff)
  t373 = (v11122 & 0x7fffffff)
  t374 = extract<31:0>(v11167)
  t375 = (v11174 & 0x7fffffff)
  t376 = -(v11148)
  t377 = -(extract<31:0>(v11237))
  t378 = (v11194 & 0x7fffffff)
  t379 = (v11257 & 0x7fffffff)
  t380 = (v11292 - v11284)
  t381 = (v11197 + extract<31:0>(v11237))
  t382 = -(v11382)
  t383 = (v11391 & 0x7fffffff)
  t384 = (extract<7:0>(v11302) - ((((((~(v11231) & ~(v11235)) == 1) ? 0x1 : 0x0) & ((v11405 == 1) ? 0x1 : 0x0)) | (((~(v11368) & ~(v11372)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11302)))
  t385 = zext<?>(v11455)
  t386 = extract<63:56>(v11482)
  t387 = extract<55:48>(v11482)
  t388 = extract<47:40>(v11482)
  t389 = extract<39:32>(v11482)
  t390 = extract<31:24>(v11482)
  t391 = extract<23:16>(v11482)
  t392 = extract<15:8>(v11482)
  t393 = extract<63:56>(v11770)
  t394 = extract<55:48>(v11770)
  t395 = extract<47:40>(v11770)
  t396 = extract<39:32>(v11770)
  t397 = extract<31:24>(v11770)
  t398 = extract<23:16>(v11770)
  t399 = extract<15:8>(v11770)
  t400 = extract<63:56>(v12467)
  t401 = extract<55:48>(v12467)
  t402 = extract<47:40>(v12467)
  t403 = extract<39:32>(v12467)
  t404 = extract<31:24>(v12467)
  t405 = extract<23:16>(v12467)
  t406 = extract<15:8>(v12467)
  t407 = extract<31:0>(v12486)
  t408 = (v12488 & 0x7fffffff)
  t409 = -(v12493)
  t410 = (extract<31:0>(v12503) + extract<31:0>(v12525))
  t411 = (v12527 & 0x7fffffff)
  t412 = (((((~(v12519) & ~(v12523)) == 1) ? 0x1 : 0x0) & ((v12566 == 1) ? 0x1 : 0x0)) + extract<7:0>(v12554))
  t413 = zext<?>(v12585)
  t414 = extract<63:56>(v13005)
  t415 = extract<55:48>(v13005)
  t416 = extract<47:40>(v13005)
  t417 = extract<39:32>(v13005)
  t418 = extract<31:24>(v13005)
  t419 = extract<23:16>(v13005)
  t420 = extract<15:8>(v13005)
  t421 = extract<63:56>(v13020)
  t422 = extract<55:48>(v13020)
  t423 = extract<47:40>(v13020)
  t424 = extract<39:32>(v13020)
  t425 = extract<31:24>(v13020)
  t426 = extract<23:16>(v13020)
  t427 = extract<15:8>(v13020)
  t428 = extract<63:56>(v13033)
  t429 = extract<55:48>(v13033)
  t430 = extract<47:40>(v13033)
  t431 = extract<39:32>(v13033)
  t432 = extract<31:24>(v13033)
  t433 = extract<23:16>(v13033)
  t434 = extract<15:8>(v13033)
  t435 = extract<63:56>(v13059)
  t436 = extract<55:48>(v13059)
  t437 = extract<47:40>(v13059)
  t438 = extract<39:32>(v13059)
  t439 = extract<31:24>(v13059)
  t440 = extract<23:16>(v13059)
  t441 = extract<15:8>(v13059)
  t442 = extract<63:56>(v13072)
  t443 = extract<55:48>(v13072)
  t444 = extract<47:40>(v13072)
  t445 = extract<39:32>(v13072)
  t446 = extract<31:24>(v13072)
  t447 = extract<23:16>(v13072)
  t448 = extract<15:8>(v13072)
  t449 = extract<63:56>(v13085)
  t450 = extract<55:48>(v13085)
  t451 = extract<47:40>(v13085)
  t452 = extract<39:32>(v13085)
  t453 = extract<31:24>(v13085)
  t454 = extract<23:16>(v13085)
  t455 = extract<15:8>(v13085)
  t456 = extract<63:56>(v12636)
  t457 = extract<55:48>(v12636)
  t458 = extract<47:40>(v12636)
  t459 = extract<39:32>(v12636)
  t460 = extract<31:24>(v12636)
  t461 = extract<23:16>(v12636)
  t462 = extract<15:8>(v12636)
  t463 = extract<63:56>(v13222)
  t464 = extract<55:48>(v13222)
  t465 = extract<47:40>(v13222)
  t466 = extract<39:32>(v13222)
  t467 = extract<31:24>(v13222)
  t468 = extract<23:16>(v13222)
  t469 = extract<15:8>(v13222)
  t470 = extract<63:56>(v13259)
  t471 = extract<55:48>(v13259)
  t472 = extract<47:40>(v13259)
  t473 = extract<39:32>(v13259)
  t474 = extract<31:24>(v13259)
  t475 = extract<23:16>(v13259)
  t476 = extract<15:8>(v13259)
  t477 = extract<63:56>(v13294)
  t478 = extract<55:48>(v13294)
  t479 = extract<47:40>(v13294)
  t480 = extract<39:32>(v13294)
  t481 = extract<31:24>(v13294)
  t482 = extract<23:16>(v13294)
  t483 = extract<15:8>(v13294)
  t484 = extract<63:56>(v13457)
  t485 = extract<55:48>(v13457)
  t486 = extract<47:40>(v13457)
  t487 = extract<39:32>(v13457)
  t488 = extract<31:24>(v13457)
  t489 = extract<23:16>(v13457)
  t490 = extract<15:8>(v13457)
  t491 = extract<7:0>(v13767)
  t492 = (0x2 * extract<7:0>(v13767))
  t493 = (0x3 * extract<7:0>(v13767))
  t494 = (0x4 * extract<7:0>(v13767))
  t495 = (0x5 * extract<7:0>(v13767))
  t496 = (0x6 * extract<7:0>(v13767))
  t497 = (0x7 * extract<7:0>(v13767))
  t498 = (0x8 * extract<7:0>(v13767))
  t499 = (0x9 * extract<7:0>(v13767))
  t500 = (0xa * extract<7:0>(v13767))
  t501 = (0xb * extract<7:0>(v13767))
  t502 = (0xc * extract<7:0>(v13767))
  t503 = (0xd * extract<7:0>(v13767))
  t504 = (0xe * extract<7:0>(v13767))
  t505 = (0xf * extract<7:0>(v13767))
  t506 = (0x10 * extract<7:0>(v13767))
  t507 = (0x11 * extract<7:0>(v13767))
  t508 = (0x12 * extract<7:0>(v13767))
  t509 = (0x13 * extract<7:0>(v13767))
  t510 = (0x14 * extract<7:0>(v13767))
  t511 = (0x15 * extract<7:0>(v13767))
  t512 = (0x16 * extract<7:0>(v13767))
  t513 = (0x17 * extract<7:0>(v13767))
  t514 = (0x18 * extract<7:0>(v13767))
  t515 = (0x19 * extract<7:0>(v13767))
  t516 = (0x1a * extract<7:0>(v13767))
  t517 = (0x1b * extract<7:0>(v13767))
  t518 = (0x1c * extract<7:0>(v13767))
  t519 = (0x1d * extract<7:0>(v13767))
  t520 = (0x1e * extract<7:0>(v13767))
  t521 = (0x1f * extract<7:0>(v13767))
  t522 = (0x20 * extract<7:0>(v13767))
  t523 = (0x21 * extract<7:0>(v13767))
  t524 = (0x22 * extract<7:0>(v13767))
  t525 = (0x23 * extract<7:0>(v13767))
  t526 = (0x24 * extract<7:0>(v13767))
  t527 = (0x25 * extract<7:0>(v13767))
  t528 = (0x26 * extract<7:0>(v13767))
  t529 = (0x27 * extract<7:0>(v13767))
  t530 = (0x28 * extract<7:0>(v13767))
  t531 = (0x29 * extract<7:0>(v13767))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421be759: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140be13b7: mov rbp, rsp
    rbp = v2770;

    // 0x140be13c1: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140be13d0: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140be13df: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140be140a: mov r8, rdx
    r8 = v2851;

    // 0x140be1428: mov rcx, rdx
    rcx = v2877;

    // 0x140be142b: mov rbx, rdx
    rbx = v2877;

    // 0x140be1466: add rcx, rdx
    rcx = v2938;

    // 0x140be1470: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140be147f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140be148b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140be14a3: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140be14b2: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140be14c1: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140be14d0: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140be14df: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140be14ee: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140be14fd: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140be1521: mov rsi, rbx
    rsi = v2887;

    // 0x140be1524: mov r13, rbx
    r13 = v2887;

    // 0x140be1538: mov r9, rcx
    r9 = v3136;

    // 0x140be153b: mov r11, rcx
    r11 = v3136;

    // 0x140be153e: xor r9, r8
    r9 = v3181;

    // 0x140be1545: mov rcx, r9
    rcx = v3194;

    // 0x140be154c: mov rdi, r9
    rdi = v3194;

    // 0x140be1574: mov r8, r11
    r8 = v3185;

    // 0x140be1577: xor r8, rsi
    r8 = v3244;

    // 0x140be157e: mov rcx, r8
    rcx = v3255;

    // 0x140be1585: mov r9, r8
    r9 = v3255;

    // 0x140be1599: mov rbx, r9
    rbx = v3291;

    // 0x140be15bc: mov r8, r11
    r8 = v3185;

    // 0x140be15bf: xor r8, rdi
    r8 = v3333;

    // 0x140be15c6: mov rcx, r8
    rcx = v3344;

    // 0x140be15cd: mov r9, r8
    r9 = v3344;

    // 0x140be15f5: mov r15, rcx
    r15 = v3404;

    // 0x140be1609: mov r8, r11
    r8 = v3185;

    // 0x140be160c: mov r14, r11
    r14 = v3185;

    // 0x140be1613: xor r8, rdi
    r8 = v3424;

    // 0x140be161a: mov rcx, r8
    rcx = v3448;

    // 0x140be1621: mov r9, r8
    r9 = v3448;

    // 0x140be164c: or rsi, r15
    rsi = v3411;

    // 0x140be1652: mov r12, qword ptr [rbp - 0x38]
    r12 = v2909;

    // 0x140be166d: mov r11, qword ptr [rbp - 0x50]
    r11 = v2948;

    // 0x140be1682: add rsi, rdx
    rsi = v3538;

    // 0x140be1692: mov rax, r13
    rax = v3160;

    // 0x140be16a5: mov r15, qword ptr [rbp - 0x40]
    r15 = v2851;

    // 0x140be16b8: mov rax, r14
    rax = v3428;

    // 0x140be16bf: or rax, rcx
    rax = v3630;

    // 0x140be16cc: mov r9, rax
    r9 = v3652;

    // 0x140be16cf: xor r9, rdi
    r9 = v3659;

    // 0x140be16d6: mov rcx, r9
    rcx = v3670;

    // 0x140be16dd: mov rsi, r9
    rsi = v3670;

    // 0x140be16f1: mov rbx, rax
    rbx = v3652;

    // 0x140be16f4: xor rbx, r10
    rbx = v3699;

    // 0x140be16fb: mov rcx, rbx
    rcx = v3710;

    // 0x140be1702: mov r14, rbx
    r14 = v3710;

    // 0x140be1738: mov r9, rax
    r9 = v3652;

    // 0x140be173b: xor r9, rdi
    r9 = v3780;

    // 0x140be1742: mov rcx, r9
    rcx = v3791;

    // 0x140be1749: mov r10, r9
    r10 = v3791;

    // 0x140be177b: xor rax, r9
    rax = v3857;

    // 0x140be1782: mov rcx, rax
    rcx = v3866;

    // 0x140be1789: mov r10, rax
    r10 = v3866;

    // 0x140be17b8: imul rcx, r8
    rcx = v3614;

    // 0x140be17d9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2818;

    // 0x140be17e0: mov r12, qword ptr [rbp - 0x28]
    r12 = v2887;

    // 0x140be17e4: mov rcx, r12
    rcx = v3984;

    // 0x140be180d: mov r10, rcx
    r10 = v4012;

    // 0x140be1810: mov r11, rcx
    r11 = v4012;

    // 0x140be1813: xor r10, r9
    r10 = v4014;

    // 0x140be181a: mov rcx, r10
    rcx = v4027;

    // 0x140be1821: mov rdi, r10
    rdi = v4027;

    // 0x140be1835: mov r15, r11
    r15 = v4018;

    // 0x140be1838: xor r15, r14
    r15 = v4056;

    // 0x140be183f: mov rcx, r15
    rcx = v4067;

    // 0x140be1846: mov rsi, r15
    rsi = v4067;

    // 0x140be1880: mov r10, r11
    r10 = v4018;

    // 0x140be1883: xor r10, r9
    r10 = v4137;

    // 0x140be188a: mov rcx, r10
    rcx = v4159;

    // 0x140be1891: mov r14, r10
    r14 = v4159;

    // 0x140be18c0: mov r14, r11
    r14 = v4018;

    // 0x140be18c3: xor r14, r10
    r14 = v4218;

    // 0x140be18ca: mov rcx, r14
    rcx = v4229;

    // 0x140be18d1: mov r15, r14
    r15 = v4229;

    // 0x140be1906: imul rax, r8
    rax = v3998;

    // 0x140be190a: mov r13, qword ptr [rbp - 0x38]
    r13 = v2909;

    // 0x140be193e: mov r15, qword ptr [rbp - 0x40]
    r15 = v2851;

    // 0x140be195f: mov rax, qword ptr [rbp - 0x20]
    rax = v3630;

    // 0x140be1963: add rax, rcx
    rax = v4405;

    // 0x140be1970: mov rdi, rax
    rdi = v4425;

    // 0x140be1973: xor rdi, rdx
    rdi = v4433;

    // 0x140be197a: mov rcx, rdi
    rcx = v4444;

    // 0x140be1981: mov rsi, rdi
    rsi = v4444;

    // 0x140be1995: mov r9, rax
    r9 = v4425;

    // 0x140be1998: xor r9, r8
    r9 = v4473;

    // 0x140be199f: mov rcx, r9
    rcx = v4484;

    // 0x140be19a6: mov rbx, r9
    rbx = v4484;

    // 0x140be19db: mov r8, rax
    r8 = v4425;

    // 0x140be19de: xor r8, rdi
    r8 = v4554;

    // 0x140be19e5: mov rcx, r8
    rcx = v4565;

    // 0x140be19ec: mov r9, r8
    r9 = v4565;

    // 0x140be1a1d: xor rax, rdi
    rax = v4631;

    // 0x140be1a24: mov rcx, rax
    rcx = v4640;

    // 0x140be1a2b: mov r8, rax
    r8 = v4640;

    // 0x140be1a4f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4018;

    // 0x140be1a5e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3185;

    // 0x140be1a62: add rsi, rcx
    rsi = v4719;

    // 0x140be1a6f: mov r9, rsi
    r9 = v4721;

    // 0x140be1a72: xor r9, r8
    r9 = v4729;

    // 0x140be1a79: mov rcx, r9
    rcx = v4740;

    // 0x140be1a80: mov rdi, r9
    rdi = v4740;

    // 0x140be1a9b: mov r9, rsi
    r9 = v4721;

    // 0x140be1a9e: xor r9, r8
    r9 = v4780;

    // 0x140be1aa5: mov rcx, r9
    rcx = v4791;

    // 0x140be1aac: mov r12, r9
    r12 = v4791;

    // 0x140be1adf: mov r9, rsi
    r9 = v4721;

    // 0x140be1ae2: xor r9, rdx
    r9 = v4864;

    // 0x140be1ae9: mov rcx, r9
    rcx = v4875;

    // 0x140be1af0: mov rbx, r9
    rbx = v4875;

    // 0x140be1b21: xor rsi, rdx
    rsi = v4938;

    // 0x140be1b28: mov rcx, rsi
    rcx = v4947;

    // 0x140be1b2f: mov r9, rsi
    r9 = v4947;

    // 0x140be1b75: imul r11, rax
    r11 = v4376;

    // 0x140be1b86: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2818;

    // 0x140be1b8d: mov r9, qword ptr [rbp - 0x28]
    r9 = v2887;

    // 0x140be1b91: mov rsi, r9
    rsi = v5083;

    // 0x140be1bb4: imul rdi, rax
    rdi = v5097;

    // 0x140be1bc8: mov rdi, r9
    rdi = v5083;

    // 0x140be1bdb: imul r9, rax
    r9 = v5156;

    // 0x140be1c11: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3058;

    // 0x140be1c2d: add rax, qword ptr [rbp - 0xa0]
    rax = v4392;

    // 0x140be1c3e: mov r12, rax
    r12 = v5260;

    // 0x140be1c41: xor r12, rbx
    r12 = v5268;

    // 0x140be1c48: mov rcx, r12
    rcx = v5279;

    // 0x140be1c4f: mov rdx, r12
    rdx = v5279;

    // 0x140be1c77: mov rbx, rax
    rbx = v5260;

    // 0x140be1c7a: xor rbx, r9
    rbx = v5329;

    // 0x140be1c81: mov rcx, rbx
    rcx = v5340;

    // 0x140be1c88: mov r13, rbx
    r13 = v5340;

    // 0x140be1cb8: mov r12, r8
    r12 = v5222;

    // 0x140be1cf5: mov rdi, rax
    rdi = v5260;

    // 0x140be1cf8: xor rdi, rsi
    rdi = v5478;

    // 0x140be1cff: mov rcx, rdi
    rcx = v5489;

    // 0x140be1d06: mov r9, rdi
    r9 = v5489;

    // 0x140be1d0d: shr r9, cl
    r9 = v5504;

    // 0x140be1d35: xor rax, rsi
    rax = v5548;

    // 0x140be1d3c: mov rcx, rax
    rcx = v5557;

    // 0x140be1d43: mov rdi, rax
    rdi = v5557;

    // 0x140be1d68: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3630;

    // 0x140be1d70: or rsi, rbx
    rsi = v5386;

    // 0x140be1d7d: mov rbx, rsi
    rbx = v5625;

    // 0x140be1d80: xor rbx, r9
    rbx = v5632;

    // 0x140be1d87: mov rcx, rbx
    rcx = v5643;

    // 0x140be1d8e: mov rdi, rbx
    rdi = v5643;

    // 0x140be1da5: mov rdx, rsi
    rdx = v5625;

    // 0x140be1da8: xor rdx, rbx
    rdx = v5679;

    // 0x140be1daf: mov rcx, rdx
    rcx = v5690;

    // 0x140be1db6: mov rax, rdx
    rax = v5690;

    // 0x140be1de9: mov rdx, rsi
    rdx = v5625;

    // 0x140be1dec: xor rdx, rax
    rdx = v5753;

    // 0x140be1df3: mov rcx, rdx
    rcx = v5764;

    // 0x140be1dfa: mov rbx, rdx
    rbx = v5764;

    // 0x140be1e28: xor rsi, rax
    rsi = v5823;

    // 0x140be1e2f: mov rcx, rsi
    rcx = v5832;

    // 0x140be1e36: mov rdx, rsi
    rdx = v5832;

    // 0x140be1e94: imul r14, rax
    r14 = v5310;

    // 0x140be1ea9: mov r13, qword ptr [rbp - 0x58]
    r13 = v2818;

    // 0x140be1eb0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5226;

    // 0x140be1ed4: imul rdx, rax
    rdx = v6034;

    // 0x140be1edb: mov r12, rsi
    r12 = v6064;

    // 0x140be1eeb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2887;

    // 0x140be1eff: imul rsi, rax
    rsi = v6095;

    // 0x140be1f23: mov r15, qword ptr [rbp - 0x40]
    r15 = v2851;

    // 0x140be1f32: add rdx, rax
    rdx = v6148;

    // 0x140be1f41: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2805;

    // 0x140be1f48: mov r9, rcx
    r9 = v6177;

    // 0x140be1f4e: mov rbx, rcx
    rbx = v6177;

    // 0x140be1f51: mov r14, rcx
    r14 = v6177;

    // 0x140be1f62: mov rsi, r8
    rsi = v6206;

    // 0x140be1f70: add rsi, rdx
    rsi = v6219;

    // 0x140be1f7a: mov rdi, r10
    rdi = v6231;

    // 0x140be1f81: add rdi, rsi
    rdi = v6223;

    // 0x140be1f91: add r11, r11
    r11 = v6254;

    // 0x140be1f9e: add rax, rdi
    rax = v6269;

    // 0x140be1fa1: mov rcx, rax
    rcx = v6271;

    // 0x140be1fa4: sub rax, r11
    rax = v6271;

    // 0x140be1fc2: mov r9, r14
    r9 = v6190;

    // 0x140be1fd6: mov r9, qword ptr [rbp - 0x18]
    r9 = v5992;

    // 0x140be1fed: mov r12, r15
    r12 = v6142;

    // 0x140be1ff0: mov r8, rsi
    r8 = v6223;

    // 0x140be2003: mov r9, rdi
    r9 = v6244;

    // 0x140be2016: mov r11, rsi
    r11 = v6401;

    // 0x140be2099: mov rax, qword ptr [rbp - 0x28]
    rax = v2887;

    // 0x140be20ad: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4405;

    // 0x140be20b4: add rcx, qword ptr [rbp - 0x110]
    rcx = v5200;

    // 0x140be20c5: mov rdx, rcx
    rdx = v6643;

    // 0x140be20c8: mov r10, rcx
    r10 = v6643;

    // 0x140be20cb: xor rdx, rax
    rdx = v6651;

    // 0x140be20d2: mov rcx, rdx
    rcx = v6664;

    // 0x140be20d9: mov rbx, rdx
    rbx = v6664;

    // 0x140be20ed: mov r9, r10
    r9 = v6655;

    // 0x140be20f0: mov r14, r10
    r14 = v6655;

    // 0x140be20f3: xor r9, rdi
    r9 = v6693;

    // 0x140be20fa: mov rcx, r9
    rcx = v6706;

    // 0x140be2101: mov r10, r9
    r10 = v6706;

    // 0x140be211d: add r15, r11
    r15 = v6559;

    // 0x140be2159: mov rdx, r14
    rdx = v6697;

    // 0x140be215c: xor rdx, rax
    rdx = v6819;

    // 0x140be2163: mov rcx, rdx
    rcx = v6841;

    // 0x140be216a: mov r9, rdx
    r9 = v6841;

    // 0x140be21ae: mov r9, r14
    r9 = v6697;

    // 0x140be21b1: xor r9, rdx
    r9 = v6931;

    // 0x140be21b8: mov rcx, r9
    rcx = v6942;

    // 0x140be21bf: mov r10, r9
    r10 = v6942;

    // 0x140be21eb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3630;

    // 0x140be21f3: mov r15, qword ptr [rbp - 0x78]
    r15 = v4018;

    // 0x140be21f7: or rcx, r15
    rcx = v7023;

    // 0x140be21fa: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5386;

    // 0x140be2202: or rdx, rcx
    rdx = v7025;

    // 0x140be220f: mov r11, rdx
    r11 = v7041;

    // 0x140be2212: xor r11, r10
    r11 = v7048;

    // 0x140be2219: mov rcx, r11
    rcx = v7059;

    // 0x140be2220: mov r9, r11
    r9 = v7059;

    // 0x140be2243: mov r11, rdx
    r11 = v7041;

    // 0x140be2246: xor r11, r10
    r11 = v7113;

    // 0x140be224d: mov rcx, r11
    rcx = v7124;

    // 0x140be2254: mov rdi, r11
    rdi = v7124;

    // 0x140be225b: shr rdi, cl
    rdi = v7139;

    // 0x140be2288: mov r11, rdx
    r11 = v7041;

    // 0x140be228b: xor r11, r9
    r11 = v7197;

    // 0x140be2292: mov rcx, r11
    rcx = v7208;

    // 0x140be2299: mov r14, r11
    r14 = v7208;

    // 0x140be22cc: xor rdx, r9
    rdx = v7281;

    // 0x140be22d3: mov rcx, rdx
    rcx = v7290;

    // 0x140be22da: mov r10, rdx
    r10 = v7290;

    // 0x140be2304: or rcx, qword ptr [rbp - 0x88]
    rcx = v3568;

    // 0x140be2320: add rax, rcx
    rax = v7391;

    // 0x140be2323: mov r10, rax
    r10 = v7399;

    // 0x140be2330: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3045;

    // 0x140be2337: mov rsi, r8
    rsi = v7411;

    // 0x140be233a: xor rsi, rax
    rsi = t1;

    // 0x140be233d: imul rsi, rax
    rsi = t2;

    // 0x140be2341: mov rcx, rsi
    rcx = v7422;

    // 0x140be2344: shr rcx, 0x3c
    rcx = t3;

    // 0x140be2348: mov rdx, rsi
    rdx = v7422;

    // 0x140be234b: shr rdx, 0x20
    rdx = t4;

    // 0x140be234f: shr rdx, cl
    rdx = t5;

    // 0x140be2352: xor rdx, rsi
    rdx = t6;

    // 0x140be235f: mov rdi, r8
    rdi = v7411;

    // 0x140be2362: mov r11, r8
    r11 = v7411;

    // 0x140be2365: xor rdi, rsi
    rdi = t7;

    // 0x140be2368: imul rdi, rsi
    rdi = t8;

    // 0x140be236c: mov rcx, rdi
    rcx = v7471;

    // 0x140be236f: shr rcx, 0x3c
    rcx = t9;

    // 0x140be2373: mov r8, rdi
    r8 = v7471;

    // 0x140be2376: shr r8, 0x20
    r8 = t10;

    // 0x140be237a: shr r8, cl
    r8 = t11;

    // 0x140be237d: imul rdx, rax
    rdx = t12;

    // 0x140be2381: xor r8, rdi
    r8 = t13;

    // 0x140be2384: imul r8, rsi
    r8 = t14;

    // 0x140be2388: mov r9, r8
    r9 = v7511;

    // 0x140be2395: mov rsi, r11
    rsi = v7462;

    // 0x140be2398: xor rsi, rax
    rsi = t15;

    // 0x140be239b: imul rsi, rax
    rsi = t16;

    // 0x140be239f: mov rcx, rsi
    rcx = v7528;

    // 0x140be23a2: shr rcx, 0x3c
    rcx = t17;

    // 0x140be23a6: mov r8, rsi
    r8 = v7528;

    // 0x140be23a9: shr r8, 0x20
    r8 = t18;

    // 0x140be23ad: shr r8, cl
    r8 = t19;

    // 0x140be23b0: xor r8, rsi
    r8 = t20;

    // 0x140be23b3: imul r8, rax
    r8 = t21;

    // 0x140be23b7: xor r8, rdx
    r8 = t22;

    // 0x140be23c4: xor rdi, r8
    rdi = t23;

    // 0x140be23d1: mov rsi, r11
    rsi = v7462;

    // 0x140be23d4: xor rsi, rax
    rsi = t24;

    // 0x140be23d7: imul rsi, rax
    rsi = t25;

    // 0x140be23db: mov rcx, rsi
    rcx = v7595;

    // 0x140be23de: shr rcx, 0x3c
    rcx = t26;

    // 0x140be23e2: mov r8, rsi
    r8 = v7595;

    // 0x140be23e5: shr r8, 0x20
    r8 = t27;

    // 0x140be23e9: shr r8, cl
    r8 = t28;

    // 0x140be23ec: xor r8, rsi
    r8 = t29;

    // 0x140be23ef: imul r8, rax
    r8 = t30;

    // 0x140be23f3: xor r8, rdx
    r8 = t31;

    // 0x140be2400: xor rcx, r8
    rcx = t32;

    // 0x140be240e: xor r9, rdx
    r9 = t33;

    // 0x140be2422: add rax, r9
    rax = t34;

    // 0x140be2427: or rcx, rdi
    rcx = t35;

    // 0x140be242a: sete sil
    rsi = t36;

    // 0x140be2438: mov r8, r11
    r8 = v7462;

    // 0x140be243b: xor r8, rdi
    r8 = t37;

    // 0x140be243e: imul r8, rdi
    r8 = t38;

    // 0x140be2442: mov rcx, r8
    rcx = v7721;

    // 0x140be2445: shr rcx, 0x3c
    rcx = t39;

    // 0x140be2449: mov r9, r8
    r9 = v7721;

    // 0x140be244c: shr r9, 0x20
    r9 = t40;

    // 0x140be2450: shr r9, cl
    r9 = t41;

    // 0x140be2453: xor r9, r8
    r9 = t42;

    // 0x140be2456: imul r9, rdi
    r9 = t43;

    // 0x140be245a: xor r9, rdx
    r9 = t44;

    // 0x140be246c: sete dl
    rdx = t45;

    // 0x140be246f: mov r10, rdx
    r10 = v7785;

    // 0x140be247c: mov r8, r15
    r8 = v7023;

    // 0x140be247f: xor r8, rdx
    r8 = v7789;

    // 0x140be2486: mov rcx, r8
    rcx = v7800;

    // 0x140be248d: mov rdi, r8
    rdi = v7800;

    // 0x140be2497: and r10d, esi
    r10 = t46;

    // 0x140be24b2: mov r8, r15
    r8 = v7023;

    // 0x140be24b5: xor r8, rsi
    r8 = v7859;

    // 0x140be24bc: mov rcx, r8
    rcx = v7870;

    // 0x140be24c3: mov rdx, r8
    rdx = v7870;

    // 0x140be24e1: mov r8, r15
    r8 = v7023;

    // 0x140be24e4: xor r8, rsi
    r8 = v7917;

    // 0x140be24eb: mov rcx, r8
    rcx = v7928;

    // 0x140be24f2: mov r9, r8
    r9 = v7928;

    // 0x140be2509: mov rdi, rcx
    rdi = v7959;

    // 0x140be2531: imul rax, r10
    rax = t47;

    // 0x140be2549: sub rcx, rax
    rcx = t48;

    // 0x140be2550: mov r10, rcx
    r10 = v8051;

    // 0x140be2553: mov rcx, rdi
    rcx = v7966;

    // 0x140be2566: mov rdi, r15
    rdi = v7023;

    // 0x140be2569: xor rdi, rsi
    rdi = v8068;

    // 0x140be2570: mov rcx, rdi
    rcx = v8079;

    // 0x140be2577: mov r8, rdi
    r8 = v8079;

    // 0x140be25b0: mov r8, rsi
    r8 = v8159;

    // 0x140be25c1: xor r15, rsi
    r15 = v8179;

    // 0x140be25c8: mov rcx, r15
    rcx = v8188;

    // 0x140be25cf: mov r9, r15
    r9 = v8188;

    // 0x140be25ea: mov r15, r10
    r15 = v8055;

    // 0x140be25ed: add r15, rax
    r15 = v8017;

    // 0x140be25f0: mov rax, r9
    rax = v8228;

    // 0x140be25f3: sub rax, r15
    rax = t49;

    // 0x140be2600: add rcx, rax
    rcx = t50;

    // 0x140be2607: mov r8, rcx
    r8 = v8276;

    // 0x140be2611: mov rax, qword ptr [rbp - 0xc8]
    rax = v3404;

    // 0x140be262f: mov r13, qword ptr [rbp - 0x48]
    r13 = v3185;

    // 0x140be2633: mov rsi, r13
    rsi = v8322;

    // 0x140be2636: xor rsi, rdx
    rsi = v8320;

    // 0x140be263d: mov rcx, rsi
    rcx = v8333;

    // 0x140be2644: mov rdi, rsi
    rdi = v8333;

    // 0x140be2651: mov r10, qword ptr [rbp - 0x68]
    r10 = v3320;

    // 0x140be2671: lea rcx, [r15 + r8]
    rcx = v8248;

    // 0x140be2683: mov rax, rdi
    rax = v8395;

    // 0x140be2686: sub rax, rcx
    rax = t51;

    // 0x140be2693: add r14, rax
    r14 = t52;

    // 0x140be2696: mov rax, qword ptr [rbp - 0x20]
    rax = v3630;

    // 0x140be269e: or rax, r13
    rax = v8322;

    // 0x140be26ab: mov r8, rax
    r8 = v8466;

    // 0x140be26ae: xor r8, rdi
    r8 = v8473;

    // 0x140be26b5: mov rcx, r8
    rcx = v8484;

    // 0x140be26bc: mov rsi, r8
    rsi = v8484;

    // 0x140be26d0: mov r11, rax
    r11 = v8466;

    // 0x140be26d3: xor r11, r9
    r11 = v8513;

    // 0x140be26da: mov rcx, r11
    rcx = v8524;

    // 0x140be26e1: mov rdx, r11
    rdx = v8524;

    // 0x140be2709: mov r9, rcx
    r9 = v8584;

    // 0x140be271d: mov rdi, rax
    rdi = v8466;

    // 0x140be2720: xor rdi, rsi
    rdi = v8604;

    // 0x140be2727: mov rcx, rdi
    rcx = v8615;

    // 0x140be272e: mov r8, rdi
    r8 = v8615;

    // 0x140be2761: mov rcx, r9
    rcx = v8591;

    // 0x140be2775: mov r8, rax
    r8 = v8466;

    // 0x140be2778: xor r8, rsi
    r8 = v8708;

    // 0x140be277f: mov rcx, r8
    rcx = v8719;

    // 0x140be2786: mov r9, r8
    r9 = v8719;

    // 0x140be27b1: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4701;

    // 0x140be27b8: add r10, qword ptr [rbp - 0xa0]
    r10 = v4392;

    // 0x140be27c9: mov r9, r10
    r9 = v8790;

    // 0x140be27cc: xor r9, r8
    r9 = v8798;

    // 0x140be27d3: mov rcx, r9
    rcx = v8809;

    // 0x140be27da: mov rsi, r9
    rsi = v8809;

    // 0x140be27f5: mov r9, r10
    r9 = v8790;

    // 0x140be27f8: xor r9, r8
    r9 = v8849;

    // 0x140be27ff: mov rcx, r9
    rcx = v8860;

    // 0x140be2806: mov r11, r9
    r11 = v8860;

    // 0x140be2842: mov r9, r10
    r9 = v8790;

    // 0x140be2845: xor r9, r8
    r9 = v8943;

    // 0x140be284c: mov rcx, r9
    rcx = v8954;

    // 0x140be2853: mov r11, r9
    r11 = v8954;

    // 0x140be288b: mov r9, r10
    r9 = v8790;

    // 0x140be288e: xor r9, r8
    r9 = v9030;

    // 0x140be2895: mov rcx, r9
    rcx = v9041;

    // 0x140be289c: mov r11, r9
    r11 = v9041;

    // 0x140be28cc: mov r9, rcx
    r9 = v9122;

    // 0x140be28d9: mov r8, r10
    r8 = v8790;

    // 0x140be28dc: xor r8, rdi
    r8 = v9126;

    // 0x140be28e3: mov rcx, r8
    rcx = v9137;

    // 0x140be28ea: mov r10, r8
    r10 = v9137;

    // 0x140be28fa: mov rbx, r9
    rbx = v9168;

    // 0x140be2912: xor rax, rdi
    rax = v9199;

    // 0x140be2919: mov rcx, rax
    rcx = v9208;

    // 0x140be2920: mov r8, rax
    r8 = v9208;

    // 0x140be2948: mov rax, r8
    rax = v9255;

    // 0x140be294b: sub rax, r15
    rax = t53;

    // 0x140be294e: add rax, r10
    rax = t54;

    // 0x140be2951: sub rax, qword ptr [rbp - 0x98]
    rax = v9298;

    // 0x140be2958: sub rax, r14
    rax = v9306;

    // 0x140be2965: add rcx, rax
    rcx = t55;

    // 0x140be2968: mov r10, rcx
    r10 = v9324;

    // 0x140be296b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5386;

    // 0x140be2973: add rsi, qword ptr [rbp - 0x20]
    rsi = v3630;

    // 0x140be2981: mov rdi, rsi
    rdi = v9343;

    // 0x140be2984: xor rdi, rax
    rdi = v9351;

    // 0x140be298b: mov rcx, rdi
    rcx = v9362;

    // 0x140be2992: mov rdx, rdi
    rdx = v9362;

    // 0x140be2999: shr rdx, cl
    rdx = v9377;

    // 0x140be29a9: mov r9, rsi
    r9 = v9343;

    // 0x140be29ac: xor r9, r8
    r9 = v9398;

    // 0x140be29b3: mov rcx, r9
    rcx = v9409;

    // 0x140be29ba: mov r11, r9
    r11 = v9409;

    // 0x140be29c1: shr r11, cl
    r11 = v9424;

    // 0x140be29f9: mov r12, r13
    r12 = v8322;

    // 0x140be2a00: add r12, qword ptr [rbp - 0x78]
    r12 = v4018;

    // 0x140be2a0e: mov r8, r12
    r8 = v9514;

    // 0x140be2a11: xor r8, rdx
    r8 = v9522;

    // 0x140be2a18: mov rcx, r8
    rcx = v9533;

    // 0x140be2a1f: mov r10, r8
    r10 = v9533;

    // 0x140be2a3a: mov r8, r12
    r8 = v9514;

    // 0x140be2a41: xor r8, rdx
    r8 = v9573;

    // 0x140be2a48: mov rcx, r8
    rcx = v9595;

    // 0x140be2a4f: mov r9, r8
    r9 = v9595;

    // 0x140be2a85: mov r9, rsi
    r9 = v9343;

    // 0x140be2a88: xor r9, rdx
    r9 = v9665;

    // 0x140be2a8f: mov rcx, r9
    rcx = v9676;

    // 0x140be2a96: mov rbx, r9
    rbx = v9676;

    // 0x140be2a9d: shr rbx, cl
    rbx = v9691;

    // 0x140be2acb: mov rbx, rsi
    rbx = v9343;

    // 0x140be2ace: xor rbx, r9
    rbx = v9746;

    // 0x140be2ad5: mov rcx, rbx
    rcx = v9757;

    // 0x140be2adc: mov r13, rbx
    r13 = v9757;

    // 0x140be2b14: mov r13, r12
    r13 = v9514;

    // 0x140be2b17: xor r13, r9
    r13 = v9838;

    // 0x140be2b1e: mov rcx, r13
    rcx = v9849;

    // 0x140be2b25: mov rbx, r13
    rbx = v9849;

    // 0x140be2b4d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6358;

    // 0x140be2b55: mov rcx, qword ptr [rbp - 0x198]
    rcx = v6373;

    // 0x140be2b76: mov rdx, r12
    rdx = v9514;

    // 0x140be2b79: xor rdx, rbx
    rdx = v9940;

    // 0x140be2b80: mov rcx, rdx
    rcx = v9951;

    // 0x140be2b87: mov rax, rdx
    rax = v9951;

    // 0x140be2b9b: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v6156;

    // 0x140be2ba2: mov r12, qword ptr [rbp - 0x188]
    r12 = v6761;

    // 0x140be2bcc: mov r9, qword ptr [rbp - 0x40]
    r9 = v2851;

    // 0x140be2bfd: mov rax, qword ptr [rbp - 0x90]
    rax = v6697;

    // 0x140be2c04: xor rax, r15
    rax = v10094;

    // 0x140be2c0b: mov rcx, rax
    rcx = v10105;

    // 0x140be2c12: mov r8, rax
    r8 = v10105;

    // 0x140be2c15: mov r13, rax
    r13 = v10105;

    // 0x140be2c1f: mov r12, qword ptr [rbp - 0x20]
    r12 = v9821;

    // 0x140be2c30: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9514;

    // 0x140be2c34: xor rdi, rax
    rdi = v10145;

    // 0x140be2c3b: mov rcx, rdi
    rcx = v10156;

    // 0x140be2c42: mov rdx, rdi
    rdx = v10156;

    // 0x140be2c64: xor rsi, rax
    rsi = v10207;

    // 0x140be2c6b: mov rcx, rsi
    rcx = v10216;

    // 0x140be2c72: mov rdi, rsi
    rdi = v10216;

    // 0x140be2c99: mov rsi, qword ptr [rbp - 0x158]
    rsi = v8413;

    // 0x140be2ca0: sub r8, rsi
    r8 = t56;

    // 0x140be2ca3: add r8, rdi
    r8 = t57;

    // 0x140be2ca6: mov rdi, qword ptr [rbp - 0x140]
    rdi = v8682;

    // 0x140be2cad: sub r8, rdi
    r8 = v10303;

    // 0x140be2cb0: mov r10, qword ptr [rbp - 0x138]
    r10 = v9453;

    // 0x140be2cb7: sub r8, r10
    r8 = v10313;

    // 0x140be2cc4: add rax, r8
    rax = t58;

    // 0x140be2cc7: mov rdx, r9
    rdx = v10036;

    // 0x140be2ccd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8248;

    // 0x140be2cd4: add rcx, qword ptr [rbp - 0x130]
    rcx = t59;

    // 0x140be2cdb: add rcx, qword ptr [rbp - 0x98]
    rcx = v10352;

    // 0x140be2ce2: neg rsi
    rsi = t60;

    // 0x140be2ce5: sub rsi, rdi
    rsi = v10368;

    // 0x140be2ce8: add rcx, rdi
    rcx = v10360;

    // 0x140be2ceb: sub rsi, r10
    rsi = v10376;

    // 0x140be2cee: add rcx, r10
    rcx = v10384;

    // 0x140be2cf5: sub rsi, rax
    rsi = v10392;

    // 0x140be2cf8: add rcx, rax
    rcx = v10400;

    // 0x140be2d08: add rsi, rax
    rsi = t61;

    // 0x140be2d0f: mov r10, rdx
    r10 = v10428;

    // 0x140be2d12: add rcx, rsi
    rcx = v10420;

    // 0x140be2d26: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3006;

    // 0x140be2d2d: imul r11, rcx
    r11 = t62;

    // 0x140be2d31: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3097;

    // 0x140be2d38: sub r11, rsi
    r11 = t63;

    // 0x140be2d3b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8023;

    // 0x140be2d3f: or rdx, qword ptr [rbp - 0xb0]
    rdx = v7830;

    // 0x140be2d4a: imul rdx, r11
    rdx = t64;

    // 0x140be2d4e: lea rax, [rdx + rsi]
    rax = t65;

    // 0x140be2d52: sub rcx, rax
    rcx = t66;

    // 0x140be2d55: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8159;

    // 0x140be2d59: or rdi, qword ptr [rbp - 0x68]
    rdi = v8366;

    // 0x140be2d64: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9168;

    // 0x140be2d68: or rsi, rdi
    rsi = v10519;

    // 0x140be2d6f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x140be2d79: mov rdi, r14
    rdi = v9917;

    // 0x140be2d7f: sub rdi, rax
    rdi = t67;

    // 0x140be2d82: add rax, rsi
    rax = v10507;

    // 0x140be2d85: sub rdi, rsi
    rdi = v10576;

    // 0x140be2d88: add rsi, rdx
    rsi = v10503;

    // 0x140be2d8b: sub r11, rsi
    r11 = t68;

    // 0x140be2d92: mov r13, r12
    r13 = v10138;

    // 0x140be2d99: add rax, rdi
    rax = v10584;

    // 0x140be2d9c: sub r11, rdi
    r11 = v10608;

    // 0x140be2d9f: mov r8, r10
    r8 = v10444;

    // 0x140be2da6: add r11, rax
    r11 = v10633;

    // 0x140be2dc4: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3019;

    // 0x140be2dcb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3045;

    // 0x140be2dd2: sub rsi, rdi
    rsi = t69;

    // 0x140be2dd5: mov al, byte ptr [rbp - 1]
    rax = t70;

    // 0x140be2dd8: mov dl, byte ptr [rbp - 9]
    rdx = t71;

    // 0x140be2ddb: or al, dl
    rax = t70;

    // 0x140be2dee: mov r11b, byte ptr [rbp - 6]
    r11 = t72;

    // 0x140be2e11: mov rcx, rsi
    rcx = v10700;

    // 0x140be2e14: imul rcx, r15
    rcx = v10805;

    // 0x140be2e18: add rcx, rdi
    rcx = t73;

    // 0x140be2e22: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8768;

    // 0x140be2e45: mov dil, byte ptr [rbp - 8]
    rdi = t74;

    // 0x140be2e49: or dil, dl
    rdi = t75;

    // 0x140be2e58: mov esi, edx
    rsi = t76;

    // 0x140be2e63: mov rdi, rcx
    rdi = v10892;

    // 0x140be2e6a: or rdi, r8
    rdi = v10899;

    // 0x140be2e6d: or rdi, r13
    rdi = v10912;

    // 0x140be2e81: imul rdx, rdi
    rdx = v10937;

    // 0x140be2e92: imul rdi, qword ptr [rbp - 0x1d8]
    rdi = v3032;

    // 0x140be2ea1: mov rdx, qword ptr [rbp - 0x170]
    rdx = v8135;

    // 0x140be2ebf: mov r13, qword ptr [rbp - 0x40]
    r13 = v10485;

    // 0x140be2ec3: and edx, r13d
    rdx = t77;

    // 0x140be2ec6: and edx, ecx
    rdx = t78;

    // 0x140be2edf: and edx, eax
    rdx = t79;

    // 0x140be2ee1: or rdx, r8
    rdx = v11065;

    // 0x140be2eee: mov rax, qword ptr [rbp - 0x128]
    rax = v2792;

    // 0x140be2ef9: imul rcx, rdx
    rcx = t80;

    // 0x140be2efd: add rcx, rax
    rcx = t81;

    // 0x140be2f07: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3110;

    // 0x140be2f0e: or eax, ecx
    rax = t82;

    // 0x140be2f10: lea r9d, [r14 + rcx]
    r9 = t83;

    // 0x140be2f14: mov ebx, r9d
    rbx = t83;

    // 0x140be2f20: mov edx, ecx
    rdx = t84;

    // 0x140be2f22: and edx, r8d
    rdx = t85;

    // 0x140be2f25: and ebx, r8d
    rbx = t86;

    // 0x140be2f2b: mov rax, rcx
    rax = v11112;

    // 0x140be2f2e: mov r11, rcx
    r11 = v11112;

    // 0x140be2f31: shr rax, 0x1f
    rax = t87;

    // 0x140be2f35: mov edi, eax
    rdi = t88;

    // 0x140be2f37: and edi, r8d
    rdi = t89;

    // 0x140be2f3a: mov rsi, r14
    rsi = v9917;

    // 0x140be2f41: lea r8d, [rsi + rax]
    r8 = t90;

    // 0x140be2f45: or eax, esi
    rax = t91;

    // 0x140be2f53: seta dl
    rdx = t92;

    // 0x140be2f56: add r8d, ecx
    r8 = t90;

    // 0x140be2f59: mov ebx, r8d
    rbx = t90;

    // 0x140be2f5f: sub r8d, edx
    r8 = t93;

    // 0x140be2f62: mov r10d, r8d
    r10 = t93;

    // 0x140be2f65: shl r8, 0x1f
    r8 = t94;

    // 0x140be2f69: or r9, r8
    r9 = v11268;

    // 0x140be2f72: and ebx, r8d
    rbx = t95;

    // 0x140be2f75: and r10d, r8d
    r10 = t96;

    // 0x140be2f78: mov r8, r11
    r8 = v11165;

    // 0x140be2f7b: shr r8, 0x3e
    r8 = t97;

    // 0x140be2f86: or r11b, r8b
    r11 = t98;

    // 0x140be2f8b: seta dil
    rdi = t99;

    // 0x140be2fa4: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v7651;

    // 0x140be2fb3: seta sil
    rsi = t100;

    // 0x140be2fb7: add eax, edx
    rax = t101;

    // 0x140be2fb9: neg eax
    rax = t102;

    // 0x140be2fc0: sete al
    rax = t103;

    // 0x140be2fc3: add r14b, r8b
    r14 = t98;

    // 0x140be2fc6: add r14b, cl
    r14 = t98;

    // 0x140be2fc9: and dl, al
    rdx = t104;

    // 0x140be2fcb: or dl, sil
    rdx = t105;

    // 0x140be2fce: add dl, r11b
    rdx = t106;

    // 0x140be2fd1: sub r14b, dl
    r14 = t107;

    // 0x140be2fd4: movzx eax, r14b
    rax = t108;

    // 0x140be2fd8: shl rax, 0x3e
    rax = t109;

    // 0x140be2fe6: and r9, rcx
    r9 = t110;

    // 0x140be2fe9: or r9, rax
    r9 = t111;

    // 0x140be2fec: mov r10, r9
    r10 = v11475;

    // 0x140be2ff9: mov r9, qword ptr [rbp - 0x110]
    r9 = v5200;

    // 0x140be3000: mov rax, r9
    rax = v11486;

    // 0x140be3003: xor rax, rsi
    rax = v11484;

    // 0x140be300a: mov rcx, rax
    rcx = v11497;

    // 0x140be3011: mov rdx, rax
    rdx = v11497;

    // 0x140be3028: mov r8, r9
    r8 = v11486;

    // 0x140be302b: xor r8, rdi
    r8 = v11533;

    // 0x140be3032: mov rcx, r8
    rcx = v11544;

    // 0x140be3039: mov rax, r8
    rax = v11544;

    // 0x140be305b: mov rdi, r9
    rdi = v11486;

    // 0x140be305e: xor rdi, rsi
    rdi = v11595;

    // 0x140be3065: mov rcx, rdi
    rcx = v11606;

    // 0x140be306c: mov r8, rdi
    r8 = v11606;

    // 0x140be30a7: mov r8, r9
    r8 = v11486;

    // 0x140be30aa: xor r8, rsi
    r8 = v11678;

    // 0x140be30b1: mov rcx, r8
    rcx = v11689;

    // 0x140be30b8: mov rdi, r8
    rdi = v11689;

    // 0x140be30d9: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3071;

    // 0x140be30e4: sub rcx, r10
    rcx = t112;

    // 0x140be30e7: imul rcx, qword ptr [rbp - 0x50]
    rcx = v11758;

    // 0x140be30ec: add rcx, r10
    rcx = t113;

    // 0x140be30f6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8159;

    // 0x140be30fa: or rdi, r13
    rdi = v10995;

    // 0x140be30fd: mov r15, qword ptr [rbp - 0x108]
    r15 = v2805;

    // 0x140be3104: mov r13, r15
    r13 = v11798;

    // 0x140be3107: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v6559;

    // 0x140be3111: imul rdi, r13
    rdi = t114;

    // 0x140be3115: add r14, rdi
    r14 = t115;

    // 0x140be3118: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8366;

    // 0x140be311c: or rcx, qword ptr [rbp - 0x28]
    rcx = v9168;

    // 0x140be3132: sub r12, r14
    r12 = t116;

    // 0x140be314a: mov r10, qword ptr [rbp - 0x80]
    r10 = v5386;

    // 0x140be314e: mov rdx, r10
    rdx = v11873;

    // 0x140be3151: xor rdx, rax
    rdx = v11871;

    // 0x140be3158: mov rcx, rdx
    rcx = v11884;

    // 0x140be315f: mov r9, rdx
    r9 = v11884;

    // 0x140be317a: mov rdx, r10
    rdx = v11873;

    // 0x140be317d: xor rdx, rax
    rdx = v11924;

    // 0x140be3184: mov rcx, rdx
    rcx = v11935;

    // 0x140be318b: mov rsi, rdx
    rsi = v11935;

    // 0x140be31b6: mov rsi, r10
    rsi = v11873;

    // 0x140be31b9: xor rsi, rdx
    rsi = v11991;

    // 0x140be31c0: mov rcx, rsi
    rcx = v12002;

    // 0x140be31c7: mov r11, rsi
    r11 = v12002;

    // 0x140be31f2: xor r10, rsi
    r10 = v12058;

    // 0x140be31f9: mov rcx, r10
    rcx = v12067;

    // 0x140be3200: mov r11, r10
    r11 = v12067;

    // 0x140be32ad: sub r15, r14
    r15 = t116;

    // 0x140be32b0: sub r15, r12
    r15 = v12399;

    // 0x140be32b6: add r15, rax
    r15 = t117;

    // 0x140be32b9: lea rax, [r14 + r12]
    rax = v11816;

    // 0x140be32bd: add r12, rdi
    r12 = v11812;

    // 0x140be32c0: sub r13, r12
    r13 = t118;

    // 0x140be32c8: add rax, r15
    rax = v12425;

    // 0x140be32cb: sub r13, r15
    r13 = v12435;

    // 0x140be32d3: add r13, rax
    r13 = v12447;

    // 0x140be32da: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3084;

    // 0x140be32e1: lea eax, [rbx + rdi]
    rax = t119;

    // 0x140be32e9: and eax, ecx
    rax = t120;

    // 0x140be32eb: mov rcx, rdi
    rcx = v12486;

    // 0x140be32ee: shr rcx, 0x1f
    rcx = t121;

    // 0x140be32f6: seta dl
    rdx = t122;

    // 0x140be32f9: add ecx, edx
    rcx = t123;

    // 0x140be32fb: mov rsi, rcx
    rsi = v12528;

    // 0x140be32fe: shl rsi, 0x1f
    rsi = t124;

    // 0x140be3302: or rax, rsi
    rax = t125;

    // 0x140be3305: mov rsi, rdi
    rsi = v12486;

    // 0x140be3308: shr rsi, 0x3e
    rsi = t126;

    // 0x140be3312: sete cl
    rcx = t127;

    // 0x140be3315: and dl, cl
    rdx = t128;

    // 0x140be3317: add dl, sil
    rdx = t129;

    // 0x140be331a: movzx ecx, dl
    rcx = t130;

    // 0x140be331d: shl rcx, 0x3e
    rcx = t131;

    // 0x140be332b: and rax, rdx
    rax = t132;

    // 0x140be332e: or rax, rcx
    rax = t133;

    // 0x140be333b: imul rcx, rax
    rcx = t134;

    // 0x140be3349: imul r9, rax
    r9 = t135;

    // 0x140be334d: add r9, rdi
    r9 = t136;

    // 0x140be3350: imul r9, qword ptr [rbp - 0x98]
    r9 = v12624;

    // 0x140be3358: add r9, rcx
    r9 = t137;

    // 0x140be3369: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7830;

    // 0x140be3370: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3097;

    // 0x140be3377: imul rcx, rdx
    rcx = t138;

    // 0x140be3385: imul r11, rcx
    r11 = t139;

    // 0x140be3393: imul r14, rcx
    r14 = t140;

    // 0x140be3397: add r11, rdx
    r11 = t141;

    // 0x140be339a: mov r12, r14
    r12 = v12669;

    // 0x140be339d: sub r12, rdx
    r12 = t142;

    // 0x140be33ad: add rbx, r12
    rbx = t143;

    // 0x140be33b0: mov rax, rbx
    rax = v12701;

    // 0x140be33b8: sub r14, rax
    r14 = v12669;

    // 0x140be33c3: sub r12, rax
    r12 = v12683;

    // 0x140be33c6: add rax, r14
    rax = v12723;

    // 0x140be33cd: add r11, rax
    r11 = v12673;

    // 0x140be33d0: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v5403;

    // 0x140be33d7: lea r15, [r12 + r13]
    r15 = v12727;

    // 0x140be33db: sub r15, r14
    r15 = v12764;

    // 0x140be33e3: add r11, r15
    r11 = v12754;

    // 0x140be3412: mov rsi, r13
    rsi = v12762;

    // 0x140be343a: or rcx, rax
    rcx = v12920;

    // 0x140be346f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10446;

    // 0x140be3476: lea r13, [rax + rsi + 0x970d7]
    r13 = t144;

    // 0x140be347e: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v2673;

    // 0x140be3488: mov r8, qword ptr [rbp - 0x90]
    r8 = v10655;

    // 0x140be3493: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10811;

    // 0x140be349e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10953;

    // 0x140be34a9: mov r8, qword ptr [rbp - 0x30]
    r8 = v11091;

    // 0x140be34b4: mov r8, qword ptr [rbp - 0xf0]
    r8 = v11770;

    // 0x140be34c2: mov r8, qword ptr [rbp - 0x80]
    r8 = v12467;

    // 0x140be34d4: mov r9, rsi
    r9 = v13007;

    // 0x140be34ee: add rcx, r12
    rcx = v12727;

    // 0x140be34f1: sub rcx, r14
    rcx = v13137;

    // 0x140be34fb: add rcx, rdx
    rcx = v13145;

    // 0x140be34fe: sub rbx, qword ptr [rbp - 0x58]
    rbx = v12701;

    // 0x140be3502: sub rcx, r15
    rcx = v13162;

    // 0x140be3505: sub rbx, r15
    rbx = v13170;

    // 0x140be3508: mov r14, qword ptr [rbp - 0x20]
    r14 = v10138;

    // 0x140be3510: add r11, rcx
    r11 = v12778;

    // 0x140be3513: sub rbx, rcx
    rbx = v13186;

    // 0x140be3516: mov r15, qword ptr [rbp - 0x48]
    r15 = v10649;

    // 0x140be351e: add rbx, r11
    rbx = v13200;

    // 0x140be3528: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3110;

    // 0x140be352f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11482;

    // 0x140be3533: sub rcx, rdx
    rcx = t145;

    // 0x140be3536: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10787;

    // 0x140be353a: imul rcx, rsi
    rcx = v13245;

    // 0x140be353e: add rcx, rdx
    rcx = t146;

    // 0x140be3548: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v3123;

    // 0x140be354f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9921;

    // 0x140be3553: sub rcx, rdx
    rcx = v13278;

    // 0x140be3556: imul rcx, rsi
    rcx = v13282;

    // 0x140be355a: add rcx, rdx
    rcx = v13290;

    // 0x140be356e: mov rdx, rcx
    rdx = v13313;

    // 0x140be3571: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v7666;

    // 0x140be3578: sub rdx, rsi
    rdx = t147;

    // 0x140be3580: add rdx, rsi
    rdx = v13317;

    // 0x140be3583: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v8228;

    // 0x140be358a: sub rdi, rdx
    rdi = t148;

    // 0x140be3597: add rsi, rdi
    rsi = t149;

    // 0x140be359a: mov r11, qword ptr [rbp - 0x70]
    r11 = v8159;

    // 0x140be35a2: add rsi, rdx
    rsi = v13331;

    // 0x140be35a5: mov rdx, rsi
    rdx = v13365;

    // 0x140be35a8: neg rdx
    rdx = t150;

    // 0x140be35ab: mov rdi, rdx
    rdi = v13375;

    // 0x140be35ae: mov r10, qword ptr [rbp - 0x130]
    r10 = v2989;

    // 0x140be35b5: sub rdi, r10
    rdi = t151;

    // 0x140be35c2: add r8, rdi
    r8 = t152;

    // 0x140be35c5: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11826;

    // 0x140be35cd: sub rdx, r8
    rdx = v13375;

    // 0x140be35d0: add rdx, rcx
    rdx = t153;

    // 0x140be35d3: add rsi, r10
    rsi = t154;

    // 0x140be35d6: add rsi, r8
    rsi = v13427;

    // 0x140be35e3: add rcx, rsi
    rcx = t155;

    // 0x140be35ea: add rcx, rdx
    rcx = v13445;

    // 0x140be35f4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9255;

    // 0x140be3602: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8395;

    // 0x140be360c: mov rsi, rcx
    rsi = v13488;

    // 0x140be3624: mov rsi, rdx
    rsi = v13512;

    // 0x140be3634: add rdx, rcx
    rdx = v13524;

    // 0x140be364f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10485;

    // 0x140be3653: imul r8, rdi
    r8 = t156;

    // 0x140be3657: add rax, r8
    rax = t157;

    // 0x140be365e: sub r8, rax
    r8 = v13563;

    // 0x140be366b: add rcx, r8
    rcx = t158;

    // 0x140be3672: sub r8, rcx
    r8 = v13579;

    // 0x140be367f: add rdx, r8
    rdx = t159;

    // 0x140be3690: imul rdi, rsi
    rdi = t160;

    // 0x140be3694: sub r8, rdx
    r8 = v13601;

    // 0x140be3697: add r8, rsi
    r8 = t161;

    // 0x140be369e: add rdi, qword ptr [rbp - 0xe8]
    rdi = t162;

    // 0x140be36a5: add rdi, rax
    rdi = v13649;

    // 0x140be36a8: add rdi, rcx
    rdi = v13657;

    // 0x140be36ab: add rdi, rdx
    rdi = v13665;

    // 0x140be36ae: add rdi, r8
    rdi = v13673;

    // 0x140be36bb: add rax, rdi
    rax = t163;

    // 0x140be36be: add rax, r13
    rax = t164;

    // 0x140be36c1: mov r12, r9
    r12 = v13109;

    // 0x140be36cb: pop rbp
    rbp = v2057;

    // 0x14045ba29: mov rsp, r12
    rsp = v13707;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13020;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13033;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13046;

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
    r9 = v13072;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13085;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12636;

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
    rbx = v13222;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13259;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13294;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045ba39: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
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
    *(uint8_t*)0x7fff001fee77 = t172;
    *(uint8_t*)0x7fff001fee76 = t173;
    *(uint8_t*)0x7fff001fee75 = t174;
    *(uint8_t*)0x7fff001fee74 = t175;
    *(uint8_t*)0x7fff001fee73 = t176;
    *(uint8_t*)0x7fff001fee72 = t177;
    *(uint8_t*)0x7fff001fee71 = t178;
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
    *(uint8_t*)0x7fff001fee97 = t179;
    *(uint8_t*)0x7fff001fee96 = t180;
    *(uint8_t*)0x7fff001fee95 = t181;
    *(uint8_t*)0x7fff001fee94 = t182;
    *(uint8_t*)0x7fff001fee93 = t183;
    *(uint8_t*)0x7fff001fee92 = t184;
    *(uint8_t*)0x7fff001fee91 = t185;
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
    *(uint8_t*)0x7fff001feecf = t186;
    *(uint8_t*)0x7fff001feece = t187;
    *(uint8_t*)0x7fff001feecd = t188;
    *(uint8_t*)0x7fff001feecc = t189;
    *(uint8_t*)0x7fff001feecb = t190;
    *(uint8_t*)0x7fff001feeca = t191;
    *(uint8_t*)0x7fff001feec9 = t192;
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
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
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
    *(uint8_t*)0x7fff001fef2f = t200;
    *(uint8_t*)0x7fff001fef2e = t201;
    *(uint8_t*)0x7fff001fef2d = t202;
    *(uint8_t*)0x7fff001fef2c = t203;
    *(uint8_t*)0x7fff001fef2b = t204;
    *(uint8_t*)0x7fff001fef2a = t205;
    *(uint8_t*)0x7fff001fef29 = t206;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t207;
    *(uint8_t*)0x7fff001fef3e = t208;
    *(uint8_t*)0x7fff001fef3d = t209;
    *(uint8_t*)0x7fff001fef3c = t210;
    *(uint8_t*)0x7fff001fef3b = t211;
    *(uint8_t*)0x7fff001fef3a = t212;
    *(uint8_t*)0x7fff001fef39 = t213;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t214;
    *(uint8_t*)0x7fff001fef46 = t215;
    *(uint8_t*)0x7fff001fef45 = t216;
    *(uint8_t*)0x7fff001fef44 = t217;
    *(uint8_t*)0x7fff001fef43 = t218;
    *(uint8_t*)0x7fff001fef42 = t219;
    *(uint8_t*)0x7fff001fef41 = t220;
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
    *(uint8_t*)0x7fff001fef67 = t221;
    *(uint8_t*)0x7fff001fef66 = t222;
    *(uint8_t*)0x7fff001fef65 = t223;
    *(uint8_t*)0x7fff001fef64 = t224;
    *(uint8_t*)0x7fff001fef63 = t225;
    *(uint8_t*)0x7fff001fef62 = t226;
    *(uint8_t*)0x7fff001fef61 = t227;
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
    *(uint8_t*)0x7fff001fef97 = t228;
    *(uint8_t*)0x7fff001fef96 = t229;
    *(uint8_t*)0x7fff001fef95 = t230;
    *(uint8_t*)0x7fff001fef94 = t231;
    *(uint8_t*)0x7fff001fef93 = t232;
    *(uint8_t*)0x7fff001fef92 = t233;
    *(uint8_t*)0x7fff001fef91 = t234;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t235;
    *(uint8_t*)0x7fff001fef9e = t236;
    *(uint8_t*)0x7fff001fef9d = t237;
    *(uint8_t*)0x7fff001fef9c = t238;
    *(uint8_t*)0x7fff001fef9b = t239;
    *(uint8_t*)0x7fff001fef9a = t240;
    *(uint8_t*)0x7fff001fef99 = t241;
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
    *(uint8_t*)0x7fff001fefb7 = t242;
    *(uint8_t*)0x7fff001fefb6 = t243;
    *(uint8_t*)0x7fff001fefb5 = t244;
    *(uint8_t*)0x7fff001fefb4 = t245;
    *(uint8_t*)0x7fff001fefb3 = t246;
    *(uint8_t*)0x7fff001fefb2 = t247;
    *(uint8_t*)0x7fff001fefb1 = t248;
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

    // 0x1403cf52c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421be76a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421be77b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140be13b6: push rbp
    *(uint8_t*)0x7fff001fee37 = t221;
    *(uint8_t*)0x7fff001fee36 = t222;
    *(uint8_t*)0x7fff001fee35 = t223;
    *(uint8_t*)0x7fff001fee34 = t224;
    *(uint8_t*)0x7fff001fee33 = t225;
    *(uint8_t*)0x7fff001fee32 = t226;
    *(uint8_t*)0x7fff001fee31 = t227;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140be13c9: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x140be13d8: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x140be13f1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe04b74f03ad067cb;

    // 0x140be13f4: setb byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x140be1404: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe04b74f03ad067cc;

    // 0x140be140d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2851;

    // 0x140be1445: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2909;

    // 0x140be145e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2948;

    // 0x140be1469: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v2673;

    // 0x140be1474: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x88;
    *(uint8_t*)0x7fff001fed06 = 0xcb;
    *(uint8_t*)0x7fff001fed05 = 0xb3;
    *(uint8_t*)0x7fff001fed04 = 0x31;
    *(uint8_t*)0x7fff001fed03 = 0xd8;
    *(uint8_t*)0x7fff001fed02 = 0x9d;
    *(uint8_t*)0x7fff001fed01 = 0x53;
    *(uint64_t*)0x7fff001fed00 = v2989;

    // 0x140be1484: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t249;
    *(uint8_t*)0x7fff001fec66 = t250;
    *(uint8_t*)0x7fff001fec65 = t251;
    *(uint8_t*)0x7fff001fec64 = t252;
    *(uint8_t*)0x7fff001fec63 = t253;
    *(uint8_t*)0x7fff001fec62 = t254;
    *(uint8_t*)0x7fff001fec61 = t255;
    *(uint64_t*)0x7fff001fec60 = v3006;

    // 0x140be1490: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t256;
    *(uint8_t*)0x7fff001fed56 = t257;
    *(uint8_t*)0x7fff001fed55 = t258;
    *(uint8_t*)0x7fff001fed54 = t259;
    *(uint8_t*)0x7fff001fed53 = t260;
    *(uint8_t*)0x7fff001fed52 = t261;
    *(uint8_t*)0x7fff001fed51 = t262;
    *(uint64_t*)0x7fff001fed50 = v3019;

    // 0x140be149c: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x60;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x4;
    *(uint64_t*)0x7fff001fec58 = v3032;

    // 0x140be14ab: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t263;
    *(uint8_t*)0x7fff001fed8e = t264;
    *(uint8_t*)0x7fff001fed8d = t265;
    *(uint8_t*)0x7fff001fed8c = t266;
    *(uint8_t*)0x7fff001fed8b = t267;
    *(uint8_t*)0x7fff001fed8a = t268;
    *(uint8_t*)0x7fff001fed89 = t269;
    *(uint64_t*)0x7fff001fed88 = v3045;

    // 0x140be14ba: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3058;

    // 0x140be14c9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t270;
    *(uint8_t*)0x7fff001fed46 = t271;
    *(uint8_t*)0x7fff001fed45 = t272;
    *(uint8_t*)0x7fff001fed44 = t273;
    *(uint8_t*)0x7fff001fed43 = t274;
    *(uint8_t*)0x7fff001fed42 = t275;
    *(uint8_t*)0x7fff001fed41 = t276;
    *(uint64_t*)0x7fff001fed40 = v3071;

    // 0x140be14d8: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t277;
    *(uint8_t*)0x7fff001fec56 = t278;
    *(uint8_t*)0x7fff001fec55 = t279;
    *(uint8_t*)0x7fff001fec54 = t280;
    *(uint8_t*)0x7fff001fec53 = t281;
    *(uint8_t*)0x7fff001fec52 = t282;
    *(uint8_t*)0x7fff001fec51 = t283;
    *(uint64_t*)0x7fff001fec50 = v3084;

    // 0x140be14e7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t284;
    *(uint8_t*)0x7fff001fed1e = t285;
    *(uint8_t*)0x7fff001fed1d = t286;
    *(uint8_t*)0x7fff001fed1c = t287;
    *(uint8_t*)0x7fff001fed1b = t288;
    *(uint8_t*)0x7fff001fed1a = t289;
    *(uint8_t*)0x7fff001fed19 = t290;
    *(uint64_t*)0x7fff001fed18 = v3097;

    // 0x140be14f6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t291;
    *(uint8_t*)0x7fff001fed16 = t292;
    *(uint8_t*)0x7fff001fed15 = t293;
    *(uint8_t*)0x7fff001fed14 = t294;
    *(uint8_t*)0x7fff001fed13 = t295;
    *(uint8_t*)0x7fff001fed12 = t296;
    *(uint8_t*)0x7fff001fed11 = t297;
    *(uint64_t*)0x7fff001fed10 = v3110;

    // 0x140be1505: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t298;
    *(uint8_t*)0x7fff001fec46 = t299;
    *(uint8_t*)0x7fff001fec45 = t300;
    *(uint8_t*)0x7fff001fec44 = t301;
    *(uint8_t*)0x7fff001fec43 = t302;
    *(uint8_t*)0x7fff001fec42 = t303;
    *(uint8_t*)0x7fff001fec41 = t304;
    *(uint64_t*)0x7fff001fec40 = v3123;

    // 0x140be151d: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x140be1527: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2887;

    // 0x140be15ae: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3320;

    // 0x140be15de: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v3302;

    // 0x140be15f8: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3404;

    // 0x140be160f: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3185;

    // 0x140be1642: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3497;

    // 0x140be1677: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3568;

    // 0x140be16b4: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3630;

    // 0x140be1727: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbc14906fa31fa54c;

    // 0x140be176a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaf21e088c333a996;

    // 0x140be17a7: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb630e8343b630376;

    // 0x140be186b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf4fc85ace88e3fd4;

    // 0x140be187c: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4018;

    // 0x140be18af: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x97f6f81d58398260;

    // 0x140be18ef: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe33784f9dc206266;

    // 0x140be194d: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4392;

    // 0x140be1958: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4405;

    // 0x140be19cb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc8b83ea3f4b4c06e;

    // 0x140be1a0d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe137714d6b51a106;

    // 0x140be1a49: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8285a582ddca0cd;

    // 0x140be1a57: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4701;

    // 0x140be1ace: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6627cc3d797f0eaa;

    // 0x140be1b0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x48265c7cfb696959;

    // 0x140be1b52: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3a5140cf84ad1d2e;

    // 0x140be1bfd: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5200;

    // 0x140be1c22: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5226;

    // 0x140be1ca5: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v5386;

    // 0x140be1cb1: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5403;

    // 0x140be1cc2: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5426;

    // 0x140be1cd0: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140be1ce1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x321d0b273e4815a9;

    // 0x140be1d24: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x793cd1e5206a17c;

    // 0x140be1d61: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x30a5d2f0bc1b23;

    // 0x140be1dd8: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc3ff3be84f564a6b;

    // 0x140be1e18: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x35e6b0461b6a61f5;

    // 0x140be1e54: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb342d7bbe3511746;

    // 0x140be1e9b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5992;

    // 0x140be1f35: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x15;
    *(uint8_t*)0x7fff001fec8e = 0x5e;
    *(uint8_t*)0x7fff001fec8d = 0xe8;
    *(uint8_t*)0x7fff001fec8c = 0x7;
    *(uint8_t*)0x7fff001fec8b = 0x4d;
    *(uint8_t*)0x7fff001fec8a = 0xb1;
    *(uint8_t*)0x7fff001fec89 = 0x1a;
    *(uint64_t*)0x7fff001fec88 = v6156;

    // 0x140be1fde: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6358;

    // 0x140be1fe6: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6373;

    // 0x140be2020: cmp rdx, r8
    *(bytes<0>*)<sym> = v6219;

    // 0x140be2027: cmp rsi, r8
    *(bytes<0>*)<sym> = v6401;

    // 0x140be2044: cmp rcx, r9
    *(bytes<0>*)<sym> = v6419;

    // 0x140be204d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be2078: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x7;
    *(uint8_t*)0x7fff001fec7e = 0x4e;
    *(uint8_t*)0x7fff001fec7d = 0xd7;
    *(uint8_t*)0x7fff001fec7c = 0x7e;
    *(uint8_t*)0x7fff001fec7b = 0xd1;
    *(uint8_t*)0x7fff001fec7a = 0x9d;
    *(uint8_t*)0x7fff001fec79 = 0x35;
    *(uint64_t*)0x7fff001fec78 = v6559;

    // 0x140be2120: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x7;
    *(uint8_t*)0x7fff001fecae = 0x4e;
    *(uint8_t*)0x7fff001fecad = 0xd7;
    *(uint8_t*)0x7fff001fecac = 0x7e;
    *(uint8_t*)0x7fff001fecab = 0xd1;
    *(uint8_t*)0x7fff001fecaa = 0x9d;
    *(uint8_t*)0x7fff001feca9 = 0x35;
    *(uint64_t*)0x7fff001feca8 = v6761;

    // 0x140be2136: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3784b71e80cc7d7b;

    // 0x140be213e: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x140be2144: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x140be2152: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v6697;

    // 0x140be2186: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = 0xda;
    *(uint8_t*)0x7fff001feca6 = 0xea;
    *(uint8_t*)0x7fff001feca5 = 0x73;
    *(uint8_t*)0x7fff001feca4 = 0x26;
    *(uint8_t*)0x7fff001feca3 = 0x23;
    *(uint8_t*)0x7fff001feca2 = 0x31;
    *(uint8_t*)0x7fff001feca1 = 0xa4;
    *(uint64_t*)0x7fff001feca0 = v6742;

    // 0x140be2199: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x95170eb00273f1c;

    // 0x140be21a0: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x140be21df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7e6dd0c676a86cea;

    // 0x140be222c: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140be2277: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc98cceaaab21a06e;

    // 0x140be22b9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1bf239b57d4483a1;

    // 0x140be22fc: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc44eff7c541ebb22;

    // 0x140be2407: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7651;

    // 0x140be2411: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = t305;
    *(uint8_t*)0x7fff001fec76 = t306;
    *(uint8_t*)0x7fff001fec75 = t307;
    *(uint8_t*)0x7fff001fec74 = t308;
    *(uint8_t*)0x7fff001fec73 = t309;
    *(uint8_t*)0x7fff001fec72 = t310;
    *(uint8_t*)0x7fff001fec71 = t311;
    *(uint64_t*)0x7fff001fec70 = v7666;

    // 0x140be2469: cmp r9, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x140be2497: and r10d, esi
    *(bytes<0>*)<sym> = t313;

    // 0x140be249a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t314;
    *(uint8_t*)0x7fff001fed86 = t315;
    *(uint8_t*)0x7fff001fed85 = t316;
    *(uint8_t*)0x7fff001fed84 = t317;
    *(uint8_t*)0x7fff001fed83 = t318;
    *(uint8_t*)0x7fff001fed82 = t319;
    *(uint8_t*)0x7fff001fed81 = t320;
    *(uint64_t*)0x7fff001fed80 = v7830;

    // 0x140be250c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xbb;
    *(uint8_t*)0x7fff001fecb6 = 0xd5;
    *(uint8_t*)0x7fff001fecb5 = 0x86;
    *(uint8_t*)0x7fff001fecb4 = 0xdd;
    *(uint8_t*)0x7fff001fecb3 = 0xf;
    *(uint8_t*)0x7fff001fecb2 = 0x7a;
    *(uint8_t*)0x7fff001fecb1 = 0x84;
    *(uint64_t*)0x7fff001fecb0 = v7959;

    // 0x140be252a: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0xe3;
    *(uint8_t*)0x7fff001fecbe = 0x1;
    *(uint8_t*)0x7fff001fecbd = 0x87;
    *(uint8_t*)0x7fff001fecbc = 0xe6;
    *(uint8_t*)0x7fff001fecbb = 0x1f;
    *(uint8_t*)0x7fff001fecba = 0xd4;
    *(uint8_t*)0x7fff001fecb9 = 0x90;
    *(uint64_t*)0x7fff001fecb8 = v7999;

    // 0x140be253b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8023;

    // 0x140be259b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x37;
    *(uint8_t*)0x7fff001fecc6 = 0xcf;
    *(uint8_t*)0x7fff001fecc5 = 0xaf;
    *(uint8_t*)0x7fff001fecc4 = 0x97;
    *(uint8_t*)0x7fff001fecc3 = 0x19;
    *(uint8_t*)0x7fff001fecc2 = 0xe6;
    *(uint8_t*)0x7fff001fecc1 = 0xca;
    *(uint64_t*)0x7fff001fecc0 = v8135;

    // 0x140be25b3: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8159;

    // 0x140be25e3: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x7d;
    *(uint8_t*)0x7fff001fec86 = 0x42;
    *(uint8_t*)0x7fff001fec85 = 0x60;
    *(uint8_t*)0x7fff001fec84 = 0xa9;
    *(uint8_t*)0x7fff001fec83 = 0x8c;
    *(uint8_t*)0x7fff001fec82 = 0xf0;
    *(uint8_t*)0x7fff001fec81 = 0x2d;
    *(uint64_t*)0x7fff001fec80 = v8228;

    // 0x140be260a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8276;

    // 0x140be2618: or qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8293;

    // 0x140be2658: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v8366;

    // 0x140be266a: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xe7;
    *(uint8_t*)0x7fff001fed5e = 0x86;
    *(uint8_t*)0x7fff001fed5d = 0x55;
    *(uint8_t*)0x7fff001fed5c = 0x4d;
    *(uint8_t*)0x7fff001fed5b = 0x90;
    *(uint8_t*)0x7fff001fed5a = 0x67;
    *(uint8_t*)0x7fff001fed59 = 0xfd;
    *(uint64_t*)0x7fff001fed58 = v8395;

    // 0x140be2675: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t321;
    *(uint8_t*)0x7fff001fecde = t322;
    *(uint8_t*)0x7fff001fecdd = t323;
    *(uint8_t*)0x7fff001fecdc = t324;
    *(uint8_t*)0x7fff001fecdb = t325;
    *(uint8_t*)0x7fff001fecda = t326;
    *(uint8_t*)0x7fff001fecd9 = t327;
    *(uint64_t*)0x7fff001fecd8 = v8413;

    // 0x140be267c: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t328;
    *(uint8_t*)0x7fff001fedae = t329;
    *(uint8_t*)0x7fff001fedad = t330;
    *(uint8_t*)0x7fff001fedac = t331;
    *(uint8_t*)0x7fff001fedab = t332;
    *(uint8_t*)0x7fff001fedaa = t333;
    *(uint8_t*)0x7fff001feda9 = t334;
    *(uint64_t*)0x7fff001feda8 = v8248;

    // 0x140be270c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xe;
    *(uint8_t*)0x7fff001fecce = 0x69;
    *(uint8_t*)0x7fff001feccd = 0xa4;
    *(uint8_t*)0x7fff001feccc = 0xcc;
    *(uint8_t*)0x7fff001feccb = 0x97;
    *(uint8_t*)0x7fff001fecca = 0x16;
    *(uint8_t*)0x7fff001fecc9 = 0xc8;
    *(uint64_t*)0x7fff001fecc8 = v8584;

    // 0x140be274f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x78;
    *(uint8_t*)0x7fff001fed6e = 0x4a;
    *(uint8_t*)0x7fff001fed6d = 0x3d;
    *(uint8_t*)0x7fff001fed6c = 0x55;
    *(uint8_t*)0x7fff001fed6b = 0x7d;
    *(uint8_t*)0x7fff001fed6a = 0x87;
    *(uint8_t*)0x7fff001fed69 = 0xec;
    *(uint64_t*)0x7fff001fed68 = v8664;

    // 0x140be275a: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8682;

    // 0x140be27a7: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x2c;
    *(uint8_t*)0x7fff001fecd6 = 0x80;
    *(uint8_t*)0x7fff001fecd5 = 0x7;
    *(uint8_t*)0x7fff001fecd4 = 0xfc;
    *(uint8_t*)0x7fff001fecd3 = 0xa6;
    *(uint8_t*)0x7fff001fecd2 = 0x3a;
    *(uint8_t*)0x7fff001fecd1 = 0x7f;
    *(uint64_t*)0x7fff001fecd0 = v8768;

    // 0x140be282d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xb4;
    *(uint8_t*)0x7fff001fed76 = 0x3c;
    *(uint8_t*)0x7fff001fed75 = 0x6c;
    *(uint8_t*)0x7fff001fed74 = 0xa7;
    *(uint8_t*)0x7fff001fed73 = 0xc8;
    *(uint8_t*)0x7fff001fed72 = 0xdf;
    *(uint8_t*)0x7fff001fed71 = 0x24;
    *(uint64_t*)0x7fff001fed70 = v8923;

    // 0x140be2877: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x7f;
    *(uint8_t*)0x7fff001fece6 = 0x30;
    *(uint8_t*)0x7fff001fece5 = 0x8d;
    *(uint8_t*)0x7fff001fece4 = 0x37;
    *(uint8_t*)0x7fff001fece3 = 0x6f;
    *(uint8_t*)0x7fff001fece2 = 0xc5;
    *(uint8_t*)0x7fff001fece1 = 0xf5;
    *(uint64_t*)0x7fff001fece0 = v9010;

    // 0x140be28c2: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x29;
    *(uint8_t*)0x7fff001fecee = 0xc3;
    *(uint8_t*)0x7fff001feced = 0xee;
    *(uint8_t*)0x7fff001fecec = 0x70;
    *(uint8_t*)0x7fff001feceb = 0xe2;
    *(uint8_t*)0x7fff001fecea = 0xd7;
    *(uint8_t*)0x7fff001fece9 = 0x22;
    *(uint64_t*)0x7fff001fece8 = v9104;

    // 0x140be28fd: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9168;

    // 0x140be2937: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x2d;
    *(uint8_t*)0x7fff001fed96 = 0x11;
    *(uint8_t*)0x7fff001fed95 = 0x47;
    *(uint8_t*)0x7fff001fed94 = 0x41;
    *(uint8_t*)0x7fff001fed93 = 0x14;
    *(uint8_t*)0x7fff001fed92 = 0x5c;
    *(uint8_t*)0x7fff001fed91 = 0xca;
    *(uint64_t*)0x7fff001fed90 = v9255;

    // 0x140be2941: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x43;
    *(uint8_t*)0x7fff001fed66 = 0x57;
    *(uint8_t*)0x7fff001fed65 = 0x7a;
    *(uint8_t*)0x7fff001fed64 = 0xec;
    *(uint8_t*)0x7fff001fed63 = 0x9e;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x99;
    *(uint64_t*)0x7fff001fed60 = v9270;

    // 0x140be29d3: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9453;

    // 0x140be29e9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4dffdecf96acfbf;

    // 0x140be29ef: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x140be29f5: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140be2a3d: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v9514;

    // 0x140be2a70: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe794bd89d3fda335;

    // 0x140be2a77: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140be2ab6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x32e80edaf6a38d81;

    // 0x140be2abd: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140be2afc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcdc1f4efb3e4d7c5;

    // 0x140be2b02: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9821;

    // 0x140be2b06: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140be2b46: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x64fa3b51c79ed3f5;

    // 0x140be2b60: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9921;

    // 0x140be2ba9: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x7;
    *(uint8_t*)0x7fff001ff00e = 0x4e;
    *(uint8_t*)0x7fff001ff00d = 0xd7;
    *(uint8_t*)0x7fff001ff00c = 0x7e;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v9984;

    // 0x140be2bc3: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xe633d29096146474;

    // 0x140be2d15: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t335;
    *(uint8_t*)0x7fff001fedae = t336;
    *(uint8_t*)0x7fff001fedad = t337;
    *(uint8_t*)0x7fff001fedac = t338;
    *(uint8_t*)0x7fff001fedab = t339;
    *(uint8_t*)0x7fff001fedaa = t340;
    *(uint8_t*)0x7fff001feda9 = t341;
    *(uint64_t*)0x7fff001feda8 = v10446;

    // 0x140be2d46: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t342;
    *(uint8_t*)0x7fff001fedf6 = t343;
    *(uint8_t*)0x7fff001fedf5 = t344;
    *(uint8_t*)0x7fff001fedf4 = t345;
    *(uint8_t*)0x7fff001fedf3 = t318;
    *(uint8_t*)0x7fff001fedf2 = t319;
    *(uint8_t*)0x7fff001fedf1 = t320;
    *(uint64_t*)0x7fff001fedf0 = v10485;

    // 0x140be2d5d: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10519;

    // 0x140be2d95: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10138;

    // 0x140be2da9: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t346;
    *(uint8_t*)0x7fff001feda6 = t347;
    *(uint8_t*)0x7fff001feda5 = t348;
    *(uint8_t*)0x7fff001feda4 = t349;
    *(uint8_t*)0x7fff001feda3 = t350;
    *(uint8_t*)0x7fff001feda2 = t351;
    *(uint8_t*)0x7fff001feda1 = t352;
    *(uint64_t*)0x7fff001feda0 = v10655;

    // 0x140be2e0d: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10787;

    // 0x140be2e1b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t353;
    *(uint8_t*)0x7fff001fed56 = t354;
    *(uint8_t*)0x7fff001fed55 = t355;
    *(uint8_t*)0x7fff001fed54 = t356;
    *(uint8_t*)0x7fff001fed53 = t357;
    *(uint8_t*)0x7fff001fed52 = t358;
    *(uint8_t*)0x7fff001fed51 = t359;
    *(uint64_t*)0x7fff001fed50 = v10811;

    // 0x140be2e58: mov esi, edx
    *(bytes<0>*)<sym> = t360;

    // 0x140be2e66: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10649;

    // 0x140be2e70: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10919;

    // 0x140be2e9a: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v10953;

    // 0x140be2ec3: and edx, r13d
    *(bytes<0>*)<sym> = t361;

    // 0x140be2ec6: and edx, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x140be2edf: and edx, eax
    *(bytes<0>*)<sym> = t363;

    // 0x140be2f00: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t364;
    *(uint8_t*)0x7fff001fee06 = t365;
    *(uint8_t*)0x7fff001fee05 = t366;
    *(uint8_t*)0x7fff001fee04 = t367;
    *(uint8_t*)0x7fff001fee03 = t368;
    *(uint8_t*)0x7fff001fee02 = t369;
    *(uint8_t*)0x7fff001fee01 = t370;
    *(uint64_t*)0x7fff001fee00 = v11091;

    // 0x140be2f0e: or eax, ecx
    *(bytes<0>*)<sym> = t371;

    // 0x140be2f10: lea r9d, [r14 + rcx]
    *(bytes<0>*)<sym> = t371;

    // 0x140be2f20: mov edx, ecx
    *(bytes<0>*)<sym> = t371;

    // 0x140be2f22: and edx, r8d
    *(bytes<0>*)<sym> = t372;

    // 0x140be2f25: and ebx, r8d
    *(bytes<0>*)<sym> = t373;

    // 0x140be2f35: mov edi, eax
    *(bytes<0>*)<sym> = t374;

    // 0x140be2f37: and edi, r8d
    *(bytes<0>*)<sym> = t375;

    // 0x140be2f41: lea r8d, [rsi + rax]
    *(bytes<0>*)<sym> = t374;

    // 0x140be2f45: or eax, esi
    *(bytes<0>*)<sym> = t374;

    // 0x140be2f49: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be2f50: cmp r9d, ebx
    *(bytes<0>*)<sym> = t376;

    // 0x140be2f5f: sub r8d, edx
    *(bytes<0>*)<sym> = t377;

    // 0x140be2f72: and ebx, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x140be2f75: and r10d, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x140be2f89: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be2f91: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be2fa1: cmp r10d, ebx
    *(bytes<0>*)<sym> = t380;

    // 0x140be2fb7: add eax, edx
    *(bytes<0>*)<sym> = t381;

    // 0x140be2fb9: neg eax
    *(bytes<0>*)<sym> = t382;

    // 0x140be2fbb: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t383;

    // 0x140be2fd4: movzx eax, r14b
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x140be30e0: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t386;
    *(uint8_t*)0x7fff001fee1e = t387;
    *(uint8_t*)0x7fff001fee1d = t388;
    *(uint8_t*)0x7fff001fee1c = t389;
    *(uint8_t*)0x7fff001fee1b = t390;
    *(uint8_t*)0x7fff001fee1a = t391;
    *(uint8_t*)0x7fff001fee19 = t392;
    *(uint64_t*)0x7fff001fee18 = v11482;

    // 0x140be30ef: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t393;
    *(uint8_t*)0x7fff001fed46 = t394;
    *(uint8_t*)0x7fff001fed45 = t395;
    *(uint8_t*)0x7fff001fed44 = t396;
    *(uint8_t*)0x7fff001fed43 = t397;
    *(uint8_t*)0x7fff001fed42 = t398;
    *(uint8_t*)0x7fff001fed41 = t399;
    *(uint64_t*)0x7fff001fed40 = v11770;

    // 0x140be3120: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11826;

    // 0x140be3253: cmp r10b, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x140be325a: cmp al, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x140be326b: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x140be327d: cmp dl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140be328b: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be3291: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be3297: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140be32d6: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t400;
    *(uint8_t*)0x7fff001fedb6 = t401;
    *(uint8_t*)0x7fff001fedb5 = t402;
    *(uint8_t*)0x7fff001fedb4 = t403;
    *(uint8_t*)0x7fff001fedb3 = t404;
    *(uint8_t*)0x7fff001fedb2 = t405;
    *(uint8_t*)0x7fff001fedb1 = t406;
    *(uint64_t*)0x7fff001fedb0 = v12467;

    // 0x140be32e1: lea eax, [rbx + rdi]
    *(bytes<0>*)<sym> = t407;

    // 0x140be32e9: and eax, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x140be32f4: cmp ebx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x140be32f9: add ecx, edx
    *(bytes<0>*)<sym> = t410;

    // 0x140be330c: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t411;

    // 0x140be331a: movzx ecx, dl
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x140be33c9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12735;

    // 0x140be3421: cmp edi, eax
    *(bytes<0>*)<sym> = 0x80000040;

    // 0x140be3428: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x80000040;

    // 0x140be3455: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140be3462: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140be3485: mov qword ptr [rsi], r13
    *(uint8_t*)0x7fff001fee47 = t414;
    *(uint8_t*)0x7fff001fee46 = t415;
    *(uint8_t*)0x7fff001fee45 = t416;
    *(uint8_t*)0x7fff001fee44 = t417;
    *(uint8_t*)0x7fff001fee43 = t418;
    *(uint8_t*)0x7fff001fee42 = t419;
    *(uint8_t*)0x7fff001fee41 = t420;
    *(uint64_t*)0x7fff001fee40 = v13005;

    // 0x140be348f: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
    *(uint64_t*)0x7fff001fee48 = v13020;

    // 0x140be349a: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t428;
    *(uint8_t*)0x7fff001fee76 = t429;
    *(uint8_t*)0x7fff001fee75 = t430;
    *(uint8_t*)0x7fff001fee74 = t431;
    *(uint8_t*)0x7fff001fee73 = t432;
    *(uint8_t*)0x7fff001fee72 = t433;
    *(uint8_t*)0x7fff001fee71 = t434;
    *(uint64_t*)0x7fff001fee70 = v13033;

    // 0x140be34a5: mov qword ptr [rsi + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v13046;

    // 0x140be34ad: mov qword ptr [rsi + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t435;
    *(uint8_t*)0x7fff001feeee = t436;
    *(uint8_t*)0x7fff001feeed = t437;
    *(uint8_t*)0x7fff001feeec = t438;
    *(uint8_t*)0x7fff001feeeb = t439;
    *(uint8_t*)0x7fff001feeea = t440;
    *(uint8_t*)0x7fff001feee9 = t441;
    *(uint64_t*)0x7fff001feee8 = v13059;

    // 0x140be34bb: mov qword ptr [rsi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t442;
    *(uint8_t*)0x7fff001fef2e = t443;
    *(uint8_t*)0x7fff001fef2d = t444;
    *(uint8_t*)0x7fff001fef2c = t445;
    *(uint8_t*)0x7fff001fef2b = t446;
    *(uint8_t*)0x7fff001fef2a = t447;
    *(uint8_t*)0x7fff001fef29 = t448;
    *(uint64_t*)0x7fff001fef28 = v13072;

    // 0x140be34c6: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t449;
    *(uint8_t*)0x7fff001fef36 = t450;
    *(uint8_t*)0x7fff001fef35 = t451;
    *(uint8_t*)0x7fff001fef34 = t452;
    *(uint8_t*)0x7fff001fef33 = t453;
    *(uint8_t*)0x7fff001fef32 = t454;
    *(uint8_t*)0x7fff001fef31 = t455;
    *(uint64_t*)0x7fff001fef30 = v13085;

    // 0x140be34cd: mov qword ptr [rsi + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t456;
    *(uint8_t*)0x7fff001fef46 = t457;
    *(uint8_t*)0x7fff001fef45 = t458;
    *(uint8_t*)0x7fff001fef44 = t459;
    *(uint8_t*)0x7fff001fef43 = t460;
    *(uint8_t*)0x7fff001fef42 = t461;
    *(uint8_t*)0x7fff001fef41 = t462;
    *(uint64_t*)0x7fff001fef40 = v12636;

    // 0x140be3521: mov qword ptr [r9 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t463;
    *(uint8_t*)0x7fff001fef96 = t464;
    *(uint8_t*)0x7fff001fef95 = t465;
    *(uint8_t*)0x7fff001fef94 = t466;
    *(uint8_t*)0x7fff001fef93 = t467;
    *(uint8_t*)0x7fff001fef92 = t468;
    *(uint8_t*)0x7fff001fef91 = t469;
    *(uint64_t*)0x7fff001fef90 = v13222;

    // 0x140be3541: mov qword ptr [r9 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t470;
    *(uint8_t*)0x7fff001fef9e = t471;
    *(uint8_t*)0x7fff001fef9d = t472;
    *(uint8_t*)0x7fff001fef9c = t473;
    *(uint8_t*)0x7fff001fef9b = t474;
    *(uint8_t*)0x7fff001fef9a = t475;
    *(uint8_t*)0x7fff001fef99 = t476;
    *(uint64_t*)0x7fff001fef98 = v13259;

    // 0x140be355d: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t477;
    *(uint8_t*)0x7fff001fefb6 = t478;
    *(uint8_t*)0x7fff001fefb5 = t479;
    *(uint8_t*)0x7fff001fefb4 = t480;
    *(uint8_t*)0x7fff001fefb3 = t481;
    *(uint8_t*)0x7fff001fefb2 = t482;
    *(uint8_t*)0x7fff001fefb1 = t483;
    *(uint64_t*)0x7fff001fefb0 = v13294;

    // 0x140be35ed: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t484;
    *(uint8_t*)0x7fff001fefde = t485;
    *(uint8_t*)0x7fff001fefdd = t486;
    *(uint8_t*)0x7fff001fefdc = t487;
    *(uint8_t*)0x7fff001fefdb = t488;
    *(uint8_t*)0x7fff001fefda = t489;
    *(uint8_t*)0x7fff001fefd9 = t490;
    *(uint64_t*)0x7fff001fefd8 = v13457;

    // 0x140be3637: mov qword ptr [r9 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x90;
    *(uint8_t*)0x7fff001fefe6 = 0x60;
    *(uint8_t*)0x7fff001fefe5 = 0xe;
    *(uint8_t*)0x7fff001fefe4 = 0x65;
    *(uint8_t*)0x7fff001fefe3 = 0x6b;
    *(uint8_t*)0x7fff001fefe2 = 0x26;
    *(uint8_t*)0x7fff001fefe1 = 0x98;
    *(uint64_t*)0x7fff001fefe0 = v13532;

    // 0x14045ba2c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14045ba31;

    // 0x14045ba39: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14045ba3d;

    // 0x74ed77ed19d351b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t491;
    *(uint8_t*)0x74ed77ed19d351b = t491;

    // 0x74ed77ed19d351d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t492;
    *(uint8_t*)0x74ed77ed19d351b = t492;

    // 0x74ed77ed19d351f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t493;
    *(uint8_t*)0x74ed77ed19d351b = t493;

    // 0x74ed77ed19d3521: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t494;
    *(uint8_t*)0x74ed77ed19d351b = t494;

    // 0x74ed77ed19d3523: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t495;
    *(uint8_t*)0x74ed77ed19d351b = t495;

    // 0x74ed77ed19d3525: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t496;
    *(uint8_t*)0x74ed77ed19d351b = t496;

    // 0x74ed77ed19d3527: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t497;
    *(uint8_t*)0x74ed77ed19d351b = t497;

    // 0x74ed77ed19d3529: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t498;
    *(uint8_t*)0x74ed77ed19d351b = t498;

    // 0x74ed77ed19d352b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t499;
    *(uint8_t*)0x74ed77ed19d351b = t499;

    // 0x74ed77ed19d352d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t500;
    *(uint8_t*)0x74ed77ed19d351b = t500;

    // 0x74ed77ed19d352f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t501;
    *(uint8_t*)0x74ed77ed19d351b = t501;

    // 0x74ed77ed19d3531: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t502;
    *(uint8_t*)0x74ed77ed19d351b = t502;

    // 0x74ed77ed19d3533: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t503;
    *(uint8_t*)0x74ed77ed19d351b = t503;

    // 0x74ed77ed19d3535: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t504;
    *(uint8_t*)0x74ed77ed19d351b = t504;

    // 0x74ed77ed19d3537: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t505;
    *(uint8_t*)0x74ed77ed19d351b = t505;

    // 0x74ed77ed19d3539: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t506;
    *(uint8_t*)0x74ed77ed19d351b = t506;

    // 0x74ed77ed19d353b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t507;
    *(uint8_t*)0x74ed77ed19d351b = t507;

    // 0x74ed77ed19d353d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t508;
    *(uint8_t*)0x74ed77ed19d351b = t508;

    // 0x74ed77ed19d353f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t509;
    *(uint8_t*)0x74ed77ed19d351b = t509;

    // 0x74ed77ed19d3541: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t510;
    *(uint8_t*)0x74ed77ed19d351b = t510;

    // 0x74ed77ed19d3543: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t511;
    *(uint8_t*)0x74ed77ed19d351b = t511;

    // 0x74ed77ed19d3545: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t512;
    *(uint8_t*)0x74ed77ed19d351b = t512;

    // 0x74ed77ed19d3547: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t513;
    *(uint8_t*)0x74ed77ed19d351b = t513;

    // 0x74ed77ed19d3549: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t514;
    *(uint8_t*)0x74ed77ed19d351b = t514;

    // 0x74ed77ed19d354b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t515;
    *(uint8_t*)0x74ed77ed19d351b = t515;

    // 0x74ed77ed19d354d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t516;
    *(uint8_t*)0x74ed77ed19d351b = t516;

    // 0x74ed77ed19d354f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t517;
    *(uint8_t*)0x74ed77ed19d351b = t517;

    // 0x74ed77ed19d3551: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t518;
    *(uint8_t*)0x74ed77ed19d351b = t518;

    // 0x74ed77ed19d3553: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t519;
    *(uint8_t*)0x74ed77ed19d351b = t519;

    // 0x74ed77ed19d3555: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t520;
    *(uint8_t*)0x74ed77ed19d351b = t520;

    // 0x74ed77ed19d3557: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t521;
    *(uint8_t*)0x74ed77ed19d351b = t521;

    // 0x74ed77ed19d3559: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t522;
    *(uint8_t*)0x74ed77ed19d351b = t522;

    // 0x74ed77ed19d355b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t523;
    *(uint8_t*)0x74ed77ed19d351b = t523;

    // 0x74ed77ed19d355d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t524;
    *(uint8_t*)0x74ed77ed19d351b = t524;

    // 0x74ed77ed19d355f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t525;
    *(uint8_t*)0x74ed77ed19d351b = t525;

    // 0x74ed77ed19d3561: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t526;
    *(uint8_t*)0x74ed77ed19d351b = t526;

    // 0x74ed77ed19d3563: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t527;
    *(uint8_t*)0x74ed77ed19d351b = t527;

    // 0x74ed77ed19d3565: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t528;
    *(uint8_t*)0x74ed77ed19d351b = t528;

    // 0x74ed77ed19d3567: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t529;
    *(uint8_t*)0x74ed77ed19d351b = t529;

    // 0x74ed77ed19d3569: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t530;
    *(uint8_t*)0x74ed77ed19d351b = t530;

    // 0x74ed77ed19d356b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t531;
    *(uint8_t*)0x74ed77ed19d351b = t531;
```
