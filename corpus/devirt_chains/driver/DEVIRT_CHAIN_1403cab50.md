# Devirtualized pseudocode — chain driver_1403cab50

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cab50` |
| seed | `0x340afb7dd233e395` |
| insns_emulated | `4000` |
| expected_insns | `1161` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142108998` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3554 |
| raw mem_writes | 3154 |
| stmts after lifting | 6708 |
| constant-only writes before fold | 4538 |
| constant-only writes after fold  | 4538 |
| byte-stores coalesced | 318 |
| stmts killed by DCE | 3361 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x3
   rdx = 0x1
   r12 = 0x3fff
   r13 = 0x0
   rsp = 0x7fff001fea90
   rip = 0x1421089a2
```

## CSE common sub-expressions

```
    t1 = (v4333 - v3839)
    t2 = (v4349 - v3839)
    t3 = (v4359 - v4345)
    t4 = (v4345 + v3839)
    t5 = (v4411 + v4335)
    t6 = (v4411 + v4351)
    t7 = (v4421 - v4429)
    t8 = (v4402 + v3839)
    t9 = (v4441 + v4429)
   t10 = (v4501 + v4335)
   t11 = (v4501 + v4351)
   t12 = (v4525 - v4521)
   t13 = (v4521 + v4511)
   t14 = (v4535 + v3839)
   t15 = (v4585 + v4335)
   t16 = (v4585 + v4351)
   t17 = (v4595 - v4603)
   t18 = (v4576 + v3839)
   t19 = (v4615 + v4603)
   t20 = (v4335 + v4675)
   t21 = (v4675 + v4351)
   t22 = (v4666 + v3839)
   t23 = (v4691 - v4707)
   t24 = (v4699 + v4707)
   t25 = (v7035 - v6215)
   t26 = (v7082 - v6215)
   t27 = (v7076 - v7106)
   t28 = (v7122 - v7104)
   t29 = (v7104 + v7100)
   t30 = (v7124 - v7100)
   t31 = (v7132 + v7144)
   t32 = (v7134 - v7144)
   t33 = zext<?>(v7275)
   t34 = (v7280 - v7282)
   t35 = (v7282 + v7310)
   t36 = zext<?>(v7337)
   t37 = zext<?>(v7367)
   t38 = concat(0x0, (((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v7392)
   t40 = zext<?>(v7409)
   t41 = zext<?>(v7417)
   t42 = zext<?>(v7425)
   t43 = zext<?>(v7442)
   t44 = concat(extract<63:8>(v7443), extract<7:0>(v7442))
   t45 = concat(0x0, (((~(v7460) & ~(v7464)) == 1) ? 0x1 : 0x0))
   t46 = concat(extract<63:8>(v7393), ((v7473 == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, ((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7473 == 1) ? 0x1 : 0x0)))
   t48 = concat(0x0, (((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7473 == 1) ? 0x1 : 0x0)) | (((~(v7460) & ~(v7464)) == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, ((((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7473 == 1) ? 0x1 : 0x0)) | (((~(v7460) & ~(v7464)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7442)))
   t50 = zext<?>(v7500)
   t51 = zext<?>(v7503)
   t52 = zext<?>(v7511)
   t53 = zext<?>(v7519)
   t54 = (v7527 - v7314)
   t55 = (v7545 + v7553)
   t56 = (v7553 - v7314)
   t57 = (v7314 + v7539)
   t58 = (v7310 + v7539)
   t59 = (v7574 - v7539)
   t60 = -(v7584)
   t61 = (v7582 + v7610)
   t62 = (v7592 - v7610)
   t63 = (v7646 * v7648)
   t64 = (v7669 * v7667)
   t65 = (v7671 + v7650)
   t66 = (v7663 * v7644)
   t67 = (v7687 * v7648)
   t68 = (v7648 * v7667)
   t69 = (v7689 + v7683)
   t70 = (v7693 + v7683)
   t71 = (v7737 - v7735)
   t72 = (v7735 + v7747)
   t73 = (v6215 - v7751)
   t74 = (v7751 + v7769)
   t75 = (v7769 + v7759)
   t76 = -(v7783)
   t77 = (v7821 + v7717)
   t78 = (v7810 + v7781)
   t79 = -(v7851)
   t80 = (v7873 + v7851)
   t81 = -(v7877)
   t82 = (v8142 + v3323)
   t83 = (v8220 - v7977)
   t84 = (v8240 - v8247)
   t85 = (v8265 + v8257)
   t86 = (v8222 - v8279)
   t87 = (v8304 - v8247)
   t88 = (v8306 + v8297)
   t89 = (v8314 - v8275)
   t90 = (v8326 - v8322)
   t91 = (v8342 + v8334)
   t92 = (v8275 + v8247)
   t93 = (v8356 + v8322)
   t94 = (v8968 * v7905)
   t95 = (v9429 - v9102)
   t96 = (v9450 + v9431)
   t97 = (v9452 - v9411)
   t98 = concat(extract<63:8>(v9431), 0x0)
   t99 = (v17656 + v17654)
  t100 = (v17658 - v17666)
  t101 = (v17666 + v9102)
  t102 = (v17720 + v17730)
  t103 = zext<?>(v17817)
  t104 = zext<?>(v17820)
  t105 = zext<?>(v17828)
  t106 = zext<?>(v17831)
  t107 = (v17839 >> 0x1c)
  t108 = zext<?>(v17850)
  t109 = zext<?>(v17853)
  t110 = zext<?>(v17871)
  t111 = (v17872 << 0x1c)
  t112 = (v17832 | v17882)
  t113 = zext<?>(v17896)
  t114 = (v17904 >> 0x38)
  t115 = concat(extract<63:8>(v17906), (extract<7:0>(v17906) + zext<?>(v17915)))
  t116 = zext<?>(v17930)
  t117 = (v17931 << 0x38)
  t118 = (v17889 & v17940)
  t119 = (v17942 | v17933)
  t120 = (v17972 - v17964)
  t121 = (v17974 + v17982)
  t122 = (v18080 ^ v18076)
  t123 = (v18082 * v18076)
  t124 = (v18093 >> 0x3c)
  t125 = (v18102 >> 0x20)
  t126 = (v18104 >> (zext<64>(extract<7:0>(v18095)) & 0x3f))
  t127 = (v18120 ^ v18118)
  t128 = (v18122 * v18118)
  t129 = (v18133 >> 0x3c)
  t130 = (v18142 >> 0x20)
  t131 = (v18144 >> (zext<64>(extract<7:0>(v18135)) & 0x3f))
  t132 = (v18111 ^ v18089)
  t133 = (v18158 * v18076)
  t134 = (v18151 ^ v18129)
  t135 = (v18169 * v18118)
  t136 = (v18176 ^ v18165)
  t137 = concat(0x16dda6a4945597, ((v18195 == 1) ? 0x1 : 0x0))
  t138 = (v18205 ^ v18203)
  t139 = (v18207 * v18203)
  t140 = (v18218 >> 0x3c)
  t141 = (v18227 >> 0x20)
  t142 = (v18229 >> (zext<64>(extract<7:0>(v18220)) & 0x3f))
  t143 = (v18236 ^ v18214)
  t144 = (v18243 * v18203)
  t145 = (v18250 ^ v18165)
  t146 = concat(extract<63:8>(v18089), ((v18280 == 1) ? 0x1 : 0x0))
  t147 = (v18078 ^ v18288)
  t148 = (v18290 * v18288)
  t149 = (v18301 >> 0x3c)
  t150 = (v18310 >> 0x20)
  t151 = (v18312 >> (zext<64>(extract<7:0>(v18303)) & 0x3f))
  t152 = (v18319 ^ v18297)
  t153 = (v18326 * v18288)
  t154 = zext<?>(v18337)
  t155 = concat(extract<63:8>(v18338), (((v18280 == 1) ? 0x1 : 0x0) & ((v18195 == 1) ? 0x1 : 0x0)))
  t156 = (v18333 ^ v18165)
  t157 = concat(0x0, ((v18362 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v18393)
  t159 = zext<?>(v18396)
  t160 = (v18068 * v18397)
  t161 = (v18404 + v17788)
  t162 = (v18419 - v17992)
  t163 = (v17992 + v17964)
  t164 = (v18443 + v18453)
  t165 = (v18471 - v18473)
  t166 = (v18475 - v18513)
  t167 = (v18528 + v18520)
  t168 = (v18513 + v18473)
  t169 = (v18542 + v18538)
  t170 = (v18623 + v17949)
  t171 = (v18667 - v18693)
  t172 = (v18683 + v18693)
  t173 = (v18705 + v18713)
  t174 = (v18755 - v18747)
  t175 = (v18765 + v18757)
  t176 = (v18777 + v18785)
  t177 = (v18866 * v18397)
  t178 = (v18966 + v18918)
  t179 = (v18970 - v19298)
  t180 = (v19547 ^ v19543)
  t181 = (v19549 * v19543)
  t182 = (v19560 >> 0x3c)
  t183 = (v19569 >> 0x20)
  t184 = (v19571 >> (zext<64>(extract<7:0>(v19562)) & 0x3f))
  t185 = (v19578 ^ v19556)
  t186 = (v19593 * v19543)
  t187 = (v19606 ^ v19604)
  t188 = (v19608 * v19604)
  t189 = (v19619 >> 0x3c)
  t190 = (v19628 >> 0x20)
  t191 = (v19630 >> (zext<64>(extract<7:0>(v19621)) & 0x3f))
  t192 = (v19637 ^ v19615)
  t193 = (v19644 * v19604)
  t194 = (v19600 ^ v19651)
  t195 = (v19662 ^ v19655)
  t196 = (v19673 ^ v19671)
  t197 = (v19675 * v19671)
  t198 = (v19686 >> 0x3c)
  t199 = (v19695 >> 0x20)
  t200 = (v19697 >> (zext<64>(extract<7:0>(v19688)) & 0x3f))
  t201 = (v19704 ^ v19682)
  t202 = (v19711 * v19671)
  t203 = (v19718 ^ v19651)
  t204 = (v19731 ^ v19729)
  t205 = (v19733 * v19729)
  t206 = (v19744 >> 0x3c)
  t207 = (v19753 >> 0x20)
  t208 = (v19755 >> (zext<64>(extract<7:0>(v19746)) & 0x3f))
  t209 = (v19769 ^ v19722)
  t210 = (v19771 | v19664)
  t211 = (v19762 ^ v19740)
  t212 = (v19785 * v19729)
  t213 = (v19792 ^ v19651)
  t214 = (v19803 ^ v19796)
  t215 = (v19805 | v19778)
  t216 = concat(0x0, ((v19882 == 1) ? 0x1 : 0x0))
  t217 = (v19545 ^ v19897)
  t218 = (v19899 * v19897)
  t219 = (v19910 >> 0x3c)
  t220 = (v19919 >> 0x20)
  t221 = (v19921 >> (zext<64>(extract<7:0>(v19912)) & 0x3f))
  t222 = (v19928 ^ v19906)
  t223 = (v19935 * v19897)
  t224 = (v19942 ^ v19651)
  t225 = (v19964 - v19585)
  t226 = (v19974 - v19866)
  t227 = (v19990 + v19982)
  t228 = zext<?>(v20000)
  t229 = zext<?>(v20003)
  t230 = (v19992 * v20004)
  t231 = (v20022 + v19866)
  t232 = (v19858 - v20026)
  t233 = (v20047 + v20039)
  t234 = (v20061 ^ v20057)
  t235 = (v20063 * v20057)
  t236 = (v20074 >> 0x3c)
  t237 = (v20083 >> 0x20)
  t238 = (v20085 >> (zext<64>(extract<7:0>(v20076)) & 0x3f))
  t239 = (v20092 ^ v20070)
  t240 = (v20108 ^ v20106)
  t241 = (v20110 * v20106)
  t242 = (v20121 >> 0x3c)
  t243 = (v20130 >> 0x20)
  t244 = (v20132 >> (zext<64>(extract<7:0>(v20123)) & 0x3f))
  t245 = (v20099 * v20057)
  t246 = (v20139 ^ v20117)
  t247 = (v20150 * v20106)
  t248 = (v20157 ^ v20146)
  t249 = concat(0x0, ((v20211 == 1) ? 0x1 : 0x0))
  t250 = (v20224 ^ v20222)
  t251 = (v20226 * v20222)
  t252 = (v20237 >> 0x3c)
  t253 = (v20246 >> 0x20)
  t254 = (v20248 >> (zext<64>(extract<7:0>(v20239)) & 0x3f))
  t255 = (v20255 ^ v20233)
  t256 = (v20262 * v20222)
  t257 = (v20269 ^ v20146)
  t258 = concat(0x0, ((v20295 == 1) ? 0x1 : 0x0))
  t259 = (v20312 ^ v20310)
  t260 = (v20314 * v20310)
  t261 = (v20325 >> 0x3c)
  t262 = (v20334 >> 0x20)
  t263 = (v20336 >> (zext<64>(extract<7:0>(v20327)) & 0x3f))
  t264 = (v20343 ^ v20321)
  t265 = (v20350 * v20310)
  t266 = zext<?>(v20361)
  t267 = concat(extract<63:8>(v20362), (((v20211 == 1) ? 0x1 : 0x0) & ((v20295 == 1) ? 0x1 : 0x0)))
  t268 = concat(extract<63:8>(v20362), ((((v20211 == 1) ? 0x1 : 0x0) & ((v20295 == 1) ? 0x1 : 0x0)) & 0x1))
  t269 = (v20357 ^ v20146)
  t270 = concat(0x0, ((v20402 == 1) ? 0x1 : 0x0))
  t271 = (v20059 ^ v20406)
  t272 = (v20408 * v20406)
  t273 = (v20419 >> 0x3c)
  t274 = (v20428 >> 0x20)
  t275 = (v20430 >> (zext<64>(extract<7:0>(v20421)) & 0x3f))
  t276 = (v20437 ^ v20415)
  t277 = (v20444 * v20406)
  t278 = (v20451 ^ v20146)
  t279 = (v20473 - v19585)
  t280 = (v20483 - v19866)
  t281 = (v20491 - v20022)
  t282 = (v20499 - v20185)
  t283 = (v20517 ^ v20515)
  t284 = (v20519 * v20515)
  t285 = (v20530 >> 0x3c)
  t286 = (v20539 >> 0x20)
  t287 = (v20541 >> (zext<64>(extract<7:0>(v20532)) & 0x3f))
  t288 = (v20555 + v20507)
  t289 = (v20548 ^ v20526)
  t290 = (v20565 * v20515)
  t291 = (v20572 ^ v18165)
  t292 = (v20594 - v19585)
  t293 = (v20604 - v19866)
  t294 = (v20612 - v20022)
  t295 = zext<?>(v20629)
  t296 = zext<?>(v20632)
  t297 = (v20557 * v20633)
  t298 = (v20620 - v20185)
  t299 = (v20657 - v20640)
  t300 = (v20673 + v20665)
  t301 = (v20691 + v20026)
  t302 = (v20699 + v20185)
  t303 = (v20707 + v20640)
  t304 = (v20723 + v20715)
  t305 = zext<?>(v20735)
  t306 = (v20675 * v20736)
  t307 = (v20725 + v20743)
  t308 = (v20781 | v20004)
  t309 = (v20795 | v20747)
  t310 = (v20788 | v20797)
  t311 = (v21199 - v21201)
  t312 = (v21203 * v20956)
  t313 = (v21211 + v21201)
  t314 = zext<?>(v22431)
  t315 = zext<?>(v22439)
  t316 = zext<?>(v22535)
  t317 = concat(extract<63:8>(v22536), (((v18362 == 1) ? 0x1 : 0x0) & ((v18195 == 1) ? 0x1 : 0x0)))
  t318 = concat(extract<63:8>(v22536), ((((v18362 == 1) ? 0x1 : 0x0) & ((v18195 == 1) ? 0x1 : 0x0)) & ((v18280 == 1) ? 0x1 : 0x0)))
  t319 = zext<?>(v22553)
  t320 = zext<?>(v22556)
  t321 = zext<?>(v22566)
  t322 = zext<?>(v22574)
  t323 = zext<?>(v22577)
  t324 = zext<?>(v22587)
  t325 = zext<?>(v22595)
  t326 = zext<?>(v22603)
  t327 = (v22527 * v22648)
  t328 = (v22515 * v22648)
  t329 = (v22658 - v22654)
  t330 = (v22666 - (v22650 + zext<?>(v22676)))
  t331 = (v22682 * v22604)
  t332 = (v22674 * v22604)
  t333 = extract<127:64>((zext<?>(v22674) * zext<?>(v22604)))
  t334 = (v22706 | v22701)
  t335 = (v22654 + v22342)
  t336 = ((v22650 + v22328) + zext<?>(v22719))
  t337 = (v22725 + zext<?>(v22735))
  t338 = (v22733 + v22705)
  t339 = ((v22741 + v22710) + zext<?>(v22751))
  t340 = (v22787 * v22789)
  t341 = (v22795 + v22791)
  t342 = (v22805 - v22789)
  t343 = (v22807 * v22815)
  t344 = (v22817 + v22789)
  t345 = (v22840 + v22789)
  t346 = -(v22844)
  t347 = (v22856 * v20633)
  t348 = (v22844 + v22864)
  t349 = (v22874 - v22864)
  t350 = (v22890 * v20736)
  t351 = (v22898 + v22882)
  t352 = (v23049 * v22815)
  t353 = extract<63:56>(v2048)
  t354 = extract<55:48>(v2048)
  t355 = extract<47:40>(v2048)
  t356 = extract<39:32>(v2048)
  t357 = extract<31:24>(v2048)
  t358 = extract<23:16>(v2048)
  t359 = extract<15:8>(v2048)
  t360 = extract<63:56>(v2050)
  t361 = extract<55:48>(v2050)
  t362 = extract<47:40>(v2050)
  t363 = extract<39:32>(v2050)
  t364 = extract<31:24>(v2050)
  t365 = extract<23:16>(v2050)
  t366 = extract<15:8>(v2050)
  t367 = extract<63:56>(v2054)
  t368 = extract<55:48>(v2054)
  t369 = extract<47:40>(v2054)
  t370 = extract<39:32>(v2054)
  t371 = extract<31:24>(v2054)
  t372 = extract<23:16>(v2054)
  t373 = extract<15:8>(v2054)
  t374 = extract<63:56>(v2058)
  t375 = extract<55:48>(v2058)
  t376 = extract<47:40>(v2058)
  t377 = extract<39:32>(v2058)
  t378 = extract<31:24>(v2058)
  t379 = extract<23:16>(v2058)
  t380 = extract<15:8>(v2058)
  t381 = extract<63:56>(v2056)
  t382 = extract<55:48>(v2056)
  t383 = extract<47:40>(v2056)
  t384 = extract<39:32>(v2056)
  t385 = extract<31:24>(v2056)
  t386 = extract<23:16>(v2056)
  t387 = extract<15:8>(v2056)
  t388 = extract<63:56>(v2051)
  t389 = extract<55:48>(v2051)
  t390 = extract<47:40>(v2051)
  t391 = extract<39:32>(v2051)
  t392 = extract<31:24>(v2051)
  t393 = extract<23:16>(v2051)
  t394 = extract<15:8>(v2051)
  t395 = extract<63:56>(v2053)
  t396 = extract<55:48>(v2053)
  t397 = extract<47:40>(v2053)
  t398 = extract<39:32>(v2053)
  t399 = extract<31:24>(v2053)
  t400 = extract<23:16>(v2053)
  t401 = extract<15:8>(v2053)
  t402 = extract<63:56>(v2055)
  t403 = extract<55:48>(v2055)
  t404 = extract<47:40>(v2055)
  t405 = extract<39:32>(v2055)
  t406 = extract<31:24>(v2055)
  t407 = extract<23:16>(v2055)
  t408 = extract<15:8>(v2055)
  t409 = extract<63:56>(v2057)
  t410 = extract<55:48>(v2057)
  t411 = extract<47:40>(v2057)
  t412 = extract<39:32>(v2057)
  t413 = extract<31:24>(v2057)
  t414 = extract<23:16>(v2057)
  t415 = extract<15:8>(v2057)
  t416 = extract<63:56>(v2403)
  t417 = extract<55:48>(v2403)
  t418 = extract<47:40>(v2403)
  t419 = extract<39:32>(v2403)
  t420 = extract<31:24>(v2403)
  t421 = extract<23:16>(v2403)
  t422 = extract<15:8>(v2403)
  t423 = extract<63:56>(v2059)
  t424 = extract<55:48>(v2059)
  t425 = extract<47:40>(v2059)
  t426 = extract<39:32>(v2059)
  t427 = extract<31:24>(v2059)
  t428 = extract<23:16>(v2059)
  t429 = extract<15:8>(v2059)
  t430 = extract<63:56>(v2049)
  t431 = extract<55:48>(v2049)
  t432 = extract<47:40>(v2049)
  t433 = extract<39:32>(v2049)
  t434 = extract<31:24>(v2049)
  t435 = extract<23:16>(v2049)
  t436 = extract<15:8>(v2049)
  t437 = extract<63:56>(v3787)
  t438 = extract<55:48>(v3787)
  t439 = extract<47:40>(v3787)
  t440 = extract<39:32>(v3787)
  t441 = extract<31:24>(v3787)
  t442 = extract<23:16>(v3787)
  t443 = extract<15:8>(v3787)
  t444 = extract<63:56>(v3813)
  t445 = extract<55:48>(v3813)
  t446 = extract<47:40>(v3813)
  t447 = extract<39:32>(v3813)
  t448 = extract<31:24>(v3813)
  t449 = extract<23:16>(v3813)
  t450 = extract<15:8>(v3813)
  t451 = extract<63:56>(v3826)
  t452 = extract<55:48>(v3826)
  t453 = extract<47:40>(v3826)
  t454 = extract<39:32>(v3826)
  t455 = extract<31:24>(v3826)
  t456 = extract<23:16>(v3826)
  t457 = extract<15:8>(v3826)
  t458 = extract<63:56>(v3854)
  t459 = extract<55:48>(v3854)
  t460 = extract<47:40>(v3854)
  t461 = extract<39:32>(v3854)
  t462 = extract<31:24>(v3854)
  t463 = extract<23:16>(v3854)
  t464 = extract<15:8>(v3854)
  t465 = extract<63:56>(v3867)
  t466 = extract<55:48>(v3867)
  t467 = extract<47:40>(v3867)
  t468 = extract<39:32>(v3867)
  t469 = extract<31:24>(v3867)
  t470 = extract<23:16>(v3867)
  t471 = extract<15:8>(v3867)
  t472 = extract<63:56>(v3880)
  t473 = extract<55:48>(v3880)
  t474 = extract<47:40>(v3880)
  t475 = extract<39:32>(v3880)
  t476 = extract<31:24>(v3880)
  t477 = extract<23:16>(v3880)
  t478 = extract<15:8>(v3880)
  t479 = extract<63:56>(v3893)
  t480 = extract<55:48>(v3893)
  t481 = extract<47:40>(v3893)
  t482 = extract<39:32>(v3893)
  t483 = extract<31:24>(v3893)
  t484 = extract<23:16>(v3893)
  t485 = extract<15:8>(v3893)
  t486 = extract<63:56>(v3919)
  t487 = extract<55:48>(v3919)
  t488 = extract<47:40>(v3919)
  t489 = extract<39:32>(v3919)
  t490 = extract<31:24>(v3919)
  t491 = extract<23:16>(v3919)
  t492 = extract<15:8>(v3919)
  t493 = extract<63:56>(v6086)
  t494 = extract<55:48>(v6086)
  t495 = extract<47:40>(v6086)
  t496 = extract<39:32>(v6086)
  t497 = extract<31:24>(v6086)
  t498 = extract<23:16>(v6086)
  t499 = extract<15:8>(v6086)
  t500 = extract<63:56>(v7186)
  t501 = extract<55:48>(v7186)
  t502 = extract<47:40>(v7186)
  t503 = extract<39:32>(v7186)
  t504 = extract<31:24>(v7186)
  t505 = extract<23:16>(v7186)
  t506 = extract<15:8>(v7186)
  t507 = (0xffffffff * extract<31:0>(v3880))
  t508 = (v7275 & 0x3fff)
  t509 = (v7275 >> 0xe)
  t510 = -(extract<15:0>(v7337))
  t511 = (v7367 + extract<31:0>(v7390))
  t512 = (0x3fff & v7392)
  t513 = (v7392 << 0xe)
  t514 = (v7417 | v7337)
  t515 = (v7275 >> 0x1c)
  t516 = -(extract<15:0>(v7409))
  t517 = (v7392 & 0x3fff)
  t518 = ((((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7473 == 1) ? 0x1 : 0x0)) | (((~(v7460) & ~(v7464)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7442))
  t519 = zext<?>(v7499)
  t520 = (v7500 << 0x1c)
  t521 = (v7425 & 0xfffffff)
  t522 = (v7511 | v7503)
  t523 = extract<63:56>(v7555)
  t524 = extract<55:48>(v7555)
  t525 = extract<47:40>(v7555)
  t526 = extract<39:32>(v7555)
  t527 = extract<31:24>(v7555)
  t528 = extract<23:16>(v7555)
  t529 = extract<15:8>(v7555)
  t530 = extract<63:56>(v8014)
  t531 = extract<55:48>(v8014)
  t532 = extract<47:40>(v8014)
  t533 = extract<39:32>(v8014)
  t534 = extract<31:24>(v8014)
  t535 = extract<23:16>(v8014)
  t536 = extract<15:8>(v8014)
  t537 = extract<63:56>(v7636)
  t538 = extract<55:48>(v7636)
  t539 = extract<47:40>(v7636)
  t540 = extract<39:32>(v7636)
  t541 = extract<31:24>(v7636)
  t542 = extract<23:16>(v7636)
  t543 = extract<15:8>(v7636)
  t544 = extract<63:56>(v7825)
  t545 = extract<55:48>(v7825)
  t546 = extract<47:40>(v7825)
  t547 = extract<39:32>(v7825)
  t548 = extract<31:24>(v7825)
  t549 = extract<23:16>(v7825)
  t550 = extract<15:8>(v7825)
  t551 = extract<63:56>(v7833)
  t552 = extract<55:48>(v7833)
  t553 = extract<47:40>(v7833)
  t554 = extract<39:32>(v7833)
  t555 = extract<31:24>(v7833)
  t556 = extract<23:16>(v7833)
  t557 = extract<15:8>(v7833)
  t558 = extract<63:56>(v7905)
  t559 = extract<55:48>(v7905)
  t560 = extract<47:40>(v7905)
  t561 = extract<39:32>(v7905)
  t562 = extract<31:24>(v7905)
  t563 = extract<23:16>(v7905)
  t564 = extract<15:8>(v7905)
  t565 = extract<63:56>(v7979)
  t566 = extract<55:48>(v7979)
  t567 = extract<47:40>(v7979)
  t568 = extract<39:32>(v7979)
  t569 = extract<31:24>(v7979)
  t570 = extract<23:16>(v7979)
  t571 = extract<15:8>(v7979)
  t572 = extract<63:56>(v8146)
  t573 = extract<55:48>(v8146)
  t574 = extract<47:40>(v8146)
  t575 = extract<39:32>(v8146)
  t576 = extract<31:24>(v8146)
  t577 = extract<23:16>(v8146)
  t578 = extract<15:8>(v8146)
  t579 = extract<63:56>(v8372)
  t580 = extract<55:48>(v8372)
  t581 = extract<47:40>(v8372)
  t582 = extract<39:32>(v8372)
  t583 = extract<31:24>(v8372)
  t584 = extract<23:16>(v8372)
  t585 = extract<15:8>(v8372)
  t586 = extract<63:56>(v8773)
  t587 = extract<55:48>(v8773)
  t588 = extract<47:40>(v8773)
  t589 = extract<39:32>(v8773)
  t590 = extract<31:24>(v8773)
  t591 = extract<23:16>(v8773)
  t592 = extract<15:8>(v8773)
  t593 = extract<63:56>(v8813)
  t594 = extract<55:48>(v8813)
  t595 = extract<47:40>(v8813)
  t596 = extract<39:32>(v8813)
  t597 = extract<31:24>(v8813)
  t598 = extract<23:16>(v8813)
  t599 = extract<15:8>(v8813)
  t600 = extract<63:56>(v8970)
  t601 = extract<55:48>(v8970)
  t602 = extract<47:40>(v8970)
  t603 = extract<39:32>(v8970)
  t604 = extract<31:24>(v8970)
  t605 = extract<23:16>(v8970)
  t606 = extract<15:8>(v8970)
  t607 = extract<63:56>(v8985)
  t608 = extract<55:48>(v8985)
  t609 = extract<47:40>(v8985)
  t610 = extract<39:32>(v8985)
  t611 = extract<31:24>(v8985)
  t612 = extract<23:16>(v8985)
  t613 = extract<15:8>(v8985)
  t614 = extract<63:56>(v8998)
  t615 = extract<55:48>(v8998)
  t616 = extract<47:40>(v8998)
  t617 = extract<39:32>(v8998)
  t618 = extract<31:24>(v8998)
  t619 = extract<23:16>(v8998)
  t620 = extract<15:8>(v8998)
  t621 = extract<63:56>(v9011)
  t622 = extract<55:48>(v9011)
  t623 = extract<47:40>(v9011)
  t624 = extract<39:32>(v9011)
  t625 = extract<31:24>(v9011)
  t626 = extract<23:16>(v9011)
  t627 = extract<15:8>(v9011)
  t628 = extract<63:56>(v9037)
  t629 = extract<55:48>(v9037)
  t630 = extract<47:40>(v9037)
  t631 = extract<39:32>(v9037)
  t632 = extract<31:24>(v9037)
  t633 = extract<23:16>(v9037)
  t634 = extract<15:8>(v9037)
  t635 = extract<63:56>(v9050)
  t636 = extract<55:48>(v9050)
  t637 = extract<47:40>(v9050)
  t638 = extract<39:32>(v9050)
  t639 = extract<31:24>(v9050)
  t640 = extract<23:16>(v9050)
  t641 = extract<15:8>(v9050)
  t642 = extract<63:56>(v9063)
  t643 = extract<55:48>(v9063)
  t644 = extract<47:40>(v9063)
  t645 = extract<39:32>(v9063)
  t646 = extract<31:24>(v9063)
  t647 = extract<23:16>(v9063)
  t648 = extract<15:8>(v9063)
  t649 = extract<63:56>(v9076)
  t650 = extract<55:48>(v9076)
  t651 = extract<47:40>(v9076)
  t652 = extract<39:32>(v9076)
  t653 = extract<31:24>(v9076)
  t654 = extract<23:16>(v9076)
  t655 = extract<15:8>(v9076)
  t656 = extract<63:56>(v9089)
  t657 = extract<55:48>(v9089)
  t658 = extract<47:40>(v9089)
  t659 = extract<39:32>(v9089)
  t660 = extract<31:24>(v9089)
  t661 = extract<23:16>(v9089)
  t662 = extract<15:8>(v9089)
  t663 = extract<63:56>(v9102)
  t664 = extract<55:48>(v9102)
  t665 = extract<47:40>(v9102)
  t666 = extract<39:32>(v9102)
  t667 = extract<31:24>(v9102)
  t668 = extract<23:16>(v9102)
  t669 = extract<15:8>(v9102)
  t670 = extract<63:56>(v9141)
  t671 = extract<55:48>(v9141)
  t672 = extract<47:40>(v9141)
  t673 = extract<39:32>(v9141)
  t674 = extract<31:24>(v9141)
  t675 = extract<23:16>(v9141)
  t676 = extract<15:8>(v9141)
  t677 = extract<63:56>(v9431)
  t678 = extract<55:48>(v9431)
  t679 = extract<47:40>(v9431)
  t680 = extract<39:32>(v9431)
  t681 = extract<31:24>(v9431)
  t682 = extract<23:16>(v9431)
  t683 = extract<15:8>(v9431)
  t684 = extract<63:56>(v9460)
  t685 = extract<55:48>(v9460)
  t686 = extract<47:40>(v9460)
  t687 = extract<39:32>(v9460)
  t688 = extract<31:24>(v9460)
  t689 = extract<23:16>(v9460)
  t690 = extract<15:8>(v9460)
  t691 = extract<63:56>(v17734)
  t692 = extract<55:48>(v17734)
  t693 = extract<47:40>(v17734)
  t694 = extract<39:32>(v17734)
  t695 = extract<31:24>(v17734)
  t696 = extract<23:16>(v17734)
  t697 = extract<15:8>(v17734)
  t698 = extract<31:0>(v17815)
  t699 = (v17817 & 0xfffffff)
  t700 = extract<31:0>((0x8 + v17815))
  t701 = (v17828 & 0xfffffff)
  t702 = extract<31:0>(v17843)
  t703 = (v17850 & 0xfffffff)
  t704 = (v17831 - v17820)
  t705 = (extract<31:0>(v17843) + zext<?>(v17865))
  t706 = (v17871 & 0xfffffff)
  t707 = (v17896 - v17853)
  t708 = (extract<7:0>(v17906) + zext<?>(v17915))
  t709 = zext<?>(v17929)
  t710 = (v18180 - v18187)
  t711 = ((v18195 == 1) ? 0x1 : 0x0)
  t712 = extract<63:56>(v18165)
  t713 = extract<55:48>(v18165)
  t714 = extract<47:40>(v18165)
  t715 = extract<39:32>(v18165)
  t716 = extract<31:24>(v18165)
  t717 = extract<23:16>(v18165)
  t718 = extract<15:8>(v18165)
  t719 = (v18254 - v18272)
  t720 = ((v18280 == 1) ? 0x1 : 0x0)
  t721 = extract<31:0>(v18282)
  t722 = (v18347 - v18354)
  t723 = ((v18362 == 1) ? 0x1 : 0x0)
  t724 = extract<31:0>(v18383)
  t725 = (((v18280 == 1) ? 0x1 : 0x0) & ((v18195 == 1) ? 0x1 : 0x0))
  t726 = zext<?>(v18392)
  t727 = (v18393 & extract<31:0>(v18383))
  t728 = extract<63:56>(v18397)
  t729 = extract<55:48>(v18397)
  t730 = extract<47:40>(v18397)
  t731 = extract<39:32>(v18397)
  t732 = extract<31:24>(v18396)
  t733 = extract<23:16>(v18396)
  t734 = extract<15:8>(v18396)
  t735 = extract<63:56>(v18494)
  t736 = extract<55:48>(v18494)
  t737 = extract<47:40>(v18494)
  t738 = extract<39:32>(v18494)
  t739 = extract<31:24>(v18494)
  t740 = extract<23:16>(v18494)
  t741 = extract<15:8>(v18494)
  t742 = extract<63:56>(v18550)
  t743 = extract<55:48>(v18550)
  t744 = extract<47:40>(v18550)
  t745 = extract<39:32>(v18550)
  t746 = extract<31:24>(v18550)
  t747 = extract<23:16>(v18550)
  t748 = extract<15:8>(v18550)
  t749 = extract<63:56>(v18719)
  t750 = extract<55:48>(v18719)
  t751 = extract<47:40>(v18719)
  t752 = extract<39:32>(v18719)
  t753 = extract<31:24>(v18719)
  t754 = extract<23:16>(v18719)
  t755 = extract<15:8>(v18719)
  t756 = extract<63:56>(v18789)
  t757 = extract<55:48>(v18789)
  t758 = extract<47:40>(v18789)
  t759 = extract<39:32>(v18789)
  t760 = extract<31:24>(v18789)
  t761 = extract<23:16>(v18789)
  t762 = extract<15:8>(v18789)
  t763 = extract<63:56>(v19321)
  t764 = extract<55:48>(v19321)
  t765 = extract<47:40>(v19321)
  t766 = extract<39:32>(v19321)
  t767 = extract<31:24>(v19321)
  t768 = extract<23:16>(v19321)
  t769 = extract<15:8>(v19321)
  t770 = extract<63:56>(v19946)
  t771 = extract<55:48>(v19946)
  t772 = extract<47:40>(v19946)
  t773 = extract<39:32>(v19946)
  t774 = extract<31:24>(v19946)
  t775 = extract<23:16>(v19946)
  t776 = extract<15:8>(v19946)
  t777 = extract<31:0>(v19884)
  t778 = (v20000 & 0x1)
  t779 = extract<63:56>(v20004)
  t780 = extract<55:48>(v20004)
  t781 = extract<47:40>(v20004)
  t782 = extract<39:32>(v20004)
  t783 = extract<31:24>(v20003)
  t784 = extract<23:16>(v20003)
  t785 = extract<15:8>(v20003)
  t786 = extract<63:56>(v20026)
  t787 = extract<55:48>(v20026)
  t788 = extract<47:40>(v20026)
  t789 = extract<39:32>(v20026)
  t790 = extract<31:24>(v20026)
  t791 = extract<23:16>(v20026)
  t792 = extract<15:8>(v20026)
  t793 = (v20189 - v20196)
  t794 = ((v20211 == 1) ? 0x1 : 0x0)
  t795 = extract<31:0>(v20213)
  t796 = (v20273 - v20280)
  t797 = (v20380 - v20387)
  t798 = extract<63:56>(v20455)
  t799 = extract<55:48>(v20455)
  t800 = extract<47:40>(v20455)
  t801 = extract<39:32>(v20455)
  t802 = extract<31:24>(v20455)
  t803 = extract<23:16>(v20455)
  t804 = extract<15:8>(v20455)
  t805 = extract<63:56>(v20576)
  t806 = extract<55:48>(v20576)
  t807 = extract<47:40>(v20576)
  t808 = extract<39:32>(v20576)
  t809 = extract<31:24>(v20576)
  t810 = extract<23:16>(v20576)
  t811 = extract<15:8>(v20576)
  t812 = ((((v20211 == 1) ? 0x1 : 0x0) & ((v20295 == 1) ? 0x1 : 0x0)) & 0x1)
  t813 = zext<?>(v20628)
  t814 = (v20629 & extract<31:0>(v20404))
  t815 = extract<63:56>(v20633)
  t816 = extract<55:48>(v20633)
  t817 = extract<47:40>(v20633)
  t818 = extract<39:32>(v20633)
  t819 = extract<31:24>(v20632)
  t820 = extract<23:16>(v20632)
  t821 = extract<15:8>(v20632)
  t822 = (v18396 & 0x1)
  t823 = extract<63:56>(v20736)
  t824 = extract<55:48>(v20736)
  t825 = extract<47:40>(v20736)
  t826 = extract<39:32>(v20736)
  t827 = extract<31:24>(v20735)
  t828 = extract<23:16>(v20735)
  t829 = extract<15:8>(v20735)
  t830 = extract<63:56>(v20760)
  t831 = extract<55:48>(v20760)
  t832 = extract<47:40>(v20760)
  t833 = extract<39:32>(v20760)
  t834 = extract<31:24>(v20760)
  t835 = extract<23:16>(v20760)
  t836 = extract<15:8>(v20760)
  t837 = extract<63:56>(v20797)
  t838 = extract<55:48>(v20797)
  t839 = extract<47:40>(v20797)
  t840 = extract<39:32>(v20797)
  t841 = extract<31:24>(v20797)
  t842 = extract<23:16>(v20797)
  t843 = extract<15:8>(v20797)
  t844 = extract<63:56>(v20949)
  t845 = extract<55:48>(v20949)
  t846 = extract<47:40>(v20949)
  t847 = extract<39:32>(v20949)
  t848 = extract<31:24>(v20949)
  t849 = extract<23:16>(v20949)
  t850 = extract<15:8>(v20949)
  t851 = extract<63:56>(v21215)
  t852 = extract<55:48>(v21215)
  t853 = extract<47:40>(v21215)
  t854 = extract<39:32>(v21215)
  t855 = extract<31:24>(v21215)
  t856 = extract<23:16>(v21215)
  t857 = extract<15:8>(v21215)
  t858 = (extract<31:0>(v22429) | 0xec9dafbd)
  t859 = (v22431 & 0x1)
  t860 = extract<63:56>(v22440)
  t861 = extract<55:48>(v22440)
  t862 = extract<47:40>(v22440)
  t863 = extract<39:32>(v22440)
  t864 = extract<31:24>(v22439)
  t865 = extract<23:16>(v22439)
  t866 = extract<15:8>(v22439)
  t867 = ((((v18362 == 1) ? 0x1 : 0x0) & ((v18195 == 1) ? 0x1 : 0x0)) & ((v18280 == 1) ? 0x1 : 0x0))
  t868 = zext<?>(v22552)
  t869 = (v22553 | 0xec9dafbd)
  t870 = (v22556 & 0x1)
  t871 = (v22574 & 0x1)
  t872 = (extract<31:0>(v22585) & extract<31:0>(v20404))
  t873 = (v22587 & v22577)
  t874 = (v22595 | v22566)
  t875 = extract<63:56>(v22604)
  t876 = extract<55:48>(v22604)
  t877 = extract<47:40>(v22604)
  t878 = extract<39:32>(v22604)
  t879 = extract<31:24>(v22603)
  t880 = extract<23:16>(v22603)
  t881 = extract<15:8>(v22603)
  t882 = extract<63:56>(v22749)
  t883 = extract<55:48>(v22749)
  t884 = extract<47:40>(v22749)
  t885 = extract<39:32>(v22749)
  t886 = extract<31:24>(v22749)
  t887 = extract<23:16>(v22749)
  t888 = extract<15:8>(v22749)
  t889 = extract<63:56>(v22768)
  t890 = extract<55:48>(v22768)
  t891 = extract<47:40>(v22768)
  t892 = extract<39:32>(v22768)
  t893 = extract<31:24>(v22768)
  t894 = extract<23:16>(v22768)
  t895 = extract<15:8>(v22768)
  t896 = extract<63:56>(v22821)
  t897 = extract<55:48>(v22821)
  t898 = extract<47:40>(v22821)
  t899 = extract<39:32>(v22821)
  t900 = extract<31:24>(v22821)
  t901 = extract<23:16>(v22821)
  t902 = extract<15:8>(v22821)
  t903 = extract<63:56>(v22902)
  t904 = extract<55:48>(v22902)
  t905 = extract<47:40>(v22902)
  t906 = extract<39:32>(v22902)
  t907 = extract<31:24>(v22902)
  t908 = extract<23:16>(v22902)
  t909 = extract<15:8>(v22902)
  t910 = extract<63:56>(v23055)
  t911 = extract<55:48>(v23055)
  t912 = extract<47:40>(v23055)
  t913 = extract<39:32>(v23055)
  t914 = extract<31:24>(v23055)
  t915 = extract<23:16>(v23055)
  t916 = extract<15:8>(v23055)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401109d0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423f8c46: mov rbp, rsp
    rbp = v2770;

    // 0x1423f8c57: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1423f8c63: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1423f8c6b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1423f8c91: mov rsi, rax
    rsi = v2816;

    // 0x1423f8c94: mov rdi, rax
    rdi = v2816;

    // 0x1423f8c97: xor rsi, rdx
    rsi = v2831;

    // 0x1423f8c9e: mov rcx, rsi
    rcx = v2844;

    // 0x1423f8ca5: mov rax, rsi
    rax = v2844;

    // 0x1423f8cb2: mov r11, r9
    r11 = v2873;

    // 0x1423f8cca: mov rsi, rdi
    rsi = v2835;

    // 0x1423f8ccd: mov r9, rdi
    r9 = v2835;

    // 0x1423f8cd0: xor rsi, rdx
    rsi = v2905;

    // 0x1423f8cd7: mov rcx, rsi
    rcx = v2918;

    // 0x1423f8cde: mov rdi, rsi
    rdi = v2918;

    // 0x1423f8cf2: mov rdx, rdi
    rdx = v2954;

    // 0x1423f8d02: mov r8, rcx
    r8 = v2969;

    // 0x1423f8d13: mov rsi, r9
    rsi = v2909;

    // 0x1423f8d1d: xor rsi, rax
    rsi = v2989;

    // 0x1423f8d24: mov rcx, rsi
    rcx = v3011;

    // 0x1423f8d2b: mov rdi, rsi
    rdi = v3011;

    // 0x1423f8d66: or rcx, r8
    rcx = v2976;

    // 0x1423f8d76: xor r9, rdi
    r9 = v3115;

    // 0x1423f8d7d: mov rcx, r9
    rcx = v3124;

    // 0x1423f8d84: mov r10, r9
    r10 = v3124;

    // 0x1423f8dbe: imul rdi, rcx
    rdi = v3202;

    // 0x1423f8e04: mov r14, r9
    r14 = v3296;

    // 0x1423f8e18: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2803;

    // 0x1423f8e29: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1423f8e3e: mov r10, r15
    r10 = v3344;

    // 0x1423f8e48: mov rcx, r10
    rcx = v3357;

    // 0x1423f8e4f: mov r9, r10
    r9 = v3357;

    // 0x1423f8e66: mov rax, r15
    rax = v3344;

    // 0x1423f8e70: mov rcx, rax
    rcx = v3404;

    // 0x1423f8e77: mov rbx, rax
    rbx = v3404;

    // 0x1423f8e8c: mov rax, rbx
    rax = v3444;

    // 0x1423f8e8f: mov rbx, r14
    rbx = v3298;

    // 0x1423f8e92: or rbx, r13
    rbx = v3247;

    // 0x1423f8ed4: mov r10, r15
    r10 = v3344;

    // 0x1423f8ede: mov rcx, r10
    rcx = v3553;

    // 0x1423f8ee5: mov r14, r10
    r14 = v3553;

    // 0x1423f8f26: mov rcx, r15
    rcx = v3636;

    // 0x1423f8f2d: mov r14, r15
    r14 = v3636;

    // 0x1423f8f56: or r8, qword ptr [rbp - 0x30]
    r8 = v3081;

    // 0x1423f8f5a: mov r11, r13
    r11 = v3247;

    // 0x1423f8f64: mov r13, qword ptr [rbp - 0x68]
    r13 = v2818;

    // 0x1423f8f7f: or r8, qword ptr [rbp - 0x38]
    r8 = v2969;

    // 0x1423f8f83: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2673;

    // 0x1423f8f98: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1423f8fa2: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1423f8fb8: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x1423f8fc3: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x1423f8fce: mov r11, qword ptr [rsi + 0x88]
    r11 = v2058;

    // 0x1423f8fd5: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x1423f8fe3: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x1423f8ff1: mov rax, qword ptr [rsi + 0xf8]
    rax = v2053;

    // 0x1423f8fff: mov rax, qword ptr [rsi + 0x120]
    rax = v2057;

    // 0x1423f900a: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x1423f9026: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x1423f9068: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3296;

    // 0x1423f9077: or rsi, rcx
    rsi = v3754;

    // 0x1423f9092: mov rax, rsi
    rax = v4023;

    // 0x1423f9098: mov r8, rax
    r8 = v4040;

    // 0x1423f909b: mov rcx, rdx
    rcx = v4041;

    // 0x1423f909e: or rcx, r9
    rcx = v4032;

    // 0x1423f90ab: mov rax, rsi
    rax = v4023;

    // 0x1423f90b1: mov r9, rax
    r9 = v4060;

    // 0x1423f90b4: mov r10, rdx
    r10 = v4061;

    // 0x1423f90c5: or r10, rax
    r10 = v4071;

    // 0x1423f90e0: mov rax, rsi
    rax = v4023;

    // 0x1423f90e6: or rdx, r14
    rdx = v4084;

    // 0x1423f90f3: add rax, rsi
    rax = v4104;

    // 0x1423f9107: adc rax, rdx
    rax = v4125;

    // 0x1423f911b: add rax, r9
    rax = v4146;

    // 0x1423f912f: adc rax, r10
    rax = v4167;

    // 0x1423f9143: add rax, r8
    rax = v4188;

    // 0x1423f9154: adc rax, rcx
    rax = v4209;

    // 0x1423f9178: mov r12, qword ptr [rbp - 0x20]
    r12 = v2873;

    // 0x1423f9180: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3184;

    // 0x1423f9184: imul rdx, rdi
    rdx = v4251;

    // 0x1423f9188: mov r10, qword ptr [rbp - 0x10]
    r10 = v3461;

    // 0x1423f9192: mov r14, qword ptr [rbp - 0x70]
    r14 = v2803;

    // 0x1423f91a0: add rax, rcx
    rax = v4287;

    // 0x1423f91c6: sub r15, r11
    r15 = t1;

    // 0x1423f91c9: mov rcx, rdi
    rcx = v4253;

    // 0x1423f91cc: imul rcx, r15
    rcx = v4335;

    // 0x1423f91d7: sub rax, r11
    rax = t2;

    // 0x1423f91da: mov rdx, rax
    rdx = v4351;

    // 0x1423f91dd: sub rdx, rcx
    rdx = t3;

    // 0x1423f91e0: add rcx, r11
    rcx = t4;

    // 0x1423f9205: lea rsi, [rdx + r15]
    rsi = t5;

    // 0x1423f9209: add rdx, rax
    rdx = t6;

    // 0x1423f920c: imul rsi, rdi
    rsi = v4419;

    // 0x1423f9210: sub rdx, rsi
    rdx = t7;

    // 0x1423f9213: add rcx, r11
    rcx = t8;

    // 0x1423f9216: add rcx, rsi
    rcx = t9;

    // 0x1423f921d: add rcx, rdx
    rcx = v4449;

    // 0x1423f9255: lea rcx, [rsi + r15]
    rcx = t10;

    // 0x1423f9259: imul rcx, rdi
    rcx = v4519;

    // 0x1423f925d: lea r8, [rsi + rax]
    r8 = t11;

    // 0x1423f9261: sub r8, rcx
    r8 = t12;

    // 0x1423f9264: add rcx, rdx
    rcx = t13;

    // 0x1423f9267: add rcx, r11
    rcx = t14;

    // 0x1423f928d: lea r9, [r8 + r15]
    r9 = t15;

    // 0x1423f9291: add r8, rax
    r8 = t16;

    // 0x1423f9294: imul r9, rdi
    r9 = v4593;

    // 0x1423f9298: sub r8, r9
    r8 = t17;

    // 0x1423f929b: add rcx, r11
    rcx = t18;

    // 0x1423f929e: add rcx, r9
    rcx = t19;

    // 0x1423f92a5: add rcx, r8
    rcx = v4623;

    // 0x1423f92d1: add r15, rcx
    r15 = t20;

    // 0x1423f92d4: add rcx, rax
    rcx = t21;

    // 0x1423f92d7: add r9, r11
    r9 = t22;

    // 0x1423f92da: imul r15, rdi
    r15 = v4683;

    // 0x1423f92de: sub rcx, r15
    rcx = t23;

    // 0x1423f92e1: add r9, r15
    r9 = t24;

    // 0x1423f92e8: add r9, rcx
    r9 = v4719;

    // 0x1423f92eb: mov r15, r12
    r15 = v4249;

    // 0x1423f92f5: imul rax, rdi
    rax = v4741;

    // 0x1423f92f9: mov r12, rdi
    r12 = v4253;

    // 0x1423f930d: mov rax, qword ptr [rbp - 0x28]
    rax = v3945;

    // 0x1423f931a: mov rax, qword ptr [rbp - 0x38]
    rax = v3958;

    // 0x1423f932a: mov rax, qword ptr [rbp - 0x30]
    rax = v3971;

    // 0x1423f9365: mov rdx, rcx
    rdx = v4894;

    // 0x1423f9375: mov rax, r14
    rax = v4277;

    // 0x1423f939f: mov r10, r15
    r10 = v4739;

    // 0x1423f93b2: imul r11, r12
    r11 = v4958;

    // 0x1423f93bc: mov r8, rdx
    r8 = v4896;

    // 0x1423f93c6: imul rdi, rdx
    rdi = v4929;

    // 0x1423f93da: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3266;

    // 0x1423f93de: imul r11, rdx
    r11 = v5013;

    // 0x1423f93ff: mov r10, rdi
    r10 = v5046;

    // 0x1423f9429: imul r10, r8
    r10 = v5094;

    // 0x1423f9443: imul rdi, r12
    rdi = v5086;

    // 0x1423f945a: imul r10, rdx
    r10 = v5144;

    // 0x1423f94a2: imul rdi, rdx
    rdi = v5238;

    // 0x1423f94dd: mov r13, qword ptr [rbp - 0x48]
    r13 = v3247;

    // 0x1423f94e5: add rax, r10
    rax = v5303;

    // 0x1423f94f9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3344;

    // 0x1423f94fd: mov rbx, rdx
    rbx = v5338;

    // 0x1423f9507: mov rcx, rbx
    rcx = v5349;

    // 0x1423f950e: mov r12, rbx
    r12 = v5349;

    // 0x1423f9522: mov r15, rdx
    r15 = v5338;

    // 0x1423f952c: mov rcx, r15
    rcx = v5389;

    // 0x1423f9533: mov r10, r15
    r10 = v5389;

    // 0x1423f9555: mov rbx, rdx
    rbx = v5338;

    // 0x1423f955f: mov rcx, rbx
    rcx = v5451;

    // 0x1423f9566: mov r14, rbx
    r14 = v5451;

    // 0x1423f9584: mov rbx, rdx
    rbx = v5338;

    // 0x1423f958e: mov rcx, rbx
    rcx = v5509;

    // 0x1423f9595: mov r15, rbx
    r15 = v5509;

    // 0x1423f960a: mov r14, rdx
    r14 = v5338;

    // 0x1423f9614: mov rcx, r14
    rcx = v5677;

    // 0x1423f961b: mov r15, r14
    r15 = v5677;

    // 0x1423f9646: mov r12, rax
    r12 = v5738;

    // 0x1423f965a: mov r10, rdx
    r10 = v5338;

    // 0x1423f9664: mov rcx, r10
    rcx = v5769;

    // 0x1423f966b: mov rbx, r10
    rbx = v5769;

    // 0x1423f967f: mov r15, rdx
    r15 = v5338;

    // 0x1423f9689: mov rcx, r15
    rcx = v5809;

    // 0x1423f9690: mov rax, r15
    rax = v5809;

    // 0x1423f96ac: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2818;

    // 0x1423f96b0: mov r8, qword ptr [rbp - 0x98]
    r8 = v4896;

    // 0x1423f96c8: sub r10, r13
    r10 = v5886;

    // 0x1423f96cb: imul r10, rcx
    r10 = v5888;

    // 0x1423f96f5: mov r12, rdx
    r12 = v5338;

    // 0x1423f96f8: mov r14, rdx
    r14 = v5338;

    // 0x1423f9702: mov rcx, r14
    rcx = v5949;

    // 0x1423f9709: mov r15, r14
    r15 = v5949;

    // 0x1423f974f: mov r14, rdx
    r14 = v5338;

    // 0x1423f9759: mov rcx, r14
    rcx = v6057;

    // 0x1423f9760: mov r15, r14
    r15 = v6057;

    // 0x1423f976a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3880;

    // 0x1423f976e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4777;

    // 0x1423f97a4: mov rdi, rdx
    rdi = v6169;

    // 0x1423f97b1: mov rsi, r12
    rsi = v5938;

    // 0x1423f97bb: mov rcx, rsi
    rcx = v6184;

    // 0x1423f97c2: mov r9, rsi
    r9 = v6184;

    // 0x1423f97cc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5576;

    // 0x1423f97d0: mov r15, qword ptr [r11 + rcx]
    r15 = v6086;

    // 0x1423f97d7: mov r11, rdi
    r11 = v6217;

    // 0x1423f97ef: add r10, r13
    r10 = v5896;

    // 0x1423f97f2: mov rax, r9
    rax = v6248;

    // 0x1423f9802: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2909;

    // 0x1423f9809: mov r8, r9
    r8 = v6286;

    // 0x1423f980c: xor r8, rsi
    r8 = v6284;

    // 0x1423f9813: mov rcx, r8
    rcx = v6297;

    // 0x1423f981a: mov rdi, r8
    rdi = v6297;

    // 0x1423f9842: mov r8, r9
    r8 = v6286;

    // 0x1423f9845: xor r8, rax
    r8 = v6347;

    // 0x1423f984c: mov rcx, r8
    rcx = v6358;

    // 0x1423f9853: mov rsi, r8
    rsi = v6358;

    // 0x1423f988b: mov r11, r9
    r11 = v6286;

    // 0x1423f988e: xor r11, rax
    r11 = v6438;

    // 0x1423f9895: mov rcx, r11
    rcx = v6449;

    // 0x1423f989c: mov rdi, r11
    rdi = v6449;

    // 0x1423f98a6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5173;

    // 0x1423f98ad: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5317;

    // 0x1423f98b4: mov r14, qword ptr [rbp - 0x78]
    r14 = v5607;

    // 0x1423f98d0: mov r11, r9
    r11 = v6286;

    // 0x1423f98d3: xor r11, rax
    r11 = v6513;

    // 0x1423f98da: mov rcx, r11
    rcx = v6524;

    // 0x1423f98e1: mov r14, r11
    r14 = v6524;

    // 0x1423f9928: mov rdi, rcx
    rdi = v6632;

    // 0x1423f992b: add rdx, r10
    rdx = v6266;

    // 0x1423f9938: mov rsi, r9
    rsi = v6286;

    // 0x1423f993b: xor rsi, rax
    rsi = v6644;

    // 0x1423f9942: mov rcx, rsi
    rcx = v6655;

    // 0x1423f9949: mov r12, rsi
    r12 = v6655;

    // 0x1423f9953: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3266;

    // 0x1423f9959: mov r9, qword ptr [rbp - 0x60]
    r9 = v3184;

    // 0x1423f997b: imul rax, rdi
    rax = v6722;

    // 0x1423f997f: mov r14, rdi
    r14 = v6686;

    // 0x1423f9986: mov rcx, r12
    rcx = v6713;

    // 0x1423f99b1: mov r11, qword ptr [rbp - 0x40]
    r11 = v3344;

    // 0x1423f99bc: mov rcx, r11
    rcx = v6804;

    // 0x1423f99c3: mov rdi, r11
    rdi = v6804;

    // 0x1423f99d3: mov rbx, rcx
    rbx = v6835;

    // 0x1423f99e4: imul rsi, r9
    rsi = v6767;

    // 0x1423f9a11: mov r10, rdx
    r10 = v6921;

    // 0x1423f9a1b: sub rdi, rax
    rdi = v6903;

    // 0x1423f9a32: add rcx, rax
    rcx = v6958;

    // 0x1423f9a46: mov r13, rbx
    r13 = v6842;

    // 0x1423f9a4d: add rax, rdx
    rax = v6976;

    // 0x1423f9a54: mov r8, qword ptr [rbp - 0x68]
    r8 = v2818;

    // 0x1423f9a5d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4864;

    // 0x1423f9a66: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3787;

    // 0x1423f9a6d: sub rdx, r15
    rdx = t25;

    // 0x1423f9a76: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6217;

    // 0x1423f9a7a: or rcx, rbx
    rcx = v7054;

    // 0x1423f9a84: mov rax, rdx
    rax = v7037;

    // 0x1423f9a87: mov rdi, rdx
    rdi = v7037;

    // 0x1423f9a8e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3323;

    // 0x1423f9a95: sub rcx, r15
    rcx = t26;

    // 0x1423f9a98: sub rcx, rax
    rcx = v7084;

    // 0x1423f9a9b: imul rcx, r14
    rcx = v7092;

    // 0x1423f9a9f: lea rdx, [rax + r15]
    rdx = v6215;

    // 0x1423f9aa3: add rax, rcx
    rax = v7100;

    // 0x1423f9aa6: sub rdi, rax
    rdi = t27;

    // 0x1423f9aa9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3344;

    // 0x1423f9aad: sub rsi, rdx
    rsi = t28;

    // 0x1423f9ab0: lea rax, [rdx + rcx]
    rax = t29;

    // 0x1423f9ab4: sub rsi, rcx
    rsi = t30;

    // 0x1423f9ab7: mov rcx, rdi
    rcx = v7114;

    // 0x1423f9aba: imul rcx, r9
    rcx = v7142;

    // 0x1423f9abe: add rax, rcx
    rax = t31;

    // 0x1423f9ac1: sub rsi, rcx
    rsi = t32;

    // 0x1423f9ac4: or r13, r10
    r13 = v6927;

    // 0x1423f9ad2: add rsi, rax
    rsi = v7148;

    // 0x1423f9ad9: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3800;

    // 0x1423f9ae0: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4211;

    // 0x1423f9aeb: mov rax, qword ptr [rbp - 0x50]
    rax = v4190;

    // 0x1423f9af6: add rdx, rsi
    rdx = v7209;

    // 0x1423f9af9: add rdx, qword ptr [rbp - 0x28]
    rdx = v4798;

    // 0x1423f9b10: imul ecx, dword ptr [rbp - 0x58]
    rcx = t33;

    // 0x1423f9b14: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3826;

    // 0x1423f9b1b: mov r11, qword ptr [rbp - 0x160]
    r11 = v3813;

    // 0x1423f9b22: sub r10, r11
    r10 = t34;

    // 0x1423f9b25: or rbx, qword ptr [rbp - 0x20]
    rbx = v5868;

    // 0x1423f9b2d: imul r10, rbx
    r10 = v7284;

    // 0x1423f9b31: add r11, r10
    r11 = t35;

    // 0x1423f9b39: mov rax, qword ptr [rbp - 0xc0]
    rax = v2909;

    // 0x1423f9b44: lea edi, [rcx + rax]
    rdi = t33;

    // 0x1423f9b47: and edi, esi
    rdi = t36;

    // 0x1423f9b4c: mov r14, rax
    r14 = v7324;

    // 0x1423f9b59: mov edx, ecx
    rdx = t33;

    // 0x1423f9b5b: shr edx, 0xe
    rdx = t37;

    // 0x1423f9b63: seta al
    rax = t38;

    // 0x1423f9b66: add edx, eax
    rdx = t39;

    // 0x1423f9b68: add r8d, edx
    r8 = t39;

    // 0x1423f9b6b: and esi, r8d
    rsi = t40;

    // 0x1423f9b6e: shl r8d, 0xe
    r8 = t41;

    // 0x1423f9b72: or r8d, edi
    r8 = t42;

    // 0x1423f9b7b: shr ecx, 0x1c
    rcx = t43;

    // 0x1423f9b7e: add cl, dil
    rcx = t44;

    // 0x1423f9b85: seta bl
    rbx = t45;

    // 0x1423f9b8e: sete dl
    rdx = t46;

    // 0x1423f9b91: and al, dl
    rax = t47;

    // 0x1423f9b93: or al, bl
    rax = t48;

    // 0x1423f9b95: add al, cl
    rax = t49;

    // 0x1423f9b97: movzx eax, al
    rax = t50;

    // 0x1423f9b9a: shl eax, 0x1c
    rax = t51;

    // 0x1423f9b9d: and r8d, 0xfffffff
    r8 = t52;

    // 0x1423f9ba4: or r8d, eax
    r8 = t53;

    // 0x1423f9ba7: mov rsi, r8
    rsi = v7520;

    // 0x1423f9baa: sub rsi, r11
    rsi = t54;

    // 0x1423f9bad: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6686;

    // 0x1423f9bb1: imul rsi, rbx
    rsi = v7529;

    // 0x1423f9bb5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3042;

    // 0x1423f9bc0: mov rax, qword ptr [rbp - 0x170]
    rax = v3893;

    // 0x1423f9bc7: add rcx, rax
    rcx = t55;

    // 0x1423f9bd1: sub rax, r11
    rax = t56;

    // 0x1423f9bd4: lea rcx, [r11 + rsi]
    rcx = t57;

    // 0x1423f9bd8: add r10, rsi
    r10 = t58;

    // 0x1423f9bdb: sub rax, rsi
    rax = t59;

    // 0x1423f9bde: neg r10
    r10 = t60;

    // 0x1423f9be1: mov r14, qword ptr [rbp - 0x60]
    r14 = v6695;

    // 0x1423f9be5: imul r10, r14
    r10 = v7600;

    // 0x1423f9be9: add rcx, r10
    rcx = t61;

    // 0x1423f9bec: sub rax, r10
    rax = t62;

    // 0x1423f9bef: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7164;

    // 0x1423f9bfa: add rax, rcx
    rax = v7614;

    // 0x1423f9c0b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3826;

    // 0x1423f9c12: imul rdx, r10
    rdx = t63;

    // 0x1423f9c16: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5868;

    // 0x1423f9c1a: or rsi, qword ptr [rbp - 0xd0]
    rsi = v7654;

    // 0x1423f9c21: imul rsi, r10
    rsi = v7648;

    // 0x1423f9c2f: mov r9, rsi
    r9 = v7663;

    // 0x1423f9c32: imul r9, rdi
    r9 = t64;

    // 0x1423f9c36: add r9, rdx
    r9 = t65;

    // 0x1423f9c39: imul rsi, rcx
    rsi = t66;

    // 0x1423f9c47: imul rcx, r10
    rcx = t67;

    // 0x1423f9c4b: imul r10, rdi
    r10 = t68;

    // 0x1423f9c4f: add rcx, rsi
    rcx = t69;

    // 0x1423f9c52: add r10, rsi
    r10 = t70;

    // 0x1423f9c5a: add r9, rcx
    r9 = v7675;

    // 0x1423f9c5d: sub r10, rcx
    r10 = v7705;

    // 0x1423f9c60: mov rdi, r10
    rdi = v7725;

    // 0x1423f9c63: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3854;

    // 0x1423f9c6a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5046;

    // 0x1423f9c71: sub rdx, rcx
    rdx = t71;

    // 0x1423f9c74: imul rdx, qword ptr [rbp - 0x58]
    rdx = v7739;

    // 0x1423f9c79: add rcx, rdx
    rcx = t72;

    // 0x1423f9c7c: mov rsi, rdx
    rsi = v7747;

    // 0x1423f9c7f: sub r15, rcx
    r15 = t73;

    // 0x1423f9c82: imul r15, rbx
    r15 = v7761;

    // 0x1423f9c86: add rcx, r15
    rcx = t74;

    // 0x1423f9c89: mov rdx, rcx
    rdx = v7773;

    // 0x1423f9c8c: add r15, rsi
    r15 = t75;

    // 0x1423f9c8f: mov rcx, r11
    rcx = v7630;

    // 0x1423f9c92: mov r10, r14
    r10 = v7608;

    // 0x1423f9c95: or rcx, r14
    rcx = v7608;

    // 0x1423f9c98: neg r15
    r15 = t76;

    // 0x1423f9c9b: imul r15, rcx
    r15 = v7802;

    // 0x1423f9ca2: imul rdi, rcx
    rdi = v7733;

    // 0x1423f9ca6: add rdi, r9
    rdi = t77;

    // 0x1423f9ca9: add r15, rdx
    r15 = t78;

    // 0x1423f9cac: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2909;

    // 0x1423f9cb3: sub r8, rdx
    r8 = v7520;

    // 0x1423f9cb6: imul r8, rbx
    r8 = v7843;

    // 0x1423f9cba: mov r14, rbx
    r14 = v7537;

    // 0x1423f9ccb: sub rcx, r8
    rcx = t79;

    // 0x1423f9cce: mov rbx, r10
    rbx = v7793;

    // 0x1423f9cd1: imul rcx, r10
    rcx = v7863;

    // 0x1423f9cd5: add rcx, r8
    rcx = t80;

    // 0x1423f9cd8: add rdx, rcx
    rdx = v7877;

    // 0x1423f9cdb: neg rcx
    rcx = t81;

    // 0x1423f9ce2: add rcx, rdx
    rcx = v7885;

    // 0x1423f9ce5: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6033;

    // 0x1423f9cf3: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6135;

    // 0x1423f9cfd: or rsi, qword ptr [rbp - 0xd8]
    rsi = v7924;

    // 0x1423f9d07: or rsi, r11
    rsi = v7938;

    // 0x1423f9d0a: mov r10, r11
    r10 = v7630;

    // 0x1423f9d1a: imul rdx, rsi
    rdx = v7961;

    // 0x1423f9d2b: mov r8, qword ptr [rbp - 0x188]
    r8 = v3867;

    // 0x1423f9d32: imul rsi, r8
    rsi = v7977;

    // 0x1423f9d38: mov r9, qword ptr [rbp - 0x88]
    r9 = v6593;

    // 0x1423f9d46: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2673;

    // 0x1423f9d4d: mov r13, qword ptr [rbp - 0x18]
    r13 = v7001;

    // 0x1423f9d54: mov r11, qword ptr [rbp - 0x40]
    r11 = v7186;

    // 0x1423f9d5c: mov r11, qword ptr [rbp - 0x28]
    r11 = v7239;

    // 0x1423f9d64: mov r11, qword ptr [rbp - 0x50]
    r11 = v7215;

    // 0x1423f9d89: mov r15, r9
    r15 = v7999;

    // 0x1423f9d8f: mov rax, qword ptr [rbp - 0x80]
    rax = v6425;

    // 0x1423f9d95: or rax, qword ptr [rbp - 0x100]
    rax = v3296;

    // 0x1423f9d9c: or rax, rbx
    rax = v7871;

    // 0x1423f9d9f: or rax, r10
    rax = v8128;

    // 0x1423f9da2: imul rax, qword ptr [rbp - 0xc8]
    rax = v7555;

    // 0x1423f9daa: add rax, qword ptr [rbp - 0xf8]
    rax = t82;

    // 0x1423f9db8: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3906;

    // 0x1423f9dbf: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4169;

    // 0x1423f9dca: mov rax, qword ptr [rbp - 0xe8]
    rax = v4148;

    // 0x1423f9dd4: add rdx, rsi
    rdx = v8169;

    // 0x1423f9dd7: add rdx, qword ptr [rbp - 0x38]
    rdx = v4815;

    // 0x1423f9de9: mov rsi, r8
    rsi = v7977;

    // 0x1423f9dec: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3919;

    // 0x1423f9df3: sub rdi, r8
    rdi = t83;

    // 0x1423f9df6: mov rax, qword ptr [rbp - 0xa8]
    rax = v7056;

    // 0x1423f9e0b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x1423f9e12: add rsi, rax
    rsi = v8218;

    // 0x1423f9e15: mov r8, rax
    r8 = v8232;

    // 0x1423f9e18: sub rcx, rsi
    rcx = t84;

    // 0x1423f9e25: add rax, rcx
    rax = t85;

    // 0x1423f9e28: imul rax, r14
    rax = v8267;

    // 0x1423f9e2c: add r8, rax
    r8 = v8275;

    // 0x1423f9e2f: sub rdi, r8
    rdi = t86;

    // 0x1423f9e3f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2803;

    // 0x1423f9e43: sub rdx, rsi
    rdx = t87;

    // 0x1423f9e46: add rdx, rcx
    rdx = t88;

    // 0x1423f9e49: imul rdi, rbx
    rdi = v8287;

    // 0x1423f9e4d: sub rdx, rax
    rdx = t89;

    // 0x1423f9e50: sub rdx, rdi
    rdx = t90;

    // 0x1423f9e5d: add rcx, rdx
    rcx = t91;

    // 0x1423f9e64: add rax, rsi
    rax = t92;

    // 0x1423f9e67: add rax, rdi
    rax = t93;

    // 0x1423f9e6a: add rax, rcx
    rax = v8364;

    // 0x1423f9e74: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3932;

    // 0x1423f9e7b: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4127;

    // 0x1423f9e86: mov rax, qword ptr [rbp - 0xe0]
    rax = v4106;

    // 0x1423f9e90: add rdx, rsi
    rdx = v8395;

    // 0x1423f9e93: add rdx, qword ptr [rbp - 0x30]
    rdx = v4832;

    // 0x1423f9eb6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5738;

    // 0x1423f9ec1: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6248;

    // 0x1423f9ec8: sub rdx, rax
    rdx = v8460;

    // 0x1423f9ed8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6217;

    // 0x1423f9ee0: sub r12, rax
    r12 = v6713;

    // 0x1423f9ee3: sub r12, rcx
    r12 = v8486;

    // 0x1423f9ef3: add rax, qword ptr [rbp - 0x108]
    rax = v3774;

    // 0x1423f9efa: imul rdx, rbx
    rdx = v8504;

    // 0x1423f9efe: add rax, rcx
    rax = v8512;

    // 0x1423f9f3e: add rdx, rcx
    rdx = v8573;

    // 0x1423f9f41: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8575;

    // 0x1423f9f5a: sub rcx, rsi
    rcx = v8587;

    // 0x1423f9f6b: imul rdi, r14
    rdi = v8619;

    // 0x1423f9f7f: imul r9, rbx
    r9 = v8635;

    // 0x1423f9f9b: sub rcx, r10
    rcx = v8647;

    // 0x1423f9fa6: add rax, qword ptr [rbp - 0x110]
    rax = v3841;

    // 0x1423f9fb0: add rax, rsi
    rax = v8697;

    // 0x1423f9fb9: add rax, r10
    rax = v8721;

    // 0x1423f9fbc: add rax, rcx
    rax = v8729;

    // 0x1423f9fd0: mov r12, r15
    r12 = v8108;

    // 0x1423f9fda: pop rbp
    rbp = v2057;

    // 0x142105e3e: mov rbp, rsp
    rbp = v8778;

    // 0x142105e41: sub rsp, 0x3a0
    rsp = 0x7fff001fea90;

    // 0x142105e48: mov rax, qword ptr [r12]
    rax = v8001;

    // 0x142105e53: mov rax, qword ptr [r12 + 8]
    rax = v8014;

    // 0x142105e5f: mov rax, qword ptr [r12 + 0x18]
    rax = v8027;

    // 0x142105e6b: mov r9, qword ptr [r12 + 0x198]
    r9 = v8542;

    // 0x142105ead: mov rdi, rsi
    rdi = v8897;

    // 0x142105eb0: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142105ec2: mov rcx, rdx
    rcx = v8905;

    // 0x142105ec5: mov r8, rdx
    r8 = v8905;

    // 0x142105ed8: mov rcx, qword ptr [r12 + 0x10]
    rcx = v8040;

    // 0x142105ee4: imul rdx, rdi
    rdx = v8927;

    // 0x142105ef8: imul rcx, qword ptr [r12 + 0xf0]
    rcx = t94;

    // 0x142105f08: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7636;

    // 0x142105f14: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7825;

    // 0x142105f20: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142105f2f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142105f3e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7833;

    // 0x142105f4d: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7979;

    // 0x142105f5c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142105f6b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142105f7a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v8146;

    // 0x142105f89: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142105f95: mov rcx, qword ptr [r12 + 0x168]
    rcx = v8188;

    // 0x142105fa4: mov rcx, qword ptr [r12 + 0x160]
    rcx = v8175;

    // 0x142105fb3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8372;

    // 0x142105fc2: mov rcx, qword ptr [r12 + 0x180]
    rcx = v8414;

    // 0x142105fd1: mov rcx, qword ptr [r12 + 0x178]
    rcx = v8401;

    // 0x142105fea: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x142105ffc: mov rcx, r8
    rcx = v8915;

    // 0x14210600f: imul rdx, rdi
    rdx = v9205;

    // 0x14210603a: mov rcx, r8
    rcx = v8915;

    // 0x142106054: imul rdx, rdi
    rdx = v9280;

    // 0x14210608d: mov rcx, r8
    rcx = v8915;

    // 0x1421060a0: imul rdx, rdi
    rdx = v9373;

    // 0x1421060b4: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x1421060b9: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1421060be: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1421060de: sub rdx, r10
    rdx = t95;

    // 0x1421060ec: add rax, rdx
    rax = t96;

    // 0x1421060ef: sub rax, rcx
    rax = t97;

    // 0x14210612b: setne dl
    rdx = t98;

    // 0x142106259: mov rax, r10
    rax = v9479;

    // 0x142106260: mov rsi, r13
    rsi = v9490;

    // 0x142106286: mov rdx, r10
    rdx = v9479;

    // 0x14210628d: mov rax, r13
    rax = v9490;

    // 0x1421062cc: mov rsi, r10
    rsi = v9479;

    // 0x1421062d3: mov r8, r13
    r8 = v9490;

    // 0x14210631b: mov rax, r14
    rax = v9772;

    // 0x142106322: mov r8, r15
    r8 = v9761;

    // 0x142106343: mov rax, r10
    rax = v9479;

    // 0x142106351: mov rax, r13
    rax = v9490;

    // 0x14210635f: mov rax, r10
    rax = v9479;

    // 0x14210636e: mov rax, r14
    rax = v9772;

    // 0x14210637a: mov rdi, r13
    rdi = v9490;

    // 0x142106385: mov rdi, r15
    rdi = v9761;

    // 0x1421063cb: mov r8, r10
    r8 = v9479;

    // 0x1421063d9: mov r8, r14
    r8 = v9772;

    // 0x1421063e0: mov r9, r13
    r9 = v9490;

    // 0x1421063ee: mov r9, r15
    r9 = v9761;

    // 0x142106430: mov rcx, r11
    rcx = v10723;

    // 0x142106441: mov rdx, rcx
    rdx = v10912;

    // 0x142106444: mov rdi, rcx
    rdi = v10912;

    // 0x142106447: xor rdx, rax
    rdx = v10919;

    // 0x14210644e: mov rcx, rdx
    rcx = v10932;

    // 0x142106455: mov rsi, rdx
    rsi = v10932;

    // 0x14210645c: shr rsi, cl
    rsi = v10947;

    // 0x142106462: mov r8, rsi
    r8 = v10961;

    // 0x14210646f: mov rsi, rdi
    rsi = v10923;

    // 0x142106472: mov r9, rdi
    r9 = v10923;

    // 0x142106475: xor rsi, rdx
    rsi = v10970;

    // 0x14210647c: mov rcx, rsi
    rcx = v10983;

    // 0x142106483: mov rdi, rsi
    rdi = v10983;

    // 0x1421064ad: mov rdi, rcx
    rdi = v11051;

    // 0x1421064c1: mov rdx, r9
    rdx = v10974;

    // 0x1421064c4: mov r10, r9
    r10 = v10974;

    // 0x1421064ce: xor rdx, rax
    rdx = v11066;

    // 0x1421064d5: mov rcx, rdx
    rcx = v11090;

    // 0x1421064dc: mov rsi, rdx
    rsi = v11090;

    // 0x1421064f0: mov r9, r8
    r9 = v11012;

    // 0x14210650c: mov r8, rcx
    r8 = v11167;

    // 0x142106520: mov rdx, r10
    rdx = v11070;

    // 0x142106523: xor rdx, rax
    rdx = v11182;

    // 0x14210652a: mov rcx, rdx
    rcx = v11193;

    // 0x142106531: mov rsi, rdx
    rsi = v11193;

    // 0x142106542: or r8, rdi
    r8 = v11053;

    // 0x142106564: or r8, rax
    r8 = v11259;

    // 0x14210656b: mov rax, r13
    rax = v9490;

    // 0x142106579: mov rdi, r15
    rdi = v9761;

    // 0x142106580: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9479;

    // 0x142106584: mov rax, rdx
    rax = v11319;

    // 0x142106592: mov rax, r14
    rax = v9772;

    // 0x1421065a0: mov rcx, r13
    rcx = v9490;

    // 0x1421065ae: mov r9, r15
    r9 = v9761;

    // 0x1421065b5: mov rcx, rdx
    rcx = v11319;

    // 0x1421065b8: mov r8, rdx
    r8 = v11319;

    // 0x1421065c6: mov rdx, r14
    rdx = v9772;

    // 0x1421065f7: mov rsi, r13
    rsi = v9490;

    // 0x142106605: mov rdi, r15
    rdi = v9761;

    // 0x14210660c: mov rsi, r8
    rsi = v11404;

    // 0x14210661a: mov r11, r14
    r11 = v9772;

    // 0x14210667e: mov rdx, r8
    rdx = v11404;

    // 0x142106685: mov rax, r13
    rax = v9490;

    // 0x1421066c7: mov r9, r8
    r9 = v11404;

    // 0x1421066ce: mov r11, r13
    r11 = v9490;

    // 0x142106729: mov rdi, rdx
    rdi = v12061;

    // 0x142106744: mov rdx, r15
    rdx = v9761;

    // 0x14210674f: mov rax, r14
    rax = v9772;

    // 0x1421067da: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v9235;

    // 0x1421067f8: mov rdi, rcx
    rdi = v12434;

    // 0x1421068b6: mov rax, r10
    rax = v12775;

    // 0x1421068bd: or rsi, rax
    rsi = v12779;

    // 0x1421068dc: mov r15, r14
    r15 = v12404;

    // 0x142106923: or rsi, r11
    rsi = v12919;

    // 0x14210697c: or rsi, rax
    rsi = v13070;

    // 0x14210697f: mov r9, qword ptr [rbp - 0x28]
    r9 = v9761;

    // 0x142106983: mov rcx, r9
    rcx = v13093;

    // 0x14210698a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9772;

    // 0x14210698e: mov rax, rbx
    rax = v13104;

    // 0x14210699b: mov rcx, r10
    rcx = v13123;

    // 0x1421069af: or rsi, rcx
    rsi = v13127;

    // 0x1421069b2: mov rcx, r13
    rcx = v9490;

    // 0x1421069c0: mov rdi, r8
    rdi = v11404;

    // 0x1421069c3: mov rdx, r8
    rdx = v11404;

    // 0x1421069d5: mov rdx, r13
    rdx = v9490;

    // 0x1421069d8: mov r15, r13
    r15 = v9490;

    // 0x1421069ed: mov r14, r9
    r14 = v13093;

    // 0x1421069f0: mov r8, r9
    r8 = v13093;

    // 0x1421069f7: mov r13, rdi
    r13 = v13170;

    // 0x1421069fe: mov r9, rbx
    r9 = v13104;

    // 0x142106a38: mov r12, rcx
    r12 = v13332;

    // 0x142106a4c: or rsi, r12
    rsi = v13358;

    // 0x142106ac1: or rsi, rax
    rsi = v13556;

    // 0x142106ac4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10508;

    // 0x142106aca: mov r10, qword ptr [rbp - 0x38]
    r10 = v10535;

    // 0x142106ad5: mov rcx, r9
    rcx = v13593;

    // 0x142106ae9: or rsi, rcx
    rsi = v13597;

    // 0x142106af1: mov rdx, r10
    rdx = v13627;

    // 0x142106af4: mov r10, qword ptr [rbp - 0x68]
    r10 = v10574;

    // 0x142106b15: mov r9, qword ptr [rbp - 0x70]
    r9 = v10612;

    // 0x142106b21: mov r14, r9
    r14 = v13687;

    // 0x142106b2b: mov r12, r10
    r12 = v13707;

    // 0x142106b46: or rsi, r9
    rsi = v13730;

    // 0x142106b97: or rsi, rax
    rsi = v13863;

    // 0x142106b9a: mov rax, qword ptr [rbp - 0x178]
    rax = v11323;

    // 0x142106ba3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v11292;

    // 0x142106bb1: mov rax, r9
    rax = v13900;

    // 0x142106bc5: or rsi, rax
    rsi = v13904;

    // 0x142106bce: mov rdi, qword ptr [rbp - 0x170]
    rdi = v11406;

    // 0x142106bf1: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v11375;

    // 0x142106c00: mov r14, r9
    r14 = v13992;

    // 0x142106c22: or rsi, r9
    rsi = v14033;

    // 0x142106c73: or rsi, rax
    rsi = v14166;

    // 0x142106c80: mov rdx, rsi
    rdx = v14182;

    // 0x142106c83: mov r8, rsi
    r8 = v14182;

    // 0x142106c86: xor rdx, rax
    rdx = v14189;

    // 0x142106c8d: mov rcx, rdx
    rcx = v14202;

    // 0x142106c94: mov rsi, rdx
    rsi = v14202;

    // 0x142106ca1: mov r9, rsi
    r9 = v14231;

    // 0x142106cae: mov rsi, r8
    rsi = v14193;

    // 0x142106cb1: mov r10, r8
    r10 = v14193;

    // 0x142106cb4: xor rsi, rdx
    rsi = v14240;

    // 0x142106cbb: mov rcx, rsi
    rcx = v14253;

    // 0x142106cc2: mov r8, rsi
    r8 = v14253;

    // 0x142106cda: mov rbx, r9
    rbx = v14282;

    // 0x142106cef: mov r8, rcx
    r8 = v14323;

    // 0x142106d00: mov rdx, r10
    rdx = v14244;

    // 0x142106d0a: xor rdx, rax
    rdx = v14338;

    // 0x142106d11: mov rcx, rdx
    rcx = v14360;

    // 0x142106d18: mov rsi, rdx
    rsi = v14360;

    // 0x142106d29: mov r9, qword ptr [rbp - 0x40]
    r9 = v11272;

    // 0x142106d2d: or r9, r8
    r9 = v14325;

    // 0x142106d4c: mov r8, rcx
    r8 = v14444;

    // 0x142106d60: mov rdx, r10
    rdx = v14244;

    // 0x142106d63: xor rdx, rax
    rdx = v14459;

    // 0x142106d6a: mov rcx, rdx
    rcx = v14470;

    // 0x142106d71: mov rsi, rdx
    rsi = v14470;

    // 0x142106da1: or rax, r8
    rax = v14446;

    // 0x142106dab: or r9, rax
    r9 = v14542;

    // 0x142106db2: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v9235;

    // 0x142106e4f: mov rax, qword ptr [rbp - 0x130]
    rax = v13152;

    // 0x142106e56: mov rsi, qword ptr [rbp - 0x128]
    rsi = v13174;

    // 0x142106e64: mov rdx, rax
    rdx = v14876;

    // 0x142106e91: mov r8, qword ptr [rbp - 0x160]
    r8 = v13222;

    // 0x142106eb5: mov rdx, r8
    rdx = v14959;

    // 0x142106f1b: mov r9, rdx
    r9 = v15183;

    // 0x142106f3a: mov rdx, r10
    rdx = v14578;

    // 0x142106fd2: mov r13, qword ptr [rbp - 0x20]
    r13 = v9772;

    // 0x142106fd9: mov r11, qword ptr [rbp - 0x28]
    r11 = v9761;

    // 0x142106fe5: mov rdx, rcx
    rdx = v15518;

    // 0x142107008: mov r12, qword ptr [rbp - 0x18]
    r12 = v9479;

    // 0x142107020: mov r9, qword ptr [rbp - 0x140]
    r9 = v9490;

    // 0x1421070df: mov rax, r11
    rax = v15508;

    // 0x1421070e6: mov r10, r13
    r10 = v15504;

    // 0x1421070e9: mov rsi, r13
    rsi = v15504;

    // 0x1421070f8: mov rax, rdx
    rax = v15937;

    // 0x1421070ff: or rdi, rax
    rdi = v15941;

    // 0x142107108: mov rcx, r9
    rcx = v15613;

    // 0x142107117: mov r13, qword ptr [rbp - 0x18]
    r13 = v9479;

    // 0x14210711b: mov rax, r13
    rax = v15988;

    // 0x142107123: mov r12, r10
    r12 = v15916;

    // 0x142107165: or rdi, r10
    rdi = v16086;

    // 0x14210716d: mov r10, r11
    r10 = v15508;

    // 0x142107174: mov r15, r12
    r15 = v15999;

    // 0x1421071c6: or rdi, rax
    rdi = v16241;

    // 0x1421071c9: mov r8, r12
    r8 = v15999;

    // 0x1421071df: mov rax, rcx
    rax = v16283;

    // 0x1421071e2: mov rdx, rcx
    rdx = v16283;

    // 0x1421071f6: or rdi, rax
    rdi = v16289;

    // 0x1421071f9: mov r10, r13
    r10 = v15988;

    // 0x142107273: or rdi, r14
    rdi = v16482;

    // 0x1421072df: or rdi, rax
    rdi = v16669;

    // 0x1421072e9: mov rax, rdx
    rax = v16691;

    // 0x1421072fd: or rdi, rax
    rdi = v16695;

    // 0x14210734c: or rdi, r15
    rdi = v16822;

    // 0x1421073a8: or rdi, rax
    rdi = v16970;

    // 0x1421073b7: mov rax, rdx
    rax = v16994;

    // 0x1421073cb: or rdi, rax
    rdi = v16998;

    // 0x142107415: or rdi, rsi
    rdi = v17123;

    // 0x14210745b: mov rdx, rdi
    rdx = v17130;

    // 0x142107472: or rdx, rax
    rdx = v17273;

    // 0x14210747f: mov r8, rdx
    r8 = v17280;

    // 0x142107482: mov r10, rdx
    r10 = v17280;

    // 0x142107485: xor r8, rsi
    r8 = v17287;

    // 0x14210748c: mov rcx, r8
    rcx = v17300;

    // 0x142107493: mov rax, r8
    rax = v17300;

    // 0x1421074aa: mov r9, rdx
    r9 = v17280;

    // 0x1421074ad: xor r9, r8
    r9 = v17336;

    // 0x1421074b4: mov rcx, r9
    rcx = v17347;

    // 0x1421074bb: mov rdx, r9
    rdx = v17347;

    // 0x1421074d3: mov rdi, rdx
    rdi = v17387;

    // 0x1421074e8: mov r9, rdx
    r9 = v17417;

    // 0x142107500: mov rsi, r10
    rsi = v17291;

    // 0x142107503: xor rsi, rax
    rsi = v17432;

    // 0x14210750a: mov rcx, rsi
    rcx = v17454;

    // 0x142107511: mov r8, rsi
    r8 = v17454;

    // 0x14210753b: mov r8, rcx
    r8 = v17529;

    // 0x14210754f: mov rax, r10
    rax = v17291;

    // 0x142107552: xor rax, rdx
    rax = v17544;

    // 0x142107559: mov rcx, rax
    rcx = v17555;

    // 0x142107560: mov rsi, rax
    rsi = v17555;

    // 0x14210756d: mov rax, r8
    rax = v17531;

    // 0x142107570: or rax, r9
    rax = v17419;

    // 0x142107596: or rcx, rax
    rcx = v17593;

    // 0x1421075a7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9431;

    // 0x1421075ab: add rsi, rax
    rsi = t99;

    // 0x1421075ae: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9411;

    // 0x1421075b2: sub rsi, rdx
    rsi = t100;

    // 0x1421075b5: add rdx, qword ptr [rbp - 0x50]
    rdx = t101;

    // 0x1421075b9: mov rax, qword ptr [rbp - 0x40]
    rax = v14560;

    // 0x1421075bd: or rax, rcx
    rax = v17636;

    // 0x1421075c0: mov r8, qword ptr [rbp - 0x48]
    r8 = v9460;

    // 0x1421075c8: mov rcx, rax
    rcx = v17686;

    // 0x1421075cf: sub rsi, r8
    rsi = v17668;

    // 0x1421075d2: add rdx, r8
    rdx = v17676;

    // 0x1421075d5: mov r15, qword ptr [rbp - 0x80]
    r15 = v8899;

    // 0x1421075d9: imul rsi, r15
    rsi = v17712;

    // 0x1421075dd: add rdx, rsi
    rdx = t102;

    // 0x1421075ee: mov r10, qword ptr [rbp - 0x90]
    r10 = v8839;

    // 0x1421075ff: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v8901;

    // 0x142107609: mov r12, rbx
    r12 = v17768;

    // 0x14210761c: mov rax, rcx
    rax = v17699;

    // 0x14210762c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9063;

    // 0x142107633: mov ecx, edx
    rcx = t103;

    // 0x142107635: and ecx, esi
    rcx = t104;

    // 0x142107637: lea r9d, [rdx + 8]
    r9 = t105;

    // 0x14210763b: and r9d, esi
    r9 = t106;

    // 0x14210763e: mov r8, rdx
    r8 = v17815;

    // 0x142107641: mov rdi, rdx
    rdi = v17815;

    // 0x142107644: shr r8, 0x1c
    r8 = t107;

    // 0x142107648: mov r14d, r8d
    r14 = t108;

    // 0x14210764b: and r14d, esi
    r14 = t109;

    // 0x142107656: adc r8d, 0
    r8 = t110;

    // 0x14210765a: mov ecx, r8d
    rcx = t110;

    // 0x14210765d: shl r8, 0x1c
    r8 = t111;

    // 0x142107661: or r9, r8
    r9 = t112;

    // 0x142107664: and ecx, edx
    rcx = t113;

    // 0x142107666: mov r8, rdi
    r8 = v17841;

    // 0x142107669: shr r8, 0x38
    r8 = t114;

    // 0x142107670: adc r8b, 0
    r8 = t115;

    // 0x142107674: movzx ecx, r8b
    rcx = t116;

    // 0x142107678: shl rcx, 0x38
    rcx = t117;

    // 0x142107686: and r9, rdx
    r9 = t118;

    // 0x142107689: or r9, rcx
    r9 = t119;

    // 0x14210768f: add r11, rax
    r11 = v17956;

    // 0x142107692: mov r14, r9
    r14 = v17949;

    // 0x142107695: sub r14, r11
    r14 = t120;

    // 0x1421076a2: add r14, rax
    r14 = t121;

    // 0x1421076a5: imul r14, r15
    r14 = v17984;

    // 0x1421076cc: mov rdx, r13
    rdx = v17766;

    // 0x1421076f7: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v9050;

    // 0x1421076fe: mov r13, r10
    r13 = v18078;

    // 0x142107701: xor r13, r15
    r13 = t122;

    // 0x142107704: imul r13, r15
    r13 = t123;

    // 0x142107708: mov rcx, r13
    rcx = v18089;

    // 0x14210770b: shr rcx, 0x3c
    rcx = t124;

    // 0x14210770f: mov rsi, r13
    rsi = v18089;

    // 0x142107712: shr rsi, 0x20
    rsi = t125;

    // 0x142107716: shr rsi, cl
    rsi = t126;

    // 0x142107723: mov rdx, r10
    rdx = v18078;

    // 0x142107726: xor rdx, r8
    rdx = t127;

    // 0x142107729: imul rdx, r8
    rdx = t128;

    // 0x14210772d: mov rcx, rdx
    rcx = v18129;

    // 0x142107730: shr rcx, 0x3c
    rcx = t129;

    // 0x142107734: mov rax, rdx
    rax = v18129;

    // 0x142107737: shr rax, 0x20
    rax = t130;

    // 0x14210773b: shr rax, cl
    rax = t131;

    // 0x14210773e: xor rsi, r13
    rsi = t132;

    // 0x142107741: imul rsi, r15
    rsi = t133;

    // 0x142107745: xor rax, rdx
    rax = t134;

    // 0x142107748: imul rax, r8
    rax = t135;

    // 0x14210774c: xor rax, rsi
    rax = t136;

    // 0x14210775c: sete r15b
    r15 = t137;

    // 0x14210776e: mov rdx, r10
    rdx = v18078;

    // 0x142107771: xor rdx, rax
    rdx = t138;

    // 0x142107774: imul rdx, rax
    rdx = t139;

    // 0x142107778: mov rcx, rdx
    rcx = v18214;

    // 0x14210777b: shr rcx, 0x3c
    rcx = t140;

    // 0x14210777f: mov r8, rdx
    r8 = v18214;

    // 0x142107782: shr r8, 0x20
    r8 = t141;

    // 0x142107786: shr r8, cl
    r8 = t142;

    // 0x142107789: xor r8, rdx
    r8 = t143;

    // 0x14210778c: imul r8, rax
    r8 = t144;

    // 0x142107790: xor r8, rsi
    r8 = t145;

    // 0x1421077a4: sete r13b
    r13 = t146;

    // 0x1421077b6: xor r10, rax
    r10 = t147;

    // 0x1421077b9: imul r10, rax
    r10 = t148;

    // 0x1421077bd: mov rcx, r10
    rcx = v18297;

    // 0x1421077c0: shr rcx, 0x3c
    rcx = t149;

    // 0x1421077c4: mov r8, r10
    r8 = v18297;

    // 0x1421077c7: shr r8, 0x20
    r8 = t150;

    // 0x1421077cb: shr r8, cl
    r8 = t151;

    // 0x1421077ce: xor r8, r10
    r8 = t152;

    // 0x1421077d1: imul r8, rax
    r8 = t153;

    // 0x1421077d5: mov eax, r13d
    rax = t154;

    // 0x1421077d8: and al, r15b
    rax = t155;

    // 0x1421077db: xor r8, rsi
    r8 = t156;

    // 0x1421077f5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v17734;

    // 0x142107809: sete cl
    rcx = t157;

    // 0x142107812: movzx r15d, al
    r15 = t158;

    // 0x142107816: and r15d, ecx
    r15 = t159;

    // 0x142107819: imul rdi, r15
    rdi = t160;

    // 0x142107821: add rdi, r12
    rdi = t161;

    // 0x142107824: sub rdi, r14
    rdi = t162;

    // 0x142107827: sub rdi, qword ptr [rbp - 0x20]
    rdi = v18427;

    // 0x14210782b: add r14, r11
    r14 = t163;

    // 0x14210782e: mov r11, qword ptr [rbp - 0x48]
    r11 = v18013;

    // 0x142107832: imul rdi, r11
    rdi = v18435;

    // 0x142107836: add r14, rdi
    r14 = t164;

    // 0x14210784e: mov rax, rsi
    rax = v18469;

    // 0x142107851: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v9076;

    // 0x142107858: sub rax, rdi
    rax = t165;

    // 0x14210785b: mov rcx, qword ptr [rbp - 0x238]
    rcx = v8867;

    // 0x142107862: or rcx, r11
    rcx = v18451;

    // 0x142107865: mov rdx, rcx
    rdx = v18485;

    // 0x142107868: imul rdx, rax
    rdx = v18475;

    // 0x14210787d: mov r14, qword ptr [rbp - 0x90]
    r14 = v8839;

    // 0x142107887: sub rax, r10
    rax = t166;

    // 0x142107894: add rdx, rax
    rdx = t167;

    // 0x142107897: imul rdx, rcx
    rdx = v18530;

    // 0x14210789b: add r10, rdi
    r10 = t168;

    // 0x14210789e: add r10, rdx
    r10 = t169;

    // 0x1421078a8: mov rax, rsi
    rax = v18469;

    // 0x1421078ab: mov r8, rsi
    r8 = v18469;

    // 0x1421078ae: sub rax, r12
    rax = v18569;

    // 0x1421078b1: imul rax, rcx
    rax = v18573;

    // 0x1421078c9: mov r10, r14
    r10 = v18511;

    // 0x1421078d9: mov rdx, rcx
    rdx = v18598;

    // 0x1421078dc: mov rcx, rax
    rcx = v18609;

    // 0x1421078df: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v8901;

    // 0x1421078e9: add rcx, r9
    rcx = t170;

    // 0x1421078fb: sub rcx, rbx
    rcx = v18631;

    // 0x1421078fe: sub rax, rbx
    rax = v18647;

    // 0x142107904: add rdx, rbx
    rdx = v18675;

    // 0x142107907: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8899;

    // 0x14210790b: imul rcx, rsi
    rcx = v18659;

    // 0x14210790f: sub rax, rcx
    rax = t171;

    // 0x142107912: add rdx, rcx
    rdx = t172;

    // 0x142107915: imul rax, r11
    rax = v18697;

    // 0x142107919: mov r14, r11
    r14 = v18451;

    // 0x14210791c: add rdx, rax
    rdx = t173;

    // 0x14210793a: mov rcx, rdi
    rcx = v18473;

    // 0x14210793d: sub rcx, rax
    rcx = t174;

    // 0x14210794a: add rdx, rcx
    rdx = t175;

    // 0x14210795a: imul rdx, rsi
    rdx = v18767;

    // 0x14210795e: add rcx, rdx
    rcx = t176;

    // 0x142107968: mov rax, r13
    rax = v18621;

    // 0x142107998: mov r13, r10
    r13 = v18605;

    // 0x1421079b6: mov rax, qword ptr [rbp - 0x10]
    rax = v17291;

    // 0x1421079ba: xor rax, rsi
    rax = v18874;

    // 0x1421079c1: mov rcx, rax
    rcx = v18885;

    // 0x1421079c8: mov r10, rax
    r10 = v18885;

    // 0x1421079cb: mov rdi, rax
    rdi = v18885;

    // 0x1421079e9: mov r9, qword ptr [rbp - 0x180]
    r9 = v10974;

    // 0x1421079f0: xor r9, rax
    r9 = v18926;

    // 0x1421079f7: mov rcx, r9
    rcx = v18937;

    // 0x1421079fe: mov r8, r9
    r8 = v18937;

    // 0x142107a08: imul rbx, r15
    rbx = t177;

    // 0x142107a0c: add rbx, rdx
    rbx = t178;

    // 0x142107a3a: mov r9, qword ptr [rbp - 0x150]
    r9 = v14244;

    // 0x142107a41: xor r9, rdi
    r9 = v19026;

    // 0x142107a48: mov rcx, r9
    rcx = v19037;

    // 0x142107a4f: mov rdx, r9
    rdx = v19037;

    // 0x142107a79: mov r8, r12
    r8 = v18467;

    // 0x142107a7c: xor r8, rdi
    r8 = v19098;

    // 0x142107a83: mov rcx, r8
    rcx = v19109;

    // 0x142107a8a: mov rax, r8
    rax = v19109;

    // 0x142107aad: mov r8, r12
    r8 = v18467;

    // 0x142107ab0: mov r15, r12
    r15 = v18467;

    // 0x142107ab3: xor r8, rdi
    r8 = v19160;

    // 0x142107aba: mov rcx, r8
    rcx = v19173;

    // 0x142107ac1: mov rsi, r8
    rsi = v19173;

    // 0x142107adf: mov r8, r12
    r8 = v18467;

    // 0x142107ae2: xor r8, rdi
    r8 = v19220;

    // 0x142107ae9: mov rcx, r8
    rcx = v19231;

    // 0x142107af0: mov r9, r8
    r9 = v19231;

    // 0x142107b1e: mov r12, qword ptr [rbp - 0x80]
    r12 = v8899;

    // 0x142107b22: imul r11, r12
    r11 = v18837;

    // 0x142107b2d: sub rbx, r11
    rbx = t179;

    // 0x142107b30: imul rbx, r14
    rbx = v19313;

    // 0x142107b52: mov r8, r15
    r8 = v19164;

    // 0x142107b55: xor r8, rdi
    r8 = v19352;

    // 0x142107b5c: mov rcx, r8
    rcx = v19374;

    // 0x142107b63: mov r9, r8
    r9 = v19374;

    // 0x142107b8e: mov r9, rcx
    r9 = v19435;

    // 0x142107ba2: mov rdi, r15
    rdi = v19164;

    // 0x142107ba5: xor rdi, rsi
    rdi = v19455;

    // 0x142107bac: mov rcx, rdi
    rcx = v19466;

    // 0x142107bb3: mov r8, rdi
    r8 = v19466;

    // 0x142107be8: mov rax, qword ptr [rbp - 0xb8]
    rax = v9011;

    // 0x142107bef: mov r8, rax
    r8 = v19545;

    // 0x142107bf2: xor r8, rsi
    r8 = t180;

    // 0x142107bf5: imul r8, rsi
    r8 = t181;

    // 0x142107bf9: mov rcx, r8
    rcx = v19556;

    // 0x142107bfc: shr rcx, 0x3c
    rcx = t182;

    // 0x142107c00: mov rdi, r8
    rdi = v19556;

    // 0x142107c03: shr rdi, 0x20
    rdi = t183;

    // 0x142107c07: shr rdi, cl
    rdi = t184;

    // 0x142107c0a: add r11, rdx
    r11 = v19513;

    // 0x142107c0d: xor rdi, r8
    rdi = t185;

    // 0x142107c10: imul rdi, rsi
    rdi = t186;

    // 0x142107c1e: mov r8, rax
    r8 = v19545;

    // 0x142107c21: xor r8, rdx
    r8 = t187;

    // 0x142107c24: imul r8, rdx
    r8 = t188;

    // 0x142107c28: mov rcx, r8
    rcx = v19615;

    // 0x142107c2b: shr rcx, 0x3c
    rcx = t189;

    // 0x142107c2f: mov rsi, r8
    rsi = v19615;

    // 0x142107c32: shr rsi, 0x20
    rsi = t190;

    // 0x142107c36: shr rsi, cl
    rsi = t191;

    // 0x142107c39: xor rsi, r8
    rsi = t192;

    // 0x142107c3c: imul rsi, rdx
    rsi = t193;

    // 0x142107c40: xor rdi, rsi
    rdi = t194;

    // 0x142107c4d: xor rdx, rdi
    rdx = t195;

    // 0x142107c5a: mov r9, rax
    r9 = v19545;

    // 0x142107c5d: xor r9, r8
    r9 = t196;

    // 0x142107c60: imul r9, r8
    r9 = t197;

    // 0x142107c64: mov rcx, r9
    rcx = v19682;

    // 0x142107c67: shr rcx, 0x3c
    rcx = t198;

    // 0x142107c6b: mov rdi, r9
    rdi = v19682;

    // 0x142107c6e: shr rdi, 0x20
    rdi = t199;

    // 0x142107c72: shr rdi, cl
    rdi = t200;

    // 0x142107c75: xor rdi, r9
    rdi = t201;

    // 0x142107c78: imul rdi, r8
    rdi = t202;

    // 0x142107c7c: xor rdi, rsi
    rdi = t203;

    // 0x142107c89: mov r9, rax
    r9 = v19545;

    // 0x142107c8c: xor r9, r8
    r9 = t204;

    // 0x142107c8f: imul r9, r8
    r9 = t205;

    // 0x142107c93: mov rcx, r9
    rcx = v19740;

    // 0x142107c96: shr rcx, 0x3c
    rcx = t206;

    // 0x142107c9a: mov r10, r9
    r10 = v19740;

    // 0x142107c9d: shr r10, 0x20
    r10 = t207;

    // 0x142107ca1: shr r10, cl
    r10 = t208;

    // 0x142107cae: xor rcx, rdi
    rcx = t209;

    // 0x142107cb1: or rcx, rdx
    rcx = t210;

    // 0x142107cb4: xor r10, r9
    r10 = t211;

    // 0x142107cb7: imul r10, r8
    r10 = t212;

    // 0x142107cbb: xor r10, rsi
    r10 = t213;

    // 0x142107cc8: xor r8, r10
    r8 = t214;

    // 0x142107cea: lea rdi, [r11 + r10]
    rdi = v19585;

    // 0x142107cfe: imul r13, rdx
    r13 = v19850;

    // 0x142107d04: or r8, rcx
    r8 = t215;

    // 0x142107d07: sete dl
    rdx = t216;

    // 0x142107d18: xor rax, r8
    rax = t217;

    // 0x142107d1b: imul rax, r8
    rax = t218;

    // 0x142107d1f: mov rcx, rax
    rcx = v19906;

    // 0x142107d22: shr rcx, 0x3c
    rcx = t219;

    // 0x142107d26: mov r9, rax
    r9 = v19906;

    // 0x142107d29: shr r9, 0x20
    r9 = t220;

    // 0x142107d2d: shr r9, cl
    r9 = t221;

    // 0x142107d30: xor r9, rax
    r9 = t222;

    // 0x142107d33: imul r9, r8
    r9 = t223;

    // 0x142107d37: xor r9, rsi
    r9 = t224;

    // 0x142107d41: mov rcx, r9
    rcx = v19946;

    // 0x142107d44: sub rcx, r11
    rcx = t225;

    // 0x142107d47: sub rcx, r10
    rcx = v19966;

    // 0x142107d4a: sub rcx, r13
    rcx = t226;

    // 0x142107d57: add r14, rcx
    r14 = t227;

    // 0x142107d5a: mov eax, edx
    rax = t228;

    // 0x142107d5c: and eax, r12d
    rax = t229;

    // 0x142107d66: imul r14, rax
    r14 = t230;

    // 0x142107d6a: lea rax, [r14 + r13]
    rax = t231;

    // 0x142107d72: sub rdi, rax
    rdi = t232;

    // 0x142107d7f: add r8, rdi
    r8 = t233;

    // 0x142107d8c: mov rax, qword ptr [rbp - 0x88]
    rax = v9063;

    // 0x142107d93: mov r9, rax
    r9 = v20059;

    // 0x142107d96: xor r9, rdx
    r9 = t234;

    // 0x142107d99: imul r9, rdx
    r9 = t235;

    // 0x142107d9d: mov rcx, r9
    rcx = v20070;

    // 0x142107da0: shr rcx, 0x3c
    rcx = t236;

    // 0x142107da4: mov rdi, r9
    rdi = v20070;

    // 0x142107da7: shr rdi, 0x20
    rdi = t237;

    // 0x142107dab: shr rdi, cl
    rdi = t238;

    // 0x142107dae: xor rdi, r9
    rdi = t239;

    // 0x142107dbb: mov rbx, rax
    rbx = v20059;

    // 0x142107dbe: xor rbx, r9
    rbx = t240;

    // 0x142107dc1: imul rbx, r9
    rbx = t241;

    // 0x142107dc5: mov rcx, rbx
    rcx = v20117;

    // 0x142107dc8: shr rcx, 0x3c
    rcx = t242;

    // 0x142107dcc: mov r15, rbx
    r15 = v20117;

    // 0x142107dcf: shr r15, 0x20
    r15 = t243;

    // 0x142107dd3: shr r15, cl
    r15 = t244;

    // 0x142107dd6: imul rdi, rdx
    rdi = t245;

    // 0x142107dda: xor r15, rbx
    r15 = t246;

    // 0x142107ddd: imul r15, r9
    r15 = t247;

    // 0x142107de1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8839;

    // 0x142107de8: mov r12, qword ptr [rbp - 0x48]
    r12 = v18013;

    // 0x142107df6: imul r8, rcx
    r8 = v20049;

    // 0x142107dfa: xor r15, rdi
    r15 = t248;

    // 0x142107e0c: sete sil
    rsi = t249;

    // 0x142107e20: mov rbx, rax
    rbx = v20059;

    // 0x142107e23: xor rbx, r9
    rbx = t250;

    // 0x142107e26: imul rbx, r9
    rbx = t251;

    // 0x142107e2a: mov rcx, rbx
    rcx = v20233;

    // 0x142107e2d: shr rcx, 0x3c
    rcx = t252;

    // 0x142107e31: mov r15, rbx
    r15 = v20233;

    // 0x142107e34: shr r15, 0x20
    r15 = t253;

    // 0x142107e38: shr r15, cl
    r15 = t254;

    // 0x142107e3b: xor r15, rbx
    r15 = t255;

    // 0x142107e3e: imul r15, r9
    r15 = t256;

    // 0x142107e42: xor r15, rdi
    r15 = t257;

    // 0x142107e55: sete r9b
    r9 = t258;

    // 0x142107e67: mov rbx, rax
    rbx = v20059;

    // 0x142107e6a: xor rbx, rdx
    rbx = t259;

    // 0x142107e6d: imul rbx, rdx
    rbx = t260;

    // 0x142107e71: mov rcx, rbx
    rcx = v20321;

    // 0x142107e74: shr rcx, 0x3c
    rcx = t261;

    // 0x142107e78: mov r15, rbx
    r15 = v20321;

    // 0x142107e7b: shr r15, 0x20
    r15 = t262;

    // 0x142107e7f: shr r15, cl
    r15 = t263;

    // 0x142107e82: xor r15, rbx
    r15 = t264;

    // 0x142107e85: imul r15, rdx
    r15 = t265;

    // 0x142107e89: mov edx, esi
    rdx = t266;

    // 0x142107e8b: and dl, r9b
    rdx = t267;

    // 0x142107e8e: and dl, r12b
    rdx = t268;

    // 0x142107e91: mov rsi, r12
    rsi = v20163;

    // 0x142107e94: xor r15, rdi
    r15 = t269;

    // 0x142107ea6: sete bl
    rbx = t270;

    // 0x142107eb3: xor rax, r15
    rax = t271;

    // 0x142107eb6: imul rax, r15
    rax = t272;

    // 0x142107eba: mov rcx, rax
    rcx = v20415;

    // 0x142107ebd: shr rcx, 0x3c
    rcx = t273;

    // 0x142107ec1: mov r12, rax
    r12 = v20415;

    // 0x142107ec4: shr r12, 0x20
    r12 = t274;

    // 0x142107ec8: shr r12, cl
    r12 = t275;

    // 0x142107ecb: xor r12, rax
    r12 = t276;

    // 0x142107ece: imul r12, r15
    r12 = t277;

    // 0x142107ed2: xor r12, rdi
    r12 = t278;

    // 0x142107edc: mov rdi, r12
    rdi = v20455;

    // 0x142107edf: sub rdi, r11
    rdi = t279;

    // 0x142107ee2: sub rdi, r10
    rdi = v20475;

    // 0x142107ee5: sub rdi, r13
    rdi = t280;

    // 0x142107ee8: sub rdi, r14
    rdi = t281;

    // 0x142107eeb: sub rdi, r8
    rdi = t282;

    // 0x142107ef8: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v9050;

    // 0x142107eff: xor r12, r15
    r12 = t283;

    // 0x142107f02: imul r12, r15
    r12 = t284;

    // 0x142107f06: mov rcx, r12
    rcx = v20526;

    // 0x142107f09: shr rcx, 0x3c
    rcx = t285;

    // 0x142107f0d: mov rax, r12
    rax = v20526;

    // 0x142107f10: shr rax, 0x20
    rax = t286;

    // 0x142107f14: shr rax, cl
    rax = t287;

    // 0x142107f21: add rcx, rdi
    rcx = t288;

    // 0x142107f24: xor rax, r12
    rax = t289;

    // 0x142107f27: imul rax, r15
    rax = t290;

    // 0x142107f2b: xor rax, qword ptr [rbp - 0x50]
    rax = t291;

    // 0x142107f36: mov rdi, rax
    rdi = v20576;

    // 0x142107f39: sub rdi, r11
    rdi = t292;

    // 0x142107f3c: sub rdi, r10
    rdi = v20596;

    // 0x142107f3f: sub rdi, r13
    rdi = t293;

    // 0x142107f42: sub rdi, r14
    rdi = t294;

    // 0x142107f45: movzx eax, dl
    rax = t295;

    // 0x142107f48: and eax, ebx
    rax = t296;

    // 0x142107f4a: imul rcx, rax
    rcx = t297;

    // 0x142107f4e: mov r14, rax
    r14 = v20633;

    // 0x142107f55: sub rdi, r8
    rdi = t298;

    // 0x142107f58: sub rdi, rcx
    rdi = t299;

    // 0x142107f65: add r9, rdi
    r9 = t300;

    // 0x142107f6f: add r11, r10
    r11 = v20683;

    // 0x142107f72: add r11, qword ptr [rbp - 0x78]
    r11 = t301;

    // 0x142107f76: add r11, r8
    r11 = t302;

    // 0x142107f79: add r11, rcx
    r11 = t303;

    // 0x142107f86: add rcx, r11
    rcx = t304;

    // 0x142107f89: mov rax, qword ptr [rbp - 0x30]
    rax = v18397;

    // 0x142107f8d: and eax, esi
    rax = t305;

    // 0x142107f8f: imul r9, rax
    r9 = t306;

    // 0x142107f93: mov rdx, rax
    rdx = v20736;

    // 0x142107f9a: add rcx, r9
    rcx = t307;

    // 0x142107fa1: mov rax, qword ptr [rbp - 0xc0]
    rax = v19828;

    // 0x142107fac: or rax, qword ptr [rbp - 0xb8]
    rax = t308;

    // 0x142107fb3: mov rcx, r14
    rcx = v20644;

    // 0x142107fb6: or rcx, rdx
    rcx = t309;

    // 0x142107fc0: or rax, rcx
    rax = t310;

    // 0x142107fc3: mov r12, qword ptr [rbp - 0x2f8]
    r12 = v11051;

    // 0x142107fca: or rax, r12
    rax = v20815;

    // 0x142107fcd: mov r14, qword ptr [rbp - 0x300]
    r14 = v11167;

    // 0x142107fd4: mov rcx, r14
    rcx = v20831;

    // 0x142107fd7: or rcx, qword ptr [rbp - 0xa8]
    rcx = v11259;

    // 0x142107fde: or rcx, rax
    rcx = v20824;

    // 0x142107fe1: or rcx, qword ptr [rbp - 0x38]
    rcx = v20842;

    // 0x142107fe5: or rcx, qword ptr [rbp - 0x290]
    rcx = v20849;

    // 0x142107fec: mov r8, rcx
    r8 = v20856;

    // 0x142107fef: mov rax, qword ptr [rbp - 0xf0]
    rax = v12906;

    // 0x142107fff: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v13057;

    // 0x14210801a: mov rdx, rcx
    rdx = v20905;

    // 0x14210801d: mov rsi, rcx
    rsi = v20905;

    // 0x142108020: xor rdx, rax
    rdx = v20907;

    // 0x142108027: mov rcx, rdx
    rcx = v20920;

    // 0x14210802e: mov rdi, rdx
    rdi = v20920;

    // 0x142108038: or r8, qword ptr [rbp - 0x268]
    r8 = v20863;

    // 0x14210803f: mov r11, r8
    r11 = v20949;

    // 0x14210805a: mov r8, rsi
    r8 = v20911;

    // 0x14210805d: xor r8, rdx
    r8 = v20980;

    // 0x142108064: mov rcx, r8
    rcx = v20991;

    // 0x14210806b: mov rax, r8
    rax = v20991;

    // 0x142108096: mov r9, rsi
    r9 = v20911;

    // 0x1421080a0: xor r9, r8
    r9 = v21047;

    // 0x1421080a7: mov rcx, r9
    rcx = v21069;

    // 0x1421080ae: mov rdi, r9
    rdi = v21069;

    // 0x1421080cc: mov r9, rsi
    r9 = v20911;

    // 0x1421080cf: xor r9, r8
    r9 = v21116;

    // 0x1421080d6: mov rcx, r9
    rcx = v21127;

    // 0x1421080dd: mov r10, r9
    r10 = v21127;

    // 0x1421080f4: or rcx, rdx
    rcx = v21040;

    // 0x14210810e: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v8813;

    // 0x142108115: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v9076;

    // 0x14210811c: sub rdx, rsi
    rdx = t311;

    // 0x14210811f: imul rdx, r11
    rdx = t312;

    // 0x142108123: add rdx, rsi
    rdx = t313;

    // 0x14210812d: or rax, rcx
    rax = v21165;

    // 0x142108133: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15332;

    // 0x142108159: mov rdi, rdx
    rdi = v21278;

    // 0x14210815c: xor rdi, r9
    rdi = v21280;

    // 0x142108163: mov rcx, rdi
    rcx = v21291;

    // 0x14210816a: mov r8, rdi
    r8 = v21291;

    // 0x142108181: mov r11, rdx
    r11 = v21278;

    // 0x142108184: xor r11, r10
    r11 = v21327;

    // 0x14210818b: mov rcx, r11
    rcx = v21338;

    // 0x142108192: mov rdi, r11
    rdi = v21338;

    // 0x1421081b4: mov r10, rdx
    r10 = v21278;

    // 0x1421081b7: xor r10, r9
    r10 = v21389;

    // 0x1421081be: mov rcx, r10
    rcx = v21400;

    // 0x1421081c5: mov r11, r10
    r11 = v21400;

    // 0x1421081f3: or r9, rcx
    r9 = v21431;

    // 0x142108200: xor rdx, r8
    rdx = v21472;

    // 0x142108207: mov rcx, rdx
    rcx = v21481;

    // 0x14210820e: mov r10, rdx
    r10 = v21481;

    // 0x142108234: or rcx, r9
    rcx = v21465;

    // 0x14210823b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v12563;

    // 0x14210826e: mov r10, rdx
    r10 = v21603;

    // 0x142108271: xor r10, r9
    r10 = v21605;

    // 0x142108278: mov rcx, r10
    rcx = v21616;

    // 0x14210827f: mov rdi, r10
    rdi = v21616;

    // 0x1421082a0: mov r9, rdx
    r9 = v21603;

    // 0x1421082a3: xor r9, rax
    r9 = v21666;

    // 0x1421082aa: mov rcx, r9
    rcx = v21677;

    // 0x1421082b1: mov r8, r9
    r8 = v21677;

    // 0x1421082cf: mov r10, rdx
    r10 = v21603;

    // 0x1421082d2: xor r10, r9
    r10 = v21724;

    // 0x1421082d9: mov rcx, r10
    rcx = v21735;

    // 0x1421082e0: mov rax, r10
    rax = v21735;

    // 0x14210830b: xor rdx, r8
    rdx = v21791;

    // 0x142108312: mov rcx, rdx
    rcx = v21800;

    // 0x142108319: mov r9, rdx
    r9 = v21800;

    // 0x142108330: or rcx, r11
    rcx = v21766;

    // 0x14210834c: or rax, rcx
    rax = v21838;

    // 0x142108366: mov r9, qword ptr [rbp - 0x60]
    r9 = v14896;

    // 0x14210836a: mov r8, r9
    r8 = v21906;

    // 0x14210836d: xor r8, rdi
    r8 = v21904;

    // 0x142108374: mov rcx, r8
    rcx = v21917;

    // 0x14210837b: mov rax, r8
    rax = v21917;

    // 0x142108398: mov rdi, r9
    rdi = v21906;

    // 0x14210839b: mov r10, r9
    r10 = v21906;

    // 0x14210839e: xor rdi, rdx
    rdi = v21965;

    // 0x1421083a5: mov rcx, rdi
    rcx = v21978;

    // 0x1421083ac: mov r8, rdi
    r8 = v21978;

    // 0x1421083d7: xor r9, r8
    r9 = v22034;

    // 0x1421083de: mov rcx, r9
    rcx = v22043;

    // 0x1421083e5: mov rdi, r9
    rdi = v22043;

    // 0x142108403: mov r9, r10
    r9 = v21969;

    // 0x142108406: xor r9, r8
    r9 = v22090;

    // 0x14210840d: mov rcx, r9
    rcx = v22101;

    // 0x142108414: mov r10, r9
    r10 = v22101;

    // 0x14210842b: or rcx, rdx
    rcx = v22027;

    // 0x142108447: or rax, rcx
    rax = v22139;

    // 0x14210846a: mov r13, qword ptr [rbp - 0x90]
    r13 = v8839;

    // 0x142108488: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11259;

    // 0x142108492: mov rax, r14
    rax = v20831;

    // 0x142108497: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v14529;

    // 0x1421084a0: mov rax, qword ptr [rbp - 0x2c8]
    rax = v14444;

    // 0x1421084ac: mov rdx, qword ptr [rbp - 0x270]
    rdx = v17623;

    // 0x1421084b9: mov rcx, qword ptr [rbp - 0x288]
    rcx = v17529;

    // 0x1421084d6: mov r10, rax
    r10 = v22351;

    // 0x1421084d9: mov r14, rax
    r14 = v22351;

    // 0x1421084ff: mov rax, r10
    rax = v22373;

    // 0x142108509: add rdx, r11
    rdx = v22379;

    // 0x14210850c: mov r11, r14
    r11 = v22360;

    // 0x142108517: add r9, rdx
    r9 = v22403;

    // 0x14210851a: mov rax, qword ptr [rbp - 0x18]
    rax = v19884;

    // 0x14210851e: or eax, r13d
    rax = t314;

    // 0x142108521: and eax, dword ptr [rbp - 0x80]
    rax = t315;

    // 0x142108540: mov rax, r10
    rax = v22373;

    // 0x142108546: mov rdi, rax
    rdi = v22468;

    // 0x142108549: add rdx, r14
    rdx = v22460;

    // 0x142108550: add r11, rdx
    r11 = v22475;

    // 0x142108559: mov r10, rdi
    r10 = v22495;

    // 0x14210855c: mov rdx, qword ptr [rbp - 0x348]
    rdx = v8935;

    // 0x142108563: add r10, rdx
    r10 = v22511;

    // 0x142108566: mov rcx, r11
    rcx = v22503;

    // 0x142108569: mov r14, qword ptr [rbp - 0x350]
    r14 = v8826;

    // 0x142108570: adc rcx, r14
    rcx = v22523;

    // 0x142108573: mov eax, dword ptr [rbp - 0x218]
    rax = t316;

    // 0x142108579: and al, byte ptr [rbp - 1]
    rax = t317;

    // 0x14210857c: and al, byte ptr [rbp - 2]
    rax = t318;

    // 0x14210857f: movzx eax, al
    rax = t319;

    // 0x142108582: or eax, r13d
    rax = t320;

    // 0x142108585: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18013;

    // 0x142108589: and eax, esi
    rax = t321;

    // 0x14210858b: mov r13d, dword ptr [rbp - 0x214]
    r13 = t322;

    // 0x142108592: and r13d, esi
    r13 = t323;

    // 0x142108595: mov r12, qword ptr [rbp - 0x10]
    r12 = v20297;

    // 0x142108599: and r12d, ebx
    r12 = t324;

    // 0x14210859c: and r12d, r13d
    r12 = t325;

    // 0x14210859f: or r12d, eax
    r12 = t326;

    // 0x1421085ac: mov rax, rdx
    rax = v22513;

    // 0x1421085c0: add rdx, rsi
    rdx = v22615;

    // 0x1421085c3: mov rsi, r14
    rsi = v22525;

    // 0x1421085ca: add rsi, rdx
    rsi = v22626;

    // 0x1421085cd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v22440;

    // 0x1421085d1: imul rcx, rdx
    rcx = t327;

    // 0x1421085d5: imul r10, rdx
    r10 = t328;

    // 0x1421085d9: add rax, rdi
    rax = v22495;

    // 0x1421085dc: adc rsi, r11
    rsi = v22503;

    // 0x1421085df: sub rax, r10
    rax = t329;

    // 0x1421085e2: sbb rsi, rcx
    rsi = t330;

    // 0x1421085e9: imul rsi, r12
    rsi = t331;

    // 0x1421085ed: mul r12
    rax = t332;
    rdx = t333;

    // 0x1421085f0: or rdx, rsi
    rdx = t334;

    // 0x1421085f3: add r10, r8
    r10 = t335;

    // 0x1421085f6: adc rcx, r15
    rcx = t336;

    // 0x1421085f9: add r10, qword ptr [rbp - 0x38]
    r10 = v22717;

    // 0x1421085fd: adc rcx, r9
    rcx = t337;

    // 0x142108600: add r10, rax
    r10 = t338;

    // 0x142108607: adc rcx, rdx
    rcx = t339;

    // 0x142108618: mov rdx, qword ptr [rbp - 0x168]
    rdx = v8998;

    // 0x14210861f: imul rax, rdx
    rax = t340;

    // 0x14210862d: add rcx, rax
    rcx = t341;

    // 0x142108630: mov rax, qword ptr [rbp - 0x1e8]
    rax = v8985;

    // 0x142108637: sub rax, rdx
    rax = t342;

    // 0x14210863a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v20949;

    // 0x142108641: imul rax, r8
    rax = t343;

    // 0x142108645: add rax, rdx
    rax = t344;

    // 0x14210864f: imul rcx, qword ptr [rbp - 0x28]
    rcx = v22797;

    // 0x142108654: add rcx, rdx
    rcx = t345;

    // 0x142108657: mov rdx, qword ptr [rbp - 0x20]
    rdx = v19164;

    // 0x14210865b: mov rax, rdx
    rax = v22852;

    // 0x14210865e: sub rax, rcx
    rax = t346;

    // 0x142108661: imul rax, qword ptr [rbp - 0x50]
    rax = t347;

    // 0x142108674: sub rsi, rcx
    rsi = t346;

    // 0x142108677: add rcx, rax
    rcx = t348;

    // 0x14210867a: sub rsi, rax
    rsi = t349;

    // 0x14210867d: imul rsi, qword ptr [rbp - 0x30]
    rsi = t350;

    // 0x142108682: add rsi, rcx
    rsi = t351;

    // 0x142108689: mov r14, qword ptr [rbp - 0x2b0]
    r14 = v15518;

    // 0x1421086c5: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v9037;

    // 0x1421086cc: mov r9, qword ptr [rbp - 0x280]
    r9 = v18368;

    // 0x1421086d3: sub rdi, r9
    rdi = v22988;

    // 0x1421086e8: mov rsi, r14
    rsi = v23002;

    // 0x1421086eb: xor rsi, rax
    rsi = v23009;

    // 0x1421086f2: mov rcx, rsi
    rcx = v23020;

    // 0x1421086f9: mov rdx, rsi
    rdx = v23020;

    // 0x142108703: mov rcx, rdi
    rcx = v22992;

    // 0x142108706: imul rcx, r8
    rcx = t352;

    // 0x14210870a: add rcx, r9
    rcx = v23051;

    // 0x142108725: mov rdi, r14
    rdi = v23002;

    // 0x142108728: xor rdi, rsi
    rdi = v23085;

    // 0x14210872f: mov rcx, rdi
    rcx = v23096;

    // 0x142108736: mov rax, rdi
    rax = v23096;

    // 0x142108754: mov r8, r14
    r8 = v23002;

    // 0x142108757: xor r8, rdi
    r8 = v23143;

    // 0x14210875e: mov rcx, r8
    rcx = v23154;

    // 0x142108765: mov rsi, r8
    rsi = v23154;

    // 0x142108790: xor r14, rdx
    r14 = v23210;

    // 0x142108797: mov rcx, r14
    rcx = v23219;

    // 0x14210879e: mov rdi, r14
    rdi = v23219;

    // 0x1421087b5: or rcx, r9
    rcx = v23185;

    // 0x1421087cf: or rax, rcx
    rax = v23257;

    // 0x1421087d2: sete al
    rax = 0x1;

    // 0x1421087d5: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v16469;

    // 0x1421087e5: mov rdx, qword ptr [rbp - 0x298]
    rdx = v16656;

    // 0x1421087f4: mov rdx, rcx
    rdx = v23333;

    // 0x1421087f7: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v15183;

    // 0x14210880d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v15332;

    // 0x142108817: mov r14d, 0x7ff
    r14 = 0x7ff;

    // 0x142108828: mov r12d, 0x3fff
    r12 = 0x3fff;

    // 0x142108832: mov r15d, 0xffff
    r15 = 0xffff;

    // 0x142108842: mov rdi, rcx
    rdi = v23421;

    // 0x142108845: mov r11, rcx
    r11 = v23421;

    // 0x142108848: xor rdi, rdx
    rdi = v23430;

    // 0x14210884f: mov rcx, rdi
    rcx = v23443;

    // 0x142108856: mov rsi, rdi
    rsi = v23443;

    // 0x142108871: mov r8, r11
    r8 = v23434;

    // 0x142108874: xor r8, rdi
    r8 = v23483;

    // 0x14210887b: mov rcx, r8
    rcx = v23494;

    // 0x142108882: mov rdx, r8
    rdx = v23494;

    // 0x1421088a0: mov r9, r11
    r9 = v23434;

    // 0x1421088a3: xor r9, r8
    r9 = v23541;

    // 0x1421088aa: mov rcx, r9
    rcx = v23552;

    // 0x1421088b1: mov rdi, r9
    rdi = v23552;

    // 0x1421088c5: xor r10, rsi
    r10 = 0x0;

    // 0x1421088dc: xor r11, rsi
    r11 = v23608;

    // 0x1421088df: imul r11, rsi
    r11 = 0x5e99ade7891b18d1;

    // 0x1421088e3: mov rcx, r11
    rcx = v23617;

    // 0x1421088ea: mov r8, r11
    r8 = v23617;

    // 0x142108901: or rcx, r10
    rcx = v23583;

    // 0x14210891b: or rdx, rcx
    rdx = v23655;

    // 0x14210891e: sete dl
    rdx = 0x1;

    // 0x142108940: mov rbx, qword ptr [rbp - 0x320]
    rbx = v12434;

    // 0x142108953: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v12563;

    // 0x142108970: and ebx, r15d
    rbx = 0x0;

    // 0x142108973: movabs rdi, 0xd16ae5725bbb5d47
    rdi = 0xd16ae5725bbb5d47;

    // 0x14210897d: mov r8, rbx
    r8 = v23813;

    // 0x142108980: xor r8, rdi
    r8 = v23820;

    // 0x142108983: imul r8, rdi
    r8 = 0x356ad6ade1b6a9b1;

    // 0x142108987: mov rcx, r8
    rcx = v23831;

    // 0x14210898a: shr rcx, 0x3c
    rcx = 0x3;

    // 0x14210898e: mov rsi, r8
    rsi = v23831;

    // 0x142108995: shr rsi, cl
    rsi = 0x6ad5ad5;

    // 0x142108998: movabs r9, 0x65b951d722aa8933
    r9 = 0x65b951d722aa8933;

    // 0x1403cab58: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403cab5d;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t360;
    *(uint8_t*)0x7fff001fee76 = t361;
    *(uint8_t*)0x7fff001fee75 = t362;
    *(uint8_t*)0x7fff001fee74 = t363;
    *(uint8_t*)0x7fff001fee73 = t364;
    *(uint8_t*)0x7fff001fee72 = t365;
    *(uint8_t*)0x7fff001fee71 = t366;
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
    *(uint8_t*)0x7fff001fee97 = t367;
    *(uint8_t*)0x7fff001fee96 = t368;
    *(uint8_t*)0x7fff001fee95 = t369;
    *(uint8_t*)0x7fff001fee94 = t370;
    *(uint8_t*)0x7fff001fee93 = t371;
    *(uint8_t*)0x7fff001fee92 = t372;
    *(uint8_t*)0x7fff001fee91 = t373;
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
    *(uint8_t*)0x7fff001feecf = t374;
    *(uint8_t*)0x7fff001feece = t375;
    *(uint8_t*)0x7fff001feecd = t376;
    *(uint8_t*)0x7fff001feecc = t377;
    *(uint8_t*)0x7fff001feecb = t378;
    *(uint8_t*)0x7fff001feeca = t379;
    *(uint8_t*)0x7fff001feec9 = t380;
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
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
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
    *(uint8_t*)0x7fff001fef2f = t388;
    *(uint8_t*)0x7fff001fef2e = t389;
    *(uint8_t*)0x7fff001fef2d = t390;
    *(uint8_t*)0x7fff001fef2c = t391;
    *(uint8_t*)0x7fff001fef2b = t392;
    *(uint8_t*)0x7fff001fef2a = t393;
    *(uint8_t*)0x7fff001fef29 = t394;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t395;
    *(uint8_t*)0x7fff001fef3e = t396;
    *(uint8_t*)0x7fff001fef3d = t397;
    *(uint8_t*)0x7fff001fef3c = t398;
    *(uint8_t*)0x7fff001fef3b = t399;
    *(uint8_t*)0x7fff001fef3a = t400;
    *(uint8_t*)0x7fff001fef39 = t401;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t402;
    *(uint8_t*)0x7fff001fef46 = t403;
    *(uint8_t*)0x7fff001fef45 = t404;
    *(uint8_t*)0x7fff001fef44 = t405;
    *(uint8_t*)0x7fff001fef43 = t406;
    *(uint8_t*)0x7fff001fef42 = t407;
    *(uint8_t*)0x7fff001fef41 = t408;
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
    *(uint8_t*)0x7fff001fef67 = t409;
    *(uint8_t*)0x7fff001fef66 = t410;
    *(uint8_t*)0x7fff001fef65 = t411;
    *(uint8_t*)0x7fff001fef64 = t412;
    *(uint8_t*)0x7fff001fef63 = t413;
    *(uint8_t*)0x7fff001fef62 = t414;
    *(uint8_t*)0x7fff001fef61 = t415;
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
    *(uint8_t*)0x7fff001fef97 = t416;
    *(uint8_t*)0x7fff001fef96 = t417;
    *(uint8_t*)0x7fff001fef95 = t418;
    *(uint8_t*)0x7fff001fef94 = t419;
    *(uint8_t*)0x7fff001fef93 = t420;
    *(uint8_t*)0x7fff001fef92 = t421;
    *(uint8_t*)0x7fff001fef91 = t422;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t423;
    *(uint8_t*)0x7fff001fef9e = t424;
    *(uint8_t*)0x7fff001fef9d = t425;
    *(uint8_t*)0x7fff001fef9c = t426;
    *(uint8_t*)0x7fff001fef9b = t427;
    *(uint8_t*)0x7fff001fef9a = t428;
    *(uint8_t*)0x7fff001fef99 = t429;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t430;
    *(uint8_t*)0x7fff001fefb6 = t431;
    *(uint8_t*)0x7fff001fefb5 = t432;
    *(uint8_t*)0x7fff001fefb4 = t433;
    *(uint8_t*)0x7fff001fefb3 = t434;
    *(uint8_t*)0x7fff001fefb2 = t435;
    *(uint8_t*)0x7fff001fefb1 = t436;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403cab67: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401109e1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401109f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423f8c45: push rbp
    *(uint8_t*)0x7fff001fee37 = t409;
    *(uint8_t*)0x7fff001fee36 = t410;
    *(uint8_t*)0x7fff001fee35 = t411;
    *(uint8_t*)0x7fff001fee34 = t412;
    *(uint8_t*)0x7fff001fee33 = t413;
    *(uint8_t*)0x7fff001fee32 = t414;
    *(uint8_t*)0x7fff001fee31 = t415;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423f8c50: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1423f8c5f: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2803;

    // 0x1423f8cb5: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2873;

    // 0x1423f8d05: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2969;

    // 0x1423f8d16: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v2909;

    // 0x1423f8d49: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2965;

    // 0x1423f8d60: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3081;

    // 0x1423f8daf: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3184;

    // 0x1423f8db7: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v3042;

    // 0x1423f8dcf: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1423f8dd3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdcf395d1a7006eb2;

    // 0x1423f8de6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x78d55d550e3a35c;

    // 0x1423f8dec: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3266;

    // 0x1423f8dfd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x78d55d550e3a35b;

    // 0x1423f8e07: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v3296;

    // 0x1423f8e22: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v3323;

    // 0x1423f8e9f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3461;

    // 0x1423f8ebd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x425d4a1eda6296cc;

    // 0x1423f8ed0: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3344;

    // 0x1423f8ef9: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3448;

    // 0x1423f8f0a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb99c5e1b122a6e97;

    // 0x1423f8f4b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x769bd236c231b697;

    // 0x1423f8f5d: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3247;

    // 0x1423f8f9b: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3774;

    // 0x1423f8fa6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t437;
    *(uint8_t*)0x7fff001fed8e = t438;
    *(uint8_t*)0x7fff001fed8d = t439;
    *(uint8_t*)0x7fff001fed8c = t440;
    *(uint8_t*)0x7fff001fed8b = t441;
    *(uint8_t*)0x7fff001fed8a = t442;
    *(uint8_t*)0x7fff001fed89 = t443;
    *(uint64_t*)0x7fff001fed88 = v3787;

    // 0x1423f8fb1: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3800;

    // 0x1423f8fbc: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t444;
    *(uint8_t*)0x7fff001fecd6 = t445;
    *(uint8_t*)0x7fff001fecd5 = t446;
    *(uint8_t*)0x7fff001fecd4 = t447;
    *(uint8_t*)0x7fff001fecd3 = t448;
    *(uint8_t*)0x7fff001fecd2 = t449;
    *(uint8_t*)0x7fff001fecd1 = t450;
    *(uint64_t*)0x7fff001fecd0 = v3813;

    // 0x1423f8fc7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t451;
    *(uint8_t*)0x7fff001fed46 = t452;
    *(uint8_t*)0x7fff001fed45 = t453;
    *(uint8_t*)0x7fff001fed44 = t454;
    *(uint8_t*)0x7fff001fed43 = t455;
    *(uint8_t*)0x7fff001fed42 = t456;
    *(uint8_t*)0x7fff001fed41 = t457;
    *(uint64_t*)0x7fff001fed40 = v3826;

    // 0x1423f8fdc: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3841;

    // 0x1423f8fea: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t458;
    *(uint8_t*)0x7fff001fecbe = t459;
    *(uint8_t*)0x7fff001fecbd = t460;
    *(uint8_t*)0x7fff001fecbc = t461;
    *(uint8_t*)0x7fff001fecbb = t462;
    *(uint8_t*)0x7fff001fecba = t463;
    *(uint8_t*)0x7fff001fecb9 = t464;
    *(uint64_t*)0x7fff001fecb8 = v3854;

    // 0x1423f8ff8: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t465;
    *(uint8_t*)0x7fff001fecae = t466;
    *(uint8_t*)0x7fff001fecad = t467;
    *(uint8_t*)0x7fff001fecac = t468;
    *(uint8_t*)0x7fff001fecab = t469;
    *(uint8_t*)0x7fff001fecaa = t470;
    *(uint8_t*)0x7fff001feca9 = t471;
    *(uint64_t*)0x7fff001feca8 = v3867;

    // 0x1423f9006: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t472;
    *(uint8_t*)0x7fff001fedde = t473;
    *(uint8_t*)0x7fff001feddd = t474;
    *(uint8_t*)0x7fff001feddc = t475;
    *(uint8_t*)0x7fff001feddb = t476;
    *(uint8_t*)0x7fff001fedda = t477;
    *(uint8_t*)0x7fff001fedd9 = t478;
    *(uint64_t*)0x7fff001fedd8 = v3880;

    // 0x1423f9011: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t479;
    *(uint8_t*)0x7fff001fecc6 = t480;
    *(uint8_t*)0x7fff001fecc5 = t481;
    *(uint8_t*)0x7fff001fecc4 = t482;
    *(uint8_t*)0x7fff001fecc3 = t483;
    *(uint8_t*)0x7fff001fecc2 = t484;
    *(uint8_t*)0x7fff001fecc1 = t485;
    *(uint64_t*)0x7fff001fecc0 = v3893;

    // 0x1423f901f: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v3906;

    // 0x1423f902d: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t486;
    *(uint8_t*)0x7fff001fec9e = t487;
    *(uint8_t*)0x7fff001fec9d = t488;
    *(uint8_t*)0x7fff001fec9c = t489;
    *(uint8_t*)0x7fff001fec9b = t490;
    *(uint8_t*)0x7fff001fec9a = t491;
    *(uint8_t*)0x7fff001fec99 = t492;
    *(uint64_t*)0x7fff001fec98 = v3919;

    // 0x1423f903b: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v3932;

    // 0x1423f9046: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3945;

    // 0x1423f9051: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3958;

    // 0x1423f905c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3971;

    // 0x1423f90f6: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4106;

    // 0x1423f910a: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v4127;

    // 0x1423f911e: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4148;

    // 0x1423f9132: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v4169;

    // 0x1423f9146: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4190;

    // 0x1423f9157: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4211;

    // 0x1423f9309: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4777;

    // 0x1423f9316: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4798;

    // 0x1423f9326: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4815;

    // 0x1423f9336: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4832;

    // 0x1423f9346: cmp r13, rax
    *(bytes<0>*)<sym> = 0x471be79e4c93f33b;

    // 0x1423f934c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4864;

    // 0x1423f935f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x471be79e4c93f33c;

    // 0x1423f93bf: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4896;

    // 0x1423f9402: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v5046;

    // 0x1423f9461: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5173;

    // 0x1423f94e8: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5317;

    // 0x1423f95cd: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5576;

    // 0x1423f95dc: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5607;

    // 0x1423f95e3: mov qword ptr [rbp - 0x148], r12
    *(uint64_t*)0x7fff001fece8 = v5622;

    // 0x1423f9639: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcc89769b5087a3e;

    // 0x1423f9649: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5738;

    // 0x1423f96ba: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5868;

    // 0x1423f96e4: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v5923;

    // 0x1423f971d: movups xmmword ptr [rcx + r9], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x1423f973e: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v6033;

    // 0x1423f9772: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fec87 = t493;
    *(uint8_t*)0x7fff001fec86 = t494;
    *(uint8_t*)0x7fff001fec85 = t495;
    *(uint8_t*)0x7fff001fec84 = t496;
    *(uint8_t*)0x7fff001fec83 = t497;
    *(uint8_t*)0x7fff001fec82 = t498;
    *(uint8_t*)0x7fff001fec81 = t499;
    *(uint64_t*)0x7fff001fec80 = v6086;

    // 0x1423f9792: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v6135;

    // 0x1423f97da: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6217;

    // 0x1423f97e8: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v6248;

    // 0x1423f987d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6425;

    // 0x1423f98b8: mov qword ptr [r14 + rcx], rbx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint64_t*)0x7fff001fec80 = v6480;

    // 0x1423f98f8: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v6555;

    // 0x1423f9916: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6593;

    // 0x1423f9982: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6686;

    // 0x1423f99e8: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6695;

    // 0x1423f9a14: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v6921;

    // 0x1423f9a49: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6842;

    // 0x1423f9a50: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7001;

    // 0x1423f9a7d: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v7056;

    // 0x1423f9ac7: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v7164;

    // 0x1423f9ad5: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t500;
    *(uint8_t*)0x7fff001fedf6 = t501;
    *(uint8_t*)0x7fff001fedf5 = t502;
    *(uint8_t*)0x7fff001fedf4 = t503;
    *(uint8_t*)0x7fff001fedf3 = t504;
    *(uint8_t*)0x7fff001fedf2 = t505;
    *(uint8_t*)0x7fff001fedf1 = t506;
    *(uint64_t*)0x7fff001fedf0 = v7186;

    // 0x1423f9af2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7215;

    // 0x1423f9afd: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7239;

    // 0x1423f9b10: imul ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t507;

    // 0x1423f9b29: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v7292;

    // 0x1423f9b47: and edi, esi
    *(bytes<0>*)<sym> = t508;

    // 0x1423f9b5b: shr edx, 0xe
    *(bytes<0>*)<sym> = t509;

    // 0x1423f9b60: cmp bx, di
    *(bytes<0>*)<sym> = t510;

    // 0x1423f9b66: add edx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1423f9b6b: and esi, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x1423f9b6e: shl r8d, 0xe
    *(bytes<0>*)<sym> = t513;

    // 0x1423f9b72: or r8d, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1423f9b7b: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t515;

    // 0x1423f9b81: cmp r9w, si
    *(bytes<0>*)<sym> = t516;

    // 0x1423f9b88: test edx, 0x3fff
    *(bytes<0>*)<sym> = t517;

    // 0x1423f9b97: movzx eax, al
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x1423f9b9a: shl eax, 0x1c
    *(bytes<0>*)<sym> = t520;

    // 0x1423f9b9d: and r8d, 0xfffffff
    *(bytes<0>*)<sym> = t521;

    // 0x1423f9ba4: or r8d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1423f9bca: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t523;
    *(uint8_t*)0x7fff001fed6e = t524;
    *(uint8_t*)0x7fff001fed6d = t525;
    *(uint8_t*)0x7fff001fed6c = t526;
    *(uint8_t*)0x7fff001fed6b = t527;
    *(uint8_t*)0x7fff001fed6a = t528;
    *(uint8_t*)0x7fff001fed69 = t529;
    *(uint64_t*)0x7fff001fed68 = v7555;

    // 0x1423f9d51: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = 0x1d;
    *(uint8_t*)0x7fff001fee46 = 0xa8;
    *(uint8_t*)0x7fff001fee45 = 0x3f;
    *(uint8_t*)0x7fff001fee44 = 0x8;
    *(uint8_t*)0x7fff001fee43 = 0x66;
    *(uint8_t*)0x7fff001fee42 = 0xaf;
    *(uint8_t*)0x7fff001fee41 = 0x66;
    *(uint64_t*)0x7fff001fee40 = v8001;

    // 0x1423f9d58: mov qword ptr [r9 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t530;
    *(uint8_t*)0x7fff001fee4e = t531;
    *(uint8_t*)0x7fff001fee4d = t532;
    *(uint8_t*)0x7fff001fee4c = t533;
    *(uint8_t*)0x7fff001fee4b = t534;
    *(uint8_t*)0x7fff001fee4a = t535;
    *(uint8_t*)0x7fff001fee49 = t536;
    *(uint64_t*)0x7fff001fee48 = v8014;

    // 0x1423f9d60: mov qword ptr [r9 + 0x18], r11
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8027;

    // 0x1423f9d68: mov qword ptr [r9 + 0x10], r11
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8040;

    // 0x1423f9d6c: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t537;
    *(uint8_t*)0x7fff001fee76 = t538;
    *(uint8_t*)0x7fff001fee75 = t539;
    *(uint8_t*)0x7fff001fee74 = t540;
    *(uint8_t*)0x7fff001fee73 = t541;
    *(uint8_t*)0x7fff001fee72 = t542;
    *(uint8_t*)0x7fff001fee71 = t543;
    *(uint64_t*)0x7fff001fee70 = v7636;

    // 0x1423f9d70: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t544;
    *(uint8_t*)0x7fff001fee96 = t545;
    *(uint8_t*)0x7fff001fee95 = t546;
    *(uint8_t*)0x7fff001fee94 = t547;
    *(uint8_t*)0x7fff001fee93 = t548;
    *(uint8_t*)0x7fff001fee92 = t549;
    *(uint8_t*)0x7fff001fee91 = t550;
    *(uint64_t*)0x7fff001fee90 = v7825;

    // 0x1423f9d74: mov qword ptr [r9 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t551;
    *(uint8_t*)0x7fff001fef2e = t552;
    *(uint8_t*)0x7fff001fef2d = t553;
    *(uint8_t*)0x7fff001fef2c = t554;
    *(uint8_t*)0x7fff001fef2b = t555;
    *(uint8_t*)0x7fff001fef2a = t556;
    *(uint8_t*)0x7fff001fef29 = t557;
    *(uint64_t*)0x7fff001fef28 = v7833;

    // 0x1423f9d7b: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t558;
    *(uint8_t*)0x7fff001fef36 = t559;
    *(uint8_t*)0x7fff001fef35 = t560;
    *(uint8_t*)0x7fff001fef34 = t561;
    *(uint8_t*)0x7fff001fef33 = t562;
    *(uint8_t*)0x7fff001fef32 = t563;
    *(uint8_t*)0x7fff001fef31 = t564;
    *(uint64_t*)0x7fff001fef30 = v7905;

    // 0x1423f9d82: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t565;
    *(uint8_t*)0x7fff001fef3e = t566;
    *(uint8_t*)0x7fff001fef3d = t567;
    *(uint8_t*)0x7fff001fef3c = t568;
    *(uint8_t*)0x7fff001fef3b = t569;
    *(uint8_t*)0x7fff001fef3a = t570;
    *(uint8_t*)0x7fff001fef39 = t571;
    *(uint64_t*)0x7fff001fef38 = v7979;

    // 0x1423f9db1: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t572;
    *(uint8_t*)0x7fff001fef96 = t573;
    *(uint8_t*)0x7fff001fef95 = t574;
    *(uint8_t*)0x7fff001fef94 = t575;
    *(uint8_t*)0x7fff001fef93 = t576;
    *(uint8_t*)0x7fff001fef92 = t577;
    *(uint8_t*)0x7fff001fef91 = t578;
    *(uint64_t*)0x7fff001fef90 = v8146;

    // 0x1423f9ddb: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8175;

    // 0x1423f9de2: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8188;

    // 0x1423f9e6d: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t579;
    *(uint8_t*)0x7fff001fefb6 = t580;
    *(uint8_t*)0x7fff001fefb5 = t581;
    *(uint8_t*)0x7fff001fefb4 = t582;
    *(uint8_t*)0x7fff001fefb3 = t583;
    *(uint8_t*)0x7fff001fefb2 = t584;
    *(uint8_t*)0x7fff001fefb1 = t585;
    *(uint64_t*)0x7fff001fefb0 = v8372;

    // 0x1423f9e97: mov qword ptr [r9 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8414;

    // 0x1423f9e9e: mov qword ptr [r9 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8401;

    // 0x1423f9f11: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf6;
    *(uint8_t*)0x7fff001fefde = 0x2e;
    *(uint8_t*)0x7fff001fefdd = 0xa6;
    *(uint8_t*)0x7fff001fefdc = 0x5;
    *(uint8_t*)0x7fff001fefdb = 0xec;
    *(uint8_t*)0x7fff001fefda = 0x9d;
    *(uint8_t*)0x7fff001fefd9 = 0xaf;
    *(uint64_t*)0x7fff001fefd8 = v8542;

    // 0x142105e3d: push rbp
    *(uint8_t*)0x7fff001fee37 = t586;
    *(uint8_t*)0x7fff001fee36 = t587;
    *(uint8_t*)0x7fff001fee35 = t588;
    *(uint8_t*)0x7fff001fee34 = t589;
    *(uint8_t*)0x7fff001fee33 = t590;
    *(uint8_t*)0x7fff001fee32 = t591;
    *(uint8_t*)0x7fff001fee31 = t592;
    *(uint64_t*)0x7fff001fee30 = v8773;

    // 0x142105e4c: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x1d;
    *(uint8_t*)0x7fff001febf6 = 0xa8;
    *(uint8_t*)0x7fff001febf5 = 0x3f;
    *(uint8_t*)0x7fff001febf4 = 0x8;
    *(uint8_t*)0x7fff001febf3 = 0x66;
    *(uint8_t*)0x7fff001febf2 = 0xaf;
    *(uint8_t*)0x7fff001febf1 = 0x66;
    *(uint64_t*)0x7fff001febf0 = v8800;

    // 0x142105e58: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t593;
    *(uint8_t*)0x7fff001fec5e = t594;
    *(uint8_t*)0x7fff001fec5d = t595;
    *(uint8_t*)0x7fff001fec5c = t596;
    *(uint8_t*)0x7fff001fec5b = t597;
    *(uint8_t*)0x7fff001fec5a = t598;
    *(uint8_t*)0x7fff001fec59 = t599;
    *(uint64_t*)0x7fff001fec58 = v8813;

    // 0x142105e64: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v8826;

    // 0x142105e8c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3ba8689a57cc6831;

    // 0x142105e93: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8867;

    // 0x142105ea6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3ba8689a57cc6832;

    // 0x142105edd: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v8935;

    // 0x142105f01: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = t600;
    *(uint8_t*)0x7fff001feabe = t601;
    *(uint8_t*)0x7fff001feabd = t602;
    *(uint8_t*)0x7fff001feabc = t603;
    *(uint8_t*)0x7fff001feabb = t604;
    *(uint8_t*)0x7fff001feaba = t605;
    *(uint8_t*)0x7fff001feab9 = t606;
    *(uint64_t*)0x7fff001feab8 = v8970;

    // 0x142105f0d: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t607;
    *(uint8_t*)0x7fff001fec4e = t608;
    *(uint8_t*)0x7fff001fec4d = t609;
    *(uint8_t*)0x7fff001fec4c = t610;
    *(uint8_t*)0x7fff001fec4b = t611;
    *(uint8_t*)0x7fff001fec4a = t612;
    *(uint8_t*)0x7fff001fec49 = t613;
    *(uint64_t*)0x7fff001fec48 = v8985;

    // 0x142105f19: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t614;
    *(uint8_t*)0x7fff001fecce = t615;
    *(uint8_t*)0x7fff001feccd = t616;
    *(uint8_t*)0x7fff001feccc = t617;
    *(uint8_t*)0x7fff001feccb = t618;
    *(uint8_t*)0x7fff001fecca = t619;
    *(uint8_t*)0x7fff001fecc9 = t620;
    *(uint64_t*)0x7fff001fecc8 = v8998;

    // 0x142105f28: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t621;
    *(uint8_t*)0x7fff001fed7e = t622;
    *(uint8_t*)0x7fff001fed7d = t623;
    *(uint8_t*)0x7fff001fed7c = t624;
    *(uint8_t*)0x7fff001fed7b = t625;
    *(uint8_t*)0x7fff001fed7a = t626;
    *(uint8_t*)0x7fff001fed79 = t627;
    *(uint64_t*)0x7fff001fed78 = v9011;

    // 0x142105f37: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x1;
    *(uint8_t*)0x7fff001febeb = 0x40;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x3d;
    *(uint64_t*)0x7fff001febe8 = v9024;

    // 0x142105f46: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t628;
    *(uint8_t*)0x7fff001fec46 = t629;
    *(uint8_t*)0x7fff001fec45 = t630;
    *(uint8_t*)0x7fff001fec44 = t631;
    *(uint8_t*)0x7fff001fec43 = t632;
    *(uint8_t*)0x7fff001fec42 = t633;
    *(uint8_t*)0x7fff001fec41 = t634;
    *(uint64_t*)0x7fff001fec40 = v9037;

    // 0x142105f55: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t635;
    *(uint8_t*)0x7fff001fec56 = t636;
    *(uint8_t*)0x7fff001fec55 = t637;
    *(uint8_t*)0x7fff001fec54 = t638;
    *(uint8_t*)0x7fff001fec53 = t639;
    *(uint8_t*)0x7fff001fec52 = t640;
    *(uint8_t*)0x7fff001fec51 = t641;
    *(uint64_t*)0x7fff001fec50 = v9050;

    // 0x142105f64: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t642;
    *(uint8_t*)0x7fff001fedae = t643;
    *(uint8_t*)0x7fff001fedad = t644;
    *(uint8_t*)0x7fff001fedac = t645;
    *(uint8_t*)0x7fff001fedab = t646;
    *(uint8_t*)0x7fff001fedaa = t647;
    *(uint8_t*)0x7fff001feda9 = t648;
    *(uint64_t*)0x7fff001feda8 = v9063;

    // 0x142105f73: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t649;
    *(uint8_t*)0x7fff001fec6e = t650;
    *(uint8_t*)0x7fff001fec6d = t651;
    *(uint8_t*)0x7fff001fec6c = t652;
    *(uint8_t*)0x7fff001fec6b = t653;
    *(uint8_t*)0x7fff001fec6a = t654;
    *(uint8_t*)0x7fff001fec69 = t655;
    *(uint64_t*)0x7fff001fec68 = v9076;

    // 0x142105f82: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t656;
    *(uint8_t*)0x7fff001fec2e = t657;
    *(uint8_t*)0x7fff001fec2d = t658;
    *(uint8_t*)0x7fff001fec2c = t659;
    *(uint8_t*)0x7fff001fec2b = t660;
    *(uint8_t*)0x7fff001fec2a = t661;
    *(uint8_t*)0x7fff001fec29 = t662;
    *(uint64_t*)0x7fff001fec28 = v9089;

    // 0x142105f91: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t663;
    *(uint8_t*)0x7fff001fede6 = t664;
    *(uint8_t*)0x7fff001fede5 = t665;
    *(uint8_t*)0x7fff001fede4 = t666;
    *(uint8_t*)0x7fff001fede3 = t667;
    *(uint8_t*)0x7fff001fede2 = t668;
    *(uint8_t*)0x7fff001fede1 = t669;
    *(uint64_t*)0x7fff001fede0 = v9102;

    // 0x142105f9d: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v9115;

    // 0x142105fac: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v9128;

    // 0x142105fbb: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = t670;
    *(uint8_t*)0x7fff001feaa6 = t671;
    *(uint8_t*)0x7fff001feaa5 = t672;
    *(uint8_t*)0x7fff001feaa4 = t673;
    *(uint8_t*)0x7fff001feaa3 = t674;
    *(uint8_t*)0x7fff001feaa2 = t675;
    *(uint8_t*)0x7fff001feaa1 = t676;
    *(uint64_t*)0x7fff001feaa0 = v9141;

    // 0x142105fca: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v9154;

    // 0x142105fd9: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v9167;

    // 0x142106026: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v9235;

    // 0x14210603d: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v8915;

    // 0x142106058: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v8899;

    // 0x14210605c: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xf0;
    *(uint64_t*)0x7fff001fec60 = v8901;

    // 0x142106086: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xf6;
    *(uint8_t*)0x7fff001feda6 = 0x2e;
    *(uint8_t*)0x7fff001feda5 = 0xa6;
    *(uint8_t*)0x7fff001feda4 = 0x5;
    *(uint8_t*)0x7fff001feda3 = 0xec;
    *(uint8_t*)0x7fff001feda2 = 0x9d;
    *(uint8_t*)0x7fff001feda1 = 0xaf;
    *(uint64_t*)0x7fff001feda0 = v8839;

    // 0x1421060d0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9411;

    // 0x1421060e1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t677;
    *(uint8_t*)0x7fff001fedbe = t678;
    *(uint8_t*)0x7fff001fedbd = t679;
    *(uint8_t*)0x7fff001fedbc = t680;
    *(uint8_t*)0x7fff001fedbb = t681;
    *(uint8_t*)0x7fff001fedba = t682;
    *(uint8_t*)0x7fff001fedb9 = t683;
    *(uint64_t*)0x7fff001fedb8 = v9431;

    // 0x1421060f2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t684;
    *(uint8_t*)0x7fff001fedee = t685;
    *(uint8_t*)0x7fff001feded = t686;
    *(uint8_t*)0x7fff001fedec = t687;
    *(uint8_t*)0x7fff001fedeb = t688;
    *(uint8_t*)0x7fff001fedea = t689;
    *(uint8_t*)0x7fff001fede9 = t690;
    *(uint64_t*)0x7fff001fede8 = v9460;

    // 0x142106123: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106129: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106151: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106163: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210616c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421061b8: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9817;

    // 0x1421061ce: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421061d8: mov dword ptr [rbp - 0x228], edi
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x1421061de: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421061f2: mov dword ptr [rbp - 0x220], edi
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x14210621e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106226: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210622e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106245: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x142106294: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210629e: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1421062a1: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421062b4: mov dword ptr [rbp - 0x230], esi
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1421062da: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421062e9: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421062f0: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106307: mov dword ptr [rbp - 0x22c], eax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x14210634a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10508;

    // 0x142106358: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10535;

    // 0x142106362: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v9479;

    // 0x14210636a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10574;

    // 0x142106381: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v10612;

    // 0x142106390: mov dword ptr [rbp - 0x188], esi
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x142106396: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210639c: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421063b2: mov dword ptr [rbp - 0x54], r8d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1421063d2: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10747;

    // 0x1421063e7: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10776;

    // 0x1421063f5: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106407: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210640c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106422: mov dword ptr [rbp - 0x224], eax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x1421064a7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421064b0: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v11051;

    // 0x1421064c7: mov qword ptr [rbp - 0x180], r9
    *(uint64_t*)0x7fff001fecb0 = v10974;

    // 0x1421064f3: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v11012;

    // 0x142106506: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210650f: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v11167;

    // 0x142106552: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210655d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v11259;

    // 0x142106567: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v11272;

    // 0x142106572: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v11292;

    // 0x14210658b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11323;

    // 0x1421065a7: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v11375;

    // 0x1421065bf: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11406;

    // 0x1421065d1: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421065d7: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421065fe: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v11525;

    // 0x142106613: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v11554;

    // 0x142106624: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210662f: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106638: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106675: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v11744;

    // 0x14210668f: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x142106695: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210669a: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421066ae: mov dword ptr [rbp - 0x1b0], r9d
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1421066db: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421066e2: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421066ed: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106704: mov dword ptr [rbp - 0x1a8], eax
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x14210672c: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v12061;

    // 0x142106747: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v9761;

    // 0x142106752: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v9772;

    // 0x14210675f: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142106762: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106768: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210677a: mov dword ptr [rbp - 0xc8], r10d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14210679e: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421067a6: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421067b1: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421067c8: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1421067fb: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v12434;

    // 0x14210681f: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210682f: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106842: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12563;

    // 0x14210686b: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210687a: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106881: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106898: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1421068e6: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v12843;

    // 0x1421068ed: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421068f3: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210690b: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v12906;

    // 0x142106938: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106948: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210694d: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106964: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v13057;

    // 0x1421069b9: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v13152;

    // 0x1421069ca: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v13174;

    // 0x1421069db: mov qword ptr [rbp - 0x140], r13
    *(uint64_t*)0x7fff001fecf0 = v9490;

    // 0x1421069e6: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13222;

    // 0x142106a05: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106a0f: mov qword ptr [rbp - 0x338], r10
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v13278;

    // 0x142106a16: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106a2a: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v13332;

    // 0x142106a31: mov qword ptr [rbp - 0x200], r12
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v8763;

    // 0x142106a5c: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v13403;

    // 0x142106a6b: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v13428;

    // 0x142106a79: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106a84: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106a8d: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106aa9: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v13543;

    // 0x142106b02: mov qword ptr [rbp - 0x370], r9
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v13648;

    // 0x142106b09: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b0f: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b2e: mov qword ptr [rbp - 0x368], r9
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v13715;

    // 0x142106b50: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b56: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b60: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b7f: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v13850;

    // 0x142106bd9: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106be4: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13962;

    // 0x142106beb: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106c0a: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v14020;

    // 0x142106c2c: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106c32: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106c3c: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106c5b: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14153;

    // 0x142106ce9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106cf2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v14323;

    // 0x142106d03: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v14244;

    // 0x142106d30: mov qword ptr [rbp - 0x148], rbx
    *(uint64_t*)0x7fff001fece8 = v14304;

    // 0x142106d46: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106d4f: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v14444;

    // 0x142106d8f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106d9a: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v14529;

    // 0x142106da4: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v14542;

    // 0x142106dae: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v14560;

    // 0x142106de7: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ded: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e1a: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e21: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e2d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e73: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14896;

    // 0x142106e7b: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x142106e81: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e86: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ea0: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x142106ebf: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ec4: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ed2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ef2: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x142106f1e: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v15183;

    // 0x142106f4f: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142106f53: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106f59: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106f7a: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v15332;

    // 0x142106f95: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106fa7: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106fac: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106fca: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142106fe8: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v15518;

    // 0x142107012: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14210702d: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142107042: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107049: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107068: mov dword ptr [rbp - 0xd0], r14d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142107080: mov dword ptr [rbp - 0x120], edx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x142107093: mov dword ptr [rbp - 0x118], edx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1421070a0: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421070b0: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421070b5: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421070d4: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142107129: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16001;

    // 0x142107130: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107135: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210715a: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16073;

    // 0x14210717b: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107181: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210718f: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421071bb: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v16228;

    // 0x142107202: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14210721b: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x142107234: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210723d: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v16406;

    // 0x142107244: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107268: mov qword ptr [rbp - 0x2a0], r14
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v16469;

    // 0x142107280: mov dword ptr [rbp - 0x108], edx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x142107295: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421072a4: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421072ae: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421072d4: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v16656;

    // 0x14210730a: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v16733;

    // 0x142107311: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107317: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107341: mov qword ptr [rbp - 0x310], r15
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v16809;

    // 0x14210735c: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107362: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210736f: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210739d: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v16957;

    // 0x1421073d8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v17036;

    // 0x1421073df: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421073e5: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210740a: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17110;

    // 0x14210741b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210742f: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107438: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107467: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17260;

    // 0x1421074e2: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421074eb: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v17417;

    // 0x1421074fc: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v17291;

    // 0x142107525: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v17398;

    // 0x142107535: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210753e: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v17529;

    // 0x142107584: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210758f: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v17623;

    // 0x142107599: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v17636;

    // 0x1421075cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v17686;

    // 0x1421075e0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t691;
    *(uint8_t*)0x7fff001fee06 = t692;
    *(uint8_t*)0x7fff001fee05 = t693;
    *(uint8_t*)0x7fff001fee04 = t694;
    *(uint8_t*)0x7fff001fee03 = t695;
    *(uint8_t*)0x7fff001fee02 = t696;
    *(uint8_t*)0x7fff001fee01 = t697;
    *(uint64_t*)0x7fff001fee00 = v17734;

    // 0x142107623: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v17798;

    // 0x142107633: mov ecx, edx
    *(bytes<0>*)<sym> = t698;

    // 0x142107635: and ecx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x142107637: lea r9d, [rdx + 8]
    *(bytes<0>*)<sym> = t700;

    // 0x14210763b: and r9d, esi
    *(bytes<0>*)<sym> = t701;

    // 0x142107648: mov r14d, r8d
    *(bytes<0>*)<sym> = t702;

    // 0x14210764b: and r14d, esi
    *(bytes<0>*)<sym> = t703;

    // 0x142107653: cmp r9d, ecx
    *(bytes<0>*)<sym> = t704;

    // 0x142107656: adc r8d, 0
    *(bytes<0>*)<sym> = t705;

    // 0x142107664: and ecx, edx
    *(bytes<0>*)<sym> = t706;

    // 0x14210766d: cmp ecx, r14d
    *(bytes<0>*)<sym> = t707;

    // 0x142107674: movzx ecx, r8b
    *(bytes<0>*)<sym> = t708;
    *(bytes<0>*)<sym> = t709;

    // 0x1421076b5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x14644c2c69762ea6;

    // 0x1421076bb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v18013;

    // 0x1421076d9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v18039;

    // 0x142107759: cmp rax, rcx
    *(bytes<0>*)<sym> = t710;

    // 0x142107760: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t711;
    *(uint8_t*)0x7fff001fee2f = t711;

    // 0x142107793: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t712;
    *(uint8_t*)0x7fff001fede6 = t713;
    *(uint8_t*)0x7fff001fede5 = t714;
    *(uint8_t*)0x7fff001fede4 = t715;
    *(uint8_t*)0x7fff001fede3 = t716;
    *(uint8_t*)0x7fff001fede2 = t717;
    *(uint8_t*)0x7fff001fede1 = t718;
    *(uint64_t*)0x7fff001fede0 = v18165;

    // 0x1421077a1: cmp r8, rax
    *(bytes<0>*)<sym> = t719;

    // 0x1421077a8: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t720;
    *(uint8_t*)0x7fff001fee2e = t720;

    // 0x1421077d5: mov eax, r13d
    *(bytes<0>*)<sym> = t721;

    // 0x1421077e8: cmp r8, rcx
    *(bytes<0>*)<sym> = t722;

    // 0x1421077fd: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v18368;

    // 0x14210780c: mov dword ptr [rbp - 0x218], ecx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = t723;
    *(uint32_t*)0x7fff001fec18 = t724;

    // 0x142107812: movzx r15d, al
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x142107816: and r15d, ecx
    *(bytes<0>*)<sym> = t727;

    // 0x14210781d: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t728;
    *(uint8_t*)0x7fff001fee06 = t729;
    *(uint8_t*)0x7fff001fee05 = t730;
    *(uint8_t*)0x7fff001fee04 = t731;
    *(uint8_t*)0x7fff001fee03 = t732;
    *(uint8_t*)0x7fff001fee02 = t733;
    *(uint8_t*)0x7fff001fee01 = t734;
    *(uint64_t*)0x7fff001fee00 = v18397;

    // 0x14210786c: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = t735;
    *(uint8_t*)0x7fff001feb66 = t736;
    *(uint8_t*)0x7fff001feb65 = t737;
    *(uint8_t*)0x7fff001feb64 = t738;
    *(uint8_t*)0x7fff001feb63 = t739;
    *(uint8_t*)0x7fff001feb62 = t740;
    *(uint8_t*)0x7fff001feb61 = t741;
    *(uint64_t*)0x7fff001feb60 = v18494;

    // 0x1421078a1: mov qword ptr [rbp - 0x2d8], r10
    *(uint8_t*)0x7fff001feb5f = t742;
    *(uint8_t*)0x7fff001feb5e = t743;
    *(uint8_t*)0x7fff001feb5d = t744;
    *(uint8_t*)0x7fff001feb5c = t745;
    *(uint8_t*)0x7fff001feb5b = t746;
    *(uint8_t*)0x7fff001feb5a = t747;
    *(uint8_t*)0x7fff001feb59 = t748;
    *(uint64_t*)0x7fff001feb58 = v18550;

    // 0x1421078b5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xeb;
    *(uint64_t*)0x7fff001fed38 = v18581;

    // 0x14210791f: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = t749;
    *(uint8_t*)0x7fff001feb46 = t750;
    *(uint8_t*)0x7fff001feb45 = t751;
    *(uint8_t*)0x7fff001feb44 = t752;
    *(uint8_t*)0x7fff001feb43 = t753;
    *(uint8_t*)0x7fff001feb42 = t754;
    *(uint8_t*)0x7fff001feb41 = t755;
    *(uint64_t*)0x7fff001feb40 = v18719;

    // 0x142107961: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t756;
    *(uint8_t*)0x7fff001feb4e = t757;
    *(uint8_t*)0x7fff001feb4d = t758;
    *(uint8_t*)0x7fff001feb4c = t759;
    *(uint8_t*)0x7fff001feb4b = t760;
    *(uint8_t*)0x7fff001feb4a = t761;
    *(uint8_t*)0x7fff001feb49 = t762;
    *(uint64_t*)0x7fff001feb48 = v18789;

    // 0x142107b26: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xe3;
    *(uint8_t*)0x7fff001fecf6 = 0x6b;
    *(uint8_t*)0x7fff001fecf5 = 0xb6;
    *(uint8_t*)0x7fff001fecf4 = 0xd2;
    *(uint8_t*)0x7fff001fecf3 = 0x46;
    *(uint8_t*)0x7fff001fecf2 = 0x2b;
    *(uint8_t*)0x7fff001fecf1 = 0x14;
    *(uint64_t*)0x7fff001fecf0 = v19298;

    // 0x142107b34: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t763;
    *(uint8_t*)0x7fff001fed9e = t764;
    *(uint8_t*)0x7fff001fed9d = t765;
    *(uint8_t*)0x7fff001fed9c = t766;
    *(uint8_t*)0x7fff001fed9b = t767;
    *(uint8_t*)0x7fff001fed9a = t768;
    *(uint8_t*)0x7fff001fed99 = t769;
    *(uint64_t*)0x7fff001fed98 = v19321;

    // 0x142107b4e: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19164;

    // 0x142107b81: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e1741c7fc9572de;

    // 0x142107b91: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19435;

    // 0x142107ce3: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19828;

    // 0x142107d0a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v19884;

    // 0x142107d3a: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t770;
    *(uint8_t*)0x7fff001fecde = t771;
    *(uint8_t*)0x7fff001fecdd = t772;
    *(uint8_t*)0x7fff001fecdc = t773;
    *(uint8_t*)0x7fff001fecdb = t774;
    *(uint8_t*)0x7fff001fecda = t775;
    *(uint8_t*)0x7fff001fecd9 = t776;
    *(uint64_t*)0x7fff001fecd8 = v19946;

    // 0x142107d5a: mov eax, edx
    *(bytes<0>*)<sym> = t777;

    // 0x142107d5c: and eax, r12d
    *(bytes<0>*)<sym> = t778;

    // 0x142107d5f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t779;
    *(uint8_t*)0x7fff001fed7e = t780;
    *(uint8_t*)0x7fff001fed7d = t781;
    *(uint8_t*)0x7fff001fed7c = t782;
    *(uint8_t*)0x7fff001fed7b = t783;
    *(uint8_t*)0x7fff001fed7a = t784;
    *(uint8_t*)0x7fff001fed79 = t785;
    *(uint64_t*)0x7fff001fed78 = v20004;

    // 0x142107d6e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t786;
    *(uint8_t*)0x7fff001fedbe = t787;
    *(uint8_t*)0x7fff001fedbd = t788;
    *(uint8_t*)0x7fff001fedbc = t789;
    *(uint8_t*)0x7fff001fedbb = t790;
    *(uint8_t*)0x7fff001fedba = t791;
    *(uint8_t*)0x7fff001fedb9 = t792;
    *(uint64_t*)0x7fff001fedb8 = v20026;

    // 0x142107df2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20172;

    // 0x142107e09: cmp r15, rcx
    *(bytes<0>*)<sym> = t793;

    // 0x142107e10: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = t794;
    *(uint32_t*)0x7fff001fec1c = t795;

    // 0x142107e52: cmp r15, rcx
    *(bytes<0>*)<sym> = t796;

    // 0x142107e59: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v20297;

    // 0x142107e89: mov edx, esi
    *(bytes<0>*)<sym> = t795;

    // 0x142107ea3: cmp r15, rcx
    *(bytes<0>*)<sym> = t797;

    // 0x142107ed5: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = t798;
    *(uint8_t*)0x7fff001fece6 = t799;
    *(uint8_t*)0x7fff001fece5 = t800;
    *(uint8_t*)0x7fff001fece4 = t801;
    *(uint8_t*)0x7fff001fece3 = t802;
    *(uint8_t*)0x7fff001fece2 = t803;
    *(uint8_t*)0x7fff001fece1 = t804;
    *(uint64_t*)0x7fff001fece0 = v20455;

    // 0x142107f2f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t805;
    *(uint8_t*)0x7fff001fecee = t806;
    *(uint8_t*)0x7fff001feced = t807;
    *(uint8_t*)0x7fff001fecec = t808;
    *(uint8_t*)0x7fff001feceb = t809;
    *(uint8_t*)0x7fff001fecea = t810;
    *(uint8_t*)0x7fff001fece9 = t811;
    *(uint64_t*)0x7fff001fece8 = v20576;

    // 0x142107f45: movzx eax, dl
    *(bytes<0>*)<sym> = t812;
    *(bytes<0>*)<sym> = t813;

    // 0x142107f48: and eax, ebx
    *(bytes<0>*)<sym> = t814;

    // 0x142107f51: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t815;
    *(uint8_t*)0x7fff001fede6 = t816;
    *(uint8_t*)0x7fff001fede5 = t817;
    *(uint8_t*)0x7fff001fede4 = t818;
    *(uint8_t*)0x7fff001fede3 = t819;
    *(uint8_t*)0x7fff001fede2 = t820;
    *(uint8_t*)0x7fff001fede1 = t821;
    *(uint64_t*)0x7fff001fede0 = v20633;

    // 0x142107f8d: and eax, esi
    *(bytes<0>*)<sym> = t822;

    // 0x142107f96: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t823;
    *(uint8_t*)0x7fff001fee06 = t824;
    *(uint8_t*)0x7fff001fee05 = t825;
    *(uint8_t*)0x7fff001fee04 = t826;
    *(uint8_t*)0x7fff001fee03 = t827;
    *(uint8_t*)0x7fff001fee02 = t828;
    *(uint8_t*)0x7fff001fee01 = t829;
    *(uint64_t*)0x7fff001fee00 = v20736;

    // 0x142107f9d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t830;
    *(uint8_t*)0x7fff001fedbe = t831;
    *(uint8_t*)0x7fff001fedbd = t832;
    *(uint8_t*)0x7fff001fedbc = t833;
    *(uint8_t*)0x7fff001fedbb = t834;
    *(uint8_t*)0x7fff001fedba = t835;
    *(uint8_t*)0x7fff001fedb9 = t836;
    *(uint64_t*)0x7fff001fedb8 = v20760;

    // 0x142107fb9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t837;
    *(uint8_t*)0x7fff001fed2e = t838;
    *(uint8_t*)0x7fff001fed2d = t839;
    *(uint8_t*)0x7fff001fed2c = t840;
    *(uint8_t*)0x7fff001fed2b = t841;
    *(uint8_t*)0x7fff001fed2a = t842;
    *(uint8_t*)0x7fff001fed29 = t843;
    *(uint64_t*)0x7fff001fed28 = v20797;

    // 0x142108042: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t844;
    *(uint8_t*)0x7fff001fed86 = t845;
    *(uint8_t*)0x7fff001fed85 = t846;
    *(uint8_t*)0x7fff001fed84 = t847;
    *(uint8_t*)0x7fff001fed83 = t848;
    *(uint8_t*)0x7fff001fed82 = t849;
    *(uint8_t*)0x7fff001fed81 = t850;
    *(uint64_t*)0x7fff001fed80 = v20949;

    // 0x142108099: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v20911;

    // 0x142108126: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t851;
    *(uint8_t*)0x7fff001fec5e = t852;
    *(uint8_t*)0x7fff001fec5d = t853;
    *(uint8_t*)0x7fff001fec5c = t854;
    *(uint8_t*)0x7fff001fec5b = t855;
    *(uint8_t*)0x7fff001fec5a = t856;
    *(uint8_t*)0x7fff001fec59 = t857;
    *(uint64_t*)0x7fff001fec58 = v21215;

    // 0x142108459: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v22205;

    // 0x1421084dc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22351;

    // 0x142108505: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v22387;

    // 0x14210851e: or eax, r13d
    *(bytes<0>*)<sym> = t858;

    // 0x142108521: and eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t859;

    // 0x142108524: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t860;
    *(uint8_t*)0x7fff001fee1e = t861;
    *(uint8_t*)0x7fff001fee1d = t862;
    *(uint8_t*)0x7fff001fee1c = t863;
    *(uint8_t*)0x7fff001fee1b = t864;
    *(uint8_t*)0x7fff001fee1a = t865;
    *(uint8_t*)0x7fff001fee19 = t866;
    *(uint64_t*)0x7fff001fee18 = v22440;

    // 0x142108573: mov eax, dword ptr [rbp - 0x218]
    *(bytes<0>*)<sym> = t724;

    // 0x14210857f: movzx eax, al
    *(bytes<0>*)<sym> = t867;
    *(bytes<0>*)<sym> = t868;

    // 0x142108582: or eax, r13d
    *(bytes<0>*)<sym> = t869;

    // 0x142108589: and eax, esi
    *(bytes<0>*)<sym> = t870;

    // 0x14210858b: mov r13d, dword ptr [rbp - 0x214]
    *(bytes<0>*)<sym> = t795;

    // 0x142108592: and r13d, esi
    *(bytes<0>*)<sym> = t871;

    // 0x142108599: and r12d, ebx
    *(bytes<0>*)<sym> = t872;

    // 0x14210859c: and r12d, r13d
    *(bytes<0>*)<sym> = t873;

    // 0x14210859f: or r12d, eax
    *(bytes<0>*)<sym> = t874;

    // 0x1421085e5: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t875;
    *(uint8_t*)0x7fff001fee26 = t876;
    *(uint8_t*)0x7fff001fee25 = t877;
    *(uint8_t*)0x7fff001fee24 = t878;
    *(uint8_t*)0x7fff001fee23 = t879;
    *(uint8_t*)0x7fff001fee22 = t880;
    *(uint8_t*)0x7fff001fee21 = t881;
    *(uint64_t*)0x7fff001fee20 = v22604;

    // 0x142108603: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t882;
    *(uint8_t*)0x7fff001fedb6 = t883;
    *(uint8_t*)0x7fff001fedb5 = t884;
    *(uint8_t*)0x7fff001fedb4 = t885;
    *(uint8_t*)0x7fff001fedb3 = t886;
    *(uint8_t*)0x7fff001fedb2 = t887;
    *(uint8_t*)0x7fff001fedb1 = t888;
    *(uint64_t*)0x7fff001fedb0 = v22749;

    // 0x14210860a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t889;
    *(uint8_t*)0x7fff001fedee = t890;
    *(uint8_t*)0x7fff001feded = t891;
    *(uint8_t*)0x7fff001fedec = t892;
    *(uint8_t*)0x7fff001fedeb = t893;
    *(uint8_t*)0x7fff001fedea = t894;
    *(uint8_t*)0x7fff001fede9 = t895;
    *(uint64_t*)0x7fff001fede8 = v22768;

    // 0x142108648: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t896;
    *(uint8_t*)0x7fff001fec4e = t897;
    *(uint8_t*)0x7fff001fec4d = t898;
    *(uint8_t*)0x7fff001fec4c = t899;
    *(uint8_t*)0x7fff001fec4b = t900;
    *(uint8_t*)0x7fff001fec4a = t901;
    *(uint8_t*)0x7fff001fec49 = t902;
    *(uint64_t*)0x7fff001fec48 = v22821;

    // 0x142108685: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t903;
    *(uint8_t*)0x7fff001fedfe = t904;
    *(uint8_t*)0x7fff001fedfd = t905;
    *(uint8_t*)0x7fff001fedfc = t906;
    *(uint8_t*)0x7fff001fedfb = t907;
    *(uint8_t*)0x7fff001fedfa = t908;
    *(uint8_t*)0x7fff001fedf9 = t909;
    *(uint64_t*)0x7fff001fedf8 = v22902;

    // 0x14210870d: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t910;
    *(uint8_t*)0x7fff001fec46 = t911;
    *(uint8_t*)0x7fff001fec45 = t912;
    *(uint8_t*)0x7fff001fec44 = t913;
    *(uint8_t*)0x7fff001fec43 = t914;
    *(uint8_t*)0x7fff001fec42 = t915;
    *(uint8_t*)0x7fff001fec41 = t916;
    *(uint64_t*)0x7fff001fec40 = v23055;

    // 0x142108804: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v23351;

    // 0x14210894d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23747;
```
