# Devirtualized pseudocode — chain bdll_1803ad651

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ad651` |
| seed | `0xdb4cb5d41e7fa5a8` |
| insns_emulated | `4963` |
| expected_insns | `1129` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd54c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2331 |
| raw mem_writes | 6998 |
| stmts after lifting | 4687 |
| constant-only writes before fold | 3106 |
| constant-only writes after fold  | 3106 |
| byte-stores coalesced | 258 |
| stmts killed by DCE | 2236 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd54e
```

## CSE common sub-expressions

```
    t1 = (v4736 - v4738)
    t2 = (v4740 + v4315)
    t3 = (v4748 + v4756)
    t4 = (v4785 - v4738)
    t5 = (v4776 + v4787)
    t6 = (v4797 - v4247)
    t7 = (v4805 - v4770)
    t8 = (v4821 + v4813)
    t9 = (v4833 - v4738)
   t10 = (v4728 + v4835)
   t11 = (v4843 - v4770)
   t12 = (v4859 + v4738)
   t13 = (v4861 + v4770)
   t14 = (v4932 - v4924)
   t15 = (v5147 - v4795)
   t16 = (v5157 + v5133)
   t17 = (v5175 + v4787)
   t18 = (v5182 - v5118)
   t19 = (v5196 - v5192)
   t20 = (v5212 + v5204)
   t21 = (v5139 + v4835)
   t22 = (v5118 + v4795)
   t23 = (v5222 - v5192)
   t24 = (v5230 + v5192)
   t25 = (v5334 - v5353)
   t26 = (v5369 - v5353)
   t27 = (v5376 - v5363)
   t28 = (v5392 + v5384)
   t29 = (v5363 + v5353)
   t30 = (v5410 - v5444)
   t31 = (v5446 + v5437)
   t32 = (v5462 + v5454)
   t33 = (v6079 ^ v6075)
   t34 = (v6081 * v6075)
   t35 = (v6092 >> 0x3c)
   t36 = (v6118 >> 0x6)
   t37 = zext<?>(v6129)
   t38 = (v6122 >> (zext<64>(extract<7:0>(v6094)) & 0x3f))
   t39 = (v6132 ^ v6088)
   t40 = (v6139 * v6075)
   t41 = (v6152 ^ v6150)
   t42 = (v6154 * v6150)
   t43 = (v6165 >> 0x3c)
   t44 = (v6174 >> 0x6)
   t45 = zext<?>(v6185)
   t46 = (v6178 >> (zext<64>(extract<7:0>(v6167)) & 0x3f))
   t47 = (v6188 ^ v6161)
   t48 = (v6195 * v6150)
   t49 = (v6202 ^ v6146)
   t50 = concat(0x0, ((v6279 == 1) ? 0x1 : 0x0))
   t51 = (v6298 ^ v6296)
   t52 = (v6300 * v6296)
   t53 = (v6311 >> 0x3c)
   t54 = (v6320 >> 0x6)
   t55 = zext<?>(v6331)
   t56 = (v6324 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
   t57 = (v6334 ^ v6307)
   t58 = (v6358 * v6296)
   t59 = (v6365 ^ v6146)
   t60 = concat(extract<63:8>(v6345), ((v6384 == 1) ? 0x1 : 0x0))
   t61 = (v6394 ^ v6392)
   t62 = (v6396 * v6392)
   t63 = (v6407 >> 0x3c)
   t64 = (v6416 >> 0x6)
   t65 = zext<?>(v6427)
   t66 = (v6420 >> (zext<64>(extract<7:0>(v6409)) & 0x3f))
   t67 = (v6430 ^ v6403)
   t68 = (v6437 * v6392)
   t69 = zext<?>(v6448)
   t70 = concat(extract<63:8>(v6449), (((v6279 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)))
   t71 = concat(extract<63:8>(v6449), 0x0)
   t72 = (v6444 ^ v6146)
   t73 = concat(0x0, ((v6487 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v6491)
   t75 = (v6503 ^ v6501)
   t76 = (v6505 * v6501)
   t77 = (v6516 >> 0x3c)
   t78 = (v6525 >> 0x6)
   t79 = zext<?>(v6538)
   t80 = (v6531 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
   t81 = (v6541 ^ v6527)
   t82 = (v6548 * v6501)
   t83 = (v6555 ^ v6146)
   t84 = (v6559 - v6067)
   t85 = (v6593 + v6574)
   t86 = (v7295 - v7288)
   t87 = (v7305 + v7297)
   t88 = (v7372 - v7357)
   t89 = (v7388 + v7380)
   t90 = (v7307 - v7357)
   t91 = (v7357 + v7288)
   t92 = (v7436 + v7428)
   t93 = (v7528 - v7521)
   t94 = (v7553 - v7540)
   t95 = (v7569 + v7561)
   t96 = (v7540 + v7521)
   t97 = (v7530 - v7540)
   t98 = (v7745 - v7363)
   t99 = (v7755 + v7747)
  t100 = (v7796 + v7790)
  t101 = zext<?>(v8054)
  t102 = concat(extract<63:8>(v8055), (((v6487 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)))
  t103 = concat(extract<63:8>(v8055), 0x0)
  t104 = (v13719 - v13717)
  t105 = (v13828 - v13835)
  t106 = (v13845 + v13837)
  t107 = (v13835 + v13875)
  t108 = (v13881 - v13888)
  t109 = (v13898 + v13890)
  t110 = (v13912 * v13835)
  t111 = (v13875 + v13908)
  t112 = (v13914 - v13918)
  t113 = -(v13918)
  t114 = (v13942 - v13835)
  t115 = (v13944 + v13954)
  t116 = (v13981 + v13973)
  t117 = (v13908 + v13888)
  t118 = (v15679 * v15677)
  t119 = (v15685 >> 0x20)
  t120 = (v15694 >> 0x3c)
  t121 = (v15687 >> (zext<64>(extract<7:0>(v15696)) & 0x3f))
  t122 = (v15703 ^ v15681)
  t123 = (v15710 * v15677)
  t124 = (v15717 ^ v15675)
  t125 = (v15728 * v15721)
  t126 = -(v15730)
  t127 = (v15746 * v15721)
  t128 = -(v15748)
  t129 = (v15764 * v15721)
  t130 = -(v15766)
  t131 = (v15782 * v15721)
  t132 = -(v15784)
  t133 = (v15800 * v15721)
  t134 = (v15806 ^ v15675)
  t135 = (v15808 ^ v15802)
  t136 = (v15822 * v15721)
  t137 = (v15828 - v15824)
  t138 = extract<63:56>(v2059)
  t139 = extract<55:48>(v2059)
  t140 = extract<47:40>(v2059)
  t141 = extract<39:32>(v2059)
  t142 = extract<31:24>(v2059)
  t143 = extract<23:16>(v2059)
  t144 = extract<15:8>(v2059)
  t145 = extract<63:56>(v2050)
  t146 = extract<55:48>(v2050)
  t147 = extract<47:40>(v2050)
  t148 = extract<39:32>(v2050)
  t149 = extract<31:24>(v2050)
  t150 = extract<23:16>(v2050)
  t151 = extract<15:8>(v2050)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2048)
  t160 = extract<55:48>(v2048)
  t161 = extract<47:40>(v2048)
  t162 = extract<39:32>(v2048)
  t163 = extract<31:24>(v2048)
  t164 = extract<23:16>(v2048)
  t165 = extract<15:8>(v2048)
  t166 = extract<63:56>(v2049)
  t167 = extract<55:48>(v2049)
  t168 = extract<47:40>(v2049)
  t169 = extract<39:32>(v2049)
  t170 = extract<31:24>(v2049)
  t171 = extract<23:16>(v2049)
  t172 = extract<15:8>(v2049)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2054)
  t181 = extract<55:48>(v2054)
  t182 = extract<47:40>(v2054)
  t183 = extract<39:32>(v2054)
  t184 = extract<31:24>(v2054)
  t185 = extract<23:16>(v2054)
  t186 = extract<15:8>(v2054)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2247)
  t195 = extract<55:48>(v2247)
  t196 = extract<47:40>(v2247)
  t197 = extract<39:32>(v2247)
  t198 = extract<31:24>(v2247)
  t199 = extract<23:16>(v2247)
  t200 = extract<15:8>(v2247)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2053)
  t209 = extract<55:48>(v2053)
  t210 = extract<47:40>(v2053)
  t211 = extract<39:32>(v2053)
  t212 = extract<31:24>(v2053)
  t213 = extract<23:16>(v2053)
  t214 = extract<15:8>(v2053)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v2880)
  t223 = extract<55:48>(v2880)
  t224 = extract<47:40>(v2880)
  t225 = extract<39:32>(v2880)
  t226 = extract<31:24>(v2880)
  t227 = extract<23:16>(v2880)
  t228 = extract<15:8>(v2880)
  t229 = extract<63:56>(v2995)
  t230 = extract<55:48>(v2995)
  t231 = extract<47:40>(v2995)
  t232 = extract<39:32>(v2995)
  t233 = extract<31:24>(v2995)
  t234 = extract<23:16>(v2995)
  t235 = extract<15:8>(v2995)
  t236 = extract<63:56>(v3008)
  t237 = extract<55:48>(v3008)
  t238 = extract<47:40>(v3008)
  t239 = extract<39:32>(v3008)
  t240 = extract<31:24>(v3008)
  t241 = extract<23:16>(v3008)
  t242 = extract<15:8>(v3008)
  t243 = extract<63:56>(v3021)
  t244 = extract<55:48>(v3021)
  t245 = extract<47:40>(v3021)
  t246 = extract<39:32>(v3021)
  t247 = extract<31:24>(v3021)
  t248 = extract<23:16>(v3021)
  t249 = extract<15:8>(v3021)
  t250 = extract<63:56>(v3034)
  t251 = extract<55:48>(v3034)
  t252 = extract<47:40>(v3034)
  t253 = extract<39:32>(v3034)
  t254 = extract<31:24>(v3034)
  t255 = extract<23:16>(v3034)
  t256 = extract<15:8>(v3034)
  t257 = extract<63:56>(v3047)
  t258 = extract<55:48>(v3047)
  t259 = extract<47:40>(v3047)
  t260 = extract<39:32>(v3047)
  t261 = extract<31:24>(v3047)
  t262 = extract<23:16>(v3047)
  t263 = extract<15:8>(v3047)
  t264 = extract<63:56>(v3060)
  t265 = extract<55:48>(v3060)
  t266 = extract<47:40>(v3060)
  t267 = extract<39:32>(v3060)
  t268 = extract<31:24>(v3060)
  t269 = extract<23:16>(v3060)
  t270 = extract<15:8>(v3060)
  t271 = extract<63:56>(v3075)
  t272 = extract<55:48>(v3075)
  t273 = extract<47:40>(v3075)
  t274 = extract<39:32>(v3075)
  t275 = extract<31:24>(v3075)
  t276 = extract<23:16>(v3075)
  t277 = extract<15:8>(v3075)
  t278 = extract<63:56>(v3092)
  t279 = extract<55:48>(v3092)
  t280 = extract<47:40>(v3092)
  t281 = extract<39:32>(v3092)
  t282 = extract<31:24>(v3092)
  t283 = extract<23:16>(v3092)
  t284 = extract<15:8>(v3092)
  t285 = extract<63:56>(v3088)
  t286 = extract<55:48>(v3088)
  t287 = extract<47:40>(v3088)
  t288 = extract<39:32>(v3088)
  t289 = extract<31:24>(v3088)
  t290 = extract<23:16>(v3088)
  t291 = extract<15:8>(v3088)
  t292 = extract<63:56>(v3503)
  t293 = extract<55:48>(v3503)
  t294 = extract<47:40>(v3503)
  t295 = extract<39:32>(v3503)
  t296 = extract<31:24>(v3503)
  t297 = extract<23:16>(v3503)
  t298 = extract<15:8>(v3503)
  t299 = extract<63:56>(v3626)
  t300 = extract<55:48>(v3626)
  t301 = extract<47:40>(v3626)
  t302 = extract<39:32>(v3626)
  t303 = extract<31:24>(v3626)
  t304 = extract<23:16>(v3626)
  t305 = extract<15:8>(v3626)
  t306 = extract<63:56>(v4903)
  t307 = extract<55:48>(v4903)
  t308 = extract<47:40>(v4903)
  t309 = extract<39:32>(v4903)
  t310 = extract<31:24>(v4903)
  t311 = extract<23:16>(v4903)
  t312 = extract<15:8>(v4903)
  t313 = extract<63:56>(v4960)
  t314 = extract<55:48>(v4960)
  t315 = extract<47:40>(v4960)
  t316 = extract<39:32>(v4960)
  t317 = extract<31:24>(v4960)
  t318 = extract<23:16>(v4960)
  t319 = extract<15:8>(v4960)
  t320 = extract<63:56>(v5280)
  t321 = extract<55:48>(v5280)
  t322 = extract<47:40>(v5280)
  t323 = extract<39:32>(v5280)
  t324 = extract<31:24>(v5280)
  t325 = extract<23:16>(v5280)
  t326 = extract<15:8>(v5280)
  t327 = extract<63:56>(v5416)
  t328 = extract<55:48>(v5416)
  t329 = extract<47:40>(v5416)
  t330 = extract<39:32>(v5416)
  t331 = extract<31:24>(v5416)
  t332 = extract<23:16>(v5416)
  t333 = extract<15:8>(v5416)
  t334 = extract<31:0>(v6094)
  t335 = extract<31:0>(v6167)
  t336 = (v6257 - v6264)
  t337 = extract<31:0>(v6313)
  t338 = extract<63:56>(v6345)
  t339 = extract<55:48>(v6345)
  t340 = extract<47:40>(v6345)
  t341 = extract<39:32>(v6345)
  t342 = extract<31:24>(v6345)
  t343 = extract<23:16>(v6345)
  t344 = extract<15:8>(v6345)
  t345 = (v6369 - v6376)
  t346 = extract<31:0>(v6409)
  t347 = extract<31:0>(v6283)
  t348 = (v6465 - v6472)
  t349 = extract<31:0>(v6489)
  t350 = ((v6487 == 1) ? 0x1 : 0x0)
  t351 = extract<31:0>(v6518)
  t352 = extract<63:56>(v7130)
  t353 = extract<55:48>(v7130)
  t354 = extract<47:40>(v7130)
  t355 = extract<39:32>(v7130)
  t356 = extract<31:24>(v7130)
  t357 = extract<23:16>(v7130)
  t358 = extract<15:8>(v7130)
  t359 = extract<63:56>(v7468)
  t360 = extract<55:48>(v7468)
  t361 = extract<47:40>(v7468)
  t362 = extract<39:32>(v7468)
  t363 = extract<31:24>(v7468)
  t364 = extract<23:16>(v7468)
  t365 = extract<15:8>(v7468)
  t366 = extract<63:56>(v7615)
  t367 = extract<55:48>(v7615)
  t368 = extract<47:40>(v7615)
  t369 = extract<39:32>(v7615)
  t370 = extract<31:24>(v7615)
  t371 = extract<23:16>(v7615)
  t372 = extract<15:8>(v7615)
  t373 = extract<63:56>(v7804)
  t374 = extract<55:48>(v7804)
  t375 = extract<47:40>(v7804)
  t376 = extract<39:32>(v7804)
  t377 = extract<31:24>(v7804)
  t378 = extract<23:16>(v7804)
  t379 = extract<15:8>(v7804)
  t380 = extract<63:56>(v8473)
  t381 = extract<55:48>(v8473)
  t382 = extract<47:40>(v8473)
  t383 = extract<39:32>(v8473)
  t384 = extract<31:24>(v8473)
  t385 = extract<23:16>(v8473)
  t386 = extract<15:8>(v8473)
  t387 = extract<63:56>(v12133)
  t388 = extract<55:48>(v12133)
  t389 = extract<47:40>(v12133)
  t390 = extract<39:32>(v12133)
  t391 = extract<31:24>(v12133)
  t392 = extract<23:16>(v12133)
  t393 = extract<15:8>(v12133)
  t394 = extract<63:56>(v12146)
  t395 = extract<55:48>(v12146)
  t396 = extract<47:40>(v12146)
  t397 = extract<39:32>(v12146)
  t398 = extract<31:24>(v12146)
  t399 = extract<23:16>(v12146)
  t400 = extract<15:8>(v12146)
  t401 = extract<63:56>(v12159)
  t402 = extract<55:48>(v12159)
  t403 = extract<47:40>(v12159)
  t404 = extract<39:32>(v12159)
  t405 = extract<31:24>(v12159)
  t406 = extract<23:16>(v12159)
  t407 = extract<15:8>(v12159)
  t408 = extract<63:56>(v12198)
  t409 = extract<55:48>(v12198)
  t410 = extract<47:40>(v12198)
  t411 = extract<39:32>(v12198)
  t412 = extract<31:24>(v12198)
  t413 = extract<23:16>(v12198)
  t414 = extract<15:8>(v12198)
  t415 = extract<63:56>(v13805)
  t416 = extract<55:48>(v13805)
  t417 = extract<47:40>(v13805)
  t418 = extract<39:32>(v13805)
  t419 = extract<31:24>(v13805)
  t420 = extract<23:16>(v13805)
  t421 = extract<15:8>(v13805)
  t422 = extract<63:56>(v14595)
  t423 = extract<55:48>(v14595)
  t424 = extract<47:40>(v14595)
  t425 = extract<39:32>(v14595)
  t426 = extract<31:24>(v14595)
  t427 = extract<23:16>(v14595)
  t428 = extract<15:8>(v14595)
  t429 = extract<63:56>(v14052)
  t430 = extract<55:48>(v14052)
  t431 = extract<47:40>(v14052)
  t432 = extract<39:32>(v14052)
  t433 = extract<31:24>(v14052)
  t434 = extract<23:16>(v14052)
  t435 = extract<15:8>(v14052)
  t436 = extract<63:56>(v15537)
  t437 = extract<55:48>(v15537)
  t438 = extract<47:40>(v15537)
  t439 = extract<39:32>(v15537)
  t440 = extract<31:24>(v15537)
  t441 = extract<23:16>(v15537)
  t442 = extract<15:8>(v15537)
  t443 = extract<63:56>(v15557)
  t444 = extract<55:48>(v15557)
  t445 = extract<47:40>(v15557)
  t446 = extract<39:32>(v15557)
  t447 = extract<31:24>(v15557)
  t448 = extract<23:16>(v15557)
  t449 = extract<15:8>(v15557)
  t450 = extract<63:56>(v15515)
  t451 = extract<55:48>(v15515)
  t452 = extract<47:40>(v15515)
  t453 = extract<39:32>(v15515)
  t454 = extract<31:24>(v15515)
  t455 = extract<23:16>(v15515)
  t456 = extract<15:8>(v15515)
  t457 = extract<63:56>(v15549)
  t458 = extract<55:48>(v15549)
  t459 = extract<47:40>(v15549)
  t460 = extract<39:32>(v15549)
  t461 = extract<31:24>(v15549)
  t462 = extract<23:16>(v15549)
  t463 = extract<15:8>(v15549)
  t464 = extract<7:0>(v15824)
  t465 = (0x2 * extract<7:0>(v15824))
  t466 = (0x3 * extract<7:0>(v15824))
  t467 = (0x4 * extract<7:0>(v15824))
  t468 = (0x5 * extract<7:0>(v15824))
  t469 = (0x6 * extract<7:0>(v15824))
  t470 = (0x7 * extract<7:0>(v15824))
  t471 = (0x8 * extract<7:0>(v15824))
  t472 = (0x9 * extract<7:0>(v15824))
  t473 = (0xa * extract<7:0>(v15824))
  t474 = (0xb * extract<7:0>(v15824))
  t475 = (0xc * extract<7:0>(v15824))
  t476 = (0xd * extract<7:0>(v15824))
  t477 = (0xe * extract<7:0>(v15824))
  t478 = (0xf * extract<7:0>(v15824))
  t479 = (0x10 * extract<7:0>(v15824))
  t480 = (0x11 * extract<7:0>(v15824))
  t481 = (0x12 * extract<7:0>(v15824))
  t482 = (0x13 * extract<7:0>(v15824))
  t483 = (0x14 * extract<7:0>(v15824))
  t484 = (0x15 * extract<7:0>(v15824))
  t485 = (0x16 * extract<7:0>(v15824))
  t486 = (0x17 * extract<7:0>(v15824))
  t487 = (0x18 * extract<7:0>(v15824))
  t488 = (0x19 * extract<7:0>(v15824))
  t489 = (0x1a * extract<7:0>(v15824))
  t490 = (0x1b * extract<7:0>(v15824))
  t491 = (0x1c * extract<7:0>(v15824))
  t492 = (0x1d * extract<7:0>(v15824))
  t493 = (0x1e * extract<7:0>(v15824))
  t494 = (0x1f * extract<7:0>(v15824))
  t495 = (0x20 * extract<7:0>(v15824))
  t496 = (0x21 * extract<7:0>(v15824))
  t497 = (0x22 * extract<7:0>(v15824))
  t498 = (0x23 * extract<7:0>(v15824))
  t499 = (0x24 * extract<7:0>(v15824))
  t500 = (0x25 * extract<7:0>(v15824))
  t501 = (0x26 * extract<7:0>(v15824))
  t502 = (0x27 * extract<7:0>(v15824))
  t503 = (0x28 * extract<7:0>(v15824))
  t504 = (0x29 * extract<7:0>(v15824))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815fe277: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b18c6f: mov rbp, rsp
    rbp = v2770;

    // 0x180b18c79: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b18c84: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180b18c8c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180b18cab: mov rdx, r8
    rdx = v2820;

    // 0x180b18cd0: mov r9, rax
    r9 = v2865;

    // 0x180b18cd7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b18d11: or r10, r9
    r10 = v2940;

    // 0x180b18d14: imul rsi, r10
    rsi = v2840;

    // 0x180b18d1e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b18d33: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b18d3f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b18d4e: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x180b18d5a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180b18d69: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180b18d75: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180b18d89: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180b18d98: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x180b18da0: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180b18da8: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180b18ded: mov r14, r8
    r14 = v2820;

    // 0x180b18e00: imul r15, r10
    r15 = v3165;

    // 0x180b18e25: mov r14, r8
    r14 = v2820;

    // 0x180b18e38: imul r15, r10
    r15 = v3227;

    // 0x180b18e5d: mov rbx, r8
    rbx = v2820;

    // 0x180b18e70: imul r14, r10
    r14 = v3289;

    // 0x180b18e74: mov rcx, rdi
    rcx = v2805;

    // 0x180b18e98: mov r11, r8
    r11 = v2820;

    // 0x180b18eab: imul rbx, r10
    rbx = v3353;

    // 0x180b18eb6: mov r14, rcx
    r14 = v3301;

    // 0x180b18ed7: mov rdi, r8
    rdi = v2820;

    // 0x180b18eea: imul rbx, r10
    rbx = v3428;

    // 0x180b18efb: mov rdi, r15
    rdi = v3456;

    // 0x180b18efe: sub rdi, r9
    rdi = v3458;

    // 0x180b18f30: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2880;

    // 0x180b18f45: mov r11, r14
    r11 = v3384;

    // 0x180b18f48: sub r11, r9
    r11 = v3525;

    // 0x180b18f4e: mov rdx, r10
    rdx = v3499;

    // 0x180b18f55: imul rdx, rdi
    rdx = v3460;

    // 0x180b18f6c: mov rsi, r9
    rsi = v3090;

    // 0x180b18f6f: add rdx, r9
    rdx = v3556;

    // 0x180b18f72: mov r11, qword ptr [rbp - 0x50]
    r11 = v2910;

    // 0x180b18f7a: add rdx, rbx
    rdx = v3588;

    // 0x180b18f7d: sub rdi, rbx
    rdi = v3578;

    // 0x180b18f80: mov r9, qword ptr [rbp - 0x48]
    r9 = v2865;

    // 0x180b18f88: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3092;

    // 0x180b18f8c: sub rcx, rsi
    rcx = v3624;

    // 0x180b18f97: add r11, rsi
    r11 = v3586;

    // 0x180b18f9e: mov r11, rsi
    r11 = v3586;

    // 0x180b18fb3: mov rdi, rdx
    rdi = v3677;

    // 0x180b18fc7: or rbx, rdi
    rbx = v3683;

    // 0x180b18fca: mov rdi, r15
    rdi = v3456;

    // 0x180b18fd0: mov r15, rdi
    r15 = v3724;

    // 0x180b18fd3: imul r15, r10
    r15 = v3732;

    // 0x180b19007: mov r10, qword ptr [rbp - 0x50]
    r10 = v2910;

    // 0x180b1900f: add rbx, rax
    rbx = v3792;

    // 0x180b19012: sub rdi, rax
    rdi = v3800;

    // 0x180b19019: mov r12, r9
    r12 = v3618;

    // 0x180b1901c: mov rax, qword ptr [rbp - 0x10]
    rax = v3060;

    // 0x180b19020: sub rax, rsi
    rax = v3836;

    // 0x180b19027: add rax, rsi
    rax = v3586;

    // 0x180b1904b: imul rdi, qword ptr [rbp - 0x38]
    rdi = v3888;

    // 0x180b1908a: or rdi, rcx
    rdi = v3931;

    // 0x180b190ab: mov rax, rbx
    rax = v4019;

    // 0x180b190b1: mov rcx, rax
    rcx = v4023;

    // 0x180b190b4: mov r14, qword ptr [rbp - 0x18]
    r14 = v3499;

    // 0x180b190b8: imul rcx, r14
    rcx = v4031;

    // 0x180b190dd: add rdi, r8
    rdi = v4068;

    // 0x180b190e0: sub rax, r8
    rax = v4084;

    // 0x180b190f0: sub rcx, rsi
    rcx = v4114;

    // 0x180b19108: add r8, rsi
    r8 = v3586;

    // 0x180b19113: mov r9, rsi
    r9 = v3586;

    // 0x180b19125: or r11, rax
    r11 = v4170;

    // 0x180b19128: mov rax, rbx
    rax = v4019;

    // 0x180b1912e: imul rax, r14
    rax = v4209;

    // 0x180b19132: mov r15, r13
    r15 = v2807;

    // 0x180b19160: mov rax, rsi
    rax = v3586;

    // 0x180b19169: mov r11, rsi
    r11 = v3586;

    // 0x180b19182: or r11, rdx
    r11 = v4265;

    // 0x180b1918f: mov r14, rsi
    r14 = v3586;

    // 0x180b19192: xor r14, r8
    r14 = v4322;

    // 0x180b19199: mov rdx, r14
    rdx = v4333;

    // 0x180b191ad: mov rax, r14
    rax = v4333;

    // 0x180b191ce: mov r14, rsi
    r14 = v3586;

    // 0x180b191d1: xor r14, r8
    r14 = v4407;

    // 0x180b191d8: mov rdx, r14
    rdx = v4418;

    // 0x180b191df: mov rsi, r14
    rsi = v4418;

    // 0x180b191f6: mov rdi, rsi
    rdi = v4458;

    // 0x180b19206: mov rsi, rcx
    rsi = v4473;

    // 0x180b1921a: mov r8, r9
    r8 = v4168;

    // 0x180b1921d: xor r8, rax
    r8 = v4493;

    // 0x180b19224: mov rdx, r8
    rdx = v4504;

    // 0x180b1922b: mov r14, r8
    r14 = v4504;

    // 0x180b19242: mov rbx, rdi
    rbx = v4469;

    // 0x180b19267: mov r14, r12
    r14 = v4592;

    // 0x180b1926f: or rcx, rsi
    rcx = v4480;

    // 0x180b1927f: mov r8, r9
    r8 = v4168;

    // 0x180b19282: xor r8, rdi
    r8 = v4620;

    // 0x180b19289: mov rsi, r8
    rsi = v4631;

    // 0x180b19290: mov rdx, r8
    rdx = v4631;

    // 0x180b192c6: mov rdx, rcx
    rdx = v4706;

    // 0x180b192da: mov rax, rcx
    rax = v4728;

    // 0x180b192dd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3060;

    // 0x180b192e1: sub rax, rbx
    rax = t1;

    // 0x180b192e4: add rax, r11
    rax = t2;

    // 0x180b192e7: imul r14, rdx
    r14 = v4596;

    // 0x180b192eb: add rax, r14
    rax = t3;

    // 0x180b192ee: mov r13, qword ptr [rbp - 0x18]
    r13 = v3499;

    // 0x180b192f2: imul rax, r13
    rax = v4760;

    // 0x180b19303: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2980;

    // 0x180b1930a: mov r11, rdi
    r11 = v4783;

    // 0x180b1930d: sub r11, rbx
    r11 = t4;

    // 0x180b19310: mov r15, rbx
    r15 = v4738;

    // 0x180b19313: add rdx, r11
    rdx = t5;

    // 0x180b19316: sub rdx, r10
    rdx = t6;

    // 0x180b19319: sub rdx, rax
    rdx = t7;

    // 0x180b19326: add rsi, rdx
    rsi = t8;

    // 0x180b19330: mov r8, r14
    r8 = v4831;

    // 0x180b19333: sub r8, rbx
    r8 = t9;

    // 0x180b19336: add rcx, r8
    rcx = t10;

    // 0x180b19339: sub rcx, rax
    rcx = t11;

    // 0x180b1933c: mov rdx, r10
    rdx = v4247;

    // 0x180b1933f: add rdx, rbx
    rdx = t12;

    // 0x180b19342: add rdx, rax
    rdx = t13;

    // 0x180b19345: mov r10, qword ptr [rbp - 0x50]
    r10 = v2910;

    // 0x180b1934d: sub rcx, rsi
    rcx = v4851;

    // 0x180b19350: add rdx, rsi
    rdx = v4869;

    // 0x180b19358: add rdx, rcx
    rdx = v4891;

    // 0x180b1935f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3626;

    // 0x180b19363: imul rcx, r13
    rcx = v4922;

    // 0x180b19367: mov r13, r9
    r13 = v4168;

    // 0x180b1936a: mov rax, qword ptr [rbp - 0x30]
    rax = v4041;

    // 0x180b1936e: sub rax, r9
    rax = v4930;

    // 0x180b19371: sub rax, rcx
    rax = t14;

    // 0x180b19374: add rcx, r9
    rcx = v4924;

    // 0x180b1937b: add rax, rcx
    rax = v4948;

    // 0x180b1938c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2807;

    // 0x180b193a6: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5008;

    // 0x180b193ae: mov r9, rdi
    r9 = v4783;

    // 0x180b193f4: sub r12, r13
    r12 = v4592;

    // 0x180b193f7: imul r12, qword ptr [rbp - 0x20]
    r12 = v5125;

    // 0x180b19409: mov rcx, rax
    rcx = v5139;

    // 0x180b1940c: sub rcx, r15
    rcx = t15;

    // 0x180b1940f: add rcx, r13
    rcx = v5149;

    // 0x180b19412: add rcx, r12
    rcx = t16;

    // 0x180b19422: add rsi, r11
    rsi = t17;

    // 0x180b19425: mov r11, qword ptr [rbp - 0x18]
    r11 = v3499;

    // 0x180b19429: imul rcx, r11
    rcx = v5165;

    // 0x180b1942d: sub rsi, rdx
    rsi = t18;

    // 0x180b19430: sub rsi, rcx
    rsi = t19;

    // 0x180b1943d: add rdi, rsi
    rdi = t20;

    // 0x180b19440: add rax, r8
    rax = t21;

    // 0x180b19443: add rdx, r15
    rdx = t22;

    // 0x180b19446: sub rax, rcx
    rax = t23;

    // 0x180b19449: add rdx, rcx
    rdx = t24;

    // 0x180b19450: sub rax, rdi
    rax = v5238;

    // 0x180b19453: add rdx, rdi
    rdx = v5246;

    // 0x180b19456: mov r12, qword ptr [rbp - 0x48]
    r12 = v2865;

    // 0x180b1945e: add rdx, rax
    rdx = v5266;

    // 0x180b19498: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3034;

    // 0x180b1949f: sub rax, rdx
    rax = t25;

    // 0x180b194a2: imul rax, r11
    rax = v5355;

    // 0x180b194b3: sub rcx, rdx
    rcx = t26;

    // 0x180b194b6: sub rcx, rax
    rcx = t27;

    // 0x180b194c3: add rsi, rcx
    rsi = t28;

    // 0x180b194c6: add rax, rdx
    rax = t29;

    // 0x180b194c9: mov rcx, rdx
    rcx = v5353;

    // 0x180b194d0: add rsi, rax
    rsi = v5402;

    // 0x180b194ee: sub rcx, rdx
    rcx = t30;

    // 0x180b194f1: add rcx, rax
    rcx = t31;

    // 0x180b194fe: add rax, rcx
    rax = t32;

    // 0x180b19501: mov r15, rax
    r15 = v5464;

    // 0x180b1950e: mov r14, r13
    r14 = v4928;

    // 0x180b19511: mov rdi, r13
    rdi = v4928;

    // 0x180b19514: xor rdi, rax
    rdi = v5474;

    // 0x180b1951b: mov rsi, rdi
    rsi = v5487;

    // 0x180b19524: mov r13, rbx
    r13 = v4981;

    // 0x180b1952d: mov r10, rdi
    r10 = v5487;

    // 0x180b1953a: xor r10, rdi
    r10 = v5487;

    // 0x180b1954b: mov rdi, r14
    rdi = v5476;

    // 0x180b1954e: mov rbx, r14
    rbx = v5476;

    // 0x180b19551: xor rdi, rax
    rdi = v5550;

    // 0x180b19558: mov rsi, rdi
    rsi = v5563;

    // 0x180b1955f: mov r11, rdi
    r11 = v5563;

    // 0x180b1956c: xor r11, rdi
    r11 = v5563;

    // 0x180b1958d: mov rdi, r14
    rdi = v5476;

    // 0x180b19590: xor rdi, r11
    rdi = v5624;

    // 0x180b19597: mov rsi, rdi
    rsi = v5635;

    // 0x180b1959e: mov r14, rdi
    r14 = v5635;

    // 0x180b195ab: xor r14, rdi
    r14 = v5635;

    // 0x180b195cc: mov rdi, rbx
    rdi = v5554;

    // 0x180b195cf: xor rdi, r8
    rdi = v5695;

    // 0x180b195d6: mov rsi, rdi
    rsi = v5706;

    // 0x180b195dd: mov r14, rdi
    r14 = v5706;

    // 0x180b195ea: xor r14, rdi
    r14 = v5706;

    // 0x180b19625: mov r11, rbx
    r11 = v5554;

    // 0x180b19628: xor r11, rdi
    r11 = v5797;

    // 0x180b1962f: mov rsi, r11
    rsi = v5819;

    // 0x180b19636: mov r14, r11
    r14 = v5819;

    // 0x180b19643: xor r14, r11
    r14 = v5819;

    // 0x180b19664: mov rdi, rcx
    rdi = v5884;

    // 0x180b19678: xor rbx, rax
    rbx = v5904;

    // 0x180b1967f: mov rdx, rbx
    rdx = v5913;

    // 0x180b19686: mov r10, rbx
    r10 = v5913;

    // 0x180b196a3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4706;

    // 0x180b196a7: mov rax, qword ptr [rbp - 0x18]
    rax = v3499;

    // 0x180b196c2: sub rcx, r9
    rcx = v6008;

    // 0x180b196cc: imul rcx, rax
    rcx = v6010;

    // 0x180b196d0: add rcx, r9
    rcx = v6031;

    // 0x180b196d3: mov rax, r10
    rax = v5957;

    // 0x180b196e6: imul rbx, rdx
    rbx = v6055;

    // 0x180b196f7: mov r9, qword ptr [rbp - 0x80]
    r9 = v3047;

    // 0x180b196fb: mov r8, r9
    r8 = v6077;

    // 0x180b196fe: xor r8, rdi
    r8 = t33;

    // 0x180b19701: imul r8, rdi
    r8 = t34;

    // 0x180b19705: mov rdx, r8
    rdx = v6088;

    // 0x180b19708: shr rdx, 0x3c
    rdx = t35;

    // 0x180b19713: mov rsi, r8
    rsi = v6088;

    // 0x180b19718: shr rsi, cl
    rsi = t36;

    // 0x180b1971b: mov ecx, edx
    rcx = t37;

    // 0x180b1971d: shr rsi, cl
    rsi = t38;

    // 0x180b19720: xor rsi, r8
    rsi = t39;

    // 0x180b19723: imul rsi, rdi
    rsi = t40;

    // 0x180b19731: mov r8, r9
    r8 = v6077;

    // 0x180b19734: xor r8, rdi
    r8 = t41;

    // 0x180b19737: imul r8, rdi
    r8 = t42;

    // 0x180b1973b: mov rdx, r8
    rdx = v6161;

    // 0x180b1973e: shr rdx, 0x3c
    rdx = t43;

    // 0x180b19742: mov r10, r8
    r10 = v6161;

    // 0x180b19747: shr r10, cl
    r10 = t44;

    // 0x180b1974a: mov ecx, edx
    rcx = t45;

    // 0x180b1974c: shr r10, cl
    r10 = t46;

    // 0x180b1974f: xor r10, r8
    r10 = t47;

    // 0x180b19752: imul r10, rdi
    r10 = t48;

    // 0x180b19756: mov r11, qword ptr [rbp - 0x50]
    r11 = v2910;

    // 0x180b19782: mov r12, rdx
    r12 = v6251;

    // 0x180b19785: xor r10, rsi
    r10 = t49;

    // 0x180b19797: sete dl
    rdx = t50;

    // 0x180b1979a: mov r14, rdx
    r14 = v6281;

    // 0x180b197ae: mov r8, r9
    r8 = v6077;

    // 0x180b197b1: xor r8, rdi
    r8 = t51;

    // 0x180b197b4: imul r8, rdi
    r8 = t52;

    // 0x180b197b8: mov rdx, r8
    rdx = v6307;

    // 0x180b197bb: shr rdx, 0x3c
    rdx = t53;

    // 0x180b197bf: mov r10, r8
    r10 = v6307;

    // 0x180b197c4: shr r10, cl
    r10 = t54;

    // 0x180b197c7: mov ecx, edx
    rcx = t55;

    // 0x180b197c9: shr r10, cl
    r10 = t56;

    // 0x180b197d6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4903;

    // 0x180b197da: mov r15, qword ptr [rbp - 0x30]
    r15 = v4960;

    // 0x180b197e2: xor r10, r8
    r10 = t57;

    // 0x180b197e5: imul r10, rdi
    r10 = t58;

    // 0x180b197e9: xor r10, rsi
    r10 = t59;

    // 0x180b197f9: sete r15b
    r15 = t60;

    // 0x180b1980b: mov r8, r9
    r8 = v6077;

    // 0x180b1980e: xor r8, rdi
    r8 = t61;

    // 0x180b19811: imul r8, rdi
    r8 = t62;

    // 0x180b19815: mov rdx, r8
    rdx = v6403;

    // 0x180b19818: shr rdx, 0x3c
    rdx = t63;

    // 0x180b1981c: mov r10, r8
    r10 = v6403;

    // 0x180b19821: shr r10, cl
    r10 = t64;

    // 0x180b19824: mov ecx, edx
    rcx = t65;

    // 0x180b19826: shr r10, cl
    r10 = t66;

    // 0x180b19829: xor r10, r8
    r10 = t67;

    // 0x180b1982c: imul r10, rdi
    r10 = t68;

    // 0x180b19830: mov edi, r14d
    rdi = t69;

    // 0x180b19833: and dil, r15b
    rdi = t70;

    // 0x180b19836: and dil, r11b
    rdi = t71;

    // 0x180b19839: xor r10, rsi
    r10 = t72;

    // 0x180b1984b: sete dl
    rdx = t73;

    // 0x180b1984e: mov r13d, edx
    r13 = t74;

    // 0x180b19861: mov rcx, r9
    rcx = v6077;

    // 0x180b19864: xor rcx, r8
    rcx = t75;

    // 0x180b19867: imul rcx, r8
    rcx = t76;

    // 0x180b1986b: mov rdx, rcx
    rdx = v6512;

    // 0x180b1986e: shr rdx, 0x3c
    rdx = t77;

    // 0x180b19872: mov r11, rcx
    r11 = v6512;

    // 0x180b19875: mov r9, rcx
    r9 = v6512;

    // 0x180b1987a: shr r11, cl
    r11 = t78;

    // 0x180b1987d: mov ecx, edx
    rcx = t79;

    // 0x180b1987f: shr r11, cl
    r11 = t80;

    // 0x180b19882: xor r11, r9
    r11 = t81;

    // 0x180b19885: imul r11, r8
    r11 = t82;

    // 0x180b19889: xor r11, rsi
    r11 = t83;

    // 0x180b1988c: sub r11, rbx
    r11 = t84;

    // 0x180b1988f: sub r11, r12
    r11 = v6566;

    // 0x180b198a3: add r10, r11
    r10 = t85;

    // 0x180b198b0: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5554;

    // 0x180b198b7: mov r11, r9
    r11 = v6605;

    // 0x180b198ba: xor r11, rsi
    r11 = v6603;

    // 0x180b198c1: mov rdx, r11
    rdx = v6616;

    // 0x180b198c8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2807;

    // 0x180b198d2: mov r8, r11
    r8 = v6616;

    // 0x180b198ec: mov r14, r9
    r14 = v6605;

    // 0x180b198ef: xor r14, r11
    r14 = v6675;

    // 0x180b198f6: mov rdx, r14
    rdx = v6686;

    // 0x180b198fd: mov r15, r14
    r15 = v6686;

    // 0x180b1992b: mov rdx, rbx
    rdx = v6629;

    // 0x180b19938: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2865;

    // 0x180b19942: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6067;

    // 0x180b19949: add r11, r13
    r11 = v6797;

    // 0x180b19986: mov rdi, r9
    rdi = v6605;

    // 0x180b19989: xor rdi, rsi
    rdi = v6857;

    // 0x180b19990: mov rdx, rdi
    rdx = v6868;

    // 0x180b19997: mov r15, rdi
    r15 = v6868;

    // 0x180b199dc: mov r15, r9
    r15 = v6605;

    // 0x180b199df: xor r15, r10
    r15 = v6955;

    // 0x180b199e6: mov rdx, r15
    rdx = v6966;

    // 0x180b199ed: mov rdi, r15
    rdi = v6966;

    // 0x180b19a04: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5030;

    // 0x180b19a41: xor r9, r12
    r9 = v7084;

    // 0x180b19a48: mov rdi, r9
    rdi = v7093;

    // 0x180b19a4f: mov rbx, r9
    rbx = v7093;

    // 0x180b19a66: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5280;

    // 0x180b19a6a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5416;

    // 0x180b19a75: mov rax, qword ptr [rbp - 0x58]
    rax = v3021;

    // 0x180b19a80: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5766;

    // 0x180b19a94: mov rax, rbx
    rax = v7164;

    // 0x180b19a9a: sub rax, qword ptr [rbp - 0xd0]
    rax = v7173;

    // 0x180b19aa1: sub rax, qword ptr [rbp - 0xd8]
    rax = v7181;

    // 0x180b19aa8: sub rax, r14
    rax = v7189;

    // 0x180b19abf: add r11, r14
    r11 = v7215;

    // 0x180b19ade: add rax, rcx
    rax = v7233;

    // 0x180b19aef: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x180b19af6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2995;

    // 0x180b19afd: sub rcx, rax
    rcx = t86;

    // 0x180b19b0a: add r15, rcx
    r15 = t87;

    // 0x180b19b29: or rdx, qword ptr [rbp - 0x20]
    rdx = v5979;

    // 0x180b19b2d: mov r11, rdx
    r11 = v7348;

    // 0x180b19b30: imul r11, r15
    r11 = v7307;

    // 0x180b19b41: mov rdi, r10
    rdi = v7363;

    // 0x180b19b47: sub rdi, r11
    rdi = t88;

    // 0x180b19b54: add r9, rdi
    r9 = t89;

    // 0x180b19b57: sub r15, r11
    r15 = t90;

    // 0x180b19b5a: add r11, rax
    r11 = t91;

    // 0x180b19b5d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6238;

    // 0x180b19b68: sub r15, r9
    r15 = v7398;

    // 0x180b19b6b: add r11, r9
    r11 = v7406;

    // 0x180b19b78: add rsi, r11
    rsi = t92;

    // 0x180b19b7b: mov r8, qword ptr [rbp - 0x18]
    r8 = v6736;

    // 0x180b19b7f: or r8, qword ptr [rbp - 0x30]
    r8 = v6817;

    // 0x180b19b83: mov r11, r8
    r11 = v7448;

    // 0x180b19b86: or r11, qword ptr [rbp - 0x58]
    r11 = v7243;

    // 0x180b19b8e: add rsi, r15
    rsi = v7438;

    // 0x180b19b91: mov rax, qword ptr [rbp - 0x148]
    rax = v3916;

    // 0x180b19bb0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4274;

    // 0x180b19bbe: or rcx, rax
    rcx = v7480;

    // 0x180b19bc1: mov r12, qword ptr [rbp - 0x168]
    r12 = v3008;

    // 0x180b19bc8: sub r12, rcx
    r12 = t93;

    // 0x180b19bcb: mov rdi, rdx
    rdi = v7348;

    // 0x180b19bce: imul rdi, r12
    rdi = v7530;

    // 0x180b19be3: sub r9, rdi
    r9 = t94;

    // 0x180b19bf0: add rax, r9
    rax = t95;

    // 0x180b19bf3: lea r9, [rdi + rcx]
    r9 = t96;

    // 0x180b19bf7: sub r12, rdi
    r12 = t97;

    // 0x180b19bfe: add r9, rax
    r9 = v7579;

    // 0x180b19c01: mov rdi, r12
    rdi = v7581;

    // 0x180b19c04: sub rdi, rax
    rdi = v7601;

    // 0x180b19c0b: add rdi, r9
    rdi = v7593;

    // 0x180b19c0e: mov rax, qword ptr [rbp - 0x128]
    rax = v4684;

    // 0x180b19c15: or rax, qword ptr [rbp - 0x130]
    rax = v4574;

    // 0x180b19c1c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5554;

    // 0x180b19c23: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3034;

    // 0x180b19c2a: sub r9, rcx
    r9 = v7634;

    // 0x180b19c2d: or rax, qword ptr [rbp - 0x138]
    rax = v4473;

    // 0x180b19c34: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x180b19c3b: mov rax, qword ptr [rbp - 0x10]
    rax = v7265;

    // 0x180b19c5d: or rax, r14
    rax = v7414;

    // 0x180b19c60: or rax, r11
    rax = v7457;

    // 0x180b19c67: add rax, rcx
    rax = v7632;

    // 0x180b19c6a: mov rsi, rcx
    rsi = v7632;

    // 0x180b19c75: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3075;

    // 0x180b19c7c: sub rcx, r10
    rcx = t98;

    // 0x180b19c89: add rax, rcx
    rax = t99;

    // 0x180b19c8c: mov r9, qword ptr [rbp - 0x170]
    r9 = v2940;

    // 0x180b19c93: or r15, r9
    r15 = v7765;

    // 0x180b19c96: mov r13, qword ptr [rbp - 0x58]
    r13 = v7243;

    // 0x180b19c9a: or r15, r13
    r15 = v7767;

    // 0x180b19c9d: or r15, r8
    r15 = v7776;

    // 0x180b19ca0: imul r15, rax
    r15 = v7757;

    // 0x180b19cb1: add rax, r15
    rax = t100;

    // 0x180b19cbc: mov rcx, rsi
    rcx = v7732;

    // 0x180b19cd3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4000;

    // 0x180b19cda: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2980;

    // 0x180b19ceb: imul rdx, rax
    rdx = v7835;

    // 0x180b19cf2: mov rdi, rcx
    rdi = v7867;

    // 0x180b19d09: sub rax, rcx
    rax = v7891;

    // 0x180b19d17: add rdx, rcx
    rdx = v7887;

    // 0x180b19d1a: add rdx, rax
    rdx = v7907;

    // 0x180b19d1d: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3118;

    // 0x180b19d35: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3105;

    // 0x180b19d57: mov rcx, r9
    rcx = v7765;

    // 0x180b19d66: mov rax, qword ptr [rbp - 0x48]
    rax = v2865;

    // 0x180b19d75: or rax, rcx
    rax = v8022;

    // 0x180b19d7b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6942;

    // 0x180b19d81: or rdx, rax
    rdx = v8029;

    // 0x180b19d84: mov eax, dword ptr [rbp - 0x8c]
    rax = t101;

    // 0x180b19d8a: and al, byte ptr [rbp - 0x60]
    rax = t102;

    // 0x180b19d8d: and al, byte ptr [rbp - 0x50]
    rax = t103;

    // 0x180b19d93: mov rax, qword ptr [rbp - 0xf0]
    rax = v6281;

    // 0x180b19d9c: or rax, rdx
    rax = v8047;

    // 0x180b19d9f: mov rcx, rax
    rcx = v8082;

    // 0x180b19da2: mul r10
    rax = v7959;

    // 0x180b19da5: imul rdi, rcx
    rdi = v7967;

    // 0x180b19da9: add rdx, rdi
    rdx = v8096;

    // 0x180b19dd2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5979;

    // 0x180b19dd6: imul rax, rdi
    rax = v8148;

    // 0x180b19de7: mov r11, qword ptr [rbp - 0x30]
    r11 = v6817;

    // 0x180b19df2: sub rbx, rcx
    rbx = v8178;

    // 0x180b19e09: add rax, rcx
    rax = v8204;

    // 0x180b19e1d: add rcx, rdx
    rcx = v8222;

    // 0x180b19e32: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5884;

    // 0x180b19e55: add rcx, rdx
    rcx = v8267;

    // 0x180b19e58: imul rcx, qword ptr [rbp - 0x78]
    rcx = v8269;

    // 0x180b19e6d: imul rsi, rdi
    rsi = v8291;

    // 0x180b19e85: sub rdx, rdi
    rdx = v8303;

    // 0x180b19e9a: sub rdx, r9
    rdx = v8325;

    // 0x180b19eae: sub rdx, r10
    rdx = v8347;

    // 0x180b19ec2: add rax, r8
    rax = v7845;

    // 0x180b19ecb: add rax, rdi
    rax = v8407;

    // 0x180b19ece: add rax, r9
    rax = v8415;

    // 0x180b19ed1: add rax, r10
    rax = v8423;

    // 0x180b19ed4: add rax, r11
    rax = v8431;

    // 0x180b19eef: pop rbp
    rbp = v2057;

    // 0x180ab9504: mov rbp, rsp
    rbp = v8478;

    // 0x180ab950e: mov rax, r12
    rax = v7651;

    // 0x180ab9511: mov r12, qword ptr [r12 + 0x170]
    r12 = v7927;

    // 0x180ab9519: mov rcx, rax
    rcx = v8500;

    // 0x180ab952d: mov rdx, r12
    rdx = v8502;

    // 0x180ab953f: mov rax, r12
    rax = v8502;

    // 0x180ab954b: mov rbx, rax
    rbx = v8550;

    // 0x180ab955f: mov r10, r12
    r10 = v8502;

    // 0x180ab9562: xor r10, r9
    r10 = v8584;

    // 0x180ab9569: mov rax, r10
    rax = v8595;

    // 0x180ab9570: mov r8, qword ptr [rcx + 0x198]
    r8 = v8234;

    // 0x180ab9585: mov rdi, r10
    rdi = v8595;

    // 0x180ab9593: or rsi, r11
    rsi = v8541;

    // 0x180ab95a0: mov r14, r12
    r14 = v8502;

    // 0x180ab95a3: xor r14, rdx
    r14 = v8659;

    // 0x180ab95aa: mov rax, r14
    rax = v8670;

    // 0x180ab95b1: mov r11, r14
    r11 = v8670;

    // 0x180ab95da: mov r9, r12
    r9 = v8502;

    // 0x180ab95dd: xor r9, r14
    r9 = v8732;

    // 0x180ab95e4: mov rax, r9
    rax = v8743;

    // 0x180ab95eb: mov r10, r9
    r10 = v8743;

    // 0x180ab9642: mov r11, r12
    r11 = v8502;

    // 0x180ab9645: xor r11, r9
    r11 = v8847;

    // 0x180ab964c: mov rax, r11
    rax = v8858;

    // 0x180ab9653: mov r15, r11
    r15 = v8858;

    // 0x180ab96b0: mov rdx, rcx
    rdx = v8976;

    // 0x180ab96e6: add r14, rsi
    r14 = v8652;

    // 0x180ab96fc: imul rcx, rax
    rcx = v9054;

    // 0x180ab9737: mov rax, r12
    rax = v8502;

    // 0x180ab974b: mov rcx, r12
    rcx = v8502;

    // 0x180ab976d: or r9, rax
    r9 = v9169;

    // 0x180ab9772: mov rdx, r12
    rdx = v8502;

    // 0x180ab9790: mov r11, r12
    r11 = v8502;

    // 0x180ab9793: xor r11, rsi
    r11 = v9298;

    // 0x180ab979a: mov rax, r11
    rax = v9309;

    // 0x180ab97a9: mov r15, r11
    r15 = v9309;

    // 0x180ab97c4: or r9, rdx
    r9 = v9359;

    // 0x180ab97d8: mov rdx, r12
    rdx = v8502;

    // 0x180ab97db: xor rdx, rsi
    rdx = v9384;

    // 0x180ab97e2: mov rax, rdx
    rax = v9395;

    // 0x180ab97e9: mov r11, rdx
    r11 = v9395;

    // 0x180ab9818: mov rax, r12
    rax = v8502;

    // 0x180ab981b: xor rax, rdi
    rax = v9455;

    // 0x180ab9822: mov rsi, rax
    rsi = v9466;

    // 0x180ab9829: mov r15, rax
    r15 = v9466;

    // 0x180ab986f: mov rax, r12
    rax = v8502;

    // 0x180ab9872: xor rax, r10
    rax = v9556;

    // 0x180ab9879: mov rdx, rax
    rdx = v9567;

    // 0x180ab9880: mov rdi, rax
    rdi = v9567;

    // 0x180ab98b6: mov rax, qword ptr [rbp - 0x20]
    rax = v9075;

    // 0x180ab98bd: add r9, r15
    r9 = v9658;

    // 0x180ab98ce: mov rsi, rcx
    rsi = v9693;

    // 0x180ab98d1: sub rsi, r12
    rsi = v9695;

    // 0x180ab98d4: mov r10, qword ptr [rbp - 0x38]
    r10 = v8923;

    // 0x180ab98d8: mov rax, r10
    rax = v9705;

    // 0x180ab98e6: mov rdx, r14
    rdx = v9713;

    // 0x180ab98e9: sub rdx, r12
    rdx = v9715;

    // 0x180ab98ec: sub rdx, rax
    rdx = v9717;

    // 0x180ab98f3: sub rsi, rax
    rsi = v9733;

    // 0x180ab98f6: add rax, r12
    rax = v8502;

    // 0x180ab98f9: mov r11, qword ptr [rbp - 8]
    r11 = v9062;

    // 0x180ab98fd: imul rdx, r11
    rdx = v9725;

    // 0x180ab9901: add rax, rdx
    rax = v9755;

    // 0x180ab990e: mov r8, rsi
    r8 = v9778;

    // 0x180ab991b: mov r15, qword ptr [rbp - 0x10]
    r15 = v8608;

    // 0x180ab993f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8500;

    // 0x180ab9946: mov rdx, qword ptr [rdx + 0x50]
    rdx = v2234;

    // 0x180ab9961: mov rax, qword ptr [rbp - 0x18]
    rax = v9132;

    // 0x180ab9969: add rdx, rsi
    rdx = v9851;

    // 0x180ab999f: mov rdi, rbx
    rdi = v8567;

    // 0x180ab99af: or rdx, rax
    rdx = v9918;

    // 0x180ab99b2: mov rax, rcx
    rax = v9693;

    // 0x180ab99bc: mov rcx, r10
    rcx = v9705;

    // 0x180ab99bf: add rax, rdx
    rax = v9963;

    // 0x180ab99c2: mov rdx, r14
    rdx = v9713;

    // 0x180ab99c8: imul rdx, r11
    rdx = v9996;

    // 0x180ab99cc: mov r8, rdx
    r8 = v10004;

    // 0x180ab99e4: mov r14, qword ptr [rbp - 0x30]
    r14 = v9178;

    // 0x180ab99f4: or r11, rdx
    r11 = v10014;

    // 0x180ab99ff: mov r10, qword ptr [rbp - 0x28]
    r10 = v9257;

    // 0x180ab9a1a: or r11, rdx
    r11 = v10097;

    // 0x180ab9a31: add r11, rdx
    r11 = v10133;

    // 0x180ab9a43: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8612;

    // 0x180ab9a4b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9132;

    // 0x180ab9a7f: or rsi, rdx
    rsi = v10229;

    // 0x180ab9a90: add r15, rsi
    r15 = v10261;

    // 0x180ab9a9d: imul rdi, qword ptr [rbp - 8]
    rdi = v10292;

    // 0x180ab9abe: or r8, rdx
    r8 = v10308;

    // 0x180ab9adc: or r8, rdx
    r8 = v10383;

    // 0x180ab9ae6: mov rdx, rcx
    rdx = v10397;

    // 0x180ab9af6: add r8, rdx
    r8 = v10421;

    // 0x180ab9b03: mov rax, qword ptr [rbp - 0x18]
    rax = v9132;

    // 0x180ab9b12: mov r14, qword ptr [rbp - 0x10]
    r14 = v8608;

    // 0x180ab9b57: mov r10, qword ptr [rbp - 0x58]
    r10 = v8567;

    // 0x180ab9b65: or rsi, rdx
    rsi = v10539;

    // 0x180ab9b68: mov r15, rsi
    r15 = v10573;

    // 0x180ab9b82: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9828;

    // 0x180ab9b9e: mov rsi, rcx
    rsi = v10397;

    // 0x180ab9ba4: mov rax, qword ptr [rbp - 0x38]
    rax = v8923;

    // 0x180ab9bb3: mov r9, r8
    r9 = v10647;

    // 0x180ab9bb9: sub r9, rsi
    r9 = v10651;

    // 0x180ab9bbc: add rsi, r15
    rsi = v10580;

    // 0x180ab9bc6: mov rsi, qword ptr [rbp - 8]
    rsi = v9062;

    // 0x180ab9bca: imul r9, rsi
    r9 = v10659;

    // 0x180ab9bd9: mov r9, r10
    r9 = v10554;

    // 0x180ab9be4: or r9, rdx
    r9 = v10624;

    // 0x180ab9be7: mov r10, rcx
    r10 = v10397;

    // 0x180ab9bf1: add r10, r9
    r10 = v10728;

    // 0x180ab9bf4: mov rdx, r8
    rdx = v10647;

    // 0x180ab9bfa: imul rdx, rsi
    rdx = v10759;

    // 0x180ab9bfe: mov r9, rdx
    r9 = v10767;

    // 0x180ab9c15: mov rax, qword ptr [rbp - 0x30]
    rax = v9178;

    // 0x180ab9c1b: mov rsi, rax
    rsi = v10803;

    // 0x180ab9c22: or rbx, rsi
    rbx = v10777;

    // 0x180ab9c46: or rbx, rsi
    rbx = v10860;

    // 0x180ab9c49: mov rax, rcx
    rax = v10397;

    // 0x180ab9c53: mov rcx, rbx
    rcx = v10874;

    // 0x180ab9c60: add rcx, rax
    rcx = v10916;

    // 0x180ab9c63: mov r13, rcx
    r13 = v10924;

    // 0x180ab9c87: mov r9, r14
    r9 = v10473;

    // 0x180ab9caa: mov r14, qword ptr [rbp - 0x18]
    r14 = v9132;

    // 0x180ab9cb2: add rax, rsi
    rax = v11001;

    // 0x180ab9cc6: mov rax, r9
    rax = v10971;

    // 0x180ab9ccc: mov r9, qword ptr [rbp - 0x88]
    r9 = v8500;

    // 0x180ab9cd3: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2398;

    // 0x180ab9ced: imul rsi, qword ptr [rbp - 0x108]
    rsi = v11067;

    // 0x180ab9d25: mov rcx, r8
    rcx = v10647;

    // 0x180ab9d2e: mov r8, qword ptr [rbp - 0x40]
    r8 = v8976;

    // 0x180ab9d32: imul rdi, r8
    rdi = v11106;

    // 0x180ab9d50: mov rdi, rcx
    rdi = v11184;

    // 0x180ab9d53: mov rsi, qword ptr [r9 + 0xb8]
    rsi = v7724;

    // 0x180ab9d81: mov rcx, rsi
    rcx = v11194;

    // 0x180ab9d84: mov r9, rsi
    r9 = v11194;

    // 0x180ab9d96: or rcx, rdx
    rcx = v11200;

    // 0x180ab9da4: mov rax, r15
    rax = v10580;

    // 0x180ab9db6: mov rdx, rsi
    rdx = v11194;

    // 0x180ab9db9: sbb rdx, r12
    rdx = v11328;

    // 0x180ab9dc4: mov rsi, rcx
    rsi = v11342;

    // 0x180ab9dc7: add rsi, r15
    rsi = v10580;

    // 0x180ab9dca: mov rdi, rdx
    rdi = v11338;

    // 0x180ab9dcd: mov r8, r12
    r8 = v8502;

    // 0x180ab9dd3: sub rax, rcx
    rax = v11302;

    // 0x180ab9dd6: sbb r10, rdx
    r10 = v11312;

    // 0x180ab9de7: add rax, rsi
    rax = v11348;

    // 0x180ab9e05: mov r15, r9
    r15 = v11239;

    // 0x180ab9e08: xor r15, rdx
    r15 = v11446;

    // 0x180ab9e0f: mov rdi, r15
    rdi = v11457;

    // 0x180ab9e16: mov rax, qword ptr [rbp - 0x10]
    rax = v8608;

    // 0x180ab9e22: mov r10, r15
    r10 = v11457;

    // 0x180ab9e39: mov r13, r9
    r13 = v11239;

    // 0x180ab9e3c: mov r14, r9
    r14 = v11239;

    // 0x180ab9e3f: xor r13, rsi
    r13 = v11509;

    // 0x180ab9e46: mov rdi, r13
    rdi = v11522;

    // 0x180ab9e4d: mov r9, r13
    r9 = v11522;

    // 0x180ab9e75: mov r13, r14
    r13 = v11513;

    // 0x180ab9e78: xor r13, rsi
    r13 = v11584;

    // 0x180ab9e7f: mov rdi, r13
    rdi = v11595;

    // 0x180ab9e86: mov r15, r13
    r15 = v11595;

    // 0x180ab9e90: shr r15, cl
    r15 = v11612;

    // 0x180ab9eae: mov rsi, r14
    rsi = v11513;

    // 0x180ab9ebb: xor rsi, rax
    rsi = v11669;

    // 0x180ab9ec2: mov rdi, rsi
    rdi = v11678;

    // 0x180ab9ec9: mov r10, rsi
    r10 = v11678;

    // 0x180ab9ee3: xor r10, rsi
    r10 = v11678;

    // 0x180ab9f0e: mov r15, r14
    r15 = v11513;

    // 0x180ab9f11: xor r15, rsi
    r15 = v11763;

    // 0x180ab9f18: mov rdi, r15
    rdi = v11774;

    // 0x180ab9f1f: mov r13, r15
    r13 = v11774;

    // 0x180ab9f53: mov r15, r12
    r15 = v8502;

    // 0x180ab9f56: xor r15, rax
    r15 = v11844;

    // 0x180ab9f5d: mov rdi, r15
    rdi = v11855;

    // 0x180ab9f64: mov rbx, r15
    rbx = v11855;

    // 0x180ab9f87: mov r13, r8
    r13 = v11358;

    // 0x180ab9f8a: xor r13, r9
    r13 = v11908;

    // 0x180ab9f91: mov rdi, r13
    rdi = v11919;

    // 0x180ab9f98: mov r10, r13
    r10 = v11919;

    // 0x180ab9fbc: mov r13, qword ptr [rbp - 0x108]
    r13 = v9008;

    // 0x180ab9fd3: sub r9, rdx
    r9 = v12000;

    // 0x180ab9fdd: imul r9, rax
    r9 = v12002;

    // 0x180aba00b: mov rbx, r8
    rbx = v11358;

    // 0x180aba00e: xor rbx, rsi
    rbx = v12074;

    // 0x180aba015: mov rdi, rbx
    rdi = v12085;

    // 0x180aba01c: mov r15, rbx
    r15 = v12085;

    // 0x180aba02a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8500;

    // 0x180aba031: mov rax, qword ptr [rdi]
    rax = v7653;

    // 0x180aba038: mov rax, qword ptr [rdi + 0x78]
    rax = v7468;

    // 0x180aba043: mov rax, qword ptr [rdi + 0x80]
    rax = v7615;

    // 0x180aba051: mov rax, qword ptr [rdi + 0x120]
    rax = v7804;

    // 0x180aba07b: mov rcx, qword ptr [rdi + 0x178]
    rcx = v2057;

    // 0x180aba082: mov rax, qword ptr [rdi + 0x188]
    rax = v8116;

    // 0x180aba090: mov rax, qword ptr [rdi + 0x180]
    rax = v8108;

    // 0x180aba09e: mov rax, qword ptr [rbp - 0x20]
    rax = v9674;

    // 0x180aba0a2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9884;

    // 0x180aba0ad: mov rax, qword ptr [rbp - 0xd0]
    rax = v9759;

    // 0x180aba0b4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9865;

    // 0x180aba0bb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9899;

    // 0x180aba0f7: mov rbx, r8
    rbx = v11358;

    // 0x180aba0fa: xor rbx, rsi
    rbx = v12302;

    // 0x180aba101: mov rdi, rbx
    rdi = v12313;

    // 0x180aba108: mov r14, rbx
    r14 = v12313;

    // 0x180aba152: mov r14, r8
    r14 = v11358;

    // 0x180aba155: xor r14, rsi
    r14 = v12418;

    // 0x180aba15c: mov rdi, r14
    rdi = v12429;

    // 0x180aba163: mov r15, r14
    r15 = v12429;

    // 0x180aba171: mov rax, qword ptr [rbp - 0xb0]
    rax = v10149;

    // 0x180aba18c: add r9, qword ptr [rbp - 8]
    r9 = v12023;

    // 0x180aba1a5: mov rbx, rax
    rbx = v12516;

    // 0x180aba1b6: mov r14, r8
    r14 = v11358;

    // 0x180aba1b9: mov r11, r8
    r11 = v11358;

    // 0x180aba1bc: xor r11, r10
    r11 = v12536;

    // 0x180aba1c3: mov rsi, r11
    rsi = v12549;

    // 0x180aba1ca: mov r8, qword ptr [rbp - 0x10]
    r8 = v8608;

    // 0x180aba1d5: mov rdx, r11
    rdx = v12549;

    // 0x180aba1e6: add rdi, r9
    rdi = v12488;

    // 0x180aba1fa: mov r10, r14
    r10 = v12538;

    // 0x180aba1fd: xor r10, r9
    r10 = v12624;

    // 0x180aba204: mov rsi, r10
    rsi = v12635;

    // 0x180aba20b: mov r11, r10
    r11 = v12635;

    // 0x180aba239: mov r11, r14
    r11 = v12538;

    // 0x180aba23c: mov r13, r14
    r13 = v12538;

    // 0x180aba23f: xor r11, r10
    r11 = v12695;

    // 0x180aba246: mov rsi, r11
    rsi = v12708;

    // 0x180aba24d: mov rbx, r11
    rbx = v12708;

    // 0x180aba271: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8976;

    // 0x180aba28f: imul r12, rsi
    r12 = v12781;

    // 0x180aba296: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10477;

    // 0x180aba29d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10520;

    // 0x180aba2ba: xor r14, r11
    r14 = v12821;

    // 0x180aba2c1: mov rsi, r14
    rsi = v12830;

    // 0x180aba2c8: mov r15, r14
    r15 = v12830;

    // 0x180aba2d5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10437;

    // 0x180aba2dc: mov rsi, qword ptr [rbp - 0x178]
    rsi = v10458;

    // 0x180aba2e7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10603;

    // 0x180aba2ee: mov rsi, qword ptr [rbp - 0x188]
    rsi = v10667;

    // 0x180aba2f5: mov r8, qword ptr [rbp - 0x180]
    r8 = v10688;

    // 0x180aba329: mov r11, rsi
    r11 = v12932;

    // 0x180aba33a: mov r9, r13
    r9 = v12699;

    // 0x180aba33d: xor r9, r8
    r9 = v12952;

    // 0x180aba344: mov rsi, r9
    rsi = v12963;

    // 0x180aba34b: mov r10, r9
    r10 = v12963;

    // 0x180aba369: mov rdx, r10
    rdx = v13007;

    // 0x180aba36c: mov rsi, rdi
    rsi = v12605;

    // 0x180aba379: mov r14, r12
    r14 = v12802;

    // 0x180aba390: mov r10, r13
    r10 = v12699;

    // 0x180aba393: xor r10, r9
    r10 = v13069;

    // 0x180aba39a: mov rax, r10
    rax = v13080;

    // 0x180aba3a1: mov r8, r10
    r8 = v13080;

    // 0x180aba3cf: mov r9, r13
    r9 = v12699;

    // 0x180aba3d2: xor r9, rdx
    r9 = v13136;

    // 0x180aba3d9: mov rax, r9
    rax = v13147;

    // 0x180aba3e0: mov r10, r9
    r10 = v13147;

    // 0x180aba3f8: mov rax, qword ptr [rbp - 0x10]
    rax = v8608;

    // 0x180aba407: mov r12, qword ptr [rbp - 0x18]
    r12 = v9132;

    // 0x180aba40e: lea r9, [r14 + rdi]
    r9 = v13048;

    // 0x180aba453: mov r14, r13
    r14 = v12699;

    // 0x180aba456: xor r14, rdx
    r14 = v13289;

    // 0x180aba45d: mov rax, r14
    rax = v13300;

    // 0x180aba464: mov r15, r14
    r15 = v13300;

    // 0x180aba4a3: mov r15, r13
    r15 = v12699;

    // 0x180aba4a6: mov rdx, r13
    rdx = v12699;

    // 0x180aba4b0: xor r15, r14
    r15 = v13386;

    // 0x180aba4b7: mov rax, r15
    rax = v13410;

    // 0x180aba4be: mov r13, r15
    r13 = v13410;

    // 0x180aba4cb: mov rax, qword ptr [rbp - 0x48]
    rax = v10934;

    // 0x180aba4cf: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11015;

    // 0x180aba4d6: mov r12, qword ptr [rbp - 0xc0]
    r12 = v11207;

    // 0x180aba510: xor rdx, r14
    rdx = v13506;

    // 0x180aba517: mov rax, rdx
    rax = v13515;

    // 0x180aba51e: mov r13, rdx
    r13 = v13515;

    // 0x180aba533: mov r12, rax
    r12 = v13557;

    // 0x180aba547: mov rax, r13
    rax = v13577;

    // 0x180aba558: sub rax, rdi
    rax = v13605;

    // 0x180aba55b: sub rax, r11
    rax = v13613;

    // 0x180aba56f: add r9, r11
    r9 = v13639;

    // 0x180aba583: add rax, rcx
    rax = v13657;

    // 0x180aba58a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12389;

    // 0x180aba5b0: mov rdi, qword ptr [rbp - 0x158]
    rdi = v12159;

    // 0x180aba5b7: mov r8, qword ptr [rbp - 0x160]
    r8 = v12133;

    // 0x180aba5be: sub r8, rdi
    r8 = t104;

    // 0x180aba5ec: mov r13, qword ptr [rbp - 0x20]
    r13 = v12932;

    // 0x180aba603: add rax, rdi
    rax = v13717;

    // 0x180aba617: mov r15, qword ptr [rbp - 0x10]
    r15 = v8608;

    // 0x180aba61e: mov r9, qword ptr [rbp - 0x170]
    r9 = v12146;

    // 0x180aba625: sub rcx, r9
    rcx = t105;

    // 0x180aba632: add rax, rcx
    rax = t106;

    // 0x180aba635: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12516;

    // 0x180aba639: or rcx, qword ptr [rbp - 0x78]
    rcx = v12010;

    // 0x180aba644: imul rax, rcx
    rax = v13847;

    // 0x180aba655: lea rcx, [r9 + rax]
    rcx = t107;

    // 0x180aba659: sub rsi, rcx
    rsi = t108;

    // 0x180aba666: add r8, rsi
    r8 = t109;

    // 0x180aba669: imul r8, qword ptr [rbp - 8]
    r8 = v13900;

    // 0x180aba678: imul rsi, r9
    rsi = t110;

    // 0x180aba67c: add rax, r8
    rax = t111;

    // 0x180aba67f: sub rsi, rax
    rsi = t112;

    // 0x180aba682: neg rax
    rax = t113;

    // 0x180aba685: mov rdi, rax
    rdi = v13934;

    // 0x180aba688: sub rdi, r9
    rdi = t114;

    // 0x180aba698: add rdi, r9
    rdi = t115;

    // 0x180aba69f: sub rdi, rsi
    rdi = v13961;

    // 0x180aba6ac: add r9, rdi
    r9 = t116;

    // 0x180aba6af: add r8, rcx
    r8 = t117;

    // 0x180aba6b2: sub rax, rsi
    rax = v13934;

    // 0x180aba6b5: add r8, rsi
    r8 = v13991;

    // 0x180aba6b8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13239;

    // 0x180aba6c0: sub rax, r9
    rax = v13999;

    // 0x180aba6c3: add r8, r9
    r8 = v14007;

    // 0x180aba6ce: add r8, rax
    r8 = v14029;

    // 0x180aba6d5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11513;

    // 0x180aba6d9: mov rcx, rdi
    rcx = v14069;

    // 0x180aba6dc: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v11271;

    // 0x180aba6ec: or rax, r12
    rax = v13564;

    // 0x180aba6ef: or rax, r13
    rax = v13774;

    // 0x180aba6f6: add rax, r14
    rax = v14073;

    // 0x180aba700: mov rax, qword ptr [rbp - 0x130]
    rax = v12185;

    // 0x180aba707: mov r10, rax
    r10 = v14129;

    // 0x180aba712: mov rcx, qword ptr [rbp - 0x138]
    rcx = v12172;

    // 0x180aba719: sbb rdx, rcx
    rdx = v14141;

    // 0x180aba71c: mov r9, qword ptr [rbp - 0x80]
    r9 = v10580;

    // 0x180aba720: sub r9, rax
    r9 = v14153;

    // 0x180aba723: mov r13, qword ptr [rbp - 0x128]
    r13 = v12699;

    // 0x180aba72a: mov rbx, r13
    rbx = v14163;

    // 0x180aba72d: sbb rbx, rcx
    rbx = v14165;

    // 0x180aba73c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9008;

    // 0x180aba748: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12061;

    // 0x180aba759: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8976;

    // 0x180aba764: mov r12, r15
    r12 = v13826;

    // 0x180aba76b: imul r9, rsi
    r9 = v14155;

    // 0x180aba76f: mov r11, r9
    r11 = v14257;

    // 0x180aba786: mov rsi, rdx
    rsi = v14289;

    // 0x180aba794: sub r11, r14
    r11 = v14263;

    // 0x180aba797: sbb rax, rsi
    rax = v14273;

    // 0x180aba79a: mov r15, qword ptr [rbp - 0x18]
    r15 = v9132;

    // 0x180aba7a1: mov rdi, rax
    rdi = v14331;

    // 0x180aba7a4: mov r12, qword ptr [rbp - 0x20]
    r12 = v12932;

    // 0x180aba7ac: mov rcx, r11
    rcx = v14323;

    // 0x180aba7b3: sub r10, r14
    r10 = v14281;

    // 0x180aba7b6: sbb rdx, rsi
    rdx = v14289;

    // 0x180aba7c0: sub r10, rcx
    r10 = v14378;

    // 0x180aba7c3: sbb rdx, rdi
    rdx = v14386;

    // 0x180aba7f2: sub r11, rcx
    r11 = v14323;

    // 0x180aba7f5: sbb rax, rdi
    rax = v14331;

    // 0x180aba7f8: sub r11, r10
    r11 = v14456;

    // 0x180aba7fb: sbb rax, rdx
    rax = v14464;

    // 0x180aba80a: add r14, qword ptr [rbp - 0x130]
    r14 = v12185;

    // 0x180aba81b: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v11155;

    // 0x180aba822: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v11222;

    // 0x180aba82e: add r14, r9
    r14 = v14257;

    // 0x180aba834: add r14, rcx
    r14 = v14548;

    // 0x180aba83a: mov r12, qword ptr [rbp - 0x88]
    r12 = v8500;

    // 0x180aba841: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13669;

    // 0x180aba849: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13805;

    // 0x180aba855: add r14, r10
    r14 = v14564;

    // 0x180aba863: add r14, r11
    r14 = v14608;

    // 0x180aba877: mov r15, qword ptr [rbp - 0x128]
    r15 = v12699;

    // 0x180aba882: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11890;

    // 0x180aba894: mov rax, rcx
    rax = v14663;

    // 0x180aba89b: add rax, rdi
    rax = v14657;

    // 0x180aba8aa: add rdx, rcx
    rdx = v14683;

    // 0x180aba8ad: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10580;

    // 0x180aba8b1: add rdi, rdx
    rdi = v14701;

    // 0x180aba8b4: imul rdi, qword ptr [rbp - 0x100]
    rdi = v14703;

    // 0x180aba8c3: add rcx, r8
    rcx = v14719;

    // 0x180aba8c6: add rdx, qword ptr [rbp - 0x38]
    rdx = v10874;

    // 0x180aba8ca: add rax, rdi
    rax = v14711;

    // 0x180aba8d0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12932;

    // 0x180aba8d4: or rdi, qword ptr [rbp - 8]
    rdi = v12789;

    // 0x180aba8d8: imul rdi, rcx
    rdi = v14727;

    // 0x180aba8ea: add rax, rdx
    rax = v14796;

    // 0x180aba8ed: sub rcx, rdx
    rcx = v14788;

    // 0x180aba8f5: add rcx, rax
    rcx = v14800;

    // 0x180aba8f8: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v12213;

    // 0x180aba8ff: sub r15, r10
    r15 = v14655;

    // 0x180aba907: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v12200;

    // 0x180aba90e: sbb rdi, r9
    rdi = v14838;

    // 0x180aba911: mov rbx, qword ptr [rbp - 0x30]
    rbx = v14213;

    // 0x180aba915: mov r8, rbx
    r8 = v14850;

    // 0x180aba920: mov rax, rbx
    rax = v14858;

    // 0x180aba923: add rax, r10
    rax = v14828;

    // 0x180aba926: mov rdx, r8
    rdx = v14854;

    // 0x180aba92c: mov r11, qword ptr [rbp - 0x58]
    r11 = v11513;

    // 0x180aba930: sub r11, r10
    r11 = v14882;

    // 0x180aba939: sbb r10, r9
    r10 = v14892;

    // 0x180aba93c: mov r9, rbx
    r9 = v14858;

    // 0x180aba948: sbb r13, r8
    r13 = v14912;

    // 0x180aba94b: sub r11, rbx
    r11 = v14884;

    // 0x180aba94e: sbb r10, r8
    r10 = v14894;

    // 0x180aba951: mov r8, qword ptr [rbp - 0x40]
    r8 = v14233;

    // 0x180aba95d: add rax, r11
    rax = v14944;

    // 0x180aba963: mov r8, qword ptr [rbp - 0xf8]
    r8 = v14110;

    // 0x180aba972: sub r9, r11
    r9 = v14904;

    // 0x180aba975: mov r8, r13
    r8 = v14914;

    // 0x180aba978: sbb r8, r10
    r8 = v14985;

    // 0x180aba983: mov rsi, r8
    rsi = v14987;

    // 0x180aba986: mov r10, r8
    r10 = v14987;

    // 0x180aba989: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12932;

    // 0x180aba991: mov r8, r9
    r8 = v14977;

    // 0x180aba998: add rax, r8
    rax = v15018;

    // 0x180aba9a6: add r15, r9
    r15 = v14977;

    // 0x180aba9ac: sub r15, r8
    r15 = v15049;

    // 0x180aba9af: sbb rdi, rsi
    rdi = v15057;

    // 0x180aba9b2: mov r14, qword ptr [rbp - 0x10]
    r14 = v14341;

    // 0x180aba9be: add rax, r15
    rax = v15087;

    // 0x180aba9cc: sub r9, r8
    r9 = v14977;

    // 0x180aba9cf: mov rcx, r10
    rcx = v15008;

    // 0x180aba9d2: sbb rcx, rsi
    rcx = v15126;

    // 0x180aba9d5: sub r9, r15
    r9 = v15118;

    // 0x180aba9d8: sbb rcx, rdi
    rcx = v15128;

    // 0x180aba9db: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14430;

    // 0x180aba9e7: add r9, rax
    r9 = v15091;

    // 0x180abaa12: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v13577;

    // 0x180abaa19: sub rdx, rax
    rdx = v15214;

    // 0x180abaa29: add rax, qword ptr [rbp - 0x68]
    rax = v12120;

    // 0x180abaa3a: mov r11, qword ptr [rbp - 0x48]
    r11 = v13564;

    // 0x180abaa42: add rdx, rcx
    rdx = v15244;

    // 0x180abaa57: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11890;

    // 0x180abaa77: add rcx, rdx
    rcx = v15291;

    // 0x180abaa7a: imul rcx, qword ptr [rbp - 0x78]
    rcx = v15293;

    // 0x180abaa94: sub rdx, rsi
    rdx = v15305;

    // 0x180abaaa4: imul rdi, qword ptr [rbp - 8]
    rdi = v15337;

    // 0x180abaabd: sub rdx, r8
    rdx = v15349;

    // 0x180abaad2: sub rdx, r9
    rdx = v15371;

    // 0x180abaae6: add rax, qword ptr [rbp - 0x140]
    rax = v9828;

    // 0x180abaaf0: add rax, rsi
    rax = v15423;

    // 0x180abaaf6: add rax, r8
    rax = v15439;

    // 0x180abaaf9: add rax, r9
    rax = v15447;

    // 0x180abaafc: add rax, r10
    rax = v15455;

    // 0x180abab17: pop rbp
    rbp = v8473;

    // 0x1803f9c37: mov rsp, r12
    rsp = v14580;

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
    rcx = v14595;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14052;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14964;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7804;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14820;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v15531;

    // 0x180185aa0: mov rbx, rcx
    rbx = v15529;

    // 0x180185aad: mov rdx, rcx
    rdx = v15529;

    // 0x180185ab0: imul rdx, rax
    rdx = t118;

    // 0x180185ab4: mov r15, rdx
    r15 = v15681;

    // 0x180185ab7: shr r15, 0x20
    r15 = t119;

    // 0x180185abb: mov rcx, rdx
    rcx = v15681;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t120;

    // 0x180185ac2: shr r15, cl
    r15 = t121;

    // 0x180185ac5: xor r15, rdx
    r15 = t122;

    // 0x180185ac8: imul r15, rax
    r15 = t123;

    // 0x180185acc: xor r15, rbx
    r15 = t124;

    // 0x180185ad9: imul rax, r15
    rax = t125;

    // 0x180185ae4: neg rax
    rax = t126;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t127;

    // 0x180185b00: neg rax
    rax = t128;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t129;

    // 0x180185b1c: neg rax
    rax = t130;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t131;

    // 0x180185b38: neg rax
    rax = t132;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t133;

    // 0x180185b57: xor r8, rbx
    r8 = t134;

    // 0x180185b5a: xor r8, rax
    r8 = t135;

    // 0x180185b67: imul rax, r15
    rax = t136;

    // 0x180185b72: sub r9, rax
    r9 = t137;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t138;
    *(uint8_t*)0x7fff001fee4e = t139;
    *(uint8_t*)0x7fff001fee4d = t140;
    *(uint8_t*)0x7fff001fee4c = t141;
    *(uint8_t*)0x7fff001fee4b = t142;
    *(uint8_t*)0x7fff001fee4a = t143;
    *(uint8_t*)0x7fff001fee49 = t144;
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
    *(uint8_t*)0x7fff001fee7f = t145;
    *(uint8_t*)0x7fff001fee7e = t146;
    *(uint8_t*)0x7fff001fee7d = t147;
    *(uint8_t*)0x7fff001fee7c = t148;
    *(uint8_t*)0x7fff001fee7b = t149;
    *(uint8_t*)0x7fff001fee7a = t150;
    *(uint8_t*)0x7fff001fee79 = t151;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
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
    *(uint8_t*)0x7fff001feebf = t159;
    *(uint8_t*)0x7fff001feebe = t160;
    *(uint8_t*)0x7fff001feebd = t161;
    *(uint8_t*)0x7fff001feebc = t162;
    *(uint8_t*)0x7fff001feebb = t163;
    *(uint8_t*)0x7fff001feeba = t164;
    *(uint8_t*)0x7fff001feeb9 = t165;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t166;
    *(uint8_t*)0x7fff001feec6 = t167;
    *(uint8_t*)0x7fff001feec5 = t168;
    *(uint8_t*)0x7fff001feec4 = t169;
    *(uint8_t*)0x7fff001feec3 = t170;
    *(uint8_t*)0x7fff001feec2 = t171;
    *(uint8_t*)0x7fff001feec1 = t172;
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
    *(uint8_t*)0x7fff001feee7 = t173;
    *(uint8_t*)0x7fff001feee6 = t174;
    *(uint8_t*)0x7fff001feee5 = t175;
    *(uint8_t*)0x7fff001feee4 = t176;
    *(uint8_t*)0x7fff001feee3 = t177;
    *(uint8_t*)0x7fff001feee2 = t178;
    *(uint8_t*)0x7fff001feee1 = t179;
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
    *(uint8_t*)0x7fff001feeff = t180;
    *(uint8_t*)0x7fff001feefe = t181;
    *(uint8_t*)0x7fff001feefd = t182;
    *(uint8_t*)0x7fff001feefc = t183;
    *(uint8_t*)0x7fff001feefb = t184;
    *(uint8_t*)0x7fff001feefa = t185;
    *(uint8_t*)0x7fff001feef9 = t186;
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
    *(uint8_t*)0x7fff001fef0f = t187;
    *(uint8_t*)0x7fff001fef0e = t188;
    *(uint8_t*)0x7fff001fef0d = t189;
    *(uint8_t*)0x7fff001fef0c = t190;
    *(uint8_t*)0x7fff001fef0b = t191;
    *(uint8_t*)0x7fff001fef0a = t192;
    *(uint8_t*)0x7fff001fef09 = t193;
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
    *(uint8_t*)0x7fff001fef37 = t194;
    *(uint8_t*)0x7fff001fef36 = t195;
    *(uint8_t*)0x7fff001fef35 = t196;
    *(uint8_t*)0x7fff001fef34 = t197;
    *(uint8_t*)0x7fff001fef33 = t198;
    *(uint8_t*)0x7fff001fef32 = t199;
    *(uint8_t*)0x7fff001fef31 = t200;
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
    *(uint8_t*)0x7fff001fef67 = t201;
    *(uint8_t*)0x7fff001fef66 = t202;
    *(uint8_t*)0x7fff001fef65 = t203;
    *(uint8_t*)0x7fff001fef64 = t204;
    *(uint8_t*)0x7fff001fef63 = t205;
    *(uint8_t*)0x7fff001fef62 = t206;
    *(uint8_t*)0x7fff001fef61 = t207;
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
    *(uint8_t*)0x7fff001fef7f = t208;
    *(uint8_t*)0x7fff001fef7e = t209;
    *(uint8_t*)0x7fff001fef7d = t210;
    *(uint8_t*)0x7fff001fef7c = t211;
    *(uint8_t*)0x7fff001fef7b = t212;
    *(uint8_t*)0x7fff001fef7a = t213;
    *(uint8_t*)0x7fff001fef79 = t214;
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
    *(uint8_t*)0x7fff001fefbf = t215;
    *(uint8_t*)0x7fff001fefbe = t216;
    *(uint8_t*)0x7fff001fefbd = t217;
    *(uint8_t*)0x7fff001fefbc = t218;
    *(uint8_t*)0x7fff001fefbb = t219;
    *(uint8_t*)0x7fff001fefba = t220;
    *(uint8_t*)0x7fff001fefb9 = t221;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ad668: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815fe288: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815fe299: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b18c6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b18c7d: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x180b18cca: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8fb214652dadd1fe;

    // 0x180b18cd3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x180b18cdc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t222;
    *(uint8_t*)0x7fff001fee16 = t223;
    *(uint8_t*)0x7fff001fee15 = t224;
    *(uint8_t*)0x7fff001fee14 = t225;
    *(uint8_t*)0x7fff001fee13 = t226;
    *(uint8_t*)0x7fff001fee12 = t227;
    *(uint8_t*)0x7fff001fee11 = t228;
    *(uint64_t*)0x7fff001fee10 = v2880;

    // 0x180b18cec: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf91f2e91beec8d14;

    // 0x180b18cf2: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2910;

    // 0x180b18d03: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf91f2e91beec8d13;

    // 0x180b18d0a: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v2940;

    // 0x180b18d23: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2980;

    // 0x180b18d38: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t229;
    *(uint8_t*)0x7fff001fedae = t230;
    *(uint8_t*)0x7fff001fedad = t231;
    *(uint8_t*)0x7fff001fedac = t232;
    *(uint8_t*)0x7fff001fedab = t233;
    *(uint8_t*)0x7fff001fedaa = t234;
    *(uint8_t*)0x7fff001feda9 = t235;
    *(uint64_t*)0x7fff001feda8 = v2995;

    // 0x180b18d47: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t236;
    *(uint8_t*)0x7fff001fecce = t237;
    *(uint8_t*)0x7fff001feccd = t238;
    *(uint8_t*)0x7fff001feccc = t239;
    *(uint8_t*)0x7fff001feccb = t240;
    *(uint8_t*)0x7fff001fecca = t241;
    *(uint8_t*)0x7fff001fecc9 = t242;
    *(uint64_t*)0x7fff001fecc8 = v3008;

    // 0x180b18d56: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t243;
    *(uint8_t*)0x7fff001fedde = t244;
    *(uint8_t*)0x7fff001feddd = t245;
    *(uint8_t*)0x7fff001feddc = t246;
    *(uint8_t*)0x7fff001feddb = t247;
    *(uint8_t*)0x7fff001fedda = t248;
    *(uint8_t*)0x7fff001fedd9 = t249;
    *(uint64_t*)0x7fff001fedd8 = v3021;

    // 0x180b18d62: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t250;
    *(uint8_t*)0x7fff001fed86 = t251;
    *(uint8_t*)0x7fff001fed85 = t252;
    *(uint8_t*)0x7fff001fed84 = t253;
    *(uint8_t*)0x7fff001fed83 = t254;
    *(uint8_t*)0x7fff001fed82 = t255;
    *(uint8_t*)0x7fff001fed81 = t256;
    *(uint64_t*)0x7fff001fed80 = v3034;

    // 0x180b18d71: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t257;
    *(uint8_t*)0x7fff001fedb6 = t258;
    *(uint8_t*)0x7fff001fedb5 = t259;
    *(uint8_t*)0x7fff001fedb4 = t260;
    *(uint8_t*)0x7fff001fedb3 = t261;
    *(uint8_t*)0x7fff001fedb2 = t262;
    *(uint8_t*)0x7fff001fedb1 = t263;
    *(uint64_t*)0x7fff001fedb0 = v3047;

    // 0x180b18d7d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
    *(uint64_t*)0x7fff001fee20 = v3060;

    // 0x180b18d91: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t271;
    *(uint8_t*)0x7fff001fecd6 = t272;
    *(uint8_t*)0x7fff001fecd5 = t273;
    *(uint8_t*)0x7fff001fecd4 = t274;
    *(uint8_t*)0x7fff001fecd3 = t275;
    *(uint8_t*)0x7fff001fecd2 = t276;
    *(uint8_t*)0x7fff001fecd1 = t277;
    *(uint64_t*)0x7fff001fecd0 = v3075;

    // 0x180b18db0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t278;
    *(uint8_t*)0x7fff001fee0e = t279;
    *(uint8_t*)0x7fff001fee0d = t280;
    *(uint8_t*)0x7fff001fee0c = t281;
    *(uint8_t*)0x7fff001fee0b = t282;
    *(uint8_t*)0x7fff001fee0a = t283;
    *(uint8_t*)0x7fff001fee09 = t284;
    *(uint64_t*)0x7fff001fee08 = v3092;

    // 0x180b18dbc: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3105;

    // 0x180b18dcb: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v3118;

    // 0x180b18ddc: mov qword ptr [r14 + r11], r15
    *(uint8_t*)0x7fff001fed97 = t243;
    *(uint8_t*)0x7fff001fed96 = t244;
    *(uint8_t*)0x7fff001fed95 = t245;
    *(uint8_t*)0x7fff001fed94 = t246;
    *(uint8_t*)0x7fff001fed93 = t247;
    *(uint8_t*)0x7fff001fed92 = t248;
    *(uint8_t*)0x7fff001fed91 = t249;
    *(uint64_t*)0x7fff001fed90 = v3021;

    // 0x180b18e14: mov qword ptr [r14 + r11], rcx
    *(uint8_t*)0x7fff001fed97 = t250;
    *(uint8_t*)0x7fff001fed96 = t251;
    *(uint8_t*)0x7fff001fed95 = t252;
    *(uint8_t*)0x7fff001fed94 = t253;
    *(uint8_t*)0x7fff001fed93 = t254;
    *(uint8_t*)0x7fff001fed92 = t255;
    *(uint8_t*)0x7fff001fed91 = t256;
    *(uint64_t*)0x7fff001fed90 = v3034;

    // 0x180b18e4c: mov qword ptr [r14 + r11], rbx
    *(uint8_t*)0x7fff001fed97 = t285;
    *(uint8_t*)0x7fff001fed96 = t286;
    *(uint8_t*)0x7fff001fed95 = t287;
    *(uint8_t*)0x7fff001fed94 = t288;
    *(uint8_t*)0x7fff001fed93 = t289;
    *(uint8_t*)0x7fff001fed92 = t290;
    *(uint8_t*)0x7fff001fed91 = t291;
    *(uint64_t*)0x7fff001fed90 = v3088;

    // 0x180b18e87: mov qword ptr [rbx + r11], rdx
    *(uint64_t*)0x7fff001fed90 = v3073;

    // 0x180b18eaf: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2953;

    // 0x180b18ec6: mov qword ptr [r11 + rdi], rax
    *(uint8_t*)0x7fff001fed97 = t271;
    *(uint8_t*)0x7fff001fed96 = t272;
    *(uint8_t*)0x7fff001fed95 = t273;
    *(uint8_t*)0x7fff001fed94 = t274;
    *(uint8_t*)0x7fff001fed93 = t275;
    *(uint8_t*)0x7fff001fed92 = t276;
    *(uint8_t*)0x7fff001fed91 = t277;
    *(uint64_t*)0x7fff001fed90 = v3075;

    // 0x180b18f0b: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x178b60e19940ebd;

    // 0x180b18f1f: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x178b60e19940ebe;

    // 0x180b18f34: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0x7fff001fed97 = t292;
    *(uint8_t*)0x7fff001fed96 = t293;
    *(uint8_t*)0x7fff001fed95 = t294;
    *(uint8_t*)0x7fff001fed94 = t295;
    *(uint8_t*)0x7fff001fed93 = t296;
    *(uint8_t*)0x7fff001fed92 = t297;
    *(uint8_t*)0x7fff001fed91 = t298;
    *(uint64_t*)0x7fff001fed90 = v3503;

    // 0x180b18f51: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3499;

    // 0x180b18f8f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t299;
    *(uint8_t*)0x7fff001fee0e = t300;
    *(uint8_t*)0x7fff001fee0d = t301;
    *(uint8_t*)0x7fff001fee0c = t302;
    *(uint8_t*)0x7fff001fee0b = t303;
    *(uint8_t*)0x7fff001fee0a = t304;
    *(uint8_t*)0x7fff001fee09 = t305;
    *(uint64_t*)0x7fff001fee08 = v3626;

    // 0x180b18f9a: mov qword ptr [rdi + rdx], r11
    *(uint64_t*)0x7fff001fed90 = v3649;

    // 0x180b18fb9: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b18fd7: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x180b1902a: mov qword ptr [rdi + rbx], rax
    *(uint64_t*)0x7fff001fed90 = v3850;

    // 0x180b1905a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3916;

    // 0x180b1906e: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1909d: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v4000;

    // 0x180b190c9: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4041;

    // 0x180b1910b: mov qword ptr [rax + rdi], r8
    *(uint64_t*)0x7fff001fed90 = v4147;

    // 0x180b19119: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b19144: mov word ptr [rax + r11], cx
    *(uint16_t*)0x7fff001fed90 = 0x9b1d;

    // 0x180b19170: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fecf0 = v4274;

    // 0x180b19177: cmp rdx, rax
    *(bytes<0>*)<sym> = v4265;

    // 0x180b191a3: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x180b19209: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4473;

    // 0x180b19245: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4469;

    // 0x180b19259: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4574;

    // 0x180b192b5: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4684;

    // 0x180b192c9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4706;

    // 0x180b1935b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t306;
    *(uint8_t*)0x7fff001fedd6 = t307;
    *(uint8_t*)0x7fff001fedd5 = t308;
    *(uint8_t*)0x7fff001fedd4 = t309;
    *(uint8_t*)0x7fff001fedd3 = t310;
    *(uint8_t*)0x7fff001fedd2 = t311;
    *(uint8_t*)0x7fff001fedd1 = t312;
    *(uint64_t*)0x7fff001fedd0 = v4903;

    // 0x180b1937e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t313;
    *(uint8_t*)0x7fff001fee06 = t314;
    *(uint8_t*)0x7fff001fee05 = t315;
    *(uint8_t*)0x7fff001fee04 = t316;
    *(uint8_t*)0x7fff001fee03 = t317;
    *(uint8_t*)0x7fff001fee02 = t318;
    *(uint8_t*)0x7fff001fee01 = t319;
    *(uint64_t*)0x7fff001fee00 = v4960;

    // 0x180b193b4: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5030;

    // 0x180b193c5: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xf9;
    *(uint8_t*)0x7fff001fed16 = 0xdf;
    *(uint8_t*)0x7fff001fed15 = 0x13;
    *(uint8_t*)0x7fff001fed14 = 0x18;
    *(uint8_t*)0x7fff001fed13 = 0x3c;
    *(uint8_t*)0x7fff001fed12 = 0xda;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v5051;

    // 0x180b193db: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5078;

    // 0x180b193e3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5097;

    // 0x180b19461: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v5280;

    // 0x180b19472: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x2b;
    *(uint8_t*)0x7fff001fed26 = 0x4a;
    *(uint8_t*)0x7fff001fed25 = 0xc1;
    *(uint8_t*)0x7fff001fed24 = 0x6f;
    *(uint8_t*)0x7fff001fed23 = 0xb1;
    *(uint8_t*)0x7fff001fed22 = 0x20;
    *(uint8_t*)0x7fff001fed21 = 0xe2;
    *(uint64_t*)0x7fff001fed20 = v5301;

    // 0x180b1947d: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5319;

    // 0x180b19491: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x80;
    *(uint8_t*)0x7fff001fed1a = 0x2e;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v5334;

    // 0x180b194d3: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t327;
    *(uint8_t*)0x7fff001fed3e = t328;
    *(uint8_t*)0x7fff001fed3d = t329;
    *(uint8_t*)0x7fff001fed3c = t330;
    *(uint8_t*)0x7fff001fed3b = t331;
    *(uint8_t*)0x7fff001fed3a = t332;
    *(uint8_t*)0x7fff001fed39 = t333;
    *(uint64_t*)0x7fff001fed38 = v5416;

    // 0x180b19605: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v5766;

    // 0x180b1961e: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v5554;

    // 0x180b19657: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf0e22fe2e2998dea;

    // 0x180b19667: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5884;

    // 0x180b1969f: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5957;

    // 0x180b196ad: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5979;

    // 0x180b196c8: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6018;

    // 0x180b1971b: mov ecx, edx
    *(bytes<0>*)<sym> = t334;

    // 0x180b1974a: mov ecx, edx
    *(bytes<0>*)<sym> = t335;

    // 0x180b1976d: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v6067;

    // 0x180b19777: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v6238;

    // 0x180b19794: cmp r10, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x180b1979d: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v6281;

    // 0x180b197c7: mov ecx, edx
    *(bytes<0>*)<sym> = t337;

    // 0x180b197de: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fecaf = t338;
    *(uint8_t*)0x7fff001fecae = t339;
    *(uint8_t*)0x7fff001fecad = t340;
    *(uint8_t*)0x7fff001fecac = t341;
    *(uint8_t*)0x7fff001fecab = t342;
    *(uint8_t*)0x7fff001fecaa = t343;
    *(uint8_t*)0x7fff001feca9 = t344;
    *(uint64_t*)0x7fff001feca8 = v6345;

    // 0x180b197f6: cmp r10, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x180b19824: mov ecx, edx
    *(bytes<0>*)<sym> = t346;

    // 0x180b19830: mov edi, r14d
    *(bytes<0>*)<sym> = t347;

    // 0x180b19848: cmp r10, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x180b1984e: mov r13d, edx
    *(bytes<0>*)<sym> = t349;

    // 0x180b19851: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda4 = t350;
    *(uint32_t*)0x7fff001feda4 = t349;

    // 0x180b1987d: mov ecx, edx
    *(bytes<0>*)<sym> = t351;

    // 0x180b19892: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v6255;

    // 0x180b1991c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6736;

    // 0x180b19924: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v6754;

    // 0x180b1995c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6817;

    // 0x180b19971: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf48762b228de7d0;

    // 0x180b199ba: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3b3d669d91540509;

    // 0x180b199ce: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v6942;

    // 0x180b19a08: movups xmmword ptr [rcx + rdx], xmm0
    *(uint128_t*)0x7fff001fed90 = 0xe4f0e875ecd35756;

    // 0x180b19a2b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb4b73c328a2a9f95;

    // 0x180b19a71: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fecaf = t352;
    *(uint8_t*)0x7fff001fecae = t353;
    *(uint8_t*)0x7fff001fecad = t354;
    *(uint8_t*)0x7fff001fecac = t355;
    *(uint8_t*)0x7fff001fecab = t356;
    *(uint8_t*)0x7fff001fecaa = t357;
    *(uint8_t*)0x7fff001feca9 = t358;
    *(uint64_t*)0x7fff001feca8 = v7130;

    // 0x180b19ad6: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7243;

    // 0x180b19ae1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7265;

    // 0x180b19b18: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v7315;

    // 0x180b19bac: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b19c3f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7653;

    // 0x180b19c43: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t359;
    *(uint8_t*)0x7fff001feebe = t360;
    *(uint8_t*)0x7fff001feebd = t361;
    *(uint8_t*)0x7fff001feebc = t362;
    *(uint8_t*)0x7fff001feebb = t363;
    *(uint8_t*)0x7fff001feeba = t364;
    *(uint8_t*)0x7fff001feeb9 = t365;
    *(uint64_t*)0x7fff001feeb8 = v7468;

    // 0x180b19c48: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t366;
    *(uint8_t*)0x7fff001feec6 = t367;
    *(uint8_t*)0x7fff001feec5 = t368;
    *(uint8_t*)0x7fff001feec4 = t369;
    *(uint8_t*)0x7fff001feec3 = t370;
    *(uint8_t*)0x7fff001feec2 = t371;
    *(uint8_t*)0x7fff001feec1 = t372;
    *(uint64_t*)0x7fff001feec0 = v7615;

    // 0x180b19c6d: mov qword ptr [r12 + 0xb8], rax
    *(uint64_t*)0x7fff001feef8 = v7724;

    // 0x180b19cb4: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t373;
    *(uint8_t*)0x7fff001fef66 = t374;
    *(uint8_t*)0x7fff001fef65 = t375;
    *(uint8_t*)0x7fff001fef64 = t376;
    *(uint8_t*)0x7fff001fef63 = t377;
    *(uint8_t*)0x7fff001fef62 = t378;
    *(uint8_t*)0x7fff001fef61 = t379;
    *(uint64_t*)0x7fff001fef60 = v7804;

    // 0x180b19d4f: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7927;

    // 0x180b19d84: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t349;

    // 0x180b19db4: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8116;

    // 0x180b19dbc: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8108;

    // 0x180b19e20: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8234;

    // 0x180ab9503: push rbp
    *(uint8_t*)0x7fff001fee37 = t380;
    *(uint8_t*)0x7fff001fee36 = t381;
    *(uint8_t*)0x7fff001fee35 = t382;
    *(uint8_t*)0x7fff001fee34 = t383;
    *(uint8_t*)0x7fff001fee33 = t384;
    *(uint8_t*)0x7fff001fee32 = t385;
    *(uint8_t*)0x7fff001fee31 = t386;
    *(uint64_t*)0x7fff001fee30 = v8473;

    // 0x180ab951c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v8500;

    // 0x180ab9533: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v8521;

    // 0x180ab9546: cmp r11, rdx
    *(bytes<0>*)<sym> = v8541;

    // 0x180ab957d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8612;

    // 0x180ab95f4: mov dword ptr [rbp - 0x60], r15d
    *(uint32_t*)0x7fff001fedd0 = 0xc1a39444;

    // 0x180ab9674: cmp r15, rax
    *(bytes<0>*)<sym> = 0xccbe5ef2e2fafd33;

    // 0x180ab9682: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8923;

    // 0x180ab9694: cmp r8, rax
    *(bytes<0>*)<sym> = 0x12b0e7a8c55afbf3;

    // 0x180ab96aa: cmp r8, rax
    *(bytes<0>*)<sym> = 0x12b0e7a8c55afbf4;

    // 0x180ab96b3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8976;

    // 0x180ab96c3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa2e4205d78769dd4;

    // 0x180ab96c9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9008;

    // 0x180ab96da: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa2e4205d78769dd3;

    // 0x180ab96f8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9062;

    // 0x180ab9700: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9075;

    // 0x180ab970e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfff7b230c31ea141;

    // 0x180ab9724: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfff7b230c31ea142;

    // 0x180ab9727: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8608;

    // 0x180ab972e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9132;

    // 0x180ab9740: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180ab9752: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9178;

    // 0x180ab975c: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180ab975f: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x180ab9779: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9257;

    // 0x180ab977d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab98a5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x23487bc7c045b3de;

    // 0x180ab98c3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9674;

    // 0x180ab9904: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xec;
    *(uint64_t*)0x7fff001fed60 = v9759;

    // 0x180ab994a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v9828;

    // 0x180ab996c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x98;
    *(uint8_t*)0x7fff001fed8e = 0x85;
    *(uint8_t*)0x7fff001fed8d = 0x29;
    *(uint8_t*)0x7fff001fed8c = 0xa2;
    *(uint64_t*)0x7fff001fed88 = v9865;

    // 0x180ab9977: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v9884;

    // 0x180ab9982: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v9899;

    // 0x180ab999b: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab99a2: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v8567;

    // 0x180ab99e1: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180ab99fd: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9a37: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v10149;

    // 0x180ab9a72: cmp rdx, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = v10229;

    // 0x180ab9aaf: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180ab9ac3: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9afc: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v10437;

    // 0x180ab9b0b: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10458;

    // 0x180ab9b1f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10477;

    // 0x180ab9b3a: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10520;

    // 0x180ab9b53: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9b8f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x5d;
    *(uint8_t*)0x7fff001fed7e = 0x7d;
    *(uint8_t*)0x7fff001fed7d = 0x24;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0x73;
    *(uint8_t*)0x7fff001fed7a = 0xc5;
    *(uint8_t*)0x7fff001fed79 = 0x22;
    *(uint64_t*)0x7fff001fed78 = v10603;

    // 0x180ab9bbf: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10667;

    // 0x180ab9bce: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xec;
    *(uint64_t*)0x7fff001fecb0 = v10688;

    // 0x180ab9bd5: cmp rdx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c0f: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c27: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c56: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10874;

    // 0x180ab9c69: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v10934;

    // 0x180ab9cb5: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v11015;

    // 0x180ab9d39: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf2;
    *(uint64_t*)0x7fff001fec70 = v11155;

    // 0x180ab9d6f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11207;

    // 0x180ab9d7a: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v11222;

    // 0x180ab9d8b: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9d99: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v11271;

    // 0x180ab9da0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10580;

    // 0x180ab9dea: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v11408;

    // 0x180ab9df4: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v11427;

    // 0x180ab9eaa: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11513;

    // 0x180ab9f42: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x284ce239ac8cb307;

    // 0x180ab9f79: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11890;

    // 0x180ab9fb8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v11974;

    // 0x180ab9fd9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12010;

    // 0x180ab9ff3: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xcc;
    *(uint8_t*)0x7fff001fecce = 0x39;
    *(uint8_t*)0x7fff001feccd = 0x30;
    *(uint8_t*)0x7fff001feccc = 0xbb;
    *(uint8_t*)0x7fff001feccb = 0xc;
    *(uint8_t*)0x7fff001fecca = 0x70;
    *(uint8_t*)0x7fff001fecc9 = 0x12;
    *(uint64_t*)0x7fff001fecc8 = v12043;

    // 0x180ab9ffd: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v12061;

    // 0x180aba034: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x76;
    *(uint8_t*)0x7fff001fedce = 0x89;
    *(uint8_t*)0x7fff001fedcd = 0xc4;
    *(uint8_t*)0x7fff001fedcc = 0x1a;
    *(uint8_t*)0x7fff001fedcb = 0x48;
    *(uint8_t*)0x7fff001fedca = 0xb;
    *(uint8_t*)0x7fff001fedc9 = 0x47;
    *(uint64_t*)0x7fff001fedc8 = v12120;

    // 0x180aba03c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t387;
    *(uint8_t*)0x7fff001fecd6 = t388;
    *(uint8_t*)0x7fff001fecd5 = t389;
    *(uint8_t*)0x7fff001fecd4 = t390;
    *(uint8_t*)0x7fff001fecd3 = t391;
    *(uint8_t*)0x7fff001fecd2 = t392;
    *(uint8_t*)0x7fff001fecd1 = t393;
    *(uint64_t*)0x7fff001fecd0 = v12133;

    // 0x180aba04a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t394;
    *(uint8_t*)0x7fff001fecc6 = t395;
    *(uint8_t*)0x7fff001fecc5 = t396;
    *(uint8_t*)0x7fff001fecc4 = t397;
    *(uint8_t*)0x7fff001fecc3 = t398;
    *(uint8_t*)0x7fff001fecc2 = t399;
    *(uint8_t*)0x7fff001fecc1 = t400;
    *(uint64_t*)0x7fff001fecc0 = v12146;

    // 0x180aba058: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t401;
    *(uint8_t*)0x7fff001fecde = t402;
    *(uint8_t*)0x7fff001fecdd = t403;
    *(uint8_t*)0x7fff001fecdc = t404;
    *(uint8_t*)0x7fff001fecdb = t405;
    *(uint8_t*)0x7fff001fecda = t406;
    *(uint8_t*)0x7fff001fecd9 = t407;
    *(uint64_t*)0x7fff001fecd8 = v12159;

    // 0x180aba066: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12172;

    // 0x180aba074: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12185;

    // 0x180aba089: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12200;

    // 0x180aba097: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v12213;

    // 0x180aba0a9: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t408;
    *(uint8_t*)0x7fff001fece6 = t409;
    *(uint8_t*)0x7fff001fece5 = t410;
    *(uint8_t*)0x7fff001fece4 = t411;
    *(uint8_t*)0x7fff001fece3 = t412;
    *(uint8_t*)0x7fff001fece2 = t413;
    *(uint8_t*)0x7fff001fece1 = t414;
    *(uint64_t*)0x7fff001fece0 = v12198;

    // 0x180aba0c2: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v12243;

    // 0x180aba0dd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x1c;
    *(uint8_t*)0x7fff001fed96 = 0xad;
    *(uint8_t*)0x7fff001fed95 = 0x59;
    *(uint8_t*)0x7fff001fed94 = 0xd;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0xe;
    *(uint8_t*)0x7fff001fed91 = 0x28;
    *(uint64_t*)0x7fff001fed90 = v12278;

    // 0x180aba136: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xb4;
    *(uint8_t*)0x7fff001fed9e = 0x1f;
    *(uint8_t*)0x7fff001fed9d = 0xd8;
    *(uint8_t*)0x7fff001fed9c = 0x69;
    *(uint8_t*)0x7fff001fed9b = 0x50;
    *(uint8_t*)0x7fff001fed9a = 0x8b;
    *(uint8_t*)0x7fff001fed99 = 0x82;
    *(uint64_t*)0x7fff001fed98 = v12389;

    // 0x180aba142: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180aba1a8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12516;

    // 0x180aba28b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12789;

    // 0x180aba2e3: mov dword ptr [rsi + rcx], r10d
    *(uint32_t*)0x7fff001fece0 = 0x4f6cb8fb;

    // 0x180aba2fc: mov qword ptr [r8 + rsi], rcx
    *(uint64_t*)0x7fff001fece0 = v12874;

    // 0x180aba317: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6101ceef59f9afce;

    // 0x180aba32c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12932;

    // 0x180aba362: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xb6;
    *(uint8_t*)0x7fff001fed56 = 0x57;
    *(uint8_t*)0x7fff001fed55 = 0x5f;
    *(uint8_t*)0x7fff001fed54 = 0x4;
    *(uint8_t*)0x7fff001fed53 = 0x43;
    *(uint8_t*)0x7fff001fed52 = 0xda;
    *(uint8_t*)0x7fff001fed51 = 0xf;
    *(uint64_t*)0x7fff001fed50 = v13007;

    // 0x180aba36f: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xde;
    *(uint8_t*)0x7fff001feda6 = 0xe9;
    *(uint8_t*)0x7fff001feda5 = 0x33;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0x31;
    *(uint8_t*)0x7fff001feda2 = 0xc9;
    *(uint8_t*)0x7fff001feda1 = 0x42;
    *(uint64_t*)0x7fff001feda0 = v12605;

    // 0x180aba37c: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0xe;
    *(uint8_t*)0x7fff001fed86 = 0xed;
    *(uint8_t*)0x7fff001fed85 = 0x4b;
    *(uint8_t*)0x7fff001fed84 = 0xca;
    *(uint8_t*)0x7fff001fed83 = 0x93;
    *(uint8_t*)0x7fff001fed82 = 0x47;
    *(uint8_t*)0x7fff001fed81 = 0xae;
    *(uint64_t*)0x7fff001fed80 = v12802;

    // 0x180aba425: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13239;

    // 0x180aba43c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x97f414b8a371195d;

    // 0x180aba443: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180aba48a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb5e1a643f4b82e95;

    // 0x180aba493: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180aba4a9: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12699;

    // 0x180aba4dd: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0x7fff001fece7 = 0xe5;
    *(uint8_t*)0x7fff001fece6 = 0x85;
    *(uint8_t*)0x7fff001fece5 = 0x29;
    *(uint8_t*)0x7fff001fece4 = 0xa0;
    *(uint8_t*)0x7fff001fece3 = 0x32;
    *(uint8_t*)0x7fff001fece2 = 0x72;
    *(uint8_t*)0x7fff001fece1 = 0xa8;
    *(uint64_t*)0x7fff001fece0 = v13445;

    // 0x180aba4f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbb29a57778a33e5;

    // 0x180aba500: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180aba540: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x40;
    *(uint8_t*)0x7fff001fed4e = 0xe3;
    *(uint8_t*)0x7fff001fed4d = 0x4f;
    *(uint8_t*)0x7fff001fed4c = 0x4e;
    *(uint8_t*)0x7fff001fed4b = 0xa8;
    *(uint8_t*)0x7fff001fed4a = 0x41;
    *(uint8_t*)0x7fff001fed49 = 0x4e;
    *(uint64_t*)0x7fff001fed48 = v13577;

    // 0x180aba586: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x18;
    *(uint8_t*)0x7fff001fede6 = 0xff;
    *(uint8_t*)0x7fff001fede5 = 0xf5;
    *(uint8_t*)0x7fff001fede4 = 0x59;
    *(uint8_t*)0x7fff001fede3 = 0x58;
    *(uint8_t*)0x7fff001fede2 = 0xd2;
    *(uint8_t*)0x7fff001fede1 = 0x9e;
    *(uint64_t*)0x7fff001fede0 = v13669;

    // 0x180aba606: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t415;
    *(uint8_t*)0x7fff001fed46 = t416;
    *(uint8_t*)0x7fff001fed45 = t417;
    *(uint8_t*)0x7fff001fed44 = t418;
    *(uint8_t*)0x7fff001fed43 = t419;
    *(uint8_t*)0x7fff001fed42 = t420;
    *(uint8_t*)0x7fff001fed41 = t421;
    *(uint64_t*)0x7fff001fed40 = v13805;

    // 0x180aba63d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13857;

    // 0x180aba6c6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13564;

    // 0x180aba6f9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v14110;

    // 0x180aba755: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14213;

    // 0x180aba760: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14233;

    // 0x180aba7e6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14341;

    // 0x180aba7fe: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14430;

    // 0x180aba829: movups xmmword ptr [r12 + r13], xmm1
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint8_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint128_t*)0x7fff001ff210 = 0x10;

    // 0x180aba845: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x18;
    *(uint8_t*)0x7fff001fee46 = 0xff;
    *(uint8_t*)0x7fff001fee45 = 0xf5;
    *(uint8_t*)0x7fff001fee44 = 0x59;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0xd2;
    *(uint8_t*)0x7fff001fee41 = 0x9e;
    *(uint64_t*)0x7fff001fee40 = v14582;

    // 0x180aba850: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t422;
    *(uint8_t*)0x7fff001feebe = t423;
    *(uint8_t*)0x7fff001feebd = t424;
    *(uint8_t*)0x7fff001feebc = t425;
    *(uint8_t*)0x7fff001feebb = t426;
    *(uint8_t*)0x7fff001feeba = t427;
    *(uint8_t*)0x7fff001feeb9 = t428;
    *(uint64_t*)0x7fff001feeb8 = v14595;

    // 0x180aba85b: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t429;
    *(uint8_t*)0x7fff001feec6 = t430;
    *(uint8_t*)0x7fff001feec5 = t431;
    *(uint8_t*)0x7fff001feec4 = t432;
    *(uint8_t*)0x7fff001feec3 = t433;
    *(uint8_t*)0x7fff001feec2 = t434;
    *(uint8_t*)0x7fff001feec1 = t435;
    *(uint64_t*)0x7fff001feec0 = v14052;

    // 0x180aba96a: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v14964;

    // 0x180aba97b: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v14643;

    // 0x180aba99e: mov qword ptr [r12 + 0x140], r14
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v14635;

    // 0x180aba9c4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14820;

    // 0x180aba9ed: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v15170;

    // 0x180aba9f5: mov qword ptr [r12 + 0x180], r9
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v15162;

    // 0x180abaa45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15258;

    // 0x1803f9c3a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x1803f9c3f;

    // 0x1803f9c47: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x1803f9c4c;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t436;
    *(uint8_t*)0x7fff001feff6 = t437;
    *(uint8_t*)0x7fff001feff5 = t438;
    *(uint8_t*)0x7fff001feff4 = t439;
    *(uint8_t*)0x7fff001feff3 = t440;
    *(uint8_t*)0x7fff001feff2 = t441;
    *(uint8_t*)0x7fff001feff1 = t442;
    *(uint64_t*)0x7fff001feff0 = v15537;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v15541;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v15551;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t443;
    *(uint8_t*)0x7fff001fefde = t444;
    *(uint8_t*)0x7fff001fefdd = t445;
    *(uint8_t*)0x7fff001fefdc = t446;
    *(uint8_t*)0x7fff001fefdb = t447;
    *(uint8_t*)0x7fff001fefda = t448;
    *(uint8_t*)0x7fff001fefd9 = t449;
    *(uint64_t*)0x7fff001fefd8 = v15557;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t450;
    *(uint8_t*)0x7fff001fefd6 = t451;
    *(uint8_t*)0x7fff001fefd5 = t452;
    *(uint8_t*)0x7fff001fefd4 = t453;
    *(uint8_t*)0x7fff001fefd3 = t454;
    *(uint8_t*)0x7fff001fefd2 = t455;
    *(uint8_t*)0x7fff001fefd1 = t456;
    *(uint64_t*)0x7fff001fefd0 = v15515;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t457;
    *(uint8_t*)0x7fff001fefce = t458;
    *(uint8_t*)0x7fff001fefcd = t459;
    *(uint8_t*)0x7fff001fefcc = t460;
    *(uint8_t*)0x7fff001fefcb = t461;
    *(uint8_t*)0x7fff001fefca = t462;
    *(uint8_t*)0x7fff001fefc9 = t463;
    *(uint64_t*)0x7fff001fefc8 = v15549;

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
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;
```
