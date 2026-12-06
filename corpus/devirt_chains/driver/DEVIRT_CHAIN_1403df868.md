# Devirtualized pseudocode — chain driver_1403df868

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403df868` |
| seed | `0x26a1f7a9d3f2cdc0` |
| insns_emulated | `3917` |
| expected_insns | `1332` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1df3ced7ad02b3bb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1223 |
| raw mem_writes | 6443 |
| stmts after lifting | 2704 |
| constant-only writes before fold | 1320 |
| constant-only writes after fold  | 1320 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 746 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.82 |

## Final register state (meta.final_regs)

```
   rax = 0x1df3ced7ad02a005
   rcx = 0x140247a79
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1df3ced7ad02b3bd
```

## CSE common sub-expressions

```
    t1 = (v4703 ^ v4701)
    t2 = (v4705 * v4701)
    t3 = (v4716 >> 0x3c)
    t4 = (v4725 >> 0x20)
    t5 = (v4727 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
    t6 = (v4743 ^ v4741)
    t7 = (v4745 * v4741)
    t8 = (v4756 >> 0x3c)
    t9 = (v4765 >> 0x20)
   t10 = (v4767 >> (zext<64>(extract<7:0>(v4758)) & 0x3f))
   t11 = (v4734 ^ v4712)
   t12 = (v4781 * v4701)
   t13 = (v4774 ^ v4752)
   t14 = (v4792 * v4741)
   t15 = (v4799 ^ v4788)
   t16 = (v4810 + v4803)
   t17 = (v4822 ^ v4820)
   t18 = (v4824 * v4820)
   t19 = (v4835 >> 0x3c)
   t20 = (v4844 >> 0x20)
   t21 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t22 = (v4853 ^ v4831)
   t23 = (v4860 * v4820)
   t24 = (v4867 ^ v4788)
   t25 = (v4878 ^ v4871)
   t26 = (v4889 ^ v4887)
   t27 = (v4902 * v4887)
   t28 = (v4913 >> 0x3c)
   t29 = (v4922 >> 0x20)
   t30 = (v4924 >> (zext<64>(extract<7:0>(v4915)) & 0x3f))
   t31 = (v4931 ^ v4909)
   t32 = (v4938 * v4887)
   t33 = (v4945 ^ v4788)
   t34 = (v4956 ^ v4949)
   t35 = (v4958 | v4880)
   t36 = concat(0x0, ((v5006 == 1) ? 0x1 : 0x0))
   t37 = (v4699 ^ v5010)
   t38 = (v5012 * v5010)
   t39 = (v5023 >> 0x3c)
   t40 = (v5032 >> 0x20)
   t41 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t42 = (v5041 ^ v5019)
   t43 = (v5143 * v5010)
   t44 = (v5150 ^ v4788)
   t45 = concat(0x0, ((v5176 == 1) ? 0x1 : 0x0))
   t46 = (v5184 ^ v5182)
   t47 = (v5186 * v5182)
   t48 = (v5197 >> 0x3c)
   t49 = (v5206 >> 0x20)
   t50 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
   t51 = zext<?>(v5222)
   t52 = (v5215 ^ v5193)
   t53 = (v5243 * v5182)
   t54 = (v5256 ^ v5254)
   t55 = (v5258 * v5254)
   t56 = (v5269 >> 0x3c)
   t57 = (v5278 >> 0x20)
   t58 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t59 = (v5287 ^ v5265)
   t60 = (v5294 * v5254)
   t61 = (v5250 ^ v5301)
   t62 = (v5312 ^ v5305)
   t63 = (v5323 ^ v5321)
   t64 = (v5325 * v5321)
   t65 = (v5336 >> 0x3c)
   t66 = (v5345 >> 0x20)
   t67 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t68 = (v5354 ^ v5332)
   t69 = (v5361 * v5321)
   t70 = (v5368 ^ v5301)
   t71 = (v5381 ^ v5379)
   t72 = (v5383 * v5379)
   t73 = (v5394 >> 0x3c)
   t74 = (v5403 >> 0x20)
   t75 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t76 = (v5419 ^ v5372)
   t77 = (v5421 | v5314)
   t78 = (v5412 ^ v5390)
   t79 = (v5435 * v5379)
   t80 = (v5442 ^ v5301)
   t81 = (v5453 ^ v5446)
   t82 = (v4812 * v5230)
   t83 = (v5501 - v5462)
   t84 = (v5455 | v5428)
   t85 = concat(0x0, ((v5520 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5530)
   t87 = (v5553 ^ v5551)
   t88 = (v5555 * v5551)
   t89 = (v5566 >> 0x3c)
   t90 = (v5575 >> 0x20)
   t91 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t92 = (v5584 ^ v5562)
   t93 = (v5591 * v5551)
   t94 = (v5598 ^ v5301)
   t95 = (v5511 + v5462)
   t96 = (v5628 - v5620)
   t97 = (v5638 + v5630)
   t98 = (v5640 * v5538)
   t99 = (v5690 + v5620)
  t100 = (v5860 - v5694)
  t101 = (v6069 - v5694)
  t102 = (v6076 - v5883)
  t103 = (v6092 + v6084)
  t104 = (v6104 ^ v6102)
  t105 = (v6106 * v6102)
  t106 = (v6117 >> 0x3c)
  t107 = (v6126 >> 0x20)
  t108 = (v6128 >> (zext<64>(extract<7:0>(v6119)) & 0x3f))
  t109 = (v6135 ^ v6113)
  t110 = (v6151 ^ v6149)
  t111 = (v6153 * v6149)
  t112 = (v6164 >> 0x3c)
  t113 = (v6173 >> 0x20)
  t114 = (v6175 >> (zext<64>(extract<7:0>(v6166)) & 0x3f))
  t115 = (v6142 * v6102)
  t116 = (v6182 ^ v6160)
  t117 = (v6193 * v6149)
  t118 = (v6200 ^ v6189)
  t119 = (v6213 ^ v6211)
  t120 = (v6215 * v6211)
  t121 = (v6226 >> 0x3c)
  t122 = (v6235 >> 0x20)
  t123 = (v6237 >> (zext<64>(extract<7:0>(v6228)) & 0x3f))
  t124 = (v6251 ^ v6204)
  t125 = (v6244 ^ v6222)
  t126 = (v6260 * v6211)
  t127 = (v6267 ^ v6189)
  t128 = (v6278 ^ v6271)
  t129 = (v6280 | v6253)
  t130 = (v6296 ^ v6294)
  t131 = (v6298 * v6294)
  t132 = (v6309 >> 0x3c)
  t133 = (v6318 >> 0x20)
  t134 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
  t135 = (v6327 ^ v6305)
  t136 = (v6334 * v6294)
  t137 = (v6341 ^ v6189)
  t138 = (v6352 ^ v6345)
  t139 = (v6376 + v5694)
  t140 = (v6386 - v6378)
  t141 = (v6354 | v6287)
  t142 = concat(0x0, ((v6425 == 1) ? 0x1 : 0x0))
  t143 = (v5087 ^ v6429)
  t144 = (v6431 * v6429)
  t145 = (v6442 >> 0x3c)
  t146 = (v6451 >> 0x20)
  t147 = (v6453 >> (zext<64>(extract<7:0>(v6444)) & 0x3f))
  t148 = (v6460 ^ v6438)
  t149 = (v6474 * v6429)
  t150 = (v6481 ^ v6189)
  t151 = (v6485 - v5694)
  t152 = (v6492 - v5883)
  t153 = (v6524 + v6516)
  t154 = (v6378 + v5048)
  t155 = (v6550 + v6542)
  t156 = (v6615 - v6613)
  t157 = (v6625 | v5223)
  t158 = (v6627 | v5531)
  t159 = (v6617 * v6634)
  t160 = (v6652 + v6613)
  t161 = (v6675 - v6656)
  t162 = (v6605 + v6677)
  t163 = zext<?>(v6737)
  t164 = zext<?>(v6740)
  t165 = zext<?>(v6748)
  t166 = zext<?>(v6759)
  t167 = zext<?>(v6764)
  t168 = zext<?>(v6772)
  t169 = zext<?>(v6781)
  t170 = zext<?>(v6784)
  t171 = zext<?>(v6793)
  t172 = (v6801 >> 0x19)
  t173 = (v6810 >> 0x18)
  t174 = zext<?>(v6819)
  t175 = concat(0x0, ((v6836 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v6853) & ~(v6857)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6861)
  t178 = zext<?>(v6872)
  t179 = zext<?>(v6877)
  t180 = zext<?>(v6885)
  t181 = zext<?>(v6894)
  t182 = zext<?>(v6905)
  t183 = (v6895 << 0x19)
  t184 = (v6913 | v6794)
  t185 = (v6927 >> 0x32)
  t186 = (v6936 >> 0x31)
  t187 = zext<?>(v6945)
  t188 = concat(0x0, ((v6962 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, ((v6982 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v6986)
  t191 = zext<?>(v6994)
  t192 = zext<?>(v7002)
  t193 = zext<?>(v7011)
  t194 = concat(0x0, ((v7032 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7036)
  t196 = concat(0x0, (((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7061)
  t198 = zext<?>(v7069)
  t199 = zext<?>(v7077)
  t200 = zext<?>(v7086)
  t201 = (v7095 & v6920)
  t202 = zext<?>(v7104)
  t203 = (v7105 << 0x32)
  t204 = (v7097 | v7113)
  t205 = (v7127 - v7129)
  t206 = (v7131 - v6713)
  t207 = (v6713 + v7129)
  t208 = zext<?>(v7182)
  t209 = zext<?>(v7185)
  t210 = (v7193 >> 0x17)
  t211 = zext<?>(v7204)
  t212 = zext<?>(v7207)
  t213 = zext<?>(v7215)
  t214 = zext<?>(v7220)
  t215 = concat(0x0, ((v7241 == 0) ? 0x1 : 0x0))
  t216 = concat(0x0, (((~(v7254) & ~(v7258)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v7262)
  t218 = zext<?>(v7271)
  t219 = zext<?>(v7276)
  t220 = zext<?>(v7285)
  t221 = (v7294 << 0x17)
  t222 = zext<?>(v7303)
  t223 = zext<?>(v7306)
  t224 = (v7307 | v7296)
  t225 = zext<?>(v7323)
  t226 = zext<?>(v7333)
  t227 = concat(0x0, ((v7363 == 1) ? 0x1 : 0x0))
  t228 = concat(0x0, ((v7376 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7382)
  t230 = zext<?>(v7390)
  t231 = concat(0x0, (((~(v7409) & ~(v7413)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7417)
  t233 = zext<?>(v7426)
  t234 = concat(0x0, ((v7447 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7451)
  t236 = zext<?>(v7459)
  t237 = zext<?>(v7469)
  t238 = (v7470 << 0x2e)
  t239 = (v7314 & v7496)
  t240 = (v7498 | v7489)
  t241 = (v7512 * v7505)
  t242 = (v7518 * v7505)
  t243 = concat(extract<63:8>(v7398), 0x7e)
  t244 = zext<?>(v7526)
  t245 = concat(extract<63:8>(v7527), 0x7e)
  t246 = concat(extract<63:8>(v7460), ((v5520 == 0) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v7460), (((v5520 == 0) ? 0x1 : 0x0) & 0x7e))
  t248 = (v7554 + v7520)
  t249 = zext<?>(v7565)
  t250 = (v7566 | v7568)
  t251 = (v7570 * v7556)
  t252 = (v7520 + v7120)
  t253 = (v7514 + v7577)
  t254 = (v7581 - v7577)
  t255 = (v7632 * v6634)
  t256 = (v7630 + v7640)
  t257 = (v7671 - v7640)
  t258 = (v7655 - v7640)
  t259 = (v7663 + v7689)
  t260 = (v7681 - v7689)
  t261 = (v7709 + v7701)
  t262 = (v7742 * v7744)
  t263 = (v7784 - v7775)
  t264 = (v7794 + v7786)
  t265 = concat(extract<63:8>(v7120), 0x0)
  t266 = (v7892 * v7894)
  t267 = (v7923 - v7925)
  t268 = -(v7925)
  t269 = (v7925 + v7935)
  t270 = (v7941 - v7935)
  t271 = zext<?>(v8058)
  t272 = zext<?>(v8061)
  t273 = zext<?>(v8071)
  t274 = zext<?>(v8074)
  t275 = zext<?>(v8082)
  t276 = zext<?>(v8085)
  t277 = zext<?>(v8093)
  t278 = zext<?>(v8098)
  t279 = zext<?>(v8106)
  t280 = zext<?>(v8119)
  t281 = zext<?>(v8129)
  t282 = zext<?>(v8137)
  t283 = zext<?>(v8145)
  t284 = zext<?>(v8155)
  t285 = zext<?>(v8165)
  t286 = zext<?>(v8175)
  t287 = zext<?>(v8183)
  t288 = zext<?>(v8193)
  t289 = zext<?>(v8201)
  t290 = zext<?>(v8209)
  t291 = zext<?>(v8212)
  t292 = zext<?>(v8220)
  t293 = zext<?>(v8230)
  t294 = zext<?>(v8238)
  t295 = zext<?>(v8246)
  t296 = zext<?>(v8256)
  t297 = zext<?>(v8264)
  t298 = zext<?>(v8275)
  t299 = zext<?>(v8298)
  t300 = zext<?>(v8309)
  t301 = zext<?>(v8326)
  t302 = zext<?>(v8334)
  t303 = zext<?>(v8342)
  t304 = zext<?>(v8350)
  t305 = zext<?>(v8358)
  t306 = zext<?>(v8366)
  t307 = zext<?>(v8382)
  t308 = zext<?>(v8391)
  t309 = zext<?>(v8406)
  t310 = zext<?>(v8414)
  t311 = zext<?>(v8424)
  t312 = zext<?>(v8436)
  t313 = zext<?>(v8447)
  t314 = zext<?>(v8601)
  t315 = concat(0x0, ((v8676 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v8695)
  t317 = concat(0x0, (((~(v8712) & ~(v8716)) == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v8731)
  t319 = zext<?>(v8743)
  t320 = concat(0x0, (((~(v8760) & ~(v8764)) == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v8776)
  t322 = zext<?>(v8787)
  t323 = concat(0x0, (((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v8822)
  t325 = zext<?>(v8833)
  t326 = zext<?>(v8843)
  t327 = zext<?>(v8846)
  t328 = zext<?>(v8854)
  t329 = zext<?>(v8857)
  t330 = zext<?>(v8865)
  t331 = zext<?>(v8873)
  t332 = zext<?>(v8876)
  t333 = zext<?>(v8884)
  t334 = zext<?>(v8893)
  t335 = zext<?>(v8902)
  t336 = zext<?>(v8910)
  t337 = zext<?>(v8920)
  t338 = zext<?>(v8928)
  t339 = zext<?>(v8936)
  t340 = zext<?>(v8945)
  t341 = zext<?>(v8956)
  t342 = zext<?>(v8964)
  t343 = zext<?>(v8972)
  t344 = zext<?>(v8983)
  t345 = zext<?>(v8994)
  t346 = zext<?>(v8997)
  t347 = (v8998 << 0x17)
  t348 = (v8672 | v9008)
  t349 = zext<?>(v9033)
  t350 = zext<?>(v9043)
  t351 = zext<?>(v9051)
  t352 = zext<?>(v9059)
  t353 = zext<?>(v9062)
  t354 = zext<?>(v9070)
  t355 = zext<?>(v9286)
  t356 = concat(0x0, ((v9307 == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v9311)
  t358 = zext<?>(v9319)
  t359 = zext<?>(v9330)
  t360 = concat(0x0, (((~(v9347) & ~(v9351)) == 1) ? 0x1 : 0x0))
  t361 = zext<?>(v9372)
  t362 = concat(0x0, ((v9389 == 1) ? 0x1 : 0x0))
  t363 = concat(0x0, ((v9410 == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v9520)
  t365 = zext<?>(v9528)
  t366 = zext<?>(v9576)
  t367 = zext<?>(v9585)
  t368 = zext<?>(v9588)
  t369 = (v9599 & v9597)
  t370 = (v9589 << 0x2e)
  t371 = (v9601 | v9608)
  t372 = (v9635 - v9633)
  t373 = (v9645 + v9637)
  t374 = (v9647 * v9675)
  t375 = (v9667 + v9677)
  t376 = (v9700 * v9702)
  t377 = (v9708 + v9704)
  t378 = (v9704 - v9718)
  t379 = (v9730 + v9722)
  t380 = (v9732 * v9675)
  t381 = (v9722 - v9740)
  t382 = (v9752 + v9744)
  t383 = (v9744 - v9762)
  t384 = (v9774 + v9766)
  t385 = (v9796 + v9788)
  t386 = (v9702 * v9810)
  t387 = (v9816 + v9810)
  t388 = (v9812 + v9633)
  t389 = (v9836 + v9718)
  t390 = (v9844 + v9740)
  t391 = (v9852 + v9762)
  t392 = (v9892 + v9884)
  t393 = (v9894 + v9414)
  t394 = extract<63:56>(v2048)
  t395 = extract<55:48>(v2048)
  t396 = extract<47:40>(v2048)
  t397 = extract<39:32>(v2048)
  t398 = extract<31:24>(v2048)
  t399 = extract<23:16>(v2048)
  t400 = extract<15:8>(v2048)
  t401 = extract<63:56>(v2050)
  t402 = extract<55:48>(v2050)
  t403 = extract<47:40>(v2050)
  t404 = extract<39:32>(v2050)
  t405 = extract<31:24>(v2050)
  t406 = extract<23:16>(v2050)
  t407 = extract<15:8>(v2050)
  t408 = extract<63:56>(v2054)
  t409 = extract<55:48>(v2054)
  t410 = extract<47:40>(v2054)
  t411 = extract<39:32>(v2054)
  t412 = extract<31:24>(v2054)
  t413 = extract<23:16>(v2054)
  t414 = extract<15:8>(v2054)
  t415 = extract<63:56>(v2058)
  t416 = extract<55:48>(v2058)
  t417 = extract<47:40>(v2058)
  t418 = extract<39:32>(v2058)
  t419 = extract<31:24>(v2058)
  t420 = extract<23:16>(v2058)
  t421 = extract<15:8>(v2058)
  t422 = extract<63:56>(v2056)
  t423 = extract<55:48>(v2056)
  t424 = extract<47:40>(v2056)
  t425 = extract<39:32>(v2056)
  t426 = extract<31:24>(v2056)
  t427 = extract<23:16>(v2056)
  t428 = extract<15:8>(v2056)
  t429 = extract<63:56>(v2051)
  t430 = extract<55:48>(v2051)
  t431 = extract<47:40>(v2051)
  t432 = extract<39:32>(v2051)
  t433 = extract<31:24>(v2051)
  t434 = extract<23:16>(v2051)
  t435 = extract<15:8>(v2051)
  t436 = extract<63:56>(v2053)
  t437 = extract<55:48>(v2053)
  t438 = extract<47:40>(v2053)
  t439 = extract<39:32>(v2053)
  t440 = extract<31:24>(v2053)
  t441 = extract<23:16>(v2053)
  t442 = extract<15:8>(v2053)
  t443 = extract<63:56>(v2055)
  t444 = extract<55:48>(v2055)
  t445 = extract<47:40>(v2055)
  t446 = extract<39:32>(v2055)
  t447 = extract<31:24>(v2055)
  t448 = extract<23:16>(v2055)
  t449 = extract<15:8>(v2055)
  t450 = extract<63:56>(v2057)
  t451 = extract<55:48>(v2057)
  t452 = extract<47:40>(v2057)
  t453 = extract<39:32>(v2057)
  t454 = extract<31:24>(v2057)
  t455 = extract<23:16>(v2057)
  t456 = extract<15:8>(v2057)
  t457 = extract<63:56>(v2403)
  t458 = extract<55:48>(v2403)
  t459 = extract<47:40>(v2403)
  t460 = extract<39:32>(v2403)
  t461 = extract<31:24>(v2403)
  t462 = extract<23:16>(v2403)
  t463 = extract<15:8>(v2403)
  t464 = extract<63:56>(v2059)
  t465 = extract<55:48>(v2059)
  t466 = extract<47:40>(v2059)
  t467 = extract<39:32>(v2059)
  t468 = extract<31:24>(v2059)
  t469 = extract<23:16>(v2059)
  t470 = extract<15:8>(v2059)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v4699)
  t479 = extract<55:48>(v4699)
  t480 = extract<47:40>(v4699)
  t481 = extract<39:32>(v4699)
  t482 = extract<31:24>(v4699)
  t483 = extract<23:16>(v4699)
  t484 = extract<15:8>(v4699)
  t485 = extract<63:56>(v5061)
  t486 = extract<55:48>(v5061)
  t487 = extract<47:40>(v5061)
  t488 = extract<39:32>(v5061)
  t489 = extract<31:24>(v5061)
  t490 = extract<23:16>(v5061)
  t491 = extract<15:8>(v5061)
  t492 = extract<63:56>(v5074)
  t493 = extract<55:48>(v5074)
  t494 = extract<47:40>(v5074)
  t495 = extract<39:32>(v5074)
  t496 = extract<31:24>(v5074)
  t497 = extract<23:16>(v5074)
  t498 = extract<15:8>(v5074)
  t499 = extract<63:56>(v5089)
  t500 = extract<55:48>(v5089)
  t501 = extract<47:40>(v5089)
  t502 = extract<39:32>(v5089)
  t503 = extract<31:24>(v5089)
  t504 = extract<23:16>(v5089)
  t505 = extract<15:8>(v5089)
  t506 = extract<63:56>(v5102)
  t507 = extract<55:48>(v5102)
  t508 = extract<47:40>(v5102)
  t509 = extract<39:32>(v5102)
  t510 = extract<31:24>(v5102)
  t511 = extract<23:16>(v5102)
  t512 = extract<15:8>(v5102)
  t513 = extract<63:56>(v5115)
  t514 = extract<55:48>(v5115)
  t515 = extract<47:40>(v5115)
  t516 = extract<39:32>(v5115)
  t517 = extract<31:24>(v5115)
  t518 = extract<23:16>(v5115)
  t519 = extract<15:8>(v5115)
  t520 = (v5154 - v5161)
  t521 = (extract<31:0>(v5180) & extract<31:0>(v5008))
  t522 = extract<63:56>(v5223)
  t523 = extract<55:48>(v5223)
  t524 = extract<47:40>(v5223)
  t525 = extract<39:32>(v5223)
  t526 = extract<31:24>(v5222)
  t527 = extract<23:16>(v5222)
  t528 = extract<15:8>(v5222)
  t529 = (extract<31:0>(v5524) & 0x1)
  t530 = extract<63:56>(v5531)
  t531 = extract<55:48>(v5531)
  t532 = extract<47:40>(v5531)
  t533 = extract<39:32>(v5531)
  t534 = extract<31:24>(v5530)
  t535 = extract<23:16>(v5530)
  t536 = extract<15:8>(v5530)
  t537 = extract<63:56>(v5602)
  t538 = extract<55:48>(v5602)
  t539 = extract<47:40>(v5602)
  t540 = extract<39:32>(v5602)
  t541 = extract<31:24>(v5602)
  t542 = extract<23:16>(v5602)
  t543 = extract<15:8>(v5602)
  t544 = extract<63:56>(v6575)
  t545 = extract<55:48>(v6575)
  t546 = extract<47:40>(v6575)
  t547 = extract<39:32>(v6575)
  t548 = extract<31:24>(v6575)
  t549 = extract<23:16>(v6575)
  t550 = extract<15:8>(v6575)
  t551 = extract<63:56>(v6634)
  t552 = extract<55:48>(v6634)
  t553 = extract<47:40>(v6634)
  t554 = extract<39:32>(v6634)
  t555 = extract<31:24>(v6634)
  t556 = extract<23:16>(v6634)
  t557 = extract<15:8>(v6634)
  t558 = extract<63:56>(v6656)
  t559 = extract<55:48>(v6656)
  t560 = extract<47:40>(v6656)
  t561 = extract<39:32>(v6656)
  t562 = extract<31:24>(v6656)
  t563 = extract<23:16>(v6656)
  t564 = extract<15:8>(v6656)
  t565 = extract<31:0>(v6735)
  t566 = (v6737 & 0x862442)
  t567 = (v6740 + v6740)
  t568 = extract<31:0>((v6735 + v6757))
  t569 = (v6759 & 0x1ffffff)
  t570 = -(v6748)
  t571 = extract<31:0>((v6735 + v6773))
  t572 = (v6781 + 0x1862442)
  t573 = (v6784 & 0x1ffffff)
  t574 = (extract<31:0>(v6812) & 0x19252d7)
  t575 = (v6764 - 0x1862442)
  t576 = (v6793 - v6764)
  t577 = (extract<31:0>(v6803) + extract<31:0>(v6842))
  t578 = extract<31:0>((v6862 + v6870))
  t579 = (v6872 & 0x1ffffff)
  t580 = (v6872 - v6819)
  t581 = (v6885 - extract<31:0>(v6859))
  t582 = (v6894 & 0x1ffffff)
  t583 = (extract<31:0>(v6938) & 0x24d4)
  t584 = (v6877 - 0xc9296b)
  t585 = (v6861 & 0x1ffffff)
  t586 = (extract<31:0>(v6984) & extract<31:0>(v6842))
  t587 = (v6986 | extract<31:0>(v6968))
  t588 = (v6819 + extract<31:0>(v6859))
  t589 = -(v7002)
  t590 = (v7011 & 0x1ffffff)
  t591 = (extract<31:0>(v7034) & extract<31:0>(v6859))
  t592 = (v6905 - v6877)
  t593 = (extract<31:0>(v7059) | v7036)
  t594 = (v7061 | v6945)
  t595 = (v6994 + extract<31:0>(v6929))
  t596 = (v7077 - v7069)
  t597 = (v7086 + 0x326a)
  t598 = extract<63:56>(v7161)
  t599 = extract<55:48>(v7161)
  t600 = extract<47:40>(v7161)
  t601 = extract<39:32>(v7161)
  t602 = extract<31:24>(v7161)
  t603 = extract<23:16>(v7161)
  t604 = extract<15:8>(v7161)
  t605 = (v7182 & 0x7fffff)
  t606 = extract<31:0>(v7195)
  t607 = (v7204 | 0x1fff)
  t608 = extract<31:0>((0xffffffffffffffff + v6735))
  t609 = (v7215 & 0x7fffff)
  t610 = (v7220 - 0x7fffff)
  t611 = (v7185 - v7220)
  t612 = (extract<31:0>(v7195) + extract<31:0>(v7243))
  t613 = extract<31:0>((v7263 + v7202))
  t614 = (v7271 - v7207)
  t615 = (v7276 - extract<31:0>(v7260))
  t616 = extract<31:0>(v7218)
  t617 = (v7303 & 0x7fffff)
  t618 = (v7271 & 0x7fffff)
  t619 = (v7285 & 0x7fffff)
  t620 = extract<63:56>(v7334)
  t621 = extract<55:48>(v7334)
  t622 = extract<47:40>(v7334)
  t623 = extract<39:32>(v7334)
  t624 = extract<31:24>(v7333)
  t625 = extract<23:16>(v7333)
  t626 = extract<15:8>(v7333)
  t627 = (v7323 - 0x1fff)
  t628 = (v7262 & 0x7fffff)
  t629 = (extract<31:0>(v7380) & extract<31:0>(v7243))
  t630 = (v7382 | extract<31:0>(v7369))
  t631 = (v7333 - v7323)
  t632 = (v7207 + extract<31:0>(v7260))
  t633 = -(v7417)
  t634 = (v7426 & 0x7fe001)
  t635 = (extract<31:0>(v7449) & extract<31:0>(v7260))
  t636 = (v7451 | extract<31:0>(v7415))
  t637 = (v7390 - v7459)
  t638 = extract<63:56>(v7470)
  t639 = extract<55:48>(v7470)
  t640 = extract<47:40>(v7470)
  t641 = extract<39:32>(v7470)
  t642 = extract<31:24>(v7469)
  t643 = extract<23:16>(v7469)
  t644 = extract<15:8>(v7469)
  t645 = extract<31:0>(v7524)
  t646 = (((v5520 == 0) ? 0x1 : 0x0) & 0x7e)
  t647 = zext<?>(v7564)
  t648 = extract<63:56>(v7609)
  t649 = extract<55:48>(v7609)
  t650 = extract<47:40>(v7609)
  t651 = extract<39:32>(v7609)
  t652 = extract<31:24>(v7609)
  t653 = extract<23:16>(v7609)
  t654 = extract<15:8>(v7609)
  t655 = extract<63:56>(v7723)
  t656 = extract<55:48>(v7723)
  t657 = extract<47:40>(v7723)
  t658 = extract<39:32>(v7723)
  t659 = extract<31:24>(v7723)
  t660 = extract<23:16>(v7723)
  t661 = extract<15:8>(v7723)
  t662 = extract<63:56>(v7754)
  t663 = extract<55:48>(v7754)
  t664 = extract<47:40>(v7754)
  t665 = extract<39:32>(v7754)
  t666 = extract<31:24>(v7754)
  t667 = extract<23:16>(v7754)
  t668 = extract<15:8>(v7754)
  t669 = extract<63:56>(v7904)
  t670 = extract<55:48>(v7904)
  t671 = extract<47:40>(v7904)
  t672 = extract<39:32>(v7904)
  t673 = extract<31:24>(v7904)
  t674 = extract<23:16>(v7904)
  t675 = extract<15:8>(v7904)
  t676 = extract<63:56>(v7969)
  t677 = extract<55:48>(v7969)
  t678 = extract<47:40>(v7969)
  t679 = extract<39:32>(v7969)
  t680 = extract<31:24>(v7969)
  t681 = extract<23:16>(v7969)
  t682 = extract<15:8>(v7969)
  t683 = extract<31:0>(v8056)
  t684 = (v8058 & 0x3ff800)
  t685 = (v8071 & 0x7ff)
  t686 = extract<31:0>((v8075 + (v8075 * 0x2)))
  t687 = (v8061 >> 0xb)
  t688 = extract<31:0>((v8086 + (v8086 * 0x2)))
  t689 = (v8093 << 0xb)
  t690 = (v8098 + v8082)
  t691 = (v8106 & 0x3fffff)
  t692 = (v8106 & 0x7ff)
  t693 = (v8129 << 0x4)
  t694 = (v8106 << 0x4)
  t695 = (v8145 & 0x3f8000)
  t696 = (v8155 | v8137)
  t697 = (v8119 >> 0x12)
  t698 = (v8093 >> 0xb)
  t699 = (extract<31:0>(v8191) >> 0x16)
  t700 = (v8193 & 0x1)
  t701 = extract<31:0>((v8202 + (v7286 * 0x2)))
  t702 = (v8209 & 0x7ff)
  t703 = extract<31:0>((v8213 + (v8213 * 0x2)))
  t704 = extract<31:24>((v8213 + (v8213 * 0x2)))
  t705 = extract<23:16>((v8213 + (v8213 * 0x2)))
  t706 = extract<15:8>((v8213 + (v8213 * 0x2)))
  t707 = (v7285 >> 0xa)
  t708 = (v8230 & 0x7ff)
  t709 = extract<31:0>((v8239 + (v8239 * 0x2)))
  t710 = extract<31:24>((v8239 + (v8239 * 0x2)))
  t711 = extract<23:16>((v8239 + (v8239 * 0x2)))
  t712 = extract<15:8>((v8239 + (v8239 * 0x2)))
  t713 = extract<7:0>((v8239 + (v8239 * 0x2)))
  t714 = (v8246 << 0xb)
  t715 = (v8256 + v8220)
  t716 = (v8264 & 0x3fffff)
  t717 = extract<31:24>(v8275)
  t718 = extract<23:16>(v8275)
  t719 = extract<15:8>(v8275)
  t720 = (v8119 - v8082)
  t721 = ((v8264 + v8183) + zext<?>(v8292))
  t722 = (v8298 & 0x3fffff)
  t723 = extract<31:24>(v8309)
  t724 = extract<23:16>(v8309)
  t725 = extract<15:8>(v8309)
  t726 = (v8298 & 0x7ff)
  t727 = (v8326 << 0x4)
  t728 = (v8298 << 0x4)
  t729 = (v8342 & 0x3f8000)
  t730 = (v8350 | v8334)
  t731 = (v8175 | v8358)
  t732 = (v8165 - v8137)
  t733 = (v8366 + zext<?>(v8376))
  t734 = (0x3fffff & v8382)
  t735 = extract<31:24>(v8391)
  t736 = extract<23:16>(v8391)
  t737 = extract<15:8>(v8391)
  t738 = (v8382 << 0x16)
  t739 = (v8406 | v8165)
  t740 = (v8414 & 0x7ffff0)
  t741 = (v8414 + 0x18d524)
  t742 = (v8436 & 0x7fffff)
  t743 = extract<63:56>(v8448)
  t744 = extract<55:48>(v8448)
  t745 = extract<47:40>(v8448)
  t746 = extract<39:32>(v8448)
  t747 = extract<31:24>(v8447)
  t748 = extract<23:16>(v8447)
  t749 = extract<15:8>(v8447)
  t750 = (v8414 + 0x724942)
  t751 = (v8447 - 0x268be2)
  t752 = (v8601 & 0x7fffff)
  t753 = (v8424 - v8695)
  t754 = (((~(v8712) & ~(v8716)) == 1) ? 0x1 : 0x0)
  t755 = extract<31:0>(v8718)
  t756 = (v8391 >> 0x1)
  t757 = (v8309 >> 0x12)
  t758 = (v8358 - v8391)
  t759 = (v8358 - v8334)
  t760 = ((extract<31:0>(v8766) + v8743) + zext<?>(v8770))
  t761 = (v8246 >> 0xb)
  t762 = (v8220 - v8275)
  t763 = (v8309 - v8275)
  t764 = ((extract<31:0>(v8812) + v8787) + zext<?>(v8816))
  t765 = (v7333 >> 0x15)
  t766 = extract<31:0>((v8834 + (v8841 * 0x4)))
  t767 = (v8843 & 0x7ff)
  t768 = extract<31:0>((v8847 + (v8847 * 0x2)))
  t769 = (v7469 >> 0x9)
  t770 = (v8857 & 0x1ff)
  t771 = extract<31:0>((v8866 + (v8866 * 0x2)))
  t772 = (v8873 << 0xb)
  t773 = (v8876 + v8854)
  t774 = (v8884 + v8822)
  t775 = (0x7ff & v8893)
  t776 = (v8893 << 0x4)
  t777 = (v8910 & 0x3f8000)
  t778 = (v8902 << 0x4)
  t779 = (v8920 + v8928)
  t780 = (v8936 + v8776)
  t781 = (v8945 << 0x15)
  t782 = (v8956 | v8731)
  t783 = (v8972 + v8964)
  t784 = extract<31:0>((v8992 + v8984))
  t785 = (v8994 + 0x1e45b0)
  t786 = extract<63:56>(v9015)
  t787 = extract<55:48>(v9015)
  t788 = extract<47:40>(v9015)
  t789 = extract<39:32>(v9015)
  t790 = extract<31:24>(v9015)
  t791 = extract<23:16>(v9015)
  t792 = extract<15:8>(v9015)
  t793 = (v8945 & 0x3ffffc)
  t794 = (v8972 & 0x7fffff)
  t795 = (v8964 & 0x7fffff)
  t796 = extract<31:0>((v8984 + v8992))
  t797 = (v9059 & 0x7fffff)
  t798 = (v8997 & 0x7fffff)
  t799 = (v9033 >> 0x2)
  t800 = (v9043 - 0x578fc7)
  t801 = (extract<31:0>(v9309) & extract<31:0>(v8718))
  t802 = (v8983 + 0x287039)
  t803 = (v9319 & 0x7fffff)
  t804 = (v9051 - v9330)
  t805 = (extract<31:0>(v9353) | v9311)
  t806 = (v9070 - 0x75d577)
  t807 = (v9062 - 0x578fc7)
  t808 = extract<63:56>(v9414)
  t809 = extract<55:48>(v9414)
  t810 = extract<47:40>(v9414)
  t811 = extract<39:32>(v9414)
  t812 = extract<31:24>(v9414)
  t813 = extract<23:16>(v9414)
  t814 = extract<15:8>(v9414)
  t815 = extract<63:56>(v9427)
  t816 = extract<55:48>(v9427)
  t817 = extract<47:40>(v9427)
  t818 = extract<39:32>(v9427)
  t819 = extract<31:24>(v9427)
  t820 = extract<23:16>(v9427)
  t821 = extract<15:8>(v9427)
  t822 = extract<63:56>(v9440)
  t823 = extract<55:48>(v9440)
  t824 = extract<47:40>(v9440)
  t825 = extract<39:32>(v9440)
  t826 = extract<31:24>(v9440)
  t827 = extract<23:16>(v9440)
  t828 = extract<15:8>(v9440)
  t829 = extract<63:56>(v9453)
  t830 = extract<55:48>(v9453)
  t831 = extract<47:40>(v9453)
  t832 = extract<39:32>(v9453)
  t833 = extract<31:24>(v9453)
  t834 = extract<23:16>(v9453)
  t835 = extract<15:8>(v9453)
  t836 = extract<63:56>(v9466)
  t837 = extract<55:48>(v9466)
  t838 = extract<47:40>(v9466)
  t839 = extract<39:32>(v9466)
  t840 = extract<31:24>(v9466)
  t841 = extract<23:16>(v9466)
  t842 = extract<15:8>(v9466)
  t843 = extract<63:56>(v9492)
  t844 = extract<55:48>(v9492)
  t845 = extract<47:40>(v9492)
  t846 = extract<39:32>(v9492)
  t847 = extract<31:24>(v9492)
  t848 = extract<23:16>(v9492)
  t849 = extract<15:8>(v9492)
  t850 = extract<63:56>(v9505)
  t851 = extract<55:48>(v9505)
  t852 = extract<47:40>(v9505)
  t853 = extract<39:32>(v9505)
  t854 = extract<31:24>(v9505)
  t855 = extract<23:16>(v9505)
  t856 = extract<15:8>(v9505)
  t857 = (extract<31:0>(v9518) & concat(v8689, v8690, v8691, v8692))
  t858 = (v9520 | extract<31:0>(v9395))
  t859 = (v9286 + v9372)
  t860 = extract<31:0>((v9529 + v9577))
  t861 = (v9585 + 0xd149)
  t862 = extract<63:56>(v9615)
  t863 = extract<55:48>(v9615)
  t864 = extract<47:40>(v9615)
  t865 = extract<39:32>(v9615)
  t866 = extract<31:24>(v9615)
  t867 = extract<23:16>(v9615)
  t868 = extract<15:8>(v9615)
  t869 = extract<63:56>(v9681)
  t870 = extract<55:48>(v9681)
  t871 = extract<47:40>(v9681)
  t872 = extract<39:32>(v9681)
  t873 = extract<31:24>(v9681)
  t874 = extract<23:16>(v9681)
  t875 = extract<15:8>(v9681)
  t876 = extract<7:0>(v9970)
  t877 = (0x2 * extract<7:0>(v9970))
  t878 = (0x3 * extract<7:0>(v9970))
  t879 = (0x4 * extract<7:0>(v9970))
  t880 = (0x5 * extract<7:0>(v9970))
  t881 = (0x6 * extract<7:0>(v9970))
  t882 = (0x7 * extract<7:0>(v9970))
  t883 = (0x8 * extract<7:0>(v9970))
  t884 = (0x9 * extract<7:0>(v9970))
  t885 = (0xa * extract<7:0>(v9970))
  t886 = (0xb * extract<7:0>(v9970))
  t887 = (0xc * extract<7:0>(v9970))
  t888 = (0xd * extract<7:0>(v9970))
  t889 = (0xe * extract<7:0>(v9970))
  t890 = (0xf * extract<7:0>(v9970))
  t891 = (0x10 * extract<7:0>(v9970))
  t892 = (0x11 * extract<7:0>(v9970))
  t893 = (0x12 * extract<7:0>(v9970))
  t894 = (0x13 * extract<7:0>(v9970))
  t895 = (0x14 * extract<7:0>(v9970))
  t896 = (0x15 * extract<7:0>(v9970))
  t897 = (0x16 * extract<7:0>(v9970))
  t898 = (0x17 * extract<7:0>(v9970))
  t899 = (0x18 * extract<7:0>(v9970))
  t900 = (0x19 * extract<7:0>(v9970))
  t901 = (0x1a * extract<7:0>(v9970))
  t902 = (0x1b * extract<7:0>(v9970))
  t903 = (0x1c * extract<7:0>(v9970))
  t904 = (0x1d * extract<7:0>(v9970))
  t905 = (0x1e * extract<7:0>(v9970))
  t906 = (0x1f * extract<7:0>(v9970))
  t907 = (0x20 * extract<7:0>(v9970))
  t908 = (0x21 * extract<7:0>(v9970))
  t909 = (0x22 * extract<7:0>(v9970))
  t910 = (0x23 * extract<7:0>(v9970))
  t911 = (0x24 * extract<7:0>(v9970))
  t912 = (0x25 * extract<7:0>(v9970))
  t913 = (0x26 * extract<7:0>(v9970))
  t914 = (0x27 * extract<7:0>(v9970))
  t915 = (0x28 * extract<7:0>(v9970))
  t916 = (0x29 * extract<7:0>(v9970))
  t917 = (0x2a * extract<7:0>(v9970))
  t918 = (0x2b * extract<7:0>(v9970))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142940749: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426cfe25: mov rbp, rsp
    rbp = v2770;

    // 0x1426cfe2f: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1426cfe37: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1426cfe91: mov rcx, rax
    rcx = v2880;

    // 0x1426cfe94: imul rcx, rdx
    rcx = v2888;

    // 0x1426cfebf: mov rdi, rsi
    rdi = v2925;

    // 0x1426cfeea: imul rsi, rdi
    rsi = v2978;

    // 0x1426cfefd: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1426cff20: add r8, rax
    r8 = v3058;

    // 0x1426cff33: mov rsi, rdx
    rsi = v3007;

    // 0x1426cff3a: mov r12, rdx
    r12 = v3007;

    // 0x1426cff4e: mov rax, r15
    rax = v3134;

    // 0x1426cff5c: mov rcx, r8
    rcx = v3147;

    // 0x1426cff6a: add rcx, r13
    rcx = v3160;

    // 0x1426cff6d: mov r14, rcx
    r14 = v3164;

    // 0x1426cff70: add rcx, rax
    rcx = v3140;

    // 0x1426cffad: mov rdi, rcx
    rdi = v3174;

    // 0x1426cfff8: mov r12, qword ptr [rbp - 0x18]
    r12 = v3007;

    // 0x1426cfffc: mov rax, r12
    rax = v3390;

    // 0x1426d001f: mov rax, rdx
    rax = v3191;

    // 0x1426d009c: mov rbx, r12
    rbx = v3390;

    // 0x1426d00b0: mov rax, rcx
    rax = v3699;

    // 0x1426d00be: mov r9, r14
    r9 = v3712;

    // 0x1426d00d0: add r9, rdx
    r9 = v3725;

    // 0x1426d00d3: mov r15, r9
    r15 = v3740;

    // 0x1426d00d6: add r9, rax
    r9 = v3705;

    // 0x1426d00e6: mov r11, r9
    r11 = v3750;

    // 0x1426d011a: mov rsi, r11
    rsi = v3769;

    // 0x1426d0169: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3007;

    // 0x1426d0244: btr r10, 0x3f
    r10 = v4251;

    // 0x1426d0249: mov r11, qword ptr [rbp - 0x50]
    r11 = v3656;

    // 0x1426d0250: add r10, rax
    r10 = v4366;

    // 0x1426d0261: mov r12, qword ptr [rbp - 0x38]
    r12 = v2794;

    // 0x1426d0268: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2673;

    // 0x1426d026f: mov r9, qword ptr [r14 + 0xc0]
    r9 = v2390;

    // 0x1426d027d: mov rax, r8
    rax = v4408;

    // 0x1426d0283: mov rdx, rax
    rdx = v4412;

    // 0x1426d02a3: mov r13, qword ptr [rbp - 0x10]
    r13 = v2792;

    // 0x1426d02a7: mov rsi, r13
    rsi = v4449;

    // 0x1426d02b3: mov r15, qword ptr [rbp - 0x28]
    r15 = v2925;

    // 0x1426d02bd: imul rcx, rdx
    rcx = v4432;

    // 0x1426d02da: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3009;

    // 0x1426d02e2: add r10, rdi
    r10 = v4520;

    // 0x1426d0309: imul rcx, rdx
    rcx = v4572;

    // 0x1426d032b: mov rcx, r13
    rcx = v4449;

    // 0x1426d0341: mov r10, rax
    r10 = v4651;

    // 0x1426d0368: mov r13, qword ptr [r14 + 0x158]
    r13 = v2059;

    // 0x1426d0379: mov rdx, r13
    rdx = v4699;

    // 0x1426d037c: xor rdx, rax
    rdx = t1;

    // 0x1426d037f: imul rdx, rax
    rdx = t2;

    // 0x1426d0383: mov rcx, rdx
    rcx = v4712;

    // 0x1426d0386: shr rcx, 0x3c
    rcx = t3;

    // 0x1426d038a: mov r9, rdx
    r9 = v4712;

    // 0x1426d038d: shr r9, 0x20
    r9 = t4;

    // 0x1426d0391: shr r9, cl
    r9 = t5;

    // 0x1426d039e: mov rdi, r13
    rdi = v4699;

    // 0x1426d03a1: xor rdi, rsi
    rdi = t6;

    // 0x1426d03a4: imul rdi, rsi
    rdi = t7;

    // 0x1426d03a8: mov rcx, rdi
    rcx = v4752;

    // 0x1426d03ab: shr rcx, 0x3c
    rcx = t8;

    // 0x1426d03af: mov r8, rdi
    r8 = v4752;

    // 0x1426d03b2: shr r8, 0x20
    r8 = t9;

    // 0x1426d03b6: shr r8, cl
    r8 = t10;

    // 0x1426d03b9: xor r9, rdx
    r9 = t11;

    // 0x1426d03bc: imul r9, rax
    r9 = t12;

    // 0x1426d03c0: xor r8, rdi
    r8 = t13;

    // 0x1426d03c3: imul r8, rsi
    r8 = t14;

    // 0x1426d03c7: xor r8, r9
    r8 = t15;

    // 0x1426d03d4: add rdx, r8
    rdx = t16;

    // 0x1426d03e1: mov rsi, r13
    rsi = v4699;

    // 0x1426d03e4: xor rsi, rax
    rsi = t17;

    // 0x1426d03e7: imul rsi, rax
    rsi = t18;

    // 0x1426d03eb: mov rcx, rsi
    rcx = v4831;

    // 0x1426d03ee: shr rcx, 0x3c
    rcx = t19;

    // 0x1426d03f2: mov rdi, rsi
    rdi = v4831;

    // 0x1426d03f5: shr rdi, 0x20
    rdi = t20;

    // 0x1426d03f9: shr rdi, cl
    rdi = t21;

    // 0x1426d03fc: xor rdi, rsi
    rdi = t22;

    // 0x1426d03ff: imul rdi, rax
    rdi = t23;

    // 0x1426d0403: xor rdi, r9
    rdi = t24;

    // 0x1426d0410: xor rax, rdi
    rax = t25;

    // 0x1426d041d: mov rdi, r13
    rdi = v4699;

    // 0x1426d0424: xor rdi, rsi
    rdi = t26;

    // 0x1426d0427: imul rdi, rsi
    rdi = t27;

    // 0x1426d042b: mov rcx, rdi
    rcx = v4909;

    // 0x1426d042e: shr rcx, 0x3c
    rcx = t28;

    // 0x1426d0432: mov r8, rdi
    r8 = v4909;

    // 0x1426d0435: shr r8, 0x20
    r8 = t29;

    // 0x1426d0439: shr r8, cl
    r8 = t30;

    // 0x1426d043c: xor r8, rdi
    r8 = t31;

    // 0x1426d043f: imul r8, rsi
    r8 = t32;

    // 0x1426d0443: xor r8, r9
    r8 = t33;

    // 0x1426d0450: xor rcx, r8
    rcx = t34;

    // 0x1426d0453: mov r8, qword ptr [rbp - 0x30]
    r8 = v4374;

    // 0x1426d0457: imul r8, r15
    r8 = v4965;

    // 0x1426d046b: or rcx, rax
    rcx = t35;

    // 0x1426d046e: sete sil
    rsi = t36;

    // 0x1426d047c: xor r13, rax
    r13 = t37;

    // 0x1426d047f: imul r13, rax
    r13 = t38;

    // 0x1426d0483: mov rcx, r13
    rcx = v5019;

    // 0x1426d0486: shr rcx, 0x3c
    rcx = t39;

    // 0x1426d048a: mov rbx, r13
    rbx = v5019;

    // 0x1426d048d: shr rbx, 0x20
    rbx = t40;

    // 0x1426d0491: shr rbx, cl
    rbx = t41;

    // 0x1426d0494: mov rdi, qword ptr [r14]
    rdi = v2710;

    // 0x1426d049b: mov rdi, qword ptr [r14 + 8]
    rdi = v2048;

    // 0x1426d04a3: mov rdi, qword ptr [r14 + 0x50]
    rdi = v2054;

    // 0x1426d04ae: mov r11, qword ptr [r14 + 0x88]
    r11 = v2058;

    // 0x1426d04b5: mov rdi, qword ptr [r14 + 0x120]
    rdi = v2057;

    // 0x1426d04c3: mov rdi, qword ptr [r14 + 0x150]
    rdi = v2403;

    // 0x1426d04d1: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x1426d04e9: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3066;

    // 0x1426d04f1: xor rbx, r13
    rbx = t42;

    // 0x1426d04f4: imul rbx, rax
    rbx = t43;

    // 0x1426d04f8: xor rbx, r9
    rbx = t44;

    // 0x1426d050a: sete cl
    rcx = t45;

    // 0x1426d050d: mov r10, rcx
    r10 = v5178;

    // 0x1426d051a: mov r9, r11
    r9 = v5087;

    // 0x1426d051d: xor r9, r8
    r9 = t46;

    // 0x1426d0520: imul r9, r8
    r9 = t47;

    // 0x1426d0524: mov rcx, r9
    rcx = v5193;

    // 0x1426d0527: shr rcx, 0x3c
    rcx = t48;

    // 0x1426d052b: mov rax, r9
    rax = v5193;

    // 0x1426d052e: shr rax, 0x20
    rax = t49;

    // 0x1426d0532: shr rax, cl
    rax = t50;

    // 0x1426d0535: and r10d, esi
    r10 = t51;

    // 0x1426d0538: mov rdi, r10
    rdi = v5223;

    // 0x1426d053f: xor rax, r9
    rax = t52;

    // 0x1426d0542: imul rax, r8
    rax = t53;

    // 0x1426d0550: mov r9, r11
    r9 = v5087;

    // 0x1426d0553: xor r9, r8
    r9 = t54;

    // 0x1426d0556: imul r9, r8
    r9 = t55;

    // 0x1426d055a: mov rcx, r9
    rcx = v5265;

    // 0x1426d055d: shr rcx, 0x3c
    rcx = t56;

    // 0x1426d0561: mov rsi, r9
    rsi = v5265;

    // 0x1426d0564: shr rsi, 0x20
    rsi = t57;

    // 0x1426d0568: shr rsi, cl
    rsi = t58;

    // 0x1426d056b: xor rsi, r9
    rsi = t59;

    // 0x1426d056e: imul rsi, r8
    rsi = t60;

    // 0x1426d0572: xor rax, rsi
    rax = t61;

    // 0x1426d057f: xor r8, rax
    r8 = t62;

    // 0x1426d058c: mov r10, r11
    r10 = v5087;

    // 0x1426d058f: xor r10, r9
    r10 = t63;

    // 0x1426d0592: imul r10, r9
    r10 = t64;

    // 0x1426d0596: mov rcx, r10
    rcx = v5332;

    // 0x1426d0599: shr rcx, 0x3c
    rcx = t65;

    // 0x1426d059d: mov rax, r10
    rax = v5332;

    // 0x1426d05a0: shr rax, 0x20
    rax = t66;

    // 0x1426d05a4: shr rax, cl
    rax = t67;

    // 0x1426d05a7: xor rax, r10
    rax = t68;

    // 0x1426d05aa: imul rax, r9
    rax = t69;

    // 0x1426d05ae: xor rax, rsi
    rax = t70;

    // 0x1426d05bb: mov r10, r11
    r10 = v5087;

    // 0x1426d05be: xor r10, r9
    r10 = t71;

    // 0x1426d05c1: imul r10, r9
    r10 = t72;

    // 0x1426d05c5: mov rcx, r10
    rcx = v5390;

    // 0x1426d05c8: shr rcx, 0x3c
    rcx = t73;

    // 0x1426d05cc: mov rbx, r10
    rbx = v5390;

    // 0x1426d05cf: shr rbx, 0x20
    rbx = t74;

    // 0x1426d05d3: shr rbx, cl
    rbx = t75;

    // 0x1426d05e0: xor rcx, rax
    rcx = t76;

    // 0x1426d05e3: or rcx, r8
    rcx = t77;

    // 0x1426d05e6: xor rbx, r10
    rbx = t78;

    // 0x1426d05e9: imul rbx, r9
    rbx = t79;

    // 0x1426d05ed: xor rbx, rsi
    rbx = t80;

    // 0x1426d05fa: xor rax, rbx
    rax = t81;

    // 0x1426d05fd: imul rdx, rdi
    rdx = t82;

    // 0x1426d060d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2836;

    // 0x1426d0622: sub r8, rdx
    r8 = t83;

    // 0x1426d0625: imul r8, r9
    r8 = v5503;

    // 0x1426d0629: or rax, rcx
    rax = t84;

    // 0x1426d0631: sete al
    rax = t85;

    // 0x1426d063b: and eax, edi
    rax = t86;

    // 0x1426d063d: mov rdi, rax
    rdi = v5531;

    // 0x1426d064e: mov r9, r11
    r9 = v5087;

    // 0x1426d0651: xor r9, rax
    r9 = t87;

    // 0x1426d0654: imul r9, rax
    r9 = t88;

    // 0x1426d0658: mov rcx, r9
    rcx = v5562;

    // 0x1426d065b: shr rcx, 0x3c
    rcx = t89;

    // 0x1426d065f: mov r10, r9
    r10 = v5562;

    // 0x1426d0662: shr r10, 0x20
    r10 = t90;

    // 0x1426d0666: shr r10, cl
    r10 = t91;

    // 0x1426d0669: xor r10, r9
    r10 = t92;

    // 0x1426d066c: imul r10, rax
    r10 = t93;

    // 0x1426d0670: xor r10, rsi
    r10 = t94;

    // 0x1426d067a: add r8, rdx
    r8 = t95;

    // 0x1426d067d: mov rax, r10
    rax = v5602;

    // 0x1426d0680: sub rax, r8
    rax = t96;

    // 0x1426d068d: add r15, rax
    r15 = t97;

    // 0x1426d069a: mov r10, qword ptr [rbp - 0x18]
    r10 = v3007;

    // 0x1426d069e: mov rsi, r10
    rsi = v5650;

    // 0x1426d06a1: xor rsi, rax
    rsi = v5648;

    // 0x1426d06a8: mov rcx, rsi
    rcx = v5661;

    // 0x1426d06af: mov r9, rsi
    r9 = v5661;

    // 0x1426d06b9: imul r15, rdi
    r15 = t98;

    // 0x1426d06bd: add r15, r8
    r15 = t99;

    // 0x1426d06d1: mov rsi, r10
    rsi = v5650;

    // 0x1426d06d4: xor rsi, rax
    rsi = v5713;

    // 0x1426d06db: mov rcx, rsi
    rcx = v5724;

    // 0x1426d06e2: mov r8, rsi
    r8 = v5724;

    // 0x1426d0700: mov rsi, r10
    rsi = v5650;

    // 0x1426d0703: mov rdi, r10
    rdi = v5650;

    // 0x1426d0706: xor rsi, rax
    rsi = v5771;

    // 0x1426d070d: mov rcx, rsi
    rcx = v5784;

    // 0x1426d0714: mov r10, rsi
    r10 = v5784;

    // 0x1426d0745: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2925;

    // 0x1426d0755: sub r10, r15
    r10 = t100;

    // 0x1426d0762: imul r10, rax
    r10 = v5862;

    // 0x1426d077f: mov r8, rdi
    r8 = v5775;

    // 0x1426d0782: xor r8, rsi
    r8 = v5914;

    // 0x1426d0789: mov rcx, r8
    rcx = v5925;

    // 0x1426d0790: mov rbx, r8
    rbx = v5925;

    // 0x1426d07c5: mov rdx, rcx
    rdx = v5998;

    // 0x1426d07d6: mov rsi, rdi
    rsi = v5775;

    // 0x1426d07d9: xor rsi, rax
    rsi = v6018;

    // 0x1426d07e0: mov rcx, rsi
    rcx = v6029;

    // 0x1426d07e7: mov r8, rsi
    r8 = v6029;

    // 0x1426d07fb: sub r8, r15
    r8 = t101;

    // 0x1426d07fe: sub r8, r10
    r8 = t102;

    // 0x1426d080b: add r9, r8
    r9 = t103;

    // 0x1426d0818: mov rsi, r11
    rsi = v5087;

    // 0x1426d081b: xor rsi, rax
    rsi = t104;

    // 0x1426d081e: imul rsi, rax
    rsi = t105;

    // 0x1426d0822: mov rcx, rsi
    rcx = v6113;

    // 0x1426d0825: shr rcx, 0x3c
    rcx = t106;

    // 0x1426d0829: mov rbx, rsi
    rbx = v6113;

    // 0x1426d082c: shr rbx, 0x20
    rbx = t107;

    // 0x1426d0830: shr rbx, cl
    rbx = t108;

    // 0x1426d0833: xor rbx, rsi
    rbx = t109;

    // 0x1426d0840: mov r14, r11
    r14 = v5087;

    // 0x1426d0843: xor r14, r8
    r14 = t110;

    // 0x1426d0846: imul r14, r8
    r14 = t111;

    // 0x1426d084a: mov rcx, r14
    rcx = v6160;

    // 0x1426d084d: shr rcx, 0x3c
    rcx = t112;

    // 0x1426d0851: mov rsi, r14
    rsi = v6160;

    // 0x1426d0854: shr rsi, 0x20
    rsi = t113;

    // 0x1426d0858: shr rsi, cl
    rsi = t114;

    // 0x1426d085b: imul rbx, rax
    rbx = t115;

    // 0x1426d085f: xor rsi, r14
    rsi = t116;

    // 0x1426d0862: imul rsi, r8
    rsi = t117;

    // 0x1426d0866: xor rsi, rbx
    rsi = t118;

    // 0x1426d0873: mov r8, r11
    r8 = v5087;

    // 0x1426d0876: xor r8, rax
    r8 = t119;

    // 0x1426d0879: imul r8, rax
    r8 = t120;

    // 0x1426d087d: mov rcx, r8
    rcx = v6222;

    // 0x1426d0880: shr rcx, 0x3c
    rcx = t121;

    // 0x1426d0884: mov r14, r8
    r14 = v6222;

    // 0x1426d0887: shr r14, 0x20
    r14 = t122;

    // 0x1426d088b: shr r14, cl
    r14 = t123;

    // 0x1426d0898: xor rcx, rsi
    rcx = t124;

    // 0x1426d089b: xor r14, r8
    r14 = t125;

    // 0x1426d089e: imul r14, rax
    r14 = t126;

    // 0x1426d08a2: xor r14, rbx
    r14 = t127;

    // 0x1426d08af: xor rax, r14
    rax = t128;

    // 0x1426d08b2: or rax, rcx
    rax = t129;

    // 0x1426d08bf: mov r8, r11
    r8 = v5087;

    // 0x1426d08c2: xor r8, rsi
    r8 = t130;

    // 0x1426d08c5: imul r8, rsi
    r8 = t131;

    // 0x1426d08c9: mov rcx, r8
    rcx = v6305;

    // 0x1426d08cc: shr rcx, 0x3c
    rcx = t132;

    // 0x1426d08d0: mov r14, r8
    r14 = v6305;

    // 0x1426d08d3: shr r14, 0x20
    r14 = t133;

    // 0x1426d08d7: shr r14, cl
    r14 = t134;

    // 0x1426d08da: xor r14, r8
    r14 = t135;

    // 0x1426d08dd: imul r14, rsi
    r14 = t136;

    // 0x1426d08e1: xor r14, rbx
    r14 = t137;

    // 0x1426d08ee: xor rcx, r14
    rcx = t138;

    // 0x1426d08f5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3009;

    // 0x1426d08ff: lea rsi, [r10 + r9]
    rsi = v5883;

    // 0x1426d0903: add rsi, r15
    rsi = t139;

    // 0x1426d0910: sub r8, rsi
    r8 = t140;

    // 0x1426d0924: or rcx, rax
    rcx = t141;

    // 0x1426d0927: sete dil
    rdi = t142;

    // 0x1426d0935: xor r11, rax
    r11 = t143;

    // 0x1426d0938: imul r11, rax
    r11 = t144;

    // 0x1426d093c: mov rcx, r11
    rcx = v6438;

    // 0x1426d093f: shr rcx, 0x3c
    rcx = t145;

    // 0x1426d0943: mov r14, r11
    r14 = v6438;

    // 0x1426d0946: shr r14, 0x20
    r14 = t146;

    // 0x1426d094a: shr r14, cl
    r14 = t147;

    // 0x1426d094f: xor r14, r11
    r14 = t148;

    // 0x1426d0952: imul r14, rax
    r14 = t149;

    // 0x1426d0956: xor r14, rbx
    r14 = t150;

    // 0x1426d0959: sub r14, r15
    r14 = t151;

    // 0x1426d095c: sub r14, r10
    r14 = t152;

    // 0x1426d095f: sub r14, r9
    r14 = v6500;

    // 0x1426d0962: sub r14, r8
    r14 = v6508;

    // 0x1426d096f: add rax, r14
    rax = t153;

    // 0x1426d0972: add rsi, qword ptr [rbp - 0x70]
    rsi = t154;

    // 0x1426d0976: add rsi, r8
    rsi = v6534;

    // 0x1426d0983: add rcx, rsi
    rcx = t155;

    // 0x1426d098e: add rcx, rax
    rcx = v6552;

    // 0x1426d09b2: mov rax, qword ptr [rbp - 0x48]
    rax = v4699;

    // 0x1426d09b6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5061;

    // 0x1426d09ba: sub rcx, rax
    rcx = t156;

    // 0x1426d09bd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5483;

    // 0x1426d09c1: or rdx, qword ptr [rbp - 0x68]
    rdx = t157;

    // 0x1426d09c5: or rdx, qword ptr [rbp - 0x58]
    rdx = t158;

    // 0x1426d09cd: imul rcx, rdx
    rcx = t159;

    // 0x1426d09d1: add rcx, rax
    rcx = t160;

    // 0x1426d09d8: mov rax, qword ptr [rbp - 0x78]
    rax = v4406;

    // 0x1426d09dc: sub rax, rcx
    rax = t161;

    // 0x1426d09df: add r11, rax
    r11 = t162;

    // 0x1426d09e2: mov rax, qword ptr [rbp - 0x28]
    rax = v5998;

    // 0x1426d09e6: or rax, qword ptr [rbp - 0xd8]
    rax = v5870;

    // 0x1426d09f4: imul r11, rax
    r11 = v6685;

    // 0x1426d09f8: or rdi, r13
    rdi = v6396;

    // 0x1426d0a02: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5074;

    // 0x1426d0a09: mov eax, edi
    rax = t163;

    // 0x1426d0a0b: and eax, 0x862442
    rax = t164;

    // 0x1426d0a10: add eax, eax
    rax = t165;

    // 0x1426d0a17: lea r14d, [rdi + rcx]
    r14 = t166;

    // 0x1426d0a21: and r14d, r12d
    r14 = t167;

    // 0x1426d0a24: neg eax
    rax = t168;

    // 0x1426d0a26: lea r13d, [rdi + rax]
    r13 = t169;

    // 0x1426d0a2a: add r13d, 0x1862442
    r13 = t170;

    // 0x1426d0a31: and r13d, r12d
    r13 = t171;

    // 0x1426d0a34: mov r9, rdi
    r9 = v6735;

    // 0x1426d0a37: shr r9, 0x19
    r9 = t172;

    // 0x1426d0a3b: mov r8, rdi
    r8 = v6735;

    // 0x1426d0a3e: shr r8, 0x18
    r8 = t173;

    // 0x1426d0a42: and r8d, 0x19252d7
    r8 = t174;

    // 0x1426d0a4f: setb r10b
    r10 = t175;

    // 0x1426d0a58: seta bl
    rbx = t176;

    // 0x1426d0a5b: add r9d, r10d
    r9 = t177;

    // 0x1426d0a63: lea ecx, [r9 + rsi]
    rcx = t178;

    // 0x1426d0a67: mov r15d, ecx
    r15 = t178;

    // 0x1426d0a6a: and r15d, r12d
    r15 = t179;

    // 0x1426d0a6d: sub ecx, r8d
    rcx = t180;

    // 0x1426d0a70: sub ecx, ebx
    rcx = t181;

    // 0x1426d0a72: mov edx, ecx
    rdx = t181;

    // 0x1426d0a74: and edx, r12d
    rdx = t182;

    // 0x1426d0a77: shl rcx, 0x19
    rcx = t183;

    // 0x1426d0a7b: or rcx, r13
    rcx = t184;

    // 0x1426d0a7e: mov r13, rdi
    r13 = v6735;

    // 0x1426d0a81: shr r13, 0x32
    r13 = t185;

    // 0x1426d0a85: mov r14, rdi
    r14 = v6735;

    // 0x1426d0a88: shr r14, 0x31
    r14 = t186;

    // 0x1426d0a8c: and r14d, 0x24d4
    r14 = t187;

    // 0x1426d0a98: setb al
    rax = t188;

    // 0x1426d0aa5: sete r12b
    r12 = t189;

    // 0x1426d0aa9: and r12d, r10d
    r12 = t190;

    // 0x1426d0aac: or r12d, eax
    r12 = t191;

    // 0x1426d0aaf: add r8d, ebx
    r8 = t192;

    // 0x1426d0ab2: neg r8d
    r8 = t193;

    // 0x1426d0abe: sete al
    rax = t194;

    // 0x1426d0ac1: and eax, ebx
    rax = t195;

    // 0x1426d0ac8: seta sil
    rsi = t196;

    // 0x1426d0acc: or esi, eax
    rsi = t197;

    // 0x1426d0ace: or esi, r14d
    rsi = t198;

    // 0x1426d0ad1: add r12d, r13d
    r12 = t199;

    // 0x1426d0ad4: sub r12d, esi
    r12 = t200;

    // 0x1426d0ae1: and rbx, rcx
    rbx = t201;

    // 0x1426d0ae4: add r12d, 0x326a
    r12 = t202;

    // 0x1426d0aeb: shl r12, 0x32
    r12 = t203;

    // 0x1426d0aef: or rbx, r12
    rbx = t204;

    // 0x1426d0af2: mov rax, rbx
    rax = v7120;

    // 0x1426d0af5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6656;

    // 0x1426d0af9: sub rax, rcx
    rax = t205;

    // 0x1426d0afc: sub rax, r11
    rax = t206;

    // 0x1426d0aff: add r11, rcx
    r11 = t207;

    // 0x1426d0b02: mov r13, qword ptr [rbp - 0xf0]
    r13 = v6717;

    // 0x1426d0b0d: add r11, rax
    r11 = v7147;

    // 0x1426d0b1c: mov edx, edi
    rdx = t208;

    // 0x1426d0b1e: and edx, ecx
    rdx = t209;

    // 0x1426d0b20: mov r15, rdi
    r15 = v6735;

    // 0x1426d0b23: shr r15, 0x17
    r15 = t210;

    // 0x1426d0b2d: mov eax, r15d
    rax = t211;

    // 0x1426d0b30: or eax, r9d
    rax = t212;

    // 0x1426d0b33: lea esi, [rdi - 1]
    rsi = t213;

    // 0x1426d0b36: mov r10, rdi
    r10 = v6735;

    // 0x1426d0b39: and esi, ecx
    rsi = t214;

    // 0x1426d0b40: setne r12b
    r12 = t215;

    // 0x1426d0b48: seta cl
    rcx = t216;

    // 0x1426d0b4b: add r15d, r12d
    r15 = t217;

    // 0x1426d0b4e: lea r14d, [r15 + r9]
    r14 = t218;

    // 0x1426d0b52: mov r11d, r14d
    r11 = t218;

    // 0x1426d0b55: sub r14d, eax
    r14 = t219;

    // 0x1426d0b58: sub r14d, ecx
    r14 = t220;

    // 0x1426d0b5b: mov rdx, r14
    rdx = v7286;

    // 0x1426d0b5e: shl rdx, 0x17
    rdx = t221;

    // 0x1426d0b62: mov r8d, r10d
    r8 = t222;

    // 0x1426d0b65: and r8d, 0x7fffff
    r8 = t223;

    // 0x1426d0b6c: or r8, rdx
    r8 = t224;

    // 0x1426d0b74: and r11d, edx
    r11 = t225;

    // 0x1426d0b77: mov esi, r14d
    rsi = t220;

    // 0x1426d0b7a: and esi, edx
    rsi = t226;

    // 0x1426d0b7c: mov rdi, rsi
    rdi = v7334;

    // 0x1426d0b8b: setb dl
    rdx = t227;

    // 0x1426d0b9a: sete sil
    rsi = t228;

    // 0x1426d0b9e: and esi, r12d
    rsi = t229;

    // 0x1426d0ba1: or esi, edx
    rsi = t230;

    // 0x1426d0ba3: mov r9, rsi
    r9 = v7391;

    // 0x1426d0bab: seta dl
    rdx = t231;

    // 0x1426d0bae: add eax, ecx
    rax = t232;

    // 0x1426d0bb0: neg eax
    rax = t233;

    // 0x1426d0bb9: sete sil
    rsi = t234;

    // 0x1426d0bbd: and esi, ecx
    rsi = t235;

    // 0x1426d0bbf: or esi, edx
    rsi = t236;

    // 0x1426d0bc1: mov rax, r9
    rax = v7398;

    // 0x1426d0bc4: sub eax, esi
    rax = t237;

    // 0x1426d0bcd: shl rax, 0x2e
    rax = t238;

    // 0x1426d0bdb: and r8, rcx
    r8 = t239;

    // 0x1426d0bde: or r8, rax
    r8 = t240;

    // 0x1426d0beb: imul rax, r8
    rax = t241;

    // 0x1426d0bf9: imul r11, r8
    r11 = t242;

    // 0x1426d0bfd: mov r9b, byte ptr [rbp - 0x1c]
    r9 = t243;

    // 0x1426d0c01: mov ecx, r9d
    rcx = t244;

    // 0x1426d0c07: or cl, dl
    rcx = t245;

    // 0x1426d0c09: mov sil, byte ptr [rbp - 0xa0]
    rsi = t246;

    // 0x1426d0c10: or sil, dl
    rsi = t246;

    // 0x1426d0c13: and sil, cl
    rsi = t247;

    // 0x1426d0c16: mov rcx, r10
    rcx = v7218;

    // 0x1426d0c19: add rcx, r11
    rcx = t248;

    // 0x1426d0c1c: movzx edx, sil
    rdx = t249;

    // 0x1426d0c20: mov r15, qword ptr [rbp - 0xf8]
    r15 = v6695;

    // 0x1426d0c27: or rdx, r15
    rdx = t250;

    // 0x1426d0c2a: imul rdx, rcx
    rdx = t251;

    // 0x1426d0c2e: add r11, rbx
    r11 = t252;

    // 0x1426d0c31: add rax, rdx
    rax = t253;

    // 0x1426d0c34: sub r11, rdx
    r11 = t254;

    // 0x1426d0c3b: add r11, rax
    r11 = v7589;

    // 0x1426d0c45: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3007;

    // 0x1426d0c49: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3656;

    // 0x1426d0c50: imul rdx, qword ptr [rbp - 0x80]
    rdx = t255;

    // 0x1426d0c5f: mov r8, qword ptr [rbp - 0x38]
    r8 = v2794;

    // 0x1426d0c69: add rcx, rdx
    rcx = t256;

    // 0x1426d0c6c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4374;

    // 0x1426d0c70: sub rsi, rdx
    rsi = t257;

    // 0x1426d0c73: sub rax, rdx
    rax = t258;

    // 0x1426d0c76: imul rsi, r15
    rsi = v7673;

    // 0x1426d0c7a: add rcx, rsi
    rcx = t259;

    // 0x1426d0c7d: sub rax, rsi
    rax = t260;

    // 0x1426d0c8a: add rdx, rax
    rdx = t261;

    // 0x1426d0c91: add rdx, rcx
    rdx = v7693;

    // 0x1426d0ca2: mov rax, qword ptr [rbp - 0xa8]
    rax = v5089;

    // 0x1426d0ca9: imul rcx, rax
    rcx = t262;

    // 0x1426d0cb1: add rcx, rax
    rcx = v7744;

    // 0x1426d0cc8: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5102;

    // 0x1426d0ccf: mov rcx, r8
    rcx = v7782;

    // 0x1426d0cd2: sub rcx, rax
    rcx = t263;

    // 0x1426d0cdf: add rdx, rcx
    rdx = t264;

    // 0x1426d0ce2: mov bl, byte ptr [rbp - 0xd0]
    rbx = t265;

    // 0x1426d0ce8: or r9b, bl
    r9 = t243;

    // 0x1426d0ceb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5974;

    // 0x1426d0d03: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4534;

    // 0x1426d0d18: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4603;

    // 0x1426d0d2f: or rcx, r13
    rcx = v7155;

    // 0x1426d0d43: add rdx, rcx
    rdx = v7865;

    // 0x1426d0d54: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4699;

    // 0x1426d0d58: imul rax, rcx
    rax = t266;

    // 0x1426d0d60: add rax, rcx
    rax = v7894;

    // 0x1426d0d67: mov rcx, r8
    rcx = v7782;

    // 0x1426d0d6a: mov rax, qword ptr [rbp - 0xb8]
    rax = v5115;

    // 0x1426d0d71: sub rcx, rax
    rcx = t267;

    // 0x1426d0d74: imul rcx, r15
    rcx = v7927;

    // 0x1426d0d78: mov rdx, r12
    rdx = v7826;

    // 0x1426d0d7b: sub rdx, rax
    rdx = t268;

    // 0x1426d0d7e: add rax, rcx
    rax = t269;

    // 0x1426d0d81: sub rdx, rcx
    rdx = t270;

    // 0x1426d0d88: add rdx, rax
    rdx = v7949;

    // 0x1426d0d92: mov r8, r12
    r8 = v7826;

    // 0x1426d0dbc: mov rbx, r10
    rbx = v7218;

    // 0x1426d0dbf: mov eax, ebx
    rax = t271;

    // 0x1426d0dc1: and eax, 0x3ff800
    rax = t272;

    // 0x1426d0dcc: mov ecx, ebx
    rcx = t273;

    // 0x1426d0dce: and ecx, r10d
    rcx = t274;

    // 0x1426d0dd1: lea r9d, [rcx + rcx*2]
    r9 = t275;

    // 0x1426d0dd5: shr eax, 0xb
    rax = t276;

    // 0x1426d0dd8: lea r12d, [rax + rax*2]
    r12 = t277;

    // 0x1426d0ddc: mov edx, r12d
    rdx = t277;

    // 0x1426d0ddf: shl edx, 0xb
    rdx = t278;

    // 0x1426d0de2: add edx, r9d
    rdx = t279;

    // 0x1426d0de5: mov r13d, edx
    r13 = t279;

    // 0x1426d0ded: and r13d, eax
    r13 = t280;

    // 0x1426d0df0: mov esi, edx
    rsi = t279;

    // 0x1426d0df2: and esi, r10d
    rsi = t281;

    // 0x1426d0df5: shl esi, 4
    rsi = t282;

    // 0x1426d0df8: shl edx, 4
    rdx = t283;

    // 0x1426d0e00: and edx, ecx
    rdx = t284;

    // 0x1426d0e08: or edx, esi
    rdx = t285;

    // 0x1426d0e0a: mov edi, r13d
    rdi = t280;

    // 0x1426d0e0d: shr edi, 0x12
    rdi = t286;

    // 0x1426d0e10: shr r12d, 0xb
    r12 = t287;

    // 0x1426d0e14: mov rcx, rbx
    rcx = v8056;

    // 0x1426d0e17: shr ecx, 0x16
    rcx = t288;

    // 0x1426d0e1a: and ecx, 1
    rcx = t289;

    // 0x1426d0e1d: lea ebx, [rcx + r14*2]
    rbx = t290;

    // 0x1426d0e21: and ebx, r10d
    rbx = t291;

    // 0x1426d0e24: lea ecx, [rbx + rbx*2]
    rcx = t292;

    // 0x1426d0e2d: shr r14d, 0xa
    r14 = t293;

    // 0x1426d0e31: and r14d, r10d
    r14 = t294;

    // 0x1426d0e34: lea ebx, [r14 + r14*2]
    rbx = t295;

    // 0x1426d0e3b: shl ebx, 0xb
    rbx = t296;

    // 0x1426d0e3e: add ebx, ecx
    rbx = t297;

    // 0x1426d0e40: mov ecx, ebx
    rcx = t297;

    // 0x1426d0e42: and ecx, eax
    rcx = t298;

    // 0x1426d0e4d: adc ebx, r12d
    rbx = t299;

    // 0x1426d0e50: mov ecx, ebx
    rcx = t299;

    // 0x1426d0e52: and ecx, eax
    rcx = t300;

    // 0x1426d0e5a: mov r9d, ebx
    r9 = t299;

    // 0x1426d0e5d: and r9d, r10d
    r9 = t301;

    // 0x1426d0e60: shl r9d, 4
    r9 = t302;

    // 0x1426d0e64: shl ebx, 4
    rbx = t303;

    // 0x1426d0e67: and ebx, r15d
    rbx = t304;

    // 0x1426d0e6a: or ebx, r9d
    rbx = t305;

    // 0x1426d0e6d: or edi, ebx
    rdi = t306;

    // 0x1426d0e71: adc edi, 0
    rdi = t307;

    // 0x1426d0e74: and eax, edi
    rax = t308;

    // 0x1426d0e79: shl edi, 0x16
    rdi = t309;

    // 0x1426d0e7c: or edi, edx
    rdi = t310;

    // 0x1426d0e7e: mov r12d, edi
    r12 = t310;

    // 0x1426d0e81: and r12d, 0x7ffff0
    r12 = t311;

    // 0x1426d0e8c: lea eax, [rdi + rdx]
    rax = t310;

    // 0x1426d0e8f: add eax, 0x18d524
    rax = t312;

    // 0x1426d0e9a: and eax, r15d
    rax = t313;

    // 0x1426d0ea1: mov rax, qword ptr [rbp - 0x18]
    rax = v7826;

    // 0x1426d0ea5: mov r13, rax
    r13 = v8466;

    // 0x1426d0eac: mov r14, rax
    r14 = v8466;

    // 0x1426d0ef7: add edi, edx
    rdi = t314;

    // 0x1426d0f20: mov r15, qword ptr [rbp - 0x10]
    r15 = v8448;

    // 0x1426d0f2b: setb cl
    rcx = t315;

    // 0x1426d0f32: and edi, eax
    rdi = t316;

    // 0x1426d0f39: seta al
    rax = t317;

    // 0x1426d0f3f: mov r11d, dword ptr [rbp - 0x80]
    r11 = t308;

    // 0x1426d0f43: mov eax, r11d
    rax = t308;

    // 0x1426d0f46: shr eax, 1
    rax = t318;

    // 0x1426d0f48: mov r12d, dword ptr [rbp - 0x88]
    r12 = t300;

    // 0x1426d0f4f: mov ecx, r12d
    rcx = t300;

    // 0x1426d0f52: shr ecx, 0x12
    rcx = t319;

    // 0x1426d0f5a: seta sil
    rsi = t320;

    // 0x1426d0f61: adc esi, ecx
    rsi = t321;

    // 0x1426d0f63: mov ecx, dword ptr [rbp - 0x1c]
    rcx = t295;

    // 0x1426d0f66: shr ecx, 0xb
    rcx = t322;

    // 0x1426d0f6b: mov ebx, dword ptr [rbp - 0x90]
    rbx = t298;

    // 0x1426d0f77: seta dil
    rdi = t323;

    // 0x1426d0f7e: adc edi, ecx
    rdi = t324;

    // 0x1426d0f80: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7334;

    // 0x1426d0f87: shr ecx, 0x15
    rcx = t325;

    // 0x1426d0f8a: mov r11, qword ptr [rbp - 0x100]
    r11 = v7470;

    // 0x1426d0f91: lea ecx, [rcx + r11*4]
    rcx = t326;

    // 0x1426d0f95: and ecx, r10d
    rcx = t327;

    // 0x1426d0f98: lea ebx, [rcx + rcx*2]
    rbx = t328;

    // 0x1426d0f9b: shr r11d, 9
    r11 = t329;

    // 0x1426d0f9f: and r11d, 0x1ff
    r11 = t330;

    // 0x1426d0fa6: lea ecx, [r11 + r11*2]
    rcx = t331;

    // 0x1426d0faa: shl ecx, 0xb
    rcx = t332;

    // 0x1426d0fad: add ecx, ebx
    rcx = t333;

    // 0x1426d0faf: add ecx, edi
    rcx = t334;

    // 0x1426d0fb1: and r10d, ecx
    r10 = t335;

    // 0x1426d0fb4: shl ecx, 4
    rcx = t336;

    // 0x1426d0fbc: and ecx, edi
    rcx = t337;

    // 0x1426d0fbe: shl r10d, 4
    r10 = t338;

    // 0x1426d0fc2: add ecx, r10d
    rcx = t339;

    // 0x1426d0fc5: add ecx, esi
    rcx = t340;

    // 0x1426d0fc7: mov edi, ecx
    rdi = t340;

    // 0x1426d0fc9: shl ecx, 0x15
    rcx = t341;

    // 0x1426d0fcc: or ecx, eax
    rcx = t342;

    // 0x1426d0fce: add edx, dword ptr [rbp - 4]
    rdx = t343;

    // 0x1426d0fd1: mov ebx, edx
    rbx = t343;

    // 0x1426d0fd3: add edx, ecx
    rdx = t344;

    // 0x1426d0fd5: mov r9, qword ptr [rbp - 0x30]
    r9 = v8682;

    // 0x1426d0fd9: lea eax, [r9 + rdx]
    rax = t345;

    // 0x1426d0fdd: add eax, 0x1e45b0
    rax = t346;

    // 0x1426d0fe2: mov esi, eax
    rsi = t346;

    // 0x1426d0fe4: shl rax, 0x17
    rax = t347;

    // 0x1426d0fe8: or r15, rax
    r15 = t348;

    // 0x1426d0fef: and edi, 0x3ffffc
    rdi = t349;

    // 0x1426d0ffa: and ebx, eax
    rbx = t350;

    // 0x1426d0ffc: and ecx, eax
    rcx = t351;

    // 0x1426d0ffe: lea r15d, [rdx + r9]
    r15 = t352;

    // 0x1426d1002: and r15d, eax
    r15 = t353;

    // 0x1426d1005: and esi, eax
    rsi = t354;

    // 0x1426d100d: mov rax, qword ptr [rbp - 0x18]
    rax = v7826;

    // 0x1426d1011: mov r12, rax
    r12 = v9080;

    // 0x1426d109a: shr edi, 2
    rdi = t355;

    // 0x1426d10a2: sete al
    rax = t356;

    // 0x1426d10a5: and eax, dword ptr [rbp - 4]
    rax = t357;

    // 0x1426d10a8: add edx, r11d
    rdx = t358;

    // 0x1426d10b0: and edx, ebx
    rdx = t359;

    // 0x1426d10b6: seta bl
    rbx = t360;

    // 0x1426d10c0: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4680;

    // 0x1426d10c7: mov r14, qword ptr [rbp - 0x130]
    r14 = v4979;

    // 0x1426d10d2: or ebx, eax
    rbx = t361;

    // 0x1426d10dc: setb al
    rax = t362;

    // 0x1426d10e4: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2673;

    // 0x1426d10eb: mov r15, qword ptr [rbp - 0x118]
    r15 = v6575;

    // 0x1426d10f5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7161;

    // 0x1426d1100: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7609;

    // 0x1426d110b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7723;

    // 0x1426d1116: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7754;

    // 0x1426d1124: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7873;

    // 0x1426d112f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7904;

    // 0x1426d113a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7969;

    // 0x1426d1148: sete cl
    rcx = t363;

    // 0x1426d114b: and ecx, dword ptr [rbp - 0x30]
    rcx = t364;

    // 0x1426d114e: or ecx, eax
    rcx = t365;

    // 0x1426d115a: add edi, r10d
    rdi = t355;

    // 0x1426d115d: add edi, r9d
    rdi = t355;

    // 0x1426d1160: add edi, ebx
    rdi = t366;

    // 0x1426d1162: lea eax, [rcx + rdi]
    rax = t367;

    // 0x1426d1165: add eax, 0xd149
    rax = t368;

    // 0x1426d1174: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9015;

    // 0x1426d1178: and rdx, rcx
    rdx = t369;

    // 0x1426d117b: shl rax, 0x2e
    rax = t370;

    // 0x1426d117f: or rdx, rax
    rdx = t371;

    // 0x1426d1189: mov r11, qword ptr [rbp - 0x78]
    r11 = v4406;

    // 0x1426d118d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5602;

    // 0x1426d1194: sub rcx, r11
    rcx = t372;

    // 0x1426d11a1: add rax, rcx
    rax = t373;

    // 0x1426d11a4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5048;

    // 0x1426d11b8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5531;

    // 0x1426d11bc: imul rax, rsi
    rax = t374;

    // 0x1426d11c0: add rcx, rax
    rcx = t375;

    // 0x1426d11d4: mov r10, qword ptr [rbp - 0x68]
    r10 = v5223;

    // 0x1426d11d8: imul rax, r10
    rax = t376;

    // 0x1426d11e6: add rcx, rax
    rcx = t377;

    // 0x1426d11e9: imul rcx, qword ptr [rbp - 0x60]
    rcx = v9710;

    // 0x1426d11ee: sub rax, rcx
    rax = t378;

    // 0x1426d11fb: add rdx, rax
    rdx = t379;

    // 0x1426d11fe: imul rdx, rsi
    rdx = t380;

    // 0x1426d1202: sub rax, rdx
    rax = t381;

    // 0x1426d120f: add rsi, rax
    rsi = t382;

    // 0x1426d1212: imul rsi, qword ptr [rbp - 0xd8]
    rsi = v9754;

    // 0x1426d121a: sub rax, rsi
    rax = t383;

    // 0x1426d1227: add rdi, rax
    rdi = t384;

    // 0x1426d122f: sub rax, rdi
    rax = v9766;

    // 0x1426d123c: add r8, rax
    r8 = t385;

    // 0x1426d1251: imul r10, r9
    r10 = t386;

    // 0x1426d1255: sub rax, r8
    rax = v9788;

    // 0x1426d1258: add rax, r9
    rax = t387;

    // 0x1426d1260: add r10, r11
    r10 = t388;

    // 0x1426d1263: add r10, rcx
    r10 = t389;

    // 0x1426d1266: add r10, rdx
    r10 = t390;

    // 0x1426d1269: add r10, rsi
    r10 = t391;

    // 0x1426d126c: add r10, rdi
    r10 = v9860;

    // 0x1426d126f: add r10, r8
    r10 = v9868;

    // 0x1426d1272: add r10, rax
    r10 = v9876;

    // 0x1426d127f: add rax, r10
    rax = t392;

    // 0x1426d1282: add rax, r15
    rax = t393;

    // 0x1426d1285: mov r12, r14
    r12 = v9412;

    // 0x1426d128f: pop rbp
    rbp = v2057;

    // 0x1403c4d85: mov rsp, r12
    rsp = v9910;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9427;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9440;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9453;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9466;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9479;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9492;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9505;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c4d95: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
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
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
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
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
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
    *(uint8_t*)0x7fff001feecf = t415;
    *(uint8_t*)0x7fff001feece = t416;
    *(uint8_t*)0x7fff001feecd = t417;
    *(uint8_t*)0x7fff001feecc = t418;
    *(uint8_t*)0x7fff001feecb = t419;
    *(uint8_t*)0x7fff001feeca = t420;
    *(uint8_t*)0x7fff001feec9 = t421;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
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
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t436;
    *(uint8_t*)0x7fff001fef3e = t437;
    *(uint8_t*)0x7fff001fef3d = t438;
    *(uint8_t*)0x7fff001fef3c = t439;
    *(uint8_t*)0x7fff001fef3b = t440;
    *(uint8_t*)0x7fff001fef3a = t441;
    *(uint8_t*)0x7fff001fef39 = t442;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t443;
    *(uint8_t*)0x7fff001fef46 = t444;
    *(uint8_t*)0x7fff001fef45 = t445;
    *(uint8_t*)0x7fff001fef44 = t446;
    *(uint8_t*)0x7fff001fef43 = t447;
    *(uint8_t*)0x7fff001fef42 = t448;
    *(uint8_t*)0x7fff001fef41 = t449;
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
    *(uint8_t*)0x7fff001fef67 = t450;
    *(uint8_t*)0x7fff001fef66 = t451;
    *(uint8_t*)0x7fff001fef65 = t452;
    *(uint8_t*)0x7fff001fef64 = t453;
    *(uint8_t*)0x7fff001fef63 = t454;
    *(uint8_t*)0x7fff001fef62 = t455;
    *(uint8_t*)0x7fff001fef61 = t456;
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
    *(uint8_t*)0x7fff001fef97 = t457;
    *(uint8_t*)0x7fff001fef96 = t458;
    *(uint8_t*)0x7fff001fef95 = t459;
    *(uint8_t*)0x7fff001fef94 = t460;
    *(uint8_t*)0x7fff001fef93 = t461;
    *(uint8_t*)0x7fff001fef92 = t462;
    *(uint8_t*)0x7fff001fef91 = t463;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t464;
    *(uint8_t*)0x7fff001fef9e = t465;
    *(uint8_t*)0x7fff001fef9d = t466;
    *(uint8_t*)0x7fff001fef9c = t467;
    *(uint8_t*)0x7fff001fef9b = t468;
    *(uint8_t*)0x7fff001fef9a = t469;
    *(uint8_t*)0x7fff001fef99 = t470;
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
    *(uint8_t*)0x7fff001fefb7 = t471;
    *(uint8_t*)0x7fff001fefb6 = t472;
    *(uint8_t*)0x7fff001fefb5 = t473;
    *(uint8_t*)0x7fff001fefb4 = t474;
    *(uint8_t*)0x7fff001fefb3 = t475;
    *(uint8_t*)0x7fff001fefb2 = t476;
    *(uint8_t*)0x7fff001fefb1 = t477;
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

    // 0x1403df87f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14294075a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14294076b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426cfe24: push rbp
    *(uint8_t*)0x7fff001fee37 = t450;
    *(uint8_t*)0x7fff001fee36 = t451;
    *(uint8_t*)0x7fff001fee35 = t452;
    *(uint8_t*)0x7fff001fee34 = t453;
    *(uint8_t*)0x7fff001fee33 = t454;
    *(uint8_t*)0x7fff001fee32 = t455;
    *(uint8_t*)0x7fff001fee31 = t456;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426cfe56: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6cd3616ea00f3ad1;

    // 0x1426cfe69: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6cd3616ea00f3ad2;

    // 0x1426cfe6f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2836;

    // 0x1426cfe7d: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1426cfea2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x17efad1337e7ccf5;

    // 0x1426cfeb8: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x17efad1337e7ccf6;

    // 0x1426cfec2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2925;

    // 0x1426cfed3: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1426cfefa: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xc160ac395d16d380;

    // 0x1426cff09: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3009;

    // 0x1426cff23: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3066;

    // 0x1426cff2c: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1426cff36: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3007;

    // 0x1426cffc6: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cffcc: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x10b5d0;

    // 0x1426d0028: cmp r13, r14
    *(bytes<0>*)<sym> = v3160;

    // 0x1426d002f: cmp rdx, r14
    *(bytes<0>*)<sym> = v3191;

    // 0x1426d004d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d005b: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0071: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x38c856;

    // 0x1426d0093: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3656;

    // 0x1426d00cc: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3725;

    // 0x1426d012e: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0134: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1426d0137: cmp edi, eax
    *(bytes<0>*)<sym> = 0x2a005;

    // 0x1426d0157: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x16bd68;

    // 0x1426d0181: cmp r15, r11
    *(bytes<0>*)<sym> = v3760;

    // 0x1426d019f: cmp r15, qword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = v3760;

    // 0x1426d01b2: cmp edi, esi
    *(bytes<0>*)<sym> = 0x16bd68;

    // 0x1426d01c6: cmp dword ptr [rbp - 0x60], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d01d9: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0214: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfff8830d;

    // 0x1426d021d: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d022d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0253: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4374;

    // 0x1426d02e5: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v4534;

    // 0x1426d0310: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v4406;

    // 0x1426d0317: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x7d;
    *(uint8_t*)0x7fff001fed75 = 0xcc;
    *(uint8_t*)0x7fff001fed74 = 0xa;
    *(uint64_t*)0x7fff001fed70 = v4603;

    // 0x1426d0361: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x3f;
    *(uint8_t*)0x7fff001fecfe = 0xb2;
    *(uint8_t*)0x7fff001fecfd = 0x92;
    *(uint8_t*)0x7fff001fecfc = 0x6c;
    *(uint8_t*)0x7fff001fecfb = 0xe5;
    *(uint8_t*)0x7fff001fecfa = 0xd5;
    *(uint8_t*)0x7fff001fecf9 = 0x37;
    *(uint64_t*)0x7fff001fecf8 = v4680;

    // 0x1426d0420: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t478;
    *(uint8_t*)0x7fff001fedee = t479;
    *(uint8_t*)0x7fff001feded = t480;
    *(uint8_t*)0x7fff001fedec = t481;
    *(uint8_t*)0x7fff001fedeb = t482;
    *(uint8_t*)0x7fff001fedea = t483;
    *(uint8_t*)0x7fff001fede9 = t484;
    *(uint64_t*)0x7fff001fede8 = v4699;

    // 0x1426d0462: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4979;

    // 0x1426d0497: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x9e;
    *(uint8_t*)0x7fff001fedc6 = 0x10;
    *(uint8_t*)0x7fff001fedc5 = 0xc3;
    *(uint8_t*)0x7fff001fedc4 = 0xdc;
    *(uint8_t*)0x7fff001fedc3 = 0x2;
    *(uint8_t*)0x7fff001fedc2 = 0xcd;
    *(uint8_t*)0x7fff001fedc1 = 0xef;
    *(uint64_t*)0x7fff001fedc0 = v5048;

    // 0x1426d049f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
    *(uint64_t*)0x7fff001fee20 = v5061;

    // 0x1426d04a7: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t492;
    *(uint8_t*)0x7fff001fedae = t493;
    *(uint8_t*)0x7fff001fedad = t494;
    *(uint8_t*)0x7fff001fedac = t495;
    *(uint8_t*)0x7fff001fedab = t496;
    *(uint8_t*)0x7fff001fedaa = t497;
    *(uint8_t*)0x7fff001feda9 = t498;
    *(uint64_t*)0x7fff001feda8 = v5074;

    // 0x1426d04bc: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t499;
    *(uint8_t*)0x7fff001fed8e = t500;
    *(uint8_t*)0x7fff001fed8d = t501;
    *(uint8_t*)0x7fff001fed8c = t502;
    *(uint8_t*)0x7fff001fed8b = t503;
    *(uint8_t*)0x7fff001fed8a = t504;
    *(uint8_t*)0x7fff001fed89 = t505;
    *(uint64_t*)0x7fff001fed88 = v5089;

    // 0x1426d04ca: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t506;
    *(uint8_t*)0x7fff001fed86 = t507;
    *(uint8_t*)0x7fff001fed85 = t508;
    *(uint8_t*)0x7fff001fed84 = t509;
    *(uint8_t*)0x7fff001fed83 = t510;
    *(uint8_t*)0x7fff001fed82 = t511;
    *(uint8_t*)0x7fff001fed81 = t512;
    *(uint64_t*)0x7fff001fed80 = v5102;

    // 0x1426d04d8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t513;
    *(uint8_t*)0x7fff001fed7e = t514;
    *(uint8_t*)0x7fff001fed7d = t515;
    *(uint8_t*)0x7fff001fed7c = t516;
    *(uint8_t*)0x7fff001fed7b = t517;
    *(uint8_t*)0x7fff001fed7a = t518;
    *(uint8_t*)0x7fff001fed79 = t519;
    *(uint64_t*)0x7fff001fed78 = v5115;

    // 0x1426d04ed: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x1d;
    *(uint8_t*)0x7fff001ff00e = 0xf3;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0xd7;
    *(uint8_t*)0x7fff001ff00b = 0xad;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0xa0;
    *(uint64_t*)0x7fff001ff008 = v4971;

    // 0x1426d0507: cmp rbx, rax
    *(bytes<0>*)<sym> = t520;

    // 0x1426d0535: and r10d, esi
    *(bytes<0>*)<sym> = t521;

    // 0x1426d053b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t522;
    *(uint8_t*)0x7fff001fedce = t523;
    *(uint8_t*)0x7fff001fedcd = t524;
    *(uint8_t*)0x7fff001fedcc = t525;
    *(uint8_t*)0x7fff001fedcb = t526;
    *(uint8_t*)0x7fff001fedca = t527;
    *(uint8_t*)0x7fff001fedc9 = t528;
    *(uint64_t*)0x7fff001fedc8 = v5223;

    // 0x1426d0614: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5483;

    // 0x1426d063b: and eax, edi
    *(bytes<0>*)<sym> = t529;

    // 0x1426d0640: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t530;
    *(uint8_t*)0x7fff001fedde = t531;
    *(uint8_t*)0x7fff001feddd = t532;
    *(uint8_t*)0x7fff001feddc = t533;
    *(uint8_t*)0x7fff001feddb = t534;
    *(uint8_t*)0x7fff001fedda = t535;
    *(uint8_t*)0x7fff001fedd9 = t536;
    *(uint64_t*)0x7fff001fedd8 = v5531;

    // 0x1426d0673: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t537;
    *(uint8_t*)0x7fff001fed0e = t538;
    *(uint8_t*)0x7fff001fed0d = t539;
    *(uint8_t*)0x7fff001fed0c = t540;
    *(uint8_t*)0x7fff001fed0b = t541;
    *(uint8_t*)0x7fff001fed0a = t542;
    *(uint8_t*)0x7fff001fed09 = t543;
    *(uint64_t*)0x7fff001fed08 = v5602;

    // 0x1426d075b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5870;

    // 0x1426d0769: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xee;
    *(uint8_t*)0x7fff001fed9e = 0xbd;
    *(uint8_t*)0x7fff001fed9d = 0xf7;
    *(uint8_t*)0x7fff001fed9c = 0x13;
    *(uint64_t*)0x7fff001fed98 = v5887;

    // 0x1426d07b1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xf4;
    *(uint8_t*)0x7fff001feda6 = 0x62;
    *(uint8_t*)0x7fff001feda5 = 0xa6;
    *(uint8_t*)0x7fff001feda4 = 0xdb;
    *(uint64_t*)0x7fff001feda0 = v5974;

    // 0x1426d07c8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5998;

    // 0x1426d091b: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6396;

    // 0x1426d098a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6467;

    // 0x1426d0991: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t544;
    *(uint8_t*)0x7fff001fed1e = t545;
    *(uint8_t*)0x7fff001fed1d = t546;
    *(uint8_t*)0x7fff001fed1c = t547;
    *(uint8_t*)0x7fff001fed1b = t548;
    *(uint8_t*)0x7fff001fed1a = t549;
    *(uint8_t*)0x7fff001fed19 = t550;
    *(uint64_t*)0x7fff001fed18 = v6575;

    // 0x1426d09c9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t551;
    *(uint8_t*)0x7fff001fedb6 = t552;
    *(uint8_t*)0x7fff001fedb5 = t553;
    *(uint8_t*)0x7fff001fedb4 = t554;
    *(uint8_t*)0x7fff001fedb3 = t555;
    *(uint8_t*)0x7fff001fedb2 = t556;
    *(uint8_t*)0x7fff001fedb1 = t557;
    *(uint64_t*)0x7fff001fedb0 = v6634;

    // 0x1426d09d4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t558;
    *(uint8_t*)0x7fff001fee26 = t559;
    *(uint8_t*)0x7fff001fee25 = t560;
    *(uint8_t*)0x7fff001fee24 = t561;
    *(uint8_t*)0x7fff001fee23 = t562;
    *(uint8_t*)0x7fff001fee22 = t563;
    *(uint8_t*)0x7fff001fee21 = t564;
    *(uint64_t*)0x7fff001fee20 = v6656;

    // 0x1426d09ed: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6695;

    // 0x1426d09fb: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6717;

    // 0x1426d0a09: mov eax, edi
    *(bytes<0>*)<sym> = t565;

    // 0x1426d0a0b: and eax, 0x862442
    *(bytes<0>*)<sym> = t566;

    // 0x1426d0a10: add eax, eax
    *(bytes<0>*)<sym> = t567;

    // 0x1426d0a17: lea r14d, [rdi + rcx]
    *(bytes<0>*)<sym> = t568;

    // 0x1426d0a21: and r14d, r12d
    *(bytes<0>*)<sym> = t569;

    // 0x1426d0a24: neg eax
    *(bytes<0>*)<sym> = t570;

    // 0x1426d0a26: lea r13d, [rdi + rax]
    *(bytes<0>*)<sym> = t571;

    // 0x1426d0a2a: add r13d, 0x1862442
    *(bytes<0>*)<sym> = t572;

    // 0x1426d0a31: and r13d, r12d
    *(bytes<0>*)<sym> = t573;

    // 0x1426d0a42: and r8d, 0x19252d7
    *(bytes<0>*)<sym> = t574;

    // 0x1426d0a4c: cmp r14d, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x1426d0a55: cmp r13d, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x1426d0a5b: add r9d, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x1426d0a63: lea ecx, [r9 + rsi]
    *(bytes<0>*)<sym> = t578;

    // 0x1426d0a6a: and r15d, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x1426d0a6d: sub ecx, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x1426d0a70: sub ecx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1426d0a74: and edx, r12d
    *(bytes<0>*)<sym> = t582;

    // 0x1426d0a8c: and r14d, 0x24d4
    *(bytes<0>*)<sym> = t583;

    // 0x1426d0a95: cmp r15d, esi
    *(bytes<0>*)<sym> = t584;

    // 0x1426d0a9e: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t585;

    // 0x1426d0aa9: and r12d, r10d
    *(bytes<0>*)<sym> = t586;

    // 0x1426d0aac: or r12d, eax
    *(bytes<0>*)<sym> = t587;

    // 0x1426d0aaf: add r8d, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x1426d0ab2: neg r8d
    *(bytes<0>*)<sym> = t589;

    // 0x1426d0ab7: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t590;

    // 0x1426d0ac1: and eax, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x1426d0ac5: cmp edx, r15d
    *(bytes<0>*)<sym> = t592;

    // 0x1426d0acc: or esi, eax
    *(bytes<0>*)<sym> = t593;

    // 0x1426d0ace: or esi, r14d
    *(bytes<0>*)<sym> = t594;

    // 0x1426d0ad1: add r12d, r13d
    *(bytes<0>*)<sym> = t595;

    // 0x1426d0ad4: sub r12d, esi
    *(bytes<0>*)<sym> = t596;

    // 0x1426d0ae4: add r12d, 0x326a
    *(bytes<0>*)<sym> = t597;

    // 0x1426d0b10: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t598;
    *(uint8_t*)0x7fff001fed26 = t599;
    *(uint8_t*)0x7fff001fed25 = t600;
    *(uint8_t*)0x7fff001fed24 = t601;
    *(uint8_t*)0x7fff001fed23 = t602;
    *(uint8_t*)0x7fff001fed22 = t603;
    *(uint8_t*)0x7fff001fed21 = t604;
    *(uint64_t*)0x7fff001fed20 = v7161;

    // 0x1426d0b1c: mov edx, edi
    *(bytes<0>*)<sym> = t565;

    // 0x1426d0b1e: and edx, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x1426d0b2d: mov eax, r15d
    *(bytes<0>*)<sym> = t606;

    // 0x1426d0b30: or eax, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x1426d0b33: lea esi, [rdi - 1]
    *(bytes<0>*)<sym> = t608;

    // 0x1426d0b39: and esi, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x1426d0b3e: cmp esi, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x1426d0b46: cmp edx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x1426d0b4b: add r15d, r12d
    *(bytes<0>*)<sym> = t612;

    // 0x1426d0b4e: lea r14d, [r15 + r9]
    *(bytes<0>*)<sym> = t613;

    // 0x1426d0b55: sub r14d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x1426d0b58: sub r14d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x1426d0b62: mov r8d, r10d
    *(bytes<0>*)<sym> = t616;

    // 0x1426d0b65: and r8d, 0x7fffff
    *(bytes<0>*)<sym> = t617;

    // 0x1426d0b74: and r11d, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1426d0b7a: and esi, edx
    *(bytes<0>*)<sym> = t619;

    // 0x1426d0b7f: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t620;
    *(uint8_t*)0x7fff001fed2e = t621;
    *(uint8_t*)0x7fff001fed2d = t622;
    *(uint8_t*)0x7fff001fed2c = t623;
    *(uint8_t*)0x7fff001fed2b = t624;
    *(uint8_t*)0x7fff001fed2a = t625;
    *(uint8_t*)0x7fff001fed29 = t626;
    *(uint64_t*)0x7fff001fed28 = v7334;

    // 0x1426d0b88: cmp r11d, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x1426d0b8e: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t628;

    // 0x1426d0b9e: and esi, r12d
    *(bytes<0>*)<sym> = t629;

    // 0x1426d0ba1: or esi, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1426d0ba8: cmp edi, r11d
    *(bytes<0>*)<sym> = t631;

    // 0x1426d0bae: add eax, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x1426d0bb0: neg eax
    *(bytes<0>*)<sym> = t633;

    // 0x1426d0bb4: test eax, 0x7fe001
    *(bytes<0>*)<sym> = t634;

    // 0x1426d0bbd: and esi, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x1426d0bbf: or esi, edx
    *(bytes<0>*)<sym> = t636;

    // 0x1426d0bc4: sub eax, esi
    *(bytes<0>*)<sym> = t637;

    // 0x1426d0bc6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t638;
    *(uint8_t*)0x7fff001fed36 = t639;
    *(uint8_t*)0x7fff001fed35 = t640;
    *(uint8_t*)0x7fff001fed34 = t641;
    *(uint8_t*)0x7fff001fed33 = t642;
    *(uint8_t*)0x7fff001fed32 = t643;
    *(uint8_t*)0x7fff001fed31 = t644;
    *(uint64_t*)0x7fff001fed30 = v7470;

    // 0x1426d0c01: mov ecx, r9d
    *(bytes<0>*)<sym> = t645;

    // 0x1426d0c1c: movzx edx, sil
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x1426d0c3e: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t648;
    *(uint8_t*)0x7fff001fed96 = t649;
    *(uint8_t*)0x7fff001fed95 = t650;
    *(uint8_t*)0x7fff001fed94 = t651;
    *(uint8_t*)0x7fff001fed93 = t652;
    *(uint8_t*)0x7fff001fed92 = t653;
    *(uint8_t*)0x7fff001fed91 = t654;
    *(uint64_t*)0x7fff001fed90 = v7609;

    // 0x1426d0c94: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t655;
    *(uint8_t*)0x7fff001fede6 = t656;
    *(uint8_t*)0x7fff001fede5 = t657;
    *(uint8_t*)0x7fff001fede4 = t658;
    *(uint8_t*)0x7fff001fede3 = t659;
    *(uint8_t*)0x7fff001fede2 = t660;
    *(uint8_t*)0x7fff001fede1 = t661;
    *(uint64_t*)0x7fff001fede0 = v7723;

    // 0x1426d0cb4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t662;
    *(uint8_t*)0x7fff001fed8e = t663;
    *(uint8_t*)0x7fff001fed8d = t664;
    *(uint8_t*)0x7fff001fed8c = t665;
    *(uint8_t*)0x7fff001fed8b = t666;
    *(uint8_t*)0x7fff001fed8a = t667;
    *(uint8_t*)0x7fff001fed89 = t668;
    *(uint64_t*)0x7fff001fed88 = v7754;

    // 0x1426d0d46: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0xff;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v7873;

    // 0x1426d0d63: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t669;
    *(uint8_t*)0x7fff001fedee = t670;
    *(uint8_t*)0x7fff001feded = t671;
    *(uint8_t*)0x7fff001fedec = t672;
    *(uint8_t*)0x7fff001fedeb = t673;
    *(uint8_t*)0x7fff001fedea = t674;
    *(uint8_t*)0x7fff001fede9 = t675;
    *(uint64_t*)0x7fff001fede8 = v7904;

    // 0x1426d0d8b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t676;
    *(uint8_t*)0x7fff001fed66 = t677;
    *(uint8_t*)0x7fff001fed65 = t678;
    *(uint8_t*)0x7fff001fed64 = t679;
    *(uint8_t*)0x7fff001fed63 = t680;
    *(uint8_t*)0x7fff001fed62 = t681;
    *(uint8_t*)0x7fff001fed61 = t682;
    *(uint64_t*)0x7fff001fed60 = v7969;

    // 0x1426d0d95: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v7826;

    // 0x1426d0dbf: mov eax, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x1426d0dc1: and eax, 0x3ff800
    *(bytes<0>*)<sym> = t684;

    // 0x1426d0dcc: mov ecx, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x1426d0dce: and ecx, r10d
    *(bytes<0>*)<sym> = t685;

    // 0x1426d0dd1: lea r9d, [rcx + rcx*2]
    *(bytes<0>*)<sym> = t686;

    // 0x1426d0dd5: shr eax, 0xb
    *(bytes<0>*)<sym> = t687;

    // 0x1426d0dd8: lea r12d, [rax + rax*2]
    *(bytes<0>*)<sym> = t688;

    // 0x1426d0ddf: shl edx, 0xb
    *(bytes<0>*)<sym> = t689;

    // 0x1426d0de2: add edx, r9d
    *(bytes<0>*)<sym> = t690;

    // 0x1426d0ded: and r13d, eax
    *(bytes<0>*)<sym> = t691;

    // 0x1426d0df2: and esi, r10d
    *(bytes<0>*)<sym> = t692;

    // 0x1426d0df5: shl esi, 4
    *(bytes<0>*)<sym> = t693;

    // 0x1426d0df8: shl edx, 4
    *(bytes<0>*)<sym> = t694;

    // 0x1426d0e00: and edx, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x1426d0e08: or edx, esi
    *(bytes<0>*)<sym> = t696;

    // 0x1426d0e0d: shr edi, 0x12
    *(bytes<0>*)<sym> = t697;

    // 0x1426d0e10: shr r12d, 0xb
    *(bytes<0>*)<sym> = t698;

    // 0x1426d0e17: shr ecx, 0x16
    *(bytes<0>*)<sym> = t699;

    // 0x1426d0e1a: and ecx, 1
    *(bytes<0>*)<sym> = t700;

    // 0x1426d0e1d: lea ebx, [rcx + r14*2]
    *(bytes<0>*)<sym> = t701;

    // 0x1426d0e21: and ebx, r10d
    *(bytes<0>*)<sym> = t702;

    // 0x1426d0e24: lea ecx, [rbx + rbx*2]
    *(bytes<0>*)<sym> = t703;

    // 0x1426d0e27: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t704;
    *(uint8_t*)0x7fff001fed9a = t705;
    *(uint8_t*)0x7fff001fed99 = t706;
    *(uint32_t*)0x7fff001fed98 = v8220;

    // 0x1426d0e2d: shr r14d, 0xa
    *(bytes<0>*)<sym> = t707;

    // 0x1426d0e31: and r14d, r10d
    *(bytes<0>*)<sym> = t708;

    // 0x1426d0e34: lea ebx, [r14 + r14*2]
    *(bytes<0>*)<sym> = t709;

    // 0x1426d0e38: mov dword ptr [rbp - 0x1c], ebx
    *(uint8_t*)0x7fff001fee17 = t710;
    *(uint8_t*)0x7fff001fee16 = t711;
    *(uint8_t*)0x7fff001fee15 = t712;
    *(uint8_t*)0x7fff001fee14 = t713;
    *(uint32_t*)0x7fff001fee14 = v8246;

    // 0x1426d0e3b: shl ebx, 0xb
    *(bytes<0>*)<sym> = t714;

    // 0x1426d0e3e: add ebx, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x1426d0e42: and ecx, eax
    *(bytes<0>*)<sym> = t716;

    // 0x1426d0e44: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t717;
    *(uint8_t*)0x7fff001feda2 = t718;
    *(uint8_t*)0x7fff001feda1 = t719;
    *(uint32_t*)0x7fff001feda0 = v8275;

    // 0x1426d0e4a: cmp r13d, r9d
    *(bytes<0>*)<sym> = t720;

    // 0x1426d0e4d: adc ebx, r12d
    *(bytes<0>*)<sym> = t721;

    // 0x1426d0e52: and ecx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x1426d0e54: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = t723;
    *(uint8_t*)0x7fff001fedaa = t724;
    *(uint8_t*)0x7fff001feda9 = t725;
    *(uint32_t*)0x7fff001feda8 = v8309;

    // 0x1426d0e5d: and r9d, r10d
    *(bytes<0>*)<sym> = t726;

    // 0x1426d0e60: shl r9d, 4
    *(bytes<0>*)<sym> = t727;

    // 0x1426d0e64: shl ebx, 4
    *(bytes<0>*)<sym> = t728;

    // 0x1426d0e67: and ebx, r15d
    *(bytes<0>*)<sym> = t729;

    // 0x1426d0e6a: or ebx, r9d
    *(bytes<0>*)<sym> = t730;

    // 0x1426d0e6d: or edi, ebx
    *(bytes<0>*)<sym> = t731;

    // 0x1426d0e6f: cmp edx, esi
    *(bytes<0>*)<sym> = t732;

    // 0x1426d0e71: adc edi, 0
    *(bytes<0>*)<sym> = t733;

    // 0x1426d0e74: and eax, edi
    *(bytes<0>*)<sym> = t734;

    // 0x1426d0e76: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t735;
    *(uint8_t*)0x7fff001fedb2 = t736;
    *(uint8_t*)0x7fff001fedb1 = t737;
    *(uint32_t*)0x7fff001fedb0 = v8391;

    // 0x1426d0e79: shl edi, 0x16
    *(bytes<0>*)<sym> = t738;

    // 0x1426d0e7c: or edi, edx
    *(bytes<0>*)<sym> = t739;

    // 0x1426d0e81: and r12d, 0x7ffff0
    *(bytes<0>*)<sym> = t740;

    // 0x1426d0e8f: add eax, 0x18d524
    *(bytes<0>*)<sym> = t741;

    // 0x1426d0e9a: and eax, r15d
    *(bytes<0>*)<sym> = t742;

    // 0x1426d0e9d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t743;
    *(uint8_t*)0x7fff001fee26 = t744;
    *(uint8_t*)0x7fff001fee25 = t745;
    *(uint8_t*)0x7fff001fee24 = t746;
    *(uint8_t*)0x7fff001fee23 = t747;
    *(uint8_t*)0x7fff001fee22 = t748;
    *(uint8_t*)0x7fff001fee21 = t749;
    *(uint64_t*)0x7fff001fee20 = v8448;

    // 0x1426d0ec7: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0ecc: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1426d0edb: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0ee2: mov dword ptr [rbp - 0xb8], r15d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1426d0ef7: add edi, edx
    *(bytes<0>*)<sym> = t750;

    // 0x1426d0f02: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xff8db6be;

    // 0x1426d0f09: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8634;

    // 0x1426d0f18: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1426d0f24: cmp r15d, 0x268be2
    *(bytes<0>*)<sym> = t751;

    // 0x1426d0f2e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8682;

    // 0x1426d0f32: and edi, eax
    *(bytes<0>*)<sym> = t752;

    // 0x1426d0f36: cmp r12d, edi
    *(bytes<0>*)<sym> = t753;

    // 0x1426d0f3c: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = t754;
    *(uint32_t*)0x7fff001fee2c = t755;

    // 0x1426d0f46: shr eax, 1
    *(bytes<0>*)<sym> = t756;

    // 0x1426d0f52: shr ecx, 0x12
    *(bytes<0>*)<sym> = t757;

    // 0x1426d0f57: cmp ebx, r11d
    *(bytes<0>*)<sym> = t758;

    // 0x1426d0f5e: cmp ebx, r9d
    *(bytes<0>*)<sym> = t759;

    // 0x1426d0f61: adc esi, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x1426d0f66: shr ecx, 0xb
    *(bytes<0>*)<sym> = t761;

    // 0x1426d0f71: cmp dword ptr [rbp - 0x98], ebx
    *(bytes<0>*)<sym> = t762;

    // 0x1426d0f7b: cmp r12d, ebx
    *(bytes<0>*)<sym> = t763;

    // 0x1426d0f7e: adc edi, ecx
    *(bytes<0>*)<sym> = t764;

    // 0x1426d0f87: shr ecx, 0x15
    *(bytes<0>*)<sym> = t765;

    // 0x1426d0f91: lea ecx, [rcx + r11*4]
    *(bytes<0>*)<sym> = t766;

    // 0x1426d0f95: and ecx, r10d
    *(bytes<0>*)<sym> = t767;

    // 0x1426d0f98: lea ebx, [rcx + rcx*2]
    *(bytes<0>*)<sym> = t768;

    // 0x1426d0f9b: shr r11d, 9
    *(bytes<0>*)<sym> = t769;

    // 0x1426d0f9f: and r11d, 0x1ff
    *(bytes<0>*)<sym> = t770;

    // 0x1426d0fa6: lea ecx, [r11 + r11*2]
    *(bytes<0>*)<sym> = t771;

    // 0x1426d0faa: shl ecx, 0xb
    *(bytes<0>*)<sym> = t772;

    // 0x1426d0fad: add ecx, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x1426d0faf: add ecx, edi
    *(bytes<0>*)<sym> = t774;

    // 0x1426d0fb1: and r10d, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x1426d0fb4: shl ecx, 4
    *(bytes<0>*)<sym> = t776;

    // 0x1426d0fbc: and ecx, edi
    *(bytes<0>*)<sym> = t777;

    // 0x1426d0fbe: shl r10d, 4
    *(bytes<0>*)<sym> = t778;

    // 0x1426d0fc2: add ecx, r10d
    *(bytes<0>*)<sym> = t779;

    // 0x1426d0fc5: add ecx, esi
    *(bytes<0>*)<sym> = t780;

    // 0x1426d0fc9: shl ecx, 0x15
    *(bytes<0>*)<sym> = t781;

    // 0x1426d0fcc: or ecx, eax
    *(bytes<0>*)<sym> = t782;

    // 0x1426d0fce: add edx, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t755;

    // 0x1426d0fd3: add edx, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x1426d0fd9: lea eax, [r9 + rdx]
    *(bytes<0>*)<sym> = t784;

    // 0x1426d0fdd: add eax, 0x1e45b0
    *(bytes<0>*)<sym> = t785;

    // 0x1426d0feb: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t786;
    *(uint8_t*)0x7fff001fee26 = t787;
    *(uint8_t*)0x7fff001fee25 = t788;
    *(uint8_t*)0x7fff001fee24 = t789;
    *(uint8_t*)0x7fff001fee23 = t790;
    *(uint8_t*)0x7fff001fee22 = t791;
    *(uint8_t*)0x7fff001fee21 = t792;
    *(uint64_t*)0x7fff001fee20 = v9015;

    // 0x1426d0fef: and edi, 0x3ffffc
    *(bytes<0>*)<sym> = t793;

    // 0x1426d0ffa: and ebx, eax
    *(bytes<0>*)<sym> = t794;

    // 0x1426d0ffc: and ecx, eax
    *(bytes<0>*)<sym> = t795;

    // 0x1426d0ffe: lea r15d, [rdx + r9]
    *(bytes<0>*)<sym> = t796;

    // 0x1426d1002: and r15d, eax
    *(bytes<0>*)<sym> = t797;

    // 0x1426d1005: and esi, eax
    *(bytes<0>*)<sym> = t798;

    // 0x1426d1021: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9098;

    // 0x1426d1027: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d1046: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d1058: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d106e: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d1088: cmp dword ptr [rbp - 0xc0], r13d
    *(bytes<0>*)<sym> = 0xffa87039;

    // 0x1426d109a: shr edi, 2
    *(bytes<0>*)<sym> = t799;

    // 0x1426d109f: cmp ebx, r13d
    *(bytes<0>*)<sym> = t800;

    // 0x1426d10a5: and eax, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t801;

    // 0x1426d10a8: add edx, r11d
    *(bytes<0>*)<sym> = t802;

    // 0x1426d10b0: and edx, ebx
    *(bytes<0>*)<sym> = t803;

    // 0x1426d10b4: cmp ecx, edx
    *(bytes<0>*)<sym> = t804;

    // 0x1426d10ce: mov qword ptr [r14 + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = 0x3f;
    *(uint8_t*)0x7fff001fed4e = 0xb2;
    *(uint8_t*)0x7fff001fed4d = 0x92;
    *(uint8_t*)0x7fff001fed4c = 0x6c;
    *(uint8_t*)0x7fff001fed4b = 0xe5;
    *(uint8_t*)0x7fff001fed4a = 0xd5;
    *(uint8_t*)0x7fff001fed49 = 0x37;
    *(uint64_t*)0x7fff001fed48 = v9357;

    // 0x1426d10d2: or ebx, eax
    *(bytes<0>*)<sym> = t805;

    // 0x1426d10d6: cmp esi, 0x75d577
    *(bytes<0>*)<sym> = t806;

    // 0x1426d10e1: cmp r15d, r13d
    *(bytes<0>*)<sym> = t807;

    // 0x1426d10f2: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t808;
    *(uint8_t*)0x7fff001fee46 = t809;
    *(uint8_t*)0x7fff001fee45 = t810;
    *(uint8_t*)0x7fff001fee44 = t811;
    *(uint8_t*)0x7fff001fee43 = t812;
    *(uint8_t*)0x7fff001fee42 = t813;
    *(uint8_t*)0x7fff001fee41 = t814;
    *(uint64_t*)0x7fff001fee40 = v9414;

    // 0x1426d10fc: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t815;
    *(uint8_t*)0x7fff001fee4e = t816;
    *(uint8_t*)0x7fff001fee4d = t817;
    *(uint8_t*)0x7fff001fee4c = t818;
    *(uint8_t*)0x7fff001fee4b = t819;
    *(uint8_t*)0x7fff001fee4a = t820;
    *(uint8_t*)0x7fff001fee49 = t821;
    *(uint64_t*)0x7fff001fee48 = v9427;

    // 0x1426d1107: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t822;
    *(uint8_t*)0x7fff001fee96 = t823;
    *(uint8_t*)0x7fff001fee95 = t824;
    *(uint8_t*)0x7fff001fee94 = t825;
    *(uint8_t*)0x7fff001fee93 = t826;
    *(uint8_t*)0x7fff001fee92 = t827;
    *(uint8_t*)0x7fff001fee91 = t828;
    *(uint64_t*)0x7fff001fee90 = v9440;

    // 0x1426d110f: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t829;
    *(uint8_t*)0x7fff001fef36 = t830;
    *(uint8_t*)0x7fff001fef35 = t831;
    *(uint8_t*)0x7fff001fef34 = t832;
    *(uint8_t*)0x7fff001fef33 = t833;
    *(uint8_t*)0x7fff001fef32 = t834;
    *(uint8_t*)0x7fff001fef31 = t835;
    *(uint64_t*)0x7fff001fef30 = v9453;

    // 0x1426d111d: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t836;
    *(uint8_t*)0x7fff001fef66 = t837;
    *(uint8_t*)0x7fff001fef65 = t838;
    *(uint8_t*)0x7fff001fef64 = t839;
    *(uint8_t*)0x7fff001fef63 = t840;
    *(uint8_t*)0x7fff001fef62 = t841;
    *(uint8_t*)0x7fff001fef61 = t842;
    *(uint64_t*)0x7fff001fef60 = v9466;

    // 0x1426d1128: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0xff;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0xff;
    *(uint8_t*)0x7fff001fef92 = 0xff;
    *(uint8_t*)0x7fff001fef91 = 0xff;
    *(uint64_t*)0x7fff001fef90 = v9479;

    // 0x1426d1133: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t843;
    *(uint8_t*)0x7fff001fef9e = t844;
    *(uint8_t*)0x7fff001fef9d = t845;
    *(uint8_t*)0x7fff001fef9c = t846;
    *(uint8_t*)0x7fff001fef9b = t847;
    *(uint8_t*)0x7fff001fef9a = t848;
    *(uint8_t*)0x7fff001fef99 = t849;
    *(uint64_t*)0x7fff001fef98 = v9492;

    // 0x1426d1141: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t850;
    *(uint8_t*)0x7fff001fefb6 = t851;
    *(uint8_t*)0x7fff001fefb5 = t852;
    *(uint8_t*)0x7fff001fefb4 = t853;
    *(uint8_t*)0x7fff001fefb3 = t854;
    *(uint8_t*)0x7fff001fefb2 = t855;
    *(uint8_t*)0x7fff001fefb1 = t856;
    *(uint64_t*)0x7fff001fefb0 = v9505;

    // 0x1426d114b: and ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t857;

    // 0x1426d114e: or ecx, eax
    *(bytes<0>*)<sym> = t858;

    // 0x1426d1160: add edi, ebx
    *(bytes<0>*)<sym> = t859;

    // 0x1426d1162: lea eax, [rcx + rdi]
    *(bytes<0>*)<sym> = t860;

    // 0x1426d1165: add eax, 0xd149
    *(bytes<0>*)<sym> = t861;

    // 0x1426d1182: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t862;
    *(uint8_t*)0x7fff001fefde = t863;
    *(uint8_t*)0x7fff001fefdd = t864;
    *(uint8_t*)0x7fff001fefdc = t865;
    *(uint8_t*)0x7fff001fefdb = t866;
    *(uint8_t*)0x7fff001fefda = t867;
    *(uint8_t*)0x7fff001fefd9 = t868;
    *(uint64_t*)0x7fff001fefd8 = v9615;

    // 0x1426d11c3: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t869;
    *(uint8_t*)0x7fff001fefe6 = t870;
    *(uint8_t*)0x7fff001fefe5 = t871;
    *(uint8_t*)0x7fff001fefe4 = t872;
    *(uint8_t*)0x7fff001fefe3 = t873;
    *(uint8_t*)0x7fff001fefe2 = t874;
    *(uint8_t*)0x7fff001fefe1 = t875;
    *(uint64_t*)0x7fff001fefe0 = v9681;

    // 0x1403c4d88: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1403c4d8d;

    // 0x1403c4d95: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1403c4d99;

    // 0x1df3ced7ad02a005: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t876;
    *(uint8_t*)0x1df3ced7ad02a005 = t876;

    // 0x1df3ced7ad02a007: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t877;
    *(uint8_t*)0x1df3ced7ad02a005 = t877;

    // 0x1df3ced7ad02a009: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t878;
    *(uint8_t*)0x1df3ced7ad02a005 = t878;

    // 0x1df3ced7ad02a00b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t879;
    *(uint8_t*)0x1df3ced7ad02a005 = t879;

    // 0x1df3ced7ad02a00d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t880;
    *(uint8_t*)0x1df3ced7ad02a005 = t880;

    // 0x1df3ced7ad02a00f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t881;
    *(uint8_t*)0x1df3ced7ad02a005 = t881;

    // 0x1df3ced7ad02a011: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t882;
    *(uint8_t*)0x1df3ced7ad02a005 = t882;

    // 0x1df3ced7ad02a013: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t883;
    *(uint8_t*)0x1df3ced7ad02a005 = t883;

    // 0x1df3ced7ad02a015: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t884;
    *(uint8_t*)0x1df3ced7ad02a005 = t884;

    // 0x1df3ced7ad02a017: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t885;
    *(uint8_t*)0x1df3ced7ad02a005 = t885;

    // 0x1df3ced7ad02a019: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t886;
    *(uint8_t*)0x1df3ced7ad02a005 = t886;

    // 0x1df3ced7ad02a01b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t887;
    *(uint8_t*)0x1df3ced7ad02a005 = t887;

    // 0x1df3ced7ad02a01d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t888;
    *(uint8_t*)0x1df3ced7ad02a005 = t888;

    // 0x1df3ced7ad02a01f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t889;
    *(uint8_t*)0x1df3ced7ad02a005 = t889;

    // 0x1df3ced7ad02a021: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t890;
    *(uint8_t*)0x1df3ced7ad02a005 = t890;

    // 0x1df3ced7ad02a023: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t891;
    *(uint8_t*)0x1df3ced7ad02a005 = t891;

    // 0x1df3ced7ad02a025: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t892;
    *(uint8_t*)0x1df3ced7ad02a005 = t892;

    // 0x1df3ced7ad02a027: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t893;
    *(uint8_t*)0x1df3ced7ad02a005 = t893;

    // 0x1df3ced7ad02a029: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t894;
    *(uint8_t*)0x1df3ced7ad02a005 = t894;

    // 0x1df3ced7ad02a02b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t895;
    *(uint8_t*)0x1df3ced7ad02a005 = t895;

    // 0x1df3ced7ad02a02d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t896;
    *(uint8_t*)0x1df3ced7ad02a005 = t896;

    // 0x1df3ced7ad02a02f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t897;
    *(uint8_t*)0x1df3ced7ad02a005 = t897;

    // 0x1df3ced7ad02a031: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t898;
    *(uint8_t*)0x1df3ced7ad02a005 = t898;

    // 0x1df3ced7ad02a033: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t899;
    *(uint8_t*)0x1df3ced7ad02a005 = t899;

    // 0x1df3ced7ad02a035: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t900;
    *(uint8_t*)0x1df3ced7ad02a005 = t900;

    // 0x1df3ced7ad02a037: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t901;
    *(uint8_t*)0x1df3ced7ad02a005 = t901;

    // 0x1df3ced7ad02a039: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t902;
    *(uint8_t*)0x1df3ced7ad02a005 = t902;

    // 0x1df3ced7ad02a03b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t903;
    *(uint8_t*)0x1df3ced7ad02a005 = t903;

    // 0x1df3ced7ad02a03d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t904;
    *(uint8_t*)0x1df3ced7ad02a005 = t904;

    // 0x1df3ced7ad02a03f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t905;
    *(uint8_t*)0x1df3ced7ad02a005 = t905;

    // 0x1df3ced7ad02a041: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t906;
    *(uint8_t*)0x1df3ced7ad02a005 = t906;

    // 0x1df3ced7ad02a043: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t907;
    *(uint8_t*)0x1df3ced7ad02a005 = t907;

    // 0x1df3ced7ad02a045: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t908;
    *(uint8_t*)0x1df3ced7ad02a005 = t908;

    // 0x1df3ced7ad02a047: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t909;
    *(uint8_t*)0x1df3ced7ad02a005 = t909;

    // 0x1df3ced7ad02a049: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t910;
    *(uint8_t*)0x1df3ced7ad02a005 = t910;

    // 0x1df3ced7ad02a04b: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t911;
    *(uint8_t*)0x1df3ced7ad02a005 = t911;

    // 0x1df3ced7ad02a04d: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t912;
    *(uint8_t*)0x1df3ced7ad02a005 = t912;

    // 0x1df3ced7ad02a04f: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t913;
    *(uint8_t*)0x1df3ced7ad02a005 = t913;

    // 0x1df3ced7ad02a051: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t914;
    *(uint8_t*)0x1df3ced7ad02a005 = t914;

    // 0x1df3ced7ad02a053: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t915;
    *(uint8_t*)0x1df3ced7ad02a005 = t915;

    // 0x1df3ced7ad02a055: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t916;
    *(uint8_t*)0x1df3ced7ad02a005 = t916;

    // 0x1df3ced7ad02a057: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t917;
    *(uint8_t*)0x1df3ced7ad02a005 = t917;

    // 0x1df3ced7ad02a059: add byte ptr [rax], al
    *(uint8_t*)0x1df3ced7ad02a005 = t918;
    *(uint8_t*)0x1df3ced7ad02a005 = t918;
```
