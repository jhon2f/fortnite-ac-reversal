# Devirtualized pseudocode — chain driver_1403f72f6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f72f6` |
| seed | `0x2ddde8a3fd33f47c` |
| insns_emulated | `3821` |
| expected_insns | `1222` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x30a3af2df68f4ddc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1169 |
| raw mem_writes | 6404 |
| stmts after lifting | 2637 |
| constant-only writes before fold | 1521 |
| constant-only writes after fold  | 1521 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 812 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0xc08a779620594ff8
   rcx = 0x1088f4a14872543
   rdx = 0x30a3af2df68f3a40
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x30a3af2df68f4dde
```

## CSE common sub-expressions

```
    t1 = (v4984 ^ v4980)
    t2 = (v4986 * v4980)
    t3 = (v4997 >> 0x3c)
    t4 = (v5006 >> 0x20)
    t5 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
    t6 = (v5015 ^ v4993)
    t7 = (v5034 * v4980)
    t8 = (v5047 ^ v5045)
    t9 = (v5049 * v5045)
   t10 = (v5060 >> 0x3c)
   t11 = (v5069 >> 0x20)
   t12 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t13 = (v5078 ^ v5056)
   t14 = (v5085 * v5045)
   t15 = (v5041 ^ v5092)
   t16 = (v5105 ^ v5103)
   t17 = (v5107 * v5103)
   t18 = (v5118 >> 0x3c)
   t19 = (v5127 >> 0x20)
   t20 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t21 = (v5143 ^ v5096)
   t22 = (v5136 ^ v5114)
   t23 = (v5152 * v5103)
   t24 = (v5159 ^ v5092)
   t25 = (v5170 ^ v5163)
   t26 = (v5172 | v5145)
   t27 = (v5188 ^ v5186)
   t28 = (v5190 * v5186)
   t29 = (v5201 >> 0x3c)
   t30 = (v5210 >> 0x20)
   t31 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
   t32 = (v5219 ^ v5197)
   t33 = (v5226 * v5186)
   t34 = (v5233 ^ v5092)
   t35 = (v5244 ^ v5237)
   t36 = (v5246 | v5179)
   t37 = concat(0x0, ((v5310 == 1) ? 0x1 : 0x0))
   t38 = (v5316 ^ v5314)
   t39 = (v5318 * v5314)
   t40 = (v5329 >> 0x3c)
   t41 = (v5338 >> 0x20)
   t42 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t43 = (v5347 ^ v5325)
   t44 = (v5354 * v5314)
   t45 = (v5361 ^ v5092)
   t46 = (v5383 - v5026)
   t47 = (v5385 - v5294)
   t48 = (v5401 + v5393)
   t49 = zext<?>(v5411)
   t50 = (v5403 * v5412)
   t51 = (v5533 - v5519)
   t52 = (v5549 + v5541)
   t53 = (v5294 + v5519)
   t54 = (v5563 + v5026)
   t55 = (v5592 - v5584)
   t56 = (v6024 - v5519)
   t57 = (v6040 - v5728)
   t58 = (v6056 + v6048)
   t59 = (v6066 + v5563)
   t60 = (v6082 + v5728)
   t61 = (v6098 + v6090)
   t62 = (v6151 * v6153)
   t63 = (v6200 * v6153)
   t64 = (v6153 * v6198)
   t65 = (v6223 * v2988)
   t66 = zext<?>(v6248)
   t67 = (v6272 >> 0x18)
   t68 = (v6171 + v6298)
   t69 = (v6321 | v5266)
   t70 = zext<?>(v6343)
   t71 = zext<?>(v6346)
   t72 = zext<?>(v6354)
   t73 = zext<?>(v6362)
   t74 = (v6390 >> 0x19)
   t75 = zext<?>(v6399)
   t76 = zext<?>(v6402)
   t77 = zext<?>(v6454)
   t78 = zext<?>(v6478)
   t79 = (v6470 << 0x19)
   t80 = (v6363 | v6486)
   t81 = (v6225 >> 0x31)
   t82 = (v6511 >> 0x32)
   t83 = concat(0x0, (((~(v6552) & ~(v6556)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v6593)
   t85 = zext<?>(v6672)
   t86 = zext<?>(v6681)
   t87 = (v6698 & v6493)
   t88 = (v6690 << 0x32)
   t89 = (v6700 + v6709)
   t90 = (v6724 - v6298)
   t91 = (v6732 + v6717)
   t92 = (v6740 * v6323)
   t93 = (v6288 - v6298)
   t94 = (v6752 - v6748)
   t95 = (v6709 + v6768)
   t96 = (v6770 - v6298)
   t97 = (v6794 - v6748)
   t98 = (v6748 + v6302)
   t99 = (v6818 - v6836)
  t100 = (v6826 + v6836)
  t101 = (v6970 | v6977)
  t102 = (v6940 * v7005)
  t103 = (v7005 | v6895)
  t104 = (v7049 * v7042)
  t105 = (v7055 + v7051)
  t106 = (v7057 * v2975)
  t107 = (v7108 * v7082)
  t108 = (v7082 * v7114)
  t109 = (v7100 + v7128)
  t110 = -(v7128)
  t111 = (v6977 | v6966)
  t112 = (v7116 + v7140)
  t113 = (v7155 * v7148)
  t114 = (v7132 + v7163)
  t115 = (v7140 - v7163)
  t116 = (v7192 + v7167)
  t117 = (v7215 * v7042)
  t118 = (v7221 + v7217)
  t119 = (v7223 * v3014)
  t120 = (v7246 * v6998)
  t121 = (v7252 + v7248)
  t122 = (v7394 + v3040)
  t123 = (v7396 + v7390)
  t124 = (v7515 + v7509)
  t125 = (v7542 * v6998)
  t126 = (v7548 + v7544)
  t127 = (v7550 * v3053)
  t128 = concat(extract<63:8>(v7764), 0x76)
  t129 = (v7770 * v7768)
  t130 = (v7802 * v7768)
  t131 = (v7808 * v7768)
  t132 = (v7834 + v7822)
  t133 = (v7836 - v7830)
  t134 = (v7844 * v7148)
  t135 = (v7788 + v7830)
  t136 = (v7867 + v7852)
  t137 = (v8348 + v7822)
  t138 = (v8370 - v7830)
  t139 = (v8378 + v8363)
  t140 = (v7822 + v3105)
  t141 = (v8394 - v7830)
  t142 = (v8386 - v8410)
  t143 = (v8402 - v8410)
  t144 = (v7875 + v8430)
  t145 = (v8420 - v8430)
  t146 = (v8625 - v8617)
  t147 = (v8635 + v8627)
  t148 = (v8637 * v8645)
  t149 = (v8653 - v8647)
  t150 = (v8671 + v8669)
  t151 = (v8689 - v8647)
  t152 = (v8715 + v8713)
  t153 = (v8725 + v8647)
  t154 = (v8749 + v8741)
  t155 = (v8869 * v8645)
  t156 = (v8859 - v8877)
  t157 = (v8889 + v8881)
  t158 = (v8911 + v8903)
  t159 = (v8903 - v8921)
  t160 = (v8933 + v8925)
  t161 = (v8963 + v8877)
  t162 = (v8979 + v8921)
  t163 = (v9003 + v8995)
  t164 = (v9005 + v8174)
  t165 = (v9163 * v9161)
  t166 = (v9169 >> 0x20)
  t167 = (v9178 >> 0x3c)
  t168 = (v9171 >> (zext<64>(extract<7:0>(v9180)) & 0x3f))
  t169 = (v9187 ^ v9165)
  t170 = (v9194 * v9161)
  t171 = (v9201 ^ v9105)
  t172 = concat(extract<63:8>(v9099), 0x0)
  t173 = (v9216 * v9205)
  t174 = (v9222 ^ v9105)
  t175 = (v9224 ^ v9218)
  t176 = (v9238 * v9205)
  t177 = (v9244 - v9240)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2056)
  t207 = extract<55:48>(v2056)
  t208 = extract<47:40>(v2056)
  t209 = extract<39:32>(v2056)
  t210 = extract<31:24>(v2056)
  t211 = extract<23:16>(v2056)
  t212 = extract<15:8>(v2056)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2055)
  t228 = extract<55:48>(v2055)
  t229 = extract<47:40>(v2055)
  t230 = extract<39:32>(v2055)
  t231 = extract<31:24>(v2055)
  t232 = extract<23:16>(v2055)
  t233 = extract<15:8>(v2055)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2403)
  t242 = extract<55:48>(v2403)
  t243 = extract<47:40>(v2403)
  t244 = extract<39:32>(v2403)
  t245 = extract<31:24>(v2403)
  t246 = extract<23:16>(v2403)
  t247 = extract<15:8>(v2403)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v2805)
  t263 = extract<55:48>(v2805)
  t264 = extract<47:40>(v2805)
  t265 = extract<39:32>(v2805)
  t266 = extract<31:24>(v2805)
  t267 = extract<23:16>(v2805)
  t268 = extract<15:8>(v2805)
  t269 = extract<63:56>(v2818)
  t270 = extract<55:48>(v2818)
  t271 = extract<47:40>(v2818)
  t272 = extract<39:32>(v2818)
  t273 = extract<31:24>(v2818)
  t274 = extract<23:16>(v2818)
  t275 = extract<15:8>(v2818)
  t276 = extract<63:56>(v2975)
  t277 = extract<55:48>(v2975)
  t278 = extract<47:40>(v2975)
  t279 = extract<39:32>(v2975)
  t280 = extract<31:24>(v2975)
  t281 = extract<23:16>(v2975)
  t282 = extract<15:8>(v2975)
  t283 = extract<63:56>(v2988)
  t284 = extract<55:48>(v2988)
  t285 = extract<47:40>(v2988)
  t286 = extract<39:32>(v2988)
  t287 = extract<31:24>(v2988)
  t288 = extract<23:16>(v2988)
  t289 = extract<15:8>(v2988)
  t290 = extract<63:56>(v3014)
  t291 = extract<55:48>(v3014)
  t292 = extract<47:40>(v3014)
  t293 = extract<39:32>(v3014)
  t294 = extract<31:24>(v3014)
  t295 = extract<23:16>(v3014)
  t296 = extract<15:8>(v3014)
  t297 = extract<63:56>(v3040)
  t298 = extract<55:48>(v3040)
  t299 = extract<47:40>(v3040)
  t300 = extract<39:32>(v3040)
  t301 = extract<31:24>(v3040)
  t302 = extract<23:16>(v3040)
  t303 = extract<15:8>(v3040)
  t304 = extract<63:56>(v3053)
  t305 = extract<55:48>(v3053)
  t306 = extract<47:40>(v3053)
  t307 = extract<39:32>(v3053)
  t308 = extract<31:24>(v3053)
  t309 = extract<23:16>(v3053)
  t310 = extract<15:8>(v3053)
  t311 = extract<63:56>(v3066)
  t312 = extract<55:48>(v3066)
  t313 = extract<47:40>(v3066)
  t314 = extract<39:32>(v3066)
  t315 = extract<31:24>(v3066)
  t316 = extract<23:16>(v3066)
  t317 = extract<15:8>(v3066)
  t318 = extract<63:56>(v3105)
  t319 = extract<55:48>(v3105)
  t320 = extract<47:40>(v3105)
  t321 = extract<39:32>(v3105)
  t322 = extract<31:24>(v3105)
  t323 = extract<23:16>(v3105)
  t324 = extract<15:8>(v3105)
  t325 = extract<63:56>(v5365)
  t326 = extract<55:48>(v5365)
  t327 = extract<47:40>(v5365)
  t328 = extract<39:32>(v5365)
  t329 = extract<31:24>(v5365)
  t330 = extract<23:16>(v5365)
  t331 = extract<15:8>(v5365)
  t332 = (extract<31:0>(v5312) & 0x1)
  t333 = extract<63:56>(v5412)
  t334 = extract<55:48>(v5412)
  t335 = extract<47:40>(v5412)
  t336 = extract<39:32>(v5412)
  t337 = extract<31:24>(v5411)
  t338 = extract<23:16>(v5411)
  t339 = extract<15:8>(v5411)
  t340 = extract<63:56>(v5563)
  t341 = extract<55:48>(v5563)
  t342 = extract<47:40>(v5563)
  t343 = extract<39:32>(v5563)
  t344 = extract<31:24>(v5563)
  t345 = extract<23:16>(v5563)
  t346 = extract<15:8>(v5563)
  t347 = extract<63:56>(v6132)
  t348 = extract<55:48>(v6132)
  t349 = extract<47:40>(v6132)
  t350 = extract<39:32>(v6132)
  t351 = extract<31:24>(v6132)
  t352 = extract<23:16>(v6132)
  t353 = extract<15:8>(v6132)
  t354 = extract<63:56>(v6206)
  t355 = extract<55:48>(v6206)
  t356 = extract<47:40>(v6206)
  t357 = extract<39:32>(v6206)
  t358 = extract<31:24>(v6206)
  t359 = extract<23:16>(v6206)
  t360 = extract<15:8>(v6206)
  t361 = extract<31:0>(v6225)
  t362 = extract<63:56>(v6302)
  t363 = extract<55:48>(v6302)
  t364 = extract<47:40>(v6302)
  t365 = extract<39:32>(v6302)
  t366 = extract<31:24>(v6302)
  t367 = extract<23:16>(v6302)
  t368 = extract<15:8>(v6302)
  t369 = extract<63:56>(v6323)
  t370 = extract<55:48>(v6323)
  t371 = extract<47:40>(v6323)
  t372 = extract<39:32>(v6323)
  t373 = extract<31:24>(v6323)
  t374 = extract<23:16>(v6323)
  t375 = extract<15:8>(v6323)
  t376 = (v6343 & 0x1ffffff)
  t377 = (v6248 & 0x1ffffff)
  t378 = extract<31:0>(v6392)
  t379 = (extract<31:0>(v6392) & 0x1ffffff)
  t380 = (v6399 & 0x1ffffff)
  t381 = (0x1ffffff & v6399)
  t382 = (v6402 - v6454)
  t383 = extract<31:0>(v6558)
  t384 = extract<31:0>(v6536)
  t385 = (v6672 + v6593)
  t386 = extract<63:56>(v6862)
  t387 = extract<55:48>(v6862)
  t388 = extract<47:40>(v6862)
  t389 = extract<39:32>(v6862)
  t390 = extract<31:24>(v6862)
  t391 = extract<23:16>(v6862)
  t392 = extract<15:8>(v6862)
  t393 = extract<63:56>(v7016)
  t394 = extract<55:48>(v7016)
  t395 = extract<47:40>(v7016)
  t396 = extract<39:32>(v7016)
  t397 = extract<31:24>(v7016)
  t398 = extract<23:16>(v7016)
  t399 = extract<15:8>(v7016)
  t400 = extract<63:56>(v7065)
  t401 = extract<55:48>(v7065)
  t402 = extract<47:40>(v7065)
  t403 = extract<39:32>(v7065)
  t404 = extract<31:24>(v7065)
  t405 = extract<23:16>(v7065)
  t406 = extract<15:8>(v7065)
  t407 = extract<63:56>(v7196)
  t408 = extract<55:48>(v7196)
  t409 = extract<47:40>(v7196)
  t410 = extract<39:32>(v7196)
  t411 = extract<31:24>(v7196)
  t412 = extract<23:16>(v7196)
  t413 = extract<15:8>(v7196)
  t414 = extract<63:56>(v7231)
  t415 = extract<55:48>(v7231)
  t416 = extract<47:40>(v7231)
  t417 = extract<39:32>(v7231)
  t418 = extract<31:24>(v7231)
  t419 = extract<23:16>(v7231)
  t420 = extract<15:8>(v7231)
  t421 = extract<63:56>(v7523)
  t422 = extract<55:48>(v7523)
  t423 = extract<47:40>(v7523)
  t424 = extract<39:32>(v7523)
  t425 = extract<31:24>(v7523)
  t426 = extract<23:16>(v7523)
  t427 = extract<15:8>(v7523)
  t428 = extract<63:56>(v7558)
  t429 = extract<55:48>(v7558)
  t430 = extract<47:40>(v7558)
  t431 = extract<39:32>(v7558)
  t432 = extract<31:24>(v7558)
  t433 = extract<23:16>(v7558)
  t434 = extract<15:8>(v7558)
  t435 = extract<63:56>(v7852)
  t436 = extract<55:48>(v7852)
  t437 = extract<47:40>(v7852)
  t438 = extract<39:32>(v7852)
  t439 = extract<31:24>(v7852)
  t440 = extract<23:16>(v7852)
  t441 = extract<15:8>(v7852)
  t442 = extract<63:56>(v8174)
  t443 = extract<55:48>(v8174)
  t444 = extract<47:40>(v8174)
  t445 = extract<39:32>(v8174)
  t446 = extract<31:24>(v8174)
  t447 = extract<23:16>(v8174)
  t448 = extract<15:8>(v8174)
  t449 = extract<63:56>(v8189)
  t450 = extract<55:48>(v8189)
  t451 = extract<47:40>(v8189)
  t452 = extract<39:32>(v8189)
  t453 = extract<31:24>(v8189)
  t454 = extract<23:16>(v8189)
  t455 = extract<15:8>(v8189)
  t456 = extract<63:56>(v8202)
  t457 = extract<55:48>(v8202)
  t458 = extract<47:40>(v8202)
  t459 = extract<39:32>(v8202)
  t460 = extract<31:24>(v8202)
  t461 = extract<23:16>(v8202)
  t462 = extract<15:8>(v8202)
  t463 = extract<63:56>(v8215)
  t464 = extract<55:48>(v8215)
  t465 = extract<47:40>(v8215)
  t466 = extract<39:32>(v8215)
  t467 = extract<31:24>(v8215)
  t468 = extract<23:16>(v8215)
  t469 = extract<15:8>(v8215)
  t470 = extract<63:56>(v8228)
  t471 = extract<55:48>(v8228)
  t472 = extract<47:40>(v8228)
  t473 = extract<39:32>(v8228)
  t474 = extract<31:24>(v8228)
  t475 = extract<23:16>(v8228)
  t476 = extract<15:8>(v8228)
  t477 = extract<63:56>(v8241)
  t478 = extract<55:48>(v8241)
  t479 = extract<47:40>(v8241)
  t480 = extract<39:32>(v8241)
  t481 = extract<31:24>(v8241)
  t482 = extract<23:16>(v8241)
  t483 = extract<15:8>(v8241)
  t484 = extract<63:56>(v8267)
  t485 = extract<55:48>(v8267)
  t486 = extract<47:40>(v8267)
  t487 = extract<39:32>(v8267)
  t488 = extract<31:24>(v8267)
  t489 = extract<23:16>(v8267)
  t490 = extract<15:8>(v8267)
  t491 = extract<63:56>(v8280)
  t492 = extract<55:48>(v8280)
  t493 = extract<47:40>(v8280)
  t494 = extract<39:32>(v8280)
  t495 = extract<31:24>(v8280)
  t496 = extract<23:16>(v8280)
  t497 = extract<15:8>(v8280)
  t498 = extract<63:56>(v8456)
  t499 = extract<55:48>(v8456)
  t500 = extract<47:40>(v8456)
  t501 = extract<39:32>(v8456)
  t502 = extract<31:24>(v8456)
  t503 = extract<23:16>(v8456)
  t504 = extract<15:8>(v8456)
  t505 = extract<63:56>(v8763)
  t506 = extract<55:48>(v8763)
  t507 = extract<47:40>(v8763)
  t508 = extract<39:32>(v8763)
  t509 = extract<31:24>(v8763)
  t510 = extract<23:16>(v8763)
  t511 = extract<15:8>(v8763)
  t512 = extract<63:56>(v9069)
  t513 = extract<55:48>(v9069)
  t514 = extract<47:40>(v9069)
  t515 = extract<39:32>(v9069)
  t516 = extract<31:24>(v9069)
  t517 = extract<23:16>(v9069)
  t518 = extract<15:8>(v9069)
  t519 = extract<63:56>(v9099)
  t520 = extract<55:48>(v9099)
  t521 = extract<47:40>(v9099)
  t522 = extract<39:32>(v9099)
  t523 = extract<31:24>(v9099)
  t524 = extract<23:16>(v9099)
  t525 = extract<15:8>(v9099)
  t526 = extract<7:0>(v9240)
  t527 = (0x2 * extract<7:0>(v9240))
  t528 = (0x3 * extract<7:0>(v9240))
  t529 = (0x4 * extract<7:0>(v9240))
  t530 = (0x5 * extract<7:0>(v9240))
  t531 = (0x6 * extract<7:0>(v9240))
  t532 = (0x7 * extract<7:0>(v9240))
  t533 = (0x8 * extract<7:0>(v9240))
  t534 = (0x9 * extract<7:0>(v9240))
  t535 = (0xa * extract<7:0>(v9240))
  t536 = (0xb * extract<7:0>(v9240))
  t537 = (0xc * extract<7:0>(v9240))
  t538 = (0xd * extract<7:0>(v9240))
  t539 = (0xe * extract<7:0>(v9240))
  t540 = (0xf * extract<7:0>(v9240))
  t541 = (0x10 * extract<7:0>(v9240))
  t542 = (0x11 * extract<7:0>(v9240))
  t543 = (0x12 * extract<7:0>(v9240))
  t544 = (0x13 * extract<7:0>(v9240))
  t545 = (0x14 * extract<7:0>(v9240))
  t546 = (0x15 * extract<7:0>(v9240))
  t547 = (0x16 * extract<7:0>(v9240))
  t548 = (0x17 * extract<7:0>(v9240))
  t549 = (0x18 * extract<7:0>(v9240))
  t550 = (0x19 * extract<7:0>(v9240))
  t551 = (0x1a * extract<7:0>(v9240))
  t552 = (0x1b * extract<7:0>(v9240))
  t553 = (0x1c * extract<7:0>(v9240))
  t554 = (0x1d * extract<7:0>(v9240))
  t555 = (0x1e * extract<7:0>(v9240))
  t556 = (0x1f * extract<7:0>(v9240))
  t557 = (0x20 * extract<7:0>(v9240))
  t558 = (0x21 * extract<7:0>(v9240))
  t559 = (0x22 * extract<7:0>(v9240))
  t560 = (0x23 * extract<7:0>(v9240))
  t561 = (0x24 * extract<7:0>(v9240))
  t562 = (0x25 * extract<7:0>(v9240))
  t563 = (0x26 * extract<7:0>(v9240))
  t564 = (0x27 * extract<7:0>(v9240))
  t565 = (0x28 * extract<7:0>(v9240))
  t566 = (0x29 * extract<7:0>(v9240))
  t567 = (0x2a * extract<7:0>(v9240))
  t568 = (0x2b * extract<7:0>(v9240))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e05a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e1e65e: mov rbp, rsp
    rbp = v2770;

    // 0x140e1e668: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e1e673: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e1e67c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e1e685: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140e1e68d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140e1e6b5: mov r10, rsi
    r10 = v2861;

    // 0x140e1e6dc: mov rdx, rcx
    rdx = v2897;

    // 0x140e1e6ef: imul r8, rsi
    r8 = v2917;

    // 0x140e1e71a: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140e1e723: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e1e72f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e1e73e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140e1e74a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140e1e756: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140e1e765: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140e1e771: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140e1e79e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140e1e7e6: mov rdx, rcx
    rdx = v2897;

    // 0x140e1e7fd: imul r8, rsi
    r8 = v3178;

    // 0x140e1e832: mov rdx, rcx
    rdx = v2897;

    // 0x140e1e845: imul r8, rsi
    r8 = v3262;

    // 0x140e1e869: mov rsi, r9
    rsi = v2833;

    // 0x140e1e8a7: mov rcx, r10
    rcx = v2863;

    // 0x140e1e8aa: or rcx, r8
    rcx = v3353;

    // 0x140e1e8ad: mov r12, r8
    r12 = v3353;

    // 0x140e1e8b0: imul rcx, rdx
    rcx = v3319;

    // 0x140e1e8df: mov rdx, r8
    rdx = v3401;

    // 0x140e1e8ef: mov rbx, rax
    rbx = v3388;

    // 0x140e1e8f2: mov r14, rax
    r14 = v3388;

    // 0x140e1e8fc: mov rcx, rbx
    rcx = v3432;

    // 0x140e1e903: mov rax, rbx
    rax = v3432;

    // 0x140e1e92b: mov rbx, r14
    rbx = v3423;

    // 0x140e1e92e: mov rdx, r14
    rdx = v3423;

    // 0x140e1e938: mov rcx, rbx
    rcx = v3495;

    // 0x140e1e93f: mov r13, rbx
    r13 = v3495;

    // 0x140e1e98e: mov rcx, r14
    rcx = v3600;

    // 0x140e1e995: mov r15, r14
    r15 = v3600;

    // 0x140e1e9db: mov rcx, rdx
    rcx = v3701;

    // 0x140e1e9e2: mov r15, rdx
    r15 = v3701;

    // 0x140e1ea2d: mov rdx, rcx
    rdx = v3782;

    // 0x140e1ea34: add rax, r10
    rax = v3799;

    // 0x140e1ea37: mov r14, qword ptr [rbp - 0x10]
    r14 = v2893;

    // 0x140e1ea3b: imul rax, r14
    rax = v3824;

    // 0x140e1ea65: imul r9, r12
    r9 = v3865;

    // 0x140e1eab5: add r8, rcx
    r8 = v3952;

    // 0x140e1eac8: imul r8, r14
    r8 = v3964;

    // 0x140e1eae6: mov rbx, rcx
    rbx = v4022;

    // 0x140e1eb03: mov rdx, rsi
    rdx = v3300;

    // 0x140e1eb2a: imul rdi, r12
    rdi = v4062;

    // 0x140e1eb46: mov rsi, r10
    rsi = v3903;

    // 0x140e1eb49: mov rdi, r10
    rdi = v3903;

    // 0x140e1eb4c: xor rdi, rax
    rdi = v4122;

    // 0x140e1eb53: mov rcx, rdi
    rcx = v4135;

    // 0x140e1eb5a: mov r8, rdi
    r8 = v4135;

    // 0x140e1eb67: mov r11, r8
    r11 = v4164;

    // 0x140e1eb74: mov r9, r10
    r9 = v3903;

    // 0x140e1eb77: xor r9, r8
    r9 = v4173;

    // 0x140e1eb7e: mov rcx, r9
    rcx = v4184;

    // 0x140e1eb85: mov rdi, r9
    rdi = v4184;

    // 0x140e1eba4: mov r8, r10
    r8 = v3903;

    // 0x140e1eba7: xor r8, rax
    r8 = v4228;

    // 0x140e1ebae: mov rcx, r8
    rcx = v4239;

    // 0x140e1ebb5: mov r10, r8
    r10 = v4239;

    // 0x140e1ebe0: mov r8, rsi
    r8 = v4124;

    // 0x140e1ebe7: xor r8, rax
    r8 = v4295;

    // 0x140e1ebee: mov rcx, r8
    rcx = v4317;

    // 0x140e1ebf5: mov r10, r8
    r10 = v4317;

    // 0x140e1ec16: imul rbx, r12
    rbx = v4030;

    // 0x140e1ec4a: mov r10, rsi
    r10 = v4124;

    // 0x140e1ec4d: xor r10, r9
    r10 = v4432;

    // 0x140e1ec54: mov rcx, r10
    rcx = v4443;

    // 0x140e1ec5b: mov r11, r10
    r11 = v4443;

    // 0x140e1ec62: shr r11, cl
    r11 = v4458;

    // 0x140e1ec82: mov r15, qword ptr [rbp - 0x30]
    r15 = v3027;

    // 0x140e1ec94: mov r11, rdi
    r11 = v4511;

    // 0x140e1ec97: xor r11, r9
    r11 = v4513;

    // 0x140e1ec9e: mov rcx, r11
    rcx = v4524;

    // 0x140e1eca5: mov r10, r11
    r10 = v4524;

    // 0x140e1ecc6: mov r11, rdi
    r11 = v4511;

    // 0x140e1ecc9: xor r11, rax
    r11 = v4582;

    // 0x140e1ecd0: mov rcx, r11
    rcx = v4593;

    // 0x140e1ecd7: mov r9, r11
    r9 = v4593;

    // 0x140e1ed12: mov r10, rdi
    r10 = v4511;

    // 0x140e1ed15: xor r10, rax
    r10 = v4673;

    // 0x140e1ed1c: mov rcx, r10
    rcx = v4684;

    // 0x140e1ed23: mov rbx, r10
    rbx = v4684;

    // 0x140e1ed52: or rcx, r11
    rcx = v4653;

    // 0x140e1ed62: mov r11, rdi
    r11 = v4511;

    // 0x140e1ed65: xor r11, r10
    r11 = v4776;

    // 0x140e1ed6c: mov rcx, r11
    rcx = v4787;

    // 0x140e1ed73: mov rbx, r11
    rbx = v4787;

    // 0x140e1edb2: xor rdi, r10
    rdi = v4873;

    // 0x140e1edb9: mov rcx, rdi
    rcx = v4882;

    // 0x140e1edc0: mov r11, rdi
    r11 = v4882;

    // 0x140e1edcc: mov rbx, rsi
    rbx = v4911;

    // 0x140e1ede4: mov rax, r11
    rax = v4942;

    // 0x140e1ede7: sub rax, r8
    rax = v4960;

    // 0x140e1ee01: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2975;

    // 0x140e1ee05: mov r10, rsi
    r10 = v4982;

    // 0x140e1ee08: xor r10, r9
    r10 = t1;

    // 0x140e1ee0b: imul r10, r9
    r10 = t2;

    // 0x140e1ee0f: mov rcx, r10
    rcx = v4993;

    // 0x140e1ee12: shr rcx, 0x3c
    rcx = t3;

    // 0x140e1ee16: mov rax, r10
    rax = v4993;

    // 0x140e1ee19: shr rax, 0x20
    rax = t4;

    // 0x140e1ee1d: shr rax, cl
    rax = t5;

    // 0x140e1ee20: imul rdi, rbx
    rdi = v4972;

    // 0x140e1ee24: add rdi, r8
    rdi = v5022;

    // 0x140e1ee27: xor rax, r10
    rax = t6;

    // 0x140e1ee2a: imul rax, r9
    rax = t7;

    // 0x140e1ee38: mov r10, rsi
    r10 = v4982;

    // 0x140e1ee3b: xor r10, r8
    r10 = t8;

    // 0x140e1ee3e: imul r10, r8
    r10 = t9;

    // 0x140e1ee42: mov rcx, r10
    rcx = v5056;

    // 0x140e1ee45: shr rcx, 0x3c
    rcx = t10;

    // 0x140e1ee49: mov r9, r10
    r9 = v5056;

    // 0x140e1ee4c: shr r9, 0x20
    r9 = t11;

    // 0x140e1ee50: shr r9, cl
    r9 = t12;

    // 0x140e1ee53: xor r9, r10
    r9 = t13;

    // 0x140e1ee56: imul r9, r8
    r9 = t14;

    // 0x140e1ee5a: xor rax, r9
    rax = t15;

    // 0x140e1ee67: mov r10, rsi
    r10 = v4982;

    // 0x140e1ee6a: xor r10, r8
    r10 = t16;

    // 0x140e1ee6d: imul r10, r8
    r10 = t17;

    // 0x140e1ee71: mov rcx, r10
    rcx = v5114;

    // 0x140e1ee74: shr rcx, 0x3c
    rcx = t18;

    // 0x140e1ee78: mov r11, r10
    r11 = v5114;

    // 0x140e1ee7b: shr r11, 0x20
    r11 = t19;

    // 0x140e1ee7f: shr r11, cl
    r11 = t20;

    // 0x140e1ee8c: xor rcx, rax
    rcx = t21;

    // 0x140e1ee8f: xor r11, r10
    r11 = t22;

    // 0x140e1ee92: imul r11, r8
    r11 = t23;

    // 0x140e1ee96: xor r11, r9
    r11 = t24;

    // 0x140e1eea3: xor rax, r11
    rax = t25;

    // 0x140e1eea6: or rax, rcx
    rax = t26;

    // 0x140e1eeb3: mov r10, rsi
    r10 = v4982;

    // 0x140e1eeb6: xor r10, r8
    r10 = t27;

    // 0x140e1eeb9: imul r10, r8
    r10 = t28;

    // 0x140e1eebd: mov rcx, r10
    rcx = v5197;

    // 0x140e1eec0: shr rcx, 0x3c
    rcx = t29;

    // 0x140e1eec4: mov r11, r10
    r11 = v5197;

    // 0x140e1eec7: shr r11, 0x20
    r11 = t30;

    // 0x140e1eecb: shr r11, cl
    r11 = t31;

    // 0x140e1eece: xor r11, r10
    r11 = t32;

    // 0x140e1eed1: imul r11, r8
    r11 = t33;

    // 0x140e1eed5: xor r11, r9
    r11 = t34;

    // 0x140e1eee2: xor rcx, r11
    rcx = t35;

    // 0x140e1eee5: mov r12, rdx
    r12 = v4050;

    // 0x140e1ef06: imul r8, rdx
    r8 = v5286;

    // 0x140e1ef0c: or rcx, rax
    rcx = t36;

    // 0x140e1ef0f: sete dl
    rdx = t37;

    // 0x140e1ef1c: mov r10, rsi
    r10 = v4982;

    // 0x140e1ef1f: xor r10, rax
    r10 = t38;

    // 0x140e1ef22: imul r10, rax
    r10 = t39;

    // 0x140e1ef26: mov rcx, r10
    rcx = v5325;

    // 0x140e1ef29: shr rcx, 0x3c
    rcx = t40;

    // 0x140e1ef2d: mov rsi, r10
    rsi = v5325;

    // 0x140e1ef30: shr rsi, 0x20
    rsi = t41;

    // 0x140e1ef34: shr rsi, cl
    rsi = t42;

    // 0x140e1ef37: xor rsi, r10
    rsi = t43;

    // 0x140e1ef3a: imul rsi, rax
    rsi = t44;

    // 0x140e1ef3e: xor rsi, r9
    rsi = t45;

    // 0x140e1ef48: mov rax, rsi
    rax = v5365;

    // 0x140e1ef4b: sub rax, rdi
    rax = t46;

    // 0x140e1ef4e: sub rax, r8
    rax = t47;

    // 0x140e1ef5b: add r9, rax
    r9 = t48;

    // 0x140e1ef5e: and edx, r14d
    rdx = t49;

    // 0x140e1ef68: mov r11, qword ptr [rbp - 0x40]
    r11 = v3782;

    // 0x140e1ef7d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3423;

    // 0x140e1ef88: mov rcx, rsi
    rcx = v5461;

    // 0x140e1ef8f: mov r10, rsi
    r10 = v5461;

    // 0x140e1efaa: imul r9, rdx
    r9 = t50;

    // 0x140e1efae: mov rax, r10
    rax = v5501;

    // 0x140e1efb7: sub rax, r9
    rax = t51;

    // 0x140e1efc4: add rsi, rax
    rsi = t52;

    // 0x140e1efcb: lea rax, [r8 + r9]
    rax = t53;

    // 0x140e1efd3: add rax, rdi
    rax = t54;

    // 0x140e1efd6: add rax, rsi
    rax = v5576;

    // 0x140e1efe3: sub r11, rax
    r11 = t55;

    // 0x140e1eff0: mov rdx, r15
    rdx = v4509;

    // 0x140e1eff3: mov rbx, r15
    rbx = v4509;

    // 0x140e1eff6: xor rbx, r10
    rbx = v5602;

    // 0x140e1effd: mov rcx, rbx
    rcx = v5615;

    // 0x140e1f004: mov rax, rbx
    rax = v5615;

    // 0x140e1f01b: xor r15, r14
    r15 = v5651;

    // 0x140e1f022: mov rcx, r15
    rcx = v5660;

    // 0x140e1f029: mov rbx, r15
    rbx = v5660;

    // 0x140e1f030: shr rbx, cl
    rbx = v5675;

    // 0x140e1f041: mov r13, qword ptr [rbp - 0x20]
    r13 = v3364;

    // 0x140e1f052: imul r11, rcx
    r11 = v5594;

    // 0x140e1f07e: mov r15, rdx
    r15 = v5604;

    // 0x140e1f081: xor rdx, rax
    rdx = v5769;

    // 0x140e1f088: mov rcx, rdx
    rcx = v5780;

    // 0x140e1f08f: mov r14, rdx
    r14 = v5780;

    // 0x140e1f0c2: mov rdx, r15
    rdx = v5771;

    // 0x140e1f0c5: xor rdx, rax
    rdx = v5843;

    // 0x140e1f0cc: mov rcx, rdx
    rcx = v5854;

    // 0x140e1f0d3: mov r14, rdx
    r14 = v5854;

    // 0x140e1f115: mov r14, r15
    r14 = v5771;

    // 0x140e1f118: xor r14, rdx
    r14 = v5945;

    // 0x140e1f11f: mov rcx, r14
    rcx = v5956;

    // 0x140e1f126: mov r15, r14
    r15 = v5956;

    // 0x140e1f12d: shr r15, cl
    r15 = v5971;

    // 0x140e1f141: mov rcx, r15
    rcx = v5996;

    // 0x140e1f14a: sub rcx, r9
    rcx = t56;

    // 0x140e1f14d: sub rcx, rsi
    rcx = v6032;

    // 0x140e1f150: sub rcx, r11
    rcx = t57;

    // 0x140e1f15d: add rdx, rcx
    rdx = t58;

    // 0x140e1f167: add rdi, qword ptr [rbp - 0x10]
    rdi = t59;

    // 0x140e1f16b: add rdi, rsi
    rdi = v6074;

    // 0x140e1f16e: add rdi, r11
    rdi = t60;

    // 0x140e1f17b: add rcx, rdi
    rcx = t61;

    // 0x140e1f18f: add rcx, rdx
    rcx = v6100;

    // 0x140e1f1a3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2805;

    // 0x140e1f1a7: imul rax, rsi
    rax = t62;

    // 0x140e1f1ab: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4553;

    // 0x140e1f1c1: add rdx, rax
    rdx = v6155;

    // 0x140e1f1d2: mov r9, rax
    r9 = v6181;

    // 0x140e1f1ea: imul r11, rsi
    r11 = t63;

    // 0x140e1f1ee: imul rsi, rax
    rsi = t64;

    // 0x140e1f204: imul r8, qword ptr [rbp - 0x38]
    r8 = t65;

    // 0x140e1f209: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4124;

    // 0x140e1f214: lea r10d, [rcx + r8]
    r10 = t66;

    // 0x140e1f218: mov edi, r10d
    rdi = t66;

    // 0x140e1f21b: sub r10d, eax
    r10 = t66;

    // 0x140e1f21e: mov rax, rcx
    rax = v6229;

    // 0x140e1f221: mov rsi, rcx
    rsi = v6229;

    // 0x140e1f228: mov r12, r8
    r12 = v6225;

    // 0x140e1f22b: shr r12, 0x18
    r12 = t67;

    // 0x140e1f232: add r11, r9
    r11 = v6202;

    // 0x140e1f235: mov r9, r11
    r9 = v6288;

    // 0x140e1f238: imul r9, qword ptr [rbp - 0x50]
    r9 = v6296;

    // 0x140e1f23d: add rdx, r9
    rdx = t68;

    // 0x140e1f247: mov rax, qword ptr [rbp - 0x98]
    rax = v5412;

    // 0x140e1f24e: or rax, qword ptr [rbp - 0x90]
    rax = t69;

    // 0x140e1f261: mov edx, r8d
    rdx = t70;

    // 0x140e1f264: and edx, ecx
    rdx = t71;

    // 0x140e1f266: and edi, ecx
    rdi = t72;

    // 0x140e1f268: and r10d, ecx
    r10 = t73;

    // 0x140e1f26b: mov rax, rsi
    rax = v6263;

    // 0x140e1f276: mov r13, r8
    r13 = v6225;

    // 0x140e1f279: shr r13, 0x19
    r13 = t74;

    // 0x140e1f27d: lea esi, [rax + r13]
    rsi = t75;

    // 0x140e1f281: and r13d, ecx
    r13 = t76;

    // 0x140e1f295: add esi, r14d
    rsi = t75;

    // 0x140e1f298: mov r15d, esi
    r15 = t75;

    // 0x140e1f29b: and r15d, ecx
    r15 = t77;

    // 0x140e1f29e: sub esi, r12d
    rsi = t75;

    // 0x140e1f2a1: sub esi, ebx
    rsi = t75;

    // 0x140e1f2a3: and ecx, esi
    rcx = t78;

    // 0x140e1f2a5: shl rsi, 0x19
    rsi = t79;

    // 0x140e1f2a9: or r10, rsi
    r10 = t80;

    // 0x140e1f2ac: mov rax, qword ptr [rbp - 0x48]
    rax = v4124;

    // 0x140e1f2b0: mov rsi, rax
    rsi = v6500;

    // 0x140e1f2b7: mov rdi, r8
    rdi = v6225;

    // 0x140e1f2ba: shr r8, 0x31
    r8 = t81;

    // 0x140e1f2c1: mov rsi, rax
    rsi = v6500;

    // 0x140e1f2c8: shr rdi, 0x32
    rdi = t82;

    // 0x140e1f2d1: seta al
    rax = t83;

    // 0x140e1f2d4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6372;

    // 0x140e1f2eb: or r13d, eax
    r13 = t84;

    // 0x140e1f30f: add edi, esi
    rdi = t85;

    // 0x140e1f311: add edi, r13d
    rdi = t86;

    // 0x140e1f314: sub edi, ecx
    rdi = t86;

    // 0x140e1f320: and rdx, r10
    rdx = t87;

    // 0x140e1f323: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6206;

    // 0x140e1f327: add rcx, qword ptr [rbp - 0xd8]
    rcx = v6707;

    // 0x140e1f32e: shl rdi, 0x32
    rdi = t88;

    // 0x140e1f332: add rdx, rcx
    rdx = t89;

    // 0x140e1f335: sub rdx, r9
    rdx = t90;

    // 0x140e1f338: add rdx, rdi
    rdx = t91;

    // 0x140e1f33b: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t92;

    // 0x140e1f343: sub r11, r9
    r11 = t93;

    // 0x140e1f346: sub r11, rdx
    r11 = t94;

    // 0x140e1f349: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2988;

    // 0x140e1f34d: add rcx, rdi
    rcx = t95;

    // 0x140e1f350: sub rcx, r9
    rcx = t96;

    // 0x140e1f353: mov rax, r11
    rax = v6760;

    // 0x140e1f356: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5432;

    // 0x140e1f35e: sub rcx, rax
    rcx = v6778;

    // 0x140e1f361: sub rcx, rdx
    rcx = t97;

    // 0x140e1f364: add rdx, qword ptr [rbp - 0xe8]
    rdx = t98;

    // 0x140e1f36b: sub r11, rax
    r11 = v6760;

    // 0x140e1f36e: add rdx, rax
    rdx = v6810;

    // 0x140e1f371: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5715;

    // 0x140e1f378: imul rcx, r10
    rcx = v6802;

    // 0x140e1f37c: sub r11, rcx
    r11 = t99;

    // 0x140e1f37f: add rdx, rcx
    rdx = t100;

    // 0x140e1f382: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6110;

    // 0x140e1f38d: add rdx, r11
    rdx = v6848;

    // 0x140e1f3a2: mov r9, qword ptr [rbp - 0x48]
    r9 = v4124;

    // 0x140e1f3aa: mov r11, qword ptr [rbp - 0x58]
    r11 = v4553;

    // 0x140e1f3ae: mov r8, r11
    r8 = v6891;

    // 0x140e1f3b1: mov r15, qword ptr [rbp - 0x50]
    r15 = v4911;

    // 0x140e1f3b5: or r8, r15
    r8 = v6895;

    // 0x140e1f3ce: add rax, rdx
    rax = v6887;

    // 0x140e1f3d5: add rsi, qword ptr [rbp - 0x68]
    rsi = v2818;

    // 0x140e1f3dd: add r8, rsi
    r8 = v6928;

    // 0x140e1f3e0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4660;

    // 0x140e1f3e7: or rcx, qword ptr [rbp - 0x108]
    rcx = v4858;

    // 0x140e1f3ee: mov r13, qword ptr [rbp - 0x110]
    r13 = v4747;

    // 0x140e1f3f5: or r13, rcx
    r13 = v6950;

    // 0x140e1f3f8: mov r9, qword ptr [rbp - 0x90]
    r9 = v5266;

    // 0x140e1f3ff: mov rcx, r9
    rcx = v6966;

    // 0x140e1f405: or rbx, qword ptr [rbp - 0x98]
    rbx = v5412;

    // 0x140e1f40c: or rcx, rbx
    rcx = t101;

    // 0x140e1f40f: or r13, r12
    r13 = v6856;

    // 0x140e1f412: or r13, rcx
    r13 = v6984;

    // 0x140e1f415: or rcx, r12
    rcx = v6984;

    // 0x140e1f418: imul r8, rcx
    r8 = t102;

    // 0x140e1f41c: add r8, rax
    r8 = v7012;

    // 0x140e1f423: or rcx, r15
    rcx = t103;

    // 0x140e1f426: or rcx, r11
    rcx = v7035;

    // 0x140e1f433: imul rax, rcx
    rax = t104;

    // 0x140e1f441: add rsi, rax
    rsi = t105;

    // 0x140e1f444: imul rsi, qword ptr [rbp - 0x28]
    rsi = t106;

    // 0x140e1f44d: mov rax, r11
    rax = v6891;

    // 0x140e1f450: mov rsi, rdi
    rsi = v6768;

    // 0x140e1f473: add rdx, rsi
    rdx = v7082;

    // 0x140e1f480: imul rax, rsi
    rax = t107;

    // 0x140e1f48e: imul rsi, r11
    rsi = t108;

    // 0x140e1f492: add rax, rdi
    rax = v7110;

    // 0x140e1f495: imul rax, r15
    rax = v7120;

    // 0x140e1f499: add rdx, rax
    rdx = t109;

    // 0x140e1f49c: sub rdi, rax
    rdi = t110;

    // 0x140e1f49f: or rbx, r9
    rbx = t111;

    // 0x140e1f4a2: add rsi, rdi
    rsi = t112;

    // 0x140e1f4a5: imul rsi, rbx
    rsi = t113;

    // 0x140e1f4a9: add rdx, rsi
    rdx = t114;

    // 0x140e1f4ac: sub rdi, rsi
    rdi = t115;

    // 0x140e1f4af: mov rax, r12
    rax = v6856;

    // 0x140e1f4b2: or rax, r10
    rax = v6834;

    // 0x140e1f4b5: imul rdi, rax
    rdi = v7175;

    // 0x140e1f4b9: add rdi, rdx
    rdi = t116;

    // 0x140e1f4ca: imul rdx, rcx
    rdx = t117;

    // 0x140e1f4d8: add rcx, rdx
    rcx = t118;

    // 0x140e1f4db: imul rcx, qword ptr [rbp - 0x70]
    rcx = t119;

    // 0x140e1f4ee: imul rcx, r13
    rcx = t120;

    // 0x140e1f4fc: add r14, rcx
    r14 = t121;

    // 0x140e1f509: mov r11, qword ptr [rbp - 0x60]
    r11 = v3423;

    // 0x140e1f50d: mov rdi, r11
    rdi = v7264;

    // 0x140e1f517: mov rcx, rdi
    rcx = v7275;

    // 0x140e1f51e: mov rsi, rdi
    rsi = v7275;

    // 0x140e1f532: mov r9, r11
    r9 = v7264;

    // 0x140e1f53c: mov rcx, r9
    rcx = v7315;

    // 0x140e1f543: mov r10, r9
    r10 = v7315;

    // 0x140e1f591: add rsi, qword ptr [rbp - 0x178]
    rsi = t122;

    // 0x140e1f598: add rsi, rdi
    rsi = t123;

    // 0x140e1f5a6: mov rdi, qword ptr [rbp - 0x170]
    rdi = v2861;

    // 0x140e1f5ad: or rax, rdi
    rax = v7185;

    // 0x140e1f5b0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3364;

    // 0x140e1f5b7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4050;

    // 0x140e1f5c1: or rdx, rdi
    rdx = v7441;

    // 0x140e1f5c8: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5756;

    // 0x140e1f5d2: or r8, rdx
    r8 = v7448;

    // 0x140e1f5d5: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3567;

    // 0x140e1f5df: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3765;

    // 0x140e1f5e9: mov r15, r8
    r15 = v7484;

    // 0x140e1f5ec: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3663;

    // 0x140e1f5f3: or rdx, r8
    rdx = v7482;

    // 0x140e1f5f9: imul rdx, rsi
    rdx = v7404;

    // 0x140e1f60a: add rax, rdx
    rax = t124;

    // 0x140e1f61b: imul rax, r13
    rax = t125;

    // 0x140e1f629: add rcx, rax
    rcx = t126;

    // 0x140e1f62c: imul rcx, qword ptr [rbp - 0x80]
    rcx = t127;

    // 0x140e1f63d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3027;

    // 0x140e1f64b: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3066;

    // 0x140e1f652: sub rdx, rcx
    rdx = v7603;

    // 0x140e1f65d: or r14, r12
    r14 = v6856;

    // 0x140e1f664: add r14, rcx
    r14 = v7601;

    // 0x140e1f667: mov rax, r8
    rax = v7493;

    // 0x140e1f67a: imul rcx, rax
    rcx = v7657;

    // 0x140e1f68f: mul rdx
    rax = v7674;

    // 0x140e1f692: add rdx, rcx
    rdx = v7659;

    // 0x140e1f6af: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3092;

    // 0x140e1f6ba: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3079;

    // 0x140e1f6cc: add rdx, rsi
    rdx = v7717;

    // 0x140e1f6cf: add rdx, rcx
    rdx = v7711;

    // 0x140e1f6d9: mov rax, qword ptr [rbp - 0xc8]
    rax = v3105;

    // 0x140e1f6e3: mov al, cl
    rax = t128;

    // 0x140e1f6ef: imul rcx, rax
    rcx = t129;

    // 0x140e1f6f3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4553;

    // 0x140e1f709: add r12, rcx
    r12 = v7772;

    // 0x140e1f724: imul r9, rax
    r9 = t130;

    // 0x140e1f732: imul r8, rax
    r8 = t131;

    // 0x140e1f736: add r9, rsi
    r9 = v7804;

    // 0x140e1f739: add r8, rsi
    r8 = v7810;

    // 0x140e1f73c: imul r9, qword ptr [rbp - 0x50]
    r9 = v7814;

    // 0x140e1f741: mov rax, r11
    rax = v7264;

    // 0x140e1f744: add rax, r8
    rax = t132;

    // 0x140e1f747: sub rax, r9
    rax = t133;

    // 0x140e1f74a: imul rax, rbx
    rax = t134;

    // 0x140e1f752: add r12, r9
    r12 = t135;

    // 0x140e1f755: add r12, rax
    r12 = t136;

    // 0x140e1f75e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4124;

    // 0x140e1f78a: mov rdi, rsi
    rdi = v7885;

    // 0x140e1f797: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6372;

    // 0x140e1f7b1: mov rax, qword ptr [rbp - 0x168]
    rax = v3993;

    // 0x140e1f7b8: mov rbx, qword ptr [rbp - 0x158]
    rbx = v4103;

    // 0x140e1f7bf: mov r15, qword ptr [rbp - 0x148]
    r15 = v4373;

    // 0x140e1f7df: mov rax, rsi
    rax = v7885;

    // 0x140e1f813: mov r11, qword ptr [rbp - 0x100]
    r11 = v6132;

    // 0x140e1f81a: mov rbx, qword ptr [rbp - 0x128]
    rbx = v2673;

    // 0x140e1f824: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6862;

    // 0x140e1f82c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7016;

    // 0x140e1f834: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7065;

    // 0x140e1f83c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7196;

    // 0x140e1f847: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7231;

    // 0x140e1f852: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7586;

    // 0x140e1f85d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7523;

    // 0x140e1f868: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7558;

    // 0x140e1f87a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7745;

    // 0x140e1f88c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7721;

    // 0x140e1f8af: add rdx, r8
    rdx = t137;

    // 0x140e1f8b2: sub rdx, r9
    rdx = t138;

    // 0x140e1f8b5: add rdx, rax
    rdx = t139;

    // 0x140e1f8b8: add r8, qword ptr [rbp - 0xc8]
    r8 = t140;

    // 0x140e1f8bf: sub r8, r9
    r8 = t141;

    // 0x140e1f8c2: mov rax, qword ptr [rbp - 0x60]
    rax = v7852;

    // 0x140e1f8c6: sub rdx, rax
    rdx = t142;

    // 0x140e1f8c9: sub r8, rax
    r8 = t143;

    // 0x140e1f8cc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5715;

    // 0x140e1f8d3: imul rdx, r15
    rdx = v8412;

    // 0x140e1f8d7: add r12, rdx
    r12 = t144;

    // 0x140e1f8da: sub r8, rdx
    r8 = t145;

    // 0x140e1f8dd: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6110;

    // 0x140e1f8e8: add r8, r12
    r8 = v8434;

    // 0x140e1f8f5: mov rax, qword ptr [rbp - 0xa0]
    rax = v7650;

    // 0x140e1f8fc: imul rsi, rax
    rsi = v8464;

    // 0x140e1f90a: mul rdx
    rax = v8472;

    // 0x140e1f90d: add rdx, rsi
    rdx = v8468;

    // 0x140e1f931: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3131;

    // 0x140e1f93c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3118;

    // 0x140e1f94a: add rdx, rcx
    rdx = v8526;

    // 0x140e1f94d: add rdx, rsi
    rdx = v8520;

    // 0x140e1f968: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2792;

    // 0x140e1f972: mov r12, qword ptr [rbp - 0x58]
    r12 = v4553;

    // 0x140e1f97a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4942;

    // 0x140e1f981: sub rdx, rcx
    rdx = v8591;

    // 0x140e1f991: mov r13, qword ptr [rbp - 0x50]
    r13 = v4911;

    // 0x140e1f995: imul rax, r13
    rax = v8603;

    // 0x140e1f999: add rax, rcx
    rax = v8613;

    // 0x140e1f99c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5365;

    // 0x140e1f9a3: sub rdx, rax
    rdx = t146;

    // 0x140e1f9b0: add rcx, rdx
    rcx = t147;

    // 0x140e1f9b3: mov r8, qword ptr [rbp - 0x98]
    r8 = v5412;

    // 0x140e1f9ba: imul rcx, r8
    rcx = t148;

    // 0x140e1f9be: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5501;

    // 0x140e1f9c8: sub rdx, rcx
    rdx = t149;

    // 0x140e1f9cb: mov rsi, rdx
    rsi = v8661;

    // 0x140e1f9d8: add rdx, rsi
    rdx = t150;

    // 0x140e1f9db: mov r9, qword ptr [rbp - 0x40]
    r9 = v5432;

    // 0x140e1f9e3: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5996;

    // 0x140e1f9ed: sub rsi, rcx
    rsi = t151;

    // 0x140e1f9f0: sub rsi, rdx
    rsi = v8697;

    // 0x140e1f9f3: mov r10, rsi
    r10 = v8705;

    // 0x140e1fa00: add rsi, r10
    rsi = t152;

    // 0x140e1fa06: add rax, rcx
    rax = t153;

    // 0x140e1fa09: add rax, rdx
    rax = v8733;

    // 0x140e1fa16: add rcx, rax
    rcx = t154;

    // 0x140e1fa1d: add rcx, rsi
    rcx = v8751;

    // 0x140e1fa68: add rcx, rdx
    rcx = v8823;

    // 0x140e1fa6b: imul rcx, r13
    rcx = v8825;

    // 0x140e1fa7f: imul rsi, qword ptr [rbp - 0x90]
    rsi = v8847;

    // 0x140e1fa97: imul rdi, r8
    rdi = t155;

    // 0x140e1fa9b: sub rdx, rdi
    rdx = t156;

    // 0x140e1faa8: add r8, rdx
    r8 = t157;

    // 0x140e1faaf: sub rdx, r8
    rdx = v8881;

    // 0x140e1fabc: add r9, rdx
    r9 = t158;

    // 0x140e1fabf: imul r9, r15
    r9 = v8913;

    // 0x140e1fac3: sub rdx, r9
    rdx = t159;

    // 0x140e1fad0: add r10, rdx
    r10 = t160;

    // 0x140e1fad7: add rax, qword ptr [rbp - 0xc0]
    rax = v3001;

    // 0x140e1fae4: add rax, rdi
    rax = t161;

    // 0x140e1fae7: add rax, r8
    rax = v8971;

    // 0x140e1faea: add rax, r9
    rax = t162;

    // 0x140e1faed: add rax, r10
    rax = v8987;

    // 0x140e1fafa: add rcx, rax
    rcx = t163;

    // 0x140e1fafd: add rcx, r11
    rcx = t164;

    // 0x140e1fb00: mov r12, rbx
    r12 = v8176;

    // 0x140e1fb0a: pop rbp
    rbp = v2057;

    // 0x1403f5a99: mov rsp, r12
    rsp = v9021;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8189;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8202;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8215;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8228;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8241;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8254;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8267;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8280;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7633;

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
    rdx = v8456;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v9049;

    // 0x140023667: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023671: mov r9, rdx
    r9 = v9105;

    // 0x140023674: imul r9, r8
    r9 = t165;

    // 0x140023678: mov r10, r9
    r10 = v9165;

    // 0x14002367b: shr r10, 0x20
    r10 = t166;

    // 0x14002367f: mov rcx, r9
    rcx = v9165;

    // 0x140023682: shr rcx, 0x3c
    rcx = t167;

    // 0x140023686: shr r10, cl
    r10 = t168;

    // 0x140023689: xor r10, r9
    r10 = t169;

    // 0x14002368c: imul r10, r8
    r10 = t170;

    // 0x140023690: xor r10, rdx
    r10 = t171;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t172;

    // 0x140023696: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400236a9: imul rax, r10
    rax = t173;

    // 0x1400236b7: xor rcx, rdx
    rcx = t174;

    // 0x1400236ba: xor rcx, rax
    rcx = t175;

    // 0x1400236c7: imul rax, r10
    rax = t176;

    // 0x1400236d2: sub rdx, rax
    rdx = t177;

    // 0x1400236d5: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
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
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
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
    *(uint8_t*)0x7fff001fee97 = t192;
    *(uint8_t*)0x7fff001fee96 = t193;
    *(uint8_t*)0x7fff001fee95 = t194;
    *(uint8_t*)0x7fff001fee94 = t195;
    *(uint8_t*)0x7fff001fee93 = t196;
    *(uint8_t*)0x7fff001fee92 = t197;
    *(uint8_t*)0x7fff001fee91 = t198;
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
    *(uint8_t*)0x7fff001feecf = t199;
    *(uint8_t*)0x7fff001feece = t200;
    *(uint8_t*)0x7fff001feecd = t201;
    *(uint8_t*)0x7fff001feecc = t202;
    *(uint8_t*)0x7fff001feecb = t203;
    *(uint8_t*)0x7fff001feeca = t204;
    *(uint8_t*)0x7fff001feec9 = t205;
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
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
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
    *(uint8_t*)0x7fff001fef2f = t213;
    *(uint8_t*)0x7fff001fef2e = t214;
    *(uint8_t*)0x7fff001fef2d = t215;
    *(uint8_t*)0x7fff001fef2c = t216;
    *(uint8_t*)0x7fff001fef2b = t217;
    *(uint8_t*)0x7fff001fef2a = t218;
    *(uint8_t*)0x7fff001fef29 = t219;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t220;
    *(uint8_t*)0x7fff001fef3e = t221;
    *(uint8_t*)0x7fff001fef3d = t222;
    *(uint8_t*)0x7fff001fef3c = t223;
    *(uint8_t*)0x7fff001fef3b = t224;
    *(uint8_t*)0x7fff001fef3a = t225;
    *(uint8_t*)0x7fff001fef39 = t226;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t227;
    *(uint8_t*)0x7fff001fef46 = t228;
    *(uint8_t*)0x7fff001fef45 = t229;
    *(uint8_t*)0x7fff001fef44 = t230;
    *(uint8_t*)0x7fff001fef43 = t231;
    *(uint8_t*)0x7fff001fef42 = t232;
    *(uint8_t*)0x7fff001fef41 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef97 = t241;
    *(uint8_t*)0x7fff001fef96 = t242;
    *(uint8_t*)0x7fff001fef95 = t243;
    *(uint8_t*)0x7fff001fef94 = t244;
    *(uint8_t*)0x7fff001fef93 = t245;
    *(uint8_t*)0x7fff001fef92 = t246;
    *(uint8_t*)0x7fff001fef91 = t247;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t255;
    *(uint8_t*)0x7fff001fefb6 = t256;
    *(uint8_t*)0x7fff001fefb5 = t257;
    *(uint8_t*)0x7fff001fefb4 = t258;
    *(uint8_t*)0x7fff001fefb3 = t259;
    *(uint8_t*)0x7fff001fefb2 = t260;
    *(uint8_t*)0x7fff001fefb1 = t261;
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

    // 0x1403f730d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e05b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e05c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e1e65d: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e1e66c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x11;
    *(uint8_t*)0x7fff001fed66 = 0x9e;
    *(uint8_t*)0x7fff001fed65 = 0x93;
    *(uint8_t*)0x7fff001fed64 = 0x3c;
    *(uint8_t*)0x7fff001fed63 = 0x12;
    *(uint8_t*)0x7fff001fed62 = 0x32;
    *(uint8_t*)0x7fff001fed61 = 0xc1;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x140e1e678: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t262;
    *(uint8_t*)0x7fff001fee1e = t263;
    *(uint8_t*)0x7fff001fee1d = t264;
    *(uint8_t*)0x7fff001fee1c = t265;
    *(uint8_t*)0x7fff001fee1b = t266;
    *(uint8_t*)0x7fff001fee1a = t267;
    *(uint8_t*)0x7fff001fee19 = t268;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x140e1e681: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t269;
    *(uint8_t*)0x7fff001fedce = t270;
    *(uint8_t*)0x7fff001fedcd = t271;
    *(uint8_t*)0x7fff001fedcc = t272;
    *(uint8_t*)0x7fff001fedcb = t273;
    *(uint8_t*)0x7fff001fedca = t274;
    *(uint8_t*)0x7fff001fedc9 = t275;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x140e1e6ae: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5d023e587a7e78d9;

    // 0x140e1e6b8: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2861;

    // 0x140e1e6cb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5d023e587a7e78da;

    // 0x140e1e713: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x140e1e71f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t276;
    *(uint8_t*)0x7fff001fee0e = t277;
    *(uint8_t*)0x7fff001fee0d = t278;
    *(uint8_t*)0x7fff001fee0c = t279;
    *(uint8_t*)0x7fff001fee0b = t280;
    *(uint8_t*)0x7fff001fee0a = t281;
    *(uint8_t*)0x7fff001fee09 = t282;
    *(uint64_t*)0x7fff001fee08 = v2975;

    // 0x140e1e72b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t283;
    *(uint8_t*)0x7fff001fedfe = t284;
    *(uint8_t*)0x7fff001fedfd = t285;
    *(uint8_t*)0x7fff001fedfc = t286;
    *(uint8_t*)0x7fff001fedfb = t287;
    *(uint8_t*)0x7fff001fedfa = t288;
    *(uint8_t*)0x7fff001fedf9 = t289;
    *(uint64_t*)0x7fff001fedf8 = v2988;

    // 0x140e1e737: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3001;

    // 0x140e1e746: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t290;
    *(uint8_t*)0x7fff001fedc6 = t291;
    *(uint8_t*)0x7fff001fedc5 = t292;
    *(uint8_t*)0x7fff001fedc4 = t293;
    *(uint8_t*)0x7fff001fedc3 = t294;
    *(uint8_t*)0x7fff001fedc2 = t295;
    *(uint8_t*)0x7fff001fedc1 = t296;
    *(uint64_t*)0x7fff001fedc0 = v3014;

    // 0x140e1e752: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3027;

    // 0x140e1e75e: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t297;
    *(uint8_t*)0x7fff001fecbe = t298;
    *(uint8_t*)0x7fff001fecbd = t299;
    *(uint8_t*)0x7fff001fecbc = t300;
    *(uint8_t*)0x7fff001fecbb = t301;
    *(uint8_t*)0x7fff001fecba = t302;
    *(uint8_t*)0x7fff001fecb9 = t303;
    *(uint64_t*)0x7fff001fecb8 = v3040;

    // 0x140e1e76d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t304;
    *(uint8_t*)0x7fff001fedb6 = t305;
    *(uint8_t*)0x7fff001fedb5 = t306;
    *(uint8_t*)0x7fff001fedb4 = t307;
    *(uint8_t*)0x7fff001fedb3 = t308;
    *(uint8_t*)0x7fff001fedb2 = t309;
    *(uint8_t*)0x7fff001fedb1 = t310;
    *(uint64_t*)0x7fff001fedb0 = v3053;

    // 0x140e1e779: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t311;
    *(uint8_t*)0x7fff001fecae = t312;
    *(uint8_t*)0x7fff001fecad = t313;
    *(uint8_t*)0x7fff001fecac = t314;
    *(uint8_t*)0x7fff001fecab = t315;
    *(uint8_t*)0x7fff001fecaa = t316;
    *(uint8_t*)0x7fff001feca9 = t317;
    *(uint64_t*)0x7fff001feca8 = v3066;

    // 0x140e1e788: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3079;

    // 0x140e1e797: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3092;

    // 0x140e1e7a6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t318;
    *(uint8_t*)0x7fff001fed6e = t319;
    *(uint8_t*)0x7fff001fed6d = t320;
    *(uint8_t*)0x7fff001fed6c = t321;
    *(uint8_t*)0x7fff001fed6b = t322;
    *(uint8_t*)0x7fff001fed6a = t323;
    *(uint8_t*)0x7fff001fed69 = t324;
    *(uint64_t*)0x7fff001fed68 = v3105;

    // 0x140e1e7b5: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3118;

    // 0x140e1e7c4: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3131;

    // 0x140e1e7d5: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001fec8f = 0x4c;
    *(uint8_t*)0x7fff001fec8e = 0xf;
    *(uint8_t*)0x7fff001fec8d = 0xf;
    *(uint8_t*)0x7fff001fec8c = 0x3d;
    *(uint8_t*)0x7fff001fec8b = 0x11;
    *(uint8_t*)0x7fff001fec8a = 0xa4;
    *(uint64_t*)0x7fff001fec88 = v2956;

    // 0x140e1e7f9: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2893;

    // 0x140e1e820: mov word ptr [r8 + rax], dx
    *(uint8_t*)0x7fff001fec89 = 0x97;
    *(uint16_t*)0x7fff001fec88 = 0x9776;

    // 0x140e1e85c: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x76;

    // 0x140e1e889: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x20cea6c03212254d;

    // 0x140e1e89a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x20cea6c03212254e;

    // 0x140e1e972: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3567;

    // 0x140e1e983: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3423;

    // 0x140e1e9bb: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3663;

    // 0x140e1ea02: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x804952eda5fc437;

    // 0x140e1ea08: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3765;

    // 0x140e1ea30: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3782;

    // 0x140e1eacf: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0xca;
    *(uint8_t*)0x7fff001fecce = 0x36;
    *(uint8_t*)0x7fff001feccd = 0x28;
    *(uint8_t*)0x7fff001feccc = 0x6f;
    *(uint8_t*)0x7fff001feccb = 0x9;
    *(uint8_t*)0x7fff001fecca = 0xe3;
    *(uint8_t*)0x7fff001fecc9 = 0x3;
    *(uint64_t*)0x7fff001fecc8 = v3993;

    // 0x140e1eb2e: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3364;

    // 0x140e1eb35: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x2;
    *(uint8_t*)0x7fff001fecd9 = 0x36;
    *(uint64_t*)0x7fff001fecd8 = v4103;

    // 0x140e1ebe3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4124;

    // 0x140e1ec1a: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x35;
    *(uint8_t*)0x7fff001fecee = 0xca;
    *(uint8_t*)0x7fff001feced = 0x57;
    *(uint8_t*)0x7fff001fecec = 0x8f;
    *(uint8_t*)0x7fff001feceb = 0xf6;
    *(uint8_t*)0x7fff001fecea = 0x3c;
    *(uint8_t*)0x7fff001fece9 = 0xec;
    *(uint64_t*)0x7fff001fece8 = v4373;

    // 0x140e1ec24: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x5;
    *(uint8_t*)0x7fff001fecb6 = 0xd0;
    *(uint8_t*)0x7fff001fecb5 = 0x7e;
    *(uint8_t*)0x7fff001fecb4 = 0xb;
    *(uint8_t*)0x7fff001fecb3 = 0x22;
    *(uint8_t*)0x7fff001fecb2 = 0xa7;
    *(uint8_t*)0x7fff001fecb1 = 0x17;
    *(uint64_t*)0x7fff001fecb0 = v4388;

    // 0x140e1ec7b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2f87a19a483d96c0;

    // 0x140e1ecb1: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4553;

    // 0x140e1ed01: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4660;

    // 0x140e1ed49: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4747;

    // 0x140e1ed96: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1ed9d: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4858;

    // 0x140e1edcf: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4911;

    // 0x140e1eddd: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x9f;
    *(uint8_t*)0x7fff001fecf6 = 0xaa;
    *(uint8_t*)0x7fff001fecf5 = 0xa2;
    *(uint8_t*)0x7fff001fecf4 = 0x2f;
    *(uint8_t*)0x7fff001fecf3 = 0x23;
    *(uint8_t*)0x7fff001fecf2 = 0x60;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v4942;

    // 0x140e1eee8: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xe6;
    *(uint8_t*)0x7fff001fed3e = 0x5;
    *(uint8_t*)0x7fff001fed3d = 0x35;
    *(uint8_t*)0x7fff001fed3c = 0x94;
    *(uint8_t*)0x7fff001fed3b = 0x5d;
    *(uint8_t*)0x7fff001fed3a = 0x9a;
    *(uint8_t*)0x7fff001fed39 = 0x62;
    *(uint64_t*)0x7fff001fed38 = v4050;

    // 0x140e1eef2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5266;

    // 0x140e1ef41: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t325;
    *(uint8_t*)0x7fff001fecfe = t326;
    *(uint8_t*)0x7fff001fecfd = t327;
    *(uint8_t*)0x7fff001fecfc = t328;
    *(uint8_t*)0x7fff001fecfb = t329;
    *(uint8_t*)0x7fff001fecfa = t330;
    *(uint8_t*)0x7fff001fecf9 = t331;
    *(uint64_t*)0x7fff001fecf8 = v5365;

    // 0x140e1ef5e: and edx, r14d
    *(bytes<0>*)<sym> = t332;

    // 0x140e1ef61: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t333;
    *(uint8_t*)0x7fff001fed9e = t334;
    *(uint8_t*)0x7fff001fed9d = t335;
    *(uint8_t*)0x7fff001fed9c = t336;
    *(uint8_t*)0x7fff001fed9b = t337;
    *(uint8_t*)0x7fff001fed9a = t338;
    *(uint8_t*)0x7fff001fed99 = t339;
    *(uint64_t*)0x7fff001fed98 = v5412;

    // 0x140e1ef6f: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5432;

    // 0x140e1efa3: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0xc7;
    *(uint8_t*)0x7fff001fed06 = 0xc8;
    *(uint8_t*)0x7fff001fed05 = 0x20;
    *(uint8_t*)0x7fff001fed04 = 0x55;
    *(uint8_t*)0x7fff001fed03 = 0x24;
    *(uint8_t*)0x7fff001fed02 = 0xb7;
    *(uint8_t*)0x7fff001fed01 = 0x57;
    *(uint64_t*)0x7fff001fed00 = v5501;

    // 0x140e1efcf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
    *(uint64_t*)0x7fff001fee20 = v5563;

    // 0x140e1f04b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5715;

    // 0x140e1f066: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x65a13d75302c59b1;

    // 0x140e1f06d: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5756;

    // 0x140e1f0ad: cmp r14, rax
    *(bytes<0>*)<sym> = 0x13f40b9ad22ed0d6;

    // 0x140e1f0b4: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e1f0fc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd28697a554f3e2d9;

    // 0x140e1f105: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x140e1f13a: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x89;
    *(uint8_t*)0x7fff001fed16 = 0x6e;
    *(uint8_t*)0x7fff001fed15 = 0xb5;
    *(uint8_t*)0x7fff001fed14 = 0x9e;
    *(uint8_t*)0x7fff001fed13 = 0x5c;
    *(uint8_t*)0x7fff001fed12 = 0x58;
    *(uint8_t*)0x7fff001fed11 = 0x95;
    *(uint64_t*)0x7fff001fed10 = v5996;

    // 0x140e1f184: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6110;

    // 0x140e1f192: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t347;
    *(uint8_t*)0x7fff001fed36 = t348;
    *(uint8_t*)0x7fff001fed35 = t349;
    *(uint8_t*)0x7fff001fed34 = t350;
    *(uint8_t*)0x7fff001fed33 = t351;
    *(uint8_t*)0x7fff001fed32 = t352;
    *(uint8_t*)0x7fff001fed31 = t353;
    *(uint64_t*)0x7fff001fed30 = v6132;

    // 0x140e1f1d5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6181;

    // 0x140e1f1f2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t354;
    *(uint8_t*)0x7fff001fee1e = t355;
    *(uint8_t*)0x7fff001fee1d = t356;
    *(uint8_t*)0x7fff001fee1c = t357;
    *(uint8_t*)0x7fff001fee1b = t358;
    *(uint8_t*)0x7fff001fee1a = t359;
    *(uint8_t*)0x7fff001fee19 = t360;
    *(uint64_t*)0x7fff001fee18 = v6206;

    // 0x140e1f214: lea r10d, [rcx + r8]
    *(bytes<0>*)<sym> = t361;

    // 0x140e1f240: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t362;
    *(uint8_t*)0x7fff001fed4e = t363;
    *(uint8_t*)0x7fff001fed4d = t364;
    *(uint8_t*)0x7fff001fed4c = t365;
    *(uint8_t*)0x7fff001fed4b = t366;
    *(uint8_t*)0x7fff001fed4a = t367;
    *(uint8_t*)0x7fff001fed49 = t368;
    *(uint64_t*)0x7fff001fed48 = v6302;

    // 0x140e1f255: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t369;
    *(uint8_t*)0x7fff001fed56 = t370;
    *(uint8_t*)0x7fff001fed55 = t371;
    *(uint8_t*)0x7fff001fed54 = t372;
    *(uint8_t*)0x7fff001fed53 = t373;
    *(uint8_t*)0x7fff001fed52 = t374;
    *(uint8_t*)0x7fff001fed51 = t375;
    *(uint64_t*)0x7fff001fed50 = v6323;

    // 0x140e1f261: mov edx, r8d
    *(bytes<0>*)<sym> = t361;

    // 0x140e1f264: and edx, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x140e1f266: and edi, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x140e1f268: and r10d, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x140e1f272: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6372;

    // 0x140e1f27d: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t378;

    // 0x140e1f281: and r13d, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x140e1f287: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1f28f: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1f29b: and r15d, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x140e1f2a3: and ecx, esi
    *(bytes<0>*)<sym> = t381;

    // 0x140e1f2ce: cmp r13d, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x140e1f2de: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1f2eb: or r13d, eax
    *(bytes<0>*)<sym> = t383;

    // 0x140e1f2f0: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1f2fe: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1f30f: add edi, esi
    *(bytes<0>*)<sym> = t384;

    // 0x140e1f311: add edi, r13d
    *(bytes<0>*)<sym> = t385;

    // 0x140e1f390: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t386;
    *(uint8_t*)0x7fff001fee1e = t387;
    *(uint8_t*)0x7fff001fee1d = t388;
    *(uint8_t*)0x7fff001fee1c = t389;
    *(uint8_t*)0x7fff001fee1b = t390;
    *(uint8_t*)0x7fff001fee1a = t391;
    *(uint8_t*)0x7fff001fee19 = t392;
    *(uint64_t*)0x7fff001fee18 = v6862;

    // 0x140e1f41f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t393;
    *(uint8_t*)0x7fff001fedce = t394;
    *(uint8_t*)0x7fff001fedcd = t395;
    *(uint8_t*)0x7fff001fedcc = t396;
    *(uint8_t*)0x7fff001fedcb = t397;
    *(uint8_t*)0x7fff001fedca = t398;
    *(uint8_t*)0x7fff001fedc9 = t399;
    *(uint64_t*)0x7fff001fedc8 = v7016;

    // 0x140e1f449: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t400;
    *(uint8_t*)0x7fff001fee0e = t401;
    *(uint8_t*)0x7fff001fee0d = t402;
    *(uint8_t*)0x7fff001fee0c = t403;
    *(uint8_t*)0x7fff001fee0b = t404;
    *(uint8_t*)0x7fff001fee0a = t405;
    *(uint8_t*)0x7fff001fee09 = t406;
    *(uint64_t*)0x7fff001fee08 = v7065;

    // 0x140e1f4bc: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t407;
    *(uint8_t*)0x7fff001fedfe = t408;
    *(uint8_t*)0x7fff001fedfd = t409;
    *(uint8_t*)0x7fff001fedfc = t410;
    *(uint8_t*)0x7fff001fedfb = t411;
    *(uint8_t*)0x7fff001fedfa = t412;
    *(uint8_t*)0x7fff001fedf9 = t413;
    *(uint64_t*)0x7fff001fedf8 = v7196;

    // 0x140e1f4e0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t414;
    *(uint8_t*)0x7fff001fedc6 = t415;
    *(uint8_t*)0x7fff001fedc5 = t416;
    *(uint8_t*)0x7fff001fedc4 = t417;
    *(uint8_t*)0x7fff001fedc3 = t418;
    *(uint8_t*)0x7fff001fedc2 = t419;
    *(uint8_t*)0x7fff001fedc1 = t420;
    *(uint64_t*)0x7fff001fedc0 = v7231;

    // 0x140e1f60d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t421;
    *(uint8_t*)0x7fff001fee16 = t422;
    *(uint8_t*)0x7fff001fee15 = t423;
    *(uint8_t*)0x7fff001fee14 = t424;
    *(uint8_t*)0x7fff001fee13 = t425;
    *(uint8_t*)0x7fff001fee12 = t426;
    *(uint8_t*)0x7fff001fee11 = t427;
    *(uint64_t*)0x7fff001fee10 = v7523;

    // 0x140e1f631: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t428;
    *(uint8_t*)0x7fff001fedb6 = t429;
    *(uint8_t*)0x7fff001fedb5 = t430;
    *(uint8_t*)0x7fff001fedb4 = t431;
    *(uint8_t*)0x7fff001fedb3 = t432;
    *(uint8_t*)0x7fff001fedb2 = t433;
    *(uint8_t*)0x7fff001fedb1 = t434;
    *(uint64_t*)0x7fff001fedb0 = v7558;

    // 0x140e1f645: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7586;

    // 0x140e1f67e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7650;

    // 0x140e1f6c8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7721;

    // 0x140e1f6d2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7745;

    // 0x140e1f74e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t435;
    *(uint8_t*)0x7fff001fedd6 = t436;
    *(uint8_t*)0x7fff001fedd5 = t437;
    *(uint8_t*)0x7fff001fedd4 = t438;
    *(uint8_t*)0x7fff001fedd3 = t439;
    *(uint8_t*)0x7fff001fedd2 = t440;
    *(uint8_t*)0x7fff001fedd1 = t441;
    *(uint64_t*)0x7fff001fedd0 = v7852;

    // 0x140e1f7a3: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1f7a9: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x2471cf6;

    // 0x140e1f7c6: mov qword ptr [r15 + rax], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v8009;

    // 0x140e1f7f7: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1f806: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1f810: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x2a12276;

    // 0x140e1f821: mov qword ptr [rbx], r11
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v8174;

    // 0x140e1f828: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v8189;

    // 0x140e1f830: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v8202;

    // 0x140e1f838: mov qword ptr [rbx + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t463;
    *(uint8_t*)0x7fff001fee96 = t464;
    *(uint8_t*)0x7fff001fee95 = t465;
    *(uint8_t*)0x7fff001fee94 = t466;
    *(uint8_t*)0x7fff001fee93 = t467;
    *(uint8_t*)0x7fff001fee92 = t468;
    *(uint8_t*)0x7fff001fee91 = t469;
    *(uint64_t*)0x7fff001fee90 = v8215;

    // 0x140e1f840: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
    *(uint64_t*)0x7fff001feec8 = v8228;

    // 0x140e1f84b: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t477;
    *(uint8_t*)0x7fff001fef2e = t478;
    *(uint8_t*)0x7fff001fef2d = t479;
    *(uint8_t*)0x7fff001fef2c = t480;
    *(uint8_t*)0x7fff001fef2b = t481;
    *(uint8_t*)0x7fff001fef2a = t482;
    *(uint8_t*)0x7fff001fef29 = t483;
    *(uint64_t*)0x7fff001fef28 = v8241;

    // 0x140e1f856: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8254;

    // 0x140e1f861: mov qword ptr [rbx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t484;
    *(uint8_t*)0x7fff001fef3e = t485;
    *(uint8_t*)0x7fff001fef3d = t486;
    *(uint8_t*)0x7fff001fef3c = t487;
    *(uint8_t*)0x7fff001fef3b = t488;
    *(uint8_t*)0x7fff001fef3a = t489;
    *(uint8_t*)0x7fff001fef39 = t490;
    *(uint64_t*)0x7fff001fef38 = v8267;

    // 0x140e1f86c: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t491;
    *(uint8_t*)0x7fff001fef46 = t492;
    *(uint8_t*)0x7fff001fef45 = t493;
    *(uint8_t*)0x7fff001fef44 = t494;
    *(uint8_t*)0x7fff001fef43 = t495;
    *(uint8_t*)0x7fff001fef42 = t496;
    *(uint8_t*)0x7fff001fef41 = t497;
    *(uint64_t*)0x7fff001fef40 = v8280;

    // 0x140e1f873: mov qword ptr [rbx + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7633;

    // 0x140e1f881: mov qword ptr [rbx + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8304;

    // 0x140e1f890: mov qword ptr [rbx + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8325;

    // 0x140e1f92a: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
    *(uint64_t*)0x7fff001fefb0 = v8456;

    // 0x140e1f950: mov qword ptr [rbx + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8543;

    // 0x140e1f957: mov qword ptr [rbx + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8530;

    // 0x140e1fa20: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t505;
    *(uint8_t*)0x7fff001fefde = t506;
    *(uint8_t*)0x7fff001fefdd = t507;
    *(uint8_t*)0x7fff001fefdc = t508;
    *(uint8_t*)0x7fff001fefdb = t509;
    *(uint8_t*)0x7fff001fefda = t510;
    *(uint8_t*)0x7fff001fefd9 = t511;
    *(uint64_t*)0x7fff001fefd8 = v8763;

    // 0x140e1fa3b: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x84;
    *(uint8_t*)0x7fff001fefe6 = 0xa5;
    *(uint8_t*)0x7fff001fefe5 = 0x3a;
    *(uint8_t*)0x7fff001fefe4 = 0x93;
    *(uint8_t*)0x7fff001fefe3 = 0x55;
    *(uint8_t*)0x7fff001fefe2 = 0x18;
    *(uint8_t*)0x7fff001fefe1 = 0x7c;
    *(uint64_t*)0x7fff001fefe0 = v8792;

    // 0x1403f5a9c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x1403f5aa1;

    // 0x1403f5aa9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x1403f5aad;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t512;
    *(uint8_t*)0x7fff001feff6 = t513;
    *(uint8_t*)0x7fff001feff5 = t514;
    *(uint8_t*)0x7fff001feff4 = t515;
    *(uint8_t*)0x7fff001feff3 = t516;
    *(uint8_t*)0x7fff001feff2 = t517;
    *(uint8_t*)0x7fff001feff1 = t518;
    *(uint64_t*)0x7fff001feff0 = v9069;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = t519;
    *(uint8_t*)0x7fff001fefee = t520;
    *(uint8_t*)0x7fff001fefed = t521;
    *(uint8_t*)0x7fff001fefec = t522;
    *(uint8_t*)0x7fff001fefeb = t523;
    *(uint8_t*)0x7fff001fefea = t524;
    *(uint8_t*)0x7fff001fefe9 = t525;
    *(uint64_t*)0x7fff001fefe8 = v9099;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0x30a3af2df68f3a40: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t526;
    *(uint8_t*)0xc08a779620594ff8 = t526;

    // 0x30a3af2df68f3a42: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t527;
    *(uint8_t*)0xc08a779620594ff8 = t527;

    // 0x30a3af2df68f3a44: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t528;
    *(uint8_t*)0xc08a779620594ff8 = t528;

    // 0x30a3af2df68f3a46: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t529;
    *(uint8_t*)0xc08a779620594ff8 = t529;

    // 0x30a3af2df68f3a48: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t530;
    *(uint8_t*)0xc08a779620594ff8 = t530;

    // 0x30a3af2df68f3a4a: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t531;
    *(uint8_t*)0xc08a779620594ff8 = t531;

    // 0x30a3af2df68f3a4c: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t532;
    *(uint8_t*)0xc08a779620594ff8 = t532;

    // 0x30a3af2df68f3a4e: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t533;
    *(uint8_t*)0xc08a779620594ff8 = t533;

    // 0x30a3af2df68f3a50: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t534;
    *(uint8_t*)0xc08a779620594ff8 = t534;

    // 0x30a3af2df68f3a52: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t535;
    *(uint8_t*)0xc08a779620594ff8 = t535;

    // 0x30a3af2df68f3a54: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t536;
    *(uint8_t*)0xc08a779620594ff8 = t536;

    // 0x30a3af2df68f3a56: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t537;
    *(uint8_t*)0xc08a779620594ff8 = t537;

    // 0x30a3af2df68f3a58: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t538;
    *(uint8_t*)0xc08a779620594ff8 = t538;

    // 0x30a3af2df68f3a5a: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t539;
    *(uint8_t*)0xc08a779620594ff8 = t539;

    // 0x30a3af2df68f3a5c: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t540;
    *(uint8_t*)0xc08a779620594ff8 = t540;

    // 0x30a3af2df68f3a5e: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t541;
    *(uint8_t*)0xc08a779620594ff8 = t541;

    // 0x30a3af2df68f3a60: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t542;
    *(uint8_t*)0xc08a779620594ff8 = t542;

    // 0x30a3af2df68f3a62: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t543;
    *(uint8_t*)0xc08a779620594ff8 = t543;

    // 0x30a3af2df68f3a64: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t544;
    *(uint8_t*)0xc08a779620594ff8 = t544;

    // 0x30a3af2df68f3a66: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t545;
    *(uint8_t*)0xc08a779620594ff8 = t545;

    // 0x30a3af2df68f3a68: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t546;
    *(uint8_t*)0xc08a779620594ff8 = t546;

    // 0x30a3af2df68f3a6a: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t547;
    *(uint8_t*)0xc08a779620594ff8 = t547;

    // 0x30a3af2df68f3a6c: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t548;
    *(uint8_t*)0xc08a779620594ff8 = t548;

    // 0x30a3af2df68f3a6e: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t549;
    *(uint8_t*)0xc08a779620594ff8 = t549;

    // 0x30a3af2df68f3a70: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t550;
    *(uint8_t*)0xc08a779620594ff8 = t550;

    // 0x30a3af2df68f3a72: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t551;
    *(uint8_t*)0xc08a779620594ff8 = t551;

    // 0x30a3af2df68f3a74: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t552;
    *(uint8_t*)0xc08a779620594ff8 = t552;

    // 0x30a3af2df68f3a76: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t553;
    *(uint8_t*)0xc08a779620594ff8 = t553;

    // 0x30a3af2df68f3a78: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t554;
    *(uint8_t*)0xc08a779620594ff8 = t554;

    // 0x30a3af2df68f3a7a: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t555;
    *(uint8_t*)0xc08a779620594ff8 = t555;

    // 0x30a3af2df68f3a7c: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t556;
    *(uint8_t*)0xc08a779620594ff8 = t556;

    // 0x30a3af2df68f3a7e: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t557;
    *(uint8_t*)0xc08a779620594ff8 = t557;

    // 0x30a3af2df68f3a80: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t558;
    *(uint8_t*)0xc08a779620594ff8 = t558;

    // 0x30a3af2df68f3a82: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t559;
    *(uint8_t*)0xc08a779620594ff8 = t559;

    // 0x30a3af2df68f3a84: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t560;
    *(uint8_t*)0xc08a779620594ff8 = t560;

    // 0x30a3af2df68f3a86: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t561;
    *(uint8_t*)0xc08a779620594ff8 = t561;

    // 0x30a3af2df68f3a88: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t562;
    *(uint8_t*)0xc08a779620594ff8 = t562;

    // 0x30a3af2df68f3a8a: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t563;
    *(uint8_t*)0xc08a779620594ff8 = t563;

    // 0x30a3af2df68f3a8c: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t564;
    *(uint8_t*)0xc08a779620594ff8 = t564;

    // 0x30a3af2df68f3a8e: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t565;
    *(uint8_t*)0xc08a779620594ff8 = t565;

    // 0x30a3af2df68f3a90: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t566;
    *(uint8_t*)0xc08a779620594ff8 = t566;

    // 0x30a3af2df68f3a92: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t567;
    *(uint8_t*)0xc08a779620594ff8 = t567;

    // 0x30a3af2df68f3a94: add byte ptr [rax], al
    *(uint8_t*)0xc08a779620594ff8 = t568;
    *(uint8_t*)0xc08a779620594ff8 = t568;
```
