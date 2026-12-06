# Devirtualized pseudocode — chain bdll_1803c133a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c133a` |
| seed | `0xab92c5d181342fa5` |
| insns_emulated | `3803` |
| expected_insns | `1136` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe312f19a100abd85` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1069 |
| raw mem_writes | 6482 |
| stmts after lifting | 2425 |
| constant-only writes before fold | 1399 |
| constant-only writes after fold  | 1399 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 778 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0xe312f19a100aa92b
   rcx = 0x7fff001ff030
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe312f19a100abd87
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2869)
    t2 = zext<?>(v2872)
    t3 = zext<?>(v2880)
    t4 = zext<?>(v2883)
    t5 = (v2891 >> 0x1e)
    t6 = zext<?>(v2913)
    t7 = zext<?>(v2916)
    t8 = zext<?>(v2945)
    t9 = zext<?>(v2954)
   t10 = (v2946 << 0x1e)
   t11 = (v2884 | v2962)
   t12 = (v2976 >> 0x3c)
   t13 = concat(extract<63:8>(v2978), (extract<7:0>(v2978) + zext<?>(v2987)))
   t14 = zext<?>(v3015)
   t15 = (v3016 << 0x3c)
   t16 = (v3025 & v2969)
   t17 = (v3027 - v3034)
   t18 = (v3036 + v3018)
   t19 = (v3516 - v3155)
   t20 = (v3666 - v3155)
   t21 = (v3679 + v3646)
   t22 = (v3687 - v3706)
   t23 = (v3718 + v3710)
   t24 = (v3706 + v3155)
   t25 = (v4011 + v3088)
   t26 = (v4026 - v4018)
   t27 = (v4036 + v4028)
   t28 = (v4028 + v4167)
   t29 = (v3101 - v4018)
   t30 = (v4204 + v4195)
   t31 = (v4220 - v4189)
   t32 = (v4236 + v4228)
   t33 = (v4246 + v4189)
   t34 = (v5146 ^ v5142)
   t35 = (v5148 * v5142)
   t36 = (v5159 >> 0x3c)
   t37 = (v5168 >> 0x20)
   t38 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
   t39 = (v5177 ^ v5155)
   t40 = (v5194 * v5142)
   t41 = (v5207 ^ v5205)
   t42 = (v5209 * v5205)
   t43 = (v5220 >> 0x3c)
   t44 = (v5229 >> 0x20)
   t45 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
   t46 = (v5238 ^ v5216)
   t47 = (v5245 * v5205)
   t48 = (v5252 ^ v5201)
   t49 = (v5263 ^ v5256)
   t50 = (v5274 ^ v5272)
   t51 = (v5276 * v5272)
   t52 = (v5287 >> 0x3c)
   t53 = (v5296 >> 0x20)
   t54 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t55 = (v5305 ^ v5283)
   t56 = (v5312 * v5272)
   t57 = (v5319 ^ v5201)
   t58 = (v5332 ^ v5330)
   t59 = (v5334 * v5330)
   t60 = (v5345 >> 0x3c)
   t61 = (v5354 >> 0x20)
   t62 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t63 = (v5370 ^ v5323)
   t64 = (v5372 | v5265)
   t65 = (v5363 ^ v5341)
   t66 = (v5386 * v5330)
   t67 = (v5393 ^ v5201)
   t68 = (v5404 ^ v5397)
   t69 = (v5406 | v5379)
   t70 = concat(0x0, ((v5476 == 1) ? 0x1 : 0x0))
   t71 = (v5482 ^ v5480)
   t72 = (v5484 * v5480)
   t73 = (v5495 >> 0x3c)
   t74 = (v5504 >> 0x20)
   t75 = (v5506 >> (zext<64>(extract<7:0>(v5497)) & 0x3f))
   t76 = zext<?>(v5520)
   t77 = (v5513 ^ v5491)
   t78 = (v5539 * v5480)
   t79 = (v5546 ^ v5201)
   t80 = (v5550 - v5192)
   t81 = (v5557 - v5460)
   t82 = (v5628 + v5578)
   t83 = (v5630 * v5521)
   t84 = (v5460 + v5783)
   t85 = (v5798 + v5565)
   t86 = (v5808 - v5800)
   t87 = (v6018 - v5783)
   t88 = (v6042 + v6034)
   t89 = (v5800 + v2792)
   t90 = (v6068 + v6060)
   t91 = (v6112 - v6114)
   t92 = (v6167 - v6160)
   t93 = (v6177 + v6169)
   t94 = (v6246 * v6179)
   t95 = (v6259 + v6253)
   t96 = (v6309 * v6311)
   t97 = (v6311 - v6317)
   t98 = (v6296 - v6317)
   t99 = (v6344 - v6340)
  t100 = (v6317 + v6340)
  t101 = (v6340 + v6362)
  t102 = (v6319 - v6374)
  t103 = (v6313 - v6366)
  t104 = (v6366 + v6362)
  t105 = (v6390 - v6362)
  t106 = (v6382 * v6211)
  t107 = (v6398 + v6408)
  t108 = (v6400 - v6408)
  t109 = (v6462 ^ v6470)
  t110 = (v6479 * v6481)
  t111 = (v6481 - v6472)
  t112 = (v6506 + v6472)
  t113 = (v6483 - v6510)
  t114 = (v6526 - v6510)
  t115 = (v6487 - v6552)
  t116 = (v6536 + v6572)
  t117 = (v6560 - v6572)
  t118 = (v6584 * v6598)
  t119 = (v6605 + v6576)
  t120 = (v6617 - v6619)
  t121 = (v6652 - v6654)
  t122 = (v6707 | v6596)
  t123 = (v6697 * v6721)
  t124 = (v6734 - v6728)
  t125 = (v6781 - v6470)
  t126 = (v6814 - v6472)
  t127 = (v6816 * v6721)
  t128 = (v6828 - v6472)
  t129 = (v6830 - v6824)
  t130 = (v6850 + v6472)
  t131 = (v7671 * v7679)
  t132 = (v7687 - v7681)
  t133 = (v7695 - v7659)
  t134 = (v7711 + v7681)
  t135 = (v7741 + v3155)
  t136 = (v7743 * v6213)
  t137 = (v7755 - v7751)
  t138 = (v7751 + v6288)
  t139 = (v7993 | v7679)
  t140 = (v8009 | v7984)
  t141 = (v8023 * v8016)
  t142 = (v8029 + v8025)
  t143 = (v8457 * v8007)
  t144 = (v8447 - v8465)
  t145 = (v8477 + v8469)
  t146 = (v8515 + v8465)
  t147 = (v8539 + v8531)
  t148 = (v8541 + v7830)
  t149 = extract<63:56>(v2059)
  t150 = extract<55:48>(v2059)
  t151 = extract<47:40>(v2059)
  t152 = extract<39:32>(v2059)
  t153 = extract<31:24>(v2059)
  t154 = extract<23:16>(v2059)
  t155 = extract<15:8>(v2059)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2056)
  t164 = extract<55:48>(v2056)
  t165 = extract<47:40>(v2056)
  t166 = extract<39:32>(v2056)
  t167 = extract<31:24>(v2056)
  t168 = extract<23:16>(v2056)
  t169 = extract<15:8>(v2056)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2049)
  t178 = extract<55:48>(v2049)
  t179 = extract<47:40>(v2049)
  t180 = extract<39:32>(v2049)
  t181 = extract<31:24>(v2049)
  t182 = extract<23:16>(v2049)
  t183 = extract<15:8>(v2049)
  t184 = extract<63:56>(v2055)
  t185 = extract<55:48>(v2055)
  t186 = extract<47:40>(v2055)
  t187 = extract<39:32>(v2055)
  t188 = extract<31:24>(v2055)
  t189 = extract<23:16>(v2055)
  t190 = extract<15:8>(v2055)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2247)
  t206 = extract<55:48>(v2247)
  t207 = extract<47:40>(v2247)
  t208 = extract<39:32>(v2247)
  t209 = extract<31:24>(v2247)
  t210 = extract<23:16>(v2247)
  t211 = extract<15:8>(v2247)
  t212 = extract<63:56>(v2058)
  t213 = extract<55:48>(v2058)
  t214 = extract<47:40>(v2058)
  t215 = extract<39:32>(v2058)
  t216 = extract<31:24>(v2058)
  t217 = extract<23:16>(v2058)
  t218 = extract<15:8>(v2058)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v2807)
  t234 = extract<55:48>(v2807)
  t235 = extract<47:40>(v2807)
  t236 = extract<39:32>(v2807)
  t237 = extract<31:24>(v2807)
  t238 = extract<23:16>(v2807)
  t239 = extract<15:8>(v2807)
  t240 = extract<63:56>(v2854)
  t241 = extract<55:48>(v2854)
  t242 = extract<47:40>(v2854)
  t243 = extract<39:32>(v2854)
  t244 = extract<31:24>(v2854)
  t245 = extract<23:16>(v2854)
  t246 = extract<15:8>(v2854)
  t247 = extract<31:0>(v2805)
  t248 = (v2869 & 0x3fffffff)
  t249 = extract<31:0>((0x8 + v2805))
  t250 = (v2880 & 0x3fffffff)
  t251 = extract<63:56>(v2805)
  t252 = extract<55:48>(v2805)
  t253 = extract<47:40>(v2805)
  t254 = extract<39:32>(v2805)
  t255 = extract<31:24>(v2805)
  t256 = extract<23:16>(v2805)
  t257 = extract<15:8>(v2805)
  t258 = extract<31:0>(v2906)
  t259 = (v2913 & 0x3fffffff)
  t260 = (v2883 - v2872)
  t261 = extract<63:56>(v2932)
  t262 = extract<55:48>(v2932)
  t263 = extract<47:40>(v2932)
  t264 = extract<39:32>(v2932)
  t265 = extract<31:24>(v2932)
  t266 = extract<23:16>(v2932)
  t267 = extract<15:8>(v2932)
  t268 = (extract<31:0>(v2906) + zext<?>(v2926))
  t269 = (0x3fffffff & v2945)
  t270 = (v2954 - v2916)
  t271 = (extract<7:0>(v2978) + zext<?>(v2987))
  t272 = zext<?>(v3014)
  t273 = extract<63:56>(v3075)
  t274 = extract<55:48>(v3075)
  t275 = extract<47:40>(v3075)
  t276 = extract<39:32>(v3075)
  t277 = extract<31:24>(v3075)
  t278 = extract<23:16>(v3075)
  t279 = extract<15:8>(v3075)
  t280 = extract<63:56>(v3088)
  t281 = extract<55:48>(v3088)
  t282 = extract<47:40>(v3088)
  t283 = extract<39:32>(v3088)
  t284 = extract<31:24>(v3088)
  t285 = extract<23:16>(v3088)
  t286 = extract<15:8>(v3088)
  t287 = extract<63:56>(v3103)
  t288 = extract<55:48>(v3103)
  t289 = extract<47:40>(v3103)
  t290 = extract<39:32>(v3103)
  t291 = extract<31:24>(v3103)
  t292 = extract<23:16>(v3103)
  t293 = extract<15:8>(v3103)
  t294 = extract<63:56>(v3129)
  t295 = extract<55:48>(v3129)
  t296 = extract<47:40>(v3129)
  t297 = extract<39:32>(v3129)
  t298 = extract<31:24>(v3129)
  t299 = extract<23:16>(v3129)
  t300 = extract<15:8>(v3129)
  t301 = extract<63:56>(v3142)
  t302 = extract<55:48>(v3142)
  t303 = extract<47:40>(v3142)
  t304 = extract<39:32>(v3142)
  t305 = extract<31:24>(v3142)
  t306 = extract<23:16>(v3142)
  t307 = extract<15:8>(v3142)
  t308 = extract<63:56>(v3155)
  t309 = extract<55:48>(v3155)
  t310 = extract<47:40>(v3155)
  t311 = extract<39:32>(v3155)
  t312 = extract<31:24>(v3155)
  t313 = extract<23:16>(v3155)
  t314 = extract<15:8>(v3155)
  t315 = (0x1 & extract<31:0>(v5478))
  t316 = extract<63:56>(v5521)
  t317 = extract<55:48>(v5521)
  t318 = extract<47:40>(v5521)
  t319 = extract<39:32>(v5521)
  t320 = extract<31:24>(v5520)
  t321 = extract<23:16>(v5520)
  t322 = extract<15:8>(v5520)
  t323 = extract<63:56>(v6093)
  t324 = extract<55:48>(v6093)
  t325 = extract<47:40>(v6093)
  t326 = extract<39:32>(v6093)
  t327 = extract<31:24>(v6093)
  t328 = extract<23:16>(v6093)
  t329 = extract<15:8>(v6093)
  t330 = extract<63:56>(v6137)
  t331 = extract<55:48>(v6137)
  t332 = extract<47:40>(v6137)
  t333 = extract<39:32>(v6137)
  t334 = extract<31:24>(v6137)
  t335 = extract<23:16>(v6137)
  t336 = extract<15:8>(v6137)
  t337 = extract<63:56>(v6213)
  t338 = extract<55:48>(v6213)
  t339 = extract<47:40>(v6213)
  t340 = extract<39:32>(v6213)
  t341 = extract<63:56>(v6267)
  t342 = extract<55:48>(v6267)
  t343 = extract<47:40>(v6267)
  t344 = extract<39:32>(v6267)
  t345 = extract<31:24>(v6267)
  t346 = extract<23:16>(v6267)
  t347 = extract<15:8>(v6267)
  t348 = extract<63:56>(v6432)
  t349 = extract<55:48>(v6432)
  t350 = extract<47:40>(v6432)
  t351 = extract<39:32>(v6432)
  t352 = extract<31:24>(v6432)
  t353 = extract<23:16>(v6432)
  t354 = extract<15:8>(v6432)
  t355 = extract<63:56>(v6633)
  t356 = extract<55:48>(v6633)
  t357 = extract<47:40>(v6633)
  t358 = extract<39:32>(v6633)
  t359 = extract<31:24>(v6633)
  t360 = extract<23:16>(v6633)
  t361 = extract<15:8>(v6633)
  t362 = extract<63:56>(v6670)
  t363 = extract<55:48>(v6670)
  t364 = extract<47:40>(v6670)
  t365 = extract<39:32>(v6670)
  t366 = extract<31:24>(v6670)
  t367 = extract<23:16>(v6670)
  t368 = extract<15:8>(v6670)
  t369 = extract<63:56>(v6762)
  t370 = extract<55:48>(v6762)
  t371 = extract<47:40>(v6762)
  t372 = extract<39:32>(v6762)
  t373 = extract<31:24>(v6762)
  t374 = extract<23:16>(v6762)
  t375 = extract<15:8>(v6762)
  t376 = extract<63:56>(v6795)
  t377 = extract<55:48>(v6795)
  t378 = extract<47:40>(v6795)
  t379 = extract<39:32>(v6795)
  t380 = extract<31:24>(v6795)
  t381 = extract<23:16>(v6795)
  t382 = extract<15:8>(v6795)
  t383 = extract<63:56>(v6858)
  t384 = extract<55:48>(v6858)
  t385 = extract<47:40>(v6858)
  t386 = extract<39:32>(v6858)
  t387 = extract<31:24>(v6858)
  t388 = extract<23:16>(v6858)
  t389 = extract<15:8>(v6858)
  t390 = extract<63:56>(v7830)
  t391 = extract<55:48>(v7830)
  t392 = extract<47:40>(v7830)
  t393 = extract<39:32>(v7830)
  t394 = extract<31:24>(v7830)
  t395 = extract<23:16>(v7830)
  t396 = extract<15:8>(v7830)
  t397 = extract<63:56>(v7843)
  t398 = extract<55:48>(v7843)
  t399 = extract<47:40>(v7843)
  t400 = extract<39:32>(v7843)
  t401 = extract<31:24>(v7843)
  t402 = extract<23:16>(v7843)
  t403 = extract<15:8>(v7843)
  t404 = extract<63:56>(v7856)
  t405 = extract<55:48>(v7856)
  t406 = extract<47:40>(v7856)
  t407 = extract<39:32>(v7856)
  t408 = extract<31:24>(v7856)
  t409 = extract<23:16>(v7856)
  t410 = extract<15:8>(v7856)
  t411 = extract<63:56>(v7869)
  t412 = extract<55:48>(v7869)
  t413 = extract<47:40>(v7869)
  t414 = extract<39:32>(v7869)
  t415 = extract<31:24>(v7869)
  t416 = extract<23:16>(v7869)
  t417 = extract<15:8>(v7869)
  t418 = extract<63:56>(v6609)
  t419 = extract<55:48>(v6609)
  t420 = extract<47:40>(v6609)
  t421 = extract<39:32>(v6609)
  t422 = extract<31:24>(v6609)
  t423 = extract<23:16>(v6609)
  t424 = extract<15:8>(v6609)
  t425 = extract<63:56>(v7893)
  t426 = extract<55:48>(v7893)
  t427 = extract<47:40>(v7893)
  t428 = extract<39:32>(v7893)
  t429 = extract<31:24>(v7893)
  t430 = extract<23:16>(v7893)
  t431 = extract<15:8>(v7893)
  t432 = extract<63:56>(v7906)
  t433 = extract<55:48>(v7906)
  t434 = extract<47:40>(v7906)
  t435 = extract<39:32>(v7906)
  t436 = extract<31:24>(v7906)
  t437 = extract<23:16>(v7906)
  t438 = extract<15:8>(v7906)
  t439 = extract<63:56>(v7919)
  t440 = extract<55:48>(v7919)
  t441 = extract<47:40>(v7919)
  t442 = extract<39:32>(v7919)
  t443 = extract<31:24>(v7919)
  t444 = extract<23:16>(v7919)
  t445 = extract<15:8>(v7919)
  t446 = extract<63:56>(v7932)
  t447 = extract<55:48>(v7932)
  t448 = extract<47:40>(v7932)
  t449 = extract<39:32>(v7932)
  t450 = extract<31:24>(v7932)
  t451 = extract<23:16>(v7932)
  t452 = extract<15:8>(v7932)
  t453 = extract<63:56>(v7945)
  t454 = extract<55:48>(v7945)
  t455 = extract<47:40>(v7945)
  t456 = extract<39:32>(v7945)
  t457 = extract<31:24>(v7945)
  t458 = extract<23:16>(v7945)
  t459 = extract<15:8>(v7945)
  t460 = extract<63:56>(v7733)
  t461 = extract<55:48>(v7733)
  t462 = extract<47:40>(v7733)
  t463 = extract<39:32>(v7733)
  t464 = extract<31:24>(v7733)
  t465 = extract<23:16>(v7733)
  t466 = extract<15:8>(v7733)
  t467 = extract<63:56>(v7785)
  t468 = extract<55:48>(v7785)
  t469 = extract<47:40>(v7785)
  t470 = extract<39:32>(v7785)
  t471 = extract<31:24>(v7785)
  t472 = extract<23:16>(v7785)
  t473 = extract<15:8>(v7785)
  t474 = extract<7:0>(v8637)
  t475 = (0x2 * extract<7:0>(v8637))
  t476 = (0x3 * extract<7:0>(v8637))
  t477 = (0x4 * extract<7:0>(v8637))
  t478 = (0x5 * extract<7:0>(v8637))
  t479 = (0x6 * extract<7:0>(v8637))
  t480 = (0x7 * extract<7:0>(v8637))
  t481 = (0x8 * extract<7:0>(v8637))
  t482 = (0x9 * extract<7:0>(v8637))
  t483 = (0xa * extract<7:0>(v8637))
  t484 = (0xb * extract<7:0>(v8637))
  t485 = (0xc * extract<7:0>(v8637))
  t486 = (0xd * extract<7:0>(v8637))
  t487 = (0xe * extract<7:0>(v8637))
  t488 = (0xf * extract<7:0>(v8637))
  t489 = (0x10 * extract<7:0>(v8637))
  t490 = (0x11 * extract<7:0>(v8637))
  t491 = (0x12 * extract<7:0>(v8637))
  t492 = (0x13 * extract<7:0>(v8637))
  t493 = (0x14 * extract<7:0>(v8637))
  t494 = (0x15 * extract<7:0>(v8637))
  t495 = (0x16 * extract<7:0>(v8637))
  t496 = (0x17 * extract<7:0>(v8637))
  t497 = (0x18 * extract<7:0>(v8637))
  t498 = (0x19 * extract<7:0>(v8637))
  t499 = (0x1a * extract<7:0>(v8637))
  t500 = (0x1b * extract<7:0>(v8637))
  t501 = (0x1c * extract<7:0>(v8637))
  t502 = (0x1d * extract<7:0>(v8637))
  t503 = (0x1e * extract<7:0>(v8637))
  t504 = (0x1f * extract<7:0>(v8637))
  t505 = (0x20 * extract<7:0>(v8637))
  t506 = (0x21 * extract<7:0>(v8637))
  t507 = (0x22 * extract<7:0>(v8637))
  t508 = (0x23 * extract<7:0>(v8637))
  t509 = (0x24 * extract<7:0>(v8637))
  t510 = (0x25 * extract<7:0>(v8637))
  t511 = (0x26 * extract<7:0>(v8637))
  t512 = (0x27 * extract<7:0>(v8637))
  t513 = (0x28 * extract<7:0>(v8637))
  t514 = (0x29 * extract<7:0>(v8637))
  t515 = (0x2a * extract<7:0>(v8637))
  t516 = (0x2b * extract<7:0>(v8637))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813e98e9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ce56f4: mov rbp, rsp
    rbp = v2770;

    // 0x180ce56fe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ce5709: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x180ce570e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ce5717: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180ce5723: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180ce573f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ce574d: mov edx, edi
    rdx = t1;

    // 0x180ce574f: and edx, ecx
    rdx = t2;

    // 0x180ce5751: lea eax, [rdi + 8]
    rax = t3;

    // 0x180ce5754: and eax, ecx
    rax = t4;

    // 0x180ce5756: mov rsi, rdi
    rsi = v2805;

    // 0x180ce5759: mov r8, rdi
    r8 = v2805;

    // 0x180ce5760: shr rsi, 0x1e
    rsi = t5;

    // 0x180ce5764: mov edi, esi
    rdi = t6;

    // 0x180ce5766: and edi, ecx
    rdi = t7;

    // 0x180ce576a: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180ce5779: adc esi, 0
    rsi = t8;

    // 0x180ce577c: and ecx, esi
    rcx = t9;

    // 0x180ce577e: shl rsi, 0x1e
    rsi = t10;

    // 0x180ce5782: or rax, rsi
    rax = t11;

    // 0x180ce5785: mov rdx, r8
    rdx = v2893;

    // 0x180ce5788: shr rdx, 0x3c
    rdx = t12;

    // 0x180ce578e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180ce579d: adc dl, 0
    rdx = t13;

    // 0x180ce57a0: movzx ecx, dl
    rcx = t14;

    // 0x180ce57a3: shl rcx, 0x3c
    rcx = t15;

    // 0x180ce57b1: and rdx, rax
    rdx = t16;

    // 0x180ce57bb: sub rdx, rdi
    rdx = t17;

    // 0x180ce57be: add rdx, rcx
    rdx = t18;

    // 0x180ce57d3: mov rcx, rax
    rcx = v3058;

    // 0x180ce57dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180ce57ec: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ce57fb: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180ce5803: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180ce5821: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180ce5830: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180ce583f: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x180ce5859: mov r8, r11
    r8 = v3101;

    // 0x180ce5950: mov rdx, qword ptr [rdx + rdi]
    rdx = v3222;

    // 0x180ce598b: mov rdx, qword ptr [rbx + rdi]
    rdx = v3222;

    // 0x180ce59a5: mov r8, r14
    r8 = v2852;

    // 0x180ce59a8: mov rdx, rdi
    rdx = v3034;

    // 0x180ce59ab: sub rdx, r13
    rdx = t19;

    // 0x180ce59d8: mov rbx, rdi
    rbx = v3573;

    // 0x180ce5a1c: mov r14, r15
    r14 = v2833;

    // 0x180ce5a26: mov r12, r11
    r12 = v3101;

    // 0x180ce5a30: sub r12, r13
    r12 = t20;

    // 0x180ce5a33: add r12, rsi
    r12 = t21;

    // 0x180ce5a3f: imul rdx, r15
    rdx = v3518;

    // 0x180ce5a43: sub r12, rdx
    r12 = t22;

    // 0x180ce5a50: add rsi, r12
    rsi = t23;

    // 0x180ce5a5a: mov rcx, qword ptr [rcx + rdi]
    rcx = v3222;

    // 0x180ce5a62: mov rcx, qword ptr [r9 + rdi]
    rcx = v3222;

    // 0x180ce5a6a: mov rax, qword ptr [rax + rdi]
    rax = v3222;

    // 0x180ce5a72: mov rax, qword ptr [r10 + rdi]
    rax = v3222;

    // 0x180ce5a7a: add rdx, r13
    rdx = t24;

    // 0x180ce5a81: mov rbx, r8
    rbx = v3514;

    // 0x180ce5a88: mov rax, qword ptr [rsi + rdx]
    rax = v3222;

    // 0x180ce5a96: mov rsi, rax
    rsi = v3807;

    // 0x180ce5a99: mov rdi, rax
    rdi = v3807;

    // 0x180ce5aa3: mov rcx, rsi
    rcx = v3822;

    // 0x180ce5aaa: mov rax, rsi
    rax = v3822;

    // 0x180ce5ac5: mov rsi, rdi
    rsi = v3813;

    // 0x180ce5acf: mov rcx, rsi
    rcx = v3873;

    // 0x180ce5ad6: mov r10, rsi
    r10 = v3873;

    // 0x180ce5af4: mov rsi, rdi
    rsi = v3813;

    // 0x180ce5af7: mov r8, rdi
    r8 = v3813;

    // 0x180ce5b05: mov rcx, rsi
    rcx = v3944;

    // 0x180ce5b0c: mov r9, rsi
    r9 = v3944;

    // 0x180ce5b47: add rsi, qword ptr [rbp - 0xa0]
    rsi = t25;

    // 0x180ce5b58: sub rdx, rsi
    rdx = t26;

    // 0x180ce5b62: add r9, rdx
    r9 = t27;

    // 0x180ce5b7f: mov rax, r8
    rax = v3924;

    // 0x180ce5b89: mov rcx, rax
    rcx = v4084;

    // 0x180ce5b90: mov r13, rax
    r13 = v4084;

    // 0x180ce5bc9: add rdx, rax
    rdx = t28;

    // 0x180ce5bd0: sub rdx, r9
    rdx = v4169;

    // 0x180ce5bd3: imul rdx, r15
    rdx = v4181;

    // 0x180ce5be4: mov r13, r14
    r13 = v3653;

    // 0x180ce5be7: sub r11, rsi
    r11 = t29;

    // 0x180ce5bea: add r11, rax
    r11 = t30;

    // 0x180ce5bed: sub r11, r9
    r11 = v4212;

    // 0x180ce5bf0: sub r11, rdx
    r11 = t31;

    // 0x180ce5bfd: add rax, r11
    rax = t32;

    // 0x180ce5c00: add r9, rsi
    r9 = v4018;

    // 0x180ce5c03: add r9, rdx
    r9 = t33;

    // 0x180ce5c0a: add r9, rax
    r9 = v4254;

    // 0x180ce5c17: mov r8, qword ptr [rbp - 0x90]
    r8 = v2993;

    // 0x180ce5c1e: mov rdx, r8
    rdx = v4276;

    // 0x180ce5c21: xor rdx, rax
    rdx = v4274;

    // 0x180ce5c28: mov rcx, rdx
    rcx = v4287;

    // 0x180ce5c2f: mov r14, rdx
    r14 = v4287;

    // 0x180ce5c43: mov rdi, r8
    rdi = v4276;

    // 0x180ce5c46: xor rdi, rsi
    rdi = v4316;

    // 0x180ce5c4d: mov rcx, rdi
    rcx = v4327;

    // 0x180ce5c54: mov r11, rdi
    r11 = v4327;

    // 0x180ce5c76: mov rsi, r8
    rsi = v4276;

    // 0x180ce5c79: xor rsi, rdx
    rsi = v4378;

    // 0x180ce5c80: mov rcx, rsi
    rcx = v4389;

    // 0x180ce5c87: mov rax, rsi
    rax = v4389;

    // 0x180ce5ca5: mov rsi, r8
    rsi = v4276;

    // 0x180ce5ca8: xor rsi, rdx
    rsi = v4436;

    // 0x180ce5caf: mov rcx, rsi
    rcx = v4447;

    // 0x180ce5cb6: mov rdi, rsi
    rdi = v4447;

    // 0x180ce5ce4: mov rax, r11
    rax = v4374;

    // 0x180ce5d10: mov rsi, r8
    rsi = v4276;

    // 0x180ce5d13: xor rsi, rdx
    rsi = v4558;

    // 0x180ce5d1a: mov rcx, rsi
    rcx = v4569;

    // 0x180ce5d21: mov rdi, rsi
    rdi = v4569;

    // 0x180ce5d47: mov r14, rdx
    r14 = v4633;

    // 0x180ce5d54: mov rdi, r8
    rdi = v4276;

    // 0x180ce5d57: xor rdi, rsi
    rdi = v4637;

    // 0x180ce5d5e: mov rcx, rdi
    rcx = v4648;

    // 0x180ce5d65: mov rdx, rdi
    rdx = v4648;

    // 0x180ce5d6c: shr rdx, cl
    rdx = v4663;

    // 0x180ce5d72: mov r15, r14
    r15 = v4677;

    // 0x180ce5d8d: mov rbx, r8
    rbx = v4276;

    // 0x180ce5d90: mov rdi, r8
    rdi = v4276;

    // 0x180ce5d93: xor rdi, rsi
    rdi = v4708;

    // 0x180ce5d9a: mov rcx, rdi
    rcx = v4721;

    // 0x180ce5da1: mov rax, rdi
    rax = v4721;

    // 0x180ce5dc2: mov r8, rcx
    r8 = v4770;

    // 0x180ce5dd6: mov rdi, rbx
    rdi = v4710;

    // 0x180ce5dd9: xor rdi, rsi
    rdi = v4790;

    // 0x180ce5de0: mov rcx, rdi
    rcx = v4801;

    // 0x180ce5de7: mov rdx, rdi
    rdx = v4801;

    // 0x180ce5e05: mov rdi, rbx
    rdi = v4710;

    // 0x180ce5e08: xor rdi, rsi
    rdi = v4848;

    // 0x180ce5e0f: mov rcx, rdi
    rcx = v4859;

    // 0x180ce5e16: mov r14, rdi
    r14 = v4859;

    // 0x180ce5e2d: mov rdx, rcx
    rdx = v4890;

    // 0x180ce5e4e: mov rsi, rax
    rsi = v4930;

    // 0x180ce5e5c: mov r14, r13
    r14 = v4202;

    // 0x180ce5e75: sub rax, r11
    rax = v4978;

    // 0x180ce5e78: imul rax, rcx
    rax = v4980;

    // 0x180ce5e7c: mov rcx, rdx
    rcx = v4897;

    // 0x180ce5e92: mov r8, rcx
    r8 = v5019;

    // 0x180ce5ea3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3813;

    // 0x180ce5eae: mov rcx, rsi
    rcx = v5050;

    // 0x180ce5eb5: mov rdi, rsi
    rdi = v5050;

    // 0x180ce5ed0: add rax, r11
    rax = v4988;

    // 0x180ce5ed3: mov rcx, rdi
    rcx = v5090;

    // 0x180ce5eea: mov rdi, rdx
    rdi = v5136;

    // 0x180ce5ef7: mov r13, qword ptr [rbp - 0x28]
    r13 = v2805;

    // 0x180ce5efb: mov rsi, r13
    rsi = v5144;

    // 0x180ce5efe: xor rsi, rdx
    rsi = t34;

    // 0x180ce5f01: imul rsi, rdx
    rsi = t35;

    // 0x180ce5f05: mov rcx, rsi
    rcx = v5155;

    // 0x180ce5f08: shr rcx, 0x3c
    rcx = t36;

    // 0x180ce5f0c: mov rbx, rsi
    rbx = v5155;

    // 0x180ce5f0f: shr rbx, 0x20
    rbx = t37;

    // 0x180ce5f13: shr rbx, cl
    rbx = t38;

    // 0x180ce5f16: add rdi, rax
    rdi = v5108;

    // 0x180ce5f19: mov r8, rdi
    r8 = v5184;

    // 0x180ce5f1c: xor rbx, rsi
    rbx = t39;

    // 0x180ce5f1f: imul rbx, rdx
    rbx = t40;

    // 0x180ce5f2d: mov rdx, r13
    rdx = v5144;

    // 0x180ce5f30: xor rdx, rax
    rdx = t41;

    // 0x180ce5f33: imul rdx, rax
    rdx = t42;

    // 0x180ce5f37: mov rcx, rdx
    rcx = v5216;

    // 0x180ce5f3a: shr rcx, 0x3c
    rcx = t43;

    // 0x180ce5f3e: mov rsi, rdx
    rsi = v5216;

    // 0x180ce5f41: shr rsi, 0x20
    rsi = t44;

    // 0x180ce5f45: shr rsi, cl
    rsi = t45;

    // 0x180ce5f48: xor rsi, rdx
    rsi = t46;

    // 0x180ce5f4b: imul rsi, rax
    rsi = t47;

    // 0x180ce5f4f: xor rsi, rbx
    rsi = t48;

    // 0x180ce5f5c: xor rax, rsi
    rax = t49;

    // 0x180ce5f69: mov rdi, r13
    rdi = v5144;

    // 0x180ce5f6c: xor rdi, rsi
    rdi = t50;

    // 0x180ce5f6f: imul rdi, rsi
    rdi = t51;

    // 0x180ce5f73: mov rcx, rdi
    rcx = v5283;

    // 0x180ce5f76: shr rcx, 0x3c
    rcx = t52;

    // 0x180ce5f7a: mov rdx, rdi
    rdx = v5283;

    // 0x180ce5f7d: shr rdx, 0x20
    rdx = t53;

    // 0x180ce5f81: shr rdx, cl
    rdx = t54;

    // 0x180ce5f84: xor rdx, rdi
    rdx = t55;

    // 0x180ce5f87: imul rdx, rsi
    rdx = t56;

    // 0x180ce5f8b: xor rdx, rbx
    rdx = t57;

    // 0x180ce5f98: mov rdi, r13
    rdi = v5144;

    // 0x180ce5f9b: xor rdi, rsi
    rdi = t58;

    // 0x180ce5f9e: imul rdi, rsi
    rdi = t59;

    // 0x180ce5fa2: mov rcx, rdi
    rcx = v5341;

    // 0x180ce5fa5: shr rcx, 0x3c
    rcx = t60;

    // 0x180ce5fa9: mov r11, rdi
    r11 = v5341;

    // 0x180ce5fac: shr r11, 0x20
    r11 = t61;

    // 0x180ce5fb0: shr r11, cl
    r11 = t62;

    // 0x180ce5fbd: xor rcx, rdx
    rcx = t63;

    // 0x180ce5fc0: or rcx, rax
    rcx = t64;

    // 0x180ce5fc3: xor r11, rdi
    r11 = t65;

    // 0x180ce5fc6: imul r11, rsi
    r11 = t66;

    // 0x180ce5fca: xor r11, rbx
    r11 = t67;

    // 0x180ce5fd7: xor rax, r11
    rax = t68;

    // 0x180ce5fda: mov r12, r14
    r12 = v4954;

    // 0x180ce5fe7: mov r14, qword ptr [rbp - 8]
    r14 = v3573;

    // 0x180ce6002: imul r11, rdx
    r11 = v5439;

    // 0x180ce6008: or rax, rcx
    rax = t69;

    // 0x180ce600b: sete dl
    rdx = t70;

    // 0x180ce6018: mov rdi, r13
    rdi = v5144;

    // 0x180ce601b: xor rdi, rsi
    rdi = t71;

    // 0x180ce601e: imul rdi, rsi
    rdi = t72;

    // 0x180ce6022: mov rcx, rdi
    rcx = v5491;

    // 0x180ce6025: shr rcx, 0x3c
    rcx = t73;

    // 0x180ce6029: mov rax, rdi
    rax = v5491;

    // 0x180ce602c: shr rax, 0x20
    rax = t74;

    // 0x180ce6030: shr rax, cl
    rax = t75;

    // 0x180ce6033: and r14d, edx
    r14 = t76;

    // 0x180ce603a: xor rax, rdi
    rax = t77;

    // 0x180ce603d: imul rax, rsi
    rax = t78;

    // 0x180ce6041: xor rax, rbx
    rax = t79;

    // 0x180ce6044: sub rax, r8
    rax = t80;

    // 0x180ce6047: mov r13, r8
    r13 = v5192;

    // 0x180ce604e: sub rax, r11
    rax = t81;

    // 0x180ce605b: mov r8, qword ptr [rbp - 0x30]
    r8 = v3411;

    // 0x180ce605f: mov rdi, r8
    rdi = v5588;

    // 0x180ce6069: mov rcx, rdi
    rcx = v5599;

    // 0x180ce6070: mov r15, rdi
    r15 = v5599;

    // 0x180ce6084: add r10, rax
    r10 = t82;

    // 0x180ce6098: mov rdx, r8
    rdx = v5588;

    // 0x180ce60a2: mov rcx, rdx
    rcx = v5660;

    // 0x180ce60a9: mov rdi, rdx
    rdi = v5660;

    // 0x180ce60d4: mov rdx, r8
    rdx = v5588;

    // 0x180ce60de: mov rcx, rdx
    rcx = v5727;

    // 0x180ce60e5: mov rdi, rdx
    rdi = v5727;

    // 0x180ce6106: imul r10, r14
    r10 = t83;

    // 0x180ce610d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3514;

    // 0x180ce6114: lea rax, [r11 + r10]
    rax = t84;

    // 0x180ce6118: add rax, r13
    rax = t85;

    // 0x180ce6125: sub rdx, rax
    rdx = t86;

    // 0x180ce6140: mov r14, r8
    r14 = v5588;

    // 0x180ce614a: mov rcx, r14
    rcx = v5844;

    // 0x180ce6151: mov r12, r14
    r12 = v5844;

    // 0x180ce6182: mov rcx, qword ptr [rcx + r9]
    rcx = v3222;

    // 0x180ce619f: mov rcx, r8
    rcx = v5941;

    // 0x180ce61a6: mov rsi, r8
    rsi = v5941;

    // 0x180ce61c7: mov rcx, rsi
    rcx = v5990;

    // 0x180ce61d1: sub rcx, r10
    rcx = t87;

    // 0x180ce61d4: sub rcx, rdx
    rcx = v6026;

    // 0x180ce61e1: add rsi, rcx
    rsi = t88;

    // 0x180ce61e4: add rax, qword ptr [rbp - 0xb8]
    rax = t89;

    // 0x180ce61eb: add rax, rdx
    rax = v6052;

    // 0x180ce61f8: add rcx, rax
    rcx = t90;

    // 0x180ce6206: add rcx, rsi
    rcx = v6070;

    // 0x180ce6210: mov rax, qword ptr [rbp - 0x50]
    rax = v3730;

    // 0x180ce6214: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x180ce6218: sub rax, rcx
    rax = t91;

    // 0x180ce621b: or r13, r14
    r13 = v5972;

    // 0x180ce6222: mov r8, r13
    r8 = v6124;

    // 0x180ce6225: add rax, rcx
    rax = v6114;

    // 0x180ce6236: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4954;

    // 0x180ce6240: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2807;

    // 0x180ce6244: sub rdx, rax
    rdx = t92;

    // 0x180ce6251: add rcx, rdx
    rcx = t93;

    // 0x180ce6256: mov r10, rsi
    r10 = v6158;

    // 0x180ce6263: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3543;

    // 0x180ce6267: or rsi, r13
    rsi = v6195;

    // 0x180ce626a: mov rdi, qword ptr [rbp - 8]
    rdi = v5521;

    // 0x180ce626e: or rsi, rdi
    rsi = v6211;

    // 0x180ce6275: mov rdx, r8
    rdx = v6135;

    // 0x180ce6278: mov r14, r8
    r14 = v6135;

    // 0x180ce627f: or rdx, rsi
    rdx = v6213;

    // 0x180ce6282: imul rdx, rcx
    rdx = t94;

    // 0x180ce6293: add rcx, rdx
    rcx = t95;

    // 0x180ce62ab: mov rdx, rax
    rdx = v6288;

    // 0x180ce62bc: mov rax, qword ptr [rbp - 0x48]
    rax = v2854;

    // 0x180ce62c0: imul rbx, rax
    rbx = t96;

    // 0x180ce62c4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3155;

    // 0x180ce62cb: sub rax, rsi
    rax = t97;

    // 0x180ce62ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v5019;

    // 0x180ce62d2: mov rcx, r11
    rcx = v6327;

    // 0x180ce62d5: mov r9, qword ptr [rbp - 0x80]
    r9 = v4960;

    // 0x180ce62d9: or rcx, r9
    rcx = v6331;

    // 0x180ce62dc: imul rcx, rax
    rcx = v6319;

    // 0x180ce62e0: sub rdx, rsi
    rdx = t98;

    // 0x180ce62e3: sub rdx, rcx
    rdx = t99;

    // 0x180ce62e6: mov r8, qword ptr [rbp - 0x78]
    r8 = v5447;

    // 0x180ce62ea: imul rdx, r8
    rdx = v6352;

    // 0x180ce62ee: add rsi, rcx
    rsi = t100;

    // 0x180ce62f1: add rcx, rdx
    rcx = t101;

    // 0x180ce62f4: sub rax, rcx
    rax = t102;

    // 0x180ce62f7: sub rbx, rsi
    rbx = t103;

    // 0x180ce62fa: lea rcx, [rsi + rdx]
    rcx = t104;

    // 0x180ce62fe: sub rbx, rdx
    rbx = t105;

    // 0x180ce6301: imul rax, rdi
    rax = t106;

    // 0x180ce6305: add rcx, rax
    rcx = t107;

    // 0x180ce6308: sub rbx, rax
    rbx = t108;

    // 0x180ce630f: add rbx, rcx
    rbx = v6412;

    // 0x180ce6330: mov r10, qword ptr [rbp - 0x108]
    r10 = v3129;

    // 0x180ce6337: xor rcx, r10
    rcx = t109;

    // 0x180ce6344: mov r12, qword ptr [rbp - 0x118]
    r12 = v2932;

    // 0x180ce634b: imul rdx, r12
    rdx = t110;

    // 0x180ce634f: sub r12, rcx
    r12 = t111;

    // 0x180ce6352: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4677;

    // 0x180ce6359: or rsi, r9
    rsi = v6331;

    // 0x180ce635c: mov r14, r9
    r14 = v6331;

    // 0x180ce635f: imul rsi, r12
    rsi = v6487;

    // 0x180ce6363: lea rax, [rsi + rcx]
    rax = t112;

    // 0x180ce6367: sub rdx, rax
    rdx = t113;

    // 0x180ce636e: mov r15, r11
    r15 = v6327;

    // 0x180ce6371: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3075;

    // 0x180ce6378: sub rdi, rax
    rdi = t114;

    // 0x180ce637b: add rax, rdx
    rax = v6510;

    // 0x180ce637e: sub rdi, rdx
    rdi = v6528;

    // 0x180ce6381: add rdx, rsi
    rdx = v6506;

    // 0x180ce6384: sub r12, rdx
    r12 = t115;

    // 0x180ce6387: mov rdx, rdi
    rdx = v6544;

    // 0x180ce638a: mov rdi, r8
    rdi = v6360;

    // 0x180ce638d: imul rdx, r8
    rdx = v6568;

    // 0x180ce6391: add rax, rdx
    rax = t116;

    // 0x180ce6394: sub r12, rdx
    r12 = t117;

    // 0x180ce6397: mov r8, qword ptr [rbp - 0x10]
    r8 = v6135;

    // 0x180ce639b: mov rdx, r8
    rdx = v6592;

    // 0x180ce639e: mov r11, qword ptr [rbp - 8]
    r11 = v5521;

    // 0x180ce63a2: or rdx, r11
    rdx = v6596;

    // 0x180ce63a5: imul r12, rdx
    r12 = t118;

    // 0x180ce63a9: add r12, rax
    r12 = t119;

    // 0x180ce63ac: mov rax, qword ptr [rbp - 0x38]
    rax = v3813;

    // 0x180ce63b0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3088;

    // 0x180ce63b7: sub rax, rdx
    rax = t120;

    // 0x180ce63be: add rax, rdx
    rax = v6619;

    // 0x180ce63c5: mov rax, qword ptr [rbp - 0x30]
    rax = v3411;

    // 0x180ce63c9: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3103;

    // 0x180ce63d0: sub rax, rdx
    rax = t121;

    // 0x180ce63d7: mov rbx, r8
    rbx = v6592;

    // 0x180ce63da: add rax, rdx
    rax = v6654;

    // 0x180ce63e1: mov r8, qword ptr [rbp - 0x90]
    r8 = v2993;

    // 0x180ce63eb: mov r9, qword ptr [rbp - 0x128]
    r9 = v3116;

    // 0x180ce63f2: mov rsi, r9
    rsi = v6693;

    // 0x180ce63f5: sub rsi, rdx
    rsi = v6695;

    // 0x180ce63f8: mov rax, rdi
    rax = v6570;

    // 0x180ce63fe: or rax, r11
    rax = t122;

    // 0x180ce6401: or rax, r15
    rax = v6714;

    // 0x180ce6404: imul rsi, rax
    rsi = t123;

    // 0x180ce6408: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3756;

    // 0x180ce640c: sub rdi, rdx
    rdi = v6732;

    // 0x180ce640f: add rdx, rsi
    rdx = v6728;

    // 0x180ce6412: sub rdi, rsi
    rdi = t124;

    // 0x180ce6419: add rdi, rdx
    rdi = v6742;

    // 0x180ce6420: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3743;

    // 0x180ce6424: sub rdx, r10
    rdx = t125;

    // 0x180ce642b: add rdx, r10
    rdx = v6470;

    // 0x180ce6432: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3142;

    // 0x180ce6439: sub rsi, rcx
    rsi = t126;

    // 0x180ce643c: imul rsi, rax
    rsi = t127;

    // 0x180ce6440: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3769;

    // 0x180ce6444: sub rdx, rcx
    rdx = t128;

    // 0x180ce6447: sub rdx, rsi
    rdx = t129;

    // 0x180ce644e: add rdx, rsi
    rdx = v6824;

    // 0x180ce6451: add rdx, rcx
    rdx = t130;

    // 0x180ce6458: mov rax, r8
    rax = v6689;

    // 0x180ce6462: mov r14, r8
    r14 = v6689;

    // 0x180ce647a: or r13, qword ptr [rbp - 0xb0]
    r13 = v3631;

    // 0x180ce6481: or r13, r15
    r13 = v6524;

    // 0x180ce649c: mov rsi, r9
    rsi = v6693;

    // 0x180ce649f: mov r10, r9
    r10 = v6693;

    // 0x180ce64e6: mov rdi, r9
    rdi = v6693;

    // 0x180ce651d: or rcx, r8
    rcx = v7191;

    // 0x180ce653b: mov rax, rcx
    rax = v7214;

    // 0x180ce6541: mov rdi, rax
    rdi = v7225;

    // 0x180ce6544: mov r8, rdx
    r8 = v7226;

    // 0x180ce6557: mov rax, rsi
    rax = v7207;

    // 0x180ce6586: mov rdi, rax
    rdi = v7263;

    // 0x180ce658d: mov rdx, rax
    rdx = v7263;

    // 0x180ce65d1: mov r15, rax
    r15 = v7263;

    // 0x180ce6636: mov r8, qword ptr [rbp - 0x20]
    r8 = v5917;

    // 0x180ce663a: lea rax, [r8 + r13]
    rax = v7637;

    // 0x180ce6644: mov r15, qword ptr [rbp - 0x78]
    r15 = v5447;

    // 0x180ce6648: imul rcx, r15
    rcx = v7649;

    // 0x180ce664c: add r13, rcx
    r13 = v7659;

    // 0x180ce6652: mov r10, qword ptr [rbp - 8]
    r10 = v5521;

    // 0x180ce6656: imul r14, r10
    r14 = t131;

    // 0x180ce665a: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3058;

    // 0x180ce6664: sub rdx, r14
    rdx = t132;

    // 0x180ce6667: sub rdx, rcx
    rdx = t133;

    // 0x180ce666d: add rcx, r14
    rcx = t134;

    // 0x180ce6670: mov r13, qword ptr [rbp - 0x10]
    r13 = v6135;

    // 0x180ce6678: add rcx, rdx
    rcx = v7719;

    // 0x180ce667b: mov rax, qword ptr [rbp - 0x158]
    rax = v3462;

    // 0x180ce6682: add rax, qword ptr [rbp - 0x98]
    rax = t135;

    // 0x180ce6689: imul rax, qword ptr [rbp - 0x58]
    rax = t136;

    // 0x180ce668e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3483;

    // 0x180ce6695: sub rdx, rax
    rdx = t137;

    // 0x180ce6698: add rax, qword ptr [rbp - 0x40]
    rax = t138;

    // 0x180ce66a0: add rax, rdx
    rax = v7765;

    // 0x180ce66a3: mov rdi, rax
    rdi = v7777;

    // 0x180ce66a6: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4930;

    // 0x180ce66c2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4140;

    // 0x180ce66d0: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2673;

    // 0x180ce66d7: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6093;

    // 0x180ce66e1: mov r9, qword ptr [rbp - 0x50]
    r9 = v6137;

    // 0x180ce66e9: mov r9, qword ptr [rbp - 0x28]
    r9 = v6267;

    // 0x180ce66f1: mov r9, qword ptr [rbp - 0x48]
    r9 = v6432;

    // 0x180ce6700: mov r9, qword ptr [rbp - 0x38]
    r9 = v6633;

    // 0x180ce670b: mov r9, qword ptr [rbp - 0x30]
    r9 = v6670;

    // 0x180ce6716: mov r9, qword ptr [rbp - 0x60]
    r9 = v6762;

    // 0x180ce6721: mov r9, qword ptr [rbp - 0x68]
    r9 = v6795;

    // 0x180ce672c: mov r9, qword ptr [rbp - 0x70]
    r9 = v6858;

    // 0x180ce6745: mov r12, rsi
    r12 = v7828;

    // 0x180ce674d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3631;

    // 0x180ce6754: or rcx, r15
    rcx = v7657;

    // 0x180ce6757: or rcx, r10
    rcx = t139;

    // 0x180ce675a: mov r14, r10
    r14 = v7679;

    // 0x180ce675d: or rcx, r13
    rcx = v8000;

    // 0x180ce6760: or rcx, rax
    rcx = t140;

    // 0x180ce676d: imul rax, rcx
    rax = t141;

    // 0x180ce677b: add rcx, rax
    rcx = t142;

    // 0x180ce6797: mov r10, qword ptr [rbp - 0x88]
    r10 = v4954;

    // 0x180ce67ae: mov r9, qword ptr [rbp - 0x80]
    r9 = v4960;

    // 0x180ce67b2: imul rcx, r9
    rcx = v8067;

    // 0x180ce67c3: mov r11, qword ptr [rbp - 0x18]
    r11 = v5019;

    // 0x180ce67cb: mov rdx, r8
    rdx = v7637;

    // 0x180ce67d1: sub rdx, rax
    rdx = v8099;

    // 0x180ce67d4: mov rsi, rdx
    rsi = v8107;

    // 0x180ce67e4: add rax, rcx
    rax = v8077;

    // 0x180ce67f8: add rcx, rdx
    rcx = v8137;

    // 0x180ce6803: mov rdi, qword ptr [rbp - 0x178]
    rdi = v2820;

    // 0x180ce680a: mov rcx, rdi
    rcx = v8168;

    // 0x180ce680d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4514;

    // 0x180ce6824: imul rax, r9
    rax = v8184;

    // 0x180ce682b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5090;

    // 0x180ce6856: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x180ce685d: sub rdx, rcx
    rdx = v8237;

    // 0x180ce6873: add rax, rcx
    rax = v8273;

    // 0x180ce6887: add rcx, rsi
    rcx = v8291;

    // 0x180ce68ae: mov r10, rdi
    r10 = v8168;

    // 0x180ce68be: add rcx, rax
    rcx = v8348;

    // 0x180ce68d3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4677;

    // 0x180ce68f6: add rcx, rdx
    rcx = v8389;

    // 0x180ce68f9: imul rcx, r9
    rcx = v8391;

    // 0x180ce6911: sub rdx, rsi
    rdx = v8403;

    // 0x180ce6921: imul rdi, r15
    rdi = v8435;

    // 0x180ce6935: imul r8, r14
    r8 = t143;

    // 0x180ce6939: sub rdx, r8
    rdx = t144;

    // 0x180ce6946: add r9, rdx
    r9 = t145;

    // 0x180ce694d: add rax, r10
    rax = v8344;

    // 0x180ce6953: add rax, rsi
    rax = v8499;

    // 0x180ce6959: add rax, r8
    rax = t146;

    // 0x180ce695c: add rax, r9
    rax = v8523;

    // 0x180ce6969: add rcx, rax
    rcx = t147;

    // 0x180ce696c: add rcx, rbx
    rcx = t148;

    // 0x180ce6976: pop rbp
    rbp = v2057;

    // 0x1803d5d65: mov rsp, r12
    rsp = v7980;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7843;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7856;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7869;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6609;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7893;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7906;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7919;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7932;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7945;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7733;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7785;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8039;

    // 0x1803d5d75: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee7f = t156;
    *(uint8_t*)0x7fff001fee7e = t157;
    *(uint8_t*)0x7fff001fee7d = t158;
    *(uint8_t*)0x7fff001fee7c = t159;
    *(uint8_t*)0x7fff001fee7b = t160;
    *(uint8_t*)0x7fff001fee7a = t161;
    *(uint8_t*)0x7fff001fee79 = t162;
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
    *(uint8_t*)0x7fff001fee27 = t163;
    *(uint8_t*)0x7fff001fee26 = t164;
    *(uint8_t*)0x7fff001fee25 = t165;
    *(uint8_t*)0x7fff001fee24 = t166;
    *(uint8_t*)0x7fff001fee23 = t167;
    *(uint8_t*)0x7fff001fee22 = t168;
    *(uint8_t*)0x7fff001fee21 = t169;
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
    *(uint8_t*)0x7fff001feebf = t170;
    *(uint8_t*)0x7fff001feebe = t171;
    *(uint8_t*)0x7fff001feebd = t172;
    *(uint8_t*)0x7fff001feebc = t173;
    *(uint8_t*)0x7fff001feebb = t174;
    *(uint8_t*)0x7fff001feeba = t175;
    *(uint8_t*)0x7fff001feeb9 = t176;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t177;
    *(uint8_t*)0x7fff001feec6 = t178;
    *(uint8_t*)0x7fff001feec5 = t179;
    *(uint8_t*)0x7fff001feec4 = t180;
    *(uint8_t*)0x7fff001feec3 = t181;
    *(uint8_t*)0x7fff001feec2 = t182;
    *(uint8_t*)0x7fff001feec1 = t183;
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
    *(uint8_t*)0x7fff001feee7 = t184;
    *(uint8_t*)0x7fff001feee6 = t185;
    *(uint8_t*)0x7fff001feee5 = t186;
    *(uint8_t*)0x7fff001feee4 = t187;
    *(uint8_t*)0x7fff001feee3 = t188;
    *(uint8_t*)0x7fff001feee2 = t189;
    *(uint8_t*)0x7fff001feee1 = t190;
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
    *(uint8_t*)0x7fff001feeff = t191;
    *(uint8_t*)0x7fff001feefe = t192;
    *(uint8_t*)0x7fff001feefd = t193;
    *(uint8_t*)0x7fff001feefc = t194;
    *(uint8_t*)0x7fff001feefb = t195;
    *(uint8_t*)0x7fff001feefa = t196;
    *(uint8_t*)0x7fff001feef9 = t197;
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
    *(uint8_t*)0x7fff001fef0f = t198;
    *(uint8_t*)0x7fff001fef0e = t199;
    *(uint8_t*)0x7fff001fef0d = t200;
    *(uint8_t*)0x7fff001fef0c = t201;
    *(uint8_t*)0x7fff001fef0b = t202;
    *(uint8_t*)0x7fff001fef0a = t203;
    *(uint8_t*)0x7fff001fef09 = t204;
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
    *(uint8_t*)0x7fff001fef37 = t205;
    *(uint8_t*)0x7fff001fef36 = t206;
    *(uint8_t*)0x7fff001fef35 = t207;
    *(uint8_t*)0x7fff001fef34 = t208;
    *(uint8_t*)0x7fff001fef33 = t209;
    *(uint8_t*)0x7fff001fef32 = t210;
    *(uint8_t*)0x7fff001fef31 = t211;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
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
    *(uint8_t*)0x7fff001fef7f = t219;
    *(uint8_t*)0x7fff001fef7e = t220;
    *(uint8_t*)0x7fff001fef7d = t221;
    *(uint8_t*)0x7fff001fef7c = t222;
    *(uint8_t*)0x7fff001fef7b = t223;
    *(uint8_t*)0x7fff001fef7a = t224;
    *(uint8_t*)0x7fff001fef79 = t225;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t226;
    *(uint8_t*)0x7fff001fefbe = t227;
    *(uint8_t*)0x7fff001fefbd = t228;
    *(uint8_t*)0x7fff001fefbc = t229;
    *(uint8_t*)0x7fff001fefbb = t230;
    *(uint8_t*)0x7fff001fefba = t231;
    *(uint8_t*)0x7fff001fefb9 = t232;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c1351: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813e98fa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813e990b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ce56f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ce5702: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x7e;
    *(uint8_t*)0x7fff001fed7e = 0x1d;
    *(uint8_t*)0x7fff001fed7d = 0xb0;
    *(uint8_t*)0x7fff001fed7c = 0x45;
    *(uint8_t*)0x7fff001fed7b = 0x94;
    *(uint8_t*)0x7fff001fed7a = 0xa1;
    *(uint8_t*)0x7fff001fed79 = 0x43;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x180ce5713: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t233;
    *(uint8_t*)0x7fff001fedf6 = t234;
    *(uint8_t*)0x7fff001fedf5 = t235;
    *(uint8_t*)0x7fff001fedf4 = t236;
    *(uint8_t*)0x7fff001fedf3 = t237;
    *(uint8_t*)0x7fff001fedf2 = t238;
    *(uint8_t*)0x7fff001fedf1 = t239;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x180ce571c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v2820;

    // 0x180ce5738: cmp r15, rax
    *(bytes<0>*)<sym> = 0xec4866e5ad2e2dfc;

    // 0x180ce5744: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t240;
    *(uint8_t*)0x7fff001fedee = t241;
    *(uint8_t*)0x7fff001feded = t242;
    *(uint8_t*)0x7fff001fedec = t243;
    *(uint8_t*)0x7fff001fedeb = t244;
    *(uint8_t*)0x7fff001fedea = t245;
    *(uint8_t*)0x7fff001fede9 = t246;
    *(uint64_t*)0x7fff001fede8 = v2854;

    // 0x180ce574d: mov edx, edi
    *(bytes<0>*)<sym> = t247;

    // 0x180ce574f: and edx, ecx
    *(bytes<0>*)<sym> = t248;

    // 0x180ce5751: lea eax, [rdi + 8]
    *(bytes<0>*)<sym> = t249;

    // 0x180ce5754: and eax, ecx
    *(bytes<0>*)<sym> = t250;

    // 0x180ce575c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t251;
    *(uint8_t*)0x7fff001fee0e = t252;
    *(uint8_t*)0x7fff001fee0d = t253;
    *(uint8_t*)0x7fff001fee0c = t254;
    *(uint8_t*)0x7fff001fee0b = t255;
    *(uint8_t*)0x7fff001fee0a = t256;
    *(uint8_t*)0x7fff001fee09 = t257;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x180ce5764: mov edi, esi
    *(bytes<0>*)<sym> = t258;

    // 0x180ce5766: and edi, ecx
    *(bytes<0>*)<sym> = t259;

    // 0x180ce5768: cmp eax, edx
    *(bytes<0>*)<sym> = t260;

    // 0x180ce5772: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t261;
    *(uint8_t*)0x7fff001fed1e = t262;
    *(uint8_t*)0x7fff001fed1d = t263;
    *(uint8_t*)0x7fff001fed1c = t264;
    *(uint8_t*)0x7fff001fed1b = t265;
    *(uint8_t*)0x7fff001fed1a = t266;
    *(uint8_t*)0x7fff001fed19 = t267;
    *(uint64_t*)0x7fff001fed18 = v2932;

    // 0x180ce5779: adc esi, 0
    *(bytes<0>*)<sym> = t268;

    // 0x180ce577c: and ecx, esi
    *(bytes<0>*)<sym> = t269;

    // 0x180ce578c: cmp ecx, edi
    *(bytes<0>*)<sym> = t270;

    // 0x180ce5796: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2993;

    // 0x180ce57a0: movzx ecx, dl
    *(bytes<0>*)<sym> = t271;
    *(bytes<0>*)<sym> = t272;

    // 0x180ce57d6: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3058;

    // 0x180ce57e5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t273;
    *(uint8_t*)0x7fff001fed26 = t274;
    *(uint8_t*)0x7fff001fed25 = t275;
    *(uint8_t*)0x7fff001fed24 = t276;
    *(uint8_t*)0x7fff001fed23 = t277;
    *(uint8_t*)0x7fff001fed22 = t278;
    *(uint8_t*)0x7fff001fed21 = t279;
    *(uint64_t*)0x7fff001fed20 = v3075;

    // 0x180ce57f4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t280;
    *(uint8_t*)0x7fff001fed96 = t281;
    *(uint8_t*)0x7fff001fed95 = t282;
    *(uint8_t*)0x7fff001fed94 = t283;
    *(uint8_t*)0x7fff001fed93 = t284;
    *(uint8_t*)0x7fff001fed92 = t285;
    *(uint8_t*)0x7fff001fed91 = t286;
    *(uint64_t*)0x7fff001fed90 = v3088;

    // 0x180ce580b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t287;
    *(uint8_t*)0x7fff001fed16 = t288;
    *(uint8_t*)0x7fff001fed15 = t289;
    *(uint8_t*)0x7fff001fed14 = t290;
    *(uint8_t*)0x7fff001fed13 = t291;
    *(uint8_t*)0x7fff001fed12 = t292;
    *(uint8_t*)0x7fff001fed11 = t293;
    *(uint64_t*)0x7fff001fed10 = v3103;

    // 0x180ce581a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3116;

    // 0x180ce5829: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t294;
    *(uint8_t*)0x7fff001fed2e = t295;
    *(uint8_t*)0x7fff001fed2d = t296;
    *(uint8_t*)0x7fff001fed2c = t297;
    *(uint8_t*)0x7fff001fed2b = t298;
    *(uint8_t*)0x7fff001fed2a = t299;
    *(uint8_t*)0x7fff001fed29 = t300;
    *(uint64_t*)0x7fff001fed28 = v3129;

    // 0x180ce5838: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t301;
    *(uint8_t*)0x7fff001fed06 = t302;
    *(uint8_t*)0x7fff001fed05 = t303;
    *(uint8_t*)0x7fff001fed04 = t304;
    *(uint8_t*)0x7fff001fed03 = t305;
    *(uint8_t*)0x7fff001fed02 = t306;
    *(uint8_t*)0x7fff001fed01 = t307;
    *(uint64_t*)0x7fff001fed00 = v3142;

    // 0x180ce584f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3157;

    // 0x180ce589a: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001fed77 = 0x37;
    *(uint8_t*)0x7fff001fed76 = 0xfb;
    *(uint8_t*)0x7fff001fed75 = 0x61;
    *(uint8_t*)0x7fff001fed74 = 0x9f;
    *(uint8_t*)0x7fff001fed73 = 0x6a;
    *(uint8_t*)0x7fff001fed72 = 0x26;
    *(uint8_t*)0x7fff001fed71 = 0xd2;
    *(uint64_t*)0x7fff001fed70 = v3222;

    // 0x180ce5954: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3411;

    // 0x180ce5970: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x44;
    *(uint8_t*)0x7fff001fed56 = 0x70;
    *(uint8_t*)0x7fff001fed55 = 0x65;
    *(uint8_t*)0x7fff001fed54 = 0x69;
    *(uint8_t*)0x7fff001fed53 = 0x1a;
    *(uint8_t*)0x7fff001fed52 = 0xe7;
    *(uint8_t*)0x7fff001fed51 = 0x77;
    *(uint64_t*)0x7fff001fed50 = v3441;

    // 0x180ce5984: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0x80;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xe0;
    *(uint8_t*)0x7fff001fecd9 = 0xf;
    *(uint64_t*)0x7fff001fecd8 = v3462;

    // 0x180ce5992: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x37;
    *(uint8_t*)0x7fff001fecd6 = 0xfa;
    *(uint8_t*)0x7fff001fecd5 = 0xe1;
    *(uint8_t*)0x7fff001fecd4 = 0xa0;
    *(uint8_t*)0x7fff001fecd3 = 0x6a;
    *(uint8_t*)0x7fff001fecd2 = 0x6;
    *(uint8_t*)0x7fff001fecd1 = 0xe1;
    *(uint64_t*)0x7fff001fecd0 = v3483;

    // 0x180ce59ba: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x14bbc399c42e5491;

    // 0x180ce59c1: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3543;

    // 0x180ce59d1: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x14bbc399c42e5492;

    // 0x180ce59db: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3573;

    // 0x180ce59eb: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x67f9b0b828b23c98;

    // 0x180ce59f2: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x180ce5a01: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x67f9b0b828b23c97;

    // 0x180ce5a08: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3631;

    // 0x180ce5a1f: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x180ce5a29: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t308;
    *(uint8_t*)0x7fff001fed9e = t309;
    *(uint8_t*)0x7fff001fed9d = t310;
    *(uint8_t*)0x7fff001fed9c = t311;
    *(uint8_t*)0x7fff001fed9b = t312;
    *(uint8_t*)0x7fff001fed9a = t313;
    *(uint8_t*)0x7fff001fed99 = t314;
    *(uint64_t*)0x7fff001fed98 = v3155;

    // 0x180ce5a5e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3730;

    // 0x180ce5a66: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3743;

    // 0x180ce5a6e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3756;

    // 0x180ce5a76: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3769;

    // 0x180ce5a84: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3514;

    // 0x180ce5afa: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3813;

    // 0x180ce5b6a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x9b;
    *(uint8_t*)0x7fff001fecee = 0xaf;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0x99;
    *(uint8_t*)0x7fff001feceb = 0xc3;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xe8;
    *(uint64_t*)0x7fff001fece8 = v4053;

    // 0x180ce5bb4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x28;
    *(uint8_t*)0x7fff001fecf6 = 0x17;
    *(uint8_t*)0x7fff001fecf5 = 0xbf;
    *(uint8_t*)0x7fff001fecf4 = 0x35;
    *(uint8_t*)0x7fff001fecf3 = 0x3a;
    *(uint8_t*)0x7fff001fecf2 = 0xa4;
    *(uint8_t*)0x7fff001fecf1 = 0xa;
    *(uint64_t*)0x7fff001fecf0 = v4140;

    // 0x180ce5cea: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x57;
    *(uint8_t*)0x7fff001fecfe = 0x73;
    *(uint8_t*)0x7fff001fecfd = 0x84;
    *(uint8_t*)0x7fff001fecfc = 0xb7;
    *(uint8_t*)0x7fff001fecfb = 0x51;
    *(uint8_t*)0x7fff001fecfa = 0x68;
    *(uint8_t*)0x7fff001fecf9 = 0x2;
    *(uint64_t*)0x7fff001fecf8 = v4514;

    // 0x180ce5d41: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58c6be004aa5cc02;

    // 0x180ce5d75: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4677;

    // 0x180ce5dc5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xbd;
    *(uint8_t*)0x7fff001fed3e = 0xa5;
    *(uint8_t*)0x7fff001fed3d = 0xe2;
    *(uint8_t*)0x7fff001fed3c = 0x28;
    *(uint8_t*)0x7fff001fed3b = 0x7a;
    *(uint8_t*)0x7fff001fed3a = 0x20;
    *(uint8_t*)0x7fff001fed39 = 0x74;
    *(uint64_t*)0x7fff001fed38 = v4770;

    // 0x180ce5e30: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x70;
    *(uint8_t*)0x7fff001fed46 = 0xca;
    *(uint8_t*)0x7fff001fed45 = 0xd7;
    *(uint8_t*)0x7fff001fed44 = 0x82;
    *(uint8_t*)0x7fff001fed43 = 0x6e;
    *(uint8_t*)0x7fff001fed42 = 0x93;
    *(uint8_t*)0x7fff001fed41 = 0x5d;
    *(uint64_t*)0x7fff001fed40 = v4890;

    // 0x180ce5e51: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x78;
    *(uint8_t*)0x7fff001fed4e = 0xa4;
    *(uint8_t*)0x7fff001fed4d = 0x14;
    *(uint8_t*)0x7fff001fed4c = 0xa5;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0x33;
    *(uint8_t*)0x7fff001fed49 = 0x2f;
    *(uint64_t*)0x7fff001fed48 = v4930;

    // 0x180ce5e67: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4960;

    // 0x180ce5e95: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5019;

    // 0x180ce5ec9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x1b;
    *(uint8_t*)0x7fff001fed36 = 0x38;
    *(uint8_t*)0x7fff001fed35 = 0xba;
    *(uint8_t*)0x7fff001fed34 = 0x32;
    *(uint8_t*)0x7fff001fed33 = 0x44;
    *(uint8_t*)0x7fff001fed32 = 0x3e;
    *(uint8_t*)0x7fff001fed31 = 0xde;
    *(uint64_t*)0x7fff001fed30 = v5090;

    // 0x180ce5fdd: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0x72;
    *(uint8_t*)0x7fff001fedad = 0xd7;
    *(uint8_t*)0x7fff001fedac = 0x5f;
    *(uint8_t*)0x7fff001fedab = 0x63;
    *(uint8_t*)0x7fff001fedaa = 0x10;
    *(uint8_t*)0x7fff001feda9 = 0xaa;
    *(uint64_t*)0x7fff001feda8 = v4954;

    // 0x180ce5ffe: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5447;

    // 0x180ce6033: and r14d, edx
    *(bytes<0>*)<sym> = t315;

    // 0x180ce6036: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t316;
    *(uint8_t*)0x7fff001fee2e = t317;
    *(uint8_t*)0x7fff001fee2d = t318;
    *(uint8_t*)0x7fff001fee2c = t319;
    *(uint8_t*)0x7fff001fee2b = t320;
    *(uint8_t*)0x7fff001fee2a = t321;
    *(uint8_t*)0x7fff001fee29 = t322;
    *(uint64_t*)0x7fff001fee28 = v5521;

    // 0x180ce604a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5192;

    // 0x180ce6175: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x104f0496dcb2ea9;

    // 0x180ce6186: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x37;
    *(uint8_t*)0x7fff001fee16 = 0xfb;
    *(uint8_t*)0x7fff001fee15 = 0x61;
    *(uint8_t*)0x7fff001fee14 = 0x9f;
    *(uint8_t*)0x7fff001fee13 = 0x6a;
    *(uint8_t*)0x7fff001fee12 = 0x26;
    *(uint8_t*)0x7fff001fee11 = 0xd2;
    *(uint64_t*)0x7fff001fee10 = v5917;

    // 0x180ce61c0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x7c;
    *(uint8_t*)0x7fff001fed5e = 0xc3;
    *(uint8_t*)0x7fff001fed5d = 0x50;
    *(uint8_t*)0x7fff001fed5c = 0xc3;
    *(uint8_t*)0x7fff001fed5b = 0xbe;
    *(uint8_t*)0x7fff001fed5a = 0xf1;
    *(uint8_t*)0x7fff001fed59 = 0x45;
    *(uint64_t*)0x7fff001fed58 = v5990;

    // 0x180ce61fb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5972;

    // 0x180ce6209: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t323;
    *(uint8_t*)0x7fff001fed6e = t324;
    *(uint8_t*)0x7fff001fed6d = t325;
    *(uint8_t*)0x7fff001fed6c = t326;
    *(uint8_t*)0x7fff001fed6b = t327;
    *(uint8_t*)0x7fff001fed6a = t328;
    *(uint8_t*)0x7fff001fed69 = t329;
    *(uint64_t*)0x7fff001fed68 = v6093;

    // 0x180ce6228: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t330;
    *(uint8_t*)0x7fff001fede6 = t331;
    *(uint8_t*)0x7fff001fede5 = t332;
    *(uint8_t*)0x7fff001fede4 = t333;
    *(uint8_t*)0x7fff001fede3 = t334;
    *(uint8_t*)0x7fff001fede2 = t335;
    *(uint8_t*)0x7fff001fede1 = t336;
    *(uint64_t*)0x7fff001fede0 = v6137;

    // 0x180ce6271: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t337;
    *(uint8_t*)0x7fff001fedde = t338;
    *(uint8_t*)0x7fff001feddd = t339;
    *(uint8_t*)0x7fff001feddc = t340;
    *(uint8_t*)0x7fff001feddb = t320;
    *(uint8_t*)0x7fff001fedda = t321;
    *(uint8_t*)0x7fff001fedd9 = t322;
    *(uint64_t*)0x7fff001fedd8 = v6213;

    // 0x180ce627b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6135;

    // 0x180ce6296: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t341;
    *(uint8_t*)0x7fff001fee0e = t342;
    *(uint8_t*)0x7fff001fee0d = t343;
    *(uint8_t*)0x7fff001fee0c = t344;
    *(uint8_t*)0x7fff001fee0b = t345;
    *(uint8_t*)0x7fff001fee0a = t346;
    *(uint8_t*)0x7fff001fee09 = t347;
    *(uint64_t*)0x7fff001fee08 = v6267;

    // 0x180ce62ae: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v6288;

    // 0x180ce6312: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t348;
    *(uint8_t*)0x7fff001fedee = t349;
    *(uint8_t*)0x7fff001feded = t350;
    *(uint8_t*)0x7fff001fedec = t351;
    *(uint8_t*)0x7fff001fedeb = t352;
    *(uint8_t*)0x7fff001fedea = t353;
    *(uint8_t*)0x7fff001fede9 = t354;
    *(uint64_t*)0x7fff001fede8 = v6432;

    // 0x180ce63c1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t355;
    *(uint8_t*)0x7fff001fedfe = t356;
    *(uint8_t*)0x7fff001fedfd = t357;
    *(uint8_t*)0x7fff001fedfc = t358;
    *(uint8_t*)0x7fff001fedfb = t359;
    *(uint8_t*)0x7fff001fedfa = t360;
    *(uint8_t*)0x7fff001fedf9 = t361;
    *(uint64_t*)0x7fff001fedf8 = v6633;

    // 0x180ce63dd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t362;
    *(uint8_t*)0x7fff001fee06 = t363;
    *(uint8_t*)0x7fff001fee05 = t364;
    *(uint8_t*)0x7fff001fee04 = t365;
    *(uint8_t*)0x7fff001fee03 = t366;
    *(uint8_t*)0x7fff001fee02 = t367;
    *(uint8_t*)0x7fff001fee01 = t368;
    *(uint64_t*)0x7fff001fee00 = v6670;

    // 0x180ce641c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t369;
    *(uint8_t*)0x7fff001fedd6 = t370;
    *(uint8_t*)0x7fff001fedd5 = t371;
    *(uint8_t*)0x7fff001fedd4 = t372;
    *(uint8_t*)0x7fff001fedd3 = t373;
    *(uint8_t*)0x7fff001fedd2 = t374;
    *(uint8_t*)0x7fff001fedd1 = t375;
    *(uint64_t*)0x7fff001fedd0 = v6762;

    // 0x180ce642e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t376;
    *(uint8_t*)0x7fff001fedce = t377;
    *(uint8_t*)0x7fff001fedcd = t378;
    *(uint8_t*)0x7fff001fedcc = t379;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v6795;

    // 0x180ce6454: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t383;
    *(uint8_t*)0x7fff001fedc6 = t384;
    *(uint8_t*)0x7fff001fedc5 = t385;
    *(uint8_t*)0x7fff001fedc4 = t386;
    *(uint8_t*)0x7fff001fedc3 = t387;
    *(uint8_t*)0x7fff001fedc2 = t388;
    *(uint8_t*)0x7fff001fedc1 = t389;
    *(uint64_t*)0x7fff001fedc0 = v6858;

    // 0x180ce64aa: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce64f6: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce64fc: cmp edx, eax
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x180ce659d: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xa3e400;

    // 0x180ce65a6: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfebd7800;

    // 0x180ce65e6: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x2435658;

    // 0x180ce65fb: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x2435658;

    // 0x180ce6610: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xfffd77d0;

    // 0x180ce66de: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001fee47 = t390;
    *(uint8_t*)0x7fff001fee46 = t391;
    *(uint8_t*)0x7fff001fee45 = t392;
    *(uint8_t*)0x7fff001fee44 = t393;
    *(uint8_t*)0x7fff001fee43 = t394;
    *(uint8_t*)0x7fff001fee42 = t395;
    *(uint8_t*)0x7fff001fee41 = t396;
    *(uint64_t*)0x7fff001fee40 = v7830;

    // 0x180ce66e5: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v7843;

    // 0x180ce66ed: mov qword ptr [rsi + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t404;
    *(uint8_t*)0x7fff001fee7e = t405;
    *(uint8_t*)0x7fff001fee7d = t406;
    *(uint8_t*)0x7fff001fee7c = t407;
    *(uint8_t*)0x7fff001fee7b = t408;
    *(uint8_t*)0x7fff001fee7a = t409;
    *(uint8_t*)0x7fff001fee79 = t410;
    *(uint64_t*)0x7fff001fee78 = v7856;

    // 0x180ce66f5: mov qword ptr [rsi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t411;
    *(uint8_t*)0x7fff001feebe = t412;
    *(uint8_t*)0x7fff001feebd = t413;
    *(uint8_t*)0x7fff001feebc = t414;
    *(uint8_t*)0x7fff001feebb = t415;
    *(uint8_t*)0x7fff001feeba = t416;
    *(uint8_t*)0x7fff001feeb9 = t417;
    *(uint64_t*)0x7fff001feeb8 = v7869;

    // 0x180ce66f9: mov qword ptr [rsi + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t418;
    *(uint8_t*)0x7fff001feec6 = t419;
    *(uint8_t*)0x7fff001feec5 = t420;
    *(uint8_t*)0x7fff001feec4 = t421;
    *(uint8_t*)0x7fff001feec3 = t422;
    *(uint8_t*)0x7fff001feec2 = t423;
    *(uint8_t*)0x7fff001feec1 = t424;
    *(uint64_t*)0x7fff001feec0 = v6609;

    // 0x180ce6704: mov qword ptr [rsi + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t425;
    *(uint8_t*)0x7fff001feefe = t426;
    *(uint8_t*)0x7fff001feefd = t427;
    *(uint8_t*)0x7fff001feefc = t428;
    *(uint8_t*)0x7fff001feefb = t429;
    *(uint8_t*)0x7fff001feefa = t430;
    *(uint8_t*)0x7fff001feef9 = t431;
    *(uint64_t*)0x7fff001feef8 = v7893;

    // 0x180ce670f: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t432;
    *(uint8_t*)0x7fff001fef36 = t433;
    *(uint8_t*)0x7fff001fef35 = t434;
    *(uint8_t*)0x7fff001fef34 = t435;
    *(uint8_t*)0x7fff001fef33 = t436;
    *(uint8_t*)0x7fff001fef32 = t437;
    *(uint8_t*)0x7fff001fef31 = t438;
    *(uint64_t*)0x7fff001fef30 = v7906;

    // 0x180ce671a: mov qword ptr [rsi + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t439;
    *(uint8_t*)0x7fff001fef3e = t440;
    *(uint8_t*)0x7fff001fef3d = t441;
    *(uint8_t*)0x7fff001fef3c = t442;
    *(uint8_t*)0x7fff001fef3b = t443;
    *(uint8_t*)0x7fff001fef3a = t444;
    *(uint8_t*)0x7fff001fef39 = t445;
    *(uint64_t*)0x7fff001fef38 = v7919;

    // 0x180ce6725: mov qword ptr [rsi + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t446;
    *(uint8_t*)0x7fff001fef66 = t447;
    *(uint8_t*)0x7fff001fef65 = t448;
    *(uint8_t*)0x7fff001fef64 = t449;
    *(uint8_t*)0x7fff001fef63 = t450;
    *(uint8_t*)0x7fff001fef62 = t451;
    *(uint8_t*)0x7fff001fef61 = t452;
    *(uint64_t*)0x7fff001fef60 = v7932;

    // 0x180ce6730: mov qword ptr [rsi + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t453;
    *(uint8_t*)0x7fff001fef7e = t454;
    *(uint8_t*)0x7fff001fef7d = t455;
    *(uint8_t*)0x7fff001fef7c = t456;
    *(uint8_t*)0x7fff001fef7b = t457;
    *(uint8_t*)0x7fff001fef7a = t458;
    *(uint8_t*)0x7fff001fef79 = t459;
    *(uint64_t*)0x7fff001fef78 = v7945;

    // 0x180ce6737: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
    *(uint64_t*)0x7fff001fefb0 = v7733;

    // 0x180ce673e: mov qword ptr [rsi + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t467;
    *(uint8_t*)0x7fff001fefbe = t468;
    *(uint8_t*)0x7fff001fefbd = t469;
    *(uint8_t*)0x7fff001fefbc = t470;
    *(uint8_t*)0x7fff001fefbb = t471;
    *(uint8_t*)0x7fff001fefba = t472;
    *(uint8_t*)0x7fff001fefb9 = t473;
    *(uint64_t*)0x7fff001fefb8 = v7785;

    // 0x180ce6786: mov qword ptr [rsi + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8039;

    // 0x180ce67fb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x35;
    *(uint8_t*)0x7fff001fefde = 0x6f;
    *(uint8_t*)0x7fff001fefdd = 0x2e;
    *(uint8_t*)0x7fff001fefdc = 0x9f;
    *(uint8_t*)0x7fff001fefdb = 0x31;
    *(uint8_t*)0x7fff001fefda = 0x91;
    *(uint8_t*)0x7fff001fefd9 = 0xd6;
    *(uint64_t*)0x7fff001fefd8 = v8149;

    // 0x180ce688a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3d;
    *(uint8_t*)0x7fff001fefe1 = 0x27;
    *(uint64_t*)0x7fff001fefe0 = v8303;

    // 0x180ce68c1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0xe2;
    *(uint64_t*)0x7fff001fefe8 = v8356;

    // 0x1803d5d68: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5d6d;

    // 0x1803d5d75: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x1803d5d77;

    // 0xe312f19a100aa92b: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t474;
    *(uint8_t*)0xe312f19a100aa92b = t474;

    // 0xe312f19a100aa92d: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t475;
    *(uint8_t*)0xe312f19a100aa92b = t475;

    // 0xe312f19a100aa92f: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t476;
    *(uint8_t*)0xe312f19a100aa92b = t476;

    // 0xe312f19a100aa931: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t477;
    *(uint8_t*)0xe312f19a100aa92b = t477;

    // 0xe312f19a100aa933: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t478;
    *(uint8_t*)0xe312f19a100aa92b = t478;

    // 0xe312f19a100aa935: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t479;
    *(uint8_t*)0xe312f19a100aa92b = t479;

    // 0xe312f19a100aa937: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t480;
    *(uint8_t*)0xe312f19a100aa92b = t480;

    // 0xe312f19a100aa939: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t481;
    *(uint8_t*)0xe312f19a100aa92b = t481;

    // 0xe312f19a100aa93b: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t482;
    *(uint8_t*)0xe312f19a100aa92b = t482;

    // 0xe312f19a100aa93d: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t483;
    *(uint8_t*)0xe312f19a100aa92b = t483;

    // 0xe312f19a100aa93f: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t484;
    *(uint8_t*)0xe312f19a100aa92b = t484;

    // 0xe312f19a100aa941: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t485;
    *(uint8_t*)0xe312f19a100aa92b = t485;

    // 0xe312f19a100aa943: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t486;
    *(uint8_t*)0xe312f19a100aa92b = t486;

    // 0xe312f19a100aa945: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t487;
    *(uint8_t*)0xe312f19a100aa92b = t487;

    // 0xe312f19a100aa947: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t488;
    *(uint8_t*)0xe312f19a100aa92b = t488;

    // 0xe312f19a100aa949: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t489;
    *(uint8_t*)0xe312f19a100aa92b = t489;

    // 0xe312f19a100aa94b: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t490;
    *(uint8_t*)0xe312f19a100aa92b = t490;

    // 0xe312f19a100aa94d: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t491;
    *(uint8_t*)0xe312f19a100aa92b = t491;

    // 0xe312f19a100aa94f: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t492;
    *(uint8_t*)0xe312f19a100aa92b = t492;

    // 0xe312f19a100aa951: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t493;
    *(uint8_t*)0xe312f19a100aa92b = t493;

    // 0xe312f19a100aa953: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t494;
    *(uint8_t*)0xe312f19a100aa92b = t494;

    // 0xe312f19a100aa955: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t495;
    *(uint8_t*)0xe312f19a100aa92b = t495;

    // 0xe312f19a100aa957: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t496;
    *(uint8_t*)0xe312f19a100aa92b = t496;

    // 0xe312f19a100aa959: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t497;
    *(uint8_t*)0xe312f19a100aa92b = t497;

    // 0xe312f19a100aa95b: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t498;
    *(uint8_t*)0xe312f19a100aa92b = t498;

    // 0xe312f19a100aa95d: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t499;
    *(uint8_t*)0xe312f19a100aa92b = t499;

    // 0xe312f19a100aa95f: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t500;
    *(uint8_t*)0xe312f19a100aa92b = t500;

    // 0xe312f19a100aa961: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t501;
    *(uint8_t*)0xe312f19a100aa92b = t501;

    // 0xe312f19a100aa963: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t502;
    *(uint8_t*)0xe312f19a100aa92b = t502;

    // 0xe312f19a100aa965: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t503;
    *(uint8_t*)0xe312f19a100aa92b = t503;

    // 0xe312f19a100aa967: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t504;
    *(uint8_t*)0xe312f19a100aa92b = t504;

    // 0xe312f19a100aa969: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t505;
    *(uint8_t*)0xe312f19a100aa92b = t505;

    // 0xe312f19a100aa96b: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t506;
    *(uint8_t*)0xe312f19a100aa92b = t506;

    // 0xe312f19a100aa96d: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t507;
    *(uint8_t*)0xe312f19a100aa92b = t507;

    // 0xe312f19a100aa96f: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t508;
    *(uint8_t*)0xe312f19a100aa92b = t508;

    // 0xe312f19a100aa971: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t509;
    *(uint8_t*)0xe312f19a100aa92b = t509;

    // 0xe312f19a100aa973: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t510;
    *(uint8_t*)0xe312f19a100aa92b = t510;

    // 0xe312f19a100aa975: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t511;
    *(uint8_t*)0xe312f19a100aa92b = t511;

    // 0xe312f19a100aa977: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t512;
    *(uint8_t*)0xe312f19a100aa92b = t512;

    // 0xe312f19a100aa979: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t513;
    *(uint8_t*)0xe312f19a100aa92b = t513;

    // 0xe312f19a100aa97b: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t514;
    *(uint8_t*)0xe312f19a100aa92b = t514;

    // 0xe312f19a100aa97d: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t515;
    *(uint8_t*)0xe312f19a100aa92b = t515;

    // 0xe312f19a100aa97f: add byte ptr [rax], al
    *(uint8_t*)0xe312f19a100aa92b = t516;
    *(uint8_t*)0xe312f19a100aa92b = t516;
```
