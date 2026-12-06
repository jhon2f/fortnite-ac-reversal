# Devirtualized pseudocode — chain driver_1403e0dc0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e0dc0` |
| seed | `0xc7e78d1b2314f3d3` |
| insns_emulated | `3667` |
| expected_insns | `1197` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3272a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1129 |
| raw mem_writes | 6104 |
| stmts after lifting | 2501 |
| constant-only writes before fold | 1238 |
| constant-only writes after fold  | 1238 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0xeb4b40642f325fd7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3272a9
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2792)
    t2 = (v5194 * v5202)
    t3 = (v5204 & v5212)
    t4 = (v5210 & v5212)
    t5 = (v5208 >> 0x25)
    t6 = zext<?>(v5273)
    t7 = (v5274 << 0x25)
    t8 = (v5284 | v5221)
    t9 = zext<?>(v5298)
   t10 = zext<?>(v5306)
   t11 = (v5314 >> 0x3f)
   t12 = zext<?>(v5332)
   t13 = concat(0x0, extract<7:0>(v5306))
   t14 = (v5351 ^ v5349)
   t15 = (v5353 * v5349)
   t16 = (v5364 >> 0x3c)
   t17 = (v5373 >> 0x20)
   t18 = (v5375 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
   t19 = concat(0x0, (extract<7:0>(v5306) & extract<7:0>(v5316)))
   t20 = concat(0x0, ((extract<7:0>(v5306) & extract<7:0>(v5316)) ^ extract<7:0>(v5306)))
   t21 = (v5382 ^ v5360)
   t22 = (v5403 * v5349)
   t23 = (v5416 ^ v5414)
   t24 = (v5418 * v5414)
   t25 = (v5429 >> 0x3c)
   t26 = (v5438 >> 0x20)
   t27 = (v5440 >> (zext<64>(extract<7:0>(v5431)) & 0x3f))
   t28 = (v5447 ^ v5425)
   t29 = (v5454 * v5414)
   t30 = (v5461 ^ v5410)
   t31 = (v5474 ^ v5472)
   t32 = (v5476 * v5472)
   t33 = (v5487 >> 0x3c)
   t34 = (v5496 >> 0x20)
   t35 = (v5498 >> (zext<64>(extract<7:0>(v5489)) & 0x3f))
   t36 = (v5512 ^ v5465)
   t37 = (v5505 ^ v5483)
   t38 = (v5521 * v5472)
   t39 = (v5528 ^ v5410)
   t40 = (v5291 ^ v5539)
   t41 = (v5541 * v5539)
   t42 = (v5552 >> 0x3c)
   t43 = (v5561 >> 0x20)
   t44 = (v5563 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
   t45 = (v5577 ^ v5532)
   t46 = (v5579 | v5514)
   t47 = (v5570 ^ v5548)
   t48 = (v5593 * v5539)
   t49 = (v5600 ^ v5410)
   t50 = (v5611 ^ v5604)
   t51 = (v5613 | v5586)
   t52 = concat(0x0, ~(((extract<7:0>(v5306) & extract<7:0>(v5316)) ^ extract<7:0>(v5306))))
   t53 = concat(extract<63:8>(v5620), ((v5625 == 0) ? 0x1 : 0x0))
   t54 = concat(extract<63:8>(v5620), (((v5625 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5306) & extract<7:0>(v5316)) ^ extract<7:0>(v5306)))))
   t55 = concat(0x0, (((v5625 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5306) & extract<7:0>(v5316)) ^ extract<7:0>(v5306)))))
   t56 = concat(0x0, ((((v5625 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5306) & extract<7:0>(v5316)) ^ extract<7:0>(v5306)))) & extract<7:0>(v5316)))
   t57 = concat(0x0, (((((v5625 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5306) & extract<7:0>(v5316)) ^ extract<7:0>(v5306)))) & extract<7:0>(v5316)) ^ (((v5625 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5306) & extract<7:0>(v5316)) ^ extract<7:0>(v5306))))))
   t58 = zext<?>(v5660)
   t59 = zext<?>(v5663)
   t60 = (v5688 ^ v5684)
   t61 = (v5690 * v5684)
   t62 = (v5701 >> 0x3c)
   t63 = (v5710 >> 0x20)
   t64 = (v5712 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
   t65 = (v5728 ^ v5726)
   t66 = (v5730 * v5726)
   t67 = (v5741 >> 0x3c)
   t68 = (v5750 >> 0x20)
   t69 = (v5752 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
   t70 = (v5719 ^ v5697)
   t71 = (v5766 * v5684)
   t72 = (v5759 ^ v5737)
   t73 = (v5777 * v5726)
   t74 = (v5773 ^ v5784)
   t75 = (v5795 ^ v5788)
   t76 = (v5806 ^ v5804)
   t77 = (v5808 * v5804)
   t78 = (v5819 >> 0x3c)
   t79 = (v5828 >> 0x20)
   t80 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
   t81 = (v5837 ^ v5815)
   t82 = (v5844 * v5804)
   t83 = (v5851 ^ v5784)
   t84 = (v5862 ^ v5855)
   t85 = (v5873 ^ v5871)
   t86 = (v5875 * v5871)
   t87 = (v5886 >> 0x3c)
   t88 = (v5895 >> 0x20)
   t89 = (v5897 >> (zext<64>(extract<7:0>(v5888)) & 0x3f))
   t90 = (v5864 | v5797)
   t91 = (v5904 ^ v5882)
   t92 = (v5918 * v5871)
   t93 = (v5925 ^ v5784)
   t94 = (v5936 ^ v5929)
   t95 = (v5230 * v5671)
   t96 = (v5181 + v5945)
   t97 = (v5999 - v5984)
   t98 = -(v5984)
   t99 = (v5938 | v5911)
  t100 = concat(0x0, ((v6033 == 1) ? 0x1 : 0x0))
  t101 = (v6041 ^ v6039)
  t102 = (v6043 * v6039)
  t103 = (v6054 >> 0x3c)
  t104 = (v6050 >> 0x20)
  t105 = (v6065 >> (zext<64>(extract<7:0>(v6058)) & 0x3f))
  t106 = zext<?>(v6079)
  t107 = (v6072 ^ v6056)
  t108 = (v6098 * v6039)
  t109 = (v6105 ^ v5784)
  t110 = (v6127 - v5181)
  t111 = (v6129 - v5986)
  t112 = (v6137 - v6017)
  t113 = (v6153 + v6145)
  t114 = (v6155 * v6080)
  t115 = (v6017 + v6163)
  t116 = (v6009 - v6167)
  t117 = (v6188 + v6180)
  t118 = (v6202 ^ v6198)
  t119 = (v6204 * v6198)
  t120 = (v6215 >> 0x3c)
  t121 = (v6224 >> 0x20)
  t122 = (v6226 >> (zext<64>(extract<7:0>(v6217)) & 0x3f))
  t123 = (v6242 ^ v6240)
  t124 = (v6244 * v6240)
  t125 = (v6255 >> 0x3c)
  t126 = (v6264 >> 0x20)
  t127 = (v6266 >> (zext<64>(extract<7:0>(v6257)) & 0x3f))
  t128 = (v6233 ^ v6211)
  t129 = (v6280 * v6198)
  t130 = (v6273 ^ v6251)
  t131 = (v6291 * v6240)
  t132 = (v6298 ^ v6287)
  t133 = concat(0xe88f34726bf4db, ((v6343 == 1) ? 0x1 : 0x0))
  t134 = (v6349 ^ v6347)
  t135 = (v6351 * v6347)
  t136 = (v6362 >> 0x3c)
  t137 = (v6371 >> 0x20)
  t138 = (v6373 >> (zext<64>(extract<7:0>(v6364)) & 0x3f))
  t139 = (v6380 ^ v6358)
  t140 = (v6387 * v6347)
  t141 = (v6394 ^ v6287)
  t142 = concat(0x5f5e9484b63733, ((v6413 == 1) ? 0x1 : 0x0))
  t143 = (v6423 ^ v6421)
  t144 = (v6425 * v6421)
  t145 = (v6436 >> 0x3c)
  t146 = (v6445 >> 0x20)
  t147 = (v6447 >> (zext<64>(extract<7:0>(v6438)) & 0x3f))
  t148 = (v6454 ^ v6432)
  t149 = (v6461 * v6421)
  t150 = (v6468 ^ v6287)
  t151 = concat(0x946b64d99db974, ((v6487 == 1) ? 0x1 : 0x0))
  t152 = (v6200 ^ v6495)
  t153 = (v6497 * v6495)
  t154 = (v6508 >> 0x3c)
  t155 = (v6517 >> 0x20)
  t156 = (v6519 >> (zext<64>(extract<7:0>(v6510)) & 0x3f))
  t157 = (v6526 ^ v6504)
  t158 = (v6556 * v6495)
  t159 = (v6563 ^ v6287)
  t160 = (v6567 - v6574)
  t161 = (v6576 - v6584)
  t162 = (v6586 - v6017)
  t163 = (v6594 - v6163)
  t164 = (v6618 + v6610)
  t165 = (v6630 + v6584)
  t166 = (v6638 + v6167)
  t167 = concat(0x5f5e9484b63733, (((v6413 == 1) ? 0x1 : 0x0) & ((v6343 == 1) ? 0x1 : 0x0)))
  t168 = concat(0x5f5e9484b63733, ((((v6413 == 1) ? 0x1 : 0x0) & ((v6343 == 1) ? 0x1 : 0x0)) & ((v6487 == 1) ? 0x1 : 0x0)))
  t169 = zext<?>(v6677)
  t170 = (v6654 + v6704)
  t171 = (v6763 * v6765)
  t172 = (v6805 | v6785)
  t173 = (v6807 * v6771)
  t174 = (v6820 - v6827)
  t175 = (v6843 + v6835)
  t176 = (v6814 + v6855)
  t177 = (v6771 - v6859)
  t178 = (v6767 - v6827)
  t179 = (v6875 - v6855)
  t180 = (v6855 + v6827)
  t181 = (v6883 * v6899)
  t182 = (v6867 - v6901)
  t183 = (v6891 + v6901)
  t184 = (v6853 | v6899)
  t185 = (v6972 | v6783)
  t186 = (v6986 | v6803)
  t187 = (v6946 * v6993)
  t188 = concat(0xe88f34726bf4db, (((v6343 == 1) ? 0x1 : 0x0) & ((v6487 == 1) ? 0x1 : 0x0)))
  t189 = concat(0xe88f34726bf4db, ((((v6343 == 1) ? 0x1 : 0x0) & ((v6487 == 1) ? 0x1 : 0x0)) & ((v6413 == 1) ? 0x1 : 0x0)))
  t190 = zext<?>(v7095)
  t191 = zext<?>(v7162)
  t192 = zext<?>(v7170)
  t193 = zext<?>(v7185)
  t194 = zext<?>(v7188)
  t195 = zext<?>(v7196)
  t196 = (v7211 >> 0x17)
  t197 = zext<?>(v7222)
  t198 = zext<?>(v7225)
  t199 = zext<?>(v7242)
  t200 = zext<?>(v7245)
  t201 = concat(0x0, (((~(v7279) & ~(v7283)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v7305)
  t203 = (v7306 << 0x17)
  t204 = zext<?>(v7332)
  t205 = zext<?>(v7340)
  t206 = (v7213 >> 0x2e)
  t207 = zext<?>(v7364)
  t208 = concat(0x0, (((~(v7436) & ~(v7440)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v7444)
  t210 = zext<?>(v7453)
  t211 = concat(0x0, ((v7474 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7478)
  t213 = zext<?>(v7486)
  t214 = zext<?>(v7494)
  t215 = zext<?>(v7505)
  t216 = zext<?>(v7522)
  t217 = (v7533 & v7323)
  t218 = (v7531 << 0x2e)
  t219 = (v7535 | v7542)
  t220 = (v7556 - v7549)
  t221 = (v7558 * v6993)
  t222 = (v7566 + v7549)
  t223 = zext<?>(v7593)
  t224 = zext<?>(v7596)
  t225 = zext<?>(v7606)
  t226 = zext<?>(v7609)
  t227 = zext<?>(v7617)
  t228 = zext<?>(v7625)
  t229 = zext<?>(v7628)
  t230 = zext<?>(v7638)
  t231 = zext<?>(v7646)
  t232 = (v7654 >> 0x16)
  t233 = zext<?>(v7663)
  t234 = zext<?>(v7671)
  t235 = zext<?>(v7674)
  t236 = zext<?>(v7682)
  t237 = zext<?>(v7690)
  t238 = zext<?>(v7698)
  t239 = zext<?>(v7706)
  t240 = zext<?>(v7714)
  t241 = zext<?>(v7722)
  t242 = zext<?>(v7738)
  t243 = zext<?>(v7749)
  t244 = zext<?>(v7757)
  t245 = (v7765 >> 0x2c)
  t246 = zext<?>(v7774)
  t247 = zext<?>(v7782)
  t248 = zext<?>(v7790)
  t249 = zext<?>(v7798)
  t250 = zext<?>(v7806)
  t251 = zext<?>(v7814)
  t252 = zext<?>(v7822)
  t253 = zext<?>(v7830)
  t254 = zext<?>(v7840)
  t255 = concat(0x0, (((~(v7857) & ~(v7861)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v7873)
  t257 = zext<?>(v7884)
  t258 = zext<?>(v7892)
  t259 = (v7900 << 0x17)
  t260 = zext<?>(v7913)
  t261 = (v7902 + v7914)
  t262 = (v7929 & v7921)
  t263 = zext<?>(v7944)
  t264 = zext<?>(v7952)
  t265 = zext<?>(v7962)
  t266 = (v7963 << 0x2e)
  t267 = (v7970 | v7931)
  t268 = -(v7977)
  t269 = (v7996 + v7977)
  t270 = (v7940 - v8000)
  t271 = (v8002 * v5664)
  t272 = (v7996 + v8010)
  t273 = (v7986 - v8014)
  t274 = (v8030 - v8000)
  t275 = -(v8000)
  t276 = (v8000 + v8010)
  t277 = (v8032 - v8010)
  t278 = (v8042 - v8010)
  t279 = (v8050 + v8074)
  t280 = (v8086 - v8074)
  t281 = (v8066 - v8074)
  t282 = (v8088 * v6080)
  t283 = (v8078 + v8104)
  t284 = (v8096 - v8104)
  t285 = (v8138 * v8140)
  t286 = zext<?>(v8160)
  t287 = zext<?>(v8169)
  t288 = zext<?>(v8181)
  t289 = concat(0x0, (((~(v8198) & ~(v8202)) == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v8206)
  t291 = zext<?>(v8215)
  t292 = zext<?>(v8223)
  t293 = zext<?>(v8233)
  t294 = concat(0x7fff001fee, (((~(v8243) & ~(v8247)) == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, ((((~(v8198) & ~(v8202)) == 1) ? 0x1 : 0x0) | (((~(v8243) & ~(v8247)) == 1) ? 0x1 : 0x0)))
  t296 = zext<?>(v8374)
  t297 = zext<?>(v8377)
  t298 = zext<?>(v8386)
  t299 = zext<?>(v8395)
  t300 = zext<?>(v8404)
  t301 = (v8405 << 0x2e)
  t302 = (v8412 | v7931)
  t303 = (v7591 >> 0x26)
  t304 = zext<?>(v8433)
  t305 = (v7977 - v8419)
  t306 = (v8441 * v8434)
  t307 = (v8453 - v8419)
  t308 = (v8455 - v8449)
  t309 = (v8463 * v6993)
  t310 = (v8471 + v8449)
  t311 = (v8475 + v8419)
  t312 = (v8504 - v8511)
  t313 = (v8521 + v8513)
  t314 = (v8558 * v6993)
  t315 = (v8609 - v8607)
  t316 = (v8639 * v8647)
  t317 = (v8603 + v8649)
  t318 = (v8629 - v8649)
  t319 = (v8669 - v8653)
  t320 = (v8671 * v8679)
  t321 = (v8661 - v8681)
  t322 = (v8693 + v8685)
  t323 = (v8681 + v8653)
  t324 = (v8711 + v8703)
  t325 = (v8746 + v8611)
  t326 = (v8748 * v8679)
  t327 = (v8758 + v8766)
  t328 = (v8829 * v8647)
  t329 = (v8819 - v8837)
  t330 = (v8849 + v8841)
  t331 = (v8841 - v8859)
  t332 = (v8863 + v8869)
  t333 = (v8877 * v8679)
  t334 = (v8869 - v8885)
  t335 = (v8897 + v8889)
  t336 = (v8919 + v8911)
  t337 = (v8941 + v8837)
  t338 = (v8949 + v8859)
  t339 = (v8957 + v8885)
  t340 = (v8989 + v8981)
  t341 = (v8991 + v8251)
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2050)
  t350 = extract<55:48>(v2050)
  t351 = extract<47:40>(v2050)
  t352 = extract<39:32>(v2050)
  t353 = extract<31:24>(v2050)
  t354 = extract<23:16>(v2050)
  t355 = extract<15:8>(v2050)
  t356 = extract<63:56>(v2054)
  t357 = extract<55:48>(v2054)
  t358 = extract<47:40>(v2054)
  t359 = extract<39:32>(v2054)
  t360 = extract<31:24>(v2054)
  t361 = extract<23:16>(v2054)
  t362 = extract<15:8>(v2054)
  t363 = extract<63:56>(v2058)
  t364 = extract<55:48>(v2058)
  t365 = extract<47:40>(v2058)
  t366 = extract<39:32>(v2058)
  t367 = extract<31:24>(v2058)
  t368 = extract<23:16>(v2058)
  t369 = extract<15:8>(v2058)
  t370 = extract<63:56>(v2056)
  t371 = extract<55:48>(v2056)
  t372 = extract<47:40>(v2056)
  t373 = extract<39:32>(v2056)
  t374 = extract<31:24>(v2056)
  t375 = extract<23:16>(v2056)
  t376 = extract<15:8>(v2056)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2053)
  t385 = extract<55:48>(v2053)
  t386 = extract<47:40>(v2053)
  t387 = extract<39:32>(v2053)
  t388 = extract<31:24>(v2053)
  t389 = extract<23:16>(v2053)
  t390 = extract<15:8>(v2053)
  t391 = extract<63:56>(v2055)
  t392 = extract<55:48>(v2055)
  t393 = extract<47:40>(v2055)
  t394 = extract<39:32>(v2055)
  t395 = extract<31:24>(v2055)
  t396 = extract<23:16>(v2055)
  t397 = extract<15:8>(v2055)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v2403)
  t406 = extract<55:48>(v2403)
  t407 = extract<47:40>(v2403)
  t408 = extract<39:32>(v2403)
  t409 = extract<31:24>(v2403)
  t410 = extract<23:16>(v2403)
  t411 = extract<15:8>(v2403)
  t412 = extract<63:56>(v2059)
  t413 = extract<55:48>(v2059)
  t414 = extract<47:40>(v2059)
  t415 = extract<39:32>(v2059)
  t416 = extract<31:24>(v2059)
  t417 = extract<23:16>(v2059)
  t418 = extract<15:8>(v2059)
  t419 = extract<63:56>(v2049)
  t420 = extract<55:48>(v2049)
  t421 = extract<47:40>(v2049)
  t422 = extract<39:32>(v2049)
  t423 = extract<31:24>(v2049)
  t424 = extract<23:16>(v2049)
  t425 = extract<15:8>(v2049)
  t426 = extract<63:56>(v2792)
  t427 = extract<55:48>(v2792)
  t428 = extract<47:40>(v2792)
  t429 = extract<39:32>(v2792)
  t430 = extract<31:24>(v2792)
  t431 = extract<23:16>(v2792)
  t432 = extract<15:8>(v2792)
  t433 = extract<63:56>(v3136)
  t434 = extract<55:48>(v3136)
  t435 = extract<47:40>(v3136)
  t436 = extract<39:32>(v3136)
  t437 = extract<31:24>(v3136)
  t438 = extract<23:16>(v3136)
  t439 = extract<15:8>(v3136)
  t440 = extract<63:56>(v3739)
  t441 = extract<55:48>(v3739)
  t442 = extract<47:40>(v3739)
  t443 = extract<39:32>(v3739)
  t444 = extract<31:24>(v3739)
  t445 = extract<23:16>(v3739)
  t446 = extract<15:8>(v3739)
  t447 = extract<63:56>(v3752)
  t448 = extract<55:48>(v3752)
  t449 = extract<47:40>(v3752)
  t450 = extract<39:32>(v3752)
  t451 = extract<31:24>(v3752)
  t452 = extract<23:16>(v3752)
  t453 = extract<15:8>(v3752)
  t454 = extract<63:56>(v3778)
  t455 = extract<55:48>(v3778)
  t456 = extract<47:40>(v3778)
  t457 = extract<39:32>(v3778)
  t458 = extract<31:24>(v3778)
  t459 = extract<23:16>(v3778)
  t460 = extract<15:8>(v3778)
  t461 = extract<63:56>(v3817)
  t462 = extract<55:48>(v3817)
  t463 = extract<47:40>(v3817)
  t464 = extract<39:32>(v3817)
  t465 = extract<31:24>(v3817)
  t466 = extract<23:16>(v3817)
  t467 = extract<15:8>(v3817)
  t468 = extract<63:56>(v3830)
  t469 = extract<55:48>(v3830)
  t470 = extract<47:40>(v3830)
  t471 = extract<39:32>(v3830)
  t472 = extract<31:24>(v3830)
  t473 = extract<23:16>(v3830)
  t474 = extract<15:8>(v3830)
  t475 = extract<63:56>(v3843)
  t476 = extract<55:48>(v3843)
  t477 = extract<47:40>(v3843)
  t478 = extract<39:32>(v3843)
  t479 = extract<31:24>(v3843)
  t480 = extract<23:16>(v3843)
  t481 = extract<15:8>(v3843)
  t482 = extract<63:56>(v3856)
  t483 = extract<55:48>(v3856)
  t484 = extract<47:40>(v3856)
  t485 = extract<39:32>(v3856)
  t486 = extract<31:24>(v3856)
  t487 = extract<23:16>(v3856)
  t488 = extract<15:8>(v3856)
  t489 = extract<63:56>(v3869)
  t490 = extract<55:48>(v3869)
  t491 = extract<47:40>(v3869)
  t492 = extract<39:32>(v3869)
  t493 = extract<31:24>(v3869)
  t494 = extract<23:16>(v3869)
  t495 = extract<15:8>(v3869)
  t496 = extract<63:56>(v3882)
  t497 = extract<55:48>(v3882)
  t498 = extract<47:40>(v3882)
  t499 = extract<39:32>(v3882)
  t500 = extract<31:24>(v3882)
  t501 = extract<23:16>(v3882)
  t502 = extract<15:8>(v3882)
  t503 = (v5221 - v5214)
  t504 = (extract<31:0>(v5258) + zext<?>(v5267))
  t505 = (v5273 >> 0x1a)
  t506 = (v5298 & 0x1)
  t507 = extract<31:0>(v5316)
  t508 = (((((v5625 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5306) & extract<7:0>(v5316)) ^ extract<7:0>(v5306)))) & extract<7:0>(v5316)) ^ (((v5625 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5306) & extract<7:0>(v5316)) ^ extract<7:0>(v5306)))))
  t509 = zext<?>(v5659)
  t510 = (v5660 & 0x1)
  t511 = extract<63:56>(v5664)
  t512 = extract<55:48>(v5664)
  t513 = extract<47:40>(v5664)
  t514 = extract<39:32>(v5664)
  t515 = extract<31:24>(v5663)
  t516 = extract<23:16>(v5663)
  t517 = extract<15:8>(v5663)
  t518 = extract<63:56>(v5945)
  t519 = extract<55:48>(v5945)
  t520 = extract<47:40>(v5945)
  t521 = extract<39:32>(v5945)
  t522 = extract<31:24>(v5945)
  t523 = extract<23:16>(v5945)
  t524 = extract<15:8>(v5945)
  t525 = (extract<31:0>(v6037) & 0x1)
  t526 = extract<63:56>(v6080)
  t527 = extract<55:48>(v6080)
  t528 = extract<47:40>(v6080)
  t529 = extract<39:32>(v6080)
  t530 = extract<31:24>(v6079)
  t531 = extract<23:16>(v6079)
  t532 = extract<15:8>(v6079)
  t533 = extract<63:56>(v6109)
  t534 = extract<55:48>(v6109)
  t535 = extract<47:40>(v6109)
  t536 = extract<39:32>(v6109)
  t537 = extract<31:24>(v6109)
  t538 = extract<23:16>(v6109)
  t539 = extract<15:8>(v6109)
  t540 = extract<63:56>(v6167)
  t541 = extract<55:48>(v6167)
  t542 = extract<47:40>(v6167)
  t543 = extract<39:32>(v6167)
  t544 = extract<31:24>(v6167)
  t545 = extract<23:16>(v6167)
  t546 = extract<15:8>(v6167)
  t547 = (v6328 - v6335)
  t548 = (v6398 - v6405)
  t549 = ((v6413 == 1) ? 0x1 : 0x0)
  t550 = (v6472 - v6479)
  t551 = ((v6487 == 1) ? 0x1 : 0x0)
  t552 = ((((v6413 == 1) ? 0x1 : 0x0) & ((v6343 == 1) ? 0x1 : 0x0)) & ((v6487 == 1) ? 0x1 : 0x0))
  t553 = zext<?>(v6676)
  t554 = extract<63:56>(v6744)
  t555 = extract<55:48>(v6744)
  t556 = extract<47:40>(v6744)
  t557 = extract<39:32>(v6744)
  t558 = extract<31:24>(v6744)
  t559 = extract<23:16>(v6744)
  t560 = extract<15:8>(v6744)
  t561 = extract<63:56>(v7004)
  t562 = extract<55:48>(v7004)
  t563 = extract<47:40>(v7004)
  t564 = extract<39:32>(v7004)
  t565 = extract<31:24>(v7004)
  t566 = extract<23:16>(v7004)
  t567 = extract<15:8>(v7004)
  t568 = ((((v6343 == 1) ? 0x1 : 0x0) & ((v6487 == 1) ? 0x1 : 0x0)) & ((v6413 == 1) ? 0x1 : 0x0))
  t569 = zext<?>(v7094)
  t570 = extract<31:0>(v7160)
  t571 = (v7185 & 0x7fffff)
  t572 = (v7170 & 0x7fffff)
  t573 = extract<31:0>(v7215)
  t574 = (v7222 & 0x7fffff)
  t575 = -(v7196)
  t576 = -(extract<31:0>(v7285))
  t577 = (v7242 & 0x7fffff)
  t578 = (v7305 & 0x7fffff)
  t579 = extract<31:0>(v7348)
  t580 = (v7340 - v7332)
  t581 = (v7245 + extract<31:0>(v7285))
  t582 = -(v7444)
  t583 = (v7453 & 0x7fffff)
  t584 = (extract<31:0>(v7476) & extract<31:0>(v7285))
  t585 = (v7478 | extract<31:0>(v7442))
  t586 = (v7486 + v7364)
  t587 = (v7505 - v7494)
  t588 = extract<63:56>(v7570)
  t589 = extract<55:48>(v7570)
  t590 = extract<47:40>(v7570)
  t591 = extract<39:32>(v7570)
  t592 = extract<31:24>(v7570)
  t593 = extract<23:16>(v7570)
  t594 = extract<15:8>(v7570)
  t595 = extract<31:0>(v7591)
  t596 = (v7593 & 0x3fe000)
  t597 = (v7606 & 0x7ff)
  t598 = (v7609 << 0x9)
  t599 = (v7625 << 0x9)
  t600 = (v7628 & 0x300000)
  t601 = (v7638 | v7617)
  t602 = (0x3fe000 & extract<31:0>(v7656))
  t603 = extract<31:0>(v7656)
  t604 = (v7671 & 0x7ff)
  t605 = (v7674 << 0x9)
  t606 = (extract<31:0>(v7656) << 0x9)
  t607 = (v7690 & 0x300000)
  t608 = (v7698 | v7682)
  t609 = (v7596 >> 0xd)
  t610 = (v7714 | v7706)
  t611 = (v7646 - v7617)
  t612 = (v7722 + zext<?>(v7732))
  t613 = (v7738 << 0x16)
  t614 = (v7749 | v7646)
  t615 = (0x7ff & extract<31:0>(v7767))
  t616 = (v7774 << 0x9)
  t617 = (v7663 >> 0xd)
  t618 = (v7790 | v7782)
  t619 = (extract<31:0>(v7767) << 0x9)
  t620 = (v7806 & 0x300000)
  t621 = (v7814 | v7798)
  t622 = (v7738 & 0x3fffff)
  t623 = (v7830 >> 0x1)
  t624 = (v7682 - v7706)
  t625 = (v7830 - v7706)
  t626 = ((extract<31:0>(v7863) + v7822) + zext<?>(v7867))
  t627 = (v7873 << 0x15)
  t628 = (v7884 | v7840)
  t629 = (v7757 & 0x7ffe00)
  t630 = (v7873 & 0x3ffffc)
  t631 = (v7944 >> 0x2)
  t632 = (v7952 | 0x3fffc)
  t633 = (v7757 + 0x7ffe00)
  t634 = (v8160 & 0x7ffe00)
  t635 = (v7892 & 0x7fffff)
  t636 = (v7913 - v8169)
  t637 = (v7892 + extract<31:0>(v8204))
  t638 = (v8206 - 0x1)
  t639 = (v8215 & 0x7fffff)
  t640 = (v7952 | 0x1)
  t641 = (v8181 - v8223)
  t642 = extract<63:56>(v8251)
  t643 = extract<55:48>(v8251)
  t644 = extract<47:40>(v8251)
  t645 = extract<39:32>(v8251)
  t646 = extract<31:24>(v8251)
  t647 = extract<23:16>(v8251)
  t648 = extract<15:8>(v8251)
  t649 = extract<63:56>(v6934)
  t650 = extract<55:48>(v6934)
  t651 = extract<47:40>(v6934)
  t652 = extract<39:32>(v6934)
  t653 = extract<31:24>(v6934)
  t654 = extract<23:16>(v6934)
  t655 = extract<15:8>(v6934)
  t656 = extract<63:56>(v8275)
  t657 = extract<55:48>(v8275)
  t658 = extract<47:40>(v8275)
  t659 = extract<39:32>(v8275)
  t660 = extract<31:24>(v8275)
  t661 = extract<23:16>(v8275)
  t662 = extract<15:8>(v8275)
  t663 = extract<63:56>(v8327)
  t664 = extract<55:48>(v8327)
  t665 = extract<47:40>(v8327)
  t666 = extract<39:32>(v8327)
  t667 = extract<31:24>(v8327)
  t668 = extract<23:16>(v8327)
  t669 = extract<15:8>(v8327)
  t670 = extract<63:56>(v8130)
  t671 = extract<55:48>(v8130)
  t672 = extract<47:40>(v8130)
  t673 = extract<39:32>(v8130)
  t674 = extract<31:24>(v8130)
  t675 = extract<23:16>(v8130)
  t676 = extract<15:8>(v8130)
  t677 = extract<63:56>(v8150)
  t678 = extract<55:48>(v8150)
  t679 = extract<47:40>(v8150)
  t680 = extract<39:32>(v8150)
  t681 = extract<31:24>(v8150)
  t682 = extract<23:16>(v8150)
  t683 = extract<15:8>(v8150)
  t684 = ((((~(v8198) & ~(v8202)) == 1) ? 0x1 : 0x0) | (((~(v8243) & ~(v8247)) == 1) ? 0x1 : 0x0))
  t685 = zext<?>(v8373)
  t686 = (v8233 + v8374)
  t687 = (v7952 + v8374)
  t688 = (v8386 - v8377)
  t689 = (v8395 + 0x1)
  t690 = (extract<31:0>(v8426) & 0x1)
  t691 = extract<63:56>(v8483)
  t692 = extract<55:48>(v8483)
  t693 = extract<47:40>(v8483)
  t694 = extract<39:32>(v8483)
  t695 = extract<31:24>(v8483)
  t696 = extract<23:16>(v8483)
  t697 = extract<15:8>(v8483)
  t698 = extract<63:56>(v8535)
  t699 = extract<55:48>(v8535)
  t700 = extract<47:40>(v8535)
  t701 = extract<39:32>(v8535)
  t702 = extract<31:24>(v8535)
  t703 = extract<23:16>(v8535)
  t704 = extract<15:8>(v8535)
  t705 = extract<63:56>(v8570)
  t706 = extract<55:48>(v8570)
  t707 = extract<47:40>(v8570)
  t708 = extract<39:32>(v8570)
  t709 = extract<31:24>(v8570)
  t710 = extract<23:16>(v8570)
  t711 = extract<15:8>(v8570)
  t712 = extract<63:56>(v8727)
  t713 = extract<55:48>(v8727)
  t714 = extract<47:40>(v8727)
  t715 = extract<39:32>(v8727)
  t716 = extract<31:24>(v8727)
  t717 = extract<23:16>(v8727)
  t718 = extract<15:8>(v8727)
  t719 = extract<63:56>(v8770)
  t720 = extract<55:48>(v8770)
  t721 = extract<47:40>(v8770)
  t722 = extract<39:32>(v8770)
  t723 = extract<31:24>(v8770)
  t724 = extract<23:16>(v8770)
  t725 = extract<15:8>(v8770)
  t726 = extract<7:0>(v9065)
  t727 = (0x2 * extract<7:0>(v9065))
  t728 = (0x3 * extract<7:0>(v9065))
  t729 = (0x4 * extract<7:0>(v9065))
  t730 = (0x5 * extract<7:0>(v9065))
  t731 = (0x6 * extract<7:0>(v9065))
  t732 = (0x7 * extract<7:0>(v9065))
  t733 = (0x8 * extract<7:0>(v9065))
  t734 = (0x9 * extract<7:0>(v9065))
  t735 = (0xa * extract<7:0>(v9065))
  t736 = (0xb * extract<7:0>(v9065))
  t737 = (0xc * extract<7:0>(v9065))
  t738 = (0xd * extract<7:0>(v9065))
  t739 = (0xe * extract<7:0>(v9065))
  t740 = (0xf * extract<7:0>(v9065))
  t741 = (0x10 * extract<7:0>(v9065))
  t742 = (0x11 * extract<7:0>(v9065))
  t743 = (0x12 * extract<7:0>(v9065))
  t744 = (0x13 * extract<7:0>(v9065))
  t745 = (0x14 * extract<7:0>(v9065))
  t746 = (0x15 * extract<7:0>(v9065))
  t747 = (0x16 * extract<7:0>(v9065))
  t748 = (0x17 * extract<7:0>(v9065))
  t749 = (0x18 * extract<7:0>(v9065))
  t750 = (0x19 * extract<7:0>(v9065))
  t751 = (0x1a * extract<7:0>(v9065))
  t752 = (0x1b * extract<7:0>(v9065))
  t753 = (0x1c * extract<7:0>(v9065))
  t754 = (0x1d * extract<7:0>(v9065))
  t755 = (0x1e * extract<7:0>(v9065))
  t756 = (0x1f * extract<7:0>(v9065))
  t757 = (0x20 * extract<7:0>(v9065))
  t758 = (0x21 * extract<7:0>(v9065))
  t759 = (0x22 * extract<7:0>(v9065))
  t760 = (0x23 * extract<7:0>(v9065))
  t761 = (0x24 * extract<7:0>(v9065))
  t762 = (0x25 * extract<7:0>(v9065))
  t763 = (0x26 * extract<7:0>(v9065))
  t764 = (0x27 * extract<7:0>(v9065))
  t765 = (0x28 * extract<7:0>(v9065))
  t766 = (0x29 * extract<7:0>(v9065))
  t767 = (0x2a * extract<7:0>(v9065))
  t768 = (0x2b * extract<7:0>(v9065))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140232c98: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141eea02d: mov rbp, rsp
    rbp = v2770;

    // 0x141eea037: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141eea046: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141eea04e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141eea05d: mov rsi, rax
    rsi = v2809;

    // 0x141eea060: mov rdx, rax
    rdx = v2809;

    // 0x141eea063: sub rsi, rcx
    rsi = t1;

    // 0x141eea066: mov r13, rsi
    r13 = v2815;

    // 0x141eea07b: mov r9, rcx
    r9 = v2842;

    // 0x141eea07e: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141eea09a: mov rcx, rdx
    rcx = v2813;

    // 0x141eea09d: mov rsi, rdx
    rsi = v2813;

    // 0x141eea0a3: mov rax, rcx
    rax = v2872;

    // 0x141eea0b6: imul rdx, r9
    rdx = v2892;

    // 0x141eea0cd: mov rax, rsi
    rax = v2870;

    // 0x141eea0d3: mov rdx, rax
    rdx = v2931;

    // 0x141eea0e6: imul rsi, r9
    rsi = v2951;

    // 0x141eea111: imul rdx, r9
    rdx = v3009;

    // 0x141eea115: mov rdi, r9
    rdi = v2844;

    // 0x141eea122: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141eea12a: mov rsi, r9
    rsi = v3050;

    // 0x141eea13b: mov rax, rsi
    rax = v3054;

    // 0x141eea141: mov r15, rax
    r15 = v3065;

    // 0x141eea175: imul r13, rdi
    r13 = v2823;

    // 0x141eea18a: add rax, r15
    rax = v3070;

    // 0x141eea199: mov r10, rax
    r10 = v3160;

    // 0x141eea19f: add r10, r10
    r10 = v3180;

    // 0x141eea1a2: lea rsi, [rax + r9]
    rsi = v3176;

    // 0x141eea1a6: mov rbx, rsi
    rbx = v3195;

    // 0x141eea1a9: sub rsi, r10
    rsi = v3195;

    // 0x141eea1af: mov r10, rax
    r10 = v3160;

    // 0x141eea208: mov rdx, rax
    rdx = v3343;

    // 0x141eea215: imul rdx, rdi
    rdx = v3361;

    // 0x141eea239: imul rax, r9
    rax = v3411;

    // 0x141eea261: imul rdx, rdi
    rdx = v3477;

    // 0x141eea278: mov rsi, rdx
    rsi = v3489;

    // 0x141eea288: imul rcx, r9
    rcx = v3518;

    // 0x141eea2cc: mov r10, rsi
    r10 = v3614;

    // 0x141eea2d3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3050;

    // 0x141eea2d7: mov rcx, rdi
    rcx = v3628;

    // 0x141eea2e8: mov rax, rcx
    rax = v3632;

    // 0x141eea2ee: mov rsi, rax
    rsi = v3643;

    // 0x141eea2f1: add r10, r9
    r10 = v3622;

    // 0x141eea312: mov rax, rcx
    rax = v3673;

    // 0x141eea330: add rax, rsi
    rax = v3648;

    // 0x141eea336: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141eea341: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141eea34a: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141eea35c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141eea380: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141eea38f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141eea39e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141eea3ad: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141eea3bc: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141eea3cb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141eea3da: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2792;

    // 0x141eea3e1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3136;

    // 0x141eea421: mov r12, rax
    r12 = v3710;

    // 0x141eea428: mov rdi, rax
    rdi = v3710;

    // 0x141eea470: mov rbx, rax
    rbx = v3710;

    // 0x141eea4b4: mov r8, qword ptr [rbp - 0x28]
    r8 = v2971;

    // 0x141eea4b8: mov rdi, qword ptr [rdi + r8]
    rdi = v3899;

    // 0x141eea4cd: mov r8, qword ptr [rbp - 0x20]
    r8 = v3031;

    // 0x141eea4d1: mov rdi, qword ptr [rdi + r8]
    rdi = v3899;

    // 0x141eea4e6: mov r14, qword ptr [rdi + r13]
    r14 = v3899;

    // 0x141eea51a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2846;

    // 0x141eea535: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4349;

    // 0x141eea544: mov r12, qword ptr [rbp - 0x78]
    r12 = v3050;

    // 0x141eea553: add rax, rsi
    rax = v4341;

    // 0x141eea569: mov r10, qword ptr [rbp - 0x18]
    r10 = v3547;

    // 0x141eea571: add rsi, rax
    rsi = v4400;

    // 0x141eea582: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2807;

    // 0x141eea589: mov rcx, rdx
    rcx = v4329;

    // 0x141eea5a6: mov r11, rax
    r11 = v4466;

    // 0x141eea5b3: mov rdx, r14
    rdx = v4250;

    // 0x141eea5b6: xor rdx, rax
    rdx = v4476;

    // 0x141eea5bd: mov rcx, rdx
    rcx = v4487;

    // 0x141eea5c4: mov rsi, rdx
    rsi = v4487;

    // 0x141eea5d1: mov r9, rsi
    r9 = v4516;

    // 0x141eea5de: mov rdi, r14
    rdi = v4250;

    // 0x141eea5e1: xor rdi, rsi
    rdi = v4525;

    // 0x141eea5e8: mov rcx, rdi
    rcx = v4536;

    // 0x141eea5ef: mov rdx, rdi
    rdx = v4536;

    // 0x141eea60e: mov rsi, r14
    rsi = v4250;

    // 0x141eea611: xor rsi, rax
    rsi = v4580;

    // 0x141eea618: mov rcx, rsi
    rcx = v4591;

    // 0x141eea61f: mov r8, rsi
    r8 = v4591;

    // 0x141eea64a: mov rsi, r14
    rsi = v4250;

    // 0x141eea64d: xor rsi, rax
    rsi = v4647;

    // 0x141eea654: mov rcx, rsi
    rcx = v4658;

    // 0x141eea65b: mov r8, rsi
    r8 = v4658;

    // 0x141eea6b1: mov r8, r14
    r8 = v4250;

    // 0x141eea6b4: xor r8, rdi
    r8 = v4773;

    // 0x141eea6bb: mov rcx, r8
    rcx = v4784;

    // 0x141eea6c2: mov r9, r8
    r9 = v4784;

    // 0x141eea6ed: mov r15, rcx
    r15 = v4845;

    // 0x141eea6fe: mov rdi, r12
    rdi = v4357;

    // 0x141eea701: xor rdi, rsi
    rdi = v4865;

    // 0x141eea708: mov rcx, rdi
    rcx = v4876;

    // 0x141eea70f: mov rdx, rdi
    rdx = v4876;

    // 0x141eea723: mov r9, r12
    r9 = v4357;

    // 0x141eea726: xor r9, r8
    r9 = v4905;

    // 0x141eea72d: mov rcx, r9
    rcx = v4916;

    // 0x141eea734: mov r10, r9
    r10 = v4916;

    // 0x141eea766: mov r8, r12
    r8 = v4357;

    // 0x141eea769: xor r8, rdi
    r8 = v4983;

    // 0x141eea770: mov rcx, r8
    rcx = v4994;

    // 0x141eea777: mov r9, r8
    r9 = v4994;

    // 0x141eea7a2: mov r9, r12
    r9 = v4357;

    // 0x141eea7a5: xor r9, r8
    r9 = v5050;

    // 0x141eea7ac: mov rcx, r9
    rcx = v5061;

    // 0x141eea7b3: mov r10, r9
    r10 = v5061;

    // 0x141eea7e6: mov r13, qword ptr [rbp - 0x30]
    r13 = v3021;

    // 0x141eea7fe: sub rdx, rax
    rdx = v5159;

    // 0x141eea801: imul rdx, rcx
    rdx = v5161;

    // 0x141eea805: add rdx, rax
    rdx = v5169;

    // 0x141eea808: mov r11, rdx
    r11 = v5173;

    // 0x141eea825: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3843;

    // 0x141eea82c: imul rdx, r8
    rdx = t2;

    // 0x141eea830: mov rax, rdx
    rax = v5204;

    // 0x141eea833: lea rcx, [r14 + rdx]
    rcx = v5204;

    // 0x141eea841: and rdx, rdi
    rdx = t3;

    // 0x141eea844: and rcx, rdi
    rcx = t4;

    // 0x141eea854: mov rdi, r14
    rdi = v4250;

    // 0x141eea862: shr rax, 0x25
    rax = t5;

    // 0x141eea869: adc eax, edi
    rax = t6;

    // 0x141eea86b: mov r12d, eax
    r12 = t6;

    // 0x141eea86e: shl rax, 0x25
    rax = t7;

    // 0x141eea872: or rax, rcx
    rax = t8;

    // 0x141eea875: shr r12d, 0x1a
    r12 = t9;

    // 0x141eea879: and r12d, 1
    r12 = t10;

    // 0x141eea87d: mov rdi, r8
    rdi = v5202;

    // 0x141eea880: shr rdi, 0x3f
    rdi = t11;

    // 0x141eea884: mov rdx, r14
    rdx = v4250;

    // 0x141eea88b: xor edi, edx
    rdi = t12;

    // 0x141eea88f: xor bl, r12b
    rbx = t13;

    // 0x141eea89c: mov r10, rax
    r10 = v5291;

    // 0x141eea89f: xor r10, r8
    r10 = t14;

    // 0x141eea8a2: imul r10, r8
    r10 = t15;

    // 0x141eea8a6: mov rcx, r10
    rcx = v5360;

    // 0x141eea8a9: shr rcx, 0x3c
    rcx = t16;

    // 0x141eea8ad: mov r9, r10
    r9 = v5360;

    // 0x141eea8b0: shr r9, 0x20
    r9 = t17;

    // 0x141eea8b4: shr r9, cl
    r9 = t18;

    // 0x141eea8b7: and bl, dil
    rbx = t19;

    // 0x141eea8ba: xor bl, r12b
    rbx = t20;

    // 0x141eea8bd: xor r9, r10
    r9 = t21;

    // 0x141eea8c0: imul r9, r8
    r9 = t22;

    // 0x141eea8ce: mov r14, rax
    r14 = v5291;

    // 0x141eea8d1: xor r14, r8
    r14 = t23;

    // 0x141eea8d4: imul r14, r8
    r14 = t24;

    // 0x141eea8d8: mov rcx, r14
    rcx = v5425;

    // 0x141eea8db: shr rcx, 0x3c
    rcx = t25;

    // 0x141eea8df: mov r10, r14
    r10 = v5425;

    // 0x141eea8e2: shr r10, 0x20
    r10 = t26;

    // 0x141eea8e6: shr r10, cl
    r10 = t27;

    // 0x141eea8e9: xor r10, r14
    r10 = t28;

    // 0x141eea8ec: imul r10, r8
    r10 = t29;

    // 0x141eea8f0: xor r10, r9
    r10 = t30;

    // 0x141eea8fd: mov r15, rax
    r15 = v5291;

    // 0x141eea900: xor r15, r14
    r15 = t31;

    // 0x141eea903: imul r15, r14
    r15 = t32;

    // 0x141eea907: mov rcx, r15
    rcx = v5483;

    // 0x141eea90a: shr rcx, 0x3c
    rcx = t33;

    // 0x141eea90e: mov r8, r15
    r8 = v5483;

    // 0x141eea911: shr r8, 0x20
    r8 = t34;

    // 0x141eea915: shr r8, cl
    r8 = t35;

    // 0x141eea922: xor r12, r10
    r12 = t36;

    // 0x141eea925: xor r8, r15
    r8 = t37;

    // 0x141eea928: imul r8, r14
    r8 = t38;

    // 0x141eea92c: xor r8, r9
    r8 = t39;

    // 0x141eea939: xor rax, r10
    rax = t40;

    // 0x141eea93c: imul rax, r10
    rax = t41;

    // 0x141eea940: mov rcx, rax
    rcx = v5548;

    // 0x141eea943: shr rcx, 0x3c
    rcx = t42;

    // 0x141eea947: mov r14, rax
    r14 = v5548;

    // 0x141eea94a: shr r14, 0x20
    r14 = t43;

    // 0x141eea94e: shr r14, cl
    r14 = t44;

    // 0x141eea95b: xor rcx, r8
    rcx = t45;

    // 0x141eea95e: or rcx, r12
    rcx = t46;

    // 0x141eea961: xor r14, rax
    r14 = t47;

    // 0x141eea964: imul r14, r10
    r14 = t48;

    // 0x141eea968: xor r14, r9
    r14 = t49;

    // 0x141eea975: xor rax, r14
    rax = t50;

    // 0x141eea978: or rax, rcx
    rax = t51;

    // 0x141eea97b: not bl
    rbx = t52;

    // 0x141eea97d: setne al
    rax = t53;

    // 0x141eea980: and al, bl
    rax = t54;

    // 0x141eea982: xor dl, al
    rdx = t55;

    // 0x141eea984: and dl, dil
    rdx = t56;

    // 0x141eea987: xor dl, al
    rdx = t57;

    // 0x141eea989: movzx eax, dl
    rax = t58;

    // 0x141eea98c: and eax, r13d
    rax = t59;

    // 0x141eea98f: mov r14, rax
    r14 = v5664;

    // 0x141eea9a0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3778;

    // 0x141eea9a4: mov r8, rbx
    r8 = v5686;

    // 0x141eea9a7: xor r8, rdx
    r8 = t60;

    // 0x141eea9aa: imul r8, rdx
    r8 = t61;

    // 0x141eea9ae: mov rcx, r8
    rcx = v5697;

    // 0x141eea9b1: shr rcx, 0x3c
    rcx = t62;

    // 0x141eea9b5: mov rdi, r8
    rdi = v5697;

    // 0x141eea9b8: shr rdi, 0x20
    rdi = t63;

    // 0x141eea9bc: shr rdi, cl
    rdi = t64;

    // 0x141eea9c9: mov r10, rbx
    r10 = v5686;

    // 0x141eea9cc: xor r10, r9
    r10 = t65;

    // 0x141eea9cf: imul r10, r9
    r10 = t66;

    // 0x141eea9d3: mov rcx, r10
    rcx = v5737;

    // 0x141eea9d6: shr rcx, 0x3c
    rcx = t67;

    // 0x141eea9da: mov rax, r10
    rax = v5737;

    // 0x141eea9dd: shr rax, 0x20
    rax = t68;

    // 0x141eea9e1: shr rax, cl
    rax = t69;

    // 0x141eea9e4: xor rdi, r8
    rdi = t70;

    // 0x141eea9e7: imul rdi, rdx
    rdi = t71;

    // 0x141eea9eb: xor rax, r10
    rax = t72;

    // 0x141eea9ee: imul rax, r9
    rax = t73;

    // 0x141eea9f2: xor rdi, rax
    rdi = t74;

    // 0x141eea9ff: xor rdx, rdi
    rdx = t75;

    // 0x141eeaa0c: mov r8, rbx
    r8 = v5686;

    // 0x141eeaa0f: xor r8, rdi
    r8 = t76;

    // 0x141eeaa12: imul r8, rdi
    r8 = t77;

    // 0x141eeaa16: mov rcx, r8
    rcx = v5815;

    // 0x141eeaa19: shr rcx, 0x3c
    rcx = t78;

    // 0x141eeaa1d: mov r9, r8
    r9 = v5815;

    // 0x141eeaa20: shr r9, 0x20
    r9 = t79;

    // 0x141eeaa24: shr r9, cl
    r9 = t80;

    // 0x141eeaa27: xor r9, r8
    r9 = t81;

    // 0x141eeaa2a: imul r9, rdi
    r9 = t82;

    // 0x141eeaa2e: xor r9, rax
    r9 = t83;

    // 0x141eeaa3b: xor r8, r9
    r8 = t84;

    // 0x141eeaa48: mov r9, rbx
    r9 = v5686;

    // 0x141eeaa4b: xor r9, rdi
    r9 = t85;

    // 0x141eeaa4e: imul r9, rdi
    r9 = t86;

    // 0x141eeaa52: mov rcx, r9
    rcx = v5882;

    // 0x141eeaa55: shr rcx, 0x3c
    rcx = t87;

    // 0x141eeaa59: mov r10, r9
    r10 = v5882;

    // 0x141eeaa5c: shr r10, 0x20
    r10 = t88;

    // 0x141eeaa60: shr r10, cl
    r10 = t89;

    // 0x141eeaa63: or r8, rdx
    r8 = t90;

    // 0x141eeaa66: xor r10, r9
    r10 = t91;

    // 0x141eeaa69: imul r10, rdi
    r10 = t92;

    // 0x141eeaa6d: xor r10, rax
    r10 = t93;

    // 0x141eeaa7a: xor rcx, r10
    rcx = t94;

    // 0x141eeaa7d: imul rsi, r14
    rsi = t95;

    // 0x141eeaa81: mov r13, qword ptr [rbp - 0x50]
    r13 = v2807;

    // 0x141eeaa88: mov r10, qword ptr [rbp - 0x10]
    r10 = v3401;

    // 0x141eeaa97: lea rdi, [r11 + rsi]
    rdi = t96;

    // 0x141eeaa9b: mov r14, rsi
    r14 = v5945;

    // 0x141eeaaaf: sub rsi, rdi
    rsi = t97;

    // 0x141eeaab2: neg rdi
    rdi = t98;

    // 0x141eeaab5: imul rsi, rdx
    rsi = v6001;

    // 0x141eeaabc: or rcx, r8
    rcx = t99;

    // 0x141eeaabf: sete r9b
    r9 = t100;

    // 0x141eeaac3: mov rdx, r9
    rdx = v6035;

    // 0x141eeaad0: mov r9, rbx
    r9 = v5686;

    // 0x141eeaad3: xor r9, r8
    r9 = t101;

    // 0x141eeaad6: imul r9, r8
    r9 = t102;

    // 0x141eeaada: mov rcx, r9
    rcx = v6050;

    // 0x141eeaadd: mov rbx, r9
    rbx = v6050;

    // 0x141eeaae0: shr rcx, 0x3c
    rcx = t103;

    // 0x141eeaae4: shr r9, 0x20
    r9 = t104;

    // 0x141eeaae8: shr r9, cl
    r9 = t105;

    // 0x141eeaaeb: and edx, r10d
    rdx = t106;

    // 0x141eeaaf2: xor r9, rbx
    r9 = t107;

    // 0x141eeaaf5: imul r9, r8
    r9 = t108;

    // 0x141eeaaf9: xor r9, rax
    r9 = t109;

    // 0x141eeab03: mov rcx, r9
    rcx = v6109;

    // 0x141eeab06: sub rcx, r11
    rcx = t110;

    // 0x141eeab09: sub rcx, r14
    rcx = t111;

    // 0x141eeab0c: sub rcx, rsi
    rcx = t112;

    // 0x141eeab19: add rax, rcx
    rax = t113;

    // 0x141eeab1c: imul rax, rdx
    rax = t114;

    // 0x141eeab20: lea rcx, [rsi + rax]
    rcx = t115;

    // 0x141eeab2b: sub rdi, rcx
    rdi = t116;

    // 0x141eeab38: add r9, rdi
    r9 = t117;

    // 0x141eeab45: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x141eeab4c: mov rbx, rdx
    rbx = v6200;

    // 0x141eeab4f: xor rbx, r10
    rbx = t118;

    // 0x141eeab52: imul rbx, r10
    rbx = t119;

    // 0x141eeab56: mov rcx, rbx
    rcx = v6211;

    // 0x141eeab59: shr rcx, 0x3c
    rcx = t120;

    // 0x141eeab5d: mov rdi, rbx
    rdi = v6211;

    // 0x141eeab60: shr rdi, 0x20
    rdi = t121;

    // 0x141eeab64: shr rdi, cl
    rdi = t122;

    // 0x141eeab71: mov r15, rdx
    r15 = v6200;

    // 0x141eeab74: xor r15, r14
    r15 = t123;

    // 0x141eeab77: imul r15, r14
    r15 = t124;

    // 0x141eeab7b: mov rcx, r15
    rcx = v6251;

    // 0x141eeab7e: shr rcx, 0x3c
    rcx = t125;

    // 0x141eeab82: mov r12, r15
    r12 = v6251;

    // 0x141eeab85: shr r12, 0x20
    r12 = t126;

    // 0x141eeab89: shr r12, cl
    r12 = t127;

    // 0x141eeab8c: xor rdi, rbx
    rdi = t128;

    // 0x141eeab8f: imul rdi, r10
    rdi = t129;

    // 0x141eeab93: xor r12, r15
    r12 = t130;

    // 0x141eeab96: imul r12, r14
    r12 = t131;

    // 0x141eeab9a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3547;

    // 0x141eeabac: xor r12, rdi
    r12 = t132;

    // 0x141eeabbc: sete r13b
    r13 = t133;

    // 0x141eeabca: mov rbx, rdx
    rbx = v6200;

    // 0x141eeabcd: xor rbx, r10
    rbx = t134;

    // 0x141eeabd0: imul rbx, r10
    rbx = t135;

    // 0x141eeabd4: mov rcx, rbx
    rcx = v6358;

    // 0x141eeabd7: shr rcx, 0x3c
    rcx = t136;

    // 0x141eeabdb: mov r14, rbx
    r14 = v6358;

    // 0x141eeabde: shr r14, 0x20
    r14 = t137;

    // 0x141eeabe2: shr r14, cl
    r14 = t138;

    // 0x141eeabe5: xor r14, rbx
    r14 = t139;

    // 0x141eeabe8: imul r14, r10
    r14 = t140;

    // 0x141eeabec: xor r14, rdi
    r14 = t141;

    // 0x141eeabfc: sete r11b
    r11 = t142;

    // 0x141eeac0e: mov rbx, rdx
    rbx = v6200;

    // 0x141eeac11: xor rbx, r10
    rbx = t143;

    // 0x141eeac14: imul rbx, r10
    rbx = t144;

    // 0x141eeac18: mov rcx, rbx
    rcx = v6432;

    // 0x141eeac1b: shr rcx, 0x3c
    rcx = t145;

    // 0x141eeac1f: mov r14, rbx
    r14 = v6432;

    // 0x141eeac22: shr r14, 0x20
    r14 = t146;

    // 0x141eeac26: shr r14, cl
    r14 = t147;

    // 0x141eeac29: xor r14, rbx
    r14 = t148;

    // 0x141eeac2c: imul r14, r10
    r14 = t149;

    // 0x141eeac30: xor r14, rdi
    r14 = t150;

    // 0x141eeac40: sete r8b
    r8 = t151;

    // 0x141eeac52: xor rdx, r10
    rdx = t152;

    // 0x141eeac55: imul rdx, r10
    rdx = t153;

    // 0x141eeac59: mov rcx, rdx
    rcx = v6504;

    // 0x141eeac5c: shr rcx, 0x3c
    rcx = t154;

    // 0x141eeac60: mov r15, rdx
    r15 = v6504;

    // 0x141eeac63: shr r15, 0x20
    r15 = t155;

    // 0x141eeac67: shr r15, cl
    r15 = t156;

    // 0x141eeac74: mov r12, qword ptr [rbp - 0x60]
    r12 = v3650;

    // 0x141eeac78: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4414;

    // 0x141eeac87: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4714;

    // 0x141eeac93: xor r15, rdx
    r15 = t157;

    // 0x141eeac96: imul r15, r10
    r15 = t158;

    // 0x141eeac9a: xor r15, rdi
    r15 = t159;

    // 0x141eeac9d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5181;

    // 0x141eeaca1: sub r15, rcx
    r15 = t160;

    // 0x141eeaca4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5945;

    // 0x141eeacab: sub r15, rdi
    r15 = t161;

    // 0x141eeacae: sub r15, rsi
    r15 = t162;

    // 0x141eeacb1: sub r15, rax
    r15 = t163;

    // 0x141eeacb4: sub r15, r9
    r15 = v6602;

    // 0x141eeacc1: add rdx, r15
    rdx = t164;

    // 0x141eeacc4: mov rsi, rcx
    rsi = v6574;

    // 0x141eeacce: add rsi, rdi
    rsi = t165;

    // 0x141eeacd1: add rsi, qword ptr [rbp - 0xc0]
    rsi = t166;

    // 0x141eeacd8: add rsi, r9
    rsi = v6646;

    // 0x141eeacdb: and r11b, r13b
    r11 = t167;

    // 0x141eeacde: and r11b, r8b
    r11 = t168;

    // 0x141eeace1: movzx eax, r11b
    rax = t169;

    // 0x141eeacec: mov rbx, rax
    rbx = v6680;

    // 0x141eeacfd: add rsi, rax
    rsi = t170;

    // 0x141eead00: mov r8, qword ptr [rbp - 0x50]
    r8 = v2807;

    // 0x141eead0d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4218;

    // 0x141eead14: mov rax, r14
    rax = v6733;

    // 0x141eead1a: add rsi, rdx
    rsi = v6706;

    // 0x141eead2b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3739;

    // 0x141eead2f: imul rdx, rcx
    rdx = t171;

    // 0x141eead33: sub rcx, rax
    rcx = v6765;

    // 0x141eead36: mov r9, qword ptr [rbp - 0x48]
    r9 = v4845;

    // 0x141eead3a: mov rdi, r9
    rdi = v6779;

    // 0x141eead3d: mov r10, qword ptr [rbp - 0x98]
    r10 = v5141;

    // 0x141eead44: or rdi, r10
    rdi = v6783;

    // 0x141eead4b: mov r11, qword ptr [rbp - 0x28]
    r11 = v5664;

    // 0x141eead4f: mov rsi, r11
    rsi = v6803;

    // 0x141eead52: or rsi, rdi
    rsi = t172;

    // 0x141eead55: imul rsi, rcx
    rsi = t173;

    // 0x141eead66: add rax, rsi
    rax = v6814;

    // 0x141eead69: sub rdi, rax
    rdi = t174;

    // 0x141eead76: add r12, rdi
    r12 = t175;

    // 0x141eead79: mov r15, qword ptr [rbp - 0x30]
    r15 = v5955;

    // 0x141eead7d: imul r12, r15
    r12 = v6845;

    // 0x141eead81: add rsi, r12
    rsi = t176;

    // 0x141eead84: sub rcx, rsi
    rcx = t177;

    // 0x141eead87: sub rdx, rax
    rdx = t178;

    // 0x141eead8a: sub rdx, r12
    rdx = t179;

    // 0x141eead8d: add r12, rax
    r12 = t180;

    // 0x141eead90: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6080;

    // 0x141eead94: imul rdx, rsi
    rdx = t181;

    // 0x141eead98: sub rcx, rdx
    rcx = t182;

    // 0x141eead9b: add r12, rdx
    r12 = t183;

    // 0x141eead9e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6311;

    // 0x141eeada2: or rbx, rdi
    rbx = v6921;

    // 0x141eeada9: add r12, rcx
    r12 = v6913;

    // 0x141eeadac: mov rax, qword ptr [rbp - 0x80]
    rax = v3752;

    // 0x141eeadb0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4250;

    // 0x141eeadb7: sub rax, rcx
    rax = v6942;

    // 0x141eeadba: or r15, rsi
    r15 = t184;

    // 0x141eeadc1: or r15, rbx
    r15 = v6954;

    // 0x141eeadc4: or r15, r10
    r15 = t185;

    // 0x141eeadc7: or r15, r9
    r15 = v6979;

    // 0x141eeadca: or r15, r11
    r15 = t186;

    // 0x141eeadcd: imul rax, r15
    rax = t187;

    // 0x141eeadd1: add rax, rcx
    rax = v7000;

    // 0x141eeade2: mov rax, qword ptr [rbp - 0x68]
    rax = v3765;

    // 0x141eeadee: add rcx, rax
    rcx = v7025;

    // 0x141eeadff: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3804;

    // 0x141eeae06: sub rax, rdx
    rax = v7056;

    // 0x141eeae0e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3791;

    // 0x141eeae12: sbb rsi, rcx
    rsi = v7068;

    // 0x141eeae15: and r13b, byte ptr [rbp - 1]
    r13 = t188;

    // 0x141eeae19: and r13b, byte ptr [rbp - 2]
    r13 = t189;

    // 0x141eeae1d: movzx r8d, r13b
    r8 = t190;

    // 0x141eeae25: or r8, rdi
    r8 = v6921;

    // 0x141eeae30: add r8, rdx
    r8 = v7058;

    // 0x141eeae41: mov rax, qword ptr [rbp - 0xf0]
    rax = v3856;

    // 0x141eeae48: or ecx, eax
    rcx = t191;

    // 0x141eeae4a: lea r8d, [r14 + rax]
    r8 = t192;

    // 0x141eeae4e: mov edx, r8d
    rdx = t192;

    // 0x141eeae59: mov edi, eax
    rdi = t193;

    // 0x141eeae5b: and edi, esi
    rdi = t194;

    // 0x141eeae5d: and edx, esi
    rdx = t195;

    // 0x141eeae62: mov rcx, rax
    rcx = v7160;

    // 0x141eeae65: mov r11, rax
    r11 = v7160;

    // 0x141eeae68: shr rcx, 0x17
    rcx = t196;

    // 0x141eeae6c: mov r13d, ecx
    r13 = t197;

    // 0x141eeae6f: and r13d, esi
    r13 = t198;

    // 0x141eeae72: mov rsi, r14
    rsi = v6733;

    // 0x141eeae79: lea r9d, [rsi + rcx]
    r9 = t199;

    // 0x141eeae7d: or ecx, esi
    rcx = t200;

    // 0x141eeae8b: seta dil
    rdi = t201;

    // 0x141eeae8f: add r9d, ebx
    r9 = t199;

    // 0x141eeae92: mov edx, r9d
    rdx = t199;

    // 0x141eeae98: sub r9d, edi
    r9 = t202;

    // 0x141eeae9b: mov r10d, r9d
    r10 = t202;

    // 0x141eeae9e: shl r9, 0x17
    r9 = t203;

    // 0x141eeaea2: or r8, r9
    r8 = v7316;

    // 0x141eeaeaa: and edx, eax
    rdx = t204;

    // 0x141eeaeac: and r10d, eax
    r10 = t205;

    // 0x141eeaeaf: shr r11, 0x2e
    r11 = t206;

    // 0x141eeaeba: or r9d, r11d
    r9 = t207;

    // 0x141eeaedf: seta al
    rax = t208;

    // 0x141eeaee2: add ecx, edi
    rcx = t209;

    // 0x141eeaee4: neg ecx
    rcx = t210;

    // 0x141eeaeee: sete dl
    rdx = t211;

    // 0x141eeaef1: and edx, edi
    rdx = t212;

    // 0x141eeaef3: or edx, eax
    rdx = t213;

    // 0x141eeaef5: add edx, r9d
    rdx = t214;

    // 0x141eeaef8: mov rax, r14
    rax = v7355;

    // 0x141eeaefb: add eax, r11d
    rax = t215;

    // 0x141eeaefe: add eax, r13d
    rax = t215;

    // 0x141eeaf01: sub eax, edx
    rax = t216;

    // 0x141eeaf03: mov rcx, rax
    rcx = v7523;

    // 0x141eeaf10: and rax, r8
    rax = t217;

    // 0x141eeaf13: shl rcx, 0x2e
    rcx = t218;

    // 0x141eeaf17: or rax, rcx
    rax = t219;

    // 0x141eeaf1a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3817;

    // 0x141eeaf21: sub rcx, rax
    rcx = t220;

    // 0x141eeaf24: imul rcx, r15
    rcx = t221;

    // 0x141eeaf28: add rcx, rax
    rcx = t222;

    // 0x141eeaf37: mov r13, qword ptr [rbp - 0x88]
    r13 = v2792;

    // 0x141eeaf3e: mov r11d, r13d
    r11 = t223;

    // 0x141eeaf41: and r11d, eax
    r11 = t224;

    // 0x141eeaf49: mov r8d, r13d
    r8 = t225;

    // 0x141eeaf4c: and r8d, ecx
    r8 = t226;

    // 0x141eeaf4f: shl r8d, 9
    r8 = t227;

    // 0x141eeaf53: mov edi, r13d
    rdi = t228;

    // 0x141eeaf56: shl edi, 9
    rdi = t229;

    // 0x141eeaf5e: and edi, esi
    rdi = t230;

    // 0x141eeaf60: or edi, r8d
    rdi = t231;

    // 0x141eeaf63: mov rdx, r13
    rdx = v7591;

    // 0x141eeaf66: shr rdx, 0x16
    rdx = t232;

    // 0x141eeaf6a: and eax, edx
    rax = t233;

    // 0x141eeaf6c: mov ebx, edx
    rbx = t234;

    // 0x141eeaf6e: and ebx, ecx
    rbx = t235;

    // 0x141eeaf70: shl ebx, 9
    rbx = t236;

    // 0x141eeaf73: shl edx, 9
    rdx = t237;

    // 0x141eeaf76: and edx, esi
    rdx = t238;

    // 0x141eeaf78: or edx, ebx
    rdx = t239;

    // 0x141eeaf7a: shr r11d, 0xd
    r11 = t240;

    // 0x141eeaf7e: or r11d, edx
    r11 = t241;

    // 0x141eeaf84: adc r11d, 0
    r11 = t242;

    // 0x141eeaf88: mov r8d, r11d
    r8 = t242;

    // 0x141eeaf8b: shl r11d, 0x16
    r11 = t243;

    // 0x141eeaf8f: or r11d, edi
    r11 = t244;

    // 0x141eeaf92: mov rdi, r13
    rdi = v7591;

    // 0x141eeaf95: shr rdi, 0x2c
    rdi = t245;

    // 0x141eeaf99: and ecx, edi
    rcx = t246;

    // 0x141eeaf9b: shl ecx, 9
    rcx = t247;

    // 0x141eeaf9e: shr eax, 0xd
    rax = t248;

    // 0x141eeafa1: or eax, ecx
    rax = t249;

    // 0x141eeafa3: shl edi, 9
    rdi = t250;

    // 0x141eeafa6: and edi, esi
    rdi = t251;

    // 0x141eeafa8: or edi, eax
    rdi = t252;

    // 0x141eeafaa: and r8d, 0x3fffff
    r8 = t253;

    // 0x141eeafb1: mov eax, r8d
    rax = t253;

    // 0x141eeafb4: shr eax, 1
    rax = t254;

    // 0x141eeafba: seta cl
    rcx = t255;

    // 0x141eeafc0: adc ecx, edi
    rcx = t256;

    // 0x141eeafc2: mov ebx, ecx
    rbx = t256;

    // 0x141eeafc4: shl ecx, 0x15
    rcx = t257;

    // 0x141eeafc7: or ecx, eax
    rcx = t258;

    // 0x141eeafc9: mov rax, rcx
    rax = v7893;

    // 0x141eeafcc: shl rax, 0x17
    rax = t259;

    // 0x141eeafd5: mov edx, r11d
    rdx = t244;

    // 0x141eeafd8: and edx, esi
    rdx = t260;

    // 0x141eeafda: add rax, rdx
    rax = t261;

    // 0x141eeafe7: and r14, rax
    r14 = t262;

    // 0x141eeaffc: and ebx, 0x3ffffc
    rbx = t263;

    // 0x141eeb002: shr ebx, 2
    rbx = t264;

    // 0x141eeb005: mov esi, ebx
    rsi = t264;

    // 0x141eeb007: or esi, 0x3fffc
    rsi = t265;

    // 0x141eeb00d: shl rsi, 0x2e
    rsi = t266;

    // 0x141eeb011: or rsi, r14
    rsi = t267;

    // 0x141eeb014: mov r9, qword ptr [rbp - 0x78]
    r9 = v3050;

    // 0x141eeb018: sub r9, rsi
    r9 = t268;

    // 0x141eeb01b: mov rax, qword ptr [rbp - 0x58]
    rax = v6785;

    // 0x141eeb01f: imul rax, r9
    rax = v7986;

    // 0x141eeb023: lea r8, [rax + rsi]
    r8 = t269;

    // 0x141eeb027: sub rdi, r8
    rdi = t270;

    // 0x141eeb02a: imul rdi, qword ptr [rbp - 0x28]
    rdi = t271;

    // 0x141eeb02f: add rax, rdi
    rax = t272;

    // 0x141eeb032: sub r9, rax
    r9 = t273;

    // 0x141eeb035: mov rax, qword ptr [rbp - 0xf8]
    rax = v4311;

    // 0x141eeb03c: sub rax, r8
    rax = t274;

    // 0x141eeb03f: mov r10, qword ptr [rbp - 0x100]
    r10 = v4359;

    // 0x141eeb046: sub r10, r8
    r10 = t275;

    // 0x141eeb049: add r8, rdi
    r8 = t276;

    // 0x141eeb04c: sub rax, rdi
    rax = t277;

    // 0x141eeb04f: sub r10, rdi
    r10 = t278;

    // 0x141eeb052: imul rax, qword ptr [rbp - 0x30]
    rax = v8058;

    // 0x141eeb057: add r8, rax
    r8 = t279;

    // 0x141eeb05a: mov rdi, r9
    rdi = v8022;

    // 0x141eeb05d: sub rdi, rax
    rdi = t280;

    // 0x141eeb060: sub r10, rax
    r10 = t281;

    // 0x141eeb063: imul rdi, qword ptr [rbp - 0x10]
    rdi = t282;

    // 0x141eeb068: add r8, rdi
    r8 = t283;

    // 0x141eeb06b: sub r10, rdi
    r10 = t284;

    // 0x141eeb06e: mov rax, qword ptr [rbp - 0x38]
    rax = v6923;

    // 0x141eeb076: add r10, r8
    r10 = v8108;

    // 0x141eeb083: mov r8, qword ptr [rbp - 0x118]
    r8 = v3830;

    // 0x141eeb08a: imul rdi, r8
    rdi = t285;

    // 0x141eeb092: add rdi, r8
    rdi = v8140;

    // 0x141eeb09a: add r11d, eax
    r11 = t286;

    // 0x141eeb09d: and r11d, eax
    r11 = t287;

    // 0x141eeb0a0: mov r8d, ecx
    r8 = t258;

    // 0x141eeb0a8: and r8d, eax
    r8 = t288;

    // 0x141eeb0b1: seta r9b
    r9 = t289;

    // 0x141eeb0b5: add ecx, r9d
    rcx = t290;

    // 0x141eeb0b8: dec ecx
    rcx = t291;

    // 0x141eeb0ba: and ecx, eax
    rcx = t292;

    // 0x141eeb0bc: mov edx, ebx
    rdx = t264;

    // 0x141eeb0be: or edx, 1
    rdx = t293;

    // 0x141eeb0c4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2673;

    // 0x141eeb0cb: mov r11, qword ptr [rbp - 0x20]
    r11 = v6744;

    // 0x141eeb0d6: mov rax, qword ptr [rbp - 0x80]
    rax = v7004;

    // 0x141eeb0de: mov rax, qword ptr [rbp - 0x68]
    rax = v7035;

    // 0x141eeb0e6: mov rax, qword ptr [rbp - 0x18]
    rax = v7120;

    // 0x141eeb0f1: mov rax, qword ptr [rbp - 0x70]
    rax = v7139;

    // 0x141eeb0fc: mov rax, qword ptr [rbp - 0x90]
    rax = v7570;

    // 0x141eeb118: mov r12, rcx
    r12 = v8249;

    // 0x141eeb11b: seta cl
    rcx = t294;

    // 0x141eeb11e: or r9b, cl
    r9 = t295;

    // 0x141eeb121: movzx ecx, r9b
    rcx = t296;

    // 0x141eeb125: add edx, ecx
    rdx = t297;

    // 0x141eeb127: add ebx, ecx
    rbx = t298;

    // 0x141eeb129: sub ebx, edx
    rbx = t299;

    // 0x141eeb12b: inc ebx
    rbx = t300;

    // 0x141eeb12d: shl rbx, 0x2e
    rbx = t301;

    // 0x141eeb131: or rbx, r14
    rbx = t302;

    // 0x141eeb134: shr r13, 0x26
    r13 = t303;

    // 0x141eeb138: and r13d, 1
    r13 = t304;

    // 0x141eeb13c: sub rsi, rbx
    rsi = t305;

    // 0x141eeb13f: imul rsi, r13
    rsi = t306;

    // 0x141eeb143: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3843;

    // 0x141eeb14a: sub rdx, rbx
    rdx = t307;

    // 0x141eeb14d: sub rdx, rsi
    rdx = t308;

    // 0x141eeb150: imul rdx, r15
    rdx = t309;

    // 0x141eeb154: add rdx, rsi
    rdx = t310;

    // 0x141eeb157: add rdx, rbx
    rdx = t311;

    // 0x141eeb170: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3869;

    // 0x141eeb177: sub rax, rdx
    rax = t312;

    // 0x141eeb184: add rcx, rax
    rcx = t313;

    // 0x141eeb18c: add rcx, rdx
    rcx = v8511;

    // 0x141eeb197: mov rax, qword ptr [rbp - 0x138]
    rax = v3882;

    // 0x141eeb19e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4235;

    // 0x141eeb1a5: sub rax, rcx
    rax = v8554;

    // 0x141eeb1a8: imul rax, r15
    rax = t314;

    // 0x141eeb1ac: add rax, rcx
    rax = v8566;

    // 0x141eeb1c1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3726;

    // 0x141eeb1cb: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5141;

    // 0x141eeb1d2: imul rax, rbx
    rax = v8593;

    // 0x141eeb1d6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4729;

    // 0x141eeb1dd: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6109;

    // 0x141eeb1e4: sub r8, rdx
    r8 = t315;

    // 0x141eeb1ea: mov rdi, rdx
    rdi = v8619;

    // 0x141eeb1fd: mov r10, qword ptr [rbp - 0x28]
    r10 = v5664;

    // 0x141eeb201: imul rdx, r10
    rdx = t316;

    // 0x141eeb205: add rax, rdx
    rax = t317;

    // 0x141eeb208: sub rcx, rdx
    rcx = t318;

    // 0x141eeb215: sub rdx, rax
    rdx = t319;

    // 0x141eeb218: mov r9, qword ptr [rbp - 0x10]
    r9 = v6080;

    // 0x141eeb21c: imul rdx, r9
    rdx = t320;

    // 0x141eeb220: sub rcx, rdx
    rcx = t321;

    // 0x141eeb22d: add rsi, rcx
    rsi = t322;

    // 0x141eeb230: add rdx, rax
    rdx = t323;

    // 0x141eeb23d: add rax, rdx
    rax = t324;

    // 0x141eeb240: mov r14, qword ptr [rbp - 0x40]
    r14 = v6311;

    // 0x141eeb248: add rax, rsi
    rax = v8713;

    // 0x141eeb25d: add rax, r8
    rax = t325;

    // 0x141eeb26d: imul rax, r9
    rax = t326;

    // 0x141eeb271: add rcx, rax
    rcx = t327;

    // 0x141eeb286: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4845;

    // 0x141eeb298: add rax, rcx
    rax = v8797;

    // 0x141eeb2a1: imul rax, rbx
    rax = v8807;

    // 0x141eeb2b5: imul rdx, r10
    rdx = t328;

    // 0x141eeb2b9: sub rcx, rdx
    rcx = t329;

    // 0x141eeb2c6: add rdi, rcx
    rdi = t330;

    // 0x141eeb2c9: imul rdi, qword ptr [rbp - 0x30]
    rdi = v8851;

    // 0x141eeb2dc: sub rcx, rdi
    rcx = t331;

    // 0x141eeb2df: add r8, rcx
    r8 = t332;

    // 0x141eeb2e2: imul r8, r9
    r8 = t333;

    // 0x141eeb2e6: sub rcx, r8
    rcx = t334;

    // 0x141eeb2f3: add r9, rcx
    r9 = t335;

    // 0x141eeb2fa: sub rcx, r9
    rcx = v8889;

    // 0x141eeb307: add r10, rcx
    r10 = t336;

    // 0x141eeb30f: add rsi, qword ptr [rbp - 0xa8]
    rsi = v2846;

    // 0x141eeb319: add rsi, rdx
    rsi = t337;

    // 0x141eeb31c: add rsi, rdi
    rsi = t338;

    // 0x141eeb31f: add rsi, r8
    rsi = t339;

    // 0x141eeb322: add rsi, r9
    rsi = v8965;

    // 0x141eeb325: add rsi, r10
    rsi = v8973;

    // 0x141eeb332: add rax, rsi
    rax = t340;

    // 0x141eeb335: add rax, r11
    rax = t341;

    // 0x141eeb33f: pop rbp
    rbp = v2057;

    // 0x1404936f8: mov rsp, r12
    rsp = v8362;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6934;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8275;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8288;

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
    r9 = v8327;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8130;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8150;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8483;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8535;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8570;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140493708: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t342;
    *(uint8_t*)0x7fff001fee4e = t343;
    *(uint8_t*)0x7fff001fee4d = t344;
    *(uint8_t*)0x7fff001fee4c = t345;
    *(uint8_t*)0x7fff001fee4b = t346;
    *(uint8_t*)0x7fff001fee4a = t347;
    *(uint8_t*)0x7fff001fee49 = t348;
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
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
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
    *(uint8_t*)0x7fff001fee97 = t356;
    *(uint8_t*)0x7fff001fee96 = t357;
    *(uint8_t*)0x7fff001fee95 = t358;
    *(uint8_t*)0x7fff001fee94 = t359;
    *(uint8_t*)0x7fff001fee93 = t360;
    *(uint8_t*)0x7fff001fee92 = t361;
    *(uint8_t*)0x7fff001fee91 = t362;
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
    *(uint8_t*)0x7fff001feecf = t363;
    *(uint8_t*)0x7fff001feece = t364;
    *(uint8_t*)0x7fff001feecd = t365;
    *(uint8_t*)0x7fff001feecc = t366;
    *(uint8_t*)0x7fff001feecb = t367;
    *(uint8_t*)0x7fff001feeca = t368;
    *(uint8_t*)0x7fff001feec9 = t369;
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
    *(uint8_t*)0x7fff001fee27 = t370;
    *(uint8_t*)0x7fff001fee26 = t371;
    *(uint8_t*)0x7fff001fee25 = t372;
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint8_t*)0x7fff001fee23 = t374;
    *(uint8_t*)0x7fff001fee22 = t375;
    *(uint8_t*)0x7fff001fee21 = t376;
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
    *(uint8_t*)0x7fff001fef2f = t377;
    *(uint8_t*)0x7fff001fef2e = t378;
    *(uint8_t*)0x7fff001fef2d = t379;
    *(uint8_t*)0x7fff001fef2c = t380;
    *(uint8_t*)0x7fff001fef2b = t381;
    *(uint8_t*)0x7fff001fef2a = t382;
    *(uint8_t*)0x7fff001fef29 = t383;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t384;
    *(uint8_t*)0x7fff001fef3e = t385;
    *(uint8_t*)0x7fff001fef3d = t386;
    *(uint8_t*)0x7fff001fef3c = t387;
    *(uint8_t*)0x7fff001fef3b = t388;
    *(uint8_t*)0x7fff001fef3a = t389;
    *(uint8_t*)0x7fff001fef39 = t390;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t391;
    *(uint8_t*)0x7fff001fef46 = t392;
    *(uint8_t*)0x7fff001fef45 = t393;
    *(uint8_t*)0x7fff001fef44 = t394;
    *(uint8_t*)0x7fff001fef43 = t395;
    *(uint8_t*)0x7fff001fef42 = t396;
    *(uint8_t*)0x7fff001fef41 = t397;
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
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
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
    *(uint8_t*)0x7fff001fef97 = t405;
    *(uint8_t*)0x7fff001fef96 = t406;
    *(uint8_t*)0x7fff001fef95 = t407;
    *(uint8_t*)0x7fff001fef94 = t408;
    *(uint8_t*)0x7fff001fef93 = t409;
    *(uint8_t*)0x7fff001fef92 = t410;
    *(uint8_t*)0x7fff001fef91 = t411;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t412;
    *(uint8_t*)0x7fff001fef9e = t413;
    *(uint8_t*)0x7fff001fef9d = t414;
    *(uint8_t*)0x7fff001fef9c = t415;
    *(uint8_t*)0x7fff001fef9b = t416;
    *(uint8_t*)0x7fff001fef9a = t417;
    *(uint8_t*)0x7fff001fef99 = t418;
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
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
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

    // 0x1403e0dd7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140232ca9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140232cba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141eea02c: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141eea03f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t426;
    *(uint8_t*)0x7fff001fedae = t427;
    *(uint8_t*)0x7fff001fedad = t428;
    *(uint8_t*)0x7fff001fedac = t429;
    *(uint8_t*)0x7fff001fedab = t430;
    *(uint8_t*)0x7fff001fedaa = t431;
    *(uint8_t*)0x7fff001feda9 = t432;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141eea075: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5c2ec01ffb5e1cba;

    // 0x141eea086: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2846;

    // 0x141eea0f0: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2971;

    // 0x141eea11e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3031;

    // 0x141eea156: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3050;

    // 0x141eea179: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t433;
    *(uint8_t*)0x7fff001fedee = t434;
    *(uint8_t*)0x7fff001feded = t435;
    *(uint8_t*)0x7fff001fedec = t436;
    *(uint8_t*)0x7fff001fedeb = t437;
    *(uint8_t*)0x7fff001fedea = t438;
    *(uint8_t*)0x7fff001fede9 = t439;
    *(uint64_t*)0x7fff001fede8 = v3136;

    // 0x141eea1d4: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eea1dc: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eea1f4: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x6;
    *(uint8_t*)0x7fff001fed0e = 0xbb;
    *(uint8_t*)0x7fff001fed0d = 0x3;
    *(uint8_t*)0x7fff001fed0c = 0x43;
    *(uint8_t*)0x7fff001fed0b = 0xeb;
    *(uint8_t*)0x7fff001fed0a = 0xfc;
    *(uint8_t*)0x7fff001fed09 = 0xf;
    *(uint64_t*)0x7fff001fed08 = v3323;

    // 0x141eea211: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3021;

    // 0x141eea226: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x27f644ad76bbe946;

    // 0x141eea23d: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3401;

    // 0x141eea298: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe866f4828c0cfd2;

    // 0x141eea29e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3547;

    // 0x141eea2af: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xe8;
    *(uint8_t*)0x7fff001fede6 = 0x8f;
    *(uint8_t*)0x7fff001fede5 = 0x34;
    *(uint8_t*)0x7fff001fede4 = 0x72;
    *(uint8_t*)0x7fff001fede3 = 0x6b;
    *(uint8_t*)0x7fff001fede2 = 0xf4;
    *(uint8_t*)0x7fff001fede1 = 0xdb;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x141eea2f4: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3650;

    // 0x141eea33a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x9;
    *(uint8_t*)0x7fff001fed86 = 0x3d;
    *(uint8_t*)0x7fff001fed85 = 0x95;
    *(uint8_t*)0x7fff001fed84 = 0x9;
    *(uint8_t*)0x7fff001fed83 = 0x75;
    *(uint8_t*)0x7fff001fed82 = 0xe;
    *(uint8_t*)0x7fff001fed81 = 0xd3;
    *(uint64_t*)0x7fff001fed80 = v3726;

    // 0x141eea346: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t440;
    *(uint8_t*)0x7fff001fedfe = t441;
    *(uint8_t*)0x7fff001fedfd = t442;
    *(uint8_t*)0x7fff001fedfc = t443;
    *(uint8_t*)0x7fff001fedfb = t444;
    *(uint8_t*)0x7fff001fedfa = t445;
    *(uint8_t*)0x7fff001fedf9 = t446;
    *(uint64_t*)0x7fff001fedf8 = v3739;

    // 0x141eea34f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t447;
    *(uint8_t*)0x7fff001fedb6 = t448;
    *(uint8_t*)0x7fff001fedb5 = t449;
    *(uint8_t*)0x7fff001fedb4 = t450;
    *(uint8_t*)0x7fff001fedb3 = t451;
    *(uint8_t*)0x7fff001fedb2 = t452;
    *(uint8_t*)0x7fff001fedb1 = t453;
    *(uint64_t*)0x7fff001fedb0 = v3752;

    // 0x141eea358: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3765;

    // 0x141eea361: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t454;
    *(uint8_t*)0x7fff001fedf6 = t455;
    *(uint8_t*)0x7fff001fedf5 = t456;
    *(uint8_t*)0x7fff001fedf4 = t457;
    *(uint8_t*)0x7fff001fedf3 = t458;
    *(uint8_t*)0x7fff001fedf2 = t459;
    *(uint8_t*)0x7fff001fedf1 = t460;
    *(uint64_t*)0x7fff001fedf0 = v3778;

    // 0x141eea36d: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3791;

    // 0x141eea379: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3804;

    // 0x141eea388: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t461;
    *(uint8_t*)0x7fff001feda6 = t462;
    *(uint8_t*)0x7fff001feda5 = t463;
    *(uint8_t*)0x7fff001feda4 = t464;
    *(uint8_t*)0x7fff001feda3 = t465;
    *(uint8_t*)0x7fff001feda2 = t466;
    *(uint8_t*)0x7fff001feda1 = t467;
    *(uint64_t*)0x7fff001feda0 = v3817;

    // 0x141eea397: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t468;
    *(uint8_t*)0x7fff001fed1e = t469;
    *(uint8_t*)0x7fff001fed1d = t470;
    *(uint8_t*)0x7fff001fed1c = t471;
    *(uint8_t*)0x7fff001fed1b = t472;
    *(uint8_t*)0x7fff001fed1a = t473;
    *(uint8_t*)0x7fff001fed19 = t474;
    *(uint64_t*)0x7fff001fed18 = v3830;

    // 0x141eea3a6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t475;
    *(uint8_t*)0x7fff001fed96 = t476;
    *(uint8_t*)0x7fff001fed95 = t477;
    *(uint8_t*)0x7fff001fed94 = t478;
    *(uint8_t*)0x7fff001fed93 = t479;
    *(uint8_t*)0x7fff001fed92 = t480;
    *(uint8_t*)0x7fff001fed91 = t481;
    *(uint64_t*)0x7fff001fed90 = v3843;

    // 0x141eea3b5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t482;
    *(uint8_t*)0x7fff001fed46 = t483;
    *(uint8_t*)0x7fff001fed45 = t484;
    *(uint8_t*)0x7fff001fed44 = t485;
    *(uint8_t*)0x7fff001fed43 = t486;
    *(uint8_t*)0x7fff001fed42 = t487;
    *(uint8_t*)0x7fff001fed41 = t488;
    *(uint64_t*)0x7fff001fed40 = v3856;

    // 0x141eea3c4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t489;
    *(uint8_t*)0x7fff001fed06 = t490;
    *(uint8_t*)0x7fff001fed05 = t491;
    *(uint8_t*)0x7fff001fed04 = t492;
    *(uint8_t*)0x7fff001fed03 = t493;
    *(uint8_t*)0x7fff001fed02 = t494;
    *(uint8_t*)0x7fff001fed01 = t495;
    *(uint64_t*)0x7fff001fed00 = v3869;

    // 0x141eea3d3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t496;
    *(uint8_t*)0x7fff001fecfe = t497;
    *(uint8_t*)0x7fff001fecfd = t498;
    *(uint8_t*)0x7fff001fecfc = t499;
    *(uint8_t*)0x7fff001fecfb = t500;
    *(uint8_t*)0x7fff001fecfa = t501;
    *(uint8_t*)0x7fff001fecf9 = t502;
    *(uint64_t*)0x7fff001fecf8 = v3882;

    // 0x141eea3f3: mov qword ptr [rdx + r11], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3899;

    // 0x141eea41a: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141eea438: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eea441: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eea480: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eea48d: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eea49a: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eea4a7: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eea4bc: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4218;

    // 0x141eea4d5: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4235;

    // 0x141eea513: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xeb;
    *(uint8_t*)0x7fff001fed3e = 0x4b;
    *(uint8_t*)0x7fff001fed3d = 0x40;
    *(uint8_t*)0x7fff001fed3c = 0x64;
    *(uint8_t*)0x7fff001fed3b = 0x2f;
    *(uint8_t*)0x7fff001fed3a = 0x32;
    *(uint8_t*)0x7fff001fed39 = 0x5f;
    *(uint64_t*)0x7fff001fed38 = v4311;

    // 0x141eea54c: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4359;

    // 0x141eea574: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4414;

    // 0x141eea680: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4714;

    // 0x141eea68a: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x63;
    *(uint8_t*)0x7fff001fed2e = 0x5b;
    *(uint8_t*)0x7fff001fed2d = 0x90;
    *(uint8_t*)0x7fff001fed2c = 0x82;
    *(uint8_t*)0x7fff001fed2b = 0x42;
    *(uint8_t*)0x7fff001fed2a = 0xa6;
    *(uint8_t*)0x7fff001fed29 = 0x40;
    *(uint64_t*)0x7fff001fed28 = v4729;

    // 0x141eea6e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4b21525ba0855131;

    // 0x141eea6f0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4845;

    // 0x141eea7ed: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5141;

    // 0x141eea857: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4250;

    // 0x141eea866: cmp rcx, rdx
    *(bytes<0>*)<sym> = t503;

    // 0x141eea869: adc eax, edi
    *(bytes<0>*)<sym> = t504;

    // 0x141eea875: shr r12d, 0x1a
    *(bytes<0>*)<sym> = t505;

    // 0x141eea879: and r12d, 1
    *(bytes<0>*)<sym> = t506;

    // 0x141eea88b: xor edi, edx
    *(bytes<0>*)<sym> = t507;

    // 0x141eea989: movzx eax, dl
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x141eea98c: and eax, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x141eea992: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v5664;

    // 0x141eeaa8f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5955;

    // 0x141eeaa93: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5181;

    // 0x141eeaa9e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t518;
    *(uint8_t*)0x7fff001fed7e = t519;
    *(uint8_t*)0x7fff001fed7d = t520;
    *(uint8_t*)0x7fff001fed7c = t521;
    *(uint8_t*)0x7fff001fed7b = t522;
    *(uint8_t*)0x7fff001fed7a = t523;
    *(uint8_t*)0x7fff001fed79 = t524;
    *(uint64_t*)0x7fff001fed78 = v5945;

    // 0x141eeaaeb: and edx, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x141eeaaee: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v6080;

    // 0x141eeaafc: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t533;
    *(uint8_t*)0x7fff001fed5e = t534;
    *(uint8_t*)0x7fff001fed5d = t535;
    *(uint8_t*)0x7fff001fed5c = t536;
    *(uint8_t*)0x7fff001fed5b = t537;
    *(uint8_t*)0x7fff001fed5a = t538;
    *(uint8_t*)0x7fff001fed59 = t539;
    *(uint64_t*)0x7fff001fed58 = v6109;

    // 0x141eeab24: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t540;
    *(uint8_t*)0x7fff001fed76 = t541;
    *(uint8_t*)0x7fff001fed75 = t542;
    *(uint8_t*)0x7fff001fed74 = t543;
    *(uint8_t*)0x7fff001fed73 = t544;
    *(uint8_t*)0x7fff001fed72 = t545;
    *(uint8_t*)0x7fff001fed71 = t546;
    *(uint64_t*)0x7fff001fed70 = v6167;

    // 0x141eeaba4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6311;

    // 0x141eeabb9: cmp r12, rcx
    *(bytes<0>*)<sym> = t547;

    // 0x141eeabf9: cmp r14, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x141eeac00: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t549;
    *(uint8_t*)0x7fff001fee2e = t549;

    // 0x141eeac3d: cmp r14, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x141eeac44: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t551;
    *(uint8_t*)0x7fff001fee2f = t551;

    // 0x141eeac7c: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v6537;

    // 0x141eeace1: movzx eax, r11b
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x141eeacef: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6680;

    // 0x141eead1d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t554;
    *(uint8_t*)0x7fff001fee16 = t555;
    *(uint8_t*)0x7fff001fee15 = t556;
    *(uint8_t*)0x7fff001fee14 = t557;
    *(uint8_t*)0x7fff001fee13 = t558;
    *(uint8_t*)0x7fff001fee12 = t559;
    *(uint8_t*)0x7fff001fee11 = t560;
    *(uint64_t*)0x7fff001fee10 = v6744;

    // 0x141eead47: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6785;

    // 0x141eeadbd: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6923;

    // 0x141eeadd4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t561;
    *(uint8_t*)0x7fff001fedb6 = t562;
    *(uint8_t*)0x7fff001fedb5 = t563;
    *(uint8_t*)0x7fff001fedb4 = t564;
    *(uint8_t*)0x7fff001fedb3 = t565;
    *(uint8_t*)0x7fff001fedb2 = t566;
    *(uint8_t*)0x7fff001fedb1 = t567;
    *(uint64_t*)0x7fff001fedb0 = v7004;

    // 0x141eeadf1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v7035;

    // 0x141eeae1d: movzx r8d, r13b
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x141eeae33: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7120;

    // 0x141eeae3a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7139;

    // 0x141eeae48: or ecx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x141eeae4a: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t570;

    // 0x141eeae59: mov edi, eax
    *(bytes<0>*)<sym> = t570;

    // 0x141eeae5b: and edi, esi
    *(bytes<0>*)<sym> = t571;

    // 0x141eeae5d: and edx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x141eeae6c: mov r13d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x141eeae6f: and r13d, esi
    *(bytes<0>*)<sym> = t574;

    // 0x141eeae79: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t573;

    // 0x141eeae7d: or ecx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x141eeae81: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eeae88: cmp r8d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x141eeae98: sub r9d, edi
    *(bytes<0>*)<sym> = t576;

    // 0x141eeaeaa: and edx, eax
    *(bytes<0>*)<sym> = t577;

    // 0x141eeaeac: and r10d, eax
    *(bytes<0>*)<sym> = t578;

    // 0x141eeaeba: or r9d, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x141eeaebf: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eeaeca: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eeaedc: cmp r10d, edx
    *(bytes<0>*)<sym> = t580;

    // 0x141eeaee2: add ecx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x141eeaee4: neg ecx
    *(bytes<0>*)<sym> = t582;

    // 0x141eeaee8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t583;

    // 0x141eeaef1: and edx, edi
    *(bytes<0>*)<sym> = t584;

    // 0x141eeaef3: or edx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x141eeaef5: add edx, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x141eeaefb: add eax, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x141eeaf01: sub eax, edx
    *(bytes<0>*)<sym> = t587;

    // 0x141eeaf2b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t588;
    *(uint8_t*)0x7fff001feda6 = t589;
    *(uint8_t*)0x7fff001feda5 = t590;
    *(uint8_t*)0x7fff001feda4 = t591;
    *(uint8_t*)0x7fff001feda3 = t592;
    *(uint8_t*)0x7fff001feda2 = t593;
    *(uint8_t*)0x7fff001feda1 = t594;
    *(uint64_t*)0x7fff001feda0 = v7570;

    // 0x141eeaf3e: mov r11d, r13d
    *(bytes<0>*)<sym> = t595;

    // 0x141eeaf41: and r11d, eax
    *(bytes<0>*)<sym> = t596;

    // 0x141eeaf49: mov r8d, r13d
    *(bytes<0>*)<sym> = t595;

    // 0x141eeaf4c: and r8d, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x141eeaf4f: shl r8d, 9
    *(bytes<0>*)<sym> = t598;

    // 0x141eeaf53: mov edi, r13d
    *(bytes<0>*)<sym> = t595;

    // 0x141eeaf56: shl edi, 9
    *(bytes<0>*)<sym> = t599;

    // 0x141eeaf5e: and edi, esi
    *(bytes<0>*)<sym> = t600;

    // 0x141eeaf60: or edi, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x141eeaf6a: and eax, edx
    *(bytes<0>*)<sym> = t602;

    // 0x141eeaf6c: mov ebx, edx
    *(bytes<0>*)<sym> = t603;

    // 0x141eeaf6e: and ebx, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x141eeaf70: shl ebx, 9
    *(bytes<0>*)<sym> = t605;

    // 0x141eeaf73: shl edx, 9
    *(bytes<0>*)<sym> = t606;

    // 0x141eeaf76: and edx, esi
    *(bytes<0>*)<sym> = t607;

    // 0x141eeaf78: or edx, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x141eeaf7a: shr r11d, 0xd
    *(bytes<0>*)<sym> = t609;

    // 0x141eeaf7e: or r11d, edx
    *(bytes<0>*)<sym> = t610;

    // 0x141eeaf81: cmp edi, r8d
    *(bytes<0>*)<sym> = t611;

    // 0x141eeaf84: adc r11d, 0
    *(bytes<0>*)<sym> = t612;

    // 0x141eeaf8b: shl r11d, 0x16
    *(bytes<0>*)<sym> = t613;

    // 0x141eeaf8f: or r11d, edi
    *(bytes<0>*)<sym> = t614;

    // 0x141eeaf99: and ecx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x141eeaf9b: shl ecx, 9
    *(bytes<0>*)<sym> = t616;

    // 0x141eeaf9e: shr eax, 0xd
    *(bytes<0>*)<sym> = t617;

    // 0x141eeafa1: or eax, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x141eeafa3: shl edi, 9
    *(bytes<0>*)<sym> = t619;

    // 0x141eeafa6: and edi, esi
    *(bytes<0>*)<sym> = t620;

    // 0x141eeafa8: or edi, eax
    *(bytes<0>*)<sym> = t621;

    // 0x141eeafaa: and r8d, 0x3fffff
    *(bytes<0>*)<sym> = t622;

    // 0x141eeafb4: shr eax, 1
    *(bytes<0>*)<sym> = t623;

    // 0x141eeafb8: cmp ebx, edx
    *(bytes<0>*)<sym> = t624;

    // 0x141eeafbd: cmp r8d, edx
    *(bytes<0>*)<sym> = t625;

    // 0x141eeafc0: adc ecx, edi
    *(bytes<0>*)<sym> = t626;

    // 0x141eeafc4: shl ecx, 0x15
    *(bytes<0>*)<sym> = t627;

    // 0x141eeafc7: or ecx, eax
    *(bytes<0>*)<sym> = t628;

    // 0x141eeafd8: and edx, esi
    *(bytes<0>*)<sym> = t629;

    // 0x141eeaffc: and ebx, 0x3ffffc
    *(bytes<0>*)<sym> = t630;

    // 0x141eeb002: shr ebx, 2
    *(bytes<0>*)<sym> = t631;

    // 0x141eeb007: or esi, 0x3fffc
    *(bytes<0>*)<sym> = t632;

    // 0x141eeb09a: add r11d, eax
    *(bytes<0>*)<sym> = t633;

    // 0x141eeb09d: and r11d, eax
    *(bytes<0>*)<sym> = t634;

    // 0x141eeb0a8: and r8d, eax
    *(bytes<0>*)<sym> = t635;

    // 0x141eeb0ae: cmp edx, r11d
    *(bytes<0>*)<sym> = t636;

    // 0x141eeb0b5: add ecx, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x141eeb0b8: dec ecx
    *(bytes<0>*)<sym> = t638;

    // 0x141eeb0ba: and ecx, eax
    *(bytes<0>*)<sym> = t639;

    // 0x141eeb0be: or edx, 1
    *(bytes<0>*)<sym> = t640;

    // 0x141eeb0c1: cmp r8d, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x141eeb0cf: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = t642;
    *(uint8_t*)0x7fff001fee46 = t643;
    *(uint8_t*)0x7fff001fee45 = t644;
    *(uint8_t*)0x7fff001fee44 = t645;
    *(uint8_t*)0x7fff001fee43 = t646;
    *(uint8_t*)0x7fff001fee42 = t647;
    *(uint8_t*)0x7fff001fee41 = t648;
    *(uint64_t*)0x7fff001fee40 = v8251;

    // 0x141eeb0d2: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t649;
    *(uint8_t*)0x7fff001fee4e = t650;
    *(uint8_t*)0x7fff001fee4d = t651;
    *(uint8_t*)0x7fff001fee4c = t652;
    *(uint8_t*)0x7fff001fee4b = t653;
    *(uint8_t*)0x7fff001fee4a = t654;
    *(uint8_t*)0x7fff001fee49 = t655;
    *(uint64_t*)0x7fff001fee48 = v6934;

    // 0x141eeb0da: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t656;
    *(uint8_t*)0x7fff001fee76 = t657;
    *(uint8_t*)0x7fff001fee75 = t658;
    *(uint8_t*)0x7fff001fee74 = t659;
    *(uint8_t*)0x7fff001fee73 = t660;
    *(uint8_t*)0x7fff001fee72 = t661;
    *(uint8_t*)0x7fff001fee71 = t662;
    *(uint64_t*)0x7fff001fee70 = v8275;

    // 0x141eeb0e2: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8288;

    // 0x141eeb0ea: mov qword ptr [rcx + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8301;

    // 0x141eeb0f5: mov qword ptr [rcx + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8314;

    // 0x141eeb103: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t663;
    *(uint8_t*)0x7fff001fef2e = t664;
    *(uint8_t*)0x7fff001fef2d = t665;
    *(uint8_t*)0x7fff001fef2c = t666;
    *(uint8_t*)0x7fff001fef2b = t667;
    *(uint8_t*)0x7fff001fef2a = t668;
    *(uint8_t*)0x7fff001fef29 = t669;
    *(uint64_t*)0x7fff001fef28 = v8327;

    // 0x141eeb10a: mov qword ptr [rcx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t670;
    *(uint8_t*)0x7fff001fef36 = t671;
    *(uint8_t*)0x7fff001fef35 = t672;
    *(uint8_t*)0x7fff001fef34 = t673;
    *(uint8_t*)0x7fff001fef33 = t674;
    *(uint8_t*)0x7fff001fef32 = t675;
    *(uint8_t*)0x7fff001fef31 = t676;
    *(uint64_t*)0x7fff001fef30 = v8130;

    // 0x141eeb111: mov qword ptr [rcx + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t677;
    *(uint8_t*)0x7fff001fef3e = t678;
    *(uint8_t*)0x7fff001fef3d = t679;
    *(uint8_t*)0x7fff001fef3c = t680;
    *(uint8_t*)0x7fff001fef3b = t681;
    *(uint8_t*)0x7fff001fef3a = t682;
    *(uint8_t*)0x7fff001fef39 = t683;
    *(uint64_t*)0x7fff001fef38 = v8150;

    // 0x141eeb121: movzx ecx, r9b
    *(bytes<0>*)<sym> = t684;
    *(bytes<0>*)<sym> = t685;

    // 0x141eeb125: add edx, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x141eeb127: add ebx, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x141eeb129: sub ebx, edx
    *(bytes<0>*)<sym> = t688;

    // 0x141eeb12b: inc ebx
    *(bytes<0>*)<sym> = t689;

    // 0x141eeb138: and r13d, 1
    *(bytes<0>*)<sym> = t690;

    // 0x141eeb15a: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t691;
    *(uint8_t*)0x7fff001fef66 = t692;
    *(uint8_t*)0x7fff001fef65 = t693;
    *(uint8_t*)0x7fff001fef64 = t694;
    *(uint8_t*)0x7fff001fef63 = t695;
    *(uint8_t*)0x7fff001fef62 = t696;
    *(uint8_t*)0x7fff001fef61 = t697;
    *(uint64_t*)0x7fff001fef60 = v8483;

    // 0x141eeb18f: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t698;
    *(uint8_t*)0x7fff001fef9e = t699;
    *(uint8_t*)0x7fff001fef9d = t700;
    *(uint8_t*)0x7fff001fef9c = t701;
    *(uint8_t*)0x7fff001fef9b = t702;
    *(uint8_t*)0x7fff001fef9a = t703;
    *(uint8_t*)0x7fff001fef99 = t704;
    *(uint64_t*)0x7fff001fef98 = v8535;

    // 0x141eeb1af: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v8570;

    // 0x141eeb24b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t712;
    *(uint8_t*)0x7fff001fefde = t713;
    *(uint8_t*)0x7fff001fefdd = t714;
    *(uint8_t*)0x7fff001fefdc = t715;
    *(uint8_t*)0x7fff001fefdb = t716;
    *(uint8_t*)0x7fff001fefda = t717;
    *(uint8_t*)0x7fff001fefd9 = t718;
    *(uint64_t*)0x7fff001fefd8 = v8727;

    // 0x141eeb274: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t719;
    *(uint8_t*)0x7fff001fefe6 = t720;
    *(uint8_t*)0x7fff001fefe5 = t721;
    *(uint8_t*)0x7fff001fefe4 = t722;
    *(uint8_t*)0x7fff001fefe3 = t723;
    *(uint8_t*)0x7fff001fefe2 = t724;
    *(uint8_t*)0x7fff001fefe1 = t725;
    *(uint64_t*)0x7fff001fefe0 = v8770;

    // 0x1404936fb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x140493700;

    // 0x140493708: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x14049370c;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t726;
    *(uint8_t*)0xeb4b40642f325fd7 = t726;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t727;
    *(uint8_t*)0xeb4b40642f325fd7 = t727;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t728;
    *(uint8_t*)0xeb4b40642f325fd7 = t728;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t729;
    *(uint8_t*)0xeb4b40642f325fd7 = t729;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t730;
    *(uint8_t*)0xeb4b40642f325fd7 = t730;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t731;
    *(uint8_t*)0xeb4b40642f325fd7 = t731;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t732;
    *(uint8_t*)0xeb4b40642f325fd7 = t732;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t733;
    *(uint8_t*)0xeb4b40642f325fd7 = t733;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t734;
    *(uint8_t*)0xeb4b40642f325fd7 = t734;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t735;
    *(uint8_t*)0xeb4b40642f325fd7 = t735;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t736;
    *(uint8_t*)0xeb4b40642f325fd7 = t736;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t737;
    *(uint8_t*)0xeb4b40642f325fd7 = t737;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t738;
    *(uint8_t*)0xeb4b40642f325fd7 = t738;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t739;
    *(uint8_t*)0xeb4b40642f325fd7 = t739;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t740;
    *(uint8_t*)0xeb4b40642f325fd7 = t740;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t741;
    *(uint8_t*)0xeb4b40642f325fd7 = t741;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t742;
    *(uint8_t*)0xeb4b40642f325fd7 = t742;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t743;
    *(uint8_t*)0xeb4b40642f325fd7 = t743;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t744;
    *(uint8_t*)0xeb4b40642f325fd7 = t744;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t745;
    *(uint8_t*)0xeb4b40642f325fd7 = t745;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t746;
    *(uint8_t*)0xeb4b40642f325fd7 = t746;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t747;
    *(uint8_t*)0xeb4b40642f325fd7 = t747;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t748;
    *(uint8_t*)0xeb4b40642f325fd7 = t748;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t749;
    *(uint8_t*)0xeb4b40642f325fd7 = t749;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t750;
    *(uint8_t*)0xeb4b40642f325fd7 = t750;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t751;
    *(uint8_t*)0xeb4b40642f325fd7 = t751;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t752;
    *(uint8_t*)0xeb4b40642f325fd7 = t752;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t753;
    *(uint8_t*)0xeb4b40642f325fd7 = t753;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t754;
    *(uint8_t*)0xeb4b40642f325fd7 = t754;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t755;
    *(uint8_t*)0xeb4b40642f325fd7 = t755;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t756;
    *(uint8_t*)0xeb4b40642f325fd7 = t756;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t757;
    *(uint8_t*)0xeb4b40642f325fd7 = t757;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t758;
    *(uint8_t*)0xeb4b40642f325fd7 = t758;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t759;
    *(uint8_t*)0xeb4b40642f325fd7 = t759;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t760;
    *(uint8_t*)0xeb4b40642f325fd7 = t760;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t761;
    *(uint8_t*)0xeb4b40642f325fd7 = t761;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t762;
    *(uint8_t*)0xeb4b40642f325fd7 = t762;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t763;
    *(uint8_t*)0xeb4b40642f325fd7 = t763;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t764;
    *(uint8_t*)0xeb4b40642f325fd7 = t764;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t765;
    *(uint8_t*)0xeb4b40642f325fd7 = t765;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t766;
    *(uint8_t*)0xeb4b40642f325fd7 = t766;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t767;
    *(uint8_t*)0xeb4b40642f325fd7 = t767;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t768;
    *(uint8_t*)0xeb4b40642f325fd7 = t768;
```
