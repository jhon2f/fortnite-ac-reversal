# Devirtualized pseudocode — chain driver_14045b02e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045b02e` |
| seed | `0xaf74a94334b9145f` |
| insns_emulated | `4000` |
| expected_insns | `1124` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1066 |
| raw mem_writes | 6862 |
| stmts after lifting | 7928 |
| constant-only writes before fold | 6921 |
| constant-only writes after fold  | 6921 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 6326 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15fe
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t4 = (v4234 - v4226)
    t5 = (v4236 - v4222)
    t6 = (v4252 + v4244)
    t7 = (v4272 + v4324)
    t8 = (v5384 ^ v5380)
    t9 = (v5386 * v5380)
   t10 = (v5397 >> 0x3c)
   t11 = (v5406 >> 0x20)
   t12 = (v5408 >> (zext<64>(extract<7:0>(v5399)) & 0x3f))
   t13 = (v5424 ^ v5422)
   t14 = (v5426 * v5422)
   t15 = (v5437 >> 0x3c)
   t16 = (v5446 >> 0x20)
   t17 = (v5448 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
   t18 = (v5415 ^ v5393)
   t19 = (v5462 * v5380)
   t20 = (v5455 ^ v5433)
   t21 = (v5473 * v5422)
   t22 = (v5480 ^ v5469)
   t23 = (v5491 ^ v5484)
   t24 = (v5504 ^ v5500)
   t25 = (v5506 * v5500)
   t26 = (v5517 >> 0x3c)
   t27 = (v5526 >> 0x20)
   t28 = (v5528 >> (zext<64>(extract<7:0>(v5519)) & 0x3f))
   t29 = (v5535 ^ v5513)
   t30 = (v5542 * v5500)
   t31 = (v5549 ^ v5469)
   t32 = (v5560 ^ v5553)
   t33 = (v5562 | v5493)
   t34 = concat(0x900f40, ((v5604 == 1) ? 0x1 : 0x0))
   t35 = concat(0x900f40, (((v5604 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v5617 ^ v5615)
   t37 = (v5619 * v5615)
   t38 = (v5630 >> 0x3c)
   t39 = (v5639 >> 0x20)
   t40 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t41 = (v5648 ^ v5626)
   t42 = (v5655 * v5615)
   t43 = (v5662 ^ v5469)
   t44 = concat(0x0, ((v5681 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v5688)
   t46 = zext<?>(v5691)
   t47 = (v5703 ^ v5701)
   t48 = (v5705 * v5701)
   t49 = (v5716 >> 0x3c)
   t50 = (v5725 >> 0x20)
   t51 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
   t52 = (v5734 ^ v5712)
   t53 = (v5741 * v5701)
   t54 = (v5748 ^ v5469)
   t55 = (v5752 - v4814)
   t56 = (v5759 - v5063)
   t57 = (v5783 - v5595)
   t58 = (v5799 + v5791)
   t59 = (v5801 * v5699)
   t60 = (v5835 + v5843)
   t61 = (v5868 * v5870)
   t62 = (v5878 * v5876)
   t63 = (v5884 * v5870)
   t64 = (v5872 + v5935)
   t65 = (v5891 - v5935)
   t66 = (v5880 - v5935)
   t67 = (v5939 + v6021)
   t68 = (v5947 - v6021)
   t69 = (v6005 - v6017)
   t70 = (v5955 + v3468)
   t71 = (v6071 - v6017)
   t72 = (v6111 + v6131)
   t73 = (v6121 - v6131)
   t74 = (v6143 * v5847)
   t75 = (v6153 + v6135)
   t76 = (v6187 - v6185)
   t77 = concat(extract<63:8>(v6131), 0x0)
   t78 = (v6242 - v6185)
   t79 = (v6244 + v6235)
   t80 = (v6252 - v6318)
   t81 = (v6330 + v6322)
   t82 = (v6340 + v6318)
   t83 = (v6352 + v6344)
   t84 = -(v6344)
   t85 = (v6362 * v6151)
   t86 = (v6370 + v6354)
   t87 = (v6505 | v6129)
   t88 = (v6514 * v6507)
   t89 = (v6522 + v6497)
   t90 = (v6545 - v6538)
   t91 = (v6555 + v6547)
   t92 = (v6557 * v6640)
   t93 = (v6605 + v6658)
   t94 = (v6706 | v6526)
   t95 = (v6720 * v6713)
   t96 = (v6726 + v6722)
   t97 = (v6728 * v2792)
   t98 = (v6766 & v6776)
   t99 = (v6794 >> 0x23)
  t100 = zext<?>(v6814)
  t101 = zext<?>(v6830)
  t102 = zext<?>(v6854)
  t103 = (v6855 << 0x23)
  t104 = (v6877 - v6870)
  t105 = zext<?>(v6918)
  t106 = zext<?>(v6926)
  t107 = zext<?>(v6983)
  t108 = (v7016 >> 0x17)
  t109 = zext<?>(v7025)
  t110 = zext<?>(v7028)
  t111 = concat(0x0, (((~(v7045) & ~(v7049)) == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v7070)
  t114 = zext<?>(v7081)
  t115 = zext<?>(v7089)
  t116 = zext<?>(v7098)
  t117 = zext<?>(v7107)
  t118 = (v7099 << 0x17)
  t119 = (v6755 >> 0x2e)
  t120 = zext<?>(v7145)
  t121 = concat(0x0, (((~(v7162) & ~(v7166)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v7170)
  t123 = concat(0x0, ((v7191 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v7195)
  t125 = zext<?>(v7203)
  t126 = concat(0x0, (((~(v7220) & ~(v7224)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v7308)
  t128 = zext<?>(v7317)
  t129 = concat(0x0, ((v7338 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v7342)
  t131 = zext<?>(v7350)
  t132 = zext<?>(v7358)
  t133 = zext<?>(v7367)
  t134 = zext<?>(v7376)
  t135 = zext<?>(v7385)
  t136 = (v7394 & v7122)
  t137 = (v7386 << 0x2e)
  t138 = (v7396 - v7412)
  t139 = (v7414 + v7403)
  t140 = (v7438 - v7432)
  t141 = (v7422 - v7432)
  t142 = (v7478 - v6870)
  t143 = (v7502 - v7432)
  t144 = (v7518 + v7526)
  t145 = (v7432 + v7412)
  t146 = (v7546 - v7580)
  t147 = (v7570 + v7580)
  t148 = (v7584 * v7600)
  t149 = (v7592 + v7602)
  t150 = (v7751 * v6640)
  t151 = (v7819 & 0xffffffffffffff00)
  t152 = (v7828 | v7821)
  t153 = (v7837 * v7830)
  t154 = (v7883 * v7830)
  t155 = (v7973 | v7821)
  t156 = (v7975 + v7885)
  t157 = (v7839 + v7990)
  t158 = (v7885 - v7990)
  t159 = (v8010 + v8002)
  t160 = (v7786 + v8002)
  t161 = (v8044 + v8036)
  t162 = (v8054 + v8074)
  t163 = (v8062 - v8074)
  t164 = (v8046 - v8074)
  t165 = (v8148 * v6526)
  t166 = (v8156 + v8140)
  t167 = (v8181 - v8179)
  t168 = (v7795 - v8179)
  t169 = (v8195 - v8191)
  t170 = (v8211 + v8203)
  t171 = (v8221 + v8191)
  t172 = (v8179 + v8225)
  t173 = -(v8225)
  t174 = (v8241 * v8249)
  t175 = (v8251 + v8233)
  t176 = (v8443 * v8249)
  t177 = (v8487 + v8451)
  t178 = (v8495 + v5849)
  t179 = (v8511 + v8503)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2057)
  t237 = extract<55:48>(v2057)
  t238 = extract<47:40>(v2057)
  t239 = extract<39:32>(v2057)
  t240 = extract<31:24>(v2057)
  t241 = extract<23:16>(v2057)
  t242 = extract<15:8>(v2057)
  t243 = extract<63:56>(v2403)
  t244 = extract<55:48>(v2403)
  t245 = extract<47:40>(v2403)
  t246 = extract<39:32>(v2403)
  t247 = extract<31:24>(v2403)
  t248 = extract<23:16>(v2403)
  t249 = extract<15:8>(v2403)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v3390)
  t265 = extract<55:48>(v3390)
  t266 = extract<47:40>(v3390)
  t267 = extract<39:32>(v3390)
  t268 = extract<31:24>(v3390)
  t269 = extract<23:16>(v3390)
  t270 = extract<15:8>(v3390)
  t271 = extract<63:56>(v3403)
  t272 = extract<55:48>(v3403)
  t273 = extract<47:40>(v3403)
  t274 = extract<39:32>(v3403)
  t275 = extract<31:24>(v3403)
  t276 = extract<23:16>(v3403)
  t277 = extract<15:8>(v3403)
  t278 = extract<63:56>(v3429)
  t279 = extract<55:48>(v3429)
  t280 = extract<47:40>(v3429)
  t281 = extract<39:32>(v3429)
  t282 = extract<31:24>(v3429)
  t283 = extract<23:16>(v3429)
  t284 = extract<15:8>(v3429)
  t285 = extract<63:56>(v3442)
  t286 = extract<55:48>(v3442)
  t287 = extract<47:40>(v3442)
  t288 = extract<39:32>(v3442)
  t289 = extract<31:24>(v3442)
  t290 = extract<23:16>(v3442)
  t291 = extract<15:8>(v3442)
  t292 = extract<63:56>(v3455)
  t293 = extract<55:48>(v3455)
  t294 = extract<47:40>(v3455)
  t295 = extract<39:32>(v3455)
  t296 = extract<31:24>(v3455)
  t297 = extract<23:16>(v3455)
  t298 = extract<15:8>(v3455)
  t299 = extract<63:56>(v3468)
  t300 = extract<55:48>(v3468)
  t301 = extract<47:40>(v3468)
  t302 = extract<39:32>(v3468)
  t303 = extract<31:24>(v3468)
  t304 = extract<23:16>(v3468)
  t305 = extract<15:8>(v3468)
  t306 = extract<63:56>(v3481)
  t307 = extract<55:48>(v3481)
  t308 = extract<47:40>(v3481)
  t309 = extract<39:32>(v3481)
  t310 = extract<31:24>(v3481)
  t311 = extract<23:16>(v3481)
  t312 = extract<15:8>(v3481)
  t313 = extract<63:56>(v3494)
  t314 = extract<55:48>(v3494)
  t315 = extract<47:40>(v3494)
  t316 = extract<39:32>(v3494)
  t317 = extract<31:24>(v3494)
  t318 = extract<23:16>(v3494)
  t319 = extract<15:8>(v3494)
  t320 = extract<63:56>(v3507)
  t321 = extract<55:48>(v3507)
  t322 = extract<47:40>(v3507)
  t323 = extract<39:32>(v3507)
  t324 = extract<31:24>(v3507)
  t325 = extract<23:16>(v3507)
  t326 = extract<15:8>(v3507)
  t327 = extract<63:56>(v4328)
  t328 = extract<55:48>(v4328)
  t329 = extract<47:40>(v4328)
  t330 = extract<39:32>(v4328)
  t331 = extract<31:24>(v4328)
  t332 = extract<23:16>(v4328)
  t333 = extract<15:8>(v4328)
  t334 = (v5666 - v5673)
  t335 = (((v5604 == 1) ? 0x1 : 0x0) & 0x1)
  t336 = zext<?>(v5687)
  t337 = (extract<31:0>(v5685) & v5688)
  t338 = extract<63:56>(v5849)
  t339 = extract<55:48>(v5849)
  t340 = extract<47:40>(v5849)
  t341 = extract<39:32>(v5849)
  t342 = extract<31:24>(v5849)
  t343 = extract<23:16>(v5849)
  t344 = extract<15:8>(v5849)
  t345 = extract<63:56>(v6157)
  t346 = extract<55:48>(v6157)
  t347 = extract<47:40>(v6157)
  t348 = extract<39:32>(v6157)
  t349 = extract<31:24>(v6157)
  t350 = extract<23:16>(v6157)
  t351 = extract<15:8>(v6157)
  t352 = extract<63:56>(v6151)
  t353 = extract<55:48>(v6151)
  t354 = extract<47:40>(v6151)
  t355 = extract<39:32>(v6151)
  t356 = extract<31:24>(v5691)
  t357 = extract<23:16>(v5691)
  t358 = extract<15:8>(v5691)
  t359 = extract<63:56>(v6385)
  t360 = extract<55:48>(v6385)
  t361 = extract<47:40>(v6385)
  t362 = extract<39:32>(v6385)
  t363 = extract<31:24>(v6385)
  t364 = extract<23:16>(v6385)
  t365 = extract<15:8>(v6385)
  t366 = extract<63:56>(v6526)
  t367 = extract<55:48>(v6526)
  t368 = extract<47:40>(v6526)
  t369 = extract<39:32>(v6526)
  t370 = extract<31:24>(v6526)
  t371 = extract<23:16>(v6526)
  t372 = extract<15:8>(v6526)
  t373 = extract<63:56>(v6640)
  t374 = extract<55:48>(v6640)
  t375 = extract<47:40>(v6640)
  t376 = extract<39:32>(v6640)
  t377 = extract<31:24>(v6640)
  t378 = extract<23:16>(v6640)
  t379 = extract<15:8>(v6640)
  t380 = extract<63:56>(v6662)
  t381 = extract<55:48>(v6662)
  t382 = extract<47:40>(v6662)
  t383 = extract<39:32>(v6662)
  t384 = extract<31:24>(v6662)
  t385 = extract<23:16>(v6662)
  t386 = extract<15:8>(v6662)
  t387 = extract<63:56>(v6736)
  t388 = extract<55:48>(v6736)
  t389 = extract<47:40>(v6736)
  t390 = extract<39:32>(v6736)
  t391 = extract<31:24>(v6736)
  t392 = extract<23:16>(v6736)
  t393 = extract<15:8>(v6736)
  t394 = extract<31:0>(v6796)
  t395 = (extract<31:0>(v6796) + zext<?>(v6824))
  t396 = (v6830 - (v6814 + zext<?>(v6848)))
  t397 = extract<63:56>(v6879)
  t398 = extract<55:48>(v6879)
  t399 = extract<47:40>(v6879)
  t400 = extract<39:32>(v6879)
  t401 = extract<31:24>(v6879)
  t402 = extract<23:16>(v6879)
  t403 = extract<15:8>(v6879)
  t404 = extract<31:0>(v6755)
  t405 = (v6926 & 0x7fffff)
  t406 = extract<31:0>(v7018)
  t407 = -(v6983)
  t408 = (v7025 + extract<31:0>(v7051))
  t409 = (v7070 & 0x7fffff)
  t410 = (v7070 - v7028)
  t411 = (v7089 - extract<31:0>(v7068))
  t412 = (0x7fffff & v7098)
  t413 = extract<31:0>(v7136)
  t414 = -(v7081)
  t415 = (extract<31:0>(v7018) + extract<31:0>(v7051))
  t416 = (v7170 & 0x7fffff)
  t417 = (extract<31:0>(v7193) & extract<31:0>(v7051))
  t418 = (v7195 | extract<31:0>(v7168))
  t419 = (v7107 - v7081)
  t420 = extract<63:56>(v7228)
  t421 = extract<55:48>(v7228)
  t422 = extract<47:40>(v7228)
  t423 = extract<39:32>(v7228)
  t424 = extract<31:24>(v7228)
  t425 = extract<23:16>(v7228)
  t426 = extract<15:8>(v7228)
  t427 = extract<63:56>(v7241)
  t428 = extract<55:48>(v7241)
  t429 = extract<47:40>(v7241)
  t430 = extract<39:32>(v7241)
  t431 = extract<31:24>(v7241)
  t432 = extract<23:16>(v7241)
  t433 = extract<15:8>(v7241)
  t434 = extract<63:56>(v7254)
  t435 = extract<55:48>(v7254)
  t436 = extract<47:40>(v7254)
  t437 = extract<39:32>(v7254)
  t438 = extract<31:24>(v7254)
  t439 = extract<23:16>(v7254)
  t440 = extract<15:8>(v7254)
  t441 = extract<63:56>(v6528)
  t442 = extract<55:48>(v6528)
  t443 = extract<47:40>(v6528)
  t444 = extract<39:32>(v6528)
  t445 = extract<31:24>(v6528)
  t446 = extract<23:16>(v6528)
  t447 = extract<15:8>(v6528)
  t448 = extract<63:56>(v7278)
  t449 = extract<55:48>(v7278)
  t450 = extract<47:40>(v7278)
  t451 = extract<39:32>(v7278)
  t452 = extract<31:24>(v7278)
  t453 = extract<23:16>(v7278)
  t454 = extract<15:8>(v7278)
  t455 = extract<63:56>(v7291)
  t456 = extract<55:48>(v7291)
  t457 = extract<47:40>(v7291)
  t458 = extract<39:32>(v7291)
  t459 = extract<31:24>(v7291)
  t460 = extract<23:16>(v7291)
  t461 = extract<15:8>(v7291)
  t462 = (v7028 + extract<31:0>(v7068))
  t463 = -(v7308)
  t464 = (v7317 & 0x7fffff)
  t465 = (extract<31:0>(v7340) & extract<31:0>(v7068))
  t466 = (v7342 | extract<31:0>(v7306))
  t467 = (v7350 + v7145)
  t468 = (v7367 + v7203)
  t469 = (v7376 - v7358)
  t470 = extract<63:56>(v7606)
  t471 = extract<55:48>(v7606)
  t472 = extract<47:40>(v7606)
  t473 = extract<39:32>(v7606)
  t474 = extract<31:24>(v7606)
  t475 = extract<23:16>(v7606)
  t476 = extract<15:8>(v7606)
  t477 = extract<63:56>(v7763)
  t478 = extract<55:48>(v7763)
  t479 = extract<47:40>(v7763)
  t480 = extract<39:32>(v7763)
  t481 = extract<31:24>(v7763)
  t482 = extract<23:16>(v7763)
  t483 = extract<15:8>(v7763)
  t484 = extract<63:56>(v8160)
  t485 = extract<55:48>(v8160)
  t486 = extract<47:40>(v8160)
  t487 = extract<39:32>(v8160)
  t488 = extract<31:24>(v8160)
  t489 = extract<23:16>(v8160)
  t490 = extract<15:8>(v8160)
  t491 = extract<63:56>(v8255)
  t492 = extract<55:48>(v8255)
  t493 = extract<47:40>(v8255)
  t494 = extract<39:32>(v8255)
  t495 = extract<31:24>(v8255)
  t496 = extract<23:16>(v8255)
  t497 = extract<15:8>(v8255)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14188f9d2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d51c41: mov rbp, rsp
    rbp = v2770;

    // 0x140d51c4b: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140d51c53: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140d51c5b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140d51c72: mov r14, rax
    r14 = v2794;

    // 0x140d51c78: mov rdx, rcx
    rdx = v2811;

    // 0x140d51c86: mov rcx, rax
    rcx = v2831;

    // 0x140d51c89: mov r15, rax
    r15 = v2831;

    // 0x140d51ce3: setb bl
    rbx = t1;

    // 0x140d51ce9: or bl, r9b
    rbx = t2;

    // 0x140d51cf6: mov rdx, rsi
    rdx = v2792;

    // 0x140d51d00: sub rax, rcx
    rax = v2984;

    // 0x140d51d06: imul rax, rsi
    rax = v2992;

    // 0x140d51d0d: add r8, rcx
    r8 = v3006;

    // 0x140d51d13: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140d51d4c: mov rax, r14
    rax = v2809;

    // 0x140d51d4f: mov rsi, r14
    rsi = v2809;

    // 0x140d51d52: xor rsi, r11
    rsi = v3078;

    // 0x140d51d59: mov rcx, rsi
    rcx = v3091;

    // 0x140d51d60: mov r9, rsi
    r9 = v3091;

    // 0x140d51d77: mov rdx, r12
    rdx = v2673;

    // 0x140d51d7a: mov r12, rax
    r12 = v3080;

    // 0x140d51d7d: xor r12, r14
    r12 = v3127;

    // 0x140d51d84: mov rcx, r12
    rcx = v3140;

    // 0x140d51d8b: mov rsi, r12
    rsi = v3140;

    // 0x140d51dad: mov r14, rax
    r14 = v3080;

    // 0x140d51db7: xor r14, r11
    r14 = v3191;

    // 0x140d51dbe: mov rcx, r14
    rcx = v3213;

    // 0x140d51dc5: mov r12, r14
    r12 = v3213;

    // 0x140d51df7: mov r9, r15
    r9 = v2835;

    // 0x140d51e00: or r14, rcx
    r14 = v3244;

    // 0x140d51e15: mov r12, rax
    r12 = v3080;

    // 0x140d51e18: xor r12, r14
    r12 = v3326;

    // 0x140d51e1f: mov rcx, r12
    rcx = v3337;

    // 0x140d51e26: mov r13, r12
    r13 = v3337;

    // 0x140d51e37: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x140d51e41: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x140d51e49: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x140d51e59: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x140d51e61: mov rcx, qword ptr [rdx + 0x88]
    rcx = v2058;

    // 0x140d51e6f: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x140d51e7d: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x140d51e8b: mov rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x140d51e99: mov rcx, qword ptr [rdx + 0x158]
    rcx = v2059;

    // 0x140d51ea4: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x140d51eff: mov rcx, r15
    rcx = v2835;

    // 0x140d51f02: mov rax, qword ptr [rbp - 0x98]
    rax = v3030;

    // 0x140d51f0c: mov r11, rcx
    r11 = v3597;

    // 0x140d51f1f: mov r13, qword ptr [rbp - 0x28]
    r13 = v2811;

    // 0x140d51f2a: add r8, r14
    r8 = v3631;

    // 0x140d51f2d: imul rbx, r12
    rbx = v3070;

    // 0x140d51f41: mov r8, r9
    r8 = v3291;

    // 0x140d51f4a: mov r15, qword ptr [rbp - 8]
    r15 = v2925;

    // 0x140d51f4e: imul r11, r15
    r11 = v3661;

    // 0x140d51f62: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2895;

    // 0x140d51f66: imul r8, rsi
    r8 = v3711;

    // 0x140d51f82: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2792;

    // 0x140d51f86: mov r11, rbx
    r11 = v3747;

    // 0x140d51fbd: imul r8, rsi
    r8 = v3769;

    // 0x140d52006: add r8, r11
    r8 = v3876;

    // 0x140d52009: imul rdx, r12
    rdx = v3841;

    // 0x140d5202b: imul rax, r15
    rax = v3910;

    // 0x140d52039: imul r9, rsi
    r9 = v3950;

    // 0x140d5203d: mov r9, qword ptr [r9 + rcx]
    r9 = t3;

    // 0x140d52055: mov rax, rbx
    rax = v3747;

    // 0x140d52078: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2837;

    // 0x140d52093: add rdx, r8
    rdx = v4045;

    // 0x140d52096: imul rcx, r12
    rcx = v4004;

    // 0x140d5209a: mov r13, r12
    r13 = v3577;

    // 0x140d520d1: mov r8, r15
    r8 = v3687;

    // 0x140d520d4: imul rdi, r15
    rdi = v4088;

    // 0x140d520ec: mov r15, r10
    r15 = v2796;

    // 0x140d52116: imul rdi, r8
    rdi = v4214;

    // 0x140d52121: mov rdx, r9
    rdx = v3962;

    // 0x140d52124: sub rdx, rcx
    rdx = t4;

    // 0x140d52127: sub rdx, rdi
    rdx = t5;

    // 0x140d52134: add r8, rdx
    r8 = t6;

    // 0x140d52151: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3080;

    // 0x140d52158: mov rdi, r10
    rdi = v4282;

    // 0x140d5215b: xor rdi, rdx
    rdi = v4280;

    // 0x140d52162: mov rcx, rdi
    rcx = v4293;

    // 0x140d52169: mov r11, rdi
    r11 = v4293;

    // 0x140d52173: mov r12, rsi
    r12 = v3719;

    // 0x140d52176: imul r8, rsi
    r8 = v4254;

    // 0x140d5217a: add r9, r8
    r9 = t7;

    // 0x140d5219f: mov rsi, r10
    rsi = v4282;

    // 0x140d521a2: mov r14, r10
    r14 = v4282;

    // 0x140d521a5: xor rsi, r8
    rsi = v4364;

    // 0x140d521ac: mov rcx, rsi
    rcx = v4377;

    // 0x140d521b3: mov rdi, rsi
    rdi = v4377;

    // 0x140d521ca: mov rbx, r10
    rbx = v4282;

    // 0x140d521cd: xor rbx, r11
    rbx = v4413;

    // 0x140d521d4: mov rcx, rbx
    rcx = v4424;

    // 0x140d521db: mov rsi, rbx
    rsi = v4424;

    // 0x140d521fd: mov r11, r10
    r11 = v4282;

    // 0x140d52200: xor r11, r8
    r11 = v4475;

    // 0x140d52207: mov rcx, r11
    rcx = v4486;

    // 0x140d5220e: mov rbx, r11
    rbx = v4486;

    // 0x140d52225: mov r10, rcx
    r10 = v4517;

    // 0x140d52257: imul rax, r12
    rax = v4577;

    // 0x140d5225b: imul rdx, r13
    rdx = v4356;

    // 0x140d52261: mov rcx, r8
    rcx = v4557;

    // 0x140d52275: mov r11, r14
    r11 = v4368;

    // 0x140d52278: xor r11, r8
    r11 = v4611;

    // 0x140d5227f: mov rcx, r11
    rcx = v4622;

    // 0x140d52286: mov rbx, r11
    rbx = v4622;

    // 0x140d522b8: mov r10, rcx
    r10 = v4693;

    // 0x140d522c9: mov r8, r14
    r8 = v4368;

    // 0x140d522cc: xor r8, rdi
    r8 = v4713;

    // 0x140d522d3: mov rcx, r8
    rcx = v4724;

    // 0x140d522da: mov r11, r8
    r11 = v4724;

    // 0x140d522f5: mov rcx, r11
    rcx = v4764;

    // 0x140d5230c: add rsi, rdx
    rsi = v4589;

    // 0x140d5230f: mov r12, rsi
    r12 = v4806;

    // 0x140d5231c: mov r10, r14
    r10 = v4368;

    // 0x140d5231f: mov rsi, r14
    rsi = v4368;

    // 0x140d52322: xor rsi, rdx
    rsi = v4816;

    // 0x140d52329: mov rcx, rsi
    rcx = v4829;

    // 0x140d52330: mov r14, rsi
    r14 = v4829;

    // 0x140d52344: mov r11, r10
    r11 = v4818;

    // 0x140d52347: xor r11, r8
    r11 = v4858;

    // 0x140d5234e: mov rcx, r11
    rcx = v4869;

    // 0x140d52355: mov rbx, r11
    rbx = v4869;

    // 0x140d5235c: shr rbx, cl
    rbx = v4884;

    // 0x140d5237d: mov r11, rcx
    r11 = v4929;

    // 0x140d52391: mov rsi, r10
    rsi = v4818;

    // 0x140d52394: xor rsi, rdx
    rsi = v4949;

    // 0x140d5239b: mov rcx, rsi
    rcx = v4960;

    // 0x140d523a2: mov r8, rsi
    r8 = v4960;

    // 0x140d523c3: mov r8, rcx
    r8 = v5009;

    // 0x140d523cd: mov rdx, qword ptr [rbp - 8]
    rdx = v2925;

    // 0x140d523ea: imul rdi, rcx
    rdi = v5042;

    // 0x140d523f7: mov r15, r12
    r15 = v4814;

    // 0x140d52419: mov rcx, r11
    rcx = v4936;

    // 0x140d5242c: mov r11, r10
    r11 = v4818;

    // 0x140d5242f: xor r11, r8
    r11 = v5129;

    // 0x140d52436: mov rcx, r11
    rcx = v5140;

    // 0x140d5243d: mov r12, r11
    r12 = v5140;

    // 0x140d52447: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4146;

    // 0x140d5247c: mov rdx, rcx
    rdx = v5233;

    // 0x140d5248d: mov r8, r10
    r8 = v4818;

    // 0x140d52490: xor r8, rax
    r8 = v5253;

    // 0x140d52497: mov rcx, r8
    rcx = v5264;

    // 0x140d5249e: mov r9, r8
    r9 = v5264;

    // 0x140d524b8: sub r9, r13
    r9 = v5319;

    // 0x140d524e1: sub r10, rax
    r10 = v5362;

    // 0x140d524f1: mov rax, qword ptr [rbp - 0xc0]
    rax = v3962;

    // 0x140d524f8: mov r11, rax
    r11 = v5382;

    // 0x140d524fb: xor r11, r9
    r11 = t8;

    // 0x140d524fe: imul r11, r9
    r11 = t9;

    // 0x140d52502: mov rcx, r11
    rcx = v5393;

    // 0x140d52505: shr rcx, 0x3c
    rcx = t10;

    // 0x140d52509: mov r8, r11
    r8 = v5393;

    // 0x140d5250c: shr r8, 0x20
    r8 = t11;

    // 0x140d52510: shr r8, cl
    r8 = t12;

    // 0x140d5251d: mov r15, rax
    r15 = v5382;

    // 0x140d52520: xor r15, rbx
    r15 = t13;

    // 0x140d52523: imul r15, rbx
    r15 = t14;

    // 0x140d52527: mov rcx, r15
    rcx = v5433;

    // 0x140d5252a: shr rcx, 0x3c
    rcx = t15;

    // 0x140d5252e: mov r12, r15
    r12 = v5433;

    // 0x140d52531: shr r12, 0x20
    r12 = t16;

    // 0x140d52535: shr r12, cl
    r12 = t17;

    // 0x140d52538: xor r8, r11
    r8 = t18;

    // 0x140d5253b: imul r8, r9
    r8 = t19;

    // 0x140d5253f: xor r12, r15
    r12 = t20;

    // 0x140d52542: imul r12, rbx
    r12 = t21;

    // 0x140d52546: xor r12, r8
    r12 = t22;

    // 0x140d52553: xor r9, r12
    r9 = t23;

    // 0x140d52560: mov r12, rax
    r12 = v5382;

    // 0x140d52563: mov rbx, rax
    rbx = v5382;

    // 0x140d52566: xor rbx, r11
    rbx = t24;

    // 0x140d52569: imul rbx, r11
    rbx = t25;

    // 0x140d5256d: mov rcx, rbx
    rcx = v5513;

    // 0x140d52570: shr rcx, 0x3c
    rcx = t26;

    // 0x140d52574: mov r15, rbx
    r15 = v5513;

    // 0x140d52577: shr r15, 0x20
    r15 = t27;

    // 0x140d5257b: shr r15, cl
    r15 = t28;

    // 0x140d5257e: xor r15, rbx
    r15 = t29;

    // 0x140d52581: imul r15, r11
    r15 = t30;

    // 0x140d52585: xor r15, r8
    r15 = t31;

    // 0x140d52592: xor rcx, r15
    rcx = t32;

    // 0x140d52595: mov rax, qword ptr [rbp - 0x88]
    rax = v2796;

    // 0x140d5259e: mov rax, qword ptr [rbp - 0x10]
    rax = v2895;

    // 0x140d525ae: imul r10, rdx
    r10 = v5372;

    // 0x140d525b2: or rcx, r9
    rcx = t33;

    // 0x140d525b5: sete bl
    rbx = t34;

    // 0x140d525b8: and bl, al
    rbx = t35;

    // 0x140d525c4: mov r11, r12
    r11 = v5502;

    // 0x140d525c7: xor r11, r9
    r11 = t36;

    // 0x140d525ca: imul r11, r9
    r11 = t37;

    // 0x140d525ce: mov rcx, r11
    rcx = v5626;

    // 0x140d525d1: shr rcx, 0x3c
    rcx = t38;

    // 0x140d525d5: mov r15, r11
    r15 = v5626;

    // 0x140d525d8: shr r15, 0x20
    r15 = t39;

    // 0x140d525dc: shr r15, cl
    r15 = t40;

    // 0x140d525df: xor r15, r11
    r15 = t41;

    // 0x140d525e2: imul r15, r9
    r15 = t42;

    // 0x140d525e6: xor r15, r8
    r15 = t43;

    // 0x140d525fc: sete r9b
    r9 = t44;

    // 0x140d52600: movzx ecx, bl
    rcx = t45;

    // 0x140d52603: and r9d, ecx
    r9 = t46;

    // 0x140d52606: mov rdx, r9
    rdx = v5692;

    // 0x140d52613: mov r11, r12
    r11 = v5502;

    // 0x140d52616: xor r11, r9
    r11 = t47;

    // 0x140d52619: imul r11, r9
    r11 = t48;

    // 0x140d5261d: mov rcx, r11
    rcx = v5712;

    // 0x140d52620: shr rcx, 0x3c
    rcx = t49;

    // 0x140d52624: mov rbx, r11
    rbx = v5712;

    // 0x140d52627: shr rbx, 0x20
    rbx = t50;

    // 0x140d5262b: shr rbx, cl
    rbx = t51;

    // 0x140d5262e: xor rbx, r11
    rbx = t52;

    // 0x140d52631: imul rbx, r9
    rbx = t53;

    // 0x140d52635: xor rbx, r8
    rbx = t54;

    // 0x140d52638: sub rbx, qword ptr [rbp - 0xd8]
    rbx = t55;

    // 0x140d5263f: sub rbx, rdi
    rbx = t56;

    // 0x140d52642: sub rbx, r13
    rbx = v5767;

    // 0x140d52645: sub rbx, r14
    rbx = v5775;

    // 0x140d52648: sub rbx, r10
    rbx = t57;

    // 0x140d52655: add rcx, rbx
    rcx = t58;

    // 0x140d5265f: add rsi, qword ptr [rbp - 0xe0]
    rsi = v5809;

    // 0x140d52676: imul rcx, rdx
    rcx = t59;

    // 0x140d5267a: mov r11, rdx
    r11 = v5699;

    // 0x140d5267d: add rax, rcx
    rax = t60;

    // 0x140d5268e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3390;

    // 0x140d52692: imul rax, rcx
    rax = t61;

    // 0x140d526a0: mov rsi, rcx
    rsi = v5870;

    // 0x140d526a3: imul rsi, r13
    rsi = t62;

    // 0x140d526aa: imul r13, rcx
    r13 = t63;

    // 0x140d526ae: mov r8, qword ptr [rbp - 0x88]
    r8 = v2796;

    // 0x140d526be: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3725;

    // 0x140d526c5: mov rdx, r9
    rdx = v5914;

    // 0x140d526cb: add rdx, rsi
    rdx = v5880;

    // 0x140d526ce: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3577;

    // 0x140d526d5: imul rdx, r10
    rdx = v5925;

    // 0x140d526d9: add rax, rdx
    rax = t64;

    // 0x140d526dc: sub r13, rdx
    r13 = t65;

    // 0x140d526df: sub rsi, rdx
    rsi = t66;

    // 0x140d526e2: mov rdi, r13
    rdi = v5947;

    // 0x140d526ed: mov rbx, r8
    rbx = v5895;

    // 0x140d526f6: mov rdx, r9
    rdx = v5914;

    // 0x140d526fc: add rdx, rsi
    rdx = v5955;

    // 0x140d526ff: sub rdx, rdi
    rdx = v5997;

    // 0x140d52702: mov rcx, rdx
    rcx = v6005;

    // 0x140d52705: mov r15, qword ptr [rbp - 0x18]
    r15 = v5050;

    // 0x140d52709: imul rcx, r15
    rcx = v6013;

    // 0x140d5270d: lea r8, [rdi + rcx]
    r8 = v6017;

    // 0x140d52711: add rax, r8
    rax = t67;

    // 0x140d52714: sub r13, r8
    r13 = t68;

    // 0x140d52717: mov r8, r13
    r8 = v6031;

    // 0x140d5271a: mov r12, qword ptr [rbp - 0x20]
    r12 = v5101;

    // 0x140d52722: sub rdx, rcx
    rdx = t69;

    // 0x140d52725: sub rdx, r8
    rdx = v6047;

    // 0x140d52728: add rsi, qword ptr [rbp - 0xc8]
    rsi = t70;

    // 0x140d5272f: sub rsi, rdi
    rsi = v6063;

    // 0x140d52732: sub rsi, rcx
    rsi = t71;

    // 0x140d52735: mov r14, qword ptr [rbp - 8]
    r14 = v5233;

    // 0x140d5273d: sub rsi, r8
    rsi = v6079;

    // 0x140d52744: sub rsi, rdx
    rsi = v6093;

    // 0x140d52747: add rax, rcx
    rax = v6023;

    // 0x140d5274a: mov rdx, r13
    rdx = v6031;

    // 0x140d5274d: sub rdx, rcx
    rdx = v6119;

    // 0x140d52750: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5582;

    // 0x140d52757: imul rsi, r9
    rsi = v6103;

    // 0x140d5275b: add rax, rsi
    rax = t72;

    // 0x140d5275e: sub rdx, rsi
    rdx = t73;

    // 0x140d52761: mov r13, r11
    r13 = v5847;

    // 0x140d52764: imul rdx, r11
    rdx = t74;

    // 0x140d52768: add rdx, rax
    rdx = t75;

    // 0x140d5276f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4671;

    // 0x140d5277d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3403;

    // 0x140d52781: mov r8, qword ptr [rbp - 0x58]
    r8 = v3494;

    // 0x140d52785: sub r8, rdi
    r8 = t76;

    // 0x140d52788: mov rax, qword ptr [rbp - 0x28]
    rax = v2811;

    // 0x140d5278e: mov sil, byte ptr [rbp - 0x70]
    rsi = t77;

    // 0x140d52795: mov rdx, rax
    rdx = v6208;

    // 0x140d527b0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x140d527b4: sub rcx, rdi
    rcx = t78;

    // 0x140d527b7: add rcx, rax
    rcx = t79;

    // 0x140d527c4: mov rdx, r15
    rdx = v6015;

    // 0x140d527d0: mov r15, r14
    r15 = v6087;

    // 0x140d527d7: mov rax, r8
    rax = v6189;

    // 0x140d527da: imul rax, r11
    rax = v6316;

    // 0x140d527de: sub rcx, rax
    rcx = t80;

    // 0x140d527eb: add r11, rcx
    r11 = t81;

    // 0x140d527ee: imul r11, r9
    r11 = v6332;

    // 0x140d527f2: add r11, rax
    r11 = t82;

    // 0x140d527f5: mov rax, rdi
    rax = v6185;

    // 0x140d527f8: add rax, r11
    rax = t83;

    // 0x140d527fb: neg r11
    r11 = t84;

    // 0x140d527fe: imul r11, r13
    r11 = t85;

    // 0x140d52806: add r11, rax
    r11 = t86;

    // 0x140d5281a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3416;

    // 0x140d5282e: mov rax, rcx
    rax = v6425;

    // 0x140d52831: imul rax, rdx
    rax = v6433;

    // 0x140d52835: mov r11, rdx
    r11 = v6280;

    // 0x140d52846: mov rdx, rdi
    rdx = v6413;

    // 0x140d52853: sub rcx, r14
    rcx = v6461;

    // 0x140d52856: add r14, rax
    r14 = v6435;

    // 0x140d5285d: add r14, rcx
    r14 = v6477;

    // 0x140d52863: mov rax, r13
    rax = v6151;

    // 0x140d52866: or rax, r9
    rax = t87;

    // 0x140d5286c: imul r14, rax
    r14 = t88;

    // 0x140d52870: mov r8, rax
    r8 = v6507;

    // 0x140d52873: add r14, rdx
    r14 = t89;

    // 0x140d52883: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3429;

    // 0x140d52887: sub rdx, rcx
    rdx = t90;

    // 0x140d52894: add rax, rdx
    rax = t91;

    // 0x140d52897: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5209;

    // 0x140d528d4: or rcx, r8
    rcx = v6526;

    // 0x140d528db: imul rax, rcx
    rax = t92;

    // 0x140d528df: add r9, rax
    r9 = t93;

    // 0x140d528e6: mov rax, r11
    rax = v6439;

    // 0x140d528e9: or rax, r12
    rax = v6681;

    // 0x140d528ec: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4693;

    // 0x140d528f0: or rax, rdi
    rax = v6683;

    // 0x140d528f6: or rax, r15
    rax = v6699;

    // 0x140d528f9: or rax, r8
    rax = t94;

    // 0x140d52906: imul rcx, rax
    rcx = t95;

    // 0x140d52914: add rax, rcx
    rax = t96;

    // 0x140d52917: imul rax, qword ptr [rbp - 0x30]
    rax = t97;

    // 0x140d52920: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3725;

    // 0x140d52927: mov rax, r15
    rax = v6751;

    // 0x140d5292a: mov r12, qword ptr [rbp - 0x110]
    r12 = v3442;

    // 0x140d52931: or rax, r12
    rax = v6755;

    // 0x140d52934: lea rcx, [r15 + r12]
    rcx = v6755;

    // 0x140d52938: mov rdx, rcx
    rdx = v6764;

    // 0x140d52948: mov rsi, r15
    rsi = v6751;

    // 0x140d5294e: and rdx, rax
    rdx = t98;

    // 0x140d52951: mov r8, r12
    r8 = v6755;

    // 0x140d52954: shr r8, 0x23
    r8 = t99;

    // 0x140d52958: mov r13, r15
    r13 = v6751;

    // 0x140d52962: or ebx, r8d
    rbx = t100;

    // 0x140d52968: adc r13d, r8d
    r13 = t101;

    // 0x140d52971: sbb r13d, ebx
    r13 = t102;

    // 0x140d52974: shl r13, 0x23
    r13 = t103;

    // 0x140d52978: or r13, rcx
    r13 = v6863;

    // 0x140d5297b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3455;

    // 0x140d52982: sub rcx, r13
    rcx = t104;

    // 0x140d5298e: mov rax, qword ptr [rbp - 0x120]
    rax = v3555;

    // 0x140d52995: or rax, qword ptr [rbp - 0x78]
    rax = v3306;

    // 0x140d5299f: or eax, r12d
    rax = t105;

    // 0x140d529a2: lea r8d, [r15 + r12]
    r8 = t106;

    // 0x140d529a6: mov esi, r8d
    rsi = t106;

    // 0x140d529ac: or rdx, rdi
    rdx = v6690;

    // 0x140d529c5: and esi, edx
    rsi = t107;

    // 0x140d529ca: mov r11, r15
    r11 = v6751;

    // 0x140d529d7: mov rax, r12
    rax = v6755;

    // 0x140d529da: shr rax, 0x17
    rax = t108;

    // 0x140d529de: lea r9d, [r11 + rax]
    r9 = t109;

    // 0x140d529e2: or r11d, eax
    r11 = t110;

    // 0x140d529e9: seta dil
    rdi = t111;

    // 0x140d529f2: seta bl
    rbx = t112;

    // 0x140d529f5: add r9d, edi
    r9 = t113;

    // 0x140d529f8: mov esi, r9d
    rsi = t113;

    // 0x140d529fb: and esi, edx
    rsi = t114;

    // 0x140d529fd: sub r9d, r11d
    r9 = t115;

    // 0x140d52a00: sub r9d, ebx
    r9 = t116;

    // 0x140d52a03: and edx, r9d
    rdx = t117;

    // 0x140d52a06: shl r9, 0x17
    r9 = t118;

    // 0x140d52a0a: or r8, r9
    r8 = v7115;

    // 0x140d52a11: shr r12, 0x2e
    r12 = t119;

    // 0x140d52a18: or r9d, r12d
    r9 = t120;

    // 0x140d52a20: seta cl
    rcx = t121;

    // 0x140d52a23: add eax, edi
    rax = t122;

    // 0x140d52a2d: sete r10b
    r10 = t123;

    // 0x140d52a31: and r10d, edi
    r10 = t124;

    // 0x140d52a34: or r10d, ecx
    r10 = t125;

    // 0x140d52a3b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3129;

    // 0x140d52a42: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5849;

    // 0x140d52a49: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6157;

    // 0x140d52a51: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6385;

    // 0x140d52a5d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6662;

    // 0x140d52a65: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6736;

    // 0x140d52a70: mov r14, rcx
    r14 = v7226;

    // 0x140d52a73: seta al
    rax = t126;

    // 0x140d52a76: add r11d, ebx
    r11 = t127;

    // 0x140d52a79: neg r11d
    r11 = t128;

    // 0x140d52a85: sete cl
    rcx = t129;

    // 0x140d52a88: and ecx, ebx
    rcx = t130;

    // 0x140d52a8a: or ecx, eax
    rcx = t131;

    // 0x140d52a8c: add ecx, r9d
    rcx = t132;

    // 0x140d52a8f: add r15d, r12d
    r15 = t133;

    // 0x140d52a92: add r15d, r10d
    r15 = t134;

    // 0x140d52a95: sub r15d, ecx
    r15 = t135;

    // 0x140d52aa2: and rax, r8
    rax = t136;

    // 0x140d52aa5: shl r15, 0x2e
    r15 = t137;

    // 0x140d52aa9: mov r9, qword ptr [rbp - 0x78]
    r9 = v6957;

    // 0x140d52aad: lea rdx, [r9 + r13]
    rdx = v6870;

    // 0x140d52ab1: sub rax, rdx
    rax = t138;

    // 0x140d52ab4: add rax, r15
    rax = t139;

    // 0x140d52ab7: mov rcx, rax
    rcx = v7422;

    // 0x140d52aba: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7430;

    // 0x140d52abf: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6879;

    // 0x140d52ac6: sub rdi, r9
    rdi = v7436;

    // 0x140d52ac9: sub rdi, rcx
    rdi = t140;

    // 0x140d52acc: mov rsi, rdi
    rsi = v7446;

    // 0x140d52acf: mov r8, rdi
    r8 = v7446;

    // 0x140d52ad7: sub rax, rcx
    rax = t141;

    // 0x140d52ada: sub rax, rsi
    rax = v7462;

    // 0x140d52add: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4106;

    // 0x140d52ae4: sub rdi, r13
    rdi = t142;

    // 0x140d52ae7: sub rdi, r9
    rdi = v7480;

    // 0x140d52aea: mov r10, qword ptr [rbp - 8]
    r10 = v5233;

    // 0x140d52af2: sub rdi, rsi
    rdi = v7488;

    // 0x140d52af5: sub rdi, rcx
    rdi = t143;

    // 0x140d52af8: sub rdi, rax
    rdi = v7510;

    // 0x140d52b05: add rdi, r9
    rdi = t144;

    // 0x140d52b08: mov r9, rdi
    r9 = v7528;

    // 0x140d52b0b: sub r8, rsi
    r8 = v7456;

    // 0x140d52b0e: sub r8, rax
    r8 = v7538;

    // 0x140d52b11: add rcx, rdx
    rcx = t145;

    // 0x140d52b14: add rcx, rsi
    rcx = v7554;

    // 0x140d52b17: add rcx, rax
    rcx = v7562;

    // 0x140d52b1a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5582;

    // 0x140d52b21: imul r9, r13
    r9 = v7536;

    // 0x140d52b25: sub r8, r9
    r8 = t146;

    // 0x140d52b28: add rcx, r9
    rcx = t147;

    // 0x140d52b2b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6151;

    // 0x140d52b2f: imul r8, rdi
    r8 = t148;

    // 0x140d52b33: add rcx, r8
    rcx = t149;

    // 0x140d52b36: mov r12, r14
    r12 = v7304;

    // 0x140d52b4e: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3080;

    // 0x140d52b59: mov r8, qword ptr [rbp - 0x58]
    r8 = v6260;

    // 0x140d52b5d: or r8, r10
    r8 = v7637;

    // 0x140d52b6e: mov rcx, r8
    rcx = v7646;

    // 0x140d52b75: add rcx, rsi
    rcx = v7633;

    // 0x140d52b84: add rdx, qword ptr [rbp - 0x138]
    rdx = v3788;

    // 0x140d52b8b: add rdx, r8
    rdx = v7666;

    // 0x140d52b92: add rax, r8
    rax = v7666;

    // 0x140d52b99: add rcx, rdx
    rcx = v7704;

    // 0x140d52b9c: sub rax, rdx
    rax = v7696;

    // 0x140d52ba3: add rax, rcx
    rax = v7708;

    // 0x140d52bae: mov rax, qword ptr [rbp - 0xc8]
    rax = v3468;

    // 0x140d52bb5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3522;

    // 0x140d52bbc: sub rax, rcx
    rax = v7747;

    // 0x140d52bbf: imul rax, qword ptr [rbp - 0x70]
    rax = t150;

    // 0x140d52bc4: add rax, rcx
    rax = v7759;

    // 0x140d52bd9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2796;

    // 0x140d52bf6: mov r15, qword ptr [rbp - 0x148]
    r15 = v3481;

    // 0x140d52bfd: mov rdi, r15
    rdi = v7817;

    // 0x140d52c00: and rdi, 0xffffffffffffff00
    rdi = t151;

    // 0x140d52c0b: or r8, rdi
    r8 = t152;

    // 0x140d52c18: imul rsi, r8
    rsi = t153;

    // 0x140d52c26: mov r10, r14
    r10 = v7631;

    // 0x140d52c29: xor r10, r9
    r10 = v7843;

    // 0x140d52c30: mov rcx, r10
    rcx = v7854;

    // 0x140d52c37: mov r11, r10
    r11 = v7854;

    // 0x140d52c4b: imul rbx, r8
    rbx = t154;

    // 0x140d52c60: mov r11, r14
    r11 = v7631;

    // 0x140d52c63: xor r11, r8
    r11 = v7900;

    // 0x140d52c6a: mov rcx, r11
    rcx = v7911;

    // 0x140d52c71: mov r10, r11
    r10 = v7911;

    // 0x140d52c78: shr r10, cl
    r10 = v7926;

    // 0x140d52c91: or rcx, rdi
    rcx = t155;

    // 0x140d52c94: add rcx, rbx
    rcx = t156;

    // 0x140d52c97: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v7982;

    // 0x140d52c9f: add rsi, rcx
    rsi = t157;

    // 0x140d52ca2: sub rbx, rcx
    rbx = t158;

    // 0x140d52ca5: mov r8, r15
    r8 = v7817;

    // 0x140d52ca8: add r8, rbx
    r8 = t159;

    // 0x140d52cab: add rax, rbx
    rax = t160;

    // 0x140d52cae: mov rcx, r8
    rcx = v8012;

    // 0x140d52cb1: mov r9, qword ptr [rbp - 0x80]
    r9 = v4693;

    // 0x140d52cb9: sub rax, rcx
    rax = v8020;

    // 0x140d52cc6: add rdi, rax
    rdi = t161;

    // 0x140d52cc9: add rsi, rcx
    rsi = v7994;

    // 0x140d52ccc: sub r8, rcx
    r8 = v8012;

    // 0x140d52ccf: mov rax, rdi
    rax = v8046;

    // 0x140d52cd2: mov r10, qword ptr [rbp - 0x18]
    r10 = v5050;

    // 0x140d52cd6: imul rax, r10
    rax = v8070;

    // 0x140d52cda: add rsi, rax
    rsi = t162;

    // 0x140d52cdd: sub r8, rax
    r8 = t163;

    // 0x140d52ce0: sub rdi, rax
    rdi = t164;

    // 0x140d52ce3: mov rax, r8
    rax = v8086;

    // 0x140d52ce6: mov r11, qword ptr [rbp - 0x20]
    r11 = v5101;

    // 0x140d52cee: add rsi, rax
    rsi = v8078;

    // 0x140d52cf1: sub rdi, rax
    rdi = v8094;

    // 0x140d52cf4: sub r8, rax
    r8 = v8086;

    // 0x140d52cf7: mov rbx, qword ptr [rbp - 8]
    rbx = v5233;

    // 0x140d52cff: add rsi, rdi
    rsi = v8110;

    // 0x140d52d02: sub r8, rdi
    r8 = v8126;

    // 0x140d52d05: imul r8, qword ptr [rbp - 0x40]
    r8 = t165;

    // 0x140d52d0a: add r8, rsi
    r8 = t166;

    // 0x140d52d15: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3507;

    // 0x140d52d1c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3962;

    // 0x140d52d23: sub rsi, rcx
    rsi = t167;

    // 0x140d52d26: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8183;

    // 0x140d52d2b: sub rdx, rcx
    rdx = t168;

    // 0x140d52d2e: sub rdx, rsi
    rdx = t169;

    // 0x140d52d3b: add rax, rdx
    rax = t170;

    // 0x140d52d3e: imul rax, r13
    rax = v8213;

    // 0x140d52d42: add rax, rsi
    rax = t171;

    // 0x140d52d45: add rcx, rax
    rcx = t172;

    // 0x140d52d48: neg rax
    rax = t173;

    // 0x140d52d4b: mov r14, qword ptr [rbp - 0x38]
    r14 = v6151;

    // 0x140d52d4f: imul rax, r14
    rax = t174;

    // 0x140d52d53: add rax, rcx
    rax = t175;

    // 0x140d52d7d: sub rcx, rax
    rcx = v8288;

    // 0x140d52d80: add rax, qword ptr [rbp - 0xd0]
    rax = v3377;

    // 0x140d52d98: add rdx, rcx
    rdx = v8308;

    // 0x140d52dad: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6939;

    // 0x140d52dcd: add rcx, rdx
    rcx = v8353;

    // 0x140d52dd0: imul rcx, r10
    rcx = v8355;

    // 0x140d52de8: sub rdx, rsi
    rdx = v8367;

    // 0x140d52dfc: sub rdx, rdi
    rdx = v8389;

    // 0x140d52e0c: imul r8, r13
    r8 = v8421;

    // 0x140d52e20: imul r9, r14
    r9 = t176;

    // 0x140d52e24: add rax, qword ptr [rbp - 0x98]
    rax = v3030;

    // 0x140d52e2e: add rax, rsi
    rax = v8463;

    // 0x140d52e31: add rax, rdi
    rax = v8471;

    // 0x140d52e37: add rax, r9
    rax = t177;

    // 0x140d52e3a: add rax, qword ptr [rbp - 0x10]
    rax = t178;

    // 0x140d52e48: add rcx, rax
    rcx = t179;

    // 0x140d52e52: pop rbp
    rbp = v2057;

    // 0x1403ecbd4: mov rsp, r12
    rsp = v7614;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7241;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7254;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6528;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7278;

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
    r9 = v7606;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7728;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7763;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8160;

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

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8255;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ecbe4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee77 = t187;
    *(uint8_t*)0x7fff001fee76 = t188;
    *(uint8_t*)0x7fff001fee75 = t189;
    *(uint8_t*)0x7fff001fee74 = t190;
    *(uint8_t*)0x7fff001fee73 = t191;
    *(uint8_t*)0x7fff001fee72 = t192;
    *(uint8_t*)0x7fff001fee71 = t193;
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
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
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
    *(uint8_t*)0x7fff001feecf = t201;
    *(uint8_t*)0x7fff001feece = t202;
    *(uint8_t*)0x7fff001feecd = t203;
    *(uint8_t*)0x7fff001feecc = t204;
    *(uint8_t*)0x7fff001feecb = t205;
    *(uint8_t*)0x7fff001feeca = t206;
    *(uint8_t*)0x7fff001feec9 = t207;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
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
    *(uint8_t*)0x7fff001fefb7 = t257;
    *(uint8_t*)0x7fff001fefb6 = t258;
    *(uint8_t*)0x7fff001fefb5 = t259;
    *(uint8_t*)0x7fff001fefb4 = t260;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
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

    // 0x14045b045: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14188f9e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14188f9f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d51c40: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d51c7b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2811;

    // 0x140d51c8f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x140d51cb4: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x696ebfb5cec4ee2;

    // 0x140d51cbb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x140d51ccb: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x1e337059d428dea6;

    // 0x140d51cd2: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2925;

    // 0x140d51ce0: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x1e337059d428dea5;

    // 0x140d51cf9: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140d51d1b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3030;

    // 0x140d51db0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3080;

    // 0x140d51de6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3180;

    // 0x140d51e03: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3306;

    // 0x140d51e30: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v3129;

    // 0x140d51e3a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x92;
    *(uint8_t*)0x7fff001fed66 = 0xe8;
    *(uint8_t*)0x7fff001fed65 = 0x1d;
    *(uint8_t*)0x7fff001fed64 = 0xd7;
    *(uint8_t*)0x7fff001fed63 = 0x3a;
    *(uint8_t*)0x7fff001fed62 = 0x1a;
    *(uint8_t*)0x7fff001fed61 = 0x60;
    *(uint64_t*)0x7fff001fed60 = v3377;

    // 0x140d51e45: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t264;
    *(uint8_t*)0x7fff001fede6 = t265;
    *(uint8_t*)0x7fff001fede5 = t266;
    *(uint8_t*)0x7fff001fede4 = t267;
    *(uint8_t*)0x7fff001fede3 = t268;
    *(uint8_t*)0x7fff001fede2 = t269;
    *(uint8_t*)0x7fff001fede1 = t270;
    *(uint64_t*)0x7fff001fede0 = v3390;

    // 0x140d51e4d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t271;
    *(uint8_t*)0x7fff001fedd6 = t272;
    *(uint8_t*)0x7fff001fedd5 = t273;
    *(uint8_t*)0x7fff001fedd4 = t274;
    *(uint8_t*)0x7fff001fedd3 = t275;
    *(uint8_t*)0x7fff001fedd2 = t276;
    *(uint8_t*)0x7fff001fedd1 = t277;
    *(uint64_t*)0x7fff001fedd0 = v3403;

    // 0x140d51e55: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3416;

    // 0x140d51e5d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t278;
    *(uint8_t*)0x7fff001fedce = t279;
    *(uint8_t*)0x7fff001fedcd = t280;
    *(uint8_t*)0x7fff001fedcc = t281;
    *(uint8_t*)0x7fff001fedcb = t282;
    *(uint8_t*)0x7fff001fedca = t283;
    *(uint8_t*)0x7fff001fedc9 = t284;
    *(uint64_t*)0x7fff001fedc8 = v3429;

    // 0x140d51e68: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t285;
    *(uint8_t*)0x7fff001fed26 = t286;
    *(uint8_t*)0x7fff001fed25 = t287;
    *(uint8_t*)0x7fff001fed24 = t288;
    *(uint8_t*)0x7fff001fed23 = t289;
    *(uint8_t*)0x7fff001fed22 = t290;
    *(uint8_t*)0x7fff001fed21 = t291;
    *(uint64_t*)0x7fff001fed20 = v3442;

    // 0x140d51e76: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t292;
    *(uint8_t*)0x7fff001feda6 = t293;
    *(uint8_t*)0x7fff001feda5 = t294;
    *(uint8_t*)0x7fff001feda4 = t295;
    *(uint8_t*)0x7fff001feda3 = t296;
    *(uint8_t*)0x7fff001feda2 = t297;
    *(uint8_t*)0x7fff001feda1 = t298;
    *(uint64_t*)0x7fff001feda0 = v3455;

    // 0x140d51e84: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t299;
    *(uint8_t*)0x7fff001fed6e = t300;
    *(uint8_t*)0x7fff001fed6d = t301;
    *(uint8_t*)0x7fff001fed6c = t302;
    *(uint8_t*)0x7fff001fed6b = t303;
    *(uint8_t*)0x7fff001fed6a = t304;
    *(uint8_t*)0x7fff001fed69 = t305;
    *(uint64_t*)0x7fff001fed68 = v3468;

    // 0x140d51e92: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t306;
    *(uint8_t*)0x7fff001fecee = t307;
    *(uint8_t*)0x7fff001feced = t308;
    *(uint8_t*)0x7fff001fecec = t309;
    *(uint8_t*)0x7fff001feceb = t310;
    *(uint8_t*)0x7fff001fecea = t311;
    *(uint8_t*)0x7fff001fece9 = t312;
    *(uint64_t*)0x7fff001fece8 = v3481;

    // 0x140d51ea0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t313;
    *(uint8_t*)0x7fff001fedde = t314;
    *(uint8_t*)0x7fff001feddd = t315;
    *(uint8_t*)0x7fff001feddc = t316;
    *(uint8_t*)0x7fff001feddb = t317;
    *(uint8_t*)0x7fff001fedda = t318;
    *(uint8_t*)0x7fff001fedd9 = t319;
    *(uint64_t*)0x7fff001fedd8 = v3494;

    // 0x140d51eab: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t320;
    *(uint8_t*)0x7fff001fece6 = t321;
    *(uint8_t*)0x7fff001fece5 = t322;
    *(uint8_t*)0x7fff001fece4 = t323;
    *(uint8_t*)0x7fff001fece3 = t324;
    *(uint8_t*)0x7fff001fece2 = t325;
    *(uint8_t*)0x7fff001fece1 = t326;
    *(uint64_t*)0x7fff001fece0 = v3507;

    // 0x140d51ec0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3522;

    // 0x140d51ede: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3555;

    // 0x140d51f6e: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3725;

    // 0x140d51fb6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3788;

    // 0x140d51fc1: mov qword ptr [r8 + r14], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3788;

    // 0x140d52041: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = v1039;
    *(uint8_t*)0x7fff001fed76 = v1037;
    *(uint8_t*)0x7fff001fed75 = v1035;
    *(uint8_t*)0x7fff001fed74 = v1033;
    *(uint8_t*)0x7fff001fed73 = v1031;
    *(uint8_t*)0x7fff001fed72 = v1029;
    *(uint8_t*)0x7fff001fed71 = v1027;
    *(uint64_t*)0x7fff001fed70 = v3962;

    // 0x140d5209d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3577;

    // 0x140d520c4: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xf;
    *(uint8_t*)0x7fff001fed1d = 0x19;
    *(uint8_t*)0x7fff001fed1c = 0xdd;
    *(uint8_t*)0x7fff001fed1b = 0xc1;
    *(uint8_t*)0x7fff001fed1a = 0x26;
    *(uint8_t*)0x7fff001fed19 = 0xbe;
    *(uint64_t*)0x7fff001fed18 = v4106;

    // 0x140d520db: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4146;

    // 0x140d520ff: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x7f;
    *(uint8_t*)0x7fff001fedae = 0x4;
    *(uint8_t*)0x7fff001fedad = 0x67;
    *(uint8_t*)0x7fff001fedac = 0x8a;
    *(uint8_t*)0x7fff001fedab = 0x90;
    *(uint8_t*)0x7fff001fedaa = 0xf;
    *(uint8_t*)0x7fff001feda9 = 0x40;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x140d52228: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x5a;
    *(uint8_t*)0x7fff001fed2e = 0x4d;
    *(uint8_t*)0x7fff001fed2d = 0x7c;
    *(uint8_t*)0x7fff001fed2c = 0x37;
    *(uint8_t*)0x7fff001fed2b = 0x4a;
    *(uint8_t*)0x7fff001fed2a = 0x7e;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v4517;

    // 0x140d52246: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4557;

    // 0x140d522a7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x9f;
    *(uint8_t*)0x7fff001fed36 = 0x5f;
    *(uint8_t*)0x7fff001fed35 = 0x28;
    *(uint8_t*)0x7fff001fed34 = 0x68;
    *(uint8_t*)0x7fff001fed33 = 0x34;
    *(uint8_t*)0x7fff001fed32 = 0x13;
    *(uint8_t*)0x7fff001fed31 = 0x34;
    *(uint64_t*)0x7fff001fed30 = v4671;

    // 0x140d522bb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4693;

    // 0x140d522ee: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0xc2;
    *(uint8_t*)0x7fff001fed0e = 0xd6;
    *(uint8_t*)0x7fff001fed0d = 0xe6;
    *(uint8_t*)0x7fff001fed0c = 0xcc;
    *(uint8_t*)0x7fff001fed0b = 0x57;
    *(uint8_t*)0x7fff001fed0a = 0xc;
    *(uint8_t*)0x7fff001fed09 = 0x39;
    *(uint64_t*)0x7fff001fed08 = v4764;

    // 0x140d52380: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x44;
    *(uint8_t*)0x7fff001fed3e = 0x66;
    *(uint8_t*)0x7fff001fed3d = 0xa3;
    *(uint8_t*)0x7fff001fed3c = 0xf1;
    *(uint8_t*)0x7fff001fed3b = 0x3c;
    *(uint8_t*)0x7fff001fed3a = 0x1e;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4929;

    // 0x140d523c6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x99;
    *(uint8_t*)0x7fff001fed46 = 0x13;
    *(uint8_t*)0x7fff001fed45 = 0x6a;
    *(uint8_t*)0x7fff001fed44 = 0x2f;
    *(uint8_t*)0x7fff001fed43 = 0x6d;
    *(uint8_t*)0x7fff001fed42 = 0xaa;
    *(uint8_t*)0x7fff001fed41 = 0xb0;
    *(uint64_t*)0x7fff001fed40 = v5009;

    // 0x140d523e6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5050;

    // 0x140d523fa: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0xc1;
    *(uint8_t*)0x7fff001fed5e = 0x87;
    *(uint8_t*)0x7fff001fed5d = 0xe5;
    *(uint8_t*)0x7fff001fed5c = 0x82;
    *(uint8_t*)0x7fff001fed5b = 0x2e;
    *(uint8_t*)0x7fff001fed5a = 0x7a;
    *(uint8_t*)0x7fff001fed59 = 0x6a;
    *(uint64_t*)0x7fff001fed58 = v4814;

    // 0x140d52411: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5101;

    // 0x140d5244b: mov qword ptr [rax + rcx], r9
    *(uint8_t*)0x7fff001ff00f = t327;
    *(uint8_t*)0x7fff001ff00e = t328;
    *(uint8_t*)0x7fff001ff00d = t329;
    *(uint8_t*)0x7fff001ff00c = t330;
    *(uint8_t*)0x7fff001ff00b = t331;
    *(uint8_t*)0x7fff001ff00a = t332;
    *(uint8_t*)0x7fff001ff009 = t333;
    *(uint64_t*)0x7fff001ff008 = v4328;

    // 0x140d52468: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x5;
    *(uint8_t*)0x7fff001fed4e = 0x9e;
    *(uint8_t*)0x7fff001fed4d = 0xad;
    *(uint8_t*)0x7fff001fed4c = 0x80;
    *(uint8_t*)0x7fff001fed4b = 0x50;
    *(uint8_t*)0x7fff001fed4a = 0xbb;
    *(uint8_t*)0x7fff001fed49 = 0x1e;
    *(uint64_t*)0x7fff001fed48 = v5209;

    // 0x140d5247f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5233;

    // 0x140d524d0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5349;

    // 0x140d525a7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5582;

    // 0x140d525f3: cmp r15, rcx
    *(bytes<0>*)<sym> = t334;

    // 0x140d52600: movzx ecx, bl
    *(bytes<0>*)<sym> = t335;
    *(bytes<0>*)<sym> = t336;

    // 0x140d52603: and r9d, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x140d52680: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
    *(uint64_t*)0x7fff001fee20 = v5849;

    // 0x140d5276b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t345;
    *(uint8_t*)0x7fff001fede6 = t346;
    *(uint8_t*)0x7fff001fede5 = t347;
    *(uint8_t*)0x7fff001fede4 = t348;
    *(uint8_t*)0x7fff001fede3 = t349;
    *(uint8_t*)0x7fff001fede2 = t350;
    *(uint8_t*)0x7fff001fede1 = t351;
    *(uint64_t*)0x7fff001fede0 = v6157;

    // 0x140d527bd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6260;

    // 0x140d527d3: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6296;

    // 0x140d52802: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t352;
    *(uint8_t*)0x7fff001fedfe = t353;
    *(uint8_t*)0x7fff001fedfd = t354;
    *(uint8_t*)0x7fff001fedfc = t355;
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint64_t*)0x7fff001fedf8 = v6151;

    // 0x140d52809: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t359;
    *(uint8_t*)0x7fff001fedd6 = t360;
    *(uint8_t*)0x7fff001fedd5 = t361;
    *(uint8_t*)0x7fff001fedd4 = t362;
    *(uint8_t*)0x7fff001fedd3 = t363;
    *(uint8_t*)0x7fff001fedd2 = t364;
    *(uint8_t*)0x7fff001fedd1 = t365;
    *(uint64_t*)0x7fff001fedd0 = v6385;

    // 0x140d528d0: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v6526;

    // 0x140d528d7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t373;
    *(uint8_t*)0x7fff001fedc6 = t374;
    *(uint8_t*)0x7fff001fedc5 = t375;
    *(uint8_t*)0x7fff001fedc4 = t376;
    *(uint8_t*)0x7fff001fedc3 = t377;
    *(uint8_t*)0x7fff001fedc2 = t378;
    *(uint8_t*)0x7fff001fedc1 = t379;
    *(uint64_t*)0x7fff001fedc0 = v6640;

    // 0x140d528e2: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t380;
    *(uint8_t*)0x7fff001fedce = t381;
    *(uint8_t*)0x7fff001fedcd = t382;
    *(uint8_t*)0x7fff001fedcc = t383;
    *(uint8_t*)0x7fff001fedcb = t384;
    *(uint8_t*)0x7fff001fedca = t385;
    *(uint8_t*)0x7fff001fedc9 = t386;
    *(uint64_t*)0x7fff001fedc8 = v6662;

    // 0x140d5291c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t387;
    *(uint8_t*)0x7fff001fedee = t388;
    *(uint8_t*)0x7fff001feded = t389;
    *(uint8_t*)0x7fff001fedec = t390;
    *(uint8_t*)0x7fff001fedeb = t391;
    *(uint8_t*)0x7fff001fedea = t392;
    *(uint8_t*)0x7fff001fede9 = t393;
    *(uint64_t*)0x7fff001fede8 = v6736;

    // 0x140d52962: or ebx, r8d
    *(bytes<0>*)<sym> = t394;

    // 0x140d52965: cmp rdx, rsi
    *(bytes<0>*)<sym> = v6787;

    // 0x140d52968: adc r13d, r8d
    *(bytes<0>*)<sym> = t395;

    // 0x140d5296e: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6787;

    // 0x140d52971: sbb r13d, ebx
    *(bytes<0>*)<sym> = t396;

    // 0x140d52985: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t397;
    *(uint8_t*)0x7fff001feda6 = t398;
    *(uint8_t*)0x7fff001feda5 = t399;
    *(uint8_t*)0x7fff001feda4 = t400;
    *(uint8_t*)0x7fff001feda3 = t401;
    *(uint8_t*)0x7fff001feda2 = t402;
    *(uint8_t*)0x7fff001feda1 = t403;
    *(uint64_t*)0x7fff001feda0 = v6879;

    // 0x140d5299f: or eax, r12d
    *(bytes<0>*)<sym> = t404;

    // 0x140d529a2: lea r8d, [r15 + r12]
    *(bytes<0>*)<sym> = t404;

    // 0x140d529af: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6939;

    // 0x140d529b7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6957;

    // 0x140d529c5: and esi, edx
    *(bytes<0>*)<sym> = t405;

    // 0x140d529de: lea r9d, [r11 + rax]
    *(bytes<0>*)<sym> = t406;

    // 0x140d529e2: or r11d, eax
    *(bytes<0>*)<sym> = t406;

    // 0x140d529e7: cmp ebx, esi
    *(bytes<0>*)<sym> = t407;

    // 0x140d529ef: cmp r8d, esi
    *(bytes<0>*)<sym> = t407;

    // 0x140d529f5: add r9d, edi
    *(bytes<0>*)<sym> = t408;

    // 0x140d529fb: and esi, edx
    *(bytes<0>*)<sym> = t409;

    // 0x140d529fd: sub r9d, r11d
    *(bytes<0>*)<sym> = t410;

    // 0x140d52a00: sub r9d, ebx
    *(bytes<0>*)<sym> = t411;

    // 0x140d52a03: and edx, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x140d52a18: or r9d, r12d
    *(bytes<0>*)<sym> = t413;

    // 0x140d52a1d: cmp r10d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140d52a23: add eax, edi
    *(bytes<0>*)<sym> = t415;

    // 0x140d52a28: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t416;

    // 0x140d52a31: and r10d, edi
    *(bytes<0>*)<sym> = t417;

    // 0x140d52a34: or r10d, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x140d52a39: cmp edx, esi
    *(bytes<0>*)<sym> = t419;

    // 0x140d52a46: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v7228;

    // 0x140d52a4d: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v7241;

    // 0x140d52a55: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
    *(uint64_t*)0x7fff001fee70 = v7254;

    // 0x140d52a59: mov qword ptr [rcx + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t441;
    *(uint8_t*)0x7fff001fee8e = t442;
    *(uint8_t*)0x7fff001fee8d = t443;
    *(uint8_t*)0x7fff001fee8c = t444;
    *(uint8_t*)0x7fff001fee8b = t445;
    *(uint8_t*)0x7fff001fee8a = t446;
    *(uint8_t*)0x7fff001fee89 = t447;
    *(uint64_t*)0x7fff001fee88 = v6528;

    // 0x140d52a61: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t448;
    *(uint8_t*)0x7fff001fee96 = t449;
    *(uint8_t*)0x7fff001fee95 = t450;
    *(uint8_t*)0x7fff001fee94 = t451;
    *(uint8_t*)0x7fff001fee93 = t452;
    *(uint8_t*)0x7fff001fee92 = t453;
    *(uint8_t*)0x7fff001fee91 = t454;
    *(uint64_t*)0x7fff001fee90 = v7278;

    // 0x140d52a69: mov qword ptr [rcx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t455;
    *(uint8_t*)0x7fff001feeee = t456;
    *(uint8_t*)0x7fff001feeed = t457;
    *(uint8_t*)0x7fff001feeec = t458;
    *(uint8_t*)0x7fff001feeeb = t459;
    *(uint8_t*)0x7fff001feeea = t460;
    *(uint8_t*)0x7fff001feee9 = t461;
    *(uint64_t*)0x7fff001feee8 = v7291;

    // 0x140d52a76: add r11d, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x140d52a79: neg r11d
    *(bytes<0>*)<sym> = t463;

    // 0x140d52a7e: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t464;

    // 0x140d52a88: and ecx, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x140d52a8a: or ecx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x140d52a8c: add ecx, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x140d52a8f: add r15d, r12d
    *(bytes<0>*)<sym> = t413;

    // 0x140d52a92: add r15d, r10d
    *(bytes<0>*)<sym> = t468;

    // 0x140d52a95: sub r15d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x140d52b39: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v7606;

    // 0x140d52ba6: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7728;

    // 0x140d52bc7: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t477;
    *(uint8_t*)0x7fff001fef3e = t478;
    *(uint8_t*)0x7fff001fef3d = t479;
    *(uint8_t*)0x7fff001fef3c = t480;
    *(uint8_t*)0x7fff001fef3b = t481;
    *(uint8_t*)0x7fff001fef3a = t482;
    *(uint8_t*)0x7fff001fef39 = t483;
    *(uint64_t*)0x7fff001fef38 = v7763;

    // 0x140d52d0d: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t484;
    *(uint8_t*)0x7fff001fef46 = t485;
    *(uint8_t*)0x7fff001fef45 = t486;
    *(uint8_t*)0x7fff001fef44 = t487;
    *(uint8_t*)0x7fff001fef43 = t488;
    *(uint8_t*)0x7fff001fef42 = t489;
    *(uint8_t*)0x7fff001fef41 = t490;
    *(uint64_t*)0x7fff001fef40 = v8160;

    // 0x140d52d56: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
    *(uint64_t*)0x7fff001fefb0 = v8255;

    // 0x140d52d9b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x76;
    *(uint8_t*)0x7fff001fefde = 0xec;
    *(uint8_t*)0x7fff001fefdd = 0x30;
    *(uint8_t*)0x7fff001fefdc = 0x11;
    *(uint8_t*)0x7fff001fefdb = 0x6c;
    *(uint8_t*)0x7fff001fefda = 0x19;
    *(uint8_t*)0x7fff001fefd9 = 0x20;
    *(uint64_t*)0x7fff001fefd8 = v8320;

    // 0x1403ecbd7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x1403ecbdc;

    // 0x1403ecbe4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1403ecbe8;

    // 0x15fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
