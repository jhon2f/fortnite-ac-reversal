# Devirtualized pseudocode — chain driver_14038e4e0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038e4e0` |
| seed | `0xa735f2be5ba3a698` |
| insns_emulated | `3514` |
| expected_insns | `1053` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef274` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 985 |
| raw mem_writes | 6033 |
| stmts after lifting | 2304 |
| constant-only writes before fold | 1255 |
| constant-only writes after fold  | 1255 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 666 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef276
```

## CSE common sub-expressions

```
    t1 = (v3711 & v3698)
    t2 = (0x18 + v3039)
    t3 = (v3731 & v3698)
    t4 = (v3039 >> 0x24)
    t5 = zext<?>(v3766)
    t6 = zext<?>(v3769)
    t7 = (v3770 << 0x24)
    t8 = (v3778 | v3733)
    t9 = (v3904 - v3785)
   t10 = (v4559 | v4561)
   t11 = (v4557 + v4561)
   t12 = (v4570 - v4563)
   t13 = (v4576 + v4503)
   t14 = (v4595 - v4588)
   t15 = (v4597 + v4584)
   t16 = (v4609 & v4576)
   t17 = (v4617 - v4627)
   t18 = (v4644 >> 0x24)
   t19 = zext<?>(v4666)
   t20 = zext<?>(v4674)
   t21 = zext<?>(v4683)
   t22 = (v4561 & v4731)
   t23 = (v4574 & v4731)
   t24 = (v4576 & v4731)
   t25 = (v4634 & v4731)
   t26 = zext<?>(v4808)
   t27 = zext<?>(v4825)
   t28 = zext<?>(v4884)
   t29 = zext<?>(v4900)
   t30 = (v4636 & v4909)
   t31 = zext<?>(v4926)
   t32 = (v4935 + v4911)
   t33 = (v4927 << 0x24)
   t34 = (v4943 + v4951)
   t35 = (v4998 + 0x10)
   t36 = (v5000 & v4909)
   t37 = zext<?>(v5025)
   t38 = (v5026 << 0x24)
   t39 = (v5034 | v5008)
   t40 = (v5059 - v5041)
   t41 = (v5088 ^ v5084)
   t42 = (v5090 * v5084)
   t43 = (v5101 >> 0x3c)
   t44 = (v5110 >> 0x20)
   t45 = (v5112 >> (zext<64>(extract<7:0>(v5103)) & 0x3f))
   t46 = (v5128 ^ v5126)
   t47 = (v5130 * v5126)
   t48 = (v5141 >> 0x3c)
   t49 = (v5150 >> 0x20)
   t50 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
   t51 = (v5119 ^ v5097)
   t52 = (v5166 * v5084)
   t53 = (v5159 ^ v5137)
   t54 = (v5177 * v5126)
   t55 = (v5190 ^ v5188)
   t56 = (v5192 * v5188)
   t57 = (v5203 >> 0x3c)
   t58 = (v5212 >> 0x20)
   t59 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t60 = (v5221 ^ v5199)
   t61 = (v5228 * v5188)
   t62 = (v5235 ^ v5184)
   t63 = (v5248 ^ v5246)
   t64 = (v5250 * v5246)
   t65 = (v5261 >> 0x3c)
   t66 = (v5270 >> 0x20)
   t67 = (v5272 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
   t68 = (v5286 ^ v5239)
   t69 = (v5279 ^ v5257)
   t70 = (v5295 * v5246)
   t71 = (v5302 ^ v5184)
   t72 = (v5313 ^ v5306)
   t73 = (v5173 ^ v5184)
   t74 = (v5340 + v5322)
   t75 = (v5315 | v5288)
   t76 = concat(0x0, ((v5362 == 1) ? 0x1 : 0x0))
   t77 = (v5368 ^ v5366)
   t78 = (v5370 * v5366)
   t79 = (v5381 >> 0x3c)
   t80 = (v5390 >> 0x20)
   t81 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t82 = (v5399 ^ v5377)
   t83 = (v5406 * v5366)
   t84 = (v5413 ^ v5184)
   t85 = concat(0x0, ((v5439 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5502)
   t87 = (v5342 * v5510)
   t88 = (v5817 - v5774)
   t89 = (v5827 + v5774)
   t90 = (v5948 - v5940)
   t91 = (v5958 + v5950)
   t92 = (v6252 - v6014)
   t93 = (v6384 - v6014)
   t94 = (v6406 ^ v6402)
   t95 = (v6408 * v6402)
   t96 = (v6419 >> 0x3c)
   t97 = (v6428 >> 0x20)
   t98 = (v6430 >> (zext<64>(extract<7:0>(v6421)) & 0x3f))
   t99 = (v6444 + v6394)
  t100 = (v6437 ^ v6415)
  t101 = (v6454 * v6402)
  t102 = (v6467 ^ v6465)
  t103 = (v6469 * v6465)
  t104 = (v6480 >> 0x3c)
  t105 = (v6489 >> 0x20)
  t106 = (v6491 >> (zext<64>(extract<7:0>(v6482)) & 0x3f))
  t107 = (v6498 ^ v6476)
  t108 = (v6505 * v6465)
  t109 = (v6512 ^ v6461)
  t110 = (v6523 ^ v6516)
  t111 = (v6534 ^ v6532)
  t112 = (v6536 * v6532)
  t113 = (v6547 >> 0x3c)
  t114 = (v6556 >> 0x20)
  t115 = (v6558 >> (zext<64>(extract<7:0>(v6549)) & 0x3f))
  t116 = (v6565 ^ v6543)
  t117 = (v6572 * v6532)
  t118 = (v6579 ^ v6461)
  t119 = (v6592 ^ v6590)
  t120 = (v6594 * v6590)
  t121 = (v6605 >> 0x3c)
  t122 = (v6614 >> 0x20)
  t123 = (v6616 >> (zext<64>(extract<7:0>(v6607)) & 0x3f))
  t124 = (v6630 ^ v6583)
  t125 = (v6632 | v6525)
  t126 = (v6623 ^ v6601)
  t127 = (v6646 * v6590)
  t128 = (v6653 ^ v6461)
  t129 = (v6664 ^ v6657)
  t130 = (v6698 - v6690)
  t131 = (v6666 | v6639)
  t132 = concat(0x0, ((v6730 == 1) ? 0x1 : 0x0))
  t133 = (v6404 ^ v6745)
  t134 = (v6747 * v6745)
  t135 = (v6758 >> 0x3c)
  t136 = (v6767 >> 0x20)
  t137 = (v6769 >> (zext<64>(extract<7:0>(v6760)) & 0x3f))
  t138 = (v6776 ^ v6754)
  t139 = (v6783 * v6745)
  t140 = (v6790 ^ v6461)
  t141 = (v6812 - v6014)
  t142 = (v6846 + v6838)
  t143 = (v6690 + v2805)
  t144 = (v6929 * v6931)
  t145 = (v6927 - v6933)
  t146 = (v6937 - v2844)
  t147 = (v6956 - v3537)
  t148 = zext<?>(v6980)
  t149 = zext<?>(v6983)
  t150 = (v6984 + v6984)
  t151 = (v6999 + v5086)
  t152 = (v7001 - v6991)
  t153 = (v6976 + v6964)
  t154 = (v7003 & v7021)
  t155 = (v5086 >> 0x21)
  t156 = (v7037 >> 0x20)
  t157 = zext<?>(v7046)
  t158 = zext<?>(v7062)
  t159 = (v7005 & v7021)
  t160 = zext<?>(v7086)
  t161 = zext<?>(v7095)
  t162 = (v7096 << 0x21)
  t163 = (v7104 | v7071)
  t164 = (v7158 | v7160)
  t165 = (v7183 - v6978)
  t166 = (v7197 * v7187)
  t167 = (v7204 + v6978)
  t168 = (v7216 - v7111)
  t169 = (v7226 * v6931)
  t170 = (v7185 - v7111)
  t171 = (v7111 + v7228)
  t172 = (v7232 - v7228)
  t173 = (v7218 - v7228)
  t174 = (v7240 + v7264)
  t175 = (v7256 - v7264)
  t176 = (v7320 - v7313)
  t177 = (v7330 + v7322)
  t178 = (v7380 + v7374)
  t179 = (v6964 + v4539)
  t180 = (v7417 + v6908)
  t181 = (v7013 - v7413)
  t182 = (v7419 - v7413)
  t183 = (v6933 + v3594)
  t184 = (v7468 + v7413)
  t185 = (v7509 - v7502)
  t186 = (v7519 + v7511)
  t187 = (0x8125d + (v7554 + v7556))
  t188 = concat(extract<63:8>(v7301), 0x1)
  t189 = concat(extract<63:8>(v7301), 0x0)
  t190 = (v7688 - v7686)
  t191 = (v7698 + v7690)
  t192 = (v7716 - v7712)
  t193 = (v7726 + v7718)
  t194 = (v7712 + v7740)
  t195 = (v7750 - v7742)
  t196 = (v7768 + v7760)
  t197 = (v7778 * v7780)
  t198 = (v7780 * v7786)
  t199 = (v7788 + v7714)
  t200 = (v7802 + v6794)
  t201 = (v7842 + v7834)
  t202 = (v7867 - v7742)
  t203 = (v7904 + v7896)
  t204 = (v7916 + v7914)
  t205 = (v7950 + v7942)
  t206 = (v8032 + v7782)
  t207 = (v7782 - v8042)
  t208 = (v7786 + v8046)
  t209 = (v8074 + v8066)
  t210 = (v8096 + v8088)
  t211 = (v8120 + v8110)
  t212 = (v7792 + v8042)
  t213 = (v8174 + v8166)
  t214 = (v8176 + v7558)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v2818)
  t300 = extract<55:48>(v2818)
  t301 = extract<47:40>(v2818)
  t302 = extract<39:32>(v2818)
  t303 = extract<31:24>(v2818)
  t304 = extract<23:16>(v2818)
  t305 = extract<15:8>(v2818)
  t306 = extract<63:56>(v2831)
  t307 = extract<55:48>(v2831)
  t308 = extract<47:40>(v2831)
  t309 = extract<39:32>(v2831)
  t310 = extract<31:24>(v2831)
  t311 = extract<23:16>(v2831)
  t312 = extract<15:8>(v2831)
  t313 = extract<63:56>(v2998)
  t314 = extract<55:48>(v2998)
  t315 = extract<47:40>(v2998)
  t316 = extract<39:32>(v2998)
  t317 = extract<31:24>(v2998)
  t318 = extract<23:16>(v2998)
  t319 = extract<15:8>(v2998)
  t320 = extract<63:56>(v3011)
  t321 = extract<55:48>(v3011)
  t322 = extract<47:40>(v3011)
  t323 = extract<39:32>(v3011)
  t324 = extract<31:24>(v3011)
  t325 = extract<23:16>(v3011)
  t326 = extract<15:8>(v3011)
  t327 = extract<63:56>(v3026)
  t328 = extract<55:48>(v3026)
  t329 = extract<47:40>(v3026)
  t330 = extract<39:32>(v3026)
  t331 = extract<31:24>(v3026)
  t332 = extract<23:16>(v3026)
  t333 = extract<15:8>(v3026)
  t334 = extract<63:56>(v3041)
  t335 = extract<55:48>(v3041)
  t336 = extract<47:40>(v3041)
  t337 = extract<39:32>(v3041)
  t338 = extract<31:24>(v3041)
  t339 = extract<23:16>(v3041)
  t340 = extract<15:8>(v3041)
  t341 = extract<63:56>(v2955)
  t342 = extract<55:48>(v2955)
  t343 = extract<47:40>(v2955)
  t344 = extract<39:32>(v2955)
  t345 = extract<31:24>(v2955)
  t346 = extract<23:16>(v2955)
  t347 = extract<15:8>(v2955)
  t348 = extract<63:56>(v2957)
  t349 = extract<55:48>(v2957)
  t350 = extract<47:40>(v2957)
  t351 = extract<39:32>(v2957)
  t352 = extract<31:24>(v2957)
  t353 = extract<23:16>(v2957)
  t354 = extract<15:8>(v2957)
  t355 = extract<63:56>(v3039)
  t356 = extract<55:48>(v3039)
  t357 = extract<47:40>(v3039)
  t358 = extract<39:32>(v3039)
  t359 = extract<31:24>(v3039)
  t360 = extract<23:16>(v3039)
  t361 = extract<15:8>(v3039)
  t362 = extract<63:56>(v3024)
  t363 = extract<55:48>(v3024)
  t364 = extract<47:40>(v3024)
  t365 = extract<39:32>(v3024)
  t366 = extract<31:24>(v3024)
  t367 = extract<23:16>(v3024)
  t368 = extract<15:8>(v3024)
  t369 = extract<63:56>(v3503)
  t370 = extract<55:48>(v3503)
  t371 = extract<47:40>(v3503)
  t372 = extract<39:32>(v3503)
  t373 = extract<31:24>(v3503)
  t374 = extract<23:16>(v3503)
  t375 = extract<15:8>(v3503)
  t376 = extract<63:56>(v3713)
  t377 = extract<55:48>(v3713)
  t378 = extract<47:40>(v3713)
  t379 = extract<39:32>(v3713)
  t380 = extract<31:24>(v3713)
  t381 = extract<23:16>(v3713)
  t382 = extract<15:8>(v3713)
  t383 = extract<63:56>(v3740)
  t384 = extract<55:48>(v3740)
  t385 = extract<47:40>(v3740)
  t386 = extract<39:32>(v3740)
  t387 = extract<31:24>(v3740)
  t388 = extract<23:16>(v3740)
  t389 = extract<15:8>(v3740)
  t390 = (v3733 - v3713)
  t391 = extract<31:0>(v3740)
  t392 = (v3766 + zext<?>(v3760))
  t393 = (0x344a351 | extract<31:0>(v4653))
  t394 = (0x344a351 + extract<31:0>(v4653))
  t395 = (v4674 - v4666)
  t396 = (v4747 - v4740)
  t397 = (v4683 + zext<?>(v4802))
  t398 = (v4747 - v4754)
  t399 = (v4808 - zext<?>(v4819))
  t400 = (0x9bd0000 & v4825)
  t401 = (v4775 - v4754)
  t402 = ((0x9bd0000 + v4825) + zext<?>(v4894))
  t403 = (v4775 - v4911)
  t404 = (v4900 - (v4884 + zext<?>(v4920)))
  t405 = (v5008 - v3713)
  t406 = (extract<31:0>(v5023) + zext<?>(v5017))
  t407 = extract<63:56>(v5041)
  t408 = extract<55:48>(v5041)
  t409 = extract<47:40>(v5041)
  t410 = extract<39:32>(v5041)
  t411 = extract<31:24>(v5041)
  t412 = extract<23:16>(v5041)
  t413 = extract<15:8>(v5041)
  t414 = extract<63:56>(v5069)
  t415 = extract<55:48>(v5069)
  t416 = extract<47:40>(v5069)
  t417 = extract<39:32>(v5069)
  t418 = extract<31:24>(v5069)
  t419 = extract<23:16>(v5069)
  t420 = extract<15:8>(v5069)
  t421 = extract<63:56>(v5322)
  t422 = extract<55:48>(v5322)
  t423 = extract<47:40>(v5322)
  t424 = extract<39:32>(v5322)
  t425 = extract<31:24>(v5322)
  t426 = extract<23:16>(v5322)
  t427 = extract<15:8>(v5322)
  t428 = (v5417 - v5424)
  t429 = (extract<31:0>(v5443) & extract<31:0>(v5364))
  t430 = extract<63:56>(v5503)
  t431 = extract<55:48>(v5503)
  t432 = extract<47:40>(v5503)
  t433 = extract<39:32>(v5503)
  t434 = extract<31:24>(v5502)
  t435 = extract<23:16>(v5502)
  t436 = extract<15:8>(v5502)
  t437 = extract<63:56>(v6794)
  t438 = extract<55:48>(v6794)
  t439 = extract<47:40>(v6794)
  t440 = extract<39:32>(v6794)
  t441 = extract<31:24>(v6794)
  t442 = extract<23:16>(v6794)
  t443 = extract<15:8>(v6794)
  t444 = extract<63:56>(v6887)
  t445 = extract<55:48>(v6887)
  t446 = extract<47:40>(v6887)
  t447 = extract<39:32>(v6887)
  t448 = extract<31:24>(v6887)
  t449 = extract<23:16>(v6887)
  t450 = extract<15:8>(v6887)
  t451 = extract<63:56>(v6937)
  t452 = extract<55:48>(v6937)
  t453 = extract<47:40>(v6937)
  t454 = extract<39:32>(v6937)
  t455 = extract<31:24>(v6937)
  t456 = extract<23:16>(v6937)
  t457 = extract<15:8>(v6937)
  t458 = extract<31:0>(v6978)
  t459 = (v6980 & 0xbe4ff4aa)
  t460 = (extract<31:0>(v7039) & 0xe879919)
  t461 = (v7023 - v6999)
  t462 = (extract<31:0>(v7030) + zext<?>(v7056))
  t463 = (v7023 - v7071)
  t464 = (v7062 - (v7046 + zext<?>(v7080)))
  t465 = (v7086 + 0x4743cc8c)
  t466 = extract<63:56>(v7558)
  t467 = extract<55:48>(v7558)
  t468 = extract<47:40>(v7558)
  t469 = extract<39:32>(v7558)
  t470 = extract<31:24>(v7558)
  t471 = extract<23:16>(v7558)
  t472 = extract<15:8>(v7558)
  t473 = extract<63:56>(v7301)
  t474 = extract<55:48>(v7301)
  t475 = extract<47:40>(v7301)
  t476 = extract<39:32>(v7301)
  t477 = extract<31:24>(v7301)
  t478 = extract<23:16>(v7301)
  t479 = extract<15:8>(v7301)
  t480 = extract<63:56>(v7388)
  t481 = extract<55:48>(v7388)
  t482 = extract<47:40>(v7388)
  t483 = extract<39:32>(v7388)
  t484 = extract<31:24>(v7388)
  t485 = extract<23:16>(v7388)
  t486 = extract<15:8>(v7388)
  t487 = extract<63:56>(v7492)
  t488 = extract<55:48>(v7492)
  t489 = extract<47:40>(v7492)
  t490 = extract<39:32>(v7492)
  t491 = extract<31:24>(v7492)
  t492 = extract<23:16>(v7492)
  t493 = extract<15:8>(v7492)
  t494 = extract<63:56>(v7208)
  t495 = extract<55:48>(v7208)
  t496 = extract<47:40>(v7208)
  t497 = extract<39:32>(v7208)
  t498 = extract<31:24>(v7208)
  t499 = extract<23:16>(v7208)
  t500 = extract<15:8>(v7208)
  t501 = extract<63:56>(v7964)
  t502 = extract<55:48>(v7964)
  t503 = extract<47:40>(v7964)
  t504 = extract<39:32>(v7964)
  t505 = extract<31:24>(v7964)
  t506 = extract<23:16>(v7964)
  t507 = extract<15:8>(v7964)
  t508 = extract<7:0>(v8252)
  t509 = (0x2 * extract<7:0>(v8252))
  t510 = (0x3 * extract<7:0>(v8252))
  t511 = (0x4 * extract<7:0>(v8252))
  t512 = (0x5 * extract<7:0>(v8252))
  t513 = (0x6 * extract<7:0>(v8252))
  t514 = (0x7 * extract<7:0>(v8252))
  t515 = (0x8 * extract<7:0>(v8252))
  t516 = (0x9 * extract<7:0>(v8252))
  t517 = (0xa * extract<7:0>(v8252))
  t518 = (0xb * extract<7:0>(v8252))
  t519 = (0xc * extract<7:0>(v8252))
  t520 = (0xd * extract<7:0>(v8252))
  t521 = (0xe * extract<7:0>(v8252))
  t522 = (0xf * extract<7:0>(v8252))
  t523 = (0x10 * extract<7:0>(v8252))
  t524 = (0x11 * extract<7:0>(v8252))
  t525 = (0x12 * extract<7:0>(v8252))
  t526 = (0x13 * extract<7:0>(v8252))
  t527 = (0x14 * extract<7:0>(v8252))
  t528 = (0x15 * extract<7:0>(v8252))
  t529 = (0x16 * extract<7:0>(v8252))
  t530 = (0x17 * extract<7:0>(v8252))
  t531 = (0x18 * extract<7:0>(v8252))
  t532 = (0x19 * extract<7:0>(v8252))
  t533 = (0x1a * extract<7:0>(v8252))
  t534 = (0x1b * extract<7:0>(v8252))
  t535 = (0x1c * extract<7:0>(v8252))
  t536 = (0x1d * extract<7:0>(v8252))
  t537 = (0x1e * extract<7:0>(v8252))
  t538 = (0x1f * extract<7:0>(v8252))
  t539 = (0x20 * extract<7:0>(v8252))
  t540 = (0x21 * extract<7:0>(v8252))
  t541 = (0x22 * extract<7:0>(v8252))
  t542 = (0x23 * extract<7:0>(v8252))
  t543 = (0x24 * extract<7:0>(v8252))
  t544 = (0x25 * extract<7:0>(v8252))
  t545 = (0x26 * extract<7:0>(v8252))
  t546 = (0x27 * extract<7:0>(v8252))
  t547 = (0x28 * extract<7:0>(v8252))
  t548 = (0x29 * extract<7:0>(v8252))
  t549 = (0x2a * extract<7:0>(v8252))
  t550 = (0x2b * extract<7:0>(v8252))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019fdda: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140676d10: mov rbp, rsp
    rbp = v2783;

    // 0x140676d1a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140676d25: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140676d31: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140676d3d: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140676d45: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x140676d7e: mov r15, rsi
    r15 = v2888;

    // 0x140676d8b: mov rax, r14
    rax = v2894;

    // 0x140676da7: imul rcx, rsi
    rcx = v2914;

    // 0x140676db1: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140676db6: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140676dbe: mov rax, qword ptr [r12 + 0x90]
    rax = v2267;

    // 0x140676dca: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140676dd9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140676de5: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140676df1: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x140676e00: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140676e08: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x140676e14: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140676e1c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140676e2b: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x140676e55: mov r8, r14
    r8 = v2894;

    // 0x140676e68: imul r9, r15
    r9 = v3101;

    // 0x140676e8d: mov rsi, r14
    rsi = v2894;

    // 0x140676ea0: imul r8, r15
    r8 = v3163;

    // 0x140676ec5: mov rsi, r14
    rsi = v2894;

    // 0x140676ed8: imul r8, r15
    r8 = v3225;

    // 0x140676efd: mov rsi, r14
    rsi = v2894;

    // 0x140676f10: imul r8, r15
    r8 = v3287;

    // 0x140676f35: mov rdx, r14
    rdx = v2894;

    // 0x140676f48: imul rsi, r15
    rsi = v3349;

    // 0x140676f6d: mov rdx, r14
    rdx = v2894;

    // 0x140676f80: imul rsi, r15
    rsi = v3411;

    // 0x140676fa5: mov rdx, r14
    rdx = v2894;

    // 0x140676fb8: imul rsi, r15
    rsi = v3473;

    // 0x140676fcc: mov rax, qword ptr [rbp - 0x18]
    rax = v3026;

    // 0x140677002: mov rax, r14
    rax = v2894;

    // 0x140677015: imul rax, r15
    rax = v3567;

    // 0x140677032: mov rsi, rdx
    rsi = v3594;

    // 0x140677050: mov rcx, r8
    rcx = v3635;

    // 0x140677053: mov r10, qword ptr [rbp - 0x88]
    r10 = v2972;

    // 0x14067706d: imul rdx, r15
    rdx = v3659;

    // 0x140677089: mov rcx, rbx
    rcx = v3039;

    // 0x14067708c: and rcx, rdi
    rcx = t1;

    // 0x140677093: lea rdx, [rbx + 0x18]
    rdx = t2;

    // 0x140677097: and rdx, rdi
    rdx = t3;

    // 0x14067709a: shr rbx, 0x24
    rbx = t4;

    // 0x1406770a5: mov ecx, ebx
    rcx = t5;

    // 0x1406770a7: adc ecx, 0
    rcx = t6;

    // 0x1406770aa: shl rcx, 0x24
    rcx = t7;

    // 0x1406770ae: or rcx, rdx
    rcx = t8;

    // 0x1406770e4: mov rsi, rdx
    rsi = v3841;

    // 0x140677104: or rdx, rdi
    rdx = v3873;

    // 0x14067710b: mov rax, r8
    rax = v3635;

    // 0x14067710e: mov r9, r8
    r9 = v3635;

    // 0x140677111: sub rax, rcx
    rax = t9;

    // 0x140677114: imul rax, rdx
    rax = v3908;

    // 0x140677118: mov r10, rdx
    r10 = v3886;

    // 0x14067711f: mov rbx, qword ptr [rax + rcx]
    rbx = v3613;

    // 0x14067715a: mov rdx, rcx
    rdx = v3973;

    // 0x140677160: imul rax, r15
    rax = v3963;

    // 0x14067717a: mov r14, rbx
    r14 = v3933;

    // 0x140677184: sub rcx, rdx
    rcx = v4022;

    // 0x140677187: add r8, rdx
    r8 = v4038;

    // 0x14067718e: add r8, rcx
    r8 = v4068;

    // 0x140677195: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2985;

    // 0x140677199: mov rax, rbx
    rax = v4099;

    // 0x1406771c9: add r11, rcx
    r11 = v4112;

    // 0x1406771cc: mov rbx, r9
    rbx = v3906;

    // 0x1406771d2: imul rbx, r10
    rbx = v4141;

    // 0x1406771e0: mov r10, r13
    r10 = v2846;

    // 0x140677223: mov r12, r11
    r12 = v4131;

    // 0x140677230: mov rsi, r11
    rsi = v4131;

    // 0x140677267: mov rdx, r11
    rdx = v4131;

    // 0x1406772af: mov r9, qword ptr [rbx + r14]
    r9 = v3613;

    // 0x1406772da: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3054;

    // 0x1406772e1: mov rax, rcx
    rax = v4557;

    // 0x1406772e4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2998;

    // 0x1406772e8: or rax, rdi
    rax = t10;

    // 0x1406772eb: lea r12, [rcx + rdi]
    r12 = t11;

    // 0x1406772ef: mov rsi, rcx
    rsi = v4557;

    // 0x1406772f2: mov r10, r12
    r10 = v4570;

    // 0x1406772f5: sub r12, rax
    r12 = t12;

    // 0x1406772fd: mov rcx, r9
    rcx = v4503;

    // 0x140677303: lea r11, [r12 + r9]
    r11 = t13;

    // 0x140677307: sub r11, rcx
    r11 = t14;

    // 0x14067730e: mov r8, rdx
    r8 = v4605;

    // 0x140677314: add r11, rax
    r11 = t15;

    // 0x140677317: mov r14, rdx
    r14 = v4609;

    // 0x14067731a: and rdx, r12
    rdx = t16;

    // 0x14067731d: mov rbx, r11
    rbx = v4617;

    // 0x140677320: sub r11, rdx
    r11 = t17;

    // 0x140677323: mov rax, rdi
    rax = v4561;

    // 0x140677326: shr rax, 0x24
    rax = t18;

    // 0x14067732a: mov rcx, rax
    rcx = v4646;

    // 0x14067732d: mov rax, rsi
    rax = v4572;

    // 0x140677336: or edx, ecx
    rdx = t19;

    // 0x140677338: add eax, ecx
    rax = t20;

    // 0x14067733a: sub eax, edx
    rax = t21;

    // 0x14067733c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4168;

    // 0x14067735c: imul r13, qword ptr [rbp - 0x20]
    r13 = v4723;

    // 0x140677361: mov rsi, r9
    rsi = v4503;

    // 0x140677371: and rdi, rcx
    rdi = t22;

    // 0x140677374: and r10, rcx
    r10 = t23;

    // 0x140677377: and r12, rcx
    r12 = t24;

    // 0x140677380: and rbx, rcx
    rbx = t25;

    // 0x140677396: adc eax, 0
    rax = t26;

    // 0x14067739c: sbb eax, 0
    rax = t27;

    // 0x1406773b6: and ecx, eax
    rcx = t28;

    // 0x1406773bb: adc r9d, eax
    r9 = t29;

    // 0x1406773c8: and r11, rsi
    r11 = t30;

    // 0x1406773ce: sbb r9d, ecx
    r9 = t31;

    // 0x1406773d4: add rdx, r11
    rdx = t32;

    // 0x1406773d7: shl r9, 0x24
    r9 = t33;

    // 0x1406773db: add rdx, r9
    rdx = t34;

    // 0x1406773ef: mov r11, qword ptr [rbp - 0x58]
    r11 = v3841;

    // 0x1406773f7: add r14, rdx
    r14 = v4976;

    // 0x1406773fa: mov rax, qword ptr [rbp - 0x68]
    rax = v3039;

    // 0x1406773fe: add rax, 0x10
    rax = t35;

    // 0x140677402: and rax, rsi
    rax = t36;

    // 0x140677409: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3740;

    // 0x14067740d: adc ecx, 0
    rcx = t37;

    // 0x140677410: shl rcx, 0x24
    rcx = t38;

    // 0x140677414: or rcx, rax
    rcx = t39;

    // 0x140677422: sub rax, rcx
    rax = t40;

    // 0x140677425: imul rax, qword ptr [rbp - 0x60]
    rax = v5061;

    // 0x140677438: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2818;

    // 0x14067743f: mov rsi, r13
    rsi = v5086;

    // 0x140677442: xor rsi, rax
    rsi = t41;

    // 0x140677445: imul rsi, rax
    rsi = t42;

    // 0x140677449: mov rcx, rsi
    rcx = v5097;

    // 0x14067744c: shr rcx, 0x3c
    rcx = t43;

    // 0x140677450: mov r9, rsi
    r9 = v5097;

    // 0x140677453: shr r9, 0x20
    r9 = t44;

    // 0x140677457: shr r9, cl
    r9 = t45;

    // 0x140677464: mov r8, r13
    r8 = v5086;

    // 0x140677467: xor r8, rdi
    r8 = t46;

    // 0x14067746a: imul r8, rdi
    r8 = t47;

    // 0x14067746e: mov rcx, r8
    rcx = v5137;

    // 0x140677471: shr rcx, 0x3c
    rcx = t48;

    // 0x140677475: mov rdx, r8
    rdx = v5137;

    // 0x140677478: shr rdx, 0x20
    rdx = t49;

    // 0x14067747c: shr rdx, cl
    rdx = t50;

    // 0x14067747f: xor r9, rsi
    r9 = t51;

    // 0x140677482: imul r9, rax
    r9 = t52;

    // 0x140677486: xor rdx, r8
    rdx = t53;

    // 0x140677489: imul rdx, rdi
    rdx = t54;

    // 0x140677497: mov rdi, r13
    rdi = v5086;

    // 0x14067749a: xor rdi, rsi
    rdi = t55;

    // 0x14067749d: imul rdi, rsi
    rdi = t56;

    // 0x1406774a1: mov rcx, rdi
    rcx = v5199;

    // 0x1406774a4: shr rcx, 0x3c
    rcx = t57;

    // 0x1406774a8: mov rax, rdi
    rax = v5199;

    // 0x1406774ab: shr rax, 0x20
    rax = t58;

    // 0x1406774af: shr rax, cl
    rax = t59;

    // 0x1406774b2: xor rax, rdi
    rax = t60;

    // 0x1406774b5: imul rax, rsi
    rax = t61;

    // 0x1406774b9: xor rax, rdx
    rax = t62;

    // 0x1406774c6: mov rdi, r13
    rdi = v5086;

    // 0x1406774c9: xor rdi, rsi
    rdi = t63;

    // 0x1406774cc: imul rdi, rsi
    rdi = t64;

    // 0x1406774d0: mov rcx, rdi
    rcx = v5257;

    // 0x1406774d3: shr rcx, 0x3c
    rcx = t65;

    // 0x1406774d7: mov r8, rdi
    r8 = v5257;

    // 0x1406774da: shr r8, 0x20
    r8 = t66;

    // 0x1406774de: shr r8, cl
    r8 = t67;

    // 0x1406774eb: xor rcx, rax
    rcx = t68;

    // 0x1406774ee: xor r8, rdi
    r8 = t69;

    // 0x1406774f1: imul r8, rsi
    r8 = t70;

    // 0x1406774f5: xor r8, rdx
    r8 = t71;

    // 0x140677502: xor rsi, r8
    rsi = t72;

    // 0x140677505: xor r9, rdx
    r9 = t73;

    // 0x140677516: add rax, r9
    rax = t74;

    // 0x14067751b: or rsi, rcx
    rsi = t75;

    // 0x14067751e: sete bl
    rbx = t76;

    // 0x14067752b: mov rdi, r13
    rdi = v5086;

    // 0x14067752e: xor rdi, rsi
    rdi = t77;

    // 0x140677531: imul rdi, rsi
    rdi = t78;

    // 0x140677535: mov rcx, rdi
    rcx = v5377;

    // 0x140677538: shr rcx, 0x3c
    rcx = t79;

    // 0x14067753c: mov r8, rdi
    r8 = v5377;

    // 0x14067753f: shr r8, 0x20
    r8 = t80;

    // 0x140677543: shr r8, cl
    r8 = t81;

    // 0x140677546: xor r8, rdi
    r8 = t82;

    // 0x140677549: imul r8, rsi
    r8 = t83;

    // 0x14067754d: xor r8, rdx
    r8 = t84;

    // 0x14067755f: sete dl
    rdx = t85;

    // 0x140677562: mov r8, rdx
    r8 = v5441;

    // 0x14067756f: mov r10, qword ptr [rbp - 0x40]
    r10 = v2922;

    // 0x140677573: mov rdi, r10
    rdi = v5447;

    // 0x14067757d: mov rcx, rdi
    rcx = v5458;

    // 0x140677584: mov rdx, rdi
    rdx = v5458;

    // 0x140677598: mov r9, qword ptr [rbp - 0x48]
    r9 = v4080;

    // 0x1406775a0: and r8d, ebx
    r8 = t86;

    // 0x1406775a3: mov r15, r8
    r15 = v5503;

    // 0x1406775bb: mov r8, r10
    r8 = v5447;

    // 0x1406775c5: mov rcx, r8
    rcx = v5545;

    // 0x1406775cc: mov rdi, r8
    rdi = v5545;

    // 0x1406775ea: mov r9, r10
    r9 = v5447;

    // 0x1406775f4: mov rcx, r9
    rcx = v5603;

    // 0x1406775fb: mov rsi, r9
    rsi = v5603;

    // 0x140677612: mov rbx, rcx
    rbx = v5634;

    // 0x140677630: mov r8, r10
    r8 = v5447;

    // 0x14067763a: mov rcx, r8
    rcx = v5683;

    // 0x140677641: mov r9, r8
    r9 = v5683;

    // 0x140677658: mov r14, rcx
    r14 = v5714;

    // 0x140677676: mov r9, rcx
    r9 = v5754;

    // 0x140677680: imul rax, r15
    rax = t87;

    // 0x140677684: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2846;

    // 0x140677694: mov r12, rcx
    r12 = v5778;

    // 0x140677697: mov r8, qword ptr [rbp - 0x20]
    r8 = v2890;

    // 0x1406776ac: sub rdi, rax
    rdi = t88;

    // 0x1406776af: imul rdi, rsi
    rdi = v5819;

    // 0x1406776b3: mov rcx, r14
    rcx = v5721;

    // 0x1406776c7: mov rbx, rcx
    rbx = v5851;

    // 0x1406776d8: mov r8, r10
    r8 = v5447;

    // 0x1406776e2: mov rcx, r8
    rcx = v5882;

    // 0x1406776e9: mov r9, r8
    r9 = v5882;

    // 0x140677704: add rdi, rax
    rdi = t89;

    // 0x140677707: mov rax, r9
    rax = v5922;

    // 0x14067770a: sub rax, rdi
    rax = t90;

    // 0x140677717: add r15, rax
    r15 = t91;

    // 0x140677724: mov r10, qword ptr [rbp - 0x30]
    r10 = v2959;

    // 0x140677728: mov r8, r10
    r8 = v5970;

    // 0x140677732: mov rcx, r8
    rcx = v5981;

    // 0x140677739: mov rsi, r8
    rsi = v5981;

    // 0x140677747: add r15, rdi
    r15 = v5940;

    // 0x14067775b: mov r8, r10
    r8 = v5970;

    // 0x140677765: mov rcx, r8
    rcx = v6044;

    // 0x14067776c: mov rax, r8
    rax = v6044;

    // 0x14067778a: mov r8, r10
    r8 = v5970;

    // 0x140677794: mov rcx, r8
    rcx = v6102;

    // 0x14067779b: mov r9, r8
    r9 = v6102;

    // 0x1406777d6: mov r8, r10
    r8 = v5970;

    // 0x1406777e0: mov rcx, r8
    rcx = v6185;

    // 0x1406777e7: mov r9, r8
    r9 = v6185;

    // 0x140677808: mov r9, r11
    r9 = v4984;

    // 0x14067781b: sub rdx, r15
    rdx = t92;

    // 0x140677834: mov r11, r8
    r11 = v6293;

    // 0x140677841: mov r8, r10
    r8 = v5970;

    // 0x14067784b: mov rcx, r8
    rcx = v6308;

    // 0x140677852: mov r10, r8
    r10 = v6308;

    // 0x140677871: mov rsi, r10
    rsi = v6366;

    // 0x140677874: sub rsi, r15
    rsi = t93;

    // 0x140677877: sub rsi, rdx
    rsi = v6386;

    // 0x140677884: mov rax, qword ptr [rbp - 0x98]
    rax = v2831;

    // 0x14067788b: mov r9, rax
    r9 = v6404;

    // 0x14067788e: xor r9, rdi
    r9 = t94;

    // 0x140677891: imul r9, rdi
    r9 = t95;

    // 0x140677895: mov rcx, r9
    rcx = v6415;

    // 0x140677898: shr rcx, 0x3c
    rcx = t96;

    // 0x14067789c: mov rbx, r9
    rbx = v6415;

    // 0x14067789f: shr rbx, 0x20
    rbx = t97;

    // 0x1406778a3: shr rbx, cl
    rbx = t98;

    // 0x1406778b0: add r8, rsi
    r8 = t99;

    // 0x1406778b3: xor rbx, r9
    rbx = t100;

    // 0x1406778b6: imul rbx, rdi
    rbx = t101;

    // 0x1406778c4: mov rdi, rax
    rdi = v6404;

    // 0x1406778c7: xor rdi, rsi
    rdi = t102;

    // 0x1406778ca: imul rdi, rsi
    rdi = t103;

    // 0x1406778ce: mov rcx, rdi
    rcx = v6476;

    // 0x1406778d1: shr rcx, 0x3c
    rcx = t104;

    // 0x1406778d5: mov r9, rdi
    r9 = v6476;

    // 0x1406778d8: shr r9, 0x20
    r9 = t105;

    // 0x1406778dc: shr r9, cl
    r9 = t106;

    // 0x1406778df: xor r9, rdi
    r9 = t107;

    // 0x1406778e2: imul r9, rsi
    r9 = t108;

    // 0x1406778e6: xor r9, rbx
    r9 = t109;

    // 0x1406778f3: xor rsi, r9
    rsi = t110;

    // 0x140677900: mov r10, rax
    r10 = v6404;

    // 0x140677903: xor r10, r9
    r10 = t111;

    // 0x140677906: imul r10, r9
    r10 = t112;

    // 0x14067790a: mov rcx, r10
    rcx = v6543;

    // 0x14067790d: shr rcx, 0x3c
    rcx = t113;

    // 0x140677911: mov rdi, r10
    rdi = v6543;

    // 0x140677914: shr rdi, 0x20
    rdi = t114;

    // 0x140677918: shr rdi, cl
    rdi = t115;

    // 0x14067791b: xor rdi, r10
    rdi = t116;

    // 0x14067791e: imul rdi, r9
    rdi = t117;

    // 0x140677922: xor rdi, rbx
    rdi = t118;

    // 0x14067792f: mov r10, rax
    r10 = v6404;

    // 0x140677932: xor r10, r9
    r10 = t119;

    // 0x140677935: imul r10, r9
    r10 = t120;

    // 0x140677939: mov rcx, r10
    rcx = v6601;

    // 0x14067793c: shr rcx, 0x3c
    rcx = t121;

    // 0x140677940: mov r14, r10
    r14 = v6601;

    // 0x140677943: shr r14, 0x20
    r14 = t122;

    // 0x140677947: shr r14, cl
    r14 = t123;

    // 0x140677954: xor rcx, rdi
    rcx = t124;

    // 0x140677957: or rcx, rsi
    rcx = t125;

    // 0x14067795a: xor r14, r10
    r14 = t126;

    // 0x14067795d: imul r14, r9
    r14 = t127;

    // 0x140677961: xor r14, rbx
    r14 = t128;

    // 0x14067796e: xor rdi, r14
    rdi = t129;

    // 0x140677975: mov r9, qword ptr [rbp - 0x70]
    r9 = v3809;

    // 0x140677983: add r11, r15
    r11 = v6014;

    // 0x140677990: sub rsi, r11
    rsi = t130;

    // 0x14067799f: or rdi, rcx
    rdi = t131;

    // 0x1406779a7: sete cl
    rcx = t132;

    // 0x1406779ad: mov r9, rcx
    r9 = v6736;

    // 0x1406779ba: xor rax, rdi
    rax = t133;

    // 0x1406779bd: imul rax, rdi
    rax = t134;

    // 0x1406779c1: mov rcx, rax
    rcx = v6754;

    // 0x1406779c4: shr rcx, 0x3c
    rcx = t135;

    // 0x1406779c8: mov r10, rax
    r10 = v6754;

    // 0x1406779cb: shr r10, 0x20
    r10 = t136;

    // 0x1406779cf: shr r10, cl
    r10 = t137;

    // 0x1406779d2: xor r10, rax
    r10 = t138;

    // 0x1406779d5: imul r10, rdi
    r10 = t139;

    // 0x1406779d9: xor r10, rbx
    r10 = t140;

    // 0x1406779e0: mov rcx, r10
    rcx = v6794;

    // 0x1406779e3: sub rcx, r15
    rcx = t141;

    // 0x1406779e6: sub rcx, rdx
    rcx = v6814;

    // 0x1406779e9: sub rcx, r8
    rcx = v6822;

    // 0x1406779ec: sub rcx, rsi
    rcx = v6830;

    // 0x1406779f9: add rax, rcx
    rax = t142;

    // 0x1406779fc: add r11, qword ptr [rbp - 0xa8]
    r11 = t143;

    // 0x140677a03: add r11, rsi
    r11 = v6856;

    // 0x140677a11: add r11, rax
    r11 = v6864;

    // 0x140677a1b: mov rax, qword ptr [rbp - 0x28]
    rax = v2985;

    // 0x140677a35: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5503;

    // 0x140677a39: imul r15, rdi
    r15 = t144;

    // 0x140677a3d: sub r11, r15
    r11 = t145;

    // 0x140677a44: sub r11, qword ptr [rbp - 0xf0]
    r11 = t146;

    // 0x140677a4b: sub r11, qword ptr [rbp - 0xf8]
    r11 = t147;

    // 0x140677a52: mov rax, qword ptr [rbp - 0x18]
    rax = v5041;

    // 0x140677a56: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5069;

    // 0x140677a5a: mov r12, qword ptr [rcx + rax]
    r12 = v3613;

    // 0x140677a5e: mov r10, r13
    r10 = v5086;

    // 0x140677a61: mov ecx, r10d
    rcx = t148;

    // 0x140677a64: and ecx, 0xbe4ff4aa
    rcx = t149;

    // 0x140677a6a: add rcx, rcx
    rcx = t150;

    // 0x140677a77: lea rax, [rsi + r13]
    rax = t151;

    // 0x140677a7b: mov rbx, rax
    rbx = v7001;

    // 0x140677a7e: sub rax, rcx
    rax = t152;

    // 0x140677a81: add r12, r11
    r12 = t153;

    // 0x140677a8e: and rbx, rcx
    rbx = t154;

    // 0x140677a91: shr r13, 0x21
    r13 = t155;

    // 0x140677a95: mov r14, r10
    r14 = v6978;

    // 0x140677a98: shr r14, 0x20
    r14 = t156;

    // 0x140677a9c: and r14d, 0xe879919
    r14 = t157;

    // 0x140677aa6: adc r13d, 0
    r13 = t158;

    // 0x140677aaa: and rax, rcx
    rax = t159;

    // 0x140677ab0: sbb r13d, r14d
    r13 = t160;

    // 0x140677ab3: add r13d, 0x4743cc8c
    r13 = t161;

    // 0x140677aba: shl r13, 0x21
    r13 = t162;

    // 0x140677abe: or r13, rax
    r13 = t163;

    // 0x140677ac1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6708;

    // 0x140677ac5: or rsi, qword ptr [rbp - 0x20]
    rsi = v6262;

    // 0x140677ac9: mov rbx, r9
    rbx = v6743;

    // 0x140677acc: or rbx, qword ptr [rbp - 0x40]
    rbx = v6337;

    // 0x140677ad0: mov rax, rbx
    rax = v7129;

    // 0x140677ad3: or rax, rsi
    rax = v7120;

    // 0x140677ad6: mov r14, rax
    r14 = v7138;

    // 0x140677add: mov rdx, rdi
    rdx = v6931;

    // 0x140677ae0: mov r8, qword ptr [rbp - 0x48]
    r8 = v5799;

    // 0x140677ae4: or rdx, r8
    rdx = t164;

    // 0x140677ae7: or rdx, rsi
    rdx = v7162;

    // 0x140677aea: or rdx, rbx
    rdx = v7169;

    // 0x140677aed: mov rax, qword ptr [rbp - 0x110]
    rax = v3011;

    // 0x140677af4: mov rcx, rax
    rcx = v7183;

    // 0x140677af7: sub rax, r10
    rax = t165;

    // 0x140677afa: mov r9, qword ptr [rbp - 0x10]
    r9 = v5851;

    // 0x140677afe: or rdx, r9
    rdx = v7176;

    // 0x140677b01: imul rdx, rax
    rdx = t166;

    // 0x140677b05: add rdx, r10
    rdx = t167;

    // 0x140677b08: mov rax, r10
    rax = v6978;

    // 0x140677b0b: sub rax, r13
    rax = t168;

    // 0x140677b0e: mov rsi, rax
    rsi = v7218;

    // 0x140677b11: imul rsi, rdi
    rsi = t169;

    // 0x140677b15: sub rcx, r13
    rcx = t170;

    // 0x140677b18: add r13, rsi
    r13 = t171;

    // 0x140677b1b: sub rcx, rsi
    rcx = t172;

    // 0x140677b1e: sub rax, rsi
    rax = t173;

    // 0x140677b21: imul rcx, r8
    rcx = v7248;

    // 0x140677b25: mov r10, r8
    r10 = v7160;

    // 0x140677b28: add r13, rcx
    r13 = t174;

    // 0x140677b2b: sub rax, rcx
    rax = t175;

    // 0x140677b2e: mov rcx, r14
    rcx = v7145;

    // 0x140677b31: mov r8, r9
    r8 = v7195;

    // 0x140677b34: or rcx, r9
    rcx = v7195;

    // 0x140677b3b: add rax, r13
    rax = v7270;

    // 0x140677b48: mov r9, qword ptr [rbp - 0x80]
    r9 = v2846;

    // 0x140677b4f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2831;

    // 0x140677b56: sub rdi, rsi
    rdi = t176;

    // 0x140677b63: add rcx, rdi
    rcx = t177;

    // 0x140677b72: or r13, qword ptr [rbp - 0x100]
    r13 = v3873;

    // 0x140677b79: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6708;

    // 0x140677b7d: or r13, rdi
    r13 = v7351;

    // 0x140677b80: or r13, rbx
    r13 = v7360;

    // 0x140677b83: imul r13, rcx
    r13 = v7332;

    // 0x140677b94: add rcx, r13
    rcx = t178;

    // 0x140677b97: add r11, qword ptr [rbp - 0xe8]
    r11 = t179;

    // 0x140677b9e: mov rsi, r8
    rsi = v7288;

    // 0x140677ba1: or rsi, r10
    rsi = v7268;

    // 0x140677ba4: imul r11, rsi
    r11 = v7396;

    // 0x140677ba8: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6937;

    // 0x140677bac: add rsi, qword ptr [rbp - 0x28]
    rsi = t180;

    // 0x140677bb0: sub r12, r11
    r12 = t181;

    // 0x140677bb3: mov r13, qword ptr [rbp - 0x20]
    r13 = v6262;

    // 0x140677bbb: or rbx, rdi
    rbx = v7358;

    // 0x140677bbe: sub rsi, r11
    rsi = t182;

    // 0x140677bc1: sub rsi, r12
    rsi = v7448;

    // 0x140677bc8: add r15, qword ptr [rbp - 0x108]
    r15 = t183;

    // 0x140677bcf: add r15, r11
    r15 = t184;

    // 0x140677bd2: add r15, r12
    r15 = v7476;

    // 0x140677bd5: add r15, rsi
    r15 = v7484;

    // 0x140677be5: mov r10, qword ptr [rbp - 0x118]
    r10 = v3041;

    // 0x140677bec: sub r10, r8
    r10 = t185;

    // 0x140677bf9: add rsi, r10
    rsi = t186;

    // 0x140677bfc: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5754;

    // 0x140677c1e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6887;

    // 0x140677c25: lea rdi, [r9 + rdi + 0x8125d]
    rdi = t187;

    // 0x140677c31: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2673;

    // 0x140677c51: setne al
    rax = t188;

    // 0x140677c54: or al, bl
    rax = t188;

    // 0x140677c56: and al, r14b
    rax = t189;

    // 0x140677c5c: or rax, qword ptr [rbp - 0x18]
    rax = v7138;

    // 0x140677c71: add rcx, rax
    rcx = v7659;

    // 0x140677c7b: mov rax, qword ptr [rbp - 0x50]
    rax = v5322;

    // 0x140677c7f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5922;

    // 0x140677c86: sub rcx, rax
    rcx = t190;

    // 0x140677c93: add r15, rcx
    r15 = t191;

    // 0x140677c9b: lea r8, [rax + r15]
    r8 = v7686;

    // 0x140677c9f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2972;

    // 0x140677ca6: mov rax, rdx
    rax = v7714;

    // 0x140677ca9: sub rax, r8
    rax = t192;

    // 0x140677cb6: add rcx, rax
    rcx = t193;

    // 0x140677cbd: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2805;

    // 0x140677cc4: add r8, r14
    r8 = t194;

    // 0x140677cc7: mov rax, qword ptr [rbp - 0x90]
    rax = v3054;

    // 0x140677cce: sub rax, r8
    rax = t195;

    // 0x140677cd1: sub rax, rcx
    rax = v7752;

    // 0x140677cde: add r10, rax
    r10 = t196;

    // 0x140677ceb: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5503;

    // 0x140677cef: imul rax, rbx
    rax = t197;

    // 0x140677cfd: imul rbx, r13
    rbx = t198;

    // 0x140677d01: add rbx, rdx
    rbx = t199;

    // 0x140677d04: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6366;

    // 0x140677d18: add rdx, qword ptr [rbp - 0x70]
    rdx = t200;

    // 0x140677d1c: mov r9, qword ptr [rbp - 0x30]
    r9 = v6708;

    // 0x140677d24: sub rdx, rdi
    rdx = v7820;

    // 0x140677d31: add r11, rdx
    r11 = t201;

    // 0x140677d34: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6743;

    // 0x140677d3f: or r12, r9
    r12 = v7828;

    // 0x140677d50: sub rdx, r8
    rdx = t202;

    // 0x140677d53: mov r9, qword ptr [rbp - 0x40]
    r9 = v6337;

    // 0x140677d5b: sub rdx, rcx
    rdx = v7874;

    // 0x140677d5e: sub rdx, r10
    rdx = v7888;

    // 0x140677d6b: add r8, rdx
    r8 = t203;

    // 0x140677d6e: mov rdx, r14
    rdx = v7740;

    // 0x140677d71: mov r14, qword ptr [rbp - 0x50]
    r14 = v5322;

    // 0x140677d75: add r14, rdx
    r14 = t204;

    // 0x140677d78: add r14, r15
    r14 = v7918;

    // 0x140677d7b: add r14, rcx
    r14 = v7926;

    // 0x140677d7e: add r14, r10
    r14 = v7934;

    // 0x140677d8b: add rcx, r14
    rcx = t205;

    // 0x140677d92: add rcx, r8
    rcx = v7952;

    // 0x140677d95: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x140677da6: add rsi, rdi
    rsi = v7985;

    // 0x140677db6: add rcx, r11
    rcx = v8003;

    // 0x140677dc0: mov rdi, r8
    rdi = v7972;

    // 0x140677dcd: add rcx, rax
    rcx = t206;

    // 0x140677dd0: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8034;

    // 0x140677dd5: sub rax, rcx
    rax = t207;

    // 0x140677dd8: add r13, rax
    r13 = t208;

    // 0x140677de0: sub rax, r13
    rax = v8046;

    // 0x140677ded: add rdx, rax
    rdx = t209;

    // 0x140677df5: sub rax, rdx
    rax = v8066;

    // 0x140677e02: add rsi, rax
    rsi = t210;

    // 0x140677e09: sub rax, rsi
    rax = v8088;

    // 0x140677e0c: mov r8, rsi
    r8 = v8106;

    // 0x140677e19: add rsi, rax
    rsi = t211;

    // 0x140677e20: add rbx, rcx
    rbx = t212;

    // 0x140677e23: add rbx, r13
    rbx = v8134;

    // 0x140677e26: add rbx, rdx
    rbx = v8142;

    // 0x140677e29: add rbx, r8
    rbx = v8150;

    // 0x140677e2c: add rbx, rsi
    rbx = v8158;

    // 0x140677e39: add rax, rbx
    rax = t213;

    // 0x140677e3c: add rax, qword ptr [rbp - 0x28]
    rax = t214;

    // 0x140677e40: mov r12, rdi
    r12 = v8030;

    // 0x140677e4a: pop rbp
    rbp = v2057;

    // 0x1403f5379: mov rsp, r12
    rsp = v8192;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7301;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7388;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7492;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7208;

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
    rdx = v7667;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f5389: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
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
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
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

    // 0x14038e4f7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019fdeb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019fdf9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14019fe0e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140676d0f: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140676d1e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x27;
    *(uint8_t*)0x7fff001fed8e = 0xc4;
    *(uint8_t*)0x7fff001fed8d = 0x71;
    *(uint8_t*)0x7fff001fed8c = 0xc6;
    *(uint8_t*)0x7fff001fed8b = 0xca;
    *(uint8_t*)0x7fff001fed8a = 0x6f;
    *(uint8_t*)0x7fff001fed89 = 0xfb;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x140676d2a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t299;
    *(uint8_t*)0x7fff001fed56 = t300;
    *(uint8_t*)0x7fff001fed55 = t301;
    *(uint8_t*)0x7fff001fed54 = t302;
    *(uint8_t*)0x7fff001fed53 = t303;
    *(uint8_t*)0x7fff001fed52 = t304;
    *(uint8_t*)0x7fff001fed51 = t305;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x140676d36: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t306;
    *(uint8_t*)0x7fff001fed9e = t307;
    *(uint8_t*)0x7fff001fed9d = t308;
    *(uint8_t*)0x7fff001fed9c = t309;
    *(uint8_t*)0x7fff001fed9b = t310;
    *(uint8_t*)0x7fff001fed9a = t311;
    *(uint8_t*)0x7fff001fed99 = t312;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x140676d64: cmp r13, rax
    *(bytes<0>*)<sym> = 0x314cdc1b2f565da1;

    // 0x140676d67: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140676d77: cmp r13, rax
    *(bytes<0>*)<sym> = 0x314cdc1b2f565da2;

    // 0x140676da3: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2922;

    // 0x140676dc6: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2959;

    // 0x140676dd2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2972;

    // 0x140676de1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2985;

    // 0x140676ded: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t313;
    *(uint8_t*)0x7fff001fede6 = t314;
    *(uint8_t*)0x7fff001fede5 = t315;
    *(uint8_t*)0x7fff001fede4 = t316;
    *(uint8_t*)0x7fff001fede3 = t317;
    *(uint8_t*)0x7fff001fede2 = t318;
    *(uint8_t*)0x7fff001fede1 = t319;
    *(uint64_t*)0x7fff001fede0 = v2998;

    // 0x140676df9: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t320;
    *(uint8_t*)0x7fff001fed26 = t321;
    *(uint8_t*)0x7fff001fed25 = t322;
    *(uint8_t*)0x7fff001fed24 = t323;
    *(uint8_t*)0x7fff001fed23 = t324;
    *(uint8_t*)0x7fff001fed22 = t325;
    *(uint8_t*)0x7fff001fed21 = t326;
    *(uint64_t*)0x7fff001fed20 = v3011;

    // 0x140676e10: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t327;
    *(uint8_t*)0x7fff001fee1e = t328;
    *(uint8_t*)0x7fff001fee1d = t329;
    *(uint8_t*)0x7fff001fee1c = t330;
    *(uint8_t*)0x7fff001fee1b = t331;
    *(uint8_t*)0x7fff001fee1a = t332;
    *(uint8_t*)0x7fff001fee19 = t333;
    *(uint64_t*)0x7fff001fee18 = v3026;

    // 0x140676e24: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t334;
    *(uint8_t*)0x7fff001fed1e = t335;
    *(uint8_t*)0x7fff001fed1d = t336;
    *(uint8_t*)0x7fff001fed1c = t337;
    *(uint8_t*)0x7fff001fed1b = t338;
    *(uint8_t*)0x7fff001fed1a = t339;
    *(uint8_t*)0x7fff001fed19 = t340;
    *(uint64_t*)0x7fff001fed18 = v3041;

    // 0x140676e33: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x34;
    *(uint8_t*)0x7fff001feda6 = 0x4a;
    *(uint8_t*)0x7fff001feda5 = 0x35;
    *(uint8_t*)0x7fff001feda4 = 0x1b;
    *(uint8_t*)0x7fff001feda3 = 0x70;
    *(uint8_t*)0x7fff001feda2 = 0x3;
    *(uint8_t*)0x7fff001feda1 = 0xf4;
    *(uint64_t*)0x7fff001feda0 = v3054;

    // 0x140676e44: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7fff001fed87 = t320;
    *(uint8_t*)0x7fff001fed86 = t321;
    *(uint8_t*)0x7fff001fed85 = t322;
    *(uint8_t*)0x7fff001fed84 = t323;
    *(uint8_t*)0x7fff001fed83 = t324;
    *(uint8_t*)0x7fff001fed82 = t325;
    *(uint8_t*)0x7fff001fed81 = t326;
    *(uint64_t*)0x7fff001fed80 = v3011;

    // 0x140676e7c: mov qword ptr [r8 + rdx], rsi
    *(uint8_t*)0x7fff001fed87 = t341;
    *(uint8_t*)0x7fff001fed86 = t342;
    *(uint8_t*)0x7fff001fed85 = t343;
    *(uint8_t*)0x7fff001fed84 = t344;
    *(uint8_t*)0x7fff001fed83 = t345;
    *(uint8_t*)0x7fff001fed82 = t346;
    *(uint8_t*)0x7fff001fed81 = t347;
    *(uint64_t*)0x7fff001fed80 = v2955;

    // 0x140676eb4: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed87 = t313;
    *(uint8_t*)0x7fff001fed86 = t314;
    *(uint8_t*)0x7fff001fed85 = t315;
    *(uint8_t*)0x7fff001fed84 = t316;
    *(uint8_t*)0x7fff001fed83 = t317;
    *(uint8_t*)0x7fff001fed82 = t318;
    *(uint8_t*)0x7fff001fed81 = t319;
    *(uint64_t*)0x7fff001fed80 = v2998;

    // 0x140676eec: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed80 = v2922;

    // 0x140676f24: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed87 = t348;
    *(uint8_t*)0x7fff001fed86 = t349;
    *(uint8_t*)0x7fff001fed85 = t350;
    *(uint8_t*)0x7fff001fed84 = t351;
    *(uint8_t*)0x7fff001fed83 = t352;
    *(uint8_t*)0x7fff001fed82 = t353;
    *(uint8_t*)0x7fff001fed81 = t354;
    *(uint64_t*)0x7fff001fed80 = v2957;

    // 0x140676f5c: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fed87 = t355;
    *(uint8_t*)0x7fff001fed86 = t356;
    *(uint8_t*)0x7fff001fed85 = t357;
    *(uint8_t*)0x7fff001fed84 = t358;
    *(uint8_t*)0x7fff001fed83 = t359;
    *(uint8_t*)0x7fff001fed82 = t360;
    *(uint8_t*)0x7fff001fed81 = t361;
    *(uint64_t*)0x7fff001fed80 = v3039;

    // 0x140676f94: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fed87 = t362;
    *(uint8_t*)0x7fff001fed86 = t363;
    *(uint8_t*)0x7fff001fed85 = t364;
    *(uint8_t*)0x7fff001fed84 = t365;
    *(uint8_t*)0x7fff001fed83 = t366;
    *(uint8_t*)0x7fff001fed82 = t367;
    *(uint8_t*)0x7fff001fed81 = t368;
    *(uint64_t*)0x7fff001fed80 = v3024;

    // 0x140676fd0: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed87 = t369;
    *(uint8_t*)0x7fff001fed86 = t370;
    *(uint8_t*)0x7fff001fed85 = t371;
    *(uint8_t*)0x7fff001fed84 = t372;
    *(uint8_t*)0x7fff001fed83 = t373;
    *(uint8_t*)0x7fff001fed82 = t374;
    *(uint8_t*)0x7fff001fed81 = t375;
    *(uint64_t*)0x7fff001fed80 = v3503;

    // 0x140676ffb: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xc2;
    *(uint8_t*)0x7fff001fed3e = 0xf9;
    *(uint8_t*)0x7fff001fed3d = 0x47;
    *(uint8_t*)0x7fff001fed3c = 0x92;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0x81;
    *(uint8_t*)0x7fff001fed39 = 0x69;
    *(uint64_t*)0x7fff001fed38 = v3537;

    // 0x14067701d: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3579;

    // 0x14067702e: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fed80 = v3527;

    // 0x140677035: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x9b;
    *(uint8_t*)0x7fff001fed2e = 0xd0;
    *(uint8_t*)0x7fff001fed2d = 0x23;
    *(uint8_t*)0x7fff001fed2c = 0xda;
    *(uint8_t*)0x7fff001fed2b = 0xf8;
    *(uint8_t*)0x7fff001fed2a = 0x88;
    *(uint8_t*)0x7fff001fed29 = 0xd4;
    *(uint64_t*)0x7fff001fed28 = v3594;

    // 0x140677071: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2890;

    // 0x140677085: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t355;
    *(uint8_t*)0x7fff001fedce = t356;
    *(uint8_t*)0x7fff001fedcd = t357;
    *(uint8_t*)0x7fff001fedcc = t358;
    *(uint8_t*)0x7fff001fedcb = t359;
    *(uint8_t*)0x7fff001fedca = t360;
    *(uint8_t*)0x7fff001fedc9 = t361;
    *(uint64_t*)0x7fff001fedc8 = v3039;

    // 0x14067708f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t376;
    *(uint8_t*)0x7fff001fedfe = t377;
    *(uint8_t*)0x7fff001fedfd = t378;
    *(uint8_t*)0x7fff001fedfc = t379;
    *(uint8_t*)0x7fff001fedfb = t380;
    *(uint8_t*)0x7fff001fedfa = t381;
    *(uint8_t*)0x7fff001fedf9 = t382;
    *(uint64_t*)0x7fff001fedf8 = v3713;

    // 0x14067709e: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t383;
    *(uint8_t*)0x7fff001fee1e = t384;
    *(uint8_t*)0x7fff001fee1d = t385;
    *(uint8_t*)0x7fff001fee1c = t386;
    *(uint8_t*)0x7fff001fee1b = t387;
    *(uint8_t*)0x7fff001fee1a = t388;
    *(uint8_t*)0x7fff001fee19 = t389;
    *(uint64_t*)0x7fff001fee18 = v3740;

    // 0x1406770a2: cmp rdx, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x1406770a5: mov ecx, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x1406770a7: adc ecx, 0
    *(bytes<0>*)<sym> = t392;

    // 0x1406770bd: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xc7ec100233aa9462;

    // 0x1406770ce: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed87 = 0x9b;
    *(uint8_t*)0x7fff001fed86 = 0xd0;
    *(uint8_t*)0x7fff001fed85 = 0x23;
    *(uint8_t*)0x7fff001fed84 = 0xda;
    *(uint8_t*)0x7fff001fed83 = 0xf8;
    *(uint8_t*)0x7fff001fed82 = 0x88;
    *(uint8_t*)0x7fff001fed81 = 0xd4;
    *(uint64_t*)0x7fff001fed80 = v3613;

    // 0x1406770de: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe3663210aaae0d90;

    // 0x1406770e7: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3841;

    // 0x1406770f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe3663210aaae0d8f;

    // 0x1406770fd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3873;

    // 0x140677107: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3809;

    // 0x14067711b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3886;

    // 0x140677164: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x140677191: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4080;

    // 0x1406771e3: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0xbe;
    *(uint8_t*)0x7fff001fedb6 = 0xae;
    *(uint8_t*)0x7fff001fedb5 = 0x39;
    *(uint8_t*)0x7fff001fedb4 = 0x25;
    *(uint8_t*)0x7fff001fedb3 = 0xe5;
    *(uint8_t*)0x7fff001fedb2 = 0xad;
    *(uint8_t*)0x7fff001fedb1 = 0x2b;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x1406771ea: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4168;

    // 0x14067721c: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x14067723f: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140677245: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x6edfb6;

    // 0x140677290: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067729d: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406772ac: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x65c304;

    // 0x1406772d3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x45;
    *(uint8_t*)0x7fff001fed4e = 0x8b;
    *(uint8_t*)0x7fff001fed4d = 0x65;
    *(uint8_t*)0x7fff001fed4c = 0xc3;
    *(uint8_t*)0x7fff001fed4b = 0x4;
    *(uint8_t*)0x7fff001fed4a = 0x6e;
    *(uint8_t*)0x7fff001fed49 = 0xdf;
    *(uint64_t*)0x7fff001fed48 = v4539;

    // 0x140677336: or edx, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x140677338: add eax, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x14067733a: sub eax, edx
    *(bytes<0>*)<sym> = t395;

    // 0x140677347: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4694;

    // 0x140677393: cmp r10, rdi
    *(bytes<0>*)<sym> = t396;

    // 0x140677396: adc eax, 0
    *(bytes<0>*)<sym> = t397;

    // 0x140677399: cmp r10, r12
    *(bytes<0>*)<sym> = t398;

    // 0x14067739c: sbb eax, 0
    *(bytes<0>*)<sym> = t399;

    // 0x1406773a2: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1406773a9: cmp r8, r14
    *(bytes<0>*)<sym> = 0xaf888dfff;

    // 0x1406773b6: and ecx, eax
    *(bytes<0>*)<sym> = t400;

    // 0x1406773b8: cmp rbx, r12
    *(bytes<0>*)<sym> = t401;

    // 0x1406773bb: adc r9d, eax
    *(bytes<0>*)<sym> = t402;

    // 0x1406773cb: cmp rbx, r11
    *(bytes<0>*)<sym> = t403;

    // 0x1406773ce: sbb r9d, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x140677405: cmp rax, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t405;

    // 0x14067740d: adc ecx, 0
    *(bytes<0>*)<sym> = t406;

    // 0x140677417: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t407;
    *(uint8_t*)0x7fff001fee1e = t408;
    *(uint8_t*)0x7fff001fee1d = t409;
    *(uint8_t*)0x7fff001fee1c = t410;
    *(uint8_t*)0x7fff001fee1b = t411;
    *(uint8_t*)0x7fff001fee1a = t412;
    *(uint8_t*)0x7fff001fee19 = t413;
    *(uint64_t*)0x7fff001fee18 = v5041;

    // 0x14067742a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t414;
    *(uint8_t*)0x7fff001fedce = t415;
    *(uint8_t*)0x7fff001fedcd = t416;
    *(uint8_t*)0x7fff001fedcc = t417;
    *(uint8_t*)0x7fff001fedcb = t418;
    *(uint8_t*)0x7fff001fedca = t419;
    *(uint8_t*)0x7fff001fedc9 = t420;
    *(uint64_t*)0x7fff001fedc8 = v5069;

    // 0x140677508: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t421;
    *(uint8_t*)0x7fff001fede6 = t422;
    *(uint8_t*)0x7fff001fede5 = t423;
    *(uint8_t*)0x7fff001fede4 = t424;
    *(uint8_t*)0x7fff001fede3 = t425;
    *(uint8_t*)0x7fff001fede2 = t426;
    *(uint8_t*)0x7fff001fede1 = t427;
    *(uint64_t*)0x7fff001fede0 = v5322;

    // 0x14067755c: cmp r8, rcx
    *(bytes<0>*)<sym> = t428;

    // 0x14067759c: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v4990;

    // 0x1406775a0: and r8d, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x1406775a6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t430;
    *(uint8_t*)0x7fff001fedfe = t431;
    *(uint8_t*)0x7fff001fedfd = t432;
    *(uint8_t*)0x7fff001fedfc = t433;
    *(uint8_t*)0x7fff001fedfb = t434;
    *(uint8_t*)0x7fff001fedfa = t435;
    *(uint8_t*)0x7fff001fedf9 = t436;
    *(uint64_t*)0x7fff001fedf8 = v5503;

    // 0x140677615: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x39;
    *(uint8_t*)0x7fff001fed5e = 0x3a;
    *(uint8_t*)0x7fff001fed5d = 0x55;
    *(uint8_t*)0x7fff001fed5c = 0xa2;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0xeb;
    *(uint8_t*)0x7fff001fed59 = 0xd9;
    *(uint64_t*)0x7fff001fed58 = v5634;

    // 0x14067765b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x47;
    *(uint8_t*)0x7fff001fedd6 = 0x86;
    *(uint8_t*)0x7fff001fedd5 = 0x9;
    *(uint8_t*)0x7fff001fedd4 = 0x22;
    *(uint8_t*)0x7fff001fedd3 = 0x20;
    *(uint8_t*)0x7fff001fedd2 = 0x1d;
    *(uint8_t*)0x7fff001fedd1 = 0xfb;
    *(uint64_t*)0x7fff001fedd0 = v5714;

    // 0x140677679: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x48;
    *(uint8_t*)0x7fff001fed6e = 0xab;
    *(uint8_t*)0x7fff001fed6d = 0xba;
    *(uint8_t*)0x7fff001fed6c = 0x2f;
    *(uint8_t*)0x7fff001fed6b = 0x67;
    *(uint8_t*)0x7fff001fed6a = 0x7e;
    *(uint8_t*)0x7fff001fed69 = 0x5f;
    *(uint64_t*)0x7fff001fed68 = v5754;

    // 0x14067768e: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xe6;

    // 0x14067769e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5799;

    // 0x1406776ca: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5851;

    // 0x1406776fd: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x66;
    *(uint8_t*)0x7fff001fed66 = 0x59;
    *(uint8_t*)0x7fff001fed65 = 0x42;
    *(uint8_t*)0x7fff001fed64 = 0xc1;
    *(uint8_t*)0x7fff001fed63 = 0x61;
    *(uint8_t*)0x7fff001fed62 = 0xa7;
    *(uint8_t*)0x7fff001fed61 = 0xc6;
    *(uint64_t*)0x7fff001fed60 = v5922;

    // 0x140677822: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6262;

    // 0x14067785f: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6337;

    // 0x14067786d: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x57;
    *(uint8_t*)0x7fff001fedde = 0xb5;
    *(uint8_t*)0x7fff001feddd = 0x9a;
    *(uint8_t*)0x7fff001feddc = 0x70;
    *(uint8_t*)0x7fff001feddb = 0x55;
    *(uint8_t*)0x7fff001fedda = 0xea;
    *(uint8_t*)0x7fff001fedd9 = 0x4d;
    *(uint64_t*)0x7fff001fedd8 = v6366;

    // 0x140677997: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6708;

    // 0x1406779dc: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t437;
    *(uint8_t*)0x7fff001fedc6 = t438;
    *(uint8_t*)0x7fff001fedc5 = t439;
    *(uint8_t*)0x7fff001fedc4 = t440;
    *(uint8_t*)0x7fff001fedc3 = t441;
    *(uint8_t*)0x7fff001fedc2 = t442;
    *(uint8_t*)0x7fff001fedc1 = t443;
    *(uint64_t*)0x7fff001fedc0 = v6794;

    // 0x140677a0a: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6743;

    // 0x140677a14: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t444;
    *(uint8_t*)0x7fff001fed7e = t445;
    *(uint8_t*)0x7fff001fed7d = t446;
    *(uint8_t*)0x7fff001fed7c = t447;
    *(uint8_t*)0x7fff001fed7b = t448;
    *(uint8_t*)0x7fff001fed7a = t449;
    *(uint8_t*)0x7fff001fed79 = t450;
    *(uint64_t*)0x7fff001fed78 = v6887;

    // 0x140677a23: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6908;

    // 0x140677a40: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t451;
    *(uint8_t*)0x7fff001fedbe = t452;
    *(uint8_t*)0x7fff001fedbd = t453;
    *(uint8_t*)0x7fff001fedbc = t454;
    *(uint8_t*)0x7fff001fedbb = t455;
    *(uint8_t*)0x7fff001fedba = t456;
    *(uint8_t*)0x7fff001fedb9 = t457;
    *(uint64_t*)0x7fff001fedb8 = v6937;

    // 0x140677a61: mov ecx, r10d
    *(bytes<0>*)<sym> = t458;

    // 0x140677a64: and ecx, 0xbe4ff4aa
    *(bytes<0>*)<sym> = t459;

    // 0x140677a9c: and r14d, 0xe879919
    *(bytes<0>*)<sym> = t460;

    // 0x140677aa3: cmp rbx, rsi
    *(bytes<0>*)<sym> = t461;

    // 0x140677aa6: adc r13d, 0
    *(bytes<0>*)<sym> = t462;

    // 0x140677aad: cmp rbx, rax
    *(bytes<0>*)<sym> = t463;

    // 0x140677ab0: sbb r13d, r14d
    *(bytes<0>*)<sym> = t464;

    // 0x140677ab3: add r13d, 0x4743cc8c
    *(bytes<0>*)<sym> = t465;

    // 0x140677ad9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7138;

    // 0x140677c2d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t466;
    *(uint8_t*)0x7fff001fee0e = t467;
    *(uint8_t*)0x7fff001fee0d = t468;
    *(uint8_t*)0x7fff001fee0c = t469;
    *(uint8_t*)0x7fff001fee0b = t470;
    *(uint8_t*)0x7fff001fee0a = t471;
    *(uint8_t*)0x7fff001fee09 = t472;
    *(uint64_t*)0x7fff001fee08 = v7558;

    // 0x140677c38: mov qword ptr [r11], rdi
    *(uint8_t*)0x7fff001fee47 = t466;
    *(uint8_t*)0x7fff001fee46 = t467;
    *(uint8_t*)0x7fff001fee45 = t468;
    *(uint8_t*)0x7fff001fee44 = t469;
    *(uint8_t*)0x7fff001fee43 = t470;
    *(uint8_t*)0x7fff001fee42 = t471;
    *(uint8_t*)0x7fff001fee41 = t472;
    *(uint64_t*)0x7fff001fee40 = v7558;

    // 0x140677c3b: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v7301;

    // 0x140677c3f: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v7388;

    // 0x140677c43: mov qword ptr [r11 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v7492;

    // 0x140677c4a: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t494;
    *(uint8_t*)0x7fff001fef46 = t495;
    *(uint8_t*)0x7fff001fef45 = t496;
    *(uint8_t*)0x7fff001fef44 = t497;
    *(uint8_t*)0x7fff001fef43 = t498;
    *(uint8_t*)0x7fff001fef42 = t499;
    *(uint8_t*)0x7fff001fef41 = t500;
    *(uint64_t*)0x7fff001fef40 = v7208;

    // 0x140677c74: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v7667;

    // 0x140677d9c: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t501;
    *(uint8_t*)0x7fff001fefde = t502;
    *(uint8_t*)0x7fff001fefdd = t503;
    *(uint8_t*)0x7fff001fefdc = t504;
    *(uint8_t*)0x7fff001fefdb = t505;
    *(uint8_t*)0x7fff001fefda = t506;
    *(uint8_t*)0x7fff001fefd9 = t507;
    *(uint64_t*)0x7fff001fefd8 = v7964;

    // 0x140677db9: mov qword ptr [r8 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xfa;
    *(uint8_t*)0x7fff001fefe6 = 0xeb;
    *(uint8_t*)0x7fff001fefe5 = 0x8;
    *(uint8_t*)0x7fff001fefe4 = 0x4e;
    *(uint8_t*)0x7fff001fefe3 = 0x34;
    *(uint8_t*)0x7fff001fefe2 = 0xa0;
    *(uint8_t*)0x7fff001fefe1 = 0xe4;
    *(uint64_t*)0x7fff001fefe0 = v8011;

    // 0x1403f537c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1403f5381;

    // 0x1403f5389: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1403f538d;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t508;
    *(uint8_t*)0x458b65c3046edfb6 = t508;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t509;
    *(uint8_t*)0x458b65c3046edfb6 = t509;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t510;
    *(uint8_t*)0x458b65c3046edfb6 = t510;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t511;
    *(uint8_t*)0x458b65c3046edfb6 = t511;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t512;
    *(uint8_t*)0x458b65c3046edfb6 = t512;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t513;
    *(uint8_t*)0x458b65c3046edfb6 = t513;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t514;
    *(uint8_t*)0x458b65c3046edfb6 = t514;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t515;
    *(uint8_t*)0x458b65c3046edfb6 = t515;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t516;
    *(uint8_t*)0x458b65c3046edfb6 = t516;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t517;
    *(uint8_t*)0x458b65c3046edfb6 = t517;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t518;
    *(uint8_t*)0x458b65c3046edfb6 = t518;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t519;
    *(uint8_t*)0x458b65c3046edfb6 = t519;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t520;
    *(uint8_t*)0x458b65c3046edfb6 = t520;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t521;
    *(uint8_t*)0x458b65c3046edfb6 = t521;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t522;
    *(uint8_t*)0x458b65c3046edfb6 = t522;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t523;
    *(uint8_t*)0x458b65c3046edfb6 = t523;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t524;
    *(uint8_t*)0x458b65c3046edfb6 = t524;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t525;
    *(uint8_t*)0x458b65c3046edfb6 = t525;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t526;
    *(uint8_t*)0x458b65c3046edfb6 = t526;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t527;
    *(uint8_t*)0x458b65c3046edfb6 = t527;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t528;
    *(uint8_t*)0x458b65c3046edfb6 = t528;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t529;
    *(uint8_t*)0x458b65c3046edfb6 = t529;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t530;
    *(uint8_t*)0x458b65c3046edfb6 = t530;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t531;
    *(uint8_t*)0x458b65c3046edfb6 = t531;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t532;
    *(uint8_t*)0x458b65c3046edfb6 = t532;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t533;
    *(uint8_t*)0x458b65c3046edfb6 = t533;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t534;
    *(uint8_t*)0x458b65c3046edfb6 = t534;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t535;
    *(uint8_t*)0x458b65c3046edfb6 = t535;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t536;
    *(uint8_t*)0x458b65c3046edfb6 = t536;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t537;
    *(uint8_t*)0x458b65c3046edfb6 = t537;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t538;
    *(uint8_t*)0x458b65c3046edfb6 = t538;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t539;
    *(uint8_t*)0x458b65c3046edfb6 = t539;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t540;
    *(uint8_t*)0x458b65c3046edfb6 = t540;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t541;
    *(uint8_t*)0x458b65c3046edfb6 = t541;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t542;
    *(uint8_t*)0x458b65c3046edfb6 = t542;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t543;
    *(uint8_t*)0x458b65c3046edfb6 = t543;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t544;
    *(uint8_t*)0x458b65c3046edfb6 = t544;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t545;
    *(uint8_t*)0x458b65c3046edfb6 = t545;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t546;
    *(uint8_t*)0x458b65c3046edfb6 = t546;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t547;
    *(uint8_t*)0x458b65c3046edfb6 = t547;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t548;
    *(uint8_t*)0x458b65c3046edfb6 = t548;

    // 0x458b65c3046ee008: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t549;
    *(uint8_t*)0x458b65c3046edfb6 = t549;

    // 0x458b65c3046ee00a: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t550;
    *(uint8_t*)0x458b65c3046edfb6 = t550;
```
