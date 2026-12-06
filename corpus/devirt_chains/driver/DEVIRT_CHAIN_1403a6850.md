# Devirtualized pseudocode — chain driver_1403a6850

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a6850` |
| seed | `0x504a225f98213dab` |
| insns_emulated | `3079` |
| expected_insns | `928` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2989181089e88fda` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 865 |
| raw mem_writes | 5390 |
| stmts after lifting | 2161 |
| constant-only writes before fold | 1218 |
| constant-only writes after fold  | 1218 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 614 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 6.69 |

## Final register state (meta.final_regs)

```
   rax = 0x2989181089e87f88
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2989181089e88fdc
```

## CSE common sub-expressions

```
    t1 = (v2907 ^ v2905)
    t2 = (v2911 * v2905)
    t3 = (v2922 >> 0x3c)
    t4 = (v2931 >> 0x20)
    t5 = (v2933 >> (zext<64>(extract<7:0>(v2924)) & 0x3f))
    t6 = (v2940 ^ v2918)
    t7 = (v2947 * v2905)
    t8 = (v2962 ^ v2960)
    t9 = (v2964 * v2960)
   t10 = (v2975 >> 0x3c)
   t11 = (v2984 >> 0x20)
   t12 = (v2986 >> (zext<64>(extract<7:0>(v2977)) & 0x3f))
   t13 = (v2993 ^ v2971)
   t14 = (v3000 * v2960)
   t15 = (v3007 ^ v2958)
   t16 = (v3022 ^ v3020)
   t17 = (v3037 * v3020)
   t18 = (v3048 >> 0x3c)
   t19 = (v3057 >> 0x20)
   t20 = (v3059 >> (zext<64>(extract<7:0>(v3050)) & 0x3f))
   t21 = (v3073 ^ v3011)
   t22 = (v3066 ^ v3044)
   t23 = (v3082 * v3020)
   t24 = (v3089 ^ v3018)
   t25 = (v3111 ^ v3093)
   t26 = (v3113 | v3075)
   t27 = concat(0x0, ((v3156 == 1) ? 0x1 : 0x0))
   t28 = (v3162 ^ v3160)
   t29 = (v3164 * v3160)
   t30 = (v3175 >> 0x3c)
   t31 = (v3184 >> 0x20)
   t32 = (v3186 >> (zext<64>(extract<7:0>(v3177)) & 0x3f))
   t33 = (v3193 ^ v3171)
   t34 = (v3200 * v3160)
   t35 = (v3207 ^ v3018)
   t36 = concat(0x0, ((v3226 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3232)
   t38 = (v3251 * v3233)
   t39 = (v3253 + v2390)
   t40 = (v3443 & v3404)
   t41 = (0x8 + v3289)
   t42 = (v3452 & v3404)
   t43 = (v3289 >> 0x25)
   t44 = zext<?>(v3490)
   t45 = (v3491 << 0x25)
   t46 = (v3499 | v3454)
   t47 = (v3513 - v3506)
   t48 = (v3683 - v3640)
   t49 = (v3693 + v3658)
   t50 = (v4496 - v4498)
   t51 = (v4599 ^ v4597)
   t52 = (v4601 * v4597)
   t53 = (v4612 >> 0x3c)
   t54 = (v4621 >> 0x20)
   t55 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
   t56 = (v4630 ^ v4608)
   t57 = (v4637 * v4597)
   t58 = (v4644 ^ v3018)
   t59 = (v4655 + v4648)
   t60 = (v4657 * v3233)
   t61 = (v4878 - v4854)
   t62 = (v5092 - v5084)
   t63 = (v5102 + v5094)
   t64 = (v5394 - v5158)
   t65 = (v5499 - v5158)
   t66 = (v5522 + v5514)
   t67 = (v5534 ^ v5532)
   t68 = (v5536 * v5532)
   t69 = (v5547 >> 0x3c)
   t70 = (v5556 >> 0x20)
   t71 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
   t72 = (v5574 ^ v5572)
   t73 = (v5578 * v5572)
   t74 = (v5589 >> 0x3c)
   t75 = (v5598 >> 0x20)
   t76 = (v5600 >> (zext<64>(extract<7:0>(v5591)) & 0x3f))
   t77 = (v5565 ^ v5543)
   t78 = (v5614 * v5532)
   t79 = (v5607 ^ v5585)
   t80 = (v5625 * v5572)
   t81 = (v5632 ^ v5621)
   t82 = (v5643 ^ v5636)
   t83 = (v5654 ^ v5652)
   t84 = (v5656 * v5652)
   t85 = (v5667 >> 0x3c)
   t86 = (v5676 >> 0x20)
   t87 = (v5678 >> (zext<64>(extract<7:0>(v5669)) & 0x3f))
   t88 = (v5685 ^ v5663)
   t89 = (v5692 * v5652)
   t90 = (v5699 ^ v5621)
   t91 = (v5710 ^ v5703)
   t92 = (v5770 - v5762)
   t93 = (v5712 | v5645)
   t94 = concat(extract<63:8>(v5645), ((v5804 == 1) ? 0x1 : 0x0))
   t95 = concat(extract<63:8>(v5645), 0x0)
   t96 = (v5817 ^ v5815)
   t97 = (v5819 * v5815)
   t98 = (v5830 >> 0x3c)
   t99 = (v5839 >> 0x20)
  t100 = (v5841 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
  t101 = (v5848 ^ v5826)
  t102 = (v5855 * v5815)
  t103 = (v5862 ^ v5621)
  t104 = concat(0x0, ((v5881 == 1) ? 0x1 : 0x0))
  t105 = (v6079 ^ v6096)
  t106 = (v6098 * v6096)
  t107 = (v6109 >> 0x3c)
  t108 = (v6118 >> 0x20)
  t109 = (v6120 >> (zext<64>(extract<7:0>(v6111)) & 0x3f))
  t110 = (v6127 ^ v6105)
  t111 = (v6134 * v6096)
  t112 = (v6141 ^ v5621)
  t113 = (v6152 - v5158)
  t114 = (v6186 + v6178)
  t115 = (v5762 + v3276)
  t116 = (v6204 + v6216)
  t117 = (v6245 * v6247)
  t118 = (v6247 - v6253)
  t119 = (v6284 + v6265)
  t120 = (v6286 * v6305)
  t121 = (v6322 * v6305)
  t122 = (v6341 * v6255)
  t123 = (v6253 + v6348)
  t124 = -(v6352)
  t125 = (v6255 - v6376)
  t126 = (v6392 + v6324)
  t127 = (v6414 + v6406)
  t128 = (v6416 + 0x34565)
  t129 = (v6457 + v6449)
  t130 = (v6490 + v6482)
  t131 = (v6249 - v6352)
  t132 = (v6610 * v6612)
  t133 = (v6612 - v6618)
  t134 = (v6620 + v6628)
  t135 = (v6654 * v6630)
  t136 = (v6614 - v6656)
  t137 = (v6660 - v6618)
  t138 = (v6668 + v6628)
  t139 = (v6688 - v6656)
  t140 = (v6656 + v6618)
  t141 = (v6720 + v6712)
  t142 = (v6647 * v6894)
  t143 = (v6900 + v6896)
  t144 = (v6902 - v6896)
  t145 = (v6894 - v6896)
  t146 = (v6981 - v6989)
  t147 = (v7003 * v3380)
  t148 = (v7005 + v6979)
  t149 = (v7009 - v6989)
  t150 = (v7091 - v7025)
  t151 = (v7175 + v7167)
  t152 = (v7209 * v7189)
  t153 = (v7265 + v7025)
  t154 = (v7311 + v7309)
  t155 = (v7360 + v7352)
  t156 = (v7440 + v7432)
  t157 = (v7502 + v7494)
  t158 = (v7504 + v6226)
  t159 = extract<63:56>(v2048)
  t160 = extract<55:48>(v2048)
  t161 = extract<47:40>(v2048)
  t162 = extract<39:32>(v2048)
  t163 = extract<31:24>(v2048)
  t164 = extract<23:16>(v2048)
  t165 = extract<15:8>(v2048)
  t166 = extract<63:56>(v2050)
  t167 = extract<55:48>(v2050)
  t168 = extract<47:40>(v2050)
  t169 = extract<39:32>(v2050)
  t170 = extract<31:24>(v2050)
  t171 = extract<23:16>(v2050)
  t172 = extract<15:8>(v2050)
  t173 = extract<63:56>(v2054)
  t174 = extract<55:48>(v2054)
  t175 = extract<47:40>(v2054)
  t176 = extract<39:32>(v2054)
  t177 = extract<31:24>(v2054)
  t178 = extract<23:16>(v2054)
  t179 = extract<15:8>(v2054)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2053)
  t202 = extract<55:48>(v2053)
  t203 = extract<47:40>(v2053)
  t204 = extract<39:32>(v2053)
  t205 = extract<31:24>(v2053)
  t206 = extract<23:16>(v2053)
  t207 = extract<15:8>(v2053)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v2403)
  t223 = extract<55:48>(v2403)
  t224 = extract<47:40>(v2403)
  t225 = extract<39:32>(v2403)
  t226 = extract<31:24>(v2403)
  t227 = extract<23:16>(v2403)
  t228 = extract<15:8>(v2403)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v2909)
  t244 = extract<55:48>(v2909)
  t245 = extract<47:40>(v2909)
  t246 = extract<39:32>(v2909)
  t247 = extract<31:24>(v2909)
  t248 = extract<23:16>(v2909)
  t249 = extract<15:8>(v2909)
  t250 = extract<63:56>(v3018)
  t251 = extract<55:48>(v3018)
  t252 = extract<47:40>(v3018)
  t253 = extract<39:32>(v3018)
  t254 = extract<31:24>(v3018)
  t255 = extract<23:16>(v3018)
  t256 = extract<15:8>(v3018)
  t257 = (v3211 - v3218)
  t258 = (extract<31:0>(v3230) & extract<31:0>(v3158))
  t259 = extract<63:56>(v3233)
  t260 = extract<55:48>(v3233)
  t261 = extract<47:40>(v3233)
  t262 = extract<39:32>(v3233)
  t263 = extract<31:24>(v3232)
  t264 = extract<23:16>(v3232)
  t265 = extract<15:8>(v3232)
  t266 = extract<63:56>(v3257)
  t267 = extract<55:48>(v3257)
  t268 = extract<47:40>(v3257)
  t269 = extract<39:32>(v3257)
  t270 = extract<31:24>(v3257)
  t271 = extract<23:16>(v3257)
  t272 = extract<15:8>(v3257)
  t273 = extract<63:56>(v3289)
  t274 = extract<55:48>(v3289)
  t275 = extract<47:40>(v3289)
  t276 = extract<39:32>(v3289)
  t277 = extract<31:24>(v3289)
  t278 = extract<23:16>(v3289)
  t279 = extract<15:8>(v3289)
  t280 = extract<63:56>(v3302)
  t281 = extract<55:48>(v3302)
  t282 = extract<47:40>(v3302)
  t283 = extract<39:32>(v3302)
  t284 = extract<31:24>(v3302)
  t285 = extract<23:16>(v3302)
  t286 = extract<15:8>(v3302)
  t287 = extract<63:56>(v3328)
  t288 = extract<55:48>(v3328)
  t289 = extract<47:40>(v3328)
  t290 = extract<39:32>(v3328)
  t291 = extract<31:24>(v3328)
  t292 = extract<23:16>(v3328)
  t293 = extract<15:8>(v3328)
  t294 = extract<63:56>(v3354)
  t295 = extract<55:48>(v3354)
  t296 = extract<47:40>(v3354)
  t297 = extract<39:32>(v3354)
  t298 = extract<31:24>(v3354)
  t299 = extract<23:16>(v3354)
  t300 = extract<15:8>(v3354)
  t301 = extract<63:56>(v3367)
  t302 = extract<55:48>(v3367)
  t303 = extract<47:40>(v3367)
  t304 = extract<39:32>(v3367)
  t305 = extract<31:24>(v3367)
  t306 = extract<23:16>(v3367)
  t307 = extract<15:8>(v3367)
  t308 = (v3454 - v3445)
  t309 = (extract<31:0>(v3475) + zext<?>(v3484))
  t310 = extract<63:56>(v3523)
  t311 = extract<55:48>(v3523)
  t312 = extract<47:40>(v3523)
  t313 = extract<39:32>(v3523)
  t314 = extract<31:24>(v3523)
  t315 = extract<23:16>(v3523)
  t316 = extract<15:8>(v3523)
  t317 = extract<63:56>(v3380)
  t318 = extract<55:48>(v3380)
  t319 = extract<47:40>(v3380)
  t320 = extract<39:32>(v3380)
  t321 = extract<31:24>(v3380)
  t322 = extract<23:16>(v3380)
  t323 = extract<15:8>(v3380)
  t324 = (v5866 - v5873)
  t325 = extract<63:56>(v6081)
  t326 = extract<55:48>(v6081)
  t327 = extract<47:40>(v6081)
  t328 = extract<39:32>(v6081)
  t329 = extract<31:24>(v6081)
  t330 = extract<23:16>(v6081)
  t331 = extract<15:8>(v6081)
  t332 = extract<63:56>(v6226)
  t333 = extract<55:48>(v6226)
  t334 = extract<47:40>(v6226)
  t335 = extract<39:32>(v6226)
  t336 = extract<31:24>(v6226)
  t337 = extract<23:16>(v6226)
  t338 = extract<15:8>(v6226)
  t339 = extract<63:56>(v6286)
  t340 = extract<55:48>(v6286)
  t341 = extract<47:40>(v6286)
  t342 = extract<39:32>(v6286)
  t343 = extract<31:24>(v6286)
  t344 = extract<23:16>(v6286)
  t345 = extract<15:8>(v6286)
  t346 = extract<63:56>(v6307)
  t347 = extract<55:48>(v6307)
  t348 = extract<47:40>(v6307)
  t349 = extract<39:32>(v6307)
  t350 = extract<31:24>(v6307)
  t351 = extract<23:16>(v6307)
  t352 = extract<15:8>(v6307)
  t353 = extract<63:56>(v6586)
  t354 = extract<55:48>(v6586)
  t355 = extract<47:40>(v6586)
  t356 = extract<39:32>(v6586)
  t357 = extract<31:24>(v6586)
  t358 = extract<23:16>(v6586)
  t359 = extract<15:8>(v6586)
  t360 = extract<63:56>(v6576)
  t361 = extract<55:48>(v6576)
  t362 = extract<47:40>(v6576)
  t363 = extract<39:32>(v6576)
  t364 = extract<31:24>(v6576)
  t365 = extract<23:16>(v6576)
  t366 = extract<15:8>(v6576)
  t367 = extract<63:56>(v6736)
  t368 = extract<55:48>(v6736)
  t369 = extract<47:40>(v6736)
  t370 = extract<39:32>(v6736)
  t371 = extract<31:24>(v6736)
  t372 = extract<23:16>(v6736)
  t373 = extract<15:8>(v6736)
  t374 = extract<63:56>(v6842)
  t375 = extract<55:48>(v6842)
  t376 = extract<47:40>(v6842)
  t377 = extract<39:32>(v6842)
  t378 = extract<31:24>(v6842)
  t379 = extract<23:16>(v6842)
  t380 = extract<15:8>(v6842)
  t381 = extract<63:56>(v6958)
  t382 = extract<55:48>(v6958)
  t383 = extract<47:40>(v6958)
  t384 = extract<39:32>(v6958)
  t385 = extract<31:24>(v6958)
  t386 = extract<23:16>(v6958)
  t387 = extract<15:8>(v6958)
  t388 = extract<63:56>(v7025)
  t389 = extract<55:48>(v7025)
  t390 = extract<47:40>(v7025)
  t391 = extract<39:32>(v7025)
  t392 = extract<31:24>(v7025)
  t393 = extract<23:16>(v7025)
  t394 = extract<15:8>(v7025)
  t395 = extract<63:56>(v7093)
  t396 = extract<55:48>(v7093)
  t397 = extract<47:40>(v7093)
  t398 = extract<39:32>(v7093)
  t399 = extract<31:24>(v7093)
  t400 = extract<23:16>(v7093)
  t401 = extract<15:8>(v7093)
  t402 = extract<63:56>(v7233)
  t403 = extract<55:48>(v7233)
  t404 = extract<47:40>(v7233)
  t405 = extract<39:32>(v7233)
  t406 = extract<31:24>(v7233)
  t407 = extract<23:16>(v7233)
  t408 = extract<15:8>(v7233)
  t409 = extract<63:56>(v7252)
  t410 = extract<55:48>(v7252)
  t411 = extract<47:40>(v7252)
  t412 = extract<39:32>(v7252)
  t413 = extract<31:24>(v7252)
  t414 = extract<23:16>(v7252)
  t415 = extract<15:8>(v7252)
  t416 = extract<63:56>(v7325)
  t417 = extract<55:48>(v7325)
  t418 = extract<47:40>(v7325)
  t419 = extract<39:32>(v7325)
  t420 = extract<31:24>(v7325)
  t421 = extract<23:16>(v7325)
  t422 = extract<15:8>(v7325)
  t423 = extract<7:0>(v7578)
  t424 = (0x2 * extract<7:0>(v7578))
  t425 = (0x3 * extract<7:0>(v7578))
  t426 = (0x4 * extract<7:0>(v7578))
  t427 = (0x5 * extract<7:0>(v7578))
  t428 = (0x6 * extract<7:0>(v7578))
  t429 = (0x7 * extract<7:0>(v7578))
  t430 = (0x8 * extract<7:0>(v7578))
  t431 = (0x9 * extract<7:0>(v7578))
  t432 = (0xa * extract<7:0>(v7578))
  t433 = (0xb * extract<7:0>(v7578))
  t434 = (0xc * extract<7:0>(v7578))
  t435 = (0xd * extract<7:0>(v7578))
  t436 = (0xe * extract<7:0>(v7578))
  t437 = (0xf * extract<7:0>(v7578))
  t438 = (0x10 * extract<7:0>(v7578))
  t439 = (0x11 * extract<7:0>(v7578))
  t440 = (0x12 * extract<7:0>(v7578))
  t441 = (0x13 * extract<7:0>(v7578))
  t442 = (0x14 * extract<7:0>(v7578))
  t443 = (0x15 * extract<7:0>(v7578))
  t444 = (0x16 * extract<7:0>(v7578))
  t445 = (0x17 * extract<7:0>(v7578))
  t446 = (0x18 * extract<7:0>(v7578))
  t447 = (0x19 * extract<7:0>(v7578))
  t448 = (0x1a * extract<7:0>(v7578))
  t449 = (0x1b * extract<7:0>(v7578))
  t450 = (0x1c * extract<7:0>(v7578))
  t451 = (0x1d * extract<7:0>(v7578))
  t452 = (0x1e * extract<7:0>(v7578))
  t453 = (0x1f * extract<7:0>(v7578))
  t454 = (0x20 * extract<7:0>(v7578))
  t455 = (0x21 * extract<7:0>(v7578))
  t456 = (0x22 * extract<7:0>(v7578))
  t457 = (0x23 * extract<7:0>(v7578))
  t458 = (0x24 * extract<7:0>(v7578))
  t459 = (0x25 * extract<7:0>(v7578))
  t460 = (0x26 * extract<7:0>(v7578))
  t461 = (0x27 * extract<7:0>(v7578))
  t462 = (0x28 * extract<7:0>(v7578))
  t463 = (0x29 * extract<7:0>(v7578))
  t464 = (0x2a * extract<7:0>(v7578))
  t465 = (0x2b * extract<7:0>(v7578))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14273383f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a97706: mov rbp, rsp
    rbp = v2770;

    // 0x142a97710: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142a97718: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142a97727: mov rax, rcx
    rax = v2796;

    // 0x142a9772a: mov r15, rcx
    r15 = v2796;

    // 0x142a9772d: sub rax, r10
    rax = v2798;

    // 0x142a9775b: mov r14, rdx
    r14 = v2857;

    // 0x142a97774: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x142a97793: mov rdi, r8
    rdi = v2891;

    // 0x142a97796: mov r9, r8
    r9 = v2891;

    // 0x142a97799: xor rdi, rsi
    rdi = t1;

    // 0x142a9779c: imul rdi, rsi
    rdi = t2;

    // 0x142a977a0: mov rcx, rdi
    rcx = v2918;

    // 0x142a977a3: shr rcx, 0x3c
    rcx = t3;

    // 0x142a977a7: mov r8, rdi
    r8 = v2918;

    // 0x142a977aa: shr r8, 0x20
    r8 = t4;

    // 0x142a977ae: shr r8, cl
    r8 = t5;

    // 0x142a977b1: xor r8, rdi
    r8 = t6;

    // 0x142a977b4: imul r8, rsi
    r8 = t7;

    // 0x142a977b8: mov r11, r8
    r11 = v2954;

    // 0x142a977c5: mov r8, r9
    r8 = v2909;

    // 0x142a977c8: xor r8, rdi
    r8 = t8;

    // 0x142a977cb: imul r8, rdi
    r8 = t9;

    // 0x142a977cf: mov rcx, r8
    rcx = v2971;

    // 0x142a977d2: shr rcx, 0x3c
    rcx = t10;

    // 0x142a977d6: mov rsi, r8
    rsi = v2971;

    // 0x142a977d9: shr rsi, 0x20
    rsi = t11;

    // 0x142a977dd: shr rsi, cl
    rsi = t12;

    // 0x142a977e0: xor rsi, r8
    rsi = t13;

    // 0x142a977e3: imul rsi, rdi
    rsi = t14;

    // 0x142a977e7: xor rsi, r11
    rsi = t15;

    // 0x142a977ea: mov r13, r11
    r13 = v2958;

    // 0x142a977f7: mov r8, r9
    r8 = v2909;

    // 0x142a977fa: mov r11, r9
    r11 = v2909;

    // 0x142a97801: xor r8, rdi
    r8 = t16;

    // 0x142a97804: imul r8, rdi
    r8 = t17;

    // 0x142a97808: mov rcx, r8
    rcx = v3044;

    // 0x142a9780b: shr rcx, 0x3c
    rcx = t18;

    // 0x142a9780f: mov r9, r8
    r9 = v3044;

    // 0x142a97812: shr r9, 0x20
    r9 = t19;

    // 0x142a97816: shr r9, cl
    r9 = t20;

    // 0x142a97823: xor rcx, rsi
    rcx = t21;

    // 0x142a97826: xor r9, r8
    r9 = t22;

    // 0x142a97829: imul r9, rdi
    r9 = t23;

    // 0x142a9782d: xor r9, r13
    r9 = t24;

    // 0x142a9783e: xor rdi, r9
    rdi = t25;

    // 0x142a9784b: imul rax, rdx
    rax = v2802;

    // 0x142a97851: or rdi, rcx
    rdi = t26;

    // 0x142a97854: sete sil
    rsi = t27;

    // 0x142a97862: mov r8, r11
    r8 = v3024;

    // 0x142a97865: xor r8, rdi
    r8 = t28;

    // 0x142a97868: imul r8, rdi
    r8 = t29;

    // 0x142a9786c: mov rcx, r8
    rcx = v3171;

    // 0x142a9786f: shr rcx, 0x3c
    rcx = t30;

    // 0x142a97873: mov r9, r8
    r9 = v3171;

    // 0x142a97876: shr r9, 0x20
    r9 = t31;

    // 0x142a9787a: shr r9, cl
    r9 = t32;

    // 0x142a9787d: xor r9, r8
    r9 = t33;

    // 0x142a97880: imul r9, rdi
    r9 = t34;

    // 0x142a97884: xor r9, r13
    r9 = t35;

    // 0x142a97899: sete dil
    rdi = t36;

    // 0x142a9789d: and edi, esi
    rdi = t37;

    // 0x142a978ad: imul rcx, rdi
    rcx = t38;

    // 0x142a978b1: add rcx, qword ptr [r12 + 0xc0]
    rcx = t39;

    // 0x142a978c0: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a978cb: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x142a978d4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a978ec: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142a978fb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142a9790a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a97919: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a97925: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142a97931: mov rax, r10
    rax = v2792;

    // 0x142a97954: or rax, rcx
    rax = v3406;

    // 0x142a97957: mov rcx, r11
    rcx = v3289;

    // 0x142a9795a: and rcx, rsi
    rcx = t40;

    // 0x142a9795d: lea rdi, [r11 + 8]
    rdi = t41;

    // 0x142a97961: and rdi, rsi
    rdi = t42;

    // 0x142a97964: mov rsi, r15
    rsi = v2800;

    // 0x142a9796a: imul rsi, rdx
    rsi = v3463;

    // 0x142a9796e: shr r11, 0x25
    r11 = t43;

    // 0x142a97975: adc r11d, 0
    r11 = t44;

    // 0x142a97979: shl r11, 0x25
    r11 = t45;

    // 0x142a9797d: or r11, rdi
    r11 = t46;

    // 0x142a97980: mov rcx, r15
    rcx = v2800;

    // 0x142a97983: sub rcx, r11
    rcx = t47;

    // 0x142a97986: imul rcx, rdx
    rcx = v3515;

    // 0x142a979db: mov rax, r15
    rax = v2800;

    // 0x142a979f9: mov rsi, r8
    rsi = v3380;

    // 0x142a979fc: sub rsi, rcx
    rsi = t48;

    // 0x142a979ff: sub rsi, rdi
    rsi = v3685;

    // 0x142a97a02: add rsi, rdx
    rsi = t49;

    // 0x142a97a05: sub rax, rdi
    rax = v3660;

    // 0x142a97a08: add rdi, rcx
    rdi = v3640;

    // 0x142a97a10: sub rax, rsi
    rax = v3709;

    // 0x142a97a13: add rdi, rsi
    rdi = v3717;

    // 0x142a97a1a: add rdi, rax
    rdi = v3737;

    // 0x142a97a26: mov r8, r10
    r8 = v2792;

    // 0x142a97a2d: mov rbx, r10
    rbx = v2792;

    // 0x142a97a41: mov rax, r14
    rax = v3806;

    // 0x142a97a53: add rax, rcx
    rax = v3819;

    // 0x142a97a5d: mov rsi, r13
    rsi = v3842;

    // 0x142a97a64: add rsi, rax
    rsi = v3834;

    // 0x142a97aa5: mov r9, rsi
    r9 = v3855;

    // 0x142a97aac: mov r10, rsi
    r10 = v3855;

    // 0x142a97ac5: mov rdx, rax
    rdx = v3955;

    // 0x142a97acc: mov rax, qword ptr [rbp - 0x10]
    rax = v3523;

    // 0x142a97ad0: mov r12, qword ptr [rbp - 0x30]
    r12 = v2792;

    // 0x142a97b36: mov r14, qword ptr [rbp - 0x30]
    r14 = v2792;

    // 0x142a97b3a: mov rax, r14
    rax = v4207;

    // 0x142a97b44: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3883;

    // 0x142a97b48: mov rdx, rbx
    rdx = v4226;

    // 0x142a97b51: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3865;

    // 0x142a97b70: mov r13, qword ptr [rbp - 0x58]
    r13 = v2794;

    // 0x142a97bc5: mov rax, r14
    rax = v4207;

    // 0x142a97bcf: mov r11, qword ptr [rbp - 8]
    r11 = v2878;

    // 0x142a97bd7: add rax, rcx
    rax = v4426;

    // 0x142a97be4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3749;

    // 0x142a97bec: mov r12, qword ptr [rbp - 0x60]
    r12 = v3367;

    // 0x142a97bf0: mov rax, r12
    rax = v4494;

    // 0x142a97bfa: sub rax, rdx
    rax = t50;

    // 0x142a97bfd: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3341;

    // 0x142a97c14: mov r15, r13
    r15 = v4296;

    // 0x142a97c1a: mov r14, qword ptr [rbp - 0x40]
    r14 = v3605;

    // 0x142a97c22: sub rcx, rax
    rcx = v4529;

    // 0x142a97c36: add rdx, rax
    rdx = v4539;

    // 0x142a97c39: lea rax, [rdx + rbp]
    rax = v2782;

    // 0x142a97c4b: mov r8, qword ptr [rdx + rax]
    r8 = v4025;

    // 0x142a97c59: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2909;

    // 0x142a97c5d: xor rdx, rax
    rdx = t51;

    // 0x142a97c60: imul rdx, rax
    rdx = t52;

    // 0x142a97c64: mov rcx, rdx
    rcx = v4608;

    // 0x142a97c67: shr rcx, 0x3c
    rcx = t53;

    // 0x142a97c6b: mov rsi, rdx
    rsi = v4608;

    // 0x142a97c6e: shr rsi, 0x20
    rsi = t54;

    // 0x142a97c72: shr rsi, cl
    rsi = t55;

    // 0x142a97c75: xor rsi, rdx
    rsi = t56;

    // 0x142a97c78: imul rsi, rax
    rsi = t57;

    // 0x142a97c7c: xor rsi, qword ptr [rbp - 0x28]
    rsi = t58;

    // 0x142a97c8a: add rax, rsi
    rax = t59;

    // 0x142a97c97: mov rdx, r8
    rdx = v4595;

    // 0x142a97c9a: xor r8, rdi
    r8 = v4665;

    // 0x142a97ca1: mov rcx, r8
    rcx = v4676;

    // 0x142a97ca8: mov rsi, r8
    rsi = v4676;

    // 0x142a97cbc: mov r10, rdx
    r10 = v4667;

    // 0x142a97cbf: mov rbx, rdx
    rbx = v4667;

    // 0x142a97cc2: xor r10, r9
    r10 = v4705;

    // 0x142a97cc9: mov rcx, r10
    rcx = v4718;

    // 0x142a97cd0: mov rdx, r10
    rdx = v4718;

    // 0x142a97d02: mov r10, rbx
    r10 = v4709;

    // 0x142a97d05: mov r8, rbx
    r8 = v4709;

    // 0x142a97d08: xor r8, rsi
    r8 = v4785;

    // 0x142a97d0f: mov rcx, r8
    rcx = v4798;

    // 0x142a97d16: mov r9, r8
    r9 = v4798;

    // 0x142a97d37: imul rax, qword ptr [rbp - 0x48]
    rax = t60;

    // 0x142a97d50: sub rsi, rax
    rsi = t61;

    // 0x142a97d67: mov r8, r10
    r8 = v4787;

    // 0x142a97d6e: xor r8, rdi
    r8 = v4901;

    // 0x142a97d75: mov rcx, r8
    rcx = v4923;

    // 0x142a97d7c: mov r9, r8
    r9 = v4923;

    // 0x142a97d8d: mov r8, r14
    r8 = v4537;

    // 0x142a97db2: mov r14, rdi
    r14 = v4995;

    // 0x142a97dc3: mov r8, r10
    r8 = v4787;

    // 0x142a97dc6: xor r8, rdi
    r8 = v5015;

    // 0x142a97dcd: mov rcx, r8
    rcx = v5026;

    // 0x142a97dd4: mov r9, r8
    r9 = v5026;

    // 0x142a97dec: add rsi, rax
    rsi = v4854;

    // 0x142a97def: mov rax, r9
    rax = v5066;

    // 0x142a97df2: sub rax, rsi
    rax = t62;

    // 0x142a97dff: add rbx, rax
    rbx = t63;

    // 0x142a97e10: mov r14, qword ptr [rbp - 0x90]
    r14 = v3315;

    // 0x142a97e17: mov rdx, r14
    rdx = v5118;

    // 0x142a97e21: mov rcx, rdx
    rcx = v5129;

    // 0x142a97e28: mov rdi, rdx
    rdi = v5129;

    // 0x142a97e32: add rbx, rsi
    rbx = v5084;

    // 0x142a97e46: mov rsi, r14
    rsi = v5118;

    // 0x142a97e50: mov rcx, rsi
    rcx = v5188;

    // 0x142a97e57: mov rax, rsi
    rax = v5188;

    // 0x142a97e82: mov r8, r14
    r8 = v5118;

    // 0x142a97e8c: mov rcx, r8
    rcx = v5255;

    // 0x142a97e93: mov rsi, r8
    rsi = v5255;

    // 0x142a97eb1: mov r8, r14
    r8 = v5118;

    // 0x142a97ebb: mov rcx, r8
    rcx = v5313;

    // 0x142a97ec2: mov r9, r8
    r9 = v5313;

    // 0x142a97f03: sub r13, rbx
    r13 = t64;

    // 0x142a97f1b: mov r8, rsi
    r8 = v5435;

    // 0x142a97f28: mov rsi, r14
    rsi = v5118;

    // 0x142a97f32: mov rcx, rsi
    rcx = v5450;

    // 0x142a97f39: mov rdi, rsi
    rdi = v5450;

    // 0x142a97f46: mov r11, r8
    r11 = v5479;

    // 0x142a97f53: sub rdi, rbx
    rdi = t65;

    // 0x142a97f56: sub rdi, r13
    rdi = v5506;

    // 0x142a97f63: add r14, rdi
    r14 = t66;

    // 0x142a97f70: mov rsi, r12
    rsi = v4494;

    // 0x142a97f73: xor rsi, rdx
    rsi = t67;

    // 0x142a97f76: imul rsi, rdx
    rsi = t68;

    // 0x142a97f7a: mov rcx, rsi
    rcx = v5543;

    // 0x142a97f7d: shr rcx, 0x3c
    rcx = t69;

    // 0x142a97f81: mov rax, rsi
    rax = v5543;

    // 0x142a97f84: shr rax, 0x20
    rax = t70;

    // 0x142a97f88: shr rax, cl
    rax = t71;

    // 0x142a97f95: mov r8, r12
    r8 = v4494;

    // 0x142a97f98: mov r10, r12
    r10 = v4494;

    // 0x142a97f9b: xor r8, rdi
    r8 = t72;

    // 0x142a97f9e: imul r8, rdi
    r8 = t73;

    // 0x142a97fa2: mov rcx, r8
    rcx = v5585;

    // 0x142a97fa5: shr rcx, 0x3c
    rcx = t74;

    // 0x142a97fa9: mov r9, r8
    r9 = v5585;

    // 0x142a97fac: shr r9, 0x20
    r9 = t75;

    // 0x142a97fb0: shr r9, cl
    r9 = t76;

    // 0x142a97fb3: xor rax, rsi
    rax = t77;

    // 0x142a97fb6: imul rax, rdx
    rax = t78;

    // 0x142a97fba: xor r9, r8
    r9 = t79;

    // 0x142a97fbd: imul r9, rdi
    r9 = t80;

    // 0x142a97fc1: xor r9, rax
    r9 = t81;

    // 0x142a97fce: xor rdx, r9
    rdx = t82;

    // 0x142a97fdb: mov rdi, r12
    rdi = v4494;

    // 0x142a97fde: xor rdi, rsi
    rdi = t83;

    // 0x142a97fe1: imul rdi, rsi
    rdi = t84;

    // 0x142a97fe5: mov rcx, rdi
    rcx = v5663;

    // 0x142a97fe8: shr rcx, 0x3c
    rcx = t85;

    // 0x142a97fec: mov r8, rdi
    r8 = v5663;

    // 0x142a97fef: shr r8, 0x20
    r8 = t86;

    // 0x142a97ff3: shr r8, cl
    r8 = t87;

    // 0x142a97ff6: xor r8, rdi
    r8 = t88;

    // 0x142a97ff9: imul r8, rsi
    r8 = t89;

    // 0x142a97ffd: xor r8, rax
    r8 = t90;

    // 0x142a9800a: xor rcx, r8
    rcx = t91;

    // 0x142a9800d: mov r8, r14
    r8 = v5524;

    // 0x142a98018: mov r14, r11
    r14 = v5486;

    // 0x142a98025: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2859;

    // 0x142a98030: add r11, rbx
    r11 = v5158;

    // 0x142a9803d: sub r9, r11
    r9 = t92;

    // 0x142a98048: mov r12, rsi
    r12 = v5780;

    // 0x142a98052: or rcx, rdx
    rcx = t93;

    // 0x142a98055: sete dl
    rdx = t94;

    // 0x142a98058: and dl, dil
    rdx = t95;

    // 0x142a98065: mov rdi, r10
    rdi = v5576;

    // 0x142a98068: xor rdi, rsi
    rdi = t96;

    // 0x142a9806b: imul rdi, rsi
    rdi = t97;

    // 0x142a9806f: mov rcx, rdi
    rcx = v5826;

    // 0x142a98072: shr rcx, 0x3c
    rcx = t98;

    // 0x142a98076: mov r8, rdi
    r8 = v5826;

    // 0x142a98079: shr r8, 0x20
    r8 = t99;

    // 0x142a9807d: shr r8, cl
    r8 = t100;

    // 0x142a98080: xor r8, rdi
    r8 = t101;

    // 0x142a98083: imul r8, rsi
    r8 = t102;

    // 0x142a98087: xor r8, rax
    r8 = t103;

    // 0x142a9809c: sete sil
    rsi = t104;

    // 0x142a980af: mov rcx, r15
    rcx = v4527;

    // 0x142a980e6: mov r8, r14
    r8 = v5736;

    // 0x142a980e9: or r8, qword ptr [rbp - 0x28]
    r8 = v5404;

    // 0x142a98101: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3575;

    // 0x142a98105: or rdx, rcx
    rdx = v6000;

    // 0x142a98108: or rdx, r12
    rdx = v6002;

    // 0x142a9810b: mov r15, rsi
    r15 = v5889;

    // 0x142a98115: or rdx, rsi
    rdx = v6009;

    // 0x142a98118: or rdx, r8
    rdx = v6029;

    // 0x142a9811b: mov r8, qword ptr [rbp - 0x40]
    r8 = v4995;

    // 0x142a9811f: or rdx, r8
    rdx = v6036;

    // 0x142a98130: imul rcx, rdx
    rcx = v6063;

    // 0x142a98141: mov rdx, r10
    rdx = v5576;

    // 0x142a98144: imul rsi, r10
    rsi = v5576;

    // 0x142a98156: xor rdx, rsi
    rdx = t105;

    // 0x142a98159: imul rdx, rsi
    rdx = t106;

    // 0x142a9815d: mov rcx, rdx
    rcx = v6105;

    // 0x142a98160: shr rcx, 0x3c
    rcx = t107;

    // 0x142a98164: mov r14, rdx
    r14 = v6105;

    // 0x142a98167: shr r14, 0x20
    r14 = t108;

    // 0x142a9816b: shr r14, cl
    r14 = t109;

    // 0x142a9816e: xor r14, rdx
    r14 = t110;

    // 0x142a98171: imul r14, rsi
    r14 = t111;

    // 0x142a98175: xor r14, rax
    r14 = t112;

    // 0x142a98178: mov rax, r14
    rax = v6145;

    // 0x142a9817b: sub rax, rbx
    rax = t113;

    // 0x142a9817e: sub rax, r13
    rax = v6154;

    // 0x142a98181: sub rax, qword ptr [rbp - 8]
    rax = v6162;

    // 0x142a98185: sub rax, r9
    rax = v6170;

    // 0x142a98192: add rcx, rax
    rcx = t114;

    // 0x142a98195: add r11, qword ptr [rbp - 0x88]
    r11 = t115;

    // 0x142a9819c: add r11, r9
    r11 = v6196;

    // 0x142a981ad: add r11, rax
    r11 = t116;

    // 0x142a981b0: add r11, rcx
    r11 = v6218;

    // 0x142a981c1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3289;

    // 0x142a981c5: imul r10, rsi
    r10 = t117;

    // 0x142a981c9: mov r15, qword ptr [rbp - 0x20]
    r15 = v2909;

    // 0x142a981cd: sub rsi, r15
    rsi = t118;

    // 0x142a981e1: mov rax, qword ptr [rbp - 0x98]
    rax = v3380;

    // 0x142a981e8: add rax, rcx
    rax = t119;

    // 0x142a981ef: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3233;

    // 0x142a981f3: imul rax, rcx
    rax = t120;

    // 0x142a98205: imul r13, rcx
    r13 = t121;

    // 0x142a98209: mov r12, qword ptr [rbp - 0x10]
    r12 = v4860;

    // 0x142a9820d: or rcx, r12
    rcx = v6305;

    // 0x142a98210: mov r11, rcx
    r11 = v6330;

    // 0x142a98213: mov rdi, r8
    rdi = v6043;

    // 0x142a98216: or r11, r8
    r11 = v6337;

    // 0x142a98219: imul r11, rsi
    r11 = t122;

    // 0x142a9821d: add r15, r11
    r15 = t123;

    // 0x142a98220: mov rax, qword ptr [rbp - 0x50]
    rax = v4787;

    // 0x142a98224: sub rax, r15
    rax = t124;

    // 0x142a98227: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5404;

    // 0x142a9822f: add r11, rax
    r11 = v6348;

    // 0x142a98232: sub rsi, r11
    rsi = t125;

    // 0x142a9823f: add rbx, r13
    rbx = t126;

    // 0x142a98246: sub r13, rbx
    r13 = v6324;

    // 0x142a98253: add r8, r13
    r8 = t127;

    // 0x142a98256: add r8, 0x34565
    r8 = t128;

    // 0x142a98265: mov r11, rdi
    r11 = v6339;

    // 0x142a98268: sub r13, r8
    r13 = v6406;

    // 0x142a98275: add rdi, r13
    rdi = t129;

    // 0x142a98283: sub r13, rdi
    r13 = v6449;

    // 0x142a98290: add rdx, r13
    rdx = t130;

    // 0x142a98293: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5486;

    // 0x142a982a2: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5780;

    // 0x142a982a9: or r8, r9
    r8 = v6517;

    // 0x142a982b0: sub r10, r15
    r10 = t131;

    // 0x142a982b3: sub r10, rax
    r10 = v6530;

    // 0x142a982b6: add rax, r15
    rax = v6352;

    // 0x142a982b9: sub r10, rsi
    r10 = v6538;

    // 0x142a982bc: add rax, rsi
    rax = v6546;

    // 0x142a982bf: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5889;

    // 0x142a982ca: add rax, r10
    rax = v6562;

    // 0x142a982cd: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x142a982d4: mov rdx, qword ptr [rbp - 8]
    rdx = v6226;

    // 0x142a982eb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3302;

    // 0x142a982f2: imul rax, rdx
    rax = t132;

    // 0x142a982f6: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5900;

    // 0x142a982fd: sub rdx, r10
    rdx = t133;

    // 0x142a9830a: add rdx, rsi
    rdx = t134;

    // 0x142a9830d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5962;

    // 0x142a98314: or rcx, rdi
    rcx = v6330;

    // 0x142a98317: or rcx, r11
    rcx = v6640;

    // 0x142a9831a: mov r8, rcx
    r8 = v6647;

    // 0x142a9831d: imul r8, rdx
    r8 = t135;

    // 0x142a98321: sub rax, r8
    rax = t136;

    // 0x142a98324: sub rax, r10
    rax = t137;

    // 0x142a98327: add rax, rsi
    rax = t138;

    // 0x142a9832e: sub rdx, rax
    rdx = v6630;

    // 0x142a98331: sub rdx, r8
    rdx = t139;

    // 0x142a98334: add r8, r10
    r8 = t140;

    // 0x142a98337: add r8, rax
    r8 = v6704;

    // 0x142a98344: add rax, r8
    rax = t141;

    // 0x142a98347: mov r11, r15
    r11 = v6570;

    // 0x142a9834e: add rax, rdx
    rax = v6722;

    // 0x142a98356: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3315;

    // 0x142a9835d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5920;

    // 0x142a98374: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2827;

    // 0x142a9837b: or rdx, qword ptr [rbp - 0xd8]
    rdx = v6777;

    // 0x142a98382: or rdx, r15
    rdx = v6779;

    // 0x142a98385: imul rdx, rax
    rdx = v6769;

    // 0x142a983a8: imul rax, qword ptr [rbp - 0x38]
    rax = v6826;

    // 0x142a983ba: imul rdx, qword ptr [rbp - 0x108]
    rdx = v3328;

    // 0x142a983d4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3341;

    // 0x142a983e3: add rax, rdx
    rax = v6859;

    // 0x142a983fd: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4446;

    // 0x142a98401: imul rcx, rsi
    rcx = t142;

    // 0x142a98405: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4426;

    // 0x142a9840c: add rdx, rcx
    rdx = t143;

    // 0x142a9840f: sub rax, rcx
    rax = t144;

    // 0x142a98412: sub rsi, rcx
    rsi = t145;

    // 0x142a98419: add rdx, rax
    rdx = v6910;

    // 0x142a9841c: sub rsi, rax
    rsi = v6926;

    // 0x142a98423: add rsi, rdx
    rsi = v6938;

    // 0x142a9842e: mov rax, qword ptr [rbp - 0x50]
    rax = v4787;

    // 0x142a98432: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6265;

    // 0x142a98436: add rax, rsi
    rax = v6979;

    // 0x142a98439: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6307;

    // 0x142a9843d: sub rax, rdx
    rax = t146;

    // 0x142a9844f: imul rcx, qword ptr [rbp - 0x98]
    rcx = t147;

    // 0x142a98457: add rcx, rsi
    rcx = t148;

    // 0x142a9845a: sub rcx, rdx
    rcx = t149;

    // 0x142a9845d: lea r10, [rdx + rax]
    r10 = v6989;

    // 0x142a98465: sub rcx, rax
    rcx = v7017;

    // 0x142a98476: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4995;

    // 0x142a9847a: or rdi, rdx
    rdi = v7056;

    // 0x142a9848b: sub r8, rax
    r8 = v7069;

    // 0x142a98493: add r8, rax
    r8 = v7065;

    // 0x142a98496: mov rax, qword ptr [rbp - 0x18]
    rax = v6286;

    // 0x142a9849a: sub rax, r10
    rax = t150;

    // 0x142a984a5: sub rcx, rdi
    rcx = v7038;

    // 0x142a984a8: mov r10, rdi
    r10 = v7112;

    // 0x142a984ab: mov rdx, r9
    rdx = v6517;

    // 0x142a984b2: mov rax, qword ptr [rbp - 0x88]
    rax = v3276;

    // 0x142a984b9: add rax, r8
    rax = v7132;

    // 0x142a984d1: sub r13, qword ptr [rbp - 0x20]
    r13 = v6482;

    // 0x142a984df: add r9, r13
    r9 = t151;

    // 0x142a984e6: mov r15, qword ptr [rbp - 0x110]
    r15 = v3354;

    // 0x142a984ff: add rax, r15
    rax = v7189;

    // 0x142a9850c: imul rdi, r15
    rdi = t152;

    // 0x142a9851e: add r15, rdi
    r15 = v7211;

    // 0x142a98525: add r15, rax
    r15 = v7201;

    // 0x142a98530: mov rax, qword ptr [rbp - 0x58]
    rax = v6081;

    // 0x142a9853c: mov rax, qword ptr [rbp - 0xe0]
    rax = v5940;

    // 0x142a98543: add rax, qword ptr [rbp - 0x30]
    rax = t153;

    // 0x142a98547: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7093;

    // 0x142a9854b: sub rdx, r10
    rdx = v7275;

    // 0x142a9854e: add rax, r10
    rax = v7267;

    // 0x142a98551: sub rdx, rcx
    rdx = v7277;

    // 0x142a98554: add rax, rcx
    rax = v7285;

    // 0x142a98557: mov rcx, rax
    rcx = v7301;

    // 0x142a98564: add rax, rcx
    rax = t154;

    // 0x142a9856b: add rax, rdx
    rax = v7313;

    // 0x142a98576: sub r14, r8
    r14 = v6145;

    // 0x142a98579: sub r14, rsi
    r14 = v7344;

    // 0x142a98586: add rax, r14
    rax = t155;

    // 0x142a98589: add rsi, qword ptr [rbp - 0x38]
    rsi = v7134;

    // 0x142a9859e: add rcx, rax
    rcx = v7380;

    // 0x142a985c2: sub r13, r9
    r13 = v7167;

    // 0x142a985cf: add rax, r13
    rax = t156;

    // 0x142a985d6: add rbx, qword ptr [rbp - 0x118]
    rbx = v3257;

    // 0x142a985dd: add rbx, qword ptr [rbp - 0x48]
    rbx = v7454;

    // 0x142a985e1: add rbx, qword ptr [rbp - 0xb8]
    rbx = v7462;

    // 0x142a985e8: add rbx, qword ptr [rbp - 0x20]
    rbx = v7470;

    // 0x142a985ec: add rbx, r9
    rbx = v7478;

    // 0x142a985ef: add rbx, rax
    rbx = v7486;

    // 0x142a985fc: add rax, rbx
    rax = t157;

    // 0x142a985ff: add rax, qword ptr [rbp - 8]
    rax = t158;

    // 0x142a9860a: pop rbp
    rbp = v2057;

    // 0x140461d67: mov rsp, r12
    rsp = v6584;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6576;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6736;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6807;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6842;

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
    rax = v6958;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7233;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7252;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7325;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140461d77: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t159;
    *(uint8_t*)0x7fff001fee4e = t160;
    *(uint8_t*)0x7fff001fee4d = t161;
    *(uint8_t*)0x7fff001fee4c = t162;
    *(uint8_t*)0x7fff001fee4b = t163;
    *(uint8_t*)0x7fff001fee4a = t164;
    *(uint8_t*)0x7fff001fee49 = t165;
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
    *(uint8_t*)0x7fff001fee77 = t166;
    *(uint8_t*)0x7fff001fee76 = t167;
    *(uint8_t*)0x7fff001fee75 = t168;
    *(uint8_t*)0x7fff001fee74 = t169;
    *(uint8_t*)0x7fff001fee73 = t170;
    *(uint8_t*)0x7fff001fee72 = t171;
    *(uint8_t*)0x7fff001fee71 = t172;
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
    *(uint8_t*)0x7fff001fee97 = t173;
    *(uint8_t*)0x7fff001fee96 = t174;
    *(uint8_t*)0x7fff001fee95 = t175;
    *(uint8_t*)0x7fff001fee94 = t176;
    *(uint8_t*)0x7fff001fee93 = t177;
    *(uint8_t*)0x7fff001fee92 = t178;
    *(uint8_t*)0x7fff001fee91 = t179;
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
    *(uint8_t*)0x7fff001feecf = t180;
    *(uint8_t*)0x7fff001feece = t181;
    *(uint8_t*)0x7fff001feecd = t182;
    *(uint8_t*)0x7fff001feecc = t183;
    *(uint8_t*)0x7fff001feecb = t184;
    *(uint8_t*)0x7fff001feeca = t185;
    *(uint8_t*)0x7fff001feec9 = t186;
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
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001fef2f = t194;
    *(uint8_t*)0x7fff001fef2e = t195;
    *(uint8_t*)0x7fff001fef2d = t196;
    *(uint8_t*)0x7fff001fef2c = t197;
    *(uint8_t*)0x7fff001fef2b = t198;
    *(uint8_t*)0x7fff001fef2a = t199;
    *(uint8_t*)0x7fff001fef29 = t200;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t201;
    *(uint8_t*)0x7fff001fef3e = t202;
    *(uint8_t*)0x7fff001fef3d = t203;
    *(uint8_t*)0x7fff001fef3c = t204;
    *(uint8_t*)0x7fff001fef3b = t205;
    *(uint8_t*)0x7fff001fef3a = t206;
    *(uint8_t*)0x7fff001fef39 = t207;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t208;
    *(uint8_t*)0x7fff001fef46 = t209;
    *(uint8_t*)0x7fff001fef45 = t210;
    *(uint8_t*)0x7fff001fef44 = t211;
    *(uint8_t*)0x7fff001fef43 = t212;
    *(uint8_t*)0x7fff001fef42 = t213;
    *(uint8_t*)0x7fff001fef41 = t214;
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
    *(uint8_t*)0x7fff001fef67 = t215;
    *(uint8_t*)0x7fff001fef66 = t216;
    *(uint8_t*)0x7fff001fef65 = t217;
    *(uint8_t*)0x7fff001fef64 = t218;
    *(uint8_t*)0x7fff001fef63 = t219;
    *(uint8_t*)0x7fff001fef62 = t220;
    *(uint8_t*)0x7fff001fef61 = t221;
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
    *(uint8_t*)0x7fff001fef97 = t222;
    *(uint8_t*)0x7fff001fef96 = t223;
    *(uint8_t*)0x7fff001fef95 = t224;
    *(uint8_t*)0x7fff001fef94 = t225;
    *(uint8_t*)0x7fff001fef93 = t226;
    *(uint8_t*)0x7fff001fef92 = t227;
    *(uint8_t*)0x7fff001fef91 = t228;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t229;
    *(uint8_t*)0x7fff001fef9e = t230;
    *(uint8_t*)0x7fff001fef9d = t231;
    *(uint8_t*)0x7fff001fef9c = t232;
    *(uint8_t*)0x7fff001fef9b = t233;
    *(uint8_t*)0x7fff001fef9a = t234;
    *(uint8_t*)0x7fff001fef99 = t235;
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
    *(uint8_t*)0x7fff001fefb7 = t236;
    *(uint8_t*)0x7fff001fefb6 = t237;
    *(uint8_t*)0x7fff001fefb5 = t238;
    *(uint8_t*)0x7fff001fefb4 = t239;
    *(uint8_t*)0x7fff001fefb3 = t240;
    *(uint8_t*)0x7fff001fefb2 = t241;
    *(uint8_t*)0x7fff001fefb1 = t242;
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

    // 0x1403a6867: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142733850: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142733861: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a97705: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a9773c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7888544d9a29e4b9;

    // 0x142a97742: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2827;

    // 0x142a97755: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7888544d9a29e4ba;

    // 0x142a9776a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x997635a939d45974;

    // 0x142a97770: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2878;

    // 0x142a97783: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x997635a939d45973;

    // 0x142a977fd: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t243;
    *(uint8_t*)0x7fff001fee16 = t244;
    *(uint8_t*)0x7fff001fee15 = t245;
    *(uint8_t*)0x7fff001fee14 = t246;
    *(uint8_t*)0x7fff001fee13 = t247;
    *(uint8_t*)0x7fff001fee12 = t248;
    *(uint8_t*)0x7fff001fee11 = t249;
    *(uint64_t*)0x7fff001fee10 = v2909;

    // 0x142a97830: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t250;
    *(uint8_t*)0x7fff001fee0e = t251;
    *(uint8_t*)0x7fff001fee0d = t252;
    *(uint8_t*)0x7fff001fee0c = t253;
    *(uint8_t*)0x7fff001fee0b = t254;
    *(uint8_t*)0x7fff001fee0a = t255;
    *(uint8_t*)0x7fff001fee09 = t256;
    *(uint64_t*)0x7fff001fee08 = v3018;

    // 0x142a97844: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2859;

    // 0x142a97891: cmp r9, rcx
    *(bytes<0>*)<sym> = t257;

    // 0x142a9789d: and edi, esi
    *(bytes<0>*)<sym> = t258;

    // 0x142a9789f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t259;
    *(uint8_t*)0x7fff001fedee = t260;
    *(uint8_t*)0x7fff001feded = t261;
    *(uint8_t*)0x7fff001fedec = t262;
    *(uint8_t*)0x7fff001fedeb = t263;
    *(uint8_t*)0x7fff001fedea = t264;
    *(uint8_t*)0x7fff001fede9 = t265;
    *(uint64_t*)0x7fff001fede8 = v3233;

    // 0x142a978b9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t266;
    *(uint8_t*)0x7fff001fed1e = t267;
    *(uint8_t*)0x7fff001fed1d = t268;
    *(uint8_t*)0x7fff001fed1c = t269;
    *(uint8_t*)0x7fff001fed1b = t270;
    *(uint8_t*)0x7fff001fed1a = t271;
    *(uint8_t*)0x7fff001fed19 = t272;
    *(uint64_t*)0x7fff001fed18 = v3257;

    // 0x142a978c4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x4c;
    *(uint8_t*)0x7fff001fedae = 0x2b;
    *(uint8_t*)0x7fff001fedad = 0xa5;
    *(uint8_t*)0x7fff001fedac = 0x44;
    *(uint8_t*)0x7fff001fedab = 0x81;
    *(uint8_t*)0x7fff001fedaa = 0xfb;
    *(uint8_t*)0x7fff001feda9 = 0x52;
    *(uint64_t*)0x7fff001feda8 = v3276;

    // 0x142a978d0: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t273;
    *(uint8_t*)0x7fff001fedb6 = t274;
    *(uint8_t*)0x7fff001fedb5 = t275;
    *(uint8_t*)0x7fff001fedb4 = t276;
    *(uint8_t*)0x7fff001fedb3 = t277;
    *(uint8_t*)0x7fff001fedb2 = t278;
    *(uint8_t*)0x7fff001fedb1 = t279;
    *(uint64_t*)0x7fff001fedb0 = v3289;

    // 0x142a978d9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t280;
    *(uint8_t*)0x7fff001fed36 = t281;
    *(uint8_t*)0x7fff001fed35 = t282;
    *(uint8_t*)0x7fff001fed34 = t283;
    *(uint8_t*)0x7fff001fed33 = t284;
    *(uint8_t*)0x7fff001fed32 = t285;
    *(uint8_t*)0x7fff001fed31 = t286;
    *(uint64_t*)0x7fff001fed30 = v3302;

    // 0x142a978e5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v3315;

    // 0x142a978f4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t287;
    *(uint8_t*)0x7fff001fed2e = t288;
    *(uint8_t*)0x7fff001fed2d = t289;
    *(uint8_t*)0x7fff001fed2c = t290;
    *(uint8_t*)0x7fff001fed2b = t291;
    *(uint8_t*)0x7fff001fed2a = t292;
    *(uint8_t*)0x7fff001fed29 = t293;
    *(uint64_t*)0x7fff001fed28 = v3328;

    // 0x142a97903: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3341;

    // 0x142a97912: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t294;
    *(uint8_t*)0x7fff001fed26 = t295;
    *(uint8_t*)0x7fff001fed25 = t296;
    *(uint8_t*)0x7fff001fed24 = t297;
    *(uint8_t*)0x7fff001fed23 = t298;
    *(uint8_t*)0x7fff001fed22 = t299;
    *(uint8_t*)0x7fff001fed21 = t300;
    *(uint64_t*)0x7fff001fed20 = v3354;

    // 0x142a97921: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t301;
    *(uint8_t*)0x7fff001fedd6 = t302;
    *(uint8_t*)0x7fff001fedd5 = t303;
    *(uint8_t*)0x7fff001fedd4 = t304;
    *(uint8_t*)0x7fff001fedd3 = t305;
    *(uint8_t*)0x7fff001fedd2 = t306;
    *(uint8_t*)0x7fff001fedd1 = t307;
    *(uint64_t*)0x7fff001fedd0 = v3367;

    // 0x142a9792d: mov qword ptr [rax + r10], r11
    *(uint8_t*)0x7fff001fed8f = t273;
    *(uint8_t*)0x7fff001fed8e = t274;
    *(uint8_t*)0x7fff001fed8d = t275;
    *(uint8_t*)0x7fff001fed8c = t276;
    *(uint8_t*)0x7fff001fed8b = t277;
    *(uint8_t*)0x7fff001fed8a = t278;
    *(uint8_t*)0x7fff001fed89 = t279;
    *(uint64_t*)0x7fff001fed88 = v3289;

    // 0x142a97949: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a97972: cmp rdi, rcx
    *(bytes<0>*)<sym> = t308;

    // 0x142a97975: adc r11d, 0
    *(bytes<0>*)<sym> = t309;

    // 0x142a9798a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v3523;

    // 0x142a97998: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x142a979ab: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xea4c38912771c21d;

    // 0x142a979b2: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3575;

    // 0x142a979c2: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xea4c38912771c21e;

    // 0x142a979c9: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3605;

    // 0x142a979cd: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t317;
    *(uint8_t*)0x7fff001fed9e = t318;
    *(uint8_t*)0x7fff001fed9d = t319;
    *(uint8_t*)0x7fff001fed9c = t320;
    *(uint8_t*)0x7fff001fed9b = t321;
    *(uint8_t*)0x7fff001fed9a = t322;
    *(uint8_t*)0x7fff001fed99 = t323;
    *(uint64_t*)0x7fff001fed98 = v3380;

    // 0x142a979d4: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x7fff001fed8f = t317;
    *(uint8_t*)0x7fff001fed8e = t318;
    *(uint8_t*)0x7fff001fed8d = t319;
    *(uint8_t*)0x7fff001fed8c = t320;
    *(uint8_t*)0x7fff001fed8b = t321;
    *(uint8_t*)0x7fff001fed8a = t322;
    *(uint8_t*)0x7fff001fed89 = t323;
    *(uint64_t*)0x7fff001fed88 = v3380;

    // 0x142a979ee: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x142a97a1d: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3749;

    // 0x142a97a29: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x142a97a4f: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3819;

    // 0x142a97a74: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3865;

    // 0x142a97a7b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3883;

    // 0x142a97abc: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a97ac3: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a97ad4: mov qword ptr [rax + r11], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4025;

    // 0x142a97afe: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4097;

    // 0x142a97b02: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a97b0e: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a97b55: cmp qword ptr [rbp - 0x78], rcx
    *(bytes<0>*)<sym> = v3819;

    // 0x142a97b62: cmp rcx, rbx
    *(bytes<0>*)<sym> = v4244;

    // 0x142a97b85: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a97bc1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x29;
    *(uint8_t*)0x7fff001fedc6 = 0x89;
    *(uint8_t*)0x7fff001fedc5 = 0x18;
    *(uint8_t*)0x7fff001fedc4 = 0x10;
    *(uint8_t*)0x7fff001fedc3 = 0x89;
    *(uint8_t*)0x7fff001fedc2 = 0xe8;
    *(uint8_t*)0x7fff001fedc1 = 0x7f;
    *(uint64_t*)0x7fff001fedc0 = v4426;

    // 0x142a97bcb: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xd6;
    *(uint8_t*)0x7fff001fedbe = 0x76;
    *(uint8_t*)0x7fff001fedbd = 0xe7;
    *(uint8_t*)0x7fff001fedbc = 0xef;
    *(uint8_t*)0x7fff001fedbb = 0x76;
    *(uint8_t*)0x7fff001fedba = 0x17;
    *(uint8_t*)0x7fff001fedb9 = 0x80;
    *(uint64_t*)0x7fff001fedb8 = v4446;

    // 0x142a97be8: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0x29;
    *(uint8_t*)0x7fff001ff00e = 0x89;
    *(uint8_t*)0x7fff001ff00d = 0x18;
    *(uint8_t*)0x7fff001ff00c = 0x10;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0xe8;
    *(uint8_t*)0x7fff001ff009 = 0x7f;
    *(uint64_t*)0x7fff001ff008 = v4471;

    // 0x142a97d42: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4860;

    // 0x142a97d6a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4787;

    // 0x142a97da0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x92b8001d07212435;

    // 0x142a97db5: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4995;

    // 0x142a97de8: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xc5;
    *(uint8_t*)0x7fff001fedce = 0x45;
    *(uint8_t*)0x7fff001fedcd = 0xfa;
    *(uint8_t*)0x7fff001fedcc = 0x10;
    *(uint8_t*)0x7fff001fedcb = 0xe0;
    *(uint8_t*)0x7fff001fedca = 0xfa;
    *(uint8_t*)0x7fff001fedc9 = 0x6;
    *(uint64_t*)0x7fff001fedc8 = v5066;

    // 0x142a97f0a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5404;

    // 0x142a98014: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5721;

    // 0x142a9801b: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5486;

    // 0x142a9804b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5780;

    // 0x142a98094: cmp r8, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x142a980b5: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xb5;
    *(uint8_t*)0x7fff001fed46 = 0x3c;
    *(uint8_t*)0x7fff001fed45 = 0x70;
    *(uint8_t*)0x7fff001fed44 = 0x5e;
    *(uint8_t*)0x7fff001fed43 = 0xe6;
    *(uint8_t*)0x7fff001fed42 = 0xb4;
    *(uint8_t*)0x7fff001fed41 = 0x77;
    *(uint64_t*)0x7fff001fed40 = v5900;

    // 0x142a980c9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xd1;
    *(uint8_t*)0x7fff001fed4e = 0x67;
    *(uint8_t*)0x7fff001fed4d = 0x92;
    *(uint8_t*)0x7fff001fed4c = 0x99;
    *(uint8_t*)0x7fff001fed4b = 0x89;
    *(uint8_t*)0x7fff001fed4a = 0xcd;
    *(uint8_t*)0x7fff001fed49 = 0xde;
    *(uint64_t*)0x7fff001fed48 = v5920;

    // 0x142a980dd: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x53;
    *(uint8_t*)0x7fff001fed56 = 0xc6;
    *(uint8_t*)0x7fff001fed55 = 0x3a;
    *(uint8_t*)0x7fff001fed54 = 0x90;
    *(uint8_t*)0x7fff001fed53 = 0x20;
    *(uint8_t*)0x7fff001fed52 = 0x90;
    *(uint8_t*)0x7fff001fed51 = 0xf9;
    *(uint64_t*)0x7fff001fed50 = v5940;

    // 0x142a980ed: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5962;

    // 0x142a980fa: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5982;

    // 0x142a9810e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5889;

    // 0x142a98122: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6045;

    // 0x142a98148: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t325;
    *(uint8_t*)0x7fff001fedde = t326;
    *(uint8_t*)0x7fff001feddd = t327;
    *(uint8_t*)0x7fff001feddc = t328;
    *(uint8_t*)0x7fff001feddb = t329;
    *(uint8_t*)0x7fff001fedda = t330;
    *(uint8_t*)0x7fff001fedd9 = t331;
    *(uint64_t*)0x7fff001fedd8 = v6081;

    // 0x142a981b3: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t332;
    *(uint8_t*)0x7fff001fee2e = t333;
    *(uint8_t*)0x7fff001fee2d = t334;
    *(uint8_t*)0x7fff001fee2c = t335;
    *(uint8_t*)0x7fff001fee2b = t336;
    *(uint8_t*)0x7fff001fee2a = t337;
    *(uint8_t*)0x7fff001fee29 = t338;
    *(uint64_t*)0x7fff001fee28 = v6226;

    // 0x142a981dd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v6265;

    // 0x142a981eb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t339;
    *(uint8_t*)0x7fff001fee1e = t340;
    *(uint8_t*)0x7fff001fee1d = t341;
    *(uint8_t*)0x7fff001fee1c = t342;
    *(uint8_t*)0x7fff001fee1b = t343;
    *(uint8_t*)0x7fff001fee1a = t344;
    *(uint8_t*)0x7fff001fee19 = t345;
    *(uint64_t*)0x7fff001fee18 = v6286;

    // 0x142a981f7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t346;
    *(uint8_t*)0x7fff001fedd6 = t347;
    *(uint8_t*)0x7fff001fedd5 = t348;
    *(uint8_t*)0x7fff001fedd4 = t349;
    *(uint8_t*)0x7fff001fedd3 = t350;
    *(uint8_t*)0x7fff001fedd2 = t351;
    *(uint8_t*)0x7fff001fedd1 = t352;
    *(uint64_t*)0x7fff001fedd0 = v6307;

    // 0x142a98261: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6432;

    // 0x142a9827c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6467;

    // 0x142a9829e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6502;

    // 0x142a982d8: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t353;
    *(uint8_t*)0x7fff001fee46 = t354;
    *(uint8_t*)0x7fff001fee45 = t355;
    *(uint8_t*)0x7fff001fee44 = t356;
    *(uint8_t*)0x7fff001fee43 = t357;
    *(uint8_t*)0x7fff001fee42 = t358;
    *(uint8_t*)0x7fff001fee41 = t359;
    *(uint64_t*)0x7fff001fee40 = v6586;

    // 0x142a982dc: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t360;
    *(uint8_t*)0x7fff001fee4e = t361;
    *(uint8_t*)0x7fff001fee4d = t362;
    *(uint8_t*)0x7fff001fee4c = t363;
    *(uint8_t*)0x7fff001fee4b = t364;
    *(uint8_t*)0x7fff001fee4a = t365;
    *(uint8_t*)0x7fff001fee49 = t366;
    *(uint64_t*)0x7fff001fee48 = v6576;

    // 0x142a98351: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t367;
    *(uint8_t*)0x7fff001fee76 = t368;
    *(uint8_t*)0x7fff001fee75 = t369;
    *(uint8_t*)0x7fff001fee74 = t370;
    *(uint8_t*)0x7fff001fee73 = t371;
    *(uint8_t*)0x7fff001fee72 = t372;
    *(uint8_t*)0x7fff001fee71 = t373;
    *(uint64_t*)0x7fff001fee70 = v6736;

    // 0x142a98399: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6807;

    // 0x142a983c2: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t374;
    *(uint8_t*)0x7fff001feece = t375;
    *(uint8_t*)0x7fff001feecd = t376;
    *(uint8_t*)0x7fff001feecc = t377;
    *(uint8_t*)0x7fff001feecb = t378;
    *(uint8_t*)0x7fff001feeca = t379;
    *(uint8_t*)0x7fff001feec9 = t380;
    *(uint64_t*)0x7fff001feec8 = v6842;

    // 0x142a983e6: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6869;

    // 0x142a98426: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t381;
    *(uint8_t*)0x7fff001fef36 = t382;
    *(uint8_t*)0x7fff001fef35 = t383;
    *(uint8_t*)0x7fff001fef34 = t384;
    *(uint8_t*)0x7fff001fef33 = t385;
    *(uint8_t*)0x7fff001fef32 = t386;
    *(uint8_t*)0x7fff001fef31 = t387;
    *(uint64_t*)0x7fff001fef30 = v6958;

    // 0x142a98461: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t388;
    *(uint8_t*)0x7fff001fee06 = t389;
    *(uint8_t*)0x7fff001fee05 = t390;
    *(uint8_t*)0x7fff001fee04 = t391;
    *(uint8_t*)0x7fff001fee03 = t392;
    *(uint8_t*)0x7fff001fee02 = t393;
    *(uint8_t*)0x7fff001fee01 = t394;
    *(uint64_t*)0x7fff001fee00 = v7025;

    // 0x142a9849d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t395;
    *(uint8_t*)0x7fff001fee1e = t396;
    *(uint8_t*)0x7fff001fee1d = t397;
    *(uint8_t*)0x7fff001fee1c = t398;
    *(uint8_t*)0x7fff001fee1b = t399;
    *(uint8_t*)0x7fff001fee1a = t400;
    *(uint8_t*)0x7fff001fee19 = t401;
    *(uint64_t*)0x7fff001fee18 = v7093;

    // 0x142a984bc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x4c;
    *(uint8_t*)0x7fff001fedfe = 0x2b;
    *(uint8_t*)0x7fff001fedfd = 0xa5;
    *(uint8_t*)0x7fff001fedfc = 0x44;
    *(uint8_t*)0x7fff001fedfb = 0x81;
    *(uint8_t*)0x7fff001fedfa = 0xfb;
    *(uint8_t*)0x7fff001fedf9 = 0x52;
    *(uint64_t*)0x7fff001fedf8 = v7134;

    // 0x142a98528: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t402;
    *(uint8_t*)0x7fff001fef66 = t403;
    *(uint8_t*)0x7fff001fef65 = t404;
    *(uint8_t*)0x7fff001fef64 = t405;
    *(uint8_t*)0x7fff001fef63 = t406;
    *(uint8_t*)0x7fff001fef62 = t407;
    *(uint8_t*)0x7fff001fef61 = t408;
    *(uint64_t*)0x7fff001fef60 = v7233;

    // 0x142a98534: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t409;
    *(uint8_t*)0x7fff001fef9e = t410;
    *(uint8_t*)0x7fff001fef9d = t411;
    *(uint8_t*)0x7fff001fef9c = t412;
    *(uint8_t*)0x7fff001fef9b = t413;
    *(uint8_t*)0x7fff001fef9a = t414;
    *(uint8_t*)0x7fff001fef99 = t415;
    *(uint64_t*)0x7fff001fef98 = v7252;

    // 0x142a9856e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
    *(uint64_t*)0x7fff001fefb0 = v7325;

    // 0x142a985a1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x93;
    *(uint8_t*)0x7fff001fefde = 0x93;
    *(uint8_t*)0x7fff001fefdd = 0xdb;
    *(uint8_t*)0x7fff001fefdc = 0xdd;
    *(uint8_t*)0x7fff001fefdb = 0x6a;
    *(uint8_t*)0x7fff001fefda = 0x63;
    *(uint8_t*)0x7fff001fefd9 = 0x9;
    *(uint64_t*)0x7fff001fefd8 = v7392;

    // 0x142a985ba: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x6c;
    *(uint8_t*)0x7fff001fefe6 = 0x5d;
    *(uint8_t*)0x7fff001fefe5 = 0x2b;
    *(uint8_t*)0x7fff001fefe4 = 0xe5;
    *(uint8_t*)0x7fff001fefe3 = 0x51;
    *(uint8_t*)0x7fff001fefe2 = 0x16;
    *(uint8_t*)0x7fff001fefe1 = 0xcf;
    *(uint64_t*)0x7fff001fefe0 = v7413;

    // 0x140461d6a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x140461d6f;

    // 0x140461d77: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x140461d7b;

    // 0x2989181089e87f88: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t423;
    *(uint8_t*)0x2989181089e87f88 = t423;

    // 0x2989181089e87f8a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t424;
    *(uint8_t*)0x2989181089e87f88 = t424;

    // 0x2989181089e87f8c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t425;
    *(uint8_t*)0x2989181089e87f88 = t425;

    // 0x2989181089e87f8e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t426;
    *(uint8_t*)0x2989181089e87f88 = t426;

    // 0x2989181089e87f90: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t427;
    *(uint8_t*)0x2989181089e87f88 = t427;

    // 0x2989181089e87f92: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t428;
    *(uint8_t*)0x2989181089e87f88 = t428;

    // 0x2989181089e87f94: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t429;
    *(uint8_t*)0x2989181089e87f88 = t429;

    // 0x2989181089e87f96: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t430;
    *(uint8_t*)0x2989181089e87f88 = t430;

    // 0x2989181089e87f98: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t431;
    *(uint8_t*)0x2989181089e87f88 = t431;

    // 0x2989181089e87f9a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t432;
    *(uint8_t*)0x2989181089e87f88 = t432;

    // 0x2989181089e87f9c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t433;
    *(uint8_t*)0x2989181089e87f88 = t433;

    // 0x2989181089e87f9e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t434;
    *(uint8_t*)0x2989181089e87f88 = t434;

    // 0x2989181089e87fa0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t435;
    *(uint8_t*)0x2989181089e87f88 = t435;

    // 0x2989181089e87fa2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t436;
    *(uint8_t*)0x2989181089e87f88 = t436;

    // 0x2989181089e87fa4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t437;
    *(uint8_t*)0x2989181089e87f88 = t437;

    // 0x2989181089e87fa6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t438;
    *(uint8_t*)0x2989181089e87f88 = t438;

    // 0x2989181089e87fa8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t439;
    *(uint8_t*)0x2989181089e87f88 = t439;

    // 0x2989181089e87faa: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t440;
    *(uint8_t*)0x2989181089e87f88 = t440;

    // 0x2989181089e87fac: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t441;
    *(uint8_t*)0x2989181089e87f88 = t441;

    // 0x2989181089e87fae: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t442;
    *(uint8_t*)0x2989181089e87f88 = t442;

    // 0x2989181089e87fb0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t443;
    *(uint8_t*)0x2989181089e87f88 = t443;

    // 0x2989181089e87fb2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t444;
    *(uint8_t*)0x2989181089e87f88 = t444;

    // 0x2989181089e87fb4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t445;
    *(uint8_t*)0x2989181089e87f88 = t445;

    // 0x2989181089e87fb6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t446;
    *(uint8_t*)0x2989181089e87f88 = t446;

    // 0x2989181089e87fb8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t447;
    *(uint8_t*)0x2989181089e87f88 = t447;

    // 0x2989181089e87fba: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t448;
    *(uint8_t*)0x2989181089e87f88 = t448;

    // 0x2989181089e87fbc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t449;
    *(uint8_t*)0x2989181089e87f88 = t449;

    // 0x2989181089e87fbe: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t450;
    *(uint8_t*)0x2989181089e87f88 = t450;

    // 0x2989181089e87fc0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t451;
    *(uint8_t*)0x2989181089e87f88 = t451;

    // 0x2989181089e87fc2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t452;
    *(uint8_t*)0x2989181089e87f88 = t452;

    // 0x2989181089e87fc4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t453;
    *(uint8_t*)0x2989181089e87f88 = t453;

    // 0x2989181089e87fc6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t454;
    *(uint8_t*)0x2989181089e87f88 = t454;

    // 0x2989181089e87fc8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t455;
    *(uint8_t*)0x2989181089e87f88 = t455;

    // 0x2989181089e87fca: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t456;
    *(uint8_t*)0x2989181089e87f88 = t456;

    // 0x2989181089e87fcc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t457;
    *(uint8_t*)0x2989181089e87f88 = t457;

    // 0x2989181089e87fce: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t458;
    *(uint8_t*)0x2989181089e87f88 = t458;

    // 0x2989181089e87fd0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t459;
    *(uint8_t*)0x2989181089e87f88 = t459;

    // 0x2989181089e87fd2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t460;
    *(uint8_t*)0x2989181089e87f88 = t460;

    // 0x2989181089e87fd4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t461;
    *(uint8_t*)0x2989181089e87f88 = t461;

    // 0x2989181089e87fd6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t462;
    *(uint8_t*)0x2989181089e87f88 = t462;

    // 0x2989181089e87fd8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t463;
    *(uint8_t*)0x2989181089e87f88 = t463;

    // 0x2989181089e87fda: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t464;
    *(uint8_t*)0x2989181089e87f88 = t464;

    // 0x2989181089e87fdc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t465;
    *(uint8_t*)0x2989181089e87f88 = t465;
```
