# Devirtualized pseudocode — chain driver_1403c5541

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c5541` |
| seed | `0xe859ecb39e8ad240` |
| insns_emulated | `3631` |
| expected_insns | `1109` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25900` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1081 |
| raw mem_writes | 6098 |
| stmts after lifting | 2417 |
| constant-only writes before fold | 1371 |
| constant-only writes after fold  | 1371 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 739 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25902
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3536 >> 0x25)
    t3 = (v3600 & v3598)
    t4 = (v3611 & v3609)
    t5 = (v3716 >> 0x26)
    t6 = (v3683 & v3598)
    t7 = (v3746 >> 0x27)
    t8 = zext<?>(v3763)
    t9 = (v3685 & v3598)
   t10 = (v3787 << 0x27)
   t11 = (v3795 | v3772)
   t12 = (v3860 + v3802)
   t13 = (v3937 & v3922)
   t14 = (v3924 >> 0x16)
   t15 = (v3968 & v3922)
   t16 = zext<?>(v4099)
   t17 = zext<?>(v4155)
   t18 = zext<?>(v4158)
   t19 = zext<?>(v4166)
   t20 = zext<?>(v4174)
   t21 = (v4182 >> 0x1e)
   t22 = zext<?>(v4191)
   t23 = zext<?>(v4194)
   t24 = zext<?>(v4226)
   t25 = (v4256 >> 0x2c)
   t26 = (v4564 >> 0x1d)
   t27 = (v4598 << 0x1e)
   t28 = (v4175 | v4608)
   t29 = (v4622 >> 0x3b)
   t30 = zext<?>(v4651)
   t31 = zext<?>(v4667)
   t32 = (v4562 >> 0x3c)
   t33 = concat(0x0, extract<7:0>(v4675))
   t34 = (v4801 & v4615)
   t35 = zext<?>(v4811)
   t36 = (v4812 << 0x3c)
   t37 = (v4803 | v4814)
   t38 = (v4861 + v4821)
   t39 = (v5285 ^ v5281)
   t40 = (v5287 * v5281)
   t41 = (v5298 >> 0x3c)
   t42 = (v5307 >> 0x20)
   t43 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
   t44 = (v5316 ^ v5294)
   t45 = (v5332 ^ v5330)
   t46 = (v5334 * v5330)
   t47 = (v5345 >> 0x3c)
   t48 = (v5354 >> 0x20)
   t49 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t50 = (v5323 * v5281)
   t51 = (v5363 ^ v5341)
   t52 = (v5374 * v5330)
   t53 = (v5370 ^ v5381)
   t54 = (v5394 ^ v5392)
   t55 = (v5398 * v5392)
   t56 = (v5409 >> 0x3c)
   t57 = (v5418 >> 0x20)
   t58 = (v5420 >> (zext<64>(extract<7:0>(v5411)) & 0x3f))
   t59 = (v5434 ^ v5385)
   t60 = (v5427 ^ v5405)
   t61 = (v5443 * v5392)
   t62 = (v5450 ^ v5381)
   t63 = (v5461 ^ v5454)
   t64 = (v5463 | v5436)
   t65 = concat(0x0, ((v5517 == 1) ? 0x1 : 0x0))
   t66 = (v5523 ^ v5521)
   t67 = (v5527 * v5521)
   t68 = (v5538 >> 0x3c)
   t69 = (v5547 >> 0x20)
   t70 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
   t71 = (v5556 ^ v5534)
   t72 = (v5563 * v5521)
   t73 = (v5570 ^ v5381)
   t74 = concat(0x0, ((v5605 == 1) ? 0x1 : 0x0))
   t75 = (v5615 ^ v5613)
   t76 = (v5617 * v5613)
   t77 = (v5628 >> 0x3c)
   t78 = (v5637 >> 0x20)
   t79 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
   t80 = (v5646 ^ v5624)
   t81 = (v5671 * v5613)
   t82 = (v5678 ^ v5381)
   t83 = (v5718 + v5710)
   t84 = (v6967 - v6969)
   t85 = (v6983 - v6969)
   t86 = (v7098 & v7096)
   t87 = (v7086 & v7096)
   t88 = (v7114 >> 0x2a)
   t89 = zext<?>(v7134)
   t90 = zext<?>(v7150)
   t91 = zext<?>(v7174)
   t92 = (v7175 << 0x2a)
   t93 = zext<?>(v7229)
   t94 = zext<?>(v7237)
   t95 = (v7258 - v7207)
   t96 = zext<?>(v7330)
   t97 = (v7345 >> 0x1a)
   t98 = zext<?>(v7376)
   t99 = zext<?>(v7379)
  t100 = concat(0x0, (((~(v7396) & ~(v7400)) == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v7421)
  t103 = zext<?>(v7432)
  t104 = zext<?>(v7440)
  t105 = zext<?>(v7449)
  t106 = zext<?>(v7458)
  t107 = (v7450 << 0x1a)
  t108 = (v7487 >> 0x34)
  t109 = zext<?>(v7498)
  t110 = concat(0x0, (((~(v7515) & ~(v7519)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7523)
  t112 = concat(0x0, ((v7544 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v7548)
  t114 = zext<?>(v7556)
  t115 = concat(0x0, (((~(v7573) & ~(v7577)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v7620)
  t117 = zext<?>(v7629)
  t118 = concat(0x0, ((v7650 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7654)
  t120 = zext<?>(v7662)
  t121 = zext<?>(v7670)
  t122 = zext<?>(v7679)
  t123 = zext<?>(v7688)
  t124 = zext<?>(v7697)
  t125 = (v7706 & v7473)
  t126 = (v7698 << 0x34)
  t127 = (v7708 - v7722)
  t128 = (v7734 + v7715)
  t129 = (v7809 * v7811)
  t130 = (v7930 * v7932)
  t131 = (v8151 - v7722)
  t132 = (v8352 + v5682)
  t133 = (v8691 * v8689)
  t134 = (v8697 >> 0x20)
  t135 = (v8706 >> 0x3c)
  t136 = (v8699 >> (zext<64>(extract<7:0>(v8708)) & 0x3f))
  t137 = (v8715 ^ v8693)
  t138 = (v8724 * v8689)
  t139 = (v8731 ^ v8685)
  t140 = (v8756 * v8735)
  t141 = -(v8758)
  t142 = (v8774 * v8735)
  t143 = (v8780 ^ v8685)
  t144 = (v8782 ^ v8776)
  t145 = (v8796 * v8735)
  t146 = (v8802 - v8798)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2054)
  t162 = extract<55:48>(v2054)
  t163 = extract<47:40>(v2054)
  t164 = extract<39:32>(v2054)
  t165 = extract<31:24>(v2054)
  t166 = extract<23:16>(v2054)
  t167 = extract<15:8>(v2054)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2051)
  t183 = extract<55:48>(v2051)
  t184 = extract<47:40>(v2051)
  t185 = extract<39:32>(v2051)
  t186 = extract<31:24>(v2051)
  t187 = extract<23:16>(v2051)
  t188 = extract<15:8>(v2051)
  t189 = extract<63:56>(v2053)
  t190 = extract<55:48>(v2053)
  t191 = extract<47:40>(v2053)
  t192 = extract<39:32>(v2053)
  t193 = extract<31:24>(v2053)
  t194 = extract<23:16>(v2053)
  t195 = extract<15:8>(v2053)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2403)
  t211 = extract<55:48>(v2403)
  t212 = extract<47:40>(v2403)
  t213 = extract<39:32>(v2403)
  t214 = extract<31:24>(v2403)
  t215 = extract<23:16>(v2403)
  t216 = extract<15:8>(v2403)
  t217 = extract<63:56>(v2059)
  t218 = extract<55:48>(v2059)
  t219 = extract<47:40>(v2059)
  t220 = extract<39:32>(v2059)
  t221 = extract<31:24>(v2059)
  t222 = extract<23:16>(v2059)
  t223 = extract<15:8>(v2059)
  t224 = extract<63:56>(v2049)
  t225 = extract<55:48>(v2049)
  t226 = extract<47:40>(v2049)
  t227 = extract<39:32>(v2049)
  t228 = extract<31:24>(v2049)
  t229 = extract<23:16>(v2049)
  t230 = extract<15:8>(v2049)
  t231 = (v3739 - v3602)
  t232 = (extract<31:0>(v3748) + zext<?>(v3757))
  t233 = extract<63:56>(v3802)
  t234 = extract<55:48>(v3802)
  t235 = extract<47:40>(v3802)
  t236 = extract<39:32>(v3802)
  t237 = extract<31:24>(v3802)
  t238 = extract<23:16>(v3802)
  t239 = extract<15:8>(v3802)
  t240 = extract<63:56>(v3534)
  t241 = extract<55:48>(v3534)
  t242 = extract<47:40>(v3534)
  t243 = extract<39:32>(v3534)
  t244 = extract<31:24>(v3534)
  t245 = extract<23:16>(v3534)
  t246 = extract<15:8>(v3534)
  t247 = extract<31:0>(v3596)
  t248 = extract<63:56>(v3596)
  t249 = extract<55:48>(v3596)
  t250 = extract<47:40>(v3596)
  t251 = extract<39:32>(v3596)
  t252 = extract<31:24>(v3596)
  t253 = extract<23:16>(v3596)
  t254 = extract<15:8>(v3596)
  t255 = (v4155 & 0x3fffffff)
  t256 = (v4099 & 0x3fffffff)
  t257 = extract<31:0>(v4184)
  t258 = (v4191 & 0x3fffffff)
  t259 = extract<31:24>(v4194)
  t260 = extract<23:16>(v4194)
  t261 = extract<15:8>(v4194)
  t262 = extract<63:56>(v4350)
  t263 = extract<55:48>(v4350)
  t264 = extract<47:40>(v4350)
  t265 = extract<39:32>(v4350)
  t266 = extract<31:24>(v4350)
  t267 = extract<23:16>(v4350)
  t268 = extract<15:8>(v4350)
  t269 = extract<63:56>(v4363)
  t270 = extract<55:48>(v4363)
  t271 = extract<47:40>(v4363)
  t272 = extract<39:32>(v4363)
  t273 = extract<31:24>(v4363)
  t274 = extract<23:16>(v4363)
  t275 = extract<15:8>(v4363)
  t276 = extract<63:56>(v4376)
  t277 = extract<55:48>(v4376)
  t278 = extract<47:40>(v4376)
  t279 = extract<39:32>(v4376)
  t280 = extract<31:24>(v4376)
  t281 = extract<23:16>(v4376)
  t282 = extract<15:8>(v4376)
  t283 = extract<63:56>(v4389)
  t284 = extract<55:48>(v4389)
  t285 = extract<47:40>(v4389)
  t286 = extract<39:32>(v4389)
  t287 = extract<31:24>(v4389)
  t288 = extract<23:16>(v4389)
  t289 = extract<15:8>(v4389)
  t290 = extract<63:56>(v4402)
  t291 = extract<55:48>(v4402)
  t292 = extract<47:40>(v4402)
  t293 = extract<39:32>(v4402)
  t294 = extract<31:24>(v4402)
  t295 = extract<23:16>(v4402)
  t296 = extract<15:8>(v4402)
  t297 = extract<63:56>(v4415)
  t298 = extract<55:48>(v4415)
  t299 = extract<47:40>(v4415)
  t300 = extract<39:32>(v4415)
  t301 = extract<31:24>(v4415)
  t302 = extract<23:16>(v4415)
  t303 = extract<15:8>(v4415)
  t304 = extract<63:56>(v4428)
  t305 = extract<55:48>(v4428)
  t306 = extract<47:40>(v4428)
  t307 = extract<39:32>(v4428)
  t308 = extract<31:24>(v4428)
  t309 = extract<23:16>(v4428)
  t310 = extract<15:8>(v4428)
  t311 = (v4226 & 0x3fffffff)
  t312 = extract<7:0>(v4675)
  t313 = zext<?>(v4810)
  t314 = extract<63:56>(v4821)
  t315 = extract<55:48>(v4821)
  t316 = extract<47:40>(v4821)
  t317 = extract<39:32>(v4821)
  t318 = extract<31:24>(v4821)
  t319 = extract<23:16>(v4821)
  t320 = extract<15:8>(v4821)
  t321 = (v5583 - v5590)
  t322 = extract<63:56>(v5682)
  t323 = extract<55:48>(v5682)
  t324 = extract<47:40>(v5682)
  t325 = extract<39:32>(v5682)
  t326 = extract<31:24>(v5682)
  t327 = extract<23:16>(v5682)
  t328 = extract<15:8>(v5682)
  t329 = extract<31:0>(v7116)
  t330 = (v7107 - v7100)
  t331 = (extract<31:0>(v7116) + zext<?>(v7144))
  t332 = (v7150 - (v7134 + zext<?>(v7168)))
  t333 = extract<63:56>(v7207)
  t334 = extract<55:48>(v7207)
  t335 = extract<47:40>(v7207)
  t336 = extract<39:32>(v7207)
  t337 = extract<31:24>(v7207)
  t338 = extract<23:16>(v7207)
  t339 = extract<15:8>(v7207)
  t340 = extract<31:0>(v7075)
  t341 = extract<63:56>(v7260)
  t342 = extract<55:48>(v7260)
  t343 = extract<47:40>(v7260)
  t344 = extract<39:32>(v7260)
  t345 = extract<31:24>(v7260)
  t346 = extract<23:16>(v7260)
  t347 = extract<15:8>(v7260)
  t348 = (v7237 & 0x3ffffff)
  t349 = extract<31:0>(v7349)
  t350 = -(v7330)
  t351 = (v7376 + extract<31:0>(v7402))
  t352 = (v7421 & 0x3ffffff)
  t353 = (v7421 - v7379)
  t354 = (v7440 - extract<31:0>(v7419))
  t355 = (0x3ffffff & v7449)
  t356 = extract<31:0>(v7489)
  t357 = -(v7432)
  t358 = (extract<31:0>(v7349) + extract<31:0>(v7402))
  t359 = (v7523 & 0x3ffffff)
  t360 = (extract<31:0>(v7546) & extract<31:0>(v7402))
  t361 = (v7548 | extract<31:0>(v7521))
  t362 = (v7458 - v7432)
  t363 = extract<63:56>(v7065)
  t364 = extract<55:48>(v7065)
  t365 = extract<47:40>(v7065)
  t366 = extract<39:32>(v7065)
  t367 = extract<31:24>(v7065)
  t368 = extract<23:16>(v7065)
  t369 = extract<15:8>(v7065)
  t370 = (v7379 + extract<31:0>(v7419))
  t371 = -(v7620)
  t372 = (v7629 & 0x3ffffff)
  t373 = (extract<31:0>(v7652) & extract<31:0>(v7419))
  t374 = (v7654 | extract<31:0>(v7605))
  t375 = (v7662 + v7498)
  t376 = (v7679 + v7556)
  t377 = (v7688 - v7670)
  t378 = extract<63:56>(v7790)
  t379 = extract<55:48>(v7790)
  t380 = extract<47:40>(v7790)
  t381 = extract<39:32>(v7790)
  t382 = extract<31:24>(v7790)
  t383 = extract<23:16>(v7790)
  t384 = extract<15:8>(v7790)
  t385 = extract<63:56>(v8188)
  t386 = extract<55:48>(v8188)
  t387 = extract<47:40>(v8188)
  t388 = extract<39:32>(v8188)
  t389 = extract<31:24>(v8188)
  t390 = extract<23:16>(v8188)
  t391 = extract<15:8>(v8188)
  t392 = extract<63:56>(v8360)
  t393 = extract<55:48>(v8360)
  t394 = extract<47:40>(v8360)
  t395 = extract<39:32>(v8360)
  t396 = extract<31:24>(v8360)
  t397 = extract<23:16>(v8360)
  t398 = extract<15:8>(v8360)
  t399 = extract<63:56>(v8563)
  t400 = extract<55:48>(v8563)
  t401 = extract<47:40>(v8563)
  t402 = extract<39:32>(v8563)
  t403 = extract<31:24>(v8563)
  t404 = extract<23:16>(v8563)
  t405 = extract<15:8>(v8563)
  t406 = extract<63:56>(v8571)
  t407 = extract<55:48>(v8571)
  t408 = extract<47:40>(v8571)
  t409 = extract<39:32>(v8571)
  t410 = extract<31:24>(v8571)
  t411 = extract<23:16>(v8571)
  t412 = extract<15:8>(v8571)
  t413 = extract<63:56>(v8603)
  t414 = extract<55:48>(v8603)
  t415 = extract<47:40>(v8603)
  t416 = extract<39:32>(v8603)
  t417 = extract<31:24>(v8603)
  t418 = extract<23:16>(v8603)
  t419 = extract<15:8>(v8603)
  t420 = extract<7:0>(v8749)
  t421 = (0x2 * extract<7:0>(v8749))
  t422 = (0x3 * extract<7:0>(v8749))
  t423 = (0x4 * extract<7:0>(v8749))
  t424 = (0x5 * extract<7:0>(v8749))
  t425 = (0x6 * extract<7:0>(v8749))
  t426 = (0x7 * extract<7:0>(v8749))
  t427 = (0x8 * extract<7:0>(v8749))
  t428 = (0x9 * extract<7:0>(v8749))
  t429 = (0xa * extract<7:0>(v8749))
  t430 = (0xb * extract<7:0>(v8749))
  t431 = (0xc * extract<7:0>(v8749))
  t432 = (0xd * extract<7:0>(v8749))
  t433 = (0xe * extract<7:0>(v8749))
  t434 = (0xf * extract<7:0>(v8749))
  t435 = (0x10 * extract<7:0>(v8749))
  t436 = (0x11 * extract<7:0>(v8749))
  t437 = (0x12 * extract<7:0>(v8749))
  t438 = (0x13 * extract<7:0>(v8749))
  t439 = (0x14 * extract<7:0>(v8749))
  t440 = (0x15 * extract<7:0>(v8749))
  t441 = (0x16 * extract<7:0>(v8749))
  t442 = (0x17 * extract<7:0>(v8749))
  t443 = (0x18 * extract<7:0>(v8749))
  t444 = (0x19 * extract<7:0>(v8749))
  t445 = (0x1a * extract<7:0>(v8749))
  t446 = (0x1b * extract<7:0>(v8749))
  t447 = (0x1c * extract<7:0>(v8749))
  t448 = (0x1d * extract<7:0>(v8749))
  t449 = (0x1e * extract<7:0>(v8749))
  t450 = (0x1f * extract<7:0>(v8749))
  t451 = (0x20 * extract<7:0>(v8749))
  t452 = (0x21 * extract<7:0>(v8749))
  t453 = (0x22 * extract<7:0>(v8749))
  t454 = (0x23 * extract<7:0>(v8749))
  t455 = (0x24 * extract<7:0>(v8749))
  t456 = (0x25 * extract<7:0>(v8749))
  t457 = (0x26 * extract<7:0>(v8749))
  t458 = (0x27 * extract<7:0>(v8749))
  t459 = (0x28 * extract<7:0>(v8749))
  t460 = (0x29 * extract<7:0>(v8749))
  t461 = (0x2a * extract<7:0>(v8749))
  t462 = (0x2b * extract<7:0>(v8749))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140108b88: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c96abf: mov rbp, rsp
    rbp = v2770;

    // 0x141c96ac9: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141c96ad1: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141c96ad9: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141c96b00: mov r9, rdx
    r9 = v2824;

    // 0x141c96b0a: mov rcx, rsi
    rcx = v2828;

    // 0x141c96b10: mov rdx, rcx
    rdx = v2832;

    // 0x141c96b27: mov r15, r9
    r15 = v2826;

    // 0x141c96b2d: mov r9, r8
    r9 = v2794;

    // 0x141c96b30: add r10, rdi
    r10 = v2866;

    // 0x141c96b7f: mov r14, r10
    r14 = v2966;

    // 0x141c96b8f: setb bl
    rbx = t1;

    // 0x141c96b92: or bl, r8b
    rbx = t1;

    // 0x141c96b95: mov r10, r8
    r10 = v2947;

    // 0x141c96b9b: imul rsi, rdi
    rsi = v2922;

    // 0x141c96be5: mov rsi, rcx
    rsi = v2832;

    // 0x141c96bf8: mov rsi, rdx
    rsi = v3080;

    // 0x141c96c0f: sub rdi, rsi
    rdi = v3103;

    // 0x141c96c1f: sub rdx, rsi
    rdx = v3080;

    // 0x141c96c2c: add rbx, rsi
    rbx = v3148;

    // 0x141c96c33: sub rdx, r8
    rdx = v3129;

    // 0x141c96c36: add rbx, r8
    rbx = v3156;

    // 0x141c96c39: mov r8, r10
    r8 = v2989;

    // 0x141c96c40: add rbx, rdx
    rbx = v3176;

    // 0x141c96c64: mov rcx, rdx
    rcx = v3228;

    // 0x141c96c7b: sub rsi, rcx
    rsi = v3251;

    // 0x141c96c8b: sub rdx, rcx
    rdx = v3228;

    // 0x141c96c8e: mov rsi, r10
    rsi = v3211;

    // 0x141c96c94: add rsi, rcx
    rsi = v3287;

    // 0x141c96c9f: sub rdx, rdi
    rdx = v3277;

    // 0x141c96ca2: add rsi, rdi
    rsi = v3295;

    // 0x141c96cad: add rsi, rdx
    rsi = v3326;

    // 0x141c96ce5: mov r13, r15
    r13 = v2864;

    // 0x141c96cec: add rdi, rcx
    rdi = v3370;

    // 0x141c96d20: sub rcx, rdx
    rcx = v3469;

    // 0x141c96d33: add rdi, rdx
    rdi = v3495;

    // 0x141c96d3a: add rdi, rsi
    rdi = v3503;

    // 0x141c96d44: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141c96d4c: mov rax, rdi
    rax = v3534;

    // 0x141c96d4f: shr rax, 0x25
    rax = t2;

    // 0x141c96d53: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141c96d5f: mov rsi, rcx
    rsi = v3545;

    // 0x141c96d62: mov r14, rcx
    r14 = v3545;

    // 0x141c96d6d: add rsi, rax
    rsi = v3547;

    // 0x141c96d7d: mov rbx, r11
    rbx = v2796;

    // 0x141c96d84: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x141c96d93: mov r8, r15
    r8 = v3596;

    // 0x141c96d96: and r8, r10
    r8 = t3;

    // 0x141c96da3: mov rax, rdi
    rax = v3534;

    // 0x141c96da6: and rax, rdx
    rax = t4;

    // 0x141c96daf: mov r9, rsi
    r9 = v3566;

    // 0x141c96dba: add rsi, rax
    rsi = v3627;

    // 0x141c96dc0: mov r11, rsi
    r11 = v3648;

    // 0x141c96dc6: add r11, r11
    r11 = v3666;

    // 0x141c96dc9: lea rax, [rsi + r15]
    rax = v3596;

    // 0x141c96dcd: mov rdx, rax
    rdx = v3681;

    // 0x141c96dd0: sub rax, r11
    rax = v3681;

    // 0x141c96dd7: mov r11, rsi
    r11 = v3648;

    // 0x141c96de1: mov r9, r15
    r9 = v3596;

    // 0x141c96de4: shr r9, 0x26
    r9 = t5;

    // 0x141c96def: and rdx, r10
    rdx = t6;

    // 0x141c96df2: mov r9, r15
    r9 = v3596;

    // 0x141c96df5: shr r9, 0x27
    r9 = t7;

    // 0x141c96dfc: adc r11d, r9d
    r11 = t8;

    // 0x141c96dff: and rax, r10
    rax = t9;

    // 0x141c96e05: sbb r11d, esi
    r11 = t8;

    // 0x141c96e08: shl r11, 0x27
    r11 = t10;

    // 0x141c96e0c: or r11, rax
    r11 = t11;

    // 0x141c96e26: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2874;

    // 0x141c96e48: add rcx, r11
    rcx = t12;

    // 0x141c96e53: sub rax, rcx
    rax = v3829;

    // 0x141c96e63: mov r10, rcx
    r10 = v3912;

    // 0x141c96e6b: mov r11, rdi
    r11 = v3534;

    // 0x141c96e72: mov rbx, rdi
    rbx = v3534;

    // 0x141c96e75: and rbx, rax
    rbx = t13;

    // 0x141c96e78: mov rcx, r14
    rcx = v3553;

    // 0x141c96e82: mov rdi, r14
    rdi = v3553;

    // 0x141c96e88: shr r11, 0x16
    r11 = t14;

    // 0x141c96e8c: and r11, rax
    r11 = t15;

    // 0x141c96e9d: mov rax, rbx
    rax = v3939;

    // 0x141c96ea8: mov r9, r11
    r9 = v3975;

    // 0x141c96eaf: mov rdx, r9
    rdx = v4026;

    // 0x141c96eb6: mov r8, rbx
    r8 = v3939;

    // 0x141c96ebd: mov rsi, r8
    rsi = v4041;

    // 0x141c96ec4: add rsi, rax
    rsi = v4009;

    // 0x141c96ec7: mov rax, rsi
    rax = v4054;

    // 0x141c96eca: add rsi, rdx
    rsi = v4032;

    // 0x141c96ee4: lea r14d, [rsi + r15]
    r14 = t16;

    // 0x141c96ef1: mov eax, r14d
    rax = t16;

    // 0x141c96ef4: sub r14d, esi
    r14 = t16;

    // 0x141c96f06: mov edx, r15d
    rdx = t17;

    // 0x141c96f09: and edx, r10d
    rdx = t18;

    // 0x141c96f0c: and eax, r10d
    rax = t19;

    // 0x141c96f0f: and r14d, r10d
    r14 = t20;

    // 0x141c96f12: mov rsi, r15
    rsi = v3596;

    // 0x141c96f15: shr rsi, 0x1e
    rsi = t21;

    // 0x141c96f19: mov r12d, esi
    r12 = t22;

    // 0x141c96f1c: and r12d, r10d
    r12 = t23;

    // 0x141c96f2c: add esi, r15d
    rsi = t24;

    // 0x141c96f3b: mov rax, qword ptr [rbp - 8]
    rax = v3534;

    // 0x141c96f3f: shr rax, 0x2c
    rax = t25;

    // 0x141c96f4a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3553;

    // 0x141c96f58: mov rbx, r13
    rbx = v4092;

    // 0x141c96f69: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4074;

    // 0x141c96f78: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x141c96f7f: mov r12, qword ptr [rcx]
    r12 = v2710;

    // 0x141c96f89: mov r12, qword ptr [rcx + 8]
    r12 = v2048;

    // 0x141c96f91: mov r12, qword ptr [rcx + 0x30]
    r12 = v2050;

    // 0x141c96f9c: mov r12, qword ptr [rcx + 0x88]
    r12 = v2058;

    // 0x141c96fa7: mov r12, qword ptr [rcx + 0xe8]
    r12 = v2051;

    // 0x141c96fb2: mov r12, qword ptr [rcx + 0x150]
    r12 = v2403;

    // 0x141c96fc0: mov r12, qword ptr [rcx + 0x158]
    r12 = v2059;

    // 0x141c96fce: mov r12, qword ptr [rcx + 0x170]
    r12 = v2049;

    // 0x141c96fe6: mov r12, qword ptr [rbp - 0x30]
    r12 = v2876;

    // 0x141c97007: mov rax, qword ptr [rbp - 0xe0]
    rax = v3010;

    // 0x141c9700e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2993;

    // 0x141c97012: mov r8, qword ptr [rbp - 0x98]
    r8 = v3040;

    // 0x141c97030: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3596;

    // 0x141c97034: mov rax, rcx
    rax = v4562;

    // 0x141c97037: shr rax, 0x1d
    rax = t26;

    // 0x141c97041: mov eax, esi
    rax = t24;

    // 0x141c97043: sub eax, r13d
    rax = t24;

    // 0x141c97046: add eax, ebx
    rax = t24;

    // 0x141c97048: mov r9d, eax
    r9 = t24;

    // 0x141c9704b: shl rax, 0x1e
    rax = t27;

    // 0x141c9704f: or r14, rax
    r14 = t28;

    // 0x141c97052: mov rax, rcx
    rax = v4562;

    // 0x141c97055: shr rax, 0x3b
    rax = t29;

    // 0x141c97059: mov r10, rax
    r10 = v4624;

    // 0x141c97069: and r9d, edi
    r9 = t30;

    // 0x141c9706c: add esi, ebx
    rsi = t24;

    // 0x141c9706e: and esi, edi
    rsi = t31;

    // 0x141c97070: shr rcx, 0x3c
    rcx = t32;

    // 0x141c970a0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3190;

    // 0x141c970bb: add al, cl
    rax = t33;

    // 0x141c970bd: add al, r15b
    rax = t33;

    // 0x141c970c0: sub al, dl
    rax = t33;

    // 0x141c970cc: and rcx, r14
    rcx = t34;

    // 0x141c970cf: movzx eax, al
    rax = t35;

    // 0x141c970d2: shl rax, 0x3c
    rax = t36;

    // 0x141c970d6: or rcx, rax
    rcx = t37;

    // 0x141c970e0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3860;

    // 0x141c970e4: mov rax, qword ptr [rbp - 0x60]
    rax = v3887;

    // 0x141c970e8: sub rdx, rax
    rdx = v4839;

    // 0x141c970eb: add rax, qword ptr [rbp - 0x90]
    rax = v3839;

    // 0x141c970f2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4138;

    // 0x141c970f6: sub rdx, rsi
    rdx = v4843;

    // 0x141c970f9: add rax, rsi
    rax = v4851;

    // 0x141c970fc: mov rsi, rax
    rsi = v4869;

    // 0x141c9710c: add rdx, rcx
    rdx = t38;

    // 0x141c97114: add rax, rdx
    rax = v4881;

    // 0x141c97125: mov rsi, r12
    rsi = v4744;

    // 0x141c97128: xor rsi, rax
    rsi = v4920;

    // 0x141c9712f: mov rcx, rsi
    rcx = v4931;

    // 0x141c97136: mov rdx, rsi
    rdx = v4931;

    // 0x141c9714d: mov r8, r12
    r8 = v4744;

    // 0x141c97150: xor r8, rdi
    r8 = v4967;

    // 0x141c97157: mov rcx, r8
    rcx = v4978;

    // 0x141c9715e: mov rsi, r8
    rsi = v4978;

    // 0x141c97180: mov r8, r12
    r8 = v4744;

    // 0x141c97183: xor r8, rdi
    r8 = v5029;

    // 0x141c9718a: mov rcx, r8
    rcx = v5040;

    // 0x141c97191: mov r9, r8
    r9 = v5040;

    // 0x141c971c9: mov r8, r12
    r8 = v4744;

    // 0x141c971cc: xor r8, rsi
    r8 = v5106;

    // 0x141c971d3: mov rcx, r8
    rcx = v5117;

    // 0x141c971da: mov r9, r8
    r9 = v5117;

    // 0x141c9720e: mov r8, r12
    r8 = v4744;

    // 0x141c97211: xor r8, rdi
    r8 = v5189;

    // 0x141c97218: mov rcx, r8
    rcx = v5200;

    // 0x141c9721f: mov r9, r8
    r9 = v5200;

    // 0x141c9724a: mov rbx, rcx
    rbx = v5261;

    // 0x141c9725b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4415;

    // 0x141c97262: mov rdx, r10
    rdx = v5283;

    // 0x141c97265: xor rdx, rdi
    rdx = t39;

    // 0x141c97268: imul rdx, rdi
    rdx = t40;

    // 0x141c9726c: mov rcx, rdx
    rcx = v5294;

    // 0x141c9726f: shr rcx, 0x3c
    rcx = t41;

    // 0x141c97273: mov rsi, rdx
    rsi = v5294;

    // 0x141c97276: shr rsi, 0x20
    rsi = t42;

    // 0x141c9727a: shr rsi, cl
    rsi = t43;

    // 0x141c9727d: xor rsi, rdx
    rsi = t44;

    // 0x141c9728a: mov r9, r10
    r9 = v5283;

    // 0x141c9728d: xor r9, r8
    r9 = t45;

    // 0x141c97290: imul r9, r8
    r9 = t46;

    // 0x141c97294: mov rcx, r9
    rcx = v5341;

    // 0x141c97297: shr rcx, 0x3c
    rcx = t47;

    // 0x141c9729b: mov rdx, r9
    rdx = v5341;

    // 0x141c9729e: shr rdx, 0x20
    rdx = t48;

    // 0x141c972a2: shr rdx, cl
    rdx = t49;

    // 0x141c972a5: imul rsi, rdi
    rsi = t50;

    // 0x141c972a9: xor rdx, r9
    rdx = t51;

    // 0x141c972ac: imul rdx, r8
    rdx = t52;

    // 0x141c972b0: xor rsi, rdx
    rsi = t53;

    // 0x141c972bd: mov r8, r10
    r8 = v5283;

    // 0x141c972c0: mov r11, r10
    r11 = v5283;

    // 0x141c972c3: xor r8, rdi
    r8 = t54;

    // 0x141c972c6: imul r8, rdi
    r8 = t55;

    // 0x141c972ca: mov rcx, r8
    rcx = v5405;

    // 0x141c972cd: shr rcx, 0x3c
    rcx = t56;

    // 0x141c972d1: mov r9, r8
    r9 = v5405;

    // 0x141c972d4: shr r9, 0x20
    r9 = t57;

    // 0x141c972d8: shr r9, cl
    r9 = t58;

    // 0x141c972e5: xor rcx, rsi
    rcx = t59;

    // 0x141c972e8: xor r9, r8
    r9 = t60;

    // 0x141c972eb: imul r9, rdi
    r9 = t61;

    // 0x141c972ef: xor r9, rdx
    r9 = t62;

    // 0x141c972fc: xor rdi, r9
    rdi = t63;

    // 0x141c97303: mov r13, qword ptr [rbp - 0x68]
    r13 = v2796;

    // 0x141c9730a: mov r10, qword ptr [rbp - 0x40]
    r10 = v2864;

    // 0x141c9731f: sub rsi, rax
    rsi = v5498;

    // 0x141c97326: or rdi, rcx
    rdi = t64;

    // 0x141c97329: sete bl
    rbx = t65;

    // 0x141c97336: mov r8, r11
    r8 = v5396;

    // 0x141c97339: mov r14, r11
    r14 = v5396;

    // 0x141c9733c: xor r8, rdi
    r8 = t66;

    // 0x141c9733f: imul r8, rdi
    r8 = t67;

    // 0x141c97343: mov rcx, r8
    rcx = v5534;

    // 0x141c97346: shr rcx, 0x3c
    rcx = t68;

    // 0x141c9734a: mov r9, r8
    r9 = v5534;

    // 0x141c9734d: shr r9, 0x20
    r9 = t69;

    // 0x141c97351: shr r9, cl
    r9 = t70;

    // 0x141c97354: xor r9, r8
    r9 = t71;

    // 0x141c97357: imul r9, rdi
    r9 = t72;

    // 0x141c9735b: mov r8, r10
    r8 = v5478;

    // 0x141c97361: xor r9, rdx
    r9 = t73;

    // 0x141c97373: sete dil
    rdi = t74;

    // 0x141c97377: mov r11, rdi
    r11 = v5607;

    // 0x141c97388: mov r9, r14
    r9 = v5525;

    // 0x141c9738b: xor r9, r8
    r9 = t75;

    // 0x141c9738e: imul r9, r8
    r9 = t76;

    // 0x141c97392: mov rcx, r9
    rcx = v5624;

    // 0x141c97395: shr rcx, 0x3c
    rcx = t77;

    // 0x141c97399: mov r10, r9
    r10 = v5624;

    // 0x141c9739c: shr r10, 0x20
    r10 = t78;

    // 0x141c973a0: shr r10, cl
    r10 = t79;

    // 0x141c973aa: xor r10, r9
    r10 = t80;

    // 0x141c973ad: imul r10, r8
    r10 = t81;

    // 0x141c973b1: xor r10, rdx
    r10 = t82;

    // 0x141c973bb: add rsi, rax
    rsi = v5470;

    // 0x141c973be: mov rcx, r10
    rcx = v5682;

    // 0x141c973c1: sub rcx, rsi
    rcx = v5708;

    // 0x141c973ce: add r15, rcx
    r15 = t83;

    // 0x141c973d5: add r15, rsi
    r15 = v5700;

    // 0x141c973e2: mov rdx, r12
    rdx = v4744;

    // 0x141c973e5: xor rdx, rdi
    rdx = v5740;

    // 0x141c973ec: mov rcx, rdx
    rcx = v5751;

    // 0x141c973f3: mov rsi, rdx
    rsi = v5751;

    // 0x141c9740a: mov r9, r12
    r9 = v4744;

    // 0x141c9740d: xor r9, r8
    r9 = v5787;

    // 0x141c97414: mov rcx, r9
    rcx = v5798;

    // 0x141c9741b: mov rdx, r9
    rdx = v5798;

    // 0x141c9743d: mov r8, r12
    r8 = v4744;

    // 0x141c97440: xor r8, rdi
    r8 = v5849;

    // 0x141c97447: mov rcx, r8
    rcx = v5860;

    // 0x141c9744e: mov r9, r8
    r9 = v5860;

    // 0x141c9747f: mov r8, qword ptr [rbp - 0x18]
    r8 = v2968;

    // 0x141c97490: sub rsi, r15
    rsi = v5936;

    // 0x141c974b2: mov r8, r12
    r8 = v4744;

    // 0x141c974b5: xor r8, rdi
    r8 = v5979;

    // 0x141c974bc: mov rcx, r8
    rcx = v5990;

    // 0x141c974c3: mov r9, r8
    r9 = v5990;

    // 0x141c974f5: mov r8, r12
    r8 = v4744;

    // 0x141c974f8: xor r8, rdi
    r8 = v6056;

    // 0x141c974ff: mov rcx, r8
    rcx = v6067;

    // 0x141c97506: mov r9, r8
    r9 = v6067;

    // 0x141c97524: sub r9, r15
    r9 = v6127;

    // 0x141c97527: sub r9, rsi
    r9 = v6134;

    // 0x141c97541: mov rax, qword ptr [rbp - 0xb8]
    rax = v3553;

    // 0x141c97548: mov r10, rax
    r10 = v6162;

    // 0x141c9754b: xor r10, r8
    r10 = v6160;

    // 0x141c97552: mov rcx, r10
    rcx = v6173;

    // 0x141c97559: mov r9, r10
    r9 = v6173;

    // 0x141c9756d: mov rbx, rax
    rbx = v6162;

    // 0x141c97570: xor rbx, r11
    rbx = v6202;

    // 0x141c97577: mov rcx, rbx
    rcx = v6213;

    // 0x141c9757e: mov rdi, rbx
    rdi = v6213;

    // 0x141c975b0: mov r10, rax
    r10 = v6162;

    // 0x141c975b3: xor r10, r9
    r10 = v6280;

    // 0x141c975ba: mov rcx, r10
    rcx = v6291;

    // 0x141c975c1: mov r11, r10
    r11 = v6291;

    // 0x141c975e6: mov r11, qword ptr [rbp - 0x10]
    r11 = v3184;

    // 0x141c975f4: add r9, r15
    r9 = v5732;

    // 0x141c97601: sub r10, r9
    r10 = v6372;

    // 0x141c97622: mov r11, rax
    r11 = v6162;

    // 0x141c97625: xor r11, r8
    r11 = v6415;

    // 0x141c9762c: mov rcx, r11
    rcx = v6426;

    // 0x141c97633: mov r14, r11
    r14 = v6426;

    // 0x141c9765e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3349;

    // 0x141c97680: mov r14, r8
    r14 = v6506;

    // 0x141c9768d: xor rax, r8
    rax = v6515;

    // 0x141c97694: mov rcx, rax
    rcx = v6524;

    // 0x141c9769b: mov rbx, rax
    rbx = v6524;

    // 0x141c976af: sub rbx, r15
    rbx = v6564;

    // 0x141c976b2: sub rbx, rsi
    rbx = v6571;

    // 0x141c976b5: sub rbx, rdx
    rbx = v6579;

    // 0x141c976b8: sub rbx, r10
    rbx = v6587;

    // 0x141c976c8: add r9, qword ptr [rbp - 0xd0]
    r9 = v4337;

    // 0x141c976cf: add r9, r10
    r9 = v6613;

    // 0x141c976df: mov rdi, rcx
    rdi = v6631;

    // 0x141c976eb: mov rdx, r12
    rdx = v4744;

    // 0x141c976f9: add rdi, rax
    rdi = v6639;

    // 0x141c97700: mov rax, qword ptr [rbp - 0x70]
    rax = v4350;

    // 0x141c97704: sub rax, rdx
    rax = v6701;

    // 0x141c97707: mov r11, qword ptr [rbp - 0x30]
    r11 = v5261;

    // 0x141c9770f: add rax, rdx
    rax = v6660;

    // 0x141c97712: mov rdx, rax
    rdx = v6717;

    // 0x141c97722: mov r15, rax
    r15 = v6729;

    // 0x141c97736: mov r8, rcx
    r8 = v6751;

    // 0x141c97740: mov r10, qword ptr [rbp - 0x28]
    r10 = v5653;

    // 0x141c97744: mov rsi, r10
    rsi = v6773;

    // 0x141c97747: mov r13, qword ptr [rbp - 0x38]
    r13 = v5480;

    // 0x141c9774b: or rsi, r13
    rsi = v6777;

    // 0x141c9774e: sub r15, rdx
    r15 = v6736;

    // 0x141c9776c: mov rax, r12
    rax = v4744;

    // 0x141c97772: sub rax, rdx
    rax = v6836;

    // 0x141c97775: sub rax, r15
    rax = v6843;

    // 0x141c97778: mov rcx, r8
    rcx = v6758;

    // 0x141c9777b: sub rcx, rdx
    rcx = v6859;

    // 0x141c9777e: sub rcx, r15
    rcx = v6861;

    // 0x141c97781: add r15, rdx
    r15 = v6725;

    // 0x141c97784: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6098;

    // 0x141c97788: or rdx, qword ptr [rbp - 8]
    rdx = v5946;

    // 0x141c97790: mov r8, rdx
    r8 = v6887;

    // 0x141c97797: sub rcx, rax
    rcx = v6869;

    // 0x141c9779a: add r15, rax
    r15 = v6894;

    // 0x141c9779d: or r14, qword ptr [rbp - 0x18]
    r14 = v6382;

    // 0x141c977b6: add r15, rcx
    r15 = v6944;

    // 0x141c977b9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4363;

    // 0x141c977c0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4376;

    // 0x141c977c4: sub rcx, rdx
    rcx = t84;

    // 0x141c977cb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4402;

    // 0x141c977d2: sub r9, rdx
    r9 = t85;

    // 0x141c977d5: sub r9, rcx
    r9 = v6985;

    // 0x141c977d8: mov rax, r9
    rax = v6993;

    // 0x141c977df: add rcx, rax
    rcx = v7003;

    // 0x141c977e2: sub r9, rax
    r9 = v6993;

    // 0x141c977e5: mov rax, rdx
    rax = v6969;

    // 0x141c977e8: add rax, rcx
    rax = v7023;

    // 0x141c977f2: add rax, rcx
    rax = v7025;

    // 0x141c977f5: sub r9, rcx
    r9 = v7015;

    // 0x141c977fc: add r9, rax
    r9 = v7045;

    // 0x141c977ff: mov rcx, r12
    rcx = v4744;

    // 0x141c97802: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4415;

    // 0x141c97809: or rcx, rdi
    rcx = v7075;

    // 0x141c9780c: lea rax, [r12 + rdi]
    rax = v7075;

    // 0x141c97810: mov rdx, rax
    rdx = v7084;

    // 0x141c97820: mov rsi, rdi
    rsi = v7075;

    // 0x141c97823: and rsi, rcx
    rsi = t86;

    // 0x141c97826: and rdx, rcx
    rdx = t87;

    // 0x141c97829: mov r8, rdi
    r8 = v7075;

    // 0x141c9782c: shr r8, 0x2a
    r8 = t88;

    // 0x141c97830: mov r14, r12
    r14 = v4744;

    // 0x141c9783a: or ebx, r8d
    rbx = t89;

    // 0x141c97840: adc r14d, r8d
    r14 = t90;

    // 0x141c97849: sbb r14d, ebx
    r14 = t91;

    // 0x141c97856: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3515;

    // 0x141c9785d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4901;

    // 0x141c97865: shl r14, 0x2a
    r14 = t92;

    // 0x141c97869: or r14, rax
    r14 = v7200;

    // 0x141c97873: mov rcx, r12
    rcx = v4744;

    // 0x141c97878: or eax, edi
    rax = t93;

    // 0x141c9787a: add r12d, edi
    r12 = t94;

    // 0x141c9787d: mov r8, rcx
    r8 = v7225;

    // 0x141c97880: mov esi, r12d
    rsi = t94;

    // 0x141c97886: mov rax, qword ptr [rbp - 0x20]
    rax = v4389;

    // 0x141c9788a: sub rax, r14
    rax = t95;

    // 0x141c97891: or r11, r13
    r11 = v6777;

    // 0x141c9789b: or r11, r10
    r11 = v6773;

    // 0x141c978b0: and esi, edx
    rsi = t96;

    // 0x141c978b5: mov rax, rdi
    rax = v7075;

    // 0x141c978b8: mov rcx, rdi
    rcx = v7075;

    // 0x141c978bb: shr rax, 0x1a
    rax = t97;

    // 0x141c978bf: mov r11, r8
    r11 = v7246;

    // 0x141c978c2: mov r14, r8
    r14 = v7246;

    // 0x141c978cf: lea r8d, [r11 + rax]
    r8 = t98;

    // 0x141c978d3: or r11d, eax
    r11 = t99;

    // 0x141c978da: seta dil
    rdi = t100;

    // 0x141c978e3: seta bl
    rbx = t101;

    // 0x141c978e6: add r8d, edi
    r8 = t102;

    // 0x141c978e9: mov esi, r8d
    rsi = t102;

    // 0x141c978ec: and esi, edx
    rsi = t103;

    // 0x141c978ee: sub r8d, r11d
    r8 = t104;

    // 0x141c978f1: sub r8d, ebx
    r8 = t105;

    // 0x141c978f4: and edx, r8d
    rdx = t106;

    // 0x141c978f7: shl r8, 0x1a
    r8 = t107;

    // 0x141c978fb: or r12, r8
    r12 = v7466;

    // 0x141c97902: mov r8, rcx
    r8 = v7347;

    // 0x141c97905: shr r8, 0x34
    r8 = t108;

    // 0x141c9790c: or r13d, r8d
    r13 = t109;

    // 0x141c97914: seta cl
    rcx = t110;

    // 0x141c97917: add eax, edi
    rax = t111;

    // 0x141c97921: sete r10b
    r10 = t112;

    // 0x141c97925: and r10d, edi
    r10 = t113;

    // 0x141c97928: or r10d, ecx
    r10 = t114;

    // 0x141c9792f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x141c97936: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6682;

    // 0x141c97941: seta al
    rax = t115;

    // 0x141c97948: mov r15, rcx
    r15 = v7579;

    // 0x141c9794b: add r11d, ebx
    r11 = t116;

    // 0x141c9794e: neg r11d
    r11 = t117;

    // 0x141c9795a: sete cl
    rcx = t118;

    // 0x141c9795d: and ecx, ebx
    rcx = t119;

    // 0x141c9795f: or ecx, eax
    rcx = t120;

    // 0x141c97961: add ecx, r13d
    rcx = t121;

    // 0x141c97964: add r14d, r8d
    r14 = t122;

    // 0x141c97967: add r14d, r10d
    r14 = t123;

    // 0x141c9796a: sub r14d, ecx
    r14 = t124;

    // 0x141c97977: and rax, r12
    rax = t125;

    // 0x141c9797a: shl r14, 0x34
    r14 = t126;

    // 0x141c9797e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7207;

    // 0x141c97985: sub rax, rbx
    rax = t127;

    // 0x141c97988: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7304;

    // 0x141c9798c: sub rax, rsi
    rax = v7724;

    // 0x141c9798f: add rax, r14
    rax = t128;

    // 0x141c97992: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7260;

    // 0x141c97996: sub rdx, rsi
    rdx = v7750;

    // 0x141c97999: lea rcx, [rsi + rbx]
    rcx = v7722;

    // 0x141c9799d: mov r12, qword ptr [rbp - 0x50]
    r12 = v6887;

    // 0x141c979a5: add rcx, rax
    rcx = v7760;

    // 0x141c979a8: sub rdx, rax
    rdx = v7752;

    // 0x141c979ab: mov r13, qword ptr [rbp - 0x48]
    r13 = v6927;

    // 0x141c979b3: add rdx, rcx
    rdx = v7768;

    // 0x141c979c7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3802;

    // 0x141c979ce: imul rax, rcx
    rax = t129;

    // 0x141c979d2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3553;

    // 0x141c979d9: sub rcx, rsi
    rcx = v7811;

    // 0x141c979dc: mov r10, qword ptr [rbp - 0x38]
    r10 = v5480;

    // 0x141c979f2: add rsi, rcx
    rsi = v7829;

    // 0x141c979f5: sub rax, rsi
    rax = v7813;

    // 0x141c979f8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5653;

    // 0x141c97a00: add rsi, rax
    rsi = v7857;

    // 0x141c97a03: add rax, rcx
    rax = v7829;

    // 0x141c97a06: sub rdx, rax
    rdx = v7835;

    // 0x141c97a0d: add rdx, rsi
    rdx = v7861;

    // 0x141c97a10: mov rax, qword ptr [rbp - 0x98]
    rax = v4821;

    // 0x141c97a17: sub rax, rdx
    rax = v7897;

    // 0x141c97a1e: add rax, rdx
    rax = v7889;

    // 0x141c97a32: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4402;

    // 0x141c97a39: imul rax, rcx
    rax = t130;

    // 0x141c97a3d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4445;

    // 0x141c97a44: sub rcx, rdx
    rcx = v7932;

    // 0x141c97a47: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7279;

    // 0x141c97a52: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3010;

    // 0x141c97a59: sub rsi, rdx
    rsi = v7954;

    // 0x141c97a5c: add rdx, r8
    rdx = v7950;

    // 0x141c97a5f: sub rax, rdx
    rax = v7934;

    // 0x141c97a66: sub rsi, rax
    rsi = v7956;

    // 0x141c97a69: sub rsi, r8
    rsi = v7984;

    // 0x141c97a6c: add r8, rax
    r8 = v7980;

    // 0x141c97a6f: sub rcx, r8
    rcx = v7940;

    // 0x141c97a72: add rax, rdx
    rax = v7964;

    // 0x141c97a79: sub rcx, rsi
    rcx = v8008;

    // 0x141c97a7c: add rax, rsi
    rax = v8024;

    // 0x141c97a83: add rax, rcx
    rax = v8044;

    // 0x141c97a97: mov r8, qword ptr [rbp - 0x30]
    r8 = v5261;

    // 0x141c97aa9: add r9, rax
    r9 = v8075;

    // 0x141c97aac: mov rsi, r10
    rsi = v7827;

    // 0x141c97ab3: sub rax, r9
    rax = v8071;

    // 0x141c97ac0: add r10, rax
    r10 = v8099;

    // 0x141c97ac7: sub rax, r10
    rax = v8091;

    // 0x141c97ad4: add rcx, rax
    rcx = v8121;

    // 0x141c97ad7: mov rdx, qword ptr [rbp - 8]
    rdx = v5946;

    // 0x141c97adf: or rdx, rsi
    rdx = v8085;

    // 0x141c97ae2: or rdx, rdi
    rdx = v7855;

    // 0x141c97ae5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4415;

    // 0x141c97aec: sub rsi, rbx
    rsi = t131;

    // 0x141c97aef: or rdx, r13
    rdx = v7784;

    // 0x141c97af2: or rdx, r8
    rdx = v8069;

    // 0x141c97af5: mov r11, qword ptr [rbp - 0x40]
    r11 = v6098;

    // 0x141c97af9: or rdx, r11
    rdx = v8175;

    // 0x141c97b00: add rdx, rbx
    rdx = v7722;

    // 0x141c97b0a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4428;

    // 0x141c97b11: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6487;

    // 0x141c97b18: sub rsi, rbx
    rsi = v8207;

    // 0x141c97b1f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6729;

    // 0x141c97b23: sub rdi, rbx
    rdi = v8223;

    // 0x141c97b26: sub rdi, rsi
    rdi = v8225;

    // 0x141c97b3f: mov r14, rdi
    r14 = v8251;

    // 0x141c97b42: mov rdi, rsi
    rdi = v8219;

    // 0x141c97b50: mov r12, qword ptr [rbp - 0x58]
    r12 = v6751;

    // 0x141c97b54: sub r12, rbx
    r12 = v8275;

    // 0x141c97b57: sub r12, rdi
    r12 = v8277;

    // 0x141c97b5a: sub r12, r14
    r12 = v8285;

    // 0x141c97b5d: add rsi, rdx
    rsi = v8271;

    // 0x141c97b60: sub r12, rdx
    r12 = v8293;

    // 0x141c97b74: add r12, rsi
    r12 = v8301;

    // 0x141c97b8f: add rdx, qword ptr [rbp - 0x90]
    rdx = t132;

    // 0x141c97b9d: sub rax, rcx
    rax = v8113;

    // 0x141c97baa: add rdx, rax
    rdx = v8387;

    // 0x141c97bb1: sub rax, rdx
    rax = v8379;

    // 0x141c97bbe: add rsi, rax
    rsi = v8409;

    // 0x141c97bd4: sub rax, rsi
    rax = v8401;

    // 0x141c97bd7: add rax, rdi
    rax = v8423;

    // 0x141c97bdf: add r8, qword ptr [rbp - 0xd8]
    r8 = v2874;

    // 0x141c97be6: add r8, r9
    r8 = v8449;

    // 0x141c97be9: add r8, r10
    r8 = v8457;

    // 0x141c97bec: add r8, rcx
    r8 = v8465;

    // 0x141c97bef: add r8, rdx
    r8 = v8473;

    // 0x141c97bf2: add r8, rsi
    r8 = v8481;

    // 0x141c97bf5: add r8, rax
    r8 = v8489;

    // 0x141c97c09: mov r12, r15
    r12 = v7618;

    // 0x141c97c13: pop rbp
    rbp = v2057;

    // 0x140391c54: mov rsp, r12
    rsp = v8523;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6959;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7065;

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
    r9 = v7790;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7911;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8048;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8188;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8331;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8557;

    // 0x14014ff7b: mov rax, rcx
    rax = v8551;

    // 0x14014ff88: mov r10, rsi
    r10 = v8685;

    // 0x14014ff8b: imul r10, r8
    r10 = t133;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8693;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t134;

    // 0x14014ff96: mov rcx, r10
    rcx = v8693;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t135;

    // 0x14014ff9d: shr rbx, cl
    rbx = t136;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8607;

    // 0x14014ffa3: xor rbx, r10
    rbx = t137;

    // 0x14014ffa6: imul rbx, r8
    rbx = t138;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t139;

    // 0x14014ffb1: or rax, r9
    rax = v8581;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t140;

    // 0x14014ffc9: neg rcx
    rcx = t141;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t142;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t143;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t144;

    // 0x14014fff8: imul rdx, rbx
    rdx = t145;

    // 0x140150003: sub r9, rdx
    r9 = t146;

    // 0x140150006: mov rdx, rax
    rdx = v8749;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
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
    *(uint8_t*)0x7fff001fee77 = t154;
    *(uint8_t*)0x7fff001fee76 = t155;
    *(uint8_t*)0x7fff001fee75 = t156;
    *(uint8_t*)0x7fff001fee74 = t157;
    *(uint8_t*)0x7fff001fee73 = t158;
    *(uint8_t*)0x7fff001fee72 = t159;
    *(uint8_t*)0x7fff001fee71 = t160;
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
    *(uint8_t*)0x7fff001fee97 = t161;
    *(uint8_t*)0x7fff001fee96 = t162;
    *(uint8_t*)0x7fff001fee95 = t163;
    *(uint8_t*)0x7fff001fee94 = t164;
    *(uint8_t*)0x7fff001fee93 = t165;
    *(uint8_t*)0x7fff001fee92 = t166;
    *(uint8_t*)0x7fff001fee91 = t167;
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
    *(uint8_t*)0x7fff001feecf = t168;
    *(uint8_t*)0x7fff001feece = t169;
    *(uint8_t*)0x7fff001feecd = t170;
    *(uint8_t*)0x7fff001feecc = t171;
    *(uint8_t*)0x7fff001feecb = t172;
    *(uint8_t*)0x7fff001feeca = t173;
    *(uint8_t*)0x7fff001feec9 = t174;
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
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001fef2f = t182;
    *(uint8_t*)0x7fff001fef2e = t183;
    *(uint8_t*)0x7fff001fef2d = t184;
    *(uint8_t*)0x7fff001fef2c = t185;
    *(uint8_t*)0x7fff001fef2b = t186;
    *(uint8_t*)0x7fff001fef2a = t187;
    *(uint8_t*)0x7fff001fef29 = t188;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t189;
    *(uint8_t*)0x7fff001fef3e = t190;
    *(uint8_t*)0x7fff001fef3d = t191;
    *(uint8_t*)0x7fff001fef3c = t192;
    *(uint8_t*)0x7fff001fef3b = t193;
    *(uint8_t*)0x7fff001fef3a = t194;
    *(uint8_t*)0x7fff001fef39 = t195;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t196;
    *(uint8_t*)0x7fff001fef46 = t197;
    *(uint8_t*)0x7fff001fef45 = t198;
    *(uint8_t*)0x7fff001fef44 = t199;
    *(uint8_t*)0x7fff001fef43 = t200;
    *(uint8_t*)0x7fff001fef42 = t201;
    *(uint8_t*)0x7fff001fef41 = t202;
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
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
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
    *(uint8_t*)0x7fff001fef97 = t210;
    *(uint8_t*)0x7fff001fef96 = t211;
    *(uint8_t*)0x7fff001fef95 = t212;
    *(uint8_t*)0x7fff001fef94 = t213;
    *(uint8_t*)0x7fff001fef93 = t214;
    *(uint8_t*)0x7fff001fef92 = t215;
    *(uint8_t*)0x7fff001fef91 = t216;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t217;
    *(uint8_t*)0x7fff001fef9e = t218;
    *(uint8_t*)0x7fff001fef9d = t219;
    *(uint8_t*)0x7fff001fef9c = t220;
    *(uint8_t*)0x7fff001fef9b = t221;
    *(uint8_t*)0x7fff001fef9a = t222;
    *(uint8_t*)0x7fff001fef99 = t223;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t224;
    *(uint8_t*)0x7fff001fefb6 = t225;
    *(uint8_t*)0x7fff001fefb5 = t226;
    *(uint8_t*)0x7fff001fefb4 = t227;
    *(uint8_t*)0x7fff001fefb3 = t228;
    *(uint8_t*)0x7fff001fefb2 = t229;
    *(uint8_t*)0x7fff001fefb1 = t230;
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

    // 0x1403c5558: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140108b99: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140108baa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c96abe: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c96afa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf1094fcb4dff41ee;

    // 0x141c96b33: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2876;

    // 0x141c96b64: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x87ff5052f05d8ae2;

    // 0x141c96b78: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xab00855cdc281d76;

    // 0x141c96b8c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xab00855cdc281d75;

    // 0x141c96b9f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2993;

    // 0x141c96bb0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0xcb;
    *(uint8_t*)0x7fff001fed55 = 0x18;
    *(uint8_t*)0x7fff001fed54 = 0xf1;
    *(uint8_t*)0x7fff001fed53 = 0x74;
    *(uint8_t*)0x7fff001fed52 = 0xe6;
    *(uint8_t*)0x7fff001fed51 = 0xd5;
    *(uint64_t*)0x7fff001fed50 = v3010;

    // 0x141c96bd1: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3040;

    // 0x141c96c22: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2874;

    // 0x141c96c43: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3190;

    // 0x141c96c97: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2968;

    // 0x141c96ca9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3184;

    // 0x141c96cb0: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3349;

    // 0x141c96ce8: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2864;

    // 0x141c96d3d: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3515;

    // 0x141c96d80: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x141c96df9: cmp rdx, r8
    *(bytes<0>*)<sym> = t231;

    // 0x141c96dfc: adc r11d, r9d
    *(bytes<0>*)<sym> = t232;

    // 0x141c96e02: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96e0f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t233;
    *(uint8_t*)0x7fff001fed3e = t234;
    *(uint8_t*)0x7fff001fed3d = t235;
    *(uint8_t*)0x7fff001fed3c = t236;
    *(uint8_t*)0x7fff001fed3b = t237;
    *(uint8_t*)0x7fff001fed3a = t238;
    *(uint8_t*)0x7fff001fed39 = t239;
    *(uint64_t*)0x7fff001fed38 = v3802;

    // 0x141c96e30: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3839;

    // 0x141c96e44: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3860;

    // 0x141c96e4f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3887;

    // 0x141c96e6e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t240;
    *(uint8_t*)0x7fff001fee2e = t241;
    *(uint8_t*)0x7fff001fee2d = t242;
    *(uint8_t*)0x7fff001fee2c = t243;
    *(uint8_t*)0x7fff001fee2b = t244;
    *(uint8_t*)0x7fff001fee2a = t245;
    *(uint8_t*)0x7fff001fee29 = t246;
    *(uint64_t*)0x7fff001fee28 = v3534;

    // 0x141c96e7b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3553;

    // 0x141c96e96: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x141c96ea4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4009;

    // 0x141c96eda: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4074;

    // 0x141c96ee4: lea r14d, [rsi + r15]
    *(bytes<0>*)<sym> = t247;

    // 0x141c96eeb: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t248;
    *(uint8_t*)0x7fff001fedee = t249;
    *(uint8_t*)0x7fff001feded = t250;
    *(uint8_t*)0x7fff001fedec = t251;
    *(uint8_t*)0x7fff001fedeb = t252;
    *(uint8_t*)0x7fff001fedea = t253;
    *(uint8_t*)0x7fff001fede9 = t254;
    *(uint64_t*)0x7fff001fede8 = v3596;

    // 0x141c96efc: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4138;

    // 0x141c96f06: mov edx, r15d
    *(bytes<0>*)<sym> = t247;

    // 0x141c96f09: and edx, r10d
    *(bytes<0>*)<sym> = t255;

    // 0x141c96f0c: and eax, r10d
    *(bytes<0>*)<sym> = t256;

    // 0x141c96f0f: and r14d, r10d
    *(bytes<0>*)<sym> = t256;

    // 0x141c96f19: mov r12d, esi
    *(bytes<0>*)<sym> = t257;

    // 0x141c96f1c: and r12d, r10d
    *(bytes<0>*)<sym> = t258;

    // 0x141c96f1f: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = t259;
    *(uint8_t*)0x7fff001fede2 = t260;
    *(uint8_t*)0x7fff001fede1 = t261;
    *(uint32_t*)0x7fff001fede0 = v4194;

    // 0x141c96f26: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96f2c: add esi, r15d
    *(bytes<0>*)<sym> = t257;

    // 0x141c96f31: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96f46: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4265;

    // 0x141c96f70: cmp qword ptr [rbp - 0x20], r10
    *(bytes<0>*)<sym> = v4009;

    // 0x141c96f82: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0xc9;
    *(uint8_t*)0x7fff001fed66 = 0x3f;
    *(uint8_t*)0x7fff001fed65 = 0x90;
    *(uint8_t*)0x7fff001fed64 = 0x23;
    *(uint8_t*)0x7fff001fed63 = 0x2c;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0xf8;
    *(uint64_t*)0x7fff001fed60 = v4337;

    // 0x141c96f8d: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t262;
    *(uint8_t*)0x7fff001fedc6 = t263;
    *(uint8_t*)0x7fff001fedc5 = t264;
    *(uint8_t*)0x7fff001fedc4 = t265;
    *(uint8_t*)0x7fff001fedc3 = t266;
    *(uint8_t*)0x7fff001fedc2 = t267;
    *(uint8_t*)0x7fff001fedc1 = t268;
    *(uint64_t*)0x7fff001fedc0 = v4350;

    // 0x141c96f95: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t269;
    *(uint8_t*)0x7fff001fedae = t270;
    *(uint8_t*)0x7fff001fedad = t271;
    *(uint8_t*)0x7fff001fedac = t272;
    *(uint8_t*)0x7fff001fedab = t273;
    *(uint8_t*)0x7fff001fedaa = t274;
    *(uint8_t*)0x7fff001feda9 = t275;
    *(uint64_t*)0x7fff001feda8 = v4363;

    // 0x141c96fa3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t276;
    *(uint8_t*)0x7fff001fedb6 = t277;
    *(uint8_t*)0x7fff001fedb5 = t278;
    *(uint8_t*)0x7fff001fedb4 = t279;
    *(uint8_t*)0x7fff001fedb3 = t280;
    *(uint8_t*)0x7fff001fedb2 = t281;
    *(uint8_t*)0x7fff001fedb1 = t282;
    *(uint64_t*)0x7fff001fedb0 = v4376;

    // 0x141c96fae: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t283;
    *(uint8_t*)0x7fff001fee16 = t284;
    *(uint8_t*)0x7fff001fee15 = t285;
    *(uint8_t*)0x7fff001fee14 = t286;
    *(uint8_t*)0x7fff001fee13 = t287;
    *(uint8_t*)0x7fff001fee12 = t288;
    *(uint8_t*)0x7fff001fee11 = t289;
    *(uint64_t*)0x7fff001fee10 = v4389;

    // 0x141c96fb9: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t290;
    *(uint8_t*)0x7fff001fed6e = t291;
    *(uint8_t*)0x7fff001fed6d = t292;
    *(uint8_t*)0x7fff001fed6c = t293;
    *(uint8_t*)0x7fff001fed6b = t294;
    *(uint8_t*)0x7fff001fed6a = t295;
    *(uint8_t*)0x7fff001fed69 = t296;
    *(uint64_t*)0x7fff001fed68 = v4402;

    // 0x141c96fc7: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t297;
    *(uint8_t*)0x7fff001fed86 = t298;
    *(uint8_t*)0x7fff001fed85 = t299;
    *(uint8_t*)0x7fff001fed84 = t300;
    *(uint8_t*)0x7fff001fed83 = t301;
    *(uint8_t*)0x7fff001fed82 = t302;
    *(uint8_t*)0x7fff001fed81 = t303;
    *(uint64_t*)0x7fff001fed80 = v4415;

    // 0x141c96fd5: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t304;
    *(uint8_t*)0x7fff001fed36 = t305;
    *(uint8_t*)0x7fff001fed35 = t306;
    *(uint8_t*)0x7fff001fed34 = t307;
    *(uint8_t*)0x7fff001fed33 = t308;
    *(uint8_t*)0x7fff001fed32 = t309;
    *(uint8_t*)0x7fff001fed31 = t310;
    *(uint64_t*)0x7fff001fed30 = v4428;

    // 0x141c96fee: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4445;

    // 0x141c97001: cmp r13, r10
    *(bytes<0>*)<sym> = v4092;

    // 0x141c97019: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fed2f = 0xda;
    *(uint8_t*)0x7fff001fed2e = 0xd3;
    *(uint8_t*)0x7fff001fed2d = 0x16;
    *(uint8_t*)0x7fff001fed2c = 0xed;
    *(uint8_t*)0x7fff001fed2b = 0x7c;
    *(uint8_t*)0x7fff001fed2a = 0x9d;
    *(uint8_t*)0x7fff001fed29 = 0x43;
    *(uint64_t*)0x7fff001fed28 = v4510;

    // 0x141c97069: and r9d, edi
    *(bytes<0>*)<sym> = t311;

    // 0x141c9706e: and esi, edi
    *(bytes<0>*)<sym> = t311;

    // 0x141c97077: cmp dword ptr [rbp - 0x50], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97081: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97090: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970a8: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970cf: movzx eax, al
    *(bytes<0>*)<sym> = t312;
    *(bytes<0>*)<sym> = t313;

    // 0x141c970d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t314;
    *(uint8_t*)0x7fff001fed9e = t315;
    *(uint8_t*)0x7fff001fed9d = t316;
    *(uint8_t*)0x7fff001fed9c = t317;
    *(uint8_t*)0x7fff001fed9b = t318;
    *(uint8_t*)0x7fff001fed9a = t319;
    *(uint8_t*)0x7fff001fed99 = t320;
    *(uint64_t*)0x7fff001fed98 = v4821;

    // 0x141c97117: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x14;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v4901;

    // 0x141c9723d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8c843a93de44c8fa;

    // 0x141c9724d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5261;

    // 0x141c97311: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5480;

    // 0x141c97370: cmp r9, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x141c973a6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5653;

    // 0x141c973b4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t322;
    *(uint8_t*)0x7fff001feda6 = t323;
    *(uint8_t*)0x7fff001feda5 = t324;
    *(uint8_t*)0x7fff001feda4 = t325;
    *(uint8_t*)0x7fff001feda3 = t326;
    *(uint8_t*)0x7fff001feda2 = t327;
    *(uint8_t*)0x7fff001feda1 = t328;
    *(uint64_t*)0x7fff001feda0 = v5682;

    // 0x141c97497: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5946;

    // 0x141c974e4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x853864279fca2f3d;

    // 0x141c97516: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6098;

    // 0x141c97607: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6382;

    // 0x141c97651: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8ce0a8e94207ddea;

    // 0x141c97669: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6487;

    // 0x141c976f5: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6513;

    // 0x141c976fc: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x1b;
    *(uint8_t*)0x7fff001fee26 = 0xb3;
    *(uint8_t*)0x7fff001fee25 = 0x23;
    *(uint8_t*)0x7fff001fee24 = 0x9b;
    *(uint8_t*)0x7fff001fee23 = 0xe2;
    *(uint8_t*)0x7fff001fee22 = 0x10;
    *(uint8_t*)0x7fff001fee21 = 0xb8;
    *(uint64_t*)0x7fff001fee20 = v6682;

    // 0x141c97725: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x3;
    *(uint8_t*)0x7fff001fedc6 = 0xba;
    *(uint8_t*)0x7fff001fedc5 = 0x84;
    *(uint8_t*)0x7fff001fedc4 = 0xc3;
    *(uint8_t*)0x7fff001fedc3 = 0x88;
    *(uint8_t*)0x7fff001fedc2 = 0xec;
    *(uint8_t*)0x7fff001fedc1 = 0xb8;
    *(uint64_t*)0x7fff001fedc0 = v6729;

    // 0x141c97739: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xae;
    *(uint8_t*)0x7fff001fedde = 0x2c;
    *(uint8_t*)0x7fff001feddd = 0xb6;
    *(uint8_t*)0x7fff001feddc = 0xb;
    *(uint8_t*)0x7fff001feddb = 0xcc;
    *(uint8_t*)0x7fff001fedda = 0x56;
    *(uint8_t*)0x7fff001fedd9 = 0x29;
    *(uint64_t*)0x7fff001fedd8 = v6751;

    // 0x141c97762: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6779;

    // 0x141c97793: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6887;

    // 0x141c977b2: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6927;

    // 0x141c9783a: or ebx, r8d
    *(bytes<0>*)<sym> = t329;

    // 0x141c9783d: cmp rdx, rsi
    *(bytes<0>*)<sym> = t330;

    // 0x141c97840: adc r14d, r8d
    *(bytes<0>*)<sym> = t331;

    // 0x141c97846: cmp rdx, rax
    *(bytes<0>*)<sym> = v7107;

    // 0x141c97849: sbb r14d, ebx
    *(bytes<0>*)<sym> = t332;

    // 0x141c97861: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7187;

    // 0x141c9786c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t333;
    *(uint8_t*)0x7fff001fedae = t334;
    *(uint8_t*)0x7fff001fedad = t335;
    *(uint8_t*)0x7fff001fedac = t336;
    *(uint8_t*)0x7fff001fedab = t337;
    *(uint8_t*)0x7fff001fedaa = t338;
    *(uint8_t*)0x7fff001feda9 = t339;
    *(uint64_t*)0x7fff001feda8 = v7207;

    // 0x141c97878: or eax, edi
    *(bytes<0>*)<sym> = t340;

    // 0x141c9787a: add r12d, edi
    *(bytes<0>*)<sym> = t340;

    // 0x141c9788d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t341;
    *(uint8_t*)0x7fff001fee16 = t342;
    *(uint8_t*)0x7fff001fee15 = t343;
    *(uint8_t*)0x7fff001fee14 = t344;
    *(uint8_t*)0x7fff001fee13 = t345;
    *(uint8_t*)0x7fff001fee12 = t346;
    *(uint8_t*)0x7fff001fee11 = t347;
    *(uint64_t*)0x7fff001fee10 = v7260;

    // 0x141c97894: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7279;

    // 0x141c978a2: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7304;

    // 0x141c978b0: and esi, edx
    *(bytes<0>*)<sym> = t348;

    // 0x141c978cf: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t349;

    // 0x141c978d3: or r11d, eax
    *(bytes<0>*)<sym> = t349;

    // 0x141c978d8: cmp ebx, esi
    *(bytes<0>*)<sym> = t350;

    // 0x141c978e0: cmp r12d, esi
    *(bytes<0>*)<sym> = t350;

    // 0x141c978e6: add r8d, edi
    *(bytes<0>*)<sym> = t351;

    // 0x141c978ec: and esi, edx
    *(bytes<0>*)<sym> = t352;

    // 0x141c978ee: sub r8d, r11d
    *(bytes<0>*)<sym> = t353;

    // 0x141c978f1: sub r8d, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x141c978f4: and edx, r8d
    *(bytes<0>*)<sym> = t355;

    // 0x141c9790c: or r13d, r8d
    *(bytes<0>*)<sym> = t356;

    // 0x141c97911: cmp r10d, esi
    *(bytes<0>*)<sym> = t357;

    // 0x141c97917: add eax, edi
    *(bytes<0>*)<sym> = t358;

    // 0x141c9791c: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t359;

    // 0x141c97925: and r10d, edi
    *(bytes<0>*)<sym> = t360;

    // 0x141c97928: or r10d, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x141c9792d: cmp edx, esi
    *(bytes<0>*)<sym> = t362;

    // 0x141c9793a: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0x1b;
    *(uint8_t*)0x7fff001fee46 = 0xb3;
    *(uint8_t*)0x7fff001fee45 = 0x23;
    *(uint8_t*)0x7fff001fee44 = 0x9b;
    *(uint8_t*)0x7fff001fee43 = 0xe2;
    *(uint8_t*)0x7fff001fee42 = 0x10;
    *(uint8_t*)0x7fff001fee41 = 0xb8;
    *(uint64_t*)0x7fff001fee40 = v7581;

    // 0x141c9793d: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6959;

    // 0x141c97944: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t363;
    *(uint8_t*)0x7fff001fee76 = t364;
    *(uint8_t*)0x7fff001fee75 = t365;
    *(uint8_t*)0x7fff001fee74 = t366;
    *(uint8_t*)0x7fff001fee73 = t367;
    *(uint8_t*)0x7fff001fee72 = t368;
    *(uint8_t*)0x7fff001fee71 = t369;
    *(uint64_t*)0x7fff001fee70 = v7065;

    // 0x141c9794b: add r11d, ebx
    *(bytes<0>*)<sym> = t370;

    // 0x141c9794e: neg r11d
    *(bytes<0>*)<sym> = t371;

    // 0x141c97953: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t372;

    // 0x141c9795d: and ecx, ebx
    *(bytes<0>*)<sym> = t373;

    // 0x141c9795f: or ecx, eax
    *(bytes<0>*)<sym> = t374;

    // 0x141c97961: add ecx, r13d
    *(bytes<0>*)<sym> = t375;

    // 0x141c97964: add r14d, r8d
    *(bytes<0>*)<sym> = t356;

    // 0x141c97967: add r14d, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x141c9796a: sub r14d, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x141c979b6: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v7790;

    // 0x141c97a21: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7911;

    // 0x141c97a86: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8048;

    // 0x141c97b03: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t385;
    *(uint8_t*)0x7fff001fef9e = t386;
    *(uint8_t*)0x7fff001fef9d = t387;
    *(uint8_t*)0x7fff001fef9c = t388;
    *(uint8_t*)0x7fff001fef9b = t389;
    *(uint8_t*)0x7fff001fef9a = t390;
    *(uint8_t*)0x7fff001fef99 = t391;
    *(uint64_t*)0x7fff001fef98 = v8188;

    // 0x141c97b77: mov qword ptr [r15 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8331;

    // 0x141c97b96: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t392;
    *(uint8_t*)0x7fff001fefde = t393;
    *(uint8_t*)0x7fff001fefdd = t394;
    *(uint8_t*)0x7fff001fefdc = t395;
    *(uint8_t*)0x7fff001fefdb = t396;
    *(uint8_t*)0x7fff001fefda = t397;
    *(uint8_t*)0x7fff001fefd9 = t398;
    *(uint64_t*)0x7fff001fefd8 = v8360;

    // 0x140391c57: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x140391c5c;

    // 0x140391c64: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x140391c68;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t399;
    *(uint8_t*)0x7fff001feff6 = t400;
    *(uint8_t*)0x7fff001feff5 = t401;
    *(uint8_t*)0x7fff001feff4 = t402;
    *(uint8_t*)0x7fff001feff3 = t403;
    *(uint8_t*)0x7fff001feff2 = t404;
    *(uint8_t*)0x7fff001feff1 = t405;
    *(uint64_t*)0x7fff001feff0 = v8563;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t406;
    *(uint8_t*)0x7fff001fefee = t407;
    *(uint8_t*)0x7fff001fefed = t408;
    *(uint8_t*)0x7fff001fefec = t409;
    *(uint8_t*)0x7fff001fefeb = t410;
    *(uint8_t*)0x7fff001fefea = t411;
    *(uint8_t*)0x7fff001fefe9 = t412;
    *(uint64_t*)0x7fff001fefe8 = v8571;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t413;
    *(uint8_t*)0x7fff001fefe6 = t414;
    *(uint8_t*)0x7fff001fefe5 = t415;
    *(uint8_t*)0x7fff001fefe4 = t416;
    *(uint8_t*)0x7fff001fefe3 = t417;
    *(uint8_t*)0x7fff001fefe2 = t418;
    *(uint8_t*)0x7fff001fefe1 = t419;
    *(uint64_t*)0x7fff001fefe0 = v8603;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8601;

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
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;
```
