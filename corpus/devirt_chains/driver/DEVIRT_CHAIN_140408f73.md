# Devirtualized pseudocode — chain driver_140408f73

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140408f73` |
| seed | `0xa9c9505a35c03326` |
| insns_emulated | `3630` |
| expected_insns | `929` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c57` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 945 |
| raw mem_writes | 6315 |
| stmts after lifting | 2178 |
| constant-only writes before fold | 1204 |
| constant-only writes after fold  | 1204 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 665 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c59
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3099)
    t2 = zext<?>(v3904)
    t3 = zext<?>(v3913)
    t4 = (v4766 ^ v4762)
    t5 = (v4768 * v4762)
    t6 = (v4779 >> 0x3c)
    t7 = (v4788 >> 0x20)
    t8 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
    t9 = (v4806 ^ v4804)
   t10 = (v4808 * v4804)
   t11 = (v4819 >> 0x3c)
   t12 = (v4828 >> 0x20)
   t13 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
   t14 = (v4797 ^ v4775)
   t15 = (v4844 * v4762)
   t16 = (v4837 ^ v4815)
   t17 = (v4855 * v4804)
   t18 = (v4851 ^ v4862)
   t19 = (v4873 ^ v4866)
   t20 = (v4884 ^ v4882)
   t21 = (v4886 * v4882)
   t22 = (v4897 >> 0x3c)
   t23 = (v4906 >> 0x20)
   t24 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
   t25 = (v4915 ^ v4893)
   t26 = (v4922 * v4882)
   t27 = (v4929 ^ v4862)
   t28 = (v4940 ^ v4933)
   t29 = (v4951 ^ v4949)
   t30 = (v4953 * v4949)
   t31 = (v4964 >> 0x3c)
   t32 = (v4973 >> 0x20)
   t33 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t34 = (v4942 | v4875)
   t35 = (v4982 ^ v4960)
   t36 = (v4996 * v4949)
   t37 = (v5003 ^ v4862)
   t38 = (v5014 ^ v5007)
   t39 = (v5016 | v4989)
   t40 = concat(0x0, ((v5070 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5076)
   t42 = (v5099 ^ v5097)
   t43 = (v5101 * v5097)
   t44 = (v5112 >> 0x3c)
   t45 = (v5121 >> 0x20)
   t46 = (v5123 >> (zext<64>(extract<7:0>(v5114)) & 0x3f))
   t47 = (v5130 ^ v5108)
   t48 = (v5137 * v5097)
   t49 = (v5144 ^ v4862)
   t50 = (v5148 - v5155)
   t51 = (v5171 + v5163)
   t52 = (v5173 * v5084)
   t53 = (v5181 + v5155)
   t54 = (v5308 - v5227)
   t55 = (v5600 - v5227)
   t56 = (v5620 ^ v5618)
   t57 = (v5622 * v5618)
   t58 = (v5633 >> 0x3c)
   t59 = (v5642 >> 0x20)
   t60 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
   t61 = (v5658 + v5610)
   t62 = (v5651 ^ v5629)
   t63 = (v5668 * v5618)
   t64 = (v5681 ^ v5679)
   t65 = (v5683 * v5679)
   t66 = (v5694 >> 0x3c)
   t67 = (v5703 >> 0x20)
   t68 = (v5705 >> (zext<64>(extract<7:0>(v5696)) & 0x3f))
   t69 = (v5712 ^ v5690)
   t70 = (v5719 * v5679)
   t71 = (v5726 ^ v5675)
   t72 = (v5737 ^ v5730)
   t73 = (v5748 ^ v5746)
   t74 = (v5750 * v5746)
   t75 = (v5761 >> 0x3c)
   t76 = (v5770 >> 0x20)
   t77 = (v5772 >> (zext<64>(extract<7:0>(v5763)) & 0x3f))
   t78 = (v5779 ^ v5757)
   t79 = (v5786 * v5746)
   t80 = (v5793 ^ v5675)
   t81 = (v5806 ^ v5804)
   t82 = (v5808 * v5804)
   t83 = (v5819 >> 0x3c)
   t84 = (v5828 >> 0x20)
   t85 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
   t86 = (v5844 ^ v5797)
   t87 = (v5846 | v5739)
   t88 = (v5837 ^ v5815)
   t89 = (v5860 * v5804)
   t90 = (v5867 ^ v5675)
   t91 = (v5878 ^ v5871)
   t92 = (v5923 - v5915)
   t93 = (v5880 | v5853)
   t94 = concat(0x0, ((v5955 == 1) ? 0x1 : 0x0))
   t95 = (v5970 ^ v5968)
   t96 = (v5972 * v5968)
   t97 = (v5983 >> 0x3c)
   t98 = (v5992 >> 0x20)
   t99 = (v5994 >> (zext<64>(extract<7:0>(v5985)) & 0x3f))
  t100 = (v6001 ^ v5979)
  t101 = (v6008 * v5968)
  t102 = (v6015 ^ v5675)
  t103 = (v6019 - v5227)
  t104 = (v6069 + v6061)
  t105 = (v5915 + v2792)
  t106 = (v6095 + v6087)
  t107 = -(v6162)
  t108 = (v6174 | v5033)
  t109 = (v6155 | v6176)
  t110 = (v6201 * v6166)
  t111 = (v6212 & v4764)
  t112 = (v6214 + v6214)
  t113 = (v6229 + v4764)
  t114 = (v6239 - v6221)
  t115 = (v6249 >> 0x25)
  t116 = (v4764 >> 0x24)
  t117 = zext<?>(v6267)
  t118 = zext<?>(v6275)
  t119 = (v6258 & v6293)
  t120 = (v6302 & v6293)
  t121 = (v6231 & v6293)
  t122 = zext<?>(v6326)
  t123 = (v6241 - 0x1)
  t124 = (v6335 & v6293)
  t125 = concat(0x0, ((v6362 == 0) ? 0x1 : 0x0))
  t126 = zext<?>(v6374)
  t127 = zext<?>(v6383)
  t128 = zext<?>(v6386)
  t129 = zext<?>(v6397)
  t130 = zext<?>(v6413)
  t131 = zext<?>(v6439)
  t132 = (v6440 << 0x25)
  t133 = (v6384 << 0x25)
  t134 = (v6455 | v6304)
  t135 = (v6304 - v6162)
  t136 = (v6480 + v6448)
  t137 = (v6488 - v6208)
  t138 = (v6508 + v6162)
  t139 = (v6561 - v6563)
  t140 = (v6565 - v6554)
  t141 = (v6581 + v6573)
  t142 = (v6669 * v5077)
  t143 = (v6659 - v6677)
  t144 = (v6700 + v6692)
  t145 = (v6735 + v6727)
  t146 = (v6620 * v6786)
  t147 = (v6778 - v6788)
  t148 = (v6800 + v6792)
  t149 = (v6583 - v6788)
  t150 = (v6834 + v6788)
  t151 = (v6870 + v6862)
  t152 = (v6925 - v6918)
  t153 = (v6935 + v6927)
  t154 = (v6978 * v6786)
  t155 = (v6999 - v6986)
  t156 = (v7015 + v7007)
  t157 = (v6937 - v6986)
  t158 = (v6986 + v6960)
  t159 = (v7069 + v7061)
  t160 = (v3102 + v4468)
  t161 = (v7138 * v6786)
  t162 = (v7154 - v7146)
  t163 = (v7170 - v7146)
  t164 = (v7188 + v7146)
  t165 = (v7251 * v6176)
  t166 = (v7282 >> 0x19)
  t167 = (v7265 - v7259)
  t168 = (v7284 + v7120)
  t169 = (v7311 - v7259)
  t170 = (v7339 + v7259)
  t171 = (v7384 - v7382)
  t172 = (v7394 + v7386)
  t173 = (v7459 + v7451)
  t174 = (v7481 + v7473)
  t175 = (v7503 + v6677)
  t176 = (v7551 + v7543)
  t177 = (v7553 + v6120)
  t178 = (v7806 * v7804)
  t179 = (v7812 >> 0x20)
  t180 = (v7821 >> 0x3c)
  t181 = (v7814 >> (zext<64>(extract<7:0>(v7823)) & 0x3f))
  t182 = (v7830 ^ v7808)
  t183 = (v7837 * v7804)
  t184 = (v7844 ^ v7798)
  t185 = (v7855 * v7848)
  t186 = (v7861 ^ v7857)
  t187 = (v7863 * v7796)
  t188 = (v7874 * v7848)
  t189 = -(v7876)
  t190 = (v7892 * v7848)
  t191 = -(v7894)
  t192 = (v7910 * v7848)
  t193 = (v7916 ^ v7798)
  t194 = (v7918 ^ v7912)
  t195 = (v7800 * v7848)
  t196 = (v7952 - v7948)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v2805)
  t282 = extract<55:48>(v2805)
  t283 = extract<47:40>(v2805)
  t284 = extract<39:32>(v2805)
  t285 = extract<31:24>(v2805)
  t286 = extract<23:16>(v2805)
  t287 = extract<15:8>(v2805)
  t288 = extract<63:56>(v3002)
  t289 = extract<55:48>(v3002)
  t290 = extract<47:40>(v3002)
  t291 = extract<39:32>(v3002)
  t292 = extract<31:24>(v3002)
  t293 = extract<23:16>(v3002)
  t294 = extract<15:8>(v3002)
  t295 = extract<63:56>(v3042)
  t296 = extract<55:48>(v3042)
  t297 = extract<47:40>(v3042)
  t298 = extract<39:32>(v3042)
  t299 = extract<31:24>(v3042)
  t300 = extract<23:16>(v3042)
  t301 = extract<15:8>(v3042)
  t302 = extract<63:56>(v3071)
  t303 = extract<55:48>(v3071)
  t304 = extract<47:40>(v3071)
  t305 = extract<39:32>(v3071)
  t306 = extract<31:24>(v3071)
  t307 = extract<23:16>(v3071)
  t308 = extract<15:8>(v3071)
  t309 = extract<31:0>(v2059)
  t310 = extract<63:56>(v3102)
  t311 = extract<55:48>(v3102)
  t312 = extract<47:40>(v3102)
  t313 = extract<39:32>(v3102)
  t314 = extract<31:24>(v3102)
  t315 = extract<23:16>(v3102)
  t316 = extract<15:8>(v3102)
  t317 = extract<63:56>(v3097)
  t318 = extract<55:48>(v3097)
  t319 = extract<47:40>(v3097)
  t320 = extract<39:32>(v3097)
  t321 = extract<31:24>(v3097)
  t322 = extract<23:16>(v3097)
  t323 = extract<15:8>(v3097)
  t324 = (0xecca7b1d - v3099)
  t325 = (v3904 + 0xa48eb2a5)
  t326 = extract<63:56>((v3102 + v4468))
  t327 = extract<55:48>((v3102 + v4468))
  t328 = extract<47:40>((v3102 + v4468))
  t329 = extract<39:32>((v3102 + v4468))
  t330 = extract<31:24>((v3102 + v4468))
  t331 = extract<23:16>((v3102 + v4468))
  t332 = extract<15:8>((v3102 + v4468))
  t333 = extract<7:0>(v2059)
  t334 = (extract<31:0>(v5074) & 0x1)
  t335 = extract<63:56>(v5077)
  t336 = extract<55:48>(v5077)
  t337 = extract<47:40>(v5077)
  t338 = extract<39:32>(v5077)
  t339 = extract<31:24>(v5076)
  t340 = extract<23:16>(v5076)
  t341 = extract<15:8>(v5076)
  t342 = extract<63:56>(v6019)
  t343 = extract<55:48>(v6019)
  t344 = extract<47:40>(v6019)
  t345 = extract<39:32>(v6019)
  t346 = extract<31:24>(v6019)
  t347 = extract<23:16>(v6019)
  t348 = extract<15:8>(v6019)
  t349 = extract<63:56>(v6120)
  t350 = extract<55:48>(v6120)
  t351 = extract<47:40>(v6120)
  t352 = extract<39:32>(v6120)
  t353 = extract<31:24>(v6120)
  t354 = extract<23:16>(v6120)
  t355 = extract<15:8>(v6120)
  t356 = extract<63:56>(v6176)
  t357 = extract<55:48>(v6176)
  t358 = extract<47:40>(v6176)
  t359 = extract<39:32>(v6176)
  t360 = extract<31:24>(v6176)
  t361 = extract<23:16>(v6176)
  t362 = extract<15:8>(v6176)
  t363 = (extract<31:0>(v6260) & 0x6e8fe3f)
  t364 = (extract<31:0>(v6251) - v6267)
  t365 = (v6311 - v6295)
  t366 = (v6275 + zext<?>(v6320))
  t367 = (v6342 - v6293)
  t368 = (v6311 - v6304)
  t369 = (v6326 - zext<?>(v6368))
  t370 = extract<31:0>((0x3747f1f + v6375))
  t371 = (v6374 + extract<31:0>(v6364))
  t372 = (v6383 | 0xf)
  t373 = (v6342 - v6304)
  t374 = (v6386 - (v6397 + zext<?>(v6407)))
  t375 = (v6413 + 0x3747f2e)
  t376 = extract<63:56>(v6462)
  t377 = extract<55:48>(v6462)
  t378 = extract<47:40>(v6462)
  t379 = extract<39:32>(v6462)
  t380 = extract<31:24>(v6462)
  t381 = extract<23:16>(v6462)
  t382 = extract<15:8>(v6462)
  t383 = extract<63:56>(v6526)
  t384 = extract<55:48>(v6526)
  t385 = extract<47:40>(v6526)
  t386 = extract<39:32>(v6526)
  t387 = extract<31:24>(v6526)
  t388 = extract<23:16>(v6526)
  t389 = extract<15:8>(v6526)
  t390 = extract<63:56>(v6516)
  t391 = extract<55:48>(v6516)
  t392 = extract<47:40>(v6516)
  t393 = extract<39:32>(v6516)
  t394 = extract<31:24>(v6516)
  t395 = extract<23:16>(v6516)
  t396 = extract<15:8>(v6516)
  t397 = extract<63:56>(v6677)
  t398 = extract<55:48>(v6677)
  t399 = extract<47:40>(v6677)
  t400 = extract<39:32>(v6677)
  t401 = extract<31:24>(v6677)
  t402 = extract<23:16>(v6677)
  t403 = extract<15:8>(v6677)
  t404 = extract<63:56>(v6895)
  t405 = extract<55:48>(v6895)
  t406 = extract<47:40>(v6895)
  t407 = extract<39:32>(v6895)
  t408 = extract<31:24>(v6895)
  t409 = extract<23:16>(v6895)
  t410 = extract<15:8>(v6895)
  t411 = extract<63:56>(v7083)
  t412 = extract<55:48>(v7083)
  t413 = extract<47:40>(v7083)
  t414 = extract<39:32>(v7083)
  t415 = extract<31:24>(v7083)
  t416 = extract<23:16>(v7083)
  t417 = extract<15:8>(v7083)
  t418 = extract<63:56>(v7230)
  t419 = extract<55:48>(v7230)
  t420 = extract<47:40>(v7230)
  t421 = extract<39:32>(v7230)
  t422 = extract<31:24>(v7230)
  t423 = extract<23:16>(v7230)
  t424 = extract<15:8>(v7230)
  t425 = extract<63:56>(v7363)
  t426 = extract<55:48>(v7363)
  t427 = extract<47:40>(v7363)
  t428 = extract<39:32>(v7363)
  t429 = extract<31:24>(v7363)
  t430 = extract<23:16>(v7363)
  t431 = extract<15:8>(v7363)
  t432 = extract<63:56>(v7633)
  t433 = extract<55:48>(v7633)
  t434 = extract<47:40>(v7633)
  t435 = extract<39:32>(v7633)
  t436 = extract<31:24>(v7633)
  t437 = extract<23:16>(v7633)
  t438 = extract<15:8>(v7633)
  t439 = extract<63:56>(v7609)
  t440 = extract<55:48>(v7609)
  t441 = extract<47:40>(v7609)
  t442 = extract<39:32>(v7609)
  t443 = extract<31:24>(v7609)
  t444 = extract<23:16>(v7609)
  t445 = extract<15:8>(v7609)
  t446 = extract<63:56>(v7631)
  t447 = extract<55:48>(v7631)
  t448 = extract<47:40>(v7631)
  t449 = extract<39:32>(v7631)
  t450 = extract<31:24>(v7631)
  t451 = extract<23:16>(v7631)
  t452 = extract<15:8>(v7631)
  t453 = extract<63:56>(v7617)
  t454 = extract<55:48>(v7617)
  t455 = extract<47:40>(v7617)
  t456 = extract<39:32>(v7617)
  t457 = extract<31:24>(v7617)
  t458 = extract<23:16>(v7617)
  t459 = extract<15:8>(v7617)
  t460 = extract<63:56>(v7649)
  t461 = extract<55:48>(v7649)
  t462 = extract<47:40>(v7649)
  t463 = extract<39:32>(v7649)
  t464 = extract<31:24>(v7649)
  t465 = extract<23:16>(v7649)
  t466 = extract<15:8>(v7649)
  t467 = extract<63:56>(v7639)
  t468 = extract<55:48>(v7639)
  t469 = extract<47:40>(v7639)
  t470 = extract<39:32>(v7639)
  t471 = extract<31:24>(v7639)
  t472 = extract<23:16>(v7639)
  t473 = extract<15:8>(v7639)
  t474 = extract<63:56>(v7647)
  t475 = extract<55:48>(v7647)
  t476 = extract<47:40>(v7647)
  t477 = extract<39:32>(v7647)
  t478 = extract<31:24>(v7647)
  t479 = extract<23:16>(v7647)
  t480 = extract<15:8>(v7647)
  t481 = extract<63:56>(v7653)
  t482 = extract<55:48>(v7653)
  t483 = extract<47:40>(v7653)
  t484 = extract<39:32>(v7653)
  t485 = extract<31:24>(v7653)
  t486 = extract<23:16>(v7653)
  t487 = extract<15:8>(v7653)
  t488 = extract<7:0>(v7954)
  t489 = (0x2 * extract<7:0>(v7954))
  t490 = (0x3 * extract<7:0>(v7954))
  t491 = (0x4 * extract<7:0>(v7954))
  t492 = (0x5 * extract<7:0>(v7954))
  t493 = (0x6 * extract<7:0>(v7954))
  t494 = (0x7 * extract<7:0>(v7954))
  t495 = (0x8 * extract<7:0>(v7954))
  t496 = (0x9 * extract<7:0>(v7954))
  t497 = (0xa * extract<7:0>(v7954))
  t498 = (0xb * extract<7:0>(v7954))
  t499 = (0xc * extract<7:0>(v7954))
  t500 = (0xd * extract<7:0>(v7954))
  t501 = (0xe * extract<7:0>(v7954))
  t502 = (0xf * extract<7:0>(v7954))
  t503 = (0x10 * extract<7:0>(v7954))
  t504 = (0x11 * extract<7:0>(v7954))
  t505 = (0x12 * extract<7:0>(v7954))
  t506 = (0x13 * extract<7:0>(v7954))
  t507 = (0x14 * extract<7:0>(v7954))
  t508 = (0x15 * extract<7:0>(v7954))
  t509 = (0x16 * extract<7:0>(v7954))
  t510 = (0x17 * extract<7:0>(v7954))
  t511 = (0x18 * extract<7:0>(v7954))
  t512 = (0x19 * extract<7:0>(v7954))
  t513 = (0x1a * extract<7:0>(v7954))
  t514 = (0x1b * extract<7:0>(v7954))
  t515 = (0x1c * extract<7:0>(v7954))
  t516 = (0x1d * extract<7:0>(v7954))
  t517 = (0x1e * extract<7:0>(v7954))
  t518 = (0x1f * extract<7:0>(v7954))
  t519 = (0x20 * extract<7:0>(v7954))
  t520 = (0x21 * extract<7:0>(v7954))
  t521 = (0x22 * extract<7:0>(v7954))
  t522 = (0x23 * extract<7:0>(v7954))
  t523 = (0x24 * extract<7:0>(v7954))
  t524 = (0x25 * extract<7:0>(v7954))
  t525 = (0x26 * extract<7:0>(v7954))
  t526 = (0x27 * extract<7:0>(v7954))
  t527 = (0x28 * extract<7:0>(v7954))
  t528 = (0x29 * extract<7:0>(v7954))
  t529 = (0x2a * extract<7:0>(v7954))
  t530 = (0x2b * extract<7:0>(v7954))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142abb733: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bd330c: mov rbp, rsp
    rbp = v2770;

    // 0x140bd3316: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140bd3321: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140bd332a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140bd3332: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140bd335a: mov rdi, rsi
    rdi = v2848;

    // 0x140bd337a: imul rsi, rdi
    rsi = v2871;

    // 0x140bd337e: mov r13, rdi
    r13 = v2850;

    // 0x140bd33cb: mov r11, rax
    r11 = v2960;

    // 0x140bd33d5: mov r8, rdi
    r8 = v2964;

    // 0x140bd33de: sub r8, rcx
    r8 = v2976;

    // 0x140bd33ee: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140bd33fe: add rsi, rcx
    rsi = v3015;

    // 0x140bd3401: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140bd3414: mov rbx, r11
    rbx = v2962;

    // 0x140bd3417: add rsi, r10
    rsi = v3034;

    // 0x140bd341a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140bd3422: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140bd3431: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140bd343d: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140bd3445: mov r8d, dword ptr [r12 + 0x158]
    r8 = t1;

    // 0x140bd344d: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x140bd3495: imul rsi, r13
    rsi = v3158;

    // 0x140bd34c0: mov r11, rdi
    r11 = v3209;

    // 0x140bd34c6: sub r11, r15
    r11 = v3219;

    // 0x140bd34dd: add rsi, r15
    rsi = v3256;

    // 0x140bd34e4: add rsi, r12
    rsi = v3264;

    // 0x140bd351f: imul r10, r13
    r10 = v3325;

    // 0x140bd3523: mov rax, r13
    rax = v2883;

    // 0x140bd354a: mov rsi, rdi
    rsi = v3209;

    // 0x140bd3550: sub rsi, r11
    rsi = v3380;

    // 0x140bd3563: add r10, r11
    r10 = v3406;

    // 0x140bd356a: mov r13, rbx
    r13 = v3059;

    // 0x140bd356d: add r10, r15
    r10 = v3414;

    // 0x140bd35c5: imul rbx, rax
    rbx = v3464;

    // 0x140bd35c9: mov r15, r12
    r15 = v3502;

    // 0x140bd35ea: add rbx, r15
    rbx = v3535;

    // 0x140bd363a: mov rsi, rax
    rsi = v3337;

    // 0x140bd363d: imul r10, rax
    r10 = v3649;

    // 0x140bd3665: mov r11, rdi
    r11 = v3209;

    // 0x140bd366b: sub r11, r15
    r11 = v3704;

    // 0x140bd367e: add r10, r15
    r10 = v3730;

    // 0x140bd3681: mov rbx, r13
    rbx = v3426;

    // 0x140bd3688: add r10, r12
    r10 = v3738;

    // 0x140bd36b5: imul r11, rax
    r11 = v3788;

    // 0x140bd36d9: mov rax, r14
    rax = v2902;

    // 0x140bd36e3: sub rdi, r12
    rdi = v3841;

    // 0x140bd36f6: add r11, r12
    r11 = v3867;

    // 0x140bd36fd: add r11, r15
    r11 = v3875;

    // 0x140bd370a: sub r15d, r8d
    r15 = t2;

    // 0x140bd370d: add r15d, 0xa48eb2a5
    r15 = t3;

    // 0x140bd3718: add r15d, r8d
    r15 = t1;

    // 0x140bd3745: imul r14, rsi
    r14 = v3962;

    // 0x140bd3785: sub r8, r12
    r8 = v4044;

    // 0x140bd3798: add r14, r12
    r14 = v4070;

    // 0x140bd37a3: add r14, r13
    r14 = v4078;

    // 0x140bd37db: imul rcx, rsi
    rcx = v4159;

    // 0x140bd3813: sub r13, r12
    r13 = v4219;

    // 0x140bd3826: add rcx, r12
    rcx = v4245;

    // 0x140bd3836: mov rdi, rdx
    rdi = v4263;

    // 0x140bd3847: mov rax, qword ptr [rbp - 0x68]
    rax = v3084;

    // 0x140bd384b: mov r12, rax
    r12 = v4279;

    // 0x140bd384e: xor r12, r13
    r12 = v4277;

    // 0x140bd3855: mov rcx, r12
    rcx = v4290;

    // 0x140bd385c: mov rdx, r12
    rdx = v4290;

    // 0x140bd3866: add rdi, r8
    rdi = v4271;

    // 0x140bd387e: mov r12, rax
    r12 = v4279;

    // 0x140bd3881: mov r9, rax
    r9 = v4279;

    // 0x140bd3884: xor r12, r8
    r12 = v4349;

    // 0x140bd388b: mov rcx, r12
    rcx = v4362;

    // 0x140bd3892: mov r13, r12
    r13 = v4362;

    // 0x140bd38bd: xor rax, r12
    rax = v4419;

    // 0x140bd38c4: mov rcx, rax
    rcx = v4428;

    // 0x140bd38cb: mov r13, rax
    r13 = v4428;

    // 0x140bd38dc: mov rax, qword ptr [rbp - 0x70]
    rax = v3602;

    // 0x140bd3907: mov rax, r9
    rax = v4353;

    // 0x140bd390a: xor rax, r12
    rax = v4523;

    // 0x140bd3911: mov rcx, rax
    rcx = v4534;

    // 0x140bd3918: mov r13, rax
    r13 = v4534;

    // 0x140bd392c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3568;

    // 0x140bd396b: mov rsi, r9
    rsi = v4353;

    // 0x140bd396e: xor rsi, rax
    rsi = v4641;

    // 0x140bd3975: mov rcx, rsi
    rcx = v4652;

    // 0x140bd397c: mov r9, rsi
    r9 = v4652;

    // 0x140bd39c2: mov rbx, rax
    rbx = v4742;

    // 0x140bd39d6: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3042;

    // 0x140bd39dd: mov r12, r14
    r12 = v4764;

    // 0x140bd39e0: xor r12, r11
    r12 = t4;

    // 0x140bd39e3: imul r12, r11
    r12 = t5;

    // 0x140bd39e7: mov rcx, r12
    rcx = v4775;

    // 0x140bd39ea: shr rcx, 0x3c
    rcx = t6;

    // 0x140bd39ee: mov r15, r12
    r15 = v4775;

    // 0x140bd39f1: shr r15, 0x20
    r15 = t7;

    // 0x140bd39f5: shr r15, cl
    r15 = t8;

    // 0x140bd3a02: mov rdx, r14
    rdx = v4764;

    // 0x140bd3a05: xor rdx, rax
    rdx = t9;

    // 0x140bd3a08: imul rdx, rax
    rdx = t10;

    // 0x140bd3a0c: mov rcx, rdx
    rcx = v4815;

    // 0x140bd3a0f: shr rcx, 0x3c
    rcx = t11;

    // 0x140bd3a13: mov r10, rdx
    r10 = v4815;

    // 0x140bd3a16: shr r10, 0x20
    r10 = t12;

    // 0x140bd3a1a: shr r10, cl
    r10 = t13;

    // 0x140bd3a1d: xor r15, r12
    r15 = t14;

    // 0x140bd3a20: imul r15, r11
    r15 = t15;

    // 0x140bd3a24: xor r10, rdx
    r10 = t16;

    // 0x140bd3a27: imul r10, rax
    r10 = t17;

    // 0x140bd3a2b: xor r15, r10
    r15 = t18;

    // 0x140bd3a38: xor r11, r15
    r11 = t19;

    // 0x140bd3a45: mov rdx, r14
    rdx = v4764;

    // 0x140bd3a48: xor rdx, rax
    rdx = t20;

    // 0x140bd3a4b: imul rdx, rax
    rdx = t21;

    // 0x140bd3a4f: mov rcx, rdx
    rcx = v4893;

    // 0x140bd3a52: shr rcx, 0x3c
    rcx = t22;

    // 0x140bd3a56: mov r9, rdx
    r9 = v4893;

    // 0x140bd3a59: shr r9, 0x20
    r9 = t23;

    // 0x140bd3a5d: shr r9, cl
    r9 = t24;

    // 0x140bd3a60: xor r9, rdx
    r9 = t25;

    // 0x140bd3a63: imul r9, rax
    r9 = t26;

    // 0x140bd3a67: xor r9, r10
    r9 = t27;

    // 0x140bd3a74: xor r15, r9
    r15 = t28;

    // 0x140bd3a81: mov rdx, r14
    rdx = v4764;

    // 0x140bd3a84: xor rdx, rax
    rdx = t29;

    // 0x140bd3a87: imul rdx, rax
    rdx = t30;

    // 0x140bd3a8b: mov rcx, rdx
    rcx = v4960;

    // 0x140bd3a8e: shr rcx, 0x3c
    rcx = t31;

    // 0x140bd3a92: mov r9, rdx
    r9 = v4960;

    // 0x140bd3a95: shr r9, 0x20
    r9 = t32;

    // 0x140bd3a99: shr r9, cl
    r9 = t33;

    // 0x140bd3a9c: or r15, r11
    r15 = t34;

    // 0x140bd3a9f: xor r9, rdx
    r9 = t35;

    // 0x140bd3aa2: imul r9, rax
    r9 = t36;

    // 0x140bd3aa6: xor r9, r10
    r9 = t37;

    // 0x140bd3ab3: xor rax, r9
    rax = t38;

    // 0x140bd3aba: mov r13, qword ptr [rbp - 0x30]
    r13 = v2820;

    // 0x140bd3ac1: mov rdx, qword ptr [rbp - 8]
    rdx = v3657;

    // 0x140bd3ad5: sub r11, r8
    r11 = v5051;

    // 0x140bd3ad8: imul r11, rcx
    r11 = v5053;

    // 0x140bd3adc: or rax, r15
    rax = t39;

    // 0x140bd3ae4: sete al
    rax = t40;

    // 0x140bd3ae7: and eax, edx
    rax = t41;

    // 0x140bd3ae9: mov rsi, rax
    rsi = v5077;

    // 0x140bd3afa: mov rdx, r14
    rdx = v4764;

    // 0x140bd3afd: xor rdx, rax
    rdx = t42;

    // 0x140bd3b00: imul rdx, rax
    rdx = t43;

    // 0x140bd3b04: mov rcx, rdx
    rcx = v5108;

    // 0x140bd3b07: shr rcx, 0x3c
    rcx = t44;

    // 0x140bd3b0b: mov r9, rdx
    r9 = v5108;

    // 0x140bd3b0e: shr r9, 0x20
    r9 = t45;

    // 0x140bd3b12: shr r9, cl
    r9 = t46;

    // 0x140bd3b15: xor r9, rdx
    r9 = t47;

    // 0x140bd3b18: imul r9, rax
    r9 = t48;

    // 0x140bd3b1c: xor r9, r10
    r9 = t49;

    // 0x140bd3b1f: add r11, r8
    r11 = v5061;

    // 0x140bd3b22: sub r9, r11
    r9 = t50;

    // 0x140bd3b2f: add rdi, r9
    rdi = t51;

    // 0x140bd3b32: imul rdi, rsi
    rdi = t52;

    // 0x140bd3b40: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3117;

    // 0x140bd3b44: mov rdx, rbx
    rdx = v5187;

    // 0x140bd3b47: xor rdx, rax
    rdx = v5185;

    // 0x140bd3b4e: mov rcx, rdx
    rcx = v5198;

    // 0x140bd3b55: mov r12, rdx
    r12 = v5198;

    // 0x140bd3b5f: add rdi, r11
    rdi = t53;

    // 0x140bd3b73: mov r8, rbx
    r8 = v5187;

    // 0x140bd3b76: xor r8, rax
    r8 = v5246;

    // 0x140bd3b7d: mov rcx, r8
    rcx = v5257;

    // 0x140bd3b84: mov rdx, r8
    rdx = v5257;

    // 0x140bd3b95: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3835;

    // 0x140bd3ba8: sub r15, rdi
    r15 = t54;

    // 0x140bd3bd7: mov r9, rbx
    r9 = v5187;

    // 0x140bd3bda: xor r9, rax
    r9 = v5361;

    // 0x140bd3be1: mov rcx, r9
    rcx = v5372;

    // 0x140bd3be8: mov r11, r9
    r11 = v5372;

    // 0x140bd3c1b: mov r11, rbx
    r11 = v5187;

    // 0x140bd3c1e: xor r11, r9
    r11 = v5445;

    // 0x140bd3c25: mov rcx, r11
    rcx = v5456;

    // 0x140bd3c2c: mov r12, r11
    r12 = v5456;

    // 0x140bd3c64: mov r9, rbx
    r9 = v5187;

    // 0x140bd3c67: xor r9, rax
    r9 = v5524;

    // 0x140bd3c6e: mov rcx, r9
    rcx = v5535;

    // 0x140bd3c75: mov r11, r9
    r11 = v5535;

    // 0x140bd3c90: mov r8, r11
    r8 = v5582;

    // 0x140bd3c93: sub r8, rdi
    r8 = t55;

    // 0x140bd3c96: sub r8, r15
    r8 = v5602;

    // 0x140bd3ca3: mov r11, r14
    r11 = v4764;

    // 0x140bd3ca6: xor r11, r9
    r11 = t56;

    // 0x140bd3ca9: imul r11, r9
    r11 = t57;

    // 0x140bd3cad: mov rcx, r11
    rcx = v5629;

    // 0x140bd3cb0: shr rcx, 0x3c
    rcx = t58;

    // 0x140bd3cb4: mov rdx, r11
    rdx = v5629;

    // 0x140bd3cb7: shr rdx, 0x20
    rdx = t59;

    // 0x140bd3cbb: shr rdx, cl
    rdx = t60;

    // 0x140bd3cc8: add rsi, r8
    rsi = t61;

    // 0x140bd3ccb: xor rdx, r11
    rdx = t62;

    // 0x140bd3cce: imul rdx, r9
    rdx = t63;

    // 0x140bd3cdc: mov r9, r14
    r9 = v4764;

    // 0x140bd3cdf: xor r9, r8
    r9 = t64;

    // 0x140bd3ce2: imul r9, r8
    r9 = t65;

    // 0x140bd3ce6: mov rcx, r9
    rcx = v5690;

    // 0x140bd3ce9: shr rcx, 0x3c
    rcx = t66;

    // 0x140bd3ced: mov r11, r9
    r11 = v5690;

    // 0x140bd3cf0: shr r11, 0x20
    r11 = t67;

    // 0x140bd3cf4: shr r11, cl
    r11 = t68;

    // 0x140bd3cf7: xor r11, r9
    r11 = t69;

    // 0x140bd3cfa: imul r11, r8
    r11 = t70;

    // 0x140bd3cfe: xor r11, rdx
    r11 = t71;

    // 0x140bd3d0b: xor r8, r11
    r8 = t72;

    // 0x140bd3d18: mov r12, r14
    r12 = v4764;

    // 0x140bd3d1b: xor r12, r9
    r12 = t73;

    // 0x140bd3d1e: imul r12, r9
    r12 = t74;

    // 0x140bd3d22: mov rcx, r12
    rcx = v5757;

    // 0x140bd3d25: shr rcx, 0x3c
    rcx = t75;

    // 0x140bd3d29: mov r11, r12
    r11 = v5757;

    // 0x140bd3d2c: shr r11, 0x20
    r11 = t76;

    // 0x140bd3d30: shr r11, cl
    r11 = t77;

    // 0x140bd3d33: xor r11, r12
    r11 = t78;

    // 0x140bd3d36: imul r11, r9
    r11 = t79;

    // 0x140bd3d3a: xor r11, rdx
    r11 = t80;

    // 0x140bd3d47: mov r12, r14
    r12 = v4764;

    // 0x140bd3d4a: xor r12, r9
    r12 = t81;

    // 0x140bd3d4d: imul r12, r9
    r12 = t82;

    // 0x140bd3d51: mov rcx, r12
    rcx = v5815;

    // 0x140bd3d54: shr rcx, 0x3c
    rcx = t83;

    // 0x140bd3d58: mov r13, r12
    r13 = v5815;

    // 0x140bd3d5b: shr r13, 0x20
    r13 = t84;

    // 0x140bd3d5f: shr r13, cl
    r13 = t85;

    // 0x140bd3d6c: xor rcx, r11
    rcx = t86;

    // 0x140bd3d6f: or rcx, r8
    rcx = t87;

    // 0x140bd3d72: xor r13, r12
    r13 = t88;

    // 0x140bd3d75: imul r13, r9
    r13 = t89;

    // 0x140bd3d79: xor r13, rdx
    r13 = t90;

    // 0x140bd3d86: xor r9, r13
    r9 = t91;

    // 0x140bd3d94: mov r13, qword ptr [rbp - 0x18]
    r13 = v3746;

    // 0x140bd3da3: add r8, rdi
    r8 = v5227;

    // 0x140bd3db0: sub r11, r8
    r11 = t92;

    // 0x140bd3dc2: or r9, rcx
    r9 = t93;

    // 0x140bd3dca: sete bl
    rbx = t94;

    // 0x140bd3dda: mov rax, r14
    rax = v4764;

    // 0x140bd3ddd: xor rax, r9
    rax = t95;

    // 0x140bd3de0: imul rax, r9
    rax = t96;

    // 0x140bd3de4: mov rcx, rax
    rcx = v5979;

    // 0x140bd3de7: shr rcx, 0x3c
    rcx = t97;

    // 0x140bd3deb: mov r13, rax
    r13 = v5979;

    // 0x140bd3dee: shr r13, 0x20
    r13 = t98;

    // 0x140bd3df2: shr r13, cl
    r13 = t99;

    // 0x140bd3df5: xor r13, rax
    r13 = t100;

    // 0x140bd3df8: imul r13, r9
    r13 = t101;

    // 0x140bd3dfc: xor r13, rdx
    r13 = t102;

    // 0x140bd3e06: sub r13, rdi
    r13 = t103;

    // 0x140bd3e09: sub r13, r15
    r13 = v6037;

    // 0x140bd3e0c: sub r13, rsi
    r13 = v6045;

    // 0x140bd3e0f: sub r13, r11
    r13 = v6053;

    // 0x140bd3e1c: add rax, r13
    rax = t104;

    // 0x140bd3e1f: add r8, qword ptr [rbp - 0x88]
    r8 = t105;

    // 0x140bd3e26: add r8, r11
    r8 = v6079;

    // 0x140bd3e33: add rcx, r8
    rcx = t106;

    // 0x140bd3e41: add rcx, rax
    rcx = v6097;

    // 0x140bd3e48: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4725;

    // 0x140bd3e4f: or r11, qword ptr [rbp - 0x28]
    r11 = v6139;

    // 0x140bd3e5a: or r11, qword ptr [rbp - 0x38]
    r11 = v6148;

    // 0x140bd3e5e: mov r15, qword ptr [rbp - 0x50]
    r15 = v2805;

    // 0x140bd3e62: mov rax, qword ptr [rbp - 0x10]
    rax = v3117;

    // 0x140bd3e66: sub rax, r15
    rax = t107;

    // 0x140bd3e69: mov rcx, qword ptr [rbp - 8]
    rcx = v5077;

    // 0x140bd3e6d: or rcx, qword ptr [rbp - 0x20]
    rcx = t108;

    // 0x140bd3e75: or r11, rcx
    r11 = t109;

    // 0x140bd3e78: or r11, r10
    r11 = v6194;

    // 0x140bd3e7b: imul r11, rax
    r11 = t110;

    // 0x140bd3e89: and rax, r14
    rax = t111;

    // 0x140bd3e8c: add rax, rax
    rax = t112;

    // 0x140bd3e99: add r8, r14
    r8 = t113;

    // 0x140bd3e9c: mov rdx, r8
    rdx = v6231;

    // 0x140bd3e9f: sub rdx, rax
    rdx = t114;

    // 0x140bd3ea2: mov rax, r14
    rax = v4764;

    // 0x140bd3ea5: shr rax, 0x25
    rax = t115;

    // 0x140bd3ea9: mov r9, r14
    r9 = v4764;

    // 0x140bd3eac: shr r14, 0x24
    r14 = t116;

    // 0x140bd3eb0: and r14d, 0x6e8fe3f
    r14 = t117;

    // 0x140bd3eb7: sub eax, r14d
    rax = t118;

    // 0x140bd3eba: or rbx, r12
    rbx = v5933;

    // 0x140bd3ebd: mov r12, rbx
    r12 = v6284;

    // 0x140bd3eca: and r9, r10
    r9 = t119;

    // 0x140bd3ecd: mov rcx, rdx
    rcx = v6241;

    // 0x140bd3ed0: and rcx, r10
    rcx = t120;

    // 0x140bd3ed3: and r8, r10
    r8 = t121;

    // 0x140bd3ed9: adc eax, 0
    rax = t122;

    // 0x140bd3edc: dec rdx
    rdx = t123;

    // 0x140bd3edf: and rdx, r10
    rdx = t124;

    // 0x140bd3ee7: setne bl
    rbx = t125;

    // 0x140bd3eed: sbb eax, 0
    rax = t126;

    // 0x140bd3ef0: lea r8d, [rax + 0x3747f1f]
    r8 = t127;

    // 0x140bd3ef7: add eax, ebx
    rax = t128;

    // 0x140bd3ef9: mov ebx, r8d
    rbx = t127;

    // 0x140bd3efc: or ebx, 0xf
    rbx = t129;

    // 0x140bd3f02: sbb eax, ebx
    rax = t130;

    // 0x140bd3f0e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4319;

    // 0x140bd3f12: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4101;

    // 0x140bd3f1d: add eax, 0x3747f2e
    rax = t131;

    // 0x140bd3f22: shl rax, 0x25
    rax = t132;

    // 0x140bd3f26: shl r8, 0x25
    r8 = t133;

    // 0x140bd3f2a: or r8, rcx
    r8 = t134;

    // 0x140bd3f31: sub rcx, r15
    rcx = t135;

    // 0x140bd3f34: add rcx, rax
    rcx = t136;

    // 0x140bd3f37: sub rcx, r11
    rcx = t137;

    // 0x140bd3f3e: add rcx, r11
    rcx = v6208;

    // 0x140bd3f41: add rcx, r15
    rcx = t138;

    // 0x140bd3f44: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x140bd3f48: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6120;

    // 0x140bd3f5d: mov r14, qword ptr [rbp - 0x30]
    r14 = v2820;

    // 0x140bd3f64: mov rax, qword ptr [rbp - 0x58]
    rax = v3002;

    // 0x140bd3f68: mov r8, qword ptr [rbp - 0x60]
    r8 = v2818;

    // 0x140bd3f6c: sub rax, r8
    rax = t139;

    // 0x140bd3f6f: sub rax, rcx
    rax = t140;

    // 0x140bd3f7c: add rdx, rax
    rdx = t141;

    // 0x140bd3f7f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4742;

    // 0x140bd3f86: mov r9, r10
    r9 = v6591;

    // 0x140bd3f9a: lea r15, [rcx + r9]
    r15 = v6554;

    // 0x140bd3fc6: add rax, rsi
    rax = v6634;

    // 0x140bd3fc9: imul rax, qword ptr [rbp - 0x20]
    rax = v6636;

    // 0x140bd3fe2: imul rax, qword ptr [rbp - 8]
    rax = t142;

    // 0x140bd3feb: sub rsi, rax
    rsi = t143;

    // 0x140bd3ff8: add r11, rsi
    r11 = t144;

    // 0x140bd3ffb: mov rax, qword ptr [rbp - 0x28]
    rax = v5318;

    // 0x140bd4007: sub rsi, r11
    rsi = v6692;

    // 0x140bd4014: add rbx, rsi
    rbx = t145;

    // 0x140bd4017: mov r13, qword ptr [rbp - 0x90]
    r13 = v5564;

    // 0x140bd4026: or r13, rax
    r13 = v6710;

    // 0x140bd4039: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6176;

    // 0x140bd403d: imul rdi, rbx
    rdi = t146;

    // 0x140bd4041: sub rax, rdi
    rax = t147;

    // 0x140bd404e: add r15, rax
    r15 = t148;

    // 0x140bd4051: sub rdx, rdi
    rdx = t149;

    // 0x140bd4054: sub rdx, r9
    rdx = v6810;

    // 0x140bd405a: add rcx, r9
    rcx = v6826;

    // 0x140bd405d: add rcx, rdi
    rcx = t150;

    // 0x140bd4064: sub rdx, r15
    rdx = v6818;

    // 0x140bd4067: add rcx, r15
    rcx = v6842;

    // 0x140bd4074: add rax, rcx
    rax = t151;

    // 0x140bd407f: add rax, rdx
    rax = v6872;

    // 0x140bd4082: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x140bd4097: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3071;

    // 0x140bd409e: sub rdx, rax
    rdx = t152;

    // 0x140bd40ab: add rcx, rdx
    rcx = t153;

    // 0x140bd40ae: mov rdx, r10
    rdx = v6591;

    // 0x140bd40c2: add rax, rdx
    rax = v6918;

    // 0x140bd40d5: imul r9, rbx
    r9 = t154;

    // 0x140bd40e9: sub rdi, r9
    rdi = t155;

    // 0x140bd40f6: add r15, rdi
    r15 = t156;

    // 0x140bd40f9: sub rcx, r9
    rcx = t157;

    // 0x140bd40fc: sub rcx, rdx
    rcx = v7025;

    // 0x140bd40ff: add r9, rax
    r9 = t158;

    // 0x140bd4106: sub rcx, r15
    rcx = v7033;

    // 0x140bd4109: add r9, r15
    r9 = v7041;

    // 0x140bd4116: add rax, r9
    rax = t159;

    // 0x140bd411d: add rax, rcx
    rax = v7071;

    // 0x140bd4127: mov r14, r8
    r14 = v6903;

    // 0x140bd412a: mov r15, qword ptr [rbp - 0x80]
    r15 = t160;

    // 0x140bd412e: mov rcx, r10
    rcx = v6591;

    // 0x140bd4143: mov r9, qword ptr [rbp - 0x68]
    r9 = v3084;

    // 0x140bd4147: mov r12, qword ptr [rbp - 0x70]
    r12 = v3602;

    // 0x140bd414b: add r9, r12
    r9 = v7120;

    // 0x140bd4152: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3464;

    // 0x140bd4159: mov rdx, r11
    rdx = v7134;

    // 0x140bd415c: sub rdx, rcx
    rdx = v7136;

    // 0x140bd415f: imul rdx, rbx
    rdx = t161;

    // 0x140bd4163: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3502;

    // 0x140bd416a: mov rdi, r8
    rdi = v7150;

    // 0x140bd416d: sub rdi, rcx
    rdi = v7152;

    // 0x140bd4170: sub rdi, rdx
    rdi = t162;

    // 0x140bd4173: sub r9, rcx
    r9 = v7122;

    // 0x140bd4176: sub r9, rdx
    r9 = t163;

    // 0x140bd4179: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3541;

    // 0x140bd4180: add rcx, rbx
    rcx = v7186;

    // 0x140bd4183: add rcx, rdx
    rcx = t164;

    // 0x140bd418a: sub r9, rdi
    r9 = v7178;

    // 0x140bd418d: add rcx, rdi
    rcx = v7196;

    // 0x140bd4190: mov r10, qword ptr [rbp - 0x38]
    r10 = v6291;

    // 0x140bd4198: add rcx, r9
    rcx = v7216;

    // 0x140bd41a2: mov rdx, r15
    rdx = v7108;

    // 0x140bd41a5: sub r11, r15
    r11 = v7134;

    // 0x140bd41a8: imul r11, qword ptr [rbp - 0x10]
    r11 = t165;

    // 0x140bd41ad: mov r9, r8
    r9 = v7150;

    // 0x140bd41b0: sub r9, r15
    r9 = v7263;

    // 0x140bd41b3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x140bd41ba: mov r8, qword ptr [rbp - 0x48]
    r8 = v6462;

    // 0x140bd41be: shr r8, cl
    r8 = t166;

    // 0x140bd41c1: sub r9, r11
    r9 = t167;

    // 0x140bd41c8: add r8, r12
    r8 = t168;

    // 0x140bd41cb: sub r8, r15
    r8 = v7303;

    // 0x140bd41ce: sub r8, r11
    r8 = t169;

    // 0x140bd41d1: sub r8, r9
    r8 = v7319;

    // 0x140bd41d8: add rdx, rbx
    rdx = v7186;

    // 0x140bd41db: add rdx, r11
    rdx = t170;

    // 0x140bd41de: add rdx, r9
    rdx = v7347;

    // 0x140bd41e1: add rdx, r8
    rdx = v7355;

    // 0x140bd41eb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5582;

    // 0x140bd41ef: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6019;

    // 0x140bd41f6: sub rdi, rdx
    rdi = t171;

    // 0x140bd4203: add rcx, rdi
    rcx = t172;

    // 0x140bd420d: mov rdi, rdx
    rdi = v7404;

    // 0x140bd421d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5961;

    // 0x140bd4228: add rdx, rcx
    rdx = v7416;

    // 0x140bd4232: mov r8, qword ptr [rbp - 0x50]
    r8 = v6747;

    // 0x140bd4236: sub rsi, r8
    rsi = v6727;

    // 0x140bd4243: add rcx, rsi
    rcx = t173;

    // 0x140bd424e: sub rsi, rcx
    rsi = v7451;

    // 0x140bd425b: add rdx, rsi
    rdx = t174;

    // 0x140bd4262: add rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x140bd426a: add rax, qword ptr [rbp - 8]
    rax = t175;

    // 0x140bd426e: add rax, qword ptr [rbp - 0x58]
    rax = v7511;

    // 0x140bd4272: add rax, r8
    rax = v7519;

    // 0x140bd4275: add rax, rcx
    rax = v7527;

    // 0x140bd4278: add rax, rdx
    rax = v7535;

    // 0x140bd4285: add rcx, rax
    rcx = t176;

    // 0x140bd4288: add rcx, qword ptr [rbp - 0x18]
    rcx = t177;

    // 0x140bd428c: mov r12, r14
    r12 = v7102;

    // 0x140bd4296: pop rbp
    rbp = v2057;

    // 0x1403e5fef: mov rsp, r12
    rsp = v7569;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6516;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6895;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7083;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7230;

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
    rdx = v7363;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7627;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7603;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7597;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t1;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3097;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v7798;

    // 0x1401c0827: imul r8, rdx
    r8 = t178;

    // 0x1401c082b: mov r13, r8
    r13 = v7808;

    // 0x1401c082e: shr r13, 0x20
    r13 = t179;

    // 0x1401c0832: mov rcx, r8
    rcx = v7808;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t180;

    // 0x1401c0839: shr r13, cl
    r13 = t181;

    // 0x1401c083c: xor r13, r8
    r13 = t182;

    // 0x1401c083f: imul r13, rdx
    r13 = t183;

    // 0x1401c0843: xor r13, rbx
    r13 = t184;

    // 0x1401c0850: imul rcx, r13
    rcx = t185;

    // 0x1401c085e: xor r14, rcx
    r14 = t186;

    // 0x1401c0861: imul r14, rax
    r14 = t187;

    // 0x1401c086f: imul rax, r13
    rax = t188;

    // 0x1401c087a: neg rax
    rax = t189;

    // 0x1401c088b: imul rax, r13
    rax = t190;

    // 0x1401c0896: neg rax
    rax = t191;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t192;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t193;

    // 0x1401c08b8: xor rbp, rax
    rbp = t194;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7890;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t195;

    // 0x1401c08d0: sub rax, r12
    rax = t196;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7925;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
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
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140408f8a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142abb744: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142abb755: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bd330b: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bd331a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0x51;
    *(uint8_t*)0x7fff001fedad = 0x51;
    *(uint8_t*)0x7fff001fedac = 0xd0;
    *(uint8_t*)0x7fff001fedab = 0x53;
    *(uint8_t*)0x7fff001fedaa = 0x17;
    *(uint8_t*)0x7fff001feda9 = 0xf4;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140bd3326: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t281;
    *(uint8_t*)0x7fff001fede6 = t282;
    *(uint8_t*)0x7fff001fede5 = t283;
    *(uint8_t*)0x7fff001fede4 = t284;
    *(uint8_t*)0x7fff001fede3 = t285;
    *(uint8_t*)0x7fff001fede2 = t286;
    *(uint8_t*)0x7fff001fede1 = t287;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140bd3353: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6e55fd42a699c548;

    // 0x140bd338e: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xfbfaaa6d53ec5cee;

    // 0x140bd33c5: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xe7c4b1d92b6fb420;

    // 0x140bd33f3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t288;
    *(uint8_t*)0x7fff001fedde = t289;
    *(uint8_t*)0x7fff001feddd = t290;
    *(uint8_t*)0x7fff001feddc = t291;
    *(uint8_t*)0x7fff001feddb = t292;
    *(uint8_t*)0x7fff001fedda = t293;
    *(uint8_t*)0x7fff001fedd9 = t294;
    *(uint64_t*)0x7fff001fedd8 = v3002;

    // 0x140bd33fa: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x140bd3409: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t295;
    *(uint8_t*)0x7fff001fed7e = t296;
    *(uint8_t*)0x7fff001fed7d = t297;
    *(uint8_t*)0x7fff001fed7c = t298;
    *(uint8_t*)0x7fff001fed7b = t299;
    *(uint8_t*)0x7fff001fed7a = t300;
    *(uint8_t*)0x7fff001fed79 = t301;
    *(uint64_t*)0x7fff001fed78 = v3042;

    // 0x140bd342a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t302;
    *(uint8_t*)0x7fff001fed46 = t303;
    *(uint8_t*)0x7fff001fed45 = t304;
    *(uint8_t*)0x7fff001fed44 = t305;
    *(uint8_t*)0x7fff001fed43 = t306;
    *(uint8_t*)0x7fff001fed42 = t307;
    *(uint8_t*)0x7fff001fed41 = t308;
    *(uint64_t*)0x7fff001fed40 = v3071;

    // 0x140bd3439: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3084;

    // 0x140bd3445: mov r8d, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t309;

    // 0x140bd3455: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t310;
    *(uint8_t*)0x7fff001fedb6 = t311;
    *(uint8_t*)0x7fff001fedb5 = t312;
    *(uint8_t*)0x7fff001fedb4 = t313;
    *(uint8_t*)0x7fff001fedb3 = t314;
    *(uint8_t*)0x7fff001fedb2 = t315;
    *(uint8_t*)0x7fff001fedb1 = t316;
    *(uint64_t*)0x7fff001fedb0 = v3102;

    // 0x140bd3467: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3117;

    // 0x140bd34c9: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140bd34f1: mov qword ptr [r11 + rsi], r10
    *(uint8_t*)0x7fff001ff03f = t317;
    *(uint8_t*)0x7fff001ff03e = t318;
    *(uint8_t*)0x7fff001ff03d = t319;
    *(uint8_t*)0x7fff001ff03c = t320;
    *(uint8_t*)0x7fff001ff03b = t321;
    *(uint8_t*)0x7fff001ff03a = t322;
    *(uint8_t*)0x7fff001ff039 = t323;
    *(uint64_t*)0x7fff001ff038 = v3097;

    // 0x140bd359a: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x57;
    *(uint8_t*)0x7fff001fed56 = 0x2;
    *(uint8_t*)0x7fff001fed55 = 0x7a;
    *(uint8_t*)0x7fff001fed54 = 0xc1;
    *(uint8_t*)0x7fff001fed53 = 0x95;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0x72;
    *(uint64_t*)0x7fff001fed50 = v3464;

    // 0x140bd35be: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0xd;
    *(uint8_t*)0x7fff001fed4e = 0xa6;
    *(uint8_t*)0x7fff001fed4d = 0xf3;
    *(uint8_t*)0x7fff001fed4c = 0x6f;
    *(uint8_t*)0x7fff001fed4b = 0x5;
    *(uint8_t*)0x7fff001fed4a = 0xd2;
    *(uint8_t*)0x7fff001fed49 = 0x8e;
    *(uint64_t*)0x7fff001fed48 = v3502;

    // 0x140bd35e0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xa8;
    *(uint8_t*)0x7fff001fed5e = 0xfd;
    *(uint8_t*)0x7fff001fed5d = 0x85;
    *(uint8_t*)0x7fff001fed5c = 0x3e;
    *(uint8_t*)0x7fff001fed5b = 0x6a;
    *(uint8_t*)0x7fff001fed5a = 0xbc;
    *(uint8_t*)0x7fff001fed59 = 0x8d;
    *(uint64_t*)0x7fff001fed58 = v3541;

    // 0x140bd35ed: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3568;

    // 0x140bd35fb: mov qword ptr [r15 + r10], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3568;

    // 0x140bd360c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x57;
    *(uint8_t*)0x7fff001fedc6 = 0x2;
    *(uint8_t*)0x7fff001fedc5 = 0x7a;
    *(uint8_t*)0x7fff001fedc4 = 0xc1;
    *(uint8_t*)0x7fff001fedc3 = 0x95;
    *(uint8_t*)0x7fff001fedc2 = 0x43;
    *(uint8_t*)0x7fff001fedc1 = 0x72;
    *(uint64_t*)0x7fff001fedc0 = v3602;

    // 0x140bd370a: sub r15d, r8d
    *(bytes<0>*)<sym> = t324;

    // 0x140bd370d: add r15d, 0xa48eb2a5
    *(bytes<0>*)<sym> = t325;

    // 0x140bd3749: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3657;

    // 0x140bd3771: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3835;

    // 0x140bd379f: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3746;

    // 0x140bd37a6: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xe6;
    *(uint8_t*)0x7fff001fed6e = 0xc3;
    *(uint8_t*)0x7fff001fed6d = 0x4c;
    *(uint8_t*)0x7fff001fed6c = 0x6a;
    *(uint8_t*)0x7fff001fed6b = 0xbd;
    *(uint8_t*)0x7fff001fed6a = 0xa3;
    *(uint8_t*)0x7fff001fed69 = 0x7;
    *(uint64_t*)0x7fff001fed68 = v4101;

    // 0x140bd37c7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xb9;
    *(uint8_t*)0x7fff001fee06 = 0xb0;
    *(uint8_t*)0x7fff001fee05 = 0x8c;
    *(uint8_t*)0x7fff001fee04 = 0xc9;
    *(uint8_t*)0x7fff001fee03 = 0x62;
    *(uint8_t*)0x7fff001fee02 = 0x99;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x140bd3869: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4319;

    // 0x140bd38e0: add qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t326;
    *(uint8_t*)0x7fff001fedb6 = t327;
    *(uint8_t*)0x7fff001fedb5 = t328;
    *(uint8_t*)0x7fff001fedb4 = t329;
    *(uint8_t*)0x7fff001fedb3 = t330;
    *(uint8_t*)0x7fff001fedb2 = t331;
    *(uint8_t*)0x7fff001fedb1 = t332;
    *(uint64_t*)0x7fff001fedb0 = t160;

    // 0x140bd38f9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4510;

    // 0x140bd3930: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4565;

    // 0x140bd3950: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4612;

    // 0x140bd3990: mov dword ptr [rcx + r11], r15d
    *(uint8_t*)0x7fff001ff023 = t271;
    *(uint8_t*)0x7fff001ff022 = t272;
    *(uint8_t*)0x7fff001ff021 = t273;
    *(uint8_t*)0x7fff001ff020 = t333;
    *(uint32_t*)0x7fff001ff020 = v3099;

    // 0x140bd39aa: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe54e5957a534650d;

    // 0x140bd39b0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4725;

    // 0x140bd39c5: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4742;

    // 0x140bd3ac7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5033;

    // 0x140bd3ae7: and eax, edx
    *(bytes<0>*)<sym> = t334;

    // 0x140bd3aec: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t335;
    *(uint8_t*)0x7fff001fee2e = t336;
    *(uint8_t*)0x7fff001fee2d = t337;
    *(uint8_t*)0x7fff001fee2c = t338;
    *(uint8_t*)0x7fff001fee2b = t339;
    *(uint8_t*)0x7fff001fee2a = t340;
    *(uint8_t*)0x7fff001fee29 = t341;
    *(uint64_t*)0x7fff001fee28 = v5077;

    // 0x140bd3bae: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5318;

    // 0x140bd3bc6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x642c0230c0c77d6;

    // 0x140bd3c0b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9007e151f087531d;

    // 0x140bd3c4a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x866a5db7b74dcc2f;

    // 0x140bd3c8c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xea;
    *(uint8_t*)0x7fff001fedf6 = 0x35;
    *(uint8_t*)0x7fff001fedf5 = 0xc;
    *(uint8_t*)0x7fff001fedf4 = 0x10;
    *(uint8_t*)0x7fff001fedf3 = 0xb0;
    *(uint8_t*)0x7fff001fedf2 = 0x61;
    *(uint8_t*)0x7fff001fedf1 = 0x85;
    *(uint64_t*)0x7fff001fedf0 = v5582;

    // 0x140bd3d89: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5564;

    // 0x140bd3dbb: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5933;

    // 0x140bd3dff: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t342;
    *(uint8_t*)0x7fff001fed86 = t343;
    *(uint8_t*)0x7fff001fed85 = t344;
    *(uint8_t*)0x7fff001fed84 = t345;
    *(uint8_t*)0x7fff001fed83 = t346;
    *(uint8_t*)0x7fff001fed82 = t347;
    *(uint8_t*)0x7fff001fed81 = t348;
    *(uint64_t*)0x7fff001fed80 = v6019;

    // 0x140bd3e36: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5961;

    // 0x140bd3e44: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t349;
    *(uint8_t*)0x7fff001fee1e = t350;
    *(uint8_t*)0x7fff001fee1d = t351;
    *(uint8_t*)0x7fff001fee1c = t352;
    *(uint8_t*)0x7fff001fee1b = t353;
    *(uint8_t*)0x7fff001fee1a = t354;
    *(uint8_t*)0x7fff001fee19 = t355;
    *(uint64_t*)0x7fff001fee18 = v6120;

    // 0x140bd3e71: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
    *(uint64_t*)0x7fff001fee20 = v6176;

    // 0x140bd3eb0: and r14d, 0x6e8fe3f
    *(bytes<0>*)<sym> = t363;

    // 0x140bd3eb7: sub eax, r14d
    *(bytes<0>*)<sym> = t364;

    // 0x140bd3ed6: cmp r8, r9
    *(bytes<0>*)<sym> = t365;

    // 0x140bd3ed9: adc eax, 0
    *(bytes<0>*)<sym> = t366;

    // 0x140bd3ee4: cmp rdx, r10
    *(bytes<0>*)<sym> = t367;

    // 0x140bd3eea: cmp r8, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x140bd3eed: sbb eax, 0
    *(bytes<0>*)<sym> = t369;

    // 0x140bd3ef0: lea r8d, [rax + 0x3747f1f]
    *(bytes<0>*)<sym> = t370;

    // 0x140bd3ef7: add eax, ebx
    *(bytes<0>*)<sym> = t371;

    // 0x140bd3efc: or ebx, 0xf
    *(bytes<0>*)<sym> = t372;

    // 0x140bd3eff: cmp rdx, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x140bd3f02: sbb eax, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x140bd3f19: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6424;

    // 0x140bd3f1d: add eax, 0x3747f2e
    *(bytes<0>*)<sym> = t375;

    // 0x140bd3f2d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t376;
    *(uint8_t*)0x7fff001fedee = t377;
    *(uint8_t*)0x7fff001feded = t378;
    *(uint8_t*)0x7fff001fedec = t379;
    *(uint8_t*)0x7fff001fedeb = t380;
    *(uint8_t*)0x7fff001fedea = t381;
    *(uint8_t*)0x7fff001fede9 = t382;
    *(uint64_t*)0x7fff001fede8 = v6462;

    // 0x140bd3f4c: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t383;
    *(uint8_t*)0x7fff001fee46 = t384;
    *(uint8_t*)0x7fff001fee45 = t385;
    *(uint8_t*)0x7fff001fee44 = t386;
    *(uint8_t*)0x7fff001fee43 = t387;
    *(uint8_t*)0x7fff001fee42 = t388;
    *(uint8_t*)0x7fff001fee41 = t389;
    *(uint64_t*)0x7fff001fee40 = v6526;

    // 0x140bd3f4f: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
    *(uint64_t*)0x7fff001fee48 = v6516;

    // 0x140bd3fce: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x4c;
    *(uint8_t*)0x7fff001fee16 = 0xf2;
    *(uint8_t*)0x7fff001fee15 = 0x20;
    *(uint8_t*)0x7fff001fee14 = 0xb4;
    *(uint8_t*)0x7fff001fee13 = 0x4e;
    *(uint8_t*)0x7fff001fee12 = 0xc2;
    *(uint8_t*)0x7fff001fee11 = 0x27;
    *(uint64_t*)0x7fff001fee10 = v6644;

    // 0x140bd3fe7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t397;
    *(uint8_t*)0x7fff001fee2e = t398;
    *(uint8_t*)0x7fff001fee2d = t399;
    *(uint8_t*)0x7fff001fee2c = t400;
    *(uint8_t*)0x7fff001fee2b = t401;
    *(uint8_t*)0x7fff001fee2a = t402;
    *(uint8_t*)0x7fff001fee29 = t403;
    *(uint64_t*)0x7fff001fee28 = v6677;

    // 0x140bd4003: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6712;

    // 0x140bd4022: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6747;

    // 0x140bd4077: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6291;

    // 0x140bd4086: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
    *(uint64_t*)0x7fff001fee70 = v6895;

    // 0x140bd4120: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v7083;

    // 0x140bd419b: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
    *(uint64_t*)0x7fff001fef30 = v7230;

    // 0x140bd41e4: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v7363;

    // 0x140bd422b: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7430;

    // 0x1403e5ff2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x1403e5ff7;

    // 0x1403e5fff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x1403e6003;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t432;
    *(uint8_t*)0x7fff001feff6 = t433;
    *(uint8_t*)0x7fff001feff5 = t434;
    *(uint8_t*)0x7fff001feff4 = t435;
    *(uint8_t*)0x7fff001feff3 = t436;
    *(uint8_t*)0x7fff001feff2 = t437;
    *(uint8_t*)0x7fff001feff1 = t438;
    *(uint64_t*)0x7fff001feff0 = v7633;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t439;
    *(uint8_t*)0x7fff001fefee = t440;
    *(uint8_t*)0x7fff001fefed = t441;
    *(uint8_t*)0x7fff001fefec = t442;
    *(uint8_t*)0x7fff001fefeb = t443;
    *(uint8_t*)0x7fff001fefea = t444;
    *(uint8_t*)0x7fff001fefe9 = t445;
    *(uint64_t*)0x7fff001fefe8 = v7609;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t446;
    *(uint8_t*)0x7fff001fefe6 = t447;
    *(uint8_t*)0x7fff001fefe5 = t448;
    *(uint8_t*)0x7fff001fefe4 = t449;
    *(uint8_t*)0x7fff001fefe3 = t450;
    *(uint8_t*)0x7fff001fefe2 = t451;
    *(uint8_t*)0x7fff001fefe1 = t452;
    *(uint64_t*)0x7fff001fefe0 = v7631;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7607;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t453;
    *(uint8_t*)0x7fff001fefd6 = t454;
    *(uint8_t*)0x7fff001fefd5 = t455;
    *(uint8_t*)0x7fff001fefd4 = t456;
    *(uint8_t*)0x7fff001fefd3 = t457;
    *(uint8_t*)0x7fff001fefd2 = t458;
    *(uint8_t*)0x7fff001fefd1 = t459;
    *(uint64_t*)0x7fff001fefd0 = v7617;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t460;
    *(uint8_t*)0x7fff001fefce = t461;
    *(uint8_t*)0x7fff001fefcd = t462;
    *(uint8_t*)0x7fff001fefcc = t463;
    *(uint8_t*)0x7fff001fefcb = t464;
    *(uint8_t*)0x7fff001fefca = t465;
    *(uint8_t*)0x7fff001fefc9 = t466;
    *(uint64_t*)0x7fff001fefc8 = v7649;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t467;
    *(uint8_t*)0x7fff001fefc6 = t468;
    *(uint8_t*)0x7fff001fefc5 = t469;
    *(uint8_t*)0x7fff001fefc4 = t470;
    *(uint8_t*)0x7fff001fefc3 = t471;
    *(uint8_t*)0x7fff001fefc2 = t472;
    *(uint8_t*)0x7fff001fefc1 = t473;
    *(uint64_t*)0x7fff001fefc0 = v7639;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t474;
    *(uint8_t*)0x7fff001fefbe = t475;
    *(uint8_t*)0x7fff001fefbd = t476;
    *(uint8_t*)0x7fff001fefbc = t477;
    *(uint8_t*)0x7fff001fefbb = t478;
    *(uint8_t*)0x7fff001fefba = t479;
    *(uint8_t*)0x7fff001fefb9 = t480;
    *(uint64_t*)0x7fff001fefb8 = v7647;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t481;
    *(uint8_t*)0x7fff001fef16 = t482;
    *(uint8_t*)0x7fff001fef15 = t483;
    *(uint8_t*)0x7fff001fef14 = t484;
    *(uint8_t*)0x7fff001fef13 = t485;
    *(uint8_t*)0x7fff001fef12 = t486;
    *(uint8_t*)0x7fff001fef11 = t487;
    *(uint64_t*)0x7fff001fef10 = v7653;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t488;
    *(uint8_t*)0xc7ac146427047829 = t488;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t489;
    *(uint8_t*)0xc7ac146427047829 = t489;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t490;
    *(uint8_t*)0xc7ac146427047829 = t490;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t491;
    *(uint8_t*)0xc7ac146427047829 = t491;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t492;
    *(uint8_t*)0xc7ac146427047829 = t492;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t493;
    *(uint8_t*)0xc7ac146427047829 = t493;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t494;
    *(uint8_t*)0xc7ac146427047829 = t494;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t495;
    *(uint8_t*)0xc7ac146427047829 = t495;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t496;
    *(uint8_t*)0xc7ac146427047829 = t496;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t497;
    *(uint8_t*)0xc7ac146427047829 = t497;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t498;
    *(uint8_t*)0xc7ac146427047829 = t498;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t499;
    *(uint8_t*)0xc7ac146427047829 = t499;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t500;
    *(uint8_t*)0xc7ac146427047829 = t500;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t501;
    *(uint8_t*)0xc7ac146427047829 = t501;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t502;
    *(uint8_t*)0xc7ac146427047829 = t502;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t503;
    *(uint8_t*)0xc7ac146427047829 = t503;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t504;
    *(uint8_t*)0xc7ac146427047829 = t504;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t505;
    *(uint8_t*)0xc7ac146427047829 = t505;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t506;
    *(uint8_t*)0xc7ac146427047829 = t506;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t507;
    *(uint8_t*)0xc7ac146427047829 = t507;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t508;
    *(uint8_t*)0xc7ac146427047829 = t508;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t509;
    *(uint8_t*)0xc7ac146427047829 = t509;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t510;
    *(uint8_t*)0xc7ac146427047829 = t510;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t511;
    *(uint8_t*)0xc7ac146427047829 = t511;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t512;
    *(uint8_t*)0xc7ac146427047829 = t512;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t513;
    *(uint8_t*)0xc7ac146427047829 = t513;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t514;
    *(uint8_t*)0xc7ac146427047829 = t514;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t515;
    *(uint8_t*)0xc7ac146427047829 = t515;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t516;
    *(uint8_t*)0xc7ac146427047829 = t516;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t517;
    *(uint8_t*)0xc7ac146427047829 = t517;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t518;
    *(uint8_t*)0xc7ac146427047829 = t518;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t519;
    *(uint8_t*)0xc7ac146427047829 = t519;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t520;
    *(uint8_t*)0xc7ac146427047829 = t520;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t521;
    *(uint8_t*)0xc7ac146427047829 = t521;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t522;
    *(uint8_t*)0xc7ac146427047829 = t522;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t523;
    *(uint8_t*)0xc7ac146427047829 = t523;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t524;
    *(uint8_t*)0xc7ac146427047829 = t524;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t525;
    *(uint8_t*)0xc7ac146427047829 = t525;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t526;
    *(uint8_t*)0xc7ac146427047829 = t526;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t527;
    *(uint8_t*)0xc7ac146427047829 = t527;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t528;
    *(uint8_t*)0xc7ac146427047829 = t528;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t529;
    *(uint8_t*)0xc7ac146427047829 = t529;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t530;
    *(uint8_t*)0xc7ac146427047829 = t530;
```
