# Devirtualized pseudocode — chain driver_14048215a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048215a` |
| seed | `0x710a7f0da08221c9` |
| insns_emulated | `4000` |
| expected_insns | `2222` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3cb76af79f975f10` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2132 |
| raw mem_writes | 4915 |
| stmts after lifting | 3767 |
| constant-only writes before fold | 2267 |
| constant-only writes after fold  | 2267 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1572 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.25 |

## Final register state (meta.final_regs)

```
   rax = 0x3cb76af79f9751f0
   rcx = 0xcfbee493d985537f
   rdx = 0xcdad1ccc2025d377
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x3cb76af79f975f12
```

## CSE common sub-expressions

```
    t1 = (v4937 - v3043)
    t2 = (v4960 + v5309)
    t3 = (v5317 - v5319)
    t4 = (v4960 + v5321)
    t5 = (v5329 - v5313)
    t6 = (v4930 + v5319)
    t7 = (v5358 + v5313)
    t8 = (v5368 + v5378)
    t9 = (v5414 + v5309)
   t10 = (v5414 + v5337)
   t11 = (v5428 - v5424)
   t12 = (v5405 + v5366)
   t13 = (v5444 + v5424)
   t14 = (v5460 + v5462)
   t15 = (v8083 + v8081)
   t16 = (v8083 + v8091)
   t17 = (v8093 - v8087)
   t18 = (v8113 + v8111)
   t19 = (v8115 + v8087)
   t20 = (v8123 + v8133)
   t21 = (v8081 + v8162)
   t22 = (v8162 + v8091)
   t23 = (v8178 - v8186)
   t24 = (v8153 + v8111)
   t25 = (v8198 + v8186)
   t26 = (v8206 + v8214)
   t27 = (v8368 - v8370)
   t28 = (v8372 + v8361)
   t29 = (v8388 + v8380)
   t30 = (v8720 - v8713)
   t31 = (v8730 + v8722)
   t32 = (v8753 - v8740)
   t33 = (v8769 + v8761)
   t34 = (v8713 + v8111)
   t35 = (v8779 + v8740)
   t36 = (v8787 + v8795)
   t37 = (v9011 ^ v9007)
   t38 = (v9013 * v9007)
   t39 = (v9024 >> 0x3c)
   t40 = (v9033 >> 0xc)
   t41 = zext<?>(v9046)
   t42 = (v9039 >> (zext<64>(extract<7:0>(v9026)) & 0x3f))
   t43 = (v9049 ^ v9020)
   t44 = (v9056 * v9007)
   t45 = (v9069 ^ v9067)
   t46 = (v9073 * v9067)
   t47 = (v9084 >> 0x3c)
   t48 = (v9093 >> 0xc)
   t49 = zext<?>(v9104)
   t50 = (v9097 >> (zext<64>(extract<7:0>(v9086)) & 0x3f))
   t51 = (v9107 ^ v9080)
   t52 = (v9114 * v9067)
   t53 = (v9121 ^ v9063)
   t54 = (v9132 + v9125)
   t55 = (v9144 ^ v9142)
   t56 = (v9148 * v9142)
   t57 = (v9159 >> 0x3c)
   t58 = (v9168 >> 0xc)
   t59 = zext<?>(v9179)
   t60 = (v9172 >> (zext<64>(extract<7:0>(v9161)) & 0x3f))
   t61 = (v9182 ^ v9155)
   t62 = (v9189 * v9142)
   t63 = (v9196 ^ v9063)
   t64 = (v9207 ^ v9200)
   t65 = (v9229 ^ v9227)
   t66 = (v9231 * v9227)
   t67 = (v9242 >> 0x3c)
   t68 = (v9251 >> 0xc)
   t69 = zext<?>(v9262)
   t70 = (v9255 >> (zext<64>(extract<7:0>(v9244)) & 0x3f))
   t71 = (v9265 ^ v9238)
   t72 = (v9272 * v9227)
   t73 = (v9279 ^ v9063)
   t74 = (v9290 ^ v9283)
   t75 = (v9292 | v9209)
   t76 = concat(0x0, ((v9322 == 1) ? 0x1 : 0x0))
   t77 = (v9328 ^ v9326)
   t78 = (v9330 * v9326)
   t79 = (v9341 >> 0x3c)
   t80 = (v9350 >> 0xc)
   t81 = zext<?>(v9361)
   t82 = (v9354 >> (zext<64>(extract<7:0>(v9343)) & 0x3f))
   t83 = (v9364 ^ v9337)
   t84 = (v9371 * v9326)
   t85 = (v9378 ^ v9063)
   t86 = (v9389 ^ v9382)
   t87 = concat(0x0, ((v9396 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v9413)
   t89 = (v9414 * v9134)
   t90 = (v9873 - v9421)
   t91 = (v10469 - v10480)
   t92 = (v10534 + v10482)
   t93 = (v10536 + v10461)
   t94 = (v10555 - v10480)
   t95 = (v10635 + v10461)
   t96 = (v10616 - v10668)
   t97 = (v10670 + v10678)
   t98 = (v10721 + v10700)
   t99 = -(v10668)
  t100 = (v10832 + v10822)
  t101 = (v11044 + v11095)
  t102 = (v11125 + v11115)
  t103 = (v11147 + v11139)
  t104 = (v11161 ^ v11157)
  t105 = (v11163 * v11157)
  t106 = (v11174 >> 0x3c)
  t107 = (v11183 >> 0x20)
  t108 = zext<?>(v11196)
  t109 = (v11189 >> (zext<64>(extract<7:0>(v11176)) & 0x3f))
  t110 = (v11199 ^ v11170)
  t111 = (v11215 ^ v11213)
  t112 = (v11217 * v11213)
  t113 = (v11228 >> 0x3c)
  t114 = (v11237 >> 0x20)
  t115 = zext<?>(v11248)
  t116 = (v11241 >> (zext<64>(extract<7:0>(v11230)) & 0x3f))
  t117 = (v11206 * v11157)
  t118 = (v11251 ^ v11224)
  t119 = (v11262 * v11213)
  t120 = (v11258 ^ v11269)
  t121 = concat(0x0, ((v11323 == 1) ? 0x1 : 0x0))
  t122 = (v11336 ^ v11334)
  t123 = (v11338 * v11334)
  t124 = (v11349 >> 0x3c)
  t125 = (v11358 >> 0x20)
  t126 = zext<?>(v11369)
  t127 = (v11362 >> (zext<64>(extract<7:0>(v11351)) & 0x3f))
  t128 = (v11372 ^ v11345)
  t129 = (v11379 * v11334)
  t130 = zext<?>(v11390)
  t131 = zext<?>(v11393)
  t132 = (v11386 ^ v11269)
  t133 = concat(0x0, ((v11423 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v11427)
  t135 = (v11439 ^ v11437)
  t136 = (v11441 * v11437)
  t137 = (v11452 >> 0x3c)
  t138 = (v11461 >> 0x20)
  t139 = zext<?>(v11472)
  t140 = (v11465 >> (zext<64>(extract<7:0>(v11454)) & 0x3f))
  t141 = (v11475 ^ v11448)
  t142 = (v11482 * v11437)
  t143 = (v11489 ^ v11269)
  t144 = concat(0x0, ((v11508 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v11523)
  t146 = zext<?>(v11531)
  t147 = (v11159 ^ v11552)
  t148 = (v11554 * v11552)
  t149 = (v11565 >> 0x3c)
  t150 = (v11574 >> 0x20)
  t151 = zext<?>(v11585)
  t152 = (v11578 >> (zext<64>(extract<7:0>(v11567)) & 0x3f))
  t153 = (v11588 ^ v11561)
  t154 = (v11595 * v11552)
  t155 = (v11602 ^ v11269)
  t156 = (v11624 - v9421)
  t157 = (v11690 - v11297)
  t158 = (v11706 + v11698)
  t159 = (v10480 + v2792)
  t160 = (v11764 + v11297)
  t161 = (v11780 + v11772)
  t162 = (v11708 * v11539)
  t163 = (v11782 + v11790)
  t164 = (v11821 | v9209)
  t165 = -(v11830)
  t166 = (v11823 | v9292)
  t167 = concat(0x0, ((v11852 == 0) ? 0x1 : 0x0))
  t168 = (v11886 * v11832)
  t169 = (v11907 + v11914)
  t170 = (v11901 + v11830)
  t171 = (v11914 - v11935)
  t172 = (v11869 + v11948)
  t173 = (v11964 * v11888)
  t174 = (v11970 + v11966)
  t175 = (v11832 - v12001)
  t176 = -(v12001)
  t177 = (v12051 * v11830)
  t178 = (v12053 + v12067)
  t179 = (v12037 - v11830)
  t180 = (v12107 + v12117)
  t181 = (v12192 + v12184)
  t182 = (v12250 - v12268)
  t183 = (v12258 + v12268)
  t184 = (v12272 * v12288)
  t185 = (v12280 + v12290)
  t186 = concat(extract<63:8>(v12268), 0x1)
  t187 = zext<?>(v12374)
  t188 = (v12441 - v12443)
  t189 = (v12445 + v12453)
  t190 = (v12482 - v12443)
  t191 = (v12489 - v12474)
  t192 = (v12505 + v12497)
  t193 = (v12455 - v12474)
  t194 = (v12521 - v12515)
  t195 = (v12537 + v12443)
  t196 = (v12474 + v12539)
  t197 = (v12547 + v12515)
  t198 = (v12529 * v12288)
  t199 = (v12555 + v12563)
  t200 = (v12586 + v12594)
  t201 = (v12613 + v12621)
  t202 = (v12640 + v12594)
  t203 = (v12621 + v12665)
  t204 = (v12721 * v12594)
  t205 = (v12594 + v12739)
  t206 = (v12767 + v12759)
  t207 = (v12519 | v12288)
  t208 = (v12781 | v12465)
  t209 = (v12811 * v12727)
  t210 = (v12843 - v12698)
  t211 = (v12853 + v12845)
  t212 = (v12855 * v12788)
  t213 = (v12865 + v12873)
  t214 = (v12933 - v11916)
  t215 = (v12935 + v12943)
  t216 = (v12945 * v12788)
  t217 = (v12953 + v12539)
  t218 = (v12978 * v12788)
  t219 = (v13019 * v13011)
  t220 = (v13055 + v11606)
  t221 = zext<?>(v13071)
  t222 = zext<?>(v13074)
  t223 = zext<?>(v13082)
  t224 = zext<?>(v13085)
  t225 = zext<?>(v13093)
  t226 = zext<?>(v13101)
  t227 = zext<?>(v13104)
  t228 = zext<?>(v13109)
  t229 = (v13063 >> 0x20)
  t230 = zext<?>(v13132)
  t231 = zext<?>(v13141)
  t232 = zext<?>(v13146)
  t233 = (v12759 - v12777)
  t234 = (v13347 + v13339)
  t235 = (v13349 * v12288)
  t236 = (v12735 + v3017)
  t237 = (v13409 + v12777)
  t238 = (v13417 + v13357)
  t239 = (v13433 + v13425)
  t240 = (v13435 + v11794)
  t241 = (v13533 * v13653)
  t242 = (v13659 >> 0x20)
  t243 = (v13668 >> 0x3c)
  t244 = (v13661 >> (zext<64>(extract<7:0>(v13670)) & 0x3f))
  t245 = (v13677 ^ v13655)
  t246 = (v13686 * v13653)
  t247 = (v13693 ^ v13649)
  t248 = (v13704 * v13697)
  t249 = (v13710 ^ v13649)
  t250 = (v13712 ^ v13706)
  t251 = (v13726 * v13697)
  t252 = (v13732 ^ v13728)
  t253 = (v13684 * v13697)
  t254 = (v13745 - v13741)
  t255 = extract<63:56>(v2048)
  t256 = extract<55:48>(v2048)
  t257 = extract<47:40>(v2048)
  t258 = extract<39:32>(v2048)
  t259 = extract<31:24>(v2048)
  t260 = extract<23:16>(v2048)
  t261 = extract<15:8>(v2048)
  t262 = extract<63:56>(v2050)
  t263 = extract<55:48>(v2050)
  t264 = extract<47:40>(v2050)
  t265 = extract<39:32>(v2050)
  t266 = extract<31:24>(v2050)
  t267 = extract<23:16>(v2050)
  t268 = extract<15:8>(v2050)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2056)
  t284 = extract<55:48>(v2056)
  t285 = extract<47:40>(v2056)
  t286 = extract<39:32>(v2056)
  t287 = extract<31:24>(v2056)
  t288 = extract<23:16>(v2056)
  t289 = extract<15:8>(v2056)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2055)
  t305 = extract<55:48>(v2055)
  t306 = extract<47:40>(v2055)
  t307 = extract<39:32>(v2055)
  t308 = extract<31:24>(v2055)
  t309 = extract<23:16>(v2055)
  t310 = extract<15:8>(v2055)
  t311 = extract<63:56>(v2057)
  t312 = extract<55:48>(v2057)
  t313 = extract<47:40>(v2057)
  t314 = extract<39:32>(v2057)
  t315 = extract<31:24>(v2057)
  t316 = extract<23:16>(v2057)
  t317 = extract<15:8>(v2057)
  t318 = extract<63:56>(v2403)
  t319 = extract<55:48>(v2403)
  t320 = extract<47:40>(v2403)
  t321 = extract<39:32>(v2403)
  t322 = extract<31:24>(v2403)
  t323 = extract<23:16>(v2403)
  t324 = extract<15:8>(v2403)
  t325 = extract<63:56>(v2059)
  t326 = extract<55:48>(v2059)
  t327 = extract<47:40>(v2059)
  t328 = extract<39:32>(v2059)
  t329 = extract<31:24>(v2059)
  t330 = extract<23:16>(v2059)
  t331 = extract<15:8>(v2059)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v2805)
  t340 = extract<55:48>(v2805)
  t341 = extract<47:40>(v2805)
  t342 = extract<39:32>(v2805)
  t343 = extract<31:24>(v2805)
  t344 = extract<23:16>(v2805)
  t345 = extract<15:8>(v2805)
  t346 = extract<63:56>(v2818)
  t347 = extract<55:48>(v2818)
  t348 = extract<47:40>(v2818)
  t349 = extract<39:32>(v2818)
  t350 = extract<31:24>(v2818)
  t351 = extract<23:16>(v2818)
  t352 = extract<15:8>(v2818)
  t353 = extract<63:56>(v2978)
  t354 = extract<55:48>(v2978)
  t355 = extract<47:40>(v2978)
  t356 = extract<39:32>(v2978)
  t357 = extract<31:24>(v2978)
  t358 = extract<23:16>(v2978)
  t359 = extract<15:8>(v2978)
  t360 = extract<63:56>(v2991)
  t361 = extract<55:48>(v2991)
  t362 = extract<47:40>(v2991)
  t363 = extract<39:32>(v2991)
  t364 = extract<31:24>(v2991)
  t365 = extract<23:16>(v2991)
  t366 = extract<15:8>(v2991)
  t367 = extract<63:56>(v3030)
  t368 = extract<55:48>(v3030)
  t369 = extract<47:40>(v3030)
  t370 = extract<39:32>(v3030)
  t371 = extract<31:24>(v3030)
  t372 = extract<23:16>(v3030)
  t373 = extract<15:8>(v3030)
  t374 = extract<63:56>(v3043)
  t375 = extract<55:48>(v3043)
  t376 = extract<47:40>(v3043)
  t377 = extract<39:32>(v3043)
  t378 = extract<31:24>(v3043)
  t379 = extract<23:16>(v3043)
  t380 = extract<15:8>(v3043)
  t381 = extract<63:56>(v3056)
  t382 = extract<55:48>(v3056)
  t383 = extract<47:40>(v3056)
  t384 = extract<39:32>(v3056)
  t385 = extract<31:24>(v3056)
  t386 = extract<23:16>(v3056)
  t387 = extract<15:8>(v3056)
  t388 = extract<63:56>(v3069)
  t389 = extract<55:48>(v3069)
  t390 = extract<47:40>(v3069)
  t391 = extract<39:32>(v3069)
  t392 = extract<31:24>(v3069)
  t393 = extract<23:16>(v3069)
  t394 = extract<15:8>(v3069)
  t395 = extract<63:56>(v3082)
  t396 = extract<55:48>(v3082)
  t397 = extract<47:40>(v3082)
  t398 = extract<39:32>(v3082)
  t399 = extract<31:24>(v3082)
  t400 = extract<23:16>(v3082)
  t401 = extract<15:8>(v3082)
  t402 = extract<63:56>(v4939)
  t403 = extract<55:48>(v4939)
  t404 = extract<47:40>(v4939)
  t405 = extract<39:32>(v4939)
  t406 = extract<31:24>(v4939)
  t407 = extract<23:16>(v4939)
  t408 = extract<15:8>(v4939)
  t409 = extract<63:56>(v5321)
  t410 = extract<55:48>(v5321)
  t411 = extract<47:40>(v5321)
  t412 = extract<39:32>(v5321)
  t413 = extract<31:24>(v5321)
  t414 = extract<23:16>(v5321)
  t415 = extract<15:8>(v5321)
  t416 = extract<63:56>(v5382)
  t417 = extract<55:48>(v5382)
  t418 = extract<47:40>(v5382)
  t419 = extract<39:32>(v5382)
  t420 = extract<31:24>(v5382)
  t421 = extract<23:16>(v5382)
  t422 = extract<15:8>(v5382)
  t423 = extract<31:0>(v9026)
  t424 = extract<31:0>(v9086)
  t425 = extract<31:0>(v9161)
  t426 = extract<63:56>(v9209)
  t427 = extract<55:48>(v9209)
  t428 = extract<47:40>(v9209)
  t429 = extract<39:32>(v9209)
  t430 = extract<31:24>(v9209)
  t431 = extract<23:16>(v9209)
  t432 = extract<15:8>(v9209)
  t433 = extract<31:0>(v9244)
  t434 = extract<63:56>(v9292)
  t435 = extract<55:48>(v9292)
  t436 = extract<47:40>(v9292)
  t437 = extract<39:32>(v9292)
  t438 = extract<31:24>(v9292)
  t439 = extract<23:16>(v9292)
  t440 = extract<15:8>(v9292)
  t441 = extract<31:0>(v9343)
  t442 = extract<63:56>(v9391)
  t443 = extract<55:48>(v9391)
  t444 = extract<47:40>(v9391)
  t445 = extract<39:32>(v9391)
  t446 = extract<31:24>(v9391)
  t447 = extract<23:16>(v9391)
  t448 = extract<15:8>(v9391)
  t449 = (extract<31:0>(v9411) & extract<31:0>(v9324))
  t450 = extract<63:56>(v9421)
  t451 = extract<55:48>(v9421)
  t452 = extract<47:40>(v9421)
  t453 = extract<39:32>(v9421)
  t454 = extract<31:24>(v9421)
  t455 = extract<23:16>(v9421)
  t456 = extract<15:8>(v9421)
  t457 = extract<31:0>(v11176)
  t458 = extract<31:0>(v11230)
  t459 = (v11301 - v11308)
  t460 = extract<31:0>(v11325)
  t461 = extract<31:0>(v11351)
  t462 = (v11390 & 0x1)
  t463 = (v11401 - v11408)
  t464 = extract<31:0>(v11425)
  t465 = extract<31:0>(v11454)
  t466 = (v11493 - v11500)
  t467 = extract<31:0>(v11512)
  t468 = (v11427 & extract<31:0>(v11512))
  t469 = (v11523 & v11393)
  t470 = extract<63:56>(v11532)
  t471 = extract<55:48>(v11532)
  t472 = extract<47:40>(v11532)
  t473 = extract<39:32>(v11532)
  t474 = extract<31:24>(v11531)
  t475 = extract<23:16>(v11531)
  t476 = extract<15:8>(v11531)
  t477 = extract<31:0>(v11567)
  t478 = extract<63:56>(v11606)
  t479 = extract<55:48>(v11606)
  t480 = extract<47:40>(v11606)
  t481 = extract<39:32>(v11606)
  t482 = extract<31:24>(v11606)
  t483 = extract<23:16>(v11606)
  t484 = extract<15:8>(v11606)
  t485 = extract<63:56>(v11794)
  t486 = extract<55:48>(v11794)
  t487 = extract<47:40>(v11794)
  t488 = extract<39:32>(v11794)
  t489 = extract<31:24>(v11794)
  t490 = extract<23:16>(v11794)
  t491 = extract<15:8>(v11794)
  t492 = extract<63:56>(v11916)
  t493 = extract<55:48>(v11916)
  t494 = extract<47:40>(v11916)
  t495 = extract<39:32>(v11916)
  t496 = extract<31:24>(v11916)
  t497 = extract<23:16>(v11916)
  t498 = extract<15:8>(v11916)
  t499 = extract<63:56>(v11935)
  t500 = extract<55:48>(v11935)
  t501 = extract<47:40>(v11935)
  t502 = extract<39:32>(v11935)
  t503 = extract<31:24>(v11935)
  t504 = extract<23:16>(v11935)
  t505 = extract<15:8>(v11935)
  t506 = extract<63:56>(v12304)
  t507 = extract<55:48>(v12304)
  t508 = extract<47:40>(v12304)
  t509 = extract<39:32>(v12304)
  t510 = extract<31:24>(v12304)
  t511 = extract<23:16>(v12304)
  t512 = extract<15:8>(v12304)
  t513 = extract<63:56>(v12294)
  t514 = extract<55:48>(v12294)
  t515 = extract<47:40>(v12294)
  t516 = extract<39:32>(v12294)
  t517 = extract<31:24>(v12294)
  t518 = extract<23:16>(v12294)
  t519 = extract<15:8>(v12294)
  t520 = extract<31:0>(v12344)
  t521 = extract<63:56>(v12567)
  t522 = extract<55:48>(v12567)
  t523 = extract<47:40>(v12567)
  t524 = extract<39:32>(v12567)
  t525 = extract<31:24>(v12567)
  t526 = extract<23:16>(v12567)
  t527 = extract<15:8>(v12567)
  t528 = extract<63:56>(v12822)
  t529 = extract<55:48>(v12822)
  t530 = extract<47:40>(v12822)
  t531 = extract<39:32>(v12822)
  t532 = extract<31:24>(v12822)
  t533 = extract<23:16>(v12822)
  t534 = extract<15:8>(v12822)
  t535 = extract<63:56>(v12877)
  t536 = extract<55:48>(v12877)
  t537 = extract<47:40>(v12877)
  t538 = extract<39:32>(v12877)
  t539 = extract<31:24>(v12877)
  t540 = extract<23:16>(v12877)
  t541 = extract<15:8>(v12877)
  t542 = extract<63:56>(v12957)
  t543 = extract<55:48>(v12957)
  t544 = extract<47:40>(v12957)
  t545 = extract<39:32>(v12957)
  t546 = extract<31:24>(v12957)
  t547 = extract<23:16>(v12957)
  t548 = extract<15:8>(v12957)
  t549 = extract<63:56>(v12990)
  t550 = extract<55:48>(v12990)
  t551 = extract<47:40>(v12990)
  t552 = extract<39:32>(v12990)
  t553 = extract<31:24>(v12990)
  t554 = extract<23:16>(v12990)
  t555 = extract<15:8>(v12990)
  t556 = extract<63:56>(v13030)
  t557 = extract<55:48>(v13030)
  t558 = extract<47:40>(v13030)
  t559 = extract<39:32>(v13030)
  t560 = extract<31:24>(v13030)
  t561 = extract<23:16>(v13030)
  t562 = extract<15:8>(v13030)
  t563 = (v13071 & 0x1)
  t564 = (v13082 & extract<31:0>(v11425))
  t565 = (v13085 & v13074)
  t566 = extract<31:0>((0xffffffffd9820fa5 + v13063))
  t567 = (v13101 * v13093)
  t568 = (v13104 + 0x267df05b)
  t569 = extract<31:24>(v13109)
  t570 = extract<23:16>(v13109)
  t571 = extract<15:8>(v13109)
  t572 = (extract<31:0>(v13125) + 0x69f2646e)
  t573 = (v13132 * v13093)
  t574 = (v13141 + 0x960d9b92)
  t575 = extract<31:24>(v13146)
  t576 = extract<23:16>(v13146)
  t577 = extract<15:8>(v13146)
  t578 = extract<7:0>(v13146)
  t579 = extract<63:56>(v13513)
  t580 = extract<55:48>(v13513)
  t581 = extract<47:40>(v13513)
  t582 = extract<39:32>(v13513)
  t583 = extract<31:24>(v13513)
  t584 = extract<23:16>(v13513)
  t585 = extract<15:8>(v13513)
  t586 = extract<63:56>(v13489)
  t587 = extract<55:48>(v13489)
  t588 = extract<47:40>(v13489)
  t589 = extract<31:24>(v13489)
  t590 = extract<23:16>(v13489)
  t591 = extract<15:8>(v13489)
  t592 = extract<63:56>(v13511)
  t593 = extract<55:48>(v13511)
  t594 = extract<47:40>(v13511)
  t595 = extract<31:24>(v13511)
  t596 = extract<23:16>(v13511)
  t597 = extract<15:8>(v13511)
  t598 = extract<63:56>(v13497)
  t599 = extract<55:48>(v13497)
  t600 = extract<47:40>(v13497)
  t601 = extract<39:32>(v13497)
  t602 = extract<31:24>(v13497)
  t603 = extract<23:16>(v13497)
  t604 = extract<15:8>(v13497)
  t605 = extract<63:56>(v13529)
  t606 = extract<55:48>(v13529)
  t607 = extract<47:40>(v13529)
  t608 = extract<39:32>(v13529)
  t609 = extract<31:24>(v13529)
  t610 = extract<23:16>(v13529)
  t611 = extract<15:8>(v13529)
  t612 = extract<63:56>(v13527)
  t613 = extract<55:48>(v13527)
  t614 = extract<47:40>(v13527)
  t615 = extract<39:32>(v13527)
  t616 = extract<31:24>(v13527)
  t617 = extract<23:16>(v13527)
  t618 = extract<15:8>(v13527)
  t619 = extract<7:0>(v13747)
  t620 = (0x2 * extract<7:0>(v13747))
  t621 = (0x3 * extract<7:0>(v13747))
  t622 = (0x4 * extract<7:0>(v13747))
  t623 = (0x5 * extract<7:0>(v13747))
  t624 = (0x6 * extract<7:0>(v13747))
  t625 = (0x7 * extract<7:0>(v13747))
  t626 = (0x8 * extract<7:0>(v13747))
  t627 = (0x9 * extract<7:0>(v13747))
  t628 = (0xa * extract<7:0>(v13747))
  t629 = (0xb * extract<7:0>(v13747))
  t630 = (0xc * extract<7:0>(v13747))
  t631 = (0xd * extract<7:0>(v13747))
  t632 = (0xe * extract<7:0>(v13747))
  t633 = (0xf * extract<7:0>(v13747))
  t634 = (0x10 * extract<7:0>(v13747))
  t635 = (0x11 * extract<7:0>(v13747))
  t636 = (0x12 * extract<7:0>(v13747))
  t637 = (0x13 * extract<7:0>(v13747))
  t638 = (0x14 * extract<7:0>(v13747))
  t639 = (0x15 * extract<7:0>(v13747))
  t640 = (0x16 * extract<7:0>(v13747))
  t641 = (0x17 * extract<7:0>(v13747))
  t642 = (0x18 * extract<7:0>(v13747))
  t643 = (0x19 * extract<7:0>(v13747))
  t644 = (0x1a * extract<7:0>(v13747))
  t645 = (0x1b * extract<7:0>(v13747))
  t646 = (0x1c * extract<7:0>(v13747))
  t647 = (0x1d * extract<7:0>(v13747))
  t648 = (0x1e * extract<7:0>(v13747))
  t649 = (0x1f * extract<7:0>(v13747))
  t650 = (0x20 * extract<7:0>(v13747))
  t651 = (0x21 * extract<7:0>(v13747))
  t652 = (0x22 * extract<7:0>(v13747))
  t653 = (0x23 * extract<7:0>(v13747))
  t654 = (0x24 * extract<7:0>(v13747))
  t655 = (0x25 * extract<7:0>(v13747))
  t656 = (0x26 * extract<7:0>(v13747))
  t657 = (0x27 * extract<7:0>(v13747))
  t658 = (0x28 * extract<7:0>(v13747))
  t659 = (0x29 * extract<7:0>(v13747))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e751a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423aa0ef: mov rbp, rsp
    rbp = v2770;

    // 0x1423aa0f9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1423aa104: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423aa110: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1423aa11c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1423aa124: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1423aa136: mov rax, rdx
    rax = v2831;

    // 0x1423aa143: mov r13, rdx
    r13 = v2831;

    // 0x1423aa146: mov rsi, rdx
    rsi = v2831;

    // 0x1423aa161: or rax, rcx
    rax = v2848;

    // 0x1423aa199: imul rcx, rdx
    rcx = v2966;

    // 0x1423aa19d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1423aa1a9: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1423aa1b8: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1423aa1c4: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1423aa1d3: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1423aa1e2: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1423aa1ee: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1423aa1fd: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1423aa20c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1423aa23f: mov r11, r14
    r11 = v3095;

    // 0x1423aa242: xor r11, r10
    r11 = v3131;

    // 0x1423aa249: mov rdx, r11
    rdx = v3142;

    // 0x1423aa25a: mov r8, r11
    r8 = v3142;

    // 0x1423aa271: add rdi, r9
    rdi = v3194;

    // 0x1423aa285: mov r10, r14
    r10 = v3095;

    // 0x1423aa288: xor r10, r9
    r10 = v3221;

    // 0x1423aa28f: mov rdx, r10
    rdx = v3232;

    // 0x1423aa296: mov r11, r10
    r11 = v3232;

    // 0x1423aa2ad: mov rbx, r11
    rbx = v3272;

    // 0x1423aa2cb: mov r10, r14
    r10 = v3095;

    // 0x1423aa2ce: xor r10, r8
    r10 = v3298;

    // 0x1423aa2d5: mov rdx, r10
    rdx = v3309;

    // 0x1423aa2dc: mov r11, r10
    r11 = v3309;

    // 0x1423aa2f3: mov r15, rbx
    r15 = v3283;

    // 0x1423aa320: mov r9, r14
    r9 = v3095;

    // 0x1423aa323: xor r9, r8
    r9 = v3402;

    // 0x1423aa32a: mov rdx, r9
    rdx = v3413;

    // 0x1423aa331: mov r10, r9
    r10 = v3413;

    // 0x1423aa370: mov r9, r14
    r9 = v3095;

    // 0x1423aa373: xor r9, r8
    r9 = v3496;

    // 0x1423aa37a: mov rdx, r9
    rdx = v3507;

    // 0x1423aa381: mov r10, r9
    r10 = v3507;

    // 0x1423aa391: mov rbx, r10
    rbx = v3540;

    // 0x1423aa39e: mov r11, r14
    r11 = v3095;

    // 0x1423aa3a1: xor r11, r10
    r11 = v3549;

    // 0x1423aa3a8: mov rdx, r11
    rdx = v3560;

    // 0x1423aa3af: mov r9, r11
    r9 = v3560;

    // 0x1423aa3d4: mov r10, r14
    r10 = v3095;

    // 0x1423aa3d7: xor r10, r8
    r10 = v3615;

    // 0x1423aa3de: mov rdx, r10
    rdx = v3626;

    // 0x1423aa3e5: mov r11, r10
    r11 = v3626;

    // 0x1423aa409: mov r15, rbx
    r15 = v3593;

    // 0x1423aa432: mov r9, r14
    r9 = v3095;

    // 0x1423aa439: xor r9, r8
    r9 = v3724;

    // 0x1423aa440: mov rdx, r9
    rdx = v3746;

    // 0x1423aa447: mov r10, r9
    r10 = v3746;

    // 0x1423aa490: sub rdx, rcx
    rdx = v3844;

    // 0x1423aa493: add rcx, rax
    rcx = v3842;

    // 0x1423aa496: imul rdx, qword ptr [rbp - 0x38]
    rdx = v3852;

    // 0x1423aa49f: mov rax, qword ptr [rbp - 0x130]
    rax = v2831;

    // 0x1423aa4bf: mov rax, r15
    rax = v3872;

    // 0x1423aa4d8: mov rbx, rdi
    rbx = v3923;

    // 0x1423aa4db: xor rbx, r11
    rbx = v3925;

    // 0x1423aa4e2: mov rdx, rbx
    rdx = v3936;

    // 0x1423aa4e9: mov r10, rbx
    r10 = v3936;

    // 0x1423aa4f8: mov r8, r13
    r8 = v3895;

    // 0x1423aa4ff: or r8, r9
    r8 = v3880;

    // 0x1423aa513: mov rbx, rdi
    rbx = v3923;

    // 0x1423aa516: xor rbx, r11
    rbx = v3998;

    // 0x1423aa51d: mov rdx, rbx
    rdx = v4009;

    // 0x1423aa524: mov r9, rbx
    r9 = v4009;

    // 0x1423aa552: mov rbx, rdi
    rbx = v3923;

    // 0x1423aa555: xor rbx, r10
    rbx = v4069;

    // 0x1423aa55c: mov rdx, rbx
    rdx = v4080;

    // 0x1423aa563: mov r14, rbx
    r14 = v4080;

    // 0x1423aa594: xor rdi, r11
    rdi = v4147;

    // 0x1423aa59b: mov rdx, rdi
    rdx = v4156;

    // 0x1423aa5a2: mov rbx, rdi
    rbx = v4156;

    // 0x1423aa5cd: mov rdi, rsi
    rdi = v4216;

    // 0x1423aa5e7: mov r13, r15
    r13 = v3872;

    // 0x1423aa5ea: mov r10, r15
    r10 = v3872;

    // 0x1423aa5ed: xor r10, rbx
    r10 = v4244;

    // 0x1423aa5f4: mov rdx, r10
    rdx = v4257;

    // 0x1423aa5fb: mov r11, r10
    r11 = v4257;

    // 0x1423aa615: xor r15, r14
    r15 = v4297;

    // 0x1423aa61c: mov rdx, r15
    rdx = v4306;

    // 0x1423aa623: mov r10, r15
    r10 = v4306;

    // 0x1423aa648: mov r14, r13
    r14 = v4246;

    // 0x1423aa64f: xor r14, rbx
    r14 = v4361;

    // 0x1423aa656: mov rdx, r14
    rdx = v4383;

    // 0x1423aa65d: mov r15, r14
    r15 = v4383;

    // 0x1423aa68e: mov r11, r9
    r11 = v4242;

    // 0x1423aa691: imul r11, rdi
    r11 = v4220;

    // 0x1423aa695: mov rbx, r8
    rbx = v3980;

    // 0x1423aa6b6: mov r12, r13
    r12 = v4246;

    // 0x1423aa6b9: xor r12, r15
    r12 = v4484;

    // 0x1423aa6c0: mov rdx, r12
    rdx = v4506;

    // 0x1423aa6c7: mov r13, r12
    r13 = v4506;

    // 0x1423aa6f7: add rcx, rdi
    rcx = v4220;

    // 0x1423aa70e: mov r15, qword ptr [rbp - 0x80]
    r15 = v3811;

    // 0x1423aa716: add rsi, rcx
    rsi = v4605;

    // 0x1423aa719: sub rdx, rcx
    rdx = v4615;

    // 0x1423aa71c: imul rdx, qword ptr [rbp - 0x38]
    rdx = v4637;

    // 0x1423aa72f: mov r10, r12
    r10 = v4649;

    // 0x1423aa732: xor r10, rdi
    r10 = v4651;

    // 0x1423aa739: mov rdx, r10
    rdx = v4662;

    // 0x1423aa740: mov rsi, r10
    rsi = v4662;

    // 0x1423aa75d: mov rbx, r12
    rbx = v4649;

    // 0x1423aa760: xor rbx, r11
    rbx = v4704;

    // 0x1423aa767: mov rdx, rbx
    rdx = v4715;

    // 0x1423aa76e: mov r10, rbx
    r10 = v4715;

    // 0x1423aa793: mov r14, r12
    r14 = v4649;

    // 0x1423aa796: xor r14, rbx
    r14 = v4770;

    // 0x1423aa79d: mov rdx, r14
    rdx = v4781;

    // 0x1423aa7a4: mov rdi, r14
    rdi = v4781;

    // 0x1423aa7ae: shr rdi, cl
    rdi = v4798;

    // 0x1423aa7d2: mov rbx, r12
    rbx = v4649;

    // 0x1423aa7d5: xor rbx, r10
    rbx = v4841;

    // 0x1423aa7dc: mov rdx, rbx
    rdx = v4852;

    // 0x1423aa7e3: mov r14, rbx
    r14 = v4852;

    // 0x1423aa7ed: shr r14, cl
    r14 = v4869;

    // 0x1423aa82c: sub rsi, qword ptr [rbp - 0x28]
    rsi = t1;

    // 0x1423aa841: or r9, r15
    r9 = v4242;

    // 0x1423aa856: mov rax, r12
    rax = v4649;

    // 0x1423aa859: xor r12, r15
    r12 = v4991;

    // 0x1423aa860: mov rdx, r12
    rdx = v5002;

    // 0x1423aa867: mov r14, r12
    r14 = v5002;

    // 0x1423aa87f: mov rdx, rax
    rdx = v4993;

    // 0x1423aa882: mov r11, rax
    r11 = v4993;

    // 0x1423aa885: xor rdx, rdi
    rdx = v5035;

    // 0x1423aa88c: mov rax, rdx
    rax = v5048;

    // 0x1423aa893: mov r10, rdx
    r10 = v5048;

    // 0x1423aa8bc: mov r15, r11
    r15 = v5039;

    // 0x1423aa8bf: xor r15, rax
    r15 = v5110;

    // 0x1423aa8c6: mov rdx, r15
    rdx = v5121;

    // 0x1423aa8cd: mov r12, r15
    r12 = v5121;

    // 0x1423aa90c: mov r15, r11
    r15 = v5039;

    // 0x1423aa916: xor r15, rax
    r15 = v5197;

    // 0x1423aa91d: mov rdx, r15
    rdx = v5219;

    // 0x1423aa924: mov r12, r15
    r12 = v5219;

    // 0x1423aa956: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4939;

    // 0x1423aa95a: lea rax, [rsi + rdi]
    rax = t2;

    // 0x1423aa95e: imul rax, rcx
    rax = v5311;

    // 0x1423aa969: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3043;

    // 0x1423aa96d: sub r9, rdx
    r9 = t3;

    // 0x1423aa970: add rsi, r9
    rsi = t4;

    // 0x1423aa973: mov r10, r9
    r10 = v5321;

    // 0x1423aa97d: sub rsi, rax
    rsi = t5;

    // 0x1423aa980: add r8, rdx
    r8 = t6;

    // 0x1423aa983: mov r9, rdx
    r9 = v5319;

    // 0x1423aa986: add r8, rax
    r8 = t7;

    // 0x1423aa989: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2951;

    // 0x1423aa98d: imul rsi, rdx
    rsi = v5350;

    // 0x1423aa991: add r8, rsi
    r8 = t8;

    // 0x1423aa9a2: mov r14, qword ptr [rbp - 0x18]
    r14 = v2833;

    // 0x1423aa9b6: lea rax, [rsi + rdi]
    rax = t9;

    // 0x1423aa9ba: imul rax, rcx
    rax = v5422;

    // 0x1423aa9be: add rsi, r10
    rsi = t10;

    // 0x1423aa9c1: sub rsi, rax
    rsi = t11;

    // 0x1423aa9c4: add r8, r9
    r8 = t12;

    // 0x1423aa9c7: add r8, rax
    r8 = t13;

    // 0x1423aa9ca: mov r12, r8
    r12 = v5452;

    // 0x1423aa9cd: imul rsi, rdx
    rsi = v5436;

    // 0x1423aa9d1: mov rax, r11
    rax = v5039;

    // 0x1423aa9d8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4246;

    // 0x1423aa9dc: or rax, rdi
    rax = v5475;

    // 0x1423aa9e9: mov rbx, rax
    rbx = v5477;

    // 0x1423aa9ec: mov r15, rax
    r15 = v5477;

    // 0x1423aa9ef: xor rbx, r10
    rbx = v5484;

    // 0x1423aa9f6: mov rdx, rbx
    rdx = v5497;

    // 0x1423aa9fd: mov r9, rbx
    r9 = v5497;

    // 0x1423aaa0e: add r12, rsi
    r12 = t14;

    // 0x1423aaa11: mov r13, r12
    r13 = v5532;

    // 0x1423aaa1e: mov rsi, r15
    rsi = v5488;

    // 0x1423aaa21: xor rsi, rax
    rsi = v5542;

    // 0x1423aaa28: mov rdx, rsi
    rdx = v5553;

    // 0x1423aaa2f: mov r11, rsi
    r11 = v5553;

    // 0x1423aaa99: mov rsi, r15
    rsi = v5488;

    // 0x1423aaa9c: xor rsi, rax
    rsi = v5677;

    // 0x1423aaaa3: mov rdx, rsi
    rdx = v5699;

    // 0x1423aaaaa: mov r9, rsi
    r9 = v5699;

    // 0x1423aaae6: mov r9, r15
    r9 = v5488;

    // 0x1423aaae9: xor r9, rax
    r9 = v5780;

    // 0x1423aaaf0: mov rdx, r9
    rdx = v5791;

    // 0x1423aaaf7: mov r10, r9
    r10 = v5791;

    // 0x1423aab23: mov rax, rcx
    rax = v5861;

    // 0x1423aab29: mov r11, qword ptr [rbp - 0x70]
    r11 = v3095;

    // 0x1423aab35: mov r8, rdi
    r8 = v5475;

    // 0x1423aab42: mov r10, rcx
    r10 = v5886;

    // 0x1423aab45: mov rdi, rcx
    rdi = v5886;

    // 0x1423aab48: xor r10, r9
    r10 = v5890;

    // 0x1423aab4f: mov rdx, r10
    rdx = v5903;

    // 0x1423aab56: mov rsi, r10
    rsi = v5903;

    // 0x1423aab77: mov r15, rdi
    r15 = v5894;

    // 0x1423aab7a: xor r15, rax
    r15 = v5954;

    // 0x1423aab81: mov rdx, r15
    rdx = v5965;

    // 0x1423aab88: mov rbx, r15
    rbx = v5965;

    // 0x1423aabb1: mov r10, rdi
    r10 = v5894;

    // 0x1423aabbb: xor r10, rax
    r10 = v6027;

    // 0x1423aabc2: mov rdx, r10
    rdx = v6049;

    // 0x1423aabc9: mov r15, r10
    r15 = v6049;

    // 0x1423aac15: mov rbx, rdi
    rbx = v5894;

    // 0x1423aac18: xor rbx, rax
    rbx = v6149;

    // 0x1423aac1f: mov rdx, rbx
    rdx = v6160;

    // 0x1423aac26: mov r15, rbx
    r15 = v6160;

    // 0x1423aac6d: mov rbx, r8
    rbx = v5888;

    // 0x1423aac70: xor rbx, rsi
    rbx = v6261;

    // 0x1423aac77: mov rdx, rbx
    rdx = v6272;

    // 0x1423aac7e: mov r9, rbx
    r9 = v6272;

    // 0x1423aac96: mov rdx, r8
    rdx = v5888;

    // 0x1423aac99: xor rdx, rax
    rdx = v6305;

    // 0x1423aaca0: mov r10, rdx
    r10 = v6316;

    // 0x1423aaca7: mov r15, rdx
    r15 = v6316;

    // 0x1423aacd8: add r11, qword ptr [rbp - 0x88]
    r11 = v5039;

    // 0x1423aace9: mov rbx, r11
    rbx = v6392;

    // 0x1423aacec: xor rbx, r10
    rbx = v6400;

    // 0x1423aacf3: mov rdx, rbx
    rdx = v6411;

    // 0x1423aacfa: mov r15, rbx
    r15 = v6411;

    // 0x1423aad12: mov rdi, r11
    rdi = v6392;

    // 0x1423aad15: xor rdi, rax
    rdi = v6444;

    // 0x1423aad1c: mov rdx, rdi
    rdx = v6455;

    // 0x1423aad23: mov rsi, rdi
    rsi = v6455;

    // 0x1423aad2e: shr rsi, cl
    rsi = v6472;

    // 0x1423aad5d: mov rsi, r11
    rsi = v6392;

    // 0x1423aad60: xor rsi, rax
    rsi = v6531;

    // 0x1423aad67: mov rdx, rsi
    rdx = v6542;

    // 0x1423aad6e: mov rdi, rsi
    rdi = v6542;

    // 0x1423aada1: mov rsi, r8
    rsi = v5888;

    // 0x1423aada4: xor rsi, rax
    rsi = v6605;

    // 0x1423aadab: mov rdx, rsi
    rdx = v6616;

    // 0x1423aadb2: mov rdi, rsi
    rdi = v6616;

    // 0x1423aade5: mov rsi, r11
    rsi = v6392;

    // 0x1423aade8: xor rsi, rax
    rsi = v6679;

    // 0x1423aadef: mov rdx, rsi
    rdx = v6690;

    // 0x1423aadf6: mov rdi, rsi
    rdi = v6690;

    // 0x1423aae29: mov rcx, r8
    rcx = v5888;

    // 0x1423aae2c: xor rcx, rax
    rcx = v6755;

    // 0x1423aae33: mov rdx, rcx
    rdx = v6766;

    // 0x1423aae3a: mov rsi, rcx
    rsi = v6766;

    // 0x1423aae3d: mov rdi, rcx
    rdi = v6766;

    // 0x1423aae70: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5488;

    // 0x1423aae74: mov rax, rdi
    rax = v6835;

    // 0x1423aae77: xor rax, r8
    rax = v6833;

    // 0x1423aae7e: mov rdx, rax
    rdx = v6846;

    // 0x1423aae85: mov rsi, rax
    rsi = v6846;

    // 0x1423aae96: mov rbx, rsi
    rbx = v6879;

    // 0x1423aaea3: mov rsi, rdi
    rsi = v6835;

    // 0x1423aaea6: mov r9, rdi
    r9 = v6835;

    // 0x1423aaea9: xor rsi, rax
    rsi = v6888;

    // 0x1423aaeb0: mov rdx, rsi
    rdx = v6901;

    // 0x1423aaeb7: mov rdi, rsi
    rdi = v6901;

    // 0x1423aaec2: shr rdi, cl
    rdi = v6918;

    // 0x1423aaed3: mov r15, rbx
    r15 = v6934;

    // 0x1423aaef8: mov rsi, r9
    rsi = v6892;

    // 0x1423aaefb: mov rbx, r9
    rbx = v6892;

    // 0x1423aaefe: xor rsi, rax
    rsi = v6981;

    // 0x1423aaf05: mov rdx, rsi
    rdx = v6994;

    // 0x1423aaf0c: mov rdi, rsi
    rdi = v6994;

    // 0x1423aaf4d: mov rsi, rbx
    rsi = v6985;

    // 0x1423aaf50: xor rsi, rax
    rsi = v7079;

    // 0x1423aaf57: mov rdx, rsi
    rdx = v7090;

    // 0x1423aaf5e: mov rdi, rsi
    rdi = v7090;

    // 0x1423aaf8d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5382;

    // 0x1423aafbd: mov rdx, rcx
    rdx = v7159;

    // 0x1423aafd0: mov rsi, rax
    rsi = v7155;

    // 0x1423aafd3: sub rsi, rcx
    rsi = v7220;

    // 0x1423aaff4: or rax, rsi
    rax = v7244;

    // 0x1423ab001: mov r15, rax
    r15 = v7298;

    // 0x1423ab004: xor r15, r9
    r15 = v7305;

    // 0x1423ab00b: mov rdx, r15
    rdx = v7316;

    // 0x1423ab012: mov r8, r15
    r8 = v7316;

    // 0x1423ab02a: mov rdi, rax
    rdi = v7298;

    // 0x1423ab02d: xor rdi, rsi
    rdi = v7349;

    // 0x1423ab034: mov rdx, rdi
    rdx = v7360;

    // 0x1423ab03b: mov r13, rdi
    r13 = v7360;

    // 0x1423ab079: mov rdi, rax
    rdi = v7298;

    // 0x1423ab083: xor rdi, rsi
    rdi = v7447;

    // 0x1423ab08a: mov rdx, rdi
    rdx = v7469;

    // 0x1423ab091: mov r13, rdi
    r13 = v7469;

    // 0x1423ab0d2: mov rdi, rax
    rdi = v7298;

    // 0x1423ab0d5: xor rdi, rsi
    rdi = v7556;

    // 0x1423ab0dc: mov rdx, rdi
    rdx = v7567;

    // 0x1423ab0e3: mov r13, rdi
    r13 = v7567;

    // 0x1423ab12e: mov rdi, r11
    rdi = v6392;

    // 0x1423ab131: xor rdi, rsi
    rdi = v7666;

    // 0x1423ab138: mov rdx, rdi
    rdx = v7677;

    // 0x1423ab13f: mov r15, rdi
    r15 = v7677;

    // 0x1423ab15e: mov rdi, r11
    rdi = v6392;

    // 0x1423ab161: xor rdi, rsi
    rdi = v7721;

    // 0x1423ab168: mov rdx, rdi
    rdx = v7732;

    // 0x1423ab16f: mov r9, rdi
    r9 = v7732;

    // 0x1423ab19a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7183;

    // 0x1423ab1d0: mov rdi, r11
    rdi = v6392;

    // 0x1423ab1d3: xor rdi, rsi
    rdi = v7871;

    // 0x1423ab1da: mov rdx, rdi
    rdx = v7882;

    // 0x1423ab1e1: mov r13, rdi
    r13 = v7882;

    // 0x1423ab218: xor r11, rsi
    r11 = v7949;

    // 0x1423ab21f: mov rdx, r11
    rdx = v7958;

    // 0x1423ab226: mov rdi, r11
    rdi = v7958;

    // 0x1423ab271: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4939;

    // 0x1423ab275: mov rax, qword ptr [rbp - 0xe0]
    rax = v5632;

    // 0x1423ab27c: lea rcx, [rax + rdi]
    rcx = t15;

    // 0x1423ab280: imul rcx, rdx
    rcx = v8085;

    // 0x1423ab284: mov r11, qword ptr [rbp - 0x108]
    r11 = v5321;

    // 0x1423ab28b: add rax, r11
    rax = t16;

    // 0x1423ab28e: sub rax, rcx
    rax = t17;

    // 0x1423ab291: mov rsi, rax
    rsi = v8101;

    // 0x1423ab294: mov r13, qword ptr [rbp - 0x28]
    r13 = v3043;

    // 0x1423ab298: mov rax, qword ptr [rbp - 0xf0]
    rax = v5612;

    // 0x1423ab29f: add rax, r13
    rax = t18;

    // 0x1423ab2a2: add rax, rcx
    rax = t19;

    // 0x1423ab2a5: mov r9, qword ptr [rbp - 0x38]
    r9 = v2951;

    // 0x1423ab2a9: imul rsi, r9
    rsi = v8109;

    // 0x1423ab2ad: add rax, rsi
    rax = t20;

    // 0x1423ab2c8: mov rax, qword ptr [rbp - 0x18]
    rax = v2833;

    // 0x1423ab2dc: add rdi, rsi
    rdi = t21;

    // 0x1423ab2df: add rsi, r11
    rsi = t22;

    // 0x1423ab2e2: imul rdi, rdx
    rdi = v8170;

    // 0x1423ab2e6: sub rsi, rdi
    rsi = t23;

    // 0x1423ab2e9: add rcx, r13
    rcx = t24;

    // 0x1423ab2ec: add rcx, rdi
    rcx = t25;

    // 0x1423ab2ef: imul rsi, r9
    rsi = v8190;

    // 0x1423ab2f3: add rcx, rsi
    rcx = t26;

    // 0x1423ab300: mov rdi, r10
    rdi = v8147;

    // 0x1423ab303: or rdi, rsi
    rdi = v8226;

    // 0x1423ab306: add rsi, r10
    rsi = v8226;

    // 0x1423ab309: mov r9, rsi
    r9 = v8237;

    // 0x1423ab30f: mov rdi, r10
    rdi = v8147;

    // 0x1423ab33b: or r10, rsi
    r10 = v8296;

    // 0x1423ab35d: mov r8, rax
    r8 = v8151;

    // 0x1423ab363: mov rsi, r13
    rsi = v8111;

    // 0x1423ab36d: sub rsi, rdi
    rsi = t27;

    // 0x1423ab370: add rsi, rcx
    rsi = t28;

    // 0x1423ab37d: add r9, rsi
    r9 = t29;

    // 0x1423ab392: mov rdi, r10
    rdi = v8398;

    // 0x1423ab395: xor rdi, r15
    rdi = v8400;

    // 0x1423ab39c: mov rsi, rdi
    rsi = v8411;

    // 0x1423ab3a7: mov r14, rdi
    r14 = v8411;

    // 0x1423ab3c1: mov r11, r10
    r11 = v8398;

    // 0x1423ab3c4: xor r11, rdi
    r11 = v8466;

    // 0x1423ab3cb: mov rsi, r11
    rsi = v8477;

    // 0x1423ab3d2: mov rbx, r11
    rbx = v8477;

    // 0x1423ab3f7: mov r11, r10
    r11 = v8398;

    // 0x1423ab3fa: xor r11, rdi
    r11 = v8532;

    // 0x1423ab401: mov rsi, r11
    rsi = v8543;

    // 0x1423ab408: mov r15, r11
    r15 = v8543;

    // 0x1423ab446: xor r10, rdi
    r10 = v8616;

    // 0x1423ab44d: mov rsi, r10
    rsi = v8625;

    // 0x1423ab454: mov r11, r10
    r11 = v8625;

    // 0x1423ab461: or r14, r12
    r14 = v8582;

    // 0x1423ab47b: mov rax, qword ptr [rbp - 0x38]
    rax = v2951;

    // 0x1423ab47f: imul r9, rax
    r9 = v8390;

    // 0x1423ab483: or rcx, r14
    rcx = v8658;

    // 0x1423ab49f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4939;

    // 0x1423ab4a3: sub rsi, r10
    rsi = t30;

    // 0x1423ab4b0: add rcx, rsi
    rcx = t31;

    // 0x1423ab4b3: imul rcx, rdx
    rcx = v8732;

    // 0x1423ab4c7: sub rsi, rcx
    rsi = t32;

    // 0x1423ab4d4: add rdi, rsi
    rdi = t33;

    // 0x1423ab4d7: add r10, r13
    r10 = t34;

    // 0x1423ab4da: add r10, rcx
    r10 = t35;

    // 0x1423ab4dd: imul rdi, rax
    rdi = v8771;

    // 0x1423ab4e1: mov r9, rax
    r9 = v8692;

    // 0x1423ab4e4: add r10, rdi
    r10 = t36;

    // 0x1423ab4f4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3004;

    // 0x1423ab505: mov rsi, rcx
    rsi = v8830;

    // 0x1423ab515: imul rcx, rdx
    rcx = v8842;

    // 0x1423ab539: mov rdx, rax
    rdx = v8811;

    // 0x1423ab542: imul rsi, r9
    rsi = v8881;

    // 0x1423ab58e: imul rsi, r9
    rsi = v8958;

    // 0x1423ab5a6: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2805;

    // 0x1423ab5ad: mov r9, r11
    r9 = v9009;

    // 0x1423ab5b0: xor r9, rdi
    r9 = t37;

    // 0x1423ab5b3: imul r9, rdi
    r9 = t38;

    // 0x1423ab5b7: mov rsi, r9
    rsi = v9020;

    // 0x1423ab5ba: shr rsi, 0x3c
    rsi = t39;

    // 0x1423ab5be: mov rdx, r9
    rdx = v9020;

    // 0x1423ab5c8: shr rdx, cl
    rdx = t40;

    // 0x1423ab5cb: mov ecx, esi
    rcx = t41;

    // 0x1423ab5cd: shr rdx, cl
    rdx = t42;

    // 0x1423ab5d0: xor rdx, r9
    rdx = t43;

    // 0x1423ab5d3: imul rdx, rdi
    rdx = t44;

    // 0x1423ab5e1: mov r9, r11
    r9 = v9009;

    // 0x1423ab5e4: mov rbx, r11
    rbx = v9009;

    // 0x1423ab5e7: xor r9, rdi
    r9 = t45;

    // 0x1423ab5ea: imul r9, rdi
    r9 = t46;

    // 0x1423ab5ee: mov rsi, r9
    rsi = v9080;

    // 0x1423ab5f1: shr rsi, 0x3c
    rsi = t47;

    // 0x1423ab5f5: mov r11, r9
    r11 = v9080;

    // 0x1423ab5fb: shr r11, cl
    r11 = t48;

    // 0x1423ab5fe: mov ecx, esi
    rcx = t49;

    // 0x1423ab600: shr r11, cl
    r11 = t50;

    // 0x1423ab603: xor r11, r9
    r11 = t51;

    // 0x1423ab606: imul r11, rdi
    r11 = t52;

    // 0x1423ab60a: xor r11, rdx
    r11 = t53;

    // 0x1423ab617: add rdi, r11
    rdi = t54;

    // 0x1423ab624: mov r11, rbx
    r11 = v9071;

    // 0x1423ab627: mov r14, rbx
    r14 = v9071;

    // 0x1423ab62a: xor r11, r9
    r11 = t55;

    // 0x1423ab62d: imul r11, r9
    r11 = t56;

    // 0x1423ab631: mov rsi, r11
    rsi = v9155;

    // 0x1423ab634: shr rsi, 0x3c
    rsi = t57;

    // 0x1423ab638: mov rbx, r11
    rbx = v9155;

    // 0x1423ab63e: shr rbx, cl
    rbx = t58;

    // 0x1423ab641: mov ecx, esi
    rcx = t59;

    // 0x1423ab643: shr rbx, cl
    rbx = t60;

    // 0x1423ab646: xor rbx, r11
    rbx = t61;

    // 0x1423ab649: imul rbx, r9
    rbx = t62;

    // 0x1423ab64d: xor rbx, rdx
    rbx = t63;

    // 0x1423ab65a: xor rax, rbx
    rax = t64;

    // 0x1423ab66e: mov r11, r14
    r11 = v9146;

    // 0x1423ab671: xor r11, r9
    r11 = t65;

    // 0x1423ab674: imul r11, r9
    r11 = t66;

    // 0x1423ab678: mov rsi, r11
    rsi = v9238;

    // 0x1423ab67b: shr rsi, 0x3c
    rsi = t67;

    // 0x1423ab67f: mov rbx, r11
    rbx = v9238;

    // 0x1423ab685: shr rbx, cl
    rbx = t68;

    // 0x1423ab688: mov ecx, esi
    rcx = t69;

    // 0x1423ab68a: shr rbx, cl
    rbx = t70;

    // 0x1423ab68d: xor rbx, r11
    rbx = t71;

    // 0x1423ab690: imul rbx, r9
    rbx = t72;

    // 0x1423ab694: xor rbx, rdx
    rbx = t73;

    // 0x1423ab6a1: xor rcx, rbx
    rcx = t74;

    // 0x1423ab6ad: or rcx, rax
    rcx = t75;

    // 0x1423ab6b0: sete bl
    rbx = t76;

    // 0x1423ab6bd: mov r11, r14
    r11 = v9146;

    // 0x1423ab6c0: xor r11, r9
    r11 = t77;

    // 0x1423ab6c3: imul r11, r9
    r11 = t78;

    // 0x1423ab6c7: mov rsi, r11
    rsi = v9337;

    // 0x1423ab6ca: shr rsi, 0x3c
    rsi = t79;

    // 0x1423ab6ce: mov r14, r11
    r14 = v9337;

    // 0x1423ab6d4: shr r14, cl
    r14 = t80;

    // 0x1423ab6d7: mov ecx, esi
    rcx = t81;

    // 0x1423ab6d9: shr r14, cl
    r14 = t82;

    // 0x1423ab6dc: xor r14, r11
    r14 = t83;

    // 0x1423ab6df: imul r14, r9
    r14 = t84;

    // 0x1423ab6e3: xor r14, rdx
    r14 = t85;

    // 0x1423ab6f0: xor rax, r14
    rax = t86;

    // 0x1423ab6ff: sete al
    rax = t87;

    // 0x1423ab702: and eax, ebx
    rax = t88;

    // 0x1423ab704: imul rax, rdi
    rax = t89;

    // 0x1423ab716: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5894;

    // 0x1423ab71d: mov r9, r14
    r9 = v9438;

    // 0x1423ab720: xor r9, rdi
    r9 = v9436;

    // 0x1423ab727: mov rsi, r9
    rsi = v9449;

    // 0x1423ab72e: mov rdx, r9
    rdx = v9449;

    // 0x1423ab749: mov rbx, r14
    rbx = v9438;

    // 0x1423ab74c: xor rbx, r11
    rbx = v9489;

    // 0x1423ab753: mov rsi, rbx
    rsi = v9500;

    // 0x1423ab75a: mov r9, rbx
    r9 = v9500;

    // 0x1423ab780: mov r11, r14
    r11 = v9438;

    // 0x1423ab783: xor r11, rdi
    r11 = v9555;

    // 0x1423ab78a: mov rsi, r11
    rsi = v9566;

    // 0x1423ab791: mov rbx, r11
    rbx = v9566;

    // 0x1423ab7d6: mov r11, r14
    r11 = v9438;

    // 0x1423ab7d9: xor r11, r9
    r11 = v9651;

    // 0x1423ab7e0: mov rsi, r11
    rsi = v9662;

    // 0x1423ab7e7: mov rbx, r11
    rbx = v9662;

    // 0x1423ab7f2: shr rbx, cl
    rbx = v9679;

    // 0x1423ab816: mov r12, rcx
    r12 = v9727;

    // 0x1423ab827: mov r11, r14
    r11 = v9438;

    // 0x1423ab82a: xor r11, r9
    r11 = v9747;

    // 0x1423ab831: mov rsi, r11
    rsi = v9758;

    // 0x1423ab838: mov rdi, r11
    rdi = v9758;

    // 0x1423ab850: mov r15, qword ptr [rbp - 0x50]
    r15 = v3905;

    // 0x1423ab854: add r15, qword ptr [rbp - 0x88]
    r15 = v5039;

    // 0x1423ab865: mov rbx, r15
    rbx = v9811;

    // 0x1423ab868: xor rbx, r9
    rbx = v9819;

    // 0x1423ab86f: mov rsi, rbx
    rsi = v9830;

    // 0x1423ab876: mov rdx, rbx
    rdx = v9830;

    // 0x1423ab891: mov r13, rcx
    r13 = v9865;

    // 0x1423ab8a5: mov r11, r15
    r11 = v9811;

    // 0x1423ab8a8: xor r11, rdi
    r11 = v9886;

    // 0x1423ab8af: mov rsi, r11
    rsi = v9897;

    // 0x1423ab8b6: mov r14, r11
    r14 = v9897;

    // 0x1423ab8d2: sub r13, rax
    r13 = t90;

    // 0x1423ab901: mov r11, r15
    r11 = v9811;

    // 0x1423ab904: xor r11, r9
    r11 = v10005;

    // 0x1423ab90b: mov rsi, r11
    rsi = v10016;

    // 0x1423ab912: mov r14, r11
    r14 = v10016;

    // 0x1423ab94a: mov r11, r15
    r11 = v9811;

    // 0x1423ab94d: xor r11, r9
    r11 = v10090;

    // 0x1423ab954: mov rsi, r11
    rsi = v10101;

    // 0x1423ab95b: mov r14, r11
    r14 = v10101;

    // 0x1423ab9c8: mov rcx, r15
    rcx = v9811;

    // 0x1423ab9cb: xor rcx, rdi
    rcx = v10247;

    // 0x1423ab9d2: mov rsi, rcx
    rsi = v10258;

    // 0x1423ab9d9: mov r10, rcx
    r10 = v10258;

    // 0x1423ab9dc: mov r9, rcx
    r9 = v10258;

    // 0x1423ab9f7: mov r12, qword ptr [rbp - 0x70]
    r12 = v3095;

    // 0x1423ab9fb: mov r11, r12
    r11 = v10302;

    // 0x1423ab9fe: xor r11, r9
    r11 = v10300;

    // 0x1423aba05: mov rsi, r11
    rsi = v10313;

    // 0x1423aba0c: mov rbx, r11
    rbx = v10313;

    // 0x1423aba21: mov r11, rbx
    r11 = v10353;

    // 0x1423aba2e: mov rax, qword ptr [rbp - 0xc8]
    rax = v7298;

    // 0x1423aba35: xor rax, r9
    rax = v10359;

    // 0x1423aba3c: mov rsi, rax
    rsi = v10370;

    // 0x1423aba43: mov r14, rax
    r14 = v10370;

    // 0x1423aba66: mov rax, qword ptr [rbp - 0x18]
    rax = v2833;

    // 0x1423aba87: mov rax, qword ptr [rbp - 0x50]
    rax = v9960;

    // 0x1423aba8b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9421;

    // 0x1423aba8f: lea rbx, [rcx + rax]
    rbx = v10478;

    // 0x1423aba93: sub r10, rbx
    r10 = t91;

    // 0x1423abaa0: mov r9, qword ptr [rbp - 0x68]
    r9 = v5488;

    // 0x1423abaa4: xor r9, rax
    r9 = v10490;

    // 0x1423abaab: mov rdi, r9
    rdi = v10501;

    // 0x1423abab2: mov rdx, r9
    rdx = v10501;

    // 0x1423abaca: add r15, r10
    r15 = t92;

    // 0x1423abadf: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7183;

    // 0x1423abaf9: mov r10, r9
    r10 = v10588;

    // 0x1423abb03: add r15, r14
    r15 = t93;

    // 0x1423abb0d: sub rdx, rbx
    rdx = t94;

    // 0x1423abb10: add rdx, r14
    rdx = t95;

    // 0x1423abb13: mov rcx, r15
    rcx = v10608;

    // 0x1423abb22: lea r15, [rbx + rcx]
    r15 = v10480;

    // 0x1423abb26: sub r11, r15
    r11 = t96;

    // 0x1423abb33: add r11, rax
    r11 = t97;

    // 0x1423abb3a: sub rdx, rcx
    rdx = v10643;

    // 0x1423abb3d: sub rdx, r11
    rdx = v10692;

    // 0x1423abb40: mov r14, r11
    r14 = v10688;

    // 0x1423abb54: add r11, rdx
    r11 = t98;

    // 0x1423abb61: xor r12, rax
    r12 = v10731;

    // 0x1423abb68: mov rdi, r12
    rdi = v10740;

    // 0x1423abb6f: mov r9, r12
    r9 = v10740;

    // 0x1423abb96: neg r15
    r15 = t99;

    // 0x1423abb99: sub r15, r14
    r15 = v10806;

    // 0x1423abb9c: sub r15, r11
    r15 = v10814;

    // 0x1423abbac: mov r10, r9
    r10 = v10784;

    // 0x1423abbb6: add rax, r15
    rax = t100;

    // 0x1423abbbe: mov r12, rax
    r12 = v10861;

    // 0x1423abbdf: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5894;

    // 0x1423abbe6: xor rcx, r9
    rcx = v10895;

    // 0x1423abbed: mov rdi, rcx
    rdi = v10906;

    // 0x1423abbf4: mov r14, rcx
    r14 = v10906;

    // 0x1423abbf7: mov r11, rcx
    r11 = v10906;

    // 0x1423abc0f: mov rdx, qword ptr [rbp - 0x160]
    rdx = v8911;

    // 0x1423abc16: mov rdi, qword ptr [rbp - 0x158]
    rdi = v8988;

    // 0x1423abc21: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6136;

    // 0x1423abc43: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5488;

    // 0x1423abc47: xor rcx, rax
    rcx = v10996;

    // 0x1423abc4e: mov rdi, rcx
    rdi = v11007;

    // 0x1423abc55: mov r9, rcx
    r9 = v11007;

    // 0x1423abc58: mov r11, rcx
    r11 = v11007;

    // 0x1423abc90: sub r15, r12
    r15 = v10822;

    // 0x1423abc93: add rdi, r15
    rdi = t101;

    // 0x1423abc9a: sub r15, rdi
    r15 = v11095;

    // 0x1423abcab: add rsi, r15
    rsi = t102;

    // 0x1423abcb6: sub r15, rsi
    r15 = v11115;

    // 0x1423abcc3: add r12, r15
    r12 = t103;

    // 0x1423abcd0: mov r13, qword ptr [rbp - 0x128]
    r13 = v2978;

    // 0x1423abcd7: mov r11, r13
    r11 = v11159;

    // 0x1423abcda: xor r11, r9
    r11 = t104;

    // 0x1423abcdd: imul r11, r9
    r11 = t105;

    // 0x1423abce1: mov rax, r11
    rax = v11170;

    // 0x1423abce4: shr rax, 0x3c
    rax = t106;

    // 0x1423abce8: mov r15, r11
    r15 = v11170;

    // 0x1423abcf2: shr r15, cl
    r15 = t107;

    // 0x1423abcf5: mov ecx, eax
    rcx = t108;

    // 0x1423abcf7: shr r15, cl
    r15 = t109;

    // 0x1423abcfa: xor r15, r11
    r15 = t110;

    // 0x1423abd07: mov rax, r13
    rax = v11159;

    // 0x1423abd0a: xor rax, r11
    rax = t111;

    // 0x1423abd0d: imul rax, r11
    rax = t112;

    // 0x1423abd11: mov rdx, rax
    rdx = v11224;

    // 0x1423abd14: shr rdx, 0x3c
    rdx = t113;

    // 0x1423abd18: mov r14, rax
    r14 = v11224;

    // 0x1423abd1e: shr r14, cl
    r14 = t114;

    // 0x1423abd21: mov ecx, edx
    rcx = t115;

    // 0x1423abd23: shr r14, cl
    r14 = t116;

    // 0x1423abd26: imul r15, r9
    r15 = t117;

    // 0x1423abd2a: xor r14, rax
    r14 = t118;

    // 0x1423abd2d: imul r14, r11
    r14 = t119;

    // 0x1423abd31: mov r8, qword ptr [rbp - 0x38]
    r8 = v2951;

    // 0x1423abd45: imul r12, rax
    r12 = v11149;

    // 0x1423abd49: xor r15, r14
    r15 = t120;

    // 0x1423abd5b: sete dl
    rdx = t121;

    // 0x1423abd6e: mov r9, r13
    r9 = v11159;

    // 0x1423abd71: xor r9, r15
    r9 = t122;

    // 0x1423abd74: imul r9, r15
    r9 = t123;

    // 0x1423abd78: mov rax, r9
    rax = v11345;

    // 0x1423abd7b: shr rax, 0x3c
    rax = t124;

    // 0x1423abd7f: mov r11, r9
    r11 = v11345;

    // 0x1423abd85: shr r11, cl
    r11 = t125;

    // 0x1423abd88: mov ecx, eax
    rcx = t126;

    // 0x1423abd8a: shr r11, cl
    r11 = t127;

    // 0x1423abd8d: xor r11, r9
    r11 = t128;

    // 0x1423abd90: imul r11, r15
    r11 = t129;

    // 0x1423abd94: mov r15d, edx
    r15 = t130;

    // 0x1423abd97: and r15d, r8d
    r15 = t131;

    // 0x1423abd9a: xor r11, r14
    r11 = t132;

    // 0x1423abdac: sete cl
    rcx = t133;

    // 0x1423abdaf: mov r8d, ecx
    r8 = t134;

    // 0x1423abdc2: mov r9, r13
    r9 = v11159;

    // 0x1423abdc5: xor r9, rdx
    r9 = t135;

    // 0x1423abdc8: imul r9, rdx
    r9 = t136;

    // 0x1423abdcc: mov rax, r9
    rax = v11448;

    // 0x1423abdcf: shr rax, 0x3c
    rax = t137;

    // 0x1423abdd3: mov r11, r9
    r11 = v11448;

    // 0x1423abdd9: shr r11, cl
    r11 = t138;

    // 0x1423abddc: mov ecx, eax
    rcx = t139;

    // 0x1423abdde: shr r11, cl
    r11 = t140;

    // 0x1423abde1: xor r11, r9
    r11 = t141;

    // 0x1423abde4: imul r11, rdx
    r11 = t142;

    // 0x1423abde8: xor r11, r14
    r11 = t143;

    // 0x1423abdfd: sete cl
    rcx = t144;

    // 0x1423abe06: mov eax, r8d
    rax = t134;

    // 0x1423abe09: and eax, ecx
    rax = t145;

    // 0x1423abe0b: and eax, r15d
    rax = t146;

    // 0x1423abe0e: mov r11, rax
    r11 = v11532;

    // 0x1423abe22: xor r13, rdx
    r13 = t147;

    // 0x1423abe25: imul r13, rdx
    r13 = t148;

    // 0x1423abe29: mov rax, r13
    rax = v11561;

    // 0x1423abe2c: shr rax, 0x3c
    rax = t149;

    // 0x1423abe30: mov r8, r13
    r8 = v11561;

    // 0x1423abe36: shr r8, cl
    r8 = t150;

    // 0x1423abe39: mov ecx, eax
    rcx = t151;

    // 0x1423abe3b: shr r8, cl
    r8 = t152;

    // 0x1423abe3e: xor r8, r13
    r8 = t153;

    // 0x1423abe41: imul r8, rdx
    r8 = t154;

    // 0x1423abe45: xor r8, r14
    r8 = t155;

    // 0x1423abe4f: mov rax, r8
    rax = v11606;

    // 0x1423abe52: sub rax, qword ptr [rbp - 0x48]
    rax = t156;

    // 0x1423abe56: sub rax, qword ptr [rbp - 0x50]
    rax = v11626;

    // 0x1423abe5a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10653;

    // 0x1423abe61: sub rax, rdx
    rax = v11634;

    // 0x1423abe64: mov r8, qword ptr [rbp - 0xd8]
    r8 = v10688;

    // 0x1423abe6b: sub rax, r8
    rax = v11644;

    // 0x1423abe6e: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10791;

    // 0x1423abe75: sub rax, r9
    rax = v11654;

    // 0x1423abe78: mov r10, qword ptr [rbp - 0xc8]
    r10 = v10861;

    // 0x1423abe7f: sub rax, r10
    rax = v11664;

    // 0x1423abe82: sub rax, rdi
    rax = v11674;

    // 0x1423abe85: sub rax, rsi
    rax = v11682;

    // 0x1423abe88: sub rax, r12
    rax = t157;

    // 0x1423abe95: add rcx, rax
    rcx = t158;

    // 0x1423abe98: add rbx, qword ptr [rbp - 0x150]
    rbx = t159;

    // 0x1423abe9f: add rbx, rdx
    rbx = v11716;

    // 0x1423abea2: add rbx, r8
    rbx = v11724;

    // 0x1423abea5: add rbx, r9
    rbx = v11732;

    // 0x1423abea8: add rbx, r10
    rbx = v11740;

    // 0x1423abeab: add rbx, rdi
    rbx = v11748;

    // 0x1423abeae: add rbx, rsi
    rbx = v11756;

    // 0x1423abeb1: add rbx, r12
    rbx = t160;

    // 0x1423abebe: add rax, rbx
    rax = t161;

    // 0x1423abec1: imul rcx, r11
    rcx = t162;

    // 0x1423abec5: add rax, rcx
    rax = t163;

    // 0x1423abedf: mov rax, qword ptr [rbp - 0x168]
    rax = v9391;

    // 0x1423abee6: or rax, qword ptr [rbp - 0x170]
    rax = t164;

    // 0x1423abeed: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2805;

    // 0x1423abef4: sub r12, rdx
    r12 = t165;

    // 0x1423abef9: or rax, qword ptr [rbp - 0x178]
    rax = t166;

    // 0x1423abf00: setne dil
    rdi = t167;

    // 0x1423abf0e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2833;

    // 0x1423abf22: mov rax, rdi
    rax = v11854;

    // 0x1423abf25: or rax, qword ptr [rbp - 0x60]
    rax = v11877;

    // 0x1423abf29: mov r10, rax
    r10 = v11879;

    // 0x1423abf2c: mov rdi, rax
    rdi = v11879;

    // 0x1423abf33: imul r10, r12
    r10 = t168;

    // 0x1423abf44: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3043;

    // 0x1423abf48: add rax, rcx
    rax = t169;

    // 0x1423abf4f: lea r8, [r10 + rdx]
    r8 = t170;

    // 0x1423abf57: sub rcx, r8
    rcx = t171;

    // 0x1423abf5a: add rsi, rcx
    rsi = t172;

    // 0x1423abf67: imul r11, rdi
    r11 = t173;

    // 0x1423abf75: add rcx, r11
    rcx = t174;

    // 0x1423abf78: mov r8, qword ptr [rbp - 0x20]
    r8 = v10229;

    // 0x1423abf88: add r10, r8
    r10 = v11901;

    // 0x1423abf8b: sub r12, r10
    r12 = t175;

    // 0x1423abf93: sub rsi, r8
    rsi = v11956;

    // 0x1423abf96: sub rsi, r12
    rsi = v12021;

    // 0x1423abf99: neg r10
    r10 = t176;

    // 0x1423abf9c: mov r14, rsi
    r14 = v12029;

    // 0x1423abfa7: mov rcx, r9
    rcx = v11813;

    // 0x1423abfaa: imul rcx, rdx
    rcx = t177;

    // 0x1423abfae: mov r9, r10
    r9 = v12037;

    // 0x1423abfb1: sub r9, r12
    r9 = v12057;

    // 0x1423abfb4: sub r9, r14
    r9 = v12059;

    // 0x1423abfb7: add rcx, r9
    rcx = t178;

    // 0x1423abfba: mov rdi, rcx
    rdi = v12075;

    // 0x1423abfbd: mov r15, qword ptr [rbp - 0x80]
    r15 = v3811;

    // 0x1423abfc5: sub rsi, r14
    rsi = v12029;

    // 0x1423abfc8: sub rsi, rdi
    rsi = v12091;

    // 0x1423abfcb: sub r10, rdx
    r10 = t179;

    // 0x1423abfdc: add r10, r13
    r10 = t180;

    // 0x1423abfe8: sub rcx, r13
    rcx = v12075;

    // 0x1423abfeb: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5936;

    // 0x1423abff6: sub r10, r12
    r10 = v12124;

    // 0x1423abff9: sub r10, r14
    r10 = v12152;

    // 0x1423abffc: sub r10, rdi
    r10 = v12160;

    // 0x1423abfff: sub r10, rsi
    r10 = v12168;

    // 0x1423ac002: sub r10, rcx
    r10 = v12176;

    // 0x1423ac00f: add rax, r10
    rax = t181;

    // 0x1423ac012: sub r9, rdi
    r9 = v12067;

    // 0x1423ac015: sub r9, rsi
    r9 = v12202;

    // 0x1423ac018: add r8, qword ptr [rbp - 0x50]
    r8 = v11935;

    // 0x1423ac01c: add r8, r12
    r8 = v12218;

    // 0x1423ac01f: add r8, r14
    r8 = v12226;

    // 0x1423ac022: add r8, r13
    r8 = v12234;

    // 0x1423ac025: sub r9, rcx
    r9 = v12210;

    // 0x1423ac028: add r8, rcx
    r8 = v12242;

    // 0x1423ac02b: mov rdi, qword ptr [rbp - 0x100]
    rdi = v11284;

    // 0x1423ac032: imul rax, rdi
    rax = v12194;

    // 0x1423ac036: sub r9, rax
    r9 = t182;

    // 0x1423ac039: add r8, rax
    r8 = t183;

    // 0x1423ac03c: mov r14, qword ptr [rbp - 0xf8]
    r14 = v11532;

    // 0x1423ac043: imul r9, r14
    r9 = t184;

    // 0x1423ac047: add r8, r9
    r8 = t185;

    // 0x1423ac04a: mov rbx, qword ptr [rbp - 0x140]
    rbx = v2673;

    // 0x1423ac051: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11794;

    // 0x1423ac05c: mov al, byte ptr [rbp - 0xa]
    rax = t186;

    // 0x1423ac05f: or al, byte ptr [rbp - 0xc]
    rax = t186;

    // 0x1423ac062: or al, byte ptr [rbp - 0xb]
    rax = t186;

    // 0x1423ac065: or al, byte ptr [rbp - 6]
    rax = t186;

    // 0x1423ac077: mov ecx, eax
    rcx = t187;

    // 0x1423ac09d: mov r10, r15
    r10 = v12085;

    // 0x1423ac0aa: mov rcx, qword ptr [rbp - 0x180]
    rcx = v2818;

    // 0x1423ac0b1: mov r9, qword ptr [rbp - 0x70]
    r9 = v11916;

    // 0x1423ac0b5: sub rcx, r9
    rcx = t188;

    // 0x1423ac0c2: add rcx, rax
    rcx = t189;

    // 0x1423ac0c5: mov r13, rdx
    r13 = v12146;

    // 0x1423ac0cb: mov rax, r12
    rax = v12465;

    // 0x1423ac0ce: imul rax, rcx
    rax = v12455;

    // 0x1423ac0dc: mov r8, qword ptr [rbp - 0x18]
    r8 = v2833;

    // 0x1423ac0e3: sub rdx, r9
    rdx = t190;

    // 0x1423ac0e6: sub rdx, rax
    rdx = t191;

    // 0x1423ac0f3: add rsi, rdx
    rsi = t192;

    // 0x1423ac0f6: imul rsi, rdi
    rsi = v12507;

    // 0x1423ac0fa: mov rdx, rdi
    rdx = v12266;

    // 0x1423ac0fd: sub rcx, rax
    rcx = t193;

    // 0x1423ac100: sub rcx, rsi
    rcx = t194;

    // 0x1423ac10d: add r15, r9
    r15 = t195;

    // 0x1423ac110: add rax, r15
    rax = t196;

    // 0x1423ac113: add rax, rsi
    rax = t197;

    // 0x1423ac116: imul rcx, r14
    rcx = t198;

    // 0x1423ac11a: add rax, rcx
    rax = t199;

    // 0x1423ac121: sub r11, qword ptr [rbp - 0x28]
    r11 = v11966;

    // 0x1423ac12f: lea rax, [r11 + rbx]
    rax = t200;

    // 0x1423ac13f: sub r11, rax
    r11 = v12586;

    // 0x1423ac14c: lea rcx, [r11 + r9]
    rcx = t201;

    // 0x1423ac15c: sub r11, rcx
    r11 = v12613;

    // 0x1423ac15f: lea rcx, [r11 + rbx]
    rcx = t202;

    // 0x1423ac16e: sub r11, rcx
    r11 = v12640;

    // 0x1423ac171: add r9, r11
    r9 = t203;

    // 0x1423ac193: mov r10, qword ptr [rbp - 0x48]
    r10 = v11879;

    // 0x1423ac197: mov rsi, qword ptr [rbp - 0x188]
    rsi = v2991;

    // 0x1423ac19e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10171;

    // 0x1423ac1a5: sub rsi, r8
    rsi = v12723;

    // 0x1423ac1a8: imul r10, rbx
    r10 = t204;

    // 0x1423ac1ac: sub r11, r9
    r11 = v12665;

    // 0x1423ac1af: add rbx, r11
    rbx = t205;

    // 0x1423ac1b6: sub r11, rbx
    r11 = v12739;

    // 0x1423ac1c3: add r13, r11
    r13 = t206;

    // 0x1423ac1c6: imul r13, rdx
    r13 = v12769;

    // 0x1423ac1ca: or rdx, r14
    rdx = t207;

    // 0x1423ac1cd: or rdx, r12
    rdx = t208;

    // 0x1423ac1d9: or rcx, r14
    rcx = v12288;

    // 0x1423ac1dc: imul rcx, rsi
    rcx = t209;

    // 0x1423ac1e0: add rcx, r8
    rcx = v12818;

    // 0x1423ac1e3: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2673;

    // 0x1423ac1f1: mov rax, qword ptr [rbp - 0x190]
    rax = v3030;

    // 0x1423ac1f8: sub rax, rdi
    rax = t210;

    // 0x1423ac205: add rcx, rax
    rcx = t211;

    // 0x1423ac215: imul rcx, rdx
    rcx = t212;

    // 0x1423ac219: add rax, rcx
    rax = t213;

    // 0x1423ac21c: mov rcx, rsi
    rcx = v12830;

    // 0x1423ac226: mov rax, qword ptr [rbp - 0x130]
    rax = v2831;

    // 0x1423ac22d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8326;

    // 0x1423ac234: sub rax, rsi
    rax = v12898;

    // 0x1423ac23b: add rax, rsi
    rax = v12900;

    // 0x1423ac245: mov rax, qword ptr [rbp - 0x198]
    rax = v3056;

    // 0x1423ac24c: sub rax, qword ptr [rbp - 0x70]
    rax = t214;

    // 0x1423ac25a: add rax, rsi
    rax = t215;

    // 0x1423ac25d: imul rax, rdx
    rax = t216;

    // 0x1423ac261: add rax, r15
    rax = t217;

    // 0x1423ac26b: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3069;

    // 0x1423ac272: sub rax, r8
    rax = v12976;

    // 0x1423ac275: imul rax, rdx
    rax = t218;

    // 0x1423ac279: add rax, r8
    rax = v12986;

    // 0x1423ac283: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3082;

    // 0x1423ac28a: sub rax, r8
    rax = v13009;

    // 0x1423ac28d: or r12d, r14d
    r12 = t146;

    // 0x1423ac290: imul r12, rax
    r12 = t219;

    // 0x1423ac294: add r12, r8
    r12 = v13026;

    // 0x1423ac29e: mov r12, rcx
    r12 = v12885;

    // 0x1423ac2ab: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2792;

    // 0x1423ac2b5: add rax, qword ptr [rbp - 0x128]
    rax = t220;

    // 0x1423ac2bc: mov ecx, dword ptr [rbp - 0x110]
    rcx = t221;

    // 0x1423ac2c2: and ecx, dword ptr [rbp - 0x38]
    rcx = t222;

    // 0x1423ac2c5: mov esi, dword ptr [rbp - 0x120]
    rsi = t223;

    // 0x1423ac2cb: and esi, dword ptr [rbp - 0x118]
    rsi = t224;

    // 0x1423ac2d1: and esi, ecx
    rsi = t225;

    // 0x1423ac2d3: lea ecx, [rax - 0x267df05b]
    rcx = t226;

    // 0x1423ac2d9: imul ecx, esi
    rcx = t227;

    // 0x1423ac2dc: add ecx, 0x267df05b
    rcx = t228;

    // 0x1423ac2ea: shr rax, 0x20
    rax = t229;

    // 0x1423ac2ee: add eax, 0x69f2646e
    rax = t230;

    // 0x1423ac2f3: imul eax, esi
    rax = t231;

    // 0x1423ac2f6: add eax, 0x960d9b92
    rax = t232;

    // 0x1423ac321: mov rax, qword ptr [rbp - 0xf0]
    rax = v9865;

    // 0x1423ac32d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10616;

    // 0x1423ac331: sub rcx, rax
    rcx = v13188;

    // 0x1423ac346: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10784;

    // 0x1423ac34d: sub rsi, rax
    rsi = v13212;

    // 0x1423ac350: sub rsi, rcx
    rsi = v13214;

    // 0x1423ac365: mov r8, qword ptr [rbp - 0xa0]
    r8 = v11076;

    // 0x1423ac36c: sub r8, rax
    r8 = v13244;

    // 0x1423ac36f: sub r8, rcx
    r8 = v13246;

    // 0x1423ac372: sub r8, rsi
    r8 = v13254;

    // 0x1423ac38a: add rax, rdx
    rax = v13053;

    // 0x1423ac38d: add rax, rcx
    rax = v13284;

    // 0x1423ac390: add rax, rsi
    rax = v13292;

    // 0x1423ac393: mov rcx, rax
    rcx = v13300;

    // 0x1423ac3a3: add rax, r8
    rax = v13312;

    // 0x1423ac3ae: sub r11, r13
    r11 = t233;

    // 0x1423ac3bb: add rax, r11
    rax = t234;

    // 0x1423ac3be: imul rax, r14
    rax = t235;

    // 0x1423ac3c2: add r10, qword ptr [rbp - 0x148]
    r10 = t236;

    // 0x1423ac3c9: add r10, qword ptr [rbp - 0x28]
    r10 = v13361;

    // 0x1423ac3cd: add r10, qword ptr [rbp - 0xb0]
    r10 = v13369;

    // 0x1423ac3d4: add r10, qword ptr [rbp - 0x20]
    r10 = v13377;

    // 0x1423ac3d8: add r10, qword ptr [rbp - 0xa8]
    r10 = v13385;

    // 0x1423ac3df: add r10, qword ptr [rbp - 0x78]
    r10 = v13393;

    // 0x1423ac3e3: add r10, rbx
    r10 = v13401;

    // 0x1423ac3e6: add r10, r13
    r10 = t237;

    // 0x1423ac3e9: add r10, rax
    r10 = t238;

    // 0x1423ac3f6: add rax, r10
    rax = t239;

    // 0x1423ac3f9: add rax, qword ptr [rbp - 0x68]
    rax = t240;

    // 0x1423ac404: pop rbp
    rbp = v2057;

    // 0x14040da70: mov rsp, r12
    rsp = v13049;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12294;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12567;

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
    rsi = v12822;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12877;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12914;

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
    rbx = v12957;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12990;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13030;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14015fc02: mov rbx, r8
    rbx = v13483;

    // 0x14015fc05: mov rsi, rdx
    rsi = v13533;

    // 0x14015fc08: mov rdi, rcx
    rdi = v13477;

    // 0x14015fc15: imul rdx, rax
    rdx = t241;

    // 0x14015fc19: mov r12, rdx
    r12 = v13655;

    // 0x14015fc1c: shr r12, 0x20
    r12 = t242;

    // 0x14015fc20: mov rcx, rdx
    rcx = v13655;

    // 0x14015fc23: shr rcx, 0x3c
    rcx = t243;

    // 0x14015fc27: shr r12, cl
    r12 = t244;

    // 0x14015fc34: xor r12, rdx
    r12 = t245;

    // 0x14015fc37: imul r12, rax
    r12 = t246;

    // 0x14015fc3b: xor r12, rsi
    r12 = t247;

    // 0x14015fc48: imul rax, r12
    rax = t248;

    // 0x14015fc56: xor r15, rsi
    r15 = t249;

    // 0x14015fc59: xor r15, rax
    r15 = t250;

    // 0x14015fc66: imul rax, r12
    rax = t251;

    // 0x14015fc74: xor rdx, rax
    rdx = t252;

    // 0x14015fc77: imul r13, r12
    r13 = t253;

    // 0x14015fc82: sub rax, r13
    rax = t254;

    // 0x14015fc85: mov rcx, r15
    rcx = v13719;

    // 0x14015fc88: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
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
    *(uint8_t*)0x7fff001fee77 = t262;
    *(uint8_t*)0x7fff001fee76 = t263;
    *(uint8_t*)0x7fff001fee75 = t264;
    *(uint8_t*)0x7fff001fee74 = t265;
    *(uint8_t*)0x7fff001fee73 = t266;
    *(uint8_t*)0x7fff001fee72 = t267;
    *(uint8_t*)0x7fff001fee71 = t268;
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
    *(uint8_t*)0x7fff001fee97 = t269;
    *(uint8_t*)0x7fff001fee96 = t270;
    *(uint8_t*)0x7fff001fee95 = t271;
    *(uint8_t*)0x7fff001fee94 = t272;
    *(uint8_t*)0x7fff001fee93 = t273;
    *(uint8_t*)0x7fff001fee92 = t274;
    *(uint8_t*)0x7fff001fee91 = t275;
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
    *(uint8_t*)0x7fff001feecf = t276;
    *(uint8_t*)0x7fff001feece = t277;
    *(uint8_t*)0x7fff001feecd = t278;
    *(uint8_t*)0x7fff001feecc = t279;
    *(uint8_t*)0x7fff001feecb = t280;
    *(uint8_t*)0x7fff001feeca = t281;
    *(uint8_t*)0x7fff001feec9 = t282;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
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
    *(uint8_t*)0x7fff001fef2f = t290;
    *(uint8_t*)0x7fff001fef2e = t291;
    *(uint8_t*)0x7fff001fef2d = t292;
    *(uint8_t*)0x7fff001fef2c = t293;
    *(uint8_t*)0x7fff001fef2b = t294;
    *(uint8_t*)0x7fff001fef2a = t295;
    *(uint8_t*)0x7fff001fef29 = t296;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t297;
    *(uint8_t*)0x7fff001fef3e = t298;
    *(uint8_t*)0x7fff001fef3d = t299;
    *(uint8_t*)0x7fff001fef3c = t300;
    *(uint8_t*)0x7fff001fef3b = t301;
    *(uint8_t*)0x7fff001fef3a = t302;
    *(uint8_t*)0x7fff001fef39 = t303;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t304;
    *(uint8_t*)0x7fff001fef46 = t305;
    *(uint8_t*)0x7fff001fef45 = t306;
    *(uint8_t*)0x7fff001fef44 = t307;
    *(uint8_t*)0x7fff001fef43 = t308;
    *(uint8_t*)0x7fff001fef42 = t309;
    *(uint8_t*)0x7fff001fef41 = t310;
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
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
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
    *(uint8_t*)0x7fff001fef97 = t318;
    *(uint8_t*)0x7fff001fef96 = t319;
    *(uint8_t*)0x7fff001fef95 = t320;
    *(uint8_t*)0x7fff001fef94 = t321;
    *(uint8_t*)0x7fff001fef93 = t322;
    *(uint8_t*)0x7fff001fef92 = t323;
    *(uint8_t*)0x7fff001fef91 = t324;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t325;
    *(uint8_t*)0x7fff001fef9e = t326;
    *(uint8_t*)0x7fff001fef9d = t327;
    *(uint8_t*)0x7fff001fef9c = t328;
    *(uint8_t*)0x7fff001fef9b = t329;
    *(uint8_t*)0x7fff001fef9a = t330;
    *(uint8_t*)0x7fff001fef99 = t331;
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
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140482171: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e752b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e753c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423aa0ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t311;
    *(uint8_t*)0x7fff001fee36 = t312;
    *(uint8_t*)0x7fff001fee35 = t313;
    *(uint8_t*)0x7fff001fee34 = t314;
    *(uint8_t*)0x7fff001fee33 = t315;
    *(uint8_t*)0x7fff001fee32 = t316;
    *(uint8_t*)0x7fff001fee31 = t317;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423aa0fd: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x29;
    *(uint8_t*)0x7fff001fece6 = 0x1c;
    *(uint8_t*)0x7fff001fece5 = 0xff;
    *(uint8_t*)0x7fff001fece4 = 0xee;
    *(uint8_t*)0x7fff001fece3 = 0x63;
    *(uint8_t*)0x7fff001fece2 = 0xb6;
    *(uint8_t*)0x7fff001fece1 = 0x76;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x1423aa109: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t339;
    *(uint8_t*)0x7fff001fed8e = t340;
    *(uint8_t*)0x7fff001fed8d = t341;
    *(uint8_t*)0x7fff001fed8c = t342;
    *(uint8_t*)0x7fff001fed8b = t343;
    *(uint8_t*)0x7fff001fed8a = t344;
    *(uint8_t*)0x7fff001fed89 = t345;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1423aa115: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t346;
    *(uint8_t*)0x7fff001fecb6 = t347;
    *(uint8_t*)0x7fff001fecb5 = t348;
    *(uint8_t*)0x7fff001fecb4 = t349;
    *(uint8_t*)0x7fff001fecb3 = t350;
    *(uint8_t*)0x7fff001fecb2 = t351;
    *(uint8_t*)0x7fff001fecb1 = t352;
    *(uint64_t*)0x7fff001fecb0 = v2818;

    // 0x1423aa149: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2831;

    // 0x1423aa154: cmp rcx, rax
    *(bytes<0>*)<sym> = v2848;

    // 0x1423aa16e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x30eaed559379d6b9;

    // 0x1423aa171: setb byte ptr [rbp - 0xd]
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x1423aa181: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x30eaed559379d6ba;

    // 0x1423aa184: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0xd7;
    *(uint8_t*)0x7fff001fee1e = 0xf3;
    *(uint8_t*)0x7fff001fee1d = 0xe9;
    *(uint8_t*)0x7fff001fee1c = 0xb;
    *(uint8_t*)0x7fff001fee1b = 0x18;
    *(uint8_t*)0x7fff001fee1a = 0x55;
    *(uint8_t*)0x7fff001fee19 = 0xa7;
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x1423aa18b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2951;

    // 0x1423aa1a2: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t353;
    *(uint8_t*)0x7fff001fed0e = t354;
    *(uint8_t*)0x7fff001fed0d = t355;
    *(uint8_t*)0x7fff001fed0c = t356;
    *(uint8_t*)0x7fff001fed0b = t357;
    *(uint8_t*)0x7fff001fed0a = t358;
    *(uint8_t*)0x7fff001fed09 = t359;
    *(uint64_t*)0x7fff001fed08 = v2978;

    // 0x1423aa1b1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t360;
    *(uint8_t*)0x7fff001fecae = t361;
    *(uint8_t*)0x7fff001fecad = t362;
    *(uint8_t*)0x7fff001fecac = t363;
    *(uint8_t*)0x7fff001fecab = t364;
    *(uint8_t*)0x7fff001fecaa = t365;
    *(uint8_t*)0x7fff001feca9 = t366;
    *(uint64_t*)0x7fff001feca8 = v2991;

    // 0x1423aa1c0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3004;

    // 0x1423aa1cc: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3017;

    // 0x1423aa1db: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t367;
    *(uint8_t*)0x7fff001feca6 = t368;
    *(uint8_t*)0x7fff001feca5 = t369;
    *(uint8_t*)0x7fff001feca4 = t370;
    *(uint8_t*)0x7fff001feca3 = t371;
    *(uint8_t*)0x7fff001feca2 = t372;
    *(uint8_t*)0x7fff001feca1 = t373;
    *(uint64_t*)0x7fff001feca0 = v3030;

    // 0x1423aa1ea: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t374;
    *(uint8_t*)0x7fff001fee0e = t375;
    *(uint8_t*)0x7fff001fee0d = t376;
    *(uint8_t*)0x7fff001fee0c = t377;
    *(uint8_t*)0x7fff001fee0b = t378;
    *(uint8_t*)0x7fff001fee0a = t379;
    *(uint8_t*)0x7fff001fee09 = t380;
    *(uint64_t*)0x7fff001fee08 = v3043;

    // 0x1423aa1f6: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t381;
    *(uint8_t*)0x7fff001fec9e = t382;
    *(uint8_t*)0x7fff001fec9d = t383;
    *(uint8_t*)0x7fff001fec9c = t384;
    *(uint8_t*)0x7fff001fec9b = t385;
    *(uint8_t*)0x7fff001fec9a = t386;
    *(uint8_t*)0x7fff001fec99 = t387;
    *(uint64_t*)0x7fff001fec98 = v3056;

    // 0x1423aa205: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t388;
    *(uint8_t*)0x7fff001fec96 = t389;
    *(uint8_t*)0x7fff001fec95 = t390;
    *(uint8_t*)0x7fff001fec94 = t391;
    *(uint8_t*)0x7fff001fec93 = t392;
    *(uint8_t*)0x7fff001fec92 = t393;
    *(uint8_t*)0x7fff001fec91 = t394;
    *(uint64_t*)0x7fff001fec90 = v3069;

    // 0x1423aa214: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t395;
    *(uint8_t*)0x7fff001fec8e = t396;
    *(uint8_t*)0x7fff001fec8d = t397;
    *(uint8_t*)0x7fff001fec8c = t398;
    *(uint8_t*)0x7fff001fec8b = t399;
    *(uint8_t*)0x7fff001fec8a = t400;
    *(uint8_t*)0x7fff001fec89 = t401;
    *(uint64_t*)0x7fff001fec88 = v3082;

    // 0x1423aa226: cmp rdi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423aa2bd: setne byte ptr [rbp - 0xc]
    *(uint8_t*)0x7fff001fee24 = 0x1;

    // 0x1423aa2f6: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xf5;
    *(uint8_t*)0x7fff001fed1e = 0x1c;
    *(uint8_t*)0x7fff001fed1d = 0xfc;
    *(uint8_t*)0x7fff001fed1c = 0xf4;
    *(uint64_t*)0x7fff001fed18 = v3283;

    // 0x1423aa30a: setne byte ptr [rbp - 0xb]
    *(uint8_t*)0x7fff001fee25 = 0x1;

    // 0x1423aa352: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x800281afc068166e;

    // 0x1423aa35d: setne byte ptr [rbp - 0xa]
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x1423aa363: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1423aa40c: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xc1;
    *(uint8_t*)0x7fff001fed16 = 0x7b;
    *(uint8_t*)0x7fff001fed15 = 0x58;
    *(uint8_t*)0x7fff001fed14 = 0xca;
    *(uint64_t*)0x7fff001fed10 = v3593;

    // 0x1423aa435: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3095;

    // 0x1423aa468: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x889e21a9fae8e72a;

    // 0x1423aa475: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3811;

    // 0x1423aa4b7: cmp r9, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423aa4c6: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3905;

    // 0x1423aa64b: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4246;

    // 0x1423aa6af: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x1423aa6ea: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8bfb8176f59dec37;

    // 0x1423aa830: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t402;
    *(uint8_t*)0x7fff001fedd6 = t403;
    *(uint8_t*)0x7fff001fedd5 = t404;
    *(uint8_t*)0x7fff001fedd4 = t405;
    *(uint8_t*)0x7fff001fedd3 = t406;
    *(uint8_t*)0x7fff001fedd2 = t407;
    *(uint8_t*)0x7fff001fedd1 = t408;
    *(uint64_t*)0x7fff001fedd0 = v4939;

    // 0x1423aa90f: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v5039;

    // 0x1423aa976: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t409;
    *(uint8_t*)0x7fff001fed2e = t410;
    *(uint8_t*)0x7fff001fed2d = t411;
    *(uint8_t*)0x7fff001fed2c = t412;
    *(uint8_t*)0x7fff001fed2b = t413;
    *(uint8_t*)0x7fff001fed2a = t414;
    *(uint8_t*)0x7fff001fed29 = t415;
    *(uint64_t*)0x7fff001fed28 = v5321;

    // 0x1423aa994: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t416;
    *(uint8_t*)0x7fff001fee06 = t417;
    *(uint8_t*)0x7fff001fee05 = t418;
    *(uint8_t*)0x7fff001fee04 = t419;
    *(uint8_t*)0x7fff001fee03 = t420;
    *(uint8_t*)0x7fff001fee02 = t421;
    *(uint8_t*)0x7fff001fee01 = t422;
    *(uint64_t*)0x7fff001fee00 = v5382;

    // 0x1423aaa5b: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5612;

    // 0x1423aaa6f: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5632;

    // 0x1423aaa85: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe0509d5a3a324226;

    // 0x1423aaa95: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v5488;

    // 0x1423aaac2: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x95;
    *(uint8_t*)0x7fff001fed26 = 0xc9;
    *(uint8_t*)0x7fff001fed25 = 0x84;
    *(uint8_t*)0x7fff001fed24 = 0x39;
    *(uint64_t*)0x7fff001fed20 = v5606;

    // 0x1423aaad5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x722944e18f585720;

    // 0x1423aab1b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e91a24864892677;

    // 0x1423aab66: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5936;

    // 0x1423aabb4: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5894;

    // 0x1423aabee: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v6005;

    // 0x1423aac07: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6136;

    // 0x1423aac4e: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v6220;

    // 0x1423aac5d: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x1423aacd1: cmp r15, rax
    *(bytes<0>*)<sym> = 0x38af62f224565baf;

    // 0x1423aad4c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6795fd2381378e4d;

    // 0x1423aad90: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x71f17605dccb077c;

    // 0x1423aadd4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa7655c2230ac998d;

    // 0x1423aae18: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x55684dd7c260da8;

    // 0x1423aae5f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4a263cc4eaf2b173;

    // 0x1423aaee3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7024de3cd80ccced;

    // 0x1423aaeea: setne byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x1423aaf24: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v6956;

    // 0x1423aaf38: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3084c0c651a5a4d7;

    // 0x1423aaf80: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8f16db08277a024c;

    // 0x1423aafab: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1423aafb9: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7183;

    // 0x1423aafe1: cmp rsi, rdx
    *(bytes<0>*)<sym> = v7244;

    // 0x1423aafe7: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1423ab06c: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1423ab07c: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7298;

    // 0x1423ab0a9: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v7400;

    // 0x1423ab0c2: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1423ab109: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa418933a7d77d30a;

    // 0x1423ab110: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1423ab120: mov byte ptr [rbp - 6], r13b
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1423ab1a1: mov dword ptr [rbp - 0x134], ebx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint32_t*)0x7fff001fecfc = 0x1;

    // 0x1423ab1a9: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x1423ab1bf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe379fdfd55fd9eee;

    // 0x1423ab1e4: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = 0xcc;

    // 0x1423ab207: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc3ed2a106f43eca3;

    // 0x1423ab248: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb9cbeb2c441299d;

    // 0x1423ab326: cmp r9, rdi
    *(bytes<0>*)<sym> = v8266;

    // 0x1423ab330: cmp r9, rsi
    *(bytes<0>*)<sym> = v8266;

    // 0x1423ab33e: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8326;

    // 0x1423ab34f: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8326;

    // 0x1423ab40d: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x20;

    // 0x1423ab48d: setne byte ptr [r9 + rcx]
    *(uint8_t*)0x370 = 0x0;

    // 0x1423ab549: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xe;
    *(uint8_t*)0x7fff001fecd6 = 0x95;
    *(uint8_t*)0x7fff001fecd5 = 0x7e;
    *(uint8_t*)0x7fff001fecd4 = 0xef;
    *(uint8_t*)0x7fff001fecd3 = 0x93;
    *(uint8_t*)0x7fff001fecd2 = 0xb1;
    *(uint8_t*)0x7fff001fecd1 = 0x58;
    *(uint64_t*)0x7fff001fecd0 = v8911;

    // 0x1423ab595: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x15;
    *(uint8_t*)0x7fff001fecd9 = 0xfb;
    *(uint64_t*)0x7fff001fecd8 = v8988;

    // 0x1423ab5cb: mov ecx, esi
    *(bytes<0>*)<sym> = t423;

    // 0x1423ab5fe: mov ecx, esi
    *(bytes<0>*)<sym> = t424;

    // 0x1423ab641: mov ecx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x1423ab65d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t426;
    *(uint8_t*)0x7fff001fecc6 = t427;
    *(uint8_t*)0x7fff001fecc5 = t428;
    *(uint8_t*)0x7fff001fecc4 = t429;
    *(uint8_t*)0x7fff001fecc3 = t430;
    *(uint8_t*)0x7fff001fecc2 = t431;
    *(uint8_t*)0x7fff001fecc1 = t432;
    *(uint64_t*)0x7fff001fecc0 = v9209;

    // 0x1423ab688: mov ecx, esi
    *(bytes<0>*)<sym> = t433;

    // 0x1423ab6a4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t434;
    *(uint8_t*)0x7fff001fecbe = t435;
    *(uint8_t*)0x7fff001fecbd = t436;
    *(uint8_t*)0x7fff001fecbc = t437;
    *(uint8_t*)0x7fff001fecbb = t438;
    *(uint8_t*)0x7fff001fecba = t439;
    *(uint8_t*)0x7fff001fecb9 = t440;
    *(uint64_t*)0x7fff001fecb8 = v9292;

    // 0x1423ab6d7: mov ecx, esi
    *(bytes<0>*)<sym> = t441;

    // 0x1423ab6f3: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t442;
    *(uint8_t*)0x7fff001fecce = t443;
    *(uint8_t*)0x7fff001feccd = t444;
    *(uint8_t*)0x7fff001feccc = t445;
    *(uint8_t*)0x7fff001feccb = t446;
    *(uint8_t*)0x7fff001fecca = t447;
    *(uint8_t*)0x7fff001fecc9 = t448;
    *(uint64_t*)0x7fff001fecc8 = v9391;

    // 0x1423ab702: and eax, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x1423ab708: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t450;
    *(uint8_t*)0x7fff001fedee = t451;
    *(uint8_t*)0x7fff001feded = t452;
    *(uint8_t*)0x7fff001fedec = t453;
    *(uint8_t*)0x7fff001fedeb = t454;
    *(uint8_t*)0x7fff001fedea = t455;
    *(uint8_t*)0x7fff001fede9 = t456;
    *(uint64_t*)0x7fff001fede8 = v9421;

    // 0x1423ab809: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x234b75ec64ecd8f8;

    // 0x1423ab819: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9727;

    // 0x1423ab894: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xa4;
    *(uint8_t*)0x7fff001fed46 = 0x6c;
    *(uint8_t*)0x7fff001fed45 = 0x72;
    *(uint8_t*)0x7fff001fed44 = 0x2b;
    *(uint8_t*)0x7fff001fed43 = 0xec;
    *(uint8_t*)0x7fff001fed42 = 0xe;
    *(uint8_t*)0x7fff001fed41 = 0x39;
    *(uint64_t*)0x7fff001fed40 = v9865;

    // 0x1423ab8d9: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v9960;

    // 0x1423ab8ec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x76be1667d7b3480d;

    // 0x1423ab8f3: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1423ab936: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x658bc227fb184f86;

    // 0x1423ab93c: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1423ab97f: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xeca4581f96aabea;

    // 0x1423ab990: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10171;

    // 0x1423ab99a: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1423ab9ba: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10229;

    // 0x1423abafc: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10588;

    // 0x1423abb09: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xb5;
    *(uint8_t*)0x7fff001fedde = 0x2d;
    *(uint8_t*)0x7fff001feddd = 0xec;
    *(uint8_t*)0x7fff001feddc = 0xdd;
    *(uint8_t*)0x7fff001feddb = 0xe1;
    *(uint8_t*)0x7fff001fedda = 0xf2;
    *(uint8_t*)0x7fff001fedd9 = 0xa2;
    *(uint64_t*)0x7fff001fedd8 = v10616;

    // 0x1423abb1b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10653;

    // 0x1423abb43: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10688;

    // 0x1423abb8f: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10791;

    // 0x1423abbaf: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x13;
    *(uint8_t*)0x7fff001fed9e = 0x9f;
    *(uint8_t*)0x7fff001fed9d = 0xcc;
    *(uint8_t*)0x7fff001fed9c = 0xfa;
    *(uint8_t*)0x7fff001fed9b = 0x8e;
    *(uint8_t*)0x7fff001fed9a = 0xfe;
    *(uint8_t*)0x7fff001fed99 = 0xdc;
    *(uint64_t*)0x7fff001fed98 = v10784;

    // 0x1423abbc1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10861;

    // 0x1423abbca: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v6220;

    // 0x1423abc1d: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v10945;

    // 0x1423abc27: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v10960;

    // 0x1423abc89: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x95;
    *(uint8_t*)0x7fff001fed96 = 0xbd;
    *(uint8_t*)0x7fff001fed95 = 0x5a;
    *(uint8_t*)0x7fff001fed94 = 0xce;
    *(uint8_t*)0x7fff001fed93 = 0xcf;
    *(uint8_t*)0x7fff001fed92 = 0x37;
    *(uint8_t*)0x7fff001fed91 = 0x2c;
    *(uint64_t*)0x7fff001fed90 = v11076;

    // 0x1423abcf5: mov ecx, eax
    *(bytes<0>*)<sym> = t457;

    // 0x1423abd21: mov ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x1423abd3e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11284;

    // 0x1423abd58: cmp r15, rax
    *(bytes<0>*)<sym> = t459;

    // 0x1423abd5e: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = t460;

    // 0x1423abd88: mov ecx, eax
    *(bytes<0>*)<sym> = t461;

    // 0x1423abd94: mov r15d, edx
    *(bytes<0>*)<sym> = t460;

    // 0x1423abd97: and r15d, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x1423abda9: cmp r11, rax
    *(bytes<0>*)<sym> = t463;

    // 0x1423abdaf: mov r8d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x1423abdb2: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = t464;

    // 0x1423abddc: mov ecx, eax
    *(bytes<0>*)<sym> = t465;

    // 0x1423abdf5: cmp r11, rax
    *(bytes<0>*)<sym> = t466;

    // 0x1423abe00: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = t467;

    // 0x1423abe09: and eax, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x1423abe0b: and eax, r15d
    *(bytes<0>*)<sym> = t469;

    // 0x1423abe11: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t470;
    *(uint8_t*)0x7fff001fed3e = t471;
    *(uint8_t*)0x7fff001fed3d = t472;
    *(uint8_t*)0x7fff001fed3c = t473;
    *(uint8_t*)0x7fff001fed3b = t474;
    *(uint8_t*)0x7fff001fed3a = t475;
    *(uint8_t*)0x7fff001fed39 = t476;
    *(uint64_t*)0x7fff001fed38 = v11532;

    // 0x1423abe39: mov ecx, eax
    *(bytes<0>*)<sym> = t477;

    // 0x1423abe48: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t478;
    *(uint8_t*)0x7fff001fed0e = t479;
    *(uint8_t*)0x7fff001fed0d = t480;
    *(uint8_t*)0x7fff001fed0c = t481;
    *(uint8_t*)0x7fff001fed0b = t482;
    *(uint8_t*)0x7fff001fed0a = t483;
    *(uint8_t*)0x7fff001fed09 = t484;
    *(uint64_t*)0x7fff001fed08 = v11606;

    // 0x1423abec8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t485;
    *(uint8_t*)0x7fff001fedce = t486;
    *(uint8_t*)0x7fff001fedcd = t487;
    *(uint8_t*)0x7fff001fedcc = t488;
    *(uint8_t*)0x7fff001fedcb = t489;
    *(uint8_t*)0x7fff001fedca = t490;
    *(uint8_t*)0x7fff001fedc9 = t491;
    *(uint64_t*)0x7fff001fedc8 = v11794;

    // 0x1423abf2f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11879;

    // 0x1423abf4b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t492;
    *(uint8_t*)0x7fff001fedc6 = t493;
    *(uint8_t*)0x7fff001fedc5 = t494;
    *(uint8_t*)0x7fff001fedc4 = t495;
    *(uint8_t*)0x7fff001fedc3 = t496;
    *(uint8_t*)0x7fff001fedc2 = t497;
    *(uint8_t*)0x7fff001fedc1 = t498;
    *(uint64_t*)0x7fff001fedc0 = v11916;

    // 0x1423abf53: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t499;
    *(uint8_t*)0x7fff001fede6 = t500;
    *(uint8_t*)0x7fff001fede5 = t501;
    *(uint8_t*)0x7fff001fede4 = t502;
    *(uint8_t*)0x7fff001fede3 = t503;
    *(uint8_t*)0x7fff001fede2 = t504;
    *(uint8_t*)0x7fff001fede1 = t505;
    *(uint64_t*)0x7fff001fede0 = v11935;

    // 0x1423abf80: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11982;

    // 0x1423ac055: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t506;
    *(uint8_t*)0x7fff001fee46 = t507;
    *(uint8_t*)0x7fff001fee45 = t508;
    *(uint8_t*)0x7fff001fee44 = t509;
    *(uint8_t*)0x7fff001fee43 = t510;
    *(uint8_t*)0x7fff001fee42 = t511;
    *(uint8_t*)0x7fff001fee41 = t512;
    *(uint64_t*)0x7fff001fee40 = v12304;

    // 0x1423ac058: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v12294;

    // 0x1423ac077: mov ecx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1423ac11d: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t521;
    *(uint8_t*)0x7fff001fee76 = t522;
    *(uint8_t*)0x7fff001fee75 = t523;
    *(uint8_t*)0x7fff001fee74 = t524;
    *(uint8_t*)0x7fff001fee73 = t525;
    *(uint8_t*)0x7fff001fee72 = t526;
    *(uint8_t*)0x7fff001fee71 = t527;
    *(uint64_t*)0x7fff001fee70 = v12567;

    // 0x1423ac138: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12598;

    // 0x1423ac158: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12625;

    // 0x1423ac167: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12650;

    // 0x1423ac179: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12681;

    // 0x1423ac1ea: mov qword ptr [rsi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t528;
    *(uint8_t*)0x7fff001feece = t529;
    *(uint8_t*)0x7fff001feecd = t530;
    *(uint8_t*)0x7fff001feecc = t531;
    *(uint8_t*)0x7fff001feecb = t532;
    *(uint8_t*)0x7fff001feeca = t533;
    *(uint8_t*)0x7fff001feec9 = t534;
    *(uint64_t*)0x7fff001feec8 = v12822;

    // 0x1423ac21f: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t535;
    *(uint8_t*)0x7fff001fef2e = t536;
    *(uint8_t*)0x7fff001fef2d = t537;
    *(uint8_t*)0x7fff001fef2c = t538;
    *(uint8_t*)0x7fff001fef2b = t539;
    *(uint8_t*)0x7fff001fef2a = t540;
    *(uint8_t*)0x7fff001fef29 = t541;
    *(uint64_t*)0x7fff001fef28 = v12877;

    // 0x1423ac23e: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12914;

    // 0x1423ac264: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t542;
    *(uint8_t*)0x7fff001fef96 = t543;
    *(uint8_t*)0x7fff001fef95 = t544;
    *(uint8_t*)0x7fff001fef94 = t545;
    *(uint8_t*)0x7fff001fef93 = t546;
    *(uint8_t*)0x7fff001fef92 = t547;
    *(uint8_t*)0x7fff001fef91 = t548;
    *(uint64_t*)0x7fff001fef90 = v12957;

    // 0x1423ac27c: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t549;
    *(uint8_t*)0x7fff001fef9e = t550;
    *(uint8_t*)0x7fff001fef9d = t551;
    *(uint8_t*)0x7fff001fef9c = t552;
    *(uint8_t*)0x7fff001fef9b = t553;
    *(uint8_t*)0x7fff001fef9a = t554;
    *(uint8_t*)0x7fff001fef99 = t555;
    *(uint64_t*)0x7fff001fef98 = v12990;

    // 0x1423ac297: mov qword ptr [rcx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t556;
    *(uint8_t*)0x7fff001fefb6 = t557;
    *(uint8_t*)0x7fff001fefb5 = t558;
    *(uint8_t*)0x7fff001fefb4 = t559;
    *(uint8_t*)0x7fff001fefb3 = t560;
    *(uint8_t*)0x7fff001fefb2 = t561;
    *(uint8_t*)0x7fff001fefb1 = t562;
    *(uint64_t*)0x7fff001fefb0 = v13030;

    // 0x1423ac2bc: mov ecx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t467;

    // 0x1423ac2c2: and ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t563;

    // 0x1423ac2c5: mov esi, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t460;

    // 0x1423ac2cb: and esi, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t564;

    // 0x1423ac2d1: and esi, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x1423ac2d3: lea ecx, [rax - 0x267df05b]
    *(bytes<0>*)<sym> = t566;

    // 0x1423ac2d9: imul ecx, esi
    *(bytes<0>*)<sym> = t567;

    // 0x1423ac2dc: add ecx, 0x267df05b
    *(bytes<0>*)<sym> = t568;

    // 0x1423ac2e2: mov dword ptr [r12 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = t569;
    *(uint8_t*)0x7fff001fefda = t570;
    *(uint8_t*)0x7fff001fefd9 = t571;
    *(uint32_t*)0x7fff001fefd8 = v13109;

    // 0x1423ac2ee: add eax, 0x69f2646e
    *(bytes<0>*)<sym> = t572;

    // 0x1423ac2f3: imul eax, esi
    *(bytes<0>*)<sym> = t573;

    // 0x1423ac2f6: add eax, 0x960d9b92
    *(bytes<0>*)<sym> = t574;

    // 0x1423ac2fb: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t575;
    *(uint8_t*)0x7fff001fefde = t576;
    *(uint8_t*)0x7fff001fefdd = t577;
    *(uint8_t*)0x7fff001fefdc = t578;
    *(uint32_t*)0x7fff001fefdc = v13146;

    // 0x1423ac303: mov dword ptr [r12 + 0x1a0], 0x8cb0bce5
    *(uint32_t*)0x7fff001fefe0 = 0x8cb0bce5;

    // 0x1423ac319: mov qword ptr [r12 + 0x1a4], rax
    *(uint64_t*)0x7fff001fefe4 = v13169;

    // 0x1423ac3a6: mov qword ptr [r12 + 0x1ac], rax
    *(uint64_t*)0x7fff001fefec = v13320;

    // 0x14040da73: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x14040da78;

    // 0x14040da80: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x14040da84;

    // 0x14015fbf3: push r15
    *(uint8_t*)0x7fff001feff7 = t579;
    *(uint8_t*)0x7fff001feff6 = t580;
    *(uint8_t*)0x7fff001feff5 = t581;
    *(uint8_t*)0x7fff001feff4 = t582;
    *(uint8_t*)0x7fff001feff3 = t583;
    *(uint8_t*)0x7fff001feff2 = t584;
    *(uint8_t*)0x7fff001feff1 = t585;
    *(uint64_t*)0x7fff001feff0 = v13513;

    // 0x14015fbf5: push r14
    *(uint8_t*)0x7fff001fefef = t586;
    *(uint8_t*)0x7fff001fefee = t587;
    *(uint8_t*)0x7fff001fefed = t588;
    *(uint8_t*)0x7fff001fefeb = t589;
    *(uint8_t*)0x7fff001fefea = t590;
    *(uint8_t*)0x7fff001fefe9 = t591;
    *(uint64_t*)0x7fff001fefe8 = v13489;

    // 0x14015fbf7: push r13
    *(uint8_t*)0x7fff001fefe7 = t592;
    *(uint8_t*)0x7fff001fefe6 = t593;
    *(uint8_t*)0x7fff001fefe5 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v13511;

    // 0x14015fbf9: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v13487;

    // 0x14015fbfb: push rsi
    *(uint8_t*)0x7fff001fefd7 = t598;
    *(uint8_t*)0x7fff001fefd6 = t599;
    *(uint8_t*)0x7fff001fefd5 = t600;
    *(uint8_t*)0x7fff001fefd4 = t601;
    *(uint8_t*)0x7fff001fefd3 = t602;
    *(uint8_t*)0x7fff001fefd2 = t603;
    *(uint8_t*)0x7fff001fefd1 = t604;
    *(uint64_t*)0x7fff001fefd0 = v13497;

    // 0x14015fbfc: push rdi
    *(uint8_t*)0x7fff001fefcf = t605;
    *(uint8_t*)0x7fff001fefce = t606;
    *(uint8_t*)0x7fff001fefcd = t607;
    *(uint8_t*)0x7fff001fefcc = t608;
    *(uint8_t*)0x7fff001fefcb = t609;
    *(uint8_t*)0x7fff001fefca = t610;
    *(uint8_t*)0x7fff001fefc9 = t611;
    *(uint64_t*)0x7fff001fefc8 = v13529;

    // 0x14015fbfd: push rbx
    *(uint8_t*)0x7fff001fefc7 = t612;
    *(uint8_t*)0x7fff001fefc6 = t613;
    *(uint8_t*)0x7fff001fefc5 = t614;
    *(uint8_t*)0x7fff001fefc4 = t615;
    *(uint8_t*)0x7fff001fefc3 = t616;
    *(uint8_t*)0x7fff001fefc2 = t617;
    *(uint8_t*)0x7fff001fefc1 = t618;
    *(uint64_t*)0x7fff001fefc0 = v13527;

    // 0x14015fc88: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x15;
    *(uint8_t*)0x7fff001fef99 = 0xfc;
    *(uint64_t*)0x7fff001fef98 = 0x14015fc8a;

    // 0x3cb76af79f9751f0: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t619;
    *(uint8_t*)0x3cb76af79f9751f0 = t619;

    // 0x3cb76af79f9751f2: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t620;
    *(uint8_t*)0x3cb76af79f9751f0 = t620;

    // 0x3cb76af79f9751f4: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t621;
    *(uint8_t*)0x3cb76af79f9751f0 = t621;

    // 0x3cb76af79f9751f6: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t622;
    *(uint8_t*)0x3cb76af79f9751f0 = t622;

    // 0x3cb76af79f9751f8: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t623;
    *(uint8_t*)0x3cb76af79f9751f0 = t623;

    // 0x3cb76af79f9751fa: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t624;
    *(uint8_t*)0x3cb76af79f9751f0 = t624;

    // 0x3cb76af79f9751fc: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t625;
    *(uint8_t*)0x3cb76af79f9751f0 = t625;

    // 0x3cb76af79f9751fe: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t626;
    *(uint8_t*)0x3cb76af79f9751f0 = t626;

    // 0x3cb76af79f975200: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t627;
    *(uint8_t*)0x3cb76af79f9751f0 = t627;

    // 0x3cb76af79f975202: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t628;
    *(uint8_t*)0x3cb76af79f9751f0 = t628;

    // 0x3cb76af79f975204: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t629;
    *(uint8_t*)0x3cb76af79f9751f0 = t629;

    // 0x3cb76af79f975206: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t630;
    *(uint8_t*)0x3cb76af79f9751f0 = t630;

    // 0x3cb76af79f975208: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t631;
    *(uint8_t*)0x3cb76af79f9751f0 = t631;

    // 0x3cb76af79f97520a: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t632;
    *(uint8_t*)0x3cb76af79f9751f0 = t632;

    // 0x3cb76af79f97520c: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t633;
    *(uint8_t*)0x3cb76af79f9751f0 = t633;

    // 0x3cb76af79f97520e: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t634;
    *(uint8_t*)0x3cb76af79f9751f0 = t634;

    // 0x3cb76af79f975210: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t635;
    *(uint8_t*)0x3cb76af79f9751f0 = t635;

    // 0x3cb76af79f975212: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t636;
    *(uint8_t*)0x3cb76af79f9751f0 = t636;

    // 0x3cb76af79f975214: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t637;
    *(uint8_t*)0x3cb76af79f9751f0 = t637;

    // 0x3cb76af79f975216: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t638;
    *(uint8_t*)0x3cb76af79f9751f0 = t638;

    // 0x3cb76af79f975218: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t639;
    *(uint8_t*)0x3cb76af79f9751f0 = t639;

    // 0x3cb76af79f97521a: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t640;
    *(uint8_t*)0x3cb76af79f9751f0 = t640;

    // 0x3cb76af79f97521c: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t641;
    *(uint8_t*)0x3cb76af79f9751f0 = t641;

    // 0x3cb76af79f97521e: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t642;
    *(uint8_t*)0x3cb76af79f9751f0 = t642;

    // 0x3cb76af79f975220: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t643;
    *(uint8_t*)0x3cb76af79f9751f0 = t643;

    // 0x3cb76af79f975222: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t644;
    *(uint8_t*)0x3cb76af79f9751f0 = t644;

    // 0x3cb76af79f975224: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t645;
    *(uint8_t*)0x3cb76af79f9751f0 = t645;

    // 0x3cb76af79f975226: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t646;
    *(uint8_t*)0x3cb76af79f9751f0 = t646;

    // 0x3cb76af79f975228: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t647;
    *(uint8_t*)0x3cb76af79f9751f0 = t647;

    // 0x3cb76af79f97522a: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t648;
    *(uint8_t*)0x3cb76af79f9751f0 = t648;

    // 0x3cb76af79f97522c: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t649;
    *(uint8_t*)0x3cb76af79f9751f0 = t649;

    // 0x3cb76af79f97522e: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t650;
    *(uint8_t*)0x3cb76af79f9751f0 = t650;

    // 0x3cb76af79f975230: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t651;
    *(uint8_t*)0x3cb76af79f9751f0 = t651;

    // 0x3cb76af79f975232: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t652;
    *(uint8_t*)0x3cb76af79f9751f0 = t652;

    // 0x3cb76af79f975234: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t653;
    *(uint8_t*)0x3cb76af79f9751f0 = t653;

    // 0x3cb76af79f975236: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t654;
    *(uint8_t*)0x3cb76af79f9751f0 = t654;

    // 0x3cb76af79f975238: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t655;
    *(uint8_t*)0x3cb76af79f9751f0 = t655;

    // 0x3cb76af79f97523a: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t656;
    *(uint8_t*)0x3cb76af79f9751f0 = t656;

    // 0x3cb76af79f97523c: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t657;
    *(uint8_t*)0x3cb76af79f9751f0 = t657;

    // 0x3cb76af79f97523e: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t658;
    *(uint8_t*)0x3cb76af79f9751f0 = t658;

    // 0x3cb76af79f975240: add byte ptr [rax], al
    *(uint8_t*)0x3cb76af79f9751f0 = t659;
    *(uint8_t*)0x3cb76af79f9751f0 = t659;
```
