# Devirtualized pseudocode — chain driver_1404390ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404390ec` |
| seed | `0x8e144032ce3fdd25` |
| insns_emulated | `3681` |
| expected_insns | `1016` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5309c17db550343e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 989 |
| raw mem_writes | 6337 |
| stmts after lifting | 2258 |
| constant-only writes before fold | 1288 |
| constant-only writes after fold  | 1288 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 623 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x13b88257abb86c68
   rdx = 0x5309c17db550201e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5309c17db5503440
```

## CSE common sub-expressions

```
    t1 = (v2883 - v2879)
    t2 = (v2893 - v2835)
    t3 = (v2903 + v2895)
    t4 = (v2835 + v2879)
    t5 = (v2930 + v2926)
    t6 = (v3254 - v2985)
    t7 = (v3256 + v3247)
    t8 = (v3275 - v3165)
    t9 = (v3283 - v3192)
   t10 = (v3299 + v3291)
   t11 = (v2885 - v3446)
   t12 = (v3461 + v3453)
   t13 = (v3488 - v3475)
   t14 = (v3504 + v3496)
   t15 = (v3463 - v3475)
   t16 = (v3446 + v2879)
   t17 = (v3522 + v3475)
   t18 = (v3607 + v2879)
   t19 = (v3683 + v3598)
   t20 = (v5320 ^ v5316)
   t21 = (v5322 * v5316)
   t22 = (v5333 >> 0x3c)
   t23 = (v5342 >> 0x20)
   t24 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t25 = (v5351 ^ v5329)
   t26 = (v5367 ^ v5365)
   t27 = (v5369 * v5365)
   t28 = (v5380 >> 0x3c)
   t29 = (v5389 >> 0x20)
   t30 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t31 = (v5358 * v5316)
   t32 = (v5398 ^ v5376)
   t33 = (v5409 * v5365)
   t34 = (v5416 ^ v5405)
   t35 = (v5429 ^ v5427)
   t36 = (v5431 * v5427)
   t37 = (v5442 >> 0x3c)
   t38 = (v5451 >> 0x20)
   t39 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t40 = (v5467 ^ v5420)
   t41 = (v5460 ^ v5438)
   t42 = (v5476 * v5427)
   t43 = (v5483 ^ v5405)
   t44 = (v5494 ^ v5487)
   t45 = (v5496 | v5469)
   t46 = (v5512 ^ v5510)
   t47 = (v5516 * v5510)
   t48 = (v5527 >> 0x3c)
   t49 = (v5536 >> 0x20)
   t50 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t51 = (v5545 ^ v5523)
   t52 = (v5552 * v5510)
   t53 = (v5559 ^ v5405)
   t54 = (v5570 ^ v5563)
   t55 = (v5572 | v5503)
   t56 = concat(0x0, ((v5622 == 1) ? 0x1 : 0x0))
   t57 = (v5650 ^ v5648)
   t58 = (v5652 * v5648)
   t59 = (v5663 >> 0x3c)
   t60 = (v5672 >> 0x20)
   t61 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
   t62 = (v5681 ^ v5659)
   t63 = (v5688 * v5648)
   t64 = (v5695 ^ v5405)
   t65 = (v5699 - v5308)
   t66 = (v5726 ^ v5722)
   t67 = (v5728 * v5722)
   t68 = (v5739 >> 0x3c)
   t69 = (v5748 >> 0x20)
   t70 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
   t71 = (v5764 + v5714)
   t72 = (v5757 ^ v5735)
   t73 = (v5774 * v5722)
   t74 = (v5787 ^ v5785)
   t75 = (v5789 * v5785)
   t76 = (v5800 >> 0x3c)
   t77 = (v5809 >> 0x20)
   t78 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t79 = (v5818 ^ v5796)
   t80 = (v5825 * v5785)
   t81 = (v5781 ^ v5832)
   t82 = (v5845 ^ v5843)
   t83 = (v5847 * v5843)
   t84 = (v5858 >> 0x3c)
   t85 = (v5867 >> 0x20)
   t86 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
   t87 = (v5883 ^ v5836)
   t88 = (v5876 ^ v5854)
   t89 = (v5892 * v5843)
   t90 = (v5899 ^ v5832)
   t91 = (v5910 ^ v5903)
   t92 = (v5912 | v5885)
   t93 = (v5928 ^ v5926)
   t94 = (v5930 * v5926)
   t95 = (v5941 >> 0x3c)
   t96 = (v5950 >> 0x20)
   t97 = (v5952 >> (zext<64>(extract<7:0>(v5943)) & 0x3f))
   t98 = (v5959 ^ v5937)
   t99 = (v5966 * v5926)
  t100 = (v5973 ^ v5832)
  t101 = (v5984 ^ v5977)
  t102 = (v5986 | v5919)
  t103 = concat(0x0, ((v6059 == 1) ? 0x1 : 0x0))
  t104 = (v5724 ^ v6063)
  t105 = (v6065 * v6063)
  t106 = (v6076 >> 0x3c)
  t107 = (v6085 >> 0x20)
  t108 = (v6087 >> (zext<64>(extract<7:0>(v6078)) & 0x3f))
  t109 = (v6094 ^ v6072)
  t110 = (v6108 * v6063)
  t111 = (v6115 ^ v5832)
  t112 = (v6137 - v5308)
  t113 = (v6171 + v6163)
  t114 = (v6285 - v6277)
  t115 = (v6349 - v6277)
  t116 = (v6488 - v6480)
  t117 = (v6443 - v6480)
  t118 = (v6563 - v6213)
  t119 = (v6565 + v6573)
  t120 = (v6573 - v6579)
  t121 = (v6583 + v6577)
  t122 = (v6591 - v6213)
  t123 = (v6579 + v6213)
  t124 = (v6687 + v6679)
  t125 = (v6731 - v3633)
  t126 = (v6741 + v6733)
  t127 = (v6778 + v6484)
  t128 = (v6924 - v6918)
  t129 = (v6908 - v6918)
  t130 = -(v7377)
  t131 = (v7353 - v7377)
  t132 = zext<?>(v7526)
  t133 = (v7529 - v7397)
  t134 = (v7527 - v7397)
  t135 = (v7622 - v7620)
  t136 = (v7668 + v7666)
  t137 = (v8066 * v8064)
  t138 = (v8072 >> 0x20)
  t139 = (v8081 >> 0x3c)
  t140 = (v8074 >> (zext<64>(extract<7:0>(v8083)) & 0x3f))
  t141 = (v8090 ^ v8068)
  t142 = (v8097 * v8064)
  t143 = (v8104 ^ v8008)
  t144 = concat(extract<63:8>(v8002), vip_ctx_208)
  t145 = (v8119 * v8108)
  t146 = (v8125 ^ v8008)
  t147 = (v8127 ^ v8121)
  t148 = (v8141 * v8108)
  t149 = (v8147 - v8143)
  t150 = extract<63:56>(v2048)
  t151 = extract<55:48>(v2048)
  t152 = extract<47:40>(v2048)
  t153 = extract<39:32>(v2048)
  t154 = extract<31:24>(v2048)
  t155 = extract<23:16>(v2048)
  t156 = extract<15:8>(v2048)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2054)
  t165 = extract<55:48>(v2054)
  t166 = extract<47:40>(v2054)
  t167 = extract<39:32>(v2054)
  t168 = extract<31:24>(v2054)
  t169 = extract<23:16>(v2054)
  t170 = extract<15:8>(v2054)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2056)
  t179 = extract<55:48>(v2056)
  t180 = extract<47:40>(v2056)
  t181 = extract<39:32>(v2056)
  t182 = extract<31:24>(v2056)
  t183 = extract<23:16>(v2056)
  t184 = extract<15:8>(v2056)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2053)
  t193 = extract<55:48>(v2053)
  t194 = extract<47:40>(v2053)
  t195 = extract<39:32>(v2053)
  t196 = extract<31:24>(v2053)
  t197 = extract<23:16>(v2053)
  t198 = extract<15:8>(v2053)
  t199 = extract<63:56>(v2055)
  t200 = extract<55:48>(v2055)
  t201 = extract<47:40>(v2055)
  t202 = extract<39:32>(v2055)
  t203 = extract<31:24>(v2055)
  t204 = extract<23:16>(v2055)
  t205 = extract<15:8>(v2055)
  t206 = extract<63:56>(v2057)
  t207 = extract<55:48>(v2057)
  t208 = extract<47:40>(v2057)
  t209 = extract<39:32>(v2057)
  t210 = extract<31:24>(v2057)
  t211 = extract<23:16>(v2057)
  t212 = extract<15:8>(v2057)
  t213 = extract<63:56>(v2403)
  t214 = extract<55:48>(v2403)
  t215 = extract<47:40>(v2403)
  t216 = extract<39:32>(v2403)
  t217 = extract<31:24>(v2403)
  t218 = extract<23:16>(v2403)
  t219 = extract<15:8>(v2403)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v2805)
  t235 = extract<55:48>(v2805)
  t236 = extract<47:40>(v2805)
  t237 = extract<39:32>(v2805)
  t238 = extract<31:24>(v2805)
  t239 = extract<23:16>(v2805)
  t240 = extract<15:8>(v2805)
  t241 = extract<63:56>(v2818)
  t242 = extract<55:48>(v2818)
  t243 = extract<47:40>(v2818)
  t244 = extract<39:32>(v2818)
  t245 = extract<31:24>(v2818)
  t246 = extract<23:16>(v2818)
  t247 = extract<15:8>(v2818)
  t248 = extract<63:56>(v2946)
  t249 = extract<55:48>(v2946)
  t250 = extract<47:40>(v2946)
  t251 = extract<39:32>(v2946)
  t252 = extract<31:24>(v2946)
  t253 = extract<23:16>(v2946)
  t254 = extract<15:8>(v2946)
  t255 = extract<63:56>(v2959)
  t256 = extract<55:48>(v2959)
  t257 = extract<47:40>(v2959)
  t258 = extract<39:32>(v2959)
  t259 = extract<31:24>(v2959)
  t260 = extract<23:16>(v2959)
  t261 = extract<15:8>(v2959)
  t262 = extract<63:56>(v2987)
  t263 = extract<55:48>(v2987)
  t264 = extract<47:40>(v2987)
  t265 = extract<39:32>(v2987)
  t266 = extract<31:24>(v2987)
  t267 = extract<23:16>(v2987)
  t268 = extract<15:8>(v2987)
  t269 = extract<63:56>(v3013)
  t270 = extract<55:48>(v3013)
  t271 = extract<47:40>(v3013)
  t272 = extract<39:32>(v3013)
  t273 = extract<31:24>(v3013)
  t274 = extract<23:16>(v3013)
  t275 = extract<15:8>(v3013)
  t276 = extract<63:56>(v3026)
  t277 = extract<55:48>(v3026)
  t278 = extract<47:40>(v3026)
  t279 = extract<39:32>(v3026)
  t280 = extract<31:24>(v3026)
  t281 = extract<23:16>(v3026)
  t282 = extract<15:8>(v3026)
  t283 = extract<63:56>(v3039)
  t284 = extract<55:48>(v3039)
  t285 = extract<47:40>(v3039)
  t286 = extract<39:32>(v3039)
  t287 = extract<31:24>(v3039)
  t288 = extract<23:16>(v3039)
  t289 = extract<15:8>(v3039)
  t290 = extract<63:56>(v3052)
  t291 = extract<55:48>(v3052)
  t292 = extract<47:40>(v3052)
  t293 = extract<39:32>(v3052)
  t294 = extract<31:24>(v3052)
  t295 = extract<23:16>(v3052)
  t296 = extract<15:8>(v3052)
  t297 = extract<63:56>(v3065)
  t298 = extract<55:48>(v3065)
  t299 = extract<47:40>(v3065)
  t300 = extract<39:32>(v3065)
  t301 = extract<31:24>(v3065)
  t302 = extract<23:16>(v3065)
  t303 = extract<15:8>(v3065)
  t304 = extract<63:56>(v3714)
  t305 = extract<55:48>(v3714)
  t306 = extract<47:40>(v3714)
  t307 = extract<39:32>(v3714)
  t308 = extract<31:24>(v3714)
  t309 = extract<23:16>(v3714)
  t310 = extract<15:8>(v3714)
  t311 = extract<63:56>(v6119)
  t312 = extract<55:48>(v6119)
  t313 = extract<47:40>(v6119)
  t314 = extract<39:32>(v6119)
  t315 = extract<31:24>(v6119)
  t316 = extract<23:16>(v6119)
  t317 = extract<15:8>(v6119)
  t318 = extract<63:56>(v6544)
  t319 = extract<55:48>(v6544)
  t320 = extract<47:40>(v6544)
  t321 = extract<39:32>(v6544)
  t322 = extract<31:24>(v6544)
  t323 = extract<23:16>(v6544)
  t324 = extract<15:8>(v6544)
  t325 = extract<63:56>(v6782)
  t326 = extract<55:48>(v6782)
  t327 = extract<47:40>(v6782)
  t328 = extract<39:32>(v6782)
  t329 = extract<31:24>(v6782)
  t330 = extract<23:16>(v6782)
  t331 = extract<15:8>(v6782)
  t332 = extract<63:56>(v7166)
  t333 = extract<55:48>(v7166)
  t334 = extract<47:40>(v7166)
  t335 = extract<39:32>(v7166)
  t336 = extract<31:24>(v7166)
  t337 = extract<23:16>(v7166)
  t338 = extract<15:8>(v7166)
  t339 = extract<63:56>(v6723)
  t340 = extract<55:48>(v6723)
  t341 = extract<47:40>(v6723)
  t342 = extract<39:32>(v6723)
  t343 = extract<31:24>(v6723)
  t344 = extract<23:16>(v6723)
  t345 = extract<15:8>(v6723)
  t346 = extract<63:56>(v7190)
  t347 = extract<55:48>(v7190)
  t348 = extract<47:40>(v7190)
  t349 = extract<39:32>(v7190)
  t350 = extract<31:24>(v7190)
  t351 = extract<23:16>(v7190)
  t352 = extract<15:8>(v7190)
  t353 = extract<63:56>(v6990)
  t354 = extract<55:48>(v6990)
  t355 = extract<47:40>(v6990)
  t356 = extract<39:32>(v6990)
  t357 = extract<31:24>(v6990)
  t358 = extract<23:16>(v6990)
  t359 = extract<15:8>(v6990)
  t360 = extract<63:56>(v7334)
  t361 = extract<55:48>(v7334)
  t362 = extract<47:40>(v7334)
  t363 = extract<39:32>(v7334)
  t364 = extract<31:24>(v7334)
  t365 = extract<23:16>(v7334)
  t366 = extract<15:8>(v7334)
  t367 = extract<63:56>(v7463)
  t368 = extract<55:48>(v7463)
  t369 = extract<47:40>(v7463)
  t370 = extract<39:32>(v7463)
  t371 = extract<31:24>(v7463)
  t372 = extract<23:16>(v7463)
  t373 = extract<15:8>(v7463)
  t374 = extract<63:56>(v7507)
  t375 = extract<55:48>(v7507)
  t376 = extract<47:40>(v7507)
  t377 = extract<39:32>(v7507)
  t378 = extract<31:24>(v7507)
  t379 = extract<23:16>(v7507)
  t380 = extract<15:8>(v7507)
  t381 = extract<31:0>(v7482)
  t382 = extract<63:56>(v7601)
  t383 = extract<55:48>(v7601)
  t384 = extract<47:40>(v7601)
  t385 = extract<39:32>(v7601)
  t386 = extract<31:24>(v7601)
  t387 = extract<23:16>(v7601)
  t388 = extract<15:8>(v7601)
  t389 = extract<63:56>(v7972)
  t390 = extract<55:48>(v7972)
  t391 = extract<47:40>(v7972)
  t392 = extract<39:32>(v7972)
  t393 = extract<31:24>(v7972)
  t394 = extract<23:16>(v7972)
  t395 = extract<15:8>(v7972)
  t396 = extract<63:56>(v8002)
  t397 = extract<55:48>(v8002)
  t398 = extract<47:40>(v8002)
  t399 = extract<39:32>(v8002)
  t400 = extract<31:24>(v8002)
  t401 = extract<23:16>(v8002)
  t402 = extract<15:8>(v8002)
  t403 = extract<7:0>(v8143)
  t404 = (0x2 * extract<7:0>(v8143))
  t405 = (0x3 * extract<7:0>(v8143))
  t406 = (0x4 * extract<7:0>(v8143))
  t407 = (0x5 * extract<7:0>(v8143))
  t408 = (0x6 * extract<7:0>(v8143))
  t409 = (0x7 * extract<7:0>(v8143))
  t410 = (0x8 * extract<7:0>(v8143))
  t411 = (0x9 * extract<7:0>(v8143))
  t412 = (0xa * extract<7:0>(v8143))
  t413 = (0xb * extract<7:0>(v8143))
  t414 = (0xc * extract<7:0>(v8143))
  t415 = (0xd * extract<7:0>(v8143))
  t416 = (0xe * extract<7:0>(v8143))
  t417 = (0xf * extract<7:0>(v8143))
  t418 = (0x10 * extract<7:0>(v8143))
  t419 = (0x11 * extract<7:0>(v8143))
  t420 = (0x12 * extract<7:0>(v8143))
  t421 = (0x13 * extract<7:0>(v8143))
  t422 = (0x14 * extract<7:0>(v8143))
  t423 = (0x15 * extract<7:0>(v8143))
  t424 = (0x16 * extract<7:0>(v8143))
  t425 = (0x17 * extract<7:0>(v8143))
  t426 = (0x18 * extract<7:0>(v8143))
  t427 = (0x19 * extract<7:0>(v8143))
  t428 = (0x1a * extract<7:0>(v8143))
  t429 = (0x1b * extract<7:0>(v8143))
  t430 = (0x1c * extract<7:0>(v8143))
  t431 = (0x1d * extract<7:0>(v8143))
  t432 = (0x1e * extract<7:0>(v8143))
  t433 = (0x1f * extract<7:0>(v8143))
  t434 = (0x20 * extract<7:0>(v8143))
  t435 = (0x21 * extract<7:0>(v8143))
  t436 = (0x22 * extract<7:0>(v8143))
  t437 = (0x23 * extract<7:0>(v8143))
  t438 = (0x24 * extract<7:0>(v8143))
  t439 = (0x25 * extract<7:0>(v8143))
  t440 = (0x26 * extract<7:0>(v8143))
  t441 = (0x27 * extract<7:0>(v8143))
  t442 = (0x28 * extract<7:0>(v8143))
  t443 = (0x29 * extract<7:0>(v8143))
  t444 = (0x2a * extract<7:0>(v8143))
  t445 = (0x2b * extract<7:0>(v8143))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401701fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fafc72: mov rbp, rsp
    rbp = v2770;

    // 0x141fafc7c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141fafc87: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141fafc90: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141fafc99: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141fafcce: mov rax, rcx
    rax = v2831;

    // 0x141fafcd4: mov rbx, rdx
    rbx = v2875;

    // 0x141fafcd7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141fafce6: mov rsi, r15
    rsi = v2881;

    // 0x141fafce9: sub rsi, rdx
    rsi = t1;

    // 0x141fafcec: mov rcx, rsi
    rcx = v2885;

    // 0x141fafcef: sub rcx, rdi
    rcx = t2;

    // 0x141fafcfc: add r8, rcx
    r8 = t3;

    // 0x141fafd08: imul r8, rbx
    r8 = v2905;

    // 0x141fafd0c: add rdi, rdx
    rdi = t4;

    // 0x141fafd0f: add rdi, r8
    rdi = t5;

    // 0x141fafd12: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141fafd1b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141fafd2a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141fafd36: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141fafd3e: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141fafd4d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141fafd59: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141fafd65: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141fafd74: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141fafd83: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141fafd92: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141fafdc3: mov r8, r15
    r8 = v2881;

    // 0x141fafdc9: mov rdi, r8
    rdi = v3104;

    // 0x141fafde0: imul r10, rbx
    r10 = v3124;

    // 0x141fafe07: mov r11, r10
    r11 = v3182;

    // 0x141fafe0a: imul r11, rbx
    r11 = v3190;

    // 0x141fafe46: mov rbx, rdx
    rbx = v2879;

    // 0x141fafe49: sub rbx, r14
    rbx = t6;

    // 0x141fafe53: add rbx, r8
    rbx = t7;

    // 0x141fafe56: sub rbx, rdi
    rbx = t8;

    // 0x141fafe59: sub rbx, r11
    rbx = t9;

    // 0x141fafe66: add r8, rbx
    r8 = t10;

    // 0x141fafeb4: sub r10, r8
    r10 = v3377;

    // 0x141fafeb7: add rdi, r8
    rdi = v3393;

    // 0x141fafebe: add rdi, r10
    rdi = v3409;

    // 0x141fafee3: sub rsi, rdi
    rsi = t11;

    // 0x141fafef0: add r8, rsi
    r8 = t12;

    // 0x141fafef3: mov rsi, r8
    rsi = v3463;

    // 0x141fafef6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2877;

    // 0x141fafefa: imul rsi, rbx
    rsi = v3471;

    // 0x141faff0e: sub r9, rsi
    r9 = t13;

    // 0x141faff1b: add r10, r9
    r10 = t14;

    // 0x141faff1e: sub r8, rsi
    r8 = t15;

    // 0x141faff21: add rdi, rdx
    rdi = t16;

    // 0x141faff24: add rdi, rsi
    rdi = t17;

    // 0x141faff2f: sub r8, r10
    r8 = v3514;

    // 0x141faff32: add rdi, r10
    rdi = v3530;

    // 0x141faff39: add rdi, r8
    rdi = v3561;

    // 0x141faff6b: mov r14, qword ptr [rbp - 0x20]
    r14 = v2972;

    // 0x141faffa6: add rdi, rdx
    rdi = t18;

    // 0x141faffa9: add rdi, rsi
    rdi = t19;

    // 0x141faffb4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3013;

    // 0x141faffd6: mov rdi, rax
    rdi = v2873;

    // 0x141faffe9: imul r11, rbx
    r11 = v3757;

    // 0x141fb0017: sub rax, rdx
    rax = v3816;

    // 0x141fb002a: add r11, rdx
    r11 = v3842;

    // 0x141fb0031: add r11, rsi
    r11 = v3850;

    // 0x141fb0062: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3000;

    // 0x141fb0066: mov rcx, rdi
    rcx = v3917;

    // 0x141fb0077: mov rax, rcx
    rax = v3921;

    // 0x141fb007d: mov rsi, rax
    rsi = v3932;

    // 0x141fb009f: mov r8, rdx
    r8 = v3963;

    // 0x141fb00a2: imul r13, rbx
    r13 = v3909;

    // 0x141fb00a6: add rax, rsi
    rax = v3937;

    // 0x141fb00d2: mov r15, rax
    r15 = v3973;

    // 0x141fb00d9: mov r9, rax
    r9 = v3973;

    // 0x141fb0120: mov rdx, rax
    rdx = v3973;

    // 0x141fb019b: mov rax, rdi
    rax = v4350;

    // 0x141fb01bb: mov r14, qword ptr [rbp - 0x30]
    r14 = v3360;

    // 0x141fb01c3: add rax, rcx
    rax = v4406;

    // 0x141fb01d0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3364;

    // 0x141fb01d4: mov r8, rdx
    r8 = v4430;

    // 0x141fb01d7: xor r8, rsi
    r8 = v4428;

    // 0x141fb01de: mov rcx, r8
    rcx = v4441;

    // 0x141fb01e5: mov rdi, r8
    rdi = v4441;

    // 0x141fb01f9: mov r10, rdx
    r10 = v4430;

    // 0x141fb01fc: mov rbx, rdx
    rbx = v4430;

    // 0x141fb01ff: xor r10, r9
    r10 = v4470;

    // 0x141fb0206: mov rcx, r10
    rcx = v4483;

    // 0x141fb020d: mov rdx, r10
    rdx = v4483;

    // 0x141fb023f: mov r8, rbx
    r8 = v4474;

    // 0x141fb0242: xor r8, rdi
    r8 = v4551;

    // 0x141fb0249: mov rcx, r8
    rcx = v4562;

    // 0x141fb0250: mov r9, r8
    r9 = v4562;

    // 0x141fb027b: mov r9, rbx
    r9 = v4474;

    // 0x141fb027e: xor r9, rdi
    r9 = v4618;

    // 0x141fb0285: mov rcx, r9
    rcx = v4629;

    // 0x141fb028c: mov r10, r9
    r10 = v4629;

    // 0x141fb02c0: mov r9, rbx
    r9 = v4474;

    // 0x141fb02c3: xor r9, r8
    r9 = v4701;

    // 0x141fb02ca: mov rcx, r9
    rcx = v4712;

    // 0x141fb02d1: mov r10, r9
    r10 = v4712;

    // 0x141fb0315: mov r10, qword ptr [rbp - 0x48]
    r10 = v3000;

    // 0x141fb0319: mov rdi, r10
    rdi = v4804;

    // 0x141fb031c: xor rdi, rsi
    rdi = v4802;

    // 0x141fb0323: mov rcx, rdi
    rcx = v4815;

    // 0x141fb032a: mov rdx, rdi
    rdx = v4815;

    // 0x141fb0341: mov r9, r10
    r9 = v4804;

    // 0x141fb0344: mov r11, r10
    r11 = v4804;

    // 0x141fb0347: xor r9, r8
    r9 = v4851;

    // 0x141fb034e: mov rcx, r9
    rcx = v4864;

    // 0x141fb0355: mov rdi, r9
    rdi = v4864;

    // 0x141fb0377: mov r8, r10
    r8 = v4804;

    // 0x141fb037a: xor r8, rsi
    r8 = v4915;

    // 0x141fb0381: mov rcx, r8
    rcx = v4926;

    // 0x141fb0388: mov r9, r8
    r9 = v4926;

    // 0x141fb039f: mov r10, rcx
    r10 = v4957;

    // 0x141fb03c0: mov r8, rcx
    r8 = v4997;

    // 0x141fb03ca: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3745;

    // 0x141fb03d8: mov r15, rcx
    r15 = v5017;

    // 0x141fb03db: mov r9, qword ptr [rbp - 0x10]
    r9 = v2877;

    // 0x141fb03f0: sub rsi, rax
    rsi = v5056;

    // 0x141fb03fa: imul rsi, rdi
    rsi = v5066;

    // 0x141fb03fe: mov rcx, r10
    rcx = v4964;

    // 0x141fb0411: mov r8, r11
    r8 = v4855;

    // 0x141fb0414: xor r8, rdi
    r8 = v5089;

    // 0x141fb041b: mov rcx, r8
    rcx = v5100;

    // 0x141fb0422: mov r10, r8
    r10 = v5100;

    // 0x141fb0429: shr r10, cl
    r10 = v5115;

    // 0x141fb0433: mov r8, r9
    r8 = v5036;

    // 0x141fb0455: mov rbx, rcx
    rbx = v5183;

    // 0x141fb0466: mov r10, r11
    r10 = v4855;

    // 0x141fb0469: xor r10, r8
    r10 = v5189;

    // 0x141fb0470: mov rcx, r10
    rcx = v5200;

    // 0x141fb0477: mov r9, r10
    r9 = v5200;

    // 0x141fb049b: add rsi, rax
    rsi = v5074;

    // 0x141fb049e: mov rax, r9
    rax = v5258;

    // 0x141fb04b5: add rdx, rsi
    rdx = v5276;

    // 0x141fb04c2: mov r9, qword ptr [rbp - 0x28]
    r9 = v2946;

    // 0x141fb04c6: mov rdi, r9
    rdi = v5318;

    // 0x141fb04c9: xor rdi, rax
    rdi = t20;

    // 0x141fb04cc: imul rdi, rax
    rdi = t21;

    // 0x141fb04d0: mov rcx, rdi
    rcx = v5329;

    // 0x141fb04d3: shr rcx, 0x3c
    rcx = t22;

    // 0x141fb04d7: mov rsi, rdi
    rsi = v5329;

    // 0x141fb04da: shr rsi, 0x20
    rsi = t23;

    // 0x141fb04de: shr rsi, cl
    rsi = t24;

    // 0x141fb04e1: xor rsi, rdi
    rsi = t25;

    // 0x141fb04ee: mov r10, r9
    r10 = v5318;

    // 0x141fb04f1: xor r10, r8
    r10 = t26;

    // 0x141fb04f4: imul r10, r8
    r10 = t27;

    // 0x141fb04f8: mov rcx, r10
    rcx = v5376;

    // 0x141fb04fb: shr rcx, 0x3c
    rcx = t28;

    // 0x141fb04ff: mov rdi, r10
    rdi = v5376;

    // 0x141fb0502: shr rdi, 0x20
    rdi = t29;

    // 0x141fb0506: shr rdi, cl
    rdi = t30;

    // 0x141fb0509: imul rsi, rax
    rsi = t31;

    // 0x141fb050d: xor rdi, r10
    rdi = t32;

    // 0x141fb0510: imul rdi, r8
    rdi = t33;

    // 0x141fb0514: xor rdi, rsi
    rdi = t34;

    // 0x141fb0521: mov r8, r9
    r8 = v5318;

    // 0x141fb0524: xor r8, rax
    r8 = t35;

    // 0x141fb0527: imul r8, rax
    r8 = t36;

    // 0x141fb052b: mov rcx, r8
    rcx = v5438;

    // 0x141fb052e: shr rcx, 0x3c
    rcx = t37;

    // 0x141fb0532: mov r10, r8
    r10 = v5438;

    // 0x141fb0535: shr r10, 0x20
    r10 = t38;

    // 0x141fb0539: shr r10, cl
    r10 = t39;

    // 0x141fb0546: xor rcx, rdi
    rcx = t40;

    // 0x141fb0549: xor r10, r8
    r10 = t41;

    // 0x141fb054c: imul r10, rax
    r10 = t42;

    // 0x141fb0550: xor r10, rsi
    r10 = t43;

    // 0x141fb055d: xor rdi, r10
    rdi = t44;

    // 0x141fb0560: or rdi, rcx
    rdi = t45;

    // 0x141fb056d: mov r8, r9
    r8 = v5318;

    // 0x141fb0570: mov r11, r9
    r11 = v5318;

    // 0x141fb0573: xor r8, rax
    r8 = t46;

    // 0x141fb0576: imul r8, rax
    r8 = t47;

    // 0x141fb057a: mov rcx, r8
    rcx = v5523;

    // 0x141fb057d: shr rcx, 0x3c
    rcx = t48;

    // 0x141fb0581: mov r10, r8
    r10 = v5523;

    // 0x141fb0584: shr r10, 0x20
    r10 = t49;

    // 0x141fb0588: shr r10, cl
    r10 = t50;

    // 0x141fb058b: xor r10, r8
    r10 = t51;

    // 0x141fb058e: imul r10, rax
    r10 = t52;

    // 0x141fb0592: xor r10, rsi
    r10 = t53;

    // 0x141fb059f: xor rcx, r10
    rcx = t54;

    // 0x141fb05a2: mov r8, qword ptr [rbp - 0x18]
    r8 = v3243;

    // 0x141fb05c5: or rcx, rdi
    rcx = t55;

    // 0x141fb05cd: sete cl
    rcx = t56;

    // 0x141fb05d3: mov r13, rcx
    r13 = v5628;

    // 0x141fb05e4: mov r10, r11
    r10 = v5514;

    // 0x141fb05e7: xor r10, rdi
    r10 = t57;

    // 0x141fb05ea: imul r10, rdi
    r10 = t58;

    // 0x141fb05ee: mov rcx, r10
    rcx = v5659;

    // 0x141fb05f1: shr rcx, 0x3c
    rcx = t59;

    // 0x141fb05f5: mov r8, r10
    r8 = v5659;

    // 0x141fb05f8: shr r8, 0x20
    r8 = t60;

    // 0x141fb05fc: shr r8, cl
    r8 = t61;

    // 0x141fb05ff: xor r8, r10
    r8 = t62;

    // 0x141fb0602: imul r8, rdi
    r8 = t63;

    // 0x141fb0606: xor r8, rsi
    r8 = t64;

    // 0x141fb0609: sub r8, rdx
    r8 = t65;

    // 0x141fb060c: sub r8, rax
    r8 = v5706;

    // 0x141fb0619: mov r12, qword ptr [rbp - 0x90]
    r12 = v2959;

    // 0x141fb0620: mov r11, r12
    r11 = v5724;

    // 0x141fb0623: xor r11, r10
    r11 = t66;

    // 0x141fb0626: imul r11, r10
    r11 = t67;

    // 0x141fb062a: mov rcx, r11
    rcx = v5735;

    // 0x141fb062d: shr rcx, 0x3c
    rcx = t68;

    // 0x141fb0631: mov rsi, r11
    rsi = v5735;

    // 0x141fb0634: shr rsi, 0x20
    rsi = t69;

    // 0x141fb0638: shr rsi, cl
    rsi = t70;

    // 0x141fb0645: add rdi, r8
    rdi = t71;

    // 0x141fb0648: xor rsi, r11
    rsi = t72;

    // 0x141fb064b: imul rsi, r10
    rsi = t73;

    // 0x141fb0659: mov r10, r12
    r10 = v5724;

    // 0x141fb065c: xor r10, r8
    r10 = t74;

    // 0x141fb065f: imul r10, r8
    r10 = t75;

    // 0x141fb0663: mov rcx, r10
    rcx = v5796;

    // 0x141fb0666: shr rcx, 0x3c
    rcx = t76;

    // 0x141fb066a: mov r11, r10
    r11 = v5796;

    // 0x141fb066d: shr r11, 0x20
    r11 = t77;

    // 0x141fb0671: shr r11, cl
    r11 = t78;

    // 0x141fb0674: xor r11, r10
    r11 = t79;

    // 0x141fb0677: imul r11, r8
    r11 = t80;

    // 0x141fb067b: xor rsi, r11
    rsi = t81;

    // 0x141fb0688: mov r10, r12
    r10 = v5724;

    // 0x141fb068b: xor r10, r8
    r10 = t82;

    // 0x141fb068e: imul r10, r8
    r10 = t83;

    // 0x141fb0692: mov rcx, r10
    rcx = v5854;

    // 0x141fb0695: shr rcx, 0x3c
    rcx = t84;

    // 0x141fb0699: mov rbx, r10
    rbx = v5854;

    // 0x141fb069c: shr rbx, 0x20
    rbx = t85;

    // 0x141fb06a0: shr rbx, cl
    rbx = t86;

    // 0x141fb06ad: xor rcx, rsi
    rcx = t87;

    // 0x141fb06b0: xor rbx, r10
    rbx = t88;

    // 0x141fb06b3: imul rbx, r8
    rbx = t89;

    // 0x141fb06b7: xor rbx, r11
    rbx = t90;

    // 0x141fb06c4: xor rsi, rbx
    rsi = t91;

    // 0x141fb06c7: or rsi, rcx
    rsi = t92;

    // 0x141fb06d4: mov r10, r12
    r10 = v5724;

    // 0x141fb06d7: xor r10, r8
    r10 = t93;

    // 0x141fb06da: imul r10, r8
    r10 = t94;

    // 0x141fb06de: mov rcx, r10
    rcx = v5937;

    // 0x141fb06e1: shr rcx, 0x3c
    rcx = t95;

    // 0x141fb06e5: mov rbx, r10
    rbx = v5937;

    // 0x141fb06e8: shr rbx, 0x20
    rbx = t96;

    // 0x141fb06ec: shr rbx, cl
    rbx = t97;

    // 0x141fb06ef: xor rbx, r10
    rbx = t98;

    // 0x141fb06f2: imul rbx, r8
    rbx = t99;

    // 0x141fb06f6: xor rbx, r11
    rbx = t100;

    // 0x141fb0703: xor rcx, rbx
    rcx = t101;

    // 0x141fb070a: mov r8, r14
    r8 = v4414;

    // 0x141fb0710: mov r10, r15
    r10 = v5034;

    // 0x141fb071a: add r13, rdx
    r13 = v5308;

    // 0x141fb0739: or rcx, rsi
    rcx = t102;

    // 0x141fb073c: sete r9b
    r9 = t103;

    // 0x141fb074a: xor r12, rbx
    r12 = t104;

    // 0x141fb074d: imul r12, rbx
    r12 = t105;

    // 0x141fb0751: mov rcx, r12
    rcx = v6072;

    // 0x141fb0754: shr rcx, 0x3c
    rcx = t106;

    // 0x141fb0758: mov rsi, r12
    rsi = v6072;

    // 0x141fb075b: shr rsi, 0x20
    rsi = t107;

    // 0x141fb075f: shr rsi, cl
    rsi = t108;

    // 0x141fb0765: xor rsi, r12
    rsi = t109;

    // 0x141fb0768: imul rsi, rbx
    rsi = t110;

    // 0x141fb076c: xor rsi, r11
    rsi = t111;

    // 0x141fb0776: mov rcx, rsi
    rcx = v6119;

    // 0x141fb0779: sub rcx, rdx
    rcx = t112;

    // 0x141fb077c: sub rcx, rax
    rcx = v6139;

    // 0x141fb077f: sub rcx, rdi
    rcx = v6147;

    // 0x141fb0782: sub rcx, r15
    rcx = v6155;

    // 0x141fb078f: add rax, rcx
    rax = t113;

    // 0x141fb0799: add r13, r15
    r13 = v6181;

    // 0x141fb07a9: mov rsi, rcx
    rsi = v6199;

    // 0x141fb07b6: mov rcx, r10
    rcx = v6001;

    // 0x141fb07bf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3364;

    // 0x141fb07c6: mov rdi, r9
    rdi = v6101;

    // 0x141fb07cd: add rsi, rax
    rsi = v6207;

    // 0x141fb07d4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2913;

    // 0x141fb07d8: sub rsi, rdx
    rsi = v6261;

    // 0x141fb07db: mov r9, qword ptr [rbp - 0x20]
    r9 = v5038;

    // 0x141fb07df: imul rsi, r9
    rsi = v6263;

    // 0x141fb07e3: add rsi, rdx
    rsi = v6273;

    // 0x141fb07e6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x141fb07ea: sub rdx, rsi
    rdx = t114;

    // 0x141fb07ed: mov r12, qword ptr [rbp - 0x80]
    r12 = v5628;

    // 0x141fb07f1: mov rax, r12
    rax = v6295;

    // 0x141fb07f4: mov r14, qword ptr [rbp - 0x10]
    r14 = v5600;

    // 0x141fb07f8: or rax, r14
    rax = v6299;

    // 0x141fb07fb: mov rcx, rax
    rcx = v6301;

    // 0x141fb07fe: mov r15, rax
    r15 = v6301;

    // 0x141fb0805: mov r10, qword ptr [rbp - 0x88]
    r10 = v5229;

    // 0x141fb080c: or rcx, r10
    rcx = v6323;

    // 0x141fb0813: mov rax, rdx
    rax = v6287;

    // 0x141fb081a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3013;

    // 0x141fb081e: sub rcx, rsi
    rcx = t115;

    // 0x141fb0821: add rsi, rax
    rsi = v6277;

    // 0x141fb0824: sub rcx, rax
    rcx = v6351;

    // 0x141fb0827: sub rdx, rax
    rdx = v6287;

    // 0x141fb082a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6030;

    // 0x141fb0832: add rsi, rcx
    rsi = v6359;

    // 0x141fb0835: sub rdx, rcx
    rdx = v6375;

    // 0x141fb0843: add rdx, rsi
    rdx = v6389;

    // 0x141fb084a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x141fb084e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3583;

    // 0x141fb0855: sub rdx, r8
    rdx = v6439;

    // 0x141fb0858: or r10, r9
    r10 = v6271;

    // 0x141fb085b: mov rsi, r10
    rsi = v6451;

    // 0x141fb0862: or rsi, r15
    rsi = v6458;

    // 0x141fb0865: mov rax, rsi
    rax = v6471;

    // 0x141fb0868: imul rax, rdx
    rax = v6443;

    // 0x141fb086c: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3653;

    // 0x141fb0873: mov rcx, r13
    rcx = v6484;

    // 0x141fb0876: sub rcx, r8
    rcx = v6486;

    // 0x141fb0879: sub rcx, rax
    rcx = t116;

    // 0x141fb087c: sub rdx, rax
    rdx = t117;

    // 0x141fb087f: add rax, r8
    rax = v6480;

    // 0x141fb0886: add rax, rcx
    rax = v6512;

    // 0x141fb0889: sub rdx, rcx
    rdx = v6504;

    // 0x141fb0890: add rdx, rax
    rdx = v6524;

    // 0x141fb0897: mov rax, qword ptr [rbp - 0x28]
    rax = v2946;

    // 0x141fb089b: sub rax, r11
    rax = t118;

    // 0x141fb08a8: lea r15, [rax + rcx]
    r15 = t119;

    // 0x141fb08ac: mov rdx, rax
    rdx = v6565;

    // 0x141fb08af: imul r15, r10
    r15 = v6575;

    // 0x141fb08b3: sub rcx, r15
    rcx = t120;

    // 0x141fb08b6: mov rax, rcx
    rax = v6583;

    // 0x141fb08b9: add rcx, rdx
    rcx = t121;

    // 0x141fb08bc: sub rax, r11
    rax = t122;

    // 0x141fb08bf: add r15, r11
    r15 = t123;

    // 0x141fb08d0: add rdi, rax
    rdi = v6601;

    // 0x141fb08d7: add rax, r8
    rax = v6601;

    // 0x141fb08da: sub rax, rdi
    rax = v6635;

    // 0x141fb08dd: sub rcx, rdi
    rcx = v6593;

    // 0x141fb08e0: add r15, rdi
    r15 = v6609;

    // 0x141fb08e7: sub rcx, rax
    rcx = v6651;

    // 0x141fb08ea: add r15, rax
    r15 = v6659;

    // 0x141fb08f7: add r9, r15
    r9 = t124;

    // 0x141fb08fa: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6236;

    // 0x141fb0901: mov rax, r15
    rax = v6697;

    // 0x141fb0904: or rax, rbx
    rax = v6383;

    // 0x141fb090f: add r9, rcx
    r9 = v6689;

    // 0x141fb0912: mov rax, qword ptr [rbp - 0x90]
    rax = v2959;

    // 0x141fb0919: sub rax, qword ptr [rbp - 0xf0]
    rax = t125;

    // 0x141fb092a: add r14, rax
    r14 = t126;

    // 0x141fb0938: mov rax, qword ptr [rbp - 0x58]
    rax = v3330;

    // 0x141fb093c: or rax, rbx
    rax = v6762;

    // 0x141fb093f: or rax, r15
    rax = v6764;

    // 0x141fb0942: imul rax, r14
    rax = v6743;

    // 0x141fb0946: add rax, r13
    rax = t127;

    // 0x141fb094d: mov r10, r13
    r10 = v6484;

    // 0x141fb0950: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3364;

    // 0x141fb0954: mov r14, rdi
    r14 = v6803;

    // 0x141fb0975: and rcx, r8
    rcx = v6827;

    // 0x141fb0992: or rax, rdi
    rax = v6861;

    // 0x141fb0995: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2987;

    // 0x141fb099c: sub rdx, rax
    rdx = v6906;

    // 0x141fb099f: mov rcx, rdx
    rcx = v6908;

    // 0x141fb09a2: imul rcx, rsi
    rcx = v6916;

    // 0x141fb09a6: mov rdi, r10
    rdi = v6801;

    // 0x141fb09a9: sub rdi, rax
    rdi = v6922;

    // 0x141fb09ac: add rax, rcx
    rax = v6918;

    // 0x141fb09af: sub rdi, rcx
    rdi = t128;

    // 0x141fb09b2: sub rdx, rcx
    rdx = t129;

    // 0x141fb09b5: mov r10, qword ptr [rbp - 0x78]
    r10 = v6030;

    // 0x141fb09bd: add rax, rdi
    rax = v6932;

    // 0x141fb09c0: sub rdx, rdi
    rdx = v6948;

    // 0x141fb09c7: add rdx, rax
    rdx = v6962;

    // 0x141fb09ca: mov rdi, rdx
    rdi = v6982;

    // 0x141fb09db: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3000;

    // 0x141fb09f1: mov r14, rsi
    r14 = v7002;

    // 0x141fb09f8: add r14, rcx
    r14 = v6998;

    // 0x141fb0a07: add rax, rsi
    rax = v7022;

    // 0x141fb0a0a: add rax, qword ptr [rbp - 0xe0]
    rax = v4350;

    // 0x141fb0a15: add r13, rsi
    r13 = v7022;

    // 0x141fb0a1c: add r14, rax
    r14 = v7060;

    // 0x141fb0a1f: sub r13, rax
    r13 = v7052;

    // 0x141fb0a26: add r13, r14
    r13 = v7064;

    // 0x141fb0a29: mov rax, qword ptr [rbp - 0xc0]
    rax = v5165;

    // 0x141fb0a3a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3013;

    // 0x141fb0a3e: sub rsi, r14
    rsi = v7103;

    // 0x141fb0a41: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5600;

    // 0x141fb0a45: or rdx, r10
    rdx = v6956;

    // 0x141fb0a55: mov rax, qword ptr [rbp - 0xf8]
    rax = v2673;

    // 0x141fb0a5c: mov r8, qword ptr [rbp - 0x18]
    r8 = v6242;

    // 0x141fb0a63: mov r8, qword ptr [rbp - 0x60]
    r8 = v6420;

    // 0x141fb0a6b: mov r8, qword ptr [rbp - 0x70]
    r8 = v6544;

    // 0x141fb0a77: mov r8, qword ptr [rbp - 0x58]
    r8 = v6782;

    // 0x141fb0a90: mov r13, rax
    r13 = v7138;

    // 0x141fb0a9b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3213;

    // 0x141fb0aa2: or rdi, rbx
    rdi = v7243;

    // 0x141fb0aa5: mov rcx, r15
    rcx = v6697;

    // 0x141fb0aa8: mov r9, qword ptr [rbp - 0x80]
    r9 = v5628;

    // 0x141fb0aac: or rcx, r9
    rcx = v7254;

    // 0x141fb0aaf: or rdi, r10
    rdi = v7245;

    // 0x141fb0ab2: or rdi, rcx
    rdi = v7263;

    // 0x141fb0ab5: or rcx, rdx
    rcx = v7115;

    // 0x141fb0abb: or rcx, rax
    rcx = v7284;

    // 0x141fb0ac2: add rcx, r14
    rcx = v7101;

    // 0x141fb0ad6: imul rax, rdi
    rax = v7316;

    // 0x141fb0ae7: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3026;

    // 0x141fb0aee: imul rcx, rdi
    rcx = v7332;

    // 0x141fb0af9: mov r8, qword ptr [rbp - 0x120]
    r8 = v3039;

    // 0x141fb0b00: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3583;

    // 0x141fb0b07: sub r8, rsi
    r8 = v7349;

    // 0x141fb0b0a: or rdx, r9
    rdx = v7254;

    // 0x141fb0b0d: mov rax, qword ptr [rbp - 0x30]
    rax = v6451;

    // 0x141fb0b11: or rdx, rax
    rdx = v7368;

    // 0x141fb0b14: imul rax, r8
    rax = v7353;

    // 0x141fb0b18: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3431;

    // 0x141fb0b1f: sub rdi, rcx
    rdi = v7332;

    // 0x141fb0b22: mov r11, qword ptr [rbp - 0x20]
    r11 = v5038;

    // 0x141fb0b26: imul rdi, r11
    rdi = v7383;

    // 0x141fb0b2a: add rdi, rcx
    rdi = v7393;

    // 0x141fb0b2d: sub rcx, rsi
    rcx = v7381;

    // 0x141fb0b30: sub rcx, rax
    rcx = t130;

    // 0x141fb0b38: add rsi, rax
    rsi = v7377;

    // 0x141fb0b3b: sub r8, rax
    r8 = t131;

    // 0x141fb0b3e: add rsi, rcx
    rsi = v7425;

    // 0x141fb0b41: sub r8, rcx
    r8 = v7433;

    // 0x141fb0b44: mov rax, r8
    rax = v7449;

    // 0x141fb0b4c: add rax, rsi
    rax = v7441;

    // 0x141fb0b56: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3052;

    // 0x141fb0b5d: mov rax, rcx
    rax = v7482;

    // 0x141fb0b60: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3080;

    // 0x141fb0b67: sub rax, rsi
    rax = v7484;

    // 0x141fb0b6a: or rdx, r15
    rdx = v7370;

    // 0x141fb0b6d: imul rdx, rax
    rdx = v7488;

    // 0x141fb0b71: add rdx, rsi
    rdx = v7503;

    // 0x141fb0b7b: mov eax, ecx
    rax = t132;

    // 0x141fb0b7d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3065;

    // 0x141fb0b84: sub rcx, rdi
    rcx = t133;

    // 0x141fb0b87: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6325;

    // 0x141fb0b8f: sub rax, rdi
    rax = t134;

    // 0x141fb0b92: add rdi, rdx
    rdi = v7397;

    // 0x141fb0b95: sub rax, rdx
    rax = v7545;

    // 0x141fb0b98: sub rcx, rdx
    rcx = v7531;

    // 0x141fb0b9f: add rdi, rax
    rdi = v7553;

    // 0x141fb0ba2: sub rcx, rax
    rcx = v7569;

    // 0x141fb0ba9: add rcx, rdi
    rcx = v7581;

    // 0x141fb0bb3: mov rax, qword ptr [rbp - 0xd8]
    rax = v5258;

    // 0x141fb0bba: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6119;

    // 0x141fb0bc1: sub rdx, rax
    rdx = t135;

    // 0x141fb0bc4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x141fb0bdb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5600;

    // 0x141fb0be3: sub rdx, rcx
    rdx = v7624;

    // 0x141fb0be6: mov r8, rdx
    r8 = v7658;

    // 0x141fb0bf3: add rdx, r8
    rdx = t136;

    // 0x141fb0bf6: add rcx, rax
    rcx = v7634;

    // 0x141fb0c0a: add rax, rdx
    rax = v7688;

    // 0x141fb0c32: mov r8, r11
    r8 = v7391;

    // 0x141fb0c35: imul rax, r11
    rax = v7740;

    // 0x141fb0c43: imul r8, rcx
    r8 = v7748;

    // 0x141fb0c5c: sub r8, rcx
    r8 = v7750;

    // 0x141fb0c70: sub r8, rdx
    r8 = v7768;

    // 0x141fb0c84: sub r8, rsi
    r8 = v7790;

    // 0x141fb0c98: sub r8, rdi
    r8 = v7812;

    // 0x141fb0c9b: mov r9, r8
    r9 = v7834;

    // 0x141fb0cb6: add rax, rcx
    rax = v7858;

    // 0x141fb0cb9: add rax, rdx
    rax = v7866;

    // 0x141fb0cbc: add rax, rsi
    rax = v7874;

    // 0x141fb0cbf: add rax, rdi
    rax = v7882;

    // 0x141fb0cc2: add rax, r8
    rax = v7890;

    // 0x141fb0cd6: mov r12, r13
    r12 = v7225;

    // 0x141fb0ce0: pop rbp
    rbp = v2057;

    // 0x14043044a: mov rsp, r12
    rsp = v7924;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7153;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7166;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6723;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7190;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6990;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7084;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7297;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7334;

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
    rbx = v7463;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7507;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7601;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140022300: mov rax, rcx
    rax = v7952;

    // 0x140022303: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14002230d: mov r9, rdx
    r9 = v8008;

    // 0x140022310: imul r9, r8
    r9 = t137;

    // 0x140022314: mov r10, r9
    r10 = v8068;

    // 0x140022317: shr r10, 0x20
    r10 = t138;

    // 0x14002231b: mov rcx, r9
    rcx = v8068;

    // 0x14002231e: shr rcx, 0x3c
    rcx = t139;

    // 0x140022322: shr r10, cl
    r10 = t140;

    // 0x140022325: xor r10, r9
    r10 = t141;

    // 0x140022328: imul r10, r8
    r10 = t142;

    // 0x14002232c: xor r10, rdx
    r10 = t143;

    // 0x14002232f: mov bl, byte ptr [rax + 8]
    rbx = t144;

    // 0x140022332: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140022345: imul rax, r10
    rax = t145;

    // 0x140022353: xor rcx, rdx
    rcx = t146;

    // 0x140022356: xor rcx, rax
    rcx = t147;

    // 0x140022363: imul rax, r10
    rax = t148;

    // 0x14002236e: sub rdx, rax
    rdx = t149;

    // 0x140022371: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee77 = t157;
    *(uint8_t*)0x7fff001fee76 = t158;
    *(uint8_t*)0x7fff001fee75 = t159;
    *(uint8_t*)0x7fff001fee74 = t160;
    *(uint8_t*)0x7fff001fee73 = t161;
    *(uint8_t*)0x7fff001fee72 = t162;
    *(uint8_t*)0x7fff001fee71 = t163;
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
    *(uint8_t*)0x7fff001fee97 = t164;
    *(uint8_t*)0x7fff001fee96 = t165;
    *(uint8_t*)0x7fff001fee95 = t166;
    *(uint8_t*)0x7fff001fee94 = t167;
    *(uint8_t*)0x7fff001fee93 = t168;
    *(uint8_t*)0x7fff001fee92 = t169;
    *(uint8_t*)0x7fff001fee91 = t170;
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
    *(uint8_t*)0x7fff001feecf = t171;
    *(uint8_t*)0x7fff001feece = t172;
    *(uint8_t*)0x7fff001feecd = t173;
    *(uint8_t*)0x7fff001feecc = t174;
    *(uint8_t*)0x7fff001feecb = t175;
    *(uint8_t*)0x7fff001feeca = t176;
    *(uint8_t*)0x7fff001feec9 = t177;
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
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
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
    *(uint8_t*)0x7fff001fef2f = t185;
    *(uint8_t*)0x7fff001fef2e = t186;
    *(uint8_t*)0x7fff001fef2d = t187;
    *(uint8_t*)0x7fff001fef2c = t188;
    *(uint8_t*)0x7fff001fef2b = t189;
    *(uint8_t*)0x7fff001fef2a = t190;
    *(uint8_t*)0x7fff001fef29 = t191;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t192;
    *(uint8_t*)0x7fff001fef3e = t193;
    *(uint8_t*)0x7fff001fef3d = t194;
    *(uint8_t*)0x7fff001fef3c = t195;
    *(uint8_t*)0x7fff001fef3b = t196;
    *(uint8_t*)0x7fff001fef3a = t197;
    *(uint8_t*)0x7fff001fef39 = t198;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef97 = t213;
    *(uint8_t*)0x7fff001fef96 = t214;
    *(uint8_t*)0x7fff001fef95 = t215;
    *(uint8_t*)0x7fff001fef94 = t216;
    *(uint8_t*)0x7fff001fef93 = t217;
    *(uint8_t*)0x7fff001fef92 = t218;
    *(uint8_t*)0x7fff001fef91 = t219;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t220;
    *(uint8_t*)0x7fff001fef9e = t221;
    *(uint8_t*)0x7fff001fef9d = t222;
    *(uint8_t*)0x7fff001fef9c = t223;
    *(uint8_t*)0x7fff001fef9b = t224;
    *(uint8_t*)0x7fff001fef9a = t225;
    *(uint8_t*)0x7fff001fef99 = t226;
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
    *(uint8_t*)0x7fff001fefb7 = t227;
    *(uint8_t*)0x7fff001fefb6 = t228;
    *(uint8_t*)0x7fff001fefb5 = t229;
    *(uint8_t*)0x7fff001fefb4 = t230;
    *(uint8_t*)0x7fff001fefb3 = t231;
    *(uint8_t*)0x7fff001fefb2 = t232;
    *(uint8_t*)0x7fff001fefb1 = t233;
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

    // 0x140439103: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017020c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017021d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fafc71: push rbp
    *(uint8_t*)0x7fff001fee37 = t206;
    *(uint8_t*)0x7fff001fee36 = t207;
    *(uint8_t*)0x7fff001fee35 = t208;
    *(uint8_t*)0x7fff001fee34 = t209;
    *(uint8_t*)0x7fff001fee33 = t210;
    *(uint8_t*)0x7fff001fee32 = t211;
    *(uint8_t*)0x7fff001fee31 = t212;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fafc80: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xf9;
    *(uint8_t*)0x7fff001fed8e = 0x96;
    *(uint8_t*)0x7fff001fed8d = 0xaa;
    *(uint8_t*)0x7fff001fed8c = 0x64;
    *(uint8_t*)0x7fff001fed8b = 0x6;
    *(uint8_t*)0x7fff001fed8a = 0xba;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141fafc8c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t234;
    *(uint8_t*)0x7fff001fedd6 = t235;
    *(uint8_t*)0x7fff001fedd5 = t236;
    *(uint8_t*)0x7fff001fedd4 = t237;
    *(uint8_t*)0x7fff001fedd3 = t238;
    *(uint8_t*)0x7fff001fedd2 = t239;
    *(uint8_t*)0x7fff001fedd1 = t240;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141fafc95: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t241;
    *(uint8_t*)0x7fff001fedc6 = t242;
    *(uint8_t*)0x7fff001fedc5 = t243;
    *(uint8_t*)0x7fff001fedc4 = t244;
    *(uint8_t*)0x7fff001fedc3 = t245;
    *(uint8_t*)0x7fff001fedc2 = t246;
    *(uint8_t*)0x7fff001fedc1 = t247;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141fafcb8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x13ead003af5e86bd;

    // 0x141fafcbb: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141fafccb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x13ead003af5e86be;

    // 0x141fafd04: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2913;

    // 0x141fafd17: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t248;
    *(uint8_t*)0x7fff001fee0e = t249;
    *(uint8_t*)0x7fff001fee0d = t250;
    *(uint8_t*)0x7fff001fee0c = t251;
    *(uint8_t*)0x7fff001fee0b = t252;
    *(uint8_t*)0x7fff001fee0a = t253;
    *(uint8_t*)0x7fff001fee09 = t254;
    *(uint64_t*)0x7fff001fee08 = v2946;

    // 0x141fafd23: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t255;
    *(uint8_t*)0x7fff001feda6 = t256;
    *(uint8_t*)0x7fff001feda5 = t257;
    *(uint8_t*)0x7fff001feda4 = t258;
    *(uint8_t*)0x7fff001feda3 = t259;
    *(uint8_t*)0x7fff001feda2 = t260;
    *(uint8_t*)0x7fff001feda1 = t261;
    *(uint64_t*)0x7fff001feda0 = v2959;

    // 0x141fafd32: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2972;

    // 0x141fafd46: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t262;
    *(uint8_t*)0x7fff001fed36 = t263;
    *(uint8_t*)0x7fff001fed35 = t264;
    *(uint8_t*)0x7fff001fed34 = t265;
    *(uint8_t*)0x7fff001fed33 = t266;
    *(uint8_t*)0x7fff001fed32 = t267;
    *(uint8_t*)0x7fff001fed31 = t268;
    *(uint64_t*)0x7fff001fed30 = v2987;

    // 0x141fafd55: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3000;

    // 0x141fafd61: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t269;
    *(uint8_t*)0x7fff001fedce = t270;
    *(uint8_t*)0x7fff001fedcd = t271;
    *(uint8_t*)0x7fff001fedcc = t272;
    *(uint8_t*)0x7fff001fedcb = t273;
    *(uint8_t*)0x7fff001fedca = t274;
    *(uint8_t*)0x7fff001fedc9 = t275;
    *(uint64_t*)0x7fff001fedc8 = v3013;

    // 0x141fafd6d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t276;
    *(uint8_t*)0x7fff001fed1e = t277;
    *(uint8_t*)0x7fff001fed1d = t278;
    *(uint8_t*)0x7fff001fed1c = t279;
    *(uint8_t*)0x7fff001fed1b = t280;
    *(uint8_t*)0x7fff001fed1a = t281;
    *(uint8_t*)0x7fff001fed19 = t282;
    *(uint64_t*)0x7fff001fed18 = v3026;

    // 0x141fafd7c: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t283;
    *(uint8_t*)0x7fff001fed16 = t284;
    *(uint8_t*)0x7fff001fed15 = t285;
    *(uint8_t*)0x7fff001fed14 = t286;
    *(uint8_t*)0x7fff001fed13 = t287;
    *(uint8_t*)0x7fff001fed12 = t288;
    *(uint8_t*)0x7fff001fed11 = t289;
    *(uint64_t*)0x7fff001fed10 = v3039;

    // 0x141fafd8b: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t290;
    *(uint8_t*)0x7fff001fed06 = t291;
    *(uint8_t*)0x7fff001fed05 = t292;
    *(uint8_t*)0x7fff001fed04 = t293;
    *(uint8_t*)0x7fff001fed03 = t294;
    *(uint8_t*)0x7fff001fed02 = t295;
    *(uint8_t*)0x7fff001fed01 = t296;
    *(uint64_t*)0x7fff001fed00 = v3052;

    // 0x141fafd9a: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t297;
    *(uint8_t*)0x7fff001fecfe = t298;
    *(uint8_t*)0x7fff001fecfd = t299;
    *(uint8_t*)0x7fff001fecfc = t300;
    *(uint8_t*)0x7fff001fecfb = t301;
    *(uint8_t*)0x7fff001fecfa = t302;
    *(uint8_t*)0x7fff001fecf9 = t303;
    *(uint64_t*)0x7fff001fecf8 = v3065;

    // 0x141fafdaf: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3080;

    // 0x141fafddc: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x141fafe1a: cmp rax, r8
    *(bytes<0>*)<sym> = 0xfc0cfefe61a5c6f3;

    // 0x141fafe20: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3213;

    // 0x141fafe33: cmp rax, r8
    *(bytes<0>*)<sym> = 0xfc0cfefe61a5c6f4;

    // 0x141fafe4c: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2985;

    // 0x141fafe7a: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xb67ea7c7c68ad241;

    // 0x141fafe81: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3330;

    // 0x141fafe92: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xb67ea7c7c68ad242;

    // 0x141fafea7: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3364;

    // 0x141fafecf: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3431;

    // 0x141faff27: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3243;

    // 0x141faff4a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3583;

    // 0x141faff87: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xc2;
    *(uint8_t*)0x7fff001fed46 = 0xf5;
    *(uint8_t*)0x7fff001fed45 = 0x4e;
    *(uint8_t*)0x7fff001fed44 = 0x7c;
    *(uint8_t*)0x7fff001fed43 = 0x1c;
    *(uint8_t*)0x7fff001fed42 = 0x95;
    *(uint8_t*)0x7fff001fed41 = 0x2;
    *(uint64_t*)0x7fff001fed40 = v3633;

    // 0x141faff9b: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x1f;
    *(uint8_t*)0x7fff001fed4e = 0x4e;
    *(uint8_t*)0x7fff001fed4d = 0x2c;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0xb0;
    *(uint8_t*)0x7fff001fed4a = 0xa;
    *(uint8_t*)0x7fff001fed49 = 0x16;
    *(uint64_t*)0x7fff001fed48 = v3653;

    // 0x141faffa2: mov qword ptr [r8 + r15], r9
    *(uint64_t*)0x7fff001fecf0 = v3653;

    // 0x141faffb0: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3360;

    // 0x141faffb8: mov qword ptr [rdi + r15], rdx
    *(uint8_t*)0x7fff001fecf7 = t304;
    *(uint8_t*)0x7fff001fecf6 = t305;
    *(uint8_t*)0x7fff001fecf5 = t306;
    *(uint8_t*)0x7fff001fecf4 = t307;
    *(uint8_t*)0x7fff001fecf3 = t308;
    *(uint8_t*)0x7fff001fecf2 = t309;
    *(uint8_t*)0x7fff001fecf1 = t310;
    *(uint64_t*)0x7fff001fecf0 = v3714;

    // 0x141fb003e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3745;

    // 0x141fb00e9: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb00ee: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141fb00f8: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0139: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb013f: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0153: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0160: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb018a: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xc7;
    *(uint8_t*)0x7fff001fed56 = 0x76;
    *(uint8_t*)0x7fff001fed55 = 0xea;
    *(uint8_t*)0x7fff001fed54 = 0x95;
    *(uint8_t*)0x7fff001fed53 = 0x33;
    *(uint8_t*)0x7fff001fed52 = 0xc5;
    *(uint8_t*)0x7fff001fed51 = 0xc3;
    *(uint64_t*)0x7fff001fed50 = v4350;

    // 0x141fb02e5: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x22;
    *(uint64_t*)0x7fff001ff008 = v4420;

    // 0x141fb02ff: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x923c40634f59fb8e;

    // 0x141fb03a2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x53;
    *(uint8_t*)0x7fff001fed6e = 0x58;
    *(uint8_t*)0x7fff001fed6d = 0x68;
    *(uint8_t*)0x7fff001fed6c = 0x6a;
    *(uint8_t*)0x7fff001fed6b = 0x18;
    *(uint8_t*)0x7fff001fed6a = 0xab;
    *(uint8_t*)0x7fff001fed69 = 0x82;
    *(uint64_t*)0x7fff001fed68 = v4957;

    // 0x141fb03c3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x8d;
    *(uint8_t*)0x7fff001fed66 = 0x67;
    *(uint8_t*)0x7fff001fed65 = 0xd3;
    *(uint8_t*)0x7fff001fed64 = 0xe3;
    *(uint8_t*)0x7fff001fed63 = 0x82;
    *(uint8_t*)0x7fff001fed62 = 0x4b;
    *(uint8_t*)0x7fff001fed61 = 0x7d;
    *(uint64_t*)0x7fff001fed60 = v4997;

    // 0x141fb03d3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x141fb03e2: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5038;

    // 0x141fb044b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xf9;
    *(uint8_t*)0x7fff001fed76 = 0x5c;
    *(uint8_t*)0x7fff001fed75 = 0x23;
    *(uint8_t*)0x7fff001fed74 = 0xe1;
    *(uint8_t*)0x7fff001fed73 = 0xce;
    *(uint8_t*)0x7fff001fed72 = 0x7a;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v5165;

    // 0x141fb0483: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5229;

    // 0x141fb0494: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x40;
    *(uint8_t*)0x7fff001fed5e = 0x6f;
    *(uint8_t*)0x7fff001fed5d = 0xe8;
    *(uint8_t*)0x7fff001fed5c = 0x91;
    *(uint8_t*)0x7fff001fed5b = 0x15;
    *(uint8_t*)0x7fff001fed5a = 0xaf;
    *(uint8_t*)0x7fff001fed59 = 0x8d;
    *(uint64_t*)0x7fff001fed58 = v5258;

    // 0x141fb05bd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5600;

    // 0x141fb05d6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5628;

    // 0x141fb072e: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6030;

    // 0x141fb076f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t311;
    *(uint8_t*)0x7fff001fed7e = t312;
    *(uint8_t*)0x7fff001fed7d = t313;
    *(uint8_t*)0x7fff001fed7c = t314;
    *(uint8_t*)0x7fff001fed7b = t315;
    *(uint8_t*)0x7fff001fed7a = t316;
    *(uint8_t*)0x7fff001fed79 = t317;
    *(uint64_t*)0x7fff001fed78 = v6119;

    // 0x141fb07d0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xb4;
    *(uint8_t*)0x7fff001fee1e = 0x6a;
    *(uint8_t*)0x7fff001fee1d = 0xb1;
    *(uint8_t*)0x7fff001fee1c = 0x50;
    *(uint8_t*)0x7fff001fee1b = 0x8e;
    *(uint8_t*)0x7fff001fee1a = 0x1b;
    *(uint8_t*)0x7fff001fee19 = 0xd1;
    *(uint64_t*)0x7fff001fee18 = v6242;

    // 0x141fb0801: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6301;

    // 0x141fb080f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6325;

    // 0x141fb083c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6236;

    // 0x141fb0846: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v6420;

    // 0x141fb085e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6451;

    // 0x141fb0893: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t318;
    *(uint8_t*)0x7fff001fedc6 = t319;
    *(uint8_t*)0x7fff001fedc5 = t320;
    *(uint8_t*)0x7fff001fedc4 = t321;
    *(uint8_t*)0x7fff001fedc3 = t322;
    *(uint8_t*)0x7fff001fedc2 = t323;
    *(uint8_t*)0x7fff001fedc1 = t324;
    *(uint64_t*)0x7fff001fedc0 = v6544;

    // 0x141fb0907: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6701;

    // 0x141fb0949: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t325;
    *(uint8_t*)0x7fff001fedde = t326;
    *(uint8_t*)0x7fff001feddd = t327;
    *(uint8_t*)0x7fff001feddc = t328;
    *(uint8_t*)0x7fff001feddb = t329;
    *(uint8_t*)0x7fff001fedda = t330;
    *(uint8_t*)0x7fff001fedd9 = t331;
    *(uint64_t*)0x7fff001fedd8 = v6782;

    // 0x141fb097a: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0986: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6829;

    // 0x141fb0a60: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = 0xb4;
    *(uint8_t*)0x7fff001fee46 = 0x6a;
    *(uint8_t*)0x7fff001fee45 = 0xb1;
    *(uint8_t*)0x7fff001fee44 = 0x50;
    *(uint8_t*)0x7fff001fee43 = 0x8e;
    *(uint8_t*)0x7fff001fee42 = 0x1b;
    *(uint8_t*)0x7fff001fee41 = 0xd1;
    *(uint64_t*)0x7fff001fee40 = v7140;

    // 0x141fb0a67: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v7153;

    // 0x141fb0a6f: mov qword ptr [rax + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
    *(uint64_t*)0x7fff001fee70 = v7166;

    // 0x141fb0a73: mov qword ptr [rax + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t339;
    *(uint8_t*)0x7fff001fee96 = t340;
    *(uint8_t*)0x7fff001fee95 = t341;
    *(uint8_t*)0x7fff001fee94 = t342;
    *(uint8_t*)0x7fff001fee93 = t343;
    *(uint8_t*)0x7fff001fee92 = t344;
    *(uint8_t*)0x7fff001fee91 = t345;
    *(uint64_t*)0x7fff001fee90 = v6723;

    // 0x141fb0a7b: mov qword ptr [rax + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t346;
    *(uint8_t*)0x7fff001feece = t347;
    *(uint8_t*)0x7fff001feecd = t348;
    *(uint8_t*)0x7fff001feecc = t349;
    *(uint8_t*)0x7fff001feecb = t350;
    *(uint8_t*)0x7fff001feeca = t351;
    *(uint8_t*)0x7fff001feec9 = t352;
    *(uint64_t*)0x7fff001feec8 = v7190;

    // 0x141fb0a82: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t353;
    *(uint8_t*)0x7fff001fef2e = t354;
    *(uint8_t*)0x7fff001fef2d = t355;
    *(uint8_t*)0x7fff001fef2c = t356;
    *(uint8_t*)0x7fff001fef2b = t357;
    *(uint8_t*)0x7fff001fef2a = t358;
    *(uint8_t*)0x7fff001fef29 = t359;
    *(uint64_t*)0x7fff001fef28 = v6990;

    // 0x141fb0a89: mov qword ptr [rax + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7084;

    // 0x141fb0ac5: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7297;

    // 0x141fb0af2: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
    *(uint64_t*)0x7fff001fef40 = v7334;

    // 0x141fb0b4f: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v7463;

    // 0x141fb0b74: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
    *(uint64_t*)0x7fff001fef98 = v7507;

    // 0x141fb0b7b: mov eax, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x141fb0bac: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
    *(uint64_t*)0x7fff001fefb0 = v7601;

    // 0x141fb0c0d: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xb5;
    *(uint8_t*)0x7fff001fefde = 0x61;
    *(uint8_t*)0x7fff001fefdd = 0x6e;
    *(uint8_t*)0x7fff001fefdc = 0xb4;
    *(uint8_t*)0x7fff001fefdb = 0x6e;
    *(uint8_t*)0x7fff001fefda = 0xc7;
    *(uint8_t*)0x7fff001fefd9 = 0xd1;
    *(uint64_t*)0x7fff001fefd8 = v7700;

    // 0x141fb0c21: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3c;
    *(uint8_t*)0x7fff001fefe6 = 0xd2;
    *(uint8_t*)0x7fff001fefe5 = 0xd1;
    *(uint8_t*)0x7fff001fefe4 = 0x8a;
    *(uint8_t*)0x7fff001fefe3 = 0x99;
    *(uint8_t*)0x7fff001fefe2 = 0xcf;
    *(uint8_t*)0x7fff001fefe1 = 0x3f;
    *(uint64_t*)0x7fff001fefe0 = v7721;

    // 0x14043044d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x140430452;

    // 0x14043045a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x14043045e;

    // 0x1400222fa: push rsi
    *(uint8_t*)0x7fff001feff7 = t389;
    *(uint8_t*)0x7fff001feff6 = t390;
    *(uint8_t*)0x7fff001feff5 = t391;
    *(uint8_t*)0x7fff001feff4 = t392;
    *(uint8_t*)0x7fff001feff3 = t393;
    *(uint8_t*)0x7fff001feff2 = t394;
    *(uint8_t*)0x7fff001feff1 = t395;
    *(uint64_t*)0x7fff001feff0 = v7972;

    // 0x1400222fb: push rbx
    *(uint8_t*)0x7fff001fefef = t396;
    *(uint8_t*)0x7fff001fefee = t397;
    *(uint8_t*)0x7fff001fefed = t398;
    *(uint8_t*)0x7fff001fefec = t399;
    *(uint8_t*)0x7fff001fefeb = t400;
    *(uint8_t*)0x7fff001fefea = t401;
    *(uint8_t*)0x7fff001fefe9 = t402;
    *(uint64_t*)0x7fff001fefe8 = v8002;

    // 0x140022371: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x23;
    *(uint64_t*)0x7fff001fefb8 = 0x140022373;

    // 0x5309c17db550201e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x5309c17db5502020: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x5309c17db5502022: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x5309c17db5502024: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x5309c17db5502026: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x5309c17db5502028: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x5309c17db550202a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x5309c17db550202c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x5309c17db550202e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x5309c17db5502030: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x5309c17db5502032: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x5309c17db5502034: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x5309c17db5502036: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x5309c17db5502038: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x5309c17db550203a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x5309c17db550203c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x5309c17db550203e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x5309c17db5502040: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x5309c17db5502042: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x5309c17db5502044: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x5309c17db5502046: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x5309c17db5502048: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x5309c17db550204a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x5309c17db550204c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x5309c17db550204e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x5309c17db5502050: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x5309c17db5502052: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x5309c17db5502054: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x5309c17db5502056: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x5309c17db5502058: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x5309c17db550205a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x5309c17db550205c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x5309c17db550205e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x5309c17db5502060: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x5309c17db5502062: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x5309c17db5502064: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x5309c17db5502066: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x5309c17db5502068: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x5309c17db550206a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x5309c17db550206c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x5309c17db550206e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x5309c17db5502070: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x5309c17db5502072: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;
```
