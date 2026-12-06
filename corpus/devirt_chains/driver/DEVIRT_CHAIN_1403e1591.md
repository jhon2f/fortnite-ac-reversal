# Devirtualized pseudocode — chain driver_1403e1591

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e1591` |
| seed | `0x7b5348a45cbe1830` |
| insns_emulated | `3242` |
| expected_insns | `719` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cdcd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 674 |
| raw mem_writes | 6025 |
| stmts after lifting | 1861 |
| constant-only writes before fold | 932 |
| constant-only writes after fold  | 932 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 429 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cdcf
```

## CSE common sub-expressions

```
    t1 = (v2848 * v2792)
    t2 = zext<?>(v2866)
    t3 = (v2880 * v2867)
    t4 = concat(extract<63:8>(v2050), 0x0)
    t5 = (v2962 + v2882)
    t6 = (v2978 - v2970)
    t7 = (v2988 + v2980)
    t8 = zext<?>(v2998)
    t9 = concat(extract<63:8>(v2999), 0x1)
   t10 = (v3032 * v3008)
   t11 = (v3040 ^ v3038)
   t12 = (v3044 * v3038)
   t13 = (v3055 >> 0x3c)
   t14 = (v3064 >> 0x20)
   t15 = (v3066 >> (zext<64>(extract<7:0>(v3057)) & 0x3f))
   t16 = (v3093 + v2970)
   t17 = (v3073 ^ v3051)
   t18 = (v3116 * v3038)
   t19 = (v3129 ^ v3127)
   t20 = (v3131 * v3127)
   t21 = (v3142 >> 0x3c)
   t22 = (v3151 >> 0x20)
   t23 = (v3153 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
   t24 = (v3160 ^ v3138)
   t25 = (v3167 * v3127)
   t26 = (v3174 ^ v3123)
   t27 = (v3189 ^ v3187)
   t28 = (v3204 * v3187)
   t29 = (v3215 >> 0x3c)
   t30 = (v3224 >> 0x20)
   t31 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t32 = (v3240 ^ v3178)
   t33 = (v3233 ^ v3211)
   t34 = (v3249 * v3187)
   t35 = (v3256 ^ v3185)
   t36 = (v3278 ^ v3260)
   t37 = (v3280 | v3242)
   t38 = concat(extract<63:8>(v3287), ((v3292 == 1) ? 0x1 : 0x0))
   t39 = (v3298 ^ v3296)
   t40 = (v3300 * v3296)
   t41 = (v3311 >> 0x3c)
   t42 = (v3320 >> 0x20)
   t43 = (v3322 >> (zext<64>(extract<7:0>(v3313)) & 0x3f))
   t44 = (v3329 ^ v3307)
   t45 = (v3336 * v3296)
   t46 = concat(extract<63:8>(v3287), (((v3292 == 1) ? 0x1 : 0x0) & 0x1))
   t47 = (v3343 ^ v3185)
   t48 = concat(0x0, ((v3369 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3376)
   t50 = zext<?>(v3379)
   t51 = (v3770 | v3737)
   t52 = (v3784 * v3777)
   t53 = (v3803 + v3786)
   t54 = (v3824 * v3790)
   t55 = (v3830 + v3826)
   t56 = (v4221 * v4234)
   t57 = (v4236 + v2050)
   t58 = (v4259 * v2055)
   t59 = (v4294 * v2057)
   t60 = (v4789 ^ v4785)
   t61 = (v4791 * v4785)
   t62 = (v4802 >> 0x3c)
   t63 = (v4811 >> 0x20)
   t64 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t65 = (v4820 ^ v4798)
   t66 = (v4836 ^ v4834)
   t67 = (v4840 * v4834)
   t68 = (v4851 >> 0x3c)
   t69 = (v4860 >> 0x20)
   t70 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t71 = (v4827 * v4785)
   t72 = (v4869 ^ v4847)
   t73 = (v4880 * v4834)
   t74 = (v4893 ^ v4891)
   t75 = (v4897 * v4891)
   t76 = (v4908 >> 0x3c)
   t77 = (v4917 >> 0x20)
   t78 = (v4919 >> (zext<64>(extract<7:0>(v4910)) & 0x3f))
   t79 = (v4926 ^ v4904)
   t80 = (v4933 * v4891)
   t81 = (v4940 ^ v4876)
   t82 = (v4951 ^ v4944)
   t83 = (v4962 ^ v4960)
   t84 = (v4964 * v4960)
   t85 = (v4975 >> 0x3c)
   t86 = (v4984 >> 0x20)
   t87 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
   t88 = (v4993 ^ v4971)
   t89 = (v5000 * v4960)
   t90 = (v5007 ^ v4876)
   t91 = (v5018 ^ v5011)
   t92 = (v4887 ^ v4876)
   t93 = (v5045 + v5027)
   t94 = (v5020 | v4953)
   t95 = concat(0x0, ((v5067 == 1) ? 0x1 : 0x0))
   t96 = (v5073 ^ v5071)
   t97 = (v5075 * v5071)
   t98 = (v5086 >> 0x3c)
   t99 = (v5095 >> 0x20)
  t100 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
  t101 = (v5104 ^ v5082)
  t102 = (v5111 * v5071)
  t103 = (v5118 ^ v4876)
  t104 = concat(0x0, ((v5137 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v5143)
  t106 = (v5166 ^ v5164)
  t107 = (v5168 * v5164)
  t108 = (v5179 >> 0x3c)
  t109 = (v5188 >> 0x20)
  t110 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
  t111 = (v5197 ^ v5175)
  t112 = (v5204 * v5164)
  t113 = (v5211 ^ v3185)
  t114 = (v5047 * v5151)
  t115 = (v5250 - v5222)
  t116 = (v5260 + v5222)
  t117 = (v5272 - v5264)
  t118 = (v5322 + v5274)
  t119 = (v5324 * v3380)
  t120 = (v5336 - v5264)
  t121 = (v5338 - v5332)
  t122 = (v5378 - v5264)
  t123 = (v5380 - v5332)
  t124 = (v5388 - v5374)
  t125 = (v5404 + v5396)
  t126 = (v5264 + v4569)
  t127 = (v5414 + v5332)
  t128 = (v5422 + v5374)
  t129 = (v5430 + v5444)
  t130 = (v5496 * v5488)
  t131 = (v5504 - v5498)
  t132 = (v5488 - v5498)
  t133 = (v5512 + v5536)
  t134 = (v5528 - v5536)
  t135 = (v5594 * v5596)
  t136 = (v5604 * v5602)
  t137 = (v5606 + v5598)
  t138 = (v5631 * v5596)
  t139 = (v5638 * v5602)
  t140 = (v5642 + v5598)
  t141 = (v5665 * v2792)
  t142 = (v5667 * v5602)
  t143 = (v5671 + v2850)
  t144 = (v5813 * v5602)
  t145 = -(v5852)
  t146 = (v5854 * v3737)
  t147 = (v5862 + v5852)
  t148 = (v4728 - v5866)
  t149 = -(v5866)
  t150 = (v5866 + v5884)
  t151 = (v5888 - v5884)
  t152 = (v5935 * v3008)
  t153 = (v5937 * v5602)
  t154 = (v5941 + v3042)
  t155 = (v5994 * v5602)
  t156 = (v6029 * v5602)
  t157 = (v6060 + v5027)
  t158 = (v6062 * v6070)
  t159 = (v5215 - v6072)
  t160 = (v6084 + v6076)
  t161 = (v6086 * v6094)
  t162 = (v6072 + v6100)
  t163 = (v6102 + v6096)
  t164 = (v6118 - v6110)
  t165 = (v6128 + v6110)
  t166 = (v6190 * v6070)
  t167 = (v6196 * v6070)
  t168 = (v6202 + v6198)
  t169 = (v6198 - v6212)
  t170 = (v6216 + v6224)
  t171 = (v6226 + 0x95b10)
  t172 = (v6228 * v6094)
  t173 = (v6216 - v6236)
  t174 = (v6248 + v6240)
  t175 = (v6240 - v6258)
  t176 = (v6270 + v6262)
  t177 = (v6192 + v3862)
  t178 = (v6284 + v6212)
  t179 = (v6292 + v6236)
  t180 = (v6300 + v6258)
  t181 = (v6324 + v6316)
  t182 = (v6326 + v5480)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v2792)
  t268 = extract<55:48>(v2792)
  t269 = extract<47:40>(v2792)
  t270 = extract<39:32>(v2792)
  t271 = extract<31:24>(v2792)
  t272 = extract<23:16>(v2792)
  t273 = extract<15:8>(v2792)
  t274 = extract<63:56>(v2850)
  t275 = extract<55:48>(v2850)
  t276 = extract<47:40>(v2850)
  t277 = extract<39:32>(v2850)
  t278 = extract<31:24>(v2850)
  t279 = extract<23:16>(v2850)
  t280 = extract<15:8>(v2850)
  t281 = extract<7:0>(v2850)
  t282 = zext<?>(v2865)
  t283 = extract<63:56>(v2867)
  t284 = extract<55:48>(v2867)
  t285 = extract<47:40>(v2867)
  t286 = extract<39:32>(v2867)
  t287 = extract<31:24>(v2866)
  t288 = extract<23:16>(v2866)
  t289 = extract<15:8>(v2866)
  t290 = extract<31:0>(v2960)
  t291 = extract<63:56>(v3008)
  t292 = extract<55:48>(v3008)
  t293 = extract<47:40>(v3008)
  t294 = extract<39:32>(v3008)
  t295 = extract<31:24>(v3008)
  t296 = extract<23:16>(v3008)
  t297 = extract<15:8>(v3008)
  t298 = extract<63:56>(v3097)
  t299 = extract<55:48>(v3097)
  t300 = extract<47:40>(v3097)
  t301 = extract<39:32>(v3097)
  t302 = extract<31:24>(v3097)
  t303 = extract<23:16>(v3097)
  t304 = extract<15:8>(v3097)
  t305 = extract<63:56>(v3042)
  t306 = extract<55:48>(v3042)
  t307 = extract<47:40>(v3042)
  t308 = extract<39:32>(v3042)
  t309 = extract<31:24>(v3042)
  t310 = extract<23:16>(v3042)
  t311 = extract<15:8>(v3042)
  t312 = extract<63:56>(v3185)
  t313 = extract<55:48>(v3185)
  t314 = extract<47:40>(v3185)
  t315 = extract<39:32>(v3185)
  t316 = extract<31:24>(v3185)
  t317 = extract<23:16>(v3185)
  t318 = extract<15:8>(v3185)
  t319 = (v3354 - v3361)
  t320 = (((v3292 == 1) ? 0x1 : 0x0) & 0x1)
  t321 = zext<?>(v3375)
  t322 = (extract<31:0>(v3373) & v3376)
  t323 = extract<63:56>(v3380)
  t324 = extract<55:48>(v3380)
  t325 = extract<47:40>(v3380)
  t326 = extract<39:32>(v3380)
  t327 = extract<31:24>(v3379)
  t328 = extract<23:16>(v3379)
  t329 = extract<15:8>(v3379)
  t330 = extract<63:56>(v3737)
  t331 = extract<55:48>(v3737)
  t332 = extract<47:40>(v3737)
  t333 = extract<39:32>(v3737)
  t334 = extract<63:56>(v3777)
  t335 = extract<55:48>(v3777)
  t336 = extract<47:40>(v3777)
  t337 = extract<39:32>(v3777)
  t338 = extract<31:24>(v3777)
  t339 = extract<23:16>(v3777)
  t340 = extract<15:8>(v3777)
  t341 = extract<63:56>(v3805)
  t342 = extract<55:48>(v3805)
  t343 = extract<47:40>(v3805)
  t344 = extract<39:32>(v3805)
  t345 = extract<31:24>(v3805)
  t346 = extract<23:16>(v3805)
  t347 = extract<15:8>(v3805)
  t348 = extract<63:56>(v3832)
  t349 = extract<55:48>(v3832)
  t350 = extract<47:40>(v3832)
  t351 = extract<39:32>(v3832)
  t352 = extract<31:24>(v3832)
  t353 = extract<23:16>(v3832)
  t354 = extract<15:8>(v3832)
  t355 = extract<63:56>(v4221)
  t356 = extract<55:48>(v4221)
  t357 = extract<47:40>(v4221)
  t358 = extract<39:32>(v4221)
  t359 = extract<31:24>(v4221)
  t360 = extract<23:16>(v4221)
  t361 = extract<15:8>(v4221)
  t362 = extract<63:56>(v4240)
  t363 = extract<55:48>(v4240)
  t364 = extract<47:40>(v4240)
  t365 = extract<39:32>(v4240)
  t366 = extract<31:24>(v4240)
  t367 = extract<23:16>(v4240)
  t368 = extract<15:8>(v4240)
  t369 = extract<63:56>(v4261)
  t370 = extract<55:48>(v4261)
  t371 = extract<47:40>(v4261)
  t372 = extract<39:32>(v4261)
  t373 = extract<31:24>(v4261)
  t374 = extract<23:16>(v4261)
  t375 = extract<15:8>(v4261)
  t376 = extract<63:56>(v4296)
  t377 = extract<55:48>(v4296)
  t378 = extract<47:40>(v4296)
  t379 = extract<39:32>(v4296)
  t380 = extract<31:24>(v4296)
  t381 = extract<23:16>(v4296)
  t382 = extract<15:8>(v4296)
  t383 = extract<63:56>(v4597)
  t384 = extract<55:48>(v4597)
  t385 = extract<47:40>(v4597)
  t386 = extract<39:32>(v4597)
  t387 = extract<31:24>(v4597)
  t388 = extract<23:16>(v4597)
  t389 = extract<15:8>(v4597)
  t390 = extract<63:56>(v4610)
  t391 = extract<55:48>(v4610)
  t392 = extract<47:40>(v4610)
  t393 = extract<39:32>(v4610)
  t394 = extract<31:24>(v4610)
  t395 = extract<23:16>(v4610)
  t396 = extract<15:8>(v4610)
  t397 = extract<63:56>(v4623)
  t398 = extract<55:48>(v4623)
  t399 = extract<47:40>(v4623)
  t400 = extract<39:32>(v4623)
  t401 = extract<31:24>(v4623)
  t402 = extract<23:16>(v4623)
  t403 = extract<15:8>(v4623)
  t404 = extract<63:56>(v5027)
  t405 = extract<55:48>(v5027)
  t406 = extract<47:40>(v5027)
  t407 = extract<39:32>(v5027)
  t408 = extract<31:24>(v5027)
  t409 = extract<23:16>(v5027)
  t410 = extract<15:8>(v5027)
  t411 = (v5122 - v5129)
  t412 = (extract<31:0>(v5141) & extract<31:0>(v5069))
  t413 = extract<63:56>(v5144)
  t414 = extract<55:48>(v5144)
  t415 = extract<47:40>(v5144)
  t416 = extract<39:32>(v5144)
  t417 = extract<31:24>(v5143)
  t418 = extract<23:16>(v5143)
  t419 = extract<15:8>(v5143)
  t420 = extract<63:56>(v5480)
  t421 = extract<55:48>(v5480)
  t422 = extract<47:40>(v5480)
  t423 = extract<39:32>(v5480)
  t424 = extract<31:24>(v5480)
  t425 = extract<23:16>(v5480)
  t426 = extract<15:8>(v5480)
  t427 = extract<63:56>(v5562)
  t428 = extract<55:48>(v5562)
  t429 = extract<47:40>(v5562)
  t430 = extract<39:32>(v5562)
  t431 = extract<31:24>(v5562)
  t432 = extract<23:16>(v5562)
  t433 = extract<15:8>(v5562)
  t434 = extract<63:56>(v5610)
  t435 = extract<55:48>(v5610)
  t436 = extract<47:40>(v5610)
  t437 = extract<39:32>(v5610)
  t438 = extract<31:24>(v5610)
  t439 = extract<23:16>(v5610)
  t440 = extract<15:8>(v5610)
  t441 = extract<63:56>(v5646)
  t442 = extract<55:48>(v5646)
  t443 = extract<47:40>(v5646)
  t444 = extract<39:32>(v5646)
  t445 = extract<31:24>(v5646)
  t446 = extract<23:16>(v5646)
  t447 = extract<15:8>(v5646)
  t448 = extract<63:56>(v5675)
  t449 = extract<55:48>(v5675)
  t450 = extract<47:40>(v5675)
  t451 = extract<39:32>(v5675)
  t452 = extract<31:24>(v5675)
  t453 = extract<23:16>(v5675)
  t454 = extract<15:8>(v5675)
  t455 = extract<63:56>(v5825)
  t456 = extract<55:48>(v5825)
  t457 = extract<47:40>(v5825)
  t458 = extract<39:32>(v5825)
  t459 = extract<31:24>(v5825)
  t460 = extract<23:16>(v5825)
  t461 = extract<15:8>(v5825)
  t462 = extract<63:56>(v5916)
  t463 = extract<55:48>(v5916)
  t464 = extract<47:40>(v5916)
  t465 = extract<39:32>(v5916)
  t466 = extract<31:24>(v5916)
  t467 = extract<23:16>(v5916)
  t468 = extract<15:8>(v5916)
  t469 = extract<63:56>(v5945)
  t470 = extract<55:48>(v5945)
  t471 = extract<47:40>(v5945)
  t472 = extract<39:32>(v5945)
  t473 = extract<31:24>(v5945)
  t474 = extract<23:16>(v5945)
  t475 = extract<15:8>(v5945)
  t476 = extract<63:56>(v5964)
  t477 = extract<55:48>(v5964)
  t478 = extract<47:40>(v5964)
  t479 = extract<39:32>(v5964)
  t480 = extract<31:24>(v5964)
  t481 = extract<23:16>(v5964)
  t482 = extract<15:8>(v5964)
  t483 = extract<63:56>(v5977)
  t484 = extract<55:48>(v5977)
  t485 = extract<47:40>(v5977)
  t486 = extract<39:32>(v5977)
  t487 = extract<31:24>(v5977)
  t488 = extract<23:16>(v5977)
  t489 = extract<15:8>(v5977)
  t490 = extract<63:56>(v6006)
  t491 = extract<55:48>(v6006)
  t492 = extract<47:40>(v6006)
  t493 = extract<39:32>(v6006)
  t494 = extract<31:24>(v6006)
  t495 = extract<23:16>(v6006)
  t496 = extract<15:8>(v6006)
  t497 = extract<63:56>(v6041)
  t498 = extract<55:48>(v6041)
  t499 = extract<47:40>(v6041)
  t500 = extract<39:32>(v6041)
  t501 = extract<31:24>(v6041)
  t502 = extract<23:16>(v6041)
  t503 = extract<15:8>(v6041)
  t504 = extract<63:56>(v6142)
  t505 = extract<55:48>(v6142)
  t506 = extract<47:40>(v6142)
  t507 = extract<39:32>(v6142)
  t508 = extract<31:24>(v6142)
  t509 = extract<23:16>(v6142)
  t510 = extract<15:8>(v6142)
  t511 = extract<7:0>(v6402)
  t512 = (0x2 * extract<7:0>(v6402))
  t513 = (0x3 * extract<7:0>(v6402))
  t514 = (0x4 * extract<7:0>(v6402))
  t515 = (0x5 * extract<7:0>(v6402))
  t516 = (0x6 * extract<7:0>(v6402))
  t517 = (0x7 * extract<7:0>(v6402))
  t518 = (0x8 * extract<7:0>(v6402))
  t519 = (0x9 * extract<7:0>(v6402))
  t520 = (0xa * extract<7:0>(v6402))
  t521 = (0xb * extract<7:0>(v6402))
  t522 = (0xc * extract<7:0>(v6402))
  t523 = (0xd * extract<7:0>(v6402))
  t524 = (0xe * extract<7:0>(v6402))
  t525 = (0xf * extract<7:0>(v6402))
  t526 = (0x10 * extract<7:0>(v6402))
  t527 = (0x11 * extract<7:0>(v6402))
  t528 = (0x12 * extract<7:0>(v6402))
  t529 = (0x13 * extract<7:0>(v6402))
  t530 = (0x14 * extract<7:0>(v6402))
  t531 = (0x15 * extract<7:0>(v6402))
  t532 = (0x16 * extract<7:0>(v6402))
  t533 = (0x17 * extract<7:0>(v6402))
  t534 = (0x18 * extract<7:0>(v6402))
  t535 = (0x19 * extract<7:0>(v6402))
  t536 = (0x1a * extract<7:0>(v6402))
  t537 = (0x1b * extract<7:0>(v6402))
  t538 = (0x1c * extract<7:0>(v6402))
  t539 = (0x1d * extract<7:0>(v6402))
  t540 = (0x1e * extract<7:0>(v6402))
  t541 = (0x1f * extract<7:0>(v6402))
  t542 = (0x20 * extract<7:0>(v6402))
  t543 = (0x21 * extract<7:0>(v6402))
  t544 = (0x22 * extract<7:0>(v6402))
  t545 = (0x23 * extract<7:0>(v6402))
  t546 = (0x24 * extract<7:0>(v6402))
  t547 = (0x25 * extract<7:0>(v6402))
  t548 = (0x26 * extract<7:0>(v6402))
  t549 = (0x27 * extract<7:0>(v6402))
  t550 = (0x28 * extract<7:0>(v6402))
  t551 = (0x29 * extract<7:0>(v6402))
  t552 = (0x2a * extract<7:0>(v6402))
  t553 = (0x2b * extract<7:0>(v6402))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401abd8d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14219de6a: mov rbp, rsp
    rbp = v2770;

    // 0x14219de74: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14219de83: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14219de8f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14219dec8: imul rcx, rdi
    rcx = t1;

    // 0x14219ded3: movzx edi, cl
    rdi = t2;

    // 0x14219dedd: mov rcx, rsi
    rcx = v2840;

    // 0x14219dee0: imul rcx, rdi
    rcx = t3;

    // 0x14219def8: mov r10, r9
    r10 = v2903;

    // 0x14219df13: mov r14, r9
    r14 = v2935;

    // 0x14219df27: setb r8b
    r8 = t4;

    // 0x14219df2e: add rdx, rcx
    rdx = t5;

    // 0x14219df38: sub rcx, rdx
    rcx = t6;

    // 0x14219df45: add rax, rcx
    rax = t7;

    // 0x14219df48: mov ebx, r8d
    rbx = t8;

    // 0x14219df4b: or bl, r10b
    rbx = t9;

    // 0x14219df4e: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14219df6b: imul rdi, rcx
    rdi = t10;

    // 0x14219df79: mov r10, rdi
    r10 = v3034;

    // 0x14219df7c: mov r11, rdi
    r11 = v3034;

    // 0x14219df7f: xor r10, r9
    r10 = t11;

    // 0x14219df82: imul r10, r9
    r10 = t12;

    // 0x14219df86: mov rcx, r10
    rcx = v3051;

    // 0x14219df89: shr rcx, 0x3c
    rcx = t13;

    // 0x14219df8d: mov rdi, r10
    rdi = v3051;

    // 0x14219df90: shr rdi, 0x20
    rdi = t14;

    // 0x14219df94: shr rdi, cl
    rdi = t15;

    // 0x14219df9e: imul rax, rcx
    rax = v2990;

    // 0x14219dfa2: add rax, rdx
    rax = t16;

    // 0x14219dfa9: xor rdi, r10
    rdi = t17;

    // 0x14219dfac: imul rdi, r9
    rdi = t18;

    // 0x14219dfba: mov r10, r11
    r10 = v3042;

    // 0x14219dfbd: xor r10, r9
    r10 = t19;

    // 0x14219dfc0: imul r10, r9
    r10 = t20;

    // 0x14219dfc4: mov rcx, r10
    rcx = v3138;

    // 0x14219dfc7: shr rcx, 0x3c
    rcx = t21;

    // 0x14219dfcb: mov rdx, r10
    rdx = v3138;

    // 0x14219dfce: shr rdx, 0x20
    rdx = t22;

    // 0x14219dfd2: shr rdx, cl
    rdx = t23;

    // 0x14219dfd5: xor rdx, r10
    rdx = t24;

    // 0x14219dfd8: imul rdx, r9
    rdx = t25;

    // 0x14219dfdc: xor rdx, rdi
    rdx = t26;

    // 0x14219dfdf: mov rbx, rdi
    rbx = v3123;

    // 0x14219dfec: mov r10, r11
    r10 = v3042;

    // 0x14219dfef: mov rdi, r11
    rdi = v3042;

    // 0x14219dff9: xor r10, r9
    r10 = t27;

    // 0x14219dffc: imul r10, r9
    r10 = t28;

    // 0x14219e000: mov rcx, r10
    rcx = v3211;

    // 0x14219e003: shr rcx, 0x3c
    rcx = t29;

    // 0x14219e007: mov r11, r10
    r11 = v3211;

    // 0x14219e00a: shr r11, 0x20
    r11 = t30;

    // 0x14219e00e: shr r11, cl
    r11 = t31;

    // 0x14219e01b: xor rcx, rdx
    rcx = t32;

    // 0x14219e01e: xor r11, r10
    r11 = t33;

    // 0x14219e021: imul r11, r9
    r11 = t34;

    // 0x14219e025: xor r11, rbx
    r11 = t35;

    // 0x14219e039: xor rdx, r11
    rdx = t36;

    // 0x14219e03c: or rdx, rcx
    rdx = t37;

    // 0x14219e03f: sete dl
    rdx = t38;

    // 0x14219e04c: mov r10, rdi
    r10 = v3191;

    // 0x14219e04f: xor r10, r9
    r10 = t39;

    // 0x14219e052: imul r10, r9
    r10 = t40;

    // 0x14219e056: mov rcx, r10
    rcx = v3307;

    // 0x14219e059: shr rcx, 0x3c
    rcx = t41;

    // 0x14219e05d: mov r11, r10
    r11 = v3307;

    // 0x14219e060: shr r11, 0x20
    r11 = t42;

    // 0x14219e064: shr r11, cl
    r11 = t43;

    // 0x14219e067: xor r11, r10
    r11 = t44;

    // 0x14219e06a: imul r11, r9
    r11 = t45;

    // 0x14219e06e: and dl, r14b
    rdx = t46;

    // 0x14219e071: xor r11, rbx
    r11 = t47;

    // 0x14219e087: sete r9b
    r9 = t48;

    // 0x14219e08b: movzx ecx, dl
    rcx = t49;

    // 0x14219e08e: and r9d, ecx
    r9 = t50;

    // 0x14219e091: mov r14, r9
    r14 = v3380;

    // 0x14219e09b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14219e0ad: mov r9, rdi
    r9 = v3400;

    // 0x14219e0b0: xor r9, rdx
    r9 = v3402;

    // 0x14219e0b7: mov rcx, r9
    rcx = v3413;

    // 0x14219e0be: mov r15, r9
    r15 = v3413;

    // 0x14219e0d2: mov r11, rdi
    r11 = v3400;

    // 0x14219e0d5: xor r11, r10
    r11 = v3442;

    // 0x14219e0dc: mov rcx, r11
    rcx = v3453;

    // 0x14219e0e3: mov rbx, r11
    rbx = v3453;

    // 0x14219e115: mov r10, rdi
    r10 = v3400;

    // 0x14219e118: xor r10, rdx
    r10 = v3520;

    // 0x14219e11f: mov rcx, r10
    rcx = v3531;

    // 0x14219e126: mov r11, r10
    r11 = v3531;

    // 0x14219e151: mov rax, qword ptr [rbp - 0x18]
    rax = v2903;

    // 0x14219e167: mov r10, rdi
    r10 = v3400;

    // 0x14219e16a: xor r10, r9
    r10 = v3618;

    // 0x14219e171: mov rcx, r10
    rcx = v3629;

    // 0x14219e178: mov r11, r10
    r11 = v3629;

    // 0x14219e1c0: or rcx, r14
    rcx = v3387;

    // 0x14219e1ce: mov rdx, rax
    rdx = v3755;

    // 0x14219e1d1: or rdx, r9
    rdx = v3768;

    // 0x14219e1d4: or rdx, rcx
    rdx = t51;

    // 0x14219e1e1: imul rcx, rdx
    rcx = t52;

    // 0x14219e1e5: mov rax, rdx
    rax = v3777;

    // 0x14219e1f9: add rdx, rcx
    rdx = t53;

    // 0x14219e20a: imul rcx, rax
    rcx = t54;

    // 0x14219e218: add rax, rcx
    rax = t55;

    // 0x14219e22c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2673;

    // 0x14219e230: mov r9, qword ptr [rbx + 0xc0]
    r9 = v2390;

    // 0x14219e23e: mov rcx, rax
    rcx = v3864;

    // 0x14219e244: mov rdx, rcx
    rdx = v3868;

    // 0x14219e257: mov r10, qword ptr [rbp - 8]
    r10 = v3080;

    // 0x14219e25b: imul r8, r10
    r8 = v3888;

    // 0x14219e28e: imul rdx, r10
    rdx = v3970;

    // 0x14219e29f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2805;

    // 0x14219e2a9: mov rdx, rcx
    rdx = v4011;

    // 0x14219e2bc: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4019;

    // 0x14219e2e1: mov r8, rdi
    r8 = v3400;

    // 0x14219e2e7: mov r9, rdi
    r9 = v3400;

    // 0x14219e2f8: mov r15, r14
    r15 = v4125;

    // 0x14219e30a: add r15, rax
    r15 = v4138;

    // 0x14219e314: mov rsi, rdi
    rsi = v4161;

    // 0x14219e31b: add rsi, r15
    rsi = v4153;

    // 0x14219e338: mov r11, rsi
    r11 = v4174;

    // 0x14219e33e: mov rcx, rsi
    rcx = v4174;

    // 0x14219e341: add rsi, rdx
    rsi = v4198;

    // 0x14219e344: mov rdx, rbx
    rdx = v3860;

    // 0x14219e347: mov rbx, qword ptr [rbx + 0x50]
    rbx = v2054;

    // 0x14219e359: imul rbx, r10
    rbx = t56;

    // 0x14219e35d: add rbx, qword ptr [rdx + 0x30]
    rbx = t57;

    // 0x14219e368: mov r10, qword ptr [rbp - 0x58]
    r10 = v3805;

    // 0x14219e36c: imul r10, qword ptr [rdx + 0x100]
    r10 = t58;

    // 0x14219e378: add r11, r11
    r11 = v4202;

    // 0x14219e37b: mov rbx, rsi
    rbx = v4211;

    // 0x14219e37e: sub rsi, r11
    rsi = v4211;

    // 0x14219e381: mov rax, qword ptr [rbp - 0x50]
    rax = v3832;

    // 0x14219e385: imul rax, qword ptr [rdx + 0x120]
    rax = t59;

    // 0x14219e391: imul r12, qword ptr [rbp - 0x18]
    r12 = v4079;

    // 0x14219e3bf: mov rax, r13
    rax = v4191;

    // 0x14219e3dc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3400;

    // 0x14219e449: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x14219e44d: mov rdi, qword ptr [rax]
    rdi = v2710;

    // 0x14219e454: mov r9, qword ptr [rax + 8]
    r9 = v2048;

    // 0x14219e463: mov rdi, qword ptr [rax + 0xe8]
    rdi = v2051;

    // 0x14219e471: mov rdi, qword ptr [rax + 0x150]
    rdi = v2403;

    // 0x14219e47c: mov rdi, qword ptr [rax + 0x170]
    rdi = v2049;

    // 0x14219e494: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3097;

    // 0x14219e4aa: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3921;

    // 0x14219e4b5: mov r15, qword ptr [rbp - 0x98]
    r15 = v4364;

    // 0x14219e4c9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3990;

    // 0x14219e4ed: mov rax, r15
    rax = v4711;

    // 0x14219e4f0: mov r13, r15
    r13 = v4711;

    // 0x14219e503: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4740;

    // 0x14219e518: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4050;

    // 0x14219e51c: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4311;

    // 0x14219e531: mov r10, qword ptr [rbp - 0x60]
    r10 = v4221;

    // 0x14219e535: mov rsi, r10
    rsi = v4787;

    // 0x14219e538: xor rsi, rdx
    rsi = t60;

    // 0x14219e53b: imul rsi, rdx
    rsi = t61;

    // 0x14219e53f: mov rcx, rsi
    rcx = v4798;

    // 0x14219e542: shr rcx, 0x3c
    rcx = t62;

    // 0x14219e546: mov rax, rsi
    rax = v4798;

    // 0x14219e549: shr rax, 0x20
    rax = t63;

    // 0x14219e54d: shr rax, cl
    rax = t64;

    // 0x14219e550: xor rax, rsi
    rax = t65;

    // 0x14219e55d: mov r8, r10
    r8 = v4787;

    // 0x14219e560: mov r11, r10
    r11 = v4787;

    // 0x14219e563: xor r8, rsi
    r8 = t66;

    // 0x14219e566: imul r8, rsi
    r8 = t67;

    // 0x14219e56a: mov rcx, r8
    rcx = v4847;

    // 0x14219e56d: shr rcx, 0x3c
    rcx = t68;

    // 0x14219e571: mov r10, r8
    r10 = v4847;

    // 0x14219e574: shr r10, 0x20
    r10 = t69;

    // 0x14219e578: shr r10, cl
    r10 = t70;

    // 0x14219e57b: imul rax, rdx
    rax = t71;

    // 0x14219e57f: xor r10, r8
    r10 = t72;

    // 0x14219e582: imul r10, rsi
    r10 = t73;

    // 0x14219e590: mov rsi, r11
    rsi = v4838;

    // 0x14219e593: mov rbx, r11
    rbx = v4838;

    // 0x14219e596: xor rsi, rdx
    rsi = t74;

    // 0x14219e599: imul rsi, rdx
    rsi = t75;

    // 0x14219e59d: mov rcx, rsi
    rcx = v4904;

    // 0x14219e5a0: shr rcx, 0x3c
    rcx = t76;

    // 0x14219e5a4: mov r11, rsi
    r11 = v4904;

    // 0x14219e5a7: shr r11, 0x20
    r11 = t77;

    // 0x14219e5ab: shr r11, cl
    r11 = t78;

    // 0x14219e5ae: xor r11, rsi
    r11 = t79;

    // 0x14219e5b1: imul r11, rdx
    r11 = t80;

    // 0x14219e5b5: xor r11, rax
    r11 = t81;

    // 0x14219e5c2: xor r8, r11
    r8 = t82;

    // 0x14219e5cf: mov rsi, rbx
    rsi = v4895;

    // 0x14219e5d2: xor rsi, rdx
    rsi = t83;

    // 0x14219e5d5: imul rsi, rdx
    rsi = t84;

    // 0x14219e5d9: mov rcx, rsi
    rcx = v4971;

    // 0x14219e5dc: shr rcx, 0x3c
    rcx = t85;

    // 0x14219e5e0: mov r11, rsi
    r11 = v4971;

    // 0x14219e5e3: shr r11, 0x20
    r11 = t86;

    // 0x14219e5e7: shr r11, cl
    r11 = t87;

    // 0x14219e5ea: xor r11, rsi
    r11 = t88;

    // 0x14219e5ed: imul r11, rdx
    r11 = t89;

    // 0x14219e5f1: xor r11, rax
    r11 = t90;

    // 0x14219e5fe: xor rcx, r11
    rcx = t91;

    // 0x14219e601: xor r10, rax
    r10 = t92;

    // 0x14219e612: add rsi, r10
    rsi = t93;

    // 0x14219e617: or rcx, r8
    rcx = t94;

    // 0x14219e61a: sete dl
    rdx = t95;

    // 0x14219e627: mov r11, rbx
    r11 = v4895;

    // 0x14219e62a: xor r11, r8
    r11 = t96;

    // 0x14219e62d: imul r11, r8
    r11 = t97;

    // 0x14219e631: mov rcx, r11
    rcx = v5082;

    // 0x14219e634: shr rcx, 0x3c
    rcx = t98;

    // 0x14219e638: mov rbx, r11
    rbx = v5082;

    // 0x14219e63b: shr rbx, 0x20
    rbx = t99;

    // 0x14219e63f: shr rbx, cl
    rbx = t100;

    // 0x14219e642: xor rbx, r11
    rbx = t101;

    // 0x14219e645: imul rbx, r8
    rbx = t102;

    // 0x14219e649: xor rbx, rax
    rbx = t103;

    // 0x14219e65e: sete al
    rax = t104;

    // 0x14219e661: and eax, edx
    rax = t105;

    // 0x14219e663: mov r10, rax
    r10 = v5144;

    // 0x14219e674: mov r8, qword ptr [rbp - 0x90]
    r8 = v3042;

    // 0x14219e67b: xor r8, rax
    r8 = t106;

    // 0x14219e67e: imul r8, rax
    r8 = t107;

    // 0x14219e682: mov rcx, r8
    rcx = v5175;

    // 0x14219e685: shr rcx, 0x3c
    rcx = t108;

    // 0x14219e689: mov rdx, r8
    rdx = v5175;

    // 0x14219e68c: shr rdx, 0x20
    rdx = t109;

    // 0x14219e690: shr rdx, cl
    rdx = t110;

    // 0x14219e693: xor rdx, r8
    rdx = t111;

    // 0x14219e696: imul rdx, rax
    rdx = t112;

    // 0x14219e69a: xor rdx, qword ptr [rbp - 0xe8]
    rdx = t113;

    // 0x14219e6a1: imul rsi, r10
    rsi = t114;

    // 0x14219e6a5: mov rax, qword ptr [rbp - 0x20]
    rax = v2935;

    // 0x14219e6a9: mov r10, qword ptr [rbp - 0x68]
    r10 = v2818;

    // 0x14219e6c1: sub r11, rsi
    r11 = t115;

    // 0x14219e6c4: imul r11, rax
    r11 = v5252;

    // 0x14219e6c8: add r11, rsi
    r11 = t116;

    // 0x14219e6cb: mov r8, rdx
    r8 = v5215;

    // 0x14219e6ce: sub r8, r11
    r8 = t117;

    // 0x14219e6db: mov r14, qword ptr [rbp - 0x48]
    r14 = v3400;

    // 0x14219e6df: xor r14, rbx
    r14 = v5282;

    // 0x14219e6e6: mov rcx, r14
    rcx = v5293;

    // 0x14219e6ed: mov rsi, r14
    rsi = v5293;

    // 0x14219e701: add rcx, r8
    rcx = t118;

    // 0x14219e704: imul rcx, qword ptr [rbp - 0x88]
    rcx = t119;

    // 0x14219e716: sub r15, r11
    r15 = t120;

    // 0x14219e719: sub r15, rcx
    r15 = t121;

    // 0x14219e72a: mov r12, qword ptr [rbp - 0x70]
    r12 = v3755;

    // 0x14219e72e: imul r15, r12
    r15 = v5346;

    // 0x14219e732: mov r8, rsi
    r8 = v5365;

    // 0x14219e735: sub r8, r11
    r8 = t122;

    // 0x14219e738: sub r8, rcx
    r8 = t123;

    // 0x14219e73b: sub r8, r15
    r8 = t124;

    // 0x14219e748: add rbx, r8
    rbx = t125;

    // 0x14219e74b: add r11, qword ptr [rbp - 0x10]
    r11 = t126;

    // 0x14219e74f: add r11, rcx
    r11 = t127;

    // 0x14219e752: add r11, r15
    r11 = t128;

    // 0x14219e755: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3699;

    // 0x14219e76a: add r11, rax
    r11 = t129;

    // 0x14219e76d: mov rcx, r10
    rcx = v5228;

    // 0x14219e776: mov r14, rdi
    r14 = v4657;

    // 0x14219e77c: add r11, rbx
    r11 = v5446;

    // 0x14219e77f: sub r9, r14
    r9 = v4582;

    // 0x14219e782: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3737;

    // 0x14219e786: imul rcx, r9
    rcx = t130;

    // 0x14219e78a: mov rbx, qword ptr [rbp - 8]
    rbx = v4610;

    // 0x14219e78e: sub rbx, r14
    rbx = v5502;

    // 0x14219e791: add r14, rcx
    r14 = v5498;

    // 0x14219e794: sub rbx, rcx
    rbx = t131;

    // 0x14219e797: sub r9, rcx
    r9 = t132;

    // 0x14219e79a: imul rbx, r12
    rbx = v5520;

    // 0x14219e79e: add r14, rbx
    r14 = t133;

    // 0x14219e7a1: sub r9, rbx
    r9 = t134;

    // 0x14219e7a8: mov r12, r15
    r12 = v5438;

    // 0x14219e7ab: add r9, r14
    r9 = v5540;

    // 0x14219e7ae: mov r10, qword ptr [rbp - 0x40]
    r10 = v2673;

    // 0x14219e7c3: mov rax, qword ptr [rbp - 0x60]
    rax = v4221;

    // 0x14219e7c7: imul rcx, rax
    rcx = t135;

    // 0x14219e7cb: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3777;

    // 0x14219e7d2: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4240;

    // 0x14219e7d9: imul r9, r8
    r9 = t136;

    // 0x14219e7dd: add r9, rcx
    r9 = t137;

    // 0x14219e7f1: imul r9, rax
    r9 = t138;

    // 0x14219e7f5: imul r9, r8
    r9 = t139;

    // 0x14219e7f9: add r9, rcx
    r9 = t140;

    // 0x14219e80a: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t141;

    // 0x14219e812: imul rcx, r8
    rcx = t142;

    // 0x14219e816: add rcx, qword ptr [rbp - 0xf8]
    rcx = t143;

    // 0x14219e824: mov rcx, rdi
    rcx = v4657;

    // 0x14219e827: mov rax, qword ptr [rbp - 0xb0]
    rax = v4584;

    // 0x14219e82e: or rcx, rax
    rcx = v5696;

    // 0x14219e831: lea r9, [rdi + rax]
    r9 = v5696;

    // 0x14219e835: mov rbx, r9
    rbx = v5705;

    // 0x14219e83b: mov rcx, rax
    rcx = v5696;

    // 0x14219e86e: or rdi, r9
    rdi = v5774;

    // 0x14219e871: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4597;

    // 0x14219e878: sub rcx, rdi
    rcx = v5811;

    // 0x14219e87b: imul rcx, r8
    rcx = t144;

    // 0x14219e87f: add rcx, rdi
    rcx = v5821;

    // 0x14219e893: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3400;

    // 0x14219e89b: mov r9, qword ptr [rbp - 0x108]
    r9 = v2867;

    // 0x14219e8a2: sub rdi, r9
    rdi = t145;

    // 0x14219e8a5: imul rdi, qword ptr [rbp - 0x78]
    rdi = t146;

    // 0x14219e8aa: add rdi, r9
    rdi = t147;

    // 0x14219e8ad: sub r13, rdi
    r13 = t148;

    // 0x14219e8b0: mov r14, qword ptr [rbp - 0x70]
    r14 = v3755;

    // 0x14219e8b4: imul r13, r14
    r13 = v5874;

    // 0x14219e8b8: sub rcx, rdi
    rcx = t149;

    // 0x14219e8bb: add rdi, r13
    rdi = t150;

    // 0x14219e8be: sub rcx, r13
    rcx = t151;

    // 0x14219e8c5: add rcx, rdi
    rcx = v5896;

    // 0x14219e8d9: imul rcx, qword ptr [rbp - 0x100]
    rcx = t152;

    // 0x14219e8e1: imul rcx, r8
    rcx = t153;

    // 0x14219e8e5: add rcx, qword ptr [rbp - 0x90]
    rcx = t154;

    // 0x14219e8f3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4261;

    // 0x14219e8fe: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4296;

    // 0x14219e909: mov rcx, qword ptr [rbp - 8]
    rcx = v4610;

    // 0x14219e90d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4640;

    // 0x14219e911: sub rcx, rdi
    rcx = v5990;

    // 0x14219e914: imul rcx, r8
    rcx = t155;

    // 0x14219e918: add rcx, rdi
    rcx = v6002;

    // 0x14219e922: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4623;

    // 0x14219e929: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4675;

    // 0x14219e92d: sub rcx, rdi
    rcx = v6025;

    // 0x14219e930: imul rcx, r8
    rcx = t156;

    // 0x14219e934: add rcx, rdi
    rcx = v6037;

    // 0x14219e948: add rcx, qword ptr [rbp - 0x18]
    rcx = t157;

    // 0x14219e94c: mov rax, qword ptr [rbp - 0x28]
    rax = v5144;

    // 0x14219e950: imul rcx, rax
    rcx = t158;

    // 0x14219e954: sub rdx, rcx
    rdx = t159;

    // 0x14219e961: add rdi, rdx
    rdi = t160;

    // 0x14219e964: mov r9, qword ptr [rbp - 0x88]
    r9 = v3380;

    // 0x14219e96b: imul rdi, r9
    rdi = t161;

    // 0x14219e96f: mov r8, qword ptr [rbp - 0x10]
    r8 = v4569;

    // 0x14219e973: add rcx, r8
    rcx = t162;

    // 0x14219e976: add rcx, rdi
    rcx = t163;

    // 0x14219e983: sub rdx, rcx
    rdx = t164;

    // 0x14219e990: add rdi, rcx
    rdi = t165;

    // 0x14219e997: add rdi, rdx
    rdi = v6130;

    // 0x14219e9c2: imul rcx, rax
    rcx = t166;

    // 0x14219e9d0: imul rdx, rax
    rdx = t167;

    // 0x14219e9de: add rsi, rdx
    rsi = t168;

    // 0x14219e9e1: imul rsi, qword ptr [rbp - 0x20]
    rsi = v6204;

    // 0x14219e9e6: sub rdx, rsi
    rdx = t169;

    // 0x14219e9f3: lea rdi, [rdx + rax]
    rdi = t170;

    // 0x14219e9f7: add rdi, 0x95b10
    rdi = t171;

    // 0x14219e9fe: imul rdi, r9
    rdi = t172;

    // 0x14219ea02: sub rdx, rdi
    rdx = t173;

    // 0x14219ea0f: add r8, rdx
    r8 = t174;

    // 0x14219ea12: imul r8, r14
    r8 = v6250;

    // 0x14219ea16: sub rdx, r8
    rdx = t175;

    // 0x14219ea23: add r9, rdx
    r9 = t176;

    // 0x14219ea2a: add rcx, qword ptr [rbp - 0x80]
    rcx = t177;

    // 0x14219ea2e: add rcx, rsi
    rcx = t178;

    // 0x14219ea31: add rcx, rdi
    rcx = t179;

    // 0x14219ea34: add rcx, r8
    rcx = t180;

    // 0x14219ea37: add rcx, r9
    rcx = v6308;

    // 0x14219ea44: add rdx, rcx
    rdx = t181;

    // 0x14219ea47: add rdx, r11
    rdx = t182;

    // 0x14219ea4a: mov r12, r10
    r12 = v5570;

    // 0x14219ea54: pop rbp
    rbp = v2057;

    // 0x14039f4f8: mov rsp, r12
    rsp = v6342;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5562;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5610;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5646;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5675;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5825;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5916;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5945;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5964;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5977;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6006;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6041;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039f508: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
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
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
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
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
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

    // 0x1403e15a8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401abd9e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401abdaf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14219de69: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14219de7c: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t267;
    *(uint8_t*)0x7fff001fed46 = t268;
    *(uint8_t*)0x7fff001fed45 = t269;
    *(uint8_t*)0x7fff001fed44 = t270;
    *(uint8_t*)0x7fff001fed43 = t271;
    *(uint8_t*)0x7fff001fed42 = t272;
    *(uint8_t*)0x7fff001fed41 = t273;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x14219de8b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14219decc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t274;
    *(uint8_t*)0x7fff001fed3e = t275;
    *(uint8_t*)0x7fff001fed3d = t276;
    *(uint8_t*)0x7fff001fed3c = t277;
    *(uint8_t*)0x7fff001fed3b = t278;
    *(uint8_t*)0x7fff001fed3a = t279;
    *(uint8_t*)0x7fff001fed39 = t280;
    *(uint64_t*)0x7fff001fed38 = v2850;

    // 0x14219ded3: movzx edi, cl
    *(bytes<0>*)<sym> = t281;
    *(bytes<0>*)<sym> = t282;

    // 0x14219ded6: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t283;
    *(uint8_t*)0x7fff001fed2e = t284;
    *(uint8_t*)0x7fff001fed2d = t285;
    *(uint8_t*)0x7fff001fed2c = t286;
    *(uint8_t*)0x7fff001fed2b = t287;
    *(uint8_t*)0x7fff001fed2a = t288;
    *(uint8_t*)0x7fff001fed29 = t289;
    *(uint64_t*)0x7fff001fed28 = v2867;

    // 0x14219def1: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x4034fae820085bc8;

    // 0x14219defb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x14219df0c: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x8959330078102f0e;

    // 0x14219df16: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2935;

    // 0x14219df24: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x8959330078102f0d;

    // 0x14219df48: mov ebx, r8d
    *(bytes<0>*)<sym> = t290;

    // 0x14219df56: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x14219df5a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t291;
    *(uint8_t*)0x7fff001fed36 = t292;
    *(uint8_t*)0x7fff001fed35 = t293;
    *(uint8_t*)0x7fff001fed34 = t294;
    *(uint8_t*)0x7fff001fed33 = t295;
    *(uint8_t*)0x7fff001fed32 = t296;
    *(uint8_t*)0x7fff001fed31 = t297;
    *(uint64_t*)0x7fff001fed30 = v3008;

    // 0x14219df9a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3080;

    // 0x14219dfa5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t298;
    *(uint8_t*)0x7fff001fedfe = t299;
    *(uint8_t*)0x7fff001fedfd = t300;
    *(uint8_t*)0x7fff001fedfc = t301;
    *(uint8_t*)0x7fff001fedfb = t302;
    *(uint8_t*)0x7fff001fedfa = t303;
    *(uint8_t*)0x7fff001fedf9 = t304;
    *(uint64_t*)0x7fff001fedf8 = v3097;

    // 0x14219dff2: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t305;
    *(uint8_t*)0x7fff001feda6 = t306;
    *(uint8_t*)0x7fff001feda5 = t307;
    *(uint8_t*)0x7fff001feda4 = t308;
    *(uint8_t*)0x7fff001feda3 = t309;
    *(uint8_t*)0x7fff001feda2 = t310;
    *(uint8_t*)0x7fff001feda1 = t311;
    *(uint64_t*)0x7fff001feda0 = v3042;

    // 0x14219e028: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t312;
    *(uint8_t*)0x7fff001fed4e = t313;
    *(uint8_t*)0x7fff001fed4d = t314;
    *(uint8_t*)0x7fff001fed4c = t315;
    *(uint8_t*)0x7fff001fed4b = t316;
    *(uint8_t*)0x7fff001fed4a = t317;
    *(uint8_t*)0x7fff001fed49 = t318;
    *(uint64_t*)0x7fff001fed48 = v3185;

    // 0x14219e07e: cmp r11, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x14219e08b: movzx ecx, dl
    *(bytes<0>*)<sym> = t320;
    *(bytes<0>*)<sym> = t321;

    // 0x14219e08e: and r9d, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x14219e094: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t323;
    *(uint8_t*)0x7fff001fedae = t324;
    *(uint8_t*)0x7fff001fedad = t325;
    *(uint8_t*)0x7fff001fedac = t326;
    *(uint8_t*)0x7fff001fedab = t327;
    *(uint8_t*)0x7fff001fedaa = t328;
    *(uint8_t*)0x7fff001feda9 = t329;
    *(uint64_t*)0x7fff001feda8 = v3380;

    // 0x14219e13a: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0xa8;
    *(uint8_t*)0x7fff001fed5e = 0x4c;
    *(uint8_t*)0x7fff001fed5d = 0x6d;
    *(uint8_t*)0x7fff001fed5c = 0x65;
    *(uint8_t*)0x7fff001fed5b = 0x4c;
    *(uint8_t*)0x7fff001fed5a = 0x48;
    *(uint8_t*)0x7fff001fed59 = 0xa9;
    *(uint64_t*)0x7fff001fed58 = v3489;

    // 0x14219e198: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcef71b7305669512;

    // 0x14219e1ab: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3699;

    // 0x14219e1c3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t330;
    *(uint8_t*)0x7fff001fedbe = t331;
    *(uint8_t*)0x7fff001fedbd = t332;
    *(uint8_t*)0x7fff001fedbc = t333;
    *(uint8_t*)0x7fff001fedbb = t327;
    *(uint8_t*)0x7fff001fedba = t328;
    *(uint8_t*)0x7fff001fedb9 = t329;
    *(uint64_t*)0x7fff001fedb8 = v3737;

    // 0x14219e1ca: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3755;

    // 0x14219e1e8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t334;
    *(uint8_t*)0x7fff001fed56 = t335;
    *(uint8_t*)0x7fff001fed55 = t336;
    *(uint8_t*)0x7fff001fed54 = t337;
    *(uint8_t*)0x7fff001fed53 = t338;
    *(uint8_t*)0x7fff001fed52 = t339;
    *(uint8_t*)0x7fff001fed51 = t340;
    *(uint64_t*)0x7fff001fed50 = v3777;

    // 0x14219e1fc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t341;
    *(uint8_t*)0x7fff001fedde = t342;
    *(uint8_t*)0x7fff001feddd = t343;
    *(uint8_t*)0x7fff001feddc = t344;
    *(uint8_t*)0x7fff001feddb = t345;
    *(uint8_t*)0x7fff001fedda = t346;
    *(uint8_t*)0x7fff001fedd9 = t347;
    *(uint64_t*)0x7fff001fedd8 = v3805;

    // 0x14219e21b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t348;
    *(uint8_t*)0x7fff001fede6 = t349;
    *(uint8_t*)0x7fff001fede5 = t350;
    *(uint8_t*)0x7fff001fede4 = t351;
    *(uint8_t*)0x7fff001fede3 = t352;
    *(uint8_t*)0x7fff001fede2 = t353;
    *(uint8_t*)0x7fff001fede1 = t354;
    *(uint64_t*)0x7fff001fede0 = v3832;

    // 0x14219e262: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3862;

    // 0x14219e269: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3921;

    // 0x14219e277: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xc8;
    *(uint8_t*)0x7fff001fedce = 0xe0;
    *(uint8_t*)0x7fff001fedcd = 0xb3;
    *(uint8_t*)0x7fff001fedcc = 0x81;
    *(uint8_t*)0x7fff001fedcb = 0x83;
    *(uint8_t*)0x7fff001fedca = 0x14;
    *(uint8_t*)0x7fff001fedc9 = 0xa6;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x14219e298: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xaa;
    *(uint8_t*)0x7fff001fed8e = 0xa9;
    *(uint8_t*)0x7fff001fed8d = 0xfd;
    *(uint8_t*)0x7fff001fed8c = 0xf2;
    *(uint8_t*)0x7fff001fed8b = 0xe6;
    *(uint8_t*)0x7fff001fed8a = 0x5;
    *(uint8_t*)0x7fff001fed89 = 0x30;
    *(uint64_t*)0x7fff001fed88 = v3990;

    // 0x14219e2c4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4050;

    // 0x14219e2dd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3400;

    // 0x14219e306: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4138;

    // 0x14219e34b: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t355;
    *(uint8_t*)0x7fff001fedd6 = t356;
    *(uint8_t*)0x7fff001fedd5 = t357;
    *(uint8_t*)0x7fff001fedd4 = t358;
    *(uint8_t*)0x7fff001fedd3 = t359;
    *(uint8_t*)0x7fff001fedd2 = t360;
    *(uint8_t*)0x7fff001fedd1 = t361;
    *(uint64_t*)0x7fff001fedd0 = v4221;

    // 0x14219e361: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t362;
    *(uint8_t*)0x7fff001fed76 = t363;
    *(uint8_t*)0x7fff001fed75 = t364;
    *(uint8_t*)0x7fff001fed74 = t365;
    *(uint8_t*)0x7fff001fed73 = t366;
    *(uint8_t*)0x7fff001fed72 = t367;
    *(uint8_t*)0x7fff001fed71 = t368;
    *(uint64_t*)0x7fff001fed70 = v4240;

    // 0x14219e374: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t369;
    *(uint8_t*)0x7fff001fedde = t370;
    *(uint8_t*)0x7fff001feddd = t371;
    *(uint8_t*)0x7fff001feddc = t372;
    *(uint8_t*)0x7fff001feddb = t373;
    *(uint8_t*)0x7fff001fedda = t374;
    *(uint8_t*)0x7fff001fedd9 = t375;
    *(uint64_t*)0x7fff001fedd8 = v4261;

    // 0x14219e38d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t376;
    *(uint8_t*)0x7fff001fede6 = t377;
    *(uint8_t*)0x7fff001fede5 = t378;
    *(uint8_t*)0x7fff001fede4 = t379;
    *(uint8_t*)0x7fff001fede3 = t380;
    *(uint8_t*)0x7fff001fede2 = t381;
    *(uint8_t*)0x7fff001fede1 = t382;
    *(uint64_t*)0x7fff001fede0 = v4296;

    // 0x14219e396: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xc7;
    *(uint8_t*)0x7fff001fed96 = 0x32;
    *(uint8_t*)0x7fff001fed95 = 0x6f;
    *(uint8_t*)0x7fff001fed94 = 0xad;
    *(uint8_t*)0x7fff001fed93 = 0xe;
    *(uint8_t*)0x7fff001fed92 = 0x7c;
    *(uint8_t*)0x7fff001fed91 = 0x78;
    *(uint64_t*)0x7fff001fed90 = v4311;

    // 0x14219e3b8: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4337;

    // 0x14219e3c6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4364;

    // 0x14219e3f8: cmp qword ptr [rbp - 0x10], r15
    *(bytes<0>*)<sym> = v4138;

    // 0x14219e41a: cmp r13, r15
    *(bytes<0>*)<sym> = v4191;

    // 0x14219e42e: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219e445: cmp rbx, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v4355;

    // 0x14219e450: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xaf;
    *(uint8_t*)0x7fff001fee26 = 0x83;
    *(uint8_t*)0x7fff001fee25 = 0x74;
    *(uint8_t*)0x7fff001fee24 = 0xf6;
    *(uint8_t*)0x7fff001fee23 = 0x94;
    *(uint8_t*)0x7fff001fee22 = 0xde;
    *(uint8_t*)0x7fff001fee21 = 0x3b;
    *(uint64_t*)0x7fff001fee20 = v4569;

    // 0x14219e45c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4584;

    // 0x14219e46a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t383;
    *(uint8_t*)0x7fff001fed7e = t384;
    *(uint8_t*)0x7fff001fed7d = t385;
    *(uint8_t*)0x7fff001fed7c = t386;
    *(uint8_t*)0x7fff001fed7b = t387;
    *(uint8_t*)0x7fff001fed7a = t388;
    *(uint8_t*)0x7fff001fed79 = t389;
    *(uint64_t*)0x7fff001fed78 = v4597;

    // 0x14219e478: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t390;
    *(uint8_t*)0x7fff001fee2e = t391;
    *(uint8_t*)0x7fff001fee2d = t392;
    *(uint8_t*)0x7fff001fee2c = t393;
    *(uint8_t*)0x7fff001fee2b = t394;
    *(uint8_t*)0x7fff001fee2a = t395;
    *(uint8_t*)0x7fff001fee29 = t396;
    *(uint64_t*)0x7fff001fee28 = v4610;

    // 0x14219e483: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t397;
    *(uint8_t*)0x7fff001fed6e = t398;
    *(uint8_t*)0x7fff001fed6d = t399;
    *(uint8_t*)0x7fff001fed6c = t400;
    *(uint8_t*)0x7fff001fed6b = t401;
    *(uint8_t*)0x7fff001fed6a = t402;
    *(uint8_t*)0x7fff001fed69 = t403;
    *(uint64_t*)0x7fff001fed68 = v4623;

    // 0x14219e49c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4640;

    // 0x14219e4d4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4675;

    // 0x14219e523: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4762;

    // 0x14219e604: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t404;
    *(uint8_t*)0x7fff001fee1e = t405;
    *(uint8_t*)0x7fff001fee1d = t406;
    *(uint8_t*)0x7fff001fee1c = t407;
    *(uint8_t*)0x7fff001fee1b = t408;
    *(uint8_t*)0x7fff001fee1a = t409;
    *(uint8_t*)0x7fff001fee19 = t410;
    *(uint64_t*)0x7fff001fee18 = v5027;

    // 0x14219e656: cmp rbx, rax
    *(bytes<0>*)<sym> = t411;

    // 0x14219e661: and eax, edx
    *(bytes<0>*)<sym> = t412;

    // 0x14219e666: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t413;
    *(uint8_t*)0x7fff001fee0e = t414;
    *(uint8_t*)0x7fff001fee0d = t415;
    *(uint8_t*)0x7fff001fee0c = t416;
    *(uint8_t*)0x7fff001fee0b = t417;
    *(uint8_t*)0x7fff001fee0a = t418;
    *(uint8_t*)0x7fff001fee09 = t419;
    *(uint64_t*)0x7fff001fee08 = v5144;

    // 0x14219e6b3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5237;

    // 0x14219e7b2: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v5480;

    // 0x14219e7b5: mov qword ptr [r10 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v5562;

    // 0x14219e7e0: mov qword ptr [r10 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
    *(uint64_t*)0x7fff001fee70 = v5610;

    // 0x14219e7fc: mov qword ptr [r10 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t441;
    *(uint8_t*)0x7fff001fee96 = t442;
    *(uint8_t*)0x7fff001fee95 = t443;
    *(uint8_t*)0x7fff001fee94 = t444;
    *(uint8_t*)0x7fff001fee93 = t445;
    *(uint8_t*)0x7fff001fee92 = t446;
    *(uint8_t*)0x7fff001fee91 = t447;
    *(uint64_t*)0x7fff001fee90 = v5646;

    // 0x14219e81d: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t448;
    *(uint8_t*)0x7fff001feece = t449;
    *(uint8_t*)0x7fff001feecd = t450;
    *(uint8_t*)0x7fff001feecc = t451;
    *(uint8_t*)0x7fff001feecb = t452;
    *(uint8_t*)0x7fff001feeca = t453;
    *(uint8_t*)0x7fff001feec9 = t454;
    *(uint64_t*)0x7fff001feec8 = v5675;

    // 0x14219e85c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219e864: cmp rbx, r9
    *(bytes<0>*)<sym> = v5728;

    // 0x14219e882: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t455;
    *(uint8_t*)0x7fff001fef2e = t456;
    *(uint8_t*)0x7fff001fef2d = t457;
    *(uint8_t*)0x7fff001fef2c = t458;
    *(uint8_t*)0x7fff001fef2b = t459;
    *(uint8_t*)0x7fff001fef2a = t460;
    *(uint8_t*)0x7fff001fef29 = t461;
    *(uint64_t*)0x7fff001fef28 = v5825;

    // 0x14219e8c8: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t462;
    *(uint8_t*)0x7fff001fef36 = t463;
    *(uint8_t*)0x7fff001fef35 = t464;
    *(uint8_t*)0x7fff001fef34 = t465;
    *(uint8_t*)0x7fff001fef33 = t466;
    *(uint8_t*)0x7fff001fef32 = t467;
    *(uint8_t*)0x7fff001fef31 = t468;
    *(uint64_t*)0x7fff001fef30 = v5916;

    // 0x14219e8ec: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t469;
    *(uint8_t*)0x7fff001fef3e = t470;
    *(uint8_t*)0x7fff001fef3d = t471;
    *(uint8_t*)0x7fff001fef3c = t472;
    *(uint8_t*)0x7fff001fef3b = t473;
    *(uint8_t*)0x7fff001fef3a = t474;
    *(uint8_t*)0x7fff001fef39 = t475;
    *(uint64_t*)0x7fff001fef38 = v5945;

    // 0x14219e8f7: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t476;
    *(uint8_t*)0x7fff001fef46 = t477;
    *(uint8_t*)0x7fff001fef45 = t478;
    *(uint8_t*)0x7fff001fef44 = t479;
    *(uint8_t*)0x7fff001fef43 = t480;
    *(uint8_t*)0x7fff001fef42 = t481;
    *(uint8_t*)0x7fff001fef41 = t482;
    *(uint64_t*)0x7fff001fef40 = v5964;

    // 0x14219e902: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t483;
    *(uint8_t*)0x7fff001fef66 = t484;
    *(uint8_t*)0x7fff001fef65 = t485;
    *(uint8_t*)0x7fff001fef64 = t486;
    *(uint8_t*)0x7fff001fef63 = t487;
    *(uint8_t*)0x7fff001fef62 = t488;
    *(uint8_t*)0x7fff001fef61 = t489;
    *(uint64_t*)0x7fff001fef60 = v5977;

    // 0x14219e91b: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t490;
    *(uint8_t*)0x7fff001fef96 = t491;
    *(uint8_t*)0x7fff001fef95 = t492;
    *(uint8_t*)0x7fff001fef94 = t493;
    *(uint8_t*)0x7fff001fef93 = t494;
    *(uint8_t*)0x7fff001fef92 = t495;
    *(uint8_t*)0x7fff001fef91 = t496;
    *(uint64_t*)0x7fff001fef90 = v6006;

    // 0x14219e937: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t497;
    *(uint8_t*)0x7fff001fefb6 = t498;
    *(uint8_t*)0x7fff001fefb5 = t499;
    *(uint8_t*)0x7fff001fefb4 = t500;
    *(uint8_t*)0x7fff001fefb3 = t501;
    *(uint8_t*)0x7fff001fefb2 = t502;
    *(uint8_t*)0x7fff001fefb1 = t503;
    *(uint64_t*)0x7fff001fefb0 = v6041;

    // 0x14219e99a: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t504;
    *(uint8_t*)0x7fff001fefde = t505;
    *(uint8_t*)0x7fff001fefdd = t506;
    *(uint8_t*)0x7fff001fefdc = t507;
    *(uint8_t*)0x7fff001fefdb = t508;
    *(uint8_t*)0x7fff001fefda = t509;
    *(uint8_t*)0x7fff001fefd9 = t510;
    *(uint64_t*)0x7fff001fefd8 = v6142;

    // 0x14219e9b1: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x9f;
    *(uint8_t*)0x7fff001fefe6 = 0x8a;
    *(uint8_t*)0x7fff001fefe5 = 0x74;
    *(uint8_t*)0x7fff001fefe4 = 0x56;
    *(uint8_t*)0x7fff001fefe3 = 0xa9;
    *(uint8_t*)0x7fff001fefe2 = 0xdf;
    *(uint8_t*)0x7fff001fefe1 = 0x14;
    *(uint64_t*)0x7fff001fefe0 = v6171;

    // 0x14039f4fb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x14039f500;

    // 0x14039f508: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x14039f50c;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t517;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t517;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t518;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t518;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t519;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t519;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t520;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t520;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t521;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t521;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;
```
