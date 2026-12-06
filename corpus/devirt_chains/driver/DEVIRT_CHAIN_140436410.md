# Devirtualized pseudocode — chain driver_140436410

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140436410` |
| seed | `0x6aa8cff6f9ddc987` |
| insns_emulated | `1331` |
| expected_insns | `1223` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1188 |
| raw mem_writes | 1349 |
| stmts after lifting | 2537 |
| constant-only writes before fold | 1419 |
| constant-only writes after fold  | 1419 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 817 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2997 + v2794)
    t2 = (v2999 + v2990)
    t3 = (v3245 - v3243)
    t4 = (v4248 - v3243)
    t5 = (v4250 + v4241)
    t6 = (v4266 + v4258)
    t7 = (v5470 ^ v5466)
    t8 = (v5472 * v5466)
    t9 = (v5483 >> 0x3c)
   t10 = (v5492 >> 0x20)
   t11 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
   t12 = (v5510 ^ v5508)
   t13 = (v5512 * v5508)
   t14 = (v5523 >> 0x3c)
   t15 = (v5532 >> 0x20)
   t16 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
   t17 = (v5501 ^ v5479)
   t18 = (v5548 * v5466)
   t19 = (v5541 ^ v5519)
   t20 = (v5559 * v5508)
   t21 = (v5572 ^ v5570)
   t22 = (v5574 * v5570)
   t23 = (v5585 >> 0x3c)
   t24 = (v5594 >> 0x20)
   t25 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
   t26 = (v5603 ^ v5581)
   t27 = (v5610 * v5570)
   t28 = (v5617 ^ v5566)
   t29 = (v5630 ^ v5628)
   t30 = (v5632 * v5628)
   t31 = (v5643 >> 0x3c)
   t32 = (v5652 >> 0x20)
   t33 = (v5654 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
   t34 = (v5668 ^ v5621)
   t35 = (v5661 ^ v5639)
   t36 = (v5677 * v5628)
   t37 = (v5684 ^ v5566)
   t38 = (v5695 ^ v5688)
   t39 = (v5555 ^ v5566)
   t40 = (v5722 + v5704)
   t41 = (v5697 | v5670)
   t42 = concat(0x0, ((v5744 == 1) ? 0x1 : 0x0))
   t43 = (v5750 ^ v5748)
   t44 = (v5752 * v5748)
   t45 = (v5763 >> 0x3c)
   t46 = (v5772 >> 0x20)
   t47 = (v5774 >> (zext<64>(extract<7:0>(v5765)) & 0x3f))
   t48 = (v5781 ^ v5759)
   t49 = (v5788 * v5748)
   t50 = (v5795 ^ v5566)
   t51 = concat(0x0, ((v5814 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5820)
   t53 = (v5724 * v5828)
   t54 = (v6117 - v6102)
   t55 = (v6140 + v6102)
   t56 = (v6260 - v6267)
   t57 = (v6287 ^ v6283)
   t58 = (v6289 * v6283)
   t59 = (v6300 >> 0x3c)
   t60 = (v6309 >> 0x20)
   t61 = (v6311 >> (zext<64>(extract<7:0>(v6302)) & 0x3f))
   t62 = (v6325 + v6275)
   t63 = (v6318 ^ v6296)
   t64 = (v6335 * v6283)
   t65 = (v6348 ^ v6346)
   t66 = (v6352 * v6346)
   t67 = (v6363 >> 0x3c)
   t68 = (v6372 >> 0x20)
   t69 = (v6374 >> (zext<64>(extract<7:0>(v6365)) & 0x3f))
   t70 = (v6381 ^ v6359)
   t71 = (v6388 * v6346)
   t72 = (v6395 ^ v6342)
   t73 = (v6406 ^ v6399)
   t74 = (v6285 ^ v6415)
   t75 = (v6428 * v6415)
   t76 = (v6439 >> 0x3c)
   t77 = (v6448 >> 0x20)
   t78 = (v6450 >> (zext<64>(extract<7:0>(v6441)) & 0x3f))
   t79 = (v6457 ^ v6435)
   t80 = (v6464 * v6415)
   t81 = (v6471 ^ v6342)
   t82 = (v6484 ^ v6482)
   t83 = (v6486 * v6482)
   t84 = (v6497 >> 0x3c)
   t85 = (v6506 >> 0x20)
   t86 = (v6508 >> (zext<64>(extract<7:0>(v6499)) & 0x3f))
   t87 = (v6522 ^ v6475)
   t88 = (v6524 | v6408)
   t89 = (v6515 ^ v6493)
   t90 = (v6538 * v6482)
   t91 = (v6545 ^ v6342)
   t92 = (v6556 ^ v6549)
   t93 = (v6558 | v6531)
   t94 = concat(0x0, ((v6581 == 0) ? 0x1 : 0x0))
   t95 = (v6660 - v6585)
   t96 = (v6644 - v6676)
   t97 = (v6686 + v6678)
   t98 = -(v6676)
   t99 = (v6736 + v6728)
  t100 = (v6750 ^ v6746)
  t101 = (v6752 * v6746)
  t102 = (v6763 >> 0x3c)
  t103 = (v6772 >> 0x20)
  t104 = (v6774 >> (zext<64>(extract<7:0>(v6765)) & 0x3f))
  t105 = (v6790 ^ v6788)
  t106 = (v6792 * v6788)
  t107 = (v6803 >> 0x3c)
  t108 = (v6812 >> 0x20)
  t109 = (v6814 >> (zext<64>(extract<7:0>(v6805)) & 0x3f))
  t110 = (v6781 ^ v6759)
  t111 = (v6828 * v6746)
  t112 = (v6821 ^ v6799)
  t113 = (v6839 * v6788)
  t114 = (v6835 ^ v6846)
  t115 = (v6857 ^ v6850)
  t116 = (v6868 ^ v6866)
  t117 = (v6870 * v6866)
  t118 = (v6881 >> 0x3c)
  t119 = (v6890 >> 0x20)
  t120 = (v6892 >> (zext<64>(extract<7:0>(v6883)) & 0x3f))
  t121 = (v6899 ^ v6877)
  t122 = (v6906 * v6866)
  t123 = (v6913 ^ v6846)
  t124 = (v6924 ^ v6917)
  t125 = (v6926 | v6859)
  t126 = concat(0x0, ((v6968 == 1) ? 0x1 : 0x0))
  t127 = (v6981 ^ v6979)
  t128 = (v6983 * v6979)
  t129 = (v6994 >> 0x3c)
  t130 = (v7003 >> 0x20)
  t131 = (v7005 >> (zext<64>(extract<7:0>(v6996)) & 0x3f))
  t132 = (v7012 ^ v6990)
  t133 = (v7019 * v6979)
  t134 = (v7026 ^ v6846)
  t135 = concat(0x0, ((v7045 == 1) ? 0x1 : 0x0))
  t136 = (v7062 ^ v7060)
  t137 = (v7064 * v7060)
  t138 = (v7075 >> 0x3c)
  t139 = (v7084 >> 0x20)
  t140 = (v7086 >> (zext<64>(extract<7:0>(v7077)) & 0x3f))
  t141 = (v7093 ^ v7071)
  t142 = (v7100 * v7060)
  t143 = (v7107 ^ v6846)
  t144 = (v7129 - v6585)
  t145 = (v7163 + v7155)
  t146 = (v6585 + v3058)
  t147 = (v7205 + v7197)
  t148 = (v7242 & v7238)
  t149 = (v7244 + v7244)
  t150 = (v7238 + v7240)
  t151 = (v7259 - v7251)
  t152 = (v7261 & v7271)
  t153 = (v7263 & v7271)
  t154 = (v7287 >> 0x29)
  t155 = (v7296 >> 0x28)
  t156 = zext<?>(v7305)
  t157 = concat(0x0, (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v7330)
  t159 = zext<?>(v7346)
  t160 = zext<?>(v7355)
  t161 = zext<?>(v7364)
  t162 = (v7365 << 0x29)
  t163 = (v7373 | v7280)
  t164 = (v7387 - v7380)
  t165 = (v7397 * v5821)
  t166 = (v7380 + v7399)
  t167 = (v7431 - v7403)
  t168 = (v7449 - v7403)
  t169 = (v7456 - v7441)
  t170 = (v7472 + v7464)
  t171 = (v7491 - v7403)
  t172 = (v7493 + v7484)
  t173 = (v7528 >> 0x6)
  t174 = (v7530 - v7403)
  t175 = (v7552 - v7441)
  t176 = (v7501 - v7441)
  t177 = (v7606 + v7598)
  t178 = (v7403 + v7441)
  t179 = (v7441 + v7399)
  t180 = (v7632 - v7624)
  t181 = concat(extract<63:8>(v7711), 0x1)
  t182 = concat(extract<63:8>(v7711), 0x0)
  t183 = zext<?>(v7761)
  t184 = (v7773 - v7766)
  t185 = (v7775 + v7783)
  t186 = (v7808 - v7766)
  t187 = (v7816 + v7783)
  t188 = zext<?>(v7921)
  t189 = zext<?>(v7924)
  t190 = zext<?>(v7932)
  t191 = zext<?>(v7937)
  t192 = zext<?>(v7946)
  t193 = zext<?>(v7951)
  t194 = zext<?>(v7959)
  t195 = zext<?>(v7967)
  t196 = (v7975 >> 0x18)
  t197 = zext<?>(v7984)
  t198 = zext<?>(v7987)
  t199 = (v7997 >> 0x18)
  t200 = zext<?>(v8006)
  t201 = zext<?>(v8009)
  t202 = concat(0x0, (((~(v8026) & ~(v8030)) == 1) ? 0x1 : 0x0))
  t203 = concat(0x0, (((~(v8043) & ~(v8047)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v8051)
  t205 = zext<?>(v8062)
  t206 = zext<?>(v8070)
  t207 = zext<?>(v8079)
  t208 = zext<?>(v8088)
  t209 = (v8080 << 0x18)
  t210 = (v7968 | v8096)
  t211 = (v8110 >> 0x30)
  t212 = (v7919 >> 0x30)
  t213 = zext<?>(v8126)
  t214 = zext<?>(v8129)
  t215 = concat(0x0, (((~(v8146) & ~(v8150)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v8171)
  t217 = concat(0x0, ((v8192 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8196)
  t219 = zext<?>(v8204)
  t220 = concat(0x0, (((~(v8221) & ~(v8225)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v8270)
  t222 = zext<?>(v8279)
  t223 = concat(0x0, ((v8300 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v8304)
  t225 = zext<?>(v8312)
  t226 = zext<?>(v8320)
  t227 = zext<?>(v8329)
  t228 = zext<?>(v8338)
  t229 = zext<?>(v8347)
  t230 = (v8103 & v8356)
  t231 = (v8348 << 0x30)
  t232 = (v8358 | v8365)
  t233 = (v8411 - v8372)
  t234 = (v8421 + v8372)
  t235 = (v8444 - v8372)
  t236 = (v8454 + v8372)
  t237 = (v8497 - v8481)
  t238 = (v8499 + v8507)
  t239 = (v8517 * v8519)
  t240 = (v8481 + v8521)
  t241 = (v8490 - v8525)
  t242 = (v8541 + v8533)
  t243 = (v8521 + v8551)
  t244 = (v8509 - v8555)
  t245 = (v8590 - v8525)
  t246 = (v8592 - v8551)
  t247 = (v8608 + v8507)
  t248 = (v8624 * v8519)
  t249 = (v8630 + v8626)
  t250 = (v8626 - v8640)
  t251 = (v8644 + v8652)
  t252 = (v8686 + v8678)
  t253 = (v8652 + v8700)
  t254 = (v8551 + v8525)
  t255 = (v8832 + v8824)
  t256 = (v8863 * v5821)
  t257 = (v8865 + v8869)
  t258 = (v8869 - v8879)
  t259 = (v8889 + v8881)
  t260 = (v8903 - v8879)
  t261 = (v8923 + v8921)
  t262 = (v8879 + v3058)
  t263 = (v8949 + v8941)
  t264 = (v8992 + v8984)
  t265 = (v9014 + v9006)
  t266 = (v8871 + v8640)
  t267 = (v9076 + v9068)
  t268 = (v9078 + v7219)
  t269 = zext<?>(v9203)
  t270 = (v9204 * v9206)
  t271 = zext<?>(v9212)
  t272 = zext<?>(v9215)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2403)
  t337 = extract<55:48>(v2403)
  t338 = extract<47:40>(v2403)
  t339 = extract<39:32>(v2403)
  t340 = extract<31:24>(v2403)
  t341 = extract<23:16>(v2403)
  t342 = extract<15:8>(v2403)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v2794)
  t358 = extract<55:48>(v2794)
  t359 = extract<47:40>(v2794)
  t360 = extract<39:32>(v2794)
  t361 = extract<31:24>(v2794)
  t362 = extract<23:16>(v2794)
  t363 = extract<15:8>(v2794)
  t364 = extract<63:56>(v3007)
  t365 = extract<55:48>(v3007)
  t366 = extract<47:40>(v3007)
  t367 = extract<39:32>(v3007)
  t368 = extract<31:24>(v3007)
  t369 = extract<23:16>(v3007)
  t370 = extract<15:8>(v3007)
  t371 = extract<63:56>(v3071)
  t372 = extract<55:48>(v3071)
  t373 = extract<47:40>(v3071)
  t374 = extract<39:32>(v3071)
  t375 = extract<31:24>(v3071)
  t376 = extract<23:16>(v3071)
  t377 = extract<15:8>(v3071)
  t378 = extract<63:56>(v3084)
  t379 = extract<55:48>(v3084)
  t380 = extract<47:40>(v3084)
  t381 = extract<39:32>(v3084)
  t382 = extract<31:24>(v3084)
  t383 = extract<23:16>(v3084)
  t384 = extract<15:8>(v3084)
  t385 = extract<63:56>(v3110)
  t386 = extract<55:48>(v3110)
  t387 = extract<47:40>(v3110)
  t388 = extract<39:32>(v3110)
  t389 = extract<31:24>(v3110)
  t390 = extract<23:16>(v3110)
  t391 = extract<15:8>(v3110)
  t392 = extract<63:56>(v3123)
  t393 = extract<55:48>(v3123)
  t394 = extract<47:40>(v3123)
  t395 = extract<39:32>(v3123)
  t396 = extract<31:24>(v3123)
  t397 = extract<23:16>(v3123)
  t398 = extract<15:8>(v3123)
  t399 = extract<63:56>(v3149)
  t400 = extract<55:48>(v3149)
  t401 = extract<47:40>(v3149)
  t402 = extract<39:32>(v3149)
  t403 = extract<31:24>(v3149)
  t404 = extract<23:16>(v3149)
  t405 = extract<15:8>(v3149)
  t406 = extract<63:56>(v3175)
  t407 = extract<55:48>(v3175)
  t408 = extract<47:40>(v3175)
  t409 = extract<39:32>(v3175)
  t410 = extract<31:24>(v3175)
  t411 = extract<23:16>(v3175)
  t412 = extract<15:8>(v3175)
  t413 = extract<63:56>(v3188)
  t414 = extract<55:48>(v3188)
  t415 = extract<47:40>(v3188)
  t416 = extract<39:32>(v3188)
  t417 = extract<31:24>(v3188)
  t418 = extract<23:16>(v3188)
  t419 = extract<15:8>(v3188)
  t420 = extract<63:56>(v3201)
  t421 = extract<55:48>(v3201)
  t422 = extract<47:40>(v3201)
  t423 = extract<39:32>(v3201)
  t424 = extract<31:24>(v3201)
  t425 = extract<23:16>(v3201)
  t426 = extract<15:8>(v3201)
  t427 = extract<63:56>(v4353)
  t428 = extract<55:48>(v4353)
  t429 = extract<47:40>(v4353)
  t430 = extract<39:32>(v4353)
  t431 = extract<31:24>(v4353)
  t432 = extract<23:16>(v4353)
  t433 = extract<15:8>(v4353)
  t434 = extract<63:56>(v5704)
  t435 = extract<55:48>(v5704)
  t436 = extract<47:40>(v5704)
  t437 = extract<39:32>(v5704)
  t438 = extract<31:24>(v5704)
  t439 = extract<23:16>(v5704)
  t440 = extract<15:8>(v5704)
  t441 = (v5799 - v5806)
  t442 = (extract<31:0>(v5818) & extract<31:0>(v5746))
  t443 = extract<63:56>(v5821)
  t444 = extract<55:48>(v5821)
  t445 = extract<47:40>(v5821)
  t446 = extract<39:32>(v5821)
  t447 = extract<31:24>(v5820)
  t448 = extract<23:16>(v5820)
  t449 = extract<15:8>(v5820)
  t450 = extract<63:56>(v6162)
  t451 = extract<55:48>(v6162)
  t452 = extract<47:40>(v6162)
  t453 = extract<39:32>(v6162)
  t454 = extract<31:24>(v6162)
  t455 = extract<23:16>(v6162)
  t456 = extract<15:8>(v6162)
  t457 = extract<63:56>(v6285)
  t458 = extract<55:48>(v6285)
  t459 = extract<47:40>(v6285)
  t460 = extract<39:32>(v6285)
  t461 = extract<31:24>(v6285)
  t462 = extract<23:16>(v6285)
  t463 = extract<15:8>(v6285)
  t464 = (v7030 - v7037)
  t465 = extract<63:56>(v7111)
  t466 = extract<55:48>(v7111)
  t467 = extract<47:40>(v7111)
  t468 = extract<39:32>(v7111)
  t469 = extract<31:24>(v7111)
  t470 = extract<23:16>(v7111)
  t471 = extract<15:8>(v7111)
  t472 = extract<63:56>(v7219)
  t473 = extract<55:48>(v7219)
  t474 = extract<47:40>(v7219)
  t475 = extract<39:32>(v7219)
  t476 = extract<31:24>(v7219)
  t477 = extract<23:16>(v7219)
  t478 = extract<15:8>(v7219)
  t479 = (extract<31:0>(v7298) & 0x60fdf4)
  t480 = (v7280 - v7273)
  t481 = (extract<31:0>(v7328) | v7305)
  t482 = (v7273 - v7238)
  t483 = (extract<31:0>(v7289) + zext<?>(v7340))
  t484 = (v7346 - v7330)
  t485 = (v7355 + 0x307efa)
  t486 = extract<63:56>(v7711)
  t487 = extract<55:48>(v7711)
  t488 = extract<47:40>(v7711)
  t489 = extract<39:32>(v7711)
  t490 = extract<31:24>(v7711)
  t491 = extract<23:16>(v7711)
  t492 = extract<15:8>(v7711)
  t493 = extract<31:0>(v7754)
  t494 = extract<31:0>(v7919)
  t495 = (v7921 | extract<31:0>(v7240))
  t496 = extract<31:0>((v7526 + v7240))
  t497 = (v7932 - v7924)
  t498 = extract<31:0>(v7240)
  t499 = (v7946 & 0xffffff)
  t500 = (v7932 & 0xffffff)
  t501 = (v7937 & 0xffffff)
  t502 = extract<31:0>(v7977)
  t503 = (v7984 & 0xffffff)
  t504 = extract<31:0>((v7999 + v7977))
  t505 = (extract<31:0>(v7977) | extract<31:0>(v7999))
  t506 = (v7951 - v7959)
  t507 = (v7967 - v7959)
  t508 = (v8006 + extract<31:0>(v8032))
  t509 = (v8051 & 0xffffff)
  t510 = (v8051 - v8009)
  t511 = (v8070 - extract<31:0>(v8049))
  t512 = (0xffffff & v8079)
  t513 = extract<31:0>(v8119)
  t514 = (v8126 | extract<31:0>(v8112))
  t515 = (v7987 - v8062)
  t516 = (extract<31:0>(v7999) + extract<31:0>(v8032))
  t517 = (v8171 & 0xffffff)
  t518 = (extract<31:0>(v8194) & extract<31:0>(v8032))
  t519 = (v8196 | extract<31:0>(v8152))
  t520 = (v8088 - v8062)
  t521 = extract<63:56>(v8229)
  t522 = extract<55:48>(v8229)
  t523 = extract<47:40>(v8229)
  t524 = extract<39:32>(v8229)
  t525 = extract<31:24>(v8229)
  t526 = extract<23:16>(v8229)
  t527 = extract<15:8>(v8229)
  t528 = extract<63:56>(v8242)
  t529 = extract<55:48>(v8242)
  t530 = extract<47:40>(v8242)
  t531 = extract<39:32>(v8242)
  t532 = extract<31:24>(v8242)
  t533 = extract<23:16>(v8242)
  t534 = extract<15:8>(v8242)
  t535 = (v8009 + extract<31:0>(v8049))
  t536 = -(v8270)
  t537 = (v8279 & 0xffffff)
  t538 = (extract<31:0>(v8302) & extract<31:0>(v8049))
  t539 = (v8304 | extract<31:0>(v8268))
  t540 = (v8312 + v8129)
  t541 = (extract<31:0>(v8119) + extract<31:0>(v8112))
  t542 = (v8329 + v8204)
  t543 = (v8338 - v8320)
  t544 = extract<63:56>(v8425)
  t545 = extract<55:48>(v8425)
  t546 = extract<47:40>(v8425)
  t547 = extract<39:32>(v8425)
  t548 = extract<31:24>(v8425)
  t549 = extract<23:16>(v8425)
  t550 = extract<15:8>(v8425)
  t551 = extract<63:56>(v8458)
  t552 = extract<55:48>(v8458)
  t553 = extract<47:40>(v8458)
  t554 = extract<39:32>(v8458)
  t555 = extract<31:24>(v8458)
  t556 = extract<23:16>(v8458)
  t557 = extract<15:8>(v8458)
  t558 = extract<63:56>(v8563)
  t559 = extract<55:48>(v8563)
  t560 = extract<47:40>(v8563)
  t561 = extract<39:32>(v8563)
  t562 = extract<31:24>(v8563)
  t563 = extract<23:16>(v8563)
  t564 = extract<15:8>(v8563)
  t565 = extract<63:56>(v8842)
  t566 = extract<55:48>(v8842)
  t567 = extract<47:40>(v8842)
  t568 = extract<39:32>(v8842)
  t569 = extract<31:24>(v8842)
  t570 = extract<23:16>(v8842)
  t571 = extract<15:8>(v8842)
  t572 = extract<63:56>(v8965)
  t573 = extract<55:48>(v8965)
  t574 = extract<47:40>(v8965)
  t575 = extract<39:32>(v8965)
  t576 = extract<31:24>(v8965)
  t577 = extract<23:16>(v8965)
  t578 = extract<15:8>(v8965)
  t579 = extract<7:0>(v9178)
  t580 = zext<?>(v9202)
  t581 = zext<?>(v9208)
  t582 = concat(v9208, v9208)
  t583 = extract<63:56>(v9174)
  t584 = extract<55:48>(v9174)
  t585 = extract<47:40>(v9174)
  t586 = extract<39:32>(v9174)
  t587 = extract<31:24>(v9174)
  t588 = extract<23:16>(v9174)
  t589 = extract<15:8>(v9174)
  t590 = extract<63:56>(v9208)
  t591 = extract<55:48>(v9208)
  t592 = extract<47:40>(v9208)
  t593 = extract<39:32>(v9208)
  t594 = extract<31:24>(v9208)
  t595 = extract<23:16>(v9208)
  t596 = extract<15:8>(v9208)
  t597 = extract<63:56>(v9122)
  t598 = extract<55:48>(v9122)
  t599 = extract<47:40>(v9122)
  t600 = extract<39:32>(v9122)
  t601 = extract<31:24>(v9122)
  t602 = extract<23:16>(v9122)
  t603 = extract<15:8>(v9122)
  t604 = extract<63:56>(v9200)
  t605 = extract<55:48>(v9200)
  t606 = extract<47:40>(v9200)
  t607 = extract<39:32>(v9200)
  t608 = extract<31:24>(v9200)
  t609 = extract<23:16>(v9200)
  t610 = extract<15:8>(v9200)
  t611 = extract<63:56>(v9172)
  t612 = extract<55:48>(v9172)
  t613 = extract<47:40>(v9172)
  t614 = extract<39:32>(v9172)
  t615 = extract<31:24>(v9172)
  t616 = extract<23:16>(v9172)
  t617 = extract<15:8>(v9172)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14170ced9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426e5de9: mov rbp, rsp
    rbp = v2770;

    // 0x1426e5df3: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1426e5dfb: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1426e5e07: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1426e5e23: mov rcx, rsi
    rcx = v2818;

    // 0x1426e5e26: mov r11, rsi
    r11 = v2818;

    // 0x1426e5e4e: mov r8, rdx
    r8 = v2867;

    // 0x1426e5e7d: mov r13, rdx
    r13 = v2929;

    // 0x1426e5e94: mov rbx, r9
    rbx = v2792;

    // 0x1426e5e9e: mov r9, rcx
    r9 = v2967;

    // 0x1426e5ebf: add rcx, rdi
    rcx = t1;

    // 0x1426e5ec2: add rcx, rax
    rcx = t2;

    // 0x1426e5ec5: mov rdx, rcx
    rdx = v3007;

    // 0x1426e5ee6: or r13, r8
    r13 = v2931;

    // 0x1426e5ee9: imul rsi, r13
    rsi = v2842;

    // 0x1426e5eed: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426e5ef8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426e5f04: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1426e5f19: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1426e5f25: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426e5f31: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1426e5f3d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1426e5f4c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1426e5f5b: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1426e5f6a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1426e5f79: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1426e5f93: mov rsi, r11
    rsi = v2822;

    // 0x1426e5f96: sub rsi, rax
    rsi = v3227;

    // 0x1426e5f99: imul rsi, r13
    rsi = v3229;

    // 0x1426e5fa8: mov r8, rdx
    r8 = v3015;

    // 0x1426e5fab: sub r8, rsi
    r8 = t3;

    // 0x1426e5fc2: mov r9, rdi
    r9 = v3241;

    // 0x1426e5fc9: mov r15, rcx
    r15 = v3255;

    // 0x1426e6029: mov rcx, rdx
    rcx = v3348;

    // 0x1426e603c: mov r9, rcx
    r9 = v3457;

    // 0x1426e603f: mov r14, rcx
    r14 = v3457;

    // 0x1426e6049: mov rcx, r9
    rcx = v3477;

    // 0x1426e6050: mov rax, r9
    rax = v3477;

    // 0x1426e6067: mov r11, r14
    r11 = v3468;

    // 0x1426e6071: mov rcx, r11
    rcx = v3524;

    // 0x1426e6078: mov rbx, r11
    rbx = v3524;

    // 0x1426e6090: mov rdx, rax
    rdx = v3553;

    // 0x1426e60b6: mov r11, r14
    r11 = v3468;

    // 0x1426e60c0: mov rcx, r11
    rcx = v3617;

    // 0x1426e60c7: mov rbx, r11
    rbx = v3617;

    // 0x1426e610b: mov r11, r14
    r11 = v3468;

    // 0x1426e6115: mov rcx, r11
    rcx = v3731;

    // 0x1426e611c: mov rbx, r11
    rbx = v3731;

    // 0x1426e615c: mov rbx, r14
    rbx = v3468;

    // 0x1426e6166: mov rcx, rbx
    rcx = v3839;

    // 0x1426e616d: mov r9, rbx
    r9 = v3839;

    // 0x1426e618a: mov r11, r14
    r11 = v3468;

    // 0x1426e6194: mov rcx, r11
    rcx = v3897;

    // 0x1426e619b: mov rbx, r11
    rbx = v3897;

    // 0x1426e61db: sub rcx, r8
    rcx = v3969;

    // 0x1426e61de: add r8, rsi
    r8 = v3243;

    // 0x1426e61e1: imul rcx, r13
    rcx = v3988;

    // 0x1426e61e5: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x1426e6202: mov r12, rax
    r12 = v4008;

    // 0x1426e620f: mov r11, rdi
    r11 = v3955;

    // 0x1426e622e: mov r12, rax
    r12 = v4008;

    // 0x1426e628b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2794;

    // 0x1426e628f: sub rdi, rsi
    rdi = t4;

    // 0x1426e6292: add rdi, rcx
    rdi = t5;

    // 0x1426e629f: add rcx, rdi
    rcx = t6;

    // 0x1426e62a6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3969;

    // 0x1426e62aa: mov rdi, rbx
    rdi = v4280;

    // 0x1426e62ad: sub rdi, rcx
    rdi = v4282;

    // 0x1426e62b0: add rcx, rsi
    rcx = v3243;

    // 0x1426e62b3: imul rdi, r13
    rdi = v4284;

    // 0x1426e62b7: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3214;

    // 0x1426e62c2: mov rcx, r8
    rcx = v4304;

    // 0x1426e62cc: mov rdi, rbx
    rdi = v4280;

    // 0x1426e62cf: sub rdi, rcx
    rdi = v4331;

    // 0x1426e62d2: add rcx, rsi
    rcx = v3243;

    // 0x1426e62d5: imul rdi, r13
    rdi = v4333;

    // 0x1426e62d9: mov r14, qword ptr [rbp - 0x80]
    r14 = v3007;

    // 0x1426e62ee: mov rdi, rax
    rdi = v4008;

    // 0x1426e6304: mov r11, rax
    r11 = v4395;

    // 0x1426e6324: mov r9, qword ptr [rbp - 0x88]
    r9 = v2967;

    // 0x1426e632e: mov rax, rdx
    rax = v3868;

    // 0x1426e6335: mov rcx, rbx
    rcx = v4280;

    // 0x1426e6338: mov rdi, rbx
    rdi = v4280;

    // 0x1426e633b: sub rdi, r9
    rdi = v4450;

    // 0x1426e633e: mov rbx, r9
    rbx = v4444;

    // 0x1426e6341: imul rdi, r13
    rdi = v4452;

    // 0x1426e6349: mov rdx, rcx
    rdx = v4448;

    // 0x1426e634c: sub rdx, r11
    rdx = v4470;

    // 0x1426e634f: imul rdx, r13
    rdx = v4472;

    // 0x1426e635b: mov r9, rax
    r9 = v4442;

    // 0x1426e6362: sub rcx, r8
    rcx = v4448;

    // 0x1426e6365: imul rcx, r13
    rcx = v4512;

    // 0x1426e636d: add rbx, rsi
    rbx = v3243;

    // 0x1426e6370: add r11, rsi
    r11 = v3243;

    // 0x1426e6377: add r8, rsi
    r8 = v3243;

    // 0x1426e63ae: mov r8, rax
    r8 = v4621;

    // 0x1426e63df: mov r11, qword ptr [rbp - 0x38]
    r11 = v3136;

    // 0x1426e63e3: mov rdi, r11
    rdi = v4672;

    // 0x1426e63f9: imul rax, r8
    rax = v4655;

    // 0x1426e63fd: mov rdi, r8
    rdi = v4623;

    // 0x1426e6421: add rcx, rdx
    rcx = v4745;

    // 0x1426e6424: mov r8, qword ptr [rbp - 0x20]
    r8 = v2899;

    // 0x1426e643c: sub rdx, rcx
    rdx = v4780;

    // 0x1426e644f: add rax, rcx
    rax = v4806;

    // 0x1426e6457: add rax, rsi
    rax = v4814;

    // 0x1426e648f: imul r9, rdi
    r9 = v4884;

    // 0x1426e64b3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3162;

    // 0x1426e64ba: mov rcx, rsi
    rcx = v4931;

    // 0x1426e64cb: mov rax, rcx
    rax = v4935;

    // 0x1426e64d1: mov rdi, rax
    rdi = v4946;

    // 0x1426e64fa: mov r14, rdx
    r14 = v4981;

    // 0x1426e64fd: mov rdx, rax
    rdx = v4980;

    // 0x1426e6500: add rdx, rdi
    rdx = v4951;

    // 0x1426e652c: mov rsi, rdx
    rsi = v4989;

    // 0x1426e6533: mov rdi, rdx
    rdi = v4989;

    // 0x1426e6576: mov rax, rdx
    rax = v4989;

    // 0x1426e65f2: add r9, r12
    r9 = v5397;

    // 0x1426e65f5: mov rax, rdx
    rax = v5379;

    // 0x1426e661a: add rax, rcx
    rax = v5435;

    // 0x1426e662e: mov r10, qword ptr [rbp - 0x30]
    r10 = v3123;

    // 0x1426e6632: mov rsi, r10
    rsi = v5468;

    // 0x1426e6635: xor rsi, rdx
    rsi = t7;

    // 0x1426e6638: imul rsi, rdx
    rsi = t8;

    // 0x1426e663c: mov rcx, rsi
    rcx = v5479;

    // 0x1426e663f: shr rcx, 0x3c
    rcx = t9;

    // 0x1426e6643: mov r9, rsi
    r9 = v5479;

    // 0x1426e6646: shr r9, 0x20
    r9 = t10;

    // 0x1426e664a: shr r9, cl
    r9 = t11;

    // 0x1426e6657: mov r8, r10
    r8 = v5468;

    // 0x1426e665a: xor r8, rdi
    r8 = t12;

    // 0x1426e665d: imul r8, rdi
    r8 = t13;

    // 0x1426e6661: mov rcx, r8
    rcx = v5519;

    // 0x1426e6664: shr rcx, 0x3c
    rcx = t14;

    // 0x1426e6668: mov rax, r8
    rax = v5519;

    // 0x1426e666b: shr rax, 0x20
    rax = t15;

    // 0x1426e666f: shr rax, cl
    rax = t16;

    // 0x1426e6672: xor r9, rsi
    r9 = t17;

    // 0x1426e6675: imul r9, rdx
    r9 = t18;

    // 0x1426e6679: xor rax, r8
    rax = t19;

    // 0x1426e667c: imul rax, rdi
    rax = t20;

    // 0x1426e668a: mov rdi, r10
    rdi = v5468;

    // 0x1426e668d: xor rdi, rsi
    rdi = t21;

    // 0x1426e6690: imul rdi, rsi
    rdi = t22;

    // 0x1426e6694: mov rcx, rdi
    rcx = v5581;

    // 0x1426e6697: shr rcx, 0x3c
    rcx = t23;

    // 0x1426e669b: mov rdx, rdi
    rdx = v5581;

    // 0x1426e669e: shr rdx, 0x20
    rdx = t24;

    // 0x1426e66a2: shr rdx, cl
    rdx = t25;

    // 0x1426e66a5: xor rdx, rdi
    rdx = t26;

    // 0x1426e66a8: imul rdx, rsi
    rdx = t27;

    // 0x1426e66ac: xor rdx, rax
    rdx = t28;

    // 0x1426e66b9: mov rdi, r10
    rdi = v5468;

    // 0x1426e66bc: xor rdi, rsi
    rdi = t29;

    // 0x1426e66bf: imul rdi, rsi
    rdi = t30;

    // 0x1426e66c3: mov rcx, rdi
    rcx = v5639;

    // 0x1426e66c6: shr rcx, 0x3c
    rcx = t31;

    // 0x1426e66ca: mov r8, rdi
    r8 = v5639;

    // 0x1426e66cd: shr r8, 0x20
    r8 = t32;

    // 0x1426e66d1: shr r8, cl
    r8 = t33;

    // 0x1426e66de: xor rcx, rdx
    rcx = t34;

    // 0x1426e66e1: xor r8, rdi
    r8 = t35;

    // 0x1426e66e4: imul r8, rsi
    r8 = t36;

    // 0x1426e66e8: xor r8, rax
    r8 = t37;

    // 0x1426e66f5: xor rdi, r8
    rdi = t38;

    // 0x1426e66f8: xor r9, rax
    r9 = t39;

    // 0x1426e670c: add rsi, r9
    rsi = t40;

    // 0x1426e6711: or rdi, rcx
    rdi = t41;

    // 0x1426e6714: sete dl
    rdx = t42;

    // 0x1426e6721: mov r9, r10
    r9 = v5468;

    // 0x1426e6724: xor r9, rdi
    r9 = t43;

    // 0x1426e6727: imul r9, rdi
    r9 = t44;

    // 0x1426e672b: mov rcx, r9
    rcx = v5759;

    // 0x1426e672e: shr rcx, 0x3c
    rcx = t45;

    // 0x1426e6732: mov r8, r9
    r8 = v5759;

    // 0x1426e6735: shr r8, 0x20
    r8 = t46;

    // 0x1426e6739: shr r8, cl
    r8 = t47;

    // 0x1426e673c: xor r8, r9
    r8 = t48;

    // 0x1426e673f: imul r8, rdi
    r8 = t49;

    // 0x1426e6743: xor r8, rax
    r8 = t50;

    // 0x1426e6758: sete al
    rax = t51;

    // 0x1426e675b: and eax, edx
    rax = t52;

    // 0x1426e675d: mov r11, rax
    r11 = v5821;

    // 0x1426e676e: mov r10, qword ptr [rbp - 0x68]
    r10 = v3097;

    // 0x1426e6772: mov rax, r10
    rax = v5843;

    // 0x1426e677c: mov rcx, rax
    rcx = v5854;

    // 0x1426e6783: mov rdx, rax
    rdx = v5854;

    // 0x1426e679a: mov r9, r10
    r9 = v5843;

    // 0x1426e67a4: mov rcx, r9
    rcx = v5901;

    // 0x1426e67ab: mov rax, r9
    rax = v5901;

    // 0x1426e67cd: mov r8, r10
    r8 = v5843;

    // 0x1426e67d7: mov rcx, r8
    rcx = v5963;

    // 0x1426e67de: mov r9, r8
    r9 = v5963;

    // 0x1426e6819: mov r8, r10
    r8 = v5843;

    // 0x1426e6823: mov rcx, r8
    rcx = v6046;

    // 0x1426e682a: mov r9, r8
    r9 = v6046;

    // 0x1426e684b: imul rsi, r11
    rsi = t53;

    // 0x1426e684f: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4623;

    // 0x1426e6869: sub r15, rsi
    r15 = t54;

    // 0x1426e6873: imul r15, rdi
    r15 = v6119;

    // 0x1426e687c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4480;

    // 0x1426e6880: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4543;

    // 0x1426e6884: mov rcx, qword ptr [rcx + rdx]
    rcx = v4353;

    // 0x1426e6890: mov r9, rdi
    r9 = v6175;

    // 0x1426e68a1: mov r8, r10
    r8 = v5843;

    // 0x1426e68ab: mov rcx, r8
    rcx = v6194;

    // 0x1426e68b2: mov rdx, r8
    rdx = v6194;

    // 0x1426e68bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4520;

    // 0x1426e68c0: mov r10, qword ptr [rbp - 0x60]
    r10 = v4562;

    // 0x1426e68c4: mov rcx, qword ptr [rcx + r10]
    rcx = v4353;

    // 0x1426e68cb: mov r10, r9
    r10 = v6229;

    // 0x1426e68dc: add r15, rsi
    r15 = t55;

    // 0x1426e68df: sub rdx, r15
    rdx = t56;

    // 0x1426e68ec: mov r8, rcx
    r8 = v6227;

    // 0x1426e68ef: mov rdi, rcx
    rdi = v6227;

    // 0x1426e68f2: xor rdi, rsi
    rdi = t57;

    // 0x1426e68f5: imul rdi, rsi
    rdi = t58;

    // 0x1426e68f9: mov rcx, rdi
    rcx = v6296;

    // 0x1426e68fc: shr rcx, 0x3c
    rcx = t59;

    // 0x1426e6900: mov rax, rdi
    rax = v6296;

    // 0x1426e6903: shr rax, 0x20
    rax = t60;

    // 0x1426e6907: shr rax, cl
    rax = t61;

    // 0x1426e6914: add r13, rdx
    r13 = t62;

    // 0x1426e6917: xor rax, rdi
    rax = t63;

    // 0x1426e691a: imul rax, rsi
    rax = t64;

    // 0x1426e6928: mov rsi, r8
    rsi = v6285;

    // 0x1426e692b: mov r9, r8
    r9 = v6285;

    // 0x1426e692e: xor rsi, rdx
    rsi = t65;

    // 0x1426e6931: imul rsi, rdx
    rsi = t66;

    // 0x1426e6935: mov rcx, rsi
    rcx = v6359;

    // 0x1426e6938: shr rcx, 0x3c
    rcx = t67;

    // 0x1426e693c: mov rdi, rsi
    rdi = v6359;

    // 0x1426e693f: shr rdi, 0x20
    rdi = t68;

    // 0x1426e6943: shr rdi, cl
    rdi = t69;

    // 0x1426e6946: xor rdi, rsi
    rdi = t70;

    // 0x1426e6949: imul rdi, rdx
    rdi = t71;

    // 0x1426e694d: xor rdi, rax
    rdi = t72;

    // 0x1426e695a: xor rdx, rdi
    rdx = t73;

    // 0x1426e696b: xor r8, rdi
    r8 = t74;

    // 0x1426e696e: imul r8, rdi
    r8 = t75;

    // 0x1426e6972: mov rcx, r8
    rcx = v6435;

    // 0x1426e6975: shr rcx, 0x3c
    rcx = t76;

    // 0x1426e6979: mov rsi, r8
    rsi = v6435;

    // 0x1426e697c: shr rsi, 0x20
    rsi = t77;

    // 0x1426e6980: shr rsi, cl
    rsi = t78;

    // 0x1426e6983: xor rsi, r8
    rsi = t79;

    // 0x1426e6986: imul rsi, rdi
    rsi = t80;

    // 0x1426e698a: xor rsi, rax
    rsi = t81;

    // 0x1426e6997: mov r8, r9
    r8 = v6350;

    // 0x1426e699a: xor r8, rdi
    r8 = t82;

    // 0x1426e699d: imul r8, rdi
    r8 = t83;

    // 0x1426e69a1: mov rcx, r8
    rcx = v6493;

    // 0x1426e69a4: shr rcx, 0x3c
    rcx = t84;

    // 0x1426e69a8: mov r9, r8
    r9 = v6493;

    // 0x1426e69ab: shr r9, 0x20
    r9 = t85;

    // 0x1426e69af: shr r9, cl
    r9 = t86;

    // 0x1426e69bc: xor rcx, rsi
    rcx = t87;

    // 0x1426e69bf: or rcx, rdx
    rcx = t88;

    // 0x1426e69c2: xor r9, r8
    r9 = t89;

    // 0x1426e69c5: imul r9, rdi
    r9 = t90;

    // 0x1426e69c9: xor r9, rax
    r9 = t91;

    // 0x1426e69d6: xor rax, r9
    rax = t92;

    // 0x1426e69df: or rax, rcx
    rax = t93;

    // 0x1426e69e2: setne dil
    rdi = t94;

    // 0x1426e69e6: add r13, r15
    r13 = v6267;

    // 0x1426e69f3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3468;

    // 0x1426e69fe: mov rcx, rsi
    rcx = v6604;

    // 0x1426e6a05: mov rdx, rsi
    rdx = v6604;

    // 0x1426e6a1a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2899;

    // 0x1426e6a2a: sub r9, r13
    r9 = t95;

    // 0x1426e6a31: mov r15, rdi
    r15 = v6653;

    // 0x1426e6a34: lea rax, [r9 + r13]
    rax = v6585;

    // 0x1426e6a38: sub rdx, rax
    rdx = t96;

    // 0x1426e6a45: add r10, rdx
    r10 = t97;

    // 0x1426e6a48: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4442;

    // 0x1426e6a52: neg rax
    rax = t98;

    // 0x1426e6a59: sub rax, r10
    rax = v6716;

    // 0x1426e6a66: add r12, rax
    r12 = t99;

    // 0x1426e6a73: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3188;

    // 0x1426e6a7a: mov rdi, rbx
    rdi = v6748;

    // 0x1426e6a7d: xor rdi, rsi
    rdi = t100;

    // 0x1426e6a80: imul rdi, rsi
    rdi = t101;

    // 0x1426e6a84: mov rcx, rdi
    rcx = v6759;

    // 0x1426e6a87: shr rcx, 0x3c
    rcx = t102;

    // 0x1426e6a8b: mov rdx, rdi
    rdx = v6759;

    // 0x1426e6a8e: shr rdx, 0x20
    rdx = t103;

    // 0x1426e6a92: shr rdx, cl
    rdx = t104;

    // 0x1426e6a9f: mov r11, rbx
    r11 = v6748;

    // 0x1426e6aa2: xor r11, r8
    r11 = t105;

    // 0x1426e6aa5: imul r11, r8
    r11 = t106;

    // 0x1426e6aa9: mov rcx, r11
    rcx = v6799;

    // 0x1426e6aac: shr rcx, 0x3c
    rcx = t107;

    // 0x1426e6ab0: mov rax, r11
    rax = v6799;

    // 0x1426e6ab3: shr rax, 0x20
    rax = t108;

    // 0x1426e6ab7: shr rax, cl
    rax = t109;

    // 0x1426e6aba: xor rdx, rdi
    rdx = t110;

    // 0x1426e6abd: imul rdx, rsi
    rdx = t111;

    // 0x1426e6ac1: xor rax, r11
    rax = t112;

    // 0x1426e6ac4: imul rax, r8
    rax = t113;

    // 0x1426e6ac8: xor rdx, rax
    rdx = t114;

    // 0x1426e6ad5: xor rsi, rdx
    rsi = t115;

    // 0x1426e6ae2: mov rdi, rbx
    rdi = v6748;

    // 0x1426e6ae5: xor rdi, rdx
    rdi = t116;

    // 0x1426e6ae8: imul rdi, rdx
    rdi = t117;

    // 0x1426e6aec: mov rcx, rdi
    rcx = v6877;

    // 0x1426e6aef: shr rcx, 0x3c
    rcx = t118;

    // 0x1426e6af3: mov r8, rdi
    r8 = v6877;

    // 0x1426e6af6: shr r8, 0x20
    r8 = t119;

    // 0x1426e6afa: shr r8, cl
    r8 = t120;

    // 0x1426e6afd: xor r8, rdi
    r8 = t121;

    // 0x1426e6b00: imul r8, rdx
    r8 = t122;

    // 0x1426e6b04: xor r8, rax
    r8 = t123;

    // 0x1426e6b11: xor rcx, r8
    rcx = t124;

    // 0x1426e6b14: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2807;

    // 0x1426e6b1e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2867;

    // 0x1426e6b30: or rcx, rsi
    rcx = t125;

    // 0x1426e6b33: sete dl
    rdx = t126;

    // 0x1426e6b43: mov rdi, rbx
    rdi = v6748;

    // 0x1426e6b46: xor rdi, rsi
    rdi = t127;

    // 0x1426e6b49: imul rdi, rsi
    rdi = t128;

    // 0x1426e6b4d: mov rcx, rdi
    rcx = v6990;

    // 0x1426e6b50: shr rcx, 0x3c
    rcx = t129;

    // 0x1426e6b54: mov r8, rdi
    r8 = v6990;

    // 0x1426e6b57: shr r8, 0x20
    r8 = t130;

    // 0x1426e6b5b: shr r8, cl
    r8 = t131;

    // 0x1426e6b5e: xor r8, rdi
    r8 = t132;

    // 0x1426e6b61: imul r8, rsi
    r8 = t133;

    // 0x1426e6b65: xor r8, rax
    r8 = t134;

    // 0x1426e6b7b: sete r14b
    r14 = t135;

    // 0x1426e6b8f: mov rsi, rbx
    rsi = v6748;

    // 0x1426e6b92: xor rsi, rdx
    rsi = t136;

    // 0x1426e6b95: imul rsi, rdx
    rsi = t137;

    // 0x1426e6b99: mov rcx, rsi
    rcx = v7071;

    // 0x1426e6b9c: shr rcx, 0x3c
    rcx = t138;

    // 0x1426e6ba0: mov rdi, rsi
    rdi = v7071;

    // 0x1426e6ba3: shr rdi, 0x20
    rdi = t139;

    // 0x1426e6ba7: shr rdi, cl
    rdi = t140;

    // 0x1426e6baa: xor rdi, rsi
    rdi = t141;

    // 0x1426e6bad: imul rdi, rdx
    rdi = t142;

    // 0x1426e6bb1: xor rdi, rax
    rdi = t143;

    // 0x1426e6bbb: mov rax, rdi
    rax = v7111;

    // 0x1426e6bbe: sub rax, r13
    rax = t144;

    // 0x1426e6bc1: sub rax, r9
    rax = v7131;

    // 0x1426e6bc4: sub rax, r10
    rax = v7139;

    // 0x1426e6bc7: sub rax, r12
    rax = v7147;

    // 0x1426e6bd4: add rcx, rax
    rcx = t145;

    // 0x1426e6bd7: add r13, qword ptr [rbp - 0xd8]
    r13 = t146;

    // 0x1426e6bde: add r13, r9
    r13 = v7173;

    // 0x1426e6be1: add r13, r10
    r13 = v7181;

    // 0x1426e6be4: add r13, r12
    r13 = v7189;

    // 0x1426e6bf1: add rax, r13
    rax = t147;

    // 0x1426e6bf8: add rax, rcx
    rax = v7207;

    // 0x1426e6c09: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3110;

    // 0x1426e6c10: mov rax, r13
    rax = v7240;

    // 0x1426e6c13: and rax, rdx
    rax = t148;

    // 0x1426e6c16: add rax, rax
    rax = t149;

    // 0x1426e6c19: lea rcx, [rdx + r13]
    rcx = t150;

    // 0x1426e6c1d: mov rsi, rcx
    rsi = v7259;

    // 0x1426e6c20: sub rcx, rax
    rcx = t151;

    // 0x1426e6c2d: and rsi, rax
    rsi = t152;

    // 0x1426e6c30: and rcx, rax
    rcx = t153;

    // 0x1426e6c33: mov rax, r13
    rax = v7240;

    // 0x1426e6c36: shr rax, 0x29
    rax = t154;

    // 0x1426e6c3a: mov rdi, r13
    rdi = v7240;

    // 0x1426e6c3d: shr rdi, 0x28
    rdi = t155;

    // 0x1426e6c41: and edi, 0x60fdf4
    rdi = t156;

    // 0x1426e6c4c: seta bl
    rbx = t157;

    // 0x1426e6c4f: or ebx, edi
    rbx = t158;

    // 0x1426e6c54: adc eax, 0
    rax = t159;

    // 0x1426e6c57: sub eax, ebx
    rax = t160;

    // 0x1426e6c59: add eax, 0x307efa
    rax = t161;

    // 0x1426e6c5e: shl rax, 0x29
    rax = t162;

    // 0x1426e6c62: or rax, rcx
    rax = t163;

    // 0x1426e6c65: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3071;

    // 0x1426e6c6c: sub r8, rax
    r8 = t164;

    // 0x1426e6c6f: mov r10, r8
    r10 = v7389;

    // 0x1426e6c72: imul r10, qword ptr [rbp - 0x30]
    r10 = t165;

    // 0x1426e6c77: add rax, r10
    rax = t166;

    // 0x1426e6c7a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6229;

    // 0x1426e6c7e: or rcx, qword ptr [rbp - 0x38]
    rcx = v6127;

    // 0x1426e6c86: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2794;

    // 0x1426e6c8a: sub rdi, rax
    rdi = t167;

    // 0x1426e6c8d: imul rdi, rcx
    rdi = v7433;

    // 0x1426e6c9b: mov r9, r11
    r9 = v6933;

    // 0x1426e6ca1: sub rcx, rax
    rcx = t168;

    // 0x1426e6ca4: sub rcx, rdi
    rcx = t169;

    // 0x1426e6cb1: add r11, rcx
    r11 = t170;

    // 0x1426e6cc1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x1426e6cc5: sub rsi, rax
    rsi = t171;

    // 0x1426e6cc8: add rsi, rcx
    rsi = t172;

    // 0x1426e6cd4: mov r12, qword ptr [rbp - 0x50]
    r12 = v6162;

    // 0x1426e6cd8: mov rdx, r12
    rdx = v7526;

    // 0x1426e6cdb: shr rdx, cl
    rdx = t173;

    // 0x1426e6ce6: sub rdx, rax
    rdx = t174;

    // 0x1426e6ce9: sub rdx, rdi
    rdx = t175;

    // 0x1426e6cec: sub rdx, r11
    rdx = v7560;

    // 0x1426e6cef: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6698;

    // 0x1426e6cf7: sub rsi, rdi
    rsi = t176;

    // 0x1426e6cfa: sub rsi, r11
    rsi = v7582;

    // 0x1426e6cfd: sub rsi, rdx
    rsi = v7590;

    // 0x1426e6d0a: add rcx, rsi
    rcx = t177;

    // 0x1426e6d0d: add rax, rdi
    rax = t178;

    // 0x1426e6d10: add rdi, r10
    rdi = t179;

    // 0x1426e6d13: mov rsi, r8
    rsi = v7389;

    // 0x1426e6d16: sub rsi, rdi
    rsi = t180;

    // 0x1426e6d19: add rax, r11
    rax = v7616;

    // 0x1426e6d1c: sub rsi, r11
    rsi = v7634;

    // 0x1426e6d1f: add rax, rdx
    rax = v7642;

    // 0x1426e6d22: sub rsi, rdx
    rsi = v7650;

    // 0x1426e6d25: mov r8, qword ptr [rbp - 0x20]
    r8 = v6946;

    // 0x1426e6d2d: add rax, rcx
    rax = v7658;

    // 0x1426e6d30: sub rsi, rcx
    rsi = v7666;

    // 0x1426e6d3b: add rsi, rax
    rsi = v7680;

    // 0x1426e6d45: mov rdx, r9
    rdx = v7447;

    // 0x1426e6d51: mov sil, byte ptr [rbp - 0x58]
    rsi = t181;

    // 0x1426e6d55: or sil, cl
    rsi = t181;

    // 0x1426e6d58: and sil, al
    rsi = t182;

    // 0x1426e6d5b: mov eax, esi
    rax = t183;

    // 0x1426e6d6a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3084;

    // 0x1426e6d71: sub rsi, rcx
    rsi = t184;

    // 0x1426e6d7e: add rsi, rdx
    rsi = t185;

    // 0x1426e6d8b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3175;

    // 0x1426e6d92: sub rdi, rax
    rdi = v7806;

    // 0x1426e6d95: sub rdi, rcx
    rdi = t186;

    // 0x1426e6d98: add rdi, rdx
    rdi = t187;

    // 0x1426e6d9b: sub rsi, rax
    rsi = v7785;

    // 0x1426e6d9e: add rax, rcx
    rax = v7766;

    // 0x1426e6da5: sub rsi, rdi
    rsi = v7832;

    // 0x1426e6da8: add rax, rdi
    rax = v7840;

    // 0x1426e6db8: or r14, r8
    r14 = v7674;

    // 0x1426e6dc3: add rcx, rsi
    rcx = v7870;

    // 0x1426e6dcd: mov r11, r12
    r11 = v7526;

    // 0x1426e6dd0: mov eax, r11d
    rax = t188;

    // 0x1426e6dd3: or eax, r13d
    rax = t189;

    // 0x1426e6dd6: lea r10d, [r12 + r13]
    r10 = t190;

    // 0x1426e6dda: mov ecx, r10d
    rcx = t190;

    // 0x1426e6ddd: sub r10d, eax
    r10 = t191;

    // 0x1426e6de0: mov edx, r13d
    rdx = t192;

    // 0x1426e6de8: and edx, eax
    rdx = t193;

    // 0x1426e6dea: and ecx, eax
    rcx = t194;

    // 0x1426e6dec: and r10d, eax
    r10 = t195;

    // 0x1426e6def: mov r12, r13
    r12 = v7240;

    // 0x1426e6df2: shr r12, 0x18
    r12 = t196;

    // 0x1426e6df6: mov edi, r12d
    rdi = t197;

    // 0x1426e6df9: and edi, eax
    rdi = t198;

    // 0x1426e6e01: mov rbx, r11
    rbx = v7919;

    // 0x1426e6e04: shr rbx, 0x18
    rbx = t199;

    // 0x1426e6e08: lea r14d, [rbx + r12]
    r14 = t200;

    // 0x1426e6e0c: or r12d, ebx
    r12 = t201;

    // 0x1426e6e13: seta sil
    rsi = t202;

    // 0x1426e6e1d: seta r8b
    r8 = t203;

    // 0x1426e6e21: add r14d, esi
    r14 = t204;

    // 0x1426e6e24: mov ecx, r14d
    rcx = t204;

    // 0x1426e6e27: and ecx, r9d
    rcx = t205;

    // 0x1426e6e2a: sub r14d, r12d
    r14 = t206;

    // 0x1426e6e2d: sub r14d, r8d
    r14 = t207;

    // 0x1426e6e30: and r9d, r14d
    r9 = t208;

    // 0x1426e6e33: shl r14, 0x18
    r14 = t209;

    // 0x1426e6e37: or r10, r14
    r10 = t210;

    // 0x1426e6e3a: mov rdx, r13
    rdx = v7240;

    // 0x1426e6e3d: shr rdx, 0x30
    rdx = t211;

    // 0x1426e6e41: shr r11, 0x30
    r11 = t212;

    // 0x1426e6e45: mov r14d, r11d
    r14 = t213;

    // 0x1426e6e48: or r14d, edx
    r14 = t214;

    // 0x1426e6e4f: seta al
    rax = t215;

    // 0x1426e6e5c: mov r13, qword ptr [rbp - 0x80]
    r13 = v4826;

    // 0x1426e6e60: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5447;

    // 0x1426e6e6b: add ebx, esi
    rbx = t216;

    // 0x1426e6e75: sete dil
    rdi = t217;

    // 0x1426e6e79: and edi, esi
    rdi = t218;

    // 0x1426e6e7b: or edi, eax
    rdi = t219;

    // 0x1426e6e82: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2673;

    // 0x1426e6e89: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7219;

    // 0x1426e6e90: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7711;

    // 0x1426e6e9b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7900;

    // 0x1426e6ea6: seta al
    rax = t220;

    // 0x1426e6ea9: add r12d, r8d
    r12 = t221;

    // 0x1426e6eac: neg r12d
    r12 = t222;

    // 0x1426e6eb8: sete cl
    rcx = t223;

    // 0x1426e6ebb: and ecx, r8d
    rcx = t224;

    // 0x1426e6ebe: or ecx, eax
    rcx = t225;

    // 0x1426e6ec0: add ecx, r14d
    rcx = t226;

    // 0x1426e6ec3: add r11d, edx
    r11 = t227;

    // 0x1426e6ec6: add r11d, edi
    r11 = t228;

    // 0x1426e6ec9: sub r11d, ecx
    r11 = t229;

    // 0x1426e6ed6: and r10, rax
    r10 = t230;

    // 0x1426e6ed9: shl r11, 0x30
    r11 = t231;

    // 0x1426e6edd: or r10, r11
    r10 = t232;

    // 0x1426e6ee0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3593;

    // 0x1426e6eee: mov rax, qword ptr [rbp - 0x118]
    rax = v2929;

    // 0x1426e6ef5: or rax, qword ptr [rbp - 0x28]
    rax = v8388;

    // 0x1426e6f00: or rax, rcx
    rax = v8397;

    // 0x1426e6f03: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3110;

    // 0x1426e6f0a: sub rcx, r10
    rcx = t233;

    // 0x1426e6f0d: imul rcx, rax
    rcx = v8413;

    // 0x1426e6f11: add rcx, r10
    rcx = t234;

    // 0x1426e6f18: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3149;

    // 0x1426e6f1f: sub rcx, r10
    rcx = t235;

    // 0x1426e6f22: imul rcx, rax
    rcx = v8446;

    // 0x1426e6f26: add rcx, r10
    rcx = t236;

    // 0x1426e6f3a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2807;

    // 0x1426e6f51: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3201;

    // 0x1426e6f58: sub r8, rcx
    r8 = t237;

    // 0x1426e6f65: add r8, rsi
    r8 = t238;

    // 0x1426e6f68: mov rdx, r8
    rdx = v8509;

    // 0x1426e6f6b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5821;

    // 0x1426e6f6f: imul rdx, rdi
    rdx = t239;

    // 0x1426e6f73: add rcx, rdx
    rcx = t240;

    // 0x1426e6f76: sub rax, rcx
    rax = t241;

    // 0x1426e6f83: add r10, rax
    r10 = t242;

    // 0x1426e6f86: imul r10, qword ptr [rbp - 0x70]
    r10 = v8543;

    // 0x1426e6f8b: add rdx, r10
    rdx = t243;

    // 0x1426e6f8e: sub r8, rdx
    r8 = t244;

    // 0x1426e6f98: mov r9, qword ptr [rbp - 0x60]
    r9 = v6674;

    // 0x1426e6f9c: mov rdx, r9
    rdx = v8582;

    // 0x1426e6fa3: mov r8, qword ptr [rbp - 0x68]
    r8 = v6285;

    // 0x1426e6fa7: sub r8, rcx
    r8 = t245;

    // 0x1426e6faa: sub r8, r10
    r8 = t246;

    // 0x1426e6fad: sub r8, rdx
    r8 = v8600;

    // 0x1426e6fb0: add r8, rsi
    r8 = t247;

    // 0x1426e6fbd: imul r14, rdi
    r14 = t248;

    // 0x1426e6fcb: add r15, r14
    r15 = t249;

    // 0x1426e6fce: imul r15, qword ptr [rbp - 0x38]
    r15 = v8632;

    // 0x1426e6fd3: sub r14, r15
    r14 = t250;

    // 0x1426e6fe0: lea r13, [r14 + r12]
    r13 = t251;

    // 0x1426e6fe9: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3214;

    // 0x1426e6ff0: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3162;

    // 0x1426e6ff7: sub rdi, r11
    rdi = v8660;

    // 0x1426e6ffa: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6698;

    // 0x1426e7002: sub r14, r13
    r14 = v8644;

    // 0x1426e700f: add rbx, r14
    rbx = t252;

    // 0x1426e7016: sub r14, rbx
    r14 = v8678;

    // 0x1426e7019: add r12, r14
    r12 = t253;

    // 0x1426e7020: or rsi, r9
    rsi = v8582;

    // 0x1426e7027: mov rdi, r11
    rdi = v8662;

    // 0x1426e702a: mov r11, qword ptr [rbp - 0x88]
    r11 = v5379;

    // 0x1426e7031: sub r11, rdi
    r11 = v8733;

    // 0x1426e7034: add rdi, rsi
    rdi = v8727;

    // 0x1426e7037: sub r11, rsi
    r11 = v8735;

    // 0x1426e703a: mov rax, qword ptr [rbp - 0x28]
    rax = v7878;

    // 0x1426e7042: add r11, rdi
    r11 = v8743;

    // 0x1426e7045: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x1426e7053: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8563;

    // 0x1426e705a: sub rsi, rdx
    rsi = v8786;

    // 0x1426e705d: sub rsi, r8
    rsi = v8788;

    // 0x1426e7064: add r10, rcx
    r10 = t254;

    // 0x1426e7067: add r10, rdx
    r10 = v8808;

    // 0x1426e706a: add r10, r8
    r10 = v8816;

    // 0x1426e7077: add rcx, r10
    rcx = t255;

    // 0x1426e707a: add rcx, rsi
    rcx = v8834;

    // 0x1426e7084: mov r10, rdi
    r10 = v8773;

    // 0x1426e7091: imul rcx, qword ptr [rbp - 0x30]
    rcx = t256;

    // 0x1426e7096: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x1426e709a: add rcx, rdx
    rcx = t257;

    // 0x1426e709d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5704;

    // 0x1426e70a4: sub rdx, rdi
    rdx = t258;

    // 0x1426e70b1: add rsi, rdx
    rsi = t259;

    // 0x1426e70b8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7111;

    // 0x1426e70bf: sub rdx, rdi
    rdx = t260;

    // 0x1426e70c2: sub rdx, rsi
    rdx = v8905;

    // 0x1426e70c5: mov r8, rdx
    r8 = v8913;

    // 0x1426e70d2: add rdx, r8
    rdx = t261;

    // 0x1426e70d5: add rdi, qword ptr [rbp - 0xd8]
    rdi = t262;

    // 0x1426e70dc: add rdi, rsi
    rdi = v8933;

    // 0x1426e70e9: add rsi, rdi
    rsi = t263;

    // 0x1426e70ec: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7053;

    // 0x1426e70f4: add rsi, rdx
    rsi = v8951;

    // 0x1426e70fe: sub r14, r12
    r14 = v8700;

    // 0x1426e710b: add rdx, r14
    rdx = t264;

    // 0x1426e7113: sub r14, rdx
    r14 = v8984;

    // 0x1426e7120: add rsi, r14
    rsi = t265;

    // 0x1426e7127: add rcx, r15
    rcx = t266;

    // 0x1426e712a: add rcx, r13
    rcx = v9028;

    // 0x1426e712d: add rcx, rbx
    rcx = v9036;

    // 0x1426e7130: add rcx, r12
    rcx = v9044;

    // 0x1426e7133: add rcx, rdx
    rcx = v9052;

    // 0x1426e7136: add rcx, rsi
    rcx = v9060;

    // 0x1426e7143: add rax, rcx
    rax = t267;

    // 0x1426e7146: add rax, qword ptr [rbp - 0x18]
    rax = t268;

    // 0x1426e714a: mov r12, r10
    r12 = v8861;

    // 0x1426e7154: pop rbp
    rbp = v2057;

    // 0x140418bd3: mov rsp, r12
    rsp = v9094;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8242;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8255;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8425;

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
    r9 = v8458;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8765;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8842;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v9122;

    // 0x14027c203: movzx edx, dl
    rdx = t269;

    // 0x14027c210: imul rdx, r9
    rdx = t270;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t271;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t272;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0x608;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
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
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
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
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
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
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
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
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t336;
    *(uint8_t*)0x7fff001fef96 = t337;
    *(uint8_t*)0x7fff001fef95 = t338;
    *(uint8_t*)0x7fff001fef94 = t339;
    *(uint8_t*)0x7fff001fef93 = t340;
    *(uint8_t*)0x7fff001fef92 = t341;
    *(uint8_t*)0x7fff001fef91 = t342;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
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
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140436427: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14170ceea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14170cefb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426e5de8: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426e5e03: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t357;
    *(uint8_t*)0x7fff001fee0e = t358;
    *(uint8_t*)0x7fff001fee0d = t359;
    *(uint8_t*)0x7fff001fee0c = t360;
    *(uint8_t*)0x7fff001fee0b = t361;
    *(uint8_t*)0x7fff001fee0a = t362;
    *(uint8_t*)0x7fff001fee09 = t363;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1426e5e48: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7fbeb7b340717a0c;

    // 0x1426e5e51: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1426e5e61: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x942c7f4fee8b325a;

    // 0x1426e5e67: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2899;

    // 0x1426e5e77: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x942c7f4fee8b3259;

    // 0x1426e5e80: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2929;

    // 0x1426e5e97: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1426e5ea1: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2967;

    // 0x1426e5ec8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t364;
    *(uint8_t*)0x7fff001fedb6 = t365;
    *(uint8_t*)0x7fff001fedb5 = t366;
    *(uint8_t*)0x7fff001fedb4 = t367;
    *(uint8_t*)0x7fff001fedb3 = t368;
    *(uint8_t*)0x7fff001fedb2 = t369;
    *(uint8_t*)0x7fff001fedb1 = t370;
    *(uint64_t*)0x7fff001fedb0 = v3007;

    // 0x1426e5ef1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0xd9;
    *(uint8_t*)0x7fff001fed5d = 0x26;
    *(uint8_t*)0x7fff001fed5c = 0xee;
    *(uint8_t*)0x7fff001fed5b = 0x25;
    *(uint8_t*)0x7fff001fed5a = 0xa5;
    *(uint8_t*)0x7fff001fed59 = 0xe7;
    *(uint64_t*)0x7fff001fed58 = v3058;

    // 0x1426e5efd: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t371;
    *(uint8_t*)0x7fff001fed8e = t372;
    *(uint8_t*)0x7fff001fed8d = t373;
    *(uint8_t*)0x7fff001fed8c = t374;
    *(uint8_t*)0x7fff001fed8b = t375;
    *(uint8_t*)0x7fff001fed8a = t376;
    *(uint8_t*)0x7fff001fed89 = t377;
    *(uint64_t*)0x7fff001fed88 = v3071;

    // 0x1426e5f09: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t378;
    *(uint8_t*)0x7fff001fed36 = t379;
    *(uint8_t*)0x7fff001fed35 = t380;
    *(uint8_t*)0x7fff001fed34 = t381;
    *(uint8_t*)0x7fff001fed33 = t382;
    *(uint8_t*)0x7fff001fed32 = t383;
    *(uint8_t*)0x7fff001fed31 = t384;
    *(uint64_t*)0x7fff001fed30 = v3084;

    // 0x1426e5f15: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3097;

    // 0x1426e5f1e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t385;
    *(uint8_t*)0x7fff001fed76 = t386;
    *(uint8_t*)0x7fff001fed75 = t387;
    *(uint8_t*)0x7fff001fed74 = t388;
    *(uint8_t*)0x7fff001fed73 = t389;
    *(uint8_t*)0x7fff001fed72 = t390;
    *(uint8_t*)0x7fff001fed71 = t391;
    *(uint64_t*)0x7fff001fed70 = v3110;

    // 0x1426e5f2d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t392;
    *(uint8_t*)0x7fff001fee06 = t393;
    *(uint8_t*)0x7fff001fee05 = t394;
    *(uint8_t*)0x7fff001fee04 = t395;
    *(uint8_t*)0x7fff001fee03 = t396;
    *(uint8_t*)0x7fff001fee02 = t397;
    *(uint8_t*)0x7fff001fee01 = t398;
    *(uint64_t*)0x7fff001fee00 = v3123;

    // 0x1426e5f39: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3136;

    // 0x1426e5f45: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t399;
    *(uint8_t*)0x7fff001fed16 = t400;
    *(uint8_t*)0x7fff001fed15 = t401;
    *(uint8_t*)0x7fff001fed14 = t402;
    *(uint8_t*)0x7fff001fed13 = t403;
    *(uint8_t*)0x7fff001fed12 = t404;
    *(uint8_t*)0x7fff001fed11 = t405;
    *(uint64_t*)0x7fff001fed10 = v3149;

    // 0x1426e5f54: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3162;

    // 0x1426e5f63: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t406;
    *(uint8_t*)0x7fff001fed9e = t407;
    *(uint8_t*)0x7fff001fed9d = t408;
    *(uint8_t*)0x7fff001fed9c = t409;
    *(uint8_t*)0x7fff001fed9b = t410;
    *(uint8_t*)0x7fff001fed9a = t411;
    *(uint8_t*)0x7fff001fed99 = t412;
    *(uint64_t*)0x7fff001fed98 = v3175;

    // 0x1426e5f72: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t413;
    *(uint8_t*)0x7fff001feda6 = t414;
    *(uint8_t*)0x7fff001feda5 = t415;
    *(uint8_t*)0x7fff001feda4 = t416;
    *(uint8_t*)0x7fff001feda3 = t417;
    *(uint8_t*)0x7fff001feda2 = t418;
    *(uint8_t*)0x7fff001feda1 = t419;
    *(uint64_t*)0x7fff001feda0 = v3188;

    // 0x1426e5f81: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t420;
    *(uint8_t*)0x7fff001fed86 = t421;
    *(uint8_t*)0x7fff001fed85 = t422;
    *(uint8_t*)0x7fff001fed84 = t423;
    *(uint8_t*)0x7fff001fed83 = t424;
    *(uint8_t*)0x7fff001fed82 = t425;
    *(uint8_t*)0x7fff001fed81 = t426;
    *(uint64_t*)0x7fff001fed80 = v3201;

    // 0x1426e5f8c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3214;

    // 0x1426e5fd8: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e5ffd: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e6007: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e60a5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3593;

    // 0x1426e60db: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3575;

    // 0x1426e60f1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3691;

    // 0x1426e613e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1e70bacf85e876bd;

    // 0x1426e6144: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3802;

    // 0x1426e6158: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3468;

    // 0x1426e61d7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3969;

    // 0x1426e61fb: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1426e6218: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xff47c873;

    // 0x1426e6248: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xff09ae62;

    // 0x1426e6252: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0xf6519e;

    // 0x1426e627a: mov qword ptr [rcx + r8], r9
    *(uint64_t*)0x7fff001fed08 = v4221;

    // 0x1426e62be: mov qword ptr [rdi + rcx], r8
    *(uint64_t*)0x7fff001fed08 = v4304;

    // 0x1426e62dd: mov qword ptr [rdi + rcx], r14
    *(uint8_t*)0x7fff001fed0f = t427;
    *(uint8_t*)0x7fff001fed0e = t428;
    *(uint8_t*)0x7fff001fed0d = t429;
    *(uint8_t*)0x7fff001fed0c = t430;
    *(uint8_t*)0x7fff001fed0b = t431;
    *(uint8_t*)0x7fff001fed0a = t432;
    *(uint8_t*)0x7fff001fed09 = t433;
    *(uint64_t*)0x7fff001fed08 = v4353;

    // 0x1426e6353: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4480;

    // 0x1426e635e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4442;

    // 0x1426e6369: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4520;

    // 0x1426e6373: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4543;

    // 0x1426e637a: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4562;

    // 0x1426e6395: cmp r10, r8
    *(bytes<0>*)<sym> = 0xe39a3c50305255f;

    // 0x1426e6398: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1426e63a8: cmp r10, r8
    *(bytes<0>*)<sym> = 0xe39a3c503052560;

    // 0x1426e63b1: mov qword ptr [rdi + rbx], r14
    *(uint8_t*)0x7fff001fed0f = t427;
    *(uint8_t*)0x7fff001fed0e = t428;
    *(uint8_t*)0x7fff001fed0d = t429;
    *(uint8_t*)0x7fff001fed0c = t430;
    *(uint8_t*)0x7fff001fed0b = t431;
    *(uint8_t*)0x7fff001fed0a = t432;
    *(uint8_t*)0x7fff001fed09 = t433;
    *(uint64_t*)0x7fff001fed08 = v4353;

    // 0x1426e6400: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4623;

    // 0x1426e645a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x80;
    *(uint8_t*)0x7fff001fedb6 = 0xac;
    *(uint8_t*)0x7fff001fedb5 = 0x10;
    *(uint8_t*)0x7fff001fedb4 = 0x1d;
    *(uint8_t*)0x7fff001fedb3 = 0x27;
    *(uint8_t*)0x7fff001fedb2 = 0x34;
    *(uint8_t*)0x7fff001fedb1 = 0xc4;
    *(uint64_t*)0x7fff001fedb0 = v4826;

    // 0x1426e6478: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x7a;
    *(uint8_t*)0x7fff001fed96 = 0xe7;
    *(uint8_t*)0x7fff001fed95 = 0xdd;
    *(uint8_t*)0x7fff001fed94 = 0x4e;
    *(uint8_t*)0x7fff001fed93 = 0xf7;
    *(uint8_t*)0x7fff001fed92 = 0xb0;
    *(uint8_t*)0x7fff001fed91 = 0xc3;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x1426e6543: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e654c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e6591: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e659a: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e65ab: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e65b9: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e65e7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xfe;
    *(uint8_t*)0x7fff001fedae = 0x35;
    *(uint8_t*)0x7fff001fedad = 0x73;
    *(uint8_t*)0x7fff001fedac = 0x3f;
    *(uint8_t*)0x7fff001fedab = 0x51;
    *(uint8_t*)0x7fff001fedaa = 0xdf;
    *(uint8_t*)0x7fff001feda9 = 0x71;
    *(uint64_t*)0x7fff001feda8 = v5379;

    // 0x1426e661d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x27;
    *(uint8_t*)0x7fff001fed49 = 0xc2;
    *(uint64_t*)0x7fff001fed48 = v5447;

    // 0x1426e66fb: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t434;
    *(uint8_t*)0x7fff001fed46 = t435;
    *(uint8_t*)0x7fff001fed45 = t436;
    *(uint8_t*)0x7fff001fed44 = t437;
    *(uint8_t*)0x7fff001fed43 = t438;
    *(uint8_t*)0x7fff001fed42 = t439;
    *(uint8_t*)0x7fff001fed41 = t440;
    *(uint64_t*)0x7fff001fed40 = v5704;

    // 0x1426e6750: cmp r8, rax
    *(bytes<0>*)<sym> = t441;

    // 0x1426e675b: and eax, edx
    *(bytes<0>*)<sym> = t442;

    // 0x1426e6760: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t443;
    *(uint8_t*)0x7fff001fee06 = t444;
    *(uint8_t*)0x7fff001fee05 = t445;
    *(uint8_t*)0x7fff001fee04 = t446;
    *(uint8_t*)0x7fff001fee03 = t447;
    *(uint8_t*)0x7fff001fee02 = t448;
    *(uint8_t*)0x7fff001fee01 = t449;
    *(uint64_t*)0x7fff001fee00 = v5821;

    // 0x1426e686f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6127;

    // 0x1426e6888: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t450;
    *(uint8_t*)0x7fff001fede6 = t451;
    *(uint8_t*)0x7fff001fede5 = t452;
    *(uint8_t*)0x7fff001fede4 = t453;
    *(uint8_t*)0x7fff001fede3 = t454;
    *(uint8_t*)0x7fff001fede2 = t455;
    *(uint8_t*)0x7fff001fede1 = t456;
    *(uint64_t*)0x7fff001fede0 = v6162;

    // 0x1426e68ce: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6229;

    // 0x1426e6967: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t457;
    *(uint8_t*)0x7fff001fedce = t458;
    *(uint8_t*)0x7fff001fedcd = t459;
    *(uint8_t*)0x7fff001fedcc = t460;
    *(uint8_t*)0x7fff001fedcb = t461;
    *(uint8_t*)0x7fff001fedca = t462;
    *(uint8_t*)0x7fff001fedc9 = t463;
    *(uint64_t*)0x7fff001fedc8 = v6285;

    // 0x1426e6a4e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6698;

    // 0x1426e6b28: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6946;

    // 0x1426e6b72: cmp r8, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x1426e6bb4: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t465;
    *(uint8_t*)0x7fff001feda6 = t466;
    *(uint8_t*)0x7fff001feda5 = t467;
    *(uint8_t*)0x7fff001feda4 = t468;
    *(uint8_t*)0x7fff001feda3 = t469;
    *(uint8_t*)0x7fff001feda2 = t470;
    *(uint8_t*)0x7fff001feda1 = t471;
    *(uint64_t*)0x7fff001feda0 = v7111;

    // 0x1426e6bfb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v7219;

    // 0x1426e6c41: and edi, 0x60fdf4
    *(bytes<0>*)<sym> = t479;

    // 0x1426e6c49: cmp rcx, rsi
    *(bytes<0>*)<sym> = t480;

    // 0x1426e6c4f: or ebx, edi
    *(bytes<0>*)<sym> = t481;

    // 0x1426e6c51: cmp rsi, rdx
    *(bytes<0>*)<sym> = t482;

    // 0x1426e6c54: adc eax, 0
    *(bytes<0>*)<sym> = t483;

    // 0x1426e6c57: sub eax, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x1426e6c59: add eax, 0x307efa
    *(bytes<0>*)<sym> = t485;

    // 0x1426e6c82: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7413;

    // 0x1426e6cde: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6674;

    // 0x1426e6d33: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7053;

    // 0x1426e6d3e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t486;
    *(uint8_t*)0x7fff001fed8e = t487;
    *(uint8_t*)0x7fff001fed8d = t488;
    *(uint8_t*)0x7fff001fed8c = t489;
    *(uint8_t*)0x7fff001fed8b = t490;
    *(uint8_t*)0x7fff001fed8a = t491;
    *(uint8_t*)0x7fff001fed89 = t492;
    *(uint64_t*)0x7fff001fed88 = v7711;

    // 0x1426e6d5b: mov eax, esi
    *(bytes<0>*)<sym> = t493;

    // 0x1426e6dbb: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7878;

    // 0x1426e6dc6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x6;
    *(uint64_t*)0x7fff001fed98 = v7900;

    // 0x1426e6dd0: mov eax, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x1426e6dd3: or eax, r13d
    *(bytes<0>*)<sym> = t495;

    // 0x1426e6dd6: lea r10d, [r12 + r13]
    *(bytes<0>*)<sym> = t496;

    // 0x1426e6ddd: sub r10d, eax
    *(bytes<0>*)<sym> = t497;

    // 0x1426e6de0: mov edx, r13d
    *(bytes<0>*)<sym> = t498;

    // 0x1426e6de8: and edx, eax
    *(bytes<0>*)<sym> = t499;

    // 0x1426e6dea: and ecx, eax
    *(bytes<0>*)<sym> = t500;

    // 0x1426e6dec: and r10d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x1426e6df6: mov edi, r12d
    *(bytes<0>*)<sym> = t502;

    // 0x1426e6df9: and edi, eax
    *(bytes<0>*)<sym> = t503;

    // 0x1426e6e08: lea r14d, [rbx + r12]
    *(bytes<0>*)<sym> = t504;

    // 0x1426e6e0c: or r12d, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x1426e6e11: cmp edx, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x1426e6e1a: cmp r10d, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x1426e6e21: add r14d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x1426e6e27: and ecx, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x1426e6e2a: sub r14d, r12d
    *(bytes<0>*)<sym> = t510;

    // 0x1426e6e2d: sub r14d, r8d
    *(bytes<0>*)<sym> = t511;

    // 0x1426e6e30: and r9d, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x1426e6e45: mov r14d, r11d
    *(bytes<0>*)<sym> = t513;

    // 0x1426e6e48: or r14d, edx
    *(bytes<0>*)<sym> = t514;

    // 0x1426e6e4d: cmp edi, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x1426e6e67: mov qword ptr [rdi + r13], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v8158;

    // 0x1426e6e6b: add ebx, esi
    *(bytes<0>*)<sym> = t516;

    // 0x1426e6e6f: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t517;

    // 0x1426e6e79: and edi, esi
    *(bytes<0>*)<sym> = t518;

    // 0x1426e6e7b: or edi, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1426e6e7f: cmp r9d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1426e6e8d: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = t521;
    *(uint8_t*)0x7fff001fee46 = t522;
    *(uint8_t*)0x7fff001fee45 = t523;
    *(uint8_t*)0x7fff001fee44 = t524;
    *(uint8_t*)0x7fff001fee43 = t525;
    *(uint8_t*)0x7fff001fee42 = t526;
    *(uint8_t*)0x7fff001fee41 = t527;
    *(uint64_t*)0x7fff001fee40 = v8229;

    // 0x1426e6e97: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
    *(uint64_t*)0x7fff001fee48 = v8242;

    // 0x1426e6ea2: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x6;
    *(uint64_t*)0x7fff001fee70 = v8255;

    // 0x1426e6ea9: add r12d, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x1426e6eac: neg r12d
    *(bytes<0>*)<sym> = t536;

    // 0x1426e6eb1: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t537;

    // 0x1426e6ebb: and ecx, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x1426e6ebe: or ecx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x1426e6ec0: add ecx, r14d
    *(bytes<0>*)<sym> = t540;

    // 0x1426e6ec3: add r11d, edx
    *(bytes<0>*)<sym> = t541;

    // 0x1426e6ec6: add r11d, edi
    *(bytes<0>*)<sym> = t542;

    // 0x1426e6ec9: sub r11d, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x1426e6f14: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t544;
    *(uint8_t*)0x7fff001fee96 = t545;
    *(uint8_t*)0x7fff001fee95 = t546;
    *(uint8_t*)0x7fff001fee94 = t547;
    *(uint8_t*)0x7fff001fee93 = t548;
    *(uint8_t*)0x7fff001fee92 = t549;
    *(uint8_t*)0x7fff001fee91 = t550;
    *(uint64_t*)0x7fff001fee90 = v8425;

    // 0x1426e6f29: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t551;
    *(uint8_t*)0x7fff001fef2e = t552;
    *(uint8_t*)0x7fff001fef2d = t553;
    *(uint8_t*)0x7fff001fef2c = t554;
    *(uint8_t*)0x7fff001fef2b = t555;
    *(uint8_t*)0x7fff001fef2a = t556;
    *(uint8_t*)0x7fff001fef29 = t557;
    *(uint64_t*)0x7fff001fef28 = v8458;

    // 0x1426e6f91: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t558;
    *(uint8_t*)0x7fff001fed86 = t559;
    *(uint8_t*)0x7fff001fed85 = t560;
    *(uint8_t*)0x7fff001fed84 = t561;
    *(uint8_t*)0x7fff001fed83 = t562;
    *(uint8_t*)0x7fff001fed82 = t563;
    *(uint8_t*)0x7fff001fed81 = t564;
    *(uint64_t*)0x7fff001fed80 = v8563;

    // 0x1426e704c: mov qword ptr [rdi + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8765;

    // 0x1426e707d: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t565;
    *(uint8_t*)0x7fff001fefb6 = t566;
    *(uint8_t*)0x7fff001fefb5 = t567;
    *(uint8_t*)0x7fff001fefb4 = t568;
    *(uint8_t*)0x7fff001fefb3 = t569;
    *(uint8_t*)0x7fff001fefb2 = t570;
    *(uint8_t*)0x7fff001fefb1 = t571;
    *(uint64_t*)0x7fff001fefb0 = v8842;

    // 0x1426e70f7: mov qword ptr [r10 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t572;
    *(uint8_t*)0x7fff001fefde = t573;
    *(uint8_t*)0x7fff001fefdd = t574;
    *(uint8_t*)0x7fff001fefdc = t575;
    *(uint8_t*)0x7fff001fefdb = t576;
    *(uint8_t*)0x7fff001fefda = t577;
    *(uint8_t*)0x7fff001fefd9 = t578;
    *(uint64_t*)0x7fff001fefd8 = v8965;

    // 0x140418bd6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x140418bdb;

    // 0x140418be3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x140418be7;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t581;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t582;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x690;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0x3b0;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = t583;
    *(uint8_t*)0x7fff001feff6 = t584;
    *(uint8_t*)0x7fff001feff5 = t585;
    *(uint8_t*)0x7fff001feff4 = t586;
    *(uint8_t*)0x7fff001feff3 = t587;
    *(uint8_t*)0x7fff001feff2 = t588;
    *(uint8_t*)0x7fff001feff1 = t589;
    *(uint64_t*)0x7fff001feff0 = v9174;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v9206;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x6;
    *(uint64_t*)0x7fff001fefd8 = v9128;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = t590;
    *(uint8_t*)0x7fff001fefd6 = t591;
    *(uint8_t*)0x7fff001fefd5 = t592;
    *(uint8_t*)0x7fff001fefd4 = t593;
    *(uint8_t*)0x7fff001fefd3 = t594;
    *(uint8_t*)0x7fff001fefd2 = t595;
    *(uint8_t*)0x7fff001fefd1 = t596;
    *(uint64_t*)0x7fff001fefd0 = v9208;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t597;
    *(uint8_t*)0x7fff001fefce = t598;
    *(uint8_t*)0x7fff001fefcd = t599;
    *(uint8_t*)0x7fff001fefcc = t600;
    *(uint8_t*)0x7fff001fefcb = t601;
    *(uint8_t*)0x7fff001fefca = t602;
    *(uint8_t*)0x7fff001fefc9 = t603;
    *(uint64_t*)0x7fff001fefc8 = v9122;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t604;
    *(uint8_t*)0x7fff001fefc6 = t605;
    *(uint8_t*)0x7fff001fefc5 = t606;
    *(uint8_t*)0x7fff001fefc4 = t607;
    *(uint8_t*)0x7fff001fefc3 = t608;
    *(uint8_t*)0x7fff001fefc2 = t609;
    *(uint8_t*)0x7fff001fefc1 = t610;
    *(uint64_t*)0x7fff001fefc0 = v9200;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = t590;
    *(uint8_t*)0x7fff001fefbe = t591;
    *(uint8_t*)0x7fff001fefbd = t592;
    *(uint8_t*)0x7fff001fefbc = t593;
    *(uint8_t*)0x7fff001fefbb = t594;
    *(uint8_t*)0x7fff001fefba = t595;
    *(uint8_t*)0x7fff001fefb9 = t596;
    *(uint8_t*)0x7fff001fefb7 = t590;
    *(uint8_t*)0x7fff001fefb6 = t591;
    *(uint8_t*)0x7fff001fefb5 = t592;
    *(uint8_t*)0x7fff001fefb4 = t593;
    *(uint8_t*)0x7fff001fefb3 = t594;
    *(uint8_t*)0x7fff001fefb2 = t595;
    *(uint8_t*)0x7fff001fefb1 = t596;
    *(uint128_t*)0x7fff001fefb0 = v9215;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t611;
    *(uint8_t*)0x7fff001fef86 = t612;
    *(uint8_t*)0x7fff001fef85 = t613;
    *(uint8_t*)0x7fff001fef84 = t614;
    *(uint8_t*)0x7fff001fef83 = t615;
    *(uint8_t*)0x7fff001fef82 = t616;
    *(uint8_t*)0x7fff001fef81 = t617;
    *(uint64_t*)0x7fff001fef80 = v9172;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
