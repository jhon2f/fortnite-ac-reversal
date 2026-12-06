# Devirtualized pseudocode — chain bdll_1803f45d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f45d5` |
| seed | `0xf3c2b5b1dbfe9655` |
| insns_emulated | `3875` |
| expected_insns | `1183` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a6a49` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1155 |
| raw mem_writes | 6476 |
| stmts after lifting | 2523 |
| constant-only writes before fold | 1327 |
| constant-only writes after fold  | 1327 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 692 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a6a4b
```

## CSE common sub-expressions

```
    t1 = (v3186 ^ v3184)
    t2 = (v3188 * v3184)
    t3 = (v3216 >> 0x30)
    t4 = (v3243 >> 0x20)
    t5 = zext<?>(v3252)
    t6 = (v3245 >> (zext<64>(extract<7:0>(v3220)) & 0x3f))
    t7 = (v3255 ^ v3195)
    t8 = (v3285 ^ v3283)
    t9 = (v3287 * v3283)
   t10 = (v3298 >> 0x30)
   t11 = (v3281 * v3184)
   t12 = (v3313 >> 0x20)
   t13 = zext<?>(v3322)
   t14 = (v3315 >> (zext<64>(extract<7:0>(v3302)) & 0x3f))
   t15 = (v3334 ^ v3332)
   t16 = (v3336 * v3332)
   t17 = (v3347 >> 0x30)
   t18 = (v3325 ^ v3294)
   t19 = (v3358 * v3283)
   t20 = (v3369 >> 0x20)
   t21 = zext<?>(v3378)
   t22 = (v3371 >> (zext<64>(extract<7:0>(v3351)) & 0x3f))
   t23 = (v3381 ^ v3343)
   t24 = (v3388 * v3332)
   t25 = (v3395 ^ v3365)
   t26 = (v3408 ^ v3406)
   t27 = (v3421 * v3406)
   t28 = (v3432 >> 0x30)
   t29 = (v3443 ^ v3399)
   t30 = (v3452 >> 0x20)
   t31 = zext<?>(v3461)
   t32 = (v3454 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
   t33 = (v3464 ^ v3428)
   t34 = (v3471 * v3406)
   t35 = (v3478 ^ v3365)
   t36 = (v3489 ^ v3482)
   t37 = (v3309 ^ v3365)
   t38 = (v3516 + v3498)
   t39 = (v3491 | v3445)
   t40 = concat(0x0, ((v3538 == 1) ? 0x1 : 0x0))
   t41 = (v3182 ^ v3728)
   t42 = (v3730 * v3728)
   t43 = (v3741 >> 0x30)
   t44 = (v3765 >> 0x20)
   t45 = zext<?>(v3774)
   t46 = (v3767 >> (zext<64>(extract<7:0>(v3745)) & 0x3f))
   t47 = (v3777 ^ v3737)
   t48 = (v3784 * v3728)
   t49 = (v3791 ^ v3365)
   t50 = concat(0x0, ((v3817 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3918)
   t52 = (v3518 * v3919)
   t53 = (v3992 - v3977)
   t54 = (v4015 + v3977)
   t55 = (v4302 - v4320)
   t56 = (v4336 + v4328)
   t57 = (v4535 - v4465)
   t58 = zext<?>(v4866)
   t59 = (v4871 ^ v4869)
   t60 = (v4875 * v4869)
   t61 = (v4905 >> 0x3e)
   t62 = (v4934 >> 0x20)
   t63 = zext<?>(v4943)
   t64 = (v4936 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
   t65 = (v4953 - v4955)
   t66 = (v4988 ^ v4986)
   t67 = (v4990 * v4986)
   t68 = (v5001 >> 0x3e)
   t69 = (v5012 + v4978)
   t70 = (v4946 ^ v4882)
   t71 = (v5029 >> 0x20)
   t72 = zext<?>(v5038)
   t73 = (v5031 >> (zext<64>(extract<7:0>(v5005)) & 0x3f))
   t74 = (v5022 * v4869)
   t75 = (v5041 ^ v4997)
   t76 = (v5052 * v4986)
   t77 = (v5065 ^ v5063)
   t78 = (v5080 * v5063)
   t79 = (v5091 >> 0x3e)
   t80 = (v5048 ^ v5059)
   t81 = (v5109 >> 0x20)
   t82 = zext<?>(v5118)
   t83 = (v5111 >> (zext<64>(extract<7:0>(v5095)) & 0x3f))
   t84 = (v5128 ^ v5102)
   t85 = (v5121 ^ v5087)
   t86 = (v5137 * v5063)
   t87 = (v5144 ^ v5059)
   t88 = (v5155 ^ v5148)
   t89 = (v5222 - v5203)
   t90 = (v5157 | v5130)
   t91 = concat(extract<63:8>(v5203), ((v5254 == 1) ? 0x1 : 0x0))
   t92 = (v5067 ^ v5258)
   t93 = (v5260 * v5258)
   t94 = (v5271 >> 0x3e)
   t95 = (v5282 >> 0x20)
   t96 = zext<?>(v5291)
   t97 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
   t98 = (v5294 ^ v5267)
   t99 = (v5301 * v5258)
  t100 = (v5308 ^ v5059)
  t101 = concat(0x0, ((v5327 == 1) ? 0x1 : 0x0))
  t102 = (v5335 ^ v5331)
  t103 = (v5337 * v5331)
  t104 = (v5348 >> 0x3e)
  t105 = (v5359 >> 0x20)
  t106 = zext<?>(v5368)
  t107 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
  t108 = (v5371 ^ v5344)
  t109 = (v5387 ^ v5385)
  t110 = (v5389 * v5385)
  t111 = (v5400 >> 0x3e)
  t112 = (v5378 * v5331)
  t113 = (v5415 >> 0x20)
  t114 = zext<?>(v5424)
  t115 = (v5417 >> (zext<64>(extract<7:0>(v5404)) & 0x3f))
  t116 = (v5427 ^ v5396)
  t117 = (v5434 * v5385)
  t118 = (v5411 ^ v5441)
  t119 = concat(extract<63:8>(v5396), ((v5474 == 0) ? 0x1 : 0x0))
  t120 = (v5486 ^ v5482)
  t121 = (v5488 * v5482)
  t122 = (v5499 >> 0x3e)
  t123 = (v5510 >> 0x20)
  t124 = zext<?>(v5519)
  t125 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
  t126 = (v5522 ^ v5495)
  t127 = (v5529 * v5482)
  t128 = (v5536 ^ v5441)
  t129 = concat(extract<63:8>(v5333), ((v5555 == 0) ? 0x1 : 0x0))
  t130 = (v5565 ^ v5563)
  t131 = (v5567 * v5563)
  t132 = (v5578 >> 0x3e)
  t133 = (v5593 >> 0x20)
  t134 = zext<?>(v5602)
  t135 = (v5595 >> (zext<64>(extract<7:0>(v5586)) & 0x3f))
  t136 = (v5605 ^ v5574)
  t137 = (v5612 * v5563)
  t138 = (v5619 ^ v5441)
  t139 = zext<?>(v5630)
  t140 = concat(extract<63:8>(v5631), (((v5555 == 0) ? 0x1 : 0x0) | ((v5474 == 0) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v5333), ((v5648 == 0) ? 0x1 : 0x0))
  t142 = (v5658 ^ v5656)
  t143 = (v5660 * v5656)
  t144 = (v5671 >> 0x3e)
  t145 = (v5682 >> 0x20)
  t146 = zext<?>(v5691)
  t147 = (v5684 >> (zext<64>(extract<7:0>(v5675)) & 0x3f))
  t148 = (v5694 ^ v5667)
  t149 = (v5701 * v5656)
  t150 = (v5708 ^ v5059)
  t151 = (v5730 - v4465)
  t152 = (v5764 + v5756)
  t153 = (v5774 + v3542)
  t154 = concat(extract<63:8>(v5631), ((((v5555 == 0) ? 0x1 : 0x0) | ((v5474 == 0) ? 0x1 : 0x0)) | ((v5648 == 0) ? 0x1 : 0x0)))
  t155 = zext<?>(v5800)
  t156 = (v5784 + v5823)
  t157 = -(v5856)
  t158 = (v5916 * v5856)
  t159 = (v5918 - v5888)
  t160 = (v5942 * v5856)
  t161 = (v5948 * v5856)
  t162 = (v5856 + v5934)
  t163 = (v5944 - v5934)
  t164 = (v5950 - v5934)
  t165 = (v6055 - v6057)
  t166 = (v6069 * v6059)
  t167 = (v6057 + v6071)
  t168 = (v6085 - v6075)
  t169 = (v6047 + v6091)
  t170 = (v6087 - v6075)
  t171 = (v6111 - v6107)
  t172 = (v6127 + v6119)
  t173 = (v6071 + v6107)
  t174 = (v6059 - v6137)
  t175 = -(v6075)
  t176 = (v6161 - v6107)
  t177 = (v6107 + v6075)
  t178 = (v6301 >> 0x27)
  t179 = (v6310 * v6274)
  t180 = (v6326 * v6303)
  t181 = (v6303 - v6316)
  t182 = (v6328 - v6316)
  t183 = (v6344 - v6340)
  t184 = (v6366 - v6316)
  t185 = (v6373 - v6340)
  t186 = (v6397 + v6389)
  t187 = (v6312 + v6340)
  t188 = (v6274 - v6407)
  t189 = zext<?>(v6453)
  t190 = zext<?>(v6463)
  t191 = zext<?>(v6466)
  t192 = zext<?>(v6474)
  t193 = zext<?>(v6483)
  t194 = zext<?>(v6491)
  t195 = zext<?>(v6500)
  t196 = zext<?>(v6503)
  t197 = zext<?>(v6512)
  t198 = concat(0x0, (((~(v6529) & ~(v6533)) == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, (((~(v6546) & ~(v6550)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6554)
  t201 = zext<?>(v6557)
  t202 = (v6558 << 0x16)
  t203 = (v6513 | v6568)
  t204 = zext<?>(v6582)
  t205 = (v6451 >> 0x16)
  t206 = zext<?>(v6597)
  t207 = zext<?>(v6600)
  t208 = zext<?>(v6608)
  t209 = zext<?>(v6617)
  t210 = concat(0x0, (((~(v6634) & ~(v6638)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6642)
  t212 = zext<?>(v6651)
  t213 = concat(0x0, ((v6672 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6676)
  t215 = zext<?>(v6684)
  t216 = zext<?>(v6700)
  t217 = (v6709 & v6575)
  t218 = zext<?>(v6718)
  t219 = (v6719 << 0x2c)
  t220 = (v6711 | v6727)
  t221 = (v6741 * v6734)
  t222 = (v6743 - v6324)
  t223 = (v6747 - v6340)
  t224 = (v6340 + v6324)
  t225 = (v6978 & v6980)
  t226 = (v6989 * v6982)
  t227 = (v6982 - v6995)
  t228 = (v7005 + v6995)
  t229 = (v6991 - v7009)
  t230 = (v7039 * v6995)
  t231 = (v7041 - v7031)
  t232 = -(v7031)
  t233 = (v7061 - v6995)
  t234 = (v7063 + v7073)
  t235 = (v7100 + v7092)
  t236 = concat(0x0, ((v5555 == 0) ? 0x1 : 0x0))
  t237 = concat(0x0, (((v5555 == 0) ? 0x1 : 0x0) | ((v5648 == 0) ? 0x1 : 0x0)))
  t238 = concat(0x0, ((((v5555 == 0) ? 0x1 : 0x0) | ((v5648 == 0) ? 0x1 : 0x0)) | ((v5474 == 0) ? 0x1 : 0x0)))
  t239 = zext<?>(v7447)
  t240 = (v7617 ^ v7613)
  t241 = (v7619 * v7613)
  t242 = (v7630 >> 0x3e)
  t243 = (v7649 >> 0x20)
  t244 = zext<?>(v7658)
  t245 = (v7651 >> (zext<64>(extract<7:0>(v7636)) & 0x3f))
  t246 = (v7615 ^ v7668)
  t247 = (v7670 * v7668)
  t248 = (v7681 >> 0x3e)
  t249 = (v7661 ^ v7626)
  t250 = (v7705 >> 0x20)
  t251 = zext<?>(v7714)
  t252 = (v7707 >> (zext<64>(extract<7:0>(v7685)) & 0x3f))
  t253 = (v7698 * v7724)
  t254 = (v7717 ^ v7677)
  t255 = (v7730 * v7668)
  t256 = (v7737 ^ v7726)
  t257 = (v7748 ^ v7741)
  t258 = (v7757 * v7750)
  t259 = (v7787 + v7759)
  t260 = (v7839 + v7831)
  t261 = (v8113 + v8111)
  t262 = (v8117 - v8115)
  t263 = (v8141 - v8133)
  t264 = (v8151 + v8143)
  t265 = (v8169 - v8165)
  t266 = (v8179 - v8167)
  t267 = (v8211 + v8209)
  t268 = (v8245 + v8237)
  t269 = (v8320 * v8322)
  t270 = (v8328 * v8322)
  t271 = (v8334 + v8330)
  t272 = (v8330 - v8344)
  t273 = (v8356 + v8348)
  t274 = (v8378 + v8370)
  t275 = (v8400 + v8392)
  t276 = (v8402 + 0x2020)
  t277 = (v8430 + v8422)
  t278 = (v8452 + v8444)
  t279 = (v8324 + v2792)
  t280 = (v8466 + v8344)
  t281 = (v8522 + v8514)
  t282 = (v8524 + v5833)
  t283 = (v8730 * v8728)
  t284 = (v8736 >> 0x20)
  t285 = (v8745 >> 0x3c)
  t286 = (v8738 >> (zext<64>(extract<7:0>(v8747)) & 0x3f))
  t287 = (v8754 ^ v8732)
  t288 = (v8763 * v8728)
  t289 = (v8770 ^ v8724)
  t290 = (v8761 << 0x27)
  t291 = (v8781 | v8594)
  t292 = (v8795 * v8774)
  t293 = (v8801 ^ v8724)
  t294 = (v8803 ^ v8797)
  t295 = (v8817 * v8774)
  t296 = (v8823 - v8819)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2048)
  t319 = extract<55:48>(v2048)
  t320 = extract<47:40>(v2048)
  t321 = extract<39:32>(v2048)
  t322 = extract<31:24>(v2048)
  t323 = extract<23:16>(v2048)
  t324 = extract<15:8>(v2048)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2054)
  t340 = extract<55:48>(v2054)
  t341 = extract<47:40>(v2054)
  t342 = extract<39:32>(v2054)
  t343 = extract<31:24>(v2054)
  t344 = extract<23:16>(v2054)
  t345 = extract<15:8>(v2054)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2247)
  t354 = extract<55:48>(v2247)
  t355 = extract<47:40>(v2247)
  t356 = extract<39:32>(v2247)
  t357 = extract<31:24>(v2247)
  t358 = extract<23:16>(v2247)
  t359 = extract<15:8>(v2247)
  t360 = extract<63:56>(v2058)
  t361 = extract<55:48>(v2058)
  t362 = extract<47:40>(v2058)
  t363 = extract<39:32>(v2058)
  t364 = extract<31:24>(v2058)
  t365 = extract<23:16>(v2058)
  t366 = extract<15:8>(v2058)
  t367 = extract<63:56>(v2053)
  t368 = extract<55:48>(v2053)
  t369 = extract<47:40>(v2053)
  t370 = extract<39:32>(v2053)
  t371 = extract<31:24>(v2053)
  t372 = extract<23:16>(v2053)
  t373 = extract<15:8>(v2053)
  t374 = extract<63:56>(v2057)
  t375 = extract<55:48>(v2057)
  t376 = extract<47:40>(v2057)
  t377 = extract<39:32>(v2057)
  t378 = extract<31:24>(v2057)
  t379 = extract<23:16>(v2057)
  t380 = extract<15:8>(v2057)
  t381 = extract<31:0>(v3220)
  t382 = extract<31:0>(v3302)
  t383 = extract<31:0>(v3351)
  t384 = extract<63:56>(v3182)
  t385 = extract<55:48>(v3182)
  t386 = extract<47:40>(v3182)
  t387 = extract<39:32>(v3182)
  t388 = extract<31:24>(v3182)
  t389 = extract<23:16>(v3182)
  t390 = extract<15:8>(v3182)
  t391 = extract<31:0>(v3436)
  t392 = extract<63:56>(v3498)
  t393 = extract<55:48>(v3498)
  t394 = extract<47:40>(v3498)
  t395 = extract<39:32>(v3498)
  t396 = extract<31:24>(v3498)
  t397 = extract<23:16>(v3498)
  t398 = extract<15:8>(v3498)
  t399 = extract<63:56>(v3555)
  t400 = extract<55:48>(v3555)
  t401 = extract<47:40>(v3555)
  t402 = extract<39:32>(v3555)
  t403 = extract<31:24>(v3555)
  t404 = extract<23:16>(v3555)
  t405 = extract<15:8>(v3555)
  t406 = extract<63:56>(v3568)
  t407 = extract<55:48>(v3568)
  t408 = extract<47:40>(v3568)
  t409 = extract<39:32>(v3568)
  t410 = extract<31:24>(v3568)
  t411 = extract<23:16>(v3568)
  t412 = extract<15:8>(v3568)
  t413 = extract<63:56>(v3581)
  t414 = extract<55:48>(v3581)
  t415 = extract<47:40>(v3581)
  t416 = extract<39:32>(v3581)
  t417 = extract<31:24>(v3581)
  t418 = extract<23:16>(v3581)
  t419 = extract<15:8>(v3581)
  t420 = extract<63:56>(v3607)
  t421 = extract<55:48>(v3607)
  t422 = extract<47:40>(v3607)
  t423 = extract<39:32>(v3607)
  t424 = extract<31:24>(v3607)
  t425 = extract<23:16>(v3607)
  t426 = extract<15:8>(v3607)
  t427 = extract<63:56>(v3620)
  t428 = extract<55:48>(v3620)
  t429 = extract<47:40>(v3620)
  t430 = extract<39:32>(v3620)
  t431 = extract<31:24>(v3620)
  t432 = extract<23:16>(v3620)
  t433 = extract<15:8>(v3620)
  t434 = extract<31:0>(v3745)
  t435 = (v3795 - v3802)
  t436 = (extract<31:0>(v3916) & extract<31:0>(v3726))
  t437 = extract<63:56>(v3919)
  t438 = extract<55:48>(v3919)
  t439 = extract<47:40>(v3919)
  t440 = extract<39:32>(v3919)
  t441 = extract<31:24>(v3918)
  t442 = extract<23:16>(v3918)
  t443 = extract<15:8>(v3918)
  t444 = extract<63:56>(v4465)
  t445 = extract<55:48>(v4465)
  t446 = extract<47:40>(v4465)
  t447 = extract<39:32>(v4465)
  t448 = extract<31:24>(v4465)
  t449 = extract<23:16>(v4465)
  t450 = extract<15:8>(v4465)
  t451 = zext<?>(v3591)
  t452 = extract<31:0>(v4909)
  t453 = extract<31:0>(v5005)
  t454 = extract<63:56>(v4873)
  t455 = extract<55:48>(v4873)
  t456 = extract<47:40>(v4873)
  t457 = extract<39:32>(v4873)
  t458 = extract<31:24>(v4866)
  t459 = extract<23:16>(v4866)
  t460 = extract<15:8>(v4866)
  t461 = extract<31:0>(v5095)
  t462 = extract<63:56>(v5203)
  t463 = extract<55:48>(v5203)
  t464 = extract<47:40>(v5203)
  t465 = extract<39:32>(v5203)
  t466 = extract<31:24>(v5203)
  t467 = extract<23:16>(v5203)
  t468 = extract<15:8>(v5203)
  t469 = extract<31:0>(v5275)
  t470 = (v5312 - v5319)
  t471 = extract<31:0>(v5352)
  t472 = extract<31:0>(v5404)
  t473 = (v5459 - v5466)
  t474 = ((v5474 == 0) ? 0x1 : 0x0)
  t475 = extract<31:0>(v5503)
  t476 = (v5540 - v5547)
  t477 = ((v5555 == 0) ? 0x1 : 0x0)
  t478 = extract<31:0>(v5586)
  t479 = extract<31:0>(v5557)
  t480 = (v5623 - v5640)
  t481 = ((v5648 == 0) ? 0x1 : 0x0)
  t482 = extract<31:0>(v5675)
  t483 = extract<63:56>(v5712)
  t484 = extract<55:48>(v5712)
  t485 = extract<47:40>(v5712)
  t486 = extract<39:32>(v5712)
  t487 = extract<31:24>(v5712)
  t488 = extract<23:16>(v5712)
  t489 = extract<15:8>(v5712)
  t490 = ((((v5555 == 0) ? 0x1 : 0x0) | ((v5474 == 0) ? 0x1 : 0x0)) | ((v5648 == 0) ? 0x1 : 0x0))
  t491 = zext<?>(v5799)
  t492 = extract<63:56>(v5833)
  t493 = extract<55:48>(v5833)
  t494 = extract<47:40>(v5833)
  t495 = extract<39:32>(v5833)
  t496 = extract<31:24>(v5833)
  t497 = extract<23:16>(v5833)
  t498 = extract<15:8>(v5833)
  t499 = extract<63:56>(v6015)
  t500 = extract<55:48>(v6015)
  t501 = extract<47:40>(v6015)
  t502 = extract<39:32>(v6015)
  t503 = extract<31:24>(v6015)
  t504 = extract<23:16>(v6015)
  t505 = extract<15:8>(v6015)
  t506 = (extract<31:0>(v6268) & 0x3fffff)
  t507 = extract<31:0>(v6451)
  t508 = (v6463 | 0xff)
  t509 = (0xff + extract<31:0>(v6451))
  t510 = (v6474 & 0x3fffff)
  t511 = -(v6466)
  t512 = extract<31:0>((v6451 + v6492))
  t513 = (v6500 + 0xff)
  t514 = (v6503 & 0x3fffff)
  t515 = (v6453 - v6483)
  t516 = (v6512 - v6483)
  t517 = extract<31:0>(v6535)
  t518 = (v6554 - extract<31:0>(v6552))
  t519 = (v6557 & 0x3fffff)
  t520 = extract<31:0>(v6590)
  t521 = (v6597 & 0x3fffff)
  t522 = (extract<31:0>(v6535) + extract<31:0>(v6590))
  t523 = (v6608 & 0x3fffff)
  t524 = (v6582 - v6617)
  t525 = (extract<31:0>(v6590) + extract<31:0>(v6552))
  t526 = -(v6642)
  t527 = (v6651 & 0x3fffff)
  t528 = (extract<31:0>(v6674) & extract<31:0>(v6552))
  t529 = (v6676 | extract<31:0>(v6640))
  t530 = (v6617 - v6600)
  t531 = (v6684 - zext<?>(v6694))
  t532 = -(v6700)
  t533 = extract<63:56>(v7189)
  t534 = extract<55:48>(v7189)
  t535 = extract<47:40>(v7189)
  t536 = extract<39:32>(v7189)
  t537 = extract<31:24>(v7189)
  t538 = extract<23:16>(v7189)
  t539 = extract<15:8>(v7189)
  t540 = extract<63:56>(v7202)
  t541 = extract<55:48>(v7202)
  t542 = extract<47:40>(v7202)
  t543 = extract<39:32>(v7202)
  t544 = extract<31:24>(v7202)
  t545 = extract<23:16>(v7202)
  t546 = extract<15:8>(v7202)
  t547 = extract<63:56>(v6260)
  t548 = extract<55:48>(v6260)
  t549 = extract<47:40>(v6260)
  t550 = extract<39:32>(v6260)
  t551 = extract<31:24>(v6260)
  t552 = extract<23:16>(v6260)
  t553 = extract<15:8>(v6260)
  t554 = extract<63:56>(v6855)
  t555 = extract<55:48>(v6855)
  t556 = extract<47:40>(v6855)
  t557 = extract<39:32>(v6855)
  t558 = extract<31:24>(v6855)
  t559 = extract<23:16>(v6855)
  t560 = extract<15:8>(v6855)
  t561 = extract<63:56>(v7150)
  t562 = extract<55:48>(v7150)
  t563 = extract<47:40>(v7150)
  t564 = extract<39:32>(v7150)
  t565 = extract<31:24>(v7150)
  t566 = extract<23:16>(v7150)
  t567 = extract<15:8>(v7150)
  t568 = extract<63:56>(v7300)
  t569 = extract<55:48>(v7300)
  t570 = extract<47:40>(v7300)
  t571 = extract<39:32>(v7300)
  t572 = extract<31:24>(v7300)
  t573 = extract<23:16>(v7300)
  t574 = extract<15:8>(v7300)
  t575 = ((((v5555 == 0) ? 0x1 : 0x0) | ((v5648 == 0) ? 0x1 : 0x0)) | ((v5474 == 0) ? 0x1 : 0x0))
  t576 = zext<?>(v7446)
  t577 = extract<31:0>(v7636)
  t578 = extract<31:0>(v7685)
  t579 = extract<63:56>(v8259)
  t580 = extract<55:48>(v8259)
  t581 = extract<47:40>(v8259)
  t582 = extract<39:32>(v8259)
  t583 = extract<31:24>(v8259)
  t584 = extract<23:16>(v8259)
  t585 = extract<15:8>(v8259)
  t586 = extract<63:56>(v8588)
  t587 = extract<55:48>(v8588)
  t588 = extract<47:40>(v8588)
  t589 = extract<39:32>(v8588)
  t590 = extract<31:24>(v8588)
  t591 = extract<23:16>(v8588)
  t592 = extract<15:8>(v8588)
  t593 = extract<63:56>(v8592)
  t594 = extract<55:48>(v8592)
  t595 = extract<47:40>(v8592)
  t596 = extract<39:32>(v8592)
  t597 = extract<31:24>(v8592)
  t598 = extract<23:16>(v8592)
  t599 = extract<15:8>(v8592)
  t600 = extract<63:56>(v8608)
  t601 = extract<55:48>(v8608)
  t602 = extract<47:40>(v8608)
  t603 = extract<39:32>(v8608)
  t604 = extract<31:24>(v8608)
  t605 = extract<23:16>(v8608)
  t606 = extract<15:8>(v8608)
  t607 = extract<63:56>(v8566)
  t608 = extract<55:48>(v8566)
  t609 = extract<47:40>(v8566)
  t610 = extract<39:32>(v8566)
  t611 = extract<31:24>(v8566)
  t612 = extract<23:16>(v8566)
  t613 = extract<15:8>(v8566)
  t614 = extract<63:56>(v8622)
  t615 = extract<55:48>(v8622)
  t616 = extract<47:40>(v8622)
  t617 = extract<39:32>(v8622)
  t618 = extract<31:24>(v8622)
  t619 = extract<23:16>(v8622)
  t620 = extract<15:8>(v8622)
  t621 = extract<63:56>(v8600)
  t622 = extract<55:48>(v8600)
  t623 = extract<47:40>(v8600)
  t624 = extract<39:32>(v8600)
  t625 = extract<31:24>(v8600)
  t626 = extract<23:16>(v8600)
  t627 = extract<15:8>(v8600)
  t628 = extract<7:0>(v8819)
  t629 = (0x2 * extract<7:0>(v8819))
  t630 = (0x3 * extract<7:0>(v8819))
  t631 = (0x4 * extract<7:0>(v8819))
  t632 = (0x5 * extract<7:0>(v8819))
  t633 = (0x6 * extract<7:0>(v8819))
  t634 = (0x7 * extract<7:0>(v8819))
  t635 = (0x8 * extract<7:0>(v8819))
  t636 = (0x9 * extract<7:0>(v8819))
  t637 = (0xa * extract<7:0>(v8819))
  t638 = (0xb * extract<7:0>(v8819))
  t639 = (0xc * extract<7:0>(v8819))
  t640 = (0xd * extract<7:0>(v8819))
  t641 = (0xe * extract<7:0>(v8819))
  t642 = (0xf * extract<7:0>(v8819))
  t643 = (0x10 * extract<7:0>(v8819))
  t644 = (0x11 * extract<7:0>(v8819))
  t645 = (0x12 * extract<7:0>(v8819))
  t646 = (0x13 * extract<7:0>(v8819))
  t647 = (0x14 * extract<7:0>(v8819))
  t648 = (0x15 * extract<7:0>(v8819))
  t649 = (0x16 * extract<7:0>(v8819))
  t650 = (0x17 * extract<7:0>(v8819))
  t651 = (0x18 * extract<7:0>(v8819))
  t652 = (0x19 * extract<7:0>(v8819))
  t653 = (0x1a * extract<7:0>(v8819))
  t654 = (0x1b * extract<7:0>(v8819))
  t655 = (0x1c * extract<7:0>(v8819))
  t656 = (0x1d * extract<7:0>(v8819))
  t657 = (0x1e * extract<7:0>(v8819))
  t658 = (0x1f * extract<7:0>(v8819))
  t659 = (0x20 * extract<7:0>(v8819))
  t660 = (0x21 * extract<7:0>(v8819))
  t661 = (0x22 * extract<7:0>(v8819))
  t662 = (0x23 * extract<7:0>(v8819))
  t663 = (0x24 * extract<7:0>(v8819))
  t664 = (0x25 * extract<7:0>(v8819))
  t665 = (0x26 * extract<7:0>(v8819))
  t666 = (0x27 * extract<7:0>(v8819))
  t667 = (0x28 * extract<7:0>(v8819))
  t668 = (0x29 * extract<7:0>(v8819))
  t669 = (0x2a * extract<7:0>(v8819))
  t670 = (0x2b * extract<7:0>(v8819))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809fd886: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811b3bab: mov rbp, rsp
    rbp = v2770;

    // 0x1811b3bb5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1811b3bc1: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1811b3bc9: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1811b3bd1: mov r13, r12
    r13 = v2673;

    // 0x1811b3bf7: mov rdi, rdx
    rdi = v2848;

    // 0x1811b3c0c: mov r14, rdx
    r14 = v2869;

    // 0x1811b3c2c: mov r15, rdi
    r15 = v2850;

    // 0x1811b3c43: mov rsi, rax
    rsi = v2930;

    // 0x1811b3c56: imul r10, rdx
    r10 = v2944;

    // 0x1811b3c6d: mov rcx, rax
    rcx = v2973;

    // 0x1811b3c80: imul rsi, rdx
    rsi = v2993;

    // 0x1811b3c87: mov r12, r11
    r12 = v2805;

    // 0x1811b3cd5: imul rbx, rsi
    rbx = v3092;

    // 0x1811b3ce9: mov rdx, r9
    rdx = v2807;

    // 0x1811b3d07: sub rax, rsi
    rax = v3156;

    // 0x1811b3d17: mov r13, qword ptr [r13 + 0x120]
    r13 = v2058;

    // 0x1811b3d28: mov r11, r13
    r11 = v3182;

    // 0x1811b3d2b: xor r11, r9
    r11 = t1;

    // 0x1811b3d2e: imul r11, r9
    r11 = t2;

    // 0x1811b3d38: mov rdx, r11
    rdx = v3195;

    // 0x1811b3d3d: shr rdx, cl
    rdx = t3;

    // 0x1811b3d43: add rbx, rsi
    rbx = v3227;

    // 0x1811b3d46: mov rsi, r11
    rsi = v3195;

    // 0x1811b3d49: shr rsi, 0x20
    rsi = t4;

    // 0x1811b3d4d: mov ecx, edx
    rcx = t5;

    // 0x1811b3d4f: shr rsi, cl
    rsi = t6;

    // 0x1811b3d56: add rbx, rdi
    rbx = v3235;

    // 0x1811b3d59: xor rsi, r11
    rsi = t7;

    // 0x1811b3d5c: mov r15, rsi
    r15 = v3274;

    // 0x1811b3d69: mov r11, r13
    r11 = v3182;

    // 0x1811b3d6c: xor r11, r12
    r11 = t8;

    // 0x1811b3d6f: imul r11, r12
    r11 = t9;

    // 0x1811b3d73: mov rdx, r11
    rdx = v3294;

    // 0x1811b3d78: shr rdx, cl
    rdx = t10;

    // 0x1811b3d7b: imul r15, r9
    r15 = t11;

    // 0x1811b3d7f: mov rsi, r11
    rsi = v3294;

    // 0x1811b3d82: shr rsi, 0x20
    rsi = t12;

    // 0x1811b3d86: mov ecx, edx
    rcx = t13;

    // 0x1811b3d88: shr rsi, cl
    rsi = t14;

    // 0x1811b3d95: mov r14, r13
    r14 = v3182;

    // 0x1811b3d98: xor r14, r9
    r14 = t15;

    // 0x1811b3d9b: imul r14, r9
    r14 = t16;

    // 0x1811b3d9f: mov rdx, r14
    rdx = v3343;

    // 0x1811b3da4: shr rdx, cl
    rdx = t17;

    // 0x1811b3da7: xor rsi, r11
    rsi = t18;

    // 0x1811b3daa: imul rsi, r12
    rsi = t19;

    // 0x1811b3dae: mov rdi, r14
    rdi = v3343;

    // 0x1811b3db1: shr rdi, 0x20
    rdi = t20;

    // 0x1811b3db5: mov ecx, edx
    rcx = t21;

    // 0x1811b3db7: shr rdi, cl
    rdi = t22;

    // 0x1811b3dba: xor rdi, r14
    rdi = t23;

    // 0x1811b3dbd: imul rdi, r9
    rdi = t24;

    // 0x1811b3dc1: xor rdi, rsi
    rdi = t25;

    // 0x1811b3dce: mov r11, r13
    r11 = v3182;

    // 0x1811b3dd8: xor r11, r9
    r11 = t26;

    // 0x1811b3ddb: imul r11, r9
    r11 = t27;

    // 0x1811b3ddf: mov rdx, r11
    rdx = v3428;

    // 0x1811b3de4: shr rdx, cl
    rdx = t28;

    // 0x1811b3df1: xor r14, rdi
    r14 = t29;

    // 0x1811b3df4: mov rdi, r11
    rdi = v3428;

    // 0x1811b3df7: shr rdi, 0x20
    rdi = t30;

    // 0x1811b3dfb: mov ecx, edx
    rcx = t31;

    // 0x1811b3dfd: shr rdi, cl
    rdi = t32;

    // 0x1811b3e00: xor rdi, r11
    rdi = t33;

    // 0x1811b3e03: imul rdi, r9
    rdi = t34;

    // 0x1811b3e07: xor rdi, rsi
    rdi = t35;

    // 0x1811b3e14: xor rcx, rdi
    rcx = t36;

    // 0x1811b3e17: xor r15, rsi
    r15 = t37;

    // 0x1811b3e2b: add r9, r15
    r9 = t38;

    // 0x1811b3e31: or rcx, r14
    rcx = t39;

    // 0x1811b3e34: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x1811b3e38: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1811b3e42: mov rcx, qword ptr [rdx + 0x38]
    rcx = v2050;

    // 0x1811b3e4a: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x1811b3e55: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x1811b3e71: mov rcx, qword ptr [rdx + 0xc8]
    rcx = v2051;

    // 0x1811b3e7f: mov rcx, qword ptr [rdx + 0x138]
    rcx = v2053;

    // 0x1811b3ea9: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2411;

    // 0x1811b3ef6: sete r11b
    r11 = t40;

    // 0x1811b3f04: xor r13, rdi
    r13 = t41;

    // 0x1811b3f07: imul r13, rdi
    r13 = t42;

    // 0x1811b3f0b: mov rdx, r13
    rdx = v3737;

    // 0x1811b3f10: shr rdx, cl
    rdx = t43;

    // 0x1811b3f21: mov rax, r13
    rax = v3737;

    // 0x1811b3f24: shr rax, 0x20
    rax = t44;

    // 0x1811b3f28: mov ecx, edx
    rcx = t45;

    // 0x1811b3f2a: shr rax, cl
    rax = t46;

    // 0x1811b3f2d: xor rax, r13
    rax = t47;

    // 0x1811b3f30: imul rax, rdi
    rax = t48;

    // 0x1811b3f34: xor rax, rsi
    rax = t49;

    // 0x1811b3f54: sete dl
    rdx = t50;

    // 0x1811b3f57: mov rsi, rdx
    rsi = v3823;

    // 0x1811b3f64: mov r10, r13
    r10 = v3821;

    // 0x1811b3f67: xor r10, r8
    r10 = v3827;

    // 0x1811b3f6e: mov r12, qword ptr [rbp - 0x18]
    r12 = v2807;

    // 0x1811b3f79: mov rdx, r10
    rdx = v3838;

    // 0x1811b3f81: mov rdi, r10
    rdi = v3838;

    // 0x1811b3f97: mov r14, r13
    r14 = v3821;

    // 0x1811b3f9a: xor r14, rbx
    r14 = v3890;

    // 0x1811b3fa1: mov rdx, r14
    rdx = v3901;

    // 0x1811b3fa9: mov r15, rsi
    r15 = v3825;

    // 0x1811b3fac: and r15d, r11d
    r15 = t51;

    // 0x1811b3fb6: mov rsi, r14
    rsi = v3901;

    // 0x1811b3fd0: imul r9, r15
    r9 = t52;

    // 0x1811b3fd4: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3060;

    // 0x1811b3feb: sub r10, r9
    r10 = t53;

    // 0x1811b3ff5: imul r10, rcx
    r10 = v3994;

    // 0x1811b4019: mov r15, r13
    r15 = v3821;

    // 0x1811b401c: mov r8, r13
    r8 = v3821;

    // 0x1811b401f: xor r8, rdi
    r8 = v4042;

    // 0x1811b4026: mov rdx, r8
    rdx = v4055;

    // 0x1811b402e: mov r11, r8
    r11 = v4055;

    // 0x1811b4066: mov r8, r15
    r8 = v4044;

    // 0x1811b4070: xor r8, rdi
    r8 = v4134;

    // 0x1811b4077: mov rdx, r8
    rdx = v4156;

    // 0x1811b407f: mov r11, r8
    r11 = v4156;

    // 0x1811b40bd: xor r15, rdi
    r15 = v4249;

    // 0x1811b40c4: mov rdx, r15
    rdx = v4258;

    // 0x1811b40cc: mov rax, r15
    rax = v4258;

    // 0x1811b40e9: add r10, r9
    r10 = t54;

    // 0x1811b40ec: sub rax, r10
    rax = t55;

    // 0x1811b40f9: add r13, rax
    r13 = t56;

    // 0x1811b4118: mov rdi, r11
    rdi = v4348;

    // 0x1811b411b: xor rdi, rsi
    rdi = v4352;

    // 0x1811b4129: mov rdx, rdi
    rdx = v4363;

    // 0x1811b4137: mov r14, rcx
    r14 = v4397;

    // 0x1811b413e: mov r9, rdi
    r9 = v4363;

    // 0x1811b4154: mov rbx, r11
    rbx = v4348;

    // 0x1811b4157: xor rbx, r8
    rbx = v4435;

    // 0x1811b415e: mov rdx, rbx
    rdx = v4446;

    // 0x1811b416a: add r13, r10
    r13 = v4320;

    // 0x1811b4171: mov r10, rbx
    r10 = v4446;

    // 0x1811b417d: xor r9, rdi
    r9 = v4363;

    // 0x1811b418e: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2869;

    // 0x1811b41a1: sub rdx, r13
    rdx = t57;

    // 0x1811b41af: mov r13, rdx
    r13 = v4558;

    // 0x1811b41dd: mov r8, r11
    r8 = v4348;

    // 0x1811b41e0: xor r8, rsi
    r8 = v4609;

    // 0x1811b41e7: mov rdx, r8
    rdx = v4620;

    // 0x1811b41ef: mov r10, r8
    r10 = v4620;

    // 0x1811b422b: mov r8, r11
    r8 = v4348;

    // 0x1811b422e: xor r8, rsi
    r8 = v4697;

    // 0x1811b4235: mov rdx, r8
    rdx = v4708;

    // 0x1811b423d: mov r10, r8
    r10 = v4708;

    // 0x1811b4282: xor r11, rsi
    r11 = v4811;

    // 0x1811b4289: mov rdx, r11
    rdx = v4820;

    // 0x1811b4291: mov rax, r11
    rax = v4820;

    // 0x1811b429d: xor rax, r11
    rax = v4820;

    // 0x1811b42a4: mov rdx, rax
    rdx = v4860;

    // 0x1811b42a7: movzx eax, byte ptr [rbp - 0xa8]
    rax = t58;

    // 0x1811b42b8: mov r10, rax
    r10 = v4867;

    // 0x1811b42bb: mov rdi, rax
    rdi = v4867;

    // 0x1811b42be: xor r10, r12
    r10 = t59;

    // 0x1811b42c1: imul r10, r12
    r10 = t60;

    // 0x1811b42c5: mov rax, qword ptr [rbp - 0x18]
    rax = v2807;

    // 0x1811b42d4: mov rax, r10
    rax = v4882;

    // 0x1811b42da: shr rax, cl
    rax = t61;

    // 0x1811b42e7: mov rsi, r10
    rsi = v4882;

    // 0x1811b42ea: shr rsi, 0x20
    rsi = t62;

    // 0x1811b42ee: mov ecx, eax
    rcx = t63;

    // 0x1811b42f0: shr rsi, cl
    rsi = t64;

    // 0x1811b42f3: mov r9, rdx
    r9 = v4916;

    // 0x1811b42f6: mov r8, qword ptr [rbp - 0x10]
    r8 = v4465;

    // 0x1811b42fa: sub r9, r8
    r9 = t65;

    // 0x1811b42fd: mov rdx, r13
    rdx = v4562;

    // 0x1811b4304: sub r9, r13
    r9 = v4957;

    // 0x1811b4311: mov rbx, rdi
    rbx = v4873;

    // 0x1811b4314: xor rbx, r11
    rbx = t66;

    // 0x1811b4317: imul rbx, r11
    rbx = t67;

    // 0x1811b431b: mov rax, rbx
    rax = v4997;

    // 0x1811b4321: shr rax, cl
    rax = t68;

    // 0x1811b432e: add r13, r9
    r13 = t69;

    // 0x1811b4331: xor rsi, r10
    rsi = t70;

    // 0x1811b4334: mov r10, rbx
    r10 = v4997;

    // 0x1811b4337: shr r10, 0x20
    r10 = t71;

    // 0x1811b433b: mov ecx, eax
    rcx = t72;

    // 0x1811b433d: shr r10, cl
    r10 = t73;

    // 0x1811b4340: imul rsi, r12
    rsi = t74;

    // 0x1811b4344: xor r10, rbx
    r10 = t75;

    // 0x1811b4347: imul r10, r11
    r10 = t76;

    // 0x1811b4355: mov r9, rdi
    r9 = v4873;

    // 0x1811b4358: mov r12, rdi
    r12 = v4873;

    // 0x1811b4362: xor r9, rbx
    r9 = t77;

    // 0x1811b4365: imul r9, rbx
    r9 = t78;

    // 0x1811b4369: mov rax, r9
    rax = v5087;

    // 0x1811b436f: shr rax, cl
    rax = t79;

    // 0x1811b4372: xor rsi, r10
    rsi = t80;

    // 0x1811b4375: mov r11, r9
    r11 = v5087;

    // 0x1811b4378: shr r11, 0x20
    r11 = t81;

    // 0x1811b437c: mov ecx, eax
    rcx = t82;

    // 0x1811b437e: shr r11, cl
    r11 = t83;

    // 0x1811b438b: xor rax, rsi
    rax = t84;

    // 0x1811b438e: xor r11, r9
    r11 = t85;

    // 0x1811b4391: imul r11, rbx
    r11 = t86;

    // 0x1811b4395: xor r11, r10
    r11 = t87;

    // 0x1811b43a2: xor rcx, r11
    rcx = t88;

    // 0x1811b43b4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2807;

    // 0x1811b43ba: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2850;

    // 0x1811b43c8: add rdi, r8
    rdi = v4955;

    // 0x1811b43d9: sub r11, rdi
    r11 = t89;

    // 0x1811b43e7: or rcx, rax
    rcx = t90;

    // 0x1811b43ea: sete dil
    rdi = t91;

    // 0x1811b43f8: xor r12, r8
    r12 = t92;

    // 0x1811b43fb: imul r12, r8
    r12 = t93;

    // 0x1811b43ff: mov rax, r12
    rax = v5267;

    // 0x1811b4405: shr rax, cl
    rax = t94;

    // 0x1811b4408: mov rbx, r12
    rbx = v5267;

    // 0x1811b440b: shr rbx, 0x20
    rbx = t95;

    // 0x1811b440f: mov ecx, eax
    rcx = t96;

    // 0x1811b4411: shr rbx, cl
    rbx = t97;

    // 0x1811b4414: xor rbx, r12
    rbx = t98;

    // 0x1811b4417: imul rbx, r8
    rbx = t99;

    // 0x1811b441b: xor rbx, r10
    rbx = t100;

    // 0x1811b442b: sete r15b
    r15 = t101;

    // 0x1811b4439: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3607;

    // 0x1811b4440: mov rbx, rdx
    rbx = v5333;

    // 0x1811b4443: xor rbx, r9
    rbx = t102;

    // 0x1811b4446: imul rbx, r9
    rbx = t103;

    // 0x1811b444a: mov rax, rbx
    rax = v5344;

    // 0x1811b4450: shr rax, cl
    rax = t104;

    // 0x1811b4453: mov r8, rbx
    r8 = v5344;

    // 0x1811b4456: shr r8, 0x20
    r8 = t105;

    // 0x1811b445a: mov ecx, eax
    rcx = t106;

    // 0x1811b445c: shr r8, cl
    r8 = t107;

    // 0x1811b445f: xor r8, rbx
    r8 = t108;

    // 0x1811b446c: mov r12, rdx
    r12 = v5333;

    // 0x1811b446f: xor r12, rbx
    r12 = t109;

    // 0x1811b4472: imul r12, rbx
    r12 = t110;

    // 0x1811b4476: mov rax, r12
    rax = v5396;

    // 0x1811b447c: shr rax, cl
    rax = t111;

    // 0x1811b447f: imul r8, r9
    r8 = t112;

    // 0x1811b4483: mov r9, r12
    r9 = v5396;

    // 0x1811b4486: shr r9, 0x20
    r9 = t113;

    // 0x1811b448a: mov ecx, eax
    rcx = t114;

    // 0x1811b448c: shr r9, cl
    r9 = t115;

    // 0x1811b448f: xor r9, r12
    r9 = t116;

    // 0x1811b4492: imul r9, rbx
    r9 = t117;

    // 0x1811b449c: xor r8, r9
    r8 = t118;

    // 0x1811b44ac: setne r12b
    r12 = t119;

    // 0x1811b44be: mov rdi, rdx
    rdi = v5333;

    // 0x1811b44c1: mov r8, rdx
    r8 = v5333;

    // 0x1811b44c4: xor r8, rsi
    r8 = t120;

    // 0x1811b44c7: imul r8, rsi
    r8 = t121;

    // 0x1811b44cb: mov rax, r8
    rax = v5495;

    // 0x1811b44d1: shr rax, cl
    rax = t122;

    // 0x1811b44d4: mov rbx, r8
    rbx = v5495;

    // 0x1811b44d7: shr rbx, 0x20
    rbx = t123;

    // 0x1811b44db: mov ecx, eax
    rcx = t124;

    // 0x1811b44dd: shr rbx, cl
    rbx = t125;

    // 0x1811b44e0: xor rbx, r8
    rbx = t126;

    // 0x1811b44e3: imul rbx, rsi
    rbx = t127;

    // 0x1811b44e7: xor rbx, r9
    rbx = t128;

    // 0x1811b44f7: setne dl
    rdx = t129;

    // 0x1811b4507: mov r8, rdi
    r8 = v5484;

    // 0x1811b450a: xor r8, rsi
    r8 = t130;

    // 0x1811b450d: imul r8, rsi
    r8 = t131;

    // 0x1811b4511: mov rax, r8
    rax = v5574;

    // 0x1811b451b: shr rax, cl
    rax = t132;

    // 0x1811b451e: mov rbx, r8
    rbx = v5574;

    // 0x1811b4521: shr rbx, 0x20
    rbx = t133;

    // 0x1811b4525: mov ecx, eax
    rcx = t134;

    // 0x1811b4527: shr rbx, cl
    rbx = t135;

    // 0x1811b452a: xor rbx, r8
    rbx = t136;

    // 0x1811b452d: imul rbx, rsi
    rbx = t137;

    // 0x1811b4531: xor rbx, r9
    rbx = t138;

    // 0x1811b4534: mov esi, edx
    rsi = t139;

    // 0x1811b4536: or sil, r12b
    rsi = t140;

    // 0x1811b4546: setne dl
    rdx = t141;

    // 0x1811b4556: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4873;

    // 0x1811b455d: xor r9, r8
    r9 = t142;

    // 0x1811b4560: imul r9, r8
    r9 = t143;

    // 0x1811b4564: mov rax, r9
    rax = v5667;

    // 0x1811b456a: shr rax, cl
    rax = t144;

    // 0x1811b456d: mov rdi, r9
    rdi = v5667;

    // 0x1811b4570: shr rdi, 0x20
    rdi = t145;

    // 0x1811b4574: mov ecx, eax
    rcx = t146;

    // 0x1811b4576: shr rdi, cl
    rdi = t147;

    // 0x1811b4579: xor rdi, r9
    rdi = t148;

    // 0x1811b457c: imul rdi, r8
    rdi = t149;

    // 0x1811b4580: xor rdi, r10
    rdi = t150;

    // 0x1811b458a: mov rax, rdi
    rax = v5712;

    // 0x1811b458d: sub rax, qword ptr [rbp - 0x10]
    rax = t151;

    // 0x1811b4591: sub rax, qword ptr [rbp - 0x28]
    rax = v5732;

    // 0x1811b4595: sub rax, r13
    rax = v5740;

    // 0x1811b4598: sub rax, r11
    rax = v5748;

    // 0x1811b45a5: add rcx, rax
    rcx = t152;

    // 0x1811b45a8: mov r13, qword ptr [rbp - 0x40]
    r13 = v5203;

    // 0x1811b45ac: add r13, qword ptr [rbp - 0xd0]
    r13 = t153;

    // 0x1811b45b3: add r13, r11
    r13 = v5776;

    // 0x1811b45b6: or sil, dl
    rsi = t154;

    // 0x1811b45b9: movzx edi, sil
    rdi = t155;

    // 0x1811b45d4: add r13, rax
    r13 = t156;

    // 0x1811b45d7: add r13, rcx
    r13 = v5825;

    // 0x1811b45de: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4044;

    // 0x1811b45e5: mov rax, r15
    rax = v5852;

    // 0x1811b45e8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3555;

    // 0x1811b45ec: sub rax, rdx
    rax = t157;

    // 0x1811b45ef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4397;

    // 0x1811b45f3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4002;

    // 0x1811b45f7: or rcx, rsi
    rcx = v5868;

    // 0x1811b4601: imul rax, rcx
    rax = v5858;

    // 0x1811b4605: mov r12, qword ptr [rbp - 0x80]
    r12 = v5166;

    // 0x1811b4609: mov r8, r12
    r8 = v5892;

    // 0x1811b460c: mov r9, qword ptr [rbp - 0x60]
    r9 = v4545;

    // 0x1811b4610: or r8, r9
    r8 = v5896;

    // 0x1811b4621: imul rcx, rdx
    rcx = t158;

    // 0x1811b4625: sub rcx, rax
    rcx = t159;

    // 0x1811b462c: add rcx, rax
    rcx = v5888;

    // 0x1811b4639: imul rax, rdx
    rax = t160;

    // 0x1811b4647: imul r8, rdx
    r8 = t161;

    // 0x1811b464b: add rdx, rcx
    rdx = t162;

    // 0x1811b464e: sub rax, rcx
    rax = t163;

    // 0x1811b4651: sub r8, rcx
    r8 = t164;

    // 0x1811b4654: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5232;

    // 0x1811b465c: add rdx, rax
    rdx = v5954;

    // 0x1811b465f: sub r8, rax
    r8 = v5970;

    // 0x1811b466a: add r8, rdx
    r8 = v5984;

    // 0x1811b467b: mov r13, qword ptr [rbp - 0x18]
    r13 = v2807;

    // 0x1811b468f: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3568;

    // 0x1811b4696: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3620;

    // 0x1811b469d: sub r10, r11
    r10 = t165;

    // 0x1811b46a0: mov r8, qword ptr [rbp - 0x98]
    r8 = v3919;

    // 0x1811b46a7: mov rcx, r8
    rcx = v6067;

    // 0x1811b46aa: imul rcx, r10
    rcx = t166;

    // 0x1811b46ae: add r11, rcx
    r11 = t167;

    // 0x1811b46bb: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x1811b46c3: sub rax, r11
    rax = t168;

    // 0x1811b46c6: add r14, rax
    r14 = t169;

    // 0x1811b46c9: imul r14, rsi
    r14 = v6099;

    // 0x1811b46cd: sub rdx, r11
    rdx = t170;

    // 0x1811b46d0: sub rdx, r14
    rdx = t171;

    // 0x1811b46dd: add rax, rdx
    rax = t172;

    // 0x1811b46e0: add rcx, r14
    rcx = t173;

    // 0x1811b46e3: sub r10, rcx
    r10 = t174;

    // 0x1811b46e6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4397;

    // 0x1811b46ee: mov rcx, r15
    rcx = v5852;

    // 0x1811b46f1: sub rcx, r11
    rcx = t175;

    // 0x1811b46f4: sub rcx, r14
    rcx = t176;

    // 0x1811b46f7: sub rcx, rax
    rcx = v6169;

    // 0x1811b46fe: or rdi, rbx
    rdi = v5978;

    // 0x1811b4705: or rdi, r12
    rdi = v5892;

    // 0x1811b4708: mov rbx, r12
    rbx = v5892;

    // 0x1811b470b: sub r10, rax
    r10 = v6145;

    // 0x1811b470e: sub r10, rcx
    r10 = v6216;

    // 0x1811b4715: add r14, r11
    r14 = t177;

    // 0x1811b4718: add r14, rax
    r14 = v6236;

    // 0x1811b471b: add r14, rcx
    r14 = v6244;

    // 0x1811b471e: add r14, r10
    r14 = v6252;

    // 0x1811b4721: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3581;

    // 0x1811b4728: mov r11, rdx
    r11 = v6268;

    // 0x1811b472b: mov r9, r15
    r9 = v5852;

    // 0x1811b472e: sub r11, r15
    r11 = v6270;

    // 0x1811b4731: mov r12, r13
    r12 = v6036;

    // 0x1811b473d: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3182;

    // 0x1811b4744: shr r10, cl
    r10 = t178;

    // 0x1811b4747: mov rax, r8
    rax = v6067;

    // 0x1811b474a: imul rax, r11
    rax = t179;

    // 0x1811b474e: add r9, rax
    r9 = v6312;

    // 0x1811b4751: mov r13, r9
    r13 = v6316;

    // 0x1811b475e: imul r15, r10
    r15 = t180;

    // 0x1811b4762: sub r10, r9
    r10 = t181;

    // 0x1811b4765: imul r10, qword ptr [rbp - 0x38]
    r10 = v6332;

    // 0x1811b476a: sub r15, r9
    r15 = t182;

    // 0x1811b476d: sub r15, r10
    r15 = t183;

    // 0x1811b4781: sub rcx, r9
    rcx = t184;

    // 0x1811b4784: sub rcx, r10
    rcx = t185;

    // 0x1811b4787: sub rcx, r15
    rcx = v6381;

    // 0x1811b4794: add r9, rcx
    r9 = t186;

    // 0x1811b4797: add rax, r10
    rax = t187;

    // 0x1811b479a: sub r11, rax
    r11 = t188;

    // 0x1811b47a2: sub r11, r15
    r11 = v6415;

    // 0x1811b47a5: sub r11, r9
    r11 = v6427;

    // 0x1811b47a8: mov r12, r11
    r12 = v6435;

    // 0x1811b47b4: mov rsi, rdx
    rsi = v6268;

    // 0x1811b47b7: and edx, ebx
    rdx = t189;

    // 0x1811b47be: mov ecx, esi
    rcx = t190;

    // 0x1811b47c0: or ecx, eax
    rcx = t191;

    // 0x1811b47c2: add eax, esi
    rax = t192;

    // 0x1811b47c4: and eax, ebx
    rax = t193;

    // 0x1811b47c6: neg ecx
    rcx = t194;

    // 0x1811b47c8: lea r8d, [rsi + rcx]
    r8 = t195;

    // 0x1811b47cc: add r8d, 0xff
    r8 = t196;

    // 0x1811b47d3: and r8d, ebx
    r8 = t197;

    // 0x1811b47da: seta cl
    rcx = t198;

    // 0x1811b47e2: seta dil
    rdi = t199;

    // 0x1811b47e6: mov eax, ecx
    rax = t200;

    // 0x1811b47e8: sub eax, edi
    rax = t201;

    // 0x1811b47ea: mov edx, eax
    rdx = t201;

    // 0x1811b47ec: shl rax, 0x16
    rax = t202;

    // 0x1811b47f0: or r8, rax
    r8 = t203;

    // 0x1811b47f3: and edx, ebx
    rdx = t204;

    // 0x1811b47f5: shr rsi, 0x16
    rsi = t205;

    // 0x1811b47f9: mov eax, esi
    rax = t206;

    // 0x1811b47fb: and eax, ebx
    rax = t207;

    // 0x1811b47fd: add ecx, esi
    rcx = t208;

    // 0x1811b47ff: and ecx, ebx
    rcx = t209;

    // 0x1811b4805: seta bl
    rbx = t210;

    // 0x1811b4808: add esi, edi
    rsi = t211;

    // 0x1811b480a: neg esi
    rsi = t212;

    // 0x1811b4814: sete dl
    rdx = t213;

    // 0x1811b4817: and edx, edi
    rdx = t214;

    // 0x1811b4819: or edx, ebx
    rdx = t215;

    // 0x1811b481d: sbb edx, 0
    rdx = t216;

    // 0x1811b482a: and rcx, r8
    rcx = t217;

    // 0x1811b482d: neg edx
    rdx = t218;

    // 0x1811b482f: shl rdx, 0x2c
    rdx = t219;

    // 0x1811b4833: or rcx, rdx
    rcx = t220;

    // 0x1811b4840: imul rax, rcx
    rax = t221;

    // 0x1811b4844: sub rax, r13
    rax = t222;

    // 0x1811b4847: sub rax, r10
    rax = t223;

    // 0x1811b484a: add r10, r13
    r10 = t224;

    // 0x1811b484d: sub rax, r15
    rax = v6755;

    // 0x1811b4850: add r10, r15
    r10 = v6763;

    // 0x1811b4853: sub rax, r9
    rax = v6771;

    // 0x1811b4856: add r10, r9
    r10 = v6779;

    // 0x1811b4859: sub rax, r12
    rax = v6787;

    // 0x1811b485c: sub r11, r12
    r11 = v6435;

    // 0x1811b485f: add r10, r12
    r10 = v6795;

    // 0x1811b4862: mov r8, qword ptr [rbp - 0x58]
    r8 = v5232;

    // 0x1811b486a: sub r11, rax
    r11 = v6811;

    // 0x1811b486d: add r10, rax
    r10 = v6819;

    // 0x1811b4870: mov r12, qword ptr [rbp - 0x28]
    r12 = v5812;

    // 0x1811b4878: add r10, r11
    r10 = v6841;

    // 0x1811b487b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5898;

    // 0x1811b487f: mov rax, rbx
    rax = v6863;

    // 0x1811b4882: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3594;

    // 0x1811b48a9: mov rax, rsi
    rax = v6867;

    // 0x1811b48ac: add rcx, rsi
    rcx = v6867;

    // 0x1811b48bd: mov rdi, rax
    rdi = v6885;

    // 0x1811b48ce: add rsi, rdx
    rsi = v6881;

    // 0x1811b48d1: add rax, rdx
    rax = v6881;

    // 0x1811b48d8: add rcx, rsi
    rcx = v6925;

    // 0x1811b48db: sub rax, rsi
    rax = v6917;

    // 0x1811b48e2: add rax, rcx
    rax = v6929;

    // 0x1811b48ef: mov r13, qword ptr [rbp - 0x18]
    r13 = v2807;

    // 0x1811b4903: mov rcx, r15
    rcx = v6970;

    // 0x1811b4906: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3182;

    // 0x1811b490d: and rcx, r11
    rcx = t225;

    // 0x1811b491a: imul rdx, rcx
    rdx = t226;

    // 0x1811b491e: mov r9, qword ptr [rbp - 0x88]
    r9 = v3607;

    // 0x1811b4925: sub rcx, r9
    rcx = t227;

    // 0x1811b4928: imul rcx, qword ptr [rbp - 0x38]
    rcx = v6997;

    // 0x1811b492d: lea rsi, [rcx + r9]
    rsi = t228;

    // 0x1811b4931: sub rdx, rsi
    rdx = t229;

    // 0x1811b4939: add rsi, rdx
    rsi = v7009;

    // 0x1811b493c: add rdx, rcx
    rdx = v7005;

    // 0x1811b4949: imul rcx, r9
    rcx = t230;

    // 0x1811b494d: sub rcx, rdx
    rcx = t231;

    // 0x1811b4950: neg rdx
    rdx = t232;

    // 0x1811b4953: mov rdi, rdx
    rdi = v7053;

    // 0x1811b4956: sub rdi, r9
    rdi = t233;

    // 0x1811b4966: add rdi, r9
    rdi = t234;

    // 0x1811b496d: sub rdi, rcx
    rdi = v7080;

    // 0x1811b497a: add r9, rdi
    r9 = t235;

    // 0x1811b497d: add rsi, rcx
    rsi = v7023;

    // 0x1811b4980: sub rdx, rcx
    rdx = v7053;

    // 0x1811b4987: add rsi, r9
    rsi = v7110;

    // 0x1811b498a: sub rdx, r9
    rdx = v7118;

    // 0x1811b4991: add rdx, rsi
    rdx = v7130;

    // 0x1811b4994: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4784;

    // 0x1811b49b3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2673;

    // 0x1811b49b7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5833;

    // 0x1811b49be: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6015;

    // 0x1811b49e9: or rax, qword ptr [rbp - 0x50]
    rax = v7275;

    // 0x1811b49f7: imul rcx, rax
    rcx = v7284;

    // 0x1811b4a08: imul rax, r11
    rax = v6980;

    // 0x1811b4a19: mov rdx, r13
    rdx = v6959;

    // 0x1811b4a1f: mov rax, qword ptr [rbp - 0xb8]
    rax = v3060;

    // 0x1811b4a2c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2850;

    // 0x1811b4a37: mov rax, rcx
    rax = v7360;

    // 0x1811b4a3a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2869;

    // 0x1811b4a60: mov al, byte ptr [rbp - 2]
    rax = t236;

    // 0x1811b4a63: or al, byte ptr [rbp - 1]
    rax = t237;

    // 0x1811b4a66: or al, byte ptr [rbp - 3]
    rax = t238;

    // 0x1811b4a69: movzx r10d, al
    r10 = t239;

    // 0x1811b4a81: imul rcx, r10
    rcx = v7471;

    // 0x1811b4a8f: mov rax, r10
    rax = v7464;

    // 0x1811b4a92: mul rdx
    rax = v7477;

    // 0x1811b4a95: add rdx, rcx
    rdx = v7473;

    // 0x1811b4ab2: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3646;

    // 0x1811b4abd: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3633;

    // 0x1811b4acb: add rdx, rdi
    rdx = v7522;

    // 0x1811b4ace: add rdx, rcx
    rdx = v7516;

    // 0x1811b4ae9: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3659;

    // 0x1811b4af4: add r15, rdx
    r15 = v6970;

    // 0x1811b4af7: imul r15, qword ptr [rbp - 0xe0]
    r15 = v7577;

    // 0x1811b4aff: mov r8, rdx
    r8 = v7573;

    // 0x1811b4b05: add r8, qword ptr [rbp - 0x138]
    r8 = v7591;

    // 0x1811b4b24: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4873;

    // 0x1811b4b2b: mov r13, rsi
    r13 = v7615;

    // 0x1811b4b2e: xor r13, rax
    r13 = t240;

    // 0x1811b4b31: imul r13, rax
    r13 = t241;

    // 0x1811b4b35: mov rax, r13
    rax = v7626;

    // 0x1811b4b3d: shr rax, cl
    rax = t242;

    // 0x1811b4b4e: mov r9, r13
    r9 = v7626;

    // 0x1811b4b51: shr r9, 0x20
    r9 = t243;

    // 0x1811b4b55: mov ecx, eax
    rcx = t244;

    // 0x1811b4b57: shr r9, cl
    r9 = t245;

    // 0x1811b4b64: xor rsi, r14
    rsi = t246;

    // 0x1811b4b67: imul rsi, r14
    rsi = t247;

    // 0x1811b4b6b: mov rax, rsi
    rax = v7677;

    // 0x1811b4b70: shr rax, cl
    rax = t248;

    // 0x1811b4b81: xor r9, r13
    r9 = t249;

    // 0x1811b4b84: mov r12, rsi
    r12 = v7677;

    // 0x1811b4b87: shr r12, 0x20
    r12 = t250;

    // 0x1811b4b8b: mov ecx, eax
    rcx = t251;

    // 0x1811b4b8d: shr r12, cl
    r12 = t252;

    // 0x1811b4b9a: imul r9, rax
    r9 = t253;

    // 0x1811b4b9e: xor r12, rsi
    r12 = t254;

    // 0x1811b4ba1: imul r12, r14
    r12 = t255;

    // 0x1811b4ba5: xor r12, r9
    r12 = t256;

    // 0x1811b4bb2: xor rax, r12
    rax = t257;

    // 0x1811b4bbf: imul rcx, rax
    rcx = t258;

    // 0x1811b4bc3: mov r13, qword ptr [rbp - 0x60]
    r13 = v4545;

    // 0x1811b4bcb: lea rax, [r15 + r8]
    rax = v7585;

    // 0x1811b4bd8: add rdx, rcx
    rdx = t259;

    // 0x1811b4bdb: mov r14, qword ptr [rbp - 0x80]
    r14 = v5166;

    // 0x1811b4be3: sub rbx, r11
    rbx = v7779;

    // 0x1811b4be6: mov r9, qword ptr [rbp - 0x58]
    r9 = v5232;

    // 0x1811b4bee: sub rdx, r11
    rdx = v7795;

    // 0x1811b4bf1: sub rdx, rbx
    rdx = v7823;

    // 0x1811b4bfe: add rax, rdx
    rax = t260;

    // 0x1811b4c01: add r15, rdi
    r15 = v7585;

    // 0x1811b4c04: add r15, r8
    r15 = v7849;

    // 0x1811b4c07: add r15, r11
    r15 = v7857;

    // 0x1811b4c0a: add r15, rbx
    r15 = v7865;

    // 0x1811b4c0d: mov r8, qword ptr [rbp - 0x28]
    r8 = v5812;

    // 0x1811b4c15: add r15, rax
    r15 = v7873;

    // 0x1811b4c18: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x1811b4c2e: imul rcx, r10
    rcx = v7908;

    // 0x1811b4c3c: mov rax, r10
    rax = v7464;

    // 0x1811b4c3f: mul rdx
    rax = v7914;

    // 0x1811b4c42: add rdx, rcx
    rdx = v7910;

    // 0x1811b4c5f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3685;

    // 0x1811b4c6a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3672;

    // 0x1811b4c78: add rdx, rsi
    rdx = v7959;

    // 0x1811b4c7b: add rdx, rcx
    rdx = v7953;

    // 0x1811b4c8e: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3698;

    // 0x1811b4c95: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5898;

    // 0x1811b4cab: mov rdx, rcx
    rdx = v8010;

    // 0x1811b4cbc: add rax, rdi
    rax = v8006;

    // 0x1811b4cdb: add rdx, rcx
    rdx = v8024;

    // 0x1811b4cde: add rsi, rcx
    rsi = v8024;

    // 0x1811b4ce1: mov r10, r9
    r10 = v7817;

    // 0x1811b4ce8: add rax, rdx
    rax = v8066;

    // 0x1811b4ceb: sub rsi, rdx
    rsi = v8056;

    // 0x1811b4cee: mov r15, r8
    r15 = v7881;

    // 0x1811b4cf5: add rsi, rax
    rsi = v8070;

    // 0x1811b4d00: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3498;

    // 0x1811b4d07: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3542;

    // 0x1811b4d0e: lea rcx, [r9 + rdi]
    rcx = t261;

    // 0x1811b4d1c: sub rax, rcx
    rax = t262;

    // 0x1811b4d1f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4397;

    // 0x1811b4d27: add rdi, rax
    rdi = v8111;

    // 0x1811b4d2a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4916;

    // 0x1811b4d31: sub rsi, rdi
    rsi = t263;

    // 0x1811b4d3e: add rdx, rsi
    rdx = t264;

    // 0x1811b4d45: lea rsi, [rdi + rdx]
    rsi = v8133;

    // 0x1811b4d49: mov r8, rdi
    r8 = v8133;

    // 0x1811b4d56: sub rdi, rsi
    rdi = t265;

    // 0x1811b4d59: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5712;

    // 0x1811b4d60: sub rsi, r8
    rsi = t266;

    // 0x1811b4d67: sub rsi, rdx
    rsi = v8181;

    // 0x1811b4d6a: sub rsi, rdi
    rsi = v8193;

    // 0x1811b4d6d: mov r8, rsi
    r8 = v8201;

    // 0x1811b4d7a: add rsi, r8
    rsi = t267;

    // 0x1811b4d7d: add rax, rcx
    rax = v8115;

    // 0x1811b4d80: add rax, rdx
    rax = v8221;

    // 0x1811b4d83: add rax, rdi
    rax = v8229;

    // 0x1811b4d90: add rcx, rax
    rcx = t268;

    // 0x1811b4d97: add rcx, rsi
    rcx = v8247;

    // 0x1811b4dda: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3919;

    // 0x1811b4de1: imul rax, rcx
    rax = t269;

    // 0x1811b4def: imul rdx, rcx
    rdx = t270;

    // 0x1811b4dfd: add rcx, rdx
    rcx = t271;

    // 0x1811b4e00: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8336;

    // 0x1811b4e05: sub rdx, rcx
    rdx = t272;

    // 0x1811b4e12: add rsi, rdx
    rsi = t273;

    // 0x1811b4e19: sub rdx, rsi
    rdx = v8348;

    // 0x1811b4e26: add rdi, rdx
    rdi = t274;

    // 0x1811b4e2d: sub rdx, rdi
    rdx = v8370;

    // 0x1811b4e3a: add r8, rdx
    r8 = t275;

    // 0x1811b4e3d: add r8, 0x2020
    r8 = t276;

    // 0x1811b4e48: sub rdx, r8
    rdx = v8392;

    // 0x1811b4e55: add r9, rdx
    r9 = t277;

    // 0x1811b4e5c: sub rdx, r9
    rdx = v8422;

    // 0x1811b4e69: add r10, rdx
    r10 = t278;

    // 0x1811b4e70: add rax, qword ptr [rbp - 0x168]
    rax = t279;

    // 0x1811b4e77: add rax, rcx
    rax = t280;

    // 0x1811b4e7a: add rax, rsi
    rax = v8474;

    // 0x1811b4e7d: add rax, rdi
    rax = v8482;

    // 0x1811b4e80: add rax, r8
    rax = v8490;

    // 0x1811b4e83: add rax, r9
    rax = v8498;

    // 0x1811b4e86: add rax, r10
    rax = v8506;

    // 0x1811b4e93: add rcx, rax
    rcx = t281;

    // 0x1811b4e96: add rcx, qword ptr [rbp - 0x40]
    rcx = t282;

    // 0x1811b4ea1: pop rbp
    rbp = v2057;

    // 0x1803f8412: mov rsp, r12
    rsp = v7895;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7202;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6260;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6855;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6949;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7150;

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
    rsi = v7300;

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
    rax = v7887;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8092;

    // 0x18012540a: mov rdi, r8
    rdi = v8572;

    // 0x18012540d: mov rsi, rcx
    rsi = v8580;

    // 0x18012541a: mov r10, r8
    r10 = v8572;

    // 0x18012541d: imul r10, rax
    r10 = t283;

    // 0x180125421: mov rbx, r10
    rbx = v8732;

    // 0x180125424: shr rbx, 0x20
    rbx = t284;

    // 0x180125428: mov rcx, r10
    rcx = v8732;

    // 0x18012542b: shr rcx, 0x3c
    rcx = t285;

    // 0x18012542f: shr rbx, cl
    rbx = t286;

    // 0x180125432: mov r8, rdx
    r8 = v8582;

    // 0x180125435: xor rbx, r10
    rbx = t287;

    // 0x180125438: imul rbx, rax
    rbx = t288;

    // 0x18012543c: xor rbx, rdi
    rbx = t289;

    // 0x18012543f: shl r8, 0x27
    r8 = t290;

    // 0x180125443: or r8, r9
    r8 = t291;

    // 0x180125450: imul rax, rbx
    rax = t292;

    // 0x18012545e: xor rcx, rdi
    rcx = t293;

    // 0x180125461: xor rcx, rax
    rcx = t294;

    // 0x18012546e: imul rax, rbx
    rax = t295;

    // 0x180125479: sub r9, rax
    r9 = t296;

    // 0x18012547c: mov rdx, rsi
    rdx = v8726;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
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
    *(uint8_t*)0x7fff001fee7f = t304;
    *(uint8_t*)0x7fff001fee7e = t305;
    *(uint8_t*)0x7fff001fee7d = t306;
    *(uint8_t*)0x7fff001fee7c = t307;
    *(uint8_t*)0x7fff001fee7b = t308;
    *(uint8_t*)0x7fff001fee7a = t309;
    *(uint8_t*)0x7fff001fee79 = t310;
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
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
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
    *(uint8_t*)0x7fff001feebf = t318;
    *(uint8_t*)0x7fff001feebe = t319;
    *(uint8_t*)0x7fff001feebd = t320;
    *(uint8_t*)0x7fff001feebc = t321;
    *(uint8_t*)0x7fff001feebb = t322;
    *(uint8_t*)0x7fff001feeba = t323;
    *(uint8_t*)0x7fff001feeb9 = t324;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t325;
    *(uint8_t*)0x7fff001feec6 = t326;
    *(uint8_t*)0x7fff001feec5 = t327;
    *(uint8_t*)0x7fff001feec4 = t328;
    *(uint8_t*)0x7fff001feec3 = t329;
    *(uint8_t*)0x7fff001feec2 = t330;
    *(uint8_t*)0x7fff001feec1 = t331;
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
    *(uint8_t*)0x7fff001feee7 = t332;
    *(uint8_t*)0x7fff001feee6 = t333;
    *(uint8_t*)0x7fff001feee5 = t334;
    *(uint8_t*)0x7fff001feee4 = t335;
    *(uint8_t*)0x7fff001feee3 = t336;
    *(uint8_t*)0x7fff001feee2 = t337;
    *(uint8_t*)0x7fff001feee1 = t338;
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
    *(uint8_t*)0x7fff001feeff = t339;
    *(uint8_t*)0x7fff001feefe = t340;
    *(uint8_t*)0x7fff001feefd = t341;
    *(uint8_t*)0x7fff001feefc = t342;
    *(uint8_t*)0x7fff001feefb = t343;
    *(uint8_t*)0x7fff001feefa = t344;
    *(uint8_t*)0x7fff001feef9 = t345;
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
    *(uint8_t*)0x7fff001fef0f = t346;
    *(uint8_t*)0x7fff001fef0e = t347;
    *(uint8_t*)0x7fff001fef0d = t348;
    *(uint8_t*)0x7fff001fef0c = t349;
    *(uint8_t*)0x7fff001fef0b = t350;
    *(uint8_t*)0x7fff001fef0a = t351;
    *(uint8_t*)0x7fff001fef09 = t352;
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
    *(uint8_t*)0x7fff001fef37 = t353;
    *(uint8_t*)0x7fff001fef36 = t354;
    *(uint8_t*)0x7fff001fef35 = t355;
    *(uint8_t*)0x7fff001fef34 = t356;
    *(uint8_t*)0x7fff001fef33 = t357;
    *(uint8_t*)0x7fff001fef32 = t358;
    *(uint8_t*)0x7fff001fef31 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef7f = t367;
    *(uint8_t*)0x7fff001fef7e = t368;
    *(uint8_t*)0x7fff001fef7d = t369;
    *(uint8_t*)0x7fff001fef7c = t370;
    *(uint8_t*)0x7fff001fef7b = t371;
    *(uint8_t*)0x7fff001fef7a = t372;
    *(uint8_t*)0x7fff001fef79 = t373;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t374;
    *(uint8_t*)0x7fff001fefbe = t375;
    *(uint8_t*)0x7fff001fefbd = t376;
    *(uint8_t*)0x7fff001fefbc = t377;
    *(uint8_t*)0x7fff001fefbb = t378;
    *(uint8_t*)0x7fff001fefba = t379;
    *(uint8_t*)0x7fff001fefb9 = t380;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f45ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809fd897: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809fd8a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811b3baa: push rbp
    *(uint8_t*)0x7fff001fee37 = t374;
    *(uint8_t*)0x7fff001fee36 = t375;
    *(uint8_t*)0x7fff001fee35 = t376;
    *(uint8_t*)0x7fff001fee34 = t377;
    *(uint8_t*)0x7fff001fee33 = t378;
    *(uint8_t*)0x7fff001fee32 = t379;
    *(uint8_t*)0x7fff001fee31 = t380;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811b3bba: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1811b3bd4: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1811b3bf1: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc427e8d5213034cc;

    // 0x1811b3c06: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf0ab18d4a0d5670e;

    // 0x1811b3c0f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2869;

    // 0x1811b3c20: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf0ab18d4a0d5670d;

    // 0x1811b3c26: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1811b3c2f: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2850;

    // 0x1811b3c8a: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1811b3caa: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb594787f7be8850;

    // 0x1811b3cb1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3060;

    // 0x1811b3cec: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x6c;
    *(uint8_t*)0x7fff001fee1e = 0x5;
    *(uint8_t*)0x7fff001fee1d = 0xfa;
    *(uint8_t*)0x7fff001fee1c = 0x79;
    *(uint8_t*)0x7fff001fee1b = 0xd;
    *(uint8_t*)0x7fff001fee1a = 0xef;
    *(uint8_t*)0x7fff001fee19 = 0xa1;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x1811b3d4d: mov ecx, edx
    *(bytes<0>*)<sym> = t381;

    // 0x1811b3d86: mov ecx, edx
    *(bytes<0>*)<sym> = t382;

    // 0x1811b3db5: mov ecx, edx
    *(bytes<0>*)<sym> = t383;

    // 0x1811b3dd1: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t384;
    *(uint8_t*)0x7fff001fed6e = t385;
    *(uint8_t*)0x7fff001fed6d = t386;
    *(uint8_t*)0x7fff001fed6c = t387;
    *(uint8_t*)0x7fff001fed6b = t388;
    *(uint8_t*)0x7fff001fed6a = t389;
    *(uint8_t*)0x7fff001fed69 = t390;
    *(uint64_t*)0x7fff001fed68 = v3182;

    // 0x1811b3dfb: mov ecx, edx
    *(bytes<0>*)<sym> = t391;

    // 0x1811b3e1a: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = t392;
    *(uint8_t*)0x7fff001fecd6 = t393;
    *(uint8_t*)0x7fff001fecd5 = t394;
    *(uint8_t*)0x7fff001fecd4 = t395;
    *(uint8_t*)0x7fff001fecd3 = t396;
    *(uint8_t*)0x7fff001fecd2 = t397;
    *(uint8_t*)0x7fff001fecd1 = t398;
    *(uint64_t*)0x7fff001fecd0 = v3498;

    // 0x1811b3e3b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x1e;
    *(uint8_t*)0x7fff001fed66 = 0x70;
    *(uint8_t*)0x7fff001fed65 = 0x92;
    *(uint8_t*)0x7fff001fed64 = 0x2;
    *(uint8_t*)0x7fff001fed63 = 0x9a;
    *(uint8_t*)0x7fff001fed62 = 0x44;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v3542;

    // 0x1811b3e46: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t399;
    *(uint8_t*)0x7fff001fedee = t400;
    *(uint8_t*)0x7fff001feded = t401;
    *(uint8_t*)0x7fff001fedec = t402;
    *(uint8_t*)0x7fff001fedeb = t403;
    *(uint8_t*)0x7fff001fedea = t404;
    *(uint8_t*)0x7fff001fede9 = t405;
    *(uint64_t*)0x7fff001fede8 = v3555;

    // 0x1811b3e4e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t406;
    *(uint8_t*)0x7fff001fed46 = t407;
    *(uint8_t*)0x7fff001fed45 = t408;
    *(uint8_t*)0x7fff001fed44 = t409;
    *(uint8_t*)0x7fff001fed43 = t410;
    *(uint8_t*)0x7fff001fed42 = t411;
    *(uint8_t*)0x7fff001fed41 = t412;
    *(uint64_t*)0x7fff001fed40 = v3568;

    // 0x1811b3e5c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t413;
    *(uint8_t*)0x7fff001fed8e = t414;
    *(uint8_t*)0x7fff001fed8d = t415;
    *(uint8_t*)0x7fff001fed8c = t416;
    *(uint8_t*)0x7fff001fed8b = t417;
    *(uint8_t*)0x7fff001fed8a = t418;
    *(uint8_t*)0x7fff001fed89 = t419;
    *(uint64_t*)0x7fff001fed88 = v3581;

    // 0x1811b3e6a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3594;

    // 0x1811b3e78: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t420;
    *(uint8_t*)0x7fff001fedae = t421;
    *(uint8_t*)0x7fff001fedad = t422;
    *(uint8_t*)0x7fff001fedac = t423;
    *(uint8_t*)0x7fff001fedab = t424;
    *(uint8_t*)0x7fff001fedaa = t425;
    *(uint8_t*)0x7fff001feda9 = t426;
    *(uint64_t*)0x7fff001feda8 = v3607;

    // 0x1811b3e86: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t427;
    *(uint8_t*)0x7fff001fed4e = t428;
    *(uint8_t*)0x7fff001fed4d = t429;
    *(uint8_t*)0x7fff001fed4c = t430;
    *(uint8_t*)0x7fff001fed4b = t431;
    *(uint8_t*)0x7fff001fed4a = t432;
    *(uint8_t*)0x7fff001fed49 = t433;
    *(uint64_t*)0x7fff001fed48 = v3620;

    // 0x1811b3e94: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3633;

    // 0x1811b3ea2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3646;

    // 0x1811b3eb0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3659;

    // 0x1811b3ebe: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3672;

    // 0x1811b3ecc: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3685;

    // 0x1811b3eda: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3698;

    // 0x1811b3eef: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3713;

    // 0x1811b3f1d: mov qword ptr [rax + r8], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3713;

    // 0x1811b3f28: mov ecx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x1811b3f43: cmp rax, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x1811b3fac: and r15d, r11d
    *(bytes<0>*)<sym> = t436;

    // 0x1811b3faf: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t437;
    *(uint8_t*)0x7fff001fed9e = t438;
    *(uint8_t*)0x7fff001fed9d = t439;
    *(uint8_t*)0x7fff001fed9c = t440;
    *(uint8_t*)0x7fff001fed9b = t441;
    *(uint8_t*)0x7fff001fed9a = t442;
    *(uint8_t*)0x7fff001fed99 = t443;
    *(uint64_t*)0x7fff001fed98 = v3919;

    // 0x1811b3ff1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4002;

    // 0x1811b4006: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb798e8ac1419b4d4;

    // 0x1811b400c: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1811b4050: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd72ff50b70930957;

    // 0x1811b4059: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1811b4069: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4044;

    // 0x1811b40a7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x664e275f94b4ff18;

    // 0x1811b40b0: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1811b40e2: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xb;
    *(uint8_t*)0x7fff001fecf6 = 0xca;
    *(uint8_t*)0x7fff001fecf5 = 0xef;
    *(uint8_t*)0x7fff001fecf4 = 0x4b;
    *(uint8_t*)0x7fff001fecf3 = 0xe5;
    *(uint8_t*)0x7fff001fecf2 = 0x5d;
    *(uint8_t*)0x7fff001fecf1 = 0xec;
    *(uint64_t*)0x7fff001fecf0 = v4302;

    // 0x1811b413a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4397;

    // 0x1811b416d: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
    *(uint64_t*)0x7fff001fee20 = v4465;

    // 0x1811b41a7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4545;

    // 0x1811b41c4: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x62;
    *(uint8_t*)0x7fff001fed26 = 0x3f;
    *(uint8_t*)0x7fff001fed25 = 0xf0;
    *(uint8_t*)0x7fff001fed24 = 0x76;
    *(uint8_t*)0x7fff001fed23 = 0x57;
    *(uint8_t*)0x7fff001fed22 = 0xa0;
    *(uint8_t*)0x7fff001fed21 = 0x28;
    *(uint64_t*)0x7fff001fed20 = v4580;

    // 0x1811b41d0: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1811b4212: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb5;
    *(uint8_t*)0x7fff001fed2e = 0x3;
    *(uint8_t*)0x7fff001fed2d = 0xbd;
    *(uint8_t*)0x7fff001fed2c = 0x5c;
    *(uint8_t*)0x7fff001fed2b = 0x17;
    *(uint8_t*)0x7fff001fed2a = 0x88;
    *(uint8_t*)0x7fff001fed29 = 0x6d;
    *(uint64_t*)0x7fff001fed28 = v4673;

    // 0x1811b421d: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1811b426b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x40;
    *(uint8_t*)0x7fff001fed3e = 0x3;
    *(uint8_t*)0x7fff001fed3d = 0xbf;
    *(uint8_t*)0x7fff001fed3c = 0xee;
    *(uint8_t*)0x7fff001fed3b = 0x5f;
    *(uint8_t*)0x7fff001fed3a = 0x52;
    *(uint8_t*)0x7fff001fed39 = 0xb9;
    *(uint64_t*)0x7fff001fed38 = v4784;

    // 0x1811b4275: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1811b42a7: movzx eax, byte ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t451;

    // 0x1811b42e0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x38;
    *(uint8_t*)0x7fff001fed16 = 0xc1;
    *(uint8_t*)0x7fff001fed15 = 0x8f;
    *(uint8_t*)0x7fff001fed14 = 0x25;
    *(uint8_t*)0x7fff001fed13 = 0x1b;
    *(uint8_t*)0x7fff001fed12 = 0x86;
    *(uint8_t*)0x7fff001fed11 = 0xdd;
    *(uint64_t*)0x7fff001fed10 = v4916;

    // 0x1811b42ee: mov ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1811b4300: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4562;

    // 0x1811b433b: mov ecx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x1811b435b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t454;
    *(uint8_t*)0x7fff001fed96 = t455;
    *(uint8_t*)0x7fff001fed95 = t456;
    *(uint8_t*)0x7fff001fed94 = t457;
    *(uint8_t*)0x7fff001fed93 = t458;
    *(uint8_t*)0x7fff001fed92 = t459;
    *(uint8_t*)0x7fff001fed91 = t460;
    *(uint64_t*)0x7fff001fed90 = v4873;

    // 0x1811b437c: mov ecx, eax
    *(bytes<0>*)<sym> = t461;

    // 0x1811b43ac: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5166;

    // 0x1811b43cb: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t462;
    *(uint8_t*)0x7fff001fedf6 = t463;
    *(uint8_t*)0x7fff001fedf5 = t464;
    *(uint8_t*)0x7fff001fedf4 = t465;
    *(uint8_t*)0x7fff001fedf3 = t466;
    *(uint8_t*)0x7fff001fedf2 = t467;
    *(uint8_t*)0x7fff001fedf1 = t468;
    *(uint64_t*)0x7fff001fedf0 = v5203;

    // 0x1811b43df: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5232;

    // 0x1811b440f: mov ecx, eax
    *(bytes<0>*)<sym> = t469;

    // 0x1811b4428: cmp rbx, rax
    *(bytes<0>*)<sym> = t470;

    // 0x1811b445a: mov ecx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x1811b448a: mov ecx, eax
    *(bytes<0>*)<sym> = t472;

    // 0x1811b44a9: cmp r8, rax
    *(bytes<0>*)<sym> = t473;

    // 0x1811b44b0: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t474;
    *(uint8_t*)0x7fff001fee2d = t474;

    // 0x1811b44db: mov ecx, eax
    *(bytes<0>*)<sym> = t475;

    // 0x1811b44f4: cmp rbx, rax
    *(bytes<0>*)<sym> = t476;

    // 0x1811b44fa: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t477;
    *(uint8_t*)0x7fff001fee2e = t477;

    // 0x1811b4517: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0xfe;

    // 0x1811b4525: mov ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1811b4534: mov esi, edx
    *(bytes<0>*)<sym> = t479;

    // 0x1811b4543: cmp rbx, rax
    *(bytes<0>*)<sym> = t480;

    // 0x1811b4549: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t481;
    *(uint8_t*)0x7fff001fee2f = t481;

    // 0x1811b4574: mov ecx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1811b4583: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t483;
    *(uint8_t*)0x7fff001fed36 = t484;
    *(uint8_t*)0x7fff001fed35 = t485;
    *(uint8_t*)0x7fff001fed34 = t486;
    *(uint8_t*)0x7fff001fed33 = t487;
    *(uint8_t*)0x7fff001fed32 = t488;
    *(uint8_t*)0x7fff001fed31 = t489;
    *(uint64_t*)0x7fff001fed30 = v5712;

    // 0x1811b45b9: movzx edi, sil
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x1811b45c1: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1811b45da: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t492;
    *(uint8_t*)0x7fff001fedf6 = t493;
    *(uint8_t*)0x7fff001fedf5 = t494;
    *(uint8_t*)0x7fff001fedf4 = t495;
    *(uint8_t*)0x7fff001fedf3 = t496;
    *(uint8_t*)0x7fff001fedf2 = t497;
    *(uint8_t*)0x7fff001fedf1 = t498;
    *(uint64_t*)0x7fff001fedf0 = v5833;

    // 0x1811b45fa: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5870;

    // 0x1811b4613: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5898;

    // 0x1811b4666: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5812;

    // 0x1811b466d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t499;
    *(uint8_t*)0x7fff001fedee = t500;
    *(uint8_t*)0x7fff001feded = t501;
    *(uint8_t*)0x7fff001fedec = t502;
    *(uint8_t*)0x7fff001fedeb = t503;
    *(uint8_t*)0x7fff001fedea = t504;
    *(uint8_t*)0x7fff001fede9 = t505;
    *(uint64_t*)0x7fff001fede8 = v6015;

    // 0x1811b4701: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6189;

    // 0x1811b47b7: and edx, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x1811b47be: mov ecx, esi
    *(bytes<0>*)<sym> = t507;

    // 0x1811b47c0: or ecx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x1811b47c2: add eax, esi
    *(bytes<0>*)<sym> = t509;

    // 0x1811b47c4: and eax, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x1811b47c6: neg ecx
    *(bytes<0>*)<sym> = t511;

    // 0x1811b47c8: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t512;

    // 0x1811b47cc: add r8d, 0xff
    *(bytes<0>*)<sym> = t513;

    // 0x1811b47d3: and r8d, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x1811b47d8: cmp edx, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1811b47df: cmp r8d, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1811b47e6: mov eax, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1811b47e8: sub eax, edi
    *(bytes<0>*)<sym> = t518;

    // 0x1811b47f3: and edx, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1811b47f9: mov eax, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1811b47fb: and eax, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x1811b47fd: add ecx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x1811b47ff: and ecx, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x1811b4803: cmp edx, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x1811b4808: add esi, edi
    *(bytes<0>*)<sym> = t525;

    // 0x1811b480a: neg esi
    *(bytes<0>*)<sym> = t526;

    // 0x1811b480e: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t527;

    // 0x1811b4817: and edx, edi
    *(bytes<0>*)<sym> = t528;

    // 0x1811b4819: or edx, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x1811b481b: cmp ecx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x1811b481d: sbb edx, 0
    *(bytes<0>*)<sym> = t531;

    // 0x1811b482d: neg edx
    *(bytes<0>*)<sym> = t532;

    // 0x1811b49bb: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t533;
    *(uint8_t*)0x7fff001fee46 = t534;
    *(uint8_t*)0x7fff001fee45 = t535;
    *(uint8_t*)0x7fff001fee44 = t536;
    *(uint8_t*)0x7fff001fee43 = t537;
    *(uint8_t*)0x7fff001fee42 = t538;
    *(uint8_t*)0x7fff001fee41 = t539;
    *(uint64_t*)0x7fff001fee40 = v7189;

    // 0x1811b49c2: mov qword ptr [r8 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t540;
    *(uint8_t*)0x7fff001fee7e = t541;
    *(uint8_t*)0x7fff001fee7d = t542;
    *(uint8_t*)0x7fff001fee7c = t543;
    *(uint8_t*)0x7fff001fee7b = t544;
    *(uint8_t*)0x7fff001fee7a = t545;
    *(uint8_t*)0x7fff001fee79 = t546;
    *(uint64_t*)0x7fff001fee78 = v7202;

    // 0x1811b49c6: mov qword ptr [r8 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t547;
    *(uint8_t*)0x7fff001feebe = t548;
    *(uint8_t*)0x7fff001feebd = t549;
    *(uint8_t*)0x7fff001feebc = t550;
    *(uint8_t*)0x7fff001feebb = t551;
    *(uint8_t*)0x7fff001feeba = t552;
    *(uint8_t*)0x7fff001feeb9 = t553;
    *(uint64_t*)0x7fff001feeb8 = v6260;

    // 0x1811b49ca: mov qword ptr [r8 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t554;
    *(uint8_t*)0x7fff001feec6 = t555;
    *(uint8_t*)0x7fff001feec5 = t556;
    *(uint8_t*)0x7fff001feec4 = t557;
    *(uint8_t*)0x7fff001feec3 = t558;
    *(uint8_t*)0x7fff001feec2 = t559;
    *(uint8_t*)0x7fff001feec1 = t560;
    *(uint64_t*)0x7fff001feec0 = v6855;

    // 0x1811b49d1: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6949;

    // 0x1811b49d8: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t561;
    *(uint8_t*)0x7fff001fef0e = t562;
    *(uint8_t*)0x7fff001fef0d = t563;
    *(uint8_t*)0x7fff001fef0c = t564;
    *(uint8_t*)0x7fff001fef0b = t565;
    *(uint8_t*)0x7fff001fef0a = t566;
    *(uint8_t*)0x7fff001fef09 = t567;
    *(uint64_t*)0x7fff001fef08 = v7150;

    // 0x1811b4a0c: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t568;
    *(uint8_t*)0x7fff001fef66 = t569;
    *(uint8_t*)0x7fff001fef65 = t570;
    *(uint8_t*)0x7fff001fef64 = t571;
    *(uint8_t*)0x7fff001fef63 = t572;
    *(uint8_t*)0x7fff001fef62 = t573;
    *(uint8_t*)0x7fff001fef61 = t574;
    *(uint64_t*)0x7fff001fef60 = v7300;

    // 0x1811b4a69: movzx r10d, al
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x1811b4ad1: mov qword ptr [r8 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7526;

    // 0x1811b4ad8: mov qword ptr [r8 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7539;

    // 0x1811b4b55: mov ecx, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1811b4b8b: mov ecx, eax
    *(bytes<0>*)<sym> = t578;

    // 0x1811b4c1c: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v7887;

    // 0x1811b4c7e: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7963;

    // 0x1811b4c86: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7976;

    // 0x1811b4cf8: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v8092;

    // 0x1811b4d9a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t579;
    *(uint8_t*)0x7fff001fefde = t580;
    *(uint8_t*)0x7fff001fefdd = t581;
    *(uint8_t*)0x7fff001fefdc = t582;
    *(uint8_t*)0x7fff001fefdb = t583;
    *(uint8_t*)0x7fff001fefda = t584;
    *(uint8_t*)0x7fff001fefd9 = t585;
    *(uint64_t*)0x7fff001fefd8 = v8259;

    // 0x1811b4dac: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8278;

    // 0x1811b4dc8: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8301;

    // 0x1803f8415: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x1803f841a;

    // 0x1803f8422: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x1803f8427;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t586;
    *(uint8_t*)0x7fff001feff6 = t587;
    *(uint8_t*)0x7fff001feff5 = t588;
    *(uint8_t*)0x7fff001feff4 = t589;
    *(uint8_t*)0x7fff001feff3 = t590;
    *(uint8_t*)0x7fff001feff2 = t591;
    *(uint8_t*)0x7fff001feff1 = t592;
    *(uint64_t*)0x7fff001feff0 = v8588;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t593;
    *(uint8_t*)0x7fff001fefee = t594;
    *(uint8_t*)0x7fff001fefed = t595;
    *(uint8_t*)0x7fff001fefec = t596;
    *(uint8_t*)0x7fff001fefeb = t597;
    *(uint8_t*)0x7fff001fefea = t598;
    *(uint8_t*)0x7fff001fefe9 = t599;
    *(uint64_t*)0x7fff001fefe8 = v8592;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t600;
    *(uint8_t*)0x7fff001fefe6 = t601;
    *(uint8_t*)0x7fff001fefe5 = t602;
    *(uint8_t*)0x7fff001fefe4 = t603;
    *(uint8_t*)0x7fff001fefe3 = t604;
    *(uint8_t*)0x7fff001fefe2 = t605;
    *(uint8_t*)0x7fff001fefe1 = t606;
    *(uint64_t*)0x7fff001fefe0 = v8608;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t607;
    *(uint8_t*)0x7fff001fefde = t608;
    *(uint8_t*)0x7fff001fefdd = t609;
    *(uint8_t*)0x7fff001fefdc = t610;
    *(uint8_t*)0x7fff001fefdb = t611;
    *(uint8_t*)0x7fff001fefda = t612;
    *(uint8_t*)0x7fff001fefd9 = t613;
    *(uint64_t*)0x7fff001fefd8 = v8566;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t614;
    *(uint8_t*)0x7fff001fefd6 = t615;
    *(uint8_t*)0x7fff001fefd5 = t616;
    *(uint8_t*)0x7fff001fefd4 = t617;
    *(uint8_t*)0x7fff001fefd3 = t618;
    *(uint8_t*)0x7fff001fefd2 = t619;
    *(uint8_t*)0x7fff001fefd1 = t620;
    *(uint64_t*)0x7fff001fefd0 = v8622;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t621;
    *(uint8_t*)0x7fff001fefce = t622;
    *(uint8_t*)0x7fff001fefcd = t623;
    *(uint8_t*)0x7fff001fefcc = t624;
    *(uint8_t*)0x7fff001fefcb = t625;
    *(uint8_t*)0x7fff001fefca = t626;
    *(uint8_t*)0x7fff001fefc9 = t627;
    *(uint64_t*)0x7fff001fefc8 = v8600;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a5601: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xf4c2ebc8ab3a5603: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xf4c2ebc8ab3a5605: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xf4c2ebc8ab3a5607: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xf4c2ebc8ab3a5609: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xf4c2ebc8ab3a560b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xf4c2ebc8ab3a560d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xf4c2ebc8ab3a560f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xf4c2ebc8ab3a5611: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xf4c2ebc8ab3a5613: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xf4c2ebc8ab3a5615: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xf4c2ebc8ab3a5617: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xf4c2ebc8ab3a5619: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xf4c2ebc8ab3a561b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xf4c2ebc8ab3a561d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xf4c2ebc8ab3a561f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xf4c2ebc8ab3a5621: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xf4c2ebc8ab3a5623: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xf4c2ebc8ab3a5625: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xf4c2ebc8ab3a5627: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xf4c2ebc8ab3a5629: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xf4c2ebc8ab3a562b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xf4c2ebc8ab3a562d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xf4c2ebc8ab3a562f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xf4c2ebc8ab3a5631: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xf4c2ebc8ab3a5633: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xf4c2ebc8ab3a5635: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xf4c2ebc8ab3a5637: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xf4c2ebc8ab3a5639: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xf4c2ebc8ab3a563b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xf4c2ebc8ab3a563d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xf4c2ebc8ab3a563f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xf4c2ebc8ab3a5641: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xf4c2ebc8ab3a5643: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xf4c2ebc8ab3a5645: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xf4c2ebc8ab3a5647: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xf4c2ebc8ab3a5649: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xf4c2ebc8ab3a564b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xf4c2ebc8ab3a564d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xf4c2ebc8ab3a564f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xf4c2ebc8ab3a5651: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xf4c2ebc8ab3a5653: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xf4c2ebc8ab3a5655: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;
```
