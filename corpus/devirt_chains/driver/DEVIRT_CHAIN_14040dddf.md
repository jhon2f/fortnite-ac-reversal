# Devirtualized pseudocode — chain driver_14040dddf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040dddf` |
| seed | `0xdf5a91277db35d14` |
| insns_emulated | `3766` |
| expected_insns | `1109` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1446` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 6402 |
| stmts after lifting | 2340 |
| constant-only writes before fold | 1228 |
| constant-only writes after fold  | 1228 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 693 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1448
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
   t13 = (v3829 - v3887)
   t14 = (v3910 + v3902)
   t15 = (v3937 & v3922)
   t16 = (v3924 >> 0x16)
   t17 = (v3968 & v3922)
   t18 = zext<?>(v4099)
   t19 = zext<?>(v4155)
   t20 = zext<?>(v4158)
   t21 = zext<?>(v4166)
   t22 = zext<?>(v4174)
   t23 = (v4182 >> 0x1e)
   t24 = zext<?>(v4191)
   t25 = zext<?>(v4194)
   t26 = zext<?>(v4226)
   t27 = (v4256 >> 0x2c)
   t28 = (v4564 >> 0x1d)
   t29 = (v4598 << 0x1e)
   t30 = (v4175 | v4608)
   t31 = (v4622 >> 0x3b)
   t32 = zext<?>(v4651)
   t33 = zext<?>(v4667)
   t34 = (v4562 >> 0x3c)
   t35 = concat(0x0, extract<7:0>(v4675))
   t36 = (v4801 & v4615)
   t37 = zext<?>(v4811)
   t38 = (v4812 << 0x3c)
   t39 = (v4803 | v4814)
   t40 = (v4839 - v4841)
   t41 = (v4841 + v3839)
   t42 = (v4879 + v4877)
   t43 = (v4861 + v4821)
   t44 = (v5285 ^ v5281)
   t45 = (v5287 * v5281)
   t46 = (v5298 >> 0x3c)
   t47 = (v5307 >> 0x20)
   t48 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
   t49 = (v5316 ^ v5294)
   t50 = (v5332 ^ v5330)
   t51 = (v5334 * v5330)
   t52 = (v5345 >> 0x3c)
   t53 = (v5354 >> 0x20)
   t54 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t55 = (v5323 * v5281)
   t56 = (v5363 ^ v5341)
   t57 = (v5374 * v5330)
   t58 = (v5370 ^ v5381)
   t59 = (v5394 ^ v5392)
   t60 = (v5398 * v5392)
   t61 = (v5409 >> 0x3c)
   t62 = (v5418 >> 0x20)
   t63 = (v5420 >> (zext<64>(extract<7:0>(v5411)) & 0x3f))
   t64 = (v5434 ^ v5385)
   t65 = (v5427 ^ v5405)
   t66 = (v5443 * v5392)
   t67 = (v5450 ^ v5381)
   t68 = (v5461 ^ v5454)
   t69 = (v5463 | v5436)
   t70 = concat(0x0, ((v5517 == 1) ? 0x1 : 0x0))
   t71 = (v5523 ^ v5521)
   t72 = (v5527 * v5521)
   t73 = (v5538 >> 0x3c)
   t74 = (v5547 >> 0x20)
   t75 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
   t76 = (v5556 ^ v5534)
   t77 = (v5563 * v5521)
   t78 = concat(0x0, (0x1 & ((v5517 == 1) ? 0x1 : 0x0)))
   t79 = (v5570 ^ v5381)
   t80 = concat(0x0, ((v5605 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5612)
   t82 = (v5617 ^ v5615)
   t83 = (v5619 * v5615)
   t84 = (v5630 >> 0x3c)
   t85 = (v5639 >> 0x20)
   t86 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t87 = zext<?>(v5655)
   t88 = (v5648 ^ v5626)
   t89 = (v5674 * v5615)
   t90 = (v5681 ^ v5381)
   t91 = (v5711 - v5703)
   t92 = (v5721 + v5713)
   t93 = (v5723 * v5656)
   t94 = (v5731 + v5703)
   t95 = (v5939 - v5735)
   t96 = (v6130 - v5735)
   t97 = (v6153 + v6145)
   t98 = (v6375 - v6367)
   t99 = (v6567 - v5735)
  t100 = (v6606 + v6598)
  t101 = (v6367 + v4337)
  t102 = (v6632 + v6624)
  t103 = (v6704 - v6663)
  t104 = (v6778 | v6780)
  t105 = (v6799 * v6782)
  t106 = (v6846 - v6807)
  t107 = (v6864 - v6807)
  t108 = (v6807 + v6728)
  t109 = (v6914 + v6937)
  t110 = (v6970 - v6972)
  t111 = (v6986 - v6972)
  t112 = (v7004 * v6782)
  t113 = (v6996 - v7006)
  t114 = (v7026 + v7010)
  t115 = -(v7010)
  t116 = (v7076 | v7078)
  t117 = (v4744 + v7078)
  t118 = (v7087 - v7080)
  t119 = (v7101 & v7099)
  t120 = (v7089 & v7099)
  t121 = (v7117 >> 0x2a)
  t122 = zext<?>(v7137)
  t123 = zext<?>(v7153)
  t124 = (v7091 & v7099)
  t125 = zext<?>(v7177)
  t126 = (v7178 << 0x2a)
  t127 = (v7203 | v7162)
  t128 = zext<?>(v7232)
  t129 = zext<?>(v7240)
  t130 = zext<?>(v7253)
  t131 = (v7262 - v7210)
  t132 = (v7283 | v6776)
  t133 = (v7301 * v7264)
  t134 = zext<?>(v7334)
  t135 = zext<?>(v7342)
  t136 = (v7350 >> 0x1a)
  t137 = zext<?>(v7381)
  t138 = zext<?>(v7384)
  t139 = concat(0x0, (((~(v7401) & ~(v7405)) == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((~(v7418) & ~(v7422)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7426)
  t142 = zext<?>(v7437)
  t143 = zext<?>(v7445)
  t144 = zext<?>(v7454)
  t145 = zext<?>(v7463)
  t146 = (v7455 << 0x1a)
  t147 = (v7343 | v7471)
  t148 = (v7492 >> 0x34)
  t149 = zext<?>(v7503)
  t150 = concat(0x0, (((~(v7520) & ~(v7524)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v7528)
  t152 = concat(0x0, ((v7549 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7553)
  t154 = zext<?>(v7561)
  t155 = concat(0x0, (((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7625)
  t157 = zext<?>(v7634)
  t158 = concat(0x0, ((v7655 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v7659)
  t160 = zext<?>(v7667)
  t161 = zext<?>(v7675)
  t162 = zext<?>(v7684)
  t163 = zext<?>(v7693)
  t164 = zext<?>(v7702)
  t165 = (v7711 & v7478)
  t166 = (v7703 << 0x34)
  t167 = (v7713 - v7727)
  t168 = (v7729 - v7737)
  t169 = (v7739 + v7720)
  t170 = (v7755 - v7737)
  t171 = (v7737 + v7727)
  t172 = (v7814 * v7816)
  t173 = (v7818 - v7844)
  t174 = (v7852 * v7860)
  t175 = (v7844 + v7862)
  t176 = (v7862 + v7834)
  t177 = -(v7874)
  t178 = (v7902 - v7894)
  t179 = (v7935 * v7937)
  t180 = (v7939 - v7969)
  t181 = (v7977 * v7860)
  t182 = (v7961 - v7985)
  t183 = (v7989 - v7955)
  t184 = (v7955 + v7985)
  t185 = (v7945 - v8005)
  t186 = (v7985 + v7969)
  t187 = (v8106 * v7860)
  t188 = (v8096 - v8114)
  t189 = (v8126 + v8118)
  t190 = (v8142 | v7860)
  t191 = (v8156 - v7727)
  t192 = (v8182 * v8158)
  t193 = (v8189 + v7727)
  t194 = (v8212 - v8214)
  t195 = (v8248 * v6782)
  t196 = (v8260 + v8214)
  t197 = -(v8260)
  t198 = (v8290 - v8262)
  t199 = (v8314 + v8322)
  t200 = (v8357 + v5685)
  t201 = (v8392 + v8384)
  t202 = (v8414 + v8406)
  t203 = (v8434 + v8428)
  t204 = (v8462 + v8114)
  t205 = (v8510 + v8502)
  t206 = (v8512 + v6685)
  t207 = extract<63:56>(v2048)
  t208 = extract<55:48>(v2048)
  t209 = extract<47:40>(v2048)
  t210 = extract<39:32>(v2048)
  t211 = extract<31:24>(v2048)
  t212 = extract<23:16>(v2048)
  t213 = extract<15:8>(v2048)
  t214 = extract<63:56>(v2050)
  t215 = extract<55:48>(v2050)
  t216 = extract<47:40>(v2050)
  t217 = extract<39:32>(v2050)
  t218 = extract<31:24>(v2050)
  t219 = extract<23:16>(v2050)
  t220 = extract<15:8>(v2050)
  t221 = extract<63:56>(v2054)
  t222 = extract<55:48>(v2054)
  t223 = extract<47:40>(v2054)
  t224 = extract<39:32>(v2054)
  t225 = extract<31:24>(v2054)
  t226 = extract<23:16>(v2054)
  t227 = extract<15:8>(v2054)
  t228 = extract<63:56>(v2058)
  t229 = extract<55:48>(v2058)
  t230 = extract<47:40>(v2058)
  t231 = extract<39:32>(v2058)
  t232 = extract<31:24>(v2058)
  t233 = extract<23:16>(v2058)
  t234 = extract<15:8>(v2058)
  t235 = extract<63:56>(v2056)
  t236 = extract<55:48>(v2056)
  t237 = extract<47:40>(v2056)
  t238 = extract<39:32>(v2056)
  t239 = extract<31:24>(v2056)
  t240 = extract<23:16>(v2056)
  t241 = extract<15:8>(v2056)
  t242 = extract<63:56>(v2051)
  t243 = extract<55:48>(v2051)
  t244 = extract<47:40>(v2051)
  t245 = extract<39:32>(v2051)
  t246 = extract<31:24>(v2051)
  t247 = extract<23:16>(v2051)
  t248 = extract<15:8>(v2051)
  t249 = extract<63:56>(v2053)
  t250 = extract<55:48>(v2053)
  t251 = extract<47:40>(v2053)
  t252 = extract<39:32>(v2053)
  t253 = extract<31:24>(v2053)
  t254 = extract<23:16>(v2053)
  t255 = extract<15:8>(v2053)
  t256 = extract<63:56>(v2055)
  t257 = extract<55:48>(v2055)
  t258 = extract<47:40>(v2055)
  t259 = extract<39:32>(v2055)
  t260 = extract<31:24>(v2055)
  t261 = extract<23:16>(v2055)
  t262 = extract<15:8>(v2055)
  t263 = extract<63:56>(v2057)
  t264 = extract<55:48>(v2057)
  t265 = extract<47:40>(v2057)
  t266 = extract<39:32>(v2057)
  t267 = extract<31:24>(v2057)
  t268 = extract<23:16>(v2057)
  t269 = extract<15:8>(v2057)
  t270 = extract<63:56>(v2403)
  t271 = extract<55:48>(v2403)
  t272 = extract<47:40>(v2403)
  t273 = extract<39:32>(v2403)
  t274 = extract<31:24>(v2403)
  t275 = extract<23:16>(v2403)
  t276 = extract<15:8>(v2403)
  t277 = extract<63:56>(v2059)
  t278 = extract<55:48>(v2059)
  t279 = extract<47:40>(v2059)
  t280 = extract<39:32>(v2059)
  t281 = extract<31:24>(v2059)
  t282 = extract<23:16>(v2059)
  t283 = extract<15:8>(v2059)
  t284 = extract<63:56>(v2049)
  t285 = extract<55:48>(v2049)
  t286 = extract<47:40>(v2049)
  t287 = extract<39:32>(v2049)
  t288 = extract<31:24>(v2049)
  t289 = extract<23:16>(v2049)
  t290 = extract<15:8>(v2049)
  t291 = (v3739 - v3602)
  t292 = (extract<31:0>(v3748) + zext<?>(v3757))
  t293 = extract<63:56>(v3802)
  t294 = extract<55:48>(v3802)
  t295 = extract<47:40>(v3802)
  t296 = extract<39:32>(v3802)
  t297 = extract<31:24>(v3802)
  t298 = extract<23:16>(v3802)
  t299 = extract<15:8>(v3802)
  t300 = extract<63:56>(v3887)
  t301 = extract<55:48>(v3887)
  t302 = extract<47:40>(v3887)
  t303 = extract<39:32>(v3887)
  t304 = extract<31:24>(v3887)
  t305 = extract<23:16>(v3887)
  t306 = extract<15:8>(v3887)
  t307 = extract<63:56>(v3534)
  t308 = extract<55:48>(v3534)
  t309 = extract<47:40>(v3534)
  t310 = extract<39:32>(v3534)
  t311 = extract<31:24>(v3534)
  t312 = extract<23:16>(v3534)
  t313 = extract<15:8>(v3534)
  t314 = extract<31:0>(v3596)
  t315 = extract<63:56>(v3596)
  t316 = extract<55:48>(v3596)
  t317 = extract<47:40>(v3596)
  t318 = extract<39:32>(v3596)
  t319 = extract<31:24>(v3596)
  t320 = extract<23:16>(v3596)
  t321 = extract<15:8>(v3596)
  t322 = (v4155 & 0x3fffffff)
  t323 = (v4099 & 0x3fffffff)
  t324 = extract<31:0>(v4184)
  t325 = (v4191 & 0x3fffffff)
  t326 = extract<31:24>(v4194)
  t327 = extract<23:16>(v4194)
  t328 = extract<15:8>(v4194)
  t329 = extract<63:56>(v4350)
  t330 = extract<55:48>(v4350)
  t331 = extract<47:40>(v4350)
  t332 = extract<39:32>(v4350)
  t333 = extract<31:24>(v4350)
  t334 = extract<23:16>(v4350)
  t335 = extract<15:8>(v4350)
  t336 = extract<63:56>(v4363)
  t337 = extract<55:48>(v4363)
  t338 = extract<47:40>(v4363)
  t339 = extract<39:32>(v4363)
  t340 = extract<31:24>(v4363)
  t341 = extract<23:16>(v4363)
  t342 = extract<15:8>(v4363)
  t343 = extract<63:56>(v4376)
  t344 = extract<55:48>(v4376)
  t345 = extract<47:40>(v4376)
  t346 = extract<39:32>(v4376)
  t347 = extract<31:24>(v4376)
  t348 = extract<23:16>(v4376)
  t349 = extract<15:8>(v4376)
  t350 = extract<63:56>(v4389)
  t351 = extract<55:48>(v4389)
  t352 = extract<47:40>(v4389)
  t353 = extract<39:32>(v4389)
  t354 = extract<31:24>(v4389)
  t355 = extract<23:16>(v4389)
  t356 = extract<15:8>(v4389)
  t357 = extract<63:56>(v4402)
  t358 = extract<55:48>(v4402)
  t359 = extract<47:40>(v4402)
  t360 = extract<39:32>(v4402)
  t361 = extract<31:24>(v4402)
  t362 = extract<23:16>(v4402)
  t363 = extract<15:8>(v4402)
  t364 = extract<63:56>(v4415)
  t365 = extract<55:48>(v4415)
  t366 = extract<47:40>(v4415)
  t367 = extract<39:32>(v4415)
  t368 = extract<31:24>(v4415)
  t369 = extract<23:16>(v4415)
  t370 = extract<15:8>(v4415)
  t371 = extract<63:56>(v4428)
  t372 = extract<55:48>(v4428)
  t373 = extract<47:40>(v4428)
  t374 = extract<39:32>(v4428)
  t375 = extract<31:24>(v4428)
  t376 = extract<23:16>(v4428)
  t377 = extract<15:8>(v4428)
  t378 = (v4226 & 0x3fffffff)
  t379 = extract<7:0>(v4675)
  t380 = zext<?>(v4810)
  t381 = extract<63:56>(v4821)
  t382 = extract<55:48>(v4821)
  t383 = extract<47:40>(v4821)
  t384 = extract<39:32>(v4821)
  t385 = extract<31:24>(v4821)
  t386 = extract<23:16>(v4821)
  t387 = extract<15:8>(v4821)
  t388 = extract<63:56>(v4901)
  t389 = extract<55:48>(v4901)
  t390 = extract<47:40>(v4901)
  t391 = extract<39:32>(v4901)
  t392 = extract<31:24>(v4901)
  t393 = extract<23:16>(v4901)
  t394 = extract<15:8>(v4901)
  t395 = (v5583 - v5590)
  t396 = (0x1 & ((v5517 == 1) ? 0x1 : 0x0))
  t397 = zext<?>(v5611)
  t398 = (extract<31:0>(v5609) & v5612)
  t399 = extract<63:56>(v5656)
  t400 = extract<55:48>(v5656)
  t401 = extract<47:40>(v5656)
  t402 = extract<39:32>(v5656)
  t403 = extract<31:24>(v5655)
  t404 = extract<23:16>(v5655)
  t405 = extract<15:8>(v5655)
  t406 = extract<63:56>(v5685)
  t407 = extract<55:48>(v5685)
  t408 = extract<47:40>(v5685)
  t409 = extract<39:32>(v5685)
  t410 = extract<31:24>(v5685)
  t411 = extract<23:16>(v5685)
  t412 = extract<15:8>(v5685)
  t413 = extract<63:56>(v6685)
  t414 = extract<55:48>(v6685)
  t415 = extract<47:40>(v6685)
  t416 = extract<39:32>(v6685)
  t417 = extract<31:24>(v6685)
  t418 = extract<23:16>(v6685)
  t419 = extract<15:8>(v6685)
  t420 = extract<63:56>(v6782)
  t421 = extract<55:48>(v6782)
  t422 = extract<47:40>(v6782)
  t423 = extract<39:32>(v6782)
  t424 = extract<31:24>(v6782)
  t425 = extract<23:16>(v6782)
  t426 = extract<15:8>(v6782)
  t427 = (0x54e9a | extract<31:0>(v7119))
  t428 = (v7110 - v7103)
  t429 = ((0x54e9a + extract<31:0>(v7119)) + zext<?>(v7147))
  t430 = (v7110 - v7162)
  t431 = (v7153 - (v7137 + zext<?>(v7171)))
  t432 = extract<63:56>(v7190)
  t433 = extract<55:48>(v7190)
  t434 = extract<47:40>(v7190)
  t435 = extract<39:32>(v7190)
  t436 = extract<31:24>(v7190)
  t437 = extract<23:16>(v7190)
  t438 = extract<15:8>(v7190)
  t439 = extract<63:56>(v7210)
  t440 = extract<55:48>(v7210)
  t441 = extract<47:40>(v7210)
  t442 = extract<39:32>(v7210)
  t443 = extract<31:24>(v7210)
  t444 = extract<23:16>(v7210)
  t445 = extract<15:8>(v7210)
  t446 = (0x6ec16804 | extract<31:0>(v7078))
  t447 = (0x6ec16804 + extract<31:0>(v7078))
  t448 = (v7240 - v7232)
  t449 = extract<63:56>(v7264)
  t450 = extract<55:48>(v7264)
  t451 = extract<47:40>(v7264)
  t452 = extract<39:32>(v7264)
  t453 = extract<31:24>(v7264)
  t454 = extract<23:16>(v7264)
  t455 = extract<15:8>(v7264)
  t456 = extract<63:56>(v7308)
  t457 = extract<55:48>(v7308)
  t458 = extract<47:40>(v7308)
  t459 = extract<39:32>(v7308)
  t460 = extract<31:24>(v7308)
  t461 = extract<23:16>(v7308)
  t462 = extract<15:8>(v7308)
  t463 = (v7240 & 0x3ffffff)
  t464 = (v7253 & 0x3ffffff)
  t465 = extract<31:0>((v7365 + v7354))
  t466 = (0x4e9acc5b | extract<31:0>(v7354))
  t467 = (0x2c16804 - v7334)
  t468 = (v7342 - v7334)
  t469 = (v7381 + extract<31:0>(v7407))
  t470 = (v7426 & 0x3ffffff)
  t471 = (v7426 - v7384)
  t472 = (v7445 - extract<31:0>(v7424))
  t473 = (0x3ffffff & v7454)
  t474 = (0x153 | extract<31:0>(v7494))
  t475 = (0x29acc5b - v7437)
  t476 = (extract<31:0>(v7354) + extract<31:0>(v7407))
  t477 = (v7528 & 0x3ffffff)
  t478 = (extract<31:0>(v7551) & extract<31:0>(v7407))
  t479 = (v7553 | extract<31:0>(v7526))
  t480 = (v7463 - v7437)
  t481 = extract<63:56>(v7586)
  t482 = extract<55:48>(v7586)
  t483 = extract<47:40>(v7586)
  t484 = extract<39:32>(v7586)
  t485 = extract<31:24>(v7586)
  t486 = extract<23:16>(v7586)
  t487 = extract<15:8>(v7586)
  t488 = extract<63:56>(v6962)
  t489 = extract<55:48>(v6962)
  t490 = extract<47:40>(v6962)
  t491 = extract<39:32>(v6962)
  t492 = extract<31:24>(v6962)
  t493 = extract<23:16>(v6962)
  t494 = extract<15:8>(v6962)
  t495 = extract<63:56>(v7068)
  t496 = extract<55:48>(v7068)
  t497 = extract<47:40>(v7068)
  t498 = extract<39:32>(v7068)
  t499 = extract<31:24>(v7068)
  t500 = extract<23:16>(v7068)
  t501 = extract<15:8>(v7068)
  t502 = (v7384 + extract<31:0>(v7424))
  t503 = -(v7625)
  t504 = (v7634 & 0x3ffffff)
  t505 = (extract<31:0>(v7657) & extract<31:0>(v7424))
  t506 = (v7659 | extract<31:0>(v7610))
  t507 = (v7667 + v7503)
  t508 = (0x153 + extract<31:0>(v7494))
  t509 = (v7684 + v7561)
  t510 = (v7693 - v7675)
  t511 = extract<63:56>(v7795)
  t512 = extract<55:48>(v7795)
  t513 = extract<47:40>(v7795)
  t514 = extract<39:32>(v7795)
  t515 = extract<31:24>(v7795)
  t516 = extract<23:16>(v7795)
  t517 = extract<15:8>(v7795)
  t518 = extract<63:56>(v7916)
  t519 = extract<55:48>(v7916)
  t520 = extract<47:40>(v7916)
  t521 = extract<39:32>(v7916)
  t522 = extract<31:24>(v7916)
  t523 = extract<23:16>(v7916)
  t524 = extract<15:8>(v7916)
  t525 = extract<63:56>(v8053)
  t526 = extract<55:48>(v8053)
  t527 = extract<47:40>(v8053)
  t528 = extract<39:32>(v8053)
  t529 = extract<31:24>(v8053)
  t530 = extract<23:16>(v8053)
  t531 = extract<15:8>(v8053)
  t532 = extract<63:56>(v8193)
  t533 = extract<55:48>(v8193)
  t534 = extract<47:40>(v8193)
  t535 = extract<39:32>(v8193)
  t536 = extract<31:24>(v8193)
  t537 = extract<23:16>(v8193)
  t538 = extract<15:8>(v8193)
  t539 = extract<63:56>(v8336)
  t540 = extract<55:48>(v8336)
  t541 = extract<47:40>(v8336)
  t542 = extract<39:32>(v8336)
  t543 = extract<31:24>(v8336)
  t544 = extract<23:16>(v8336)
  t545 = extract<15:8>(v8336)
  t546 = extract<63:56>(v8365)
  t547 = extract<55:48>(v8365)
  t548 = extract<47:40>(v8365)
  t549 = extract<39:32>(v8365)
  t550 = extract<31:24>(v8365)
  t551 = extract<23:16>(v8365)
  t552 = extract<15:8>(v8365)
  t553 = extract<7:0>(v8588)
  t554 = (0x2 * extract<7:0>(v8588))
  t555 = (0x3 * extract<7:0>(v8588))
  t556 = (0x4 * extract<7:0>(v8588))
  t557 = (0x5 * extract<7:0>(v8588))
  t558 = (0x6 * extract<7:0>(v8588))
  t559 = (0x7 * extract<7:0>(v8588))
  t560 = (0x8 * extract<7:0>(v8588))
  t561 = (0x9 * extract<7:0>(v8588))
  t562 = (0xa * extract<7:0>(v8588))
  t563 = (0xb * extract<7:0>(v8588))
  t564 = (0xc * extract<7:0>(v8588))
  t565 = (0xd * extract<7:0>(v8588))
  t566 = (0xe * extract<7:0>(v8588))
  t567 = (0xf * extract<7:0>(v8588))
  t568 = (0x10 * extract<7:0>(v8588))
  t569 = (0x11 * extract<7:0>(v8588))
  t570 = (0x12 * extract<7:0>(v8588))
  t571 = (0x13 * extract<7:0>(v8588))
  t572 = (0x14 * extract<7:0>(v8588))
  t573 = (0x15 * extract<7:0>(v8588))
  t574 = (0x16 * extract<7:0>(v8588))
  t575 = (0x17 * extract<7:0>(v8588))
  t576 = (0x18 * extract<7:0>(v8588))
  t577 = (0x19 * extract<7:0>(v8588))
  t578 = (0x1a * extract<7:0>(v8588))
  t579 = (0x1b * extract<7:0>(v8588))
  t580 = (0x1c * extract<7:0>(v8588))
  t581 = (0x1d * extract<7:0>(v8588))
  t582 = (0x1e * extract<7:0>(v8588))
  t583 = (0x1f * extract<7:0>(v8588))
  t584 = (0x20 * extract<7:0>(v8588))
  t585 = (0x21 * extract<7:0>(v8588))
  t586 = (0x22 * extract<7:0>(v8588))
  t587 = (0x23 * extract<7:0>(v8588))
  t588 = (0x24 * extract<7:0>(v8588))
  t589 = (0x25 * extract<7:0>(v8588))
  t590 = (0x26 * extract<7:0>(v8588))
  t591 = (0x27 * extract<7:0>(v8588))
  t592 = (0x28 * extract<7:0>(v8588))
  t593 = (0x29 * extract<7:0>(v8588))
  t594 = (0x2a * extract<7:0>(v8588))
  t595 = (0x2b * extract<7:0>(v8588))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14108941d: mov rax, qword ptr [r12]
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

    // 0x141c96b23: imul rdi, r9
    rdi = v2852;

    // 0x141c96b27: mov r15, r9
    r15 = v2826;

    // 0x141c96b2d: mov r9, r8
    r9 = v2794;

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

    // 0x141c96bfb: imul rsi, r15
    rsi = v3088;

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

    // 0x141c96c67: imul rcx, r15
    rcx = v3236;

    // 0x141c96c8e: mov rsi, r10
    rsi = v3211;

    // 0x141c96c9f: sub rdx, rdi
    rdx = v3277;

    // 0x141c96ca2: add rsi, rdi
    rsi = v3295;

    // 0x141c96cad: add rsi, rdx
    rsi = v3326;

    // 0x141c96ce1: imul rdi, r15
    rdi = v3396;

    // 0x141c96ce5: mov r13, r15
    r13 = v2864;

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

    // 0x141c96e4b: imul rcx, r13
    rcx = v3879;

    // 0x141c96e53: sub rax, rcx
    rax = t13;

    // 0x141c96e60: add rcx, rax
    rcx = t14;

    // 0x141c96e63: mov r10, rcx
    r10 = v3912;

    // 0x141c96e6b: mov r11, rdi
    r11 = v3534;

    // 0x141c96e72: mov rbx, rdi
    rbx = v3534;

    // 0x141c96e75: and rbx, rax
    rbx = t15;

    // 0x141c96e78: mov rcx, r14
    rcx = v3553;

    // 0x141c96e82: mov rdi, r14
    rdi = v3553;

    // 0x141c96e88: shr r11, 0x16
    r11 = t16;

    // 0x141c96e8c: and r11, rax
    r11 = t17;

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
    r14 = t18;

    // 0x141c96ef1: mov eax, r14d
    rax = t18;

    // 0x141c96ef4: sub r14d, esi
    r14 = t18;

    // 0x141c96f06: mov edx, r15d
    rdx = t19;

    // 0x141c96f09: and edx, r10d
    rdx = t20;

    // 0x141c96f0c: and eax, r10d
    rax = t21;

    // 0x141c96f0f: and r14d, r10d
    r14 = t22;

    // 0x141c96f12: mov rsi, r15
    rsi = v3596;

    // 0x141c96f15: shr rsi, 0x1e
    rsi = t23;

    // 0x141c96f19: mov r12d, esi
    r12 = t24;

    // 0x141c96f1c: and r12d, r10d
    r12 = t25;

    // 0x141c96f2c: add esi, r15d
    rsi = t26;

    // 0x141c96f3b: mov rax, qword ptr [rbp - 8]
    rax = v3534;

    // 0x141c96f3f: shr rax, 0x2c
    rax = t27;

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
    rax = t28;

    // 0x141c97041: mov eax, esi
    rax = t26;

    // 0x141c97043: sub eax, r13d
    rax = t26;

    // 0x141c97046: add eax, ebx
    rax = t26;

    // 0x141c97048: mov r9d, eax
    r9 = t26;

    // 0x141c9704b: shl rax, 0x1e
    rax = t29;

    // 0x141c9704f: or r14, rax
    r14 = t30;

    // 0x141c97052: mov rax, rcx
    rax = v4562;

    // 0x141c97055: shr rax, 0x3b
    rax = t31;

    // 0x141c97059: mov r10, rax
    r10 = v4624;

    // 0x141c97069: and r9d, edi
    r9 = t32;

    // 0x141c9706c: add esi, ebx
    rsi = t26;

    // 0x141c9706e: and esi, edi
    rsi = t33;

    // 0x141c97070: shr rcx, 0x3c
    rcx = t34;

    // 0x141c970a0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3190;

    // 0x141c970a4: mov r12, qword ptr [rsi + rdi]
    r12 = v4510;

    // 0x141c970bb: add al, cl
    rax = t35;

    // 0x141c970bd: add al, r15b
    rax = t35;

    // 0x141c970c0: sub al, dl
    rax = t35;

    // 0x141c970cc: and rcx, r14
    rcx = t36;

    // 0x141c970cf: movzx eax, al
    rax = t37;

    // 0x141c970d2: shl rax, 0x3c
    rax = t38;

    // 0x141c970d6: or rcx, rax
    rcx = t39;

    // 0x141c970e0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3860;

    // 0x141c970e4: mov rax, qword ptr [rbp - 0x60]
    rax = v3887;

    // 0x141c970e8: sub rdx, rax
    rdx = t40;

    // 0x141c970eb: add rax, qword ptr [rbp - 0x90]
    rax = t41;

    // 0x141c970f2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4138;

    // 0x141c970f6: sub rdx, rsi
    rdx = v4843;

    // 0x141c970f9: add rax, rsi
    rax = v4851;

    // 0x141c970fc: mov rsi, rax
    rsi = v4869;

    // 0x141c97109: add rax, rsi
    rax = t42;

    // 0x141c9710c: add rdx, rcx
    rdx = t43;

    // 0x141c97114: add rax, rdx
    rax = v4881;

    // 0x141c97125: mov rsi, r12
    rsi = v4744;

    // 0x141c9712f: mov rcx, rsi
    rcx = v4931;

    // 0x141c97136: mov rdx, rsi
    rdx = v4931;

    // 0x141c9714d: mov r8, r12
    r8 = v4744;

    // 0x141c97157: mov rcx, r8
    rcx = v4978;

    // 0x141c9715e: mov rsi, r8
    rsi = v4978;

    // 0x141c97165: shr rsi, cl
    rsi = v4993;

    // 0x141c97180: mov r8, r12
    r8 = v4744;

    // 0x141c9718a: mov rcx, r8
    rcx = v5040;

    // 0x141c97191: mov r9, r8
    r9 = v5040;

    // 0x141c971c9: mov r8, r12
    r8 = v4744;

    // 0x141c971d3: mov rcx, r8
    rcx = v5117;

    // 0x141c971da: mov r9, r8
    r9 = v5117;

    // 0x141c9720e: mov r8, r12
    r8 = v4744;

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
    rdx = t44;

    // 0x141c97268: imul rdx, rdi
    rdx = t45;

    // 0x141c9726c: mov rcx, rdx
    rcx = v5294;

    // 0x141c9726f: shr rcx, 0x3c
    rcx = t46;

    // 0x141c97273: mov rsi, rdx
    rsi = v5294;

    // 0x141c97276: shr rsi, 0x20
    rsi = t47;

    // 0x141c9727a: shr rsi, cl
    rsi = t48;

    // 0x141c9727d: xor rsi, rdx
    rsi = t49;

    // 0x141c9728a: mov r9, r10
    r9 = v5283;

    // 0x141c9728d: xor r9, r8
    r9 = t50;

    // 0x141c97290: imul r9, r8
    r9 = t51;

    // 0x141c97294: mov rcx, r9
    rcx = v5341;

    // 0x141c97297: shr rcx, 0x3c
    rcx = t52;

    // 0x141c9729b: mov rdx, r9
    rdx = v5341;

    // 0x141c9729e: shr rdx, 0x20
    rdx = t53;

    // 0x141c972a2: shr rdx, cl
    rdx = t54;

    // 0x141c972a5: imul rsi, rdi
    rsi = t55;

    // 0x141c972a9: xor rdx, r9
    rdx = t56;

    // 0x141c972ac: imul rdx, r8
    rdx = t57;

    // 0x141c972b0: xor rsi, rdx
    rsi = t58;

    // 0x141c972bd: mov r8, r10
    r8 = v5283;

    // 0x141c972c0: mov r11, r10
    r11 = v5283;

    // 0x141c972c3: xor r8, rdi
    r8 = t59;

    // 0x141c972c6: imul r8, rdi
    r8 = t60;

    // 0x141c972ca: mov rcx, r8
    rcx = v5405;

    // 0x141c972cd: shr rcx, 0x3c
    rcx = t61;

    // 0x141c972d1: mov r9, r8
    r9 = v5405;

    // 0x141c972d4: shr r9, 0x20
    r9 = t62;

    // 0x141c972d8: shr r9, cl
    r9 = t63;

    // 0x141c972e5: xor rcx, rsi
    rcx = t64;

    // 0x141c972e8: xor r9, r8
    r9 = t65;

    // 0x141c972eb: imul r9, rdi
    r9 = t66;

    // 0x141c972ef: xor r9, rdx
    r9 = t67;

    // 0x141c972fc: xor rdi, r9
    rdi = t68;

    // 0x141c97303: mov r13, qword ptr [rbp - 0x68]
    r13 = v2796;

    // 0x141c9730a: mov r10, qword ptr [rbp - 0x40]
    r10 = v2864;

    // 0x141c9731f: sub rsi, rax
    rsi = v5498;

    // 0x141c97322: imul rsi, r8
    rsi = v5500;

    // 0x141c97326: or rdi, rcx
    rdi = t69;

    // 0x141c97329: sete bl
    rbx = t70;

    // 0x141c97336: mov r8, r11
    r8 = v5396;

    // 0x141c97339: mov r14, r11
    r14 = v5396;

    // 0x141c9733c: xor r8, rdi
    r8 = t71;

    // 0x141c9733f: imul r8, rdi
    r8 = t72;

    // 0x141c97343: mov rcx, r8
    rcx = v5534;

    // 0x141c97346: shr rcx, 0x3c
    rcx = t73;

    // 0x141c9734a: mov r9, r8
    r9 = v5534;

    // 0x141c9734d: shr r9, 0x20
    r9 = t74;

    // 0x141c97351: shr r9, cl
    r9 = t75;

    // 0x141c97354: xor r9, r8
    r9 = t76;

    // 0x141c97357: imul r9, rdi
    r9 = t77;

    // 0x141c9735b: mov r8, r10
    r8 = v5478;

    // 0x141c9735e: and r8b, bl
    r8 = t78;

    // 0x141c97361: xor r9, rdx
    r9 = t79;

    // 0x141c97373: sete dil
    rdi = t80;

    // 0x141c97377: mov r11, rdi
    r11 = v5607;

    // 0x141c9737a: movzx edi, r8b
    rdi = t81;

    // 0x141c97388: mov r9, r14
    r9 = v5525;

    // 0x141c9738b: xor r9, r8
    r9 = t82;

    // 0x141c9738e: imul r9, r8
    r9 = t83;

    // 0x141c97392: mov rcx, r9
    rcx = v5626;

    // 0x141c97395: shr rcx, 0x3c
    rcx = t84;

    // 0x141c97399: mov r10, r9
    r10 = v5626;

    // 0x141c9739c: shr r10, 0x20
    r10 = t85;

    // 0x141c973a0: shr r10, cl
    r10 = t86;

    // 0x141c973a3: and r11d, edi
    r11 = t87;

    // 0x141c973aa: xor r10, r9
    r10 = t88;

    // 0x141c973ad: imul r10, r8
    r10 = t89;

    // 0x141c973b1: xor r10, rdx
    r10 = t90;

    // 0x141c973bb: add rsi, rax
    rsi = v5508;

    // 0x141c973be: mov rcx, r10
    rcx = v5685;

    // 0x141c973c1: sub rcx, rsi
    rcx = t91;

    // 0x141c973ce: add r15, rcx
    r15 = t92;

    // 0x141c973d1: imul r15, r11
    r15 = t93;

    // 0x141c973d5: add r15, rsi
    r15 = t94;

    // 0x141c973e2: mov rdx, r12
    rdx = v4744;

    // 0x141c973ec: mov rcx, rdx
    rcx = v5754;

    // 0x141c973f3: mov rsi, rdx
    rsi = v5754;

    // 0x141c9740a: mov r9, r12
    r9 = v4744;

    // 0x141c97414: mov rcx, r9
    rcx = v5801;

    // 0x141c9741b: mov rdx, r9
    rdx = v5801;

    // 0x141c9743d: mov r8, r12
    r8 = v4744;

    // 0x141c97447: mov rcx, r8
    rcx = v5863;

    // 0x141c9744e: mov r9, r8
    r9 = v5863;

    // 0x141c9747f: mov r8, qword ptr [rbp - 0x18]
    r8 = v2968;

    // 0x141c97490: sub rsi, r15
    rsi = t95;

    // 0x141c974b2: mov r8, r12
    r8 = v4744;

    // 0x141c974bc: mov rcx, r8
    rcx = v5993;

    // 0x141c974c3: mov r9, r8
    r9 = v5993;

    // 0x141c974f5: mov r8, r12
    r8 = v4744;

    // 0x141c974ff: mov rcx, r8
    rcx = v6070;

    // 0x141c97506: mov r9, r8
    r9 = v6070;

    // 0x141c97524: sub r9, r15
    r9 = t96;

    // 0x141c97527: sub r9, rsi
    r9 = v6137;

    // 0x141c97534: add rdx, r9
    rdx = t97;

    // 0x141c97541: mov rax, qword ptr [rbp - 0xb8]
    rax = v3553;

    // 0x141c97548: mov r10, rax
    r10 = v6165;

    // 0x141c9754b: xor r10, r8
    r10 = v6163;

    // 0x141c97552: mov rcx, r10
    rcx = v6176;

    // 0x141c97559: mov r9, r10
    r9 = v6176;

    // 0x141c9756d: mov rbx, rax
    rbx = v6165;

    // 0x141c97570: xor rbx, r11
    rbx = v6205;

    // 0x141c97577: mov rcx, rbx
    rcx = v6216;

    // 0x141c9757e: mov rdi, rbx
    rdi = v6216;

    // 0x141c975b0: mov r10, rax
    r10 = v6165;

    // 0x141c975b3: xor r10, r9
    r10 = v6283;

    // 0x141c975ba: mov rcx, r10
    rcx = v6294;

    // 0x141c975c1: mov r11, r10
    r11 = v6294;

    // 0x141c975e6: mov r11, qword ptr [rbp - 0x10]
    r11 = v3184;

    // 0x141c975f4: add r9, r15
    r9 = v5735;

    // 0x141c97601: sub r10, r9
    r10 = t98;

    // 0x141c97622: mov r11, rax
    r11 = v6165;

    // 0x141c97625: xor r11, r8
    r11 = v6418;

    // 0x141c9762c: mov rcx, r11
    rcx = v6429;

    // 0x141c97633: mov r14, r11
    r14 = v6429;

    // 0x141c9765e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3349;

    // 0x141c97665: mov rcx, qword ptr [rcx + r8]
    rcx = v4510;

    // 0x141c97680: mov r14, r8
    r14 = v6509;

    // 0x141c9768d: xor rax, r8
    rax = v6518;

    // 0x141c97694: mov rcx, rax
    rcx = v6527;

    // 0x141c9769b: mov rbx, rax
    rbx = v6527;

    // 0x141c976af: sub rbx, r15
    rbx = t99;

    // 0x141c976b2: sub rbx, rsi
    rbx = v6574;

    // 0x141c976b5: sub rbx, rdx
    rbx = v6582;

    // 0x141c976b8: sub rbx, r10
    rbx = v6590;

    // 0x141c976c5: add rax, rbx
    rax = t100;

    // 0x141c976c8: add r9, qword ptr [rbp - 0xd0]
    r9 = t101;

    // 0x141c976cf: add r9, r10
    r9 = v6616;

    // 0x141c976dc: add rcx, r9
    rcx = t102;

    // 0x141c976df: mov rdi, rcx
    rdi = v6634;

    // 0x141c976eb: mov rdx, r12
    rdx = v4744;

    // 0x141c976f9: add rdi, rax
    rdi = v6642;

    // 0x141c97700: mov rax, qword ptr [rbp - 0x70]
    rax = v4350;

    // 0x141c97704: sub rax, rdx
    rax = t103;

    // 0x141c97707: mov r11, qword ptr [rbp - 0x30]
    r11 = v5261;

    // 0x141c9770f: add rax, rdx
    rax = v6663;

    // 0x141c97712: mov rdx, rax
    rdx = v6720;

    // 0x141c97722: mov r15, rax
    r15 = v6732;

    // 0x141c97736: mov r8, rcx
    r8 = v6754;

    // 0x141c97740: mov r10, qword ptr [rbp - 0x28]
    r10 = v5656;

    // 0x141c97744: mov rsi, r10
    rsi = v6776;

    // 0x141c97747: mov r13, qword ptr [rbp - 0x38]
    r13 = v5480;

    // 0x141c9774b: or rsi, r13
    rsi = t104;

    // 0x141c9775e: imul r15, rsi
    r15 = t105;

    // 0x141c9776c: mov rax, r12
    rax = v4744;

    // 0x141c97775: sub rax, r15
    rax = t106;

    // 0x141c97778: mov rcx, r8
    rcx = v6761;

    // 0x141c9777e: sub rcx, r15
    rcx = t107;

    // 0x141c97781: add r15, rdx
    r15 = t108;

    // 0x141c97784: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6101;

    // 0x141c97788: or rdx, qword ptr [rbp - 8]
    rdx = v5949;

    // 0x141c97790: mov r8, rdx
    r8 = v6890;

    // 0x141c97797: sub rcx, rax
    rcx = v6872;

    // 0x141c9779a: add r15, rax
    r15 = v6880;

    // 0x141c9779d: or r14, qword ptr [rbp - 0x18]
    r14 = v6385;

    // 0x141c977ab: add rcx, rax
    rcx = t109;

    // 0x141c977b6: add r15, rcx
    r15 = v6922;

    // 0x141c977b9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4363;

    // 0x141c977c0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4376;

    // 0x141c977c4: sub rcx, rdx
    rcx = t110;

    // 0x141c977cb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4402;

    // 0x141c977d2: sub r9, rdx
    r9 = t111;

    // 0x141c977d5: sub r9, rcx
    r9 = v6988;

    // 0x141c977d8: mov rax, r9
    rax = v6996;

    // 0x141c977db: imul rax, rsi
    rax = t112;

    // 0x141c977df: add rcx, rax
    rcx = v7006;

    // 0x141c977e2: sub r9, rax
    r9 = t113;

    // 0x141c977e5: mov rax, rdx
    rax = v6972;

    // 0x141c977e8: add rax, rcx
    rax = t114;

    // 0x141c977eb: neg rcx
    rcx = t115;

    // 0x141c977f2: add rax, rcx
    rax = v7028;

    // 0x141c977f5: sub r9, rcx
    r9 = v7018;

    // 0x141c977fc: add r9, rax
    r9 = v7048;

    // 0x141c977ff: mov rcx, r12
    rcx = v4744;

    // 0x141c97802: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4415;

    // 0x141c97809: or rcx, rdi
    rcx = t116;

    // 0x141c9780c: lea rax, [r12 + rdi]
    rax = t117;

    // 0x141c97810: mov rdx, rax
    rdx = v7087;

    // 0x141c97813: sub rax, rcx
    rax = t118;

    // 0x141c97820: mov rsi, rdi
    rsi = v7078;

    // 0x141c97823: and rsi, rcx
    rsi = t119;

    // 0x141c97826: and rdx, rcx
    rdx = t120;

    // 0x141c97829: mov r8, rdi
    r8 = v7078;

    // 0x141c9782c: shr r8, 0x2a
    r8 = t121;

    // 0x141c97830: mov r14, r12
    r14 = v4744;

    // 0x141c9783a: or ebx, r8d
    rbx = t122;

    // 0x141c97840: adc r14d, r8d
    r14 = t123;

    // 0x141c97843: and rax, rcx
    rax = t124;

    // 0x141c97849: sbb r14d, ebx
    r14 = t125;

    // 0x141c97856: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3515;

    // 0x141c9785d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4901;

    // 0x141c97865: shl r14, 0x2a
    r14 = t126;

    // 0x141c97869: or r14, rax
    r14 = t127;

    // 0x141c97873: mov rcx, r12
    rcx = v4744;

    // 0x141c97878: or eax, edi
    rax = t128;

    // 0x141c9787a: add r12d, edi
    r12 = t129;

    // 0x141c9787d: mov r8, rcx
    r8 = v7228;

    // 0x141c97880: mov esi, r12d
    rsi = t129;

    // 0x141c97883: sub r12d, eax
    r12 = t130;

    // 0x141c97886: mov rax, qword ptr [rbp - 0x20]
    rax = v4389;

    // 0x141c9788a: sub rax, r14
    rax = t131;

    // 0x141c97891: or r11, r13
    r11 = v6780;

    // 0x141c9789b: or r11, r10
    r11 = t132;

    // 0x141c9789e: imul r11, rax
    r11 = t133;

    // 0x141c978b0: and esi, edx
    rsi = t134;

    // 0x141c978b2: and r12d, edx
    r12 = t135;

    // 0x141c978b5: mov rax, rdi
    rax = v7078;

    // 0x141c978b8: mov rcx, rdi
    rcx = v7078;

    // 0x141c978bb: shr rax, 0x1a
    rax = t136;

    // 0x141c978bf: mov r11, r8
    r11 = v7249;

    // 0x141c978c2: mov r14, r8
    r14 = v7249;

    // 0x141c978cf: lea r8d, [r11 + rax]
    r8 = t137;

    // 0x141c978d3: or r11d, eax
    r11 = t138;

    // 0x141c978da: seta dil
    rdi = t139;

    // 0x141c978e3: seta bl
    rbx = t140;

    // 0x141c978e6: add r8d, edi
    r8 = t141;

    // 0x141c978e9: mov esi, r8d
    rsi = t141;

    // 0x141c978ec: and esi, edx
    rsi = t142;

    // 0x141c978ee: sub r8d, r11d
    r8 = t143;

    // 0x141c978f1: sub r8d, ebx
    r8 = t144;

    // 0x141c978f4: and edx, r8d
    rdx = t145;

    // 0x141c978f7: shl r8, 0x1a
    r8 = t146;

    // 0x141c978fb: or r12, r8
    r12 = t147;

    // 0x141c97902: mov r8, rcx
    r8 = v7352;

    // 0x141c97905: shr r8, 0x34
    r8 = t148;

    // 0x141c9790c: or r13d, r8d
    r13 = t149;

    // 0x141c97914: seta cl
    rcx = t150;

    // 0x141c97917: add eax, edi
    rax = t151;

    // 0x141c97921: sete r10b
    r10 = t152;

    // 0x141c97925: and r10d, edi
    r10 = t153;

    // 0x141c97928: or r10d, ecx
    r10 = t154;

    // 0x141c9792f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x141c97936: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6685;

    // 0x141c97941: seta al
    rax = t155;

    // 0x141c97948: mov r15, rcx
    r15 = v7584;

    // 0x141c9794b: add r11d, ebx
    r11 = t156;

    // 0x141c9794e: neg r11d
    r11 = t157;

    // 0x141c9795a: sete cl
    rcx = t158;

    // 0x141c9795d: and ecx, ebx
    rcx = t159;

    // 0x141c9795f: or ecx, eax
    rcx = t160;

    // 0x141c97961: add ecx, r13d
    rcx = t161;

    // 0x141c97964: add r14d, r8d
    r14 = t162;

    // 0x141c97967: add r14d, r10d
    r14 = t163;

    // 0x141c9796a: sub r14d, ecx
    r14 = t164;

    // 0x141c97977: and rax, r12
    rax = t165;

    // 0x141c9797a: shl r14, 0x34
    r14 = t166;

    // 0x141c9797e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7210;

    // 0x141c97985: sub rax, rbx
    rax = t167;

    // 0x141c97988: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7308;

    // 0x141c9798c: sub rax, rsi
    rax = t168;

    // 0x141c9798f: add rax, r14
    rax = t169;

    // 0x141c97992: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7264;

    // 0x141c97996: sub rdx, rsi
    rdx = t170;

    // 0x141c97999: lea rcx, [rsi + rbx]
    rcx = t171;

    // 0x141c9799d: mov r12, qword ptr [rbp - 0x50]
    r12 = v6890;

    // 0x141c979a5: add rcx, rax
    rcx = v7765;

    // 0x141c979a8: sub rdx, rax
    rdx = v7757;

    // 0x141c979ab: mov r13, qword ptr [rbp - 0x48]
    r13 = v6930;

    // 0x141c979b3: add rdx, rcx
    rdx = v7773;

    // 0x141c979c7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3802;

    // 0x141c979ce: imul rax, rcx
    rax = t172;

    // 0x141c979d2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3553;

    // 0x141c979d9: sub rcx, rsi
    rcx = v7816;

    // 0x141c979dc: mov r10, qword ptr [rbp - 0x38]
    r10 = v5480;

    // 0x141c979e0: imul rcx, r10
    rcx = v7824;

    // 0x141c979f2: add rsi, rcx
    rsi = v7834;

    // 0x141c979f5: sub rax, rsi
    rax = t173;

    // 0x141c979f8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5656;

    // 0x141c979fc: imul rax, rdi
    rax = t174;

    // 0x141c97a00: add rsi, rax
    rsi = t175;

    // 0x141c97a03: add rax, rcx
    rax = t176;

    // 0x141c97a06: sub rdx, rax
    rdx = t177;

    // 0x141c97a0d: add rdx, rsi
    rdx = v7866;

    // 0x141c97a10: mov rax, qword ptr [rbp - 0x98]
    rax = v4821;

    // 0x141c97a17: sub rax, rdx
    rax = t178;

    // 0x141c97a1e: add rax, rdx
    rax = v7894;

    // 0x141c97a32: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4402;

    // 0x141c97a39: imul rax, rcx
    rax = t179;

    // 0x141c97a3d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4445;

    // 0x141c97a44: sub rcx, rdx
    rcx = v7937;

    // 0x141c97a47: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7283;

    // 0x141c97a4e: imul r8, rcx
    r8 = v7945;

    // 0x141c97a52: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3010;

    // 0x141c97a59: sub rsi, rdx
    rsi = v7959;

    // 0x141c97a5c: add rdx, r8
    rdx = v7955;

    // 0x141c97a5f: sub rax, rdx
    rax = t180;

    // 0x141c97a62: imul rax, rdi
    rax = t181;

    // 0x141c97a66: sub rsi, rax
    rsi = t182;

    // 0x141c97a69: sub rsi, r8
    rsi = t183;

    // 0x141c97a6c: add r8, rax
    r8 = t184;

    // 0x141c97a6f: sub rcx, r8
    rcx = t185;

    // 0x141c97a72: add rax, rdx
    rax = t186;

    // 0x141c97a79: sub rcx, rsi
    rcx = v8013;

    // 0x141c97a7c: add rax, rsi
    rax = v8021;

    // 0x141c97a83: add rax, rcx
    rax = v8041;

    // 0x141c97a97: mov r8, qword ptr [rbp - 0x30]
    r8 = v5261;

    // 0x141c97aa9: add r9, rax
    r9 = v8080;

    // 0x141c97aac: mov rsi, r10
    rsi = v7832;

    // 0x141c97aaf: imul r9, r10
    r9 = v8082;

    // 0x141c97ac3: imul r10, rdi
    r10 = t187;

    // 0x141c97ac7: sub rax, r10
    rax = t188;

    // 0x141c97ad4: add rcx, rax
    rcx = t189;

    // 0x141c97ad7: mov rdx, qword ptr [rbp - 8]
    rdx = v5949;

    // 0x141c97adf: or rdx, rsi
    rdx = v8090;

    // 0x141c97ae2: or rdx, rdi
    rdx = t190;

    // 0x141c97ae5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4415;

    // 0x141c97aec: sub rsi, rbx
    rsi = t191;

    // 0x141c97aef: or rdx, r13
    rdx = v8149;

    // 0x141c97af2: or rdx, r8
    rdx = v8166;

    // 0x141c97af5: mov r11, qword ptr [rbp - 0x40]
    r11 = v6101;

    // 0x141c97af9: or rdx, r11
    rdx = v8173;

    // 0x141c97afc: imul rdx, rsi
    rdx = t192;

    // 0x141c97b00: add rdx, rbx
    rdx = t193;

    // 0x141c97b0a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4428;

    // 0x141c97b11: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6490;

    // 0x141c97b18: sub rsi, rbx
    rsi = t194;

    // 0x141c97b1f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6732;

    // 0x141c97b26: sub rdi, rsi
    rdi = v8230;

    // 0x141c97b36: imul rdi, qword ptr [rbp - 0x68]
    rdi = t195;

    // 0x141c97b3b: lea rdx, [rsi + rdi]
    rdx = v8256;

    // 0x141c97b3f: mov r14, rdi
    r14 = v8256;

    // 0x141c97b42: mov rdi, rsi
    rdi = v8224;

    // 0x141c97b45: lea rsi, [rdx + rbx]
    rsi = t196;

    // 0x141c97b49: neg rdx
    rdx = t197;

    // 0x141c97b50: mov r12, qword ptr [rbp - 0x58]
    r12 = v6754;

    // 0x141c97b57: sub r12, rdi
    r12 = v8282;

    // 0x141c97b5a: sub r12, r14
    r12 = t198;

    // 0x141c97b5d: add rsi, rdx
    rsi = v8266;

    // 0x141c97b60: sub r12, rdx
    r12 = v8298;

    // 0x141c97b6d: add r12, rdx
    r12 = t199;

    // 0x141c97b74: add r12, rsi
    r12 = v8306;

    // 0x141c97b8f: add rdx, qword ptr [rbp - 0x90]
    rdx = t200;

    // 0x141c97b9d: sub rax, rcx
    rax = v8118;

    // 0x141c97baa: add rdx, rax
    rdx = t201;

    // 0x141c97bb1: sub rax, rdx
    rax = v8384;

    // 0x141c97bbe: add rsi, rax
    rsi = t202;

    // 0x141c97bd4: sub rax, rsi
    rax = v8406;

    // 0x141c97bd7: add rax, rdi
    rax = t203;

    // 0x141c97bdf: add r8, qword ptr [rbp - 0xd8]
    r8 = v2874;

    // 0x141c97be9: add r8, r10
    r8 = t204;

    // 0x141c97bec: add r8, rcx
    r8 = v8470;

    // 0x141c97bef: add r8, rdx
    r8 = v8478;

    // 0x141c97bf2: add r8, rsi
    r8 = v8486;

    // 0x141c97bf5: add r8, rax
    r8 = v8494;

    // 0x141c97c02: add rax, r8
    rax = t205;

    // 0x141c97c05: add rax, qword ptr [rbp - 0x10]
    rax = t206;

    // 0x141c97c09: mov r12, r15
    r12 = v7623;

    // 0x141c97c13: pop rbp
    rbp = v2057;

    // 0x1403fe313: mov rsp, r12
    rsp = v8528;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6962;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7068;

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
    r9 = v7795;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7916;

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
    rbx = v8053;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8193;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8336;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fe323: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t207;
    *(uint8_t*)0x7fff001fee4e = t208;
    *(uint8_t*)0x7fff001fee4d = t209;
    *(uint8_t*)0x7fff001fee4c = t210;
    *(uint8_t*)0x7fff001fee4b = t211;
    *(uint8_t*)0x7fff001fee4a = t212;
    *(uint8_t*)0x7fff001fee49 = t213;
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
    *(uint8_t*)0x7fff001fee77 = t214;
    *(uint8_t*)0x7fff001fee76 = t215;
    *(uint8_t*)0x7fff001fee75 = t216;
    *(uint8_t*)0x7fff001fee74 = t217;
    *(uint8_t*)0x7fff001fee73 = t218;
    *(uint8_t*)0x7fff001fee72 = t219;
    *(uint8_t*)0x7fff001fee71 = t220;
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
    *(uint8_t*)0x7fff001fee97 = t221;
    *(uint8_t*)0x7fff001fee96 = t222;
    *(uint8_t*)0x7fff001fee95 = t223;
    *(uint8_t*)0x7fff001fee94 = t224;
    *(uint8_t*)0x7fff001fee93 = t225;
    *(uint8_t*)0x7fff001fee92 = t226;
    *(uint8_t*)0x7fff001fee91 = t227;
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
    *(uint8_t*)0x7fff001feecf = t228;
    *(uint8_t*)0x7fff001feece = t229;
    *(uint8_t*)0x7fff001feecd = t230;
    *(uint8_t*)0x7fff001feecc = t231;
    *(uint8_t*)0x7fff001feecb = t232;
    *(uint8_t*)0x7fff001feeca = t233;
    *(uint8_t*)0x7fff001feec9 = t234;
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
    *(uint8_t*)0x7fff001fee27 = t235;
    *(uint8_t*)0x7fff001fee26 = t236;
    *(uint8_t*)0x7fff001fee25 = t237;
    *(uint8_t*)0x7fff001fee24 = t238;
    *(uint8_t*)0x7fff001fee23 = t239;
    *(uint8_t*)0x7fff001fee22 = t240;
    *(uint8_t*)0x7fff001fee21 = t241;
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
    *(uint8_t*)0x7fff001fef2f = t242;
    *(uint8_t*)0x7fff001fef2e = t243;
    *(uint8_t*)0x7fff001fef2d = t244;
    *(uint8_t*)0x7fff001fef2c = t245;
    *(uint8_t*)0x7fff001fef2b = t246;
    *(uint8_t*)0x7fff001fef2a = t247;
    *(uint8_t*)0x7fff001fef29 = t248;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t249;
    *(uint8_t*)0x7fff001fef3e = t250;
    *(uint8_t*)0x7fff001fef3d = t251;
    *(uint8_t*)0x7fff001fef3c = t252;
    *(uint8_t*)0x7fff001fef3b = t253;
    *(uint8_t*)0x7fff001fef3a = t254;
    *(uint8_t*)0x7fff001fef39 = t255;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t256;
    *(uint8_t*)0x7fff001fef46 = t257;
    *(uint8_t*)0x7fff001fef45 = t258;
    *(uint8_t*)0x7fff001fef44 = t259;
    *(uint8_t*)0x7fff001fef43 = t260;
    *(uint8_t*)0x7fff001fef42 = t261;
    *(uint8_t*)0x7fff001fef41 = t262;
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
    *(uint8_t*)0x7fff001fef67 = t263;
    *(uint8_t*)0x7fff001fef66 = t264;
    *(uint8_t*)0x7fff001fef65 = t265;
    *(uint8_t*)0x7fff001fef64 = t266;
    *(uint8_t*)0x7fff001fef63 = t267;
    *(uint8_t*)0x7fff001fef62 = t268;
    *(uint8_t*)0x7fff001fef61 = t269;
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
    *(uint8_t*)0x7fff001fef97 = t270;
    *(uint8_t*)0x7fff001fef96 = t271;
    *(uint8_t*)0x7fff001fef95 = t272;
    *(uint8_t*)0x7fff001fef94 = t273;
    *(uint8_t*)0x7fff001fef93 = t274;
    *(uint8_t*)0x7fff001fef92 = t275;
    *(uint8_t*)0x7fff001fef91 = t276;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t277;
    *(uint8_t*)0x7fff001fef9e = t278;
    *(uint8_t*)0x7fff001fef9d = t279;
    *(uint8_t*)0x7fff001fef9c = t280;
    *(uint8_t*)0x7fff001fef9b = t281;
    *(uint8_t*)0x7fff001fef9a = t282;
    *(uint8_t*)0x7fff001fef99 = t283;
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
    *(uint8_t*)0x7fff001fefb7 = t284;
    *(uint8_t*)0x7fff001fefb6 = t285;
    *(uint8_t*)0x7fff001fefb5 = t286;
    *(uint8_t*)0x7fff001fefb4 = t287;
    *(uint8_t*)0x7fff001fefb3 = t288;
    *(uint8_t*)0x7fff001fefb2 = t289;
    *(uint8_t*)0x7fff001fefb1 = t290;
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

    // 0x14040ddf6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14108942e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14108943f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c96abe: push rbp
    *(uint8_t*)0x7fff001fee37 = t263;
    *(uint8_t*)0x7fff001fee36 = t264;
    *(uint8_t*)0x7fff001fee35 = t265;
    *(uint8_t*)0x7fff001fee34 = t266;
    *(uint8_t*)0x7fff001fee33 = t267;
    *(uint8_t*)0x7fff001fee32 = t268;
    *(uint8_t*)0x7fff001fee31 = t269;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c96afa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2b909c0f241ba5b2;

    // 0x141c96b33: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2876;

    // 0x141c96b64: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc2869c96c679eea6;

    // 0x141c96b78: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xe587d1a0b244813a;

    // 0x141c96b8c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xe587d1a0b2448139;

    // 0x141c96b9f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2993;

    // 0x141c96bb0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xc4;
    *(uint8_t*)0x7fff001fed56 = 0x41;
    *(uint8_t*)0x7fff001fed55 = 0xe5;
    *(uint8_t*)0x7fff001fed54 = 0x2d;
    *(uint8_t*)0x7fff001fed53 = 0xae;
    *(uint8_t*)0x7fff001fed52 = 0xc1;
    *(uint8_t*)0x7fff001fed51 = 0xf1;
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
    *(bytes<0>*)<sym> = t291;

    // 0x141c96dfc: adc r11d, r9d
    *(bytes<0>*)<sym> = t292;

    // 0x141c96e02: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96e0f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t293;
    *(uint8_t*)0x7fff001fed3e = t294;
    *(uint8_t*)0x7fff001fed3d = t295;
    *(uint8_t*)0x7fff001fed3c = t296;
    *(uint8_t*)0x7fff001fed3b = t297;
    *(uint8_t*)0x7fff001fed3a = t298;
    *(uint8_t*)0x7fff001fed39 = t299;
    *(uint64_t*)0x7fff001fed38 = v3802;

    // 0x141c96e30: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3839;

    // 0x141c96e44: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3860;

    // 0x141c96e4f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t300;
    *(uint8_t*)0x7fff001fedd6 = t301;
    *(uint8_t*)0x7fff001fedd5 = t302;
    *(uint8_t*)0x7fff001fedd4 = t303;
    *(uint8_t*)0x7fff001fedd3 = t304;
    *(uint8_t*)0x7fff001fedd2 = t305;
    *(uint8_t*)0x7fff001fedd1 = t306;
    *(uint64_t*)0x7fff001fedd0 = v3887;

    // 0x141c96e6e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t307;
    *(uint8_t*)0x7fff001fee2e = t308;
    *(uint8_t*)0x7fff001fee2d = t309;
    *(uint8_t*)0x7fff001fee2c = t310;
    *(uint8_t*)0x7fff001fee2b = t311;
    *(uint8_t*)0x7fff001fee2a = t312;
    *(uint8_t*)0x7fff001fee29 = t313;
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
    *(bytes<0>*)<sym> = t314;

    // 0x141c96eeb: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t315;
    *(uint8_t*)0x7fff001fedee = t316;
    *(uint8_t*)0x7fff001feded = t317;
    *(uint8_t*)0x7fff001fedec = t318;
    *(uint8_t*)0x7fff001fedeb = t319;
    *(uint8_t*)0x7fff001fedea = t320;
    *(uint8_t*)0x7fff001fede9 = t321;
    *(uint64_t*)0x7fff001fede8 = v3596;

    // 0x141c96efc: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4138;

    // 0x141c96f06: mov edx, r15d
    *(bytes<0>*)<sym> = t314;

    // 0x141c96f09: and edx, r10d
    *(bytes<0>*)<sym> = t322;

    // 0x141c96f0c: and eax, r10d
    *(bytes<0>*)<sym> = t323;

    // 0x141c96f0f: and r14d, r10d
    *(bytes<0>*)<sym> = t323;

    // 0x141c96f19: mov r12d, esi
    *(bytes<0>*)<sym> = t324;

    // 0x141c96f1c: and r12d, r10d
    *(bytes<0>*)<sym> = t325;

    // 0x141c96f1f: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = t326;
    *(uint8_t*)0x7fff001fede2 = t327;
    *(uint8_t*)0x7fff001fede1 = t328;
    *(uint32_t*)0x7fff001fede0 = v4194;

    // 0x141c96f26: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96f2c: add esi, r15d
    *(bytes<0>*)<sym> = t324;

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
    *(uint8_t*)0x7fff001fedc7 = t329;
    *(uint8_t*)0x7fff001fedc6 = t330;
    *(uint8_t*)0x7fff001fedc5 = t331;
    *(uint8_t*)0x7fff001fedc4 = t332;
    *(uint8_t*)0x7fff001fedc3 = t333;
    *(uint8_t*)0x7fff001fedc2 = t334;
    *(uint8_t*)0x7fff001fedc1 = t335;
    *(uint64_t*)0x7fff001fedc0 = v4350;

    // 0x141c96f95: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t336;
    *(uint8_t*)0x7fff001fedae = t337;
    *(uint8_t*)0x7fff001fedad = t338;
    *(uint8_t*)0x7fff001fedac = t339;
    *(uint8_t*)0x7fff001fedab = t340;
    *(uint8_t*)0x7fff001fedaa = t341;
    *(uint8_t*)0x7fff001feda9 = t342;
    *(uint64_t*)0x7fff001feda8 = v4363;

    // 0x141c96fa3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t343;
    *(uint8_t*)0x7fff001fedb6 = t344;
    *(uint8_t*)0x7fff001fedb5 = t345;
    *(uint8_t*)0x7fff001fedb4 = t346;
    *(uint8_t*)0x7fff001fedb3 = t347;
    *(uint8_t*)0x7fff001fedb2 = t348;
    *(uint8_t*)0x7fff001fedb1 = t349;
    *(uint64_t*)0x7fff001fedb0 = v4376;

    // 0x141c96fae: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t350;
    *(uint8_t*)0x7fff001fee16 = t351;
    *(uint8_t*)0x7fff001fee15 = t352;
    *(uint8_t*)0x7fff001fee14 = t353;
    *(uint8_t*)0x7fff001fee13 = t354;
    *(uint8_t*)0x7fff001fee12 = t355;
    *(uint8_t*)0x7fff001fee11 = t356;
    *(uint64_t*)0x7fff001fee10 = v4389;

    // 0x141c96fb9: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t357;
    *(uint8_t*)0x7fff001fed6e = t358;
    *(uint8_t*)0x7fff001fed6d = t359;
    *(uint8_t*)0x7fff001fed6c = t360;
    *(uint8_t*)0x7fff001fed6b = t361;
    *(uint8_t*)0x7fff001fed6a = t362;
    *(uint8_t*)0x7fff001fed69 = t363;
    *(uint64_t*)0x7fff001fed68 = v4402;

    // 0x141c96fc7: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t364;
    *(uint8_t*)0x7fff001fed86 = t365;
    *(uint8_t*)0x7fff001fed85 = t366;
    *(uint8_t*)0x7fff001fed84 = t367;
    *(uint8_t*)0x7fff001fed83 = t368;
    *(uint8_t*)0x7fff001fed82 = t369;
    *(uint8_t*)0x7fff001fed81 = t370;
    *(uint64_t*)0x7fff001fed80 = v4415;

    // 0x141c96fd5: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t371;
    *(uint8_t*)0x7fff001fed36 = t372;
    *(uint8_t*)0x7fff001fed35 = t373;
    *(uint8_t*)0x7fff001fed34 = t374;
    *(uint8_t*)0x7fff001fed33 = t375;
    *(uint8_t*)0x7fff001fed32 = t376;
    *(uint8_t*)0x7fff001fed31 = t377;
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
    *(uint8_t*)0x7fff001fed2f = 0x15;
    *(uint8_t*)0x7fff001fed2e = 0x3a;
    *(uint8_t*)0x7fff001fed2d = 0x6b;
    *(uint8_t*)0x7fff001fed2c = 0x31;
    *(uint8_t*)0x7fff001fed2b = 0x6e;
    *(uint8_t*)0x7fff001fed2a = 0xc1;
    *(uint8_t*)0x7fff001fed29 = 0x68;
    *(uint64_t*)0x7fff001fed28 = v4510;

    // 0x141c97069: and r9d, edi
    *(bytes<0>*)<sym> = t378;

    // 0x141c9706e: and esi, edi
    *(bytes<0>*)<sym> = t378;

    // 0x141c97077: cmp dword ptr [rbp - 0x50], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97081: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97090: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970a8: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970cf: movzx eax, al
    *(bytes<0>*)<sym> = t379;
    *(bytes<0>*)<sym> = t380;

    // 0x141c970d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t381;
    *(uint8_t*)0x7fff001fed9e = t382;
    *(uint8_t*)0x7fff001fed9d = t383;
    *(uint8_t*)0x7fff001fed9c = t384;
    *(uint8_t*)0x7fff001fed9b = t385;
    *(uint8_t*)0x7fff001fed9a = t386;
    *(uint8_t*)0x7fff001fed99 = t387;
    *(uint64_t*)0x7fff001fed98 = v4821;

    // 0x141c97117: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t388;
    *(uint8_t*)0x7fff001fedbe = t389;
    *(uint8_t*)0x7fff001fedbd = t390;
    *(uint8_t*)0x7fff001fedbc = t391;
    *(uint8_t*)0x7fff001fedbb = t392;
    *(uint8_t*)0x7fff001fedba = t393;
    *(uint8_t*)0x7fff001fedb9 = t394;
    *(uint64_t*)0x7fff001fedb8 = v4901;

    // 0x141c9723d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7afd8e408a99e15a;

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
    *(bytes<0>*)<sym> = t395;

    // 0x141c9737a: movzx edi, r8b
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x141c973a3: and r11d, edi
    *(bytes<0>*)<sym> = t398;

    // 0x141c973a6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t399;
    *(uint8_t*)0x7fff001fee0e = t400;
    *(uint8_t*)0x7fff001fee0d = t401;
    *(uint8_t*)0x7fff001fee0c = t402;
    *(uint8_t*)0x7fff001fee0b = t403;
    *(uint8_t*)0x7fff001fee0a = t404;
    *(uint8_t*)0x7fff001fee09 = t405;
    *(uint64_t*)0x7fff001fee08 = v5656;

    // 0x141c973b4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t406;
    *(uint8_t*)0x7fff001feda6 = t407;
    *(uint8_t*)0x7fff001feda5 = t408;
    *(uint8_t*)0x7fff001feda4 = t409;
    *(uint8_t*)0x7fff001feda3 = t410;
    *(uint8_t*)0x7fff001feda2 = t411;
    *(uint8_t*)0x7fff001feda1 = t412;
    *(uint64_t*)0x7fff001feda0 = v5685;

    // 0x141c97497: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5949;

    // 0x141c974e4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb1390c5b2a296ce7;

    // 0x141c97516: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6101;

    // 0x141c97607: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6385;

    // 0x141c97651: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8ce0a8e94207ddea;

    // 0x141c97669: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x15;
    *(uint8_t*)0x7fff001fed96 = 0x3a;
    *(uint8_t*)0x7fff001fed95 = 0x6b;
    *(uint8_t*)0x7fff001fed94 = 0x31;
    *(uint8_t*)0x7fff001fed93 = 0x6e;
    *(uint8_t*)0x7fff001fed92 = 0xc1;
    *(uint8_t*)0x7fff001fed91 = 0x68;
    *(uint64_t*)0x7fff001fed90 = v6490;

    // 0x141c976f5: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6516;

    // 0x141c976fc: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
    *(uint64_t*)0x7fff001fee20 = v6685;

    // 0x141c97725: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xdd;
    *(uint8_t*)0x7fff001fedc6 = 0x23;
    *(uint8_t*)0x7fff001fedc5 = 0xd0;
    *(uint8_t*)0x7fff001fedc4 = 0x87;
    *(uint8_t*)0x7fff001fedc3 = 0xb6;
    *(uint8_t*)0x7fff001fedc2 = 0xc8;
    *(uint8_t*)0x7fff001fedc1 = 0x54;
    *(uint64_t*)0x7fff001fedc0 = v6732;

    // 0x141c97739: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x70;
    *(uint8_t*)0x7fff001fedde = 0xb5;
    *(uint8_t*)0x7fff001feddd = 0xe2;
    *(uint8_t*)0x7fff001feddc = 0x4f;
    *(uint8_t*)0x7fff001feddb = 0xf2;
    *(uint8_t*)0x7fff001fedda = 0x72;
    *(uint8_t*)0x7fff001fedd9 = 0xc5;
    *(uint64_t*)0x7fff001fedd8 = v6754;

    // 0x141c97762: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t420;
    *(uint8_t*)0x7fff001fedce = t421;
    *(uint8_t*)0x7fff001fedcd = t422;
    *(uint8_t*)0x7fff001fedcc = t423;
    *(uint8_t*)0x7fff001fedcb = t424;
    *(uint8_t*)0x7fff001fedca = t425;
    *(uint8_t*)0x7fff001fedc9 = t426;
    *(uint64_t*)0x7fff001fedc8 = v6782;

    // 0x141c97793: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6890;

    // 0x141c977b2: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6930;

    // 0x141c9783a: or ebx, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x141c9783d: cmp rdx, rsi
    *(bytes<0>*)<sym> = t428;

    // 0x141c97840: adc r14d, r8d
    *(bytes<0>*)<sym> = t429;

    // 0x141c97846: cmp rdx, rax
    *(bytes<0>*)<sym> = t430;

    // 0x141c97849: sbb r14d, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x141c97861: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = t432;
    *(uint8_t*)0x7fff001ff00e = t433;
    *(uint8_t*)0x7fff001ff00d = t434;
    *(uint8_t*)0x7fff001ff00c = t435;
    *(uint8_t*)0x7fff001ff00b = t436;
    *(uint8_t*)0x7fff001ff00a = t437;
    *(uint8_t*)0x7fff001ff009 = t438;
    *(uint64_t*)0x7fff001ff008 = v7190;

    // 0x141c9786c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t439;
    *(uint8_t*)0x7fff001fedae = t440;
    *(uint8_t*)0x7fff001fedad = t441;
    *(uint8_t*)0x7fff001fedac = t442;
    *(uint8_t*)0x7fff001fedab = t443;
    *(uint8_t*)0x7fff001fedaa = t444;
    *(uint8_t*)0x7fff001feda9 = t445;
    *(uint64_t*)0x7fff001feda8 = v7210;

    // 0x141c97878: or eax, edi
    *(bytes<0>*)<sym> = t446;

    // 0x141c9787a: add r12d, edi
    *(bytes<0>*)<sym> = t447;

    // 0x141c97883: sub r12d, eax
    *(bytes<0>*)<sym> = t448;

    // 0x141c9788d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t449;
    *(uint8_t*)0x7fff001fee16 = t450;
    *(uint8_t*)0x7fff001fee15 = t451;
    *(uint8_t*)0x7fff001fee14 = t452;
    *(uint8_t*)0x7fff001fee13 = t453;
    *(uint8_t*)0x7fff001fee12 = t454;
    *(uint8_t*)0x7fff001fee11 = t455;
    *(uint64_t*)0x7fff001fee10 = v7264;

    // 0x141c97894: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7283;

    // 0x141c978a2: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t456;
    *(uint8_t*)0x7fff001fedb6 = t457;
    *(uint8_t*)0x7fff001fedb5 = t458;
    *(uint8_t*)0x7fff001fedb4 = t459;
    *(uint8_t*)0x7fff001fedb3 = t460;
    *(uint8_t*)0x7fff001fedb2 = t461;
    *(uint8_t*)0x7fff001fedb1 = t462;
    *(uint64_t*)0x7fff001fedb0 = v7308;

    // 0x141c978b0: and esi, edx
    *(bytes<0>*)<sym> = t463;

    // 0x141c978b2: and r12d, edx
    *(bytes<0>*)<sym> = t464;

    // 0x141c978cf: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t465;

    // 0x141c978d3: or r11d, eax
    *(bytes<0>*)<sym> = t466;

    // 0x141c978d8: cmp ebx, esi
    *(bytes<0>*)<sym> = t467;

    // 0x141c978e0: cmp r12d, esi
    *(bytes<0>*)<sym> = t468;

    // 0x141c978e6: add r8d, edi
    *(bytes<0>*)<sym> = t469;

    // 0x141c978ec: and esi, edx
    *(bytes<0>*)<sym> = t470;

    // 0x141c978ee: sub r8d, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x141c978f1: sub r8d, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x141c978f4: and edx, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x141c9790c: or r13d, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x141c97911: cmp r10d, esi
    *(bytes<0>*)<sym> = t475;

    // 0x141c97917: add eax, edi
    *(bytes<0>*)<sym> = t476;

    // 0x141c9791c: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t477;

    // 0x141c97925: and r10d, edi
    *(bytes<0>*)<sym> = t478;

    // 0x141c97928: or r10d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x141c9792d: cmp edx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x141c9793a: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t481;
    *(uint8_t*)0x7fff001fee46 = t482;
    *(uint8_t*)0x7fff001fee45 = t483;
    *(uint8_t*)0x7fff001fee44 = t484;
    *(uint8_t*)0x7fff001fee43 = t485;
    *(uint8_t*)0x7fff001fee42 = t486;
    *(uint8_t*)0x7fff001fee41 = t487;
    *(uint64_t*)0x7fff001fee40 = v7586;

    // 0x141c9793d: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
    *(uint64_t*)0x7fff001fee48 = v6962;

    // 0x141c97944: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t495;
    *(uint8_t*)0x7fff001fee76 = t496;
    *(uint8_t*)0x7fff001fee75 = t497;
    *(uint8_t*)0x7fff001fee74 = t498;
    *(uint8_t*)0x7fff001fee73 = t499;
    *(uint8_t*)0x7fff001fee72 = t500;
    *(uint8_t*)0x7fff001fee71 = t501;
    *(uint64_t*)0x7fff001fee70 = v7068;

    // 0x141c9794b: add r11d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x141c9794e: neg r11d
    *(bytes<0>*)<sym> = t503;

    // 0x141c97953: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t504;

    // 0x141c9795d: and ecx, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x141c9795f: or ecx, eax
    *(bytes<0>*)<sym> = t506;

    // 0x141c97961: add ecx, r13d
    *(bytes<0>*)<sym> = t507;

    // 0x141c97964: add r14d, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x141c97967: add r14d, r10d
    *(bytes<0>*)<sym> = t509;

    // 0x141c9796a: sub r14d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x141c979b6: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t511;
    *(uint8_t*)0x7fff001fef2e = t512;
    *(uint8_t*)0x7fff001fef2d = t513;
    *(uint8_t*)0x7fff001fef2c = t514;
    *(uint8_t*)0x7fff001fef2b = t515;
    *(uint8_t*)0x7fff001fef2a = t516;
    *(uint8_t*)0x7fff001fef29 = t517;
    *(uint64_t*)0x7fff001fef28 = v7795;

    // 0x141c97a21: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v7916;

    // 0x141c97a86: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t525;
    *(uint8_t*)0x7fff001fef96 = t526;
    *(uint8_t*)0x7fff001fef95 = t527;
    *(uint8_t*)0x7fff001fef94 = t528;
    *(uint8_t*)0x7fff001fef93 = t529;
    *(uint8_t*)0x7fff001fef92 = t530;
    *(uint8_t*)0x7fff001fef91 = t531;
    *(uint64_t*)0x7fff001fef90 = v8053;

    // 0x141c97b03: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t532;
    *(uint8_t*)0x7fff001fef9e = t533;
    *(uint8_t*)0x7fff001fef9d = t534;
    *(uint8_t*)0x7fff001fef9c = t535;
    *(uint8_t*)0x7fff001fef9b = t536;
    *(uint8_t*)0x7fff001fef9a = t537;
    *(uint8_t*)0x7fff001fef99 = t538;
    *(uint64_t*)0x7fff001fef98 = v8193;

    // 0x141c97b77: mov qword ptr [r15 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v8336;

    // 0x141c97b96: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t546;
    *(uint8_t*)0x7fff001fefde = t547;
    *(uint8_t*)0x7fff001fefdd = t548;
    *(uint8_t*)0x7fff001fefdc = t549;
    *(uint8_t*)0x7fff001fefdb = t550;
    *(uint8_t*)0x7fff001fefda = t551;
    *(uint8_t*)0x7fff001fefd9 = t552;
    *(uint64_t*)0x7fff001fefd8 = v8365;

    // 0x1403fe316: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x1403fe31b;

    // 0x1403fe323: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe3;
    *(uint64_t*)0x7fff001feff8 = 0x1403fe327;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;
```
