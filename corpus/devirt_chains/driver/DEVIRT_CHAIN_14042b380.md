# Devirtualized pseudocode — chain driver_14042b380

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042b380` |
| seed | `0xb80fb12d4fb355c3` |
| insns_emulated | `4000` |
| expected_insns | `1646` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1546 |
| raw mem_writes | 6298 |
| stmts after lifting | 3414 |
| constant-only writes before fold | 2054 |
| constant-only writes after fold  | 2054 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 1240 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257b2
```

## CSE common sub-expressions

```
    t1 = (v7352 ^ v7348)
    t2 = (v7354 * v7348)
    t3 = (v7365 >> 0x3c)
    t4 = (v7374 >> 0x20)
    t5 = (v7376 >> (zext<64>(extract<7:0>(v7367)) & 0x3f))
    t6 = (v7383 ^ v7361)
    t7 = (v7400 * v7348)
    t8 = (v7413 ^ v7411)
    t9 = (v7415 * v7411)
   t10 = (v7426 >> 0x3c)
   t11 = (v7435 >> 0x20)
   t12 = (v7437 >> (zext<64>(extract<7:0>(v7428)) & 0x3f))
   t13 = (v7444 ^ v7422)
   t14 = (v7451 * v7411)
   t15 = (v7458 ^ v7407)
   t16 = (v7561 ^ v7559)
   t17 = (v7563 * v7559)
   t18 = (v7574 >> 0x3c)
   t19 = (v7583 >> 0x20)
   t20 = (v7585 >> (zext<64>(extract<7:0>(v7576)) & 0x3f))
   t21 = (v7592 ^ v7570)
   t22 = (v7599 * v7559)
   t23 = (v7606 ^ v7407)
   t24 = concat(0x4139e23aba1f3a, ((v7625 == 1) ? 0x1 : 0x0))
   t25 = (v7635 ^ v7633)
   t26 = (v7637 * v7633)
   t27 = (v7648 >> 0x3c)
   t28 = (v7657 >> 0x20)
   t29 = (v7659 >> (zext<64>(extract<7:0>(v7650)) & 0x3f))
   t30 = (v7666 ^ v7644)
   t31 = (v7673 * v7633)
   t32 = (v7680 ^ v7407)
   t33 = concat(0x26143474b30792, ((v7699 == 1) ? 0x1 : 0x0))
   t34 = (v7350 ^ v7707)
   t35 = (v7709 * v7707)
   t36 = (v7720 >> 0x3c)
   t37 = (v7729 >> 0x20)
   t38 = (v7731 >> (zext<64>(extract<7:0>(v7722)) & 0x3f))
   t39 = (v7738 ^ v7716)
   t40 = (v7745 * v7707)
   t41 = (v7752 ^ v7407)
   t42 = (v7803 + v7795)
   t43 = concat(0x4139e23aba1f3a, (((v7625 == 1) ? 0x1 : 0x0) & ((v7553 == 1) ? 0x1 : 0x0)))
   t44 = concat(0x4139e23aba1f3a, ((((v7625 == 1) ? 0x1 : 0x0) & ((v7553 == 1) ? 0x1 : 0x0)) & ((v7699 == 1) ? 0x1 : 0x0)))
   t45 = zext<?>(v7854)
   t46 = (v8084 * v7983)
   t47 = (v8373 - v8371)
   t48 = zext<?>(v8457)
   t49 = zext<?>(v8462)
   t50 = zext<?>(v8472)
   t51 = zext<?>(v8475)
   t52 = zext<?>(v8483)
   t53 = zext<?>(v8492)
   t54 = zext<?>(v8501)
   t55 = zext<?>(v8509)
   t56 = zext<?>(v8518)
   t57 = zext<?>(v8521)
   t58 = zext<?>(v8530)
   t59 = (v8538 >> 0x17)
   t60 = zext<?>(v8547)
   t61 = zext<?>(v8550)
   t62 = (v8560 >> 0x16)
   t63 = zext<?>(v8569)
   t64 = concat(0x0, (((~(v8586) & ~(v8590)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v8602)
   t66 = zext<?>(v8613)
   t67 = zext<?>(v8622)
   t68 = (v8623 << 0x17)
   t69 = (v8531 | v8633)
   t70 = zext<?>(v8647)
   t71 = (v8655 >> 0x2e)
   t72 = (v8664 >> 0x2d)
   t73 = zext<?>(v8673)
   t74 = zext<?>(v8681)
   t75 = zext<?>(v8696)
   t76 = concat(0x0, ((v8702 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v8706)
   t78 = concat(0x0, (((~(v8723) & ~(v8727)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v8731)
   t80 = zext<?>(v8739)
   t81 = zext<?>(v8756)
   t82 = zext<?>(v8765)
   t83 = zext<?>(v8774)
   t84 = (v8775 << 0x2e)
   t85 = (v8640 & v8790)
   t86 = (v8792 - v8371)
   t87 = (v8799 + v8783)
   t88 = (v8928 - v8921)
   t89 = (v8930 + v8938)
   t90 = (v9298 - v9300)
   t91 = zext<?>(v9339)
   t92 = zext<?>(v9347)
   t93 = zext<?>(v9367)
   t94 = zext<?>(v9372)
   t95 = zext<?>(v9382)
   t96 = (v9410 >> 0x17)
   t97 = zext<?>(v9419)
   t98 = zext<?>(v9422)
   t99 = zext<?>(v9430)
  t100 = zext<?>(v9433)
  t101 = concat(0x0, (((~(v9467) & ~(v9471)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v9485)
  t103 = zext<?>(v9501)
  t104 = zext<?>(v9510)
  t105 = (v9502 << 0x17)
  t106 = (v9539 >> 0x2e)
  t107 = zext<?>(v9561)
  t108 = concat(0x0, (((~(v9633) & ~(v9637)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v9675)
  t110 = zext<?>(v9684)
  t111 = concat(0x0, ((v9705 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v9709)
  t113 = zext<?>(v9717)
  t114 = zext<?>(v9725)
  t115 = zext<?>(v9734)
  t116 = zext<?>(v9751)
  t117 = (v9752 << 0x2e)
  t118 = (v9525 & v9767)
  t119 = (v9769 | v9760)
  t120 = (v9783 - v9776)
  t121 = zext<?>(v9820)
  t122 = zext<?>(v9823)
  t123 = zext<?>(v9833)
  t124 = (v9859 >> 0x1b)
  t125 = zext<?>(v9868)
  t126 = zext<?>(v9871)
  t127 = zext<?>(v9879)
  t128 = zext<?>(v9882)
  t129 = concat(0x0, (((~(v9899) & ~(v9903)) == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v9916) & ~(v9920)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v9924)
  t132 = zext<?>(v9935)
  t133 = zext<?>(v9943)
  t134 = zext<?>(v9952)
  t135 = zext<?>(v9961)
  t136 = (v9953 << 0x1b)
  t137 = (v9983 >> 0x36)
  t138 = zext<?>(v10003)
  t139 = concat(0x0, (((~(v10020) & ~(v10024)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v10028)
  t141 = concat(0x0, ((v10049 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v10053)
  t143 = zext<?>(v10061)
  t144 = concat(0x0, (((~(v10078) & ~(v10082)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v10166)
  t146 = zext<?>(v10175)
  t147 = concat(0x0, ((v10196 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v10200)
  t149 = zext<?>(v10208)
  t150 = zext<?>(v10216)
  t151 = zext<?>(v10225)
  t152 = zext<?>(v10234)
  t153 = zext<?>(v10243)
  t154 = (v10252 & v9976)
  t155 = (v10244 << 0x36)
  t156 = (v10254 - v9808)
  t157 = (v10268 + v10261)
  t158 = -(v9808)
  t159 = (v10599 - v10606)
  t160 = (v10616 + v10608)
  t161 = (v10658 - v10651)
  t162 = (v10668 + v10660)
  t163 = (v10812 - v10819)
  t164 = (v10829 + v10821)
  t165 = concat(extract<63:8>(v10821), ((v7699 == 1) ? 0x1 : 0x0))
  t166 = concat(extract<63:8>(v10821), (((v7699 == 1) ? 0x1 : 0x0) & ((v7553 == 1) ? 0x1 : 0x0)))
  t167 = concat(extract<63:8>(v10821), ((((v7699 == 1) ? 0x1 : 0x0) & ((v7553 == 1) ? 0x1 : 0x0)) & ((v7625 == 1) ? 0x1 : 0x0)))
  t168 = zext<?>(v10905)
  t169 = (v11700 * v11698)
  t170 = (v11706 >> 0x20)
  t171 = (v11715 >> 0x3c)
  t172 = (v11708 >> (zext<64>(extract<7:0>(v11717)) & 0x3f))
  t173 = (v11724 ^ v11702)
  t174 = (v11733 * v11698)
  t175 = (v11740 ^ v11694)
  t176 = (v11765 * v11744)
  t177 = -(v11767)
  t178 = (v11783 * v11744)
  t179 = (v11789 ^ v11694)
  t180 = (v11791 ^ v11785)
  t181 = (v11805 * v11744)
  t182 = (v11811 - v11807)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v4379)
  t268 = extract<55:48>(v4379)
  t269 = extract<47:40>(v4379)
  t270 = extract<39:32>(v4379)
  t271 = extract<31:24>(v4379)
  t272 = extract<23:16>(v4379)
  t273 = extract<15:8>(v4379)
  t274 = extract<63:56>(v4392)
  t275 = extract<55:48>(v4392)
  t276 = extract<47:40>(v4392)
  t277 = extract<39:32>(v4392)
  t278 = extract<31:24>(v4392)
  t279 = extract<23:16>(v4392)
  t280 = extract<15:8>(v4392)
  t281 = extract<63:56>(v4418)
  t282 = extract<55:48>(v4418)
  t283 = extract<47:40>(v4418)
  t284 = extract<39:32>(v4418)
  t285 = extract<31:24>(v4418)
  t286 = extract<23:16>(v4418)
  t287 = extract<15:8>(v4418)
  t288 = extract<63:56>(v4431)
  t289 = extract<55:48>(v4431)
  t290 = extract<47:40>(v4431)
  t291 = extract<39:32>(v4431)
  t292 = extract<31:24>(v4431)
  t293 = extract<23:16>(v4431)
  t294 = extract<15:8>(v4431)
  t295 = extract<63:56>(v4444)
  t296 = extract<55:48>(v4444)
  t297 = extract<47:40>(v4444)
  t298 = extract<39:32>(v4444)
  t299 = extract<31:24>(v4444)
  t300 = extract<23:16>(v4444)
  t301 = extract<15:8>(v4444)
  t302 = extract<63:56>(v4457)
  t303 = extract<55:48>(v4457)
  t304 = extract<47:40>(v4457)
  t305 = extract<39:32>(v4457)
  t306 = extract<31:24>(v4457)
  t307 = extract<23:16>(v4457)
  t308 = extract<15:8>(v4457)
  t309 = extract<63:56>(v4470)
  t310 = extract<55:48>(v4470)
  t311 = extract<47:40>(v4470)
  t312 = extract<39:32>(v4470)
  t313 = extract<31:24>(v4470)
  t314 = extract<23:16>(v4470)
  t315 = extract<15:8>(v4470)
  t316 = extract<63:56>(v4483)
  t317 = extract<55:48>(v4483)
  t318 = extract<47:40>(v4483)
  t319 = extract<39:32>(v4483)
  t320 = extract<31:24>(v4483)
  t321 = extract<23:16>(v4483)
  t322 = extract<15:8>(v4483)
  t323 = extract<63:56>(v4496)
  t324 = extract<55:48>(v4496)
  t325 = extract<47:40>(v4496)
  t326 = extract<39:32>(v4496)
  t327 = extract<31:24>(v4496)
  t328 = extract<23:16>(v4496)
  t329 = extract<15:8>(v4496)
  t330 = extract<63:56>(v4509)
  t331 = extract<55:48>(v4509)
  t332 = extract<47:40>(v4509)
  t333 = extract<39:32>(v4509)
  t334 = extract<31:24>(v4509)
  t335 = extract<23:16>(v4509)
  t336 = extract<15:8>(v4509)
  t337 = extract<63:56>(v4548)
  t338 = extract<55:48>(v4548)
  t339 = extract<47:40>(v4548)
  t340 = extract<39:32>(v4548)
  t341 = extract<31:24>(v4548)
  t342 = extract<23:16>(v4548)
  t343 = extract<15:8>(v4548)
  t344 = extract<63:56>(v5378)
  t345 = extract<55:48>(v5378)
  t346 = extract<47:40>(v5378)
  t347 = extract<39:32>(v5378)
  t348 = extract<31:24>(v5378)
  t349 = extract<23:16>(v5378)
  t350 = extract<15:8>(v5378)
  t351 = extract<63:56>(v5395)
  t352 = extract<55:48>(v5395)
  t353 = extract<47:40>(v5395)
  t354 = extract<39:32>(v5395)
  t355 = extract<31:24>(v5395)
  t356 = extract<23:16>(v5395)
  t357 = extract<15:8>(v5395)
  t358 = extract<63:56>(v5410)
  t359 = extract<55:48>(v5410)
  t360 = extract<47:40>(v5410)
  t361 = extract<39:32>(v5410)
  t362 = extract<31:24>(v5410)
  t363 = extract<23:16>(v5410)
  t364 = extract<15:8>(v5410)
  t365 = extract<63:56>(v5440)
  t366 = extract<55:48>(v5440)
  t367 = extract<47:40>(v5440)
  t368 = extract<39:32>(v5440)
  t369 = extract<31:24>(v5440)
  t370 = extract<23:16>(v5440)
  t371 = extract<15:8>(v5440)
  t372 = extract<63:56>(v5508)
  t373 = extract<55:48>(v5508)
  t374 = extract<47:40>(v5508)
  t375 = extract<39:32>(v5508)
  t376 = extract<31:24>(v5508)
  t377 = extract<23:16>(v5508)
  t378 = extract<15:8>(v5508)
  t379 = extract<63:56>(v5525)
  t380 = extract<55:48>(v5525)
  t381 = extract<47:40>(v5525)
  t382 = extract<39:32>(v5525)
  t383 = extract<31:24>(v5525)
  t384 = extract<23:16>(v5525)
  t385 = extract<15:8>(v5525)
  t386 = extract<63:56>(v5566)
  t387 = extract<55:48>(v5566)
  t388 = extract<47:40>(v5566)
  t389 = extract<39:32>(v5566)
  t390 = extract<31:24>(v5566)
  t391 = extract<23:16>(v5566)
  t392 = extract<15:8>(v5566)
  t393 = (v7538 - v7545)
  t394 = (v7610 - v7617)
  t395 = ((v7625 == 1) ? 0x1 : 0x0)
  t396 = (v7684 - v7691)
  t397 = ((v7699 == 1) ? 0x1 : 0x0)
  t398 = ((((v7625 == 1) ? 0x1 : 0x0) & ((v7553 == 1) ? 0x1 : 0x0)) & ((v7699 == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v7853)
  t400 = extract<31:0>(v7983)
  t401 = (v8457 & 0x7fffff)
  t402 = (v8472 & 0x16d813)
  t403 = (v8475 + v8475)
  t404 = (0x16d813 + extract<31:0>(v7983))
  t405 = (v8492 & 0x7fffff)
  t406 = -(v8483)
  t407 = extract<31:0>((v7983 + v8510))
  t408 = (v8518 + 0x16d813)
  t409 = (v8521 & 0x7fffff)
  t410 = extract<31:0>(v8540)
  t411 = (v8547 & 0x7fffff)
  t412 = (extract<31:0>(v8562) & 0x11c784)
  t413 = (v8530 - v8501)
  t414 = (v8501 - v8462)
  t415 = ((extract<31:0>(v8540) + 0x48e3c2) + zext<?>(v8596))
  t416 = (v8602 - v8569)
  t417 = (v8613 - extract<31:0>(v8592))
  t418 = (v8622 & 0x7fffff)
  t419 = (extract<31:0>(v8666) & 0x10587)
  t420 = (v8602 & 0x7fffff)
  t421 = (v8569 | extract<31:0>(v8592))
  t422 = (extract<31:0>(v8704) & extract<31:0>(v8592))
  t423 = (v8647 - v8681)
  t424 = (extract<31:0>(v8729) | v8706)
  t425 = (v8731 + v8673)
  t426 = (v8681 - v8550)
  t427 = (extract<31:0>(v8657) + zext<?>(v8750))
  t428 = (v8756 - v8739)
  t429 = (v8765 + 0x82c3)
  t430 = extract<63:56>(v8807)
  t431 = extract<55:48>(v8807)
  t432 = extract<47:40>(v8807)
  t433 = extract<39:32>(v8807)
  t434 = extract<31:24>(v8807)
  t435 = extract<23:16>(v8807)
  t436 = extract<15:8>(v8807)
  t437 = extract<63:56>(v8848)
  t438 = extract<55:48>(v8848)
  t439 = extract<47:40>(v8848)
  t440 = extract<39:32>(v8848)
  t441 = extract<31:24>(v8848)
  t442 = extract<23:16>(v8848)
  t443 = extract<15:8>(v8848)
  t444 = extract<63:56>(v9314)
  t445 = extract<55:48>(v9314)
  t446 = extract<47:40>(v9314)
  t447 = extract<39:32>(v9314)
  t448 = extract<31:24>(v9314)
  t449 = extract<23:16>(v9314)
  t450 = extract<15:8>(v9314)
  t451 = extract<31:0>(v9337)
  t452 = extract<31:24>(v9337)
  t453 = extract<23:16>(v9337)
  t454 = extract<15:8>(v9337)
  t455 = extract<7:0>(v9337)
  t456 = (v9367 & 0x7fffff)
  t457 = (v9347 & 0x7fffff)
  t458 = extract<31:0>(v9412)
  t459 = (v9419 & 0x7fffff)
  t460 = -(v9382)
  t461 = (v9430 & 0x7fffff)
  t462 = -(extract<31:0>(v9473))
  t463 = (0x7fffff & v9501)
  t464 = extract<31:0>(v9541)
  t465 = (v9510 - v9485)
  t466 = (v9433 + extract<31:0>(v9473))
  t467 = -(v9675)
  t468 = (v9684 & 0x7fffff)
  t469 = (extract<31:0>(v9707) & extract<31:0>(v9473))
  t470 = (v9709 | extract<31:0>(v9656))
  t471 = (v9717 + v9561)
  t472 = (v9734 - v9725)
  t473 = extract<63:56>(v9785)
  t474 = extract<55:48>(v9785)
  t475 = extract<47:40>(v9785)
  t476 = extract<39:32>(v9785)
  t477 = extract<31:24>(v9785)
  t478 = extract<23:16>(v9785)
  t479 = extract<15:8>(v9785)
  t480 = extract<31:0>(v9818)
  t481 = (v9820 & 0x7ffffff)
  t482 = (v9347 & 0x7ffffff)
  t483 = extract<31:0>(v9861)
  t484 = (v9868 & 0x7ffffff)
  t485 = (v9823 - v9833)
  t486 = -(v9833)
  t487 = (v9879 + extract<31:0>(v9905))
  t488 = (v9924 & 0x7ffffff)
  t489 = (v9924 - v9882)
  t490 = (v9943 - extract<31:0>(v9922))
  t491 = (0x7ffffff & v9952)
  t492 = extract<31:0>(v9985)
  t493 = (v9871 - v9935)
  t494 = extract<31:0>(v9905)
  t495 = (v10028 & 0x7ffffff)
  t496 = (extract<31:0>(v10051) & extract<31:0>(v9905))
  t497 = (v10053 | extract<31:0>(v10026))
  t498 = (v9961 - v9935)
  t499 = extract<63:56>(v10112)
  t500 = extract<55:48>(v10112)
  t501 = extract<47:40>(v10112)
  t502 = extract<39:32>(v10112)
  t503 = extract<31:24>(v10112)
  t504 = extract<23:16>(v10112)
  t505 = extract<15:8>(v10112)
  t506 = extract<63:56>(v10151)
  t507 = extract<55:48>(v10151)
  t508 = extract<47:40>(v10151)
  t509 = extract<39:32>(v10151)
  t510 = extract<31:24>(v10151)
  t511 = extract<23:16>(v10151)
  t512 = extract<15:8>(v10151)
  t513 = (v9882 + extract<31:0>(v9922))
  t514 = -(v10166)
  t515 = (v10175 & 0x7ffffff)
  t516 = (extract<31:0>(v10198) & extract<31:0>(v9922))
  t517 = (v10200 | extract<31:0>(v10164))
  t518 = (v10208 + v10003)
  t519 = (v10225 + v10061)
  t520 = (v10234 - v10216)
  t521 = extract<63:56>(v10417)
  t522 = extract<55:48>(v10417)
  t523 = extract<47:40>(v10417)
  t524 = extract<39:32>(v10417)
  t525 = extract<31:24>(v10417)
  t526 = extract<23:16>(v10417)
  t527 = extract<15:8>(v10417)
  t528 = extract<63:56>(v10630)
  t529 = extract<55:48>(v10630)
  t530 = extract<47:40>(v10630)
  t531 = extract<39:32>(v10630)
  t532 = extract<31:24>(v10630)
  t533 = extract<23:16>(v10630)
  t534 = extract<15:8>(v10630)
  t535 = extract<63:56>(v10808)
  t536 = extract<55:48>(v10808)
  t537 = extract<47:40>(v10808)
  t538 = extract<39:32>(v10808)
  t539 = extract<31:24>(v10808)
  t540 = extract<23:16>(v10808)
  t541 = extract<15:8>(v10808)
  t542 = ((((v7699 == 1) ? 0x1 : 0x0) & ((v7553 == 1) ? 0x1 : 0x0)) & ((v7625 == 1) ? 0x1 : 0x0))
  t543 = zext<?>(v10904)
  t544 = extract<63:56>(v10843)
  t545 = extract<55:48>(v10843)
  t546 = extract<47:40>(v10843)
  t547 = extract<39:32>(v10843)
  t548 = extract<31:24>(v10843)
  t549 = extract<23:16>(v10843)
  t550 = extract<15:8>(v10843)
  t551 = extract<63:56>(v11580)
  t552 = extract<55:48>(v11580)
  t553 = extract<47:40>(v11580)
  t554 = extract<39:32>(v11580)
  t555 = extract<31:24>(v11580)
  t556 = extract<23:16>(v11580)
  t557 = extract<15:8>(v11580)
  t558 = extract<63:56>(v11612)
  t559 = extract<55:48>(v11612)
  t560 = extract<47:40>(v11612)
  t561 = extract<39:32>(v11612)
  t562 = extract<31:24>(v11612)
  t563 = extract<23:16>(v11612)
  t564 = extract<15:8>(v11612)
  t565 = extract<63:56>(v11610)
  t566 = extract<55:48>(v11610)
  t567 = extract<47:40>(v11610)
  t568 = extract<39:32>(v11610)
  t569 = extract<31:24>(v11610)
  t570 = extract<23:16>(v11610)
  t571 = extract<15:8>(v11610)
  t572 = extract<7:0>(v11758)
  t573 = (0x2 * extract<7:0>(v11758))
  t574 = (0x3 * extract<7:0>(v11758))
  t575 = (0x4 * extract<7:0>(v11758))
  t576 = (0x5 * extract<7:0>(v11758))
  t577 = (0x6 * extract<7:0>(v11758))
  t578 = (0x7 * extract<7:0>(v11758))
  t579 = (0x8 * extract<7:0>(v11758))
  t580 = (0x9 * extract<7:0>(v11758))
  t581 = (0xa * extract<7:0>(v11758))
  t582 = (0xb * extract<7:0>(v11758))
  t583 = (0xc * extract<7:0>(v11758))
  t584 = (0xd * extract<7:0>(v11758))
  t585 = (0xe * extract<7:0>(v11758))
  t586 = (0xf * extract<7:0>(v11758))
  t587 = (0x10 * extract<7:0>(v11758))
  t588 = (0x11 * extract<7:0>(v11758))
  t589 = (0x12 * extract<7:0>(v11758))
  t590 = (0x13 * extract<7:0>(v11758))
  t591 = (0x14 * extract<7:0>(v11758))
  t592 = (0x15 * extract<7:0>(v11758))
  t593 = (0x16 * extract<7:0>(v11758))
  t594 = (0x17 * extract<7:0>(v11758))
  t595 = (0x18 * extract<7:0>(v11758))
  t596 = (0x19 * extract<7:0>(v11758))
  t597 = (0x1a * extract<7:0>(v11758))
  t598 = (0x1b * extract<7:0>(v11758))
  t599 = (0x1c * extract<7:0>(v11758))
  t600 = (0x1d * extract<7:0>(v11758))
  t601 = (0x1e * extract<7:0>(v11758))
  t602 = (0x1f * extract<7:0>(v11758))
  t603 = (0x20 * extract<7:0>(v11758))
  t604 = (0x21 * extract<7:0>(v11758))
  t605 = (0x22 * extract<7:0>(v11758))
  t606 = (0x23 * extract<7:0>(v11758))
  t607 = (0x24 * extract<7:0>(v11758))
  t608 = (0x25 * extract<7:0>(v11758))
  t609 = (0x26 * extract<7:0>(v11758))
  t610 = (0x27 * extract<7:0>(v11758))
  t611 = (0x28 * extract<7:0>(v11758))
  t612 = (0x29 * extract<7:0>(v11758))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140109be6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14014a9ba: mov rbp, rsp
    rbp = v2770;

    // 0x14014a9c4: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14014a9cc: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14014a9d4: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14014a9f0: mov rax, r13
    rax = v2807;

    // 0x14014a9f6: mov r15, rax
    r15 = v2811;

    // 0x14014aa0d: mov rdi, rbx
    rdi = v2794;

    // 0x14014aa10: xor rdi, rsi
    rdi = v2823;

    // 0x14014aa17: mov rcx, rdi
    rcx = v2834;

    // 0x14014aa1e: mov rdx, rdi
    rdx = v2834;

    // 0x14014aa3c: mov rdi, rbx
    rdi = v2794;

    // 0x14014aa3f: xor rdi, rsi
    rdi = v2882;

    // 0x14014aa46: mov rcx, rdi
    rcx = v2893;

    // 0x14014aa4d: mov r8, rdi
    r8 = v2893;

    // 0x14014aa54: shr r8, cl
    r8 = v2908;

    // 0x14014aa61: mov r11, r8
    r11 = v2929;

    // 0x14014aa7b: mov rdi, rbx
    rdi = v2794;

    // 0x14014aa85: xor rdi, rdx
    rdi = v2951;

    // 0x14014aa8c: mov rcx, rdi
    rcx = v2973;

    // 0x14014aa93: mov r8, rdi
    r8 = v2973;

    // 0x14014aaba: or rcx, rsi
    rcx = v2944;

    // 0x14014aad3: xor rbx, rdx
    rbx = v3065;

    // 0x14014aada: mov rcx, rbx
    rcx = v3074;

    // 0x14014aae1: mov rdi, rbx
    rdi = v3074;

    // 0x14014ab06: mov rdi, r15
    rdi = v2819;

    // 0x14014ab23: imul rcx, rsi
    rcx = v3131;

    // 0x14014ab27: mov r8, rsi
    r8 = v3159;

    // 0x14014ab3a: mov r15, r10
    r15 = v2796;

    // 0x14014ab44: mov r11, rsi
    r11 = v3202;

    // 0x14014ab9d: imul rax, rcx
    rax = v3281;

    // 0x14014abb8: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14014abd8: imul r11, r8
    r11 = v3390;

    // 0x14014abe5: imul rax, rcx
    rax = v3412;

    // 0x14014ac0d: mov r13, rsi
    r13 = v3359;

    // 0x14014ad43: mov rcx, r9
    rcx = v2792;

    // 0x14014ad97: mov rax, rdi
    rax = v3133;

    // 0x14014adbe: mov rax, qword ptr [rbp - 0x98]
    rax = v2794;

    // 0x14014adc5: mov r10, rax
    r10 = v3980;

    // 0x14014adcb: mov r14, rax
    r14 = v3980;

    // 0x14014adce: mov r9, rax
    r9 = v3980;

    // 0x14014addf: mov rax, rsi
    rax = v4009;

    // 0x14014aded: mov rdi, rdx
    rdi = v4022;

    // 0x14014adfb: add rdi, r11
    rdi = v4035;

    // 0x14014adfe: mov rcx, rdi
    rcx = v4039;

    // 0x14014ae01: add rdi, rax
    rdi = v4015;

    // 0x14014ae08: mov r8, r9
    r8 = v3993;

    // 0x14014ae24: mov rax, qword ptr [rbp - 0x60]
    rax = v3202;

    // 0x14014ae28: mov r8, qword ptr [rbp - 0x18]
    r8 = v3510;

    // 0x14014ae34: mov r8, qword ptr [rbp - 0x30]
    r8 = v3548;

    // 0x14014ae40: mov r8, qword ptr [rbp - 0x28]
    r8 = v3586;

    // 0x14014ae4c: mov r8, qword ptr [rbp - 0x20]
    r8 = v3624;

    // 0x14014ae58: mov r8, qword ptr [rbp - 0x48]
    r8 = v3662;

    // 0x14014ae64: mov r8, qword ptr [rbp - 0x10]
    r8 = v3700;

    // 0x14014ae70: mov r8, qword ptr [rbp - 0x40]
    r8 = v3738;

    // 0x14014ae7c: mov r8, qword ptr [rbp - 0x38]
    r8 = v3776;

    // 0x14014aeda: add r10, r12
    r10 = v4298;

    // 0x14014aedd: add r10, rdx
    r10 = v4259;

    // 0x14014aee0: add r9, rsi
    r9 = v4266;

    // 0x14014aee3: add r9, r10
    r9 = v4316;

    // 0x14014aee6: add r9, rdi
    r9 = v4292;

    // 0x14014aeef: mov rax, qword ptr [rbp - 0x158]
    rax = v2673;

    // 0x14014aef6: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14014af00: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14014af0b: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14014af1e: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x14014af29: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14014af37: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14014af45: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x14014af53: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14014af61: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x14014af6f: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14014af7d: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14014afa7: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14014afbf: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3331;

    // 0x14014afcb: mov rax, r9
    rax = v4356;

    // 0x14014afe7: mov r14, r10
    r14 = v4587;

    // 0x14014afea: xor r14, rdi
    r14 = v4589;

    // 0x14014aff1: mov rcx, r14
    rcx = v4600;

    // 0x14014aff8: mov rsi, r14
    rsi = v4600;

    // 0x14014b00c: mov r12, r10
    r12 = v4587;

    // 0x14014b00f: xor r12, rax
    r12 = v4629;

    // 0x14014b016: mov rcx, r12
    rcx = v4640;

    // 0x14014b01d: mov rdx, r12
    rdx = v4640;

    // 0x14014b05a: mov rsi, r10
    rsi = v4587;

    // 0x14014b05d: xor rsi, rax
    rsi = v4714;

    // 0x14014b064: mov rcx, rsi
    rcx = v4725;

    // 0x14014b06b: mov rdi, rsi
    rdi = v4725;

    // 0x14014b07f: mov r14, qword ptr [rbp - 0x110]
    r14 = v3451;

    // 0x14014b0b8: xor r10, rax
    r10 = v4811;

    // 0x14014b0bf: mov rcx, r10
    rcx = v4820;

    // 0x14014b0c6: mov rsi, r10
    rsi = v4820;

    // 0x14014b0f1: mov r10, rcx
    r10 = v4893;

    // 0x14014b14d: mov r12, qword ptr [rbp - 0x150]
    r12 = v2792;

    // 0x14014b16e: mov r14, rax
    r14 = v5010;

    // 0x14014b181: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4049;

    // 0x14014b18a: mov r10, rcx
    r10 = v5004;

    // 0x14014b209: mov rsi, rdi
    rsi = v5252;

    // 0x14014b213: mov rcx, rsi
    rcx = v5270;

    // 0x14014b21a: mov rax, rsi
    rax = v5270;

    // 0x14014b231: mov r8, rdi
    r8 = v5252;

    // 0x14014b23b: mov rcx, r8
    rcx = v5317;

    // 0x14014b242: mov r9, r8
    r9 = v5317;

    // 0x14014b267: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4470;

    // 0x14014b275: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4101;

    // 0x14014b27d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4418;

    // 0x14014b284: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4118;

    // 0x14014b28c: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4457;

    // 0x14014b293: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4135;

    // 0x14014b29b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4405;

    // 0x14014b29f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4152;

    // 0x14014b2a7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4431;

    // 0x14014b2ae: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4169;

    // 0x14014b2cb: mov rsi, rdi
    rsi = v5252;

    // 0x14014b2d5: mov rcx, rsi
    rcx = v5479;

    // 0x14014b2dc: mov r8, rsi
    r8 = v5479;

    // 0x14014b2e6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4509;

    // 0x14014b2ed: mov r11, qword ptr [rbp - 0x10]
    r11 = v4186;

    // 0x14014b2f5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4203;

    // 0x14014b2f9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4483;

    // 0x14014b31b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4496;

    // 0x14014b322: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4220;

    // 0x14014b343: mov rcx, rdi
    rcx = v5596;

    // 0x14014b34a: mov rsi, rdi
    rsi = v5596;

    // 0x14014b354: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3806;

    // 0x14014b360: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3897;

    // 0x14014b39f: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2819;

    // 0x14014b3a6: mov rcx, rbx
    rcx = v5715;

    // 0x14014b3b9: mov r13, qword ptr [rbp - 0x50]
    r13 = v3159;

    // 0x14014b3bd: imul rsi, r13
    rsi = v5729;

    // 0x14014b3e0: or rax, r14
    rax = v5017;

    // 0x14014b3e3: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3948;

    // 0x14014b3ee: mov r9, rax
    r9 = v5780;

    // 0x14014b3f1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3918;

    // 0x14014b3f8: lea rax, [r8 + rsi]
    rax = v5795;

    // 0x14014b412: mov r14, qword ptr [rbp - 0x148]
    r14 = v3234;

    // 0x14014b41d: sub rdx, rcx
    rdx = v5824;

    // 0x14014b42d: mov rdi, r12
    rdi = v4968;

    // 0x14014b430: mov rdx, r8
    rdx = v5795;

    // 0x14014b436: add rdx, rsi
    rdx = v5860;

    // 0x14014b439: add rdx, rcx
    rdx = v5868;

    // 0x14014b43c: mov r8, qword ptr [rbp - 0x60]
    r8 = v3202;

    // 0x14014b444: add rdx, rax
    rdx = v5876;

    // 0x14014b462: mov rdx, rbx
    rdx = v5715;

    // 0x14014b465: mov rcx, rbx
    rcx = v5715;

    // 0x14014b488: mov rsi, rdx
    rsi = v5942;

    // 0x14014b498: imul rdx, r13
    rdx = v5954;

    // 0x14014b4a9: mov r10, r9
    r10 = v5793;

    // 0x14014b4b0: lea rdx, [r11 + rax]
    rdx = v5904;

    // 0x14014b4ce: sub rcx, rsi
    rcx = v6009;

    // 0x14014b4e1: add r11, rax
    r11 = v6039;

    // 0x14014b4e4: add r11, rsi
    r11 = v6047;

    // 0x14014b4eb: add r11, rdx
    r11 = v6055;

    // 0x14014b502: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3361;

    // 0x14014b506: mov rcx, rdx
    rcx = v6095;

    // 0x14014b529: mov rsi, rdx
    rsi = v6126;

    // 0x14014b539: imul rdx, r13
    rdx = v6138;

    // 0x14014b552: lea rdx, [r11 + rax]
    rdx = v6088;

    // 0x14014b570: sub rcx, rsi
    rcx = v6202;

    // 0x14014b587: add r11, rax
    r11 = v6232;

    // 0x14014b58a: add r11, rsi
    r11 = v6240;

    // 0x14014b591: add r11, rdx
    r11 = v6248;

    // 0x14014b5d9: sub rcx, rdx
    rcx = v6328;

    // 0x14014b5ec: add rax, rdx
    rax = v6354;

    // 0x14014b600: add rcx, rsi
    rcx = v6372;

    // 0x14014b614: mov rsi, r12
    rsi = v5900;

    // 0x14014b617: xor rsi, rdx
    rsi = v6403;

    // 0x14014b61e: mov rcx, rsi
    rcx = v6414;

    // 0x14014b625: mov rax, rsi
    rax = v6414;

    // 0x14014b63c: mov rdi, r12
    rdi = v5900;

    // 0x14014b63f: xor rdi, rsi
    rdi = v6450;

    // 0x14014b646: mov rcx, rdi
    rcx = v6461;

    // 0x14014b64d: mov r8, rdi
    r8 = v6461;

    // 0x14014b662: mov r9, r8
    r9 = v6501;

    // 0x14014b66f: mov rsi, r12
    rsi = v5900;

    // 0x14014b672: xor rsi, rdx
    rsi = v6507;

    // 0x14014b679: mov rcx, rsi
    rcx = v6518;

    // 0x14014b680: mov r8, rsi
    r8 = v6518;

    // 0x14014b6ab: mov rsi, r12
    rsi = v5900;

    // 0x14014b6b2: xor rsi, rdx
    rsi = v6574;

    // 0x14014b6b9: mov rcx, rsi
    rcx = v6596;

    // 0x14014b6c0: mov r8, rsi
    r8 = v6596;

    // 0x14014b70b: mov r8, r12
    r8 = v5900;

    // 0x14014b70e: xor r8, rdi
    r8 = v6696;

    // 0x14014b715: mov rcx, r8
    rcx = v6707;

    // 0x14014b71c: mov r9, r8
    r9 = v6707;

    // 0x14014b759: sub rax, rdx
    rax = v6790;

    // 0x14014b760: add rax, rdx
    rax = v6786;

    // 0x14014b76d: mov r12, qword ptr [rbp - 0x98]
    r12 = v2794;

    // 0x14014b774: mov rsi, r12
    rsi = v6814;

    // 0x14014b777: xor rsi, rdx
    rsi = v6812;

    // 0x14014b77e: mov rcx, rsi
    rcx = v6825;

    // 0x14014b785: mov rdi, rsi
    rdi = v6825;

    // 0x14014b7bc: sub rdx, rax
    rdx = v6914;

    // 0x14014b7c3: sub rdi, rax
    rdi = v6865;

    // 0x14014b7c6: sub rdi, rdx
    rdi = v6928;

    // 0x14014b7d3: mov r10, r12
    r10 = v6814;

    // 0x14014b7d6: xor r10, r8
    r10 = v6944;

    // 0x14014b7dd: mov rcx, r10
    rcx = v6955;

    // 0x14014b7e4: mov r9, r10
    r9 = v6955;

    // 0x14014b80c: mov r10, r12
    r10 = v6814;

    // 0x14014b80f: xor r10, r8
    r10 = v7005;

    // 0x14014b816: mov rcx, r10
    rcx = v7016;

    // 0x14014b81d: mov rdi, r10
    rdi = v7016;

    // 0x14014b848: mov r11, r12
    r11 = v6814;

    // 0x14014b84b: xor r11, r10
    r11 = v7072;

    // 0x14014b852: mov rcx, r11
    rcx = v7083;

    // 0x14014b859: mov r9, r11
    r9 = v7083;

    // 0x14014b877: mov r11, r12
    r11 = v6814;

    // 0x14014b87a: xor r11, r10
    r11 = v7130;

    // 0x14014b881: mov rcx, r11
    rcx = v7141;

    // 0x14014b888: mov rbx, r11
    rbx = v7141;

    // 0x14014b88f: shr rbx, cl
    rbx = v7156;

    // 0x14014b8b9: mov r9, qword ptr [rbp - 0x50]
    r9 = v3159;

    // 0x14014b8da: mov r9, r12
    r9 = v6814;

    // 0x14014b8dd: xor r9, r8
    r9 = v7253;

    // 0x14014b8e4: mov rcx, r9
    rcx = v7264;

    // 0x14014b8eb: mov r10, r9
    r10 = v7264;

    // 0x14014b906: mov r9, r10
    r9 = v7304;

    // 0x14014b909: sub r9, rax
    r9 = v7322;

    // 0x14014b90c: sub r9, rdx
    r9 = v7324;

    // 0x14014b90f: sub r9, r13
    r9 = v7332;

    // 0x14014b91c: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4379;

    // 0x14014b923: mov r11, r12
    r11 = v7350;

    // 0x14014b926: xor r11, r10
    r11 = t1;

    // 0x14014b929: imul r11, r10
    r11 = t2;

    // 0x14014b92d: mov rcx, r11
    rcx = v7361;

    // 0x14014b930: shr rcx, 0x3c
    rcx = t3;

    // 0x14014b934: mov r8, r11
    r8 = v7361;

    // 0x14014b937: shr r8, 0x20
    r8 = t4;

    // 0x14014b93b: shr r8, cl
    r8 = t5;

    // 0x14014b94b: xor r8, r11
    r8 = t6;

    // 0x14014b94e: imul r8, r10
    r8 = t7;

    // 0x14014b95c: mov r10, r12
    r10 = v7350;

    // 0x14014b95f: xor r10, r9
    r10 = t8;

    // 0x14014b962: imul r10, r9
    r10 = t9;

    // 0x14014b966: mov rcx, r10
    rcx = v7422;

    // 0x14014b969: shr rcx, 0x3c
    rcx = t10;

    // 0x14014b96d: mov r11, r10
    r11 = v7422;

    // 0x14014b970: shr r11, 0x20
    r11 = t11;

    // 0x14014b974: shr r11, cl
    r11 = t12;

    // 0x14014b977: xor r11, r10
    r11 = t13;

    // 0x14014b97a: imul r11, r9
    r11 = t14;

    // 0x14014b989: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3202;

    // 0x14014b994: add r9, rax
    r9 = v6804;

    // 0x14014b997: add r9, rdi
    r9 = v7480;

    // 0x14014b9a4: sub r10, r9
    r10 = v7511;

    // 0x14014b9b2: xor r11, r8
    r11 = t15;

    // 0x14014b9d0: mov rbx, r12
    rbx = v7350;

    // 0x14014b9d3: xor rbx, r11
    rbx = t16;

    // 0x14014b9d6: imul rbx, r11
    rbx = t17;

    // 0x14014b9da: mov rcx, rbx
    rcx = v7570;

    // 0x14014b9dd: shr rcx, 0x3c
    rcx = t18;

    // 0x14014b9e1: mov r14, rbx
    r14 = v7570;

    // 0x14014b9e4: shr r14, 0x20
    r14 = t19;

    // 0x14014b9e8: shr r14, cl
    r14 = t20;

    // 0x14014b9eb: xor r14, rbx
    r14 = t21;

    // 0x14014b9ee: imul r14, r11
    r14 = t22;

    // 0x14014b9f2: xor r14, r8
    r14 = t23;

    // 0x14014ba02: sete r15b
    r15 = t24;

    // 0x14014ba14: mov rbx, r12
    rbx = v7350;

    // 0x14014ba17: xor rbx, r11
    rbx = t25;

    // 0x14014ba1a: imul rbx, r11
    rbx = t26;

    // 0x14014ba1e: mov rcx, rbx
    rcx = v7644;

    // 0x14014ba21: shr rcx, 0x3c
    rcx = t27;

    // 0x14014ba25: mov r14, rbx
    r14 = v7644;

    // 0x14014ba28: shr r14, 0x20
    r14 = t28;

    // 0x14014ba2c: shr r14, cl
    r14 = t29;

    // 0x14014ba2f: xor r14, rbx
    r14 = t30;

    // 0x14014ba32: imul r14, r11
    r14 = t31;

    // 0x14014ba36: xor r14, r8
    r14 = t32;

    // 0x14014ba46: sete sil
    rsi = t33;

    // 0x14014ba58: xor r12, r11
    r12 = t34;

    // 0x14014ba5b: imul r12, r11
    r12 = t35;

    // 0x14014ba5f: mov rcx, r12
    rcx = v7716;

    // 0x14014ba62: shr rcx, 0x3c
    rcx = t36;

    // 0x14014ba66: mov r14, r12
    r14 = v7716;

    // 0x14014ba69: shr r14, 0x20
    r14 = t37;

    // 0x14014ba6d: shr r14, cl
    r14 = t38;

    // 0x14014ba70: xor r14, r12
    r14 = t39;

    // 0x14014ba73: imul r14, r11
    r14 = t40;

    // 0x14014ba77: xor r14, r8
    r14 = t41;

    // 0x14014ba7a: sub r14, rax
    r14 = v7756;

    // 0x14014ba7d: sub r14, rdx
    r14 = v7763;

    // 0x14014ba80: sub r14, r13
    r14 = v7771;

    // 0x14014ba83: sub r14, rdi
    r14 = v7779;

    // 0x14014ba86: sub r14, r10
    r14 = v7787;

    // 0x14014ba93: add rax, r14
    rax = t42;

    // 0x14014ba96: add r9, qword ptr [rbp - 0x178]
    r9 = v4366;

    // 0x14014ba9d: add r9, r10
    r9 = v7813;

    // 0x14014baad: and r15b, byte ptr [rbp - 0x78]
    r15 = t43;

    // 0x14014bab1: and r15b, sil
    r15 = t44;

    // 0x14014bab4: movzx ecx, r15b
    rcx = t45;

    // 0x14014babf: mov r10, rcx
    r10 = v7857;

    // 0x14014bac9: add rdx, rax
    rdx = v7831;

    // 0x14014bad0: mov rax, qword ptr [rbp - 0xb0]
    rax = v4893;

    // 0x14014bae3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5455;

    // 0x14014baf5: mov rdi, rcx
    rdi = v7925;

    // 0x14014bafc: mov r13, qword ptr [rbp - 0x140]
    r13 = v3192;

    // 0x14014bb0c: mov r12, qword ptr [rbp - 0x18]
    r12 = v5900;

    // 0x14014bb10: mov rdx, r12
    rdx = v7972;

    // 0x14014bb16: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4379;

    // 0x14014bb1d: mov rax, r14
    rax = v7983;

    // 0x14014bb20: sub rax, rdx
    rax = v7985;

    // 0x14014bb23: mov r9, qword ptr [rbp - 0x68]
    r9 = v6768;

    // 0x14014bb27: mov rcx, r9
    rcx = v7995;

    // 0x14014bb2e: add rdx, rcx
    rdx = v7999;

    // 0x14014bb5a: or rdi, rsi
    rdi = v8039;

    // 0x14014bb5d: add rdi, qword ptr [rbp - 0xc8]
    rdi = v4569;

    // 0x14014bb72: sub rdi, rdx
    rdi = v8086;

    // 0x14014bb75: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5976;

    // 0x14014bb7d: add rcx, rdi
    rcx = v8100;

    // 0x14014bb80: sub rax, rcx
    rax = v7987;

    // 0x14014bb8c: mov r11, r12
    r11 = v7972;

    // 0x14014bb8f: mov r8, r12
    r8 = v7972;

    // 0x14014bb95: sub r8, rdx
    r8 = v8141;

    // 0x14014bba4: imul rsi, r14
    rsi = t46;

    // 0x14014bba8: sub rsi, rdx
    rsi = v8180;

    // 0x14014bbab: sub r11, rdx
    r11 = v8173;

    // 0x14014bbb2: sub r8, rdi
    r8 = v8148;

    // 0x14014bbb5: sub rsi, rdi
    rsi = v8184;

    // 0x14014bbb8: sub r11, rdi
    r11 = v8192;

    // 0x14014bbc0: add rcx, r8
    rcx = v8226;

    // 0x14014bbc3: sub rsi, r8
    rsi = v8210;

    // 0x14014bbc6: sub rax, r8
    rax = v8112;

    // 0x14014bbc9: sub r11, r8
    r11 = v8218;

    // 0x14014bbcc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7215;

    // 0x14014bbd4: add rcx, rsi
    rcx = v8264;

    // 0x14014bbd7: sub rax, rsi
    rax = v8246;

    // 0x14014bbda: sub r11, rsi
    r11 = v8254;

    // 0x14014bbdd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7462;

    // 0x14014bbe5: add rcx, rax
    rcx = v8294;

    // 0x14014bbe8: sub r11, rax
    r11 = v8284;

    // 0x14014bbeb: or r10, qword ptr [rbp - 0x38]
    r10 = v7521;

    // 0x14014bbf7: add r11, rcx
    r11 = v8298;

    // 0x14014bc09: mov r11, qword ptr [rbp - 0x118]
    r11 = v4496;

    // 0x14014bc10: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4392;

    // 0x14014bc17: sub rcx, r11
    rcx = t47;

    // 0x14014bc1a: or rdi, rdx
    rdi = v8262;

    // 0x14014bc21: mov rdx, rbx
    rdx = v8098;

    // 0x14014bc24: or rdx, r9
    rdx = v7995;

    // 0x14014bc2b: mov r12, r9
    r12 = v7995;

    // 0x14014bc3c: or rax, rdi
    rax = v8383;

    // 0x14014bc43: mov esi, r14d
    rsi = t48;

    // 0x14014bc4b: and esi, edi
    rsi = t49;

    // 0x14014bc53: mov ecx, r14d
    rcx = t50;

    // 0x14014bc56: and ecx, r8d
    rcx = t51;

    // 0x14014bc59: add ecx, ecx
    rcx = t52;

    // 0x14014bc5b: add r8d, r14d
    r8 = t53;

    // 0x14014bc5e: and r8d, edi
    r8 = t54;

    // 0x14014bc61: neg ecx
    rcx = t55;

    // 0x14014bc63: lea edx, [r14 + rcx]
    rdx = t56;

    // 0x14014bc67: add edx, 0x16d813
    rdx = t57;

    // 0x14014bc6d: and edx, edi
    rdx = t58;

    // 0x14014bc6f: mov rcx, r14
    rcx = v7983;

    // 0x14014bc72: shr rcx, 0x17
    rcx = t59;

    // 0x14014bc76: mov r15d, ecx
    r15 = t60;

    // 0x14014bc79: and r15d, edi
    r15 = t61;

    // 0x14014bc82: mov rdi, r14
    rdi = v7983;

    // 0x14014bc85: shr rdi, 0x16
    rdi = t62;

    // 0x14014bc89: and edi, 0x11c784
    rdi = t63;

    // 0x14014bc94: seta bl
    rbx = t64;

    // 0x14014bc9a: adc ecx, 0x48e3c2
    rcx = t65;

    // 0x14014bca0: mov esi, ecx
    rsi = t65;

    // 0x14014bca2: sub esi, edi
    rsi = t66;

    // 0x14014bca4: sub esi, ebx
    rsi = t67;

    // 0x14014bca6: mov r8d, esi
    r8 = t67;

    // 0x14014bca9: shl rsi, 0x17
    rsi = t68;

    // 0x14014bcad: or rdx, rsi
    rdx = t69;

    // 0x14014bcb0: and r8d, r10d
    r8 = t70;

    // 0x14014bcb3: mov rsi, r14
    rsi = v7983;

    // 0x14014bcb6: shr rsi, 0x2e
    rsi = t71;

    // 0x14014bcba: mov r9, r14
    r9 = v7983;

    // 0x14014bcbd: shr r9, 0x2d
    r9 = t72;

    // 0x14014bcc1: and r9d, 0x10587
    r9 = t73;

    // 0x14014bcc8: and ecx, r10d
    rcx = t74;

    // 0x14014bcce: or edi, ebx
    rdi = t75;

    // 0x14014bcd0: sete r10b
    r10 = t76;

    // 0x14014bcd4: and r10d, ebx
    r10 = t77;

    // 0x14014bcdc: seta dil
    rdi = t78;

    // 0x14014bce0: or edi, r10d
    rdi = t79;

    // 0x14014bce3: add edi, r9d
    rdi = t80;

    // 0x14014bce9: adc esi, 0
    rsi = t81;

    // 0x14014bcec: sub esi, edi
    rsi = t82;

    // 0x14014bcee: add esi, 0x82c3
    rsi = t83;

    // 0x14014bcf4: shl rsi, 0x2e
    rsi = t84;

    // 0x14014bd02: and rdx, r15
    rdx = t85;

    // 0x14014bd05: sub rdx, r11
    rdx = t86;

    // 0x14014bd08: add rdx, rsi
    rdx = t87;

    // 0x14014bd12: sub rdx, rax
    rdx = v8807;

    // 0x14014bd15: add rax, r11
    rax = v8371;

    // 0x14014bd18: mov r15, qword ptr [rbp - 0x10]
    r15 = v8314;

    // 0x14014bd20: add rdx, rax
    rdx = v8834;

    // 0x14014bd37: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4405;

    // 0x14014bd4f: add rsi, rcx
    rsi = v8876;

    // 0x14014bd63: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4418;

    // 0x14014bd6a: sub rbx, rax
    rbx = t88;

    // 0x14014bd77: add rbx, r8
    rbx = t89;

    // 0x14014bd7a: mov rsi, r12
    rsi = v8421;

    // 0x14014bd8e: add rax, rsi
    rax = v8921;

    // 0x14014bda6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2794;

    // 0x14014bdad: mov rdi, rcx
    rdi = v8993;

    // 0x14014bdb3: sub rdi, rdx
    rdi = v8997;

    // 0x14014bdc0: mov r11, rcx
    r11 = v8993;

    // 0x14014bdc3: mov r12, rcx
    r12 = v8993;

    // 0x14014bdc6: xor r11, r10
    r11 = v9013;

    // 0x14014bdcd: mov rcx, r11
    rcx = v9026;

    // 0x14014bdd4: mov r9, r11
    r9 = v9026;

    // 0x14014bdf2: mov r10, r12
    r10 = v9017;

    // 0x14014bdf5: xor r10, r8
    r10 = v9074;

    // 0x14014bdfc: mov rcx, r10
    rcx = v9085;

    // 0x14014be03: mov r11, r10
    r11 = v9085;

    // 0x14014be3a: sub r8, rdx
    r8 = v9151;

    // 0x14014be3d: sub r8, rdi
    r8 = v9159;

    // 0x14014be4d: add rsi, rdx
    rsi = v8989;

    // 0x14014be50: sub rbx, rsi
    rbx = v8940;

    // 0x14014be53: add rdx, rax
    rdx = v8963;

    // 0x14014be56: sub rbx, rdi
    rbx = v9193;

    // 0x14014be59: add rdx, rdi
    rdx = v9201;

    // 0x14014be61: sub rbx, rcx
    rbx = v9209;

    // 0x14014be64: add rdx, rcx
    rdx = v9217;

    // 0x14014be74: mov rax, r15
    rax = v8842;

    // 0x14014be77: or rax, qword ptr [rbp - 0x28]
    rax = v7462;

    // 0x14014be86: add rcx, rbx
    rcx = v9247;

    // 0x14014be90: mov rax, r14
    rax = v7983;

    // 0x14014be93: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4431;

    // 0x14014be9a: sub rax, rcx
    rax = t90;

    // 0x14014bea1: add rax, rcx
    rax = v9300;

    // 0x14014beab: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5900;

    // 0x14014beb1: mov r15, qword ptr [rbp - 0x120]
    r15 = v4509;

    // 0x14014beb8: or eax, r15d
    rax = t91;

    // 0x14014bebb: lea edi, [rbx + r15]
    rdi = t92;

    // 0x14014bec5: mov r13d, edi
    r13 = t92;

    // 0x14014becb: mov ecx, r15d
    rcx = t93;

    // 0x14014bed3: and ecx, eax
    rcx = t94;

    // 0x14014bed5: mov edx, edi
    rdx = t92;

    // 0x14014bed7: and edx, eax
    rdx = t95;

    // 0x14014bee5: mov rdi, rbx
    rdi = v9333;

    // 0x14014beec: mov rax, r15
    rax = v9337;

    // 0x14014beef: shr rax, 0x17
    rax = t96;

    // 0x14014bef3: mov r9d, eax
    r9 = t97;

    // 0x14014bef6: and r9d, r12d
    r9 = t98;

    // 0x14014bef9: lea r8d, [rdi + rax]
    r8 = t99;

    // 0x14014befd: or eax, edi
    rax = t100;

    // 0x14014bf0c: seta cl
    rcx = t101;

    // 0x14014bf0f: add r8d, esi
    r8 = t99;

    // 0x14014bf12: mov r10d, r8d
    r10 = t99;

    // 0x14014bf15: and r10d, r12d
    r10 = t102;

    // 0x14014bf1b: sub r8d, ecx
    r8 = t103;

    // 0x14014bf1e: and r12d, r8d
    r12 = t104;

    // 0x14014bf21: shl r8, 0x17
    r8 = t105;

    // 0x14014bf25: or r11, r8
    r11 = v9518;

    // 0x14014bf2c: mov rdx, r15
    rdx = v9337;

    // 0x14014bf2f: shr rdx, 0x2e
    rdx = t106;

    // 0x14014bf3d: or r8d, edx
    r8 = t107;

    // 0x14014bf6e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v6067;

    // 0x14014bf80: seta sil
    rsi = t108;

    // 0x14014bf8e: mov r10, qword ptr [rbp - 0x190]
    r10 = v6260;

    // 0x14014bf95: mov r14, qword ptr [rbp - 0x188]
    r14 = v6384;

    // 0x14014bfa0: add eax, ecx
    rax = t109;

    // 0x14014bfa2: neg eax
    rax = t110;

    // 0x14014bfab: sete dil
    rdi = t111;

    // 0x14014bfaf: and edi, ecx
    rdi = t112;

    // 0x14014bfb1: or edi, esi
    rdi = t113;

    // 0x14014bfb3: add edi, r8d
    rdi = t114;

    // 0x14014bfb6: add edx, ebx
    rdx = t115;

    // 0x14014bfb8: add edx, r9d
    rdx = t115;

    // 0x14014bfbb: sub edx, edi
    rdx = t116;

    // 0x14014bfbd: shl rdx, 0x2e
    rdx = t117;

    // 0x14014bfcb: and r11, rax
    r11 = t118;

    // 0x14014bfce: or r11, rdx
    r11 = t119;

    // 0x14014bfd1: mov r12, qword ptr [rbp - 0x128]
    r12 = v4444;

    // 0x14014bfd8: sub r12, r11
    r12 = t120;

    // 0x14014bfe7: add r11, r12
    r11 = v9776;

    // 0x14014bfef: mov rcx, r15
    rcx = v9337;

    // 0x14014bff2: mov esi, ecx
    rsi = t121;

    // 0x14014bff4: and esi, edx
    rsi = t122;

    // 0x14014bff6: mov ebx, dword ptr [rbp - 0x12c]
    rbx = t92;

    // 0x14014bffc: and ebx, edx
    rbx = t123;

    // 0x14014c001: mov r14, qword ptr [rbp - 0x18]
    r14 = v5900;

    // 0x14014c005: mov r15, r14
    r15 = v9848;

    // 0x14014c00c: mov rax, rcx
    rax = v9818;

    // 0x14014c00f: shr rax, 0x1b
    rax = t124;

    // 0x14014c013: mov r9d, eax
    r9 = t125;

    // 0x14014c016: and r9d, edx
    r9 = t126;

    // 0x14014c019: lea edi, [r15 + rax]
    rdi = t127;

    // 0x14014c01d: or eax, r15d
    rax = t128;

    // 0x14014c025: seta r8b
    r8 = t129;

    // 0x14014c02f: seta r10b
    r10 = t130;

    // 0x14014c033: add edi, r8d
    rdi = t131;

    // 0x14014c036: mov esi, edi
    rsi = t131;

    // 0x14014c038: and esi, edx
    rsi = t132;

    // 0x14014c03a: sub edi, eax
    rdi = t133;

    // 0x14014c03c: sub edi, r10d
    rdi = t134;

    // 0x14014c03f: and edx, edi
    rdx = t135;

    // 0x14014c041: shl rdi, 0x1b
    rdi = t136;

    // 0x14014c045: or r13, rdi
    r13 = v9969;

    // 0x14014c048: mov rdi, rcx
    rdi = v9818;

    // 0x14014c04b: shr rdi, 0x36
    rdi = t137;

    // 0x14014c04f: mov rbx, r14
    rbx = v9848;

    // 0x14014c059: or r14d, edi
    r14 = t138;

    // 0x14014c061: seta cl
    rcx = t139;

    // 0x14014c064: add r15d, r8d
    r15 = t140;

    // 0x14014c071: sete r9b
    r9 = t141;

    // 0x14014c075: and r9d, r8d
    r9 = t142;

    // 0x14014c078: or r9d, ecx
    r9 = t143;

    // 0x14014c07f: mov r15, qword ptr [rbp - 0x158]
    r15 = v2673;

    // 0x14014c086: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7881;

    // 0x14014c08d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8336;

    // 0x14014c098: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8848;

    // 0x14014c0a3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8900;

    // 0x14014c0ab: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9279;

    // 0x14014c0b6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9314;

    // 0x14014c0c4: seta cl
    rcx = t144;

    // 0x14014c0c7: add eax, r10d
    rax = t145;

    // 0x14014c0ca: neg eax
    rax = t146;

    // 0x14014c0d3: sete dl
    rdx = t147;

    // 0x14014c0d6: and edx, r10d
    rdx = t148;

    // 0x14014c0d9: or edx, ecx
    rdx = t149;

    // 0x14014c0db: add edx, r14d
    rdx = t150;

    // 0x14014c0de: add ebx, edi
    rbx = t151;

    // 0x14014c0e0: add ebx, r9d
    rbx = t152;

    // 0x14014c0e3: sub ebx, edx
    rbx = t153;

    // 0x14014c0ef: and rax, r13
    rax = t154;

    // 0x14014c0f2: shl rbx, 0x36
    rbx = t155;

    // 0x14014c0f6: sub rax, r11
    rax = t156;

    // 0x14014c0f9: add rax, rbx
    rax = t157;

    // 0x14014c0fc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6896;

    // 0x14014c104: add r12, rax
    r12 = v10286;

    // 0x14014c107: mov r8, qword ptr [rbp - 0x128]
    r8 = v9785;

    // 0x14014c10e: sub r8, r12
    r8 = v10298;

    // 0x14014c111: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9532;

    // 0x14014c124: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5900;

    // 0x14014c139: sub rdx, r11
    rdx = t158;

    // 0x14014c13c: add rdx, rcx
    rdx = v10361;

    // 0x14014c13f: lea rcx, [r11 + rax]
    rcx = v9808;

    // 0x14014c143: sub rdx, rax
    rdx = v10369;

    // 0x14014c146: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8383;

    // 0x14014c14a: mov rax, r8
    rax = v10300;

    // 0x14014c151: add rcx, rax
    rcx = v10377;

    // 0x14014c154: sub rdx, rax
    rdx = v10379;

    // 0x14014c157: mov r9, qword ptr [rbp - 0x10]
    r9 = v8314;

    // 0x14014c15f: add rdx, rcx
    rdx = v10395;

    // 0x14014c17c: mov r8, qword ptr [rbp - 0x140]
    r8 = v3192;

    // 0x14014c193: mov rax, qword ptr [rbp - 0x108]
    rax = v4978;

    // 0x14014c1a5: mov rcx, rax
    rcx = v10482;

    // 0x14014c1ab: or rax, rcx
    rax = v10489;

    // 0x14014c1ae: mov rcx, rdi
    rcx = v10387;

    // 0x14014c1b1: mov r11, rsi
    r11 = v10284;

    // 0x14014c1b4: or rcx, rsi
    rcx = v10284;

    // 0x14014c1b7: or rcx, qword ptr [rbp - 0x198]
    rcx = v5010;

    // 0x14014c1be: or rcx, qword ptr [rbp - 0x100]
    rcx = v5762;

    // 0x14014c1c5: mov r13, qword ptr [rbp - 0x68]
    r13 = v6768;

    // 0x14014c1c9: or rcx, r13
    rcx = v10525;

    // 0x14014c1cc: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2794;

    // 0x14014c1da: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3897;

    // 0x14014c1e4: add rax, rdx
    rax = v10493;

    // 0x14014c1e7: sub rcx, rdx
    rcx = v10550;

    // 0x14014c1ee: add rcx, rax
    rcx = v10558;

    // 0x14014c205: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4457;

    // 0x14014c20c: sub rax, rdx
    rax = t159;

    // 0x14014c219: add rcx, rax
    rcx = t160;

    // 0x14014c220: add rcx, rdx
    rcx = v10606;

    // 0x14014c237: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4470;

    // 0x14014c23e: sub rdx, rcx
    rdx = t161;

    // 0x14014c24b: add rax, rdx
    rax = t162;

    // 0x14014c24e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8403;

    // 0x14014c256: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3424;

    // 0x14014c260: sub rdx, rdi
    rdx = v10686;

    // 0x14014c263: mov rsi, rdx
    rsi = v10694;

    // 0x14014c277: mov r12, qword ptr [rbp - 0x50]
    r12 = v7215;

    // 0x14014c27b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9257;

    // 0x14014c282: or rsi, r12
    rsi = v10718;

    // 0x14014c285: sub rax, rdi
    rax = v10670;

    // 0x14014c288: sub rax, rdx
    rax = v10729;

    // 0x14014c28f: add rdi, rcx
    rdi = v10651;

    // 0x14014c292: add rdi, rdx
    rdi = v10749;

    // 0x14014c2a2: add rcx, rax
    rcx = v10767;

    // 0x14014c2ac: mov rax, qword ptr [rbp - 0xc8]
    rax = v8807;

    // 0x14014c2b7: add rax, qword ptr [rbp - 0x118]
    rax = v4496;

    // 0x14014c2be: mov rdx, rax
    rdx = v10800;

    // 0x14014c2ce: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4509;

    // 0x14014c2d5: sub rax, rdi
    rax = t163;

    // 0x14014c2e2: add rsi, rax
    rsi = t164;

    // 0x14014c2e9: add rsi, rdi
    rsi = v10819;

    // 0x14014c2f6: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v4535;

    // 0x14014c2fd: sub r9, rdi
    r9 = v10855;

    // 0x14014c305: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v4522;

    // 0x14014c30c: sbb r10, r8
    r10 = v10867;

    // 0x14014c316: mov al, byte ptr [rbp - 1]
    rax = t165;

    // 0x14014c319: and al, byte ptr [rbp - 0x78]
    rax = t166;

    // 0x14014c31c: and al, byte ptr [rbp - 2]
    rax = t167;

    // 0x14014c31f: movzx eax, al
    rax = t168;

    // 0x14014c33a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7521;

    // 0x14014c34c: or rdx, rax
    rdx = v10946;

    // 0x14014c34f: mov r14, qword ptr [rbp - 0x28]
    r14 = v7462;

    // 0x14014c353: or rcx, r14
    rcx = v10960;

    // 0x14014c356: or rcx, rdx
    rcx = v10953;

    // 0x14014c359: mov rax, rcx
    rax = v10969;

    // 0x14014c363: or rcx, rdx
    rcx = v10983;

    // 0x14014c366: add rax, rdi
    rax = v10853;

    // 0x14014c381: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4548;

    // 0x14014c388: mov r8, qword ptr [rbp - 0x90]
    r8 = v9643;

    // 0x14014c38f: sub rsi, r8
    rsi = v11043;

    // 0x14014c3b2: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4938;

    // 0x14014c3b9: sub rdi, r8
    rdi = v11071;

    // 0x14014c3bc: sub rdi, r13
    rdi = v11073;

    // 0x14014c3bf: mov r10, qword ptr [rbp - 0x20]
    r10 = v5976;

    // 0x14014c3c7: add rdi, r13
    rdi = v11067;

    // 0x14014c3ca: add r8, rdi
    r8 = v11095;

    // 0x14014c3cd: sub rsi, rdi
    rsi = v11047;

    // 0x14014c3d3: mov rdx, rdi
    rdx = v11119;

    // 0x14014c3da: sub rsi, rdx
    rsi = v11111;

    // 0x14014c3e2: add r8, rdx
    r8 = v11129;

    // 0x14014c3e5: sub rdi, rdx
    rdi = v11119;

    // 0x14014c3e8: add r8, rsi
    r8 = v11141;

    // 0x14014c3eb: sub rdi, rsi
    rdi = v11153;

    // 0x14014c3f3: add rdi, r8
    rdi = v11161;

    // 0x14014c418: mov r8, qword ptr [rbp - 0x178]
    r8 = v4366;

    // 0x14014c433: sub r8, rsi
    r8 = v11212;

    // 0x14014c444: sub r8, rdx
    r8 = v11252;

    // 0x14014c454: add rdx, rsi
    rdx = v11222;

    // 0x14014c461: add rsi, rdx
    rsi = v11290;

    // 0x14014c468: add rsi, r9
    rsi = v11292;

    // 0x14014c48a: lea rsi, [rcx + rdx]
    rsi = v11342;

    // 0x14014c492: sub rcx, rsi
    rcx = v11063;

    // 0x14014c49f: add rdi, rcx
    rdi = v11358;

    // 0x14014c4a6: sub rcx, rdi
    rcx = v11350;

    // 0x14014c4a9: add rdx, rcx
    rdx = v11342;

    // 0x14014c4b0: sub rcx, rdx
    rcx = v11372;

    // 0x14014c4bd: add r8, rcx
    r8 = v11400;

    // 0x14014c4c4: sub rcx, r8
    rcx = v11392;

    // 0x14014c4d1: add r9, rcx
    r9 = v11422;

    // 0x14014c4d8: sub rcx, r9
    rcx = v11414;

    // 0x14014c4e5: add r10, rcx
    r10 = v11444;

    // 0x14014c4f0: add rax, qword ptr [rbp - 0x150]
    rax = v2792;

    // 0x14014c4f7: add rax, rsi
    rax = v11458;

    // 0x14014c4fa: add rax, rdi
    rax = v11466;

    // 0x14014c4fd: add rax, rdx
    rax = v11474;

    // 0x14014c500: add rax, r8
    rax = v11482;

    // 0x14014c503: add rax, r9
    rax = v11490;

    // 0x14014c506: add rax, r10
    rax = v11498;

    // 0x14014c51a: mov r12, r15
    r12 = v10084;

    // 0x14014c524: pop rbp
    rbp = v2057;

    // 0x1403c509e: mov rsp, r12
    rsp = v11532;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10099;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10112;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10125;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10138;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10151;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10417;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10578;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10630;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10775;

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
    rbx = v10808;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10843;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11181;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11566;

    // 0x14014ff7b: mov rax, rcx
    rax = v11560;

    // 0x14014ff88: mov r10, rsi
    r10 = v11694;

    // 0x14014ff8b: imul r10, r8
    r10 = t169;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11702;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t170;

    // 0x14014ff96: mov rcx, r10
    rcx = v11702;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t171;

    // 0x14014ff9d: shr rbx, cl
    rbx = t172;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11616;

    // 0x14014ffa3: xor rbx, r10
    rbx = t173;

    // 0x14014ffa6: imul rbx, r8
    rbx = t174;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t175;

    // 0x14014ffb1: or rax, r9
    rax = v11590;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t176;

    // 0x14014ffc9: neg rcx
    rcx = t177;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t178;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t179;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t180;

    // 0x14014fff8: imul rdx, rbx
    rdx = t181;

    // 0x140150003: sub r9, rdx
    r9 = t182;

    // 0x140150006: mov rdx, rax
    rdx = v11758;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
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
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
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

    // 0x14042b397: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140109bf7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140109c08: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14014a9b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14014aa7e: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x14014aaa7: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x43;
    *(uint8_t*)0x7fff001fedbe = 0xa;
    *(uint8_t*)0x7fff001fedbd = 0xb;
    *(uint8_t*)0x7fff001fedbc = 0x34;
    *(uint8_t*)0x7fff001fedbb = 0xa0;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0x85;
    *(uint64_t*)0x7fff001fedb8 = v2940;

    // 0x14014aac3: mov dword ptr [rbp - 0x134], edx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint32_t*)0x7fff001fecfc = 0x1;

    // 0x14014aaff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014ab09: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v2819;

    // 0x14014ab18: mov dword ptr [rbp - 0x130], edx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x1;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x14014ab2a: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3159;

    // 0x14014ab3d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xb031fac39c271d50;

    // 0x14014ab47: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3202;

    // 0x14014ab57: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xfa34cbeb145f7d54;

    // 0x14014ab5e: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3234;

    // 0x14014ab6f: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xfa34cbeb145f7d53;

    // 0x14014ab8b: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x14014aba4: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v3331;

    // 0x14014abc3: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3361;

    // 0x14014abec: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x72;
    *(uint8_t*)0x7fff001fec7e = 0xdd;
    *(uint8_t*)0x7fff001fec7d = 0xd1;
    *(uint8_t*)0x7fff001fec7c = 0x26;
    *(uint8_t*)0x7fff001fec7b = 0x22;
    *(uint8_t*)0x7fff001fec7a = 0xd4;
    *(uint8_t*)0x7fff001fec79 = 0x64;
    *(uint64_t*)0x7fff001fec78 = v3424;

    // 0x14014abf9: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v3451;

    // 0x14014ac10: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v3359;

    // 0x14014ac2a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3510;

    // 0x14014ac4b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3548;

    // 0x14014ac6c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3586;

    // 0x14014ac8d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3624;

    // 0x14014acae: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3662;

    // 0x14014accf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3700;

    // 0x14014acf0: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3738;

    // 0x14014ad11: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3776;

    // 0x14014ad2f: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3806;

    // 0x14014ad7c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xab;
    *(uint8_t*)0x7fff001fecc6 = 0xd0;
    *(uint8_t*)0x7fff001fecc5 = 0xe8;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0xc2;
    *(uint8_t*)0x7fff001fecc2 = 0x58;
    *(uint8_t*)0x7fff001fecc1 = 0x30;
    *(uint64_t*)0x7fff001fecc0 = v3897;

    // 0x14014ad90: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3918;

    // 0x14014adaa: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3948;

    // 0x14014adb1: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x14014ae04: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4049;

    // 0x14014ae30: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4101;

    // 0x14014ae3c: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4118;

    // 0x14014ae48: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4135;

    // 0x14014ae54: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4152;

    // 0x14014ae60: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4169;

    // 0x14014ae6c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4186;

    // 0x14014ae78: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4203;

    // 0x14014ae84: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4220;

    // 0x14014aeaa: cmp r11, rcx
    *(bytes<0>*)<sym> = v4035;

    // 0x14014aee9: cmp r8, rcx
    *(bytes<0>*)<sym> = v4252;

    // 0x14014aef9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x19;
    *(uint8_t*)0x7fff001fecbe = 0x63;
    *(uint8_t*)0x7fff001fecbd = 0x33;
    *(uint8_t*)0x7fff001fecbc = 0x21;
    *(uint8_t*)0x7fff001fecbb = 0xe;
    *(uint8_t*)0x7fff001fecba = 0xec;
    *(uint8_t*)0x7fff001fecb9 = 0xa6;
    *(uint64_t*)0x7fff001fecb8 = v4366;

    // 0x14014af04: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t267;
    *(uint8_t*)0x7fff001fed96 = t268;
    *(uint8_t*)0x7fff001fed95 = t269;
    *(uint8_t*)0x7fff001fed94 = t270;
    *(uint8_t*)0x7fff001fed93 = t271;
    *(uint8_t*)0x7fff001fed92 = t272;
    *(uint8_t*)0x7fff001fed91 = t273;
    *(uint64_t*)0x7fff001fed90 = v4379;

    // 0x14014af0f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t274;
    *(uint8_t*)0x7fff001fed56 = t275;
    *(uint8_t*)0x7fff001fed55 = t276;
    *(uint8_t*)0x7fff001fed54 = t277;
    *(uint8_t*)0x7fff001fed53 = t278;
    *(uint8_t*)0x7fff001fed52 = t279;
    *(uint8_t*)0x7fff001fed51 = t280;
    *(uint64_t*)0x7fff001fed50 = v4392;

    // 0x14014af1a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4405;

    // 0x14014af22: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t281;
    *(uint8_t*)0x7fff001fedae = t282;
    *(uint8_t*)0x7fff001fedad = t283;
    *(uint8_t*)0x7fff001fedac = t284;
    *(uint8_t*)0x7fff001fedab = t285;
    *(uint8_t*)0x7fff001fedaa = t286;
    *(uint8_t*)0x7fff001feda9 = t287;
    *(uint64_t*)0x7fff001feda8 = v4418;

    // 0x14014af30: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t288;
    *(uint8_t*)0x7fff001feda6 = t289;
    *(uint8_t*)0x7fff001feda5 = t290;
    *(uint8_t*)0x7fff001feda4 = t291;
    *(uint8_t*)0x7fff001feda3 = t292;
    *(uint8_t*)0x7fff001feda2 = t293;
    *(uint8_t*)0x7fff001feda1 = t294;
    *(uint64_t*)0x7fff001feda0 = v4431;

    // 0x14014af3e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t295;
    *(uint8_t*)0x7fff001fed0e = t296;
    *(uint8_t*)0x7fff001fed0d = t297;
    *(uint8_t*)0x7fff001fed0c = t298;
    *(uint8_t*)0x7fff001fed0b = t299;
    *(uint8_t*)0x7fff001fed0a = t300;
    *(uint8_t*)0x7fff001fed09 = t301;
    *(uint64_t*)0x7fff001fed08 = v4444;

    // 0x14014af4c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t302;
    *(uint8_t*)0x7fff001fecd6 = t303;
    *(uint8_t*)0x7fff001fecd5 = t304;
    *(uint8_t*)0x7fff001fecd4 = t305;
    *(uint8_t*)0x7fff001fecd3 = t306;
    *(uint8_t*)0x7fff001fecd2 = t307;
    *(uint8_t*)0x7fff001fecd1 = t308;
    *(uint64_t*)0x7fff001fecd0 = v4457;

    // 0x14014af5a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t309;
    *(uint8_t*)0x7fff001fecce = t310;
    *(uint8_t*)0x7fff001feccd = t311;
    *(uint8_t*)0x7fff001feccc = t312;
    *(uint8_t*)0x7fff001feccb = t313;
    *(uint8_t*)0x7fff001fecca = t314;
    *(uint8_t*)0x7fff001fecc9 = t315;
    *(uint64_t*)0x7fff001fecc8 = v4470;

    // 0x14014af68: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t316;
    *(uint8_t*)0x7fff001fed46 = t317;
    *(uint8_t*)0x7fff001fed45 = t318;
    *(uint8_t*)0x7fff001fed44 = t319;
    *(uint8_t*)0x7fff001fed43 = t320;
    *(uint8_t*)0x7fff001fed42 = t321;
    *(uint8_t*)0x7fff001fed41 = t322;
    *(uint64_t*)0x7fff001fed40 = v4483;

    // 0x14014af76: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t323;
    *(uint8_t*)0x7fff001fed1e = t324;
    *(uint8_t*)0x7fff001fed1d = t325;
    *(uint8_t*)0x7fff001fed1c = t326;
    *(uint8_t*)0x7fff001fed1b = t327;
    *(uint8_t*)0x7fff001fed1a = t328;
    *(uint8_t*)0x7fff001fed19 = t329;
    *(uint64_t*)0x7fff001fed18 = v4496;

    // 0x14014af84: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t330;
    *(uint8_t*)0x7fff001fed16 = t331;
    *(uint8_t*)0x7fff001fed15 = t332;
    *(uint8_t*)0x7fff001fed14 = t333;
    *(uint8_t*)0x7fff001fed13 = t334;
    *(uint8_t*)0x7fff001fed12 = t335;
    *(uint8_t*)0x7fff001fed11 = t336;
    *(uint64_t*)0x7fff001fed10 = v4509;

    // 0x14014af92: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4522;

    // 0x14014afa0: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4535;

    // 0x14014afae: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t337;
    *(uint8_t*)0x7fff001fec86 = t338;
    *(uint8_t*)0x7fff001fec85 = t339;
    *(uint8_t*)0x7fff001fec84 = t340;
    *(uint8_t*)0x7fff001fec83 = t341;
    *(uint8_t*)0x7fff001fec82 = t342;
    *(uint8_t*)0x7fff001fec81 = t343;
    *(uint64_t*)0x7fff001fec80 = v4548;

    // 0x14014afd2: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4569;

    // 0x14014b042: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x80d5d94a7693efb5;

    // 0x14014b086: movdqu xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x14014b0a0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2b4c7bdc99ca6fe5;

    // 0x14014b0eb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4c9c3c13a49c651a;

    // 0x14014b0f4: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4893;

    // 0x14014b12f: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xb3;
    *(uint8_t*)0x7fff001fed26 = 0x38;
    *(uint8_t*)0x7fff001fed25 = 0x3b;
    *(uint8_t*)0x7fff001fed24 = 0x35;
    *(uint8_t*)0x7fff001fed23 = 0xd0;
    *(uint8_t*)0x7fff001fed22 = 0x3d;
    *(uint8_t*)0x7fff001fed21 = 0xe1;
    *(uint64_t*)0x7fff001fed20 = v4938;

    // 0x14014b15a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x42;
    *(uint64_t*)0x7fff001fed28 = v4978;

    // 0x14014b171: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5010;

    // 0x14014b19e: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014b1d0: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014b1da: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014b264: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1708adf6ab21dab7;

    // 0x14014b279: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t344;
    *(uint8_t*)0x7fff001fec66 = t345;
    *(uint8_t*)0x7fff001fec65 = t346;
    *(uint8_t*)0x7fff001fec64 = t347;
    *(uint8_t*)0x7fff001fec63 = t348;
    *(uint8_t*)0x7fff001fec62 = t349;
    *(uint8_t*)0x7fff001fec61 = t350;
    *(uint64_t*)0x7fff001fec60 = v5378;

    // 0x14014b288: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t351;
    *(uint8_t*)0x7fff001fec66 = t352;
    *(uint8_t*)0x7fff001fec65 = t353;
    *(uint8_t*)0x7fff001fec64 = t354;
    *(uint8_t*)0x7fff001fec63 = t355;
    *(uint8_t*)0x7fff001fec62 = t356;
    *(uint8_t*)0x7fff001fec61 = t357;
    *(uint64_t*)0x7fff001fec60 = v5395;

    // 0x14014b297: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t358;
    *(uint8_t*)0x7fff001fec66 = t359;
    *(uint8_t*)0x7fff001fec65 = t360;
    *(uint8_t*)0x7fff001fec64 = t361;
    *(uint8_t*)0x7fff001fec63 = t362;
    *(uint8_t*)0x7fff001fec62 = t363;
    *(uint8_t*)0x7fff001fec61 = t364;
    *(uint64_t*)0x7fff001fec60 = v5410;

    // 0x14014b2a3: mov qword ptr [rdx + r10], rcx
    *(uint64_t*)0x7fff001fec60 = v5425;

    // 0x14014b2b2: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t365;
    *(uint8_t*)0x7fff001fec66 = t366;
    *(uint8_t*)0x7fff001fec65 = t367;
    *(uint8_t*)0x7fff001fec64 = t368;
    *(uint8_t*)0x7fff001fec63 = t369;
    *(uint8_t*)0x7fff001fec62 = t370;
    *(uint8_t*)0x7fff001fec61 = t371;
    *(uint64_t*)0x7fff001fec60 = v5440;

    // 0x14014b2ba: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5455;

    // 0x14014b2f1: mov qword ptr [r11 + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t372;
    *(uint8_t*)0x7fff001fec66 = t373;
    *(uint8_t*)0x7fff001fec65 = t374;
    *(uint8_t*)0x7fff001fec64 = t375;
    *(uint8_t*)0x7fff001fec63 = t376;
    *(uint8_t*)0x7fff001fec62 = t377;
    *(uint8_t*)0x7fff001fec61 = t378;
    *(uint64_t*)0x7fff001fec60 = v5508;

    // 0x14014b300: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001fec67 = t379;
    *(uint8_t*)0x7fff001fec66 = t380;
    *(uint8_t*)0x7fff001fec65 = t381;
    *(uint8_t*)0x7fff001fec64 = t382;
    *(uint8_t*)0x7fff001fec63 = t383;
    *(uint8_t*)0x7fff001fec62 = t384;
    *(uint8_t*)0x7fff001fec61 = t385;
    *(uint64_t*)0x7fff001fec60 = v5525;

    // 0x14014b318: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x25b4808ae372e50d;

    // 0x14014b326: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t386;
    *(uint8_t*)0x7fff001fec66 = t387;
    *(uint8_t*)0x7fff001fec65 = t388;
    *(uint8_t*)0x7fff001fec64 = t389;
    *(uint8_t*)0x7fff001fec63 = t390;
    *(uint8_t*)0x7fff001fec62 = t391;
    *(uint8_t*)0x7fff001fec61 = t392;
    *(uint64_t*)0x7fff001fec60 = v5566;

    // 0x14014b35b: mov qword ptr [r13 + r10], rcx
    *(uint64_t*)0x7fff001fec60 = v5625;

    // 0x14014b367: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = 0xab;
    *(uint8_t*)0x7fff001fec66 = 0xd0;
    *(uint8_t*)0x7fff001fec65 = 0xe8;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0xc2;
    *(uint8_t*)0x7fff001fec62 = 0x58;
    *(uint8_t*)0x7fff001fec61 = 0x30;
    *(uint64_t*)0x7fff001fec60 = v5638;

    // 0x14014b387: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7781c1fd4c0f885f;

    // 0x14014b38f: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14014b3d1: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x14014b3d9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5762;

    // 0x14014b4ee: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xec;
    *(uint8_t*)0x7fff001fed66 = 0xdc;
    *(uint8_t*)0x7fff001fed65 = 0x27;
    *(uint8_t*)0x7fff001fed64 = 0x8f;
    *(uint8_t*)0x7fff001fed63 = 0xa2;
    *(uint8_t*)0x7fff001fed62 = 0xd;
    *(uint8_t*)0x7fff001fed61 = 0xf2;
    *(uint64_t*)0x7fff001fed60 = v6067;

    // 0x14014b54e: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5976;

    // 0x14014b594: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x12;
    *(uint8_t*)0x7fff001feca6 = 0x9a;
    *(uint8_t*)0x7fff001feca5 = 0xd3;
    *(uint8_t*)0x7fff001feca4 = 0xe6;
    *(uint8_t*)0x7fff001feca3 = 0x94;
    *(uint8_t*)0x7fff001feca2 = 0x24;
    *(uint8_t*)0x7fff001feca1 = 0xb7;
    *(uint64_t*)0x7fff001feca0 = v6260;

    // 0x14014b603: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x14;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v6384;

    // 0x14014b6ae: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5900;

    // 0x14014b6e4: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x74;
    *(uint8_t*)0x7fff001fed3e = 0xdd;
    *(uint8_t*)0x7fff001fed3d = 0x21;
    *(uint8_t*)0x7fff001fed3c = 0xd7;
    *(uint8_t*)0x7fff001fed3b = 0x51;
    *(uint8_t*)0x7fff001fed3a = 0x7e;
    *(uint8_t*)0x7fff001fed39 = 0x92;
    *(uint64_t*)0x7fff001fed38 = v6652;

    // 0x14014b73a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4808ff9175e991aa;

    // 0x14014b747: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6768;

    // 0x14014b79a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xc5;
    *(uint8_t*)0x7fff001fed4e = 0xf1;
    *(uint8_t*)0x7fff001fed4d = 0x78;
    *(uint8_t*)0x7fff001fed4c = 0xbb;
    *(uint8_t*)0x7fff001fed4b = 0x50;
    *(uint8_t*)0x7fff001fed4a = 0xf1;
    *(uint8_t*)0x7fff001fed49 = 0x96;
    *(uint64_t*)0x7fff001fed48 = v6865;

    // 0x14014b7a1: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x41;
    *(uint8_t*)0x7fff001fecf6 = 0x39;
    *(uint8_t*)0x7fff001fecf5 = 0xe2;
    *(uint8_t*)0x7fff001fecf4 = 0x3a;
    *(uint8_t*)0x7fff001fecf3 = 0xba;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0x3a;
    *(uint64_t*)0x7fff001fecf0 = v3192;

    // 0x14014b7ae: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6896;

    // 0x14014b8c0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7215;

    // 0x14014b8ff: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x82;
    *(uint8_t*)0x7fff001fed5e = 0x8f;
    *(uint8_t*)0x7fff001fed5d = 0xf0;
    *(uint8_t*)0x7fff001fed5c = 0xed;
    *(uint8_t*)0x7fff001fed5b = 0x23;
    *(uint8_t*)0x7fff001fed5a = 0xc4;
    *(uint8_t*)0x7fff001fed59 = 0x6c;
    *(uint64_t*)0x7fff001fed58 = v7304;

    // 0x14014b981: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7462;

    // 0x14014b9aa: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7521;

    // 0x14014b9bf: cmp r11, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x14014b9ff: cmp r14, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x14014ba06: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t395;
    *(uint8_t*)0x7fff001fee2e = t395;

    // 0x14014ba43: cmp r14, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x14014ba4a: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t397;
    *(uint8_t*)0x7fff001fee2f = t397;

    // 0x14014bab4: movzx ecx, r15b
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x14014bac2: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7857;

    // 0x14014bacc: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x8f;
    *(uint8_t*)0x7fff001fedf6 = 0x5d;
    *(uint8_t*)0x7fff001fedf5 = 0x6c;
    *(uint8_t*)0x7fff001fedf4 = 0x78;
    *(uint8_t*)0x7fff001fedf3 = 0xf3;
    *(uint8_t*)0x7fff001fedf2 = 0x5c;
    *(uint8_t*)0x7fff001fedf1 = 0x43;
    *(uint64_t*)0x7fff001fedf0 = v7881;

    // 0x14014bb31: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014bb38: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014bbef: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8314;

    // 0x14014bbfa: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8336;

    // 0x14014bc1d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8383;

    // 0x14014bc27: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8403;

    // 0x14014bc31: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0xb3;

    // 0x14014bc43: mov esi, r14d
    *(bytes<0>*)<sym> = t400;

    // 0x14014bc4b: and esi, edi
    *(bytes<0>*)<sym> = t401;

    // 0x14014bc53: mov ecx, r14d
    *(bytes<0>*)<sym> = t400;

    // 0x14014bc56: and ecx, r8d
    *(bytes<0>*)<sym> = t402;

    // 0x14014bc59: add ecx, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x14014bc5b: add r8d, r14d
    *(bytes<0>*)<sym> = t404;

    // 0x14014bc5e: and r8d, edi
    *(bytes<0>*)<sym> = t405;

    // 0x14014bc61: neg ecx
    *(bytes<0>*)<sym> = t406;

    // 0x14014bc63: lea edx, [r14 + rcx]
    *(bytes<0>*)<sym> = t407;

    // 0x14014bc67: add edx, 0x16d813
    *(bytes<0>*)<sym> = t408;

    // 0x14014bc6d: and edx, edi
    *(bytes<0>*)<sym> = t409;

    // 0x14014bc76: mov r15d, ecx
    *(bytes<0>*)<sym> = t410;

    // 0x14014bc79: and r15d, edi
    *(bytes<0>*)<sym> = t411;

    // 0x14014bc89: and edi, 0x11c784
    *(bytes<0>*)<sym> = t412;

    // 0x14014bc91: cmp edx, r8d
    *(bytes<0>*)<sym> = t413;

    // 0x14014bc97: cmp r8d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x14014bc9a: adc ecx, 0x48e3c2
    *(bytes<0>*)<sym> = t415;

    // 0x14014bca2: sub esi, edi
    *(bytes<0>*)<sym> = t416;

    // 0x14014bca4: sub esi, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x14014bcb0: and r8d, r10d
    *(bytes<0>*)<sym> = t418;

    // 0x14014bcc1: and r9d, 0x10587
    *(bytes<0>*)<sym> = t419;

    // 0x14014bcc8: and ecx, r10d
    *(bytes<0>*)<sym> = t420;

    // 0x14014bcce: or edi, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x14014bcd4: and r10d, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x14014bcd9: cmp r8d, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x14014bce0: or edi, r10d
    *(bytes<0>*)<sym> = t424;

    // 0x14014bce3: add edi, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x14014bce6: cmp ecx, r15d
    *(bytes<0>*)<sym> = t426;

    // 0x14014bce9: adc esi, 0
    *(bytes<0>*)<sym> = t427;

    // 0x14014bcec: sub esi, edi
    *(bytes<0>*)<sym> = t428;

    // 0x14014bcee: add esi, 0x82c3
    *(bytes<0>*)<sym> = t429;

    // 0x14014bd0b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t430;
    *(uint8_t*)0x7fff001fed6e = t431;
    *(uint8_t*)0x7fff001fed6d = t432;
    *(uint8_t*)0x7fff001fed6c = t433;
    *(uint8_t*)0x7fff001fed6b = t434;
    *(uint8_t*)0x7fff001fed6a = t435;
    *(uint8_t*)0x7fff001fed69 = t436;
    *(uint64_t*)0x7fff001fed68 = v8807;

    // 0x14014bd23: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t437;
    *(uint8_t*)0x7fff001fed7e = t438;
    *(uint8_t*)0x7fff001fed7d = t439;
    *(uint8_t*)0x7fff001fed7c = t440;
    *(uint8_t*)0x7fff001fed7b = t441;
    *(uint8_t*)0x7fff001fed7a = t442;
    *(uint8_t*)0x7fff001fed79 = t443;
    *(uint64_t*)0x7fff001fed78 = v8848;

    // 0x14014bd52: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v8900;

    // 0x14014be7b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9257;

    // 0x14014be89: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe1;
    *(uint8_t*)0x7fff001fed86 = 0x4b;
    *(uint8_t*)0x7fff001fed85 = 0xa3;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0xf1;
    *(uint8_t*)0x7fff001fed82 = 0xcb;
    *(uint8_t*)0x7fff001fed81 = 0x11;
    *(uint64_t*)0x7fff001fed80 = v9279;

    // 0x14014bea4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t444;
    *(uint8_t*)0x7fff001fed96 = t445;
    *(uint8_t*)0x7fff001fed95 = t446;
    *(uint8_t*)0x7fff001fed94 = t447;
    *(uint8_t*)0x7fff001fed93 = t448;
    *(uint8_t*)0x7fff001fed92 = t449;
    *(uint8_t*)0x7fff001fed91 = t450;
    *(uint64_t*)0x7fff001fed90 = v9314;

    // 0x14014beb8: or eax, r15d
    *(bytes<0>*)<sym> = t451;

    // 0x14014bebb: lea edi, [rbx + r15]
    *(bytes<0>*)<sym> = t451;

    // 0x14014bebf: mov dword ptr [rbp - 0x12c], edi
    *(uint8_t*)0x7fff001fed07 = t452;
    *(uint8_t*)0x7fff001fed06 = t453;
    *(uint8_t*)0x7fff001fed05 = t454;
    *(uint8_t*)0x7fff001fed04 = t455;
    *(uint32_t*)0x7fff001fed04 = v9347;

    // 0x14014becb: mov ecx, r15d
    *(bytes<0>*)<sym> = t451;

    // 0x14014bed3: and ecx, eax
    *(bytes<0>*)<sym> = t456;

    // 0x14014bed7: and edx, eax
    *(bytes<0>*)<sym> = t457;

    // 0x14014bef3: mov r9d, eax
    *(bytes<0>*)<sym> = t458;

    // 0x14014bef6: and r9d, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x14014bef9: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t458;

    // 0x14014befd: or eax, edi
    *(bytes<0>*)<sym> = t458;

    // 0x14014bf01: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014bf09: cmp r11d, edx
    *(bytes<0>*)<sym> = t460;

    // 0x14014bf15: and r10d, r12d
    *(bytes<0>*)<sym> = t461;

    // 0x14014bf1b: sub r8d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x14014bf1e: and r12d, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x14014bf36: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9532;

    // 0x14014bf3d: or r8d, edx
    *(bytes<0>*)<sym> = t464;

    // 0x14014bf43: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014bf4f: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014bf61: cmp r12d, r10d
    *(bytes<0>*)<sym> = t465;

    // 0x14014bf79: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9643;

    // 0x14014bf9c: mov qword ptr [rdi + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9662;

    // 0x14014bfa0: add eax, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x14014bfa2: neg eax
    *(bytes<0>*)<sym> = t467;

    // 0x14014bfa6: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t468;

    // 0x14014bfaf: and edi, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x14014bfb1: or edi, esi
    *(bytes<0>*)<sym> = t470;

    // 0x14014bfb3: add edi, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x14014bfb6: add edx, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x14014bfbb: sub edx, edi
    *(bytes<0>*)<sym> = t472;

    // 0x14014bfdb: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t473;
    *(uint8_t*)0x7fff001fed0e = t474;
    *(uint8_t*)0x7fff001fed0d = t475;
    *(uint8_t*)0x7fff001fed0c = t476;
    *(uint8_t*)0x7fff001fed0b = t477;
    *(uint8_t*)0x7fff001fed0a = t478;
    *(uint8_t*)0x7fff001fed09 = t479;
    *(uint64_t*)0x7fff001fed08 = v9785;

    // 0x14014bff2: mov esi, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x14014bff4: and esi, edx
    *(bytes<0>*)<sym> = t481;

    // 0x14014bffc: and ebx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x14014c013: mov r9d, eax
    *(bytes<0>*)<sym> = t483;

    // 0x14014c016: and r9d, edx
    *(bytes<0>*)<sym> = t484;

    // 0x14014c019: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t483;

    // 0x14014c01d: or eax, r15d
    *(bytes<0>*)<sym> = t483;

    // 0x14014c023: cmp esi, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x14014c02c: cmp r13d, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x14014c033: add edi, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x14014c038: and esi, edx
    *(bytes<0>*)<sym> = t488;

    // 0x14014c03a: sub edi, eax
    *(bytes<0>*)<sym> = t489;

    // 0x14014c03c: sub edi, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x14014c03f: and edx, edi
    *(bytes<0>*)<sym> = t491;

    // 0x14014c059: or r14d, edi
    *(bytes<0>*)<sym> = t492;

    // 0x14014c05e: cmp r9d, esi
    *(bytes<0>*)<sym> = t493;

    // 0x14014c064: add r15d, r8d
    *(bytes<0>*)<sym> = t494;

    // 0x14014c06a: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t495;

    // 0x14014c075: and r9d, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x14014c078: or r9d, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x14014c07d: cmp edx, esi
    *(bytes<0>*)<sym> = t498;

    // 0x14014c08a: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = 0x8f;
    *(uint8_t*)0x7fff001fee46 = 0x5d;
    *(uint8_t*)0x7fff001fee45 = 0x6c;
    *(uint8_t*)0x7fff001fee44 = 0x78;
    *(uint8_t*)0x7fff001fee43 = 0xf3;
    *(uint8_t*)0x7fff001fee42 = 0x5c;
    *(uint8_t*)0x7fff001fee41 = 0x43;
    *(uint64_t*)0x7fff001fee40 = v10086;

    // 0x14014c094: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10099;

    // 0x14014c09f: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t499;
    *(uint8_t*)0x7fff001fee76 = t500;
    *(uint8_t*)0x7fff001fee75 = t501;
    *(uint8_t*)0x7fff001fee74 = t502;
    *(uint8_t*)0x7fff001fee73 = t503;
    *(uint8_t*)0x7fff001fee72 = t504;
    *(uint8_t*)0x7fff001fee71 = t505;
    *(uint64_t*)0x7fff001fee70 = v10112;

    // 0x14014c0a7: mov qword ptr [r15 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10125;

    // 0x14014c0b2: mov qword ptr [r15 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0xe1;
    *(uint8_t*)0x7fff001fee96 = 0x4b;
    *(uint8_t*)0x7fff001fee95 = 0xa3;
    *(uint8_t*)0x7fff001fee94 = 0x53;
    *(uint8_t*)0x7fff001fee93 = 0xf1;
    *(uint8_t*)0x7fff001fee92 = 0xcb;
    *(uint8_t*)0x7fff001fee91 = 0x11;
    *(uint64_t*)0x7fff001fee90 = v10138;

    // 0x14014c0bd: mov qword ptr [r15 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t506;
    *(uint8_t*)0x7fff001feece = t507;
    *(uint8_t*)0x7fff001feecd = t508;
    *(uint8_t*)0x7fff001feecc = t509;
    *(uint8_t*)0x7fff001feecb = t510;
    *(uint8_t*)0x7fff001feeca = t511;
    *(uint8_t*)0x7fff001feec9 = t512;
    *(uint64_t*)0x7fff001feec8 = v10151;

    // 0x14014c0c7: add eax, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x14014c0ca: neg eax
    *(bytes<0>*)<sym> = t514;

    // 0x14014c0ce: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t515;

    // 0x14014c0d6: and edx, r10d
    *(bytes<0>*)<sym> = t516;

    // 0x14014c0d9: or edx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x14014c0db: add edx, r14d
    *(bytes<0>*)<sym> = t518;

    // 0x14014c0de: add ebx, edi
    *(bytes<0>*)<sym> = t492;

    // 0x14014c0e0: add ebx, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x14014c0e3: sub ebx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x14014c162: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t521;
    *(uint8_t*)0x7fff001fef2e = t522;
    *(uint8_t*)0x7fff001fef2d = t523;
    *(uint8_t*)0x7fff001fef2c = t524;
    *(uint8_t*)0x7fff001fef2b = t525;
    *(uint8_t*)0x7fff001fef2a = t526;
    *(uint8_t*)0x7fff001fef29 = t527;
    *(uint64_t*)0x7fff001fef28 = v10417;

    // 0x14014c1f1: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xb3;
    *(uint8_t*)0x7fff001fef36 = 0x38;
    *(uint8_t*)0x7fff001fef35 = 0x3b;
    *(uint8_t*)0x7fff001fef34 = 0x34;
    *(uint8_t*)0x7fff001fef33 = 0x90;
    *(uint8_t*)0x7fff001fef32 = 0x3d;
    *(uint8_t*)0x7fff001fef31 = 0xa3;
    *(uint64_t*)0x7fff001fef30 = v10578;

    // 0x14014c223: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t528;
    *(uint8_t*)0x7fff001fef3e = t529;
    *(uint8_t*)0x7fff001fef3d = t530;
    *(uint8_t*)0x7fff001fef3c = t531;
    *(uint8_t*)0x7fff001fef3b = t532;
    *(uint8_t*)0x7fff001fef3a = t533;
    *(uint8_t*)0x7fff001fef39 = t534;
    *(uint64_t*)0x7fff001fef38 = v10630;

    // 0x14014c2a5: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = 0xcd;
    *(uint8_t*)0x7fff001fef46 = 0x6d;
    *(uint8_t*)0x7fff001fef45 = 0x5c;
    *(uint8_t*)0x7fff001fef44 = 0x1d;
    *(uint8_t*)0x7fff001fef43 = 0x5a;
    *(uint8_t*)0x7fff001fef42 = 0x7e;
    *(uint8_t*)0x7fff001fef41 = 0x8a;
    *(uint64_t*)0x7fff001fef40 = v10775;

    // 0x14014c30f: mov qword ptr [r15 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t535;
    *(uint8_t*)0x7fff001fef96 = t536;
    *(uint8_t*)0x7fff001fef95 = t537;
    *(uint8_t*)0x7fff001fef94 = t538;
    *(uint8_t*)0x7fff001fef93 = t539;
    *(uint8_t*)0x7fff001fef92 = t540;
    *(uint8_t*)0x7fff001fef91 = t541;
    *(uint64_t*)0x7fff001fef90 = v10808;

    // 0x14014c31f: movzx eax, al
    *(bytes<0>*)<sym> = t542;
    *(bytes<0>*)<sym> = t543;

    // 0x14014c36c: mov qword ptr [r15 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t544;
    *(uint8_t*)0x7fff001fef9e = t545;
    *(uint8_t*)0x7fff001fef9d = t546;
    *(uint8_t*)0x7fff001fef9c = t547;
    *(uint8_t*)0x7fff001fef9b = t548;
    *(uint8_t*)0x7fff001fef9a = t549;
    *(uint8_t*)0x7fff001fef99 = t550;
    *(uint64_t*)0x7fff001fef98 = v10843;

    // 0x14014c373: mov qword ptr [r15 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v11002;

    // 0x14014c37a: mov qword ptr [r15 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10994;

    // 0x14014c3f6: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11181;

    // 0x14014c46b: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v11304;

    // 0x14014c479: mov qword ptr [r15 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v11323;

    // 0x1403c50a1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1403c50a6;

    // 0x1403c50ae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1403c50b2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0xe1;
    *(uint8_t*)0x7fff001feff6 = 0x4b;
    *(uint8_t*)0x7fff001feff5 = 0xa3;
    *(uint8_t*)0x7fff001feff4 = 0x53;
    *(uint8_t*)0x7fff001feff3 = 0xf1;
    *(uint8_t*)0x7fff001feff2 = 0xcb;
    *(uint8_t*)0x7fff001feff1 = 0x11;
    *(uint64_t*)0x7fff001feff0 = v11572;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t551;
    *(uint8_t*)0x7fff001fefee = t552;
    *(uint8_t*)0x7fff001fefed = t553;
    *(uint8_t*)0x7fff001fefec = t554;
    *(uint8_t*)0x7fff001fefeb = t555;
    *(uint8_t*)0x7fff001fefea = t556;
    *(uint8_t*)0x7fff001fefe9 = t557;
    *(uint64_t*)0x7fff001fefe8 = v11580;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t558;
    *(uint8_t*)0x7fff001fefe6 = t559;
    *(uint8_t*)0x7fff001fefe5 = t560;
    *(uint8_t*)0x7fff001fefe4 = t561;
    *(uint8_t*)0x7fff001fefe3 = t562;
    *(uint8_t*)0x7fff001fefe2 = t563;
    *(uint8_t*)0x7fff001fefe1 = t564;
    *(uint64_t*)0x7fff001fefe0 = v11612;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t565;
    *(uint8_t*)0x7fff001fefde = t566;
    *(uint8_t*)0x7fff001fefdd = t567;
    *(uint8_t*)0x7fff001fefdc = t568;
    *(uint8_t*)0x7fff001fefdb = t569;
    *(uint8_t*)0x7fff001fefda = t570;
    *(uint8_t*)0x7fff001fefd9 = t571;
    *(uint64_t*)0x7fff001fefd8 = v11610;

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
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;
```
