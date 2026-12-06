# Devirtualized pseudocode — chain driver_14041d4d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041d4d4` |
| seed | `0xb2202b71d0971ecb` |
| insns_emulated | `3967` |
| expected_insns | `1294` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1466` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1221 |
| raw mem_writes | 6477 |
| stmts after lifting | 2560 |
| constant-only writes before fold | 1445 |
| constant-only writes after fold  | 1445 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 789 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff080
   rdx = 0x20019
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1468
```

## CSE common sub-expressions

```
    t1 = (v3050 * v2997)
    t2 = zext<?>(v3058)
    t3 = zext<?>(v3061)
    t4 = zext<?>(v3071)
    t5 = zext<?>(v3074)
    t6 = (v3082 >> 0x19)
    t7 = (v3104 >> 0x19)
    t8 = zext<?>(v3126)
    t9 = zext<?>(v3129)
   t10 = concat(0x0, (((~(v3146) & ~(v3150)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3154)
   t12 = zext<?>(v3163)
   t13 = zext<?>(v3172)
   t14 = (v3164 << 0x19)
   t15 = (v3075 | v3180)
   t16 = (v3194 >> 0x32)
   t17 = (v3106 >> 0x32)
   t18 = zext<?>(v3210)
   t19 = concat(0x0, (((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v3434 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3438)
   t22 = zext<?>(v3446)
   t23 = zext<?>(v3454)
   t24 = (v3463 & v3187)
   t25 = (v3455 << 0x32)
   t26 = (v3465 | v3472)
   t27 = (v3486 - v3479)
   t28 = (v3526 * v3377)
   t29 = zext<?>(v3532)
   t30 = zext<?>(v3535)
   t31 = zext<?>(v3543)
   t32 = zext<?>(v3546)
   t33 = zext<?>(v3555)
   t34 = (v3592 >> 0x17)
   t35 = concat(0x0, (((~(v3632) & ~(v3636)) == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3640)
   t37 = zext<?>(v3653)
   t38 = concat(0x0, ((v3670 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3678)
   t40 = (v3687 << 0x17)
   t41 = (v3556 | v3689)
   t42 = (v3528 >> 0x2e)
   t43 = zext<?>(v3728)
   t44 = concat(0x0, (((~(v3746) & ~(v3750)) == 1) ? 0x1 : 0x0))
   t45 = concat(0x0, ((v3766 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3770)
   t47 = zext<?>(v3778)
   t48 = concat(0x0, ((v3798 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3802)
   t50 = zext<?>(v3810)
   t51 = zext<?>(v3819)
   t52 = (v3820 << 0x2e)
   t53 = (v3696 & v3835)
   t54 = (v3837 - v3479)
   t55 = (v3844 - v3509)
   t56 = (v3852 + v3828)
   t57 = (v3479 + v3509)
   t58 = (v3488 - v3509)
   t59 = (v5034 - v5032)
   t60 = (v5050 - v5044)
   t61 = (v5024 + v5060)
   t62 = (v5078 + v5060)
   t63 = (v5044 + v5058)
   t64 = (v5123 + v5115)
   t65 = zext<?>(v5212)
   t66 = zext<?>(v5215)
   t67 = zext<?>(v5223)
   t68 = zext<?>(v5232)
   t69 = zext<?>(v5241)
   t70 = concat(0x0, (((~(v5280) & ~(v5284)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5303)
   t72 = zext<?>(v5314)
   t73 = zext<?>(v5330)
   t74 = zext<?>(v5339)
   t75 = (v5331 << 0x17)
   t76 = (v5242 | v5347)
   t77 = zext<?>(v5389)
   t78 = concat(0x0, (((~(v5407) & ~(v5411)) == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, ((v5427 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5431)
   t81 = zext<?>(v5439)
   t82 = zext<?>(v5447)
   t83 = (v5354 & v5456)
   t84 = (v5448 << 0x2e)
   t85 = (v5458 | v5465)
   t86 = (v5481 - v5472)
   t87 = (v5495 * v3247)
   t88 = zext<?>(v5512)
   t89 = concat(extract<63:8>(v5513), extract<7:0>(v5497))
   t90 = zext<?>(v5534)
   t91 = concat(extract<63:8>(v5535), (extract<7:0>(v5497) & 0x1f))
   t92 = concat(extract<63:8>(v5522), (extract<7:0>(v5497) & 0x1f))
   t93 = concat(extract<63:8>(v5497), (extract<7:0>(v5497) >> 0x5))
   t94 = concat(extract<63:8>(v5513), (extract<7:0>(v5497) & 0x1f))
   t95 = concat(extract<63:8>(v5497), ((extract<7:0>(v5497) >> 0x5) << 0x5))
   t96 = concat(extract<63:8>(v5497), (((extract<7:0>(v5497) >> 0x5) << 0x5) | (extract<7:0>(v5497) & 0x1f)))
   t97 = (v6001 ^ v5997)
   t98 = (v6003 * v5997)
   t99 = (v6014 >> 0x3c)
  t100 = (v6023 >> 0x20)
  t101 = (v6025 >> (zext<64>(extract<7:0>(v6016)) & 0x3f))
  t102 = (v6041 ^ v6039)
  t103 = (v6043 * v6039)
  t104 = (v6054 >> 0x3c)
  t105 = (v6063 >> 0x20)
  t106 = (v6065 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
  t107 = (v6032 ^ v6010)
  t108 = (v6079 * v5997)
  t109 = (v6072 ^ v6050)
  t110 = (v6090 * v6039)
  t111 = (v6097 ^ v6086)
  t112 = (v6108 ^ v6101)
  t113 = (v6119 ^ v6117)
  t114 = (v6121 * v6117)
  t115 = (v6132 >> 0x3c)
  t116 = (v6141 >> 0x20)
  t117 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
  t118 = (v6150 ^ v6128)
  t119 = (v6157 * v6117)
  t120 = (v6164 ^ v6086)
  t121 = (v6175 ^ v6168)
  t122 = (v6186 ^ v6184)
  t123 = (v6188 * v6184)
  t124 = (v6199 >> 0x3c)
  t125 = (v6208 >> 0x20)
  t126 = (v6210 >> (zext<64>(extract<7:0>(v6201)) & 0x3f))
  t127 = (v6177 | v6110)
  t128 = (v6217 ^ v6195)
  t129 = (v6231 * v6184)
  t130 = (v6238 ^ v6086)
  t131 = (v6249 ^ v6242)
  t132 = (v6251 | v6224)
  t133 = concat(0x0, ((v6352 == 1) ? 0x1 : 0x0))
  t134 = (v6360 ^ v6358)
  t135 = (v6362 * v6358)
  t136 = (v6373 >> 0x3c)
  t137 = (v6382 >> 0x20)
  t138 = (v6384 >> (zext<64>(extract<7:0>(v6375)) & 0x3f))
  t139 = zext<?>(v6398)
  t140 = (v6391 ^ v6369)
  t141 = (v6419 * v6358)
  t142 = (v6426 ^ v6086)
  t143 = (v6441 ^ v6437)
  t144 = (v6443 * v6437)
  t145 = (v6454 >> 0x3c)
  t146 = (v6463 >> 0x20)
  t147 = (v6465 >> (zext<64>(extract<7:0>(v6456)) & 0x3f))
  t148 = (v6479 + v6430)
  t149 = (v6472 ^ v6450)
  t150 = (v6489 * v6437)
  t151 = (v6502 ^ v6500)
  t152 = (v6504 * v6500)
  t153 = (v6515 >> 0x3c)
  t154 = (v6524 >> 0x20)
  t155 = (v6526 >> (zext<64>(extract<7:0>(v6517)) & 0x3f))
  t156 = (v6533 ^ v6511)
  t157 = (v6540 * v6500)
  t158 = (v6496 ^ v6547)
  t159 = (v6560 ^ v6558)
  t160 = (v6562 * v6558)
  t161 = (v6573 >> 0x3c)
  t162 = (v6582 >> 0x20)
  t163 = (v6584 >> (zext<64>(extract<7:0>(v6575)) & 0x3f))
  t164 = (v6598 ^ v6551)
  t165 = (v6591 ^ v6569)
  t166 = (v6607 * v6558)
  t167 = (v6614 ^ v6547)
  t168 = (v6625 ^ v6618)
  t169 = (v6481 + v6634)
  t170 = (v6642 * v6406)
  t171 = (v6634 - v6650)
  t172 = (v6673 + v6665)
  t173 = (v6627 | v6600)
  t174 = concat(extract<63:8>(v6700), ((v6705 == 1) ? 0x1 : 0x0))
  t175 = concat(extract<63:8>(v6700), 0x0)
  t176 = (v6718 ^ v6716)
  t177 = (v6720 * v6716)
  t178 = (v6731 >> 0x3c)
  t179 = (v6740 >> 0x20)
  t180 = (v6742 >> (zext<64>(extract<7:0>(v6733)) & 0x3f))
  t181 = (v6749 ^ v6727)
  t182 = (v6756 * v6716)
  t183 = (v6763 ^ v6547)
  t184 = concat(0x0, ((v6782 == 1) ? 0x1 : 0x0))
  t185 = (v6812 ^ v6810)
  t186 = (v6814 * v6810)
  t187 = (v6825 >> 0x3c)
  t188 = (v6834 >> 0x20)
  t189 = (v6836 >> (zext<64>(extract<7:0>(v6827)) & 0x3f))
  t190 = (v6843 ^ v6821)
  t191 = (v6850 * v6810)
  t192 = (v6857 ^ v6547)
  t193 = (v6665 + v6861)
  t194 = (v6889 + v6881)
  t195 = (v6968 + v6918)
  t196 = (v6665 + v7311)
  t197 = (v7361 + v7353)
  t198 = (v7381 + v6650)
  t199 = (v7405 + v7453)
  t200 = (v7566 - v7562)
  t201 = zext<?>(v7599)
  t202 = (v7611 ^ v7607)
  t203 = (v7613 * v7607)
  t204 = (v7624 >> 0x3c)
  t205 = (v7633 >> 0x20)
  t206 = (v7635 >> (zext<64>(extract<7:0>(v7626)) & 0x3f))
  t207 = (v7649 * v7600)
  t208 = (v7609 ^ v7655)
  t209 = (v7657 * v7655)
  t210 = (v7668 >> 0x3c)
  t211 = (v7677 >> 0x20)
  t212 = (v7679 >> (zext<64>(extract<7:0>(v7670)) & 0x3f))
  t213 = (v7642 ^ v7620)
  t214 = (v7693 * v7607)
  t215 = (v7686 ^ v7664)
  t216 = (v7704 * v7655)
  t217 = (v7711 ^ v7700)
  t218 = (v7722 ^ v7715)
  t219 = (v7724 + v2792)
  t220 = (v7739 * v7731)
  t221 = (v7574 * v7745)
  t222 = (v7751 - v7562)
  t223 = (v7759 - v7747)
  t224 = (v7781 - v7562)
  t225 = (v7789 - v7747)
  t226 = (v7813 + v7805)
  t227 = (v7823 * v3247)
  t228 = (v7829 - v7562)
  t229 = (v7845 - v7747)
  t230 = (v7853 + v7747)
  t231 = (v8125 * v8127)
  t232 = (v8127 - v8133)
  t233 = (v8159 * v8135)
  t234 = (v8129 - v8133)
  t235 = (v8170 - v8166)
  t236 = (v8166 + v8133)
  t237 = (v8241 * v8225)
  t238 = (v8145 | v6289)
  t239 = (v8253 * v8277)
  t240 = (v8284 + v8233)
  t241 = (v8335 * v8318)
  t242 = (v8349 - v8337)
  t243 = (v8357 - v8337)
  t244 = (v8409 + v8401)
  t245 = (v8612 - v8621)
  t246 = (v8647 + v8639)
  t247 = (v8657 + v8673)
  t248 = -(v8673)
  t249 = (v8693 * v8695)
  t250 = (v8697 + v8685)
  t251 = (v8685 * v8711)
  t252 = (v8677 + v8713)
  t253 = (v8709 - v8713)
  t254 = (v8701 - v8713)
  t255 = (v8741 + v8725)
  t256 = (v8969 + v8947)
  t257 = (v8989 + v8987)
  t258 = (v9209 * v8711)
  t259 = (v9199 - v9217)
  t260 = (v9229 + v9221)
  t261 = (v9231 + 0x7d860)
  t262 = (v9259 + v9251)
  t263 = (v9281 + v9273)
  t264 = (v9303 + v9295)
  t265 = (v9317 + v9217)
  t266 = (v9365 + v9357)
  t267 = (v9367 + v7463)
  t268 = extract<63:56>(v2048)
  t269 = extract<55:48>(v2048)
  t270 = extract<47:40>(v2048)
  t271 = extract<39:32>(v2048)
  t272 = extract<31:24>(v2048)
  t273 = extract<23:16>(v2048)
  t274 = extract<15:8>(v2048)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2054)
  t283 = extract<55:48>(v2054)
  t284 = extract<47:40>(v2054)
  t285 = extract<39:32>(v2054)
  t286 = extract<31:24>(v2054)
  t287 = extract<23:16>(v2054)
  t288 = extract<15:8>(v2054)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2056)
  t297 = extract<55:48>(v2056)
  t298 = extract<47:40>(v2056)
  t299 = extract<39:32>(v2056)
  t300 = extract<31:24>(v2056)
  t301 = extract<23:16>(v2056)
  t302 = extract<15:8>(v2056)
  t303 = extract<63:56>(v2051)
  t304 = extract<55:48>(v2051)
  t305 = extract<47:40>(v2051)
  t306 = extract<39:32>(v2051)
  t307 = extract<31:24>(v2051)
  t308 = extract<23:16>(v2051)
  t309 = extract<15:8>(v2051)
  t310 = extract<63:56>(v2053)
  t311 = extract<55:48>(v2053)
  t312 = extract<47:40>(v2053)
  t313 = extract<39:32>(v2053)
  t314 = extract<31:24>(v2053)
  t315 = extract<23:16>(v2053)
  t316 = extract<15:8>(v2053)
  t317 = extract<63:56>(v2055)
  t318 = extract<55:48>(v2055)
  t319 = extract<47:40>(v2055)
  t320 = extract<39:32>(v2055)
  t321 = extract<31:24>(v2055)
  t322 = extract<23:16>(v2055)
  t323 = extract<15:8>(v2055)
  t324 = extract<63:56>(v2057)
  t325 = extract<55:48>(v2057)
  t326 = extract<47:40>(v2057)
  t327 = extract<39:32>(v2057)
  t328 = extract<31:24>(v2057)
  t329 = extract<23:16>(v2057)
  t330 = extract<15:8>(v2057)
  t331 = extract<63:56>(v2403)
  t332 = extract<55:48>(v2403)
  t333 = extract<47:40>(v2403)
  t334 = extract<39:32>(v2403)
  t335 = extract<31:24>(v2403)
  t336 = extract<23:16>(v2403)
  t337 = extract<15:8>(v2403)
  t338 = extract<63:56>(v2059)
  t339 = extract<55:48>(v2059)
  t340 = extract<47:40>(v2059)
  t341 = extract<39:32>(v2059)
  t342 = extract<31:24>(v2059)
  t343 = extract<23:16>(v2059)
  t344 = extract<15:8>(v2059)
  t345 = extract<63:56>(v2049)
  t346 = extract<55:48>(v2049)
  t347 = extract<47:40>(v2049)
  t348 = extract<39:32>(v2049)
  t349 = extract<31:24>(v2049)
  t350 = extract<23:16>(v2049)
  t351 = extract<15:8>(v2049)
  t352 = extract<63:56>(v2997)
  t353 = extract<55:48>(v2997)
  t354 = extract<47:40>(v2997)
  t355 = extract<39:32>(v2997)
  t356 = extract<31:24>(v2997)
  t357 = extract<23:16>(v2997)
  t358 = extract<15:8>(v2997)
  t359 = extract<31:0>(v3052)
  t360 = (v3058 & 0x1ffffff)
  t361 = extract<31:0>((v3069 + v3052))
  t362 = (v3071 & 0x1ffffff)
  t363 = extract<63:56>(v3069)
  t364 = extract<55:48>(v3069)
  t365 = extract<47:40>(v3069)
  t366 = extract<39:32>(v3069)
  t367 = extract<31:24>(v3069)
  t368 = extract<23:16>(v3069)
  t369 = extract<15:8>(v3069)
  t370 = extract<63:56>(v3052)
  t371 = extract<55:48>(v3052)
  t372 = extract<47:40>(v3052)
  t373 = extract<39:32>(v3052)
  t374 = extract<31:24>(v3052)
  t375 = extract<23:16>(v3052)
  t376 = extract<15:8>(v3052)
  t377 = extract<31:0>(v3119)
  t378 = (v3126 & 0x1ffffff)
  t379 = (v3061 - v3074)
  t380 = (extract<31:0>(v3097) + extract<31:0>(v3152))
  t381 = (extract<31:0>(v3119) + v3154)
  t382 = (0x1ffffff & v3163)
  t383 = (extract<31:0>(v3203) + extract<31:0>(v3196))
  t384 = (v3129 - v3172)
  t385 = extract<63:56>(v3247)
  t386 = extract<55:48>(v3247)
  t387 = extract<47:40>(v3247)
  t388 = extract<39:32>(v3247)
  t389 = extract<31:24>(v3247)
  t390 = extract<23:16>(v3247)
  t391 = extract<15:8>(v3247)
  t392 = extract<63:56>(v3286)
  t393 = extract<55:48>(v3286)
  t394 = extract<47:40>(v3286)
  t395 = extract<39:32>(v3286)
  t396 = extract<31:24>(v3286)
  t397 = extract<23:16>(v3286)
  t398 = extract<15:8>(v3286)
  t399 = extract<63:56>(v3312)
  t400 = extract<55:48>(v3312)
  t401 = extract<47:40>(v3312)
  t402 = extract<39:32>(v3312)
  t403 = extract<31:24>(v3312)
  t404 = extract<23:16>(v3312)
  t405 = extract<15:8>(v3312)
  t406 = extract<63:56>(v3377)
  t407 = extract<55:48>(v3377)
  t408 = extract<47:40>(v3377)
  t409 = extract<39:32>(v3377)
  t410 = extract<31:24>(v3377)
  t411 = extract<23:16>(v3377)
  t412 = extract<15:8>(v3377)
  t413 = (v3154 & 0x1ffffff)
  t414 = (extract<31:0>(v3436) & extract<31:0>(v3152))
  t415 = (v3438 | extract<31:0>(v3420))
  t416 = (v3446 + v3210)
  t417 = extract<31:0>(v3528)
  t418 = (v3532 & 0x7fffff)
  t419 = (v3543 + 0x70)
  t420 = (v3546 & 0x7fffff)
  t421 = extract<63:56>(v3528)
  t422 = extract<55:48>(v3528)
  t423 = extract<47:40>(v3528)
  t424 = extract<39:32>(v3528)
  t425 = extract<31:24>(v3528)
  t426 = extract<23:16>(v3528)
  t427 = extract<15:8>(v3528)
  t428 = extract<63:56>(v3605)
  t429 = extract<55:48>(v3605)
  t430 = extract<47:40>(v3605)
  t431 = extract<39:32>(v3605)
  t432 = extract<31:24>(v3605)
  t433 = extract<23:16>(v3605)
  t434 = extract<15:8>(v3605)
  t435 = -(v3535)
  t436 = extract<31:0>((v3638 + v3605))
  t437 = (v3640 & 0x7fffff)
  t438 = (v3555 - 0x70)
  t439 = (v3640 + extract<31:0>(v3676))
  t440 = extract<63:56>(v3710)
  t441 = extract<55:48>(v3710)
  t442 = extract<47:40>(v3710)
  t443 = extract<39:32>(v3710)
  t444 = extract<31:24>(v3710)
  t445 = extract<23:16>(v3710)
  t446 = extract<15:8>(v3710)
  t447 = extract<31:0>(v3710)
  t448 = -(v3653)
  t449 = (extract<31:0>(v3768) & extract<31:0>(v3638))
  t450 = (v3770 | extract<31:0>(v3752))
  t451 = (v3678 & 0x7fffff)
  t452 = (extract<31:0>(v3800) & extract<31:0>(v3676))
  t453 = (v3802 + v3728)
  t454 = (v3810 + v3778)
  t455 = extract<31:0>(v5210)
  t456 = (v5212 & 0x7fffff)
  t457 = (v5223 + 0x70)
  t458 = (v5232 & 0x7fffff)
  t459 = -(v5215)
  t460 = (extract<31:0>(v5301) + extract<31:0>(v5286))
  t461 = (v5303 & 0x7fffff)
  t462 = (v5241 - v5215)
  t463 = (v5303 + zext<?>(v5324))
  t464 = (0x7fffff & v5330)
  t465 = (v5339 - v5314)
  t466 = (extract<31:0>(v3710) + zext<?>(v5383))
  t467 = -(v5314)
  t468 = (extract<31:0>(v5429) & extract<31:0>(v5286))
  t469 = (v5431 | extract<31:0>(v5413))
  t470 = (v5439 + v5389)
  t471 = extract<63:56>(v5497)
  t472 = extract<55:48>(v5497)
  t473 = extract<47:40>(v5497)
  t474 = extract<39:32>(v5497)
  t475 = extract<31:24>(v5497)
  t476 = extract<23:16>(v5497)
  t477 = extract<15:8>(v5497)
  t478 = extract<31:0>(v5497)
  t479 = (extract<31:0>(v6356) & 0x1)
  t480 = extract<63:56>(v6399)
  t481 = extract<55:48>(v6399)
  t482 = extract<47:40>(v6399)
  t483 = extract<39:32>(v6399)
  t484 = extract<31:24>(v6398)
  t485 = extract<23:16>(v6398)
  t486 = extract<15:8>(v6398)
  t487 = (v6767 - v6774)
  t488 = extract<63:56>(v6861)
  t489 = extract<55:48>(v6861)
  t490 = extract<47:40>(v6861)
  t491 = extract<39:32>(v6861)
  t492 = extract<31:24>(v6861)
  t493 = extract<23:16>(v6861)
  t494 = extract<15:8>(v6861)
  t495 = extract<63:56>(v7463)
  t496 = extract<55:48>(v7463)
  t497 = extract<47:40>(v7463)
  t498 = extract<39:32>(v7463)
  t499 = extract<31:24>(v7463)
  t500 = extract<23:16>(v7463)
  t501 = extract<15:8>(v7463)
  t502 = (extract<31:0>(v7597) >> 0xe)
  t503 = extract<63:56>(v7953)
  t504 = extract<55:48>(v7953)
  t505 = extract<47:40>(v7953)
  t506 = extract<39:32>(v7953)
  t507 = extract<31:24>(v7953)
  t508 = extract<23:16>(v7953)
  t509 = extract<15:8>(v7953)
  t510 = extract<63:56>(v7943)
  t511 = extract<55:48>(v7943)
  t512 = extract<47:40>(v7943)
  t513 = extract<39:32>(v7943)
  t514 = extract<31:24>(v7943)
  t515 = extract<23:16>(v7943)
  t516 = extract<15:8>(v7943)
  t517 = extract<63:56>(v8200)
  t518 = extract<55:48>(v8200)
  t519 = extract<47:40>(v8200)
  t520 = extract<39:32>(v8200)
  t521 = extract<31:24>(v8200)
  t522 = extract<23:16>(v8200)
  t523 = extract<15:8>(v8200)
  t524 = extract<63:56>(v8288)
  t525 = extract<55:48>(v8288)
  t526 = extract<47:40>(v8288)
  t527 = extract<39:32>(v8288)
  t528 = extract<31:24>(v8288)
  t529 = extract<23:16>(v8288)
  t530 = extract<15:8>(v8288)
  t531 = extract<63:56>(v8423)
  t532 = extract<55:48>(v8423)
  t533 = extract<47:40>(v8423)
  t534 = extract<39:32>(v8423)
  t535 = extract<31:24>(v8423)
  t536 = extract<23:16>(v8423)
  t537 = extract<15:8>(v8423)
  t538 = extract<63:56>(v8807)
  t539 = extract<55:48>(v8807)
  t540 = extract<47:40>(v8807)
  t541 = extract<39:32>(v8807)
  t542 = extract<31:24>(v8807)
  t543 = extract<23:16>(v8807)
  t544 = extract<15:8>(v8807)
  t545 = extract<7:0>(v9441)
  t546 = (0x2 * extract<7:0>(v9441))
  t547 = (0x3 * extract<7:0>(v9441))
  t548 = (0x4 * extract<7:0>(v9441))
  t549 = (0x5 * extract<7:0>(v9441))
  t550 = (0x6 * extract<7:0>(v9441))
  t551 = (0x7 * extract<7:0>(v9441))
  t552 = (0x8 * extract<7:0>(v9441))
  t553 = (0x9 * extract<7:0>(v9441))
  t554 = (0xa * extract<7:0>(v9441))
  t555 = (0xb * extract<7:0>(v9441))
  t556 = (0xc * extract<7:0>(v9441))
  t557 = (0xd * extract<7:0>(v9441))
  t558 = (0xe * extract<7:0>(v9441))
  t559 = (0xf * extract<7:0>(v9441))
  t560 = (0x10 * extract<7:0>(v9441))
  t561 = (0x11 * extract<7:0>(v9441))
  t562 = (0x12 * extract<7:0>(v9441))
  t563 = (0x13 * extract<7:0>(v9441))
  t564 = (0x14 * extract<7:0>(v9441))
  t565 = (0x15 * extract<7:0>(v9441))
  t566 = (0x16 * extract<7:0>(v9441))
  t567 = (0x17 * extract<7:0>(v9441))
  t568 = (0x18 * extract<7:0>(v9441))
  t569 = (0x19 * extract<7:0>(v9441))
  t570 = (0x1a * extract<7:0>(v9441))
  t571 = (0x1b * extract<7:0>(v9441))
  t572 = (0x1c * extract<7:0>(v9441))
  t573 = (0x1d * extract<7:0>(v9441))
  t574 = (0x1e * extract<7:0>(v9441))
  t575 = (0x1f * extract<7:0>(v9441))
  t576 = (0x20 * extract<7:0>(v9441))
  t577 = (0x21 * extract<7:0>(v9441))
  t578 = (0x22 * extract<7:0>(v9441))
  t579 = (0x23 * extract<7:0>(v9441))
  t580 = (0x24 * extract<7:0>(v9441))
  t581 = (0x25 * extract<7:0>(v9441))
  t582 = (0x26 * extract<7:0>(v9441))
  t583 = (0x27 * extract<7:0>(v9441))
  t584 = (0x28 * extract<7:0>(v9441))
  t585 = (0x29 * extract<7:0>(v9441))
  t586 = (0x2a * extract<7:0>(v9441))
  t587 = (0x2b * extract<7:0>(v9441))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b53830: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14222323e: mov rbp, rsp
    rbp = v2770;

    // 0x142223248: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142223254: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1422232a1: mov r15, rcx
    r15 = v2895;

    // 0x1422232c7: mov rdi, rsi
    rdi = v2928;

    // 0x1422232e2: mov rsi, rdx
    rsi = v2952;

    // 0x1422232e5: mov r14, rdx
    r14 = v2952;

    // 0x1422232ef: mov rdx, rsi
    rdx = v2958;

    // 0x142223302: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14222331b: imul rsi, rcx
    rsi = v2989;

    // 0x14222332f: imul rdi, rdx
    rdi = t1;

    // 0x142223338: mov ebx, edi
    rbx = t2;

    // 0x14222333a: and ebx, ecx
    rbx = t3;

    // 0x14222333c: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142223344: lea edx, [r8 + rdi]
    rdx = t4;

    // 0x142223348: and edx, ecx
    rdx = t5;

    // 0x14222334a: mov rsi, r8
    rsi = v3069;

    // 0x14222334d: mov r9, r8
    r9 = v3069;

    // 0x142223354: shr rsi, 0x19
    rsi = t6;

    // 0x142223358: mov r8, rdi
    r8 = v3052;

    // 0x14222335b: mov r10, rdi
    r10 = v3052;

    // 0x142223365: shr r8, 0x19
    r8 = t7;

    // 0x142223369: mov r11d, r8d
    r11 = t8;

    // 0x14222336c: and r11d, ecx
    r11 = t9;

    // 0x142223373: seta dil
    rdi = t10;

    // 0x142223377: add esi, edi
    rsi = t11;

    // 0x142223379: add r8d, esi
    r8 = t12;

    // 0x14222337c: and ecx, r8d
    rcx = t13;

    // 0x14222337f: shl r8, 0x19
    r8 = t14;

    // 0x142223383: or rdx, r8
    rdx = t15;

    // 0x142223386: mov r8, r9
    r8 = v3084;

    // 0x142223389: shr r8, 0x32
    r8 = t16;

    // 0x14222338d: shr r10, 0x32
    r10 = t17;

    // 0x142223391: add r10d, r8d
    r10 = t18;

    // 0x142223399: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1422233a4: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1422233c8: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1422233dd: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1422233e6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1422233f5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142223422: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14222345d: seta bl
    rbx = t19;

    // 0x142223468: sete al
    rax = t20;

    // 0x14222346b: and eax, edi
    rax = t21;

    // 0x14222346d: or eax, ebx
    rax = t22;

    // 0x14222346f: add eax, r10d
    rax = t23;

    // 0x14222347c: and rsi, rdx
    rsi = t24;

    // 0x14222347f: shl rax, 0x32
    rax = t25;

    // 0x142223483: or rsi, rax
    rsi = t26;

    // 0x142223486: mov rax, r14
    rax = v2956;

    // 0x142223489: sub rax, rsi
    rax = t27;

    // 0x14222348c: mov r13, rax
    r13 = v3488;

    // 0x142223493: imul r13, r15
    r13 = v3496;

    // 0x1422234af: imul r10, r8
    r10 = t28;

    // 0x1422234b3: lea r8d, [r9 + r10]
    r8 = t29;

    // 0x1422234b7: and r8d, ebx
    r8 = t30;

    // 0x1422234ba: lea r11d, [r9 + r10]
    r11 = t31;

    // 0x1422234be: add r11d, 0x70
    r11 = t32;

    // 0x1422234c2: and r11d, ebx
    r11 = t33;

    // 0x1422234c5: mov rcx, r9
    rcx = v3418;

    // 0x1422234d9: mov r15, r10
    r15 = v3528;

    // 0x1422234e3: shr r15, 0x17
    r15 = t34;

    // 0x1422234f1: seta r14b
    r14 = t35;

    // 0x1422234f5: lea edi, [r14 + r15]
    rdi = t36;

    // 0x1422234f9: add ecx, edi
    rcx = t36;

    // 0x1422234fb: mov r8d, ecx
    r8 = t36;

    // 0x1422234fe: and r8d, ebx
    r8 = t37;

    // 0x142223508: setb r15b
    r15 = t38;

    // 0x14222350c: add ecx, r15d
    rcx = t39;

    // 0x14222350f: mov rdx, rcx
    rdx = v3679;

    // 0x142223512: shl rdx, 0x17
    rdx = t40;

    // 0x142223516: or r11, rdx
    r11 = t41;

    // 0x14222351d: shr r10, 0x2e
    r10 = t42;

    // 0x142223525: add r9d, r10d
    r9 = t43;

    // 0x14222352d: seta dl
    rdx = t44;

    // 0x142223539: sete r8b
    r8 = t45;

    // 0x14222353d: and r8d, r14d
    r8 = t46;

    // 0x142223540: or r8d, edx
    r8 = t47;

    // 0x14222354b: sete dl
    rdx = t48;

    // 0x14222354e: and edx, r15d
    rdx = t49;

    // 0x142223551: add edx, r9d
    rdx = t50;

    // 0x142223554: add edx, r8d
    rdx = t51;

    // 0x142223557: shl rdx, 0x2e
    rdx = t52;

    // 0x142223565: and r11, rcx
    r11 = t53;

    // 0x142223568: sub r11, rsi
    r11 = t54;

    // 0x14222356b: sub r11, r13
    r11 = t55;

    // 0x14222356e: add r11, rdx
    r11 = t56;

    // 0x142223571: lea rcx, [rsi + r13]
    rcx = t57;

    // 0x142223575: sub rax, r13
    rax = t58;

    // 0x14222357d: add rcx, r11
    rcx = v3868;

    // 0x142223580: sub rax, r11
    rax = v3870;

    // 0x142223597: mov r13, qword ptr [rbp - 0x68]
    r13 = v2805;

    // 0x14222359e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3338;

    // 0x1422235a5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2958;

    // 0x1422235ac: sub rcx, rdx
    rcx = v3919;

    // 0x1422235bc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x1422235c0: add rcx, rdx
    rcx = v3945;

    // 0x1422235c6: imul rax, qword ptr [rbp - 0x28]
    rax = v3937;

    // 0x14222363b: mov r12, rdi
    r12 = v4165;

    // 0x142223645: mov rcx, r12
    rcx = v4178;

    // 0x14222364c: mov rdx, r12
    rdx = v4178;

    // 0x142223660: mov rax, rdi
    rax = v4165;

    // 0x14222366a: mov rcx, rax
    rcx = v4218;

    // 0x142223671: mov rsi, rax
    rsi = v4218;

    // 0x1422236a3: mov r8, rdi
    r8 = v4165;

    // 0x1422236ad: mov rcx, r8
    rcx = v4296;

    // 0x1422236b4: mov r9, r8
    r9 = v4296;

    // 0x1422236e9: mov rcx, rdi
    rcx = v4368;

    // 0x1422236f0: mov r8, rdi
    r8 = v4368;

    // 0x142223755: mov r14, r13
    r14 = v3906;

    // 0x142223782: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3338;

    // 0x14222378d: add rdx, rcx
    rdx = v4553;

    // 0x142223794: mov rax, rsi
    rax = v4561;

    // 0x1422237ab: mov r8, rsi
    r8 = v4561;

    // 0x1422237ae: mov r9, rsi
    r9 = v4561;

    // 0x1422237b1: xor r8, rdi
    r8 = v4600;

    // 0x1422237b8: mov rcx, r8
    rcx = v4613;

    // 0x1422237bf: mov rsi, r8
    rsi = v4613;

    // 0x1422237dd: mov rdi, r9
    rdi = v4604;

    // 0x1422237e0: xor rdi, rdx
    rdi = v4660;

    // 0x1422237e7: mov rcx, rdi
    rcx = v4671;

    // 0x1422237ee: mov r11, rdi
    r11 = v4671;

    // 0x142223819: mov r8, r9
    r8 = v4604;

    // 0x14222381c: xor r8, rdi
    r8 = v4727;

    // 0x142223823: mov rcx, r8
    rcx = v4738;

    // 0x14222382a: mov rsi, r8
    rsi = v4738;

    // 0x142223848: mov r8, r9
    r8 = v4604;

    // 0x14222384b: xor r8, rdi
    r8 = v4785;

    // 0x142223852: mov rcx, r8
    rcx = v4796;

    // 0x142223859: mov r9, r8
    r9 = v4796;

    // 0x1422238ae: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x1422238ce: mov r9, qword ptr [rbp - 0x10]
    r9 = v2958;

    // 0x1422238d5: sub rdx, rdi
    rdx = v4952;

    // 0x1422238db: add rcx, rdi
    rcx = v4968;

    // 0x1422238de: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2897;

    // 0x1422238e2: imul rdx, rsi
    rdx = v4960;

    // 0x14222391e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3069;

    // 0x142223922: sub rdi, rdx
    rdi = t59;

    // 0x142223925: imul rdi, rsi
    rdi = v5036;

    // 0x142223929: mov rax, r8
    rax = v4897;

    // 0x14222392f: mov rsi, rdx
    rsi = v5032;

    // 0x142223932: sub rax, rdi
    rax = t60;

    // 0x142223935: add rcx, rax
    rcx = t61;

    // 0x142223945: add rdx, rax
    rdx = t62;

    // 0x142223948: add rdi, rsi
    rdi = t63;

    // 0x14222394b: mov r10, qword ptr [rbp - 0x30]
    r10 = v2865;

    // 0x142223953: add rdi, rcx
    rdi = v5093;

    // 0x142223956: sub rdx, rcx
    rdx = v5085;

    // 0x142223963: add rax, rdx
    rax = t64;

    // 0x142223966: mov r11, qword ptr [rbp - 0x20]
    r11 = v2928;

    // 0x14222397f: mov rdx, r9
    rdx = v4950;

    // 0x142223992: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2835;

    // 0x142223999: or rdx, r10
    rdx = v5101;

    // 0x1422239a3: add rcx, rax
    rcx = v5183;

    // 0x1422239b1: mov rax, qword ptr [rbp - 0x88]
    rax = v3528;

    // 0x1422239b8: lea r8d, [rsi + rax]
    r8 = t65;

    // 0x1422239bc: and r8d, r9d
    r8 = t66;

    // 0x1422239bf: add eax, esi
    rax = t67;

    // 0x1422239c1: add eax, 0x70
    rax = t68;

    // 0x1422239c4: and eax, r9d
    rax = t69;

    // 0x1422239c7: mov rdi, rsi
    rdi = v5139;

    // 0x1422239ca: mov r10, rsi
    r10 = v5139;

    // 0x1422239e1: seta dl
    rdx = t70;

    // 0x1422239f2: mov r9, qword ptr [rbp - 0x58]
    r9 = v3605;

    // 0x1422239f6: add r9d, edx
    r9 = t71;

    // 0x1422239f9: lea ecx, [r9 + rdi]
    rcx = t71;

    // 0x1422239fd: and ecx, r13d
    rcx = t72;

    // 0x142223a03: adc edi, r9d
    rdi = t73;

    // 0x142223a06: and r13d, edi
    r13 = t74;

    // 0x142223a09: shl rdi, 0x17
    rdi = t75;

    // 0x142223a0d: or rax, rdi
    rax = t76;

    // 0x142223a10: mov rdi, r10
    rdi = v5251;

    // 0x142223a21: adc edi, dword ptr [rbp - 0x48]
    rdi = t77;

    // 0x142223a28: seta bl
    rbx = t78;

    // 0x142223a34: sete cl
    rcx = t79;

    // 0x142223a37: and ecx, edx
    rcx = t80;

    // 0x142223a39: or ecx, ebx
    rcx = t81;

    // 0x142223a3b: add ecx, edi
    rcx = t82;

    // 0x142223a47: and rax, rdx
    rax = t83;

    // 0x142223a4a: shl rcx, 0x2e
    rcx = t84;

    // 0x142223a4e: or rax, rcx
    rax = t85;

    // 0x142223a58: mov rcx, r8
    rcx = v5479;

    // 0x142223a5b: sub rcx, rax
    rcx = t86;

    // 0x142223a5e: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5483;

    // 0x142223a6d: imul rdi, qword ptr [rbp - 0x98]
    rdi = t87;

    // 0x142223a7c: lea edx, [r15 + rdi]
    rdx = t88;

    // 0x142223a83: mov ebx, edx
    rbx = t88;

    // 0x142223a89: sub dl, sil
    rdx = t89;

    // 0x142223a8c: mov esi, edi
    rsi = t90;

    // 0x142223a8e: and sil, 0x1f
    rsi = t91;

    // 0x142223a92: and bl, 0x1f
    rbx = t92;

    // 0x142223a95: shr dil, 5
    rdi = t93;

    // 0x142223aa0: adc dil, byte ptr [rbp - 0x80]
    rdi = t93;

    // 0x142223aa4: and dl, 0x1f
    rdx = t94;

    // 0x142223aa9: sbb dil, r15b
    rdi = t93;

    // 0x142223aac: shl dil, 5
    rdi = t95;

    // 0x142223ab0: or dil, dl
    rdi = t96;

    // 0x142223af4: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5000;

    // 0x142223afb: mov rsi, r9
    rsi = v5703;

    // 0x142223afe: xor rsi, rdx
    rsi = v5701;

    // 0x142223b05: mov rcx, rsi
    rcx = v5714;

    // 0x142223b0c: mov rax, rsi
    rax = v5714;

    // 0x142223b20: mov r8, r9
    r8 = v5703;

    // 0x142223b23: mov r11, r9
    r11 = v5703;

    // 0x142223b26: xor r8, rdi
    r8 = v5743;

    // 0x142223b2d: mov rcx, r8
    rcx = v5756;

    // 0x142223b34: mov r9, r8
    r9 = v5756;

    // 0x142223b3b: shr r9, cl
    r9 = v5771;

    // 0x142223b66: mov rdi, r11
    rdi = v5747;

    // 0x142223b69: xor rdi, rdx
    rdi = v5823;

    // 0x142223b70: mov rcx, rdi
    rcx = v5834;

    // 0x142223b77: mov r8, rdi
    r8 = v5834;

    // 0x142223baa: mov rdi, r11
    rdi = v5747;

    // 0x142223bad: xor rdi, rsi
    rdi = v5906;

    // 0x142223bb4: mov rcx, rdi
    rcx = v5917;

    // 0x142223bbb: mov r8, rdi
    r8 = v5917;

    // 0x142223be6: or r13, r12
    r13 = v4944;

    // 0x142223bf3: mov r11, qword ptr [rbp - 0x50]
    r11 = v3312;

    // 0x142223bf7: mov rsi, r11
    rsi = v5999;

    // 0x142223bfa: xor rsi, rdx
    rsi = t97;

    // 0x142223bfd: imul rsi, rdx
    rsi = t98;

    // 0x142223c01: mov rcx, rsi
    rcx = v6010;

    // 0x142223c04: shr rcx, 0x3c
    rcx = t99;

    // 0x142223c08: mov rax, rsi
    rax = v6010;

    // 0x142223c0b: shr rax, 0x20
    rax = t100;

    // 0x142223c0f: shr rax, cl
    rax = t101;

    // 0x142223c1c: mov r8, r11
    r8 = v5999;

    // 0x142223c1f: xor r8, rdi
    r8 = t102;

    // 0x142223c22: imul r8, rdi
    r8 = t103;

    // 0x142223c26: mov rcx, r8
    rcx = v6050;

    // 0x142223c29: shr rcx, 0x3c
    rcx = t104;

    // 0x142223c2d: mov r9, r8
    r9 = v6050;

    // 0x142223c30: shr r9, 0x20
    r9 = t105;

    // 0x142223c34: shr r9, cl
    r9 = t106;

    // 0x142223c37: xor rax, rsi
    rax = t107;

    // 0x142223c3a: imul rax, rdx
    rax = t108;

    // 0x142223c3e: xor r9, r8
    r9 = t109;

    // 0x142223c41: imul r9, rdi
    r9 = t110;

    // 0x142223c45: xor r9, rax
    r9 = t111;

    // 0x142223c52: xor rsi, r9
    rsi = t112;

    // 0x142223c5f: mov rdi, r11
    rdi = v5999;

    // 0x142223c62: xor rdi, rdx
    rdi = t113;

    // 0x142223c65: imul rdi, rdx
    rdi = t114;

    // 0x142223c69: mov rcx, rdi
    rcx = v6128;

    // 0x142223c6c: shr rcx, 0x3c
    rcx = t115;

    // 0x142223c70: mov r8, rdi
    r8 = v6128;

    // 0x142223c73: shr r8, 0x20
    r8 = t116;

    // 0x142223c77: shr r8, cl
    r8 = t117;

    // 0x142223c7a: xor r8, rdi
    r8 = t118;

    // 0x142223c7d: imul r8, rdx
    r8 = t119;

    // 0x142223c81: xor r8, rax
    r8 = t120;

    // 0x142223c8e: xor rdx, r8
    rdx = t121;

    // 0x142223c9b: mov r8, r11
    r8 = v5999;

    // 0x142223c9e: xor r8, rdi
    r8 = t122;

    // 0x142223ca1: imul r8, rdi
    r8 = t123;

    // 0x142223ca5: mov rcx, r8
    rcx = v6195;

    // 0x142223ca8: shr rcx, 0x3c
    rcx = t124;

    // 0x142223cac: mov r9, r8
    r9 = v6195;

    // 0x142223caf: shr r9, 0x20
    r9 = t125;

    // 0x142223cb3: shr r9, cl
    r9 = t126;

    // 0x142223cb6: or rdx, rsi
    rdx = t127;

    // 0x142223cb9: xor r9, r8
    r9 = t128;

    // 0x142223cbc: imul r9, rdi
    r9 = t129;

    // 0x142223cc0: xor r9, rax
    r9 = t130;

    // 0x142223ccd: xor rcx, r9
    rcx = t131;

    // 0x142223ced: mov r12, qword ptr [rbp - 0x28]
    r12 = v2897;

    // 0x142223d02: mov rsi, r13
    rsi = v5990;

    // 0x142223d13: add r10, rsi
    r10 = v6315;

    // 0x142223d16: imul r10, rdi
    r10 = v6317;

    // 0x142223d20: or rcx, rdx
    rcx = t132;

    // 0x142223d23: sete dil
    rdi = t133;

    // 0x142223d27: mov r9, rdi
    r9 = v6354;

    // 0x142223d34: mov r8, r11
    r8 = v5999;

    // 0x142223d37: xor r8, rdi
    r8 = t134;

    // 0x142223d3a: imul r8, rdi
    r8 = t135;

    // 0x142223d3e: mov rcx, r8
    rcx = v6369;

    // 0x142223d41: shr rcx, 0x3c
    rcx = t136;

    // 0x142223d45: mov rdx, r8
    rdx = v6369;

    // 0x142223d48: shr rdx, 0x20
    rdx = t137;

    // 0x142223d4c: shr rdx, cl
    rdx = t138;

    // 0x142223d4f: and r9d, r12d
    r9 = t139;

    // 0x142223d52: mov r15, r9
    r15 = v6399;

    // 0x142223d59: xor rdx, r8
    rdx = t140;

    // 0x142223d5c: imul rdx, rdi
    rdx = t141;

    // 0x142223d60: xor rdx, rax
    rdx = t142;

    // 0x142223d6d: mov r12, qword ptr [rbp - 0x88]
    r12 = v3528;

    // 0x142223d74: mov r8, r12
    r8 = v6439;

    // 0x142223d77: xor r8, rax
    r8 = t143;

    // 0x142223d7a: imul r8, rax
    r8 = t144;

    // 0x142223d7e: mov rcx, r8
    rcx = v6450;

    // 0x142223d81: shr rcx, 0x3c
    rcx = t145;

    // 0x142223d85: mov rdi, r8
    rdi = v6450;

    // 0x142223d88: shr rdi, 0x20
    rdi = t146;

    // 0x142223d8c: shr rdi, cl
    rdi = t147;

    // 0x142223d99: add r9, rdx
    r9 = t148;

    // 0x142223d9c: xor rdi, r8
    rdi = t149;

    // 0x142223d9f: imul rdi, rax
    rdi = t150;

    // 0x142223dad: mov r8, r12
    r8 = v6439;

    // 0x142223db0: xor r8, rdx
    r8 = t151;

    // 0x142223db3: imul r8, rdx
    r8 = t152;

    // 0x142223db7: mov rcx, r8
    rcx = v6511;

    // 0x142223dba: shr rcx, 0x3c
    rcx = t153;

    // 0x142223dbe: mov rax, r8
    rax = v6511;

    // 0x142223dc1: shr rax, 0x20
    rax = t154;

    // 0x142223dc5: shr rax, cl
    rax = t155;

    // 0x142223dc8: xor rax, r8
    rax = t156;

    // 0x142223dcb: imul rax, rdx
    rax = t157;

    // 0x142223dcf: xor rdi, rax
    rdi = t158;

    // 0x142223ddc: mov r8, r12
    r8 = v6439;

    // 0x142223ddf: xor r8, rdx
    r8 = t159;

    // 0x142223de2: imul r8, rdx
    r8 = t160;

    // 0x142223de6: mov rcx, r8
    rcx = v6569;

    // 0x142223de9: shr rcx, 0x3c
    rcx = t161;

    // 0x142223ded: mov r11, r8
    r11 = v6569;

    // 0x142223df0: shr r11, 0x20
    r11 = t162;

    // 0x142223df4: shr r11, cl
    r11 = t163;

    // 0x142223e01: xor rcx, rdi
    rcx = t164;

    // 0x142223e04: xor r11, r8
    r11 = t165;

    // 0x142223e07: imul r11, rdx
    r11 = t166;

    // 0x142223e0b: xor r11, rax
    r11 = t167;

    // 0x142223e18: xor rdx, r11
    rdx = t168;

    // 0x142223e1e: add r9, rsi
    r9 = t169;

    // 0x142223e21: imul r9, r15
    r9 = t170;

    // 0x142223e28: mov r11, qword ptr [rbp - 0x30]
    r11 = v2865;

    // 0x142223e2f: sub rsi, r9
    rsi = t171;

    // 0x142223e3c: add r8, rsi
    r8 = t172;

    // 0x142223e4b: or rdx, rcx
    rdx = t173;

    // 0x142223e4e: sete dl
    rdx = t174;

    // 0x142223e51: and dl, r11b
    rdx = t175;

    // 0x142223e5e: mov r11, r12
    r11 = v6439;

    // 0x142223e61: xor r11, rdi
    r11 = t176;

    // 0x142223e64: imul r11, rdi
    r11 = t177;

    // 0x142223e68: mov rcx, r11
    rcx = v6727;

    // 0x142223e6b: shr rcx, 0x3c
    rcx = t178;

    // 0x142223e6f: mov r15, r11
    r15 = v6727;

    // 0x142223e72: shr r15, 0x20
    r15 = t179;

    // 0x142223e76: shr r15, cl
    r15 = t180;

    // 0x142223e79: xor r15, r11
    r15 = t181;

    // 0x142223e7c: imul r15, rdi
    r15 = t182;

    // 0x142223e80: xor r15, rax
    r15 = t183;

    // 0x142223e95: sete dil
    rdi = t184;

    // 0x142223e9e: mov r10, rdi
    r10 = v6790;

    // 0x142223eb2: mov rdi, r12
    rdi = v6439;

    // 0x142223eb5: xor rdi, rdx
    rdi = t185;

    // 0x142223eb8: imul rdi, rdx
    rdi = t186;

    // 0x142223ebc: mov rcx, rdi
    rcx = v6821;

    // 0x142223ebf: shr rcx, 0x3c
    rcx = t187;

    // 0x142223ec3: mov r11, rdi
    r11 = v6821;

    // 0x142223ec6: shr r11, 0x20
    r11 = t188;

    // 0x142223eca: shr r11, cl
    r11 = t189;

    // 0x142223ecd: xor r11, rdi
    r11 = t190;

    // 0x142223ed0: imul r11, rdx
    r11 = t191;

    // 0x142223ed4: xor r11, rax
    r11 = t192;

    // 0x142223edb: lea rax, [rsi + r11]
    rax = t193;

    // 0x142223edf: sub rax, r8
    rax = v6879;

    // 0x142223eec: add rdi, rax
    rdi = t194;

    // 0x142223efe: mov rax, rsi
    rax = v6665;

    // 0x142223f01: sub rax, rcx
    rax = v6916;

    // 0x142223f0e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3299;

    // 0x142223f12: mov r12, rbx
    r12 = v6928;

    // 0x142223f1c: mov rcx, r12
    rcx = v6939;

    // 0x142223f23: mov r11, r12
    r11 = v6939;

    // 0x142223f37: add rdx, rax
    rdx = t195;

    // 0x142223f4b: mov r12, rbx
    r12 = v6928;

    // 0x142223f55: mov rcx, r12
    rcx = v7000;

    // 0x142223f5c: mov rax, r12
    rax = v7000;

    // 0x142223f63: shr rax, cl
    rax = v7015;

    // 0x142223f6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2928;

    // 0x142223faa: mov r15, rbx
    r15 = v6928;

    // 0x142223fb4: mov rcx, r15
    rcx = v7104;

    // 0x142223fbb: mov r12, r15
    r12 = v7104;

    // 0x142223fcc: mov r10, qword ptr [rbp - 0x78]
    r10 = v5630;

    // 0x142223ffe: mov r11, rbx
    r11 = v6928;

    // 0x142224008: mov rcx, r11
    rcx = v7201;

    // 0x14222400f: mov r15, r11
    r15 = v7201;

    // 0x14222403e: mov r11, rbx
    r11 = v6928;

    // 0x142224048: mov rcx, r11
    rcx = v7271;

    // 0x14222404f: mov rbx, r11
    rbx = v7271;

    // 0x142224067: add rsi, rbx
    rsi = t196;

    // 0x14222406a: sub rsi, r8
    rsi = v7329;

    // 0x14222406d: sub rsi, rdi
    rsi = v7337;

    // 0x142224070: sub rsi, rdx
    rsi = v7345;

    // 0x14222407d: add rax, rsi
    rax = t197;

    // 0x142224080: mov r14, qword ptr [rbp - 0x38]
    r14 = v6270;

    // 0x142224084: add r14, qword ptr [rbp - 0xb0]
    r14 = v3234;

    // 0x14222408f: add r14, r9
    r14 = t198;

    // 0x142224092: add r14, qword ptr [rbp - 0xc8]
    r14 = v7389;

    // 0x142224099: add r14, rdx
    r14 = v7397;

    // 0x1422240bd: add r14, rcx
    r14 = t199;

    // 0x1422240c0: add r14, rax
    r14 = v7455;

    // 0x1422240d1: mov rax, qword ptr [rbp - 0xa0]
    rax = v5000;

    // 0x1422240f8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2805;

    // 0x142224110: mov rax, qword ptr [rbp - 0x98]
    rax = v3247;

    // 0x142224117: lea rbx, [r11 + rax]
    rbx = v7536;

    // 0x14222411b: mov r10, r13
    r10 = v5990;

    // 0x142224122: sub r11, r10
    r11 = v7503;

    // 0x142224125: add r8, r11
    r8 = v7528;

    // 0x142224128: imul r8, qword ptr [rbp - 0x10]
    r8 = v7554;

    // 0x14222412d: sub rbx, r10
    rbx = v7538;

    // 0x142224130: sub rbx, r8
    rbx = t200;

    // 0x142224139: mov rax, qword ptr [rbp - 0xd8]
    rax = v5497;

    // 0x142224140: shr eax, cl
    rax = t201;

    // 0x14222414c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3528;

    // 0x142224153: mov rsi, rdi
    rsi = v7609;

    // 0x142224156: xor rsi, r12
    rsi = t202;

    // 0x142224159: imul rsi, r12
    rsi = t203;

    // 0x14222415d: mov rcx, rsi
    rcx = v7620;

    // 0x142224160: shr rcx, 0x3c
    rcx = t204;

    // 0x142224164: mov rdx, rsi
    rdx = v7620;

    // 0x142224167: shr rdx, 0x20
    rdx = t205;

    // 0x14222416b: shr rdx, cl
    rdx = t206;

    // 0x142224178: imul r9, rax
    r9 = t207;

    // 0x142224186: xor rdi, r14
    rdi = t208;

    // 0x142224189: imul rdi, r14
    rdi = t209;

    // 0x14222418d: mov rcx, rdi
    rcx = v7664;

    // 0x142224190: shr rcx, 0x3c
    rcx = t210;

    // 0x142224194: mov rax, rdi
    rax = v7664;

    // 0x142224197: shr rax, 0x20
    rax = t211;

    // 0x14222419b: shr rax, cl
    rax = t212;

    // 0x14222419e: xor rdx, rsi
    rdx = t213;

    // 0x1422241a1: imul rdx, r12
    rdx = t214;

    // 0x1422241a5: xor rax, rdi
    rax = t215;

    // 0x1422241a8: imul rax, r14
    rax = t216;

    // 0x1422241ac: xor rax, rdx
    rax = t217;

    // 0x1422241b9: xor rcx, rax
    rcx = t218;

    // 0x1422241bc: add rcx, qword ptr [rbp - 0x18]
    rcx = t219;

    // 0x1422241ca: imul rax, rcx
    rax = t220;

    // 0x1422241ce: mov r14, qword ptr [rbp - 0x28]
    r14 = v6399;

    // 0x1422241d2: imul rbx, r14
    rbx = t221;

    // 0x1422241d6: add r9, r11
    r9 = v7651;

    // 0x1422241d9: sub r9, r8
    r9 = t222;

    // 0x1422241dc: sub r9, rbx
    r9 = t223;

    // 0x1422241df: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6683;

    // 0x1422241e7: add rax, r11
    rax = v7741;

    // 0x1422241ea: sub rax, r8
    rax = t224;

    // 0x1422241ed: sub rax, rbx
    rax = t225;

    // 0x1422241f0: sub rax, r9
    rax = v7797;

    // 0x1422241fd: add rcx, rax
    rcx = t226;

    // 0x14222420a: imul r12, qword ptr [rbp - 0x98]
    r12 = t227;

    // 0x142224212: add r12, r11
    r12 = v7825;

    // 0x142224215: add r10, qword ptr [rbp - 0x70]
    r10 = v7486;

    // 0x142224219: sub r12, r8
    r12 = t228;

    // 0x14222421c: add r10, r8
    r10 = v7562;

    // 0x14222421f: sub r12, rbx
    r12 = t229;

    // 0x142224222: add r10, rbx
    r10 = t230;

    // 0x142224225: sub r12, r9
    r12 = v7861;

    // 0x142224228: add r10, r9
    r10 = v7869;

    // 0x14222422b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6790;

    // 0x142224236: sub r12, rcx
    r12 = v7877;

    // 0x142224239: add r10, rcx
    r10 = v7885;

    // 0x14222423c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7431;

    // 0x142224240: mov rax, rbx
    rax = v7915;

    // 0x142224243: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7049;

    // 0x142224247: or rax, rdx
    rax = v7919;

    // 0x142224252: add r10, r12
    r10 = v7907;

    // 0x142224255: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x14222425c: mov rax, qword ptr [rbp - 0x38]
    rax = v7463;

    // 0x14222427c: or rcx, rdx
    rcx = v7919;

    // 0x14222427f: mov r15, rdx
    r15 = v7919;

    // 0x142224282: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3260;

    // 0x142224289: mov rax, r11
    rax = v8020;

    // 0x1422242ab: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3273;

    // 0x1422242ba: add r9, rdx
    r9 = v8037;

    // 0x1422242bd: add r9, r8
    r9 = v8030;

    // 0x1422242c0: add rax, r11
    rax = v8020;

    // 0x1422242d0: mov rax, qword ptr [rbp - 0x68]
    rax = v2805;

    // 0x1422242dc: or rax, qword ptr [rbp - 0xa8]
    rax = v2835;

    // 0x1422242ed: mov r9, qword ptr [rbp - 0x100]
    r9 = v3286;

    // 0x1422242f4: imul r8, r9
    r8 = t231;

    // 0x1422242f8: mov r10, qword ptr [rbp - 0x110]
    r10 = v2997;

    // 0x1422242ff: sub r9, r10
    r9 = t232;

    // 0x142224302: mov rdx, r14
    rdx = v7745;

    // 0x142224305: or rdx, rdi
    rdx = v8143;

    // 0x142224308: or rax, rdx
    rax = v8145;

    // 0x14222430b: or rax, rsi
    rax = v8152;

    // 0x14222430e: imul rax, r9
    rax = t233;

    // 0x142224312: sub r8, r10
    r8 = t234;

    // 0x142224315: sub r8, rax
    r8 = t235;

    // 0x142224318: add rax, r10
    rax = t236;

    // 0x14222431b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7921;

    // 0x142224323: add r8, rax
    r8 = v8186;

    // 0x14222432b: mov r8, r13
    r8 = v5990;

    // 0x142224332: mov rax, r10
    rax = v8133;

    // 0x142224343: add r9, qword ptr [rbp - 0x108]
    r9 = v3052;

    // 0x142224354: imul r10, rax
    r10 = t237;

    // 0x142224366: add rax, r10
    rax = v8243;

    // 0x142224369: or rdx, qword ptr [rbp - 0x10]
    rdx = t238;

    // 0x14222436d: mov r8, rdx
    r8 = v8261;

    // 0x142224370: or r8, rdi
    r8 = v8268;

    // 0x142224373: or r8, rsi
    r8 = v8270;

    // 0x142224376: imul rax, r8
    rax = t239;

    // 0x14222437a: add rax, r9
    rax = t240;

    // 0x142224387: mov r11, qword ptr [rbp - 0x90]
    r11 = v3338;

    // 0x14222439c: add r8, r9
    r8 = v8304;

    // 0x1422243a3: or rdx, rsi
    rdx = v8261;

    // 0x1422243b0: sub r10, r8
    r10 = v8325;

    // 0x1422243b3: lea r9, [r10 + r11]
    r9 = v8327;

    // 0x1422243b7: imul r9, rdx
    r9 = t241;

    // 0x1422243c9: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5251;

    // 0x1422243d0: add r11, r10
    r11 = v8327;

    // 0x1422243d3: add rdx, r10
    rdx = v8327;

    // 0x1422243d6: sub r11, r9
    r11 = t242;

    // 0x1422243d9: sub rdx, r9
    rdx = t243;

    // 0x1422243dc: add r9, r8
    r9 = v8337;

    // 0x1422243e3: sub rdx, r11
    rdx = v8373;

    // 0x1422243e6: add r9, r11
    r9 = v8381;

    // 0x1422243f3: add r10, r9
    r10 = t244;

    // 0x1422243fa: add r10, rdx
    r10 = v8411;

    // 0x1422243fd: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3364;

    // 0x142224404: mov r9, qword ptr [rbp - 0x60]
    r9 = v5663;

    // 0x142224408: sub r9, rdx
    r9 = v8433;

    // 0x14222440b: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3351;

    // 0x142224412: mov r11, qword ptr [rbp - 0x58]
    r11 = v5682;

    // 0x142224416: sbb r11, rbx
    r11 = v8445;

    // 0x142224429: mov r8, r9
    r8 = v8470;

    // 0x14222442c: mov r15, r9
    r15 = v8470;

    // 0x14222442f: add r8, rdx
    r8 = v8431;

    // 0x142224432: mov r9, r11
    r9 = v8466;

    // 0x142224435: mov r14, r11
    r14 = v8466;

    // 0x142224451: mov rax, rdx
    rax = v8431;

    // 0x142224461: add rdx, r10
    rdx = v8511;

    // 0x142224464: mov r10, rbx
    r10 = v8443;

    // 0x14222446b: add r10, rdx
    r10 = v8524;

    // 0x14222446e: sub rax, r15
    rax = v8519;

    // 0x142224471: sbb r10, r14
    r10 = v8538;

    // 0x142224474: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7993;

    // 0x142224480: add rax, r8
    rax = v8478;

    // 0x1422244a4: mov r8, r13
    r8 = v5990;

    // 0x1422244a7: mov r9, qword ptr [rbp - 0x128]
    r9 = v3377;

    // 0x1422244ce: sub rdi, r9
    rdi = t245;

    // 0x1422244db: add r8, rdi
    r8 = t246;

    // 0x1422244de: add rax, r9
    rax = v8621;

    // 0x1422244e1: add r8, rdx
    r8 = v8649;

    // 0x1422244e4: imul r8, qword ptr [rbp - 0x10]
    r8 = v8665;

    // 0x1422244e9: add rax, r8
    rax = t247;

    // 0x1422244ec: sub rdx, r8
    rdx = t248;

    // 0x1422244ef: mov r8, r9
    r8 = v8621;

    // 0x1422244fc: imul r8, rdi
    r8 = t249;

    // 0x142224500: add r8, rdx
    r8 = t250;

    // 0x142224503: mov rdi, rdx
    rdi = v8685;

    // 0x142224506: mov r14, qword ptr [rbp - 0x28]
    r14 = v6399;

    // 0x14222450a: imul rdx, r14
    rdx = t251;

    // 0x14222450e: add rax, rdx
    rax = t252;

    // 0x142224511: sub rdi, rdx
    rdi = t253;

    // 0x142224514: sub r8, rdx
    r8 = t254;

    // 0x142224521: add rdx, rdi
    rdx = t255;

    // 0x142224524: mov r11, qword ptr [rbp - 0x50]
    r11 = v6683;

    // 0x14222452c: add rax, rdx
    rax = v8717;

    // 0x14222452f: sub r8, rdx
    r8 = v8733;

    // 0x142224532: sub rdi, rdx
    rdi = v8725;

    // 0x142224535: mov rbx, rsi
    rbx = v7893;

    // 0x14222453c: add rax, r8
    rax = v8757;

    // 0x14222453f: sub rdi, r8
    rdi = v8773;

    // 0x142224547: add rdi, rax
    rdi = v8787;

    // 0x142224552: mov r9, qword ptr [rbp - 0x130]
    r9 = v3390;

    // 0x142224559: mov rax, r9
    rax = v8826;

    // 0x14222457b: mov r8, qword ptr [rbp - 0x138]
    r8 = v3403;

    // 0x14222458a: add rdi, rdx
    rdi = v8843;

    // 0x14222458d: add rdi, rsi
    rdi = v8836;

    // 0x142224590: add rax, r9
    rax = v8826;

    // 0x1422245b0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3234;

    // 0x1422245d8: sub rsi, rax
    rsi = v8913;

    // 0x1422245ec: mov r8, qword ptr [rbp - 0x80]
    r8 = v6861;

    // 0x1422245f0: add r8, rsi
    r8 = t256;

    // 0x1422245f3: sub r8, rdi
    r8 = v8971;

    // 0x1422245f6: mov r9, r8
    r9 = v8979;

    // 0x142224603: add r8, r9
    r8 = t257;

    // 0x14222460a: mov r15, rbx
    r15 = v8781;

    // 0x14222460d: add r8, rdi
    r8 = v8965;

    // 0x142224610: sub rsi, r8
    rsi = v8947;

    // 0x142224620: add r8, rax
    r8 = v8923;

    // 0x142224623: mov r10, qword ptr [rbp - 0x48]
    r10 = v7049;

    // 0x14222462b: add r8, rdi
    r8 = v9041;

    // 0x142224638: sub rax, r8
    rax = v9053;

    // 0x142224645: add rsi, r8
    rsi = v9063;

    // 0x142224648: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7431;

    // 0x142224650: add rsi, rax
    rsi = v9065;

    // 0x14222466d: add rax, rcx
    rax = v9110;

    // 0x1422246a8: add r9, qword ptr [rbp - 0x140]
    r9 = v3325;

    // 0x1422246c7: add rax, r13
    rax = v9185;

    // 0x1422246ca: imul rax, qword ptr [rbp - 0x10]
    rax = v9187;

    // 0x1422246df: imul rcx, r14
    rcx = t258;

    // 0x1422246e3: sub r13, rcx
    r13 = t259;

    // 0x1422246f0: add rdx, r13
    rdx = t260;

    // 0x1422246f3: add rdx, 0x7d860
    rdx = t261;

    // 0x1422246fe: sub r13, rdx
    r13 = v9221;

    // 0x14222470b: add rsi, r13
    rsi = t262;

    // 0x142224712: sub r13, rsi
    r13 = v9251;

    // 0x14222471f: add rdi, r13
    rdi = t263;

    // 0x142224726: sub r13, rdi
    r13 = v9273;

    // 0x142224733: add r8, r13
    r8 = t264;

    // 0x14222473d: add rax, rcx
    rax = t265;

    // 0x142224740: add rax, rdx
    rax = v9325;

    // 0x142224743: add rax, rsi
    rax = v9333;

    // 0x142224746: add rax, rdi
    rax = v9341;

    // 0x142224749: add rax, r8
    rax = v9349;

    // 0x142224756: add rcx, rax
    rcx = t266;

    // 0x142224759: add rcx, qword ptr [rbp - 0x38]
    rcx = t267;

    // 0x142224764: pop rbp
    rbp = v2057;

    // 0x1403bb0f5: mov rsp, r12
    rsp = v7951;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7943;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8200;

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
    rsi = v8288;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8423;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8807;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bb105: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t268;
    *(uint8_t*)0x7fff001fee4e = t269;
    *(uint8_t*)0x7fff001fee4d = t270;
    *(uint8_t*)0x7fff001fee4c = t271;
    *(uint8_t*)0x7fff001fee4b = t272;
    *(uint8_t*)0x7fff001fee4a = t273;
    *(uint8_t*)0x7fff001fee49 = t274;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t275;
    *(uint8_t*)0x7fff001fee76 = t276;
    *(uint8_t*)0x7fff001fee75 = t277;
    *(uint8_t*)0x7fff001fee74 = t278;
    *(uint8_t*)0x7fff001fee73 = t279;
    *(uint8_t*)0x7fff001fee72 = t280;
    *(uint8_t*)0x7fff001fee71 = t281;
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
    *(uint8_t*)0x7fff001fee97 = t282;
    *(uint8_t*)0x7fff001fee96 = t283;
    *(uint8_t*)0x7fff001fee95 = t284;
    *(uint8_t*)0x7fff001fee94 = t285;
    *(uint8_t*)0x7fff001fee93 = t286;
    *(uint8_t*)0x7fff001fee92 = t287;
    *(uint8_t*)0x7fff001fee91 = t288;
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
    *(uint8_t*)0x7fff001feecf = t289;
    *(uint8_t*)0x7fff001feece = t290;
    *(uint8_t*)0x7fff001feecd = t291;
    *(uint8_t*)0x7fff001feecc = t292;
    *(uint8_t*)0x7fff001feecb = t293;
    *(uint8_t*)0x7fff001feeca = t294;
    *(uint8_t*)0x7fff001feec9 = t295;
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
    *(uint8_t*)0x7fff001fee27 = t296;
    *(uint8_t*)0x7fff001fee26 = t297;
    *(uint8_t*)0x7fff001fee25 = t298;
    *(uint8_t*)0x7fff001fee24 = t299;
    *(uint8_t*)0x7fff001fee23 = t300;
    *(uint8_t*)0x7fff001fee22 = t301;
    *(uint8_t*)0x7fff001fee21 = t302;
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
    *(uint8_t*)0x7fff001fef2f = t303;
    *(uint8_t*)0x7fff001fef2e = t304;
    *(uint8_t*)0x7fff001fef2d = t305;
    *(uint8_t*)0x7fff001fef2c = t306;
    *(uint8_t*)0x7fff001fef2b = t307;
    *(uint8_t*)0x7fff001fef2a = t308;
    *(uint8_t*)0x7fff001fef29 = t309;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t310;
    *(uint8_t*)0x7fff001fef3e = t311;
    *(uint8_t*)0x7fff001fef3d = t312;
    *(uint8_t*)0x7fff001fef3c = t313;
    *(uint8_t*)0x7fff001fef3b = t314;
    *(uint8_t*)0x7fff001fef3a = t315;
    *(uint8_t*)0x7fff001fef39 = t316;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t317;
    *(uint8_t*)0x7fff001fef46 = t318;
    *(uint8_t*)0x7fff001fef45 = t319;
    *(uint8_t*)0x7fff001fef44 = t320;
    *(uint8_t*)0x7fff001fef43 = t321;
    *(uint8_t*)0x7fff001fef42 = t322;
    *(uint8_t*)0x7fff001fef41 = t323;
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
    *(uint8_t*)0x7fff001fef67 = t324;
    *(uint8_t*)0x7fff001fef66 = t325;
    *(uint8_t*)0x7fff001fef65 = t326;
    *(uint8_t*)0x7fff001fef64 = t327;
    *(uint8_t*)0x7fff001fef63 = t328;
    *(uint8_t*)0x7fff001fef62 = t329;
    *(uint8_t*)0x7fff001fef61 = t330;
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
    *(uint8_t*)0x7fff001fef97 = t331;
    *(uint8_t*)0x7fff001fef96 = t332;
    *(uint8_t*)0x7fff001fef95 = t333;
    *(uint8_t*)0x7fff001fef94 = t334;
    *(uint8_t*)0x7fff001fef93 = t335;
    *(uint8_t*)0x7fff001fef92 = t336;
    *(uint8_t*)0x7fff001fef91 = t337;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t338;
    *(uint8_t*)0x7fff001fef9e = t339;
    *(uint8_t*)0x7fff001fef9d = t340;
    *(uint8_t*)0x7fff001fef9c = t341;
    *(uint8_t*)0x7fff001fef9b = t342;
    *(uint8_t*)0x7fff001fef9a = t343;
    *(uint8_t*)0x7fff001fef99 = t344;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t345;
    *(uint8_t*)0x7fff001fefb6 = t346;
    *(uint8_t*)0x7fff001fefb5 = t347;
    *(uint8_t*)0x7fff001fefb4 = t348;
    *(uint8_t*)0x7fff001fefb3 = t349;
    *(uint8_t*)0x7fff001fefb2 = t350;
    *(uint8_t*)0x7fff001fefb1 = t351;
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

    // 0x14041d4eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b53841: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b53852: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14222323d: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142223250: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14222325c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x86;
    *(uint8_t*)0x7fff001fedce = 0x24;
    *(uint8_t*)0x7fff001fedcd = 0x3b;
    *(uint8_t*)0x7fff001fedcc = 0x1b;
    *(uint8_t*)0x7fff001fedcb = 0xea;
    *(uint8_t*)0x7fff001fedca = 0xb1;
    *(uint8_t*)0x7fff001fedc9 = 0x1e;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x14222326c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x223ed0f3d583b5eb;

    // 0x142223272: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2835;

    // 0x142223285: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xec381eea71935cbc;

    // 0x14222328b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x14222329b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x223ed0f3d583b5ec;

    // 0x1422232ae: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xec381eea71935cbb;

    // 0x1422232c0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9d2061dd86b15eec;

    // 0x1422232ca: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2928;

    // 0x1422232eb: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2958;

    // 0x14222330a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t352;
    *(uint8_t*)0x7fff001fed26 = t353;
    *(uint8_t*)0x7fff001fed25 = t354;
    *(uint8_t*)0x7fff001fed24 = t355;
    *(uint8_t*)0x7fff001fed23 = t356;
    *(uint8_t*)0x7fff001fed22 = t357;
    *(uint8_t*)0x7fff001fed21 = t358;
    *(uint64_t*)0x7fff001fed20 = v2997;

    // 0x142223317: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3017;

    // 0x142223338: mov ebx, edi
    *(bytes<0>*)<sym> = t359;

    // 0x14222333a: and ebx, ecx
    *(bytes<0>*)<sym> = t360;

    // 0x142223344: lea edx, [r8 + rdi]
    *(bytes<0>*)<sym> = t361;

    // 0x142223348: and edx, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x142223350: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t363;
    *(uint8_t*)0x7fff001fedd6 = t364;
    *(uint8_t*)0x7fff001fedd5 = t365;
    *(uint8_t*)0x7fff001fedd4 = t366;
    *(uint8_t*)0x7fff001fedd3 = t367;
    *(uint8_t*)0x7fff001fedd2 = t368;
    *(uint8_t*)0x7fff001fedd1 = t369;
    *(uint64_t*)0x7fff001fedd0 = v3069;

    // 0x14222335e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t370;
    *(uint8_t*)0x7fff001fed2e = t371;
    *(uint8_t*)0x7fff001fed2d = t372;
    *(uint8_t*)0x7fff001fed2c = t373;
    *(uint8_t*)0x7fff001fed2b = t374;
    *(uint8_t*)0x7fff001fed2a = t375;
    *(uint8_t*)0x7fff001fed29 = t376;
    *(uint64_t*)0x7fff001fed28 = v3052;

    // 0x142223369: mov r11d, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x14222336c: and r11d, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x142223371: cmp ebx, edx
    *(bytes<0>*)<sym> = t379;

    // 0x142223377: add esi, edi
    *(bytes<0>*)<sym> = t380;

    // 0x142223379: add r8d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x14222337c: and ecx, r8d
    *(bytes<0>*)<sym> = t382;

    // 0x142223391: add r10d, r8d
    *(bytes<0>*)<sym> = t383;

    // 0x142223396: cmp r11d, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x14222339d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x50;
    *(uint8_t*)0x7fff001fed86 = 0x32;
    *(uint8_t*)0x7fff001fed85 = 0xfb;
    *(uint8_t*)0x7fff001fed84 = 0x77;
    *(uint8_t*)0x7fff001fed83 = 0x30;
    *(uint8_t*)0x7fff001fed82 = 0x37;
    *(uint8_t*)0x7fff001fed81 = 0xc6;
    *(uint64_t*)0x7fff001fed80 = v3234;

    // 0x1422233a9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t385;
    *(uint8_t*)0x7fff001fed9e = t386;
    *(uint8_t*)0x7fff001fed9d = t387;
    *(uint8_t*)0x7fff001fed9c = t388;
    *(uint8_t*)0x7fff001fed9b = t389;
    *(uint8_t*)0x7fff001fed9a = t390;
    *(uint8_t*)0x7fff001fed99 = t391;
    *(uint64_t*)0x7fff001fed98 = v3247;

    // 0x1422233b5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3260;

    // 0x1422233c1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3273;

    // 0x1422233cd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t392;
    *(uint8_t*)0x7fff001fed36 = t393;
    *(uint8_t*)0x7fff001fed35 = t394;
    *(uint8_t*)0x7fff001fed34 = t395;
    *(uint8_t*)0x7fff001fed33 = t396;
    *(uint8_t*)0x7fff001fed32 = t397;
    *(uint8_t*)0x7fff001fed31 = t398;
    *(uint64_t*)0x7fff001fed30 = v3286;

    // 0x1422233d9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3299;

    // 0x1422233e2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t399;
    *(uint8_t*)0x7fff001fede6 = t400;
    *(uint8_t*)0x7fff001fede5 = t401;
    *(uint8_t*)0x7fff001fede4 = t402;
    *(uint8_t*)0x7fff001fede3 = t403;
    *(uint8_t*)0x7fff001fede2 = t404;
    *(uint8_t*)0x7fff001fede1 = t405;
    *(uint64_t*)0x7fff001fede0 = v3312;

    // 0x1422233ee: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3325;

    // 0x1422233fd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3338;

    // 0x14222340c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3351;

    // 0x14222341b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3364;

    // 0x14222342a: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t406;
    *(uint8_t*)0x7fff001fed0e = t407;
    *(uint8_t*)0x7fff001fed0d = t408;
    *(uint8_t*)0x7fff001fed0c = t409;
    *(uint8_t*)0x7fff001fed0b = t410;
    *(uint8_t*)0x7fff001fed0a = t411;
    *(uint8_t*)0x7fff001fed09 = t412;
    *(uint64_t*)0x7fff001fed08 = v3377;

    // 0x142223439: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3390;

    // 0x142223448: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3403;

    // 0x142223462: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t413;

    // 0x14222346b: and eax, edi
    *(bytes<0>*)<sym> = t414;

    // 0x14222346d: or eax, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x14222346f: add eax, r10d
    *(bytes<0>*)<sym> = t416;

    // 0x14222348f: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2897;

    // 0x1422234b3: lea r8d, [r9 + r10]
    *(bytes<0>*)<sym> = t417;

    // 0x1422234b7: and r8d, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x1422234ba: lea r11d, [r9 + r10]
    *(bytes<0>*)<sym> = t417;

    // 0x1422234be: add r11d, 0x70
    *(bytes<0>*)<sym> = t419;

    // 0x1422234c2: and r11d, ebx
    *(bytes<0>*)<sym> = t420;

    // 0x1422234cc: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1422234dc: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t421;
    *(uint8_t*)0x7fff001fedae = t422;
    *(uint8_t*)0x7fff001fedad = t423;
    *(uint8_t*)0x7fff001fedac = t424;
    *(uint8_t*)0x7fff001fedab = t425;
    *(uint8_t*)0x7fff001fedaa = t426;
    *(uint8_t*)0x7fff001feda9 = t427;
    *(uint64_t*)0x7fff001feda8 = v3528;

    // 0x1422234e7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t428;
    *(uint8_t*)0x7fff001fedde = t429;
    *(uint8_t*)0x7fff001feddd = t430;
    *(uint8_t*)0x7fff001feddc = t431;
    *(uint8_t*)0x7fff001feddb = t432;
    *(uint8_t*)0x7fff001fedda = t433;
    *(uint8_t*)0x7fff001fedd9 = t434;
    *(uint64_t*)0x7fff001fedd8 = v3605;

    // 0x1422234ee: cmp edi, r8d
    *(bytes<0>*)<sym> = t435;

    // 0x1422234f5: lea edi, [r14 + r15]
    *(bytes<0>*)<sym> = t436;

    // 0x1422234fe: and r8d, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x142223504: cmp r11d, 0x70
    *(bytes<0>*)<sym> = t438;

    // 0x14222350c: add ecx, r15d
    *(bytes<0>*)<sym> = t439;

    // 0x142223521: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t440;
    *(uint8_t*)0x7fff001fedee = t441;
    *(uint8_t*)0x7fff001feded = t442;
    *(uint8_t*)0x7fff001fedec = t443;
    *(uint8_t*)0x7fff001fedeb = t444;
    *(uint8_t*)0x7fff001fedea = t445;
    *(uint8_t*)0x7fff001fede9 = t446;
    *(uint64_t*)0x7fff001fede8 = v3710;

    // 0x142223525: add r9d, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x14222352a: cmp r12d, r8d
    *(bytes<0>*)<sym> = t448;

    // 0x142223533: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t437;

    // 0x14222353d: and r8d, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x142223540: or r8d, edx
    *(bytes<0>*)<sym> = t450;

    // 0x142223545: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t451;

    // 0x14222354e: and edx, r15d
    *(bytes<0>*)<sym> = t452;

    // 0x142223551: add edx, r9d
    *(bytes<0>*)<sym> = t453;

    // 0x142223554: add edx, r8d
    *(bytes<0>*)<sym> = t454;

    // 0x1422235e9: cmp r14b, al
    *(bytes<0>*)<sym> = 0xe6;

    // 0x142223622: cmp al, dl
    *(bytes<0>*)<sym> = 0x19;

    // 0x142223628: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1422238f6: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5000;

    // 0x1422239b8: lea r8d, [rsi + rax]
    *(bytes<0>*)<sym> = t455;

    // 0x1422239bc: and r8d, r9d
    *(bytes<0>*)<sym> = t456;

    // 0x1422239bf: add eax, esi
    *(bytes<0>*)<sym> = t455;

    // 0x1422239c1: add eax, 0x70
    *(bytes<0>*)<sym> = t457;

    // 0x1422239c4: and eax, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x1422239de: cmp ebx, r8d
    *(bytes<0>*)<sym> = t459;

    // 0x1422239ee: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5251;

    // 0x1422239f6: add r9d, edx
    *(bytes<0>*)<sym> = t460;

    // 0x1422239fd: and ecx, r13d
    *(bytes<0>*)<sym> = t461;

    // 0x142223a00: cmp eax, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x142223a03: adc edi, r9d
    *(bytes<0>*)<sym> = t463;

    // 0x142223a06: and r13d, edi
    *(bytes<0>*)<sym> = t464;

    // 0x142223a13: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5251;

    // 0x142223a1e: cmp r13d, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x142223a21: adc edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t466;

    // 0x142223a26: cmp esi, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x142223a2d: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t461;

    // 0x142223a37: and ecx, edx
    *(bytes<0>*)<sym> = t468;

    // 0x142223a39: or ecx, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x142223a3b: add ecx, edi
    *(bytes<0>*)<sym> = t470;

    // 0x142223a75: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t471;
    *(uint8_t*)0x7fff001fed5e = t472;
    *(uint8_t*)0x7fff001fed5d = t473;
    *(uint8_t*)0x7fff001fed5c = t474;
    *(uint8_t*)0x7fff001fed5b = t475;
    *(uint8_t*)0x7fff001fed5a = t476;
    *(uint8_t*)0x7fff001fed59 = t477;
    *(uint64_t*)0x7fff001fed58 = v5497;

    // 0x142223a7c: lea edx, [r15 + rdi]
    *(bytes<0>*)<sym> = t478;

    // 0x142223a8c: mov esi, edi
    *(bytes<0>*)<sym> = t478;

    // 0x142223a9d: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142223aa7: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142223abe: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5630;

    // 0x142223ade: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x96;
    *(uint8_t*)0x7fff001fedd6 = 0xc4;
    *(uint8_t*)0x7fff001fedd5 = 0xfd;
    *(uint8_t*)0x7fff001fedd4 = 0xc7;
    *(uint8_t*)0x7fff001fedd3 = 0x88;
    *(uint8_t*)0x7fff001fedd2 = 0x28;
    *(uint8_t*)0x7fff001fedd1 = 0x9a;
    *(uint64_t*)0x7fff001fedd0 = v5663;

    // 0x142223ae6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v5682;

    // 0x142223bdc: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb3c1c0ee88c0bae;

    // 0x142223ce6: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6270;

    // 0x142223cf4: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6289;

    // 0x142223d1a: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v6325;

    // 0x142223d4f: and r9d, r12d
    *(bytes<0>*)<sym> = t479;

    // 0x142223d55: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t480;
    *(uint8_t*)0x7fff001fee0e = t481;
    *(uint8_t*)0x7fff001fee0d = t482;
    *(uint8_t*)0x7fff001fee0c = t483;
    *(uint8_t*)0x7fff001fee0b = t484;
    *(uint8_t*)0x7fff001fee0a = t485;
    *(uint8_t*)0x7fff001fee09 = t486;
    *(uint64_t*)0x7fff001fee08 = v6399;

    // 0x142223e43: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6683;

    // 0x142223e8d: cmp r15, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x142223ea1: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6790;

    // 0x142223ed7: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t488;
    *(uint8_t*)0x7fff001fedb6 = t489;
    *(uint8_t*)0x7fff001fedb5 = t490;
    *(uint8_t*)0x7fff001fedb4 = t491;
    *(uint8_t*)0x7fff001fedb3 = t492;
    *(uint8_t*)0x7fff001fedb2 = t493;
    *(uint8_t*)0x7fff001fedb1 = t494;
    *(uint64_t*)0x7fff001fedb0 = v6861;

    // 0x142223ef7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6903;

    // 0x142223f77: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7049;

    // 0x142223f8c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2ff38450fc94c87c;

    // 0x142223fd0: movups xmmword ptr [r10 + rcx], xmm0
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint8_t*)0x7fff001fed78 = 0xff;
    *(uint8_t*)0x7fff001fed77 = 0x96;
    *(uint8_t*)0x7fff001fed76 = 0xc4;
    *(uint8_t*)0x7fff001fed75 = 0xfd;
    *(uint8_t*)0x7fff001fed74 = 0xc7;
    *(uint8_t*)0x7fff001fed73 = 0x88;
    *(uint8_t*)0x7fff001fed72 = 0x28;
    *(uint8_t*)0x7fff001fed71 = 0x9a;
    *(uint128_t*)0x7fff001fed70 = 0xffffffffffffffff96c4fdc788289a5a;

    // 0x142223fe9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa39a1f10b2fe647d;

    // 0x142223ff0: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14222402d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x90dd99d408ca1331;

    // 0x142224063: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x68;
    *(uint8_t*)0x7fff001fedbe = 0x4;
    *(uint8_t*)0x7fff001fedbd = 0x89;
    *(uint8_t*)0x7fff001fedbc = 0x17;
    *(uint8_t*)0x7fff001fedbb = 0x62;
    *(uint8_t*)0x7fff001fedba = 0x53;
    *(uint8_t*)0x7fff001fedb9 = 0x4f;
    *(uint64_t*)0x7fff001fedb8 = v7311;

    // 0x1422240ab: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7431;

    // 0x1422240c3: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t495;
    *(uint8_t*)0x7fff001fedfe = t496;
    *(uint8_t*)0x7fff001fedfd = t497;
    *(uint8_t*)0x7fff001fedfc = t498;
    *(uint8_t*)0x7fff001fedfb = t499;
    *(uint8_t*)0x7fff001fedfa = t500;
    *(uint8_t*)0x7fff001fedf9 = t501;
    *(uint64_t*)0x7fff001fedf8 = v7463;

    // 0x1422240dc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7486;

    // 0x142224140: shr eax, cl
    *(bytes<0>*)<sym> = t502;

    // 0x14222424a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7921;

    // 0x142224260: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v7953;

    // 0x142224264: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v7943;

    // 0x142224278: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7993;

    // 0x1422242c6: mov qword ptr [r12 + 0x18], r9
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8075;

    // 0x1422242cb: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8067;

    // 0x142224326: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
    *(uint64_t*)0x7fff001fee70 = v8200;

    // 0x142224419: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t524;
    *(uint8_t*)0x7fff001feece = t525;
    *(uint8_t*)0x7fff001feecd = t526;
    *(uint8_t*)0x7fff001feecc = t527;
    *(uint8_t*)0x7fff001feecb = t528;
    *(uint8_t*)0x7fff001feeca = t529;
    *(uint8_t*)0x7fff001feec9 = t530;
    *(uint64_t*)0x7fff001feec8 = v8288;

    // 0x14222443b: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
    *(uint64_t*)0x7fff001fef30 = v8423;

    // 0x142224486: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8580;

    // 0x14222448e: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8572;

    // 0x14222454a: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t538;
    *(uint8_t*)0x7fff001fefb6 = t539;
    *(uint8_t*)0x7fff001fefb5 = t540;
    *(uint8_t*)0x7fff001fefb4 = t541;
    *(uint8_t*)0x7fff001fefb3 = t542;
    *(uint8_t*)0x7fff001fefb2 = t543;
    *(uint8_t*)0x7fff001fefb1 = t544;
    *(uint64_t*)0x7fff001fefb0 = v8807;

    // 0x142224596: mov qword ptr [r12 + 0x180], rdi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8881;

    // 0x14222459e: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8873;

    // 0x142224653: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xb1;
    *(uint8_t*)0x7fff001fefde = 0xd2;
    *(uint8_t*)0x7fff001fefdd = 0xed;
    *(uint8_t*)0x7fff001fefdc = 0xb3;
    *(uint8_t*)0x7fff001fefdb = 0xb9;
    *(uint8_t*)0x7fff001fefda = 0x6e;
    *(uint8_t*)0x7fff001fefd9 = 0x6f;
    *(uint64_t*)0x7fff001fefd8 = v9079;

    // 0x142224670: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xdc;
    *(uint8_t*)0x7fff001fefe6 = 0xe3;
    *(uint8_t*)0x7fff001fefe5 = 0x4e;
    *(uint8_t*)0x7fff001fefe4 = 0x73;
    *(uint8_t*)0x7fff001fefe3 = 0xb4;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0x60;
    *(uint64_t*)0x7fff001fefe0 = v9112;

    // 0x142224682: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x8f;
    *(uint8_t*)0x7fff001fefee = 0xf7;
    *(uint8_t*)0x7fff001fefed = 0x70;
    *(uint8_t*)0x7fff001fefec = 0xa4;
    *(uint8_t*)0x7fff001fefeb = 0x34;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xe3;
    *(uint64_t*)0x7fff001fefe8 = v9131;

    // 0x14222468a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x22;
    *(uint8_t*)0x7fff001feff6 = 0xb9;
    *(uint8_t*)0x7fff001feff5 = 0x6f;
    *(uint8_t*)0x7fff001feff4 = 0x99;
    *(uint8_t*)0x7fff001feff3 = 0x37;
    *(uint8_t*)0x7fff001feff2 = 0xbe;
    *(uint8_t*)0x7fff001feff1 = 0x16;
    *(uint64_t*)0x7fff001feff0 = v8939;

    // 0x1403bb0f8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x1403bb0fd;

    // 0x1403bb105: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1403bb109;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;
```
