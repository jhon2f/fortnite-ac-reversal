# Devirtualized pseudocode — chain driver_1403d52a5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d52a5` |
| seed | `0x589fbf181c726aa3` |
| insns_emulated | `3459` |
| expected_insns | `1013` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcb64bde28f65db5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 980 |
| raw mem_writes | 6000 |
| stmts after lifting | 2358 |
| constant-only writes before fold | 1328 |
| constant-only writes after fold  | 1328 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0xcb64bde28f64b53
   rcx = 0x52c36ff4d8f1c5c9
   rdx = 0xb4b1899036edd059
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcb64bde28f65db7
```

## CSE common sub-expressions

```
    t1 = (v3299 ^ v3297)
    t2 = (v3303 * v3297)
    t3 = (v3314 >> 0x3c)
    t4 = (v3323 >> 0x20)
    t5 = (v3325 >> (zext<64>(extract<7:0>(v3316)) & 0x3f))
    t6 = (v3332 ^ v3310)
    t7 = (v3348 ^ v3346)
    t8 = (v3350 * v3346)
    t9 = (v3361 >> 0x3c)
   t10 = (v3370 >> 0x20)
   t11 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t12 = (v3339 * v3297)
   t13 = (v3379 ^ v3357)
   t14 = (v3390 * v3346)
   t15 = (v3386 ^ v3397)
   t16 = (v3410 ^ v3408)
   t17 = (v3423 * v3408)
   t18 = (v3434 >> 0x3c)
   t19 = (v3443 >> 0x20)
   t20 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
   t21 = (v3459 ^ v3401)
   t22 = (v3452 ^ v3430)
   t23 = (v3468 * v3408)
   t24 = (v3475 ^ v3397)
   t25 = (v3497 ^ v3479)
   t26 = (v3499 | v3461)
   t27 = (v3515 ^ v3513)
   t28 = (v3517 * v3513)
   t29 = (v3528 >> 0x3c)
   t30 = (v3537 >> 0x20)
   t31 = (v3539 >> (zext<64>(extract<7:0>(v3530)) & 0x3f))
   t32 = (v3546 ^ v3524)
   t33 = (v3553 * v3513)
   t34 = (v3560 ^ v3397)
   t35 = (v3571 ^ v3564)
   t36 = (v3573 | v3506)
   t37 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t38 = (v4789 * v4776)
   t39 = (v4797 ^ v4795)
   t40 = (v4801 * v4795)
   t41 = (v4812 >> 0x3c)
   t42 = (v4821 >> 0x20)
   t43 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t44 = (v4830 ^ v4808)
   t45 = (v4848 ^ v4846)
   t46 = (v4850 * v4846)
   t47 = (v4861 >> 0x3c)
   t48 = (v4870 >> 0x20)
   t49 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
   t50 = (v4844 * v4795)
   t51 = (v4879 ^ v4857)
   t52 = (v4890 * v4846)
   t53 = (v4903 ^ v4901)
   t54 = (v4907 * v4901)
   t55 = (v4918 >> 0x3c)
   t56 = (v4927 >> 0x20)
   t57 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t58 = (v4936 ^ v4914)
   t59 = (v4943 * v4901)
   t60 = (v4950 ^ v4897)
   t61 = (v4961 ^ v4954)
   t62 = (v4972 ^ v4970)
   t63 = (v4985 * v4970)
   t64 = (v4996 >> 0x3c)
   t65 = (v5005 >> 0x20)
   t66 = (v5007 >> (zext<64>(extract<7:0>(v4998)) & 0x3f))
   t67 = (v5014 ^ v4992)
   t68 = (v5021 * v4970)
   t69 = (v5028 ^ v4897)
   t70 = (v5039 ^ v5032)
   t71 = (v4886 ^ v4897)
   t72 = (v5066 + v5048)
   t73 = (v5041 | v4963)
   t74 = concat(0x0, ((v5088 == 1) ? 0x1 : 0x0))
   t75 = (v5094 ^ v5092)
   t76 = (v5096 * v5092)
   t77 = (v5107 >> 0x3c)
   t78 = (v5116 >> 0x20)
   t79 = (v5118 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
   t80 = (v5125 ^ v5103)
   t81 = (v5132 * v5092)
   t82 = (v5139 ^ v4897)
   t83 = concat(0x0, ((v5158 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5326)
   t85 = (v5068 * v5334)
   t86 = (v5424 - v5407)
   t87 = (v5434 + v5407)
   t88 = (v5394 - v5438)
   t89 = (v5454 + v5446)
   t90 = (v5466 ^ v5464)
   t91 = (v5468 * v5464)
   t92 = (v5479 >> 0x3c)
   t93 = (v5488 >> 0x20)
   t94 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
   t95 = (v5497 ^ v5475)
   t96 = (v5516 * v5464)
   t97 = (v5523 ^ v3397)
   t98 = (v5545 - v5508)
   t99 = (v5559 - v5508)
  t100 = (v5619 + v5569)
  t101 = (v5672 - v5508)
  t102 = (v5698 - v5664)
  t103 = (v5720 + v5712)
  t104 = (v5664 + v5160)
  t105 = (v5746 + v5738)
  t106 = (v6394 & v6396)
  t107 = (v6398 + v6398)
  t108 = (v6396 + v6413)
  t109 = (v6415 - v6405)
  t110 = (v6447 - v6431)
  t111 = (v6417 & v6481)
  t112 = (v6490 >> 0x24)
  t113 = (v6396 >> 0x23)
  t114 = zext<?>(v6506)
  t115 = zext<?>(v6522)
  t116 = (v6419 & v6481)
  t117 = zext<?>(v6546)
  t118 = zext<?>(v6601)
  t119 = (v6602 << 0x24)
  t120 = (v6610 + v6531)
  t121 = (v6625 - v6431)
  t122 = -(v6721)
  t123 = (v6735 - v6721)
  t124 = (v6721 + v6731)
  t125 = (v6737 - v6731)
  t126 = (v7077 * v4776)
  t127 = (v7083 + v4905)
  t128 = (v7108 * v7110)
  t129 = (v7135 * v7133)
  t130 = (v7137 + v7112)
  t131 = (v7129 * v7106)
  t132 = (v7153 * v7110)
  t133 = (v7155 + v7149)
  t134 = (v7133 * v7110)
  t135 = (v7167 + v7149)
  t136 = (v7259 * v7239)
  t137 = (v7265 - v7255)
  t138 = (v7245 - v7255)
  t139 = (v7511 - v7503)
  t140 = (v7239 - v7503)
  t141 = (v7608 - v7606)
  t142 = (v7618 + v7610)
  t143 = (v7640 - v7632)
  t144 = (v7650 + v7642)
  t145 = (v7664 - v7632)
  t146 = (v7690 - v7674)
  t147 = (v7714 + v7712)
  t148 = (v7674 + v5160)
  t149 = (v7744 + v7736)
  t150 = (v7773 * v7775)
  t151 = (v7781 * v7775)
  t152 = (v7787 + v7783)
  t153 = (v7783 - v7797)
  t154 = (v7809 + v7801)
  t155 = (v7831 + v7823)
  t156 = (v7845 + v7853)
  t157 = (v7869 + v7861)
  t158 = (v7883 + v7853)
  t159 = (v7777 + v4148)
  t160 = (v7903 + v7797)
  t161 = (v7959 + v7951)
  t162 = (v7961 + v5760)
  t163 = (v8145 * v8143)
  t164 = (v8151 >> 0x20)
  t165 = (v8160 >> 0x3c)
  t166 = (v8153 >> (zext<64>(extract<7:0>(v8162)) & 0x3f))
  t167 = (v8169 ^ v8147)
  t168 = (v8176 * v8143)
  t169 = (v8183 ^ v8009)
  t170 = (v8207 * v8187)
  t171 = (v8213 ^ v8009)
  t172 = (v8215 ^ v8209)
  t173 = (v8187 * v8141)
  t174 = (v8233 - v8229)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2050)
  t183 = extract<55:48>(v2050)
  t184 = extract<47:40>(v2050)
  t185 = extract<39:32>(v2050)
  t186 = extract<31:24>(v2050)
  t187 = extract<23:16>(v2050)
  t188 = extract<15:8>(v2050)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2058)
  t197 = extract<55:48>(v2058)
  t198 = extract<47:40>(v2058)
  t199 = extract<39:32>(v2058)
  t200 = extract<31:24>(v2058)
  t201 = extract<23:16>(v2058)
  t202 = extract<15:8>(v2058)
  t203 = extract<63:56>(v2056)
  t204 = extract<55:48>(v2056)
  t205 = extract<47:40>(v2056)
  t206 = extract<39:32>(v2056)
  t207 = extract<31:24>(v2056)
  t208 = extract<23:16>(v2056)
  t209 = extract<15:8>(v2056)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2053)
  t218 = extract<55:48>(v2053)
  t219 = extract<47:40>(v2053)
  t220 = extract<39:32>(v2053)
  t221 = extract<31:24>(v2053)
  t222 = extract<23:16>(v2053)
  t223 = extract<15:8>(v2053)
  t224 = extract<63:56>(v2055)
  t225 = extract<55:48>(v2055)
  t226 = extract<47:40>(v2055)
  t227 = extract<39:32>(v2055)
  t228 = extract<31:24>(v2055)
  t229 = extract<23:16>(v2055)
  t230 = extract<15:8>(v2055)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2403)
  t239 = extract<55:48>(v2403)
  t240 = extract<47:40>(v2403)
  t241 = extract<39:32>(v2403)
  t242 = extract<31:24>(v2403)
  t243 = extract<23:16>(v2403)
  t244 = extract<15:8>(v2403)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v3301)
  t260 = extract<55:48>(v3301)
  t261 = extract<47:40>(v3301)
  t262 = extract<39:32>(v3301)
  t263 = extract<31:24>(v3301)
  t264 = extract<23:16>(v3301)
  t265 = extract<15:8>(v3301)
  t266 = extract<63:56>(v3397)
  t267 = extract<55:48>(v3397)
  t268 = extract<47:40>(v3397)
  t269 = extract<39:32>(v3397)
  t270 = extract<31:24>(v3397)
  t271 = extract<23:16>(v3397)
  t272 = extract<15:8>(v3397)
  t273 = extract<63:56>(v4651)
  t274 = extract<55:48>(v4651)
  t275 = extract<47:40>(v4651)
  t276 = extract<39:32>(v4651)
  t277 = extract<31:24>(v4651)
  t278 = extract<23:16>(v4651)
  t279 = extract<15:8>(v4651)
  t280 = extract<63:56>(v4666)
  t281 = extract<55:48>(v4666)
  t282 = extract<47:40>(v4666)
  t283 = extract<39:32>(v4666)
  t284 = extract<31:24>(v4666)
  t285 = extract<23:16>(v4666)
  t286 = extract<15:8>(v4666)
  t287 = extract<63:56>(v4776)
  t288 = extract<55:48>(v4776)
  t289 = extract<47:40>(v4776)
  t290 = extract<39:32>(v4776)
  t291 = extract<31:24>(v4776)
  t292 = extract<23:16>(v4776)
  t293 = extract<15:8>(v4776)
  t294 = extract<63:56>(v4905)
  t295 = extract<55:48>(v4905)
  t296 = extract<47:40>(v4905)
  t297 = extract<39:32>(v4905)
  t298 = extract<31:24>(v4905)
  t299 = extract<23:16>(v4905)
  t300 = extract<15:8>(v4905)
  t301 = extract<63:56>(v5048)
  t302 = extract<55:48>(v5048)
  t303 = extract<47:40>(v5048)
  t304 = extract<39:32>(v5048)
  t305 = extract<31:24>(v5048)
  t306 = extract<23:16>(v5048)
  t307 = extract<15:8>(v5048)
  t308 = (v5143 - v5150)
  t309 = extract<63:56>(v5173)
  t310 = extract<55:48>(v5173)
  t311 = extract<47:40>(v5173)
  t312 = extract<39:32>(v5173)
  t313 = extract<31:24>(v5173)
  t314 = extract<23:16>(v5173)
  t315 = extract<15:8>(v5173)
  t316 = extract<63:56>(v5186)
  t317 = extract<55:48>(v5186)
  t318 = extract<47:40>(v5186)
  t319 = extract<39:32>(v5186)
  t320 = extract<31:24>(v5186)
  t321 = extract<23:16>(v5186)
  t322 = extract<15:8>(v5186)
  t323 = extract<63:56>(v5199)
  t324 = extract<55:48>(v5199)
  t325 = extract<47:40>(v5199)
  t326 = extract<39:32>(v5199)
  t327 = extract<31:24>(v5199)
  t328 = extract<23:16>(v5199)
  t329 = extract<15:8>(v5199)
  t330 = extract<63:56>(v5212)
  t331 = extract<55:48>(v5212)
  t332 = extract<47:40>(v5212)
  t333 = extract<39:32>(v5212)
  t334 = extract<31:24>(v5212)
  t335 = extract<23:16>(v5212)
  t336 = extract<15:8>(v5212)
  t337 = extract<63:56>(v5225)
  t338 = extract<55:48>(v5225)
  t339 = extract<47:40>(v5225)
  t340 = extract<39:32>(v5225)
  t341 = extract<31:24>(v5225)
  t342 = extract<23:16>(v5225)
  t343 = extract<15:8>(v5225)
  t344 = extract<63:56>(v5238)
  t345 = extract<55:48>(v5238)
  t346 = extract<47:40>(v5238)
  t347 = extract<39:32>(v5238)
  t348 = extract<31:24>(v5238)
  t349 = extract<23:16>(v5238)
  t350 = extract<15:8>(v5238)
  t351 = extract<63:56>(v5277)
  t352 = extract<55:48>(v5277)
  t353 = extract<47:40>(v5277)
  t354 = extract<39:32>(v5277)
  t355 = extract<31:24>(v5277)
  t356 = extract<23:16>(v5277)
  t357 = extract<15:8>(v5277)
  t358 = (extract<31:0>(v5324) & extract<31:0>(v5090))
  t359 = extract<63:56>(v5334)
  t360 = extract<55:48>(v5334)
  t361 = extract<47:40>(v5334)
  t362 = extract<39:32>(v5334)
  t363 = extract<31:24>(v5326)
  t364 = extract<23:16>(v5326)
  t365 = extract<15:8>(v5326)
  t366 = extract<63:56>(v5527)
  t367 = extract<55:48>(v5527)
  t368 = extract<47:40>(v5527)
  t369 = extract<39:32>(v5527)
  t370 = extract<31:24>(v5527)
  t371 = extract<23:16>(v5527)
  t372 = extract<15:8>(v5527)
  t373 = extract<63:56>(v5760)
  t374 = extract<55:48>(v5760)
  t375 = extract<47:40>(v5760)
  t376 = extract<39:32>(v5760)
  t377 = extract<31:24>(v5760)
  t378 = extract<23:16>(v5760)
  t379 = extract<15:8>(v5760)
  t380 = (extract<31:0>(v6499) & 0x12a2513)
  t381 = (v6483 - v6413)
  t382 = (extract<31:0>(v6492) + zext<?>(v6516))
  t383 = (v6483 - v6531)
  t384 = (v6522 - (v6506 + zext<?>(v6540)))
  t385 = (v6546 + 0x8951289)
  t386 = extract<63:56>(v6695)
  t387 = extract<55:48>(v6695)
  t388 = extract<47:40>(v6695)
  t389 = extract<39:32>(v6695)
  t390 = extract<31:24>(v6695)
  t391 = extract<23:16>(v6695)
  t392 = extract<15:8>(v6695)
  t393 = extract<63:56>(v6774)
  t394 = extract<55:48>(v6774)
  t395 = extract<47:40>(v6774)
  t396 = extract<39:32>(v6774)
  t397 = extract<31:24>(v6774)
  t398 = extract<23:16>(v6774)
  t399 = extract<15:8>(v6774)
  t400 = extract<63:56>(v6793)
  t401 = extract<55:48>(v6793)
  t402 = extract<47:40>(v6793)
  t403 = extract<39:32>(v6793)
  t404 = extract<31:24>(v6793)
  t405 = extract<23:16>(v6793)
  t406 = extract<15:8>(v6793)
  t407 = extract<63:56>(v6959)
  t408 = extract<55:48>(v6959)
  t409 = extract<47:40>(v6959)
  t410 = extract<39:32>(v6959)
  t411 = extract<31:24>(v6959)
  t412 = extract<23:16>(v6959)
  t413 = extract<15:8>(v6959)
  t414 = extract<63:56>(v7087)
  t415 = extract<55:48>(v7087)
  t416 = extract<47:40>(v7087)
  t417 = extract<39:32>(v7087)
  t418 = extract<31:24>(v7087)
  t419 = extract<23:16>(v7087)
  t420 = extract<15:8>(v7087)
  t421 = extract<63:56>(v7207)
  t422 = extract<55:48>(v7207)
  t423 = extract<47:40>(v7207)
  t424 = extract<39:32>(v7207)
  t425 = extract<31:24>(v7207)
  t426 = extract<23:16>(v7207)
  t427 = extract<15:8>(v7207)
  t428 = extract<63:56>(v7226)
  t429 = extract<55:48>(v7226)
  t430 = extract<47:40>(v7226)
  t431 = extract<39:32>(v7226)
  t432 = extract<31:24>(v7226)
  t433 = extract<23:16>(v7226)
  t434 = extract<15:8>(v7226)
  t435 = extract<63:56>(v7355)
  t436 = extract<55:48>(v7355)
  t437 = extract<47:40>(v7355)
  t438 = extract<39:32>(v7355)
  t439 = extract<31:24>(v7355)
  t440 = extract<23:16>(v7355)
  t441 = extract<15:8>(v7355)
  t442 = extract<63:56>(v7587)
  t443 = extract<55:48>(v7587)
  t444 = extract<47:40>(v7587)
  t445 = extract<39:32>(v7587)
  t446 = extract<31:24>(v7587)
  t447 = extract<23:16>(v7587)
  t448 = extract<15:8>(v7587)
  t449 = extract<63:56>(v7754)
  t450 = extract<55:48>(v7754)
  t451 = extract<47:40>(v7754)
  t452 = extract<39:32>(v7754)
  t453 = extract<31:24>(v7754)
  t454 = extract<23:16>(v7754)
  t455 = extract<15:8>(v7754)
  t456 = extract<63:56>(v8015)
  t457 = extract<55:48>(v8015)
  t458 = extract<47:40>(v8015)
  t459 = extract<39:32>(v8015)
  t460 = extract<31:24>(v8015)
  t461 = extract<23:16>(v8015)
  t462 = extract<15:8>(v8015)
  t463 = extract<63:56>(v8023)
  t464 = extract<55:48>(v8023)
  t465 = extract<47:40>(v8023)
  t466 = extract<39:32>(v8023)
  t467 = extract<31:24>(v8023)
  t468 = extract<23:16>(v8023)
  t469 = extract<15:8>(v8023)
  t470 = extract<63:56>(v8055)
  t471 = extract<55:48>(v8055)
  t472 = extract<47:40>(v8055)
  t473 = extract<39:32>(v8055)
  t474 = extract<31:24>(v8055)
  t475 = extract<23:16>(v8055)
  t476 = extract<15:8>(v8055)
  t477 = extract<63:56>(v8053)
  t478 = extract<55:48>(v8053)
  t479 = extract<47:40>(v8053)
  t480 = extract<39:32>(v8053)
  t481 = extract<31:24>(v8053)
  t482 = extract<23:16>(v8053)
  t483 = extract<15:8>(v8053)
  t484 = extract<7:0>(v8235)
  t485 = (0x2 * extract<7:0>(v8235))
  t486 = (0x3 * extract<7:0>(v8235))
  t487 = (0x4 * extract<7:0>(v8235))
  t488 = (0x5 * extract<7:0>(v8235))
  t489 = (0x6 * extract<7:0>(v8235))
  t490 = (0x7 * extract<7:0>(v8235))
  t491 = (0x8 * extract<7:0>(v8235))
  t492 = (0x9 * extract<7:0>(v8235))
  t493 = (0xa * extract<7:0>(v8235))
  t494 = (0xb * extract<7:0>(v8235))
  t495 = (0xc * extract<7:0>(v8235))
  t496 = (0xd * extract<7:0>(v8235))
  t497 = (0xe * extract<7:0>(v8235))
  t498 = (0xf * extract<7:0>(v8235))
  t499 = (0x10 * extract<7:0>(v8235))
  t500 = (0x11 * extract<7:0>(v8235))
  t501 = (0x12 * extract<7:0>(v8235))
  t502 = (0x13 * extract<7:0>(v8235))
  t503 = (0x14 * extract<7:0>(v8235))
  t504 = (0x15 * extract<7:0>(v8235))
  t505 = (0x16 * extract<7:0>(v8235))
  t506 = (0x17 * extract<7:0>(v8235))
  t507 = (0x18 * extract<7:0>(v8235))
  t508 = (0x19 * extract<7:0>(v8235))
  t509 = (0x1a * extract<7:0>(v8235))
  t510 = (0x1b * extract<7:0>(v8235))
  t511 = (0x1c * extract<7:0>(v8235))
  t512 = (0x1d * extract<7:0>(v8235))
  t513 = (0x1e * extract<7:0>(v8235))
  t514 = (0x1f * extract<7:0>(v8235))
  t515 = (0x20 * extract<7:0>(v8235))
  t516 = (0x21 * extract<7:0>(v8235))
  t517 = (0x22 * extract<7:0>(v8235))
  t518 = (0x23 * extract<7:0>(v8235))
  t519 = (0x24 * extract<7:0>(v8235))
  t520 = (0x25 * extract<7:0>(v8235))
  t521 = (0x26 * extract<7:0>(v8235))
  t522 = (0x27 * extract<7:0>(v8235))
  t523 = (0x28 * extract<7:0>(v8235))
  t524 = (0x29 * extract<7:0>(v8235))
  t525 = (0x2a * extract<7:0>(v8235))
  t526 = (0x2b * extract<7:0>(v8235))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421ed8b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ed0ca2: mov rbp, rsp
    rbp = v2770;

    // 0x140ed0cb1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140ed0ce0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140ed0cfe: mov rbx, rdx
    rbx = v2870;

    // 0x140ed0d13: mov rsi, rdx
    rsi = v2891;

    // 0x140ed0d41: imul rcx, rsi
    rcx = v2935;

    // 0x140ed0d59: mov rdx, r10
    rdx = v2792;

    // 0x140ed0d63: mov rcx, rdx
    rcx = v2985;

    // 0x140ed0d6a: mov r8, rdx
    r8 = v2985;

    // 0x140ed0d77: mov r11, r8
    r11 = v3014;

    // 0x140ed0d84: mov r9, r10
    r9 = v2792;

    // 0x140ed0d8e: mov rcx, r9
    rcx = v3034;

    // 0x140ed0d95: mov rdx, r9
    rdx = v3034;

    // 0x140ed0d9c: shr rdx, cl
    rdx = v3049;

    // 0x140ed0dbb: mov r8, r10
    r8 = v2792;

    // 0x140ed0dc5: mov rcx, r8
    rcx = v3107;

    // 0x140ed0dcc: mov r9, r8
    r9 = v3107;

    // 0x140ed0dd3: shr r9, cl
    r9 = v3122;

    // 0x140ed0e0b: mov r8, r10
    r8 = v2792;

    // 0x140ed0e15: mov rcx, r8
    rcx = v3201;

    // 0x140ed0e1c: mov r9, r8
    r9 = v3201;

    // 0x140ed0e4e: mov r9, rdx
    r9 = v3291;

    // 0x140ed0e51: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140ed0e63: mov r8, rax
    r8 = v3295;

    // 0x140ed0e66: mov r11, rax
    r11 = v3295;

    // 0x140ed0e69: xor r8, rdx
    r8 = t1;

    // 0x140ed0e6c: imul r8, rdx
    r8 = t2;

    // 0x140ed0e70: mov rcx, r8
    rcx = v3310;

    // 0x140ed0e73: shr rcx, 0x3c
    rcx = t3;

    // 0x140ed0e77: mov rax, r8
    rax = v3310;

    // 0x140ed0e7a: shr rax, 0x20
    rax = t4;

    // 0x140ed0e7e: shr rax, cl
    rax = t5;

    // 0x140ed0e81: xor rax, r8
    rax = t6;

    // 0x140ed0e8e: mov r15, r11
    r15 = v3301;

    // 0x140ed0e91: xor r15, r8
    r15 = t7;

    // 0x140ed0e94: imul r15, r8
    r15 = t8;

    // 0x140ed0e98: mov rcx, r15
    rcx = v3357;

    // 0x140ed0e9b: shr rcx, 0x3c
    rcx = t9;

    // 0x140ed0e9f: mov rdi, r15
    rdi = v3357;

    // 0x140ed0ea2: shr rdi, 0x20
    rdi = t10;

    // 0x140ed0ea6: shr rdi, cl
    rdi = t11;

    // 0x140ed0ea9: imul rax, rdx
    rax = t12;

    // 0x140ed0ead: xor rdi, r15
    rdi = t13;

    // 0x140ed0eb0: imul rdi, r8
    rdi = t14;

    // 0x140ed0eb4: xor rax, rdi
    rax = t15;

    // 0x140ed0ec1: mov r8, r11
    r8 = v3301;

    // 0x140ed0ecb: xor r8, rdx
    r8 = t16;

    // 0x140ed0ece: imul r8, rdx
    r8 = t17;

    // 0x140ed0ed2: mov rcx, r8
    rcx = v3430;

    // 0x140ed0ed5: shr rcx, 0x3c
    rcx = t18;

    // 0x140ed0ed9: mov r15, r8
    r15 = v3430;

    // 0x140ed0edc: shr r15, 0x20
    r15 = t19;

    // 0x140ed0ee0: shr r15, cl
    r15 = t20;

    // 0x140ed0eed: xor rcx, rax
    rcx = t21;

    // 0x140ed0ef0: xor r15, r8
    r15 = t22;

    // 0x140ed0ef3: imul r15, rdx
    r15 = t23;

    // 0x140ed0ef7: xor r15, rdi
    r15 = t24;

    // 0x140ed0f08: xor rax, r15
    rax = t25;

    // 0x140ed0f0b: or rax, rcx
    rax = t26;

    // 0x140ed0f18: mov r8, r11
    r8 = v3301;

    // 0x140ed0f1b: xor r8, rdx
    r8 = t27;

    // 0x140ed0f1e: imul r8, rdx
    r8 = t28;

    // 0x140ed0f22: mov rcx, r8
    rcx = v3524;

    // 0x140ed0f25: shr rcx, 0x3c
    rcx = t29;

    // 0x140ed0f29: mov r15, r8
    r15 = v3524;

    // 0x140ed0f2c: shr r15, 0x20
    r15 = t30;

    // 0x140ed0f30: shr r15, cl
    r15 = t31;

    // 0x140ed0f33: xor r15, r8
    r15 = t32;

    // 0x140ed0f36: imul r15, rdx
    r15 = t33;

    // 0x140ed0f3a: xor r15, rdi
    r15 = t34;

    // 0x140ed0f47: xor rcx, r15
    rcx = t35;

    // 0x140ed0f4d: mov rdi, rsi
    rdi = v2893;

    // 0x140ed0f50: mov r10, r9
    r10 = v3580;

    // 0x140ed0f5e: or rcx, rax
    rcx = t36;

    // 0x140ed0f61: sete sil
    rsi = t37;

    // 0x140ed0f69: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140ed0f7b: mov rsi, r12
    rsi = v2673;

    // 0x140ed0f82: mov r12, rcx
    r12 = v3638;

    // 0x140ed0f85: mov r9, rcx
    r9 = v3638;

    // 0x140ed0f88: xor r12, rax
    r12 = v3640;

    // 0x140ed0f8f: mov rcx, r12
    rcx = v3666;

    // 0x140ed0f96: mov r15, r12
    r15 = v3666;

    // 0x140ed0faa: mov r8, r9
    r8 = v3657;

    // 0x140ed0fad: xor r8, r13
    r8 = v3695;

    // 0x140ed0fb4: mov rcx, r8
    rcx = v3706;

    // 0x140ed0fbb: mov r11, r8
    r11 = v3706;

    // 0x140ed0fed: mov r15, r9
    r15 = v3657;

    // 0x140ed0ff4: xor r15, r8
    r15 = v3773;

    // 0x140ed0ffb: mov rcx, r15
    rcx = v3795;

    // 0x140ed1002: mov r12, r15
    r12 = v3795;

    // 0x140ed1031: mov r12, r9
    r12 = v3657;

    // 0x140ed1034: xor r12, r8
    r12 = v3862;

    // 0x140ed103b: mov rcx, r12
    rcx = v3873;

    // 0x140ed1042: mov r13, r12
    r13 = v3873;

    // 0x140ed1066: mov r8, qword ptr [rbp - 0x40]
    r8 = v3625;

    // 0x140ed106d: mov r13, rbx
    r13 = v2872;

    // 0x140ed1074: mov r9, qword ptr [rbp - 0x18]
    r9 = v2827;

    // 0x140ed1089: mov r15, r10
    r15 = v3589;

    // 0x140ed108c: or r15, qword ptr [rbp - 0x38]
    r15 = v3259;

    // 0x140ed109e: mov r10, r15
    r10 = v3982;

    // 0x140ed10a1: or r10, rdx
    r10 = v4013;

    // 0x140ed10bf: or rcx, rax
    rcx = v4033;

    // 0x140ed10c2: or rcx, r8
    rcx = v3938;

    // 0x140ed10c9: or r10, rcx
    r10 = v4015;

    // 0x140ed10dd: imul rax, r10
    rax = v4107;

    // 0x140ed10f8: imul rax, r10
    rax = v4123;

    // 0x140ed1116: mov r15, qword ptr [rsi + 0xc0]
    r15 = v2390;

    // 0x140ed1127: mov rdx, rcx
    rdx = v4152;

    // 0x140ed113a: imul r8, rdi
    r8 = v4172;

    // 0x140ed1151: mov r10, qword ptr [rbp - 0x20]
    r10 = v2840;

    // 0x140ed1155: mov r8, r10
    r8 = v4209;

    // 0x140ed117b: imul rdx, rdi
    rdx = v4248;

    // 0x140ed11a3: add rax, r8
    rax = v4305;

    // 0x140ed11d7: imul rax, rdi
    rax = v4364;

    // 0x140ed11ff: mov r8, r13
    r8 = v3945;

    // 0x140ed1202: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2906;

    // 0x140ed1209: sub rcx, rdx
    rcx = v4419;

    // 0x140ed120c: mov rsi, rcx
    rsi = v4427;

    // 0x140ed121f: add rax, rdx
    rax = v4447;

    // 0x140ed1222: mov r13, qword ptr [rbp - 0x18]
    r13 = v2827;

    // 0x140ed122a: add rax, rcx
    rax = v4455;

    // 0x140ed125e: imul rsi, rdi
    rsi = v4516;

    // 0x140ed1299: add rax, rdi
    rax = v4585;

    // 0x140ed12ca: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x140ed12ce: imul r12, qword ptr [r9 + 0x50]
    r12 = v2054;

    // 0x140ed12da: imul r11, qword ptr [r9 + 0x120]
    r11 = v2057;

    // 0x140ed1308: mov r15, r14
    r15 = v2794;

    // 0x140ed132d: mov rcx, qword ptr [r9 + 0xf8]
    rcx = v2053;

    // 0x140ed1345: imul rdi, rcx
    rdi = t38;

    // 0x140ed1353: mov rdx, rdi
    rdx = v4791;

    // 0x140ed1356: mov r10, rdi
    r10 = v4791;

    // 0x140ed1359: xor rdx, rsi
    rdx = t39;

    // 0x140ed135c: imul rdx, rsi
    rdx = t40;

    // 0x140ed1360: mov rcx, rdx
    rcx = v4808;

    // 0x140ed1363: shr rcx, 0x3c
    rcx = t41;

    // 0x140ed1367: mov rdi, rdx
    rdi = v4808;

    // 0x140ed136a: shr rdi, 0x20
    rdi = t42;

    // 0x140ed136e: shr rdi, cl
    rdi = t43;

    // 0x140ed1371: xor rdi, rdx
    rdi = t44;

    // 0x140ed1374: mov r14, rdi
    r14 = v4837;

    // 0x140ed1381: mov r8, r10
    r8 = v4799;

    // 0x140ed1384: xor r8, rdi
    r8 = t45;

    // 0x140ed1387: imul r8, rdi
    r8 = t46;

    // 0x140ed138b: mov rcx, r8
    rcx = v4857;

    // 0x140ed138e: shr rcx, 0x3c
    rcx = t47;

    // 0x140ed1392: mov rdx, r8
    rdx = v4857;

    // 0x140ed1395: shr rdx, 0x20
    rdx = t48;

    // 0x140ed1399: shr rdx, cl
    rdx = t49;

    // 0x140ed139c: imul r14, rsi
    r14 = t50;

    // 0x140ed13a0: xor rdx, r8
    rdx = t51;

    // 0x140ed13a3: imul rdx, rdi
    rdx = t52;

    // 0x140ed13b1: mov rdi, r10
    rdi = v4799;

    // 0x140ed13b4: mov r11, r10
    r11 = v4799;

    // 0x140ed13b7: xor rdi, rsi
    rdi = t53;

    // 0x140ed13ba: imul rdi, rsi
    rdi = t54;

    // 0x140ed13be: mov rcx, rdi
    rcx = v4914;

    // 0x140ed13c1: shr rcx, 0x3c
    rcx = t55;

    // 0x140ed13c5: mov r8, rdi
    r8 = v4914;

    // 0x140ed13c8: shr r8, 0x20
    r8 = t56;

    // 0x140ed13cc: shr r8, cl
    r8 = t57;

    // 0x140ed13cf: xor r8, rdi
    r8 = t58;

    // 0x140ed13d2: imul r8, rsi
    r8 = t59;

    // 0x140ed13d6: xor r8, rdx
    r8 = t60;

    // 0x140ed13e3: xor r10, r8
    r10 = t61;

    // 0x140ed13f0: mov rdi, r11
    rdi = v4905;

    // 0x140ed13fa: xor rdi, rsi
    rdi = t62;

    // 0x140ed13fd: imul rdi, rsi
    rdi = t63;

    // 0x140ed1401: mov rcx, rdi
    rcx = v4992;

    // 0x140ed1404: shr rcx, 0x3c
    rcx = t64;

    // 0x140ed1408: mov r8, rdi
    r8 = v4992;

    // 0x140ed140b: shr r8, 0x20
    r8 = t65;

    // 0x140ed140f: shr r8, cl
    r8 = t66;

    // 0x140ed1412: xor r8, rdi
    r8 = t67;

    // 0x140ed1415: imul r8, rsi
    r8 = t68;

    // 0x140ed1419: xor r8, rdx
    r8 = t69;

    // 0x140ed1426: xor rcx, r8
    rcx = t70;

    // 0x140ed1429: xor r14, rdx
    r14 = t71;

    // 0x140ed143d: add rsi, r14
    rsi = t72;

    // 0x140ed1442: or rcx, r10
    rcx = t73;

    // 0x140ed1445: sete dil
    rdi = t74;

    // 0x140ed1453: mov r10, r11
    r10 = v4905;

    // 0x140ed1456: xor r10, r8
    r10 = t75;

    // 0x140ed1459: imul r10, r8
    r10 = t76;

    // 0x140ed145d: mov rcx, r10
    rcx = v5103;

    // 0x140ed1460: shr rcx, 0x3c
    rcx = t77;

    // 0x140ed1464: mov r14, r10
    r14 = v5103;

    // 0x140ed1467: shr r14, 0x20
    r14 = t78;

    // 0x140ed146b: shr r14, cl
    r14 = t79;

    // 0x140ed146e: xor r14, r10
    r14 = t80;

    // 0x140ed1471: imul r14, r8
    r14 = t81;

    // 0x140ed1475: xor r14, rdx
    r14 = t82;

    // 0x140ed1485: mov r10, qword ptr [r9]
    r10 = v2710;

    // 0x140ed148f: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x140ed149a: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x140ed14a5: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x140ed14b3: mov rax, qword ptr [r9 + 0x100]
    rax = v2055;

    // 0x140ed14c1: mov rax, qword ptr [r9 + 0x150]
    rax = v2403;

    // 0x140ed14cf: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140ed14f9: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x140ed1511: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2955;

    // 0x140ed153a: sete al
    rax = t83;

    // 0x140ed153d: and eax, edi
    rax = t84;

    // 0x140ed153f: mov rdi, rax
    rdi = v5327;

    // 0x140ed154c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2792;

    // 0x140ed1557: mov rcx, rdx
    rcx = v5347;

    // 0x140ed155e: mov r8, rdx
    r8 = v5347;

    // 0x140ed1573: mov rcx, r8
    rcx = v5387;

    // 0x140ed157a: imul rsi, rdi
    rsi = t85;

    // 0x140ed157e: mov r11, rdi
    r11 = v5334;

    // 0x140ed158f: sub rdx, rsi
    rdx = t86;

    // 0x140ed1592: imul rdx, qword ptr [rbp - 0x38]
    rdx = v5426;

    // 0x140ed1597: add rdx, rsi
    rdx = t87;

    // 0x140ed159a: sub rcx, rdx
    rcx = t88;

    // 0x140ed15a7: add rax, rcx
    rax = t89;

    // 0x140ed15b4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3301;

    // 0x140ed15bb: xor rdi, rsi
    rdi = t90;

    // 0x140ed15be: imul rdi, rsi
    rdi = t91;

    // 0x140ed15c2: mov rcx, rdi
    rcx = v5475;

    // 0x140ed15c5: shr rcx, 0x3c
    rcx = t92;

    // 0x140ed15c9: mov r8, rdi
    r8 = v5475;

    // 0x140ed15cc: shr r8, 0x20
    r8 = t93;

    // 0x140ed15d0: shr r8, cl
    r8 = t94;

    // 0x140ed15d8: add rax, rdx
    rax = v5438;

    // 0x140ed15db: xor r8, rdi
    r8 = t95;

    // 0x140ed15de: imul r8, rsi
    r8 = t96;

    // 0x140ed15e2: xor r8, qword ptr [rbp - 0x50]
    r8 = t97;

    // 0x140ed15f4: sub rdx, rax
    rdx = t98;

    // 0x140ed15fc: mov rsi, r8
    rsi = v5527;

    // 0x140ed15ff: sub rsi, rax
    rsi = t99;

    // 0x140ed1602: sub rsi, rdx
    rsi = v5561;

    // 0x140ed160f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3657;

    // 0x140ed1613: mov r8, rbx
    r8 = v5579;

    // 0x140ed1616: xor r8, rdi
    r8 = v5577;

    // 0x140ed161d: mov rcx, r8
    rcx = v5590;

    // 0x140ed1624: mov r9, r8
    r9 = v5590;

    // 0x140ed1638: add rcx, rsi
    rcx = t100;

    // 0x140ed1653: add rsi, rax
    rsi = v5508;

    // 0x140ed1656: mov rdi, r9
    rdi = v5640;

    // 0x140ed1659: sub rdi, rax
    rdi = t101;

    // 0x140ed165c: sub rdi, rdx
    rdi = v5674;

    // 0x140ed165f: sub rdi, rcx
    rdi = v5682;

    // 0x140ed166c: sub rax, rsi
    rax = t102;

    // 0x140ed1677: sub rdi, rax
    rdi = v5690;

    // 0x140ed1684: add rcx, rdi
    rcx = t103;

    // 0x140ed1687: add rsi, r10
    rsi = t104;

    // 0x140ed168a: add rsi, rax
    rsi = v5730;

    // 0x140ed1697: add rax, rsi
    rax = t105;

    // 0x140ed16a2: add rax, rcx
    rax = v5748;

    // 0x140ed16b2: mov rax, r14
    rax = v5309;

    // 0x140ed16b8: mov rcx, r11
    rcx = v5411;

    // 0x140ed16db: add rdx, rax
    rdx = v5798;

    // 0x140ed16e5: sub rsi, rax
    rsi = v5819;

    // 0x140ed16f4: mov rsi, rbx
    rsi = v5579;

    // 0x140ed16f7: mov rcx, rbx
    rcx = v5579;

    // 0x140ed1716: mov rcx, rdi
    rcx = v5903;

    // 0x140ed1724: mov r15, r11
    r15 = v5916;

    // 0x140ed172b: add r15, rax
    r15 = v5888;

    // 0x140ed172e: mov r12, r15
    r12 = v5929;

    // 0x140ed1731: add r15, rcx
    r15 = v5909;

    // 0x140ed1741: mov r9, r15
    r9 = v5939;

    // 0x140ed1778: mov r10, r9
    r10 = v5958;

    // 0x140ed17b6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3657;

    // 0x140ed1824: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4317;

    // 0x140ed185c: mov r12, qword ptr [rbp - 0x88]
    r12 = v3301;

    // 0x140ed1863: and rcx, r12
    rcx = t106;

    // 0x140ed1866: add rcx, rcx
    rcx = t107;

    // 0x140ed1873: lea rdx, [r12 + r9]
    rdx = t108;

    // 0x140ed1877: mov r10, rdx
    r10 = v6415;

    // 0x140ed187a: sub rdx, rcx
    rdx = t109;

    // 0x140ed187d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5842;

    // 0x140ed1884: lea rdi, [rbx + r14]
    rdi = v6387;

    // 0x140ed1888: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6429;

    // 0x140ed188d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5823;

    // 0x140ed1894: add r8, rdi
    r8 = v6431;

    // 0x140ed1897: mov rax, qword ptr [rbp - 0xd8]
    rax = v5173;

    // 0x140ed189e: add rax, rbx
    rax = v6445;

    // 0x140ed18a1: sub rax, rdi
    rax = t110;

    // 0x140ed18a4: mov rcx, rax
    rcx = v6455;

    // 0x140ed18a7: mov r13, rax
    r13 = v6455;

    // 0x140ed18aa: mov r15, qword ptr [rbp - 0x68]
    r15 = v3580;

    // 0x140ed18b2: add r8, rcx
    r8 = v6437;

    // 0x140ed18bf: and r10, r11
    r10 = t111;

    // 0x140ed18c2: mov rsi, r12
    rsi = v6396;

    // 0x140ed18c5: shr rsi, 0x24
    rsi = t112;

    // 0x140ed18c9: shr r12, 0x23
    r12 = t113;

    // 0x140ed18cd: and r12d, 0x12a2513
    r12 = t114;

    // 0x140ed18d7: adc esi, 0
    rsi = t115;

    // 0x140ed18da: and rdx, r11
    rdx = t116;

    // 0x140ed18e0: sbb esi, r12d
    rsi = t117;

    // 0x140ed18ed: mov rax, qword ptr [rbp - 0x138]
    rax = v4469;

    // 0x140ed18f4: mov r10, qword ptr [rbp - 0x108]
    r10 = v4593;

    // 0x140ed1913: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4681;

    // 0x140ed191f: add esi, 0x8951289
    rsi = t118;

    // 0x140ed1925: shl rsi, 0x24
    rsi = t119;

    // 0x140ed1929: add rsi, rdx
    rsi = t120;

    // 0x140ed192c: add rsi, rbx
    rsi = v6617;

    // 0x140ed192f: sub rsi, rdi
    rsi = t121;

    // 0x140ed1932: sub rsi, rcx
    rsi = v6633;

    // 0x140ed1935: sub r13, rcx
    r13 = v6465;

    // 0x140ed1938: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4000;

    // 0x140ed1940: add r8, rsi
    r8 = v6473;

    // 0x140ed1943: sub r13, rsi
    r13 = v6649;

    // 0x140ed1946: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4071;

    // 0x140ed194e: add r13, r8
    r13 = v6663;

    // 0x140ed1951: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x140ed1955: mov rax, qword ptr [rbp - 0x28]
    rax = v5760;

    // 0x140ed1962: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6340;

    // 0x140ed1966: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5225;

    // 0x140ed196d: sub rcx, rdx
    rcx = t122;

    // 0x140ed1970: imul rcx, qword ptr [rbp - 0x180]
    rcx = v6723;

    // 0x140ed1978: mov rax, qword ptr [rbp - 0xe8]
    rax = v5186;

    // 0x140ed197f: sub rax, rdx
    rax = t123;

    // 0x140ed1982: add rdx, rcx
    rdx = t124;

    // 0x140ed1985: sub rax, rcx
    rax = t125;

    // 0x140ed1988: mov rcx, rsi
    rcx = v6679;

    // 0x140ed198b: or rcx, rdi
    rcx = v6657;

    // 0x140ed1992: add rax, rdx
    rax = v6745;

    // 0x140ed199a: mov rax, qword ptr [rbp - 0x140]
    rax = v4651;

    // 0x140ed19a6: mov rax, qword ptr [rbp - 0xc8]
    rax = v5309;

    // 0x140ed19ad: mov rdx, rax
    rdx = v6806;

    // 0x140ed19cb: and r9, r10
    r9 = v6830;

    // 0x140ed19eb: or r11, rax
    r11 = v6864;

    // 0x140ed19ee: mov rdx, r11
    rdx = v6902;

    // 0x140ed1a04: add rsi, r11
    rsi = v6902;

    // 0x140ed1a07: mov rax, qword ptr [rbp - 0xf0]
    rax = v5199;

    // 0x140ed1a0e: sub rax, r11
    rax = v6929;

    // 0x140ed1a1f: add rdi, rax
    rdi = v6931;

    // 0x140ed1a22: mov r11, qword ptr [rbp - 0x188]
    r11 = v4089;

    // 0x140ed1a29: imul rdi, r11
    rdi = v6945;

    // 0x140ed1a2d: add rdi, rsi
    rdi = v6955;

    // 0x140ed1a42: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2794;

    // 0x140ed1a5c: add rsi, qword ptr [rbp - 0x60]
    rsi = v6991;

    // 0x140ed1a60: mov r10, qword ptr [rbp - 0x38]
    r10 = v3259;

    // 0x140ed1a64: imul r14, r10
    r14 = v6999;

    // 0x140ed1a68: or rcx, r15
    rcx = v6467;

    // 0x140ed1a82: add rcx, rsi
    rcx = v7050;

    // 0x140ed1a97: imul rcx, qword ptr [rbp - 0x158]
    rcx = t126;

    // 0x140ed1a9f: imul rcx, r11
    rcx = v7079;

    // 0x140ed1aa3: add rcx, qword ptr [rbp - 0x110]
    rcx = t127;

    // 0x140ed1ac0: mov rax, qword ptr [rbp - 0x100]
    rax = v5212;

    // 0x140ed1ac7: imul rsi, rax
    rsi = t128;

    // 0x140ed1acb: mov r11, qword ptr [rbp - 0x40]
    r11 = v3938;

    // 0x140ed1acf: mov rdi, r11
    rdi = v7116;

    // 0x140ed1ad2: mov r15, qword ptr [rbp - 0x190]
    r15 = v4015;

    // 0x140ed1ad9: or rdi, r15
    rdi = v7120;

    // 0x140ed1adc: imul rdi, rax
    rdi = v7110;

    // 0x140ed1aea: mov r8, rdi
    r8 = v7129;

    // 0x140ed1aed: imul r8, rcx
    r8 = t129;

    // 0x140ed1af1: add r8, rsi
    r8 = t130;

    // 0x140ed1af4: imul rdi, rdx
    rdi = t131;

    // 0x140ed1b02: imul rdx, rax
    rdx = t132;

    // 0x140ed1b06: add rdx, rdi
    rdx = t133;

    // 0x140ed1b09: imul rcx, rax
    rcx = t134;

    // 0x140ed1b0d: add rcx, rdi
    rcx = t135;

    // 0x140ed1b10: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4051;

    // 0x140ed1b1b: add r8, rdx
    r8 = v7141;

    // 0x140ed1b1e: sub rcx, rdx
    rcx = v7171;

    // 0x140ed1b21: mov r13, qword ptr [rbp - 0x98]
    r13 = v4033;

    // 0x140ed1b2c: add rcx, r8
    rcx = v7185;

    // 0x140ed1b37: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4666;

    // 0x140ed1b46: mov r8, qword ptr [rbp - 0x130]
    r8 = v5238;

    // 0x140ed1b4d: mov rdx, r8
    rdx = v7239;

    // 0x140ed1b50: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5294;

    // 0x140ed1b57: sub rdx, rsi
    rdx = v7241;

    // 0x140ed1b5a: mov rdi, r15
    rdi = v7120;

    // 0x140ed1b5d: imul rdi, rdx
    rdi = v7245;

    // 0x140ed1b6b: imul rcx, r8
    rcx = t136;

    // 0x140ed1b6f: sub rcx, rsi
    rcx = v7261;

    // 0x140ed1b72: add rsi, rdi
    rsi = v7255;

    // 0x140ed1b75: sub rcx, rdi
    rcx = t137;

    // 0x140ed1b78: sub rdx, rdi
    rdx = t138;

    // 0x140ed1b7b: mov rdi, rcx
    rdi = v7281;

    // 0x140ed1b82: mov r15, r11
    r15 = v7116;

    // 0x140ed1b85: add rsi, rdi
    rsi = v7273;

    // 0x140ed1b88: sub rdx, rdi
    rdx = v7289;

    // 0x140ed1b8b: sub rcx, rdi
    rcx = v7281;

    // 0x140ed1b92: add rsi, rdx
    rsi = v7305;

    // 0x140ed1b95: sub rcx, rdx
    rcx = v7321;

    // 0x140ed1b98: mov r11, r13
    r11 = v7201;

    // 0x140ed1b9f: add rcx, rsi
    rcx = v7333;

    // 0x140ed1ba2: mov r13, qword ptr [rbp - 0x148]
    r13 = v5264;

    // 0x140ed1bba: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5251;

    // 0x140ed1bea: or rcx, r11
    rcx = v7427;

    // 0x140ed1bf1: imul rcx, rsi
    rcx = v7387;

    // 0x140ed1c0d: mov rcx, rax
    rcx = v7110;

    // 0x140ed1c10: mov rax, qword ptr [rbp - 0x10]
    rax = v6340;

    // 0x140ed1c14: sub rcx, rax
    rcx = v7487;

    // 0x140ed1c17: imul rcx, r10
    rcx = v7491;

    // 0x140ed1c1b: add rcx, rax
    rcx = v7499;

    // 0x140ed1c1e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5277;

    // 0x140ed1c25: sub rdx, rcx
    rdx = t139;

    // 0x140ed1c28: mov rax, rdx
    rax = v7513;

    // 0x140ed1c2b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3580;

    // 0x140ed1c33: sub r8, rcx
    r8 = t140;

    // 0x140ed1c36: add rcx, rax
    rcx = v7503;

    // 0x140ed1c39: sub r8, rax
    r8 = v7529;

    // 0x140ed1c3c: sub rdx, rax
    rdx = v7513;

    // 0x140ed1c3f: mov r9, qword ptr [rbp - 0x70]
    r9 = v4000;

    // 0x140ed1c47: add rcx, r8
    rcx = v7537;

    // 0x140ed1c4a: sub rdx, r8
    rdx = v7553;

    // 0x140ed1c52: add rdx, rcx
    rdx = v7567;

    // 0x140ed1c5d: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5048;

    // 0x140ed1c64: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5387;

    // 0x140ed1c68: sub rdx, rcx
    rdx = t141;

    // 0x140ed1c75: add rax, rdx
    rax = t142;

    // 0x140ed1c7c: add rax, rcx
    rax = v7606;

    // 0x140ed1c7f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5527;

    // 0x140ed1c83: sub rdx, rax
    rdx = t143;

    // 0x140ed1c90: add rcx, rdx
    rcx = t144;

    // 0x140ed1c97: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5640;

    // 0x140ed1c9b: sub rdx, rax
    rdx = t145;

    // 0x140ed1c9e: add rax, rcx
    rax = v7632;

    // 0x140ed1ca1: sub rdx, rcx
    rdx = v7666;

    // 0x140ed1cae: sub rcx, rax
    rcx = t146;

    // 0x140ed1cb5: sub rdx, rcx
    rdx = v7682;

    // 0x140ed1cb8: mov r8, rdx
    r8 = v7704;

    // 0x140ed1cc5: add rdx, r8
    rdx = t147;

    // 0x140ed1cc8: add rax, qword ptr [rbp - 0x120]
    rax = t148;

    // 0x140ed1cd3: add rax, rcx
    rax = v7724;

    // 0x140ed1ce0: add rcx, rax
    rcx = t149;

    // 0x140ed1ce3: add rcx, rdx
    rcx = v7746;

    // 0x140ed1cf8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5334;

    // 0x140ed1cfc: imul rax, rdx
    rax = t150;

    // 0x140ed1d0a: imul rcx, rdx
    rcx = t151;

    // 0x140ed1d18: add rdx, rcx
    rdx = t152;

    // 0x140ed1d1b: imul rdx, r10
    rdx = v7789;

    // 0x140ed1d1f: sub rcx, rdx
    rcx = t153;

    // 0x140ed1d2c: add rsi, rcx
    rsi = t154;

    // 0x140ed1d33: sub rcx, rsi
    rcx = v7801;

    // 0x140ed1d40: add rdi, rcx
    rdi = t155;

    // 0x140ed1d47: sub rcx, rdi
    rcx = v7823;

    // 0x140ed1d54: lea r9, [rcx + r8]
    r9 = t156;

    // 0x140ed1d5c: sub rcx, r9
    rcx = v7845;

    // 0x140ed1d69: add r10, rcx
    r10 = t157;

    // 0x140ed1d70: sub rcx, r10
    rcx = v7861;

    // 0x140ed1d73: add rcx, r8
    rcx = t158;

    // 0x140ed1d7a: add rax, qword ptr [rbp - 0x198]
    rax = t159;

    // 0x140ed1d81: add rax, rdx
    rax = t160;

    // 0x140ed1d84: add rax, rsi
    rax = v7911;

    // 0x140ed1d87: add rax, rdi
    rax = v7919;

    // 0x140ed1d8a: add rax, r9
    rax = v7927;

    // 0x140ed1d8d: add rax, r10
    rax = v7935;

    // 0x140ed1d90: add rax, rcx
    rax = v7943;

    // 0x140ed1d9d: add rcx, rax
    rcx = t161;

    // 0x140ed1da0: add rcx, qword ptr [rbp - 0x28]
    rcx = t162;

    // 0x140ed1dab: pop rbp
    rbp = v2057;

    // 0x14045b0dd: mov rsp, r12
    rsp = v6693;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6685;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6774;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6793;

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
    r9 = v6959;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7058;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7087;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7207;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7226;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7355;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7587;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fbef: mov rsi, rdx
    rsi = v8059;

    // 0x14008fbf2: mov rax, rcx
    rax = v8003;

    // 0x14008fbf5: movabs rdx, 0xb4b1899036edd059
    rdx = 0xb4b1899036edd059;

    // 0x14008fbff: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008fc09: mov r10, r8
    r10 = v8009;

    // 0x14008fc0c: imul r10, r9
    r10 = t163;

    // 0x14008fc10: mov rbx, r10
    rbx = v8147;

    // 0x14008fc13: shr rbx, 0x20
    rbx = t164;

    // 0x14008fc17: mov rcx, r10
    rcx = v8147;

    // 0x14008fc1a: shr rcx, 0x3c
    rcx = t165;

    // 0x14008fc1e: shr rbx, cl
    rbx = t166;

    // 0x14008fc21: xor rbx, r10
    rbx = t167;

    // 0x14008fc24: imul rbx, r9
    rbx = t168;

    // 0x14008fc28: xor rbx, r8
    rbx = t169;

    // 0x14008fc2e: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fc41: imul rax, rbx
    rax = t170;

    // 0x14008fc4f: xor rdi, r8
    rdi = t171;

    // 0x14008fc52: xor rdi, rax
    rdi = t172;

    // 0x14008fc55: imul rbx, rdx
    rbx = t173;

    // 0x14008fc60: sub rax, rbx
    rax = t174;

    // 0x14008fc63: mov rcx, rdi
    rcx = v8222;

    // 0x14008fc66: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t175;
    *(uint8_t*)0x7fff001fee4e = t176;
    *(uint8_t*)0x7fff001fee4d = t177;
    *(uint8_t*)0x7fff001fee4c = t178;
    *(uint8_t*)0x7fff001fee4b = t179;
    *(uint8_t*)0x7fff001fee4a = t180;
    *(uint8_t*)0x7fff001fee49 = t181;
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
    *(uint8_t*)0x7fff001fee77 = t182;
    *(uint8_t*)0x7fff001fee76 = t183;
    *(uint8_t*)0x7fff001fee75 = t184;
    *(uint8_t*)0x7fff001fee74 = t185;
    *(uint8_t*)0x7fff001fee73 = t186;
    *(uint8_t*)0x7fff001fee72 = t187;
    *(uint8_t*)0x7fff001fee71 = t188;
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
    *(uint8_t*)0x7fff001fee97 = t189;
    *(uint8_t*)0x7fff001fee96 = t190;
    *(uint8_t*)0x7fff001fee95 = t191;
    *(uint8_t*)0x7fff001fee94 = t192;
    *(uint8_t*)0x7fff001fee93 = t193;
    *(uint8_t*)0x7fff001fee92 = t194;
    *(uint8_t*)0x7fff001fee91 = t195;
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
    *(uint8_t*)0x7fff001feecf = t196;
    *(uint8_t*)0x7fff001feece = t197;
    *(uint8_t*)0x7fff001feecd = t198;
    *(uint8_t*)0x7fff001feecc = t199;
    *(uint8_t*)0x7fff001feecb = t200;
    *(uint8_t*)0x7fff001feeca = t201;
    *(uint8_t*)0x7fff001feec9 = t202;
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
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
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
    *(uint8_t*)0x7fff001fef2f = t210;
    *(uint8_t*)0x7fff001fef2e = t211;
    *(uint8_t*)0x7fff001fef2d = t212;
    *(uint8_t*)0x7fff001fef2c = t213;
    *(uint8_t*)0x7fff001fef2b = t214;
    *(uint8_t*)0x7fff001fef2a = t215;
    *(uint8_t*)0x7fff001fef29 = t216;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t217;
    *(uint8_t*)0x7fff001fef3e = t218;
    *(uint8_t*)0x7fff001fef3d = t219;
    *(uint8_t*)0x7fff001fef3c = t220;
    *(uint8_t*)0x7fff001fef3b = t221;
    *(uint8_t*)0x7fff001fef3a = t222;
    *(uint8_t*)0x7fff001fef39 = t223;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t224;
    *(uint8_t*)0x7fff001fef46 = t225;
    *(uint8_t*)0x7fff001fef45 = t226;
    *(uint8_t*)0x7fff001fef44 = t227;
    *(uint8_t*)0x7fff001fef43 = t228;
    *(uint8_t*)0x7fff001fef42 = t229;
    *(uint8_t*)0x7fff001fef41 = t230;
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
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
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
    *(uint8_t*)0x7fff001fef97 = t238;
    *(uint8_t*)0x7fff001fef96 = t239;
    *(uint8_t*)0x7fff001fef95 = t240;
    *(uint8_t*)0x7fff001fef94 = t241;
    *(uint8_t*)0x7fff001fef93 = t242;
    *(uint8_t*)0x7fff001fef92 = t243;
    *(uint8_t*)0x7fff001fef91 = t244;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t245;
    *(uint8_t*)0x7fff001fef9e = t246;
    *(uint8_t*)0x7fff001fef9d = t247;
    *(uint8_t*)0x7fff001fef9c = t248;
    *(uint8_t*)0x7fff001fef9b = t249;
    *(uint8_t*)0x7fff001fef9a = t250;
    *(uint8_t*)0x7fff001fef99 = t251;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t252;
    *(uint8_t*)0x7fff001fefb6 = t253;
    *(uint8_t*)0x7fff001fefb5 = t254;
    *(uint8_t*)0x7fff001fefb4 = t255;
    *(uint8_t*)0x7fff001fefb3 = t256;
    *(uint8_t*)0x7fff001fefb2 = t257;
    *(uint8_t*)0x7fff001fefb1 = t258;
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

    // 0x1403d52bc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421ed8c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421ed8d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ed0ca1: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ed0cc3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x812a5d2c4b8701c5;

    // 0x140ed0cc6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140ed0cd6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x812a5d2c4b8701c6;

    // 0x140ed0cdc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2827;

    // 0x140ed0ce8: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x140ed0cf8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcd0624d9139212e4;

    // 0x140ed0d0d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe7a835c9914ef4;

    // 0x140ed0d2d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2906;

    // 0x140ed0d4b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2955;

    // 0x140ed0db7: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140ed0ded: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3063;

    // 0x140ed0e42: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3259;

    // 0x140ed0ec4: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t259;
    *(uint8_t*)0x7fff001fedae = t260;
    *(uint8_t*)0x7fff001fedad = t261;
    *(uint8_t*)0x7fff001fedac = t262;
    *(uint8_t*)0x7fff001fedab = t263;
    *(uint8_t*)0x7fff001fedaa = t264;
    *(uint8_t*)0x7fff001feda9 = t265;
    *(uint64_t*)0x7fff001feda8 = v3301;

    // 0x140ed0efa: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t266;
    *(uint8_t*)0x7fff001fede6 = t267;
    *(uint8_t*)0x7fff001fede5 = t268;
    *(uint8_t*)0x7fff001fede4 = t269;
    *(uint8_t*)0x7fff001fede3 = t270;
    *(uint8_t*)0x7fff001fede2 = t271;
    *(uint8_t*)0x7fff001fede1 = t272;
    *(uint64_t*)0x7fff001fede0 = v3397;

    // 0x140ed0f53: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3580;

    // 0x140ed0f65: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3625;

    // 0x140ed0f7e: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140ed0ff0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3657;

    // 0x140ed1016: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3753;

    // 0x140ed1070: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3938;

    // 0x140ed1090: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3982;

    // 0x140ed109a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4000;

    // 0x140ed10a4: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4015;

    // 0x140ed10ae: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4033;

    // 0x140ed10b8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4051;

    // 0x140ed10c5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4071;

    // 0x140ed10cc: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4089;

    // 0x140ed1195: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v4148;

    // 0x140ed11a6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x2a;
    *(uint8_t*)0x7fff001fed1e = 0x45;
    *(uint8_t*)0x7fff001fed1d = 0xa5;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0xe8;
    *(uint8_t*)0x7fff001fed1a = 0x1b;
    *(uint8_t*)0x7fff001fed19 = 0x2a;
    *(uint64_t*)0x7fff001fed18 = v4317;

    // 0x140ed122d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xc;
    *(uint8_t*)0x7fff001fecfe = 0x8f;
    *(uint8_t*)0x7fff001fecfd = 0x81;
    *(uint8_t*)0x7fff001fecfc = 0x34;
    *(uint8_t*)0x7fff001fecfb = 0xe2;
    *(uint8_t*)0x7fff001fecfa = 0xe8;
    *(uint8_t*)0x7fff001fecf9 = 0xb9;
    *(uint64_t*)0x7fff001fecf8 = v4469;

    // 0x140ed129c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x8;
    *(uint8_t*)0x7fff001fed29 = 0xfb;
    *(uint64_t*)0x7fff001fed28 = v4593;

    // 0x140ed12d3: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = t273;
    *(uint8_t*)0x7fff001fecf6 = t274;
    *(uint8_t*)0x7fff001fecf5 = t275;
    *(uint8_t*)0x7fff001fecf4 = t276;
    *(uint8_t*)0x7fff001fecf3 = t277;
    *(uint8_t*)0x7fff001fecf2 = t278;
    *(uint8_t*)0x7fff001fecf1 = t279;
    *(uint64_t*)0x7fff001fecf0 = v4651;

    // 0x140ed12e2: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t280;
    *(uint8_t*)0x7fff001fecc6 = t281;
    *(uint8_t*)0x7fff001fecc5 = t282;
    *(uint8_t*)0x7fff001fecc4 = t283;
    *(uint8_t*)0x7fff001fecc3 = t284;
    *(uint8_t*)0x7fff001fecc2 = t285;
    *(uint8_t*)0x7fff001fecc1 = t286;
    *(uint64_t*)0x7fff001fecc0 = v4666;

    // 0x140ed12ed: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4681;

    // 0x140ed1301: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x3b;
    *(uint8_t*)0x7fff001fecbe = 0x9b;
    *(uint8_t*)0x7fff001fecbd = 0xec;
    *(uint8_t*)0x7fff001fecbc = 0xd8;
    *(uint8_t*)0x7fff001fecbb = 0x78;
    *(uint8_t*)0x7fff001fecba = 0x44;
    *(uint8_t*)0x7fff001fecb9 = 0xdf;
    *(uint64_t*)0x7fff001fecb8 = v4698;

    // 0x140ed130b: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x71;
    *(uint8_t*)0x7fff001fed66 = 0x14;
    *(uint8_t*)0x7fff001fed65 = 0x16;
    *(uint8_t*)0x7fff001fed64 = 0xc7;
    *(uint8_t*)0x7fff001fed63 = 0xee;
    *(uint8_t*)0x7fff001fed62 = 0x7f;
    *(uint8_t*)0x7fff001fed61 = 0x4b;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x140ed1321: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x83;
    *(uint8_t*)0x7fff001fee1e = 0x7b;
    *(uint8_t*)0x7fff001fee1d = 0x22;
    *(uint8_t*)0x7fff001fee1c = 0x2d;
    *(uint8_t*)0x7fff001fee1b = 0x17;
    *(uint8_t*)0x7fff001fee1a = 0x2;
    *(uint8_t*)0x7fff001fee19 = 0x24;
    *(uint64_t*)0x7fff001fee18 = v4738;

    // 0x140ed1329: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v4757;

    // 0x140ed1334: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t287;
    *(uint8_t*)0x7fff001fecde = t288;
    *(uint8_t*)0x7fff001fecdd = t289;
    *(uint8_t*)0x7fff001fecdc = t290;
    *(uint8_t*)0x7fff001fecdb = t291;
    *(uint8_t*)0x7fff001fecda = t292;
    *(uint8_t*)0x7fff001fecd9 = t293;
    *(uint64_t*)0x7fff001fecd8 = v4776;

    // 0x140ed13f3: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t294;
    *(uint8_t*)0x7fff001fed26 = t295;
    *(uint8_t*)0x7fff001fed25 = t296;
    *(uint8_t*)0x7fff001fed24 = t297;
    *(uint8_t*)0x7fff001fed23 = t298;
    *(uint8_t*)0x7fff001fed22 = t299;
    *(uint8_t*)0x7fff001fed21 = t300;
    *(uint64_t*)0x7fff001fed20 = v4905;

    // 0x140ed142c: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t301;
    *(uint8_t*)0x7fff001fecce = t302;
    *(uint8_t*)0x7fff001feccd = t303;
    *(uint8_t*)0x7fff001feccc = t304;
    *(uint8_t*)0x7fff001feccb = t305;
    *(uint8_t*)0x7fff001fecca = t306;
    *(uint8_t*)0x7fff001fecc9 = t307;
    *(uint64_t*)0x7fff001fecc8 = v5048;

    // 0x140ed1482: cmp r14, rcx
    *(bytes<0>*)<sym> = t308;

    // 0x140ed1488: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xd1;
    *(uint8_t*)0x7fff001fed16 = 0x3;
    *(uint8_t*)0x7fff001fed15 = 0x51;
    *(uint8_t*)0x7fff001fed14 = 0x75;
    *(uint8_t*)0x7fff001fed13 = 0x27;
    *(uint8_t*)0x7fff001fed12 = 0xb;
    *(uint8_t*)0x7fff001fed11 = 0x92;
    *(uint64_t*)0x7fff001fed10 = v5160;

    // 0x140ed1493: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t309;
    *(uint8_t*)0x7fff001fed5e = t310;
    *(uint8_t*)0x7fff001fed5d = t311;
    *(uint8_t*)0x7fff001fed5c = t312;
    *(uint8_t*)0x7fff001fed5b = t313;
    *(uint8_t*)0x7fff001fed5a = t314;
    *(uint8_t*)0x7fff001fed59 = t315;
    *(uint64_t*)0x7fff001fed58 = v5173;

    // 0x140ed149e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t316;
    *(uint8_t*)0x7fff001fed4e = t317;
    *(uint8_t*)0x7fff001fed4d = t318;
    *(uint8_t*)0x7fff001fed4c = t319;
    *(uint8_t*)0x7fff001fed4b = t320;
    *(uint8_t*)0x7fff001fed4a = t321;
    *(uint8_t*)0x7fff001fed49 = t322;
    *(uint64_t*)0x7fff001fed48 = v5186;

    // 0x140ed14ac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t323;
    *(uint8_t*)0x7fff001fed46 = t324;
    *(uint8_t*)0x7fff001fed45 = t325;
    *(uint8_t*)0x7fff001fed44 = t326;
    *(uint8_t*)0x7fff001fed43 = t327;
    *(uint8_t*)0x7fff001fed42 = t328;
    *(uint8_t*)0x7fff001fed41 = t329;
    *(uint64_t*)0x7fff001fed40 = v5199;

    // 0x140ed14ba: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t330;
    *(uint8_t*)0x7fff001fed36 = t331;
    *(uint8_t*)0x7fff001fed35 = t332;
    *(uint8_t*)0x7fff001fed34 = t333;
    *(uint8_t*)0x7fff001fed33 = t334;
    *(uint8_t*)0x7fff001fed32 = t335;
    *(uint8_t*)0x7fff001fed31 = t336;
    *(uint64_t*)0x7fff001fed30 = v5212;

    // 0x140ed14c8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t337;
    *(uint8_t*)0x7fff001fed56 = t338;
    *(uint8_t*)0x7fff001fed55 = t339;
    *(uint8_t*)0x7fff001fed54 = t340;
    *(uint8_t*)0x7fff001fed53 = t341;
    *(uint8_t*)0x7fff001fed52 = t342;
    *(uint8_t*)0x7fff001fed51 = t343;
    *(uint64_t*)0x7fff001fed50 = v5225;

    // 0x140ed14d6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t344;
    *(uint8_t*)0x7fff001fed06 = t345;
    *(uint8_t*)0x7fff001fed05 = t346;
    *(uint8_t*)0x7fff001fed04 = t347;
    *(uint8_t*)0x7fff001fed03 = t348;
    *(uint8_t*)0x7fff001fed02 = t349;
    *(uint8_t*)0x7fff001fed01 = t350;
    *(uint64_t*)0x7fff001fed00 = v5238;

    // 0x140ed14e4: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5251;

    // 0x140ed14f2: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5264;

    // 0x140ed1500: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t351;
    *(uint8_t*)0x7fff001fecd6 = t352;
    *(uint8_t*)0x7fff001fecd5 = t353;
    *(uint8_t*)0x7fff001fecd4 = t354;
    *(uint8_t*)0x7fff001fecd3 = t355;
    *(uint8_t*)0x7fff001fecd2 = t356;
    *(uint8_t*)0x7fff001fecd1 = t357;
    *(uint64_t*)0x7fff001fecd0 = v5277;

    // 0x140ed1519: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5294;

    // 0x140ed152e: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5309;

    // 0x140ed153d: and eax, edi
    *(bytes<0>*)<sym> = t358;

    // 0x140ed1576: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xf0;
    *(uint8_t*)0x7fff001fedde = 0x13;
    *(uint8_t*)0x7fff001feddd = 0x74;
    *(uint8_t*)0x7fff001feddc = 0xc;
    *(uint8_t*)0x7fff001feddb = 0xb3;
    *(uint8_t*)0x7fff001fedda = 0x70;
    *(uint8_t*)0x7fff001fedd9 = 0xfa;
    *(uint64_t*)0x7fff001fedd8 = v5387;

    // 0x140ed1581: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t359;
    *(uint8_t*)0x7fff001fee16 = t360;
    *(uint8_t*)0x7fff001fee15 = t361;
    *(uint8_t*)0x7fff001fee14 = t362;
    *(uint8_t*)0x7fff001fee13 = t363;
    *(uint8_t*)0x7fff001fee12 = t364;
    *(uint8_t*)0x7fff001fee11 = t365;
    *(uint64_t*)0x7fff001fee10 = v5334;

    // 0x140ed15e6: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t366;
    *(uint8_t*)0x7fff001fede6 = t367;
    *(uint8_t*)0x7fff001fede5 = t368;
    *(uint8_t*)0x7fff001fede4 = t369;
    *(uint8_t*)0x7fff001fede3 = t370;
    *(uint8_t*)0x7fff001fede2 = t371;
    *(uint8_t*)0x7fff001fede1 = t372;
    *(uint64_t*)0x7fff001fede0 = v5527;

    // 0x140ed1646: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x1d;
    *(uint8_t*)0x7fff001fedee = 0xf9;
    *(uint8_t*)0x7fff001feded = 0x80;
    *(uint8_t*)0x7fff001fedec = 0xc7;
    *(uint8_t*)0x7fff001fedeb = 0x9c;
    *(uint8_t*)0x7fff001fedea = 0xca;
    *(uint8_t*)0x7fff001fede9 = 0xbf;
    *(uint64_t*)0x7fff001fede8 = v5640;

    // 0x140ed16a5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t373;
    *(uint8_t*)0x7fff001fee0e = t374;
    *(uint8_t*)0x7fff001fee0d = t375;
    *(uint8_t*)0x7fff001fee0c = t376;
    *(uint8_t*)0x7fff001fee0b = t377;
    *(uint8_t*)0x7fff001fee0a = t378;
    *(uint8_t*)0x7fff001fee09 = t379;
    *(uint64_t*)0x7fff001fee08 = v5760;

    // 0x140ed16de: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5823;

    // 0x140ed16e8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5842;

    // 0x140ed170b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5888;

    // 0x140ed178d: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed1794: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x704208fa;

    // 0x140ed17e6: cmp qword ptr [rbp - 0x10], r12
    *(bytes<0>*)<sym> = v5888;

    // 0x140ed17f2: cmp r12, r9
    *(bytes<0>*)<sym> = v5949;

    // 0x140ed17ff: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed1813: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x4b34ecf2;

    // 0x140ed182f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6340;

    // 0x140ed18cd: and r12d, 0x12a2513
    *(bytes<0>*)<sym> = t380;

    // 0x140ed18d4: cmp r10, r9
    *(bytes<0>*)<sym> = t381;

    // 0x140ed18d7: adc esi, 0
    *(bytes<0>*)<sym> = t382;

    // 0x140ed18dd: cmp r10, rdx
    *(bytes<0>*)<sym> = t383;

    // 0x140ed18e0: sbb esi, r12d
    *(bytes<0>*)<sym> = t384;

    // 0x140ed18fb: mov qword ptr [r9 + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v6559;

    // 0x140ed191a: movups xmmword ptr [r9 + rax], xmm0
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint8_t*)0x7fff001fed88 = 0xff;
    *(uint8_t*)0x7fff001fed87 = 0x83;
    *(uint8_t*)0x7fff001fed86 = 0x7b;
    *(uint8_t*)0x7fff001fed85 = 0x22;
    *(uint8_t*)0x7fff001fed84 = 0x2d;
    *(uint8_t*)0x7fff001fed83 = 0x17;
    *(uint8_t*)0x7fff001fed82 = 0x2;
    *(uint8_t*)0x7fff001fed81 = 0x24;
    *(uint128_t*)0x7fff001fed80 = 0xffffffffffffffff837b222d170224d6;

    // 0x140ed191f: add esi, 0x8951289
    *(bytes<0>*)<sym> = t385;

    // 0x140ed1959: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t386;
    *(uint8_t*)0x7fff001fee46 = t387;
    *(uint8_t*)0x7fff001fee45 = t388;
    *(uint8_t*)0x7fff001fee44 = t389;
    *(uint8_t*)0x7fff001fee43 = t390;
    *(uint8_t*)0x7fff001fee42 = t391;
    *(uint8_t*)0x7fff001fee41 = t392;
    *(uint64_t*)0x7fff001fee40 = v6695;

    // 0x140ed195d: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0xa5;
    *(uint8_t*)0x7fff001fee4e = 0x9a;
    *(uint8_t*)0x7fff001fee4d = 0x76;
    *(uint8_t*)0x7fff001fee4c = 0x79;
    *(uint8_t*)0x7fff001fee4b = 0x70;
    *(uint8_t*)0x7fff001fee4a = 0x42;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v6685;

    // 0x140ed1995: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t393;
    *(uint8_t*)0x7fff001fee76 = t394;
    *(uint8_t*)0x7fff001fee75 = t395;
    *(uint8_t*)0x7fff001fee74 = t396;
    *(uint8_t*)0x7fff001fee73 = t397;
    *(uint8_t*)0x7fff001fee72 = t398;
    *(uint8_t*)0x7fff001fee71 = t399;
    *(uint64_t*)0x7fff001fee70 = v6774;

    // 0x140ed19a1: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t400;
    *(uint8_t*)0x7fff001fee96 = t401;
    *(uint8_t*)0x7fff001fee95 = t402;
    *(uint8_t*)0x7fff001fee94 = t403;
    *(uint8_t*)0x7fff001fee93 = t404;
    *(uint8_t*)0x7fff001fee92 = t405;
    *(uint8_t*)0x7fff001fee91 = t406;
    *(uint64_t*)0x7fff001fee90 = v6793;

    // 0x140ed19d1: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed19de: cmp r9, rax
    *(bytes<0>*)<sym> = v6832;

    // 0x140ed1a30: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t407;
    *(uint8_t*)0x7fff001fef2e = t408;
    *(uint8_t*)0x7fff001fef2d = t409;
    *(uint8_t*)0x7fff001fef2c = t410;
    *(uint8_t*)0x7fff001fef2b = t411;
    *(uint8_t*)0x7fff001fef2a = t412;
    *(uint8_t*)0x7fff001fef29 = t413;
    *(uint64_t*)0x7fff001fef28 = v6959;

    // 0x140ed1a85: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xa5;
    *(uint8_t*)0x7fff001fef36 = 0x9a;
    *(uint8_t*)0x7fff001fef35 = 0x76;
    *(uint8_t*)0x7fff001fef34 = 0x79;
    *(uint8_t*)0x7fff001fef33 = 0x70;
    *(uint8_t*)0x7fff001fef32 = 0x42;
    *(uint8_t*)0x7fff001fef31 = 0x8;
    *(uint64_t*)0x7fff001fef30 = v7058;

    // 0x140ed1aaa: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t414;
    *(uint8_t*)0x7fff001fef3e = t415;
    *(uint8_t*)0x7fff001fef3d = t416;
    *(uint8_t*)0x7fff001fef3c = t417;
    *(uint8_t*)0x7fff001fef3b = t418;
    *(uint8_t*)0x7fff001fef3a = t419;
    *(uint8_t*)0x7fff001fef39 = t420;
    *(uint64_t*)0x7fff001fef38 = v7087;

    // 0x140ed1b2f: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t421;
    *(uint8_t*)0x7fff001fef46 = t422;
    *(uint8_t*)0x7fff001fef45 = t423;
    *(uint8_t*)0x7fff001fef44 = t424;
    *(uint8_t*)0x7fff001fef43 = t425;
    *(uint8_t*)0x7fff001fef42 = t426;
    *(uint8_t*)0x7fff001fef41 = t427;
    *(uint64_t*)0x7fff001fef40 = v7207;

    // 0x140ed1b3e: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
    *(uint64_t*)0x7fff001fef60 = v7226;

    // 0x140ed1bd4: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
    *(uint64_t*)0x7fff001fef98 = v7355;

    // 0x140ed1bfd: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v7457;

    // 0x140ed1c05: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7449;

    // 0x140ed1c55: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
    *(uint64_t*)0x7fff001fefb0 = v7587;

    // 0x140ed1ce6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t449;
    *(uint8_t*)0x7fff001fefde = t450;
    *(uint8_t*)0x7fff001fefdd = t451;
    *(uint8_t*)0x7fff001fefdc = t452;
    *(uint8_t*)0x7fff001fefdb = t453;
    *(uint8_t*)0x7fff001fefda = t454;
    *(uint8_t*)0x7fff001fefd9 = t455;
    *(uint64_t*)0x7fff001fefd8 = v7754;

    // 0x14045b0e0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x14045b0e5;

    // 0x14045b0ed: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x14045b0f1;

    // 0x14008fbe6: push r14
    *(uint8_t*)0x7fff001feff7 = t456;
    *(uint8_t*)0x7fff001feff6 = t457;
    *(uint8_t*)0x7fff001feff5 = t458;
    *(uint8_t*)0x7fff001feff4 = t459;
    *(uint8_t*)0x7fff001feff3 = t460;
    *(uint8_t*)0x7fff001feff2 = t461;
    *(uint8_t*)0x7fff001feff1 = t462;
    *(uint64_t*)0x7fff001feff0 = v8015;

    // 0x14008fbe8: push rsi
    *(uint8_t*)0x7fff001fefef = t463;
    *(uint8_t*)0x7fff001fefee = t464;
    *(uint8_t*)0x7fff001fefed = t465;
    *(uint8_t*)0x7fff001fefec = t466;
    *(uint8_t*)0x7fff001fefeb = t467;
    *(uint8_t*)0x7fff001fefea = t468;
    *(uint8_t*)0x7fff001fefe9 = t469;
    *(uint64_t*)0x7fff001fefe8 = v8023;

    // 0x14008fbe9: push rdi
    *(uint8_t*)0x7fff001fefe7 = t470;
    *(uint8_t*)0x7fff001fefe6 = t471;
    *(uint8_t*)0x7fff001fefe5 = t472;
    *(uint8_t*)0x7fff001fefe4 = t473;
    *(uint8_t*)0x7fff001fefe3 = t474;
    *(uint8_t*)0x7fff001fefe2 = t475;
    *(uint8_t*)0x7fff001fefe1 = t476;
    *(uint64_t*)0x7fff001fefe0 = v8055;

    // 0x14008fbea: push rbx
    *(uint8_t*)0x7fff001fefdf = t477;
    *(uint8_t*)0x7fff001fefde = t478;
    *(uint8_t*)0x7fff001fefdd = t479;
    *(uint8_t*)0x7fff001fefdc = t480;
    *(uint8_t*)0x7fff001fefdb = t481;
    *(uint8_t*)0x7fff001fefda = t482;
    *(uint8_t*)0x7fff001fefd9 = t483;
    *(uint64_t*)0x7fff001fefd8 = v8053;

    // 0x14008fc2b: mov qword ptr [rsi], rax
    *(uint8_t*)0x7 = 0xa5;
    *(uint8_t*)0x6 = 0x9a;
    *(uint8_t*)0x5 = 0x76;
    *(uint8_t*)0x4 = 0x79;
    *(uint8_t*)0x3 = 0x70;
    *(uint8_t*)0x2 = 0x42;
    *(uint8_t*)0x1 = 0x8;
    *(uint64_t*)0x0 = v8139;

    // 0x14008fc66: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfc;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fc68;

    // 0xcb64bde28f64b53: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t484;
    *(uint8_t*)0xcb64bde28f64b53 = t484;

    // 0xcb64bde28f64b55: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t485;
    *(uint8_t*)0xcb64bde28f64b53 = t485;

    // 0xcb64bde28f64b57: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t486;
    *(uint8_t*)0xcb64bde28f64b53 = t486;

    // 0xcb64bde28f64b59: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t487;
    *(uint8_t*)0xcb64bde28f64b53 = t487;

    // 0xcb64bde28f64b5b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t488;
    *(uint8_t*)0xcb64bde28f64b53 = t488;

    // 0xcb64bde28f64b5d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t489;
    *(uint8_t*)0xcb64bde28f64b53 = t489;

    // 0xcb64bde28f64b5f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t490;
    *(uint8_t*)0xcb64bde28f64b53 = t490;

    // 0xcb64bde28f64b61: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t491;
    *(uint8_t*)0xcb64bde28f64b53 = t491;

    // 0xcb64bde28f64b63: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t492;
    *(uint8_t*)0xcb64bde28f64b53 = t492;

    // 0xcb64bde28f64b65: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t493;
    *(uint8_t*)0xcb64bde28f64b53 = t493;

    // 0xcb64bde28f64b67: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t494;
    *(uint8_t*)0xcb64bde28f64b53 = t494;

    // 0xcb64bde28f64b69: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t495;
    *(uint8_t*)0xcb64bde28f64b53 = t495;

    // 0xcb64bde28f64b6b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t496;
    *(uint8_t*)0xcb64bde28f64b53 = t496;

    // 0xcb64bde28f64b6d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t497;
    *(uint8_t*)0xcb64bde28f64b53 = t497;

    // 0xcb64bde28f64b6f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t498;
    *(uint8_t*)0xcb64bde28f64b53 = t498;

    // 0xcb64bde28f64b71: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t499;
    *(uint8_t*)0xcb64bde28f64b53 = t499;

    // 0xcb64bde28f64b73: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t500;
    *(uint8_t*)0xcb64bde28f64b53 = t500;

    // 0xcb64bde28f64b75: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t501;
    *(uint8_t*)0xcb64bde28f64b53 = t501;

    // 0xcb64bde28f64b77: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t502;
    *(uint8_t*)0xcb64bde28f64b53 = t502;

    // 0xcb64bde28f64b79: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t503;
    *(uint8_t*)0xcb64bde28f64b53 = t503;

    // 0xcb64bde28f64b7b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t504;
    *(uint8_t*)0xcb64bde28f64b53 = t504;

    // 0xcb64bde28f64b7d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t505;
    *(uint8_t*)0xcb64bde28f64b53 = t505;

    // 0xcb64bde28f64b7f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t506;
    *(uint8_t*)0xcb64bde28f64b53 = t506;

    // 0xcb64bde28f64b81: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t507;
    *(uint8_t*)0xcb64bde28f64b53 = t507;

    // 0xcb64bde28f64b83: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t508;
    *(uint8_t*)0xcb64bde28f64b53 = t508;

    // 0xcb64bde28f64b85: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t509;
    *(uint8_t*)0xcb64bde28f64b53 = t509;

    // 0xcb64bde28f64b87: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t510;
    *(uint8_t*)0xcb64bde28f64b53 = t510;

    // 0xcb64bde28f64b89: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t511;
    *(uint8_t*)0xcb64bde28f64b53 = t511;

    // 0xcb64bde28f64b8b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t512;
    *(uint8_t*)0xcb64bde28f64b53 = t512;

    // 0xcb64bde28f64b8d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t513;
    *(uint8_t*)0xcb64bde28f64b53 = t513;

    // 0xcb64bde28f64b8f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t514;
    *(uint8_t*)0xcb64bde28f64b53 = t514;

    // 0xcb64bde28f64b91: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t515;
    *(uint8_t*)0xcb64bde28f64b53 = t515;

    // 0xcb64bde28f64b93: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t516;
    *(uint8_t*)0xcb64bde28f64b53 = t516;

    // 0xcb64bde28f64b95: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t517;
    *(uint8_t*)0xcb64bde28f64b53 = t517;

    // 0xcb64bde28f64b97: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t518;
    *(uint8_t*)0xcb64bde28f64b53 = t518;

    // 0xcb64bde28f64b99: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t519;
    *(uint8_t*)0xcb64bde28f64b53 = t519;

    // 0xcb64bde28f64b9b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t520;
    *(uint8_t*)0xcb64bde28f64b53 = t520;

    // 0xcb64bde28f64b9d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t521;
    *(uint8_t*)0xcb64bde28f64b53 = t521;

    // 0xcb64bde28f64b9f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t522;
    *(uint8_t*)0xcb64bde28f64b53 = t522;

    // 0xcb64bde28f64ba1: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t523;
    *(uint8_t*)0xcb64bde28f64b53 = t523;

    // 0xcb64bde28f64ba3: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t524;
    *(uint8_t*)0xcb64bde28f64b53 = t524;

    // 0xcb64bde28f64ba5: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t525;
    *(uint8_t*)0xcb64bde28f64b53 = t525;

    // 0xcb64bde28f64ba7: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t526;
    *(uint8_t*)0xcb64bde28f64b53 = t526;
```
