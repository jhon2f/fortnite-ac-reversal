# Devirtualized pseudocode — chain driver_1403e5c96

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e5c96` |
| seed | `0x8b22249c207cb75d` |
| insns_emulated | `3946` |
| expected_insns | `1406` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x135c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1277 |
| raw mem_writes | 6544 |
| stmts after lifting | 2945 |
| constant-only writes before fold | 1633 |
| constant-only writes after fold  | 1633 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 928 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x135e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4488)
    t2 = zext<?>(v4491)
    t3 = zext<?>(v4499)
    t4 = zext<?>(v4502)
    t5 = (v4510 >> 0x1f)
    t6 = zext<?>(v4530)
    t7 = zext<?>(v4533)
    t8 = zext<?>(v4549)
    t9 = (v4550 << 0x1f)
   t10 = (v4503 | v4560)
   t11 = zext<?>(v4574)
   t12 = (v4582 >> 0x3e)
   t13 = concat(extract<63:8>(v4584), (extract<7:0>(v4584) + zext<?>(v4593)))
   t14 = zext<?>(v4608)
   t15 = (v4609 << 0x3e)
   t16 = (v4567 & v4618)
   t17 = (v4620 | v4611)
   t18 = concat(extract<63:8>(v4611), 0x0)
   t19 = concat(extract<63:8>(v4611), 0x1)
   t20 = (v4654 - v4627)
   t21 = (v5435 & v5433)
   t22 = (v5525 >> 0x23)
   t23 = (v5481 & v5433)
   t24 = (v5555 >> 0x24)
   t25 = zext<?>(v5572)
   t26 = (v5483 & v5433)
   t27 = (v5775 << 0x24)
   t28 = (v5777 | v5581)
   t29 = (v5784 - v5802)
   t30 = (v5818 + v5810)
   t31 = (v5830 + v5838)
   t32 = (v5863 ^ v5861)
   t33 = (v5865 * v5861)
   t34 = (v5876 >> 0x3c)
   t35 = (v5885 >> 0x20)
   t36 = (v5887 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
   t37 = (v5903 ^ v5901)
   t38 = (v5907 * v5901)
   t39 = (v5918 >> 0x3c)
   t40 = (v5927 >> 0x20)
   t41 = (v5929 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
   t42 = (v5894 ^ v5872)
   t43 = (v5943 * v5861)
   t44 = (v5936 ^ v5914)
   t45 = (v5954 * v5901)
   t46 = (v5950 ^ v5961)
   t47 = (v5972 + v5965)
   t48 = (v5984 ^ v5982)
   t49 = (v5986 * v5982)
   t50 = (v5997 >> 0x3c)
   t51 = (v6006 >> 0x20)
   t52 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
   t53 = (v6015 ^ v5993)
   t54 = (v6022 * v5982)
   t55 = (v6029 ^ v5961)
   t56 = (v6040 ^ v6033)
   t57 = (v6051 ^ v6049)
   t58 = (v6064 * v6049)
   t59 = (v6075 >> 0x3c)
   t60 = (v6084 >> 0x20)
   t61 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t62 = (v6093 ^ v6071)
   t63 = (v6100 * v6049)
   t64 = (v6107 ^ v5961)
   t65 = (v6118 ^ v6111)
   t66 = (v6120 | v6042)
   t67 = concat(0x0, ((v6139 == 1) ? 0x1 : 0x0))
   t68 = (v6145 ^ v6143)
   t69 = (v6147 * v6143)
   t70 = (v6158 >> 0x3c)
   t71 = (v6167 >> 0x20)
   t72 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
   t73 = (v6176 ^ v6154)
   t74 = (v6200 * v6143)
   t75 = (v6207 ^ v5961)
   t76 = concat(0x0, ((v6233 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v6349)
   t78 = (v5974 * v6350)
   t79 = (v6445 - v6430)
   t80 = (v6468 + v6430)
   t81 = (v6811 - v6803)
   t82 = (v6821 + v6813)
   t83 = -(v6958)
   t84 = (v6968 - v6835)
   t85 = concat(extract<63:8>(v6641), 0x0)
   t86 = (v7307 - v6991)
   t87 = (v7317 + v7309)
   t88 = (v7319 + v7289)
   t89 = (v6960 - v6991)
   t90 = (v7379 ^ v7375)
   t91 = (v7381 * v7375)
   t92 = (v7392 >> 0x3c)
   t93 = (v7401 >> 0x20)
   t94 = (v7403 >> (zext<64>(extract<7:0>(v7394)) & 0x3f))
   t95 = (v7417 + v7367)
   t96 = (v7410 ^ v7388)
   t97 = (v7427 * v7375)
   t98 = (v7440 ^ v7438)
   t99 = (v7442 * v7438)
  t100 = (v7453 >> 0x3c)
  t101 = (v7462 >> 0x20)
  t102 = (v7464 >> (zext<64>(extract<7:0>(v7455)) & 0x3f))
  t103 = (v7471 ^ v7449)
  t104 = (v7478 * v7438)
  t105 = (v7485 ^ v7434)
  t106 = (v7496 ^ v7489)
  t107 = (v7507 ^ v7505)
  t108 = (v7509 * v7505)
  t109 = (v7520 >> 0x3c)
  t110 = (v7529 >> 0x20)
  t111 = (v7531 >> (zext<64>(extract<7:0>(v7522)) & 0x3f))
  t112 = (v7538 ^ v7516)
  t113 = (v7545 * v7505)
  t114 = (v7552 ^ v7434)
  t115 = (v7563 ^ v7556)
  t116 = (v7565 | v7498)
  t117 = concat(extract<63:8>(v7498), ((v7605 == 1) ? 0x1 : 0x0))
  t118 = (v7611 ^ v7609)
  t119 = (v7613 * v7609)
  t120 = (v7624 >> 0x3c)
  t121 = (v7633 >> 0x20)
  t122 = (v7635 >> (zext<64>(extract<7:0>(v7626)) & 0x3f))
  t123 = (v7642 ^ v7620)
  t124 = (v7649 * v7609)
  t125 = concat(extract<63:8>(v7498), (((v7605 == 1) ? 0x1 : 0x0) & 0x1))
  t126 = (v7656 ^ v7434)
  t127 = concat(0x0, ((v7689 == 1) ? 0x1 : 0x0))
  t128 = (v7377 ^ v7695)
  t129 = (v7697 * v7695)
  t130 = (v7708 >> 0x3c)
  t131 = (v7717 >> 0x20)
  t132 = (v7719 >> (zext<64>(extract<7:0>(v7710)) & 0x3f))
  t133 = (v7726 ^ v7704)
  t134 = (v7733 * v7695)
  t135 = (v7740 ^ v7434)
  t136 = (v7762 - v6835)
  t137 = (v7764 - v6991)
  t138 = (v7772 - v7596)
  t139 = (v7796 + v7788)
  t140 = zext<?>(v7807)
  t141 = zext<?>(v7810)
  t142 = (v6835 + v5604)
  t143 = (v7818 + v6991)
  t144 = (v7834 + v7596)
  t145 = (v7850 + v7842)
  t146 = (v7798 * v7811)
  t147 = (v7852 + v7860)
  t148 = (v7909 * v7905)
  t149 = (v7915 * v7905)
  t150 = (v7911 + v7903)
  t151 = (v7931 - v7921)
  t152 = (v7977 + v7933)
  t153 = (v7923 + v7992)
  t154 = (v7933 + v8017)
  t155 = (v8019 - v7992)
  t156 = (v7917 - v7992)
  t157 = (v8009 + v8045)
  t158 = (v8035 - v8045)
  t159 = (v8057 * v7811)
  t160 = (v8065 + v8049)
  t161 = (v8090 - v8088)
  t162 = (v8108 - v8088)
  t163 = (v8115 - v8100)
  t164 = (v8131 + v8123)
  t165 = (v8141 + v8100)
  t166 = (v8088 + v8145)
  t167 = -(v8145)
  t168 = (v8161 * v7811)
  t169 = (v8180 + v8153)
  t170 = concat(extract<63:8>(v8123), 0x1)
  t171 = concat(extract<63:8>(v8153), 0x1)
  t172 = concat(extract<63:8>(v8100), 0x0)
  t173 = concat(extract<63:8>(v8153), 0x0)
  t174 = (v7811 | v8043)
  t175 = (v8268 | v7945)
  t176 = (v8290 * v8298)
  t177 = (v8305 + v8288)
  t178 = (v8328 - v8330)
  t179 = (v8332 * v8298)
  t180 = (v8340 + v8330)
  t181 = (v8365 * v8298)
  t182 = (v8369 + v3667)
  t183 = zext<?>(v8398)
  t184 = zext<?>(v8406)
  t185 = zext<?>(v8411)
  t186 = (v8420 - v8392)
  t187 = (v8422 * v8298)
  t188 = (v8430 + v8392)
  t189 = zext<?>(v8453)
  t190 = zext<?>(v8461)
  t191 = (v8471 >> 0x1f)
  t192 = zext<?>(v8498)
  t193 = zext<?>(v8501)
  t194 = concat(0x0, (((~(v8518) & ~(v8522)) == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, (((~(v8535) & ~(v8539)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v8543)
  t197 = zext<?>(v8554)
  t198 = zext<?>(v8562)
  t199 = zext<?>(v8571)
  t200 = zext<?>(v8580)
  t201 = (v8572 << 0x1f)
  t202 = (v8462 | v8588)
  t203 = (v8396 >> 0x3e)
  t204 = concat(0x0, (0x3 | extract<7:0>(v8609)))
  t205 = concat(0x5b5d90, (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v8635)
  t207 = concat(extract<63:8>(v8636), ((v8649 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, ((((~(v8518) & ~(v8522)) == 1) ? 0x1 : 0x0) & ((v8649 == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, (((((~(v8518) & ~(v8522)) == 1) ? 0x1 : 0x0) & ((v8649 == 1) ? 0x1 : 0x0)) | (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0)))
  t210 = concat(0xedaec82080fa9f, (((~(v8669) & ~(v8673)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v8711)
  t212 = zext<?>(v8720)
  t213 = concat(0xd81175d3f39ea8, ((v8734 == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (0x3 + extract<7:0>(v8609)))
  t215 = concat(0x0, ((0x3 + extract<7:0>(v8609)) + (((((~(v8518) & ~(v8522)) == 1) ? 0x1 : 0x0) & ((v8649 == 1) ? 0x1 : 0x0)) | (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0))))
  t216 = concat(0x0, ((((~(v8535) & ~(v8539)) == 1) ? 0x1 : 0x0) & ((v8734 == 1) ? 0x1 : 0x0)))
  t217 = concat(0x0, (((((~(v8535) & ~(v8539)) == 1) ? 0x1 : 0x0) & ((v8734 == 1) ? 0x1 : 0x0)) | (((~(v8669) & ~(v8673)) == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, ((((((~(v8535) & ~(v8539)) == 1) ? 0x1 : 0x0) & ((v8734 == 1) ? 0x1 : 0x0)) | (((~(v8669) & ~(v8673)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v8609))))
  t219 = concat(0x0, (((0x3 + extract<7:0>(v8609)) + (((((~(v8518) & ~(v8522)) == 1) ? 0x1 : 0x0) & ((v8649 == 1) ? 0x1 : 0x0)) | (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0))) - ((((((~(v8535) & ~(v8539)) == 1) ? 0x1 : 0x0) & ((v8734 == 1) ? 0x1 : 0x0)) | (((~(v8669) & ~(v8673)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v8609)))))
  t220 = (v8595 & v8784)
  t221 = zext<?>(v8794)
  t222 = (v8795 << 0x3e)
  t223 = (v8786 | v8797)
  t224 = (v8952 - v8804)
  t225 = (v8954 * v8945)
  t226 = (v8962 + v8804)
  t227 = (v8985 * v8987)
  t228 = (v9017 - v9019)
  t229 = (v9021 * v8298)
  t230 = (v9029 + v9019)
  t231 = (v9043 - v9009)
  t232 = (v9059 - v9009)
  t233 = (v9009 + v9055)
  t234 = (v9061 - v9055)
  t235 = (v9055 + v9005)
  t236 = (v9069 + v9095)
  t237 = (v9085 + v9095)
  t238 = -(v9107)
  t239 = (v9115 * v9123)
  t240 = (v9125 + v9099)
  t241 = (v9159 - v9161)
  t242 = (v9163 * v8298)
  t243 = (v9171 + v9161)
  t244 = (v9194 - v9196)
  t245 = (v9198 * v8298)
  t246 = (v9206 + v9196)
  t247 = (v9229 - v9231)
  t248 = (v9233 * v8298)
  t249 = (v9241 + v9231)
  t250 = (v9338 | v9123)
  t251 = (v9368 * v9361)
  t252 = (v9361 * v9374)
  t253 = extract<127:64>((zext<?>(v9361) * 0xfadae5beb54e8754))
  t254 = (v9377 + v9370)
  t255 = (v9376 + v9389)
  t256 = ((v9399 + v9381) + zext<?>(v9393))
  t257 = (v9474 * v9470)
  t258 = (v9480 * v9470)
  t259 = (v9476 + v9468)
  t260 = (v9494 - v9468)
  t261 = (v9496 + v9504)
  t262 = (v9514 + v9496)
  t263 = (v9523 - v9508)
  t264 = (v9539 + v9531)
  t265 = (v9486 + v9508)
  t266 = (v9482 - v9508)
  t267 = (v9549 + v9565)
  t268 = (v9557 - v9565)
  t269 = (v9577 * v9123)
  t270 = (v9585 + v9569)
  t271 = (v9662 + v9660)
  t272 = (v9664 - v9630)
  t273 = (v9690 + v9688)
  t274 = (v9692 * v9123)
  t275 = (v9718 + v9726)
  t276 = (v9832 * v9834)
  t277 = (v9840 * v9834)
  t278 = (v9846 + v9842)
  t279 = (v9842 - v9856)
  t280 = (v9868 + v9860)
  t281 = (v9860 - v9878)
  t282 = (v9890 + v9882)
  t283 = (v9912 + v9904)
  t284 = (v9904 - v9922)
  t285 = (v9934 + v9926)
  t286 = (v9936 * v9123)
  t287 = (v9836 + v9660)
  t288 = (v9948 + v9856)
  t289 = (v9956 + v9878)
  t290 = (v9972 + v9922)
  t291 = (v9980 + v9944)
  t292 = (v9996 + v9988)
  t293 = (v9998 + v8840)
  t294 = extract<63:56>(v2048)
  t295 = extract<55:48>(v2048)
  t296 = extract<47:40>(v2048)
  t297 = extract<39:32>(v2048)
  t298 = extract<31:24>(v2048)
  t299 = extract<23:16>(v2048)
  t300 = extract<15:8>(v2048)
  t301 = extract<63:56>(v2050)
  t302 = extract<55:48>(v2050)
  t303 = extract<47:40>(v2050)
  t304 = extract<39:32>(v2050)
  t305 = extract<31:24>(v2050)
  t306 = extract<23:16>(v2050)
  t307 = extract<15:8>(v2050)
  t308 = extract<63:56>(v2054)
  t309 = extract<55:48>(v2054)
  t310 = extract<47:40>(v2054)
  t311 = extract<39:32>(v2054)
  t312 = extract<31:24>(v2054)
  t313 = extract<23:16>(v2054)
  t314 = extract<15:8>(v2054)
  t315 = extract<63:56>(v2058)
  t316 = extract<55:48>(v2058)
  t317 = extract<47:40>(v2058)
  t318 = extract<39:32>(v2058)
  t319 = extract<31:24>(v2058)
  t320 = extract<23:16>(v2058)
  t321 = extract<15:8>(v2058)
  t322 = extract<63:56>(v2056)
  t323 = extract<55:48>(v2056)
  t324 = extract<47:40>(v2056)
  t325 = extract<39:32>(v2056)
  t326 = extract<31:24>(v2056)
  t327 = extract<23:16>(v2056)
  t328 = extract<15:8>(v2056)
  t329 = extract<63:56>(v2051)
  t330 = extract<55:48>(v2051)
  t331 = extract<47:40>(v2051)
  t332 = extract<39:32>(v2051)
  t333 = extract<31:24>(v2051)
  t334 = extract<23:16>(v2051)
  t335 = extract<15:8>(v2051)
  t336 = extract<63:56>(v2053)
  t337 = extract<55:48>(v2053)
  t338 = extract<47:40>(v2053)
  t339 = extract<39:32>(v2053)
  t340 = extract<31:24>(v2053)
  t341 = extract<23:16>(v2053)
  t342 = extract<15:8>(v2053)
  t343 = extract<63:56>(v2055)
  t344 = extract<55:48>(v2055)
  t345 = extract<47:40>(v2055)
  t346 = extract<39:32>(v2055)
  t347 = extract<31:24>(v2055)
  t348 = extract<23:16>(v2055)
  t349 = extract<15:8>(v2055)
  t350 = extract<63:56>(v2057)
  t351 = extract<55:48>(v2057)
  t352 = extract<47:40>(v2057)
  t353 = extract<39:32>(v2057)
  t354 = extract<31:24>(v2057)
  t355 = extract<23:16>(v2057)
  t356 = extract<15:8>(v2057)
  t357 = extract<63:56>(v2403)
  t358 = extract<55:48>(v2403)
  t359 = extract<47:40>(v2403)
  t360 = extract<39:32>(v2403)
  t361 = extract<31:24>(v2403)
  t362 = extract<23:16>(v2403)
  t363 = extract<15:8>(v2403)
  t364 = extract<63:56>(v2059)
  t365 = extract<55:48>(v2059)
  t366 = extract<47:40>(v2059)
  t367 = extract<39:32>(v2059)
  t368 = extract<31:24>(v2059)
  t369 = extract<23:16>(v2059)
  t370 = extract<15:8>(v2059)
  t371 = extract<63:56>(v2049)
  t372 = extract<55:48>(v2049)
  t373 = extract<47:40>(v2049)
  t374 = extract<39:32>(v2049)
  t375 = extract<31:24>(v2049)
  t376 = extract<23:16>(v2049)
  t377 = extract<15:8>(v2049)
  t378 = extract<31:0>(v4484)
  t379 = (v4488 & 0x7fffffff)
  t380 = extract<31:0>((0x58 + v4484))
  t381 = (v4499 & 0x7fffffff)
  t382 = extract<63:56>(v4484)
  t383 = extract<55:48>(v4484)
  t384 = extract<47:40>(v4484)
  t385 = extract<39:32>(v4484)
  t386 = extract<31:24>(v4484)
  t387 = extract<23:16>(v4484)
  t388 = extract<15:8>(v4484)
  t389 = extract<31:0>(v4523)
  t390 = (v4530 & 0x7fffffff)
  t391 = (v4502 - v4491)
  t392 = (extract<31:0>(v4523) + zext<?>(v4543))
  t393 = (v4549 & 0x7fffffff)
  t394 = (v4574 - v4533)
  t395 = (extract<7:0>(v4584) + zext<?>(v4593))
  t396 = zext<?>(v4607)
  t397 = extract<63:56>(v4627)
  t398 = extract<55:48>(v4627)
  t399 = extract<47:40>(v4627)
  t400 = extract<39:32>(v4627)
  t401 = extract<31:24>(v4627)
  t402 = extract<23:16>(v4627)
  t403 = extract<15:8>(v4627)
  t404 = extract<63:56>(v4666)
  t405 = extract<55:48>(v4666)
  t406 = extract<47:40>(v4666)
  t407 = extract<39:32>(v4666)
  t408 = extract<31:24>(v4666)
  t409 = extract<23:16>(v4666)
  t410 = extract<15:8>(v4666)
  t411 = extract<63:56>(v5479)
  t412 = extract<55:48>(v5479)
  t413 = extract<47:40>(v5479)
  t414 = extract<39:32>(v5479)
  t415 = extract<31:24>(v5479)
  t416 = extract<23:16>(v5479)
  t417 = extract<15:8>(v5479)
  t418 = (v5548 - v5437)
  t419 = (extract<31:0>(v5557) + zext<?>(v5566))
  t420 = extract<63:56>(v5617)
  t421 = extract<55:48>(v5617)
  t422 = extract<47:40>(v5617)
  t423 = extract<39:32>(v5617)
  t424 = extract<31:24>(v5617)
  t425 = extract<23:16>(v5617)
  t426 = extract<15:8>(v5617)
  t427 = extract<63:56>(v5630)
  t428 = extract<55:48>(v5630)
  t429 = extract<47:40>(v5630)
  t430 = extract<39:32>(v5630)
  t431 = extract<31:24>(v5630)
  t432 = extract<23:16>(v5630)
  t433 = extract<15:8>(v5630)
  t434 = extract<63:56>(v5658)
  t435 = extract<55:48>(v5658)
  t436 = extract<47:40>(v5658)
  t437 = extract<39:32>(v5658)
  t438 = extract<31:24>(v5658)
  t439 = extract<23:16>(v5658)
  t440 = extract<15:8>(v5658)
  t441 = extract<63:56>(v5671)
  t442 = extract<55:48>(v5671)
  t443 = extract<47:40>(v5671)
  t444 = extract<39:32>(v5671)
  t445 = extract<31:24>(v5671)
  t446 = extract<23:16>(v5671)
  t447 = extract<15:8>(v5671)
  t448 = extract<63:56>(v5684)
  t449 = extract<55:48>(v5684)
  t450 = extract<47:40>(v5684)
  t451 = extract<39:32>(v5684)
  t452 = extract<31:24>(v5684)
  t453 = extract<23:16>(v5684)
  t454 = extract<15:8>(v5684)
  t455 = extract<63:56>(v5697)
  t456 = extract<55:48>(v5697)
  t457 = extract<47:40>(v5697)
  t458 = extract<39:32>(v5697)
  t459 = extract<31:24>(v5697)
  t460 = extract<23:16>(v5697)
  t461 = extract<15:8>(v5697)
  t462 = extract<63:56>(v5710)
  t463 = extract<55:48>(v5710)
  t464 = extract<47:40>(v5710)
  t465 = extract<39:32>(v5710)
  t466 = extract<31:24>(v5710)
  t467 = extract<23:16>(v5710)
  t468 = extract<15:8>(v5710)
  t469 = extract<63:56>(v5749)
  t470 = extract<55:48>(v5749)
  t471 = extract<47:40>(v5749)
  t472 = extract<39:32>(v5749)
  t473 = extract<31:24>(v5749)
  t474 = extract<23:16>(v5749)
  t475 = extract<15:8>(v5749)
  t476 = extract<31:24>(v5764)
  t477 = extract<23:16>(v5764)
  t478 = extract<15:8>(v5764)
  t479 = extract<31:0>(v5764)
  t480 = extract<63:56>(v5784)
  t481 = extract<55:48>(v5784)
  t482 = extract<47:40>(v5784)
  t483 = extract<39:32>(v5784)
  t484 = extract<31:24>(v5784)
  t485 = extract<23:16>(v5784)
  t486 = extract<15:8>(v5784)
  t487 = extract<63:56>(v5842)
  t488 = extract<55:48>(v5842)
  t489 = extract<47:40>(v5842)
  t490 = extract<39:32>(v5842)
  t491 = extract<31:24>(v5842)
  t492 = extract<23:16>(v5842)
  t493 = extract<15:8>(v5842)
  t494 = extract<63:56>(v5905)
  t495 = extract<55:48>(v5905)
  t496 = extract<47:40>(v5905)
  t497 = extract<39:32>(v5905)
  t498 = extract<31:24>(v5905)
  t499 = extract<23:16>(v5905)
  t500 = extract<15:8>(v5905)
  t501 = (v6211 - v6218)
  t502 = (extract<31:0>(v6305) & extract<31:0>(v6141))
  t503 = extract<63:56>(v6350)
  t504 = extract<55:48>(v6350)
  t505 = extract<47:40>(v6350)
  t506 = extract<39:32>(v6350)
  t507 = extract<31:24>(v6349)
  t508 = extract<23:16>(v6349)
  t509 = extract<15:8>(v6349)
  t510 = (v7667 - v7674)
  t511 = extract<63:56>(v7744)
  t512 = extract<55:48>(v7744)
  t513 = extract<47:40>(v7744)
  t514 = extract<39:32>(v7744)
  t515 = extract<31:24>(v7744)
  t516 = extract<23:16>(v7744)
  t517 = extract<15:8>(v7744)
  t518 = (((v7605 == 1) ? 0x1 : 0x0) & 0x1)
  t519 = zext<?>(v7806)
  t520 = (extract<31:0>(v7693) & v7807)
  t521 = extract<63:56>(v7864)
  t522 = extract<55:48>(v7864)
  t523 = extract<47:40>(v7864)
  t524 = extract<39:32>(v7864)
  t525 = extract<31:24>(v7864)
  t526 = extract<23:16>(v7864)
  t527 = extract<15:8>(v7864)
  t528 = extract<63:56>(v8069)
  t529 = extract<55:48>(v8069)
  t530 = extract<47:40>(v8069)
  t531 = extract<39:32>(v8069)
  t532 = extract<31:24>(v8069)
  t533 = extract<23:16>(v8069)
  t534 = extract<15:8>(v8069)
  t535 = extract<63:56>(v7811)
  t536 = extract<55:48>(v7811)
  t537 = extract<47:40>(v7811)
  t538 = extract<39:32>(v7811)
  t539 = extract<31:24>(v7810)
  t540 = extract<23:16>(v7810)
  t541 = extract<15:8>(v7810)
  t542 = extract<63:56>(v8250)
  t543 = extract<55:48>(v8250)
  t544 = extract<47:40>(v8250)
  t545 = extract<39:32>(v8250)
  t546 = extract<31:24>(v8250)
  t547 = extract<23:16>(v8250)
  t548 = extract<15:8>(v8250)
  t549 = extract<63:56>(v8309)
  t550 = extract<55:48>(v8309)
  t551 = extract<47:40>(v8309)
  t552 = extract<39:32>(v8309)
  t553 = extract<31:24>(v8309)
  t554 = extract<23:16>(v8309)
  t555 = extract<15:8>(v8309)
  t556 = extract<63:56>(v8344)
  t557 = extract<55:48>(v8344)
  t558 = extract<47:40>(v8344)
  t559 = extract<39:32>(v8344)
  t560 = extract<31:24>(v8344)
  t561 = extract<23:16>(v8344)
  t562 = extract<15:8>(v8344)
  t563 = extract<63:56>(v8373)
  t564 = extract<55:48>(v8373)
  t565 = extract<47:40>(v8373)
  t566 = extract<39:32>(v8373)
  t567 = extract<31:24>(v8373)
  t568 = extract<23:16>(v8373)
  t569 = extract<15:8>(v8373)
  t570 = (0x80fa9f1e | extract<31:0>(v8396))
  t571 = extract<31:0>((v8396 + v6710))
  t572 = (v8406 - v8398)
  t573 = (v8406 & 0x7fffffff)
  t574 = (v8411 & 0x7fffffff)
  t575 = extract<31:0>((v8482 + v8473))
  t576 = (0xdb5d9041 | extract<31:0>(v8473))
  t577 = (0xfa9f1e - v8453)
  t578 = (v8461 - v8453)
  t579 = (v8498 + extract<31:0>(v8524))
  t580 = (v8543 & 0x7fffffff)
  t581 = (v8543 - v8501)
  t582 = (v8562 - extract<31:0>(v8541))
  t583 = (0x7fffffff & v8571)
  t584 = (0x5b5d9041 - v8554)
  t585 = (extract<31:0>(v8473) + extract<31:0>(v8524))
  t586 = (v8635 & 0x7fffffff)
  t587 = (v8580 - v8554)
  t588 = extract<63:56>(v8698)
  t589 = extract<55:48>(v8698)
  t590 = extract<47:40>(v8698)
  t591 = extract<39:32>(v8698)
  t592 = extract<31:24>(v8698)
  t593 = extract<23:16>(v8698)
  t594 = extract<15:8>(v8698)
  t595 = (v8501 + extract<31:0>(v8541))
  t596 = -(v8711)
  t597 = (v8720 & 0x7fffffff)
  t598 = (((0x3 + extract<7:0>(v8609)) + (((((~(v8518) & ~(v8522)) == 1) ? 0x1 : 0x0) & ((v8649 == 1) ? 0x1 : 0x0)) | (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0))) - ((((((~(v8535) & ~(v8539)) == 1) ? 0x1 : 0x0) & ((v8734 == 1) ? 0x1 : 0x0)) | (((~(v8669) & ~(v8673)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v8609))))
  t599 = zext<?>(v8793)
  t600 = extract<63:56>(v8840)
  t601 = extract<55:48>(v8840)
  t602 = extract<47:40>(v8840)
  t603 = extract<39:32>(v8840)
  t604 = extract<31:24>(v8840)
  t605 = extract<23:16>(v8840)
  t606 = extract<15:8>(v8840)
  t607 = extract<63:56>(v8853)
  t608 = extract<55:48>(v8853)
  t609 = extract<47:40>(v8853)
  t610 = extract<39:32>(v8853)
  t611 = extract<31:24>(v8853)
  t612 = extract<23:16>(v8853)
  t613 = extract<15:8>(v8853)
  t614 = extract<63:56>(v8184)
  t615 = extract<55:48>(v8184)
  t616 = extract<47:40>(v8184)
  t617 = extract<39:32>(v8184)
  t618 = extract<31:24>(v8184)
  t619 = extract<23:16>(v8184)
  t620 = extract<15:8>(v8184)
  t621 = extract<63:56>(v8877)
  t622 = extract<55:48>(v8877)
  t623 = extract<47:40>(v8877)
  t624 = extract<39:32>(v8877)
  t625 = extract<31:24>(v8877)
  t626 = extract<23:16>(v8877)
  t627 = extract<15:8>(v8877)
  t628 = extract<63:56>(v8434)
  t629 = extract<55:48>(v8434)
  t630 = extract<47:40>(v8434)
  t631 = extract<39:32>(v8434)
  t632 = extract<31:24>(v8434)
  t633 = extract<23:16>(v8434)
  t634 = extract<15:8>(v8434)
  t635 = extract<63:56>(v8901)
  t636 = extract<55:48>(v8901)
  t637 = extract<47:40>(v8901)
  t638 = extract<39:32>(v8901)
  t639 = extract<31:24>(v8901)
  t640 = extract<23:16>(v8901)
  t641 = extract<15:8>(v8901)
  t642 = extract<63:56>(v8914)
  t643 = extract<55:48>(v8914)
  t644 = extract<47:40>(v8914)
  t645 = extract<39:32>(v8914)
  t646 = extract<31:24>(v8914)
  t647 = extract<23:16>(v8914)
  t648 = extract<15:8>(v8914)
  t649 = extract<63:56>(v8966)
  t650 = extract<55:48>(v8966)
  t651 = extract<47:40>(v8966)
  t652 = extract<39:32>(v8966)
  t653 = extract<31:24>(v8966)
  t654 = extract<23:16>(v8966)
  t655 = extract<15:8>(v8966)
  t656 = extract<63:56>(v9129)
  t657 = extract<55:48>(v9129)
  t658 = extract<47:40>(v9129)
  t659 = extract<39:32>(v9129)
  t660 = extract<31:24>(v9129)
  t661 = extract<23:16>(v9129)
  t662 = extract<15:8>(v9129)
  t663 = extract<63:56>(v9041)
  t664 = extract<55:48>(v9041)
  t665 = extract<47:40>(v9041)
  t666 = extract<39:32>(v9041)
  t667 = extract<31:24>(v9041)
  t668 = extract<23:16>(v9041)
  t669 = extract<15:8>(v9041)
  t670 = extract<63:56>(v9175)
  t671 = extract<55:48>(v9175)
  t672 = extract<47:40>(v9175)
  t673 = extract<39:32>(v9175)
  t674 = extract<31:24>(v9175)
  t675 = extract<23:16>(v9175)
  t676 = extract<15:8>(v9175)
  t677 = extract<63:56>(v9210)
  t678 = extract<55:48>(v9210)
  t679 = extract<47:40>(v9210)
  t680 = extract<39:32>(v9210)
  t681 = extract<31:24>(v9210)
  t682 = extract<23:16>(v9210)
  t683 = extract<15:8>(v9210)
  t684 = extract<63:56>(v9245)
  t685 = extract<55:48>(v9245)
  t686 = extract<47:40>(v9245)
  t687 = extract<39:32>(v9245)
  t688 = extract<31:24>(v9245)
  t689 = extract<23:16>(v9245)
  t690 = extract<15:8>(v9245)
  t691 = extract<63:56>(v9589)
  t692 = extract<55:48>(v9589)
  t693 = extract<47:40>(v9589)
  t694 = extract<39:32>(v9589)
  t695 = extract<31:24>(v9589)
  t696 = extract<23:16>(v9589)
  t697 = extract<15:8>(v9589)
  t698 = extract<63:56>(v9730)
  t699 = extract<55:48>(v9730)
  t700 = extract<47:40>(v9730)
  t701 = extract<39:32>(v9730)
  t702 = extract<31:24>(v9730)
  t703 = extract<23:16>(v9730)
  t704 = extract<15:8>(v9730)
  t705 = extract<7:0>(v10074)
  t706 = (0x2 * extract<7:0>(v10074))
  t707 = (0x3 * extract<7:0>(v10074))
  t708 = (0x4 * extract<7:0>(v10074))
  t709 = (0x5 * extract<7:0>(v10074))
  t710 = (0x6 * extract<7:0>(v10074))
  t711 = (0x7 * extract<7:0>(v10074))
  t712 = (0x8 * extract<7:0>(v10074))
  t713 = (0x9 * extract<7:0>(v10074))
  t714 = (0xa * extract<7:0>(v10074))
  t715 = (0xb * extract<7:0>(v10074))
  t716 = (0xc * extract<7:0>(v10074))
  t717 = (0xd * extract<7:0>(v10074))
  t718 = (0xe * extract<7:0>(v10074))
  t719 = (0xf * extract<7:0>(v10074))
  t720 = (0x10 * extract<7:0>(v10074))
  t721 = (0x11 * extract<7:0>(v10074))
  t722 = (0x12 * extract<7:0>(v10074))
  t723 = (0x13 * extract<7:0>(v10074))
  t724 = (0x14 * extract<7:0>(v10074))
  t725 = (0x15 * extract<7:0>(v10074))
  t726 = (0x16 * extract<7:0>(v10074))
  t727 = (0x17 * extract<7:0>(v10074))
  t728 = (0x18 * extract<7:0>(v10074))
  t729 = (0x19 * extract<7:0>(v10074))
  t730 = (0x1a * extract<7:0>(v10074))
  t731 = (0x1b * extract<7:0>(v10074))
  t732 = (0x1c * extract<7:0>(v10074))
  t733 = (0x1d * extract<7:0>(v10074))
  t734 = (0x1e * extract<7:0>(v10074))
  t735 = (0x1f * extract<7:0>(v10074))
  t736 = (0x20 * extract<7:0>(v10074))
  t737 = (0x21 * extract<7:0>(v10074))
  t738 = (0x22 * extract<7:0>(v10074))
  t739 = (0x23 * extract<7:0>(v10074))
  t740 = (0x24 * extract<7:0>(v10074))
  t741 = (0x25 * extract<7:0>(v10074))
  t742 = (0x26 * extract<7:0>(v10074))
  t743 = (0x27 * extract<7:0>(v10074))
  t744 = (0x28 * extract<7:0>(v10074))
  t745 = (0x29 * extract<7:0>(v10074))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b28c26: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141339711: mov rbp, rsp
    rbp = v2770;

    // 0x14133971b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141339763: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141339786: imul rdi, rsi
    rdi = v2893;

    // 0x1413397b4: mov r14, rax
    r14 = v2926;

    // 0x1413397cf: mov rdx, r8
    rdx = v2994;

    // 0x1413397d9: mov r13, rax
    r13 = v2926;

    // 0x141339810: mov r15, rax
    r15 = v2926;

    // 0x141339813: mov rdx, rax
    rdx = v2926;

    // 0x141339897: mov rax, r11
    rax = v3262;

    // 0x1413398a0: imul rax, rcx
    rax = v3266;

    // 0x1413398a4: mov rdi, rcx
    rdi = v3274;

    // 0x1413398b1: mov r15, rdx
    r15 = v3095;

    // 0x141339904: mov r9, qword ptr [rbp - 0x38]
    r9 = v3097;

    // 0x14133991f: mov rcx, r11
    rcx = v3262;

    // 0x141339925: imul rcx, rdi
    rcx = v3464;

    // 0x141339974: mov r12, r9
    r12 = v3423;

    // 0x141339991: mov r10, r11
    r10 = v3262;

    // 0x141339994: mov rcx, r11
    rcx = v3262;

    // 0x14133999a: imul rcx, rdi
    rcx = v3640;

    // 0x1413399af: mov rdx, r15
    rdx = v3295;

    // 0x1413399c2: mov r11, r9
    r11 = v3693;

    // 0x141339a04: mov r11, r12
    r11 = v3597;

    // 0x141339a21: mov rcx, r10
    rcx = v3636;

    // 0x141339a27: imul rcx, rdi
    rcx = v3829;

    // 0x141339a2b: mov r10, rdi
    r10 = v3280;

    // 0x141339a7f: mov rcx, r11
    rcx = v3788;

    // 0x141339a8a: mov r11, rax
    r11 = v3942;

    // 0x141339aa3: imul rax, r10
    rax = v4011;

    // 0x141339af3: mov r15, rcx
    r15 = v3975;

    // 0x141339b14: imul rcx, r10
    rcx = v4196;

    // 0x141339b80: imul rdi, qword ptr [rbp - 0x28]
    rdi = v4358;

    // 0x141339b8f: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x141339ba9: imul rcx, qword ptr [rbp - 0x88]
    rcx = v4399;

    // 0x141339bda: imul rcx, r15
    rcx = v4459;

    // 0x141339be5: mov r8, qword ptr [rbp - 0x118]
    r8 = v2673;

    // 0x141339bec: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x141339bf8: mov edi, eax
    rdi = t1;

    // 0x141339bfa: and edi, ecx
    rdi = t2;

    // 0x141339bfc: lea edx, [rax + 0x58]
    rdx = t3;

    // 0x141339bff: and edx, ecx
    rdx = t4;

    // 0x141339c01: mov r11, rax
    r11 = v4484;

    // 0x141339c0b: shr r11, 0x1f
    r11 = t5;

    // 0x141339c0f: mov r12d, r11d
    r12 = t6;

    // 0x141339c12: and r12d, ecx
    r12 = t7;

    // 0x141339c17: adc r11d, 0
    r11 = t8;

    // 0x141339c1b: mov edi, r11d
    rdi = t8;

    // 0x141339c1e: shl r11, 0x1f
    r11 = t9;

    // 0x141339c22: or rdx, r11
    rdx = t10;

    // 0x141339c25: and edi, ecx
    rdi = t11;

    // 0x141339c27: mov r11, rax
    r11 = v4484;

    // 0x141339c2a: shr r11, 0x3e
    r11 = t12;

    // 0x141339c31: adc r11b, 0
    r11 = t13;

    // 0x141339c35: movzx edi, r11b
    rdi = t14;

    // 0x141339c39: shl rdi, 0x3e
    rdi = t15;

    // 0x141339c47: and rdx, rax
    rdx = t16;

    // 0x141339c4a: or rdx, rdi
    rdx = t17;

    // 0x141339c54: mov dil, byte ptr [rbp - 2]
    rdi = t18;

    // 0x141339c58: or dil, r15b
    rdi = t19;

    // 0x141339c5b: mov rax, r10
    rax = v4348;

    // 0x141339c5e: sub rax, rdx
    rax = t20;

    // 0x141339c65: imul rax, rdi
    rax = v4656;

    // 0x141339c76: mov r9, qword ptr [rbp - 0x40]
    r9 = v3667;

    // 0x141339c8e: mov r11, rax
    r11 = v4711;

    // 0x141339ccc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3097;

    // 0x141339ce6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2847;

    // 0x141339cea: imul r12, rdx
    r12 = v4835;

    // 0x141339cee: mov r11, qword ptr [r8 + 0xc0]
    r11 = v2390;

    // 0x141339cff: mov rdi, r10
    rdi = v4348;

    // 0x141339d0c: mov r10, qword ptr [rbp - 0x80]
    r10 = v2792;

    // 0x141339d26: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3210;

    // 0x141339d2d: imul r8, rcx
    r8 = v4901;

    // 0x141339d46: imul r8, r15
    r8 = v4944;

    // 0x141339db1: mov rsi, r10
    rsi = v4874;

    // 0x141339dba: imul r12, rdx
    r12 = v5098;

    // 0x141339dce: imul r8, rcx
    r8 = v5139;

    // 0x141339dd2: mov r10, rcx
    r10 = v4909;

    // 0x141339de5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2860;

    // 0x141339e09: mov r12, rsi
    r12 = v5108;

    // 0x141339e0f: imul rdx, r10
    rdx = v5190;

    // 0x141339e20: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2673;

    // 0x141339e27: mov r14, qword ptr [rbx + 0xf0]
    r14 = v2406;

    // 0x141339e2e: mov rsi, r14
    rsi = v5250;

    // 0x141339e3f: mov rax, rsi
    rax = v5254;

    // 0x141339e45: mov rdi, rax
    rdi = v5265;

    // 0x141339e55: mov r11, rax
    r11 = v5274;

    // 0x141339e8c: mov rcx, rax
    rcx = v5335;

    // 0x141339ea3: imul r8, r15
    r8 = v5371;

    // 0x141339eae: imul r11, r15
    r11 = v5282;

    // 0x141339ecd: mov r14, r12
    r14 = v5207;

    // 0x141339ed0: mov r8, qword ptr [rbx + 0x88]
    r8 = v2058;

    // 0x141339ee1: mov r12, r8
    r12 = v5431;

    // 0x141339ee4: and r12, r11
    r12 = t21;

    // 0x141339ee7: add rcx, rdi
    rcx = v5270;

    // 0x141339eed: mov rax, rcx
    rax = v5444;

    // 0x141339ef3: add rax, rax
    rax = v5462;

    // 0x141339ef6: lea r13, [rcx + r8]
    r13 = v5431;

    // 0x141339efa: mov r9, r8
    r9 = v5431;

    // 0x141339efd: mov rdi, r13
    rdi = v5477;

    // 0x141339f00: sub r13, rax
    r13 = v5477;

    // 0x141339f06: mov r8, rcx
    r8 = v5444;

    // 0x141339f14: mov rax, r9
    rax = v5479;

    // 0x141339f17: shr rax, 0x23
    rax = t22;

    // 0x141339f21: and rdi, r11
    rdi = t23;

    // 0x141339f24: mov rax, r9
    rax = v5479;

    // 0x141339f27: shr rax, 0x24
    rax = t24;

    // 0x141339f2e: adc r8d, eax
    r8 = t25;

    // 0x141339f31: and r13, r11
    r13 = t26;

    // 0x141339f37: sbb r8d, ecx
    r8 = t25;

    // 0x141339f3a: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x141339f41: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x141339f4c: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x141339f5f: mov rdx, qword ptr [rbx + 0x50]
    rdx = v2054;

    // 0x141339f63: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x141339f71: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x141339f7f: mov rcx, qword ptr [rbx + 0x100]
    rcx = v2055;

    // 0x141339f8d: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2057;

    // 0x141339f9b: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x141339fc5: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x141339fdd: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4484;

    // 0x141339fe4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2905;

    // 0x141339feb: mov rax, r8
    rax = v5596;

    // 0x141339fee: shl rax, 0x24
    rax = t27;

    // 0x141339ff2: or rax, r13
    rax = t28;

    // 0x14133a003: sub rax, rsi
    rax = t29;

    // 0x14133a010: add rcx, rax
    rcx = t30;

    // 0x14133a020: imul rcx, r15
    rcx = v5820;

    // 0x14133a024: add rax, rcx
    rax = t31;

    // 0x14133a038: mov r11, rdx
    r11 = v5656;

    // 0x14133a03b: xor r11, rax
    r11 = t32;

    // 0x14133a03e: imul r11, rax
    r11 = t33;

    // 0x14133a042: mov rcx, r11
    rcx = v5872;

    // 0x14133a045: shr rcx, 0x3c
    rcx = t34;

    // 0x14133a049: mov rsi, r11
    rsi = v5872;

    // 0x14133a04c: shr rsi, 0x20
    rsi = t35;

    // 0x14133a050: shr rsi, cl
    rsi = t36;

    // 0x14133a05d: mov r12, rdx
    r12 = v5656;

    // 0x14133a060: mov r8, rdx
    r8 = v5656;

    // 0x14133a063: xor r12, rdi
    r12 = t37;

    // 0x14133a066: imul r12, rdi
    r12 = t38;

    // 0x14133a06a: mov rcx, r12
    rcx = v5914;

    // 0x14133a06d: shr rcx, 0x3c
    rcx = t39;

    // 0x14133a071: mov rdx, r12
    rdx = v5914;

    // 0x14133a074: shr rdx, 0x20
    rdx = t40;

    // 0x14133a078: shr rdx, cl
    rdx = t41;

    // 0x14133a07b: xor rsi, r11
    rsi = t42;

    // 0x14133a07e: imul rsi, rax
    rsi = t43;

    // 0x14133a082: xor rdx, r12
    rdx = t44;

    // 0x14133a085: imul rdx, rdi
    rdx = t45;

    // 0x14133a089: xor rsi, rdx
    rsi = t46;

    // 0x14133a096: add rax, rsi
    rax = t47;

    // 0x14133a0a3: mov rdi, r8
    rdi = v5905;

    // 0x14133a0a6: xor rdi, rsi
    rdi = t48;

    // 0x14133a0a9: imul rdi, rsi
    rdi = t49;

    // 0x14133a0ad: mov rcx, rdi
    rcx = v5993;

    // 0x14133a0b0: shr rcx, 0x3c
    rcx = t50;

    // 0x14133a0b4: mov r11, rdi
    r11 = v5993;

    // 0x14133a0b7: shr r11, 0x20
    r11 = t51;

    // 0x14133a0bb: shr r11, cl
    r11 = t52;

    // 0x14133a0be: xor r11, rdi
    r11 = t53;

    // 0x14133a0c1: imul r11, rsi
    r11 = t54;

    // 0x14133a0c5: xor r11, rdx
    r11 = t55;

    // 0x14133a0d2: xor rdi, r11
    rdi = t56;

    // 0x14133a0df: mov r11, r8
    r11 = v5905;

    // 0x14133a0e9: xor r11, rsi
    r11 = t57;

    // 0x14133a0ec: imul r11, rsi
    r11 = t58;

    // 0x14133a0f0: mov rcx, r11
    rcx = v6071;

    // 0x14133a0f3: shr rcx, 0x3c
    rcx = t59;

    // 0x14133a0f7: mov r12, r11
    r12 = v6071;

    // 0x14133a0fa: shr r12, 0x20
    r12 = t60;

    // 0x14133a0fe: shr r12, cl
    r12 = t61;

    // 0x14133a101: xor r12, r11
    r12 = t62;

    // 0x14133a104: imul r12, rsi
    r12 = t63;

    // 0x14133a108: xor r12, rdx
    r12 = t64;

    // 0x14133a115: xor rcx, r12
    rcx = t65;

    // 0x14133a11a: or rcx, rdi
    rcx = t66;

    // 0x14133a11d: sete sil
    rsi = t67;

    // 0x14133a12b: mov r11, r8
    r11 = v5905;

    // 0x14133a12e: xor r11, rdi
    r11 = t68;

    // 0x14133a131: imul r11, rdi
    r11 = t69;

    // 0x14133a135: mov rcx, r11
    rcx = v6154;

    // 0x14133a138: shr rcx, 0x3c
    rcx = t70;

    // 0x14133a13c: mov r12, r11
    r12 = v6154;

    // 0x14133a13f: shr r12, 0x20
    r12 = t71;

    // 0x14133a143: shr r12, cl
    r12 = t72;

    // 0x14133a146: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3234;

    // 0x14133a14a: mov r8, qword ptr [rbp - 0x68]
    r8 = v3150;

    // 0x14133a14e: mov r9, qword ptr [rbp - 0x60]
    r9 = v3276;

    // 0x14133a156: xor r12, r11
    r12 = t73;

    // 0x14133a159: imul r12, rdi
    r12 = t74;

    // 0x14133a15d: xor r12, rdx
    r12 = t75;

    // 0x14133a16f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3444;

    // 0x14133a173: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3472;

    // 0x14133a177: mov rcx, qword ptr [rdi + rcx]
    rcx = v6183;

    // 0x14133a182: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3618;

    // 0x14133a189: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3648;

    // 0x14133a190: mov rcx, qword ptr [rdi + rcx]
    rcx = v6183;

    // 0x14133a19b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3809;

    // 0x14133a1a2: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3837;

    // 0x14133a1a9: mov rcx, qword ptr [rdi + rcx]
    rcx = v6183;

    // 0x14133a1b4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4019;

    // 0x14133a1bb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3991;

    // 0x14133a1c2: mov rcx, qword ptr [rcx + rdi]
    rcx = v6183;

    // 0x14133a1cd: sete dl
    rdx = t76;

    // 0x14133a1d0: mov r9, rdx
    r9 = v6303;

    // 0x14133a1dd: mov r13, qword ptr [rbp - 0x40]
    r13 = v3667;

    // 0x14133a1e1: mov r8, r13
    r8 = v6309;

    // 0x14133a1eb: mov rcx, r8
    rcx = v6320;

    // 0x14133a1f2: mov rdx, r8
    rdx = v6320;

    // 0x14133a1fc: and r9d, esi
    r9 = t77;

    // 0x14133a217: mov rdi, r13
    rdi = v6309;

    // 0x14133a221: mov rcx, rdi
    rcx = v6390;

    // 0x14133a228: mov r11, rdi
    r11 = v6390;

    // 0x14133a22f: shr r11, cl
    r11 = v6405;

    // 0x14133a239: imul rax, r9
    rax = t78;

    // 0x14133a23d: mov r12, qword ptr [rbp - 0x28]
    r12 = v2847;

    // 0x14133a251: sub rsi, rax
    rsi = t79;

    // 0x14133a25b: imul rsi, rcx
    rsi = v6447;

    // 0x14133a27d: mov r11, r13
    r11 = v6309;

    // 0x14133a287: mov rcx, r11
    rcx = v6503;

    // 0x14133a28e: mov r14, r11
    r14 = v6503;

    // 0x14133a295: shr r14, cl
    r14 = v6518;

    // 0x14133a298: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4176;

    // 0x14133a29f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4204;

    // 0x14133a2a6: mov rcx, qword ptr [r9 + rcx]
    rcx = v6183;

    // 0x14133a2b1: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4440;

    // 0x14133a2b8: mov r9, qword ptr [rbp - 0x90]
    r9 = v4467;

    // 0x14133a2bf: mov r15, qword ptr [r9 + rcx]
    r15 = v6183;

    // 0x14133a2ef: mov r10, r13
    r10 = v6309;

    // 0x14133a2f2: mov r11, r13
    r11 = v6309;

    // 0x14133a2fc: mov rcx, r11
    rcx = v6610;

    // 0x14133a303: mov rbx, r11
    rbx = v6610;

    // 0x14133a30d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4627;

    // 0x14133a314: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4666;

    // 0x14133a342: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4925;

    // 0x14133a349: mov r8, qword ptr [rbp - 0x98]
    r8 = v4952;

    // 0x14133a350: mov r13, qword ptr [r8 + rcx]
    r13 = v6553;

    // 0x14133a358: mov r9, rdi
    r9 = v6712;

    // 0x14133a365: mov r8, r10
    r8 = v6599;

    // 0x14133a36f: mov rcx, r8
    rcx = v6727;

    // 0x14133a376: mov r10, r8
    r10 = v6727;

    // 0x14133a398: add rsi, rax
    rsi = t80;

    // 0x14133a39b: mov rax, r10
    rax = v6785;

    // 0x14133a39e: sub rax, rsi
    rax = t81;

    // 0x14133a3ab: add rdi, rax
    rdi = t82;

    // 0x14133a3b2: add rdi, rsi
    rdi = v6803;

    // 0x14133a3bf: mov rdx, r13
    rdx = v6710;

    // 0x14133a3c9: mov rcx, rdx
    rcx = v6854;

    // 0x14133a3d0: mov r8, rdx
    r8 = v6854;

    // 0x14133a3e7: mov r9, r13
    r9 = v6710;

    // 0x14133a3f1: mov rcx, r9
    rcx = v6901;

    // 0x14133a3f8: mov rdx, r9
    rdx = v6901;

    // 0x14133a40d: mov r11, qword ptr [rbp - 0x88]
    r11 = v3210;

    // 0x14133a417: mov r12, qword ptr [rbp - 0x80]
    r12 = v2792;

    // 0x14133a41e: mov rsi, rdi
    rsi = v6835;

    // 0x14133a421: neg rsi
    rsi = t83;

    // 0x14133a42e: sub r15, rdi
    r15 = t84;

    // 0x14133a438: imul r15, rax
    r15 = v6970;

    // 0x14133a458: mov rbx, rcx
    rbx = v7029;

    // 0x14133a46c: mov r9, r13
    r9 = v6710;

    // 0x14133a476: mov rcx, r9
    rcx = v7055;

    // 0x14133a47d: mov r10, r9
    r10 = v7055;

    // 0x14133a4a5: sete r14b
    r14 = t85;

    // 0x14133a4ba: mov r9, r13
    r9 = v6710;

    // 0x14133a4c4: mov rcx, r9
    rcx = v7139;

    // 0x14133a4cb: mov r10, r9
    r10 = v7139;

    // 0x14133a511: mov r9, r13
    r9 = v6710;

    // 0x14133a51b: mov rcx, r9
    rcx = v7249;

    // 0x14133a522: mov r10, r9
    r10 = v7249;

    // 0x14133a53d: mov rcx, rsi
    rcx = v6960;

    // 0x14133a540: sub rcx, r15
    rcx = t86;

    // 0x14133a54d: add rdx, rcx
    rdx = t87;

    // 0x14133a55a: add rdx, r10
    rdx = t88;

    // 0x14133a561: sub rsi, r15
    rsi = t89;

    // 0x14133a564: sub rsi, rdx
    rsi = v7359;

    // 0x14133a571: mov rax, qword ptr [rbp - 0x120]
    rax = v5710;

    // 0x14133a578: mov r10, rax
    r10 = v7377;

    // 0x14133a57b: xor r10, r8
    r10 = t90;

    // 0x14133a57e: imul r10, r8
    r10 = t91;

    // 0x14133a582: mov rcx, r10
    rcx = v7388;

    // 0x14133a585: shr rcx, 0x3c
    rcx = t92;

    // 0x14133a589: mov rbx, r10
    rbx = v7388;

    // 0x14133a58c: shr rbx, 0x20
    rbx = t93;

    // 0x14133a590: shr rbx, cl
    rbx = t94;

    // 0x14133a59d: add r9, rsi
    r9 = t95;

    // 0x14133a5a0: xor rbx, r10
    rbx = t96;

    // 0x14133a5a3: imul rbx, r8
    rbx = t97;

    // 0x14133a5b1: mov r8, rax
    r8 = v7377;

    // 0x14133a5b4: xor r8, rsi
    r8 = t98;

    // 0x14133a5b7: imul r8, rsi
    r8 = t99;

    // 0x14133a5bb: mov rcx, r8
    rcx = v7449;

    // 0x14133a5be: shr rcx, 0x3c
    rcx = t100;

    // 0x14133a5c2: mov r10, r8
    r10 = v7449;

    // 0x14133a5c5: shr r10, 0x20
    r10 = t101;

    // 0x14133a5c9: shr r10, cl
    r10 = t102;

    // 0x14133a5cc: xor r10, r8
    r10 = t103;

    // 0x14133a5cf: imul r10, rsi
    r10 = t104;

    // 0x14133a5d3: xor r10, rbx
    r10 = t105;

    // 0x14133a5e0: xor rsi, r10
    rsi = t106;

    // 0x14133a5ed: mov r10, rax
    r10 = v7377;

    // 0x14133a5f0: xor r10, r8
    r10 = t107;

    // 0x14133a5f3: imul r10, r8
    r10 = t108;

    // 0x14133a5f7: mov rcx, r10
    rcx = v7516;

    // 0x14133a5fa: shr rcx, 0x3c
    rcx = t109;

    // 0x14133a5fe: mov r11, r10
    r11 = v7516;

    // 0x14133a601: shr r11, 0x20
    r11 = t110;

    // 0x14133a605: shr r11, cl
    r11 = t111;

    // 0x14133a608: xor r11, r10
    r11 = t112;

    // 0x14133a60b: imul r11, r8
    r11 = t113;

    // 0x14133a60f: xor r11, rbx
    r11 = t114;

    // 0x14133a61c: xor rcx, r11
    rcx = t115;

    // 0x14133a61f: mov r14, qword ptr [rbp - 0x128]
    r14 = v4436;

    // 0x14133a634: imul r9, r8
    r9 = v7419;

    // 0x14133a638: or rcx, rsi
    rcx = t116;

    // 0x14133a63b: sete sil
    rsi = t117;

    // 0x14133a649: mov r10, rax
    r10 = v7377;

    // 0x14133a64c: xor r10, r8
    r10 = t118;

    // 0x14133a64f: imul r10, r8
    r10 = t119;

    // 0x14133a653: mov rcx, r10
    rcx = v7620;

    // 0x14133a656: shr rcx, 0x3c
    rcx = t120;

    // 0x14133a65a: mov r11, r10
    r11 = v7620;

    // 0x14133a65d: shr r11, 0x20
    r11 = t121;

    // 0x14133a661: shr r11, cl
    r11 = t122;

    // 0x14133a664: xor r11, r10
    r11 = t123;

    // 0x14133a667: imul r11, r8
    r11 = t124;

    // 0x14133a66b: and sil, r14b
    rsi = t125;

    // 0x14133a66e: xor r11, rbx
    r11 = t126;

    // 0x14133a681: sete r8b
    r8 = t127;

    // 0x14133a685: mov r11, r8
    r11 = v7691;

    // 0x14133a692: xor rax, r8
    rax = t128;

    // 0x14133a695: imul rax, r8
    rax = t129;

    // 0x14133a699: mov rcx, rax
    rcx = v7704;

    // 0x14133a69c: shr rcx, 0x3c
    rcx = t130;

    // 0x14133a6a0: mov r14, rax
    r14 = v7704;

    // 0x14133a6a3: shr r14, 0x20
    r14 = t131;

    // 0x14133a6a7: shr r14, cl
    r14 = t132;

    // 0x14133a6aa: xor r14, rax
    r14 = t133;

    // 0x14133a6ad: imul r14, r8
    r14 = t134;

    // 0x14133a6b1: xor r14, rbx
    r14 = t135;

    // 0x14133a6bb: mov rcx, r14
    rcx = v7744;

    // 0x14133a6be: sub rcx, rdi
    rcx = t136;

    // 0x14133a6c1: sub rcx, r15
    rcx = t137;

    // 0x14133a6c4: sub rcx, r9
    rcx = t138;

    // 0x14133a6c7: sub rcx, rdx
    rcx = v7780;

    // 0x14133a6d4: add r8, rcx
    r8 = t139;

    // 0x14133a6d7: movzx ecx, sil
    rcx = t140;

    // 0x14133a6db: and r11d, ecx
    r11 = t141;

    // 0x14133a6de: add rdi, qword ptr [rbp - 0x38]
    rdi = t142;

    // 0x14133a6e2: add rdi, r15
    rdi = t143;

    // 0x14133a6e5: add rdi, rdx
    rdi = v7826;

    // 0x14133a6e8: add rdi, r9
    rdi = t144;

    // 0x14133a6f5: add rax, rdi
    rax = t145;

    // 0x14133a6f8: imul r8, r11
    r8 = t146;

    // 0x14133a6fc: add rax, r8
    rax = t147;

    // 0x14133a706: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6455;

    // 0x14133a70a: or rcx, qword ptr [rbp - 0x28]
    rcx = v7883;

    // 0x14133a712: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5617;

    // 0x14133a719: imul rcx, rdx
    rcx = v7903;

    // 0x14133a727: imul rax, rcx
    rax = t148;

    // 0x14133a735: imul r14, rcx
    r14 = t149;

    // 0x14133a739: mov rcx, rdx
    rcx = v7903;

    // 0x14133a73c: add rax, rdx
    rax = t150;

    // 0x14133a73f: mov rdx, r14
    rdx = v7917;

    // 0x14133a742: sub rdx, rcx
    rdx = t151;

    // 0x14133a745: mov r9, qword ptr [rbp - 0x50]
    r9 = v7329;

    // 0x14133a749: mov rcx, r9
    rcx = v7941;

    // 0x14133a74c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6978;

    // 0x14133a750: or rcx, rdi
    rcx = v7945;

    // 0x14133a753: mov r10, rcx
    r10 = v7947;

    // 0x14133a756: mov r8, r12
    r8 = v6949;

    // 0x14133a762: mov rsi, r13
    rsi = v6710;

    // 0x14133a768: add rsi, rdx
    rsi = t152;

    // 0x14133a76b: imul rsi, r10
    rsi = v7984;

    // 0x14133a76f: mov rbx, r10
    rbx = v7954;

    // 0x14133a779: add rax, rsi
    rax = t153;

    // 0x14133a77c: mov r10, qword ptr [rbp - 0x30]
    r10 = v5643;

    // 0x14133a780: add rdx, r10
    rdx = t154;

    // 0x14133a783: sub rdx, rsi
    rdx = t155;

    // 0x14133a786: sub r14, rsi
    r14 = t156;

    // 0x14133a789: mov r12, qword ptr [rbp - 0x48]
    r12 = v7583;

    // 0x14133a78d: imul rdx, r12
    rdx = v8027;

    // 0x14133a791: add rax, rdx
    rax = t157;

    // 0x14133a794: sub r14, rdx
    r14 = t158;

    // 0x14133a797: imul r14, r11
    r14 = t159;

    // 0x14133a79b: add r14, rax
    r14 = t160;

    // 0x14133a7a5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5630;

    // 0x14133a7ac: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5684;

    // 0x14133a7b3: sub rdx, rcx
    rdx = t161;

    // 0x14133a7b6: imul rdx, rbx
    rdx = v8092;

    // 0x14133a7c4: mov rsi, r8
    rsi = v7956;

    // 0x14133a7ca: sub rax, rcx
    rax = t162;

    // 0x14133a7cd: sub rax, rdx
    rax = t163;

    // 0x14133a7da: add r15, rax
    r15 = t164;

    // 0x14133a7dd: imul r15, r12
    r15 = v8133;

    // 0x14133a7e1: add r15, rdx
    r15 = t165;

    // 0x14133a7e4: add rcx, r15
    rcx = t166;

    // 0x14133a7e7: neg r15
    r15 = t167;

    // 0x14133a7f1: imul r15, r11
    r15 = t168;

    // 0x14133a7f5: add r15, rcx
    r15 = t169;

    // 0x14133a7f8: mov al, byte ptr [rbp - 0x70]
    rax = t170;

    // 0x14133a7fb: or al, byte ptr [rbp - 0x60]
    rax = t170;

    // 0x14133a7fe: mov cl, byte ptr [rbp - 0x68]
    rcx = t171;

    // 0x14133a801: mov dl, byte ptr [rbp - 1]
    rdx = t172;

    // 0x14133a804: or cl, dl
    rcx = t171;

    // 0x14133a806: or cl, al
    rcx = t171;

    // 0x14133a817: and cl, al
    rcx = t173;

    // 0x14133a819: or r11, r12
    r11 = t174;

    // 0x14133a823: mov r12, r11
    r12 = v8250;

    // 0x14133a826: or r12, rdi
    r12 = t175;

    // 0x14133a82c: or r12, rax
    r12 = v8270;

    // 0x14133a82f: mov rax, r10
    rax = v8017;

    // 0x14133a832: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6536;

    // 0x14133a83c: or r12, r9
    r12 = v8279;

    // 0x14133a83f: imul rax, r12
    rax = t176;

    // 0x14133a843: add rax, rcx
    rax = t177;

    // 0x14133a84a: mov rax, qword ptr [rbp - 0x10]
    rax = v5479;

    // 0x14133a84e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6290;

    // 0x14133a855: sub rax, rcx
    rax = t178;

    // 0x14133a858: imul rax, r12
    rax = t179;

    // 0x14133a85c: add rax, rcx
    rax = t180;

    // 0x14133a872: imul rax, r12
    rax = t181;

    // 0x14133a876: add rax, qword ptr [rbp - 0x40]
    rax = t182;

    // 0x14133a87e: mov rsi, r13
    rsi = v6710;

    // 0x14133a883: mov r14, qword ptr [rbp - 0x158]
    r14 = v5905;

    // 0x14133a88a: or eax, r14d
    rax = t183;

    // 0x14133a88d: lea r9d, [r14 + r13]
    r9 = t184;

    // 0x14133a891: mov edi, r9d
    rdi = t184;

    // 0x14133a894: sub r9d, eax
    r9 = t185;

    // 0x14133a897: mov r13, r14
    r13 = v8396;

    // 0x14133a89a: sub r13, rsi
    r13 = t186;

    // 0x14133a89d: imul r13, r12
    r13 = t187;

    // 0x14133a8a1: add r13, rsi
    r13 = t188;

    // 0x14133a8ad: and edi, ecx
    rdi = t189;

    // 0x14133a8af: and r9d, ecx
    r9 = t190;

    // 0x14133a8b8: mov rdx, r14
    rdx = v8396;

    // 0x14133a8bb: shr rdx, 0x1f
    rdx = t191;

    // 0x14133a8bf: mov r10, rsi
    r10 = v8392;

    // 0x14133a8cc: lea ebx, [r10 + rdx]
    rbx = t192;

    // 0x14133a8d0: or r10d, edx
    r10 = t193;

    // 0x14133a8d7: seta cl
    rcx = t194;

    // 0x14133a8df: seta al
    rax = t195;

    // 0x14133a8e2: add ebx, ecx
    rbx = t196;

    // 0x14133a8e4: mov edi, ebx
    rdi = t196;

    // 0x14133a8e6: and edi, r8d
    rdi = t197;

    // 0x14133a8e9: sub ebx, r10d
    rbx = t198;

    // 0x14133a8ec: sub ebx, eax
    rbx = t199;

    // 0x14133a8ee: and r8d, ebx
    r8 = t200;

    // 0x14133a8f1: shl rbx, 0x1f
    rbx = t201;

    // 0x14133a8f5: or r9, rbx
    r9 = t202;

    // 0x14133a8fc: shr r14, 0x3e
    r14 = t203;

    // 0x14133a902: or bl, r14b
    rbx = t204;

    // 0x14133a908: seta r11b
    r11 = t205;

    // 0x14133a90c: add edx, ecx
    rdx = t206;

    // 0x14133a914: sete dl
    rdx = t207;

    // 0x14133a917: and cl, dl
    rcx = t208;

    // 0x14133a919: or cl, r11b
    rcx = t209;

    // 0x14133a91f: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5352;

    // 0x14133a926: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5379;

    // 0x14133a92d: mov rdx, qword ptr [rdi + rdx]
    rdx = v6553;

    // 0x14133a935: seta dl
    rdx = t210;

    // 0x14133a938: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v5221;

    // 0x14133a93f: mov r8, qword ptr [rbp - 0x188]
    r8 = v5394;

    // 0x14133a946: mov r11, qword ptr [rbp - 0x160]
    r11 = v5842;

    // 0x14133a951: add r10d, eax
    r10 = t211;

    // 0x14133a954: neg r10d
    r10 = t212;

    // 0x14133a95e: sete dil
    rdi = t213;

    // 0x14133a962: add sil, r14b
    rsi = t214;

    // 0x14133a965: add sil, cl
    rsi = t215;

    // 0x14133a968: and al, dil
    rax = t216;

    // 0x14133a96b: or al, dl
    rax = t217;

    // 0x14133a96d: add al, bl
    rax = t218;

    // 0x14133a96f: sub sil, al
    rsi = t219;

    // 0x14133a97c: and r9, rax
    r9 = t220;

    // 0x14133a97f: movzx eax, sil
    rax = t221;

    // 0x14133a983: shl rax, 0x3e
    rax = t222;

    // 0x14133a987: or r9, rax
    r9 = t223;

    // 0x14133a98a: mov rax, qword ptr [rbp - 0x90]
    rax = v7209;

    // 0x14133a9a9: mov r11, qword ptr [rbp - 0x118]
    r11 = v2673;

    // 0x14133a9b0: mov rbx, qword ptr [rbp - 0x150]
    rbx = v7864;

    // 0x14133a9ba: mov rdx, qword ptr [rbp - 0x140]
    rdx = v8069;

    // 0x14133a9c9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8309;

    // 0x14133a9d5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8344;

    // 0x14133a9e0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8373;

    // 0x14133a9f6: or rax, qword ptr [rbp - 0xe8]
    rax = v8250;

    // 0x14133a9fd: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5658;

    // 0x14133aa04: sub rcx, r9
    rcx = t224;

    // 0x14133aa07: imul rcx, rax
    rcx = t225;

    // 0x14133aa0b: add rcx, r9
    rcx = t226;

    // 0x14133aa1f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4484;

    // 0x14133aa26: imul rax, rdx
    rax = t227;

    // 0x14133aa2a: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v5250;

    // 0x14133aa31: sub rax, rsi
    rax = v8989;

    // 0x14133aa34: mov r10, qword ptr [rbp - 0x20]
    r10 = v7885;

    // 0x14133aa38: imul rax, r10
    rax = v8995;

    // 0x14133aa3c: add rsi, rax
    rsi = v9005;

    // 0x14133aa3f: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v5671;

    // 0x14133aa46: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6553;

    // 0x14133aa4d: sub rcx, rdi
    rcx = t228;

    // 0x14133aa50: imul rcx, r12
    rcx = t229;

    // 0x14133aa54: add rcx, rdi
    rcx = t230;

    // 0x14133aa57: mov r8, rcx
    r8 = v9033;

    // 0x14133aa5a: mov rcx, rdi
    rcx = v9019;

    // 0x14133aa5d: sub rcx, rsi
    rcx = t231;

    // 0x14133aa60: mov r13, qword ptr [rbp - 0xd0]
    r13 = v7954;

    // 0x14133aa67: imul rcx, r13
    rcx = v9045;

    // 0x14133aa6b: mov rdi, qword ptr [rbp - 0x198]
    rdi = v5784;

    // 0x14133aa72: sub rdi, rsi
    rdi = t232;

    // 0x14133aa75: add rsi, rcx
    rsi = t233;

    // 0x14133aa78: sub rdi, rcx
    rdi = t234;

    // 0x14133aa7b: add rcx, rax
    rcx = t235;

    // 0x14133aa7e: mov r9, qword ptr [rbp - 0x48]
    r9 = v7583;

    // 0x14133aa82: imul rdi, r9
    rdi = v9077;

    // 0x14133aa86: add rsi, rdi
    rsi = t236;

    // 0x14133aa89: add rcx, rdi
    rcx = t237;

    // 0x14133aa8c: neg rcx
    rcx = t238;

    // 0x14133aa8f: mov r14, qword ptr [rbp - 0x148]
    r14 = v7811;

    // 0x14133aa96: imul rcx, r14
    rcx = t239;

    // 0x14133aa9a: add rcx, rsi
    rcx = t240;

    // 0x14133aaab: mov rax, qword ptr [rbp - 0x1b0]
    rax = v5697;

    // 0x14133aab2: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6256;

    // 0x14133aab9: sub rax, rcx
    rax = t241;

    // 0x14133aabc: imul rax, r12
    rax = t242;

    // 0x14133aac0: add rax, rcx
    rax = t243;

    // 0x14133aaca: mov rax, rdx
    rax = v8987;

    // 0x14133aacd: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6239;

    // 0x14133aad4: sub rax, rcx
    rax = t244;

    // 0x14133aad7: imul rax, r12
    rax = t245;

    // 0x14133aadb: add rax, rcx
    rax = t246;

    // 0x14133aae5: mov rax, qword ptr [rbp - 0x120]
    rax = v5710;

    // 0x14133aaec: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6273;

    // 0x14133aaf3: sub rax, rcx
    rax = t247;

    // 0x14133aaf6: imul rax, r12
    rax = t248;

    // 0x14133aafa: add rax, rcx
    rax = t249;

    // 0x14133ab10: mov rax, qword ptr [rbp - 0x88]
    rax = v3210;

    // 0x14133ab17: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4436;

    // 0x14133ab26: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7029;

    // 0x14133ab47: mov r15, qword ptr [rbp - 0x80]
    r15 = v2792;

    // 0x14133ab4e: or rax, r14
    rax = t250;

    // 0x14133ab54: or rax, rcx
    rax = v9345;

    // 0x14133ab57: or rax, rdx
    rax = v9354;

    // 0x14133ab64: imul rcx, rax
    rcx = t251;

    // 0x14133ab72: mul rdx
    rax = t252;
    rdx = t253;

    // 0x14133ab75: add rdx, rcx
    rdx = t254;

    // 0x14133ab82: add rax, rcx
    rax = t255;

    // 0x14133ab8f: adc rcx, rdx
    rcx = t256;

    // 0x14133ab92: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v5736;

    // 0x14133ab9d: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v5723;

    // 0x14133abab: add rdx, rsi
    rdx = v9417;

    // 0x14133abae: add rdx, rcx
    rdx = v9411;

    // 0x14133abbf: mov r8, r10
    r8 = v9003;

    // 0x14133abc2: mov rdx, r10
    rdx = v9003;

    // 0x14133abc5: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v5749;

    // 0x14133abcc: imul rdx, rsi
    rdx = v9468;

    // 0x14133abda: imul rax, rdx
    rax = t257;

    // 0x14133abe8: imul rcx, rdx
    rcx = t258;

    // 0x14133abec: add rax, rsi
    rax = t259;

    // 0x14133abef: mov rdx, rcx
    rdx = v9482;

    // 0x14133abf2: sub rdx, rsi
    rdx = t260;

    // 0x14133abf5: mov r10, qword ptr [rbp - 0x40]
    r10 = v8679;

    // 0x14133abf9: lea rsi, [rdx + r10]
    rsi = t261;

    // 0x14133abfd: imul rsi, r13
    rsi = v9506;

    // 0x14133ac0e: mov r12, r15
    r12 = v9336;

    // 0x14133ac11: add rdi, rdx
    rdi = t262;

    // 0x14133ac14: sub rdi, rsi
    rdi = t263;

    // 0x14133ac21: add rdx, rdi
    rdx = t264;

    // 0x14133ac24: add rax, rsi
    rax = t265;

    // 0x14133ac27: sub rcx, rsi
    rcx = t266;

    // 0x14133ac2a: imul rdx, r9
    rdx = v9541;

    // 0x14133ac2e: add rax, rdx
    rax = t267;

    // 0x14133ac31: sub rcx, rdx
    rcx = t268;

    // 0x14133ac34: imul rcx, r14
    rcx = t269;

    // 0x14133ac38: add rcx, rax
    rcx = t270;

    // 0x14133ac42: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5604;

    // 0x14133ac46: mov rcx, r10
    rcx = v9504;

    // 0x14133ac59: imul rax, r8
    rax = v9622;

    // 0x14133ac5d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7289;

    // 0x14133ac74: mov r15, qword ptr [rbp - 0x50]
    r15 = v7329;

    // 0x14133ac7c: mov r10, qword ptr [rbp - 0x138]
    r10 = v4849;

    // 0x14133ac83: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7744;

    // 0x14133ac8a: add rdx, r10
    rdx = t271;

    // 0x14133ac8d: sub rdx, rax
    rdx = t272;

    // 0x14133ac90: sub rdx, rcx
    rdx = v9672;

    // 0x14133ac93: mov rdi, rdx
    rdi = v9680;

    // 0x14133aca0: add rdx, rdi
    rdx = t273;

    // 0x14133aca6: add rax, rcx
    rax = v9700;

    // 0x14133acb6: imul rdx, r14
    rdx = t274;

    // 0x14133acba: add rcx, rdx
    rcx = t275;

    // 0x14133acfb: mov rdx, rsi
    rdx = v9608;

    // 0x14133ad0e: add rcx, rax
    rcx = v9805;

    // 0x14133ad22: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6350;

    // 0x14133ad29: imul rax, rcx
    rax = t276;

    // 0x14133ad37: imul rdx, rcx
    rdx = t277;

    // 0x14133ad45: add rcx, rdx
    rcx = t278;

    // 0x14133ad48: imul rcx, r8
    rcx = v9848;

    // 0x14133ad4c: sub rdx, rcx
    rdx = t279;

    // 0x14133ad59: add rsi, rdx
    rsi = t280;

    // 0x14133ad5c: imul rsi, qword ptr [rbp - 0x58]
    rsi = v9870;

    // 0x14133ad61: sub rdx, rsi
    rdx = t281;

    // 0x14133ad6e: add rdi, rdx
    rdi = t282;

    // 0x14133ad75: sub rdx, rdi
    rdx = v9882;

    // 0x14133ad82: add r8, rdx
    r8 = t283;

    // 0x14133ad85: imul r8, r9
    r8 = v9914;

    // 0x14133ad89: sub rdx, r8
    rdx = t284;

    // 0x14133ad96: add r9, rdx
    r9 = t285;

    // 0x14133ad99: imul r9, r14
    r9 = t286;

    // 0x14133ad9d: add rax, r10
    rax = t287;

    // 0x14133ada0: add rax, rcx
    rax = t288;

    // 0x14133ada3: add rax, rsi
    rax = t289;

    // 0x14133ada6: add rax, rdi
    rax = v9964;

    // 0x14133ada9: add rax, r8
    rax = t290;

    // 0x14133adac: add rax, r9
    rax = t291;

    // 0x14133adb9: add rcx, rax
    rcx = t292;

    // 0x14133adbc: add rcx, rbx
    rcx = t293;

    // 0x14133adbf: mov r12, r11
    r12 = v8838;

    // 0x14133adc9: pop rbp
    rbp = v2057;

    // 0x14043f751: mov rsp, r12
    rsp = v10014;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8853;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8184;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8877;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8434;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8901;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8966;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9129;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9041;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9175;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9210;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9245;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9589;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043f761: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t294;
    *(uint8_t*)0x7fff001fee4e = t295;
    *(uint8_t*)0x7fff001fee4d = t296;
    *(uint8_t*)0x7fff001fee4c = t297;
    *(uint8_t*)0x7fff001fee4b = t298;
    *(uint8_t*)0x7fff001fee4a = t299;
    *(uint8_t*)0x7fff001fee49 = t300;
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
    *(uint8_t*)0x7fff001fee77 = t301;
    *(uint8_t*)0x7fff001fee76 = t302;
    *(uint8_t*)0x7fff001fee75 = t303;
    *(uint8_t*)0x7fff001fee74 = t304;
    *(uint8_t*)0x7fff001fee73 = t305;
    *(uint8_t*)0x7fff001fee72 = t306;
    *(uint8_t*)0x7fff001fee71 = t307;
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
    *(uint8_t*)0x7fff001fee97 = t308;
    *(uint8_t*)0x7fff001fee96 = t309;
    *(uint8_t*)0x7fff001fee95 = t310;
    *(uint8_t*)0x7fff001fee94 = t311;
    *(uint8_t*)0x7fff001fee93 = t312;
    *(uint8_t*)0x7fff001fee92 = t313;
    *(uint8_t*)0x7fff001fee91 = t314;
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
    *(uint8_t*)0x7fff001feecf = t315;
    *(uint8_t*)0x7fff001feece = t316;
    *(uint8_t*)0x7fff001feecd = t317;
    *(uint8_t*)0x7fff001feecc = t318;
    *(uint8_t*)0x7fff001feecb = t319;
    *(uint8_t*)0x7fff001feeca = t320;
    *(uint8_t*)0x7fff001feec9 = t321;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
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
    *(uint8_t*)0x7fff001fef2f = t329;
    *(uint8_t*)0x7fff001fef2e = t330;
    *(uint8_t*)0x7fff001fef2d = t331;
    *(uint8_t*)0x7fff001fef2c = t332;
    *(uint8_t*)0x7fff001fef2b = t333;
    *(uint8_t*)0x7fff001fef2a = t334;
    *(uint8_t*)0x7fff001fef29 = t335;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t336;
    *(uint8_t*)0x7fff001fef3e = t337;
    *(uint8_t*)0x7fff001fef3d = t338;
    *(uint8_t*)0x7fff001fef3c = t339;
    *(uint8_t*)0x7fff001fef3b = t340;
    *(uint8_t*)0x7fff001fef3a = t341;
    *(uint8_t*)0x7fff001fef39 = t342;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t343;
    *(uint8_t*)0x7fff001fef46 = t344;
    *(uint8_t*)0x7fff001fef45 = t345;
    *(uint8_t*)0x7fff001fef44 = t346;
    *(uint8_t*)0x7fff001fef43 = t347;
    *(uint8_t*)0x7fff001fef42 = t348;
    *(uint8_t*)0x7fff001fef41 = t349;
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
    *(uint8_t*)0x7fff001fef67 = t350;
    *(uint8_t*)0x7fff001fef66 = t351;
    *(uint8_t*)0x7fff001fef65 = t352;
    *(uint8_t*)0x7fff001fef64 = t353;
    *(uint8_t*)0x7fff001fef63 = t354;
    *(uint8_t*)0x7fff001fef62 = t355;
    *(uint8_t*)0x7fff001fef61 = t356;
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
    *(uint8_t*)0x7fff001fef97 = t357;
    *(uint8_t*)0x7fff001fef96 = t358;
    *(uint8_t*)0x7fff001fef95 = t359;
    *(uint8_t*)0x7fff001fef94 = t360;
    *(uint8_t*)0x7fff001fef93 = t361;
    *(uint8_t*)0x7fff001fef92 = t362;
    *(uint8_t*)0x7fff001fef91 = t363;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t364;
    *(uint8_t*)0x7fff001fef9e = t365;
    *(uint8_t*)0x7fff001fef9d = t366;
    *(uint8_t*)0x7fff001fef9c = t367;
    *(uint8_t*)0x7fff001fef9b = t368;
    *(uint8_t*)0x7fff001fef9a = t369;
    *(uint8_t*)0x7fff001fef99 = t370;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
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

    // 0x1403e5cad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b28c37: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b28c48: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141339710: push rbp
    *(uint8_t*)0x7fff001fee37 = t350;
    *(uint8_t*)0x7fff001fee36 = t351;
    *(uint8_t*)0x7fff001fee35 = t352;
    *(uint8_t*)0x7fff001fee34 = t353;
    *(uint8_t*)0x7fff001fee33 = t354;
    *(uint8_t*)0x7fff001fee32 = t355;
    *(uint8_t*)0x7fff001fee31 = t356;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141339723: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x141339741: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9bad5ba3b09196bf;

    // 0x141339748: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141339758: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9bad5ba3b09196c0;

    // 0x14133975f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2847;

    // 0x14133976e: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2860;

    // 0x14133978d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2905;

    // 0x1413397c0: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x782f5;

    // 0x1413397c5: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x1e3000;

    // 0x1413397ea: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x782f5;

    // 0x14133981a: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3097;

    // 0x14133981e: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x7d6ff;

    // 0x14133983e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x9b;
    *(uint8_t*)0x7fff001fedce = 0x5b;
    *(uint8_t*)0x7fff001fedcd = 0xa8;
    *(uint8_t*)0x7fff001fedcc = 0xf0;
    *(uint8_t*)0x7fff001fedcb = 0x5e;
    *(uint8_t*)0x7fff001fedca = 0xbe;
    *(uint8_t*)0x7fff001fedc9 = 0x30;
    *(uint64_t*)0x7fff001fedc8 = v3150;

    // 0x14133984c: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x1d64766d0a6c3669;

    // 0x14133984f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14133985f: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x1d64766d0a6c366a;

    // 0x141339862: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xc4;
    *(uint8_t*)0x7fff001fedb6 = 0x10;
    *(uint8_t*)0x7fff001fedb5 = 0x55;
    *(uint8_t*)0x7fff001fedb4 = 0xe;
    *(uint8_t*)0x7fff001fedb3 = 0x5f;
    *(uint8_t*)0x7fff001fedb2 = 0xc;
    *(uint8_t*)0x7fff001fedb1 = 0xcd;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x141339869: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3210;

    // 0x14133988a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xed;
    *(uint8_t*)0x7fff001fedc6 = 0xae;
    *(uint8_t*)0x7fff001fedc5 = 0xc8;
    *(uint8_t*)0x7fff001fedc4 = 0x20;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0xfa;
    *(uint8_t*)0x7fff001fedc1 = 0x9f;
    *(uint64_t*)0x7fff001fedc0 = v3234;

    // 0x1413398a7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x64;
    *(uint8_t*)0x7fff001fedd6 = 0xa4;
    *(uint8_t*)0x7fff001fedd5 = 0xd7;
    *(uint8_t*)0x7fff001fedd4 = 0xe;
    *(uint8_t*)0x7fff001fedd3 = 0xa1;
    *(uint8_t*)0x7fff001fedd2 = 0x61;
    *(uint8_t*)0x7fff001fedd1 = 0xbd;
    *(uint64_t*)0x7fff001fedd0 = v3276;

    // 0x1413398b9: mov dword ptr [rbp - 0x20], r12d
    *(uint32_t*)0x7fff001fee10 = 0x1e3000;

    // 0x1413398bd: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xa8;

    // 0x1413398d7: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413398fa: mov dword ptr [rbp - 0x30], r10d
    *(uint32_t*)0x7fff001fee00 = 0x6d6ea;

    // 0x1413398fe: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133991b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3444;

    // 0x141339929: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3472;

    // 0x141339936: cmp eax, edx
    *(bytes<0>*)<sym> = 0xb0;

    // 0x14133994b: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133996e: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133998a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3618;

    // 0x14133999e: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3648;

    // 0x1413399b7: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x1e3000;

    // 0x1413399cf: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x782f5;

    // 0x1413399f7: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x7d6ff;

    // 0x141339a1a: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3809;

    // 0x141339a2e: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3837;

    // 0x141339a41: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xc0;

    // 0x141339a5a: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339a76: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339a95: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3991;

    // 0x141339aa7: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4019;

    // 0x141339ab4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3667;

    // 0x141339aba: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xc8;

    // 0x141339ad3: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339aeb: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339b06: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4176;

    // 0x141339b18: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4204;

    // 0x141339b27: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xd0;

    // 0x141339b3d: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339b60: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339bc1: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xa8ca8e65bcb6e24;

    // 0x141339bd0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x17;
    *(uint8_t*)0x7fff001fed76 = 0xd0;
    *(uint8_t*)0x7fff001fed75 = 0xba;
    *(uint8_t*)0x7fff001fed74 = 0x54;
    *(uint8_t*)0x7fff001fed73 = 0xd9;
    *(uint8_t*)0x7fff001fed72 = 0x9e;
    *(uint8_t*)0x7fff001fed71 = 0x6a;
    *(uint64_t*)0x7fff001fed70 = v4440;

    // 0x141339bde: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4467;

    // 0x141339bf8: mov edi, eax
    *(bytes<0>*)<sym> = t378;

    // 0x141339bfa: and edi, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x141339bfc: lea edx, [rax + 0x58]
    *(bytes<0>*)<sym> = t380;

    // 0x141339bff: and edx, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x141339c04: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t382;
    *(uint8_t*)0x7fff001fed06 = t383;
    *(uint8_t*)0x7fff001fed05 = t384;
    *(uint8_t*)0x7fff001fed04 = t385;
    *(uint8_t*)0x7fff001fed03 = t386;
    *(uint8_t*)0x7fff001fed02 = t387;
    *(uint8_t*)0x7fff001fed01 = t388;
    *(uint64_t*)0x7fff001fed00 = v4484;

    // 0x141339c0f: mov r12d, r11d
    *(bytes<0>*)<sym> = t389;

    // 0x141339c12: and r12d, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x141339c15: cmp edx, edi
    *(bytes<0>*)<sym> = t391;

    // 0x141339c17: adc r11d, 0
    *(bytes<0>*)<sym> = t392;

    // 0x141339c25: and edi, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x141339c2e: cmp edi, r12d
    *(bytes<0>*)<sym> = t394;

    // 0x141339c35: movzx edi, r11b
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x141339c4d: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t397;
    *(uint8_t*)0x7fff001fed7e = t398;
    *(uint8_t*)0x7fff001fed7d = t399;
    *(uint8_t*)0x7fff001fed7c = t400;
    *(uint8_t*)0x7fff001fed7b = t401;
    *(uint8_t*)0x7fff001fed7a = t402;
    *(uint8_t*)0x7fff001fed79 = t403;
    *(uint64_t*)0x7fff001fed78 = v4627;

    // 0x141339c69: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t404;
    *(uint8_t*)0x7fff001fed86 = t405;
    *(uint8_t*)0x7fff001fed85 = t406;
    *(uint8_t*)0x7fff001fed84 = t407;
    *(uint8_t*)0x7fff001fed83 = t408;
    *(uint8_t*)0x7fff001fed82 = t409;
    *(uint8_t*)0x7fff001fed81 = t410;
    *(uint64_t*)0x7fff001fed80 = v4666;

    // 0x141339c83: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x1e3000;

    // 0x141339c9b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x782f5;

    // 0x141339cc1: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x7d6ff;

    // 0x141339cf5: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v4849;

    // 0x141339d3c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4925;

    // 0x141339d4a: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4952;

    // 0x141339d5b: cmp r12d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0xe0;

    // 0x141339d6f: cmp eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339d8d: cmp dword ptr [rbp - 0x30], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339e16: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0xd8;
    *(uint8_t*)0x7fff001fec8e = 0x11;
    *(uint8_t*)0x7fff001fec8d = 0x75;
    *(uint8_t*)0x7fff001fec8c = 0xd3;
    *(uint8_t*)0x7fff001fec8b = 0xf3;
    *(uint8_t*)0x7fff001fec8a = 0x9e;
    *(uint8_t*)0x7fff001fec89 = 0xa8;
    *(uint64_t*)0x7fff001fec88 = v5221;

    // 0x141339e6c: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5250;

    // 0x141339e99: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x67;
    *(uint8_t*)0x7fff001feca6 = 0xd1;
    *(uint8_t*)0x7fff001feca5 = 0x2c;
    *(uint8_t*)0x7fff001feca4 = 0x3c;
    *(uint8_t*)0x7fff001feca3 = 0x5f;
    *(uint8_t*)0x7fff001feca2 = 0xa6;
    *(uint8_t*)0x7fff001feca1 = 0x17;
    *(uint64_t*)0x7fff001feca0 = v5352;

    // 0x141339ea7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x98;
    *(uint8_t*)0x7fff001fecbe = 0x2f;
    *(uint8_t*)0x7fff001fecbd = 0x53;
    *(uint8_t*)0x7fff001fecbc = 0xc2;
    *(uint8_t*)0x7fff001fecbb = 0xa0;
    *(uint8_t*)0x7fff001fecba = 0x79;
    *(uint8_t*)0x7fff001fecb9 = 0xd6;
    *(uint64_t*)0x7fff001fecb8 = v5379;

    // 0x141339eb2: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x27;
    *(uint8_t*)0x7fff001fecae = 0xef;
    *(uint8_t*)0x7fff001fecad = 0xa;
    *(uint8_t*)0x7fff001fecac = 0x2b;
    *(uint8_t*)0x7fff001fecab = 0xc;
    *(uint8_t*)0x7fff001fecaa = 0x81;
    *(uint8_t*)0x7fff001feca9 = 0x47;
    *(uint64_t*)0x7fff001feca8 = v5394;

    // 0x141339eb9: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4436;

    // 0x141339f10: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v5479;

    // 0x141339f2b: cmp rdi, r12
    *(bytes<0>*)<sym> = t418;

    // 0x141339f2e: adc r8d, eax
    *(bytes<0>*)<sym> = t419;

    // 0x141339f34: cmp rdi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x141339f3d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xfa;
    *(uint8_t*)0x7fff001fedfe = 0x56;
    *(uint8_t*)0x7fff001fedfd = 0xb9;
    *(uint8_t*)0x7fff001fedfc = 0x5e;
    *(uint8_t*)0x7fff001fedfb = 0x8e;
    *(uint8_t*)0x7fff001fedfa = 0xbd;
    *(uint8_t*)0x7fff001fedf9 = 0x20;
    *(uint64_t*)0x7fff001fedf8 = v5604;

    // 0x141339f45: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t420;
    *(uint8_t*)0x7fff001fed66 = t421;
    *(uint8_t*)0x7fff001fed65 = t422;
    *(uint8_t*)0x7fff001fed64 = t423;
    *(uint8_t*)0x7fff001fed63 = t424;
    *(uint8_t*)0x7fff001fed62 = t425;
    *(uint8_t*)0x7fff001fed61 = t426;
    *(uint64_t*)0x7fff001fed60 = v5617;

    // 0x141339f50: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t427;
    *(uint8_t*)0x7fff001fed46 = t428;
    *(uint8_t*)0x7fff001fed45 = t429;
    *(uint8_t*)0x7fff001fed44 = t430;
    *(uint8_t*)0x7fff001fed43 = t431;
    *(uint8_t*)0x7fff001fed42 = t432;
    *(uint8_t*)0x7fff001fed41 = t433;
    *(uint64_t*)0x7fff001fed40 = v5630;

    // 0x141339f5b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5643;

    // 0x141339f6a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t434;
    *(uint8_t*)0x7fff001fecb6 = t435;
    *(uint8_t*)0x7fff001fecb5 = t436;
    *(uint8_t*)0x7fff001fecb4 = t437;
    *(uint8_t*)0x7fff001fecb3 = t438;
    *(uint8_t*)0x7fff001fecb2 = t439;
    *(uint8_t*)0x7fff001fecb1 = t440;
    *(uint64_t*)0x7fff001fecb0 = v5658;

    // 0x141339f78: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t441;
    *(uint8_t*)0x7fff001fec96 = t442;
    *(uint8_t*)0x7fff001fec95 = t443;
    *(uint8_t*)0x7fff001fec94 = t444;
    *(uint8_t*)0x7fff001fec93 = t445;
    *(uint8_t*)0x7fff001fec92 = t446;
    *(uint8_t*)0x7fff001fec91 = t447;
    *(uint64_t*)0x7fff001fec90 = v5671;

    // 0x141339f86: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t448;
    *(uint8_t*)0x7fff001fed4e = t449;
    *(uint8_t*)0x7fff001fed4d = t450;
    *(uint8_t*)0x7fff001fed4c = t451;
    *(uint8_t*)0x7fff001fed4b = t452;
    *(uint8_t*)0x7fff001fed4a = t453;
    *(uint8_t*)0x7fff001fed49 = t454;
    *(uint64_t*)0x7fff001fed48 = v5684;

    // 0x141339f94: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t455;
    *(uint8_t*)0x7fff001fec86 = t456;
    *(uint8_t*)0x7fff001fec85 = t457;
    *(uint8_t*)0x7fff001fec84 = t458;
    *(uint8_t*)0x7fff001fec83 = t459;
    *(uint8_t*)0x7fff001fec82 = t460;
    *(uint8_t*)0x7fff001fec81 = t461;
    *(uint64_t*)0x7fff001fec80 = v5697;

    // 0x141339fa2: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t462;
    *(uint8_t*)0x7fff001fed16 = t463;
    *(uint8_t*)0x7fff001fed15 = t464;
    *(uint8_t*)0x7fff001fed14 = t465;
    *(uint8_t*)0x7fff001fed13 = t466;
    *(uint8_t*)0x7fff001fed12 = t467;
    *(uint8_t*)0x7fff001fed11 = t468;
    *(uint64_t*)0x7fff001fed10 = v5710;

    // 0x141339fb0: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5723;

    // 0x141339fbe: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5736;

    // 0x141339fcc: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t469;
    *(uint8_t*)0x7fff001fec66 = t470;
    *(uint8_t*)0x7fff001fec65 = t471;
    *(uint8_t*)0x7fff001fec64 = t472;
    *(uint8_t*)0x7fff001fec63 = t473;
    *(uint8_t*)0x7fff001fec62 = t474;
    *(uint8_t*)0x7fff001fec61 = t475;
    *(uint64_t*)0x7fff001fec60 = v5749;

    // 0x141339fe8: mov dword ptr [rax + rdi], ecx
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint32_t*)0x7fff001fee18 = t479;

    // 0x141339ff5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t480;
    *(uint8_t*)0x7fff001fec9e = t481;
    *(uint8_t*)0x7fff001fec9d = t482;
    *(uint8_t*)0x7fff001fec9c = t483;
    *(uint8_t*)0x7fff001fec9b = t484;
    *(uint8_t*)0x7fff001fec9a = t485;
    *(uint8_t*)0x7fff001fec99 = t486;
    *(uint64_t*)0x7fff001fec98 = v5784;

    // 0x14133a027: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t487;
    *(uint8_t*)0x7fff001fecd6 = t488;
    *(uint8_t*)0x7fff001fecd5 = t489;
    *(uint8_t*)0x7fff001fecd4 = t490;
    *(uint8_t*)0x7fff001fecd3 = t491;
    *(uint8_t*)0x7fff001fecd2 = t492;
    *(uint8_t*)0x7fff001fecd1 = t493;
    *(uint64_t*)0x7fff001fecd0 = v5842;

    // 0x14133a0e2: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t494;
    *(uint8_t*)0x7fff001fecde = t495;
    *(uint8_t*)0x7fff001fecdd = t496;
    *(uint8_t*)0x7fff001fecdc = t497;
    *(uint8_t*)0x7fff001fecdb = t498;
    *(uint8_t*)0x7fff001fecda = t499;
    *(uint8_t*)0x7fff001fecd9 = t500;
    *(uint64_t*)0x7fff001fecd8 = v5905;

    // 0x14133a152: mov qword ptr [r9 + r8], rcx
    *(uint64_t*)0x7fff001fee18 = v6183;

    // 0x14133a16c: cmp r12, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x14133a17b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xed;
    *(uint8_t*)0x7fff001fecc6 = 0xae;
    *(uint8_t*)0x7fff001fecc5 = 0xc8;
    *(uint8_t*)0x7fff001fecc4 = 0x20;
    *(uint8_t*)0x7fff001fecc3 = 0x80;
    *(uint8_t*)0x7fff001fecc2 = 0xfa;
    *(uint8_t*)0x7fff001fecc1 = 0x9f;
    *(uint64_t*)0x7fff001fecc0 = v6239;

    // 0x14133a194: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xed;
    *(uint8_t*)0x7fff001fecce = 0xae;
    *(uint8_t*)0x7fff001feccd = 0xc8;
    *(uint8_t*)0x7fff001feccc = 0x20;
    *(uint8_t*)0x7fff001feccb = 0x80;
    *(uint8_t*)0x7fff001fecca = 0xfa;
    *(uint8_t*)0x7fff001fecc9 = 0x9f;
    *(uint64_t*)0x7fff001fecc8 = v6256;

    // 0x14133a1ad: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xed;
    *(uint8_t*)0x7fff001fed36 = 0xae;
    *(uint8_t*)0x7fff001fed35 = 0xc8;
    *(uint8_t*)0x7fff001fed34 = 0x20;
    *(uint8_t*)0x7fff001fed33 = 0x80;
    *(uint8_t*)0x7fff001fed32 = 0xfa;
    *(uint8_t*)0x7fff001fed31 = 0x9f;
    *(uint64_t*)0x7fff001fed30 = v6273;

    // 0x14133a1c6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xed;
    *(uint8_t*)0x7fff001fed6e = 0xae;
    *(uint8_t*)0x7fff001fed6d = 0xc8;
    *(uint8_t*)0x7fff001fed6c = 0x20;
    *(uint8_t*)0x7fff001fed6b = 0x80;
    *(uint8_t*)0x7fff001fed6a = 0xfa;
    *(uint8_t*)0x7fff001fed69 = 0x9f;
    *(uint64_t*)0x7fff001fed68 = v6290;

    // 0x14133a1fc: and r9d, esi
    *(bytes<0>*)<sym> = t502;

    // 0x14133a1ff: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t503;
    *(uint8_t*)0x7fff001fed26 = t504;
    *(uint8_t*)0x7fff001fed25 = t505;
    *(uint8_t*)0x7fff001fed24 = t506;
    *(uint8_t*)0x7fff001fed23 = t507;
    *(uint8_t*)0x7fff001fed22 = t508;
    *(uint8_t*)0x7fff001fed21 = t509;
    *(uint64_t*)0x7fff001fed20 = v6350;

    // 0x14133a257: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6455;

    // 0x14133a2aa: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xed;
    *(uint8_t*)0x7fff001fed96 = 0xae;
    *(uint8_t*)0x7fff001fed95 = 0xc8;
    *(uint8_t*)0x7fff001fed94 = 0x20;
    *(uint8_t*)0x7fff001fed93 = 0x80;
    *(uint8_t*)0x7fff001fed92 = 0xfa;
    *(uint8_t*)0x7fff001fed91 = 0x9f;
    *(uint64_t*)0x7fff001fed90 = v6536;

    // 0x14133a2c3: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0xed;
    *(uint8_t*)0x7fff001fed3e = 0xae;
    *(uint8_t*)0x7fff001fed3d = 0xc8;
    *(uint8_t*)0x7fff001fed3c = 0x20;
    *(uint8_t*)0x7fff001fed3b = 0x80;
    *(uint8_t*)0x7fff001fed3a = 0xfa;
    *(uint8_t*)0x7fff001fed39 = 0x9f;
    *(uint64_t*)0x7fff001fed38 = v6553;

    // 0x14133a31b: mov qword ptr [r14 + rcx], r15
    *(uint8_t*)0x7fff001fee1f = 0xed;
    *(uint8_t*)0x7fff001fee1e = 0xae;
    *(uint8_t*)0x7fff001fee1d = 0xc8;
    *(uint8_t*)0x7fff001fee1c = 0x20;
    *(uint8_t*)0x7fff001fee1b = 0x80;
    *(uint8_t*)0x7fff001fee1a = 0xfa;
    *(uint8_t*)0x7fff001fee19 = 0x9f;
    *(uint64_t*)0x7fff001fee18 = v6553;

    // 0x14133a383: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6756;

    // 0x14133a391: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x2c;
    *(uint8_t*)0x7fff001fed2e = 0x25;
    *(uint8_t*)0x7fff001fed2d = 0x73;
    *(uint8_t*)0x7fff001fed2c = 0x6f;
    *(uint8_t*)0x7fff001fed2b = 0x6c;
    *(uint8_t*)0x7fff001fed2a = 0xdd;
    *(uint8_t*)0x7fff001fed29 = 0xd2;
    *(uint64_t*)0x7fff001fed28 = v6785;

    // 0x14133a434: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6978;

    // 0x14133a44e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x3a;
    *(uint8_t*)0x7fff001fed8e = 0xc;
    *(uint8_t*)0x7fff001fed8d = 0xf3;
    *(uint8_t*)0x7fff001fed8c = 0x74;
    *(uint8_t*)0x7fff001fed8b = 0x8a;
    *(uint8_t*)0x7fff001fed8a = 0x1;
    *(uint8_t*)0x7fff001fed89 = 0xe3;
    *(uint64_t*)0x7fff001fed88 = v7011;

    // 0x14133a45b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7029;

    // 0x14133a49e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x6c;
    *(uint8_t*)0x7fff001fed9e = 0x72;
    *(uint8_t*)0x7fff001fed9d = 0x33;
    *(uint8_t*)0x7fff001fed9c = 0xcb;
    *(uint8_t*)0x7fff001fed9b = 0xc3;
    *(uint8_t*)0x7fff001fed9a = 0x36;
    *(uint8_t*)0x7fff001fed99 = 0xc4;
    *(uint64_t*)0x7fff001fed98 = v7104;

    // 0x14133a4f4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x5b;
    *(uint8_t*)0x7fff001feda6 = 0x81;
    *(uint8_t*)0x7fff001feda5 = 0x11;
    *(uint8_t*)0x7fff001feda4 = 0x6;
    *(uint8_t*)0x7fff001feda3 = 0xce;
    *(uint8_t*)0x7fff001feda2 = 0xfb;
    *(uint8_t*)0x7fff001feda1 = 0x7;
    *(uint64_t*)0x7fff001feda0 = v7209;

    // 0x14133a501: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14133a536: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xaa;
    *(uint8_t*)0x7fff001fed56 = 0x90;
    *(uint8_t*)0x7fff001fed55 = 0xfe;
    *(uint8_t*)0x7fff001fed54 = 0x98;
    *(uint8_t*)0x7fff001fed53 = 0x4d;
    *(uint8_t*)0x7fff001fed52 = 0x2d;
    *(uint8_t*)0x7fff001fed51 = 0x33;
    *(uint64_t*)0x7fff001fed50 = v7289;

    // 0x14133a556: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7329;

    // 0x14133a630: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7583;

    // 0x14133a67e: cmp r11, rcx
    *(bytes<0>*)<sym> = t510;

    // 0x14133a6b4: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t511;
    *(uint8_t*)0x7fff001fed86 = t512;
    *(uint8_t*)0x7fff001fed85 = t513;
    *(uint8_t*)0x7fff001fed84 = t514;
    *(uint8_t*)0x7fff001fed83 = t515;
    *(uint8_t*)0x7fff001fed82 = t516;
    *(uint8_t*)0x7fff001fed81 = t517;
    *(uint64_t*)0x7fff001fed80 = v7744;

    // 0x14133a6d7: movzx ecx, sil
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x14133a6db: and r11d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x14133a6ff: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t521;
    *(uint8_t*)0x7fff001fece6 = t522;
    *(uint8_t*)0x7fff001fece5 = t523;
    *(uint8_t*)0x7fff001fece4 = t524;
    *(uint8_t*)0x7fff001fece3 = t525;
    *(uint8_t*)0x7fff001fece2 = t526;
    *(uint8_t*)0x7fff001fece1 = t527;
    *(uint64_t*)0x7fff001fece0 = v7864;

    // 0x14133a70e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7885;

    // 0x14133a772: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7954;

    // 0x14133a79e: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t528;
    *(uint8_t*)0x7fff001fecf6 = t529;
    *(uint8_t*)0x7fff001fecf5 = t530;
    *(uint8_t*)0x7fff001fecf4 = t531;
    *(uint8_t*)0x7fff001fecf3 = t532;
    *(uint8_t*)0x7fff001fecf2 = t533;
    *(uint8_t*)0x7fff001fecf1 = t534;
    *(uint64_t*)0x7fff001fecf0 = v8069;

    // 0x14133a7ea: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t535;
    *(uint8_t*)0x7fff001fecee = t536;
    *(uint8_t*)0x7fff001feced = t537;
    *(uint8_t*)0x7fff001fecec = t538;
    *(uint8_t*)0x7fff001feceb = t539;
    *(uint8_t*)0x7fff001fecea = t540;
    *(uint8_t*)0x7fff001fece9 = t541;
    *(uint64_t*)0x7fff001fece8 = v7811;

    // 0x14133a80c: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0xfc;

    // 0x14133a81c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t542;
    *(uint8_t*)0x7fff001fed4e = t543;
    *(uint8_t*)0x7fff001fed4d = t544;
    *(uint8_t*)0x7fff001fed4c = t545;
    *(uint8_t*)0x7fff001fed4b = t546;
    *(uint8_t*)0x7fff001fed4a = t547;
    *(uint8_t*)0x7fff001fed49 = t548;
    *(uint64_t*)0x7fff001fed48 = v8250;

    // 0x14133a846: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t549;
    *(uint8_t*)0x7fff001fee06 = t550;
    *(uint8_t*)0x7fff001fee05 = t551;
    *(uint8_t*)0x7fff001fee04 = t552;
    *(uint8_t*)0x7fff001fee03 = t553;
    *(uint8_t*)0x7fff001fee02 = t554;
    *(uint8_t*)0x7fff001fee01 = t555;
    *(uint64_t*)0x7fff001fee00 = v8309;

    // 0x14133a85f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
    *(uint64_t*)0x7fff001fee20 = v8344;

    // 0x14133a87a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t563;
    *(uint8_t*)0x7fff001fedbe = t564;
    *(uint8_t*)0x7fff001fedbd = t565;
    *(uint8_t*)0x7fff001fedbc = t566;
    *(uint8_t*)0x7fff001fedbb = t567;
    *(uint8_t*)0x7fff001fedba = t568;
    *(uint8_t*)0x7fff001fedb9 = t569;
    *(uint64_t*)0x7fff001fedb8 = v8373;

    // 0x14133a88a: or eax, r14d
    *(bytes<0>*)<sym> = t570;

    // 0x14133a88d: lea r9d, [r14 + r13]
    *(bytes<0>*)<sym> = t571;

    // 0x14133a894: sub r9d, eax
    *(bytes<0>*)<sym> = t572;

    // 0x14133a8ad: and edi, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x14133a8af: and r9d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x14133a8cc: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t575;

    // 0x14133a8d0: or r10d, edx
    *(bytes<0>*)<sym> = t576;

    // 0x14133a8d5: cmp eax, edi
    *(bytes<0>*)<sym> = t577;

    // 0x14133a8dc: cmp r9d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x14133a8e2: add ebx, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x14133a8e6: and edi, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x14133a8e9: sub ebx, r10d
    *(bytes<0>*)<sym> = t581;

    // 0x14133a8ec: sub ebx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x14133a8ee: and r8d, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x14133a905: cmp r11d, edi
    *(bytes<0>*)<sym> = t584;

    // 0x14133a90c: add edx, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x14133a90e: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t586;

    // 0x14133a91c: cmp r8d, edi
    *(bytes<0>*)<sym> = t587;

    // 0x14133a931: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xed;
    *(uint8_t*)0x7fff001fedf6 = 0xae;
    *(uint8_t*)0x7fff001fedf5 = 0xc8;
    *(uint8_t*)0x7fff001fedf4 = 0x20;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0xfa;
    *(uint8_t*)0x7fff001fedf1 = 0x9f;
    *(uint64_t*)0x7fff001fedf0 = v8679;

    // 0x14133a94d: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x7fff001ff00f = t588;
    *(uint8_t*)0x7fff001ff00e = t589;
    *(uint8_t*)0x7fff001ff00d = t590;
    *(uint8_t*)0x7fff001ff00c = t591;
    *(uint8_t*)0x7fff001ff00b = t592;
    *(uint8_t*)0x7fff001ff00a = t593;
    *(uint8_t*)0x7fff001ff009 = t594;
    *(uint64_t*)0x7fff001ff008 = v8698;

    // 0x14133a951: add r10d, eax
    *(bytes<0>*)<sym> = t595;

    // 0x14133a954: neg r10d
    *(bytes<0>*)<sym> = t596;

    // 0x14133a957: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t597;

    // 0x14133a97f: movzx eax, sil
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x14133a9b7: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = t600;
    *(uint8_t*)0x7fff001fee46 = t601;
    *(uint8_t*)0x7fff001fee45 = t602;
    *(uint8_t*)0x7fff001fee44 = t603;
    *(uint8_t*)0x7fff001fee43 = t604;
    *(uint8_t*)0x7fff001fee42 = t605;
    *(uint8_t*)0x7fff001fee41 = t606;
    *(uint64_t*)0x7fff001fee40 = v8840;

    // 0x14133a9c1: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t607;
    *(uint8_t*)0x7fff001fee4e = t608;
    *(uint8_t*)0x7fff001fee4d = t609;
    *(uint8_t*)0x7fff001fee4c = t610;
    *(uint8_t*)0x7fff001fee4b = t611;
    *(uint8_t*)0x7fff001fee4a = t612;
    *(uint8_t*)0x7fff001fee49 = t613;
    *(uint64_t*)0x7fff001fee48 = v8853;

    // 0x14133a9c5: mov qword ptr [r11 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t614;
    *(uint8_t*)0x7fff001fee76 = t615;
    *(uint8_t*)0x7fff001fee75 = t616;
    *(uint8_t*)0x7fff001fee74 = t617;
    *(uint8_t*)0x7fff001fee73 = t618;
    *(uint8_t*)0x7fff001fee72 = t619;
    *(uint8_t*)0x7fff001fee71 = t620;
    *(uint64_t*)0x7fff001fee70 = v8184;

    // 0x14133a9cd: mov qword ptr [r11 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t621;
    *(uint8_t*)0x7fff001fee8e = t622;
    *(uint8_t*)0x7fff001fee8d = t623;
    *(uint8_t*)0x7fff001fee8c = t624;
    *(uint8_t*)0x7fff001fee8b = t625;
    *(uint8_t*)0x7fff001fee8a = t626;
    *(uint8_t*)0x7fff001fee89 = t627;
    *(uint64_t*)0x7fff001fee88 = v8877;

    // 0x14133a9d1: mov qword ptr [r11 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t628;
    *(uint8_t*)0x7fff001fee96 = t629;
    *(uint8_t*)0x7fff001fee95 = t630;
    *(uint8_t*)0x7fff001fee94 = t631;
    *(uint8_t*)0x7fff001fee93 = t632;
    *(uint8_t*)0x7fff001fee92 = t633;
    *(uint8_t*)0x7fff001fee91 = t634;
    *(uint64_t*)0x7fff001fee90 = v8434;

    // 0x14133a9d9: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t635;
    *(uint8_t*)0x7fff001feece = t636;
    *(uint8_t*)0x7fff001feecd = t637;
    *(uint8_t*)0x7fff001feecc = t638;
    *(uint8_t*)0x7fff001feecb = t639;
    *(uint8_t*)0x7fff001feeca = t640;
    *(uint8_t*)0x7fff001feec9 = t641;
    *(uint64_t*)0x7fff001feec8 = v8901;

    // 0x14133a9e4: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t642;
    *(uint8_t*)0x7fff001feeee = t643;
    *(uint8_t*)0x7fff001feeed = t644;
    *(uint8_t*)0x7fff001feeec = t645;
    *(uint8_t*)0x7fff001feeeb = t646;
    *(uint8_t*)0x7fff001feeea = t647;
    *(uint8_t*)0x7fff001feee9 = t648;
    *(uint64_t*)0x7fff001feee8 = v8914;

    // 0x14133aa0e: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t649;
    *(uint8_t*)0x7fff001fef2e = t650;
    *(uint8_t*)0x7fff001fef2d = t651;
    *(uint8_t*)0x7fff001fef2c = t652;
    *(uint8_t*)0x7fff001fef2b = t653;
    *(uint8_t*)0x7fff001fef2a = t654;
    *(uint8_t*)0x7fff001fef29 = t655;
    *(uint64_t*)0x7fff001fef28 = v8966;

    // 0x14133aa9d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t656;
    *(uint8_t*)0x7fff001fef36 = t657;
    *(uint8_t*)0x7fff001fef35 = t658;
    *(uint8_t*)0x7fff001fef34 = t659;
    *(uint8_t*)0x7fff001fef33 = t660;
    *(uint8_t*)0x7fff001fef32 = t661;
    *(uint8_t*)0x7fff001fef31 = t662;
    *(uint64_t*)0x7fff001fef30 = v9129;

    // 0x14133aaa4: mov qword ptr [r11 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t663;
    *(uint8_t*)0x7fff001fef3e = t664;
    *(uint8_t*)0x7fff001fef3d = t665;
    *(uint8_t*)0x7fff001fef3c = t666;
    *(uint8_t*)0x7fff001fef3b = t667;
    *(uint8_t*)0x7fff001fef3a = t668;
    *(uint8_t*)0x7fff001fef39 = t669;
    *(uint64_t*)0x7fff001fef38 = v9041;

    // 0x14133aac3: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t670;
    *(uint8_t*)0x7fff001fef66 = t671;
    *(uint8_t*)0x7fff001fef65 = t672;
    *(uint8_t*)0x7fff001fef64 = t673;
    *(uint8_t*)0x7fff001fef63 = t674;
    *(uint8_t*)0x7fff001fef62 = t675;
    *(uint8_t*)0x7fff001fef61 = t676;
    *(uint64_t*)0x7fff001fef60 = v9175;

    // 0x14133aade: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t677;
    *(uint8_t*)0x7fff001fef96 = t678;
    *(uint8_t*)0x7fff001fef95 = t679;
    *(uint8_t*)0x7fff001fef94 = t680;
    *(uint8_t*)0x7fff001fef93 = t681;
    *(uint8_t*)0x7fff001fef92 = t682;
    *(uint8_t*)0x7fff001fef91 = t683;
    *(uint64_t*)0x7fff001fef90 = v9210;

    // 0x14133aafd: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t684;
    *(uint8_t*)0x7fff001fef9e = t685;
    *(uint8_t*)0x7fff001fef9d = t686;
    *(uint8_t*)0x7fff001fef9c = t687;
    *(uint8_t*)0x7fff001fef9b = t688;
    *(uint8_t*)0x7fff001fef9a = t689;
    *(uint8_t*)0x7fff001fef99 = t690;
    *(uint64_t*)0x7fff001fef98 = v9245;

    // 0x14133abb1: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9421;

    // 0x14133abb8: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9434;

    // 0x14133ac3b: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t691;
    *(uint8_t*)0x7fff001fefb6 = t692;
    *(uint8_t*)0x7fff001fefb5 = t693;
    *(uint8_t*)0x7fff001fefb4 = t694;
    *(uint8_t*)0x7fff001fefb3 = t695;
    *(uint8_t*)0x7fff001fefb2 = t696;
    *(uint8_t*)0x7fff001fefb1 = t697;
    *(uint64_t*)0x7fff001fefb0 = v9589;

    // 0x14133acbd: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t698;
    *(uint8_t*)0x7fff001fefde = t699;
    *(uint8_t*)0x7fff001fefdd = t700;
    *(uint8_t*)0x7fff001fefdc = t701;
    *(uint8_t*)0x7fff001fefdb = t702;
    *(uint8_t*)0x7fff001fefda = t703;
    *(uint8_t*)0x7fff001fefd9 = t704;
    *(uint64_t*)0x7fff001fefd8 = v9730;

    // 0x14133acde: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xb1;
    *(uint8_t*)0x7fff001fefe6 = 0x4f;
    *(uint8_t*)0x7fff001fefe5 = 0x5;
    *(uint8_t*)0x7fff001fefe4 = 0x61;
    *(uint8_t*)0x7fff001fefe3 = 0x81;
    *(uint8_t*)0x7fff001fefe2 = 0xa;
    *(uint8_t*)0x7fff001fefe1 = 0x61;
    *(uint64_t*)0x7fff001fefe0 = v9760;

    // 0x14133ad11: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0xa4;
    *(uint64_t*)0x7fff001fefe8 = v9813;

    // 0x14043f754: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x14043f759;

    // 0x14043f761: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x14043f765;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;
```
