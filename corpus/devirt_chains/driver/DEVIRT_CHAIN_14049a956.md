# Devirtualized pseudocode — chain driver_14049a956

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049a956` |
| seed | `0xbde3bc79173d9537` |
| insns_emulated | `4000` |
| expected_insns | `1298` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfb6a056462ee4ca2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1237 |
| raw mem_writes | 6691 |
| stmts after lifting | 2794 |
| constant-only writes before fold | 1594 |
| constant-only writes after fold  | 1594 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 864 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.03 |

## Final register state (meta.final_regs)

```
   rax = 0xfb6a056462ee3840
   rcx = 0x20756befa2153d42
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xfb6a056462ee4ca4
```

## CSE common sub-expressions

```
    t1 = (v2927 * v2805)
    t2 = (v3184 * v3115)
    t3 = (v3128 + v3300)
    t4 = (v4965 ^ v4961)
    t5 = (v4967 * v4961)
    t6 = (v4978 >> 0x3c)
    t7 = (v4987 >> 0x20)
    t8 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
    t9 = (v4996 ^ v4974)
   t10 = (v5014 ^ v5012)
   t11 = (v5016 * v5012)
   t12 = (v5027 >> 0x3c)
   t13 = (v5036 >> 0x20)
   t14 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
   t15 = (v5010 * v4961)
   t16 = (v5045 ^ v5023)
   t17 = (v5056 * v5012)
   t18 = (v5069 ^ v5067)
   t19 = (v5071 * v5067)
   t20 = (v5082 >> 0x3c)
   t21 = (v5091 >> 0x20)
   t22 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t23 = (v5100 ^ v5078)
   t24 = (v5107 * v5067)
   t25 = (v5114 ^ v5063)
   t26 = (v5125 ^ v5118)
   t27 = (v5136 ^ v5134)
   t28 = (v5138 * v5134)
   t29 = (v5149 >> 0x3c)
   t30 = (v5158 >> 0x20)
   t31 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
   t32 = (v5167 ^ v5145)
   t33 = (v5174 * v5134)
   t34 = (v5181 ^ v5063)
   t35 = (v5192 ^ v5185)
   t36 = (v5052 ^ v5063)
   t37 = (v5219 + v5201)
   t38 = (v5194 | v5127)
   t39 = concat(0x0, ((v5241 == 1) ? 0x1 : 0x0))
   t40 = (v5247 ^ v5245)
   t41 = (v5249 * v5245)
   t42 = (v5260 >> 0x3c)
   t43 = (v5269 >> 0x20)
   t44 = (v5271 >> (zext<64>(extract<7:0>(v5262)) & 0x3f))
   t45 = (v5278 ^ v5256)
   t46 = (v5298 * v5245)
   t47 = (v5305 ^ v5063)
   t48 = concat(0x0, ((v5331 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5379)
   t50 = (v5221 * v5380)
   t51 = (v5475 - v5460)
   t52 = (v5498 + v5460)
   t53 = (v5766 - v5773)
   t54 = (v5789 + v5781)
   t55 = (v5927 - v5877)
   t56 = (v5954 - v5877)
   t57 = (v5972 + v5964)
   t58 = (v5986 ^ v5982)
   t59 = (v5988 * v5982)
   t60 = (v5999 >> 0x3c)
   t61 = (v6008 >> 0x20)
   t62 = (v6010 >> (zext<64>(extract<7:0>(v6001)) & 0x3f))
   t63 = (v6017 ^ v5995)
   t64 = (v6033 ^ v6031)
   t65 = (v6035 * v6031)
   t66 = (v6046 >> 0x3c)
   t67 = (v6055 >> 0x20)
   t68 = (v6057 >> (zext<64>(extract<7:0>(v6048)) & 0x3f))
   t69 = (v6024 * v5982)
   t70 = (v6064 ^ v6042)
   t71 = (v6075 * v6031)
   t72 = (v6071 ^ v6082)
   t73 = (v6095 ^ v6093)
   t74 = (v6097 * v6093)
   t75 = (v6108 >> 0x3c)
   t76 = (v6117 >> 0x20)
   t77 = (v6119 >> (zext<64>(extract<7:0>(v6110)) & 0x3f))
   t78 = (v6133 ^ v6086)
   t79 = (v6126 ^ v6104)
   t80 = (v6142 * v6093)
   t81 = (v6149 ^ v6082)
   t82 = (v6160 ^ v6153)
   t83 = (v6162 | v6135)
   t84 = (v6178 ^ v6176)
   t85 = (v6182 * v6176)
   t86 = (v6193 >> 0x3c)
   t87 = (v6202 >> 0x20)
   t88 = (v6204 >> (zext<64>(extract<7:0>(v6195)) & 0x3f))
   t89 = (v6211 ^ v6189)
   t90 = (v6218 * v6176)
   t91 = (v6225 ^ v6082)
   t92 = (v6236 ^ v6229)
   t93 = (v6301 - v6293)
   t94 = (v6238 | v6169)
   t95 = concat(0x0, ((v6340 == 1) ? 0x1 : 0x0))
   t96 = (v6363 ^ v6361)
   t97 = (v6365 * v6361)
   t98 = (v6376 >> 0x3c)
   t99 = (v6385 >> 0x20)
  t100 = (v6387 >> (zext<64>(extract<7:0>(v6378)) & 0x3f))
  t101 = (v6394 ^ v6372)
  t102 = (v6401 * v6361)
  t103 = (v6408 ^ v6082)
  t104 = (v6430 - v5877)
  t105 = (v6464 + v6456)
  t106 = (v6293 + v2792)
  t107 = (v6490 + v6482)
  t108 = (v6569 - v6543)
  t109 = (v6571 * v5380)
  t110 = (v6579 + v6543)
  t111 = (v7200 & v7202)
  t112 = (v7204 + v7204)
  t113 = (v7219 - v7211)
  t114 = (v7229 + v7221)
  t115 = (v7221 + v7239)
  t116 = (v7243 | v7241)
  t117 = (v7231 - v7245)
  t118 = (v7187 - v7262)
  t119 = (v7278 - v7262)
  t120 = (v7280 - v7274)
  t121 = (v7262 + v7274)
  t122 = (v7241 & v7314)
  t123 = (v7252 & v7314)
  t124 = concat(0x0, (((~(v7339) & ~(v7343)) == 1) ? 0x1 : 0x0))
  t125 = (v7254 & v7314)
  t126 = zext<?>(v7362)
  t127 = (v7363 << 0x2a)
  t128 = (v7371 | v7347)
  t129 = (v7378 - v7262)
  t130 = (v7385 - v7274)
  t131 = (v7539 + v7239)
  t132 = (v7543 & v7314)
  t133 = (v7572 - v7564)
  t134 = (v7541 >> 0x2a)
  t135 = (v7202 >> 0x29)
  t136 = zext<?>(v7623)
  t137 = zext<?>(v7639)
  t138 = zext<?>(v7673)
  t139 = zext<?>(v7682)
  t140 = (v7683 << 0x2a)
  t141 = (v7691 | v7316)
  t142 = (v7698 >> 0x23)
  t143 = (v7720 - v7564)
  t144 = (v7943 - v7817)
  t145 = (v7987 + v3318)
  t146 = (v8014 | v8016)
  t147 = (v8016 + v8012)
  t148 = (v8025 - v8018)
  t149 = (v8027 & v8037)
  t150 = (v8062 >> 0x23)
  t151 = zext<?>(v8073)
  t152 = zext<?>(v8089)
  t153 = (v8029 & v8037)
  t154 = zext<?>(v8113)
  t155 = (v8114 << 0x23)
  t156 = (v8122 | v8098)
  t157 = (v8136 - v8129)
  t158 = (v8146 + v8129)
  t159 = (v8280 - v8274)
  t160 = (v8266 - v8300)
  t161 = -(v8300)
  t162 = (v8418 - v8410)
  t163 = (v8428 + v8420)
  t164 = (v8561 - v8554)
  t165 = (v8571 + v8563)
  t166 = (v8594 - v8590)
  t167 = (v8610 + v8602)
  t168 = (v8573 - v8590)
  t169 = (v8590 + v8554)
  t170 = (v8656 + v8648)
  t171 = (v8704 - v8697)
  t172 = (v8714 + v8706)
  t173 = (v8730 + v8724)
  t174 = (v8766 - v8759)
  t175 = (v8768 + v8776)
  t176 = (v8790 - v8786)
  t177 = (v8792 - v8759)
  t178 = (v8800 + v8776)
  t179 = (v8778 - v8786)
  t180 = (v8786 + v8759)
  t181 = (v8856 + v8848)
  t182 = (v9071 - v9073)
  t183 = (v9075 * v9083)
  t184 = (v9085 + v9073)
  t185 = -(v9089)
  t186 = (v9111 - v9089)
  t187 = (v9089 + v9107)
  t188 = (v9113 - v9107)
  t189 = (v9123 - v9107)
  t190 = (v9236 - v9234)
  t191 = (v9246 + v9238)
  t192 = (v9268 - v9260)
  t193 = (v9284 - v9260)
  t194 = (v9304 + v9302)
  t195 = (v9260 + v2792)
  t196 = (v9330 + v9322)
  t197 = (v9365 * v9083)
  t198 = (v9371 * v9083)
  t199 = (v9377 + v9373)
  t200 = (v9373 - v9387)
  t201 = (v9399 + v9391)
  t202 = (v9421 + v9413)
  t203 = (v9443 + v9435)
  t204 = (v9465 + v9457)
  t205 = (v9487 + v9479)
  t206 = (v9367 + v2985)
  t207 = (v9501 + v9387)
  t208 = (v9557 + v9549)
  t209 = (v9559 + v6550)
  t210 = (v9743 * v9741)
  t211 = (v9749 >> 0x20)
  t212 = (v9758 >> 0x3c)
  t213 = (v9751 >> (zext<64>(extract<7:0>(v9760)) & 0x3f))
  t214 = (v9767 ^ v9745)
  t215 = (v9774 * v9741)
  t216 = (v9781 ^ v9657)
  t217 = (v9805 * v9785)
  t218 = (v9811 ^ v9657)
  t219 = (v9813 ^ v9807)
  t220 = (v9785 * v9739)
  t221 = (v9831 - v9827)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2805)
  t307 = extract<55:48>(v2805)
  t308 = extract<47:40>(v2805)
  t309 = extract<39:32>(v2805)
  t310 = extract<31:24>(v2805)
  t311 = extract<23:16>(v2805)
  t312 = extract<15:8>(v2805)
  t313 = extract<63:56>(v2929)
  t314 = extract<55:48>(v2929)
  t315 = extract<47:40>(v2929)
  t316 = extract<39:32>(v2929)
  t317 = extract<31:24>(v2929)
  t318 = extract<23:16>(v2929)
  t319 = extract<15:8>(v2929)
  t320 = extract<63:56>(v2946)
  t321 = extract<55:48>(v2946)
  t322 = extract<47:40>(v2946)
  t323 = extract<39:32>(v2946)
  t324 = extract<31:24>(v2946)
  t325 = extract<23:16>(v2946)
  t326 = extract<15:8>(v2946)
  t327 = extract<63:56>(v2972)
  t328 = extract<55:48>(v2972)
  t329 = extract<47:40>(v2972)
  t330 = extract<39:32>(v2972)
  t331 = extract<31:24>(v2972)
  t332 = extract<23:16>(v2972)
  t333 = extract<15:8>(v2972)
  t334 = extract<63:56>(v2998)
  t335 = extract<55:48>(v2998)
  t336 = extract<47:40>(v2998)
  t337 = extract<39:32>(v2998)
  t338 = extract<31:24>(v2998)
  t339 = extract<23:16>(v2998)
  t340 = extract<15:8>(v2998)
  t341 = extract<63:56>(v3024)
  t342 = extract<55:48>(v3024)
  t343 = extract<47:40>(v3024)
  t344 = extract<39:32>(v3024)
  t345 = extract<31:24>(v3024)
  t346 = extract<23:16>(v3024)
  t347 = extract<15:8>(v3024)
  t348 = extract<63:56>(v3037)
  t349 = extract<55:48>(v3037)
  t350 = extract<47:40>(v3037)
  t351 = extract<39:32>(v3037)
  t352 = extract<31:24>(v3037)
  t353 = extract<23:16>(v3037)
  t354 = extract<15:8>(v3037)
  t355 = extract<63:56>(v3050)
  t356 = extract<55:48>(v3050)
  t357 = extract<47:40>(v3050)
  t358 = extract<39:32>(v3050)
  t359 = extract<31:24>(v3050)
  t360 = extract<23:16>(v3050)
  t361 = extract<15:8>(v3050)
  t362 = extract<63:56>(v3063)
  t363 = extract<55:48>(v3063)
  t364 = extract<47:40>(v3063)
  t365 = extract<39:32>(v3063)
  t366 = extract<31:24>(v3063)
  t367 = extract<23:16>(v3063)
  t368 = extract<15:8>(v3063)
  t369 = extract<63:56>(v3076)
  t370 = extract<55:48>(v3076)
  t371 = extract<47:40>(v3076)
  t372 = extract<39:32>(v3076)
  t373 = extract<31:24>(v3076)
  t374 = extract<23:16>(v3076)
  t375 = extract<15:8>(v3076)
  t376 = extract<63:56>(v3115)
  t377 = extract<55:48>(v3115)
  t378 = extract<47:40>(v3115)
  t379 = extract<39:32>(v3115)
  t380 = extract<31:24>(v3115)
  t381 = extract<23:16>(v3115)
  t382 = extract<15:8>(v3115)
  t383 = extract<15:8>(v2933)
  t384 = extract<15:0>(v2933)
  t385 = extract<63:56>(v3186)
  t386 = extract<55:48>(v3186)
  t387 = extract<47:40>(v3186)
  t388 = extract<39:32>(v3186)
  t389 = extract<31:24>(v3186)
  t390 = extract<23:16>(v3186)
  t391 = extract<15:8>(v3186)
  t392 = extract<15:0>(v3186)
  t393 = extract<63:56>(v3356)
  t394 = extract<55:48>(v3356)
  t395 = extract<47:40>(v3356)
  t396 = extract<39:32>(v3356)
  t397 = extract<31:24>(v3356)
  t398 = extract<23:16>(v3356)
  t399 = extract<15:8>(v3356)
  t400 = extract<63:56>(v5201)
  t401 = extract<55:48>(v5201)
  t402 = extract<47:40>(v5201)
  t403 = extract<39:32>(v5201)
  t404 = extract<31:24>(v5201)
  t405 = extract<23:16>(v5201)
  t406 = extract<15:8>(v5201)
  t407 = (v5309 - v5316)
  t408 = (extract<31:0>(v5335) & extract<31:0>(v5243))
  t409 = extract<63:56>(v5380)
  t410 = extract<55:48>(v5380)
  t411 = extract<47:40>(v5380)
  t412 = extract<39:32>(v5380)
  t413 = extract<31:24>(v5379)
  t414 = extract<23:16>(v5379)
  t415 = extract<15:8>(v5379)
  t416 = extract<63:56>(v6412)
  t417 = extract<55:48>(v6412)
  t418 = extract<47:40>(v6412)
  t419 = extract<39:32>(v6412)
  t420 = extract<31:24>(v6412)
  t421 = extract<23:16>(v6412)
  t422 = extract<15:8>(v6412)
  t423 = extract<63:56>(v6550)
  t424 = extract<55:48>(v6550)
  t425 = extract<47:40>(v6550)
  t426 = extract<39:32>(v6550)
  t427 = extract<31:24>(v6550)
  t428 = extract<23:16>(v6550)
  t429 = extract<15:8>(v6550)
  t430 = extract<63:56>(v6583)
  t431 = extract<55:48>(v6583)
  t432 = extract<47:40>(v6583)
  t433 = extract<39:32>(v6583)
  t434 = extract<31:24>(v6583)
  t435 = extract<23:16>(v6583)
  t436 = extract<15:8>(v6583)
  t437 = (v7316 - v7323)
  t438 = (v7323 - v7347)
  t439 = (extract<31:0>(v7345) - zext<?>(v7356))
  t440 = (extract<31:0>(v7616) & 0x8d02b)
  t441 = (v7558 - v7239)
  t442 = (extract<31:0>(v7609) + zext<?>(v7633))
  t443 = (v7558 - v7316)
  t444 = (v7639 - (v7623 + zext<?>(v7667)))
  t445 = (v7673 + 0x246815)
  t446 = extract<63:56>(v7707)
  t447 = extract<55:48>(v7707)
  t448 = extract<47:40>(v7707)
  t449 = extract<39:32>(v7707)
  t450 = extract<31:24>(v7707)
  t451 = extract<23:16>(v7707)
  t452 = extract<15:8>(v7707)
  t453 = extract<63:56>(v7481)
  t454 = extract<55:48>(v7481)
  t455 = extract<47:40>(v7481)
  t456 = extract<39:32>(v7481)
  t457 = extract<31:24>(v7481)
  t458 = extract<23:16>(v7481)
  t459 = extract<15:8>(v7481)
  t460 = extract<63:56>(v7991)
  t461 = extract<55:48>(v7991)
  t462 = extract<47:40>(v7991)
  t463 = extract<39:32>(v7991)
  t464 = extract<31:24>(v7991)
  t465 = extract<23:16>(v7991)
  t466 = extract<15:8>(v7991)
  t467 = (0x1e7cc011 | extract<31:0>(v8064))
  t468 = (v8048 - v8041)
  t469 = ((0x1e7cc011 + extract<31:0>(v8064)) + zext<?>(v8083))
  t470 = (v8048 - v8098)
  t471 = (v8089 - (v8073 + zext<?>(v8107)))
  t472 = extract<63:56>(v8150)
  t473 = extract<55:48>(v8150)
  t474 = extract<47:40>(v8150)
  t475 = extract<39:32>(v8150)
  t476 = extract<31:24>(v8150)
  t477 = extract<23:16>(v8150)
  t478 = extract<15:8>(v8150)
  t479 = extract<63:56>(v8354)
  t480 = extract<55:48>(v8354)
  t481 = extract<47:40>(v8354)
  t482 = extract<39:32>(v8354)
  t483 = extract<31:24>(v8354)
  t484 = extract<23:16>(v8354)
  t485 = extract<15:8>(v8354)
  t486 = extract<63:56>(v8672)
  t487 = extract<55:48>(v8672)
  t488 = extract<47:40>(v8672)
  t489 = extract<39:32>(v8672)
  t490 = extract<31:24>(v8672)
  t491 = extract<23:16>(v8672)
  t492 = extract<15:8>(v8672)
  t493 = extract<63:56>(v8738)
  t494 = extract<55:48>(v8738)
  t495 = extract<47:40>(v8738)
  t496 = extract<39:32>(v8738)
  t497 = extract<31:24>(v8738)
  t498 = extract<23:16>(v8738)
  t499 = extract<15:8>(v8738)
  t500 = extract<63:56>(v8866)
  t501 = extract<55:48>(v8866)
  t502 = extract<47:40>(v8866)
  t503 = extract<39:32>(v8866)
  t504 = extract<31:24>(v8866)
  t505 = extract<23:16>(v8866)
  t506 = extract<15:8>(v8866)
  t507 = extract<63:56>(v9215)
  t508 = extract<55:48>(v9215)
  t509 = extract<47:40>(v9215)
  t510 = extract<39:32>(v9215)
  t511 = extract<31:24>(v9215)
  t512 = extract<23:16>(v9215)
  t513 = extract<15:8>(v9215)
  t514 = extract<63:56>(v9346)
  t515 = extract<55:48>(v9346)
  t516 = extract<47:40>(v9346)
  t517 = extract<39:32>(v9346)
  t518 = extract<31:24>(v9346)
  t519 = extract<23:16>(v9346)
  t520 = extract<15:8>(v9346)
  t521 = extract<63:56>(v9613)
  t522 = extract<55:48>(v9613)
  t523 = extract<47:40>(v9613)
  t524 = extract<39:32>(v9613)
  t525 = extract<31:24>(v9613)
  t526 = extract<23:16>(v9613)
  t527 = extract<15:8>(v9613)
  t528 = extract<63:56>(v9621)
  t529 = extract<55:48>(v9621)
  t530 = extract<47:40>(v9621)
  t531 = extract<39:32>(v9621)
  t532 = extract<31:24>(v9621)
  t533 = extract<23:16>(v9621)
  t534 = extract<15:8>(v9621)
  t535 = extract<63:56>(v9653)
  t536 = extract<55:48>(v9653)
  t537 = extract<47:40>(v9653)
  t538 = extract<39:32>(v9653)
  t539 = extract<31:24>(v9653)
  t540 = extract<23:16>(v9653)
  t541 = extract<15:8>(v9653)
  t542 = extract<63:56>(v9651)
  t543 = extract<55:48>(v9651)
  t544 = extract<47:40>(v9651)
  t545 = extract<39:32>(v9651)
  t546 = extract<31:24>(v9651)
  t547 = extract<23:16>(v9651)
  t548 = extract<15:8>(v9651)
  t549 = extract<63:56>(v9737)
  t550 = extract<55:48>(v9737)
  t551 = extract<47:40>(v9737)
  t552 = extract<39:32>(v9737)
  t553 = extract<31:24>(v9737)
  t554 = extract<23:16>(v9737)
  t555 = extract<15:8>(v9737)
  t556 = extract<7:0>(v9833)
  t557 = (0x2 * extract<7:0>(v9833))
  t558 = (0x3 * extract<7:0>(v9833))
  t559 = (0x4 * extract<7:0>(v9833))
  t560 = (0x5 * extract<7:0>(v9833))
  t561 = (0x6 * extract<7:0>(v9833))
  t562 = (0x7 * extract<7:0>(v9833))
  t563 = (0x8 * extract<7:0>(v9833))
  t564 = (0x9 * extract<7:0>(v9833))
  t565 = (0xa * extract<7:0>(v9833))
  t566 = (0xb * extract<7:0>(v9833))
  t567 = (0xc * extract<7:0>(v9833))
  t568 = (0xd * extract<7:0>(v9833))
  t569 = (0xe * extract<7:0>(v9833))
  t570 = (0xf * extract<7:0>(v9833))
  t571 = (0x10 * extract<7:0>(v9833))
  t572 = (0x11 * extract<7:0>(v9833))
  t573 = (0x12 * extract<7:0>(v9833))
  t574 = (0x13 * extract<7:0>(v9833))
  t575 = (0x14 * extract<7:0>(v9833))
  t576 = (0x15 * extract<7:0>(v9833))
  t577 = (0x16 * extract<7:0>(v9833))
  t578 = (0x17 * extract<7:0>(v9833))
  t579 = (0x18 * extract<7:0>(v9833))
  t580 = (0x19 * extract<7:0>(v9833))
  t581 = (0x1a * extract<7:0>(v9833))
  t582 = (0x1b * extract<7:0>(v9833))
  t583 = (0x1c * extract<7:0>(v9833))
  t584 = (0x1d * extract<7:0>(v9833))
  t585 = (0x1e * extract<7:0>(v9833))
  t586 = (0x1f * extract<7:0>(v9833))
  t587 = (0x20 * extract<7:0>(v9833))
  t588 = (0x21 * extract<7:0>(v9833))
  t589 = (0x22 * extract<7:0>(v9833))
  t590 = (0x23 * extract<7:0>(v9833))
  t591 = (0x24 * extract<7:0>(v9833))
  t592 = (0x25 * extract<7:0>(v9833))
  t593 = (0x26 * extract<7:0>(v9833))
  t594 = (0x27 * extract<7:0>(v9833))
  t595 = (0x28 * extract<7:0>(v9833))
  t596 = (0x29 * extract<7:0>(v9833))
  t597 = (0x2a * extract<7:0>(v9833))
  t598 = (0x2b * extract<7:0>(v9833))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a174b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414ca34c: mov rbp, rsp
    rbp = v2770;

    // 0x1414ca356: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414ca361: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x1414ca36a: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1414ca372: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1414ca399: mov rdi, rdx
    rdi = v2848;

    // 0x1414ca3c6: mov r8, rdx
    r8 = v2867;

    // 0x1414ca3c9: imul rax, rdi
    rax = v2896;

    // 0x1414ca3da: mov rdx, rcx
    rdx = v2906;

    // 0x1414ca3ee: imul rcx, r11
    rcx = t1;

    // 0x1414ca3f2: mov rbx, rcx
    rbx = v2929;

    // 0x1414ca3f9: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1414ca411: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1414ca420: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1414ca42f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1414ca43e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1414ca44a: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1414ca459: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1414ca468: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1414ca477: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1414ca486: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1414ca4b3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1414ca4c2: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1414ca4d8: mov rcx, r8
    rcx = v2898;

    // 0x1414ca4eb: imul rdx, rdi
    rdx = v3156;

    // 0x1414ca4ff: imul rdx, rsi
    rdx = t2;

    // 0x1414ca525: mov rcx, r8
    rcx = v2898;

    // 0x1414ca528: mov rsi, r8
    rsi = v2898;

    // 0x1414ca53f: imul rdx, rdi
    rdx = v3242;

    // 0x1414ca5b0: add r11, rcx
    r11 = t3;

    // 0x1414ca5bd: imul rcx, rdi
    rcx = v3375;

    // 0x1414ca601: imul rax, rdi
    rax = v3457;

    // 0x1414ca624: mov rax, rsi
    rax = v3219;

    // 0x1414ca637: imul rcx, rdi
    rcx = v3508;

    // 0x1414ca64e: mov rax, rsi
    rax = v3219;

    // 0x1414ca661: imul rcx, rdi
    rcx = v3557;

    // 0x1414ca68b: mov rax, rsi
    rax = v3219;

    // 0x1414ca6ae: mov rax, r14
    rax = v3650;

    // 0x1414ca6b1: imul rax, rdi
    rax = v3682;

    // 0x1414ca6e6: mov r15, r13
    r15 = v3740;

    // 0x1414ca6fd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3011;

    // 0x1414ca701: mov rax, rdi
    rax = v3771;

    // 0x1414ca704: xor rax, r12
    rax = v3769;

    // 0x1414ca70b: mov rcx, rax
    rcx = v3782;

    // 0x1414ca712: mov r11, rax
    r11 = v3782;

    // 0x1414ca730: mov rax, r11
    rax = v3828;

    // 0x1414ca73d: mov r15, rdi
    r15 = v3771;

    // 0x1414ca740: xor r15, r11
    r15 = v3834;

    // 0x1414ca747: mov rcx, r15
    rcx = v3845;

    // 0x1414ca74e: mov r12, r15
    r12 = v3845;

    // 0x1414ca75f: mov rdx, rax
    rdx = v3832;

    // 0x1414ca77c: mov rax, rdi
    rax = v3771;

    // 0x1414ca77f: xor rax, r15
    rax = v3903;

    // 0x1414ca786: mov rcx, rax
    rcx = v3914;

    // 0x1414ca78d: mov r12, rax
    r12 = v3914;

    // 0x1414ca7b4: or rax, r11
    rax = v3896;

    // 0x1414ca7cd: xor rdi, rax
    rdi = v4006;

    // 0x1414ca7d4: mov rcx, rdi
    rcx = v4015;

    // 0x1414ca7db: mov r15, rdi
    r15 = v4015;

    // 0x1414ca81a: imul r9, rax
    r9 = v3813;

    // 0x1414ca81e: mov r15, rax
    r15 = v4103;

    // 0x1414ca825: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3620;

    // 0x1414ca82f: mov r8, qword ptr [rbp - 0x68]
    r8 = v3684;

    // 0x1414ca843: mov r9, qword ptr [rbp - 0x70]
    r9 = v3716;

    // 0x1414ca860: mov r11, qword ptr [rbp - 0x78]
    r11 = v2818;

    // 0x1414ca86a: sub r14, rax
    r14 = v4190;

    // 0x1414ca86d: add rdi, rax
    rdi = v4208;

    // 0x1414ca874: mov r8, rdx
    r8 = v4188;

    // 0x1414ca87e: add rdi, r14
    rdi = v4224;

    // 0x1414ca885: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2985;

    // 0x1414ca88c: mov rax, rsi
    rax = v4268;

    // 0x1414ca8bd: mov r14, qword ptr [rbp - 0x40]
    r14 = v2898;

    // 0x1414ca8c1: mov rax, r14
    rax = v4316;

    // 0x1414ca8d4: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2850;

    // 0x1414ca8db: imul rcx, r12
    rcx = v4330;

    // 0x1414ca8e9: add rdx, qword ptr [rbp - 0xd8]
    rdx = v2906;

    // 0x1414ca939: mov rax, rcx
    rax = v4450;

    // 0x1414ca93c: mov rbx, rcx
    rbx = v4450;

    // 0x1414ca94f: imul rcx, r12
    rcx = v4472;

    // 0x1414ca97a: imul rax, r12
    rax = v4530;

    // 0x1414ca981: mov r9, rsi
    r9 = v4268;

    // 0x1414ca9b5: mov rcx, r11
    rcx = v4198;

    // 0x1414ca9df: imul rax, r12
    rax = v4599;

    // 0x1414ca9e3: imul rsi, r15
    rsi = v4638;

    // 0x1414caa00: mov r15, r14
    r15 = v4316;

    // 0x1414caa06: mov rsi, rbx
    rsi = v4573;

    // 0x1414caa0f: mov rax, rsi
    rax = v4716;

    // 0x1414caa12: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3716;

    // 0x1414caa1a: sub rcx, r13
    rcx = v4698;

    // 0x1414caa1d: add rax, r13
    rax = v4724;

    // 0x1414caa24: add rax, rcx
    rax = v4740;

    // 0x1414caa38: mov r13, r10
    r13 = v2820;

    // 0x1414caa5b: imul rcx, r12
    rcx = v4801;

    // 0x1414caa5f: mov rax, r15
    rax = v4696;

    // 0x1414caa68: mov r10, rax
    r10 = v4823;

    // 0x1414caa82: add r14, rax
    r14 = v4851;

    // 0x1414caac6: imul rsi, r12
    rsi = v4910;

    // 0x1414caaca: mov r15, r12
    r15 = v4338;

    // 0x1414caae1: mov r12, qword ptr [rbp - 0x90]
    r12 = v2972;

    // 0x1414caae8: mov rsi, r12
    rsi = v4963;

    // 0x1414caaeb: xor rsi, rax
    rsi = t4;

    // 0x1414caaee: imul rsi, rax
    rsi = t5;

    // 0x1414caaf2: mov rcx, rsi
    rcx = v4974;

    // 0x1414caaf5: shr rcx, 0x3c
    rcx = t6;

    // 0x1414caaf9: mov r8, rsi
    r8 = v4974;

    // 0x1414caafc: shr r8, 0x20
    r8 = t7;

    // 0x1414cab00: shr r8, cl
    r8 = t8;

    // 0x1414cab03: xor r8, rsi
    r8 = t9;

    // 0x1414cab06: mov r11, r8
    r11 = v5003;

    // 0x1414cab13: mov r9, r12
    r9 = v4963;

    // 0x1414cab16: xor r9, r8
    r9 = t10;

    // 0x1414cab19: imul r9, r8
    r9 = t11;

    // 0x1414cab1d: mov rcx, r9
    rcx = v5023;

    // 0x1414cab20: shr rcx, 0x3c
    rcx = t12;

    // 0x1414cab24: mov rsi, r9
    rsi = v5023;

    // 0x1414cab27: shr rsi, 0x20
    rsi = t13;

    // 0x1414cab2b: shr rsi, cl
    rsi = t14;

    // 0x1414cab2e: imul r11, rax
    r11 = t15;

    // 0x1414cab32: xor rsi, r9
    rsi = t16;

    // 0x1414cab35: imul rsi, r8
    rsi = t17;

    // 0x1414cab43: mov r8, r12
    r8 = v4963;

    // 0x1414cab46: xor r8, rax
    r8 = t18;

    // 0x1414cab49: imul r8, rax
    r8 = t19;

    // 0x1414cab4d: mov rcx, r8
    rcx = v5078;

    // 0x1414cab50: shr rcx, 0x3c
    rcx = t20;

    // 0x1414cab54: mov r9, r8
    r9 = v5078;

    // 0x1414cab57: shr r9, 0x20
    r9 = t21;

    // 0x1414cab5b: shr r9, cl
    r9 = t22;

    // 0x1414cab5e: xor r9, r8
    r9 = t23;

    // 0x1414cab61: imul r9, rax
    r9 = t24;

    // 0x1414cab65: xor r9, rsi
    r9 = t25;

    // 0x1414cab72: xor r8, r9
    r8 = t26;

    // 0x1414cab7f: mov r9, r12
    r9 = v4963;

    // 0x1414cab82: xor r9, rax
    r9 = t27;

    // 0x1414cab85: imul r9, rax
    r9 = t28;

    // 0x1414cab89: mov rcx, r9
    rcx = v5145;

    // 0x1414cab8c: shr rcx, 0x3c
    rcx = t29;

    // 0x1414cab90: mov r10, r9
    r10 = v5145;

    // 0x1414cab93: shr r10, 0x20
    r10 = t30;

    // 0x1414cab97: shr r10, cl
    r10 = t31;

    // 0x1414cab9a: xor r10, r9
    r10 = t32;

    // 0x1414cab9d: imul r10, rax
    r10 = t33;

    // 0x1414caba1: xor r10, rsi
    r10 = t34;

    // 0x1414cabae: xor rcx, r10
    rcx = t35;

    // 0x1414cabb1: xor r11, rsi
    r11 = t36;

    // 0x1414cabc5: add rax, r11
    rax = t37;

    // 0x1414cabca: or rcx, r8
    rcx = t38;

    // 0x1414cabcd: sete bl
    rbx = t39;

    // 0x1414cabda: mov r9, r12
    r9 = v4963;

    // 0x1414cabdd: xor r9, r8
    r9 = t40;

    // 0x1414cabe0: imul r9, r8
    r9 = t41;

    // 0x1414cabe4: mov rcx, r9
    rcx = v5256;

    // 0x1414cabe7: shr rcx, 0x3c
    rcx = t42;

    // 0x1414cabeb: mov r10, r9
    r10 = v5256;

    // 0x1414cabee: shr r10, 0x20
    r10 = t43;

    // 0x1414cabf2: shr r10, cl
    r10 = t44;

    // 0x1414cabff: mov r11, qword ptr [rbp - 0x60]
    r11 = v3599;

    // 0x1414cac0b: xor r10, r9
    r10 = t45;

    // 0x1414cac0e: imul r10, r8
    r10 = t46;

    // 0x1414cac12: xor r10, rsi
    r10 = t47;

    // 0x1414cac24: sete sil
    rsi = t48;

    // 0x1414cac28: mov r10, rsi
    r10 = v5333;

    // 0x1414cac35: mov r14, qword ptr [rbp - 0x28]
    r14 = v3011;

    // 0x1414cac39: mov r9, r14
    r9 = v5339;

    // 0x1414cac3c: xor r9, r8
    r9 = v5337;

    // 0x1414cac43: mov rcx, r9
    rcx = v5350;

    // 0x1414cac4a: mov rsi, r9
    rsi = v5350;

    // 0x1414cac54: and r10d, ebx
    r10 = t49;

    // 0x1414cac6c: mov r9, r14
    r9 = v5339;

    // 0x1414cac6f: xor r9, r8
    r9 = v5409;

    // 0x1414cac76: mov rcx, r9
    rcx = v5420;

    // 0x1414cac7d: mov r11, r9
    r11 = v5420;

    // 0x1414cac8e: imul rax, r10
    rax = t50;

    // 0x1414cac95: mov r12, r13
    r12 = v4773;

    // 0x1414caca5: sub r10, rax
    r10 = t51;

    // 0x1414cacaf: imul r10, rcx
    r10 = v5477;

    // 0x1414cacd3: mov r9, r14
    r9 = v5339;

    // 0x1414cacd6: xor r9, r8
    r9 = v5525;

    // 0x1414cacdd: mov rcx, r9
    rcx = v5536;

    // 0x1414cace4: mov r11, r9
    r11 = v5536;

    // 0x1414cacf8: mov r13, qword ptr [rbp - 0x18]
    r13 = v4249;

    // 0x1414cad39: mov r8, r14
    r8 = v5339;

    // 0x1414cad3c: xor r8, rdx
    r8 = v5620;

    // 0x1414cad43: mov rcx, r8
    rcx = v5631;

    // 0x1414cad4a: mov r9, r8
    r9 = v5631;

    // 0x1414cad8b: mov rdi, r14
    rdi = v5339;

    // 0x1414cad8e: xor rdi, rdx
    rdi = v5715;

    // 0x1414cad95: mov rcx, rdi
    rcx = v5726;

    // 0x1414cad9c: mov r8, rdi
    r8 = v5726;

    // 0x1414cadb0: add r10, rax
    r10 = t52;

    // 0x1414cadb3: sub r8, r10
    r8 = t53;

    // 0x1414cadc0: add rdx, r8
    rdx = t54;

    // 0x1414cade6: xor r14, rax
    r14 = v5839;

    // 0x1414caded: mov rcx, r14
    rcx = v5848;

    // 0x1414cadf4: mov rdi, r14
    rdi = v5848;

    // 0x1414cadfe: add rdx, r10
    rdx = v5773;

    // 0x1414cae13: mov r13, qword ptr [rbp - 0x70]
    r13 = v3716;

    // 0x1414cae1d: mov r9, r12
    r9 = v5466;

    // 0x1414cae2a: sub r11, rdx
    r11 = t55;

    // 0x1414cae38: mov rax, rdi
    rax = v5896;

    // 0x1414cae3b: sub rax, rdx
    rax = t56;

    // 0x1414cae3e: sub rax, r11
    rax = v5956;

    // 0x1414cae4b: add r14, rax
    r14 = t57;

    // 0x1414cae58: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2972;

    // 0x1414cae5f: mov rsi, rbx
    rsi = v5984;

    // 0x1414cae62: xor rsi, rdi
    rsi = t58;

    // 0x1414cae65: imul rsi, rdi
    rsi = t59;

    // 0x1414cae69: mov rcx, rsi
    rcx = v5995;

    // 0x1414cae6c: shr rcx, 0x3c
    rcx = t60;

    // 0x1414cae70: mov rax, rsi
    rax = v5995;

    // 0x1414cae73: shr rax, 0x20
    rax = t61;

    // 0x1414cae77: shr rax, cl
    rax = t62;

    // 0x1414cae7a: xor rax, rsi
    rax = t63;

    // 0x1414cae87: mov r10, rbx
    r10 = v5984;

    // 0x1414cae8a: xor r10, r8
    r10 = t64;

    // 0x1414cae8d: imul r10, r8
    r10 = t65;

    // 0x1414cae91: mov rcx, r10
    rcx = v6042;

    // 0x1414cae94: shr rcx, 0x3c
    rcx = t66;

    // 0x1414cae98: mov rsi, r10
    rsi = v6042;

    // 0x1414cae9b: shr rsi, 0x20
    rsi = t67;

    // 0x1414cae9f: shr rsi, cl
    rsi = t68;

    // 0x1414caea2: imul rax, rdi
    rax = t69;

    // 0x1414caea6: xor rsi, r10
    rsi = t70;

    // 0x1414caea9: imul rsi, r8
    rsi = t71;

    // 0x1414caead: xor rax, rsi
    rax = t72;

    // 0x1414caeba: mov r8, rbx
    r8 = v5984;

    // 0x1414caebd: xor r8, rdi
    r8 = t73;

    // 0x1414caec0: imul r8, rdi
    r8 = t74;

    // 0x1414caec4: mov rcx, r8
    rcx = v6104;

    // 0x1414caec7: shr rcx, 0x3c
    rcx = t75;

    // 0x1414caecb: mov r10, r8
    r10 = v6104;

    // 0x1414caece: shr r10, 0x20
    r10 = t76;

    // 0x1414caed2: shr r10, cl
    r10 = t77;

    // 0x1414caedf: xor rcx, rax
    rcx = t78;

    // 0x1414caee2: xor r10, r8
    r10 = t79;

    // 0x1414caee5: imul r10, rdi
    r10 = t80;

    // 0x1414caee9: xor r10, rsi
    r10 = t81;

    // 0x1414caef6: xor r8, r10
    r8 = t82;

    // 0x1414caef9: or r8, rcx
    r8 = t83;

    // 0x1414caf06: mov rdi, rbx
    rdi = v5984;

    // 0x1414caf09: mov r15, rbx
    r15 = v5984;

    // 0x1414caf0c: xor rdi, rax
    rdi = t84;

    // 0x1414caf0f: imul rdi, rax
    rdi = t85;

    // 0x1414caf13: mov rcx, rdi
    rcx = v6189;

    // 0x1414caf16: shr rcx, 0x3c
    rcx = t86;

    // 0x1414caf1a: mov r10, rdi
    r10 = v6189;

    // 0x1414caf1d: shr r10, 0x20
    r10 = t87;

    // 0x1414caf21: shr r10, cl
    r10 = t88;

    // 0x1414caf24: xor r10, rdi
    r10 = t89;

    // 0x1414caf27: imul r10, rax
    r10 = t90;

    // 0x1414caf2b: xor r10, rsi
    r10 = t91;

    // 0x1414caf38: xor rcx, r10
    rcx = t92;

    // 0x1414caf3b: mov rax, qword ptr [rbp - 0x30]
    rax = v4103;

    // 0x1414caf4a: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4188;

    // 0x1414caf62: add rax, rdx
    rax = v5877;

    // 0x1414caf6f: sub rdi, rax
    rdi = t93;

    // 0x1414caf80: or rcx, r8
    rcx = t94;

    // 0x1414caf8d: mov r8, qword ptr [rbp - 0x58]
    r8 = v4492;

    // 0x1414caf9c: sete bl
    rbx = t95;

    // 0x1414cafa9: mov r10, r15
    r10 = v6180;

    // 0x1414cafac: xor r10, r8
    r10 = t96;

    // 0x1414cafaf: imul r10, r8
    r10 = t97;

    // 0x1414cafb3: mov rcx, r10
    rcx = v6372;

    // 0x1414cafb6: shr rcx, 0x3c
    rcx = t98;

    // 0x1414cafba: mov r15, r10
    r15 = v6372;

    // 0x1414cafbd: shr r15, 0x20
    r15 = t99;

    // 0x1414cafc1: shr r15, cl
    r15 = t100;

    // 0x1414cafc4: xor r15, r10
    r15 = t101;

    // 0x1414cafc7: imul r15, r8
    r15 = t102;

    // 0x1414cafcb: xor r15, rsi
    r15 = t103;

    // 0x1414cafd5: mov rcx, r15
    rcx = v6412;

    // 0x1414cafd8: sub rcx, rdx
    rcx = t104;

    // 0x1414cafdb: sub rcx, r11
    rcx = v6432;

    // 0x1414cafde: sub rcx, r14
    rcx = v6440;

    // 0x1414cafe1: sub rcx, rdi
    rcx = v6448;

    // 0x1414cafee: add rdx, rcx
    rdx = t105;

    // 0x1414caff1: add rax, qword ptr [rbp - 0xe0]
    rax = t106;

    // 0x1414caff8: add rax, rdi
    rax = v6474;

    // 0x1414cb005: add rcx, rax
    rcx = t107;

    // 0x1414cb008: mov rsi, rcx
    rsi = v6492;

    // 0x1414cb01f: mov rax, r13
    rax = v6346;

    // 0x1414cb025: add rsi, rdx
    rsi = v6500;

    // 0x1414cb02c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2929;

    // 0x1414cb030: sub rcx, rax
    rcx = t108;

    // 0x1414cb033: imul rcx, qword ptr [rbp - 0x60]
    rcx = t109;

    // 0x1414cb038: add rcx, rax
    rcx = t110;

    // 0x1414cb044: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3011;

    // 0x1414cb048: mov rdi, rcx
    rdi = v6604;

    // 0x1414cb05c: mov r15, r12
    r15 = v6629;

    // 0x1414cb06e: add r15, rax
    r15 = v6642;

    // 0x1414cb078: mov r9, r11
    r9 = v6665;

    // 0x1414cb07f: add r9, r15
    r9 = v6657;

    // 0x1414cb0c3: mov rsi, r9
    rsi = v6678;

    // 0x1414cb116: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3011;

    // 0x1414cb130: mov rcx, rdx
    rcx = v6695;

    // 0x1414cb184: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4552;

    // 0x1414cb19a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4752;

    // 0x1414cb1ca: mov r11, rax
    r11 = v7180;

    // 0x1414cb1de: mov r15, qword ptr [rbp - 0x90]
    r15 = v2972;

    // 0x1414cb1e5: and rcx, r15
    rcx = t111;

    // 0x1414cb1e8: add rcx, rcx
    rcx = t112;

    // 0x1414cb1eb: mov rdx, r15
    rdx = v7202;

    // 0x1414cb1ee: sub rdx, rcx
    rdx = t113;

    // 0x1414cb1fb: add r8, rdx
    r8 = t114;

    // 0x1414cb208: lea rbx, [rdx + rsi]
    rbx = t115;

    // 0x1414cb216: or rcx, rbx
    rcx = t116;

    // 0x1414cb219: mov r14, r8
    r14 = v7231;

    // 0x1414cb21c: sub r8, rcx
    r8 = t117;

    // 0x1414cb21f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6583;

    // 0x1414cb223: sub r11, rcx
    r11 = t118;

    // 0x1414cb226: mov r13, qword ptr [rbp - 0x40]
    r13 = v5485;

    // 0x1414cb22a: imul r11, r13
    r11 = v7264;

    // 0x1414cb22e: mov rax, qword ptr [rbp - 0x38]
    rax = v2805;

    // 0x1414cb232: sub rax, rcx
    rax = t119;

    // 0x1414cb235: sub rax, r11
    rax = t120;

    // 0x1414cb238: mov rdx, rax
    rdx = v7288;

    // 0x1414cb23b: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5817;

    // 0x1414cb246: lea rdi, [rcx + r11]
    rdi = t121;

    // 0x1414cb24a: add rdi, rdx
    rdi = v7304;

    // 0x1414cb257: and rbx, r9
    rbx = t122;

    // 0x1414cb25a: and r14, r9
    r14 = t123;

    // 0x1414cb263: seta r10b
    r10 = t124;

    // 0x1414cb267: and r8, r9
    r8 = t125;

    // 0x1414cb26d: sbb r10d, 0
    r10 = t126;

    // 0x1414cb271: shl r10, 0x2a
    r10 = t127;

    // 0x1414cb275: or r10, r8
    r10 = t128;

    // 0x1414cb278: sub r10, rcx
    r10 = t129;

    // 0x1414cb27b: sub r10, r11
    r10 = t130;

    // 0x1414cb27e: sub r10, rdx
    r10 = v7393;

    // 0x1414cb281: sub rax, rdx
    rax = v7288;

    // 0x1414cb289: add rdi, r10
    rdi = v7306;

    // 0x1414cb28c: sub rax, r10
    rax = v7409;

    // 0x1414cb28f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6502;

    // 0x1414cb293: or rdx, qword ptr [rbp - 0x50]
    rdx = v6311;

    // 0x1414cb29b: mov rcx, rdx
    rcx = v7439;

    // 0x1414cb29e: or rcx, qword ptr [rbp - 0x30]
    rcx = v6247;

    // 0x1414cb2aa: add rax, rdi
    rax = v7421;

    // 0x1414cb2b7: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5925;

    // 0x1414cb2cc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7127;

    // 0x1414cb2d0: sub r8, rcx
    r8 = v7500;

    // 0x1414cb2e0: mov rdx, r15
    rdx = v7202;

    // 0x1414cb2e3: mov r8, r15
    r8 = v7202;

    // 0x1414cb2e6: add rdx, rsi
    rdx = t131;

    // 0x1414cb2e9: and rdx, r9
    rdx = t132;

    // 0x1414cb2ec: mov r9, rdx
    r9 = v7551;

    // 0x1414cb2ef: imul rdi, r13
    rdi = v7531;

    // 0x1414cb2f3: add rdi, rcx
    rdi = v7560;

    // 0x1414cb2f6: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2946;

    // 0x1414cb2fd: sub rcx, rdi
    rcx = t133;

    // 0x1414cb300: mov r10, rcx
    r10 = v7574;

    // 0x1414cb303: mov rdx, rcx
    rdx = v7574;

    // 0x1414cb30a: mov r14, r12
    r14 = v7298;

    // 0x1414cb316: shr r8, 0x2a
    r8 = t134;

    // 0x1414cb31a: shr r15, 0x29
    r15 = t135;

    // 0x1414cb31e: and r15d, 0x8d02b
    r15 = t136;

    // 0x1414cb328: adc r8d, 0
    r8 = t137;

    // 0x1414cb336: mov r11, qword ptr [rbp - 0x108]
    r11 = v4863;

    // 0x1414cb33d: mov r12, qword ptr [rbp - 0x100]
    r12 = v4942;

    // 0x1414cb34b: sbb r8d, r15d
    r8 = t138;

    // 0x1414cb34e: add r8d, 0x246815
    r8 = t139;

    // 0x1414cb355: shl r8, 0x2a
    r8 = t140;

    // 0x1414cb359: or r8, rbx
    r8 = t141;

    // 0x1414cb35c: mov r11, qword ptr [rbp - 0x118]
    r11 = v2673;

    // 0x1414cb363: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6550;

    // 0x1414cb36a: shr r8, cl
    r8 = t142;

    // 0x1414cb371: sub r8, rdi
    r8 = t143;

    // 0x1414cb374: sub r8, r10
    r8 = v7738;

    // 0x1414cb377: sub rdx, r10
    rdx = v7584;

    // 0x1414cb37a: add r10, rdi
    r10 = v7564;

    // 0x1414cb37d: mov r15, qword ptr [rbp - 0x18]
    r15 = v5937;

    // 0x1414cb385: sub rdx, r8
    rdx = v7754;

    // 0x1414cb388: add r10, r8
    r10 = v7762;

    // 0x1414cb38b: mov r12, qword ptr [rbp - 0x20]
    r12 = v7459;

    // 0x1414cb393: add r10, rdx
    r10 = v7784;

    // 0x1414cb39a: mov r9, qword ptr [rbp - 0x78]
    r9 = v2818;

    // 0x1414cb39e: mov rax, qword ptr [rbp - 0x158]
    rax = v2959;

    // 0x1414cb3a8: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3409;

    // 0x1414cb3b2: mov r10, r14
    r10 = v7590;

    // 0x1414cb3b5: mov rbx, r14
    rbx = v7590;

    // 0x1414cb3b8: or rbx, r13
    rbx = v7272;

    // 0x1414cb3bb: mov rcx, rbx
    rcx = v7843;

    // 0x1414cb3be: imul rcx, rax
    rcx = v7831;

    // 0x1414cb3c2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3011;

    // 0x1414cb3dd: sub rax, rdx
    rax = v7882;

    // 0x1414cb3e0: add rcx, rdx
    rcx = v7890;

    // 0x1414cb3e7: add rcx, rax
    rcx = v7910;

    // 0x1414cb3ea: mov rdx, r11
    rdx = v7705;

    // 0x1414cb3f1: mov rax, qword ptr [rbp - 0x148]
    rax = v3356;

    // 0x1414cb3f8: sub rax, r9
    rax = t144;

    // 0x1414cb3fb: mov rcx, r13
    rcx = v7272;

    // 0x1414cb3fe: or rcx, r15
    rcx = v7953;

    // 0x1414cb401: mov r14, r15
    r14 = v7770;

    // 0x1414cb404: or rcx, qword ptr [rbp - 0x30]
    rcx = v7955;

    // 0x1414cb408: or rcx, qword ptr [rbp - 0x38]
    rcx = v7964;

    // 0x1414cb40c: or rcx, r10
    rcx = v7971;

    // 0x1414cb40f: mov r11, r10
    r11 = v7839;

    // 0x1414cb412: imul rax, rcx
    rax = v7945;

    // 0x1414cb416: add rax, qword ptr [rbp - 0x150]
    rax = t145;

    // 0x1414cb421: mov r9, rdx
    r9 = v7930;

    // 0x1414cb424: mov r13, qword ptr [rbp - 0xf0]
    r13 = v6346;

    // 0x1414cb42b: mov rdi, r13
    rdi = v8012;

    // 0x1414cb42e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3024;

    // 0x1414cb435: or rdi, rdx
    rdi = t146;

    // 0x1414cb438: lea r8, [rdx + r13]
    r8 = t147;

    // 0x1414cb43c: mov r10, r8
    r10 = v8025;

    // 0x1414cb43f: sub r8, rdi
    r8 = t148;

    // 0x1414cb44c: mov r15, r13
    r15 = v8012;

    // 0x1414cb452: and r10, rdi
    r10 = t149;

    // 0x1414cb459: mov r12, rdx
    r12 = v8016;

    // 0x1414cb45c: shr r12, 0x23
    r12 = t150;

    // 0x1414cb463: or eax, r12d
    rax = t151;

    // 0x1414cb469: adc r13d, r12d
    r13 = t152;

    // 0x1414cb46c: and r8, rdi
    r8 = t153;

    // 0x1414cb472: sbb r13d, eax
    r13 = t154;

    // 0x1414cb475: shl r13, 0x23
    r13 = t155;

    // 0x1414cb479: or r13, r8
    r13 = t156;

    // 0x1414cb47c: mov rax, qword ptr [rbp - 0x168]
    rax = v2998;

    // 0x1414cb483: sub rax, r13
    rax = t157;

    // 0x1414cb486: imul rax, rcx
    rax = v8138;

    // 0x1414cb48a: add rax, r13
    rax = t158;

    // 0x1414cb48d: mov r15, r9
    r15 = v8010;

    // 0x1414cb497: mov rdi, qword ptr [rbp - 0x170]
    rdi = v2877;

    // 0x1414cb4ac: mov r10, qword ptr [rbp - 0x40]
    r10 = v5485;

    // 0x1414cb4b0: imul rdi, r10
    rdi = v8189;

    // 0x1414cb4b4: mov r9, r14
    r9 = v7962;

    // 0x1414cb4b7: mov rax, r14
    rax = v7962;

    // 0x1414cb4ba: or rax, r11
    rax = v7985;

    // 0x1414cb4bd: mov r8, qword ptr [rbp - 0x20]
    r8 = v7459;

    // 0x1414cb4c1: or r8, rax
    r8 = v8207;

    // 0x1414cb4d2: add rdi, rsi
    rdi = v8235;

    // 0x1414cb4dc: mov r14, r15
    r14 = v8158;

    // 0x1414cb4df: mov r13, qword ptr [rbp - 0x10]
    r13 = v7127;

    // 0x1414cb4e3: sub rdx, r13
    rdx = v8016;

    // 0x1414cb4e6: imul rbx, rdx
    rbx = v8266;

    // 0x1414cb4ea: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3050;

    // 0x1414cb4f1: sub rsi, r13
    rsi = v8278;

    // 0x1414cb4f4: sub rsi, rbx
    rsi = t159;

    // 0x1414cb4fb: add rsi, rbx
    rsi = v8274;

    // 0x1414cb4fe: sub rdx, rsi
    rdx = t160;

    // 0x1414cb501: lea rdi, [rsi + r13]
    rdi = v8300;

    // 0x1414cb505: neg rsi
    rsi = t161;

    // 0x1414cb508: mov r13, qword ptr [rbp - 0x30]
    r13 = v6247;

    // 0x1414cb510: add rdi, rsi
    rdi = v8316;

    // 0x1414cb513: sub rdx, rsi
    rdx = v8308;

    // 0x1414cb516: mov r12, qword ptr [rbp - 0x38]
    r12 = v7439;

    // 0x1414cb51e: add rdx, rdi
    rdx = v8332;

    // 0x1414cb532: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5925;

    // 0x1414cb53c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v7500;

    // 0x1414cb553: imul r8, r10
    r8 = v8396;

    // 0x1414cb557: mov r15, r10
    r15 = v8197;

    // 0x1414cb55d: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3037;

    // 0x1414cb564: sub rsi, r8
    rsi = t162;

    // 0x1414cb571: add rdi, rsi
    rdi = t163;

    // 0x1414cb574: mov r9, rax
    r9 = v8207;

    // 0x1414cb588: mov r10, rsi
    r10 = v8446;

    // 0x1414cb58e: sub r10, r9
    r10 = v8455;

    // 0x1414cb59e: sub rdi, r9
    rdi = v8430;

    // 0x1414cb5a1: add r9, r8
    r9 = v8410;

    // 0x1414cb5a8: sub rdi, rbx
    rdi = v8481;

    // 0x1414cb5ab: add r9, rbx
    r9 = v8489;

    // 0x1414cb5bf: add r8, rdi
    r8 = v8519;

    // 0x1414cb5c2: mov r11, r14
    r11 = v8262;

    // 0x1414cb5d9: mov r9, qword ptr [rbp - 0x98]
    r9 = v3050;

    // 0x1414cb5e0: sub r9, r8
    r9 = t164;

    // 0x1414cb5ed: add rdi, r9
    rdi = t165;

    // 0x1414cb5f0: or rax, r15
    rax = v8408;

    // 0x1414cb5f3: mov r9, rax
    r9 = v8581;

    // 0x1414cb5f6: imul r9, rdi
    r9 = v8573;

    // 0x1414cb5fd: sub rsi, r9
    rsi = t166;

    // 0x1414cb60a: add r10, rsi
    r10 = t167;

    // 0x1414cb60d: sub rdi, r9
    rdi = t168;

    // 0x1414cb610: add r9, r8
    r9 = t169;

    // 0x1414cb617: sub rdi, r10
    rdi = v8620;

    // 0x1414cb61a: add r9, r10
    r9 = v8628;

    // 0x1414cb627: add rsi, r9
    rsi = t170;

    // 0x1414cb62e: mov r14, r12
    r14 = v8348;

    // 0x1414cb631: add rsi, rdi
    rsi = v8658;

    // 0x1414cb634: mov r12, r11
    r12 = v8539;

    // 0x1414cb648: mov r9, rdx
    r9 = v8375;

    // 0x1414cb64e: mov r8, qword ptr [rbp - 0x180]
    r8 = v3063;

    // 0x1414cb655: sub r8, rsi
    r8 = t171;

    // 0x1414cb662: add rdi, r8
    rdi = t172;

    // 0x1414cb665: imul rdi, rcx
    rdi = v8716;

    // 0x1414cb676: add rcx, rdi
    rcx = t173;

    // 0x1414cb68d: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3076;

    // 0x1414cb694: sub rdi, rcx
    rdi = t174;

    // 0x1414cb6a1: add rdi, rsi
    rdi = t175;

    // 0x1414cb6a4: imul rax, rdi
    rax = v8778;

    // 0x1414cb6a8: mov r8, qword ptr [rbp - 0x98]
    r8 = v3050;

    // 0x1414cb6af: sub r8, rax
    r8 = t176;

    // 0x1414cb6b2: sub r8, rcx
    r8 = t177;

    // 0x1414cb6b5: add r8, rsi
    r8 = t178;

    // 0x1414cb6bc: sub rdi, rax
    rdi = t179;

    // 0x1414cb6bf: sub rdi, r8
    rdi = v8820;

    // 0x1414cb6c6: add rax, rcx
    rax = t180;

    // 0x1414cb6c9: add rax, r8
    rax = v8840;

    // 0x1414cb6d6: add rcx, rax
    rcx = t181;

    // 0x1414cb6d9: add rcx, rdi
    rcx = v8858;

    // 0x1414cb6e3: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3102;

    // 0x1414cb6fb: mov r8, qword ptr [rbp - 0x198]
    r8 = v3089;

    // 0x1414cb724: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3716;

    // 0x1414cb72a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2850;

    // 0x1414cb74c: mov r9, qword ptr [rbp - 0x48]
    r9 = v6502;

    // 0x1414cb759: mul rcx
    rax = v8909;

    // 0x1414cb75c: add rdx, r8
    rdx = v9016;

    // 0x1414cb778: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3186;

    // 0x1414cb77f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7110;

    // 0x1414cb783: sub rax, rcx
    rax = t182;

    // 0x1414cb786: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5380;

    // 0x1414cb78a: imul rax, rdi
    rax = t183;

    // 0x1414cb78e: add rax, rcx
    rax = t184;

    // 0x1414cb791: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7127;

    // 0x1414cb795: sub rcx, rax
    rcx = t185;

    // 0x1414cb798: imul rcx, r15
    rcx = v9099;

    // 0x1414cb79c: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3115;

    // 0x1414cb7a3: sub rsi, rax
    rsi = t186;

    // 0x1414cb7a6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3011;

    // 0x1414cb7aa: sub rdx, rax
    rdx = t185;

    // 0x1414cb7ad: add rax, rcx
    rax = t187;

    // 0x1414cb7b0: sub rsi, rcx
    rsi = t188;

    // 0x1414cb7b3: sub rdx, rcx
    rdx = t189;

    // 0x1414cb7b6: mov rcx, rsi
    rcx = v9139;

    // 0x1414cb7b9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5817;

    // 0x1414cb7c4: add rax, rcx
    rax = v9131;

    // 0x1414cb7c7: sub rdx, rcx
    rdx = v9147;

    // 0x1414cb7ca: sub rsi, rcx
    rsi = v9139;

    // 0x1414cb7cd: mov r14, qword ptr [rbp - 0x18]
    r14 = v5937;

    // 0x1414cb7d5: add rax, rdx
    rax = v9163;

    // 0x1414cb7d8: mov rcx, rsi
    rcx = v9179;

    // 0x1414cb7db: sub rcx, rdx
    rcx = v9201;

    // 0x1414cb7e3: add rcx, rax
    rcx = v9193;

    // 0x1414cb7ed: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5201;

    // 0x1414cb7f4: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5896;

    // 0x1414cb7fb: sub rdx, rcx
    rdx = t190;

    // 0x1414cb808: add rax, rdx
    rax = t191;

    // 0x1414cb80f: add rax, rcx
    rax = v9234;

    // 0x1414cb81c: sub rcx, rax
    rcx = t192;

    // 0x1414cb81f: mov r11, qword ptr [rbp - 0x50]
    r11 = v6311;

    // 0x1414cb827: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6412;

    // 0x1414cb82e: sub rdx, rax
    rdx = t193;

    // 0x1414cb831: sub rdx, rcx
    rdx = v9286;

    // 0x1414cb834: mov rsi, rdx
    rsi = v9294;

    // 0x1414cb841: add rdx, rsi
    rdx = t194;

    // 0x1414cb844: add rax, qword ptr [rbp - 0xe0]
    rax = t195;

    // 0x1414cb84b: add rax, rcx
    rax = v9314;

    // 0x1414cb858: add rcx, rax
    rcx = t196;

    // 0x1414cb85f: mov rbx, r9
    rbx = v9000;

    // 0x1414cb862: add rcx, rdx
    rcx = v9332;

    // 0x1414cb877: imul rax, rdi
    rax = t197;

    // 0x1414cb885: imul rdx, rdi
    rdx = t198;

    // 0x1414cb893: add rcx, rdx
    rcx = t199;

    // 0x1414cb896: imul rcx, r15
    rcx = v9379;

    // 0x1414cb89a: sub rdx, rcx
    rdx = t200;

    // 0x1414cb8a7: add rsi, rdx
    rsi = t201;

    // 0x1414cb8ae: sub rdx, rsi
    rdx = v9391;

    // 0x1414cb8bb: add rdi, rdx
    rdi = t202;

    // 0x1414cb8c2: sub rdx, rdi
    rdx = v9413;

    // 0x1414cb8cf: add r8, rdx
    r8 = t203;

    // 0x1414cb8d6: sub rdx, r8
    rdx = v9435;

    // 0x1414cb8e3: add r9, rdx
    r9 = t204;

    // 0x1414cb8ea: sub rdx, r9
    rdx = v9457;

    // 0x1414cb8f7: add r10, rdx
    r10 = t205;

    // 0x1414cb8fe: add rax, qword ptr [rbp - 0xd0]
    rax = t206;

    // 0x1414cb905: add rax, rcx
    rax = t207;

    // 0x1414cb908: add rax, rsi
    rax = v9509;

    // 0x1414cb90b: add rax, rdi
    rax = v9517;

    // 0x1414cb90e: add rax, r8
    rax = v9525;

    // 0x1414cb911: add rax, r9
    rax = v9533;

    // 0x1414cb914: add rax, r10
    rax = v9541;

    // 0x1414cb921: add rcx, rax
    rcx = t208;

    // 0x1414cb924: add rcx, qword ptr [rbp - 0x58]
    rcx = t209;

    // 0x1414cb92f: pop rbp
    rbp = v2057;

    // 0x14049a0ae: mov rsp, r12
    rsp = v8680;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7481;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7798;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7922;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7991;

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
    r9 = v8150;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8243;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8354;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8531;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8672;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8738;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8866;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9215;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fa95: mov rsi, r8
    rsi = v9607;

    // 0x14008fa98: mov rax, rcx
    rax = v9601;

    // 0x14008fa9b: movabs r8, 0x34bbb8017659093c
    r8 = 0x34bbb8017659093c;

    // 0x14008faa5: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008faaf: mov r10, rdx
    r10 = v9657;

    // 0x14008fab2: imul r10, r9
    r10 = t210;

    // 0x14008fab6: mov rbx, r10
    rbx = v9745;

    // 0x14008fab9: shr rbx, 0x20
    rbx = t211;

    // 0x14008fabd: mov rcx, r10
    rcx = v9745;

    // 0x14008fac0: shr rcx, 0x3c
    rcx = t212;

    // 0x14008fac4: shr rbx, cl
    rbx = t213;

    // 0x14008fac7: xor rbx, r10
    rbx = t214;

    // 0x14008faca: imul rbx, r9
    rbx = t215;

    // 0x14008face: xor rbx, rdx
    rbx = t216;

    // 0x14008fad4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fae7: imul rax, rbx
    rax = t217;

    // 0x14008faf5: xor rdi, rdx
    rdi = t218;

    // 0x14008faf8: xor rdi, rax
    rdi = t219;

    // 0x14008fafb: imul rbx, r8
    rbx = t220;

    // 0x14008fb06: sub rax, rbx
    rax = t221;

    // 0x14008fb09: mov rcx, rdi
    rcx = v9820;

    // 0x14008fb0c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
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
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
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
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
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

    // 0x14049a96d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a175c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a176d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414ca34b: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414ca35a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x13;
    *(uint8_t*)0x7fff001fed56 = 0xc8;
    *(uint8_t*)0x7fff001fed55 = 0x9f;
    *(uint8_t*)0x7fff001fed54 = 0xb4;
    *(uint8_t*)0x7fff001fed53 = 0x6d;
    *(uint8_t*)0x7fff001fed52 = 0xf9;
    *(uint8_t*)0x7fff001fed51 = 0xa6;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1414ca366: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t306;
    *(uint8_t*)0x7fff001fedfe = t307;
    *(uint8_t*)0x7fff001fedfd = t308;
    *(uint8_t*)0x7fff001fedfc = t309;
    *(uint8_t*)0x7fff001fedfb = t310;
    *(uint8_t*)0x7fff001fedfa = t311;
    *(uint8_t*)0x7fff001fedf9 = t312;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1414ca393: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6ec6b5c30cc9ecc;

    // 0x1414ca3a0: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x1414ca3bb: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x2c;
    *(uint8_t*)0x7fff001fecc6 = 0x15;
    *(uint8_t*)0x7fff001fecc5 = 0xff;
    *(uint8_t*)0x7fff001fecc4 = 0x85;
    *(uint8_t*)0x7fff001fecc3 = 0xa8;
    *(uint8_t*)0x7fff001fecc2 = 0x6f;
    *(uint8_t*)0x7fff001fecc1 = 0xf1;
    *(uint64_t*)0x7fff001fecc0 = v2877;

    // 0x1414ca3dd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd3;
    *(uint8_t*)0x7fff001fed5e = 0xea;
    *(uint8_t*)0x7fff001fed5d = 0x80;
    *(uint8_t*)0x7fff001fed5c = 0x79;
    *(uint8_t*)0x7fff001fed5b = 0x57;
    *(uint8_t*)0x7fff001fed5a = 0xaf;
    *(uint8_t*)0x7fff001fed59 = 0xfe;
    *(uint64_t*)0x7fff001fed58 = v2906;

    // 0x1414ca3f5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t313;
    *(uint8_t*)0x7fff001fee16 = t314;
    *(uint8_t*)0x7fff001fee15 = t315;
    *(uint8_t*)0x7fff001fee14 = t316;
    *(uint8_t*)0x7fff001fee13 = t317;
    *(uint8_t*)0x7fff001fee12 = t318;
    *(uint8_t*)0x7fff001fee11 = t319;
    *(uint64_t*)0x7fff001fee10 = v2929;

    // 0x1414ca3fe: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t320;
    *(uint8_t*)0x7fff001fecf6 = t321;
    *(uint8_t*)0x7fff001fecf5 = t322;
    *(uint8_t*)0x7fff001fecf4 = t323;
    *(uint8_t*)0x7fff001fecf3 = t324;
    *(uint8_t*)0x7fff001fecf2 = t325;
    *(uint8_t*)0x7fff001fecf1 = t326;
    *(uint64_t*)0x7fff001fecf0 = v2946;

    // 0x1414ca40a: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v2959;

    // 0x1414ca419: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t327;
    *(uint8_t*)0x7fff001feda6 = t328;
    *(uint8_t*)0x7fff001feda5 = t329;
    *(uint8_t*)0x7fff001feda4 = t330;
    *(uint8_t*)0x7fff001feda3 = t331;
    *(uint8_t*)0x7fff001feda2 = t332;
    *(uint8_t*)0x7fff001feda1 = t333;
    *(uint64_t*)0x7fff001feda0 = v2972;

    // 0x1414ca428: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2985;

    // 0x1414ca437: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t334;
    *(uint8_t*)0x7fff001fecce = t335;
    *(uint8_t*)0x7fff001feccd = t336;
    *(uint8_t*)0x7fff001feccc = t337;
    *(uint8_t*)0x7fff001feccb = t338;
    *(uint8_t*)0x7fff001fecca = t339;
    *(uint8_t*)0x7fff001fecc9 = t340;
    *(uint64_t*)0x7fff001fecc8 = v2998;

    // 0x1414ca446: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3011;

    // 0x1414ca452: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t341;
    *(uint8_t*)0x7fff001fecd6 = t342;
    *(uint8_t*)0x7fff001fecd5 = t343;
    *(uint8_t*)0x7fff001fecd4 = t344;
    *(uint8_t*)0x7fff001fecd3 = t345;
    *(uint8_t*)0x7fff001fecd2 = t346;
    *(uint8_t*)0x7fff001fecd1 = t347;
    *(uint64_t*)0x7fff001fecd0 = v3024;

    // 0x1414ca461: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t348;
    *(uint8_t*)0x7fff001fecbe = t349;
    *(uint8_t*)0x7fff001fecbd = t350;
    *(uint8_t*)0x7fff001fecbc = t351;
    *(uint8_t*)0x7fff001fecbb = t352;
    *(uint8_t*)0x7fff001fecba = t353;
    *(uint8_t*)0x7fff001fecb9 = t354;
    *(uint64_t*)0x7fff001fecb8 = v3037;

    // 0x1414ca470: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t355;
    *(uint8_t*)0x7fff001fed9e = t356;
    *(uint8_t*)0x7fff001fed9d = t357;
    *(uint8_t*)0x7fff001fed9c = t358;
    *(uint8_t*)0x7fff001fed9b = t359;
    *(uint8_t*)0x7fff001fed9a = t360;
    *(uint8_t*)0x7fff001fed99 = t361;
    *(uint64_t*)0x7fff001fed98 = v3050;

    // 0x1414ca47f: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t362;
    *(uint8_t*)0x7fff001fecb6 = t363;
    *(uint8_t*)0x7fff001fecb5 = t364;
    *(uint8_t*)0x7fff001fecb4 = t365;
    *(uint8_t*)0x7fff001fecb3 = t366;
    *(uint8_t*)0x7fff001fecb2 = t367;
    *(uint8_t*)0x7fff001fecb1 = t368;
    *(uint64_t*)0x7fff001fecb0 = v3063;

    // 0x1414ca48e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t369;
    *(uint8_t*)0x7fff001fecae = t370;
    *(uint8_t*)0x7fff001fecad = t371;
    *(uint8_t*)0x7fff001fecac = t372;
    *(uint8_t*)0x7fff001fecab = t373;
    *(uint8_t*)0x7fff001fecaa = t374;
    *(uint8_t*)0x7fff001feca9 = t375;
    *(uint64_t*)0x7fff001feca8 = v3076;

    // 0x1414ca49d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3089;

    // 0x1414ca4ac: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3102;

    // 0x1414ca4bb: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t376;
    *(uint8_t*)0x7fff001fec8e = t377;
    *(uint8_t*)0x7fff001fec8d = t378;
    *(uint8_t*)0x7fff001fec8c = t379;
    *(uint8_t*)0x7fff001fec8b = t380;
    *(uint8_t*)0x7fff001fec8a = t381;
    *(uint8_t*)0x7fff001fec89 = t382;
    *(uint64_t*)0x7fff001fec88 = v3115;

    // 0x1414ca4c7: mov word ptr [rax + rdx], bx
    *(uint8_t*)0x7fff001fec71 = t383;
    *(uint16_t*)0x7fff001fec70 = t384;

    // 0x1414ca503: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t385;
    *(uint8_t*)0x7fff001fec96 = t386;
    *(uint8_t*)0x7fff001fec95 = t387;
    *(uint8_t*)0x7fff001fec94 = t388;
    *(uint8_t*)0x7fff001fec93 = t389;
    *(uint8_t*)0x7fff001fec92 = t390;
    *(uint8_t*)0x7fff001fec91 = t391;
    *(uint64_t*)0x7fff001fec90 = v3186;

    // 0x1414ca514: mov word ptr [rcx + rax], dx
    *(uint8_t*)0x7fff001fec71 = t391;
    *(uint16_t*)0x7fff001fec70 = t392;

    // 0x1414ca52b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2898;

    // 0x1414ca561: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fec70 = v3272;

    // 0x1414ca58f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x13;
    *(uint8_t*)0x7fff001fece6 = 0xe6;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0x77;
    *(uint8_t*)0x7fff001fece3 = 0x98;
    *(uint8_t*)0x7fff001fece2 = 0xb0;
    *(uint8_t*)0x7fff001fece1 = 0xc;
    *(uint64_t*)0x7fff001fece0 = v3318;

    // 0x1414ca5b3: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t393;
    *(uint8_t*)0x7fff001fecee = t394;
    *(uint8_t*)0x7fff001feced = t395;
    *(uint8_t*)0x7fff001fecec = t396;
    *(uint8_t*)0x7fff001feceb = t397;
    *(uint8_t*)0x7fff001fecea = t398;
    *(uint8_t*)0x7fff001fece9 = t399;
    *(uint64_t*)0x7fff001fece8 = v3356;

    // 0x1414ca5c1: mov qword ptr [rcx + rdx], rbx
    *(uint64_t*)0x7fff001fec70 = v3348;

    // 0x1414ca5df: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x33;
    *(uint8_t*)0x7fff001fed0e = 0xd6;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x76;
    *(uint8_t*)0x7fff001fed0b = 0x98;
    *(uint8_t*)0x7fff001fed0a = 0x6f;
    *(uint8_t*)0x7fff001fed09 = 0x8a;
    *(uint64_t*)0x7fff001fed08 = v3409;

    // 0x1414ca5f6: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xcc;
    *(uint8_t*)0x7fff001fed06 = 0x2a;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0x88;
    *(uint8_t*)0x7fff001fed03 = 0x67;
    *(uint8_t*)0x7fff001fed02 = 0xb0;
    *(uint8_t*)0x7fff001fed01 = 0x65;
    *(uint64_t*)0x7fff001fed00 = v3438;

    // 0x1414ca665: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2850;

    // 0x1414ca66f: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1414ca676: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3599;

    // 0x1414ca687: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3620;

    // 0x1414ca6ab: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0xb79014ac;

    // 0x1414ca6b5: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3684;

    // 0x1414ca6c5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd3406daac9e07856;

    // 0x1414ca6cb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3716;

    // 0x1414ca6ec: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1414ca7a1: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3885;

    // 0x1414ca7bd: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1414ca7ef: mov qword ptr [rcx + r8], rbx
    *(uint64_t*)0x7fff001fec70 = v3348;

    // 0x1414ca809: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414ca80f: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1414ca821: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4103;

    // 0x1414ca857: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbeac4f702b950694;

    // 0x1414ca877: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4188;

    // 0x1414ca881: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4249;

    // 0x1414ca8fd: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xd4;
    *(uint8_t*)0x7fff001fecfe = 0x19;
    *(uint8_t*)0x7fff001fecfd = 0x29;
    *(uint8_t*)0x7fff001fecfc = 0x8e;
    *(uint8_t*)0x7fff001fecfb = 0xfd;
    *(uint8_t*)0x7fff001fecfa = 0xe2;
    *(uint8_t*)0x7fff001fecf9 = 0xe1;
    *(uint64_t*)0x7fff001fecf8 = v4374;

    // 0x1414ca913: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xf3;
    *(uint8_t*)0x7fff001fed6e = 0xe6;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x89;
    *(uint8_t*)0x7fff001fed6b = 0xb8;
    *(uint8_t*)0x7fff001fed6a = 0x70;
    *(uint8_t*)0x7fff001fed69 = 0x44;
    *(uint64_t*)0x7fff001fed68 = v4401;

    // 0x1414ca91e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0xff;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v4420;

    // 0x1414ca959: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4492;

    // 0x1414ca987: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4552;

    // 0x1414caa27: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4752;

    // 0x1414caa85: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x26;
    *(uint8_t*)0x7fff001fed2e = 0x1d;
    *(uint8_t*)0x7fff001fed2d = 0xc1;
    *(uint8_t*)0x7fff001fed2c = 0xc7;
    *(uint8_t*)0x7fff001fed2b = 0x81;
    *(uint8_t*)0x7fff001fed2a = 0x49;
    *(uint8_t*)0x7fff001fed29 = 0x96;
    *(uint64_t*)0x7fff001fed28 = v4863;

    // 0x1414caad0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x8;
    *(uint8_t*)0x7fff001fed31 = 0xfa;
    *(uint64_t*)0x7fff001fed30 = v4942;

    // 0x1414cabb4: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t400;
    *(uint8_t*)0x7fff001fed16 = t401;
    *(uint8_t*)0x7fff001fed15 = t402;
    *(uint8_t*)0x7fff001fed14 = t403;
    *(uint8_t*)0x7fff001fed13 = t404;
    *(uint8_t*)0x7fff001fed12 = t405;
    *(uint8_t*)0x7fff001fed11 = t406;
    *(uint64_t*)0x7fff001fed10 = v5201;

    // 0x1414cac07: mov dword ptr [rcx + r11], r14d
    *(uint32_t*)0x7fff001fec70 = 0xb79014ac;

    // 0x1414cac21: cmp r10, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x1414cac54: and r10d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1414cac57: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t409;
    *(uint8_t*)0x7fff001fedd6 = t410;
    *(uint8_t*)0x7fff001fedd5 = t411;
    *(uint8_t*)0x7fff001fedd4 = t412;
    *(uint8_t*)0x7fff001fedd3 = t413;
    *(uint8_t*)0x7fff001fedd2 = t414;
    *(uint8_t*)0x7fff001fedd1 = t415;
    *(uint64_t*)0x7fff001fedd0 = v5380;

    // 0x1414cacab: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5485;

    // 0x1414cacc0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf41d44b82a47d0ba;

    // 0x1414cacc6: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1414cacfc: mov qword ptr [rcx + r13], rdx
    *(uint64_t*)0x7fff001fec70 = v4364;

    // 0x1414cad14: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xafe9f3c43c050f1e;

    // 0x1414cad2b: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1414cad5e: movups xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0xff;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xff;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0xff;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xff;
    *(uint8_t*)0x7fff001fec78 = 0xff;
    *(uint8_t*)0x7fff001fec77 = 0xf3;
    *(uint8_t*)0x7fff001fec76 = 0xe6;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x89;
    *(uint8_t*)0x7fff001fec73 = 0xb8;
    *(uint8_t*)0x7fff001fec72 = 0x70;
    *(uint8_t*)0x7fff001fec71 = 0x44;
    *(uint128_t*)0x7fff001fec70 = 0xfffffffffffffffff3e60089b8704494;

    // 0x1414cad76: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9f26d56ac092a02f;

    // 0x1414cad7d: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1414cadd1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5817;

    // 0x1414cae0c: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xcf;
    *(uint8_t*)0x7fff001fed26 = 0x7;
    *(uint8_t*)0x7fff001fed25 = 0x67;
    *(uint8_t*)0x7fff001fed24 = 0x5d;
    *(uint8_t*)0x7fff001fed23 = 0xb7;
    *(uint8_t*)0x7fff001fed22 = 0x55;
    *(uint8_t*)0x7fff001fed21 = 0x31;
    *(uint64_t*)0x7fff001fed20 = v5896;

    // 0x1414cae30: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5937;

    // 0x1414caf42: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6247;

    // 0x1414caf54: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x68;
    *(uint8_t*)0x7fff001fed8e = 0x3d;
    *(uint8_t*)0x7fff001fed8d = 0x4e;
    *(uint8_t*)0x7fff001fed8c = 0xe3;
    *(uint8_t*)0x7fff001fed8b = 0x2;
    *(uint8_t*)0x7fff001fed8a = 0xb5;
    *(uint8_t*)0x7fff001fed89 = 0x3e;
    *(uint64_t*)0x7fff001fed88 = v5925;

    // 0x1414caf76: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6311;

    // 0x1414caf95: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0xf3;
    *(uint8_t*)0x7fff001fed46 = 0xe6;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x89;
    *(uint8_t*)0x7fff001fed43 = 0xb8;
    *(uint8_t*)0x7fff001fed42 = 0x70;
    *(uint8_t*)0x7fff001fed41 = 0x44;
    *(uint64_t*)0x7fff001fed40 = v6346;

    // 0x1414cafce: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t416;
    *(uint8_t*)0x7fff001fed3e = t417;
    *(uint8_t*)0x7fff001fed3d = t418;
    *(uint8_t*)0x7fff001fed3c = t419;
    *(uint8_t*)0x7fff001fed3b = t420;
    *(uint8_t*)0x7fff001fed3a = t421;
    *(uint8_t*)0x7fff001fed39 = t422;
    *(uint64_t*)0x7fff001fed38 = v6412;

    // 0x1414cb00e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6502;

    // 0x1414cb028: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t423;
    *(uint8_t*)0x7fff001fedde = t424;
    *(uint8_t*)0x7fff001feddd = t425;
    *(uint8_t*)0x7fff001feddc = t426;
    *(uint8_t*)0x7fff001feddb = t427;
    *(uint8_t*)0x7fff001fedda = t428;
    *(uint8_t*)0x7fff001fedd9 = t429;
    *(uint64_t*)0x7fff001fedd8 = v6550;

    // 0x1414cb03b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t430;
    *(uint8_t*)0x7fff001fee16 = t431;
    *(uint8_t*)0x7fff001fee15 = t432;
    *(uint8_t*)0x7fff001fee14 = t433;
    *(uint8_t*)0x7fff001fee13 = t434;
    *(uint8_t*)0x7fff001fee12 = t435;
    *(uint8_t*)0x7fff001fee11 = t436;
    *(uint64_t*)0x7fff001fee10 = v6583;

    // 0x1414cb06a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6642;

    // 0x1414cb0dd: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414cb0e3: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x32a9367;

    // 0x1414cb139: cmp qword ptr [rbp - 0x80], r15
    *(bytes<0>*)<sym> = v6642;

    // 0x1414cb140: cmp rdx, r15
    *(bytes<0>*)<sym> = v6695;

    // 0x1414cb15c: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414cb177: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x245727;

    // 0x1414cb18c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xf3;
    *(uint8_t*)0x7fff001fedb6 = 0xe6;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x89;
    *(uint8_t*)0x7fff001fedb3 = 0xb8;
    *(uint8_t*)0x7fff001fedb2 = 0x70;
    *(uint8_t*)0x7fff001fedb1 = 0x44;
    *(uint64_t*)0x7fff001fedb0 = v7110;

    // 0x1414cb1a5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7127;

    // 0x1414cb1cd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xf2;
    *(uint8_t*)0x7fff001fedae = 0x70;
    *(uint8_t*)0x7fff001fedad = 0x91;
    *(uint8_t*)0x7fff001fedac = 0x5c;
    *(uint8_t*)0x7fff001fedab = 0x9f;
    *(uint8_t*)0x7fff001fedaa = 0x2a;
    *(uint8_t*)0x7fff001feda9 = 0x93;
    *(uint64_t*)0x7fff001feda8 = v7180;

    // 0x1414cb260: cmp rbx, r14
    *(bytes<0>*)<sym> = t437;

    // 0x1414cb26a: cmp r14, r8
    *(bytes<0>*)<sym> = t438;

    // 0x1414cb26d: sbb r10d, 0
    *(bytes<0>*)<sym> = t439;

    // 0x1414cb297: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7439;

    // 0x1414cb2a2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7459;

    // 0x1414cb2c5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xd8;
    *(uint8_t*)0x7fff001fed4e = 0xd5;
    *(uint8_t*)0x7fff001fed4d = 0x71;
    *(uint8_t*)0x7fff001fed4c = 0x9c;
    *(uint8_t*)0x7fff001fed4b = 0xc7;
    *(uint8_t*)0x7fff001fed4a = 0xaf;
    *(uint8_t*)0x7fff001fed49 = 0x3b;
    *(uint64_t*)0x7fff001fed48 = v7500;

    // 0x1414cb31e: and r15d, 0x8d02b
    *(bytes<0>*)<sym> = t440;

    // 0x1414cb325: cmp r9, rsi
    *(bytes<0>*)<sym> = t441;

    // 0x1414cb328: adc r8d, 0
    *(bytes<0>*)<sym> = t442;

    // 0x1414cb344: mov qword ptr [rsi + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfa;
    *(uint64_t*)0x7fff001ff008 = v7652;

    // 0x1414cb348: cmp r9, rbx
    *(bytes<0>*)<sym> = t443;

    // 0x1414cb34b: sbb r8d, r15d
    *(bytes<0>*)<sym> = t444;

    // 0x1414cb34e: add r8d, 0x246815
    *(bytes<0>*)<sym> = t445;

    // 0x1414cb367: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t446;
    *(uint8_t*)0x7fff001fee46 = t447;
    *(uint8_t*)0x7fff001fee45 = t448;
    *(uint8_t*)0x7fff001fee44 = t449;
    *(uint8_t*)0x7fff001fee43 = t450;
    *(uint8_t*)0x7fff001fee42 = t451;
    *(uint8_t*)0x7fff001fee41 = t452;
    *(uint64_t*)0x7fff001fee40 = v7707;

    // 0x1414cb36d: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
    *(uint64_t*)0x7fff001fee48 = v7481;

    // 0x1414cb396: mov qword ptr [r11 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v7798;

    // 0x1414cb3ed: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7922;

    // 0x1414cb41d: mov qword ptr [rdx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t460;
    *(uint8_t*)0x7fff001fee96 = t461;
    *(uint8_t*)0x7fff001fee95 = t462;
    *(uint8_t*)0x7fff001fee94 = t463;
    *(uint8_t*)0x7fff001fee93 = t464;
    *(uint8_t*)0x7fff001fee92 = t465;
    *(uint8_t*)0x7fff001fee91 = t466;
    *(uint64_t*)0x7fff001fee90 = v7991;

    // 0x1414cb463: or eax, r12d
    *(bytes<0>*)<sym> = t467;

    // 0x1414cb466: cmp r10, r15
    *(bytes<0>*)<sym> = t468;

    // 0x1414cb469: adc r13d, r12d
    *(bytes<0>*)<sym> = t469;

    // 0x1414cb46f: cmp r10, r8
    *(bytes<0>*)<sym> = t470;

    // 0x1414cb472: sbb r13d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x1414cb490: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t472;
    *(uint8_t*)0x7fff001fef2e = t473;
    *(uint8_t*)0x7fff001fef2d = t474;
    *(uint8_t*)0x7fff001fef2c = t475;
    *(uint8_t*)0x7fff001fef2b = t476;
    *(uint8_t*)0x7fff001fef2a = t477;
    *(uint8_t*)0x7fff001fef29 = t478;
    *(uint64_t*)0x7fff001fef28 = v8150;

    // 0x1414cb4d5: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0xf2;
    *(uint8_t*)0x7fff001fef36 = 0x70;
    *(uint8_t*)0x7fff001fef35 = 0x91;
    *(uint8_t*)0x7fff001fef34 = 0x5c;
    *(uint8_t*)0x7fff001fef33 = 0x9f;
    *(uint8_t*)0x7fff001fef32 = 0x2a;
    *(uint8_t*)0x7fff001fef31 = 0x93;
    *(uint64_t*)0x7fff001fef30 = v8243;

    // 0x1414cb521: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t479;
    *(uint8_t*)0x7fff001fef3e = t480;
    *(uint8_t*)0x7fff001fef3d = t481;
    *(uint8_t*)0x7fff001fef3c = t482;
    *(uint8_t*)0x7fff001fef3b = t483;
    *(uint8_t*)0x7fff001fef3a = t484;
    *(uint8_t*)0x7fff001fef39 = t485;
    *(uint64_t*)0x7fff001fef38 = v8354;

    // 0x1414cb5c5: mov qword ptr [r14 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v8531;

    // 0x1414cb637: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t486;
    *(uint8_t*)0x7fff001fef66 = t487;
    *(uint8_t*)0x7fff001fef65 = t488;
    *(uint8_t*)0x7fff001fef64 = t489;
    *(uint8_t*)0x7fff001fef63 = t490;
    *(uint8_t*)0x7fff001fef62 = t491;
    *(uint8_t*)0x7fff001fef61 = t492;
    *(uint64_t*)0x7fff001fef60 = v8672;

    // 0x1414cb679: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t493;
    *(uint8_t*)0x7fff001fef96 = t494;
    *(uint8_t*)0x7fff001fef95 = t495;
    *(uint8_t*)0x7fff001fef94 = t496;
    *(uint8_t*)0x7fff001fef93 = t497;
    *(uint8_t*)0x7fff001fef92 = t498;
    *(uint8_t*)0x7fff001fef91 = t499;
    *(uint64_t*)0x7fff001fef90 = v8738;

    // 0x1414cb6dc: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t500;
    *(uint8_t*)0x7fff001fef9e = t501;
    *(uint8_t*)0x7fff001fef9d = t502;
    *(uint8_t*)0x7fff001fef9c = t503;
    *(uint8_t*)0x7fff001fef9b = t504;
    *(uint8_t*)0x7fff001fef9a = t505;
    *(uint8_t*)0x7fff001fef99 = t506;
    *(uint64_t*)0x7fff001fef98 = v8866;

    // 0x1414cb76a: mov qword ptr [r11 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9041;

    // 0x1414cb771: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9033;

    // 0x1414cb7e6: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t507;
    *(uint8_t*)0x7fff001fefb6 = t508;
    *(uint8_t*)0x7fff001fefb5 = t509;
    *(uint8_t*)0x7fff001fefb4 = t510;
    *(uint8_t*)0x7fff001fefb3 = t511;
    *(uint8_t*)0x7fff001fefb2 = t512;
    *(uint8_t*)0x7fff001fefb1 = t513;
    *(uint64_t*)0x7fff001fefb0 = v9215;

    // 0x1414cb865: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t514;
    *(uint8_t*)0x7fff001fefde = t515;
    *(uint8_t*)0x7fff001fefdd = t516;
    *(uint8_t*)0x7fff001fefdc = t517;
    *(uint8_t*)0x7fff001fefdb = t518;
    *(uint8_t*)0x7fff001fefda = t519;
    *(uint8_t*)0x7fff001fefd9 = t520;
    *(uint64_t*)0x7fff001fefd8 = v9346;

    // 0x14049a0b1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14049a0b6;

    // 0x14049a0be: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14049a0c2;

    // 0x14008fa8c: push r14
    *(uint8_t*)0x7fff001feff7 = t521;
    *(uint8_t*)0x7fff001feff6 = t522;
    *(uint8_t*)0x7fff001feff5 = t523;
    *(uint8_t*)0x7fff001feff4 = t524;
    *(uint8_t*)0x7fff001feff3 = t525;
    *(uint8_t*)0x7fff001feff2 = t526;
    *(uint8_t*)0x7fff001feff1 = t527;
    *(uint64_t*)0x7fff001feff0 = v9613;

    // 0x14008fa8e: push rsi
    *(uint8_t*)0x7fff001fefef = t528;
    *(uint8_t*)0x7fff001fefee = t529;
    *(uint8_t*)0x7fff001fefed = t530;
    *(uint8_t*)0x7fff001fefec = t531;
    *(uint8_t*)0x7fff001fefeb = t532;
    *(uint8_t*)0x7fff001fefea = t533;
    *(uint8_t*)0x7fff001fefe9 = t534;
    *(uint64_t*)0x7fff001fefe8 = v9621;

    // 0x14008fa8f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t535;
    *(uint8_t*)0x7fff001fefe6 = t536;
    *(uint8_t*)0x7fff001fefe5 = t537;
    *(uint8_t*)0x7fff001fefe4 = t538;
    *(uint8_t*)0x7fff001fefe3 = t539;
    *(uint8_t*)0x7fff001fefe2 = t540;
    *(uint8_t*)0x7fff001fefe1 = t541;
    *(uint64_t*)0x7fff001fefe0 = v9653;

    // 0x14008fa90: push rbx
    *(uint8_t*)0x7fff001fefdf = t542;
    *(uint8_t*)0x7fff001fefde = t543;
    *(uint8_t*)0x7fff001fefdd = t544;
    *(uint8_t*)0x7fff001fefdc = t545;
    *(uint8_t*)0x7fff001fefdb = t546;
    *(uint8_t*)0x7fff001fefda = t547;
    *(uint8_t*)0x7fff001fefd9 = t548;
    *(uint64_t*)0x7fff001fefd8 = v9651;

    // 0x14008fad1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff097 = t549;
    *(uint8_t*)0x7fff001ff096 = t550;
    *(uint8_t*)0x7fff001ff095 = t551;
    *(uint8_t*)0x7fff001ff094 = t552;
    *(uint8_t*)0x7fff001ff093 = t553;
    *(uint8_t*)0x7fff001ff092 = t554;
    *(uint8_t*)0x7fff001ff091 = t555;
    *(uint64_t*)0x7fff001ff090 = v9737;

    // 0x14008fb0c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fb0e;

    // 0xfb6a056462ee3840: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t556;
    *(uint8_t*)0xfb6a056462ee3840 = t556;

    // 0xfb6a056462ee3842: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t557;
    *(uint8_t*)0xfb6a056462ee3840 = t557;

    // 0xfb6a056462ee3844: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t558;
    *(uint8_t*)0xfb6a056462ee3840 = t558;

    // 0xfb6a056462ee3846: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t559;
    *(uint8_t*)0xfb6a056462ee3840 = t559;

    // 0xfb6a056462ee3848: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t560;
    *(uint8_t*)0xfb6a056462ee3840 = t560;

    // 0xfb6a056462ee384a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t561;
    *(uint8_t*)0xfb6a056462ee3840 = t561;

    // 0xfb6a056462ee384c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t562;
    *(uint8_t*)0xfb6a056462ee3840 = t562;

    // 0xfb6a056462ee384e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t563;
    *(uint8_t*)0xfb6a056462ee3840 = t563;

    // 0xfb6a056462ee3850: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t564;
    *(uint8_t*)0xfb6a056462ee3840 = t564;

    // 0xfb6a056462ee3852: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t565;
    *(uint8_t*)0xfb6a056462ee3840 = t565;

    // 0xfb6a056462ee3854: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t566;
    *(uint8_t*)0xfb6a056462ee3840 = t566;

    // 0xfb6a056462ee3856: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t567;
    *(uint8_t*)0xfb6a056462ee3840 = t567;

    // 0xfb6a056462ee3858: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t568;
    *(uint8_t*)0xfb6a056462ee3840 = t568;

    // 0xfb6a056462ee385a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t569;
    *(uint8_t*)0xfb6a056462ee3840 = t569;

    // 0xfb6a056462ee385c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t570;
    *(uint8_t*)0xfb6a056462ee3840 = t570;

    // 0xfb6a056462ee385e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t571;
    *(uint8_t*)0xfb6a056462ee3840 = t571;

    // 0xfb6a056462ee3860: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t572;
    *(uint8_t*)0xfb6a056462ee3840 = t572;

    // 0xfb6a056462ee3862: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t573;
    *(uint8_t*)0xfb6a056462ee3840 = t573;

    // 0xfb6a056462ee3864: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t574;
    *(uint8_t*)0xfb6a056462ee3840 = t574;

    // 0xfb6a056462ee3866: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t575;
    *(uint8_t*)0xfb6a056462ee3840 = t575;

    // 0xfb6a056462ee3868: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t576;
    *(uint8_t*)0xfb6a056462ee3840 = t576;

    // 0xfb6a056462ee386a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t577;
    *(uint8_t*)0xfb6a056462ee3840 = t577;

    // 0xfb6a056462ee386c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t578;
    *(uint8_t*)0xfb6a056462ee3840 = t578;

    // 0xfb6a056462ee386e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t579;
    *(uint8_t*)0xfb6a056462ee3840 = t579;

    // 0xfb6a056462ee3870: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t580;
    *(uint8_t*)0xfb6a056462ee3840 = t580;

    // 0xfb6a056462ee3872: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t581;
    *(uint8_t*)0xfb6a056462ee3840 = t581;

    // 0xfb6a056462ee3874: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t582;
    *(uint8_t*)0xfb6a056462ee3840 = t582;

    // 0xfb6a056462ee3876: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t583;
    *(uint8_t*)0xfb6a056462ee3840 = t583;

    // 0xfb6a056462ee3878: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t584;
    *(uint8_t*)0xfb6a056462ee3840 = t584;

    // 0xfb6a056462ee387a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t585;
    *(uint8_t*)0xfb6a056462ee3840 = t585;

    // 0xfb6a056462ee387c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t586;
    *(uint8_t*)0xfb6a056462ee3840 = t586;

    // 0xfb6a056462ee387e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t587;
    *(uint8_t*)0xfb6a056462ee3840 = t587;

    // 0xfb6a056462ee3880: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t588;
    *(uint8_t*)0xfb6a056462ee3840 = t588;

    // 0xfb6a056462ee3882: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t589;
    *(uint8_t*)0xfb6a056462ee3840 = t589;

    // 0xfb6a056462ee3884: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t590;
    *(uint8_t*)0xfb6a056462ee3840 = t590;

    // 0xfb6a056462ee3886: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t591;
    *(uint8_t*)0xfb6a056462ee3840 = t591;

    // 0xfb6a056462ee3888: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t592;
    *(uint8_t*)0xfb6a056462ee3840 = t592;

    // 0xfb6a056462ee388a: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t593;
    *(uint8_t*)0xfb6a056462ee3840 = t593;

    // 0xfb6a056462ee388c: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t594;
    *(uint8_t*)0xfb6a056462ee3840 = t594;

    // 0xfb6a056462ee388e: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t595;
    *(uint8_t*)0xfb6a056462ee3840 = t595;

    // 0xfb6a056462ee3890: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t596;
    *(uint8_t*)0xfb6a056462ee3840 = t596;

    // 0xfb6a056462ee3892: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t597;
    *(uint8_t*)0xfb6a056462ee3840 = t597;

    // 0xfb6a056462ee3894: add byte ptr [rax], al
    *(uint8_t*)0xfb6a056462ee3840 = t598;
    *(uint8_t*)0xfb6a056462ee3840 = t598;
```
