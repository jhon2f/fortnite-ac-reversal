# Devirtualized pseudocode — chain bdll_1803c4320

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4320` |
| seed | `0x6532e4439a7bd1df` |
| insns_emulated | `4000` |
| expected_insns | `1493` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd590` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1411 |
| raw mem_writes | 6512 |
| stmts after lifting | 3213 |
| constant-only writes before fold | 1617 |
| constant-only writes after fold  | 1617 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 988 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd592
```

## CSE common sub-expressions

```
    t1 = (0x10 + v5391)
    t2 = (v5395 & v5393)
    t3 = (v5419 >> 0x24)
    t4 = zext<?>(v5436)
    t5 = (v5437 << 0x24)
    t6 = (v5445 | v5397)
    t7 = (v5459 - v5452)
    t8 = -((v5391 + zext<?>(v5463)))
    t9 = (v5511 + v5452)
   t10 = ((v5521 + v5391) + zext<?>(v5515))
   t11 = zext<?>(v5533)
   t12 = zext<?>(v5536)
   t13 = (v5544 >> 0x1c)
   t14 = concat(0x0, ((v5562 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v5570)
   t16 = (v5579 << 0x1c)
   t17 = (v5537 | v5581)
   t18 = (v5595 >> 0x38)
   t19 = concat(extract<63:8>(v5571), ((v5620 == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, (((v5562 == 1) ? 0x1 : 0x0) & ((v5620 == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((v5562 == 1) ? 0x1 : 0x0) & ((v5620 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5608)))
   t22 = (v5639 & v5588)
   t23 = zext<?>(v5649)
   t24 = (v5650 << 0x38)
   t25 = (v5641 | v5652)
   t26 = (v5677 - v5452)
   t27 = (v5709 - (v5391 + zext<?>(v5692)))
   t28 = (v5690 - v5507)
   t29 = (v5711 - (v5503 + zext<?>(v5732)))
   t30 = (v5513 + v5750)
   t31 = ((v5523 + v5746) + zext<?>(v5756))
   t32 = (v5770 - v5452)
   t33 = -((v5391 + zext<?>(v5774)))
   t34 = (v5772 - v5507)
   t35 = (v5820 - (v5503 + zext<?>(v5814)))
   t36 = (v5812 - v5750)
   t37 = (v5822 - (v5746 + zext<?>(v5832)))
   t38 = (v5850 + v5754)
   t39 = ((v5846 + v5762) + zext<?>(v5856))
   t40 = (v5894 ^ v5892)
   t41 = (v5896 * v5892)
   t42 = (v5907 >> 0x3c)
   t43 = (v5935 >> 0x6)
   t44 = zext<?>(v5946)
   t45 = (v5939 >> (zext<64>(extract<7:0>(v5909)) & 0x3f))
   t46 = (v5958 ^ v5956)
   t47 = (v5960 * v5956)
   t48 = (v5971 >> 0x3c)
   t49 = (v5980 >> 0x6)
   t50 = zext<?>(v5991)
   t51 = (v5984 >> (zext<64>(extract<7:0>(v5973)) & 0x3f))
   t52 = (v5949 ^ v5903)
   t53 = (v6001 * v5892)
   t54 = (v5994 ^ v5967)
   t55 = (v6012 * v5956)
   t56 = (v6025 ^ v6023)
   t57 = (v6027 * v6023)
   t58 = (v6038 >> 0x3c)
   t59 = (v6047 >> 0x6)
   t60 = zext<?>(v6058)
   t61 = (v6051 >> (zext<64>(extract<7:0>(v6040)) & 0x3f))
   t62 = (v6061 ^ v6034)
   t63 = (v6068 * v6023)
   t64 = (v6008 ^ v6019)
   t65 = (v6097 + v6079)
   t66 = (v6075 ^ v6019)
   t67 = concat(0x0, ((v6129 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v6133)
   t69 = (v6145 ^ v6143)
   t70 = (v6158 * v6143)
   t71 = (v6169 >> 0x3c)
   t72 = (v6178 >> 0x6)
   t73 = zext<?>(v6189)
   t74 = (v6182 >> (zext<64>(extract<7:0>(v6171)) & 0x3f))
   t75 = (v6192 ^ v6165)
   t76 = (v6199 * v6143)
   t77 = (v6206 ^ v6019)
   t78 = concat(0x0, ((v6232 == 1) ? 0x1 : 0x0))
   t79 = (v6245 ^ v6243)
   t80 = (v6247 * v6243)
   t81 = (v6258 >> 0x3c)
   t82 = (v6267 >> 0x6)
   t83 = zext<?>(v6278)
   t84 = (v6271 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
   t85 = (v6281 ^ v6254)
   t86 = (v6288 * v6243)
   t87 = (v6295 ^ v6019)
   t88 = zext<?>(v6306)
   t89 = concat(0x0, ((v6338 == 1) ? 0x1 : 0x0))
   t90 = concat(extract<63:8>(v6134), 0x96)
   t91 = zext<?>(v6377)
   t92 = zext<?>(v6431)
   t93 = zext<?>(v6467)
   t94 = (v6099 * v6468)
   t95 = (v6501 - v6486)
   t96 = zext<?>(v6591)
   t97 = concat(extract<63:8>(v6314), 0x0)
   t98 = zext<?>(v6681)
   t99 = zext<?>(v6788)
  t100 = (v6524 + v6486)
  t101 = (v6818 - v6825)
  t102 = (v6841 + v6833)
  t103 = (v6881 ^ v6877)
  t104 = (v6883 * v6877)
  t105 = (v6894 >> 0x3c)
  t106 = (v6922 >> 0x28)
  t107 = zext<?>(v6933)
  t108 = (v6926 >> (zext<64>(extract<7:0>(v6896)) & 0x3f))
  t109 = (v6966 ^ v6964)
  t110 = (v6970 * v6964)
  t111 = (v6981 >> 0x3c)
  t112 = (v6990 >> 0x28)
  t113 = zext<?>(v7001)
  t114 = (v6994 >> (zext<64>(extract<7:0>(v6983)) & 0x3f))
  t115 = (v6936 ^ v6890)
  t116 = (v7011 * v6877)
  t117 = (v7004 ^ v6977)
  t118 = (v7022 * v6964)
  t119 = (v7059 - v6951)
  t120 = (v7018 ^ v7029)
  t121 = (v7095 ^ v7088)
  t122 = concat(0x0, ((v7109 == 1) ? 0x1 : 0x0))
  t123 = (v7137 ^ v7135)
  t124 = (v7139 * v7135)
  t125 = (v7150 >> 0x3c)
  t126 = (v7159 >> 0x28)
  t127 = zext<?>(v7170)
  t128 = (v7163 >> (zext<64>(extract<7:0>(v7152)) & 0x3f))
  t129 = (v7173 ^ v7146)
  t130 = (v7292 * v7135)
  t131 = (v7299 ^ v7029)
  t132 = (v7310 ^ v7303)
  t133 = concat(0x7fff001fed, ((v7317 == 1) ? 0x1 : 0x0))
  t134 = (v7338 ^ v7336)
  t135 = (v7340 * v7336)
  t136 = (v7351 >> 0x3c)
  t137 = (v7360 >> 0x28)
  t138 = zext<?>(v7371)
  t139 = (v7364 >> (zext<64>(extract<7:0>(v7353)) & 0x3f))
  t140 = (v7374 ^ v7347)
  t141 = (v7381 * v7336)
  t142 = zext<?>(v7392)
  t143 = concat(extract<63:8>(v7393), (((v7109 == 1) ? 0x1 : 0x0) & ((v7317 == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v7393), ((((v7109 == 1) ? 0x1 : 0x0) & ((v7317 == 1) ? 0x1 : 0x0)) & 0x1))
  t145 = (v7388 ^ v7029)
  t146 = (v7416 ^ v7409)
  t147 = concat(0x0, ((v7430 == 1) ? 0x1 : 0x0))
  t148 = (v7454 ^ v7452)
  t149 = (v7456 * v7452)
  t150 = (v7467 >> 0x3c)
  t151 = (v7476 >> 0x28)
  t152 = zext<?>(v7487)
  t153 = (v7480 >> (zext<64>(extract<7:0>(v7469)) & 0x3f))
  t154 = (v7490 ^ v7463)
  t155 = (v7524 * v7452)
  t156 = (v7531 ^ v7029)
  t157 = (v7535 - v7553)
  t158 = (v7555 - v7086)
  t159 = (v7632 + v7576)
  t160 = zext<?>(v7713)
  t161 = zext<?>(v7716)
  t162 = (v7634 * v7717)
  t163 = (v7563 + v7735)
  t164 = (v7750 + v7553)
  t165 = (v7760 - v7752)
  t166 = (v8093 - v6943)
  t167 = (v8095 - v7086)
  t168 = (v8103 - v7735)
  t169 = (v8111 - v7783)
  t170 = (v8127 + v8119)
  t171 = (v7752 + v7182)
  t172 = (v8137 + v7783)
  t173 = (v8153 + v8145)
  t174 = zext<?>(v8221)
  t175 = zext<?>(v8229)
  t176 = concat(extract<63:8>(v7735), 0x0)
  t177 = zext<?>(v8257)
  t178 = zext<?>(v8267)
  t179 = zext<?>(v8277)
  t180 = (v8287 - v8285)
  t181 = zext<?>(v8297)
  t182 = (v8305 * v8289)
  t183 = (v8312 + v8285)
  t184 = (v8346 * v7208)
  t185 = (v8348 - v8339)
  t186 = (v8352 + v8360)
  t187 = (v8362 * v8370)
  t188 = (v8372 + v8339)
  t189 = (v8386 - v8376)
  t190 = (v8401 + v8393)
  t191 = (v7208 - v8376)
  t192 = (v8415 - v8411)
  t193 = (v8423 + v8360)
  t194 = (v8447 - v8376)
  t195 = (v8454 - v8411)
  t196 = (v8478 + v8470)
  t197 = (v8496 - v8376)
  t198 = (v8503 - v8411)
  t199 = (v8519 - v8490)
  t200 = (v8431 - v8527)
  t201 = (v8551 * v8265)
  t202 = (v8535 - v8553)
  t203 = (v8567 + v8559)
  t204 = (v8411 + v8376)
  t205 = (v8577 + v8527)
  t206 = (v8543 - v8553)
  t207 = (v8585 + v8553)
  t208 = (v8593 - v8611)
  t209 = (v8601 + v8611)
  t210 = (v8631 + v8623)
  t211 = (v8664 | v7104)
  t212 = (v8693 - v8695)
  t213 = (v8666 | v7312)
  t214 = concat(extract<63:8>(v8738), ((v8743 == 0) ? 0x1 : 0x0))
  t215 = concat(0x0, (0x36 & ((v8743 == 0) ? 0x1 : 0x0)))
  t216 = zext<?>(v8762)
  t217 = (v8763 | v8718)
  t218 = (v8765 * v8697)
  t219 = (v8772 + v8695)
  t220 = (v8797 - v8799)
  t221 = (v8829 | v8370)
  t222 = (v8843 | v8811)
  t223 = (v8850 | v8557)
  t224 = (v8857 * v8801)
  t225 = (v8864 + v8799)
  t226 = -(v8799)
  t227 = -((v8795 + zext<?>(v8882)))
  t228 = zext<?>(v8898)
  t229 = concat(extract<63:8>(v8899), (((v6338 == 1) ? 0x1 : 0x0) & v6240))
  t230 = zext<?>(v8909)
  t231 = zext<?>(v8912)
  t232 = (v8931 * v8890)
  t233 = (v8913 * v8880)
  t234 = (v8868 + v8937)
  t235 = ((v8949 + v8795) + zext<?>(v8943))
  t236 = -(v8979)
  t237 = -((v8933 + zext<?>(v8983)))
  t238 = (v8999 - v8937)
  t239 = (v9009 - (v8933 + zext<?>(v9003)))
  t240 = (v8941 + v9023)
  t241 = ((v8951 + v9019) + zext<?>(v9029))
  t242 = (v8981 - v9023)
  t243 = (v8991 - (v9019 + zext<?>(v9072)))
  t244 = (v8880 + v9070)
  t245 = ((v8890 + v9078) + zext<?>(v9088))
  t246 = (v9035 + zext<?>(v9123))
  t247 = zext<?>(v9139)
  t248 = concat(extract<63:8>(v9140), (((v7430 == 1) ? 0x1 : 0x0) & ((v7317 == 1) ? 0x1 : 0x0)))
  t249 = concat(extract<63:8>(v9140), ((((v7430 == 1) ? 0x1 : 0x0) & ((v7317 == 1) ? 0x1 : 0x0)) & 0x1))
  t250 = zext<?>(v9166)
  t251 = zext<?>(v9171)
  t252 = zext<?>(v9179)
  t253 = (v9189 + v9070)
  t254 = ((v9199 + v9078) + zext<?>(v9193))
  t255 = (v9201 - zext<?>(v9231))
  t256 = (v9237 * v9187)
  t257 = (v9229 * v9187)
  t258 = (v9121 + v9271)
  t259 = ((v9129 + v9267) + zext<?>(v9277))
  t260 = (v9070 + v5772)
  t261 = ((v9078 + v5793) + zext<?>(v9336))
  t262 = (v9342 - zext<?>(v9369))
  t263 = zext<?>(v9383)
  t264 = (v9367 - v9271)
  t265 = (v9375 - (v9267 + zext<?>(v9388)))
  t266 = zext<?>(v9402)
  t267 = (v9420 + v9275)
  t268 = ((v9416 + v9283) + zext<?>(v9426))
  t269 = zext<?>(v9440)
  t270 = (v9475 | v7717)
  t271 = (v9496 * v9488)
  t272 = (v9486 + v9503)
  t273 = -(v9503)
  t274 = (v9525 + v9507)
  t275 = -(v9550)
  t276 = -(zext<?>(v9554))
  t277 = -(v9548)
  t278 = -(zext<?>(v9589))
  t279 = (v9631 * v9610)
  t280 = (v9629 * v9587)
  t281 = -(v9652)
  t282 = -((v9633 + zext<?>(v9656)))
  t283 = (v9552 - v9637)
  t284 = (v9562 - (v9633 + zext<?>(v9687)))
  t285 = (v9722 + zext<?>(v9705))
  t286 = -(v9755)
  t287 = -((v9747 + zext<?>(v9759)))
  t288 = (v9654 - v9751)
  t289 = (v9664 - (v9747 + zext<?>(v9799)))
  t290 = (v9797 + v9587)
  t291 = ((v9805 + v9610) + zext<?>(v9815))
  t292 = (v9685 + v5531)
  t293 = (v9693 + zext<?>(v9841))
  t294 = (v9839 - v9751)
  t295 = (v9847 - (v9747 + zext<?>(v9868)))
  t296 = (v9874 - zext<?>(v9884))
  t297 = (v9890 * v9898)
  t298 = (v9882 * v9898)
  t299 = (v9916 - zext<?>(v9910))
  t300 = (v9908 + v9703)
  t301 = ((v9918 + v9724) + zext<?>(v9939))
  t302 = (v9937 - v9904)
  t303 = (v9945 - (v9900 + zext<?>(v9955)))
  t304 = (v9751 + v5391)
  t305 = (v9747 + zext<?>(v9981))
  t306 = (v9979 + v9637)
  t307 = ((v9987 + v9633) + zext<?>(v10008))
  t308 = (v10014 + zext<?>(v10037))
  t309 = (v10035 + v9904)
  t310 = ((v10043 + v9900) + zext<?>(v10053))
  t311 = (v10051 + v9975)
  t312 = ((v10059 + v9971) + zext<?>(v10069))
  t313 = (v10107 - v10105)
  t314 = (v10117 + v10109)
  t315 = (v10119 * v10127)
  t316 = (v10133 - v10105)
  t317 = (v10135 - v10129)
  t318 = (v10153 + v10151)
  t319 = (v10105 + v7182)
  t320 = (v10163 + v10129)
  t321 = (v10179 + v10171)
  t322 = (v10214 * v10216)
  t323 = (v10222 * v10216)
  t324 = (v10228 + v10224)
  t325 = (v10224 - v10238)
  t326 = (v10250 + v10242)
  t327 = (v10242 - v10260)
  t328 = (v10272 + v10264)
  t329 = (v10274 * v10127)
  t330 = (v10264 - v10282)
  t331 = (v10294 + v10286)
  t332 = (v10286 - v10304)
  t333 = (v10316 + v10308)
  t334 = (v10218 + v4171)
  t335 = (v10330 + v10238)
  t336 = (v10338 + v10260)
  t337 = (v10346 + v10282)
  t338 = (v10354 + v10304)
  t339 = (v10378 + v10370)
  t340 = (v10380 + v8167)
  t341 = zext<?>(v10470)
  t342 = zext<?>(v10481)
  t343 = (v10588 * v10586)
  t344 = (v10594 >> 0x20)
  t345 = (v10603 >> 0x3c)
  t346 = (v10596 >> (zext<64>(extract<7:0>(v10605)) & 0x3f))
  t347 = (v10612 ^ v10590)
  t348 = (v10619 * v10586)
  t349 = (v10626 ^ v10584)
  t350 = (v10637 * v10630)
  t351 = -(v10639)
  t352 = (v10655 * v10630)
  t353 = -(v10657)
  t354 = (v10673 * v10630)
  t355 = -(v10675)
  t356 = (v10691 * v10630)
  t357 = -(v10693)
  t358 = (v10709 * v10630)
  t359 = (v10715 ^ v10584)
  t360 = (v10717 ^ v10711)
  t361 = (v10731 * v10630)
  t362 = (v10737 - v10733)
  t363 = extract<63:56>(v2059)
  t364 = extract<55:48>(v2059)
  t365 = extract<47:40>(v2059)
  t366 = extract<39:32>(v2059)
  t367 = extract<31:24>(v2059)
  t368 = extract<23:16>(v2059)
  t369 = extract<15:8>(v2059)
  t370 = extract<63:56>(v2050)
  t371 = extract<55:48>(v2050)
  t372 = extract<47:40>(v2050)
  t373 = extract<39:32>(v2050)
  t374 = extract<31:24>(v2050)
  t375 = extract<23:16>(v2050)
  t376 = extract<15:8>(v2050)
  t377 = extract<63:56>(v2056)
  t378 = extract<55:48>(v2056)
  t379 = extract<47:40>(v2056)
  t380 = extract<39:32>(v2056)
  t381 = extract<31:24>(v2056)
  t382 = extract<23:16>(v2056)
  t383 = extract<15:8>(v2056)
  t384 = extract<63:56>(v2048)
  t385 = extract<55:48>(v2048)
  t386 = extract<47:40>(v2048)
  t387 = extract<39:32>(v2048)
  t388 = extract<31:24>(v2048)
  t389 = extract<23:16>(v2048)
  t390 = extract<15:8>(v2048)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<63:56>(v2055)
  t399 = extract<55:48>(v2055)
  t400 = extract<47:40>(v2055)
  t401 = extract<39:32>(v2055)
  t402 = extract<31:24>(v2055)
  t403 = extract<23:16>(v2055)
  t404 = extract<15:8>(v2055)
  t405 = extract<63:56>(v2054)
  t406 = extract<55:48>(v2054)
  t407 = extract<47:40>(v2054)
  t408 = extract<39:32>(v2054)
  t409 = extract<31:24>(v2054)
  t410 = extract<23:16>(v2054)
  t411 = extract<15:8>(v2054)
  t412 = extract<63:56>(v2051)
  t413 = extract<55:48>(v2051)
  t414 = extract<47:40>(v2051)
  t415 = extract<39:32>(v2051)
  t416 = extract<31:24>(v2051)
  t417 = extract<23:16>(v2051)
  t418 = extract<15:8>(v2051)
  t419 = extract<63:56>(v2247)
  t420 = extract<55:48>(v2247)
  t421 = extract<47:40>(v2247)
  t422 = extract<39:32>(v2247)
  t423 = extract<31:24>(v2247)
  t424 = extract<23:16>(v2247)
  t425 = extract<15:8>(v2247)
  t426 = extract<63:56>(v2058)
  t427 = extract<55:48>(v2058)
  t428 = extract<47:40>(v2058)
  t429 = extract<39:32>(v2058)
  t430 = extract<31:24>(v2058)
  t431 = extract<23:16>(v2058)
  t432 = extract<15:8>(v2058)
  t433 = extract<63:56>(v2053)
  t434 = extract<55:48>(v2053)
  t435 = extract<47:40>(v2053)
  t436 = extract<39:32>(v2053)
  t437 = extract<31:24>(v2053)
  t438 = extract<23:16>(v2053)
  t439 = extract<15:8>(v2053)
  t440 = extract<63:56>(v2057)
  t441 = extract<55:48>(v2057)
  t442 = extract<47:40>(v2057)
  t443 = extract<39:32>(v2057)
  t444 = extract<31:24>(v2057)
  t445 = extract<23:16>(v2057)
  t446 = extract<15:8>(v2057)
  t447 = (v5397 - 0x10)
  t448 = (extract<31:0>(v5421) + zext<?>(v5430))
  t449 = extract<63:56>(v5461)
  t450 = extract<55:48>(v5461)
  t451 = extract<47:40>(v5461)
  t452 = extract<39:32>(v5461)
  t453 = extract<31:24>(v5461)
  t454 = extract<23:16>(v5461)
  t455 = extract<15:8>(v5461)
  t456 = extract<63:56>(v5482)
  t457 = extract<55:48>(v5482)
  t458 = extract<47:40>(v5482)
  t459 = extract<39:32>(v5482)
  t460 = extract<31:24>(v5482)
  t461 = extract<23:16>(v5482)
  t462 = extract<15:8>(v5482)
  t463 = extract<31:0>((0x10 + v5531))
  t464 = (v5533 & 0xfffffff)
  t465 = (v5536 - 0x10)
  t466 = (extract<31:0>(v5546) + extract<31:0>(v5568))
  t467 = extract<63:56>(v5531)
  t468 = extract<55:48>(v5531)
  t469 = extract<47:40>(v5531)
  t470 = extract<39:32>(v5531)
  t471 = extract<31:24>(v5531)
  t472 = extract<23:16>(v5531)
  t473 = extract<15:8>(v5531)
  t474 = (v5570 & 0xfffffff)
  t475 = ((((v5562 == 1) ? 0x1 : 0x0) & ((v5620 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5608))
  t476 = zext<?>(v5648)
  t477 = extract<63:56>(v5659)
  t478 = extract<55:48>(v5659)
  t479 = extract<47:40>(v5659)
  t480 = extract<39:32>(v5659)
  t481 = extract<31:24>(v5659)
  t482 = extract<23:16>(v5659)
  t483 = extract<15:8>(v5659)
  t484 = extract<63:56>(v5452)
  t485 = extract<55:48>(v5452)
  t486 = extract<47:40>(v5452)
  t487 = extract<39:32>(v5452)
  t488 = extract<31:24>(v5452)
  t489 = extract<23:16>(v5452)
  t490 = extract<15:8>(v5452)
  t491 = extract<63:56>(v5690)
  t492 = extract<55:48>(v5690)
  t493 = extract<47:40>(v5690)
  t494 = extract<39:32>(v5690)
  t495 = extract<31:24>(v5690)
  t496 = extract<23:16>(v5690)
  t497 = extract<15:8>(v5690)
  t498 = extract<63:56>(v5711)
  t499 = extract<55:48>(v5711)
  t500 = extract<47:40>(v5711)
  t501 = extract<39:32>(v5711)
  t502 = extract<31:24>(v5711)
  t503 = extract<23:16>(v5711)
  t504 = extract<15:8>(v5711)
  t505 = extract<63:56>(v5772)
  t506 = extract<55:48>(v5772)
  t507 = extract<47:40>(v5772)
  t508 = extract<39:32>(v5772)
  t509 = extract<31:24>(v5772)
  t510 = extract<23:16>(v5772)
  t511 = extract<15:8>(v5772)
  t512 = extract<63:56>(v5793)
  t513 = extract<55:48>(v5793)
  t514 = extract<47:40>(v5793)
  t515 = extract<39:32>(v5793)
  t516 = extract<31:24>(v5793)
  t517 = extract<23:16>(v5793)
  t518 = extract<15:8>(v5793)
  t519 = extract<63:56>(v5854)
  t520 = extract<55:48>(v5854)
  t521 = extract<47:40>(v5854)
  t522 = extract<39:32>(v5854)
  t523 = extract<31:24>(v5854)
  t524 = extract<23:16>(v5854)
  t525 = extract<15:8>(v5854)
  t526 = extract<63:56>(v5873)
  t527 = extract<55:48>(v5873)
  t528 = extract<47:40>(v5873)
  t529 = extract<39:32>(v5873)
  t530 = extract<31:24>(v5873)
  t531 = extract<23:16>(v5873)
  t532 = extract<15:8>(v5873)
  t533 = extract<31:0>(v5909)
  t534 = extract<31:0>(v5973)
  t535 = extract<31:0>(v6040)
  t536 = extract<63:56>(v6079)
  t537 = extract<55:48>(v6079)
  t538 = extract<47:40>(v6079)
  t539 = extract<39:32>(v6079)
  t540 = extract<31:24>(v6079)
  t541 = extract<23:16>(v6079)
  t542 = extract<15:8>(v6079)
  t543 = (v6107 - v6114)
  t544 = extract<31:0>(v6131)
  t545 = ((v6129 == 1) ? 0x1 : 0x0)
  t546 = extract<63:56>(v5391)
  t547 = extract<55:48>(v5391)
  t548 = extract<47:40>(v5391)
  t549 = extract<39:32>(v5391)
  t550 = extract<31:24>(v5391)
  t551 = extract<23:16>(v5391)
  t552 = extract<15:8>(v5391)
  t553 = extract<31:0>(v6171)
  t554 = (v6210 - v6217)
  t555 = ((v6232 == 1) ? 0x1 : 0x0)
  t556 = extract<31:0>(v6234)
  t557 = extract<31:0>(v6260)
  t558 = (extract<31:0>(v6234) & v6133)
  t559 = extract<31:24>(v6306)
  t560 = extract<23:16>(v6306)
  t561 = extract<15:8>(v6306)
  t562 = (v6299 - v6323)
  t563 = extract<31:0>(v6340)
  t564 = extract<31:0>(v6375)
  t565 = (v6306 & extract<31:0>(v6340))
  t566 = extract<63:56>(v6468)
  t567 = extract<55:48>(v6468)
  t568 = extract<47:40>(v6468)
  t569 = extract<39:32>(v6468)
  t570 = extract<31:24>(v6467)
  t571 = extract<23:16>(v6467)
  t572 = extract<15:8>(v6467)
  t573 = extract<31:0>(v6896)
  t574 = extract<63:56>(v6943)
  t575 = extract<55:48>(v6943)
  t576 = extract<47:40>(v6943)
  t577 = extract<39:32>(v6943)
  t578 = extract<31:24>(v6943)
  t579 = extract<23:16>(v6943)
  t580 = extract<15:8>(v6943)
  t581 = extract<31:0>(v6983)
  t582 = extract<63:56>(v7104)
  t583 = extract<55:48>(v7104)
  t584 = extract<47:40>(v7104)
  t585 = extract<39:32>(v7104)
  t586 = extract<31:24>(v7104)
  t587 = extract<23:16>(v7104)
  t588 = extract<15:8>(v7104)
  t589 = extract<31:0>(v7152)
  t590 = extract<63:56>(v7195)
  t591 = extract<55:48>(v7195)
  t592 = extract<47:40>(v7195)
  t593 = extract<39:32>(v7195)
  t594 = extract<31:24>(v7195)
  t595 = extract<23:16>(v7195)
  t596 = extract<15:8>(v7195)
  t597 = extract<63:56>(v7210)
  t598 = extract<55:48>(v7210)
  t599 = extract<47:40>(v7210)
  t600 = extract<39:32>(v7210)
  t601 = extract<31:24>(v7210)
  t602 = extract<23:16>(v7210)
  t603 = extract<15:8>(v7210)
  t604 = extract<63:56>(v7249)
  t605 = extract<55:48>(v7249)
  t606 = extract<47:40>(v7249)
  t607 = extract<39:32>(v7249)
  t608 = extract<31:24>(v7249)
  t609 = extract<23:16>(v7249)
  t610 = extract<15:8>(v7249)
  t611 = extract<63:56>(v7312)
  t612 = extract<55:48>(v7312)
  t613 = extract<47:40>(v7312)
  t614 = extract<39:32>(v7312)
  t615 = extract<31:24>(v7312)
  t616 = extract<23:16>(v7312)
  t617 = extract<15:8>(v7312)
  t618 = ((v7317 == 1) ? 0x1 : 0x0)
  t619 = extract<31:0>(v7353)
  t620 = extract<31:0>(v7122)
  t621 = extract<63:56>(v7425)
  t622 = extract<55:48>(v7425)
  t623 = extract<47:40>(v7425)
  t624 = extract<39:32>(v7425)
  t625 = extract<31:24>(v7425)
  t626 = extract<23:16>(v7425)
  t627 = extract<15:8>(v7425)
  t628 = extract<31:0>(v7443)
  t629 = extract<31:0>(v7469)
  t630 = extract<63:56>(v7535)
  t631 = extract<55:48>(v7535)
  t632 = extract<47:40>(v7535)
  t633 = extract<39:32>(v7535)
  t634 = extract<31:24>(v7535)
  t635 = extract<23:16>(v7535)
  t636 = extract<15:8>(v7535)
  t637 = extract<63:56>(v7086)
  t638 = extract<55:48>(v7086)
  t639 = extract<47:40>(v7086)
  t640 = extract<39:32>(v7086)
  t641 = extract<31:24>(v7086)
  t642 = extract<23:16>(v7086)
  t643 = extract<15:8>(v7086)
  t644 = ((((v7109 == 1) ? 0x1 : 0x0) & ((v7317 == 1) ? 0x1 : 0x0)) & 0x1)
  t645 = zext<?>(v7712)
  t646 = (v7713 & extract<31:0>(v7443))
  t647 = extract<63:56>(v7717)
  t648 = extract<55:48>(v7717)
  t649 = extract<47:40>(v7717)
  t650 = extract<39:32>(v7717)
  t651 = extract<31:24>(v7716)
  t652 = extract<23:16>(v7716)
  t653 = extract<15:8>(v7716)
  t654 = extract<63:56>(v8167)
  t655 = extract<55:48>(v8167)
  t656 = extract<47:40>(v8167)
  t657 = extract<39:32>(v8167)
  t658 = extract<31:24>(v8167)
  t659 = extract<23:16>(v8167)
  t660 = extract<15:8>(v8167)
  t661 = (0x36 & extract<31:0>(v6340))
  t662 = (v8221 & v6306)
  t663 = (v8229 & 0x36)
  t664 = (v8257 | v7716)
  t665 = (0x36 & v8267)
  t666 = (v8277 & 0x1)
  t667 = extract<63:56>(v8316)
  t668 = extract<55:48>(v8316)
  t669 = extract<47:40>(v8316)
  t670 = extract<39:32>(v8316)
  t671 = extract<31:24>(v8316)
  t672 = extract<23:16>(v8316)
  t673 = extract<15:8>(v8316)
  t674 = extract<63:56>(v8645)
  t675 = extract<55:48>(v8645)
  t676 = extract<47:40>(v8645)
  t677 = extract<39:32>(v8645)
  t678 = extract<31:24>(v8645)
  t679 = extract<23:16>(v8645)
  t680 = extract<15:8>(v8645)
  t681 = (0x36 & ((v8743 == 0) ? 0x1 : 0x0))
  t682 = zext<?>(v8761)
  t683 = extract<63:56>(v8776)
  t684 = extract<55:48>(v8776)
  t685 = extract<47:40>(v8776)
  t686 = extract<39:32>(v8776)
  t687 = extract<31:24>(v8776)
  t688 = extract<23:16>(v8776)
  t689 = extract<15:8>(v8776)
  t690 = (((v6338 == 1) ? 0x1 : 0x0) & v6240)
  t691 = zext<?>(v8908)
  t692 = (v8909 & extract<31:0>(v6131))
  t693 = extract<63:56>(v8913)
  t694 = extract<55:48>(v8913)
  t695 = extract<47:40>(v8913)
  t696 = extract<39:32>(v8913)
  t697 = extract<31:24>(v8912)
  t698 = extract<23:16>(v8912)
  t699 = extract<15:8>(v8912)
  t700 = ((((v7430 == 1) ? 0x1 : 0x0) & ((v7317 == 1) ? 0x1 : 0x0)) & 0x1)
  t701 = zext<?>(v9165)
  t702 = (extract<31:0>(v9169) & v9166)
  t703 = (v9171 | 0x1)
  t704 = extract<63:56>(v9187)
  t705 = extract<55:48>(v9187)
  t706 = extract<47:40>(v9187)
  t707 = extract<39:32>(v9187)
  t708 = extract<31:24>(v9179)
  t709 = extract<23:16>(v9179)
  t710 = extract<15:8>(v9179)
  t711 = concat(0x0, v5873)
  t712 = concat(0x0, v5854)
  t713 = concat(v5873, v5854)
  t714 = extract<7:0>(v5873)
  t715 = extract<63:56>(v9529)
  t716 = extract<55:48>(v9529)
  t717 = extract<47:40>(v9529)
  t718 = extract<39:32>(v9529)
  t719 = extract<31:24>(v9529)
  t720 = extract<23:16>(v9529)
  t721 = extract<15:8>(v9529)
  t722 = extract<63:56>(v9572)
  t723 = extract<55:48>(v9572)
  t724 = extract<47:40>(v9572)
  t725 = extract<39:32>(v9572)
  t726 = extract<31:24>(v9572)
  t727 = extract<23:16>(v9572)
  t728 = extract<15:8>(v9572)
  t729 = extract<63:56>(v9587)
  t730 = extract<55:48>(v9587)
  t731 = extract<47:40>(v9587)
  t732 = extract<39:32>(v9587)
  t733 = extract<31:24>(v9587)
  t734 = extract<23:16>(v9587)
  t735 = extract<15:8>(v9587)
  t736 = extract<63:56>(v9610)
  t737 = extract<55:48>(v9610)
  t738 = extract<47:40>(v9610)
  t739 = extract<39:32>(v9610)
  t740 = extract<31:24>(v9610)
  t741 = extract<23:16>(v9610)
  t742 = extract<15:8>(v9610)
  t743 = extract<63:56>(v9637)
  t744 = extract<55:48>(v9637)
  t745 = extract<47:40>(v9637)
  t746 = extract<39:32>(v9637)
  t747 = extract<31:24>(v9637)
  t748 = extract<23:16>(v9637)
  t749 = extract<15:8>(v9637)
  t750 = extract<63:56>(v9672)
  t751 = extract<55:48>(v9672)
  t752 = extract<47:40>(v9672)
  t753 = extract<39:32>(v9672)
  t754 = extract<31:24>(v9672)
  t755 = extract<23:16>(v9672)
  t756 = extract<15:8>(v9672)
  t757 = extract<63:56>(v9703)
  t758 = extract<55:48>(v9703)
  t759 = extract<47:40>(v9703)
  t760 = extract<39:32>(v9703)
  t761 = extract<31:24>(v9703)
  t762 = extract<23:16>(v9703)
  t763 = extract<15:8>(v9703)
  t764 = extract<63:56>(v9732)
  t765 = extract<55:48>(v9732)
  t766 = extract<47:40>(v9732)
  t767 = extract<39:32>(v9732)
  t768 = extract<31:24>(v9732)
  t769 = extract<23:16>(v9732)
  t770 = extract<15:8>(v9732)
  t771 = extract<63:56>(v9765)
  t772 = extract<55:48>(v9765)
  t773 = extract<47:40>(v9765)
  t774 = extract<39:32>(v9765)
  t775 = extract<31:24>(v9765)
  t776 = extract<23:16>(v9765)
  t777 = extract<15:8>(v9765)
  t778 = extract<63:56>(v9784)
  t779 = extract<55:48>(v9784)
  t780 = extract<47:40>(v9784)
  t781 = extract<39:32>(v9784)
  t782 = extract<31:24>(v9784)
  t783 = extract<23:16>(v9784)
  t784 = extract<15:8>(v9784)
  t785 = extract<63:56>(v8870)
  t786 = extract<55:48>(v8870)
  t787 = extract<47:40>(v8870)
  t788 = extract<39:32>(v8870)
  t789 = extract<31:24>(v8870)
  t790 = extract<23:16>(v8870)
  t791 = extract<15:8>(v8870)
  t792 = extract<63:56>(v9432)
  t793 = extract<55:48>(v9432)
  t794 = extract<47:40>(v9432)
  t795 = extract<39:32>(v9432)
  t796 = extract<31:24>(v9432)
  t797 = extract<23:16>(v9432)
  t798 = extract<15:8>(v9432)
  t799 = extract<63:56>(v9424)
  t800 = extract<55:48>(v9424)
  t801 = extract<47:40>(v9424)
  t802 = extract<39:32>(v9424)
  t803 = extract<31:24>(v9424)
  t804 = extract<23:16>(v9424)
  t805 = extract<15:8>(v9424)
  t806 = extract<63:56>(v10022)
  t807 = extract<55:48>(v10022)
  t808 = extract<47:40>(v10022)
  t809 = extract<39:32>(v10022)
  t810 = extract<31:24>(v10022)
  t811 = extract<23:16>(v10022)
  t812 = extract<15:8>(v10022)
  t813 = extract<63:56>(v10075)
  t814 = extract<55:48>(v10075)
  t815 = extract<47:40>(v10075)
  t816 = extract<39:32>(v10075)
  t817 = extract<31:24>(v10075)
  t818 = extract<23:16>(v10075)
  t819 = extract<15:8>(v10075)
  t820 = extract<63:56>(v10067)
  t821 = extract<55:48>(v10067)
  t822 = extract<47:40>(v10067)
  t823 = extract<39:32>(v10067)
  t824 = extract<31:24>(v10067)
  t825 = extract<23:16>(v10067)
  t826 = extract<15:8>(v10067)
  t827 = extract<63:56>(v10195)
  t828 = extract<55:48>(v10195)
  t829 = extract<47:40>(v10195)
  t830 = extract<39:32>(v10195)
  t831 = extract<31:24>(v10195)
  t832 = extract<23:16>(v10195)
  t833 = extract<15:8>(v10195)
  t834 = concat(v9927, v9928, v9929, v9930, v9931, v9932, v9933, v9934, v9996, v9997, v9998, v9999, v10000, v10001, v10002, v10003)
  t835 = concat(v10084, v10085, v10086, v10087, v10088, v10089, v10090, v10091, v10095, v10096, v10097, v10098, v10099, v10100, v10101, v10102)
  t836 = extract<63:56>(v10444)
  t837 = extract<55:48>(v10444)
  t838 = extract<47:40>(v10444)
  t839 = extract<39:32>(v10444)
  t840 = extract<31:24>(v10444)
  t841 = extract<23:16>(v10444)
  t842 = extract<15:8>(v10444)
  t843 = extract<63:56>(v10448)
  t844 = extract<55:48>(v10448)
  t845 = extract<47:40>(v10448)
  t846 = extract<39:32>(v10448)
  t847 = extract<31:24>(v10448)
  t848 = extract<23:16>(v10448)
  t849 = extract<15:8>(v10448)
  t850 = extract<63:56>(v10464)
  t851 = extract<55:48>(v10464)
  t852 = extract<47:40>(v10464)
  t853 = extract<39:32>(v10464)
  t854 = extract<31:24>(v10464)
  t855 = extract<23:16>(v10464)
  t856 = extract<15:8>(v10464)
  t857 = extract<63:56>(v10422)
  t858 = extract<55:48>(v10422)
  t859 = extract<47:40>(v10422)
  t860 = extract<39:32>(v10422)
  t861 = extract<31:24>(v10422)
  t862 = extract<23:16>(v10422)
  t863 = extract<15:8>(v10422)
  t864 = extract<63:56>(v10456)
  t865 = extract<55:48>(v10456)
  t866 = extract<47:40>(v10456)
  t867 = extract<39:32>(v10456)
  t868 = extract<31:24>(v10456)
  t869 = extract<23:16>(v10456)
  t870 = extract<15:8>(v10456)
  t871 = extract<7:0>(v10733)
  t872 = (0x2 * extract<7:0>(v10733))
  t873 = (0x3 * extract<7:0>(v10733))
  t874 = (0x4 * extract<7:0>(v10733))
  t875 = (0x5 * extract<7:0>(v10733))
  t876 = (0x6 * extract<7:0>(v10733))
  t877 = (0x7 * extract<7:0>(v10733))
  t878 = (0x8 * extract<7:0>(v10733))
  t879 = (0x9 * extract<7:0>(v10733))
  t880 = (0xa * extract<7:0>(v10733))
  t881 = (0xb * extract<7:0>(v10733))
  t882 = (0xc * extract<7:0>(v10733))
  t883 = (0xd * extract<7:0>(v10733))
  t884 = (0xe * extract<7:0>(v10733))
  t885 = (0xf * extract<7:0>(v10733))
  t886 = (0x10 * extract<7:0>(v10733))
  t887 = (0x11 * extract<7:0>(v10733))
  t888 = (0x12 * extract<7:0>(v10733))
  t889 = (0x13 * extract<7:0>(v10733))
  t890 = (0x14 * extract<7:0>(v10733))
  t891 = (0x15 * extract<7:0>(v10733))
  t892 = (0x16 * extract<7:0>(v10733))
  t893 = (0x17 * extract<7:0>(v10733))
  t894 = (0x18 * extract<7:0>(v10733))
  t895 = (0x19 * extract<7:0>(v10733))
  t896 = (0x1a * extract<7:0>(v10733))
  t897 = (0x1b * extract<7:0>(v10733))
  t898 = (0x1c * extract<7:0>(v10733))
  t899 = (0x1d * extract<7:0>(v10733))
  t900 = (0x1e * extract<7:0>(v10733))
  t901 = (0x1f * extract<7:0>(v10733))
  t902 = (0x20 * extract<7:0>(v10733))
  t903 = (0x21 * extract<7:0>(v10733))
  t904 = (0x22 * extract<7:0>(v10733))
  t905 = (0x23 * extract<7:0>(v10733))
  t906 = (0x24 * extract<7:0>(v10733))
  t907 = (0x25 * extract<7:0>(v10733))
  t908 = (0x26 * extract<7:0>(v10733))
  t909 = (0x27 * extract<7:0>(v10733))
  t910 = (0x28 * extract<7:0>(v10733))
  t911 = (0x29 * extract<7:0>(v10733))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801ab11e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18103cf74: mov rbp, rsp
    rbp = v2770;

    // 0x18103cf7e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18103cf99: mov rdx, rdi
    rdx = v2792;

    // 0x18103cfb7: mov rdx, rcx
    rdx = v2874;

    // 0x18103cfbe: or r9, rdx
    r9 = v2814;

    // 0x18103cfc1: mov rdx, rdi
    rdx = v2792;

    // 0x18103cfed: or r9, rax
    r9 = v2947;

    // 0x18103cffa: mov rsi, rdi
    rsi = v2792;

    // 0x18103cffd: xor rsi, rdx
    rsi = v2961;

    // 0x18103d004: mov rax, rsi
    rax = v2972;

    // 0x18103d00b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18103d01c: mov r10, rsi
    r10 = v2972;

    // 0x18103d03a: mov r11, rdi
    r11 = v2792;

    // 0x18103d03d: xor r11, rsi
    r11 = v3035;

    // 0x18103d044: mov rax, r11
    rax = v3046;

    // 0x18103d04b: mov rdx, r11
    rdx = v3046;

    // 0x18103d079: mov r11, rdi
    r11 = v2792;

    // 0x18103d07c: xor r11, r10
    r11 = v3106;

    // 0x18103d083: mov rax, r11
    rax = v3117;

    // 0x18103d08a: mov r14, r11
    r14 = v3117;

    // 0x18103d0c8: mov r11, rdi
    r11 = v2792;

    // 0x18103d0cb: xor r11, rsi
    r11 = v3197;

    // 0x18103d0d2: mov rax, r11
    rax = v3208;

    // 0x18103d0d9: mov r14, r11
    r14 = v3208;

    // 0x18103d116: mov rbx, rax
    rbx = v3291;

    // 0x18103d119: mov r14, rax
    r14 = v3291;

    // 0x18103d17f: add rbx, r9
    rbx = v2954;

    // 0x18103d195: imul rcx, rax
    rcx = v3416;

    // 0x18103d1d1: mov r9, rdi
    r9 = v2792;

    // 0x18103d1d4: mov rcx, rdi
    rcx = v2792;

    // 0x18103d1de: mov rsi, rdi
    rsi = v2792;

    // 0x18103d201: mov r13, rdi
    r13 = v2792;

    // 0x18103d204: xor r13, rdx
    r13 = v3565;

    // 0x18103d20b: mov rax, r13
    rax = v3576;

    // 0x18103d224: mov r12, r13
    r12 = v3576;

    // 0x18103d236: or rsi, r11
    rsi = v3542;

    // 0x18103d24a: mov r13, rdi
    r13 = v2792;

    // 0x18103d24d: xor r13, rdx
    r13 = v3662;

    // 0x18103d254: mov rax, r13
    rax = v3673;

    // 0x18103d25b: mov r11, r13
    r11 = v3673;

    // 0x18103d28a: mov rax, r9
    rax = v3498;

    // 0x18103d28d: xor rax, rdi
    rax = v3733;

    // 0x18103d294: mov r12, rax
    r12 = v3744;

    // 0x18103d29b: mov r13, rax
    r13 = v3744;

    // 0x18103d2c8: mov r12, r14
    r12 = v3295;

    // 0x18103d2d1: or rax, rdx
    rax = v3726;

    // 0x18103d2e2: mov rax, r9
    rax = v3498;

    // 0x18103d2e5: xor rax, r8
    rax = v3834;

    // 0x18103d2ec: mov rdx, rax
    rdx = v3845;

    // 0x18103d2f3: mov rdi, rax
    rdi = v3845;

    // 0x18103d323: imul r12, rax
    r12 = v3810;

    // 0x18103d327: mov rdx, rax
    rdx = v3910;

    // 0x18103d331: add rsi, r12
    rsi = v3917;

    // 0x18103d334: mov rax, qword ptr [rbp - 0x20]
    rax = v3437;

    // 0x18103d33b: mov r11, rsi
    r11 = v3952;

    // 0x18103d36f: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v4009;

    // 0x18103d37a: mov r8, rcx
    r8 = v4021;

    // 0x18103d388: sub rdi, r9
    rdi = v4042;

    // 0x18103d38b: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3273;

    // 0x18103d392: mov rax, r14
    rax = v4052;

    // 0x18103d3a0: sub rsi, r9
    rsi = v4060;

    // 0x18103d3a3: sub rsi, rax
    rsi = v4062;

    // 0x18103d3a6: imul rdi, rdx
    rdi = v4044;

    // 0x18103d3aa: sub rdi, rax
    rdi = v4078;

    // 0x18103d3ad: add rax, r9
    rax = v3498;

    // 0x18103d3b0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3424;

    // 0x18103d3b4: imul rsi, rdx
    rsi = v4070;

    // 0x18103d3b8: add rax, rsi
    rax = v4100;

    // 0x18103d3c2: mov r10, rdi
    r10 = v4123;

    // 0x18103d3ef: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x18103d3f6: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2234;

    // 0x18103d411: mov rax, qword ptr [rbp - 0x30]
    rax = v3483;

    // 0x18103d415: imul rdi, rax
    rdi = v4161;

    // 0x18103d423: imul r11, rax
    r11 = v3960;

    // 0x18103d42e: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2398;

    // 0x18103d43c: imul r10, rax
    r10 = v4131;

    // 0x18103d45b: mov r10, qword ptr [rbp - 0x28]
    r10 = v2823;

    // 0x18103d463: mov r8, rdi
    r8 = v4308;

    // 0x18103d46a: or rax, r8
    rax = v4282;

    // 0x18103d47a: mov r11, qword ptr [rbp - 0x70]
    r11 = v2894;

    // 0x18103d496: or rax, rsi
    rax = v4363;

    // 0x18103d4a0: mov r12, r8
    r12 = v4377;

    // 0x18103d4aa: add r12, rax
    r12 = v4370;

    // 0x18103d4b7: imul rax, rdx
    rax = v4403;

    // 0x18103d4bb: mov rsi, rax
    rsi = v4411;

    // 0x18103d4d3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3522;

    // 0x18103d4de: or rdi, rax
    rdi = v4421;

    // 0x18103d4e1: mov rax, r8
    rax = v4377;

    // 0x18103d4e4: mov rbx, r8
    rbx = v4377;

    // 0x18103d4ea: imul rax, qword ptr [rbp - 0x40]
    rax = v4464;

    // 0x18103d4f2: add rdi, rax
    rdi = v4472;

    // 0x18103d513: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3483;

    // 0x18103d51c: imul rdi, rdx
    rdi = v4492;

    // 0x18103d530: mov rdx, r9
    rdx = v3498;

    // 0x18103d549: mov r8, rdi
    r8 = v4624;

    // 0x18103d550: or r12, r8
    r12 = v4600;

    // 0x18103d56e: or r12, rsi
    r12 = v4675;

    // 0x18103d571: mov r13, rbx
    r13 = v4462;

    // 0x18103d57b: mov rcx, r14
    rcx = v4052;

    // 0x18103d57e: add r13, r12
    r13 = v4682;

    // 0x18103d58b: mov r9, qword ptr [rbp - 0x48]
    r9 = v3424;

    // 0x18103d58f: imul rsi, r9
    rsi = v4715;

    // 0x18103d593: mov rdi, rsi
    rdi = v4725;

    // 0x18103d596: mov r12, rdx
    r12 = v4596;

    // 0x18103d5aa: mov rax, qword ptr [rbp - 0x50]
    rax = v3502;

    // 0x18103d5b1: mov r10, qword ptr [rbp - 0x18]
    r10 = v3522;

    // 0x18103d5c0: or r8, rsi
    r8 = v4737;

    // 0x18103d5c3: mov rsi, rbx
    rsi = v4462;

    // 0x18103d5c9: mov r14, qword ptr [rbp - 0x40]
    r14 = v3910;

    // 0x18103d5cd: imul rsi, r14
    rsi = v4782;

    // 0x18103d5d4: add r8, rsi
    r8 = v4792;

    // 0x18103d5e4: mov r13, qword ptr [rbp - 0x30]
    r13 = v3483;

    // 0x18103d5e8: imul r8, r13
    r8 = v4812;

    // 0x18103d606: mov rdx, r15
    rdx = v2985;

    // 0x18103d633: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2823;

    // 0x18103d641: or rdi, rsi
    rdi = v4922;

    // 0x18103d648: mov rsi, r11
    rsi = v4342;

    // 0x18103d664: or rdi, rsi
    rdi = v4988;

    // 0x18103d66e: mov rsi, r11
    rsi = v5011;

    // 0x18103d682: mov r8, rdi
    r8 = v5004;

    // 0x18103d685: sub rcx, rsi
    rcx = v5029;

    // 0x18103d688: imul rcx, r9
    rcx = v5039;

    // 0x18103d68c: mov r9, rcx
    r9 = v5047;

    // 0x18103d6a1: lea r15, [rsi + r8]
    r15 = v5037;

    // 0x18103d6a5: mov rbx, r8
    rbx = v5037;

    // 0x18103d6bd: or r10, rdi
    r10 = v5057;

    // 0x18103d6c4: mov rdi, r11
    rdi = v5011;

    // 0x18103d6ca: imul rdi, r14
    rdi = v5130;

    // 0x18103d6dc: add rdi, r10
    rdi = v5138;

    // 0x18103d6df: sub rdi, rsi
    rdi = v5172;

    // 0x18103d6e5: mov r8, rdi
    r8 = v5188;

    // 0x18103d726: imul rdi, r13
    rdi = v5226;

    // 0x18103d73e: mov rax, rdx
    rax = v4878;

    // 0x18103d74b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4021;

    // 0x18103d76f: mov r15, qword ptr [rbp - 0x110]
    r15 = v3340;

    // 0x18103d776: imul rsi, r15
    rsi = v5309;

    // 0x18103d78e: imul rdx, r13
    rdx = v5350;

    // 0x18103d79c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2673;

    // 0x18103d7a3: mov r11, qword ptr [r9 + 0xf0]
    r11 = v2247;

    // 0x18103d7aa: lea rcx, [r11 + 0x10]
    rcx = t1;

    // 0x18103d7b8: and rdx, rcx
    rdx = t2;

    // 0x18103d7bb: imul r8, r13
    r8 = v5196;

    // 0x18103d7c6: mov r10, r11
    r10 = v5391;

    // 0x18103d7c9: shr r10, 0x24
    r10 = t3;

    // 0x18103d7d1: adc r10d, 0
    r10 = t4;

    // 0x18103d7d5: shl r10, 0x24
    r10 = t5;

    // 0x18103d7d9: or r10, rdx
    r10 = t6;

    // 0x18103d7dc: mov rdi, rbx
    rdi = v5066;

    // 0x18103d7df: sub rdi, r10
    rdi = t7;

    // 0x18103d7e9: mov rsi, r12
    rsi = v4731;

    // 0x18103d7ec: sbb rsi, r11
    rsi = t8;

    // 0x18103d7f6: mov rax, qword ptr [rbp - 0xb8]
    rax = v3370;

    // 0x18103d7fd: imul rsi, rax
    rsi = v5482;

    // 0x18103d801: imul rdi, rax
    rdi = v5461;

    // 0x18103d805: mov rcx, rdi
    rcx = v5507;

    // 0x18103d808: add rcx, r10
    rcx = t9;

    // 0x18103d80b: mov rdx, rsi
    rdx = v5503;

    // 0x18103d80e: adc rdx, r11
    rdx = t10;

    // 0x18103d811: mov rax, qword ptr [r9 + 0xb8]
    rax = v2054;

    // 0x18103d818: lea r8d, [rax + 0x10]
    r8 = t11;

    // 0x18103d81c: and r8d, 0xfffffff
    r8 = t12;

    // 0x18103d823: mov r9, rax
    r9 = v5531;

    // 0x18103d826: shr r9, 0x1c
    r9 = t13;

    // 0x18103d830: setb bl
    rbx = t14;

    // 0x18103d833: add r9d, ebx
    r9 = t15;

    // 0x18103d836: mov r14, r9
    r14 = v5571;

    // 0x18103d839: shl r14, 0x1c
    r14 = t16;

    // 0x18103d83d: or r8, r14
    r8 = t17;

    // 0x18103d840: mov r14, rax
    r14 = v5531;

    // 0x18103d847: shr r14, 0x38
    r14 = t18;

    // 0x18103d852: sete r9b
    r9 = t19;

    // 0x18103d856: and bl, r9b
    rbx = t20;

    // 0x18103d859: add bl, r14b
    rbx = t21;

    // 0x18103d866: and r9, r8
    r9 = t22;

    // 0x18103d869: movzx r8d, bl
    r8 = t23;

    // 0x18103d86d: shl r8, 0x38
    r8 = t24;

    // 0x18103d871: or r9, r8
    r9 = t25;

    // 0x18103d87b: mov r8, r9
    r8 = v5659;

    // 0x18103d885: sub r8, r10
    r8 = t26;

    // 0x18103d88f: mov r9, rax
    r9 = v5531;

    // 0x18103d892: sbb r9, r11
    r9 = t27;

    // 0x18103d89c: sub r8, rdi
    r8 = t28;

    // 0x18103d89f: sbb r9, rsi
    r9 = t29;

    // 0x18103d8a2: imul r9, r15
    r9 = v5738;

    // 0x18103d8a6: imul r8, r15
    r8 = v5730;

    // 0x18103d8aa: add rcx, r8
    rcx = t30;

    // 0x18103d8ad: adc rdx, r9
    rdx = t31;

    // 0x18103d8b0: mov r15, qword ptr [rbp - 0x18]
    r15 = v5110;

    // 0x18103d8b4: sub r15, r10
    r15 = t32;

    // 0x18103d8bb: mov rbx, r12
    rbx = v4731;

    // 0x18103d8be: sbb rbx, r11
    rbx = t33;

    // 0x18103d8c8: sub r15, rdi
    r15 = t34;

    // 0x18103d8cb: mov rdi, rbx
    rdi = v5793;

    // 0x18103d8ce: sbb rdi, rsi
    rdi = t35;

    // 0x18103d8d1: sub r15, r8
    r15 = t36;

    // 0x18103d8d4: sbb rdi, r9
    rdi = t37;

    // 0x18103d8d7: imul rdi, r13
    rdi = v5838;

    // 0x18103d8db: imul r15, r13
    r15 = v5830;

    // 0x18103d8df: add r15, rcx
    r15 = t38;

    // 0x18103d8e9: adc rdi, rdx
    rdi = t39;

    // 0x18103d8fd: mov r9, r11
    r9 = v5391;

    // 0x18103d900: xor r9, rdx
    r9 = t40;

    // 0x18103d903: imul r9, rdx
    r9 = t41;

    // 0x18103d907: mov rdi, r9
    rdi = v5903;

    // 0x18103d90a: shr rdi, 0x3c
    rdi = t42;

    // 0x18103d90e: mov r13, qword ptr [rbp - 0x90]
    r13 = v4878;

    // 0x18103d920: mov r10, r9
    r10 = v5903;

    // 0x18103d925: shr r10, cl
    r10 = t43;

    // 0x18103d928: mov ecx, edi
    rcx = t44;

    // 0x18103d92a: shr r10, cl
    r10 = t45;

    // 0x18103d937: mov r14, r11
    r14 = v5391;

    // 0x18103d93a: xor r14, rbx
    r14 = t46;

    // 0x18103d93d: imul r14, rbx
    r14 = t47;

    // 0x18103d941: mov rdi, r14
    rdi = v5967;

    // 0x18103d944: shr rdi, 0x3c
    rdi = t48;

    // 0x18103d948: mov r8, r14
    r8 = v5967;

    // 0x18103d94d: shr r8, cl
    r8 = t49;

    // 0x18103d950: mov ecx, edi
    rcx = t50;

    // 0x18103d952: shr r8, cl
    r8 = t51;

    // 0x18103d955: xor r10, r9
    r10 = t52;

    // 0x18103d958: imul r10, rdx
    r10 = t53;

    // 0x18103d95c: xor r8, r14
    r8 = t54;

    // 0x18103d95f: imul r8, rbx
    r8 = t55;

    // 0x18103d96d: mov r9, r11
    r9 = v5391;

    // 0x18103d970: xor r9, rdx
    r9 = t56;

    // 0x18103d973: imul r9, rdx
    r9 = t57;

    // 0x18103d977: mov rdi, r9
    rdi = v6034;

    // 0x18103d97a: shr rdi, 0x3c
    rdi = t58;

    // 0x18103d97e: mov rbx, r9
    rbx = v6034;

    // 0x18103d983: shr rbx, cl
    rbx = t59;

    // 0x18103d986: mov ecx, edi
    rcx = t60;

    // 0x18103d988: shr rbx, cl
    rbx = t61;

    // 0x18103d98b: xor rbx, r9
    rbx = t62;

    // 0x18103d98e: imul rbx, rdx
    rbx = t63;

    // 0x18103d992: xor r10, r8
    r10 = t64;

    // 0x18103d9a6: add rdx, r10
    rdx = t65;

    // 0x18103d9a9: xor rbx, r8
    rbx = t66;

    // 0x18103d9bb: sete dil
    rdi = t67;

    // 0x18103d9bf: mov r10d, edi
    r10 = t68;

    // 0x18103d9d2: mov rbx, r11
    rbx = v5391;

    // 0x18103d9d9: xor rbx, r9
    rbx = t69;

    // 0x18103d9dc: imul rbx, r9
    rbx = t70;

    // 0x18103d9e0: mov rdi, rbx
    rdi = v6165;

    // 0x18103d9e3: shr rdi, 0x3c
    rdi = t71;

    // 0x18103d9e7: mov r14, rbx
    r14 = v6165;

    // 0x18103d9ec: shr r14, cl
    r14 = t72;

    // 0x18103d9ef: mov ecx, edi
    rcx = t73;

    // 0x18103d9f1: shr r14, cl
    r14 = t74;

    // 0x18103d9f4: xor r14, rbx
    r14 = t75;

    // 0x18103d9f7: imul r14, r9
    r14 = t76;

    // 0x18103d9fb: xor r14, r8
    r14 = t77;

    // 0x18103da0d: sete al
    rax = t78;

    // 0x18103da20: mov rbx, r11
    rbx = v5391;

    // 0x18103da23: xor rbx, r9
    rbx = t79;

    // 0x18103da26: imul rbx, r9
    rbx = t80;

    // 0x18103da2a: mov rdi, rbx
    rdi = v6254;

    // 0x18103da2d: shr rdi, 0x3c
    rdi = t81;

    // 0x18103da31: mov r14, rbx
    r14 = v6254;

    // 0x18103da36: shr r14, cl
    r14 = t82;

    // 0x18103da39: mov ecx, edi
    rcx = t83;

    // 0x18103da3b: shr r14, cl
    r14 = t84;

    // 0x18103da3e: xor r14, rbx
    r14 = t85;

    // 0x18103da41: imul r14, r9
    r14 = t86;

    // 0x18103da45: xor r14, r8
    r14 = t87;

    // 0x18103da48: and eax, r10d
    rax = t88;

    // 0x18103da4b: mov r11d, eax
    r11 = t88;

    // 0x18103da63: sete al
    rax = t89;

    // 0x18103da73: mov r9, r12
    r9 = v4731;

    // 0x18103da76: xor r9, rdi
    r9 = v6349;

    // 0x18103da7d: mov rsi, r9
    rsi = v6360;

    // 0x18103da84: mov r8, r9
    r8 = v6360;

    // 0x18103da87: mov r10b, byte ptr [rbp - 0x88]
    r10 = t90;

    // 0x18103da8e: mov ecx, r10d
    rcx = t91;

    // 0x18103daa6: mov rbx, r12
    rbx = v4731;

    // 0x18103daa9: mov r15, r12
    r15 = v4731;

    // 0x18103daac: xor rbx, r9
    rbx = v6403;

    // 0x18103dab3: mov rsi, rbx
    rsi = v6416;

    // 0x18103daba: mov r14, rbx
    r14 = v6416;

    // 0x18103dabd: mov ecx, r10d
    rcx = t92;

    // 0x18103dad3: mov ecx, r11d
    rcx = t88;

    // 0x18103dad6: and ecx, eax
    rcx = t93;

    // 0x18103dadf: imul rdx, rcx
    rdx = t94;

    // 0x18103dae3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3370;

    // 0x18103dafa: sub rdi, rdx
    rdi = t95;

    // 0x18103db04: imul rdi, rax
    rdi = v6503;

    // 0x18103db2b: mov rbx, r15
    rbx = v6407;

    // 0x18103db2e: xor rbx, r9
    rbx = v6565;

    // 0x18103db35: mov rsi, rbx
    rsi = v6576;

    // 0x18103db3c: mov r14, rbx
    r14 = v6576;

    // 0x18103db3f: mov ecx, r10d
    rcx = t96;

    // 0x18103db61: sete r11b
    r11 = t97;

    // 0x18103db73: mov rbx, r15
    rbx = v6407;

    // 0x18103db7d: xor rbx, r9
    rbx = v6644;

    // 0x18103db84: mov rsi, rbx
    rsi = v6666;

    // 0x18103db8b: mov r14, rbx
    r14 = v6666;

    // 0x18103db8e: mov ecx, r10d
    rcx = t98;

    // 0x18103dbd1: mov r14, r15
    r14 = v6407;

    // 0x18103dbd4: xor r14, rbx
    r14 = v6762;

    // 0x18103dbdb: mov rsi, r14
    rsi = v6773;

    // 0x18103dbe2: mov r15, r14
    r15 = v6773;

    // 0x18103dbe5: mov ecx, r10d
    rcx = t99;

    // 0x18103dbfa: add rdi, rdx
    rdi = t100;

    // 0x18103dbfd: sub r15, rdi
    r15 = t101;

    // 0x18103dc0a: add rcx, r15
    rcx = t102;

    // 0x18103dc1f: mov rax, rcx
    rax = v6871;

    // 0x18103dc2c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5531;

    // 0x18103dc30: mov r9, rdx
    r9 = v6879;

    // 0x18103dc33: xor r9, r8
    r9 = t103;

    // 0x18103dc36: imul r9, r8
    r9 = t104;

    // 0x18103dc3a: mov rsi, r9
    rsi = v6890;

    // 0x18103dc3d: shr rsi, 0x3c
    rsi = t105;

    // 0x18103dc41: mov r10, r13
    r10 = v5916;

    // 0x18103dc4d: mov r15, r9
    r15 = v6890;

    // 0x18103dc52: shr r15, cl
    r15 = t106;

    // 0x18103dc55: mov ecx, esi
    rcx = t107;

    // 0x18103dc57: shr r15, cl
    r15 = t108;

    // 0x18103dc5a: add rax, rdi
    rax = v6825;

    // 0x18103dc5d: mov r12, rax
    r12 = v6943;

    // 0x18103dc6e: mov r13, rdx
    r13 = v6879;

    // 0x18103dc71: mov r11, rdx
    r11 = v6879;

    // 0x18103dc74: xor r13, rdi
    r13 = t109;

    // 0x18103dc77: imul r13, rdi
    r13 = t110;

    // 0x18103dc7b: mov rsi, r13
    rsi = v6977;

    // 0x18103dc7e: shr rsi, 0x3c
    rsi = t111;

    // 0x18103dc82: mov r14, r13
    r14 = v6977;

    // 0x18103dc87: shr r14, cl
    r14 = t112;

    // 0x18103dc8a: mov ecx, esi
    rcx = t113;

    // 0x18103dc8c: shr r14, cl
    r14 = t114;

    // 0x18103dc8f: xor r15, r9
    r15 = t115;

    // 0x18103dc92: imul r15, r8
    r15 = t116;

    // 0x18103dc96: xor r14, r13
    r14 = t117;

    // 0x18103dc99: imul r14, rdi
    r14 = t118;

    // 0x18103dc9d: mov rax, r10
    rax = v6903;

    // 0x18103dcaa: mov rax, qword ptr [rbp - 0x110]
    rax = v3340;

    // 0x18103dcbd: sub rdx, r12
    rdx = t119;

    // 0x18103dcc7: imul rdx, rcx
    rdx = v7061;

    // 0x18103dccb: mov r12, rdx
    r12 = v7082;

    // 0x18103dcce: xor r15, r14
    r15 = t120;

    // 0x18103dcde: xor rdx, r15
    rdx = t121;

    // 0x18103dce8: sete r9b
    r9 = t122;

    // 0x18103dcfa: mov rsi, r11
    rsi = v6968;

    // 0x18103dcfd: xor rsi, r15
    rsi = t123;

    // 0x18103dd00: imul rsi, r15
    rsi = t124;

    // 0x18103dd04: mov rdi, rsi
    rdi = v7146;

    // 0x18103dd07: shr rdi, 0x3c
    rdi = t125;

    // 0x18103dd0b: mov r13, rsi
    r13 = v7146;

    // 0x18103dd10: shr r13, cl
    r13 = t126;

    // 0x18103dd13: mov ecx, edi
    rcx = t127;

    // 0x18103dd15: shr r13, cl
    r13 = t128;

    // 0x18103dd18: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2673;

    // 0x18103dd1f: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x18103dd29: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x18103dd34: mov rdi, qword ptr [rdx + 0x80]
    rdi = v2049;

    // 0x18103dd3b: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2058;

    // 0x18103dd65: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x18103dd85: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3962;

    // 0x18103dd89: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4227;

    // 0x18103dd94: xor r13, rsi
    r13 = t129;

    // 0x18103dd97: imul r13, r15
    r13 = t130;

    // 0x18103dd9b: xor r13, r14
    r13 = t131;

    // 0x18103dda8: xor rcx, r13
    rcx = t132;

    // 0x18103ddb2: sete dl
    rdx = t133;

    // 0x18103ddc2: mov r15, r11
    r15 = v6968;

    // 0x18103ddc5: xor r15, r10
    r15 = t134;

    // 0x18103ddc8: imul r15, r10
    r15 = t135;

    // 0x18103ddcc: mov rsi, r15
    rsi = v7347;

    // 0x18103ddcf: shr rsi, 0x3c
    rsi = t136;

    // 0x18103ddd3: mov r13, r15
    r13 = v7347;

    // 0x18103ddd8: shr r13, cl
    r13 = t137;

    // 0x18103dddb: mov ecx, esi
    rcx = t138;

    // 0x18103dddd: shr r13, cl
    r13 = t139;

    // 0x18103dde0: xor r13, r15
    r13 = t140;

    // 0x18103dde3: imul r13, r10
    r13 = t141;

    // 0x18103dde7: mov r10d, r9d
    r10 = t142;

    // 0x18103ddea: and r10b, dl
    r10 = t143;

    // 0x18103dded: and r10b, al
    r10 = t144;

    // 0x18103ddf0: xor r13, r14
    r13 = t145;

    // 0x18103ddff: xor rcx, r13
    rcx = t146;

    // 0x18103de09: sete al
    rax = t147;

    // 0x18103de1c: mov r13, r11
    r13 = v6968;

    // 0x18103de1f: xor r13, r15
    r13 = t148;

    // 0x18103de22: imul r13, r15
    r13 = t149;

    // 0x18103de26: mov rsi, r13
    rsi = v7463;

    // 0x18103de29: shr rsi, 0x3c
    rsi = t150;

    // 0x18103de2d: mov r11, r13
    r11 = v7463;

    // 0x18103de32: shr r11, cl
    r11 = t151;

    // 0x18103de35: mov ecx, esi
    rcx = t152;

    // 0x18103de37: shr r11, cl
    r11 = t153;

    // 0x18103de3a: mov rax, qword ptr [rbp - 0x60]
    rax = v4104;

    // 0x18103de3e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4208;

    // 0x18103de45: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4263;

    // 0x18103de50: mov rax, qword ptr [rbp - 0xe0]
    rax = v4500;

    // 0x18103de57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4567;

    // 0x18103de64: xor r11, r13
    r11 = t154;

    // 0x18103de67: imul r11, r15
    r11 = t155;

    // 0x18103de6b: xor r11, r14
    r11 = t156;

    // 0x18103de75: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6943;

    // 0x18103de79: sub r11, rbx
    r11 = t157;

    // 0x18103de7c: mov rsi, r12
    rsi = v7086;

    // 0x18103de86: sub r11, r12
    r11 = t158;

    // 0x18103de93: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6407;

    // 0x18103de9a: mov r15, rdx
    r15 = v7586;

    // 0x18103de9d: xor r15, rax
    r15 = v7584;

    // 0x18103dea4: mov rax, r15
    rax = v7597;

    // 0x18103deab: mov r14, r15
    r14 = v7597;

    // 0x18103deca: add r12, r11
    r12 = t159;

    // 0x18103ded7: mov rax, rdx
    rax = v7586;

    // 0x18103deda: mov r9, rdx
    r9 = v7586;

    // 0x18103dedd: xor rax, r13
    rax = v7642;

    // 0x18103dee4: mov rdx, rax
    rdx = v7655;

    // 0x18103deeb: mov r11, rax
    r11 = v7655;

    // 0x18103df11: movzx eax, r10b
    rax = t160;

    // 0x18103df15: and eax, dword ptr [rbp - 0xa0]
    rax = t161;

    // 0x18103df1f: imul r12, rax
    r12 = t162;

    // 0x18103df23: mov rax, qword ptr [rbp - 0x90]
    rax = v4878;

    // 0x18103df2a: mov r13, qword ptr [rbp - 0x30]
    r13 = v3483;

    // 0x18103df31: lea r10, [rsi + r12]
    r10 = t163;

    // 0x18103df35: add r10, rbx
    r10 = t164;

    // 0x18103df42: sub rbx, r10
    rbx = t165;

    // 0x18103df4f: imul rbx, rax
    rbx = v7762;

    // 0x18103df78: mov r14, r9
    r14 = v7646;

    // 0x18103df7b: xor r14, rsi
    r14 = v7820;

    // 0x18103df82: mov rax, r14
    rax = v7831;

    // 0x18103df89: mov r15, r14
    r15 = v7831;

    // 0x18103dfc8: mov r15, r9
    r15 = v7646;

    // 0x18103dfcb: xor r15, rdx
    r15 = v7919;

    // 0x18103dfd2: mov rax, r15
    rax = v7930;

    // 0x18103dfd9: mov r13, r15
    r13 = v7930;

    // 0x18103e013: mov r13, rax
    r13 = v8011;

    // 0x18103e020: mov r14, r9
    r14 = v7646;

    // 0x18103e023: xor r14, rdx
    r14 = v8020;

    // 0x18103e02a: mov rax, r14
    rax = v8031;

    // 0x18103e031: mov r9, r14
    r9 = v8031;

    // 0x18103e050: mov rax, r9
    rax = v8075;

    // 0x18103e053: sub rax, qword ptr [rbp - 0x58]
    rax = t166;

    // 0x18103e057: sub rax, qword ptr [rbp - 0x158]
    rax = t167;

    // 0x18103e05e: sub rax, r12
    rax = t168;

    // 0x18103e061: sub rax, rbx
    rax = t169;

    // 0x18103e06e: add rcx, rax
    rcx = t170;

    // 0x18103e071: add r10, qword ptr [rbp - 0xa8]
    r10 = t171;

    // 0x18103e078: add r10, rbx
    r10 = t172;

    // 0x18103e085: add rax, r10
    rax = t173;

    // 0x18103e08c: add rax, rcx
    rax = v8155;

    // 0x18103e0af: and ecx, dword ptr [rbp - 0x10]
    rcx = t174;

    // 0x18103e0b2: and ecx, dword ptr [rbp - 0xd0]
    rcx = t175;

    // 0x18103e0b8: mov r12b, byte ptr [rbp - 0x108]
    r12 = t176;

    // 0x18103e0c2: mov rbx, qword ptr [rbp - 0x128]
    rbx = v6853;

    // 0x18103e0c9: or ecx, ebx
    rcx = t175;

    // 0x18103e0ce: and ecx, eax
    rcx = t177;

    // 0x18103e0d0: mov r10, qword ptr [rbp - 0x60]
    r10 = v7717;

    // 0x18103e0d4: or ecx, r10d
    rcx = t178;

    // 0x18103e0da: and edx, ecx
    rdx = t179;

    // 0x18103e0dc: mov rcx, qword ptr [rbp - 0x160]
    rcx = v7210;

    // 0x18103e0e3: mov rsi, qword ptr [rbp - 0x168]
    rsi = v7195;

    // 0x18103e0ea: sub rsi, rcx
    rsi = t180;

    // 0x18103e0ed: and edx, 1
    rdx = t181;

    // 0x18103e0f0: or edx, r13d
    rdx = t181;

    // 0x18103e0f3: imul rdx, rsi
    rdx = t182;

    // 0x18103e0f7: add rdx, rcx
    rdx = t183;

    // 0x18103e10b: mov r15, qword ptr [rbp - 0x90]
    r15 = v4878;

    // 0x18103e11f: imul rcx, rdi
    rcx = t184;

    // 0x18103e123: sub rcx, rdx
    rcx = t185;

    // 0x18103e130: add rcx, rsi
    rcx = t186;

    // 0x18103e133: mov r11, qword ptr [rbp - 0x130]
    r11 = v6468;

    // 0x18103e13a: imul rcx, r11
    rcx = t187;

    // 0x18103e13e: add rcx, rdx
    rcx = t188;

    // 0x18103e14e: sub r8, rcx
    r8 = t189;

    // 0x18103e15b: add rdx, r8
    rdx = t190;

    // 0x18103e15e: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8403;

    // 0x18103e163: sub rdi, rcx
    rdi = t191;

    // 0x18103e166: sub rdi, rdx
    rdi = t192;

    // 0x18103e169: add rdi, rsi
    rdi = t193;

    // 0x18103e16c: mov rsi, rdi
    rsi = v8431;

    // 0x18103e180: sub r8, rcx
    r8 = t194;

    // 0x18103e183: sub r8, rdx
    r8 = t195;

    // 0x18103e186: sub r8, rsi
    r8 = v8462;

    // 0x18103e193: add r9, r8
    r9 = t196;

    // 0x18103e196: mov r14, qword ptr [rbp - 0x68]
    r14 = v7069;

    // 0x18103e19a: imul r9, r14
    r9 = v8480;

    // 0x18103e1ab: sub r8, rcx
    r8 = t197;

    // 0x18103e1ae: sub r8, rdx
    r8 = t198;

    // 0x18103e1b1: sub r8, rsi
    r8 = v8511;

    // 0x18103e1b4: add rsi, r9
    rsi = v8490;

    // 0x18103e1b7: sub r8, r9
    r8 = t199;

    // 0x18103e1ba: sub rdi, rsi
    rdi = t200;

    // 0x18103e1bd: mov r9, rdi
    r9 = v8543;

    // 0x18103e1c0: imul r9, r10
    r9 = t201;

    // 0x18103e1c4: mov r15, r10
    r15 = v8265;

    // 0x18103e1c7: sub r8, r9
    r8 = t202;

    // 0x18103e1d4: add r10, r8
    r10 = t203;

    // 0x18103e1d7: add rdx, rcx
    rdx = t204;

    // 0x18103e1da: add rdx, rsi
    rdx = t205;

    // 0x18103e1dd: sub rdi, r9
    rdi = t206;

    // 0x18103e1e0: add rdx, r9
    rdx = t207;

    // 0x18103e1e3: mov r8, qword ptr [rbp - 0x98]
    r8 = v7770;

    // 0x18103e1ea: imul r10, r8
    r10 = v8569;

    // 0x18103e1ee: sub rdi, r10
    rdi = t208;

    // 0x18103e1f1: add rdx, r10
    rdx = t209;

    // 0x18103e1fe: add rcx, rdx
    rcx = t210;

    // 0x18103e205: add rcx, rdi
    rcx = v8633;

    // 0x18103e20f: mov rdx, qword ptr [rbp - 0x178]
    rdx = v7425;

    // 0x18103e216: or rdx, qword ptr [rbp - 0x188]
    rdx = t211;

    // 0x18103e21d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8208;

    // 0x18103e228: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5531;

    // 0x18103e22c: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v5659;

    // 0x18103e233: sub rcx, rsi
    rcx = t212;

    // 0x18103e236: mov rdi, r13
    rdi = v8018;

    // 0x18103e240: or rdi, r8
    rdi = v8609;

    // 0x18103e24a: mov r10, r8
    r10 = v8609;

    // 0x18103e24d: or rdx, qword ptr [rbp - 0x180]
    rdx = t213;

    // 0x18103e254: setne dl
    rdx = t214;

    // 0x18103e257: or dl, r12b
    rdx = t214;

    // 0x18103e25a: and al, dl
    rax = t215;

    // 0x18103e25c: movzx eax, al
    rax = t216;

    // 0x18103e25f: or rax, rdi
    rax = t217;

    // 0x18103e262: imul rax, rcx
    rax = t218;

    // 0x18103e266: add rax, rsi
    rax = t219;

    // 0x18103e270: mov r12, qword ptr [rbp - 0x48]
    r12 = v5391;

    // 0x18103e274: mov rax, r12
    rax = v8795;

    // 0x18103e277: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5452;

    // 0x18103e27e: sub rax, rdx
    rax = t220;

    // 0x18103e281: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6511;

    // 0x18103e285: or rcx, rbx
    rcx = v8809;

    // 0x18103e28f: or r10, r11
    r10 = t221;

    // 0x18103e292: or r10, r13
    r10 = v8836;

    // 0x18103e295: or r10, rcx
    r10 = t222;

    // 0x18103e298: or r10, r15
    r10 = t223;

    // 0x18103e29b: imul r10, rax
    r10 = t224;

    // 0x18103e29f: mov r11, rdx
    r11 = v8799;

    // 0x18103e2a2: add r10, rdx
    r10 = t225;

    // 0x18103e2a5: mov r13, qword ptr [rbp - 0x190]
    r13 = v7236;

    // 0x18103e2ac: sub r13, rdx
    r13 = t226;

    // 0x18103e2af: mov r15, qword ptr [rbp - 0x198]
    r15 = v7223;

    // 0x18103e2b6: sbb r15, r12
    r15 = t227;

    // 0x18103e2b9: mov eax, dword ptr [rbp - 0x10]
    rax = t228;

    // 0x18103e2bc: and al, byte ptr [rbp - 0x118]
    rax = t229;

    // 0x18103e2c2: movzx r9d, al
    r9 = t230;

    // 0x18103e2c6: and r9d, dword ptr [rbp - 0x11c]
    r9 = t231;

    // 0x18103e2d1: mov rdi, r9
    rdi = v8913;

    // 0x18103e2d4: imul rdi, r15
    rdi = t232;

    // 0x18103e2d8: imul r9, r13
    r9 = t233;

    // 0x18103e2dc: add r11, r9
    r11 = t234;

    // 0x18103e2df: mov rdx, rdi
    rdx = v8933;

    // 0x18103e2e2: adc rdx, r12
    rdx = t235;

    // 0x18103e2e5: mov rax, qword ptr [rbp - 0x90]
    rax = v4878;

    // 0x18103e2ef: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3370;

    // 0x18103e2fb: mov r8, r9
    r8 = v8937;

    // 0x18103e2fe: neg r8
    r8 = t236;

    // 0x18103e306: sbb rsi, rdi
    rsi = t237;

    // 0x18103e309: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v5461;

    // 0x18103e310: sub rbx, r9
    rbx = t238;

    // 0x18103e313: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v5482;

    // 0x18103e31a: sbb r9, rdi
    r9 = t239;

    // 0x18103e31d: imul r9, rcx
    r9 = v9011;

    // 0x18103e321: imul rbx, rcx
    rbx = v9001;

    // 0x18103e325: add r11, rbx
    r11 = t240;

    // 0x18103e328: adc rdx, r9
    rdx = t241;

    // 0x18103e33c: mov r14, qword ptr [rbp - 0x40]
    r14 = v6552;

    // 0x18103e343: sub r8, rbx
    r8 = t242;

    // 0x18103e346: sbb rsi, r9
    rsi = t243;

    // 0x18103e349: add r13, r8
    r13 = t244;

    // 0x18103e34c: adc r15, rsi
    r15 = t245;

    // 0x18103e35b: add r11, r13
    r11 = v9027;

    // 0x18103e35e: adc rdx, r15
    rdx = t246;

    // 0x18103e361: mov rbx, r15
    rbx = v9113;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    r9 = t247;

    // 0x18103e36b: and r9b, byte ptr [rbp - 2]
    r9 = t248;

    // 0x18103e36f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3340;

    // 0x18103e378: and r9b, dil
    r9 = t249;

    // 0x18103e37b: movzx edi, r9b
    rdi = t250;

    // 0x18103e37f: mov r9, qword ptr [rbp - 0x70]
    r9 = v7122;

    // 0x18103e383: and r9d, edi
    r9 = t251;

    // 0x18103e386: or r9d, eax
    r9 = t252;

    // 0x18103e389: mov r15, r9
    r15 = v9180;

    // 0x18103e38c: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v5690;

    // 0x18103e393: add r14, r8
    r14 = t253;

    // 0x18103e396: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v5711;

    // 0x18103e39d: adc r12, rsi
    r12 = t254;

    // 0x18103e3a0: mov rax, qword ptr [rbp - 0x220]
    rax = v4858;

    // 0x18103e3a7: mov rdi, qword ptr [rbp - 0x218]
    rdi = v4903;

    // 0x18103e3b5: sub r14, r13
    r14 = v9191;

    // 0x18103e3b8: sbb r12, rbx
    r12 = t255;

    // 0x18103e3bb: mov rdi, qword ptr [rbp - 0x230]
    rdi = v4820;

    // 0x18103e3c2: mov r9, qword ptr [rbp - 0x228]
    r9 = v4841;

    // 0x18103e3d1: imul r12, r15
    r12 = t256;

    // 0x18103e3d5: imul r14, r15
    r14 = t257;

    // 0x18103e3d9: add r11, r14
    r11 = t258;

    // 0x18103e3dc: adc rdx, r12
    rdx = t259;

    // 0x18103e3df: mov rax, qword ptr [rbp - 0x30]
    rax = v3483;

    // 0x18103e407: add r8, qword ptr [rbp - 0x18]
    r8 = t260;

    // 0x18103e40b: adc rsi, qword ptr [rbp - 0x1d8]
    rsi = t261;

    // 0x18103e412: mov rax, qword ptr [rbp - 0x210]
    rax = v5068;

    // 0x18103e419: mov rdi, qword ptr [rbp - 0x208]
    rdi = v5256;

    // 0x18103e420: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v5404;

    // 0x18103e42b: sub r8, r13
    r8 = v9334;

    // 0x18103e42e: sbb rsi, rbx
    rsi = t262;

    // 0x18103e431: movsd xmm0, qword ptr [rbp - 0x1d0]
    zmm0 = t263;

    // 0x18103e439: sub r8, r14
    r8 = t264;

    // 0x18103e43c: sbb rsi, r12
    rsi = t265;

    // 0x18103e43f: movsd xmm1, qword ptr [rbp - 0x1e0]
    zmm1 = t266;

    // 0x18103e44b: imul rsi, r15
    rsi = v9394;

    // 0x18103e44f: imul r8, r15
    r8 = v9386;

    // 0x18103e453: add r8, r11
    r8 = t267;

    // 0x18103e456: adc rsi, rdx
    rsi = t268;

    // 0x18103e459: movlhps xmm1, xmm0
    zmm1 = t269;

    // 0x18103e466: mov rdx, qword ptr [rbp - 0x200]
    rdx = v5370;

    // 0x18103e471: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8675;

    // 0x18103e475: or rdi, qword ptr [rbp - 0x68]
    rdi = v7069;

    // 0x18103e479: or rdi, qword ptr [rbp - 0x128]
    rdi = v9468;

    // 0x18103e480: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6407;

    // 0x18103e487: mov rax, r9
    rax = v9482;

    // 0x18103e48a: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v5037;

    // 0x18103e494: or rdi, qword ptr [rbp - 0x60]
    rdi = t270;

    // 0x18103e498: imul rdi, rax
    rdi = t271;

    // 0x18103e49c: add rdx, rdi
    rdx = t272;

    // 0x18103e49f: mov rax, qword ptr [rbp - 0x50]
    rax = v5142;

    // 0x18103e4a3: sub rax, rdi
    rax = t273;

    // 0x18103e4a6: imul rax, qword ptr [rbp - 0xd0]
    rax = v9517;

    // 0x18103e4ae: add rax, rdx
    rax = t274;

    // 0x18103e4b5: mov rax, qword ptr [rbp - 0x48]
    rax = v5391;

    // 0x18103e4b9: mov rdx, rax
    rdx = v9548;

    // 0x18103e4bc: neg rdx
    rdx = t275;

    // 0x18103e4c5: sbb r11, r11
    r11 = t276;

    // 0x18103e4c8: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x18103e4cf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8167;

    // 0x18103e4d7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7264;

    // 0x18103e4db: sub rdi, rax
    rdi = t277;

    // 0x18103e4e2: mov rax, qword ptr [rbp - 0x88]
    rax = v7251;

    // 0x18103e4ef: sbb rax, r15
    rax = t278;

    // 0x18103e4f9: mov r14, qword ptr [rbp - 0x10]
    r14 = v8913;

    // 0x18103e4fd: mov rbx, r14
    rbx = v9629;

    // 0x18103e500: imul rbx, rax
    rbx = t279;

    // 0x18103e504: imul r14, rdi
    r14 = t280;

    // 0x18103e50c: mov r13, r14
    r13 = v9637;

    // 0x18103e50f: neg r13
    r13 = t281;

    // 0x18103e517: sbb rax, rbx
    rax = t282;

    // 0x18103e51a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8316;

    // 0x18103e526: sub rdx, r14
    rdx = t283;

    // 0x18103e529: sbb r11, rbx
    r11 = t284;

    // 0x18103e52c: mov rdi, r9
    rdi = v9482;

    // 0x18103e52f: add rdi, rdx
    rdi = v9685;

    // 0x18103e539: mov r9, r11
    r9 = v9693;

    // 0x18103e53c: adc r9, 0
    r9 = t285;

    // 0x18103e540: mov r14, qword ptr [rbp - 0xf8]
    r14 = v8645;

    // 0x18103e54f: mov r14, rcx
    r14 = v8972;

    // 0x18103e552: imul r14, r9
    r14 = v9724;

    // 0x18103e556: imul rcx, rdi
    rcx = v9703;

    // 0x18103e55a: mov rdi, rcx
    rdi = v9751;

    // 0x18103e55d: neg rdi
    rdi = t286;

    // 0x18103e560: sbb r15, r14
    r15 = t287;

    // 0x18103e567: mov r15, qword ptr [rbp - 0x108]
    r15 = v8776;

    // 0x18103e576: sub r13, rcx
    r13 = t288;

    // 0x18103e579: sbb rax, r14
    rax = t289;

    // 0x18103e57c: add r13, qword ptr [rbp - 0x80]
    r13 = t290;

    // 0x18103e580: adc rax, qword ptr [rbp - 0x88]
    rax = t291;

    // 0x18103e587: mov r15, qword ptr [rbp - 0x40]
    r15 = v9063;

    // 0x18103e593: add rdx, qword ptr [rbp - 0x78]
    rdx = t292;

    // 0x18103e597: adc r11, 0
    r11 = t293;

    // 0x18103e5a3: sub rdx, rcx
    rdx = t294;

    // 0x18103e5a6: sbb r11, r14
    r11 = t295;

    // 0x18103e5a9: sub rdx, r13
    rdx = v9866;

    // 0x18103e5ac: sbb r11, rax
    r11 = t296;

    // 0x18103e5af: mov r10, qword ptr [rbp - 0x70]
    r10 = v9187;

    // 0x18103e5b3: imul r11, r10
    r11 = t297;

    // 0x18103e5b7: imul rdx, r10
    rdx = t298;

    // 0x18103e5bb: sub rdi, r13
    rdi = v9757;

    // 0x18103e5be: mov r10, qword ptr [rbp - 0x18]
    r10 = v9765;

    // 0x18103e5c2: sbb r10, rax
    r10 = t299;

    // 0x18103e5cd: add rdi, qword ptr [rbp - 0xb0]
    rdi = t300;

    // 0x18103e5d4: adc r10, r9
    r10 = t301;

    // 0x18103e5d7: sub rdi, rdx
    rdi = t302;

    // 0x18103e5da: sbb r10, r11
    r10 = t303;

    // 0x18103e5dd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9327;

    // 0x18103e5e1: imul r10, rsi
    r10 = v9961;

    // 0x18103e5e5: imul rdi, rsi
    rdi = v9953;

    // 0x18103e5e9: add rcx, qword ptr [rbp - 0x48]
    rcx = t304;

    // 0x18103e5ed: adc r14, 0
    r14 = t305;

    // 0x18103e5f9: add rcx, qword ptr [rbp - 0x10]
    rcx = t306;

    // 0x18103e5fd: adc r14, rbx
    r14 = t307;

    // 0x18103e600: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9529;

    // 0x18103e60c: add rcx, r13
    rcx = v10006;

    // 0x18103e60f: adc r14, rax
    r14 = t308;

    // 0x18103e612: add rcx, rdx
    rcx = t309;

    // 0x18103e615: adc r14, r11
    r14 = t310;

    // 0x18103e618: add rcx, rdi
    rcx = t311;

    // 0x18103e61b: adc r14, r10
    r14 = t312;

    // 0x18103e62e: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6079;

    // 0x18103e635: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7535;

    // 0x18103e63c: sub rcx, rdx
    rcx = t313;

    // 0x18103e649: add rax, rcx
    rax = t314;

    // 0x18103e64c: mov r8, qword ptr [rbp - 0x60]
    r8 = v7717;

    // 0x18103e650: imul rax, r8
    rax = t315;

    // 0x18103e654: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8075;

    // 0x18103e65b: sub rcx, rdx
    rcx = t316;

    // 0x18103e65e: sub rcx, rax
    rcx = t317;

    // 0x18103e661: mov rsi, rcx
    rsi = v10143;

    // 0x18103e66e: add rcx, rsi
    rcx = t318;

    // 0x18103e671: add rdx, qword ptr [rbp - 0xa8]
    rdx = t319;

    // 0x18103e678: add rdx, rax
    rdx = t320;

    // 0x18103e685: add rax, rdx
    rax = t321;

    // 0x18103e688: mov r10, qword ptr [rbp - 0x170]
    r10 = v8018;

    // 0x18103e693: add rax, rcx
    rax = v10181;

    // 0x18103e6a8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6468;

    // 0x18103e6af: imul rax, rcx
    rax = t322;

    // 0x18103e6bd: imul rdx, rcx
    rdx = t323;

    // 0x18103e6cb: add rcx, rdx
    rcx = t324;

    // 0x18103e6ce: imul rcx, qword ptr [rbp - 0x28]
    rcx = v10230;

    // 0x18103e6d3: sub rdx, rcx
    rdx = t325;

    // 0x18103e6e0: add rsi, rdx
    rsi = t326;

    // 0x18103e6e3: imul rsi, qword ptr [rbp - 0x68]
    rsi = v10252;

    // 0x18103e6e8: sub rdx, rsi
    rdx = t327;

    // 0x18103e6f5: add rdi, rdx
    rdi = t328;

    // 0x18103e6f8: imul rdi, r8
    rdi = t329;

    // 0x18103e6fc: sub rdx, rdi
    rdx = t330;

    // 0x18103e709: add r8, rdx
    r8 = t331;

    // 0x18103e70c: imul r8, qword ptr [rbp - 0x98]
    r8 = v10296;

    // 0x18103e714: sub rdx, r8
    rdx = t332;

    // 0x18103e721: add r9, rdx
    r9 = t333;

    // 0x18103e728: add rax, qword ptr [rbp - 0x138]
    rax = t334;

    // 0x18103e72f: add rax, rcx
    rax = t335;

    // 0x18103e732: add rax, rsi
    rax = t336;

    // 0x18103e735: add rax, rdi
    rax = t337;

    // 0x18103e738: add rax, r8
    rax = t338;

    // 0x18103e73b: add rax, r9
    rax = v10362;

    // 0x18103e748: add rcx, rax
    rcx = t339;

    // 0x18103e74b: add rcx, qword ptr [rbp - 0x58]
    rcx = t340;

    // 0x18103e756: pop rbp
    rbp = v2057;

    // 0x18039871e: mov rsp, r12
    rsp = v9570;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9672;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9732;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9784;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8870;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t341;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10022;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t342;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10438;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10436;

    // 0x180185aad: mov rdx, rcx
    rdx = v10436;

    // 0x180185ab0: imul rdx, rax
    rdx = t343;

    // 0x180185ab4: mov r15, rdx
    r15 = v10590;

    // 0x180185ab7: shr r15, 0x20
    r15 = t344;

    // 0x180185abb: mov rcx, rdx
    rcx = v10590;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t345;

    // 0x180185ac2: shr r15, cl
    r15 = t346;

    // 0x180185ac5: xor r15, rdx
    r15 = t347;

    // 0x180185ac8: imul r15, rax
    r15 = t348;

    // 0x180185acc: xor r15, rbx
    r15 = t349;

    // 0x180185ad9: imul rax, r15
    rax = t350;

    // 0x180185ae4: neg rax
    rax = t351;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t352;

    // 0x180185b00: neg rax
    rax = t353;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t354;

    // 0x180185b1c: neg rax
    rax = t355;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t356;

    // 0x180185b38: neg rax
    rax = t357;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t358;

    // 0x180185b57: xor r8, rbx
    r8 = t359;

    // 0x180185b5a: xor r8, rax
    r8 = t360;

    // 0x180185b67: imul rax, r15
    rax = t361;

    // 0x180185b72: sub r9, rax
    r9 = t362;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t363;
    *(uint8_t*)0x7fff001fee4e = t364;
    *(uint8_t*)0x7fff001fee4d = t365;
    *(uint8_t*)0x7fff001fee4c = t366;
    *(uint8_t*)0x7fff001fee4b = t367;
    *(uint8_t*)0x7fff001fee4a = t368;
    *(uint8_t*)0x7fff001fee49 = t369;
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
    *(uint8_t*)0x7fff001fee7f = t370;
    *(uint8_t*)0x7fff001fee7e = t371;
    *(uint8_t*)0x7fff001fee7d = t372;
    *(uint8_t*)0x7fff001fee7c = t373;
    *(uint8_t*)0x7fff001fee7b = t374;
    *(uint8_t*)0x7fff001fee7a = t375;
    *(uint8_t*)0x7fff001fee79 = t376;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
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
    *(uint8_t*)0x7fff001feebf = t384;
    *(uint8_t*)0x7fff001feebe = t385;
    *(uint8_t*)0x7fff001feebd = t386;
    *(uint8_t*)0x7fff001feebc = t387;
    *(uint8_t*)0x7fff001feebb = t388;
    *(uint8_t*)0x7fff001feeba = t389;
    *(uint8_t*)0x7fff001feeb9 = t390;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t391;
    *(uint8_t*)0x7fff001feec6 = t392;
    *(uint8_t*)0x7fff001feec5 = t393;
    *(uint8_t*)0x7fff001feec4 = t394;
    *(uint8_t*)0x7fff001feec3 = t395;
    *(uint8_t*)0x7fff001feec2 = t396;
    *(uint8_t*)0x7fff001feec1 = t397;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t398;
    *(uint8_t*)0x7fff001feee6 = t399;
    *(uint8_t*)0x7fff001feee5 = t400;
    *(uint8_t*)0x7fff001feee4 = t401;
    *(uint8_t*)0x7fff001feee3 = t402;
    *(uint8_t*)0x7fff001feee2 = t403;
    *(uint8_t*)0x7fff001feee1 = t404;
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
    *(uint8_t*)0x7fff001feeff = t405;
    *(uint8_t*)0x7fff001feefe = t406;
    *(uint8_t*)0x7fff001feefd = t407;
    *(uint8_t*)0x7fff001feefc = t408;
    *(uint8_t*)0x7fff001feefb = t409;
    *(uint8_t*)0x7fff001feefa = t410;
    *(uint8_t*)0x7fff001feef9 = t411;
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
    *(uint8_t*)0x7fff001fef0f = t412;
    *(uint8_t*)0x7fff001fef0e = t413;
    *(uint8_t*)0x7fff001fef0d = t414;
    *(uint8_t*)0x7fff001fef0c = t415;
    *(uint8_t*)0x7fff001fef0b = t416;
    *(uint8_t*)0x7fff001fef0a = t417;
    *(uint8_t*)0x7fff001fef09 = t418;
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
    *(uint8_t*)0x7fff001fef37 = t419;
    *(uint8_t*)0x7fff001fef36 = t420;
    *(uint8_t*)0x7fff001fef35 = t421;
    *(uint8_t*)0x7fff001fef34 = t422;
    *(uint8_t*)0x7fff001fef33 = t423;
    *(uint8_t*)0x7fff001fef32 = t424;
    *(uint8_t*)0x7fff001fef31 = t425;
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
    *(uint8_t*)0x7fff001fef67 = t426;
    *(uint8_t*)0x7fff001fef66 = t427;
    *(uint8_t*)0x7fff001fef65 = t428;
    *(uint8_t*)0x7fff001fef64 = t429;
    *(uint8_t*)0x7fff001fef63 = t430;
    *(uint8_t*)0x7fff001fef62 = t431;
    *(uint8_t*)0x7fff001fef61 = t432;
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
    *(uint8_t*)0x7fff001fef7f = t433;
    *(uint8_t*)0x7fff001fef7e = t434;
    *(uint8_t*)0x7fff001fef7d = t435;
    *(uint8_t*)0x7fff001fef7c = t436;
    *(uint8_t*)0x7fff001fef7b = t437;
    *(uint8_t*)0x7fff001fef7a = t438;
    *(uint8_t*)0x7fff001fef79 = t439;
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
    *(uint8_t*)0x7fff001fefbf = t440;
    *(uint8_t*)0x7fff001fefbe = t441;
    *(uint8_t*)0x7fff001fefbd = t442;
    *(uint8_t*)0x7fff001fefbc = t443;
    *(uint8_t*)0x7fff001fefbb = t444;
    *(uint8_t*)0x7fff001fefba = t445;
    *(uint8_t*)0x7fff001fefb9 = t446;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c4337: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801ab12f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801ab140: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18103cf73: push rbp
    *(uint8_t*)0x7fff001fee37 = t440;
    *(uint8_t*)0x7fff001fee36 = t441;
    *(uint8_t*)0x7fff001fee35 = t442;
    *(uint8_t*)0x7fff001fee34 = t443;
    *(uint8_t*)0x7fff001fee33 = t444;
    *(uint8_t*)0x7fff001fee32 = t445;
    *(uint8_t*)0x7fff001fee31 = t446;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18103cf8f: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18103cfa2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2823;

    // 0x18103cfa8: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18103cfad: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103cfc8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2894;

    // 0x18103cfcc: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d0fa: cmp r14, rax
    *(bytes<0>*)<sym> = 0x876d604fd8006a4;

    // 0x18103d108: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3273;

    // 0x18103d12d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8a73dbd0646ae9df;

    // 0x18103d143: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8a73dbd0646ae9e0;

    // 0x18103d149: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3340;

    // 0x18103d15c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x97b90c305a6a5140;

    // 0x18103d162: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3370;

    // 0x18103d173: cmp r15, rax
    *(bytes<0>*)<sym> = 0x97b90c305a6a513f;

    // 0x18103d191: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3424;

    // 0x18103d199: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3437;

    // 0x18103d1a7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2b2871a1b6578bc7;

    // 0x18103d1bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2b2871a1b6578bc8;

    // 0x18103d1c3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3483;

    // 0x18103d1da: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3502;

    // 0x18103d1e5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3522;

    // 0x18103d1f0: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d21d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x18103d315: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d32a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3910;

    // 0x18103d341: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3962;

    // 0x18103d37d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4021;

    // 0x18103d3bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4104;

    // 0x18103d3fa: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v4171;

    // 0x18103d41c: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4208;

    // 0x18103d427: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xff;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xff;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v4227;

    // 0x18103d438: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4244;

    // 0x18103d440: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v4263;

    // 0x18103d454: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d46d: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d4cf: cmp rax, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v4421;

    // 0x18103d4fb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v4500;

    // 0x18103d520: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint64_t*)0x7fff001fed58 = v4567;

    // 0x18103d53d: cmp r12d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d553: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d5ae: cmp rsi, rax
    *(bytes<0>*)<sym> = v4737;

    // 0x18103d5dd: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xed;
    *(uint64_t*)0x7fff001fec00 = v4820;

    // 0x18103d5ec: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0xff;
    *(uint8_t*)0x7fff001fec0e = 0xff;
    *(uint8_t*)0x7fff001fec0d = 0xff;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0xff;
    *(uint8_t*)0x7fff001fec0a = 0xff;
    *(uint8_t*)0x7fff001fec09 = 0xff;
    *(uint64_t*)0x7fff001fec08 = v4841;

    // 0x18103d5fc: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0xa3;
    *(uint8_t*)0x7fff001fec12 = 0x99;
    *(uint8_t*)0x7fff001fec11 = 0x9d;
    *(uint64_t*)0x7fff001fec10 = v4858;

    // 0x18103d61b: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x1f;
    *(uint8_t*)0x7fff001fec1a = 0xe0;
    *(uint8_t*)0x7fff001fec19 = 0x9;
    *(uint64_t*)0x7fff001fec18 = v4903;

    // 0x18103d630: cmp edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x10;

    // 0x18103d644: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d6ab: mov qword ptr [rbp - 0x210], r15
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xed;
    *(uint64_t*)0x7fff001fec20 = v5068;

    // 0x18103d6b2: cmp rdi, rax
    *(bytes<0>*)<sym> = v5057;

    // 0x18103d6c0: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5110;

    // 0x18103d6d1: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5142;

    // 0x18103d6d5: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5037;

    // 0x18103d72d: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x1;
    *(uint8_t*)0x7fff001fec2b = 0x80;
    *(uint8_t*)0x7fff001fec2a = 0x2f;
    *(uint8_t*)0x7fff001fec29 = 0x23;
    *(uint64_t*)0x7fff001fec28 = v5256;

    // 0x18103d741: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xed;
    *(uint8_t*)0x7fff001feda6 = 0xb5;
    *(uint8_t*)0x7fff001feda5 = 0x3d;
    *(uint8_t*)0x7fff001feda4 = 0xbf;
    *(uint8_t*)0x7fff001feda3 = 0x63;
    *(uint8_t*)0x7fff001feda2 = 0xb3;
    *(uint8_t*)0x7fff001feda1 = 0x6a;
    *(uint64_t*)0x7fff001feda0 = v4878;

    // 0x18103d795: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0xa3;
    *(uint8_t*)0x7fff001fec36 = 0x32;
    *(uint8_t*)0x7fff001fec35 = 0xbf;
    *(uint8_t*)0x7fff001fec34 = 0x29;
    *(uint8_t*)0x7fff001fec33 = 0xa7;
    *(uint8_t*)0x7fff001fec32 = 0xeb;
    *(uint8_t*)0x7fff001fec31 = 0x6d;
    *(uint64_t*)0x7fff001fec30 = v5370;

    // 0x18103d7bf: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0xff;
    *(uint8_t*)0x7fff001fec45 = 0xff;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0xff;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xff;
    *(uint64_t*)0x7fff001fec40 = v5404;

    // 0x18103d7cd: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t447;

    // 0x18103d7d1: adc r10d, 0
    *(bytes<0>*)<sym> = t448;

    // 0x18103d7e2: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t449;
    *(uint8_t*)0x7fff001fec86 = t450;
    *(uint8_t*)0x7fff001fec85 = t451;
    *(uint8_t*)0x7fff001fec84 = t452;
    *(uint8_t*)0x7fff001fec83 = t453;
    *(uint8_t*)0x7fff001fec82 = t454;
    *(uint8_t*)0x7fff001fec81 = t455;
    *(uint64_t*)0x7fff001fec80 = v5461;

    // 0x18103d7ef: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t456;
    *(uint8_t*)0x7fff001fec6e = t457;
    *(uint8_t*)0x7fff001fec6d = t458;
    *(uint8_t*)0x7fff001fec6c = t459;
    *(uint8_t*)0x7fff001fec6b = t460;
    *(uint8_t*)0x7fff001fec6a = t461;
    *(uint8_t*)0x7fff001fec69 = t462;
    *(uint64_t*)0x7fff001fec68 = v5482;

    // 0x18103d818: lea r8d, [rax + 0x10]
    *(bytes<0>*)<sym> = t463;

    // 0x18103d81c: and r8d, 0xfffffff
    *(bytes<0>*)<sym> = t464;

    // 0x18103d82c: cmp r8d, 0x10
    *(bytes<0>*)<sym> = t465;

    // 0x18103d833: add r9d, ebx
    *(bytes<0>*)<sym> = t466;

    // 0x18103d843: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t467;
    *(uint8_t*)0x7fff001fedbe = t468;
    *(uint8_t*)0x7fff001fedbd = t469;
    *(uint8_t*)0x7fff001fedbc = t470;
    *(uint8_t*)0x7fff001fedbb = t471;
    *(uint8_t*)0x7fff001fedba = t472;
    *(uint8_t*)0x7fff001fedb9 = t473;
    *(uint64_t*)0x7fff001fedb8 = v5531;

    // 0x18103d84b: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t474;

    // 0x18103d869: movzx r8d, bl
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x18103d874: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t477;
    *(uint8_t*)0x7fff001fec96 = t478;
    *(uint8_t*)0x7fff001fec95 = t479;
    *(uint8_t*)0x7fff001fec94 = t480;
    *(uint8_t*)0x7fff001fec93 = t481;
    *(uint8_t*)0x7fff001fec92 = t482;
    *(uint8_t*)0x7fff001fec91 = t483;
    *(uint64_t*)0x7fff001fec90 = v5659;

    // 0x18103d87e: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t484;
    *(uint8_t*)0x7fff001fec8e = t485;
    *(uint8_t*)0x7fff001fec8d = t486;
    *(uint8_t*)0x7fff001fec8c = t487;
    *(uint8_t*)0x7fff001fec8b = t488;
    *(uint8_t*)0x7fff001fec8a = t489;
    *(uint8_t*)0x7fff001fec89 = t490;
    *(uint64_t*)0x7fff001fec88 = v5452;

    // 0x18103d888: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t491;
    *(uint8_t*)0x7fff001fec76 = t492;
    *(uint8_t*)0x7fff001fec75 = t493;
    *(uint8_t*)0x7fff001fec74 = t494;
    *(uint8_t*)0x7fff001fec73 = t495;
    *(uint8_t*)0x7fff001fec72 = t496;
    *(uint8_t*)0x7fff001fec71 = t497;
    *(uint64_t*)0x7fff001fec70 = v5690;

    // 0x18103d895: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t498;
    *(uint8_t*)0x7fff001fec7e = t499;
    *(uint8_t*)0x7fff001fec7d = t500;
    *(uint8_t*)0x7fff001fec7c = t501;
    *(uint8_t*)0x7fff001fec7b = t502;
    *(uint8_t*)0x7fff001fec7a = t503;
    *(uint8_t*)0x7fff001fec79 = t504;
    *(uint64_t*)0x7fff001fec78 = v5711;

    // 0x18103d8b7: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t505;
    *(uint8_t*)0x7fff001fee1e = t506;
    *(uint8_t*)0x7fff001fee1d = t507;
    *(uint8_t*)0x7fff001fee1c = t508;
    *(uint8_t*)0x7fff001fee1b = t509;
    *(uint8_t*)0x7fff001fee1a = t510;
    *(uint8_t*)0x7fff001fee19 = t511;
    *(uint64_t*)0x7fff001fee18 = v5772;

    // 0x18103d8c1: mov qword ptr [rbp - 0x1d8], rbx
    *(uint8_t*)0x7fff001fec5f = t512;
    *(uint8_t*)0x7fff001fec5e = t513;
    *(uint8_t*)0x7fff001fec5d = t514;
    *(uint8_t*)0x7fff001fec5c = t515;
    *(uint8_t*)0x7fff001fec5b = t516;
    *(uint8_t*)0x7fff001fec5a = t517;
    *(uint8_t*)0x7fff001fec59 = t518;
    *(uint64_t*)0x7fff001fec58 = v5793;

    // 0x18103d8e2: mov qword ptr [rbp - 0x1e0], r15
    *(uint8_t*)0x7fff001fec57 = t519;
    *(uint8_t*)0x7fff001fec56 = t520;
    *(uint8_t*)0x7fff001fec55 = t521;
    *(uint8_t*)0x7fff001fec54 = t522;
    *(uint8_t*)0x7fff001fec53 = t523;
    *(uint8_t*)0x7fff001fec52 = t524;
    *(uint8_t*)0x7fff001fec51 = t525;
    *(uint64_t*)0x7fff001fec50 = v5854;

    // 0x18103d8ec: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t526;
    *(uint8_t*)0x7fff001fec66 = t527;
    *(uint8_t*)0x7fff001fec65 = t528;
    *(uint8_t*)0x7fff001fec64 = t529;
    *(uint8_t*)0x7fff001fec63 = t530;
    *(uint8_t*)0x7fff001fec62 = t531;
    *(uint8_t*)0x7fff001fec61 = t532;
    *(uint64_t*)0x7fff001fec60 = v5873;

    // 0x18103d928: mov ecx, edi
    *(bytes<0>*)<sym> = t533;

    // 0x18103d950: mov ecx, edi
    *(bytes<0>*)<sym> = t534;

    // 0x18103d986: mov ecx, edi
    *(bytes<0>*)<sym> = t535;

    // 0x18103d995: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = t536;
    *(uint8_t*)0x7fff001fec4e = t537;
    *(uint8_t*)0x7fff001fec4d = t538;
    *(uint8_t*)0x7fff001fec4c = t539;
    *(uint8_t*)0x7fff001fec4b = t540;
    *(uint8_t*)0x7fff001fec4a = t541;
    *(uint8_t*)0x7fff001fec49 = t542;
    *(uint64_t*)0x7fff001fec48 = v6079;

    // 0x18103d9b8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t543;

    // 0x18103d9bf: mov r10d, edi
    *(bytes<0>*)<sym> = t544;

    // 0x18103d9c2: mov dword ptr [rbp - 0x11c], edi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = t545;
    *(uint32_t*)0x7fff001fed14 = t544;

    // 0x18103d9d5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t546;
    *(uint8_t*)0x7fff001fedee = t547;
    *(uint8_t*)0x7fff001feded = t548;
    *(uint8_t*)0x7fff001fedec = t549;
    *(uint8_t*)0x7fff001fedeb = t550;
    *(uint8_t*)0x7fff001fedea = t551;
    *(uint8_t*)0x7fff001fede9 = t552;
    *(uint64_t*)0x7fff001fede8 = v5391;

    // 0x18103d9ef: mov ecx, edi
    *(bytes<0>*)<sym> = t553;

    // 0x18103da0a: cmp r14, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x18103da10: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = t555;
    *(uint32_t*)0x7fff001fed18 = t556;

    // 0x18103da39: mov ecx, edi
    *(bytes<0>*)<sym> = t557;

    // 0x18103da48: and eax, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x18103da4e: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t559;
    *(uint8_t*)0x7fff001fed62 = t560;
    *(uint8_t*)0x7fff001fed61 = t561;
    *(uint32_t*)0x7fff001fed60 = v6306;

    // 0x18103da60: cmp r14, rcx
    *(bytes<0>*)<sym> = t562;

    // 0x18103da66: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t563;

    // 0x18103da8e: mov ecx, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x18103dabd: mov ecx, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x18103dad6: and ecx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x18103dad8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t566;
    *(uint8_t*)0x7fff001fed06 = t567;
    *(uint8_t*)0x7fff001fed05 = t568;
    *(uint8_t*)0x7fff001fed04 = t569;
    *(uint8_t*)0x7fff001fed03 = t570;
    *(uint8_t*)0x7fff001fed02 = t571;
    *(uint8_t*)0x7fff001fed01 = t572;
    *(uint64_t*)0x7fff001fed00 = v6468;

    // 0x18103db00: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6511;

    // 0x18103db17: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xba5548069e52e556;

    // 0x18103db1d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6552;

    // 0x18103db3f: mov ecx, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x18103db5e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x351aacbec0a34fa1;

    // 0x18103db65: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18103db76: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v6407;

    // 0x18103db8e: mov ecx, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x18103dbb8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe6a28443ae7477a3;

    // 0x18103dbc1: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18103dbe5: mov ecx, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x18103dc14: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6853;

    // 0x18103dc55: mov ecx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x18103dc60: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t574;
    *(uint8_t*)0x7fff001fedde = t575;
    *(uint8_t*)0x7fff001feddd = t576;
    *(uint8_t*)0x7fff001feddc = t577;
    *(uint8_t*)0x7fff001feddb = t578;
    *(uint8_t*)0x7fff001fedda = t579;
    *(uint8_t*)0x7fff001fedd9 = t580;
    *(uint64_t*)0x7fff001fedd8 = v6943;

    // 0x18103dc8a: mov ecx, esi
    *(bytes<0>*)<sym> = t581;

    // 0x18103dca5: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x36;

    // 0x18103dcc3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7069;

    // 0x18103dce1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t582;
    *(uint8_t*)0x7fff001fecae = t583;
    *(uint8_t*)0x7fff001fecad = t584;
    *(uint8_t*)0x7fff001fecac = t585;
    *(uint8_t*)0x7fff001fecab = t586;
    *(uint8_t*)0x7fff001fecaa = t587;
    *(uint8_t*)0x7fff001feca9 = t588;
    *(uint64_t*)0x7fff001feca8 = v7104;

    // 0x18103dcec: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v7122;

    // 0x18103dd13: mov ecx, edi
    *(bytes<0>*)<sym> = t589;

    // 0x18103dd22: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1c;
    *(uint8_t*)0x7fff001fed8e = 0xee;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0x12;
    *(uint8_t*)0x7fff001fed89 = 0x21;
    *(uint64_t*)0x7fff001fed88 = v7182;

    // 0x18103dd2d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t590;
    *(uint8_t*)0x7fff001fecce = t591;
    *(uint8_t*)0x7fff001feccd = t592;
    *(uint8_t*)0x7fff001feccc = t593;
    *(uint8_t*)0x7fff001feccb = t594;
    *(uint8_t*)0x7fff001fecca = t595;
    *(uint8_t*)0x7fff001fecc9 = t596;
    *(uint64_t*)0x7fff001fecc8 = v7195;

    // 0x18103dd42: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t597;
    *(uint8_t*)0x7fff001fecd6 = t598;
    *(uint8_t*)0x7fff001fecd5 = t599;
    *(uint8_t*)0x7fff001fecd4 = t600;
    *(uint8_t*)0x7fff001fecd3 = t601;
    *(uint8_t*)0x7fff001fecd2 = t602;
    *(uint8_t*)0x7fff001fecd1 = t603;
    *(uint64_t*)0x7fff001fecd0 = v7210;

    // 0x18103dd50: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7223;

    // 0x18103dd5e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7236;

    // 0x18103dd73: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v7251;

    // 0x18103dd81: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v7264;

    // 0x18103dd90: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fece7 = t604;
    *(uint8_t*)0x7fff001fece6 = t605;
    *(uint8_t*)0x7fff001fece5 = t606;
    *(uint8_t*)0x7fff001fece4 = t607;
    *(uint8_t*)0x7fff001fece3 = t608;
    *(uint8_t*)0x7fff001fece2 = t609;
    *(uint8_t*)0x7fff001fece1 = t610;
    *(uint64_t*)0x7fff001fece0 = v7249;

    // 0x18103ddab: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t611;
    *(uint8_t*)0x7fff001fecb6 = t612;
    *(uint8_t*)0x7fff001fecb5 = t613;
    *(uint8_t*)0x7fff001fecb4 = t614;
    *(uint8_t*)0x7fff001fecb3 = t615;
    *(uint8_t*)0x7fff001fecb2 = t616;
    *(uint8_t*)0x7fff001fecb1 = t617;
    *(uint64_t*)0x7fff001fecb0 = v7312;

    // 0x18103ddb5: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t618;
    *(uint8_t*)0x7fff001fee2e = t618;

    // 0x18103dddb: mov ecx, esi
    *(bytes<0>*)<sym> = t619;

    // 0x18103dde7: mov r10d, r9d
    *(bytes<0>*)<sym> = t620;

    // 0x18103de02: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t621;
    *(uint8_t*)0x7fff001fecbe = t622;
    *(uint8_t*)0x7fff001fecbd = t623;
    *(uint8_t*)0x7fff001fecbc = t624;
    *(uint8_t*)0x7fff001fecbb = t625;
    *(uint8_t*)0x7fff001fecba = t626;
    *(uint8_t*)0x7fff001fecb9 = t627;
    *(uint64_t*)0x7fff001fecb8 = v7425;

    // 0x18103de0c: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t628;

    // 0x18103de35: mov ecx, esi
    *(bytes<0>*)<sym> = t629;

    // 0x18103de4c: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v7499;

    // 0x18103de6e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t630;
    *(uint8_t*)0x7fff001fed4e = t631;
    *(uint8_t*)0x7fff001fed4d = t632;
    *(uint8_t*)0x7fff001fed4c = t633;
    *(uint8_t*)0x7fff001fed4b = t634;
    *(uint8_t*)0x7fff001fed4a = t635;
    *(uint8_t*)0x7fff001fed49 = t636;
    *(uint64_t*)0x7fff001fed48 = v7535;

    // 0x18103de7f: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = t637;
    *(uint8_t*)0x7fff001fecde = t638;
    *(uint8_t*)0x7fff001fecdd = t639;
    *(uint8_t*)0x7fff001fecdc = t640;
    *(uint8_t*)0x7fff001fecdb = t641;
    *(uint8_t*)0x7fff001fecda = t642;
    *(uint8_t*)0x7fff001fecd9 = t643;
    *(uint64_t*)0x7fff001fecd8 = v7086;

    // 0x18103df11: movzx eax, r10b
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x18103df15: and eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t646;

    // 0x18103df1b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t647;
    *(uint8_t*)0x7fff001fedd6 = t648;
    *(uint8_t*)0x7fff001fedd5 = t649;
    *(uint8_t*)0x7fff001fedd4 = t650;
    *(uint8_t*)0x7fff001fedd3 = t651;
    *(uint8_t*)0x7fff001fedd2 = t652;
    *(uint8_t*)0x7fff001fedd1 = t653;
    *(uint64_t*)0x7fff001fedd0 = v7717;

    // 0x18103df48: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7770;

    // 0x18103df62: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa67eeea545821034;

    // 0x18103df68: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18103dfb3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8be7b9d776f74cf5;

    // 0x18103dfbb: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18103dffb: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd233b9af93d6e8a1;

    // 0x18103e006: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18103e049: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xe3;
    *(uint8_t*)0x7fff001fed46 = 0x90;
    *(uint8_t*)0x7fff001fed45 = 0xab;
    *(uint8_t*)0x7fff001fed44 = 0xa0;
    *(uint8_t*)0x7fff001fed43 = 0x29;
    *(uint8_t*)0x7fff001fed42 = 0xc9;
    *(uint8_t*)0x7fff001fed41 = 0xda;
    *(uint64_t*)0x7fff001fed40 = v8075;

    // 0x18103e08f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t654;
    *(uint8_t*)0x7fff001fedde = t655;
    *(uint8_t*)0x7fff001feddd = t656;
    *(uint8_t*)0x7fff001feddc = t657;
    *(uint8_t*)0x7fff001feddb = t658;
    *(uint8_t*)0x7fff001fedda = t659;
    *(uint8_t*)0x7fff001fedd9 = t660;
    *(uint64_t*)0x7fff001fedd8 = v8167;

    // 0x18103e0ab: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8208;

    // 0x18103e0af: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t661;

    // 0x18103e0b2: and ecx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t662;

    // 0x18103e0ce: and ecx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x18103e0d4: or ecx, r10d
    *(bytes<0>*)<sym> = t664;

    // 0x18103e0da: and edx, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x18103e0ed: and edx, 1
    *(bytes<0>*)<sym> = t666;

    // 0x18103e0fa: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t667;
    *(uint8_t*)0x7fff001fed36 = t668;
    *(uint8_t*)0x7fff001fed35 = t669;
    *(uint8_t*)0x7fff001fed34 = t670;
    *(uint8_t*)0x7fff001fed33 = t671;
    *(uint8_t*)0x7fff001fed32 = t672;
    *(uint8_t*)0x7fff001fed31 = t673;
    *(uint64_t*)0x7fff001fed30 = v8316;

    // 0x18103e208: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t674;
    *(uint8_t*)0x7fff001fed3e = t675;
    *(uint8_t*)0x7fff001fed3d = t676;
    *(uint8_t*)0x7fff001fed3c = t677;
    *(uint8_t*)0x7fff001fed3b = t678;
    *(uint8_t*)0x7fff001fed3a = t679;
    *(uint8_t*)0x7fff001fed39 = t680;
    *(uint64_t*)0x7fff001fed38 = v8645;

    // 0x18103e224: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8675;

    // 0x18103e239: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8018;

    // 0x18103e243: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8718;

    // 0x18103e25c: movzx eax, al
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x18103e269: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t683;
    *(uint8_t*)0x7fff001fed2e = t684;
    *(uint8_t*)0x7fff001fed2d = t685;
    *(uint8_t*)0x7fff001fed2c = t686;
    *(uint8_t*)0x7fff001fed2b = t687;
    *(uint8_t*)0x7fff001fed2a = t688;
    *(uint8_t*)0x7fff001fed29 = t689;
    *(uint64_t*)0x7fff001fed28 = v8776;

    // 0x18103e288: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8811;

    // 0x18103e2b9: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t563;

    // 0x18103e2c2: movzx r9d, al
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x18103e2c6: and r9d, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t692;

    // 0x18103e2cd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t693;
    *(uint8_t*)0x7fff001fee26 = t694;
    *(uint8_t*)0x7fff001fee25 = t695;
    *(uint8_t*)0x7fff001fee24 = t696;
    *(uint8_t*)0x7fff001fee23 = t697;
    *(uint8_t*)0x7fff001fee22 = t698;
    *(uint8_t*)0x7fff001fee21 = t699;
    *(uint64_t*)0x7fff001fee20 = v8913;

    // 0x18103e34f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9063;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t628;

    // 0x18103e37b: movzx edi, r9b
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x18103e383: and r9d, edi
    *(bytes<0>*)<sym> = t702;

    // 0x18103e386: or r9d, eax
    *(bytes<0>*)<sym> = t703;

    // 0x18103e3c9: mov dword ptr [r9 + rdi], eax
    *(uint32_t*)0x7fff001fece0 = 0x9;

    // 0x18103e3cd: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t704;
    *(uint8_t*)0x7fff001fedc6 = t705;
    *(uint8_t*)0x7fff001fedc5 = t706;
    *(uint8_t*)0x7fff001fedc4 = t707;
    *(uint8_t*)0x7fff001fedc3 = t708;
    *(uint8_t*)0x7fff001fedc2 = t709;
    *(uint8_t*)0x7fff001fedc1 = t710;
    *(uint64_t*)0x7fff001fedc0 = v9187;

    // 0x18103e427: mov qword ptr [r9 + rax], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x80;
    *(uint8_t*)0x7fff001fece2 = 0x2f;
    *(uint8_t*)0x7fff001fece1 = 0x23;
    *(uint64_t*)0x7fff001fece0 = v9352;

    // 0x18103e431: movsd xmm0, qword ptr [rbp - 0x1d0]
    *(bytes<0>*)<sym> = t711;

    // 0x18103e43f: movsd xmm1, qword ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = t712;

    // 0x18103e447: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9327;

    // 0x18103e459: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t713;

    // 0x18103e46d: movups xmmword ptr [rax + rdx], xmm1
    *(uint8_t*)0x7fff001ff26f = t526;
    *(uint8_t*)0x7fff001ff26e = t527;
    *(uint8_t*)0x7fff001ff26d = t528;
    *(uint8_t*)0x7fff001ff26c = t529;
    *(uint8_t*)0x7fff001ff26b = t530;
    *(uint8_t*)0x7fff001ff26a = t531;
    *(uint8_t*)0x7fff001ff269 = t532;
    *(uint8_t*)0x7fff001ff268 = t714;
    *(uint8_t*)0x7fff001ff267 = t519;
    *(uint8_t*)0x7fff001ff266 = t520;
    *(uint8_t*)0x7fff001ff265 = t521;
    *(uint8_t*)0x7fff001ff264 = t522;
    *(uint8_t*)0x7fff001ff263 = t523;
    *(uint8_t*)0x7fff001ff262 = t524;
    *(uint8_t*)0x7fff001ff261 = t525;
    *(uint128_t*)0x7fff001ff260 = v9440;

    // 0x18103e4b1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t715;
    *(uint8_t*)0x7fff001fede6 = t716;
    *(uint8_t*)0x7fff001fede5 = t717;
    *(uint8_t*)0x7fff001fede4 = t718;
    *(uint8_t*)0x7fff001fede3 = t719;
    *(uint8_t*)0x7fff001fede2 = t720;
    *(uint8_t*)0x7fff001fede1 = t721;
    *(uint64_t*)0x7fff001fede0 = v9529;

    // 0x18103e4d3: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t722;
    *(uint8_t*)0x7fff001fee46 = t723;
    *(uint8_t*)0x7fff001fee45 = t724;
    *(uint8_t*)0x7fff001fee44 = t725;
    *(uint8_t*)0x7fff001fee43 = t726;
    *(uint8_t*)0x7fff001fee42 = t727;
    *(uint8_t*)0x7fff001fee41 = t728;
    *(uint64_t*)0x7fff001fee40 = v9572;

    // 0x18103e4de: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t729;
    *(uint8_t*)0x7fff001fedb6 = t730;
    *(uint8_t*)0x7fff001fedb5 = t731;
    *(uint8_t*)0x7fff001fedb4 = t732;
    *(uint8_t*)0x7fff001fedb3 = t733;
    *(uint8_t*)0x7fff001fedb2 = t734;
    *(uint8_t*)0x7fff001fedb1 = t735;
    *(uint64_t*)0x7fff001fedb0 = v9587;

    // 0x18103e4f2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t736;
    *(uint8_t*)0x7fff001fedae = t737;
    *(uint8_t*)0x7fff001fedad = t738;
    *(uint8_t*)0x7fff001fedac = t739;
    *(uint8_t*)0x7fff001fedab = t740;
    *(uint8_t*)0x7fff001fedaa = t741;
    *(uint8_t*)0x7fff001feda9 = t742;
    *(uint64_t*)0x7fff001feda8 = v9610;

    // 0x18103e508: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t743;
    *(uint8_t*)0x7fff001fee26 = t744;
    *(uint8_t*)0x7fff001fee25 = t745;
    *(uint8_t*)0x7fff001fee24 = t746;
    *(uint8_t*)0x7fff001fee23 = t747;
    *(uint8_t*)0x7fff001fee22 = t748;
    *(uint8_t*)0x7fff001fee21 = t749;
    *(uint64_t*)0x7fff001fee20 = v9637;

    // 0x18103e521: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t750;
    *(uint8_t*)0x7fff001feebe = t751;
    *(uint8_t*)0x7fff001feebd = t752;
    *(uint8_t*)0x7fff001feebc = t753;
    *(uint8_t*)0x7fff001feebb = t754;
    *(uint8_t*)0x7fff001feeba = t755;
    *(uint8_t*)0x7fff001feeb9 = t756;
    *(uint64_t*)0x7fff001feeb8 = v9672;

    // 0x18103e532: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t757;
    *(uint8_t*)0x7fff001fed86 = t758;
    *(uint8_t*)0x7fff001fed85 = t759;
    *(uint8_t*)0x7fff001fed84 = t760;
    *(uint8_t*)0x7fff001fed83 = t761;
    *(uint8_t*)0x7fff001fed82 = t762;
    *(uint8_t*)0x7fff001fed81 = t763;
    *(uint64_t*)0x7fff001fed80 = v9703;

    // 0x18103e547: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t764;
    *(uint8_t*)0x7fff001feec6 = t765;
    *(uint8_t*)0x7fff001feec5 = t766;
    *(uint8_t*)0x7fff001feec4 = t767;
    *(uint8_t*)0x7fff001feec3 = t768;
    *(uint8_t*)0x7fff001feec2 = t769;
    *(uint8_t*)0x7fff001feec1 = t770;
    *(uint64_t*)0x7fff001feec0 = v9732;

    // 0x18103e563: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t771;
    *(uint8_t*)0x7fff001fee1e = t772;
    *(uint8_t*)0x7fff001fee1d = t773;
    *(uint8_t*)0x7fff001fee1c = t774;
    *(uint8_t*)0x7fff001fee1b = t775;
    *(uint8_t*)0x7fff001fee1a = t776;
    *(uint8_t*)0x7fff001fee19 = t777;
    *(uint64_t*)0x7fff001fee18 = v9765;

    // 0x18103e56e: mov qword ptr [r12 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t778;
    *(uint8_t*)0x7fff001feefe = t779;
    *(uint8_t*)0x7fff001feefd = t780;
    *(uint8_t*)0x7fff001feefc = t781;
    *(uint8_t*)0x7fff001feefb = t782;
    *(uint8_t*)0x7fff001feefa = t783;
    *(uint8_t*)0x7fff001feef9 = t784;
    *(uint64_t*)0x7fff001feef8 = v9784;

    // 0x18103e59b: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t785;
    *(uint8_t*)0x7fff001fef36 = t786;
    *(uint8_t*)0x7fff001fef35 = t787;
    *(uint8_t*)0x7fff001fef34 = t788;
    *(uint8_t*)0x7fff001fef33 = t789;
    *(uint8_t*)0x7fff001fef32 = t790;
    *(uint8_t*)0x7fff001fef31 = t791;
    *(uint64_t*)0x7fff001fef30 = v8870;

    // 0x18103e5c5: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = t792;
    *(uint8_t*)0x7fff001fef8e = t793;
    *(uint8_t*)0x7fff001fef8d = t794;
    *(uint8_t*)0x7fff001fef8c = t795;
    *(uint8_t*)0x7fff001fef8b = t796;
    *(uint8_t*)0x7fff001fef8a = t797;
    *(uint8_t*)0x7fff001fef89 = t798;
    *(uint64_t*)0x7fff001fef88 = v9432;

    // 0x18103e5f1: mov qword ptr [r12 + 0x140], r8
    *(uint8_t*)0x7fff001fef87 = t799;
    *(uint8_t*)0x7fff001fef86 = t800;
    *(uint8_t*)0x7fff001fef85 = t801;
    *(uint8_t*)0x7fff001fef84 = t802;
    *(uint8_t*)0x7fff001fef83 = t803;
    *(uint8_t*)0x7fff001fef82 = t804;
    *(uint8_t*)0x7fff001fef81 = t805;
    *(uint64_t*)0x7fff001fef80 = v9424;

    // 0x18103e604: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t806;
    *(uint8_t*)0x7fff001fefb6 = t807;
    *(uint8_t*)0x7fff001fefb5 = t808;
    *(uint8_t*)0x7fff001fefb4 = t809;
    *(uint8_t*)0x7fff001fefb3 = t810;
    *(uint8_t*)0x7fff001fefb2 = t811;
    *(uint8_t*)0x7fff001fefb1 = t812;
    *(uint64_t*)0x7fff001fefb0 = v10022;

    // 0x18103e61e: mov qword ptr [r12 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t813;
    *(uint8_t*)0x7fff001fefce = t814;
    *(uint8_t*)0x7fff001fefcd = t815;
    *(uint8_t*)0x7fff001fefcc = t816;
    *(uint8_t*)0x7fff001fefcb = t817;
    *(uint8_t*)0x7fff001fefca = t818;
    *(uint8_t*)0x7fff001fefc9 = t819;
    *(uint64_t*)0x7fff001fefc8 = v10075;

    // 0x18103e626: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = t820;
    *(uint8_t*)0x7fff001fefc6 = t821;
    *(uint8_t*)0x7fff001fefc5 = t822;
    *(uint8_t*)0x7fff001fefc4 = t823;
    *(uint8_t*)0x7fff001fefc3 = t824;
    *(uint8_t*)0x7fff001fefc2 = t825;
    *(uint8_t*)0x7fff001fefc1 = t826;
    *(uint64_t*)0x7fff001fefc0 = v10067;

    // 0x18103e696: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t827;
    *(uint8_t*)0x7fff001fefde = t828;
    *(uint8_t*)0x7fff001fefdd = t829;
    *(uint8_t*)0x7fff001fefdc = t830;
    *(uint8_t*)0x7fff001fefdb = t831;
    *(uint8_t*)0x7fff001fefda = t832;
    *(uint8_t*)0x7fff001fefd9 = t833;
    *(uint64_t*)0x7fff001fefd8 = v10195;

    // 0x180398721: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x180398726;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t834;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t835;

    // 0x18039872e: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x180398733;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t836;
    *(uint8_t*)0x7fff001feff6 = t837;
    *(uint8_t*)0x7fff001feff5 = t838;
    *(uint8_t*)0x7fff001feff4 = t839;
    *(uint8_t*)0x7fff001feff3 = t840;
    *(uint8_t*)0x7fff001feff2 = t841;
    *(uint8_t*)0x7fff001feff1 = t842;
    *(uint64_t*)0x7fff001feff0 = v10444;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t843;
    *(uint8_t*)0x7fff001fefee = t844;
    *(uint8_t*)0x7fff001fefed = t845;
    *(uint8_t*)0x7fff001fefec = t846;
    *(uint8_t*)0x7fff001fefeb = t847;
    *(uint8_t*)0x7fff001fefea = t848;
    *(uint8_t*)0x7fff001fefe9 = t849;
    *(uint64_t*)0x7fff001fefe8 = v10448;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10458;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t850;
    *(uint8_t*)0x7fff001fefde = t851;
    *(uint8_t*)0x7fff001fefdd = t852;
    *(uint8_t*)0x7fff001fefdc = t853;
    *(uint8_t*)0x7fff001fefdb = t854;
    *(uint8_t*)0x7fff001fefda = t855;
    *(uint8_t*)0x7fff001fefd9 = t856;
    *(uint64_t*)0x7fff001fefd8 = v10464;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t857;
    *(uint8_t*)0x7fff001fefd6 = t858;
    *(uint8_t*)0x7fff001fefd5 = t859;
    *(uint8_t*)0x7fff001fefd4 = t860;
    *(uint8_t*)0x7fff001fefd3 = t861;
    *(uint8_t*)0x7fff001fefd2 = t862;
    *(uint8_t*)0x7fff001fefd1 = t863;
    *(uint64_t*)0x7fff001fefd0 = v10422;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t864;
    *(uint8_t*)0x7fff001fefce = t865;
    *(uint8_t*)0x7fff001fefcd = t866;
    *(uint8_t*)0x7fff001fefcc = t867;
    *(uint8_t*)0x7fff001fefcb = t868;
    *(uint8_t*)0x7fff001fefca = t869;
    *(uint8_t*)0x7fff001fefc9 = t870;
    *(uint64_t*)0x7fff001fefc8 = v10456;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;
```
