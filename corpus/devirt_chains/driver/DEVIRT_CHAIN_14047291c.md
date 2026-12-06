# Devirtualized pseudocode — chain driver_14047291c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047291c` |
| seed | `0x6690bb1eb0d40085` |
| insns_emulated | `3776` |
| expected_insns | `1109` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x145a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 6422 |
| stmts after lifting | 2340 |
| constant-only writes before fold | 1205 |
| constant-only writes after fold  | 1205 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 670 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x145c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3536 >> 0x25)
    t4 = (v3600 & v3598)
    t5 = (v3611 & v3609)
    t6 = (v3716 >> 0x26)
    t7 = (v3683 & v3598)
    t8 = (v3746 >> 0x27)
    t9 = zext<?>(v3763)
   t10 = (v3685 & v3598)
   t11 = (v3787 << 0x27)
   t12 = (v3795 | v3772)
   t13 = (v3860 + v3802)
   t14 = (v3829 - v3887)
   t15 = (v3910 + v3902)
   t16 = (v3937 & v3922)
   t17 = (v3924 >> 0x16)
   t18 = (v3968 & v3922)
   t19 = zext<?>(v4099)
   t20 = zext<?>(v4155)
   t21 = zext<?>(v4158)
   t22 = zext<?>(v4166)
   t23 = zext<?>(v4174)
   t24 = (v4182 >> 0x1e)
   t25 = zext<?>(v4191)
   t26 = zext<?>(v4194)
   t27 = zext<?>(v4226)
   t28 = (v4256 >> 0x2c)
   t29 = (v4564 >> 0x1d)
   t30 = (v4598 << 0x1e)
   t31 = (v4175 | v4608)
   t32 = (v4622 >> 0x3b)
   t33 = zext<?>(v4651)
   t34 = zext<?>(v4667)
   t35 = (v4562 >> 0x3c)
   t36 = concat(0x0, extract<7:0>(v4675))
   t37 = (v4801 & v4615)
   t38 = zext<?>(v4811)
   t39 = (v4812 << 0x3c)
   t40 = (v4803 | v4814)
   t41 = (v4839 - v4841)
   t42 = (v4841 + v3839)
   t43 = (v4843 - v4859)
   t44 = (v4851 + v4859)
   t45 = (v4879 + v4877)
   t46 = (v4861 + v4821)
   t47 = (v4881 + v4897)
   t48 = (v5285 ^ v5281)
   t49 = (v5287 * v5281)
   t50 = (v5298 >> 0x3c)
   t51 = (v5307 >> 0x20)
   t52 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
   t53 = (v5316 ^ v5294)
   t54 = (v5332 ^ v5330)
   t55 = (v5334 * v5330)
   t56 = (v5345 >> 0x3c)
   t57 = (v5354 >> 0x20)
   t58 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t59 = (v5323 * v5281)
   t60 = (v5363 ^ v5341)
   t61 = (v5374 * v5330)
   t62 = (v5370 ^ v5381)
   t63 = (v5394 ^ v5392)
   t64 = (v5398 * v5392)
   t65 = (v5409 >> 0x3c)
   t66 = (v5418 >> 0x20)
   t67 = (v5420 >> (zext<64>(extract<7:0>(v5411)) & 0x3f))
   t68 = (v5434 ^ v5385)
   t69 = (v5427 ^ v5405)
   t70 = (v5443 * v5392)
   t71 = (v5450 ^ v5381)
   t72 = (v5461 ^ v5454)
   t73 = (v5463 | v5436)
   t74 = concat(0x0, ((v5517 == 1) ? 0x1 : 0x0))
   t75 = (v5523 ^ v5521)
   t76 = (v5527 * v5521)
   t77 = (v5538 >> 0x3c)
   t78 = (v5547 >> 0x20)
   t79 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
   t80 = (v5556 ^ v5534)
   t81 = (v5563 * v5521)
   t82 = concat(0x0, (0x1 & ((v5517 == 1) ? 0x1 : 0x0)))
   t83 = (v5570 ^ v5381)
   t84 = concat(0x0, ((v5605 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v5612)
   t86 = (v5617 ^ v5615)
   t87 = (v5619 * v5615)
   t88 = (v5630 >> 0x3c)
   t89 = (v5639 >> 0x20)
   t90 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t91 = zext<?>(v5655)
   t92 = (v5648 ^ v5626)
   t93 = (v5674 * v5615)
   t94 = (v5681 ^ v5381)
   t95 = (v5711 - v5703)
   t96 = (v5721 + v5713)
   t97 = (v5723 * v5656)
   t98 = (v5731 + v5703)
   t99 = (v5939 - v5735)
  t100 = (v6130 - v5735)
  t101 = (v6137 - v5962)
  t102 = (v6153 + v6145)
  t103 = (v6365 + v5735)
  t104 = (v6375 - v6367)
  t105 = (v6567 - v5735)
  t106 = (v6574 - v5962)
  t107 = (v6590 - v6398)
  t108 = (v6606 + v6598)
  t109 = (v6367 + v4337)
  t110 = (v6616 + v6398)
  t111 = (v6632 + v6624)
  t112 = (v6704 - v6663)
  t113 = (v6778 | v6780)
  t114 = (v6799 * v6782)
  t115 = (v6846 - v6807)
  t116 = (v6864 - v6807)
  t117 = (v6807 + v6728)
  t118 = (v6872 - v6897)
  t119 = (v6880 + v6897)
  t120 = (v6914 + v6937)
  t121 = (v6922 + v6947)
  t122 = (v6970 - v6972)
  t123 = (v6986 - v6972)
  t124 = (v7004 * v6782)
  t125 = (v6996 - v7006)
  t126 = (v7026 + v7010)
  t127 = -(v7010)
  t128 = (v7028 + v7044)
  t129 = (v7018 - v7044)
  t130 = (v7064 + v7048)
  t131 = (v7076 | v7078)
  t132 = (v4744 + v7078)
  t133 = (v7087 - v7080)
  t134 = (v7101 & v7099)
  t135 = (v7089 & v7099)
  t136 = (v7117 >> 0x2a)
  t137 = zext<?>(v7137)
  t138 = zext<?>(v7153)
  t139 = (v7091 & v7099)
  t140 = zext<?>(v7177)
  t141 = (v7178 << 0x2a)
  t142 = (v7203 | v7162)
  t143 = zext<?>(v7232)
  t144 = zext<?>(v7240)
  t145 = zext<?>(v7253)
  t146 = (v7262 - v7210)
  t147 = (v7283 | v6776)
  t148 = (v7301 * v7264)
  t149 = zext<?>(v7334)
  t150 = zext<?>(v7342)
  t151 = (v7350 >> 0x1a)
  t152 = zext<?>(v7381)
  t153 = zext<?>(v7384)
  t154 = concat(0x0, (((~(v7401) & ~(v7405)) == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, (((~(v7418) & ~(v7422)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7426)
  t157 = zext<?>(v7437)
  t158 = zext<?>(v7445)
  t159 = zext<?>(v7454)
  t160 = zext<?>(v7463)
  t161 = (v7455 << 0x1a)
  t162 = (v7343 | v7471)
  t163 = (v7492 >> 0x34)
  t164 = zext<?>(v7503)
  t165 = concat(0x0, (((~(v7520) & ~(v7524)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7528)
  t167 = concat(0x0, ((v7549 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7553)
  t169 = zext<?>(v7561)
  t170 = concat(0x0, (((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v7625)
  t172 = zext<?>(v7634)
  t173 = concat(0x0, ((v7655 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7659)
  t175 = zext<?>(v7667)
  t176 = zext<?>(v7675)
  t177 = zext<?>(v7684)
  t178 = zext<?>(v7693)
  t179 = zext<?>(v7702)
  t180 = (v7711 & v7478)
  t181 = (v7703 << 0x34)
  t182 = (v7713 - v7727)
  t183 = (v7729 - v7737)
  t184 = (v7739 + v7720)
  t185 = (v7755 - v7737)
  t186 = (v7737 + v7727)
  t187 = (v7765 + v7769)
  t188 = (v7757 - v7769)
  t189 = (v7791 + v7773)
  t190 = (v7814 * v7816)
  t191 = (v7818 - v7844)
  t192 = (v7852 * v7860)
  t193 = (v7844 + v7862)
  t194 = (v7862 + v7834)
  t195 = -(v7874)
  t196 = (v7890 + v7866)
  t197 = (v7902 - v7894)
  t198 = (v7912 + v7894)
  t199 = (v7935 * v7937)
  t200 = (v7939 - v7969)
  t201 = (v7977 * v7860)
  t202 = (v7961 - v7985)
  t203 = (v7989 - v7955)
  t204 = (v7955 + v7985)
  t205 = (v7945 - v8005)
  t206 = (v7985 + v7969)
  t207 = (v8013 - v8029)
  t208 = (v8021 + v8029)
  t209 = (v8041 + v8049)
  t210 = (v8106 * v7860)
  t211 = (v8096 - v8114)
  t212 = (v8126 + v8118)
  t213 = (v8142 | v7860)
  t214 = (v8156 - v7727)
  t215 = (v8149 | v7789)
  t216 = (v8182 * v8158)
  t217 = (v8189 + v7727)
  t218 = (v8212 - v8214)
  t219 = (v8248 * v6782)
  t220 = (v8260 + v8214)
  t221 = -(v8260)
  t222 = (v8290 - v8262)
  t223 = (v8266 + v8276)
  t224 = (v8298 - v8276)
  t225 = (v8314 + v8322)
  t226 = (v8332 + v8306)
  t227 = (v8357 + v5685)
  t228 = (v8118 - v8138)
  t229 = (v8392 + v8384)
  t230 = (v8414 + v8406)
  t231 = (v8406 - v8424)
  t232 = (v8434 + v8428)
  t233 = (v8462 + v8114)
  t234 = (v8470 + v8138)
  t235 = (v8486 + v8424)
  t236 = (v8510 + v8502)
  t237 = (v8512 + v6685)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = (v3739 - v3602)
  t323 = (extract<31:0>(v3748) + zext<?>(v3757))
  t324 = extract<63:56>(v3802)
  t325 = extract<55:48>(v3802)
  t326 = extract<47:40>(v3802)
  t327 = extract<39:32>(v3802)
  t328 = extract<31:24>(v3802)
  t329 = extract<23:16>(v3802)
  t330 = extract<15:8>(v3802)
  t331 = extract<63:56>(v3887)
  t332 = extract<55:48>(v3887)
  t333 = extract<47:40>(v3887)
  t334 = extract<39:32>(v3887)
  t335 = extract<31:24>(v3887)
  t336 = extract<23:16>(v3887)
  t337 = extract<15:8>(v3887)
  t338 = extract<63:56>(v3534)
  t339 = extract<55:48>(v3534)
  t340 = extract<47:40>(v3534)
  t341 = extract<39:32>(v3534)
  t342 = extract<31:24>(v3534)
  t343 = extract<23:16>(v3534)
  t344 = extract<15:8>(v3534)
  t345 = extract<31:0>(v3596)
  t346 = extract<63:56>(v3596)
  t347 = extract<55:48>(v3596)
  t348 = extract<47:40>(v3596)
  t349 = extract<39:32>(v3596)
  t350 = extract<31:24>(v3596)
  t351 = extract<23:16>(v3596)
  t352 = extract<15:8>(v3596)
  t353 = extract<63:56>(v4138)
  t354 = extract<55:48>(v4138)
  t355 = extract<47:40>(v4138)
  t356 = extract<39:32>(v4138)
  t357 = extract<31:24>(v4138)
  t358 = extract<23:16>(v4138)
  t359 = extract<15:8>(v4138)
  t360 = (v4155 & 0x3fffffff)
  t361 = (v4099 & 0x3fffffff)
  t362 = extract<31:0>(v4184)
  t363 = (v4191 & 0x3fffffff)
  t364 = extract<31:24>(v4194)
  t365 = extract<23:16>(v4194)
  t366 = extract<15:8>(v4194)
  t367 = extract<63:56>(v4350)
  t368 = extract<55:48>(v4350)
  t369 = extract<47:40>(v4350)
  t370 = extract<39:32>(v4350)
  t371 = extract<31:24>(v4350)
  t372 = extract<23:16>(v4350)
  t373 = extract<15:8>(v4350)
  t374 = extract<63:56>(v4363)
  t375 = extract<55:48>(v4363)
  t376 = extract<47:40>(v4363)
  t377 = extract<39:32>(v4363)
  t378 = extract<31:24>(v4363)
  t379 = extract<23:16>(v4363)
  t380 = extract<15:8>(v4363)
  t381 = extract<63:56>(v4376)
  t382 = extract<55:48>(v4376)
  t383 = extract<47:40>(v4376)
  t384 = extract<39:32>(v4376)
  t385 = extract<31:24>(v4376)
  t386 = extract<23:16>(v4376)
  t387 = extract<15:8>(v4376)
  t388 = extract<63:56>(v4389)
  t389 = extract<55:48>(v4389)
  t390 = extract<47:40>(v4389)
  t391 = extract<39:32>(v4389)
  t392 = extract<31:24>(v4389)
  t393 = extract<23:16>(v4389)
  t394 = extract<15:8>(v4389)
  t395 = extract<63:56>(v4402)
  t396 = extract<55:48>(v4402)
  t397 = extract<47:40>(v4402)
  t398 = extract<39:32>(v4402)
  t399 = extract<31:24>(v4402)
  t400 = extract<23:16>(v4402)
  t401 = extract<15:8>(v4402)
  t402 = extract<63:56>(v4415)
  t403 = extract<55:48>(v4415)
  t404 = extract<47:40>(v4415)
  t405 = extract<39:32>(v4415)
  t406 = extract<31:24>(v4415)
  t407 = extract<23:16>(v4415)
  t408 = extract<15:8>(v4415)
  t409 = extract<63:56>(v4428)
  t410 = extract<55:48>(v4428)
  t411 = extract<47:40>(v4428)
  t412 = extract<39:32>(v4428)
  t413 = extract<31:24>(v4428)
  t414 = extract<23:16>(v4428)
  t415 = extract<15:8>(v4428)
  t416 = (v4226 & 0x3fffffff)
  t417 = extract<7:0>(v4675)
  t418 = zext<?>(v4810)
  t419 = extract<63:56>(v4821)
  t420 = extract<55:48>(v4821)
  t421 = extract<47:40>(v4821)
  t422 = extract<39:32>(v4821)
  t423 = extract<31:24>(v4821)
  t424 = extract<23:16>(v4821)
  t425 = extract<15:8>(v4821)
  t426 = extract<63:56>(v4901)
  t427 = extract<55:48>(v4901)
  t428 = extract<47:40>(v4901)
  t429 = extract<39:32>(v4901)
  t430 = extract<31:24>(v4901)
  t431 = extract<23:16>(v4901)
  t432 = extract<15:8>(v4901)
  t433 = (v5583 - v5590)
  t434 = (0x1 & ((v5517 == 1) ? 0x1 : 0x0))
  t435 = zext<?>(v5611)
  t436 = (extract<31:0>(v5609) & v5612)
  t437 = extract<63:56>(v5656)
  t438 = extract<55:48>(v5656)
  t439 = extract<47:40>(v5656)
  t440 = extract<39:32>(v5656)
  t441 = extract<31:24>(v5655)
  t442 = extract<23:16>(v5655)
  t443 = extract<15:8>(v5655)
  t444 = extract<63:56>(v5685)
  t445 = extract<55:48>(v5685)
  t446 = extract<47:40>(v5685)
  t447 = extract<39:32>(v5685)
  t448 = extract<31:24>(v5685)
  t449 = extract<23:16>(v5685)
  t450 = extract<15:8>(v5685)
  t451 = extract<63:56>(v6685)
  t452 = extract<55:48>(v6685)
  t453 = extract<47:40>(v6685)
  t454 = extract<39:32>(v6685)
  t455 = extract<31:24>(v6685)
  t456 = extract<23:16>(v6685)
  t457 = extract<15:8>(v6685)
  t458 = extract<63:56>(v6782)
  t459 = extract<55:48>(v6782)
  t460 = extract<47:40>(v6782)
  t461 = extract<39:32>(v6782)
  t462 = extract<31:24>(v6782)
  t463 = extract<23:16>(v6782)
  t464 = extract<15:8>(v6782)
  t465 = (0xa484b | extract<31:0>(v7119))
  t466 = (v7110 - v7103)
  t467 = ((0xa484b + extract<31:0>(v7119)) + zext<?>(v7147))
  t468 = (v7110 - v7162)
  t469 = (v7153 - (v7137 + zext<?>(v7171)))
  t470 = extract<63:56>(v7190)
  t471 = extract<55:48>(v7190)
  t472 = extract<47:40>(v7190)
  t473 = extract<39:32>(v7190)
  t474 = extract<31:24>(v7190)
  t475 = extract<23:16>(v7190)
  t476 = extract<15:8>(v7190)
  t477 = extract<63:56>(v7210)
  t478 = extract<55:48>(v7210)
  t479 = extract<47:40>(v7210)
  t480 = extract<39:32>(v7210)
  t481 = extract<31:24>(v7210)
  t482 = extract<23:16>(v7210)
  t483 = extract<15:8>(v7210)
  t484 = (0xa622cec8 | extract<31:0>(v7078))
  t485 = (0xa622cec8 + extract<31:0>(v7078))
  t486 = (v7240 - v7232)
  t487 = extract<63:56>(v7264)
  t488 = extract<55:48>(v7264)
  t489 = extract<47:40>(v7264)
  t490 = extract<39:32>(v7264)
  t491 = extract<31:24>(v7264)
  t492 = extract<23:16>(v7264)
  t493 = extract<15:8>(v7264)
  t494 = extract<63:56>(v7308)
  t495 = extract<55:48>(v7308)
  t496 = extract<47:40>(v7308)
  t497 = extract<39:32>(v7308)
  t498 = extract<31:24>(v7308)
  t499 = extract<23:16>(v7308)
  t500 = extract<15:8>(v7308)
  t501 = (v7240 & 0x3ffffff)
  t502 = (v7253 & 0x3ffffff)
  t503 = extract<31:0>((v7365 + v7354))
  t504 = (0x484bfa69 | extract<31:0>(v7354))
  t505 = (0x222cec8 - v7334)
  t506 = (v7342 - v7334)
  t507 = (v7381 + extract<31:0>(v7407))
  t508 = (v7426 & 0x3ffffff)
  t509 = (v7426 - v7384)
  t510 = (v7445 - extract<31:0>(v7424))
  t511 = (0x3ffffff & v7454)
  t512 = (0x292 | extract<31:0>(v7494))
  t513 = (0x4bfa69 - v7437)
  t514 = (extract<31:0>(v7354) + extract<31:0>(v7407))
  t515 = (v7528 & 0x3ffffff)
  t516 = (extract<31:0>(v7551) & extract<31:0>(v7407))
  t517 = (v7553 | extract<31:0>(v7526))
  t518 = (v7463 - v7437)
  t519 = extract<63:56>(v7586)
  t520 = extract<55:48>(v7586)
  t521 = extract<47:40>(v7586)
  t522 = extract<39:32>(v7586)
  t523 = extract<31:24>(v7586)
  t524 = extract<23:16>(v7586)
  t525 = extract<15:8>(v7586)
  t526 = extract<63:56>(v6962)
  t527 = extract<55:48>(v6962)
  t528 = extract<47:40>(v6962)
  t529 = extract<39:32>(v6962)
  t530 = extract<31:24>(v6962)
  t531 = extract<23:16>(v6962)
  t532 = extract<15:8>(v6962)
  t533 = extract<63:56>(v7068)
  t534 = extract<55:48>(v7068)
  t535 = extract<47:40>(v7068)
  t536 = extract<39:32>(v7068)
  t537 = extract<31:24>(v7068)
  t538 = extract<23:16>(v7068)
  t539 = extract<15:8>(v7068)
  t540 = (v7384 + extract<31:0>(v7424))
  t541 = -(v7625)
  t542 = (v7634 & 0x3ffffff)
  t543 = (extract<31:0>(v7657) & extract<31:0>(v7424))
  t544 = (v7659 | extract<31:0>(v7610))
  t545 = (v7667 + v7503)
  t546 = (0x292 + extract<31:0>(v7494))
  t547 = (v7684 + v7561)
  t548 = (v7693 - v7675)
  t549 = extract<63:56>(v7795)
  t550 = extract<55:48>(v7795)
  t551 = extract<47:40>(v7795)
  t552 = extract<39:32>(v7795)
  t553 = extract<31:24>(v7795)
  t554 = extract<23:16>(v7795)
  t555 = extract<15:8>(v7795)
  t556 = extract<63:56>(v7916)
  t557 = extract<55:48>(v7916)
  t558 = extract<47:40>(v7916)
  t559 = extract<39:32>(v7916)
  t560 = extract<31:24>(v7916)
  t561 = extract<23:16>(v7916)
  t562 = extract<15:8>(v7916)
  t563 = extract<63:56>(v8053)
  t564 = extract<55:48>(v8053)
  t565 = extract<47:40>(v8053)
  t566 = extract<39:32>(v8053)
  t567 = extract<31:24>(v8053)
  t568 = extract<23:16>(v8053)
  t569 = extract<15:8>(v8053)
  t570 = extract<63:56>(v8193)
  t571 = extract<55:48>(v8193)
  t572 = extract<47:40>(v8193)
  t573 = extract<39:32>(v8193)
  t574 = extract<31:24>(v8193)
  t575 = extract<23:16>(v8193)
  t576 = extract<15:8>(v8193)
  t577 = extract<63:56>(v8336)
  t578 = extract<55:48>(v8336)
  t579 = extract<47:40>(v8336)
  t580 = extract<39:32>(v8336)
  t581 = extract<31:24>(v8336)
  t582 = extract<23:16>(v8336)
  t583 = extract<15:8>(v8336)
  t584 = extract<63:56>(v8365)
  t585 = extract<55:48>(v8365)
  t586 = extract<47:40>(v8365)
  t587 = extract<39:32>(v8365)
  t588 = extract<31:24>(v8365)
  t589 = extract<23:16>(v8365)
  t590 = extract<15:8>(v8365)
  t591 = extract<7:0>(v8588)
  t592 = (0x2 * extract<7:0>(v8588))
  t593 = (0x3 * extract<7:0>(v8588))
  t594 = (0x4 * extract<7:0>(v8588))
  t595 = (0x5 * extract<7:0>(v8588))
  t596 = (0x6 * extract<7:0>(v8588))
  t597 = (0x7 * extract<7:0>(v8588))
  t598 = (0x8 * extract<7:0>(v8588))
  t599 = (0x9 * extract<7:0>(v8588))
  t600 = (0xa * extract<7:0>(v8588))
  t601 = (0xb * extract<7:0>(v8588))
  t602 = (0xc * extract<7:0>(v8588))
  t603 = (0xd * extract<7:0>(v8588))
  t604 = (0xe * extract<7:0>(v8588))
  t605 = (0xf * extract<7:0>(v8588))
  t606 = (0x10 * extract<7:0>(v8588))
  t607 = (0x11 * extract<7:0>(v8588))
  t608 = (0x12 * extract<7:0>(v8588))
  t609 = (0x13 * extract<7:0>(v8588))
  t610 = (0x14 * extract<7:0>(v8588))
  t611 = (0x15 * extract<7:0>(v8588))
  t612 = (0x16 * extract<7:0>(v8588))
  t613 = (0x17 * extract<7:0>(v8588))
  t614 = (0x18 * extract<7:0>(v8588))
  t615 = (0x19 * extract<7:0>(v8588))
  t616 = (0x1a * extract<7:0>(v8588))
  t617 = (0x1b * extract<7:0>(v8588))
  t618 = (0x1c * extract<7:0>(v8588))
  t619 = (0x1d * extract<7:0>(v8588))
  t620 = (0x1e * extract<7:0>(v8588))
  t621 = (0x1f * extract<7:0>(v8588))
  t622 = (0x20 * extract<7:0>(v8588))
  t623 = (0x21 * extract<7:0>(v8588))
  t624 = (0x22 * extract<7:0>(v8588))
  t625 = (0x23 * extract<7:0>(v8588))
  t626 = (0x24 * extract<7:0>(v8588))
  t627 = (0x25 * extract<7:0>(v8588))
  t628 = (0x26 * extract<7:0>(v8588))
  t629 = (0x27 * extract<7:0>(v8588))
  t630 = (0x28 * extract<7:0>(v8588))
  t631 = (0x29 * extract<7:0>(v8588))
  t632 = (0x2a * extract<7:0>(v8588))
  t633 = (0x2b * extract<7:0>(v8588))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401628ea: mov rax, qword ptr [r12]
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
    rbx = t2;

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

    // 0x141c96c2f: imul r8, r14
    r8 = v3121;

    // 0x141c96c39: mov r8, r10
    r8 = v2989;

    // 0x141c96c3c: imul rdx, r10
    rdx = v3168;

    // 0x141c96c64: mov rcx, rdx
    rcx = v3228;

    // 0x141c96c67: imul rcx, r15
    rcx = v3236;

    // 0x141c96c8e: mov rsi, r10
    rsi = v3211;

    // 0x141c96c9b: imul rdi, r14
    rdi = v3269;

    // 0x141c96ca5: imul rdx, r8
    rdx = v3318;

    // 0x141c96ce1: imul rdi, r15
    rdi = v3396;

    // 0x141c96ce5: mov r13, r15
    r13 = v2864;

    // 0x141c96d0c: imul rdx, r14
    rdx = v3448;

    // 0x141c96d36: imul rsi, r8
    rsi = v3487;

    // 0x141c96d44: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141c96d4c: mov rax, rdi
    rax = v3534;

    // 0x141c96d4f: shr rax, 0x25
    rax = t3;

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
    r8 = t4;

    // 0x141c96da3: mov rax, rdi
    rax = v3534;

    // 0x141c96da6: and rax, rdx
    rax = t5;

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
    r9 = t6;

    // 0x141c96def: and rdx, r10
    rdx = t7;

    // 0x141c96df2: mov r9, r15
    r9 = v3596;

    // 0x141c96df5: shr r9, 0x27
    r9 = t8;

    // 0x141c96dfc: adc r11d, r9d
    r11 = t9;

    // 0x141c96dff: and rax, r10
    rax = t10;

    // 0x141c96e05: sbb r11d, esi
    r11 = t9;

    // 0x141c96e08: shl r11, 0x27
    r11 = t11;

    // 0x141c96e0c: or r11, rax
    r11 = t12;

    // 0x141c96e26: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2874;

    // 0x141c96e48: add rcx, r11
    rcx = t13;

    // 0x141c96e4b: imul rcx, r13
    rcx = v3879;

    // 0x141c96e53: sub rax, rcx
    rax = t14;

    // 0x141c96e60: add rcx, rax
    rcx = t15;

    // 0x141c96e63: mov r10, rcx
    r10 = v3912;

    // 0x141c96e6b: mov r11, rdi
    r11 = v3534;

    // 0x141c96e72: mov rbx, rdi
    rbx = v3534;

    // 0x141c96e75: and rbx, rax
    rbx = t16;

    // 0x141c96e78: mov rcx, r14
    rcx = v3553;

    // 0x141c96e82: mov rdi, r14
    rdi = v3553;

    // 0x141c96e88: shr r11, 0x16
    r11 = t17;

    // 0x141c96e8c: and r11, rax
    r11 = t18;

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
    r14 = t19;

    // 0x141c96ef1: mov eax, r14d
    rax = t19;

    // 0x141c96ef4: sub r14d, esi
    r14 = t19;

    // 0x141c96ef7: imul r10, qword ptr [rbp - 0x18]
    r10 = v3920;

    // 0x141c96f06: mov edx, r15d
    rdx = t20;

    // 0x141c96f09: and edx, r10d
    rdx = t21;

    // 0x141c96f0c: and eax, r10d
    rax = t22;

    // 0x141c96f0f: and r14d, r10d
    r14 = t23;

    // 0x141c96f12: mov rsi, r15
    rsi = v3596;

    // 0x141c96f15: shr rsi, 0x1e
    rsi = t24;

    // 0x141c96f19: mov r12d, esi
    r12 = t25;

    // 0x141c96f1c: and r12d, r10d
    r12 = t26;

    // 0x141c96f2c: add esi, r15d
    rsi = t27;

    // 0x141c96f3b: mov rax, qword ptr [rbp - 8]
    rax = v3534;

    // 0x141c96f3f: shr rax, 0x2c
    rax = t28;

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
    rax = t29;

    // 0x141c97041: mov eax, esi
    rax = t27;

    // 0x141c97043: sub eax, r13d
    rax = t27;

    // 0x141c97046: add eax, ebx
    rax = t27;

    // 0x141c97048: mov r9d, eax
    r9 = t27;

    // 0x141c9704b: shl rax, 0x1e
    rax = t30;

    // 0x141c9704f: or r14, rax
    r14 = t31;

    // 0x141c97052: mov rax, rcx
    rax = v4562;

    // 0x141c97055: shr rax, 0x3b
    rax = t32;

    // 0x141c97059: mov r10, rax
    r10 = v4624;

    // 0x141c97069: and r9d, edi
    r9 = t33;

    // 0x141c9706c: add esi, ebx
    rsi = t27;

    // 0x141c9706e: and esi, edi
    rsi = t34;

    // 0x141c97070: shr rcx, 0x3c
    rcx = t35;

    // 0x141c970a0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3190;

    // 0x141c970a4: mov r12, qword ptr [rsi + rdi]
    r12 = v4510;

    // 0x141c970bb: add al, cl
    rax = t36;

    // 0x141c970bd: add al, r15b
    rax = t36;

    // 0x141c970c0: sub al, dl
    rax = t36;

    // 0x141c970cc: and rcx, r14
    rcx = t37;

    // 0x141c970cf: movzx eax, al
    rax = t38;

    // 0x141c970d2: shl rax, 0x3c
    rax = t39;

    // 0x141c970d6: or rcx, rax
    rcx = t40;

    // 0x141c970e0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3860;

    // 0x141c970e4: mov rax, qword ptr [rbp - 0x60]
    rax = v3887;

    // 0x141c970e8: sub rdx, rax
    rdx = t41;

    // 0x141c970eb: add rax, qword ptr [rbp - 0x90]
    rax = t42;

    // 0x141c970f2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4138;

    // 0x141c970f6: sub rdx, rsi
    rdx = t43;

    // 0x141c970f9: add rax, rsi
    rax = t44;

    // 0x141c970fc: mov rsi, rax
    rsi = v4869;

    // 0x141c97109: add rax, rsi
    rax = t45;

    // 0x141c9710c: add rdx, rcx
    rdx = t46;

    // 0x141c9710f: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4889;

    // 0x141c97114: add rax, rdx
    rax = t47;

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

    // 0x141c971e1: shr r9, cl
    r9 = v5132;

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
    rdx = t48;

    // 0x141c97268: imul rdx, rdi
    rdx = t49;

    // 0x141c9726c: mov rcx, rdx
    rcx = v5294;

    // 0x141c9726f: shr rcx, 0x3c
    rcx = t50;

    // 0x141c97273: mov rsi, rdx
    rsi = v5294;

    // 0x141c97276: shr rsi, 0x20
    rsi = t51;

    // 0x141c9727a: shr rsi, cl
    rsi = t52;

    // 0x141c9727d: xor rsi, rdx
    rsi = t53;

    // 0x141c9728a: mov r9, r10
    r9 = v5283;

    // 0x141c9728d: xor r9, r8
    r9 = t54;

    // 0x141c97290: imul r9, r8
    r9 = t55;

    // 0x141c97294: mov rcx, r9
    rcx = v5341;

    // 0x141c97297: shr rcx, 0x3c
    rcx = t56;

    // 0x141c9729b: mov rdx, r9
    rdx = v5341;

    // 0x141c9729e: shr rdx, 0x20
    rdx = t57;

    // 0x141c972a2: shr rdx, cl
    rdx = t58;

    // 0x141c972a5: imul rsi, rdi
    rsi = t59;

    // 0x141c972a9: xor rdx, r9
    rdx = t60;

    // 0x141c972ac: imul rdx, r8
    rdx = t61;

    // 0x141c972b0: xor rsi, rdx
    rsi = t62;

    // 0x141c972bd: mov r8, r10
    r8 = v5283;

    // 0x141c972c0: mov r11, r10
    r11 = v5283;

    // 0x141c972c3: xor r8, rdi
    r8 = t63;

    // 0x141c972c6: imul r8, rdi
    r8 = t64;

    // 0x141c972ca: mov rcx, r8
    rcx = v5405;

    // 0x141c972cd: shr rcx, 0x3c
    rcx = t65;

    // 0x141c972d1: mov r9, r8
    r9 = v5405;

    // 0x141c972d4: shr r9, 0x20
    r9 = t66;

    // 0x141c972d8: shr r9, cl
    r9 = t67;

    // 0x141c972e5: xor rcx, rsi
    rcx = t68;

    // 0x141c972e8: xor r9, r8
    r9 = t69;

    // 0x141c972eb: imul r9, rdi
    r9 = t70;

    // 0x141c972ef: xor r9, rdx
    r9 = t71;

    // 0x141c972fc: xor rdi, r9
    rdi = t72;

    // 0x141c97303: mov r13, qword ptr [rbp - 0x68]
    r13 = v2796;

    // 0x141c9730a: mov r10, qword ptr [rbp - 0x40]
    r10 = v2864;

    // 0x141c9731f: sub rsi, rax
    rsi = v5498;

    // 0x141c97322: imul rsi, r8
    rsi = v5500;

    // 0x141c97326: or rdi, rcx
    rdi = t73;

    // 0x141c97329: sete bl
    rbx = t74;

    // 0x141c97336: mov r8, r11
    r8 = v5396;

    // 0x141c97339: mov r14, r11
    r14 = v5396;

    // 0x141c9733c: xor r8, rdi
    r8 = t75;

    // 0x141c9733f: imul r8, rdi
    r8 = t76;

    // 0x141c97343: mov rcx, r8
    rcx = v5534;

    // 0x141c97346: shr rcx, 0x3c
    rcx = t77;

    // 0x141c9734a: mov r9, r8
    r9 = v5534;

    // 0x141c9734d: shr r9, 0x20
    r9 = t78;

    // 0x141c97351: shr r9, cl
    r9 = t79;

    // 0x141c97354: xor r9, r8
    r9 = t80;

    // 0x141c97357: imul r9, rdi
    r9 = t81;

    // 0x141c9735b: mov r8, r10
    r8 = v5478;

    // 0x141c9735e: and r8b, bl
    r8 = t82;

    // 0x141c97361: xor r9, rdx
    r9 = t83;

    // 0x141c97373: sete dil
    rdi = t84;

    // 0x141c97377: mov r11, rdi
    r11 = v5607;

    // 0x141c9737a: movzx edi, r8b
    rdi = t85;

    // 0x141c97388: mov r9, r14
    r9 = v5525;

    // 0x141c9738b: xor r9, r8
    r9 = t86;

    // 0x141c9738e: imul r9, r8
    r9 = t87;

    // 0x141c97392: mov rcx, r9
    rcx = v5626;

    // 0x141c97395: shr rcx, 0x3c
    rcx = t88;

    // 0x141c97399: mov r10, r9
    r10 = v5626;

    // 0x141c9739c: shr r10, 0x20
    r10 = t89;

    // 0x141c973a0: shr r10, cl
    r10 = t90;

    // 0x141c973a3: and r11d, edi
    r11 = t91;

    // 0x141c973aa: xor r10, r9
    r10 = t92;

    // 0x141c973ad: imul r10, r8
    r10 = t93;

    // 0x141c973b1: xor r10, rdx
    r10 = t94;

    // 0x141c973bb: add rsi, rax
    rsi = v5508;

    // 0x141c973be: mov rcx, r10
    rcx = v5685;

    // 0x141c973c1: sub rcx, rsi
    rcx = t95;

    // 0x141c973ce: add r15, rcx
    r15 = t96;

    // 0x141c973d1: imul r15, r11
    r15 = t97;

    // 0x141c973d5: add r15, rsi
    r15 = t98;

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
    rsi = t99;

    // 0x141c9749b: imul rsi, r9
    rsi = v5941;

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
    r9 = t100;

    // 0x141c97527: sub r9, rsi
    r9 = t101;

    // 0x141c97534: add rdx, r9
    rdx = t102;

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

    // 0x141c975f0: lea r9, [rsi + rdx]
    r9 = v5962;

    // 0x141c975f4: add r9, r15
    r9 = t103;

    // 0x141c97601: sub r10, r9
    r10 = t104;

    // 0x141c9760b: imul r10, rbx
    r10 = v6377;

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
    rbx = t105;

    // 0x141c976b2: sub rbx, rsi
    rbx = t106;

    // 0x141c976b5: sub rbx, rdx
    rbx = v6582;

    // 0x141c976b8: sub rbx, r10
    rbx = t107;

    // 0x141c976c5: add rax, rbx
    rax = t108;

    // 0x141c976c8: add r9, qword ptr [rbp - 0xd0]
    r9 = t109;

    // 0x141c976cf: add r9, r10
    r9 = t110;

    // 0x141c976dc: add rcx, r9
    rcx = t111;

    // 0x141c976df: mov rdi, rcx
    rdi = v6634;

    // 0x141c976eb: mov rdx, r12
    rdx = v4744;

    // 0x141c976f9: add rdi, rax
    rdi = v6642;

    // 0x141c97700: mov rax, qword ptr [rbp - 0x70]
    rax = v4350;

    // 0x141c97704: sub rax, rdx
    rax = t112;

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
    rsi = t113;

    // 0x141c9775e: imul r15, rsi
    r15 = t114;

    // 0x141c9776c: mov rax, r12
    rax = v4744;

    // 0x141c97775: sub rax, r15
    rax = t115;

    // 0x141c97778: mov rcx, r8
    rcx = v6761;

    // 0x141c9777e: sub rcx, r15
    rcx = t116;

    // 0x141c97781: add r15, rdx
    r15 = t117;

    // 0x141c97784: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6101;

    // 0x141c97788: or rdx, qword ptr [rbp - 8]
    rdx = v5949;

    // 0x141c9778c: imul rax, rdx
    rax = v6854;

    // 0x141c97790: mov r8, rdx
    r8 = v6890;

    // 0x141c97797: sub rcx, rax
    rcx = t118;

    // 0x141c9779a: add r15, rax
    r15 = t119;

    // 0x141c9779d: or r14, qword ptr [rbp - 0x18]
    r14 = v6385;

    // 0x141c977ab: add rcx, rax
    rcx = t120;

    // 0x141c977ae: imul rcx, r14
    rcx = v6939;

    // 0x141c977b6: add r15, rcx
    r15 = t121;

    // 0x141c977b9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4363;

    // 0x141c977c0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4376;

    // 0x141c977c4: sub rcx, rdx
    rcx = t122;

    // 0x141c977cb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4402;

    // 0x141c977d2: sub r9, rdx
    r9 = t123;

    // 0x141c977d5: sub r9, rcx
    r9 = v6988;

    // 0x141c977d8: mov rax, r9
    rax = v6996;

    // 0x141c977db: imul rax, rsi
    rax = t124;

    // 0x141c977df: add rcx, rax
    rcx = v7006;

    // 0x141c977e2: sub r9, rax
    r9 = t125;

    // 0x141c977e5: mov rax, rdx
    rax = v6972;

    // 0x141c977e8: add rax, rcx
    rax = t126;

    // 0x141c977eb: neg rcx
    rcx = t127;

    // 0x141c977ee: imul rcx, r8
    rcx = v7036;

    // 0x141c977f2: add rax, rcx
    rax = t128;

    // 0x141c977f5: sub r9, rcx
    r9 = t129;

    // 0x141c977f8: imul r9, r14
    r9 = v7056;

    // 0x141c977fc: add r9, rax
    r9 = t130;

    // 0x141c977ff: mov rcx, r12
    rcx = v4744;

    // 0x141c97802: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4415;

    // 0x141c97809: or rcx, rdi
    rcx = t131;

    // 0x141c9780c: lea rax, [r12 + rdi]
    rax = t132;

    // 0x141c97810: mov rdx, rax
    rdx = v7087;

    // 0x141c97813: sub rax, rcx
    rax = t133;

    // 0x141c97820: mov rsi, rdi
    rsi = v7078;

    // 0x141c97823: and rsi, rcx
    rsi = t134;

    // 0x141c97826: and rdx, rcx
    rdx = t135;

    // 0x141c97829: mov r8, rdi
    r8 = v7078;

    // 0x141c9782c: shr r8, 0x2a
    r8 = t136;

    // 0x141c97830: mov r14, r12
    r14 = v4744;

    // 0x141c9783a: or ebx, r8d
    rbx = t137;

    // 0x141c97840: adc r14d, r8d
    r14 = t138;

    // 0x141c97843: and rax, rcx
    rax = t139;

    // 0x141c97849: sbb r14d, ebx
    r14 = t140;

    // 0x141c97856: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3515;

    // 0x141c9785d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4901;

    // 0x141c97865: shl r14, 0x2a
    r14 = t141;

    // 0x141c97869: or r14, rax
    r14 = t142;

    // 0x141c97873: mov rcx, r12
    rcx = v4744;

    // 0x141c97878: or eax, edi
    rax = t143;

    // 0x141c9787a: add r12d, edi
    r12 = t144;

    // 0x141c9787d: mov r8, rcx
    r8 = v7228;

    // 0x141c97880: mov esi, r12d
    rsi = t144;

    // 0x141c97883: sub r12d, eax
    r12 = t145;

    // 0x141c97886: mov rax, qword ptr [rbp - 0x20]
    rax = v4389;

    // 0x141c9788a: sub rax, r14
    rax = t146;

    // 0x141c97891: or r11, r13
    r11 = v6780;

    // 0x141c9789b: or r11, r10
    r11 = t147;

    // 0x141c9789e: imul r11, rax
    r11 = t148;

    // 0x141c978b0: and esi, edx
    rsi = t149;

    // 0x141c978b2: and r12d, edx
    r12 = t150;

    // 0x141c978b5: mov rax, rdi
    rax = v7078;

    // 0x141c978b8: mov rcx, rdi
    rcx = v7078;

    // 0x141c978bb: shr rax, 0x1a
    rax = t151;

    // 0x141c978bf: mov r11, r8
    r11 = v7249;

    // 0x141c978c2: mov r14, r8
    r14 = v7249;

    // 0x141c978cf: lea r8d, [r11 + rax]
    r8 = t152;

    // 0x141c978d3: or r11d, eax
    r11 = t153;

    // 0x141c978da: seta dil
    rdi = t154;

    // 0x141c978e3: seta bl
    rbx = t155;

    // 0x141c978e6: add r8d, edi
    r8 = t156;

    // 0x141c978e9: mov esi, r8d
    rsi = t156;

    // 0x141c978ec: and esi, edx
    rsi = t157;

    // 0x141c978ee: sub r8d, r11d
    r8 = t158;

    // 0x141c978f1: sub r8d, ebx
    r8 = t159;

    // 0x141c978f4: and edx, r8d
    rdx = t160;

    // 0x141c978f7: shl r8, 0x1a
    r8 = t161;

    // 0x141c978fb: or r12, r8
    r12 = t162;

    // 0x141c97902: mov r8, rcx
    r8 = v7352;

    // 0x141c97905: shr r8, 0x34
    r8 = t163;

    // 0x141c9790c: or r13d, r8d
    r13 = t164;

    // 0x141c97914: seta cl
    rcx = t165;

    // 0x141c97917: add eax, edi
    rax = t166;

    // 0x141c97921: sete r10b
    r10 = t167;

    // 0x141c97925: and r10d, edi
    r10 = t168;

    // 0x141c97928: or r10d, ecx
    r10 = t169;

    // 0x141c9792f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x141c97936: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6685;

    // 0x141c97941: seta al
    rax = t170;

    // 0x141c97948: mov r15, rcx
    r15 = v7584;

    // 0x141c9794b: add r11d, ebx
    r11 = t171;

    // 0x141c9794e: neg r11d
    r11 = t172;

    // 0x141c9795a: sete cl
    rcx = t173;

    // 0x141c9795d: and ecx, ebx
    rcx = t174;

    // 0x141c9795f: or ecx, eax
    rcx = t175;

    // 0x141c97961: add ecx, r13d
    rcx = t176;

    // 0x141c97964: add r14d, r8d
    r14 = t177;

    // 0x141c97967: add r14d, r10d
    r14 = t178;

    // 0x141c9796a: sub r14d, ecx
    r14 = t179;

    // 0x141c97977: and rax, r12
    rax = t180;

    // 0x141c9797a: shl r14, 0x34
    r14 = t181;

    // 0x141c9797e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7210;

    // 0x141c97985: sub rax, rbx
    rax = t182;

    // 0x141c97988: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7308;

    // 0x141c9798c: sub rax, rsi
    rax = t183;

    // 0x141c9798f: add rax, r14
    rax = t184;

    // 0x141c97992: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7264;

    // 0x141c97996: sub rdx, rsi
    rdx = t185;

    // 0x141c97999: lea rcx, [rsi + rbx]
    rcx = t186;

    // 0x141c9799d: mov r12, qword ptr [rbp - 0x50]
    r12 = v6890;

    // 0x141c979a1: imul rax, r12
    rax = v7747;

    // 0x141c979a5: add rcx, rax
    rcx = t187;

    // 0x141c979a8: sub rdx, rax
    rdx = t188;

    // 0x141c979ab: mov r13, qword ptr [rbp - 0x48]
    r13 = v6930;

    // 0x141c979af: imul rdx, r13
    rdx = v7781;

    // 0x141c979b3: add rdx, rcx
    rdx = t189;

    // 0x141c979c7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3802;

    // 0x141c979ce: imul rax, rcx
    rax = t190;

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
    rax = t191;

    // 0x141c979f8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5656;

    // 0x141c979fc: imul rax, rdi
    rax = t192;

    // 0x141c97a00: add rsi, rax
    rsi = t193;

    // 0x141c97a03: add rax, rcx
    rax = t194;

    // 0x141c97a06: sub rdx, rax
    rdx = t195;

    // 0x141c97a09: imul rdx, r12
    rdx = v7882;

    // 0x141c97a0d: add rdx, rsi
    rdx = t196;

    // 0x141c97a10: mov rax, qword ptr [rbp - 0x98]
    rax = v4821;

    // 0x141c97a17: sub rax, rdx
    rax = t197;

    // 0x141c97a1a: imul rax, r13
    rax = v7904;

    // 0x141c97a1e: add rax, rdx
    rax = t198;

    // 0x141c97a32: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4402;

    // 0x141c97a39: imul rax, rcx
    rax = t199;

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
    rax = t200;

    // 0x141c97a62: imul rax, rdi
    rax = t201;

    // 0x141c97a66: sub rsi, rax
    rsi = t202;

    // 0x141c97a69: sub rsi, r8
    rsi = t203;

    // 0x141c97a6c: add r8, rax
    r8 = t204;

    // 0x141c97a6f: sub rcx, r8
    rcx = t205;

    // 0x141c97a72: add rax, rdx
    rax = t206;

    // 0x141c97a75: imul rsi, r12
    rsi = v7997;

    // 0x141c97a79: sub rcx, rsi
    rcx = t207;

    // 0x141c97a7c: add rax, rsi
    rax = t208;

    // 0x141c97a7f: imul rcx, r13
    rcx = v8033;

    // 0x141c97a83: add rax, rcx
    rax = t209;

    // 0x141c97a97: mov r8, qword ptr [rbp - 0x30]
    r8 = v5261;

    // 0x141c97aa9: add r9, rax
    r9 = v8080;

    // 0x141c97aac: mov rsi, r10
    rsi = v7832;

    // 0x141c97aaf: imul r9, r10
    r9 = v8082;

    // 0x141c97ac3: imul r10, rdi
    r10 = t210;

    // 0x141c97ac7: sub rax, r10
    rax = t211;

    // 0x141c97ad4: add rcx, rax
    rcx = t212;

    // 0x141c97ad7: mov rdx, qword ptr [rbp - 8]
    rdx = v5949;

    // 0x141c97adb: imul rcx, rdx
    rcx = v8128;

    // 0x141c97ae2: or rdx, rdi
    rdx = t213;

    // 0x141c97ae5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4415;

    // 0x141c97aec: sub rsi, rbx
    rsi = t214;

    // 0x141c97aef: or rdx, r13
    rdx = t215;

    // 0x141c97af2: or rdx, r8
    rdx = v8166;

    // 0x141c97af5: mov r11, qword ptr [rbp - 0x40]
    r11 = v6101;

    // 0x141c97af9: or rdx, r11
    rdx = v8173;

    // 0x141c97afc: imul rdx, rsi
    rdx = t216;

    // 0x141c97b00: add rdx, rbx
    rdx = t217;

    // 0x141c97b0a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4428;

    // 0x141c97b11: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6490;

    // 0x141c97b18: sub rsi, rbx
    rsi = t218;

    // 0x141c97b1f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6732;

    // 0x141c97b26: sub rdi, rsi
    rdi = v8230;

    // 0x141c97b36: imul rdi, qword ptr [rbp - 0x68]
    rdi = t219;

    // 0x141c97b3b: lea rdx, [rsi + rdi]
    rdx = v8256;

    // 0x141c97b3f: mov r14, rdi
    r14 = v8256;

    // 0x141c97b42: mov rdi, rsi
    rdi = v8224;

    // 0x141c97b45: lea rsi, [rdx + rbx]
    rsi = t220;

    // 0x141c97b49: neg rdx
    rdx = t221;

    // 0x141c97b4c: imul rdx, r12
    rdx = v8268;

    // 0x141c97b50: mov r12, qword ptr [rbp - 0x58]
    r12 = v6754;

    // 0x141c97b57: sub r12, rdi
    r12 = v8282;

    // 0x141c97b5a: sub r12, r14
    r12 = t222;

    // 0x141c97b5d: add rsi, rdx
    rsi = t223;

    // 0x141c97b60: sub r12, rdx
    r12 = t224;

    // 0x141c97b6d: add r12, rdx
    r12 = t225;

    // 0x141c97b70: imul r12, r13
    r12 = v8324;

    // 0x141c97b74: add r12, rsi
    r12 = t226;

    // 0x141c97b8f: add rdx, qword ptr [rbp - 0x90]
    rdx = t227;

    // 0x141c97b9d: sub rax, rcx
    rax = t228;

    // 0x141c97baa: add rdx, rax
    rdx = t229;

    // 0x141c97bb1: sub rax, rdx
    rax = v8384;

    // 0x141c97bbe: add rsi, rax
    rsi = t230;

    // 0x141c97bc1: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8416;

    // 0x141c97bd4: sub rax, rsi
    rax = t231;

    // 0x141c97bd7: add rax, rdi
    rax = t232;

    // 0x141c97bdf: add r8, qword ptr [rbp - 0xd8]
    r8 = v2874;

    // 0x141c97be9: add r8, r10
    r8 = t233;

    // 0x141c97bec: add r8, rcx
    r8 = t234;

    // 0x141c97bef: add r8, rdx
    r8 = v8478;

    // 0x141c97bf2: add r8, rsi
    r8 = t235;

    // 0x141c97bf5: add r8, rax
    r8 = v8494;

    // 0x141c97c02: add rax, r8
    rax = t236;

    // 0x141c97c05: add rax, qword ptr [rbp - 0x10]
    rax = t237;

    // 0x141c97c09: mov r12, r15
    r12 = v7623;

    // 0x141c97c13: pop rbp
    rbp = v2057;

    // 0x1403c552d: mov rsp, r12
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

    // 0x1403c553d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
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
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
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

    // 0x140472933: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401628fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016290c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c96abe: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c96afa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7fb37977767accf6;

    // 0x141c96b33: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2876;

    // 0x141c96b64: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x16a979ff18d915ea;

    // 0x141c96b78: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x39aaaf0904a3a87e;

    // 0x141c96b8c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x39aaaf0904a3a87d;

    // 0x141c96b9f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2993;

    // 0x141c96bb0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x30;
    *(uint8_t*)0x7fff001fed56 = 0x61;
    *(uint8_t*)0x7fff001fed55 = 0x2f;
    *(uint8_t*)0x7fff001fed54 = 0x95;
    *(uint8_t*)0x7fff001fed53 = 0xdd;
    *(uint8_t*)0x7fff001fed52 = 0x65;
    *(uint8_t*)0x7fff001fed51 = 0x48;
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
    *(bytes<0>*)<sym> = t322;

    // 0x141c96dfc: adc r11d, r9d
    *(bytes<0>*)<sym> = t323;

    // 0x141c96e02: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96e0f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t324;
    *(uint8_t*)0x7fff001fed3e = t325;
    *(uint8_t*)0x7fff001fed3d = t326;
    *(uint8_t*)0x7fff001fed3c = t327;
    *(uint8_t*)0x7fff001fed3b = t328;
    *(uint8_t*)0x7fff001fed3a = t329;
    *(uint8_t*)0x7fff001fed39 = t330;
    *(uint64_t*)0x7fff001fed38 = v3802;

    // 0x141c96e30: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3839;

    // 0x141c96e44: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3860;

    // 0x141c96e4f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t331;
    *(uint8_t*)0x7fff001fedd6 = t332;
    *(uint8_t*)0x7fff001fedd5 = t333;
    *(uint8_t*)0x7fff001fedd4 = t334;
    *(uint8_t*)0x7fff001fedd3 = t335;
    *(uint8_t*)0x7fff001fedd2 = t336;
    *(uint8_t*)0x7fff001fedd1 = t337;
    *(uint64_t*)0x7fff001fedd0 = v3887;

    // 0x141c96e6e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t338;
    *(uint8_t*)0x7fff001fee2e = t339;
    *(uint8_t*)0x7fff001fee2d = t340;
    *(uint8_t*)0x7fff001fee2c = t341;
    *(uint8_t*)0x7fff001fee2b = t342;
    *(uint8_t*)0x7fff001fee2a = t343;
    *(uint8_t*)0x7fff001fee29 = t344;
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
    *(bytes<0>*)<sym> = t345;

    // 0x141c96eeb: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t346;
    *(uint8_t*)0x7fff001fedee = t347;
    *(uint8_t*)0x7fff001feded = t348;
    *(uint8_t*)0x7fff001fedec = t349;
    *(uint8_t*)0x7fff001fedeb = t350;
    *(uint8_t*)0x7fff001fedea = t351;
    *(uint8_t*)0x7fff001fede9 = t352;
    *(uint64_t*)0x7fff001fede8 = v3596;

    // 0x141c96efc: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t353;
    *(uint8_t*)0x7fff001fedde = t354;
    *(uint8_t*)0x7fff001feddd = t355;
    *(uint8_t*)0x7fff001feddc = t356;
    *(uint8_t*)0x7fff001feddb = t357;
    *(uint8_t*)0x7fff001fedda = t358;
    *(uint8_t*)0x7fff001fedd9 = t359;
    *(uint64_t*)0x7fff001fedd8 = v4138;

    // 0x141c96f06: mov edx, r15d
    *(bytes<0>*)<sym> = t345;

    // 0x141c96f09: and edx, r10d
    *(bytes<0>*)<sym> = t360;

    // 0x141c96f0c: and eax, r10d
    *(bytes<0>*)<sym> = t361;

    // 0x141c96f0f: and r14d, r10d
    *(bytes<0>*)<sym> = t361;

    // 0x141c96f19: mov r12d, esi
    *(bytes<0>*)<sym> = t362;

    // 0x141c96f1c: and r12d, r10d
    *(bytes<0>*)<sym> = t363;

    // 0x141c96f1f: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = t364;
    *(uint8_t*)0x7fff001fede2 = t365;
    *(uint8_t*)0x7fff001fede1 = t366;
    *(uint32_t*)0x7fff001fede0 = v4194;

    // 0x141c96f26: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c96f2c: add esi, r15d
    *(bytes<0>*)<sym> = t362;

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
    *(uint8_t*)0x7fff001fedc7 = t367;
    *(uint8_t*)0x7fff001fedc6 = t368;
    *(uint8_t*)0x7fff001fedc5 = t369;
    *(uint8_t*)0x7fff001fedc4 = t370;
    *(uint8_t*)0x7fff001fedc3 = t371;
    *(uint8_t*)0x7fff001fedc2 = t372;
    *(uint8_t*)0x7fff001fedc1 = t373;
    *(uint64_t*)0x7fff001fedc0 = v4350;

    // 0x141c96f95: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t374;
    *(uint8_t*)0x7fff001fedae = t375;
    *(uint8_t*)0x7fff001fedad = t376;
    *(uint8_t*)0x7fff001fedac = t377;
    *(uint8_t*)0x7fff001fedab = t378;
    *(uint8_t*)0x7fff001fedaa = t379;
    *(uint8_t*)0x7fff001feda9 = t380;
    *(uint64_t*)0x7fff001feda8 = v4363;

    // 0x141c96fa3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t381;
    *(uint8_t*)0x7fff001fedb6 = t382;
    *(uint8_t*)0x7fff001fedb5 = t383;
    *(uint8_t*)0x7fff001fedb4 = t384;
    *(uint8_t*)0x7fff001fedb3 = t385;
    *(uint8_t*)0x7fff001fedb2 = t386;
    *(uint8_t*)0x7fff001fedb1 = t387;
    *(uint64_t*)0x7fff001fedb0 = v4376;

    // 0x141c96fae: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t388;
    *(uint8_t*)0x7fff001fee16 = t389;
    *(uint8_t*)0x7fff001fee15 = t390;
    *(uint8_t*)0x7fff001fee14 = t391;
    *(uint8_t*)0x7fff001fee13 = t392;
    *(uint8_t*)0x7fff001fee12 = t393;
    *(uint8_t*)0x7fff001fee11 = t394;
    *(uint64_t*)0x7fff001fee10 = v4389;

    // 0x141c96fb9: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t395;
    *(uint8_t*)0x7fff001fed6e = t396;
    *(uint8_t*)0x7fff001fed6d = t397;
    *(uint8_t*)0x7fff001fed6c = t398;
    *(uint8_t*)0x7fff001fed6b = t399;
    *(uint8_t*)0x7fff001fed6a = t400;
    *(uint8_t*)0x7fff001fed69 = t401;
    *(uint64_t*)0x7fff001fed68 = v4402;

    // 0x141c96fc7: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t402;
    *(uint8_t*)0x7fff001fed86 = t403;
    *(uint8_t*)0x7fff001fed85 = t404;
    *(uint8_t*)0x7fff001fed84 = t405;
    *(uint8_t*)0x7fff001fed83 = t406;
    *(uint8_t*)0x7fff001fed82 = t407;
    *(uint8_t*)0x7fff001fed81 = t408;
    *(uint64_t*)0x7fff001fed80 = v4415;

    // 0x141c96fd5: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t409;
    *(uint8_t*)0x7fff001fed36 = t410;
    *(uint8_t*)0x7fff001fed35 = t411;
    *(uint8_t*)0x7fff001fed34 = t412;
    *(uint8_t*)0x7fff001fed33 = t413;
    *(uint8_t*)0x7fff001fed32 = t414;
    *(uint8_t*)0x7fff001fed31 = t415;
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
    *(uint8_t*)0x7fff001fed2f = 0x29;
    *(uint8_t*)0x7fff001fed2e = 0x21;
    *(uint8_t*)0x7fff001fed2d = 0x2f;
    *(uint8_t*)0x7fff001fed2c = 0xe9;
    *(uint8_t*)0x7fff001fed2b = 0xa6;
    *(uint8_t*)0x7fff001fed2a = 0x22;
    *(uint8_t*)0x7fff001fed29 = 0xce;
    *(uint64_t*)0x7fff001fed28 = v4510;

    // 0x141c97069: and r9d, edi
    *(bytes<0>*)<sym> = t416;

    // 0x141c9706e: and esi, edi
    *(bytes<0>*)<sym> = t416;

    // 0x141c97077: cmp dword ptr [rbp - 0x50], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97081: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c97090: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970a8: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c970cf: movzx eax, al
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x141c970d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v4821;

    // 0x141c97117: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t426;
    *(uint8_t*)0x7fff001fedbe = t427;
    *(uint8_t*)0x7fff001fedbd = t428;
    *(uint8_t*)0x7fff001fedbc = t429;
    *(uint8_t*)0x7fff001fedbb = t430;
    *(uint8_t*)0x7fff001fedba = t431;
    *(uint8_t*)0x7fff001fedb9 = t432;
    *(uint64_t*)0x7fff001fedb8 = v4901;

    // 0x141c9723d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd58c65588b99529f;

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
    *(bytes<0>*)<sym> = t433;

    // 0x141c9737a: movzx edi, r8b
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x141c973a3: and r11d, edi
    *(bytes<0>*)<sym> = t436;

    // 0x141c973a6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t437;
    *(uint8_t*)0x7fff001fee0e = t438;
    *(uint8_t*)0x7fff001fee0d = t439;
    *(uint8_t*)0x7fff001fee0c = t440;
    *(uint8_t*)0x7fff001fee0b = t441;
    *(uint8_t*)0x7fff001fee0a = t442;
    *(uint8_t*)0x7fff001fee09 = t443;
    *(uint64_t*)0x7fff001fee08 = v5656;

    // 0x141c973b4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t444;
    *(uint8_t*)0x7fff001feda6 = t445;
    *(uint8_t*)0x7fff001feda5 = t446;
    *(uint8_t*)0x7fff001feda4 = t447;
    *(uint8_t*)0x7fff001feda3 = t448;
    *(uint8_t*)0x7fff001feda2 = t449;
    *(uint8_t*)0x7fff001feda1 = t450;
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
    *(bytes<0>*)<sym> = 0x94a8ebdfee8f68d2;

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
    *(uint8_t*)0x7fff001fed97 = 0x29;
    *(uint8_t*)0x7fff001fed96 = 0x21;
    *(uint8_t*)0x7fff001fed95 = 0x2f;
    *(uint8_t*)0x7fff001fed94 = 0xe9;
    *(uint8_t*)0x7fff001fed93 = 0xa6;
    *(uint8_t*)0x7fff001fed92 = 0x22;
    *(uint8_t*)0x7fff001fed91 = 0xce;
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
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
    *(uint64_t*)0x7fff001fee20 = v6685;

    // 0x141c97725: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xb1;
    *(uint8_t*)0x7fff001fedc6 = 0x4;
    *(uint8_t*)0x7fff001fedc5 = 0xad;
    *(uint8_t*)0x7fff001fedc4 = 0x3f;
    *(uint8_t*)0x7fff001fedc3 = 0xe1;
    *(uint8_t*)0x7fff001fedc2 = 0x6b;
    *(uint8_t*)0x7fff001fedc1 = 0x2d;
    *(uint64_t*)0x7fff001fedc0 = v6732;

    // 0x141c97739: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x1c;
    *(uint8_t*)0x7fff001fedde = 0x92;
    *(uint8_t*)0x7fff001feddd = 0x9f;
    *(uint8_t*)0x7fff001feddc = 0xf7;
    *(uint8_t*)0x7fff001feddb = 0xa5;
    *(uint8_t*)0x7fff001fedda = 0xd1;
    *(uint8_t*)0x7fff001fedd9 = 0xbc;
    *(uint64_t*)0x7fff001fedd8 = v6754;

    // 0x141c97762: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t458;
    *(uint8_t*)0x7fff001fedce = t459;
    *(uint8_t*)0x7fff001fedcd = t460;
    *(uint8_t*)0x7fff001fedcc = t461;
    *(uint8_t*)0x7fff001fedcb = t462;
    *(uint8_t*)0x7fff001fedca = t463;
    *(uint8_t*)0x7fff001fedc9 = t464;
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
    *(bytes<0>*)<sym> = t465;

    // 0x141c9783d: cmp rdx, rsi
    *(bytes<0>*)<sym> = t466;

    // 0x141c97840: adc r14d, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x141c97846: cmp rdx, rax
    *(bytes<0>*)<sym> = t468;

    // 0x141c97849: sbb r14d, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x141c97861: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = t470;
    *(uint8_t*)0x7fff001ff00e = t471;
    *(uint8_t*)0x7fff001ff00d = t472;
    *(uint8_t*)0x7fff001ff00c = t473;
    *(uint8_t*)0x7fff001ff00b = t474;
    *(uint8_t*)0x7fff001ff00a = t475;
    *(uint8_t*)0x7fff001ff009 = t476;
    *(uint64_t*)0x7fff001ff008 = v7190;

    // 0x141c9786c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t477;
    *(uint8_t*)0x7fff001fedae = t478;
    *(uint8_t*)0x7fff001fedad = t479;
    *(uint8_t*)0x7fff001fedac = t480;
    *(uint8_t*)0x7fff001fedab = t481;
    *(uint8_t*)0x7fff001fedaa = t482;
    *(uint8_t*)0x7fff001feda9 = t483;
    *(uint64_t*)0x7fff001feda8 = v7210;

    // 0x141c97878: or eax, edi
    *(bytes<0>*)<sym> = t484;

    // 0x141c9787a: add r12d, edi
    *(bytes<0>*)<sym> = t485;

    // 0x141c97883: sub r12d, eax
    *(bytes<0>*)<sym> = t486;

    // 0x141c9788d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t487;
    *(uint8_t*)0x7fff001fee16 = t488;
    *(uint8_t*)0x7fff001fee15 = t489;
    *(uint8_t*)0x7fff001fee14 = t490;
    *(uint8_t*)0x7fff001fee13 = t491;
    *(uint8_t*)0x7fff001fee12 = t492;
    *(uint8_t*)0x7fff001fee11 = t493;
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
    *(uint8_t*)0x7fff001fedb7 = t494;
    *(uint8_t*)0x7fff001fedb6 = t495;
    *(uint8_t*)0x7fff001fedb5 = t496;
    *(uint8_t*)0x7fff001fedb4 = t497;
    *(uint8_t*)0x7fff001fedb3 = t498;
    *(uint8_t*)0x7fff001fedb2 = t499;
    *(uint8_t*)0x7fff001fedb1 = t500;
    *(uint64_t*)0x7fff001fedb0 = v7308;

    // 0x141c978b0: and esi, edx
    *(bytes<0>*)<sym> = t501;

    // 0x141c978b2: and r12d, edx
    *(bytes<0>*)<sym> = t502;

    // 0x141c978cf: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t503;

    // 0x141c978d3: or r11d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x141c978d8: cmp ebx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x141c978e0: cmp r12d, esi
    *(bytes<0>*)<sym> = t506;

    // 0x141c978e6: add r8d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x141c978ec: and esi, edx
    *(bytes<0>*)<sym> = t508;

    // 0x141c978ee: sub r8d, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x141c978f1: sub r8d, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x141c978f4: and edx, r8d
    *(bytes<0>*)<sym> = t511;

    // 0x141c9790c: or r13d, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x141c97911: cmp r10d, esi
    *(bytes<0>*)<sym> = t513;

    // 0x141c97917: add eax, edi
    *(bytes<0>*)<sym> = t514;

    // 0x141c9791c: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t515;

    // 0x141c97925: and r10d, edi
    *(bytes<0>*)<sym> = t516;

    // 0x141c97928: or r10d, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x141c9792d: cmp edx, esi
    *(bytes<0>*)<sym> = t518;

    // 0x141c9793a: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t519;
    *(uint8_t*)0x7fff001fee46 = t520;
    *(uint8_t*)0x7fff001fee45 = t521;
    *(uint8_t*)0x7fff001fee44 = t522;
    *(uint8_t*)0x7fff001fee43 = t523;
    *(uint8_t*)0x7fff001fee42 = t524;
    *(uint8_t*)0x7fff001fee41 = t525;
    *(uint64_t*)0x7fff001fee40 = v7586;

    // 0x141c9793d: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t526;
    *(uint8_t*)0x7fff001fee4e = t527;
    *(uint8_t*)0x7fff001fee4d = t528;
    *(uint8_t*)0x7fff001fee4c = t529;
    *(uint8_t*)0x7fff001fee4b = t530;
    *(uint8_t*)0x7fff001fee4a = t531;
    *(uint8_t*)0x7fff001fee49 = t532;
    *(uint64_t*)0x7fff001fee48 = v6962;

    // 0x141c97944: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t533;
    *(uint8_t*)0x7fff001fee76 = t534;
    *(uint8_t*)0x7fff001fee75 = t535;
    *(uint8_t*)0x7fff001fee74 = t536;
    *(uint8_t*)0x7fff001fee73 = t537;
    *(uint8_t*)0x7fff001fee72 = t538;
    *(uint8_t*)0x7fff001fee71 = t539;
    *(uint64_t*)0x7fff001fee70 = v7068;

    // 0x141c9794b: add r11d, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x141c9794e: neg r11d
    *(bytes<0>*)<sym> = t541;

    // 0x141c97953: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t542;

    // 0x141c9795d: and ecx, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x141c9795f: or ecx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x141c97961: add ecx, r13d
    *(bytes<0>*)<sym> = t545;

    // 0x141c97964: add r14d, r8d
    *(bytes<0>*)<sym> = t546;

    // 0x141c97967: add r14d, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x141c9796a: sub r14d, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x141c979b6: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t549;
    *(uint8_t*)0x7fff001fef2e = t550;
    *(uint8_t*)0x7fff001fef2d = t551;
    *(uint8_t*)0x7fff001fef2c = t552;
    *(uint8_t*)0x7fff001fef2b = t553;
    *(uint8_t*)0x7fff001fef2a = t554;
    *(uint8_t*)0x7fff001fef29 = t555;
    *(uint64_t*)0x7fff001fef28 = v7795;

    // 0x141c97a21: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t556;
    *(uint8_t*)0x7fff001fef36 = t557;
    *(uint8_t*)0x7fff001fef35 = t558;
    *(uint8_t*)0x7fff001fef34 = t559;
    *(uint8_t*)0x7fff001fef33 = t560;
    *(uint8_t*)0x7fff001fef32 = t561;
    *(uint8_t*)0x7fff001fef31 = t562;
    *(uint64_t*)0x7fff001fef30 = v7916;

    // 0x141c97a86: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t563;
    *(uint8_t*)0x7fff001fef96 = t564;
    *(uint8_t*)0x7fff001fef95 = t565;
    *(uint8_t*)0x7fff001fef94 = t566;
    *(uint8_t*)0x7fff001fef93 = t567;
    *(uint8_t*)0x7fff001fef92 = t568;
    *(uint8_t*)0x7fff001fef91 = t569;
    *(uint64_t*)0x7fff001fef90 = v8053;

    // 0x141c97b03: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t570;
    *(uint8_t*)0x7fff001fef9e = t571;
    *(uint8_t*)0x7fff001fef9d = t572;
    *(uint8_t*)0x7fff001fef9c = t573;
    *(uint8_t*)0x7fff001fef9b = t574;
    *(uint8_t*)0x7fff001fef9a = t575;
    *(uint8_t*)0x7fff001fef99 = t576;
    *(uint64_t*)0x7fff001fef98 = v8193;

    // 0x141c97b77: mov qword ptr [r15 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t577;
    *(uint8_t*)0x7fff001fefb6 = t578;
    *(uint8_t*)0x7fff001fefb5 = t579;
    *(uint8_t*)0x7fff001fefb4 = t580;
    *(uint8_t*)0x7fff001fefb3 = t581;
    *(uint8_t*)0x7fff001fefb2 = t582;
    *(uint8_t*)0x7fff001fefb1 = t583;
    *(uint64_t*)0x7fff001fefb0 = v8336;

    // 0x141c97b96: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t584;
    *(uint8_t*)0x7fff001fefde = t585;
    *(uint8_t*)0x7fff001fefdd = t586;
    *(uint8_t*)0x7fff001fefdc = t587;
    *(uint8_t*)0x7fff001fefdb = t588;
    *(uint8_t*)0x7fff001fefda = t589;
    *(uint8_t*)0x7fff001fefd9 = t590;
    *(uint64_t*)0x7fff001fefd8 = v8365;

    // 0x1403c5530: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1403c5535;

    // 0x1403c553d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1403c5541;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;
```
