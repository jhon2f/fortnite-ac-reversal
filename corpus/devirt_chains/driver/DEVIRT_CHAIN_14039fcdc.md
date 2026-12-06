# Devirtualized pseudocode — chain driver_14039fcdc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039fcdc` |
| seed | `0x48095d1e1a7fc9f5` |
| insns_emulated | `3545` |
| expected_insns | `1039` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048ad1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 6011 |
| stmts after lifting | 2358 |
| constant-only writes before fold | 1351 |
| constant-only writes after fold  | 1351 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 800 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048ad3
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3897)
    t2 = (v4740 ^ v4738)
    t3 = (v4742 * v4738)
    t4 = (v4753 >> 0x3c)
    t5 = (v4762 >> 0x20)
    t6 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
    t7 = (v4771 ^ v4749)
    t8 = (v4811 * v4738)
    t9 = (v4824 ^ v4822)
   t10 = (v4826 * v4822)
   t11 = (v4837 >> 0x3c)
   t12 = (v4846 >> 0x20)
   t13 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t14 = (v4855 ^ v4833)
   t15 = (v4862 * v4822)
   t16 = (v4818 ^ v4869)
   t17 = (v4882 ^ v4880)
   t18 = (v4884 * v4880)
   t19 = (v4895 >> 0x3c)
   t20 = (v4904 >> 0x20)
   t21 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t22 = (v4920 ^ v4873)
   t23 = (v4913 ^ v4891)
   t24 = (v4929 * v4880)
   t25 = (v4936 ^ v4869)
   t26 = (v4947 ^ v4940)
   t27 = (v4949 | v4922)
   t28 = (v4965 ^ v4963)
   t29 = (v4980 * v4963)
   t30 = (v4991 >> 0x3c)
   t31 = (v5000 >> 0x20)
   t32 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t33 = (v5009 ^ v4987)
   t34 = (v5016 * v4963)
   t35 = (v5023 ^ v4869)
   t36 = (v5034 ^ v5027)
   t37 = (v5036 | v4956)
   t38 = concat(0x0, ((v5092 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5098)
   t40 = (v5121 ^ v5119)
   t41 = (v5123 * v5119)
   t42 = (v5134 >> 0x3c)
   t43 = (v5143 >> 0x20)
   t44 = (v5145 >> (zext<64>(extract<7:0>(v5136)) & 0x3f))
   t45 = (v5152 ^ v5130)
   t46 = (v5159 * v5119)
   t47 = (v5166 ^ v4869)
   t48 = (v5196 - v5188)
   t49 = (v5206 + v5198)
   t50 = (v5208 * v5106)
   t51 = (v5216 + v5188)
   t52 = (v5343 - v5260)
   t53 = (v5670 - v5260)
   t54 = (v5741 + v5693)
   t55 = (v5838 - v5830)
   t56 = (v6130 - v5260)
   t57 = (v6169 + v6161)
   t58 = (v5830 + v4560)
   t59 = (v6187 + v6199)
   t60 = zext<?>(v6230)
   t61 = zext<?>(v6233)
   t62 = zext<?>(v6241)
   t63 = zext<?>(v6252)
   t64 = zext<?>(v6257)
   t65 = zext<?>(v6265)
   t66 = zext<?>(v6274)
   t67 = zext<?>(v6283)
   t68 = zext<?>(v6292)
   t69 = (v6300 >> 0x16)
   t70 = (v6309 >> 0x15)
   t71 = zext<?>(v6318)
   t72 = concat(0x0, ((v6335 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, (((~(v6352) & ~(v6356)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v6360)
   t75 = zext<?>(v6371)
   t76 = zext<?>(v6376)
   t77 = zext<?>(v6384)
   t78 = zext<?>(v6393)
   t79 = zext<?>(v6402)
   t80 = (v6394 << 0x16)
   t81 = (v6293 | v6410)
   t82 = (v6424 >> 0x2c)
   t83 = (v6228 >> 0x2b)
   t84 = zext<?>(v6440)
   t85 = concat(0x0, ((v6460 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v6464)
   t87 = concat(0x0, ((v6481 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v6489)
   t89 = zext<?>(v6497)
   t90 = zext<?>(v6506)
   t91 = concat(0x0, ((v6527 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v6531)
   t93 = concat(0x0, (((~(v6548) & ~(v6552)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v6573)
   t95 = zext<?>(v6581)
   t96 = zext<?>(v6589)
   t97 = zext<?>(v6598)
   t98 = (v6607 & v6417)
   t99 = zext<?>(v6616)
  t100 = (v6617 << 0x2c)
  t101 = (v6609 | v6625)
  t102 = (v6639 - v6632)
  t103 = -(v6632)
  t104 = (v6694 + v6700)
  t105 = (v6686 - v6700)
  t106 = (v6678 - v6700)
  t107 = (v6728 * v6730)
  t108 = (v6704 + v6732)
  t109 = (v6720 - v6732)
  t110 = (v6712 - v6732)
  t111 = (v6801 * v6730)
  t112 = (v6791 - v6809)
  t113 = (v6832 + v6824)
  t114 = (v6867 + v6859)
  t115 = (v6902 + v6894)
  t116 = (v6937 + v6929)
  t117 = (v7072 - v7065)
  t118 = (v7082 + v7074)
  t119 = (v7084 - v7159)
  t120 = (v7169 * v6730)
  t121 = (v7200 - v7171)
  t122 = (v7216 + v7208)
  t123 = (v7161 - v7171)
  t124 = (v7251 - v7171)
  t125 = (v7309 + v7301)
  t126 = (v7319 + v7171)
  t127 = (v7351 + v7343)
  t128 = (v7393 - v7386)
  t129 = (v7403 + v7395)
  t130 = concat(extract<63:8>(v7171), 0x0)
  t131 = concat(extract<63:8>(v7171), 0x2c)
  t132 = (v7469 * v7405)
  t133 = (v7386 + v7476)
  t134 = (v7415 - v7480)
  t135 = (v7496 + v7488)
  t136 = (v7510 - v7476)
  t137 = (v7424 - v7480)
  t138 = (v7554 + v7546)
  t139 = (v7580 + v7572)
  t140 = (v7737 | v7467)
  t141 = (v7774 - v7776)
  t142 = (v7778 * v7767)
  t143 = (v7786 + v7776)
  t144 = (v7809 - v7433)
  t145 = (v7819 + v7811)
  t146 = (v7821 - v7867)
  t147 = (v7883 * v7467)
  t148 = (v7897 - v7885)
  t149 = (v7913 + v7905)
  t150 = (v7875 - v7885)
  t151 = (v7957 - v7885)
  t152 = (v7991 + v7989)
  t153 = (v8005 + v7885)
  t154 = (v8037 + v8029)
  t155 = (v8068 - v8066)
  t156 = (v8078 + v8070)
  t157 = (v8066 + v4560)
  t158 = (v8102 + v8100)
  t159 = (v8131 + v6809)
  t160 = (v8179 + v8171)
  t161 = (v8181 + v6209)
  t162 = (v8432 * v8430)
  t163 = (v8438 >> 0x20)
  t164 = (v8447 >> 0x3c)
  t165 = (v8440 >> (zext<64>(extract<7:0>(v8449)) & 0x3f))
  t166 = (v8456 ^ v8434)
  t167 = (v8463 * v8430)
  t168 = (v8470 ^ v8424)
  t169 = (v8481 * v8474)
  t170 = (v8487 ^ v8483)
  t171 = (v8500 * v8474)
  t172 = -(v8502)
  t173 = (v8518 * v8474)
  t174 = -(v8520)
  t175 = (v8536 * v8474)
  t176 = (v8542 ^ v8424)
  t177 = (v8544 ^ v8538)
  t178 = (v8426 * v8474)
  t179 = (v8578 - v8574)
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
  t264 = extract<31:0>(v2059)
  t265 = extract<63:56>(v4573)
  t266 = extract<55:48>(v4573)
  t267 = extract<47:40>(v4573)
  t268 = extract<39:32>(v4573)
  t269 = extract<31:24>(v4573)
  t270 = extract<23:16>(v4573)
  t271 = extract<15:8>(v4573)
  t272 = extract<63:56>(v4586)
  t273 = extract<55:48>(v4586)
  t274 = extract<47:40>(v4586)
  t275 = extract<39:32>(v4586)
  t276 = extract<31:24>(v4586)
  t277 = extract<23:16>(v4586)
  t278 = extract<15:8>(v4586)
  t279 = extract<63:56>(v4601)
  t280 = extract<55:48>(v4601)
  t281 = extract<47:40>(v4601)
  t282 = extract<39:32>(v4601)
  t283 = extract<31:24>(v4601)
  t284 = extract<23:16>(v4601)
  t285 = extract<15:8>(v4601)
  t286 = extract<63:56>(v4616)
  t287 = extract<55:48>(v4616)
  t288 = extract<47:40>(v4616)
  t289 = extract<39:32>(v4616)
  t290 = extract<31:24>(v4616)
  t291 = extract<23:16>(v4616)
  t292 = extract<15:8>(v4616)
  t293 = extract<63:56>(v4629)
  t294 = extract<55:48>(v4629)
  t295 = extract<47:40>(v4629)
  t296 = extract<39:32>(v4629)
  t297 = extract<31:24>(v4629)
  t298 = extract<23:16>(v4629)
  t299 = extract<15:8>(v4629)
  t300 = extract<63:56>(v4614)
  t301 = extract<55:48>(v4614)
  t302 = extract<47:40>(v4614)
  t303 = extract<39:32>(v4614)
  t304 = extract<31:24>(v4614)
  t305 = extract<23:16>(v4614)
  t306 = extract<15:8>(v4614)
  t307 = extract<63:56>(v4599)
  t308 = extract<55:48>(v4599)
  t309 = extract<47:40>(v4599)
  t310 = extract<39:32>(v4599)
  t311 = extract<31:24>(v4599)
  t312 = extract<23:16>(v4599)
  t313 = extract<15:8>(v4599)
  t314 = (extract<31:0>(v5096) & 0x1)
  t315 = extract<63:56>(v5099)
  t316 = extract<55:48>(v5099)
  t317 = extract<47:40>(v5099)
  t318 = extract<39:32>(v5099)
  t319 = extract<31:24>(v5098)
  t320 = extract<23:16>(v5098)
  t321 = extract<15:8>(v5098)
  t322 = extract<63:56>(v5170)
  t323 = extract<55:48>(v5170)
  t324 = extract<47:40>(v5170)
  t325 = extract<39:32>(v5170)
  t326 = extract<31:24>(v5170)
  t327 = extract<23:16>(v5170)
  t328 = extract<15:8>(v5170)
  t329 = extract<63:56>(v6209)
  t330 = extract<55:48>(v6209)
  t331 = extract<47:40>(v6209)
  t332 = extract<39:32>(v6209)
  t333 = extract<31:24>(v6209)
  t334 = extract<23:16>(v6209)
  t335 = extract<15:8>(v6209)
  t336 = extract<31:0>(v6228)
  t337 = (v6230 & 0x11b2ac)
  t338 = (v6233 + v6233)
  t339 = extract<31:0>((v6228 + v6250))
  t340 = (v6252 & 0x3fffff)
  t341 = -(v6241)
  t342 = (v6265 + extract<31:0>(v6228))
  t343 = (v6274 + 0x31b2ac)
  t344 = (v6283 & 0x3fffff)
  t345 = (extract<31:0>(v6311) & 0x2f6b97)
  t346 = (v6257 - 0x31b2ac)
  t347 = (v6292 - v6257)
  t348 = (extract<31:0>(v6302) + extract<31:0>(v6341))
  t349 = extract<31:0>((v6361 + v6369))
  t350 = (v6371 & 0x3fffff)
  t351 = (v6371 - v6318)
  t352 = (v6384 - extract<31:0>(v6358))
  t353 = (0x3fffff & v6393)
  t354 = (extract<31:0>(v6433) & 0x97c1a)
  t355 = (v6360 & 0x3fffff)
  t356 = (extract<31:0>(v6462) & extract<31:0>(v6341))
  t357 = (v6376 - 0x17b5cb)
  t358 = (extract<31:0>(v6487) | v6464)
  t359 = (v6318 + extract<31:0>(v6358))
  t360 = -(v6497)
  t361 = (v6506 & 0x3fffff)
  t362 = (extract<31:0>(v6529) & extract<31:0>(v6358))
  t363 = (v6402 - v6376)
  t364 = (extract<31:0>(v6554) | v6531)
  t365 = (v6573 | v6440)
  t366 = (v6489 + extract<31:0>(v6426))
  t367 = (v6589 - v6581)
  t368 = (v6598 + 0xcbe0d)
  t369 = extract<63:56>(v6632)
  t370 = extract<55:48>(v6632)
  t371 = extract<47:40>(v6632)
  t372 = extract<39:32>(v6632)
  t373 = extract<31:24>(v6632)
  t374 = extract<23:16>(v6632)
  t375 = extract<15:8>(v6632)
  t376 = extract<63:56>(v6809)
  t377 = extract<55:48>(v6809)
  t378 = extract<47:40>(v6809)
  t379 = extract<39:32>(v6809)
  t380 = extract<31:24>(v6809)
  t381 = extract<23:16>(v6809)
  t382 = extract<15:8>(v6809)
  t383 = extract<63:56>(v7037)
  t384 = extract<55:48>(v7037)
  t385 = extract<47:40>(v7037)
  t386 = extract<39:32>(v7037)
  t387 = extract<31:24>(v7037)
  t388 = extract<23:16>(v7037)
  t389 = extract<15:8>(v7037)
  t390 = extract<63:56>(v7027)
  t391 = extract<55:48>(v7027)
  t392 = extract<47:40>(v7027)
  t393 = extract<39:32>(v7027)
  t394 = extract<31:24>(v7027)
  t395 = extract<23:16>(v7027)
  t396 = extract<15:8>(v7027)
  t397 = extract<63:56>(v7365)
  t398 = extract<55:48>(v7365)
  t399 = extract<47:40>(v7365)
  t400 = extract<39:32>(v7365)
  t401 = extract<31:24>(v7365)
  t402 = extract<23:16>(v7365)
  t403 = extract<15:8>(v7365)
  t404 = extract<63:56>(v7594)
  t405 = extract<55:48>(v7594)
  t406 = extract<47:40>(v7594)
  t407 = extract<39:32>(v7594)
  t408 = extract<31:24>(v7594)
  t409 = extract<23:16>(v7594)
  t410 = extract<15:8>(v7594)
  t411 = extract<63:56>(v7790)
  t412 = extract<55:48>(v7790)
  t413 = extract<47:40>(v7790)
  t414 = extract<39:32>(v7790)
  t415 = extract<31:24>(v7790)
  t416 = extract<23:16>(v7790)
  t417 = extract<15:8>(v7790)
  t418 = extract<63:56>(v8047)
  t419 = extract<55:48>(v8047)
  t420 = extract<47:40>(v8047)
  t421 = extract<39:32>(v8047)
  t422 = extract<31:24>(v8047)
  t423 = extract<23:16>(v8047)
  t424 = extract<15:8>(v8047)
  t425 = extract<63:56>(v8112)
  t426 = extract<55:48>(v8112)
  t427 = extract<47:40>(v8112)
  t428 = extract<39:32>(v8112)
  t429 = extract<31:24>(v8112)
  t430 = extract<23:16>(v8112)
  t431 = extract<15:8>(v8112)
  t432 = extract<63:56>(v8259)
  t433 = extract<55:48>(v8259)
  t434 = extract<47:40>(v8259)
  t435 = extract<39:32>(v8259)
  t436 = extract<31:24>(v8259)
  t437 = extract<23:16>(v8259)
  t438 = extract<15:8>(v8259)
  t439 = extract<63:56>(v8235)
  t440 = extract<55:48>(v8235)
  t441 = extract<47:40>(v8235)
  t442 = extract<39:32>(v8235)
  t443 = extract<31:24>(v8235)
  t444 = extract<23:16>(v8235)
  t445 = extract<15:8>(v8235)
  t446 = extract<63:56>(v8257)
  t447 = extract<55:48>(v8257)
  t448 = extract<47:40>(v8257)
  t449 = extract<39:32>(v8257)
  t450 = extract<31:24>(v8257)
  t451 = extract<23:16>(v8257)
  t452 = extract<15:8>(v8257)
  t453 = extract<63:56>(v8243)
  t454 = extract<55:48>(v8243)
  t455 = extract<47:40>(v8243)
  t456 = extract<39:32>(v8243)
  t457 = extract<31:24>(v8243)
  t458 = extract<23:16>(v8243)
  t459 = extract<15:8>(v8243)
  t460 = extract<63:56>(v8275)
  t461 = extract<55:48>(v8275)
  t462 = extract<47:40>(v8275)
  t463 = extract<39:32>(v8275)
  t464 = extract<31:24>(v8275)
  t465 = extract<23:16>(v8275)
  t466 = extract<15:8>(v8275)
  t467 = extract<63:56>(v8265)
  t468 = extract<55:48>(v8265)
  t469 = extract<47:40>(v8265)
  t470 = extract<39:32>(v8265)
  t471 = extract<31:24>(v8265)
  t472 = extract<23:16>(v8265)
  t473 = extract<15:8>(v8265)
  t474 = extract<63:56>(v8273)
  t475 = extract<55:48>(v8273)
  t476 = extract<47:40>(v8273)
  t477 = extract<39:32>(v8273)
  t478 = extract<31:24>(v8273)
  t479 = extract<23:16>(v8273)
  t480 = extract<15:8>(v8273)
  t481 = extract<63:56>(v8279)
  t482 = extract<55:48>(v8279)
  t483 = extract<47:40>(v8279)
  t484 = extract<39:32>(v8279)
  t485 = extract<31:24>(v8279)
  t486 = extract<23:16>(v8279)
  t487 = extract<15:8>(v8279)
  t488 = extract<7:0>(v8580)
  t489 = (0x2 * extract<7:0>(v8580))
  t490 = (0x3 * extract<7:0>(v8580))
  t491 = (0x4 * extract<7:0>(v8580))
  t492 = (0x5 * extract<7:0>(v8580))
  t493 = (0x6 * extract<7:0>(v8580))
  t494 = (0x7 * extract<7:0>(v8580))
  t495 = (0x8 * extract<7:0>(v8580))
  t496 = (0x9 * extract<7:0>(v8580))
  t497 = (0xa * extract<7:0>(v8580))
  t498 = (0xb * extract<7:0>(v8580))
  t499 = (0xc * extract<7:0>(v8580))
  t500 = (0xd * extract<7:0>(v8580))
  t501 = (0xe * extract<7:0>(v8580))
  t502 = (0xf * extract<7:0>(v8580))
  t503 = (0x10 * extract<7:0>(v8580))
  t504 = (0x11 * extract<7:0>(v8580))
  t505 = (0x12 * extract<7:0>(v8580))
  t506 = (0x13 * extract<7:0>(v8580))
  t507 = (0x14 * extract<7:0>(v8580))
  t508 = (0x15 * extract<7:0>(v8580))
  t509 = (0x16 * extract<7:0>(v8580))
  t510 = (0x17 * extract<7:0>(v8580))
  t511 = (0x18 * extract<7:0>(v8580))
  t512 = (0x19 * extract<7:0>(v8580))
  t513 = (0x1a * extract<7:0>(v8580))
  t514 = (0x1b * extract<7:0>(v8580))
  t515 = (0x1c * extract<7:0>(v8580))
  t516 = (0x1d * extract<7:0>(v8580))
  t517 = (0x1e * extract<7:0>(v8580))
  t518 = (0x1f * extract<7:0>(v8580))
  t519 = (0x20 * extract<7:0>(v8580))
  t520 = (0x21 * extract<7:0>(v8580))
  t521 = (0x22 * extract<7:0>(v8580))
  t522 = (0x23 * extract<7:0>(v8580))
  t523 = (0x24 * extract<7:0>(v8580))
  t524 = (0x25 * extract<7:0>(v8580))
  t525 = (0x26 * extract<7:0>(v8580))
  t526 = (0x27 * extract<7:0>(v8580))
  t527 = (0x28 * extract<7:0>(v8580))
  t528 = (0x29 * extract<7:0>(v8580))
  t529 = (0x2a * extract<7:0>(v8580))
  t530 = (0x2b * extract<7:0>(v8580))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140172545: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141de6ff1: mov rbp, rsp
    rbp = v2770;

    // 0x141de6ffb: mov r10, r12
    r10 = v2673;

    // 0x141de6ffe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141de7029: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141de705f: imul rdx, rbx
    rdx = v2871;

    // 0x141de70b0: add rdi, rdx
    rdi = v2883;

    // 0x141de70de: sub rcx, rdx
    rcx = v3015;

    // 0x141de711c: imul r12, rbx
    r12 = v3080;

    // 0x141de7143: mov rax, qword ptr [r10 + 0xa8]
    rax = v2315;

    // 0x141de714d: mov r14, r8
    r14 = v2842;

    // 0x141de718a: imul rcx, rbx
    rcx = v3173;

    // 0x141de718e: mov rdx, rax
    rdx = v3146;

    // 0x141de71aa: mov r15, r14
    r15 = v3144;

    // 0x141de71b1: add rcx, r8
    rcx = v3239;

    // 0x141de71b8: sub r9, r8
    r9 = v3231;

    // 0x141de720d: imul r14, rbx
    r14 = v3331;

    // 0x141de7211: mov rdx, rax
    rdx = v3146;

    // 0x141de722d: mov r8, r15
    r8 = v3247;

    // 0x141de7234: add r14, r9
    r14 = v3397;

    // 0x141de7237: sub r10, r9
    r10 = v3389;

    // 0x141de72a1: sub rdx, r9
    rdx = v3530;

    // 0x141de72b1: add r9, r15
    r9 = v3450;

    // 0x141de72c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2993;

    // 0x141de72c9: add rdx, r10
    rdx = v3576;

    // 0x141de7307: imul r15, rbx
    r15 = v3618;

    // 0x141de730b: mov rdx, rax
    rdx = v3146;

    // 0x141de732b: add r15, r9
    r15 = v3684;

    // 0x141de7332: sub r10, r9
    r10 = v3676;

    // 0x141de7363: imul r9, rbx
    r9 = v3763;

    // 0x141de7367: mov r8, rbx
    r8 = v2827;

    // 0x141de73ac: add r10, r9
    r10 = v3790;

    // 0x141de73b3: sub rdx, r9
    rdx = v3842;

    // 0x141de73c3: mov r15, rax
    r15 = v3883;

    // 0x141de73c6: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141de73cd: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2406;

    // 0x141de73d4: mov eax, dword ptr [rax + 0x158]
    rax = t1;

    // 0x141de73da: sub eax, edx
    rax = t1;

    // 0x141de73e0: mov r10, r13
    r10 = v2916;

    // 0x141de73f1: mov r9, rdx
    r9 = v3895;

    // 0x141de73fa: mov r13, rcx
    r13 = v3574;

    // 0x141de741b: sub rdi, rax
    rdi = v3126;

    // 0x141de742b: add r12, rax
    r12 = v3136;

    // 0x141de7432: add r12, rcx
    r12 = v4021;

    // 0x141de7463: imul rax, r8
    rax = v4080;

    // 0x141de74a2: sub rcx, rdi
    rcx = v4151;

    // 0x141de74b9: add rax, rdi
    rax = v4177;

    // 0x141de74c9: mov r10, rcx
    r10 = v4195;

    // 0x141de74d6: mov rbx, r9
    rbx = v3947;

    // 0x141de74d9: xor r9, rdi
    r9 = v4205;

    // 0x141de74e0: mov rcx, r9
    rcx = v4216;

    // 0x141de74e7: mov rsi, r9
    rsi = v4216;

    // 0x141de74f5: add r10, rdx
    r10 = v4203;

    // 0x141de750d: mov r9, rbx
    r9 = v4207;

    // 0x141de7510: xor r9, rdx
    r9 = v4279;

    // 0x141de7517: mov rcx, r9
    rcx = v4290;

    // 0x141de751e: mov rdi, r9
    rdi = v4290;

    // 0x141de753c: mov rax, rbx
    rax = v4207;

    // 0x141de753f: xor rax, r10
    rax = v4337;

    // 0x141de7546: mov rcx, rax
    rcx = v4348;

    // 0x141de754d: mov rdx, rax
    rdx = v4348;

    // 0x141de7578: mov rdi, rbx
    rdi = v4207;

    // 0x141de7582: xor rdi, rax
    rdi = v4405;

    // 0x141de7589: mov rcx, rdi
    rcx = v4427;

    // 0x141de7590: mov r10, rdi
    r10 = v4427;

    // 0x141de75be: mov rdx, r13
    rdx = v3957;

    // 0x141de75c1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3033;

    // 0x141de75c9: mov r13, qword ptr [rbp - 0x90]
    r13 = v3293;

    // 0x141de75d4: mov r11, qword ptr [rbp - 0x88]
    r11 = v3429;

    // 0x141de75df: mov r9, qword ptr [rbp - 0x10]
    r9 = v3725;

    // 0x141de75f9: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141de7600: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141de7607: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141de760f: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141de761a: mov r10, qword ptr [rax + 0x88]
    r10 = v2058;

    // 0x141de7621: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141de762f: mov r8, qword ptr [rax + 0x100]
    r8 = v2055;

    // 0x141de7636: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141de7644: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141de7652: mov rax, qword ptr [rbp - 0x38]
    rax = v2957;

    // 0x141de7668: xor rbx, rdi
    rbx = v4648;

    // 0x141de766f: mov rcx, rbx
    rcx = v4657;

    // 0x141de7676: mov rax, rbx
    rax = v4657;

    // 0x141de7680: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3253;

    // 0x141de76a5: mov rdi, rdx
    rdi = v4734;

    // 0x141de76b2: mov rdx, r10
    rdx = v4599;

    // 0x141de76b5: xor rdx, rax
    rdx = t2;

    // 0x141de76b8: imul rdx, rax
    rdx = t3;

    // 0x141de76bc: mov rcx, rdx
    rcx = v4749;

    // 0x141de76bf: shr rcx, 0x3c
    rcx = t4;

    // 0x141de76c3: mov rsi, rdx
    rsi = v4749;

    // 0x141de76c6: shr rsi, 0x20
    rsi = t5;

    // 0x141de76ca: shr rsi, cl
    rsi = t6;

    // 0x141de76cd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3580;

    // 0x141de76d8: mov r9, rdi
    r9 = v4791;

    // 0x141de76df: xor rsi, rdx
    rsi = t7;

    // 0x141de76e2: imul rsi, rax
    rsi = t8;

    // 0x141de76f0: mov rdi, r10
    rdi = v4599;

    // 0x141de76f3: xor rdi, rdx
    rdi = t9;

    // 0x141de76f6: imul rdi, rdx
    rdi = t10;

    // 0x141de76fa: mov rcx, rdi
    rcx = v4833;

    // 0x141de76fd: shr rcx, 0x3c
    rcx = t11;

    // 0x141de7701: mov rax, rdi
    rax = v4833;

    // 0x141de7704: shr rax, 0x20
    rax = t12;

    // 0x141de7708: shr rax, cl
    rax = t13;

    // 0x141de770b: xor rax, rdi
    rax = t14;

    // 0x141de770e: imul rax, rdx
    rax = t15;

    // 0x141de7712: xor rsi, rax
    rsi = t16;

    // 0x141de771f: mov rdi, r10
    rdi = v4599;

    // 0x141de7722: xor rdi, rdx
    rdi = t17;

    // 0x141de7725: imul rdi, rdx
    rdi = t18;

    // 0x141de7729: mov rcx, rdi
    rcx = v4891;

    // 0x141de772c: shr rcx, 0x3c
    rcx = t19;

    // 0x141de7730: mov r8, rdi
    r8 = v4891;

    // 0x141de7733: shr r8, 0x20
    r8 = t20;

    // 0x141de7737: shr r8, cl
    r8 = t21;

    // 0x141de7744: xor rcx, rsi
    rcx = t22;

    // 0x141de7747: xor r8, rdi
    r8 = t23;

    // 0x141de774a: imul r8, rdx
    r8 = t24;

    // 0x141de774e: xor r8, rax
    r8 = t25;

    // 0x141de775b: xor rsi, r8
    rsi = t26;

    // 0x141de775e: or rsi, rcx
    rsi = t27;

    // 0x141de776b: mov rdi, r10
    rdi = v4599;

    // 0x141de776e: mov r11, r10
    r11 = v4599;

    // 0x141de7778: xor rdi, rdx
    rdi = t28;

    // 0x141de777b: imul rdi, rdx
    rdi = t29;

    // 0x141de777f: mov rcx, rdi
    rcx = v4987;

    // 0x141de7782: shr rcx, 0x3c
    rcx = t30;

    // 0x141de7786: mov r8, rdi
    r8 = v4987;

    // 0x141de7789: shr r8, 0x20
    r8 = t31;

    // 0x141de778d: shr r8, cl
    r8 = t32;

    // 0x141de7790: xor r8, rdi
    r8 = t33;

    // 0x141de7793: imul r8, rdx
    r8 = t34;

    // 0x141de7797: xor r8, rax
    r8 = t35;

    // 0x141de77a4: xor rcx, r8
    rcx = t36;

    // 0x141de77ab: mov r9, qword ptr [rbp - 0x28]
    r9 = v2827;

    // 0x141de77b2: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2794;

    // 0x141de77c6: sub rdx, r12
    rdx = v5060;

    // 0x141de77d0: imul rdx, rdi
    rdx = v5062;

    // 0x141de77d4: or rcx, rsi
    rcx = t37;

    // 0x141de77dc: sete cl
    rcx = t38;

    // 0x141de77df: and ecx, r9d
    rcx = t39;

    // 0x141de77e2: mov r10, rcx
    r10 = v5099;

    // 0x141de77f3: mov rdi, r11
    rdi = v4967;

    // 0x141de77f6: xor rdi, rsi
    rdi = t40;

    // 0x141de77f9: imul rdi, rsi
    rdi = t41;

    // 0x141de77fd: mov rcx, rdi
    rcx = v5130;

    // 0x141de7800: shr rcx, 0x3c
    rcx = t42;

    // 0x141de7804: mov r9, rdi
    r9 = v5130;

    // 0x141de7807: shr r9, 0x20
    r9 = t43;

    // 0x141de780b: shr r9, cl
    r9 = t44;

    // 0x141de780e: xor r9, rdi
    r9 = t45;

    // 0x141de7811: imul r9, rsi
    r9 = t46;

    // 0x141de7815: xor r9, rax
    r9 = t47;

    // 0x141de781f: add rdx, r12
    rdx = v5083;

    // 0x141de7822: mov rax, r9
    rax = v5170;

    // 0x141de7825: sub rax, rdx
    rax = t48;

    // 0x141de7832: add r13, rax
    r13 = t49;

    // 0x141de7835: imul r13, r10
    r13 = t50;

    // 0x141de7843: mov rdi, r15
    rdi = v4644;

    // 0x141de7846: xor rdi, rsi
    rdi = v5220;

    // 0x141de784d: mov rcx, rdi
    rcx = v5231;

    // 0x141de7854: mov rax, rdi
    rax = v5231;

    // 0x141de785e: add r13, rdx
    r13 = t51;

    // 0x141de7872: mov rsi, r15
    rsi = v4644;

    // 0x141de7875: xor rsi, rdx
    rsi = v5279;

    // 0x141de787c: mov rcx, rsi
    rcx = v5290;

    // 0x141de7883: mov rdi, rsi
    rdi = v5290;

    // 0x141de7894: mov r11, qword ptr [rbp - 0x58]
    r11 = v3912;

    // 0x141de789e: mov r10, r8
    r10 = v5051;

    // 0x141de78ab: sub rdx, r13
    rdx = t52;

    // 0x141de78bc: mov r14, rdx
    r14 = v5366;

    // 0x141de78df: mov rdi, r15
    rdi = v4644;

    // 0x141de78e2: xor rdi, rdx
    rdi = v5398;

    // 0x141de78e9: mov rcx, rdi
    rcx = v5409;

    // 0x141de78f0: mov r9, rdi
    r9 = v5409;

    // 0x141de7925: mov rdi, r15
    rdi = v4644;

    // 0x141de7928: xor rdi, rdx
    rdi = v5482;

    // 0x141de792f: mov rcx, rdi
    rcx = v5493;

    // 0x141de7936: mov r9, rdi
    r9 = v5493;

    // 0x141de7940: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3580;

    // 0x141de7944: mov r11, qword ptr [rbp - 0x80]
    r11 = v3696;

    // 0x141de7948: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4514;

    // 0x141de7978: mov rdi, r15
    rdi = v4644;

    // 0x141de797b: xor rdi, rdx
    rdi = v5576;

    // 0x141de7982: mov rcx, rdi
    rcx = v5587;

    // 0x141de7989: mov r9, rdi
    r9 = v5587;

    // 0x141de79ab: mov rsi, r9
    rsi = v5652;

    // 0x141de79ae: sub rsi, r13
    rsi = t53;

    // 0x141de79b1: mov rbx, r14
    rbx = v5370;

    // 0x141de79bb: sub rsi, r14
    rsi = v5672;

    // 0x141de79c8: mov rdi, r15
    rdi = v4644;

    // 0x141de79cb: xor rdi, rdx
    rdi = v5701;

    // 0x141de79d2: mov rcx, rdi
    rcx = v5712;

    // 0x141de79d9: mov r9, rdi
    r9 = v5712;

    // 0x141de79ed: add rax, rsi
    rax = t54;

    // 0x141de7a01: mov rsi, r15
    rsi = v4644;

    // 0x141de7a04: xor rsi, rdx
    rsi = v5762;

    // 0x141de7a0b: mov rcx, rsi
    rcx = v5773;

    // 0x141de7a12: mov r8, rsi
    r8 = v5773;

    // 0x141de7a27: mov r14, qword ptr [rbp - 0x20]
    r14 = v2993;

    // 0x141de7a35: add r10, r13
    r10 = v5260;

    // 0x141de7a42: sub rsi, r10
    rsi = t55;

    // 0x141de7a71: mov rdi, r15
    rdi = v4644;

    // 0x141de7a74: xor rdi, rdx
    rdi = v5891;

    // 0x141de7a7b: mov rcx, rdi
    rcx = v5902;

    // 0x141de7a82: mov rbx, rdi
    rbx = v5902;

    // 0x141de7ab7: mov rdi, r15
    rdi = v4644;

    // 0x141de7aba: xor rdi, rdx
    rdi = v5975;

    // 0x141de7ac1: mov rcx, rdi
    rcx = v5986;

    // 0x141de7ac8: mov rbx, rdi
    rbx = v5986;

    // 0x141de7ad2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3854;

    // 0x141de7ada: mov r12, qword ptr [rbp - 0x48]
    r12 = v4529;

    // 0x141de7b09: mov rbx, r15
    rbx = v4644;

    // 0x141de7b0c: xor rbx, rdx
    rbx = v6065;

    // 0x141de7b13: mov rcx, rbx
    rcx = v6076;

    // 0x141de7b1a: mov r14, rbx
    r14 = v6076;

    // 0x141de7b34: sub r14, r13
    r14 = t56;

    // 0x141de7b37: sub r14, qword ptr [rbp - 0xb0]
    r14 = v6137;

    // 0x141de7b3e: sub r14, rax
    r14 = v6145;

    // 0x141de7b41: sub r14, rsi
    r14 = v6153;

    // 0x141de7b4e: add rax, r14
    rax = t57;

    // 0x141de7b51: add r10, qword ptr [rbp - 0x40]
    r10 = t58;

    // 0x141de7b55: add r10, rsi
    r10 = v6179;

    // 0x141de7b66: add r10, r12
    r10 = t59;

    // 0x141de7b69: add r10, rax
    r10 = v6201;

    // 0x141de7b70: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4599;

    // 0x141de7b77: mov eax, r10d
    rax = t60;

    // 0x141de7b7a: and eax, 0x11b2ac
    rax = t61;

    // 0x141de7b7f: add eax, eax
    rax = t62;

    // 0x141de7b86: lea ebx, [r10 + rdx]
    rbx = t63;

    // 0x141de7b8f: and ebx, ecx
    rbx = t64;

    // 0x141de7b91: neg eax
    rax = t65;

    // 0x141de7b93: add eax, r10d
    rax = t66;

    // 0x141de7b96: add eax, 0x31b2ac
    rax = t67;

    // 0x141de7b9b: and eax, ecx
    rax = t68;

    // 0x141de7b9d: mov r11, r10
    r11 = v6228;

    // 0x141de7ba0: shr r11, 0x16
    r11 = t69;

    // 0x141de7ba4: mov rsi, r10
    rsi = v6228;

    // 0x141de7ba7: shr rsi, 0x15
    rsi = t70;

    // 0x141de7bab: and esi, 0x2f6b97
    rsi = t71;

    // 0x141de7bb6: setb r13b
    r13 = t72;

    // 0x141de7bbf: seta r8b
    r8 = t73;

    // 0x141de7bc3: add r11d, r13d
    r11 = t74;

    // 0x141de7bcb: lea ebx, [r11 + rdx]
    rbx = t75;

    // 0x141de7bcf: mov r9d, ebx
    r9 = t75;

    // 0x141de7bd2: and r9d, ecx
    r9 = t76;

    // 0x141de7bd5: sub ebx, esi
    rbx = t77;

    // 0x141de7bd7: sub ebx, r8d
    rbx = t78;

    // 0x141de7bda: and ecx, ebx
    rcx = t79;

    // 0x141de7bdc: shl rbx, 0x16
    rbx = t80;

    // 0x141de7be0: or rax, rbx
    rax = t81;

    // 0x141de7be3: mov r14, r10
    r14 = v6228;

    // 0x141de7be6: shr r14, 0x2c
    r14 = t82;

    // 0x141de7bea: shr r10, 0x2b
    r10 = t83;

    // 0x141de7bee: and r10d, 0x97c1a
    r10 = t84;

    // 0x141de7bfe: sete bl
    rbx = t85;

    // 0x141de7c01: and ebx, r13d
    rbx = t86;

    // 0x141de7c0a: setb r11b
    r11 = t87;

    // 0x141de7c0e: or r11d, ebx
    r11 = t88;

    // 0x141de7c11: add esi, r8d
    rsi = t89;

    // 0x141de7c14: neg esi
    rsi = t90;

    // 0x141de7c1e: sete dl
    rdx = t91;

    // 0x141de7c21: and edx, r8d
    rdx = t92;

    // 0x141de7c29: seta sil
    rsi = t93;

    // 0x141de7c37: mov r8, qword ptr [rbp - 0x78]
    r8 = v4033;

    // 0x141de7c3b: mov r9, qword ptr [rbp - 0x70]
    r9 = v4249;

    // 0x141de7c43: or esi, edx
    rsi = t94;

    // 0x141de7c45: or esi, r10d
    rsi = t95;

    // 0x141de7c48: add r11d, r14d
    r11 = t96;

    // 0x141de7c4b: sub r11d, esi
    r11 = t97;

    // 0x141de7c58: and rdx, rax
    rdx = t98;

    // 0x141de7c5b: add r11d, 0xcbe0d
    r11 = t99;

    // 0x141de7c62: shl r11, 0x2c
    r11 = t100;

    // 0x141de7c66: or rdx, r11
    rdx = t101;

    // 0x141de7c69: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4573;

    // 0x141de7c6d: sub rcx, rdx
    rcx = t102;

    // 0x141de7c70: mov rax, rcx
    rax = v6641;

    // 0x141de7c73: mov rbx, rcx
    rbx = v6641;

    // 0x141de7c76: mov r8, qword ptr [rbp - 0x30]
    r8 = v4791;

    // 0x141de7c7e: sub r15, rdx
    r15 = t103;

    // 0x141de7c85: sub r15, rax
    r15 = v6659;

    // 0x141de7c88: sub rbx, rax
    rbx = v6651;

    // 0x141de7c8b: lea r11, [rax + rdx]
    r11 = v6632;

    // 0x141de7c8f: mov rax, r15
    rax = v6678;

    // 0x141de7c92: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5070;

    // 0x141de7c96: imul rax, rsi
    rax = v6696;

    // 0x141de7c9a: add r11, rax
    r11 = t104;

    // 0x141de7c9d: sub rbx, rax
    rbx = t105;

    // 0x141de7ca0: sub r15, rax
    r15 = t106;

    // 0x141de7ca3: mov rax, rbx
    rax = v6712;

    // 0x141de7ca6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5099;

    // 0x141de7caa: imul rax, rcx
    rax = t107;

    // 0x141de7cae: add r11, rax
    r11 = t108;

    // 0x141de7cb1: sub r15, rax
    r15 = t109;

    // 0x141de7cb4: sub rbx, rax
    rbx = t110;

    // 0x141de7ccf: add rax, r9
    rax = v6766;

    // 0x141de7cd2: imul rax, rsi
    rax = v6768;

    // 0x141de7ce7: imul rax, rcx
    rax = t111;

    // 0x141de7cef: sub r9, rax
    r9 = t112;

    // 0x141de7cfc: add rdx, r9
    rdx = t113;

    // 0x141de7cff: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5353;

    // 0x141de7d0e: sub r9, rdx
    r9 = v6824;

    // 0x141de7d1b: add rdx, r9
    rdx = t114;

    // 0x141de7d1e: mov r10, qword ptr [rbp - 0x18]
    r10 = v5623;

    // 0x141de7d2a: sub r9, rdx
    r9 = v6859;

    // 0x141de7d37: add r14, r9
    r14 = t115;

    // 0x141de7d3a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5848;

    // 0x141de7d46: sub r9, r14
    r9 = v6894;

    // 0x141de7d53: add r14, r9
    r14 = t116;

    // 0x141de7d5e: mov r14, rdi
    r14 = v6112;

    // 0x141de7d61: or r14, rdx
    r14 = v6912;

    // 0x141de7d64: mov rdx, r15
    rdx = v6744;

    // 0x141de7d6b: add r11, rdx
    r11 = v6736;

    // 0x141de7d6e: mov rax, rbx
    rax = v6752;

    // 0x141de7d71: sub rax, rdx
    rax = v6985;

    // 0x141de7d74: sub r15, rdx
    r15 = v6744;

    // 0x141de7d7b: add r11, rax
    r11 = v6977;

    // 0x141de7d7e: sub r15, rax
    r15 = v6995;

    // 0x141de7d85: add r15, r11
    r15 = v7007;

    // 0x141de7d88: mov r12, qword ptr [rbp - 0x98]
    r12 = v2792;

    // 0x141de7d8f: mov rax, qword ptr [rbp - 0x10]
    rax = v6209;

    // 0x141de7da6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2794;

    // 0x141de7db0: mov rax, qword ptr [rbp - 0xd0]
    rax = v4586;

    // 0x141de7db7: sub rax, rdi
    rax = t117;

    // 0x141de7dc4: add r9, rax
    r9 = t118;

    // 0x141de7de6: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2829;

    // 0x141de7ded: add r11, r15
    r11 = v7111;

    // 0x141de7df6: sub r10, r8
    r10 = v7129;

    // 0x141de7e06: imul rdx, rsi
    rdx = v7147;

    // 0x141de7e0a: lea r10, [r8 + rdx]
    r10 = v7155;

    // 0x141de7e0e: sub r9, r10
    r9 = t119;

    // 0x141de7e11: mov rsi, r9
    rsi = v7161;

    // 0x141de7e14: imul rsi, rcx
    rsi = t120;

    // 0x141de7e28: sub rax, r8
    rax = v7184;

    // 0x141de7e2e: sub rax, rsi
    rax = t121;

    // 0x141de7e3b: add rcx, rax
    rcx = t122;

    // 0x141de7e4e: sub rax, r8
    rax = v7235;

    // 0x141de7e58: sub r9, rsi
    r9 = t123;

    // 0x141de7e5b: sub r9, rcx
    r9 = v7263;

    // 0x141de7e5e: mov r15, qword ptr [rbp - 0x18]
    r15 = v5623;

    // 0x141de7e66: sub rax, rsi
    rax = t124;

    // 0x141de7e69: sub rax, rcx
    rax = v7285;

    // 0x141de7e6c: sub rax, r9
    rax = v7293;

    // 0x141de7e79: add rdx, rax
    rdx = t125;

    // 0x141de7e7f: add rdi, rsi
    rdi = t126;

    // 0x141de7e82: add rdi, rcx
    rdi = v7327;

    // 0x141de7e85: add rdi, r9
    rdi = v7335;

    // 0x141de7e92: add rax, rdi
    rax = t127;

    // 0x141de7e99: add rax, rdx
    rax = v7353;

    // 0x141de7eae: mov rax, qword ptr [rbp - 0xd8]
    rax = v4601;

    // 0x141de7eb5: sub rax, rdx
    rax = t128;

    // 0x141de7ec2: add r10, rax
    r10 = t129;

    // 0x141de7ef3: mov sil, byte ptr [rbp - 1]
    rsi = t130;

    // 0x141de7ef7: or sil, r9b
    rsi = t131;

    // 0x141de7f01: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5099;

    // 0x141de7f05: or rsi, rbx
    rsi = v7467;

    // 0x141de7f08: imul rsi, r10
    rsi = t132;

    // 0x141de7f0c: add rdx, rsi
    rdx = t133;

    // 0x141de7f0f: sub rax, rdx
    rax = t134;

    // 0x141de7f1c: add r8, rax
    r8 = t135;

    // 0x141de7f23: sub r10, r8
    r10 = v7405;

    // 0x141de7f26: sub r10, rsi
    r10 = t136;

    // 0x141de7f2d: sub rcx, rdx
    rcx = t137;

    // 0x141de7f30: sub rcx, r8
    rcx = v7530;

    // 0x141de7f33: sub rcx, r10
    rcx = v7538;

    // 0x141de7f40: add rax, rcx
    rax = t138;

    // 0x141de7f43: add r8, rdx
    r8 = v7480;

    // 0x141de7f46: add r8, r10
    r8 = v7564;

    // 0x141de7f53: add rcx, r8
    rcx = t139;

    // 0x141de7f5a: add rcx, rax
    rcx = v7582;

    // 0x141de7f65: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3470;

    // 0x141de7f6c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4207;

    // 0x141de7f8e: or rcx, r15
    rcx = v7644;

    // 0x141de7f91: imul rcx, rax
    rcx = v7627;

    // 0x141de7f95: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3512;

    // 0x141de7f9c: mov rax, r9
    rax = v7662;

    // 0x141de7fc6: add rax, rdx
    rax = v7710;

    // 0x141de7fd1: mov rax, r13
    rax = v6842;

    // 0x141de7fd4: mov r10, qword ptr [rbp - 0x38]
    r10 = v5070;

    // 0x141de7fd8: or rax, r10
    rax = v7735;

    // 0x141de7fdb: or rax, rbx
    rax = t140;

    // 0x141de7fde: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4791;

    // 0x141de7fe2: or rax, rsi
    rax = v7744;

    // 0x141de7fe5: or rax, r15
    rax = v7753;

    // 0x141de7fe8: or rax, r14
    rax = v7760;

    // 0x141de7feb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4616;

    // 0x141de7ff2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6632;

    // 0x141de7ff6: sub rcx, rdx
    rcx = t141;

    // 0x141de7ff9: imul rcx, rax
    rcx = t142;

    // 0x141de7ffd: add rcx, rdx
    rcx = t143;

    // 0x141de8008: mov rax, qword ptr [rbp - 0x90]
    rax = v4629;

    // 0x141de800f: sub rax, rdi
    rax = t144;

    // 0x141de801c: add rcx, rax
    rcx = t145;

    // 0x141de801f: mov rax, rsi
    rax = v7751;

    // 0x141de8026: add rdi, rax
    rdi = v7433;

    // 0x141de8029: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3450;

    // 0x141de8040: imul rdx, r10
    rdx = v7855;

    // 0x141de8044: add rax, rdx
    rax = v7863;

    // 0x141de8047: sub rcx, rax
    rcx = t146;

    // 0x141de804a: mov rax, rcx
    rax = v7875;

    // 0x141de804d: imul rax, rbx
    rax = t147;

    // 0x141de8057: sub r8, rax
    r8 = t148;

    // 0x141de8064: add rsi, r8
    rsi = t149;

    // 0x141de806b: sub rcx, rax
    rcx = t150;

    // 0x141de806e: sub rcx, rsi
    rcx = v7927;

    // 0x141de8075: mov r8, r9
    r8 = v7662;

    // 0x141de807e: sub r8, rax
    r8 = t151;

    // 0x141de8081: sub r8, rsi
    r8 = v7965;

    // 0x141de8084: sub r8, rcx
    r8 = v7973;

    // 0x141de8087: mov r9, r8
    r9 = v7981;

    // 0x141de8094: add r8, r9
    r8 = t152;

    // 0x141de809e: add rdx, rax
    rdx = t153;

    // 0x141de80a1: add rdx, rsi
    rdx = v8013;

    // 0x141de80a4: add rdx, rcx
    rdx = v8021;

    // 0x141de80b1: add rax, rdx
    rax = t154;

    // 0x141de80b4: add rax, r8
    rax = v8039;

    // 0x141de80bf: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5170;

    // 0x141de80c6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5652;

    // 0x141de80ca: sub rdx, rcx
    rdx = t155;

    // 0x141de80d7: add rax, rdx
    rax = t156;

    // 0x141de80de: add rcx, qword ptr [rbp - 0x40]
    rcx = t157;

    // 0x141de80e2: mov rdx, rcx
    rdx = v8092;

    // 0x141de80ef: add rcx, rdx
    rcx = t158;

    // 0x141de80f2: add rcx, rax
    rcx = v8104;

    // 0x141de8101: add r11, qword ptr [rbp - 0x70]
    r11 = t159;

    // 0x141de8105: add r11, qword ptr [rbp - 0x68]
    r11 = v8139;

    // 0x141de8109: add r11, qword ptr [rbp - 0x60]
    r11 = v8147;

    // 0x141de810d: add r11, qword ptr [rbp - 0x48]
    r11 = v8155;

    // 0x141de8111: add r11, qword ptr [rbp - 0x50]
    r11 = v8163;

    // 0x141de811f: add rax, r11
    rax = t160;

    // 0x141de8122: add rax, qword ptr [rbp - 0x10]
    rax = t161;

    // 0x141de812d: pop rbp
    rbp = v2057;

    // 0x14048f4f2: mov rsp, r12
    rsp = v7035;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7027;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7365;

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
    r9 = v7594;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7714;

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
    rbx = v7790;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8047;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8253;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8229;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8223;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v4614;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8424;

    // 0x1401c0827: imul r8, rdx
    r8 = t162;

    // 0x1401c082b: mov r13, r8
    r13 = v8434;

    // 0x1401c082e: shr r13, 0x20
    r13 = t163;

    // 0x1401c0832: mov rcx, r8
    rcx = v8434;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t164;

    // 0x1401c0839: shr r13, cl
    r13 = t165;

    // 0x1401c083c: xor r13, r8
    r13 = t166;

    // 0x1401c083f: imul r13, rdx
    r13 = t167;

    // 0x1401c0843: xor r13, rbx
    r13 = t168;

    // 0x1401c0850: imul rcx, r13
    rcx = t169;

    // 0x1401c085e: xor r14, rcx
    r14 = t170;

    // 0x1401c0861: imul r14, rax
    r14 = 0x0;

    // 0x1401c086f: imul rax, r13
    rax = t171;

    // 0x1401c087a: neg rax
    rax = t172;

    // 0x1401c088b: imul rax, r13
    rax = t173;

    // 0x1401c0896: neg rax
    rax = t174;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t175;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t176;

    // 0x1401c08b8: xor rbp, rax
    rbp = t177;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8516;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t178;

    // 0x1401c08d0: sub rax, r12
    rax = t179;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8551;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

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
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039fcf3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140172556: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140172567: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141de6ff0: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141de7010: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa3a9f145d548675;

    // 0x141de7013: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141de7023: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa3a9f145d548676;

    // 0x141de7031: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2829;

    // 0x141de7071: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcc6fd676d33947df;

    // 0x141de7074: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141de7085: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcc6fd676d33947e0;

    // 0x141de70b3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2957;

    // 0x141de70c3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6691dee4db861f38;

    // 0x141de70ca: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2993;

    // 0x141de70ee: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3033;

    // 0x141de71b4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3253;

    // 0x141de71bb: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141de71cf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3293;

    // 0x141de7247: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3429;

    // 0x141de725b: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x2;
    *(uint8_t*)0x7fff001fed3e = 0x20;
    *(uint8_t*)0x7fff001fed3d = 0x53;
    *(uint8_t*)0x7fff001fed3c = 0x7c;
    *(uint8_t*)0x7fff001fed3b = 0x5;
    *(uint8_t*)0x7fff001fed3a = 0x92;
    *(uint8_t*)0x7fff001fed39 = 0x11;
    *(uint64_t*)0x7fff001fed38 = v3450;

    // 0x141de726f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xf5;
    *(uint8_t*)0x7fff001fed4e = 0xb8;
    *(uint8_t*)0x7fff001fed4d = 0xbe;
    *(uint8_t*)0x7fff001fed4c = 0xb4;
    *(uint8_t*)0x7fff001fed4b = 0x8b;
    *(uint8_t*)0x7fff001fed4a = 0x7d;
    *(uint8_t*)0x7fff001fed49 = 0xd8;
    *(uint64_t*)0x7fff001fed48 = v3470;

    // 0x141de7297: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x26;
    *(uint8_t*)0x7fff001fed46 = 0xa5;
    *(uint8_t*)0x7fff001fed45 = 0x66;
    *(uint8_t*)0x7fff001fed44 = 0xa1;
    *(uint8_t*)0x7fff001fed43 = 0xad;
    *(uint8_t*)0x7fff001fed42 = 0x8e;
    *(uint8_t*)0x7fff001fed41 = 0xdd;
    *(uint64_t*)0x7fff001fed40 = v3512;

    // 0x141de72cc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3580;

    // 0x141de732e: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3696;

    // 0x141de7342: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3725;

    // 0x141de736a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x141de73af: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3854;

    // 0x141de73d4: mov eax, dword ptr [rax + 0x158]
    *(bytes<0>*)<sym> = t264;

    // 0x141de7403: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141de7417: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3912;

    // 0x141de7435: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4033;

    // 0x141de7474: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x45;
    *(uint8_t*)0x7fff001fed96 = 0x3a;
    *(uint8_t*)0x7fff001fed95 = 0xc7;
    *(uint8_t*)0x7fff001fed94 = 0x80;
    *(uint8_t*)0x7fff001fed93 = 0x12;
    *(uint8_t*)0x7fff001fed92 = 0xaf;
    *(uint8_t*)0x7fff001fed91 = 0xc1;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x141de74f8: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4249;

    // 0x141de757b: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4207;

    // 0x141de75e7: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4514;

    // 0x141de75ef: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4529;

    // 0x141de7603: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x9;
    *(uint8_t*)0x7fff001fedf6 = 0x19;
    *(uint8_t*)0x7fff001fedf5 = 0x4c;
    *(uint8_t*)0x7fff001fedf4 = 0x8e;
    *(uint8_t*)0x7fff001fedf3 = 0xb7;
    *(uint8_t*)0x7fff001fedf2 = 0x85;
    *(uint8_t*)0x7fff001fedf1 = 0x92;
    *(uint64_t*)0x7fff001fedf0 = v4560;

    // 0x141de760b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t265;
    *(uint8_t*)0x7fff001fedce = t266;
    *(uint8_t*)0x7fff001fedcd = t267;
    *(uint8_t*)0x7fff001fedcc = t268;
    *(uint8_t*)0x7fff001fedcb = t269;
    *(uint8_t*)0x7fff001fedca = t270;
    *(uint8_t*)0x7fff001fedc9 = t271;
    *(uint64_t*)0x7fff001fedc8 = v4573;

    // 0x141de7613: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t272;
    *(uint8_t*)0x7fff001fed66 = t273;
    *(uint8_t*)0x7fff001fed65 = t274;
    *(uint8_t*)0x7fff001fed64 = t275;
    *(uint8_t*)0x7fff001fed63 = t276;
    *(uint8_t*)0x7fff001fed62 = t277;
    *(uint8_t*)0x7fff001fed61 = t278;
    *(uint64_t*)0x7fff001fed60 = v4586;

    // 0x141de7628: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t279;
    *(uint8_t*)0x7fff001fed5e = t280;
    *(uint8_t*)0x7fff001fed5d = t281;
    *(uint8_t*)0x7fff001fed5c = t282;
    *(uint8_t*)0x7fff001fed5b = t283;
    *(uint8_t*)0x7fff001fed5a = t284;
    *(uint8_t*)0x7fff001fed59 = t285;
    *(uint64_t*)0x7fff001fed58 = v4601;

    // 0x141de763d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t286;
    *(uint8_t*)0x7fff001fedae = t287;
    *(uint8_t*)0x7fff001fedad = t288;
    *(uint8_t*)0x7fff001fedac = t289;
    *(uint8_t*)0x7fff001fedab = t290;
    *(uint8_t*)0x7fff001fedaa = t291;
    *(uint8_t*)0x7fff001feda9 = t292;
    *(uint64_t*)0x7fff001feda8 = v4616;

    // 0x141de764b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t293;
    *(uint8_t*)0x7fff001feda6 = t294;
    *(uint8_t*)0x7fff001feda5 = t295;
    *(uint8_t*)0x7fff001feda4 = t296;
    *(uint8_t*)0x7fff001feda3 = t297;
    *(uint8_t*)0x7fff001feda2 = t298;
    *(uint8_t*)0x7fff001feda1 = t299;
    *(uint64_t*)0x7fff001feda0 = v4629;

    // 0x141de7684: mov qword ptr [r13 + rcx], r8
    *(uint8_t*)0x7fff001ff03f = t300;
    *(uint8_t*)0x7fff001ff03e = t301;
    *(uint8_t*)0x7fff001ff03d = t302;
    *(uint8_t*)0x7fff001ff03c = t303;
    *(uint8_t*)0x7fff001ff03b = t304;
    *(uint8_t*)0x7fff001ff03a = t305;
    *(uint8_t*)0x7fff001ff039 = t306;
    *(uint64_t*)0x7fff001ff038 = v4614;

    // 0x141de769f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x659b43bb2cd9ff9b;

    // 0x141de76d1: mov qword ptr [r11 + r14], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4778;

    // 0x141de76db: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4791;

    // 0x141de7771: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t307;
    *(uint8_t*)0x7fff001fed7e = t308;
    *(uint8_t*)0x7fff001fed7d = t309;
    *(uint8_t*)0x7fff001fed7c = t310;
    *(uint8_t*)0x7fff001fed7b = t311;
    *(uint8_t*)0x7fff001fed7a = t312;
    *(uint8_t*)0x7fff001fed79 = t313;
    *(uint64_t*)0x7fff001fed78 = v4599;

    // 0x141de77cc: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5070;

    // 0x141de77df: and ecx, r9d
    *(bytes<0>*)<sym> = t314;

    // 0x141de77e5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t315;
    *(uint8_t*)0x7fff001fee0e = t316;
    *(uint8_t*)0x7fff001fee0d = t317;
    *(uint8_t*)0x7fff001fee0c = t318;
    *(uint8_t*)0x7fff001fee0b = t319;
    *(uint8_t*)0x7fff001fee0a = t320;
    *(uint8_t*)0x7fff001fee09 = t321;
    *(uint64_t*)0x7fff001fee08 = v5099;

    // 0x141de7818: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t322;
    *(uint8_t*)0x7fff001fed6e = t323;
    *(uint8_t*)0x7fff001fed6d = t324;
    *(uint8_t*)0x7fff001fed6c = t325;
    *(uint8_t*)0x7fff001fed6b = t326;
    *(uint8_t*)0x7fff001fed6a = t327;
    *(uint8_t*)0x7fff001fed69 = t328;
    *(uint64_t*)0x7fff001fed68 = v5170;

    // 0x141de78b1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5353;

    // 0x141de78ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x37fc03e55f539c40;

    // 0x141de7914: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdb48a3f311536a7d;

    // 0x141de794c: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v5522;

    // 0x141de7967: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe3d574f40f424fdc;

    // 0x141de7999: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5623;

    // 0x141de79a7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xc9;
    *(uint8_t*)0x7fff001fedb6 = 0xb6;
    *(uint8_t*)0x7fff001fedb5 = 0xd5;
    *(uint8_t*)0x7fff001fedb4 = 0xef;
    *(uint8_t*)0x7fff001fedb3 = 0xc2;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v5652;

    // 0x141de79b4: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5370;

    // 0x141de7a48: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5848;

    // 0x141de7a60: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x536d43a9090f76ae;

    // 0x141de7aa6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x85c5726c40a2fca1;

    // 0x141de7ade: mov dword ptr [r12 + rcx], r14d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x141de7af8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x67d3035fe5842c6f;

    // 0x141de7b6c: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t329;
    *(uint8_t*)0x7fff001fee26 = t330;
    *(uint8_t*)0x7fff001fee25 = t331;
    *(uint8_t*)0x7fff001fee24 = t332;
    *(uint8_t*)0x7fff001fee23 = t333;
    *(uint8_t*)0x7fff001fee22 = t334;
    *(uint8_t*)0x7fff001fee21 = t335;
    *(uint64_t*)0x7fff001fee20 = v6209;

    // 0x141de7b77: mov eax, r10d
    *(bytes<0>*)<sym> = t336;

    // 0x141de7b7a: and eax, 0x11b2ac
    *(bytes<0>*)<sym> = t337;

    // 0x141de7b7f: add eax, eax
    *(bytes<0>*)<sym> = t338;

    // 0x141de7b86: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t339;

    // 0x141de7b8f: and ebx, ecx
    *(bytes<0>*)<sym> = t340;

    // 0x141de7b91: neg eax
    *(bytes<0>*)<sym> = t341;

    // 0x141de7b93: add eax, r10d
    *(bytes<0>*)<sym> = t342;

    // 0x141de7b96: add eax, 0x31b2ac
    *(bytes<0>*)<sym> = t343;

    // 0x141de7b9b: and eax, ecx
    *(bytes<0>*)<sym> = t344;

    // 0x141de7bab: and esi, 0x2f6b97
    *(bytes<0>*)<sym> = t345;

    // 0x141de7bb4: cmp ebx, edx
    *(bytes<0>*)<sym> = t346;

    // 0x141de7bbd: cmp eax, ebx
    *(bytes<0>*)<sym> = t347;

    // 0x141de7bc3: add r11d, r13d
    *(bytes<0>*)<sym> = t348;

    // 0x141de7bcb: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t349;

    // 0x141de7bd2: and r9d, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x141de7bd5: sub ebx, esi
    *(bytes<0>*)<sym> = t351;

    // 0x141de7bd7: sub ebx, r8d
    *(bytes<0>*)<sym> = t352;

    // 0x141de7bda: and ecx, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x141de7bee: and r10d, 0x97c1a
    *(bytes<0>*)<sym> = t354;

    // 0x141de7bf7: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t355;

    // 0x141de7c01: and ebx, r13d
    *(bytes<0>*)<sym> = t356;

    // 0x141de7c07: cmp r9d, edx
    *(bytes<0>*)<sym> = t357;

    // 0x141de7c0e: or r11d, ebx
    *(bytes<0>*)<sym> = t358;

    // 0x141de7c11: add esi, r8d
    *(bytes<0>*)<sym> = t359;

    // 0x141de7c14: neg esi
    *(bytes<0>*)<sym> = t360;

    // 0x141de7c18: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t361;

    // 0x141de7c21: and edx, r8d
    *(bytes<0>*)<sym> = t362;

    // 0x141de7c26: cmp ecx, r9d
    *(bytes<0>*)<sym> = t363;

    // 0x141de7c3f: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6560;

    // 0x141de7c43: or esi, edx
    *(bytes<0>*)<sym> = t364;

    // 0x141de7c45: or esi, r10d
    *(bytes<0>*)<sym> = t365;

    // 0x141de7c48: add r11d, r14d
    *(bytes<0>*)<sym> = t366;

    // 0x141de7c4b: sub r11d, esi
    *(bytes<0>*)<sym> = t367;

    // 0x141de7c5b: add r11d, 0xcbe0d
    *(bytes<0>*)<sym> = t368;

    // 0x141de7c81: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t369;
    *(uint8_t*)0x7fff001fee16 = t370;
    *(uint8_t*)0x7fff001fee15 = t371;
    *(uint8_t*)0x7fff001fee14 = t372;
    *(uint8_t*)0x7fff001fee13 = t373;
    *(uint8_t*)0x7fff001fee12 = t374;
    *(uint8_t*)0x7fff001fee11 = t375;
    *(uint64_t*)0x7fff001fee10 = v6632;

    // 0x141de7cd6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x88;
    *(uint8_t*)0x7fff001fedbe = 0x87;
    *(uint8_t*)0x7fff001fedbd = 0x27;
    *(uint8_t*)0x7fff001fedbc = 0xd8;
    *(uint8_t*)0x7fff001fedbb = 0xd;
    *(uint8_t*)0x7fff001fedba = 0x83;
    *(uint8_t*)0x7fff001fedb9 = 0x19;
    *(uint64_t*)0x7fff001fedb8 = v6776;

    // 0x141de7ceb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t376;
    *(uint8_t*)0x7fff001fedc6 = t377;
    *(uint8_t*)0x7fff001fedc5 = t378;
    *(uint8_t*)0x7fff001fedc4 = t379;
    *(uint8_t*)0x7fff001fedc3 = t380;
    *(uint8_t*)0x7fff001fedc2 = t381;
    *(uint8_t*)0x7fff001fedc1 = t382;
    *(uint64_t*)0x7fff001fedc0 = v6809;

    // 0x141de7d0a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6844;

    // 0x141de7d26: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6879;

    // 0x141de7d42: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6914;

    // 0x141de7d5a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6947;

    // 0x141de7d93: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t383;
    *(uint8_t*)0x7fff001fee46 = t384;
    *(uint8_t*)0x7fff001fee45 = t385;
    *(uint8_t*)0x7fff001fee44 = t386;
    *(uint8_t*)0x7fff001fee43 = t387;
    *(uint8_t*)0x7fff001fee42 = t388;
    *(uint8_t*)0x7fff001fee41 = t389;
    *(uint64_t*)0x7fff001fee40 = v7037;

    // 0x141de7d97: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
    *(uint64_t*)0x7fff001fee48 = v7027;

    // 0x141de7e9c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
    *(uint64_t*)0x7fff001fee70 = v7365;

    // 0x141de7f5d: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t404;
    *(uint8_t*)0x7fff001fef2e = t405;
    *(uint8_t*)0x7fff001fef2d = t406;
    *(uint8_t*)0x7fff001fef2c = t407;
    *(uint8_t*)0x7fff001fef2b = t408;
    *(uint8_t*)0x7fff001fef2a = t409;
    *(uint8_t*)0x7fff001fef29 = t410;
    *(uint64_t*)0x7fff001fef28 = v7594;

    // 0x141de7fc9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7714;

    // 0x141de8000: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t411;
    *(uint8_t*)0x7fff001fef96 = t412;
    *(uint8_t*)0x7fff001fef95 = t413;
    *(uint8_t*)0x7fff001fef94 = t414;
    *(uint8_t*)0x7fff001fef93 = t415;
    *(uint8_t*)0x7fff001fef92 = t416;
    *(uint8_t*)0x7fff001fef91 = t417;
    *(uint64_t*)0x7fff001fef90 = v7790;

    // 0x141de80b7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t418;
    *(uint8_t*)0x7fff001fefb6 = t419;
    *(uint8_t*)0x7fff001fefb5 = t420;
    *(uint8_t*)0x7fff001fefb4 = t421;
    *(uint8_t*)0x7fff001fefb3 = t422;
    *(uint8_t*)0x7fff001fefb2 = t423;
    *(uint8_t*)0x7fff001fefb1 = t424;
    *(uint64_t*)0x7fff001fefb0 = v8047;

    // 0x141de80f5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t425;
    *(uint8_t*)0x7fff001fefde = t426;
    *(uint8_t*)0x7fff001fefdd = t427;
    *(uint8_t*)0x7fff001fefdc = t428;
    *(uint8_t*)0x7fff001fefdb = t429;
    *(uint8_t*)0x7fff001fefda = t430;
    *(uint8_t*)0x7fff001fefd9 = t431;
    *(uint64_t*)0x7fff001fefd8 = v8112;

    // 0x14048f4f5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x14048f4fa;

    // 0x14048f502: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x14048f506;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t432;
    *(uint8_t*)0x7fff001feff6 = t433;
    *(uint8_t*)0x7fff001feff5 = t434;
    *(uint8_t*)0x7fff001feff4 = t435;
    *(uint8_t*)0x7fff001feff3 = t436;
    *(uint8_t*)0x7fff001feff2 = t437;
    *(uint8_t*)0x7fff001feff1 = t438;
    *(uint64_t*)0x7fff001feff0 = v8259;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t439;
    *(uint8_t*)0x7fff001fefee = t440;
    *(uint8_t*)0x7fff001fefed = t441;
    *(uint8_t*)0x7fff001fefec = t442;
    *(uint8_t*)0x7fff001fefeb = t443;
    *(uint8_t*)0x7fff001fefea = t444;
    *(uint8_t*)0x7fff001fefe9 = t445;
    *(uint64_t*)0x7fff001fefe8 = v8235;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t446;
    *(uint8_t*)0x7fff001fefe6 = t447;
    *(uint8_t*)0x7fff001fefe5 = t448;
    *(uint8_t*)0x7fff001fefe4 = t449;
    *(uint8_t*)0x7fff001fefe3 = t450;
    *(uint8_t*)0x7fff001fefe2 = t451;
    *(uint8_t*)0x7fff001fefe1 = t452;
    *(uint64_t*)0x7fff001fefe0 = v8257;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8233;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t453;
    *(uint8_t*)0x7fff001fefd6 = t454;
    *(uint8_t*)0x7fff001fefd5 = t455;
    *(uint8_t*)0x7fff001fefd4 = t456;
    *(uint8_t*)0x7fff001fefd3 = t457;
    *(uint8_t*)0x7fff001fefd2 = t458;
    *(uint8_t*)0x7fff001fefd1 = t459;
    *(uint64_t*)0x7fff001fefd0 = v8243;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t460;
    *(uint8_t*)0x7fff001fefce = t461;
    *(uint8_t*)0x7fff001fefcd = t462;
    *(uint8_t*)0x7fff001fefcc = t463;
    *(uint8_t*)0x7fff001fefcb = t464;
    *(uint8_t*)0x7fff001fefca = t465;
    *(uint8_t*)0x7fff001fefc9 = t466;
    *(uint64_t*)0x7fff001fefc8 = v8275;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t467;
    *(uint8_t*)0x7fff001fefc6 = t468;
    *(uint8_t*)0x7fff001fefc5 = t469;
    *(uint8_t*)0x7fff001fefc4 = t470;
    *(uint8_t*)0x7fff001fefc3 = t471;
    *(uint8_t*)0x7fff001fefc2 = t472;
    *(uint8_t*)0x7fff001fefc1 = t473;
    *(uint64_t*)0x7fff001fefc0 = v8265;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t474;
    *(uint8_t*)0x7fff001fefbe = t475;
    *(uint8_t*)0x7fff001fefbd = t476;
    *(uint8_t*)0x7fff001fefbc = t477;
    *(uint8_t*)0x7fff001fefbb = t478;
    *(uint8_t*)0x7fff001fefba = t479;
    *(uint8_t*)0x7fff001fefb9 = t480;
    *(uint64_t*)0x7fff001fefb8 = v8273;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t481;
    *(uint8_t*)0x7fff001fef16 = t482;
    *(uint8_t*)0x7fff001fef15 = t483;
    *(uint8_t*)0x7fff001fef14 = t484;
    *(uint8_t*)0x7fff001fef13 = t485;
    *(uint8_t*)0x7fff001fef12 = t486;
    *(uint8_t*)0x7fff001fef11 = t487;
    *(uint64_t*)0x7fff001fef10 = v8279;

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
