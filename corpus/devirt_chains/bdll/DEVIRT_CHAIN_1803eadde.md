# Devirtualized pseudocode — chain bdll_1803eadde

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eadde` |
| seed | `0x16988e26fb5a9826` |
| insns_emulated | `3692` |
| expected_insns | `947` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b43` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 939 |
| raw mem_writes | 6682 |
| stmts after lifting | 2481 |
| constant-only writes before fold | 1280 |
| constant-only writes after fold  | 1280 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 755 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b45
```

## CSE common sub-expressions

```
    t1 = (v2925 + v2843)
    t2 = (v2927 + v2918)
    t3 = (v2963 - v2886)
    t4 = (v2965 + v2956)
    t5 = (v2981 + v2973)
    t6 = (v3037 ^ v3035)
    t7 = (v3039 * v3035)
    t8 = (v3050 >> 0x3c)
    t9 = (v3059 >> 0x20)
   t10 = (v3061 >> (zext<64>(extract<7:0>(v3052)) & 0x3f))
   t11 = (v3068 ^ v3046)
   t12 = (v3096 * v3035)
   t13 = (v3120 ^ v3118)
   t14 = (v3124 * v3118)
   t15 = (v3135 >> 0x3c)
   t16 = (v3144 >> 0x20)
   t17 = (v3146 >> (zext<64>(extract<7:0>(v3137)) & 0x3f))
   t18 = (v3153 ^ v3131)
   t19 = (v2839 ^ v3167)
   t20 = (v3169 * v3167)
   t21 = (v3180 >> 0x3c)
   t22 = (v3189 >> 0x20)
   t23 = (v3191 >> (zext<64>(extract<7:0>(v3182)) & 0x3f))
   t24 = (v3160 * v3118)
   t25 = (v3198 ^ v3176)
   t26 = (v3209 * v3167)
   t27 = (v3216 ^ v3205)
   t28 = (v3229 ^ v3227)
   t29 = (v3244 * v3227)
   t30 = (v3255 >> 0x3c)
   t31 = (v3264 >> 0x20)
   t32 = (v3266 >> (zext<64>(extract<7:0>(v3257)) & 0x3f))
   t33 = (v3280 ^ v3220)
   t34 = (v3273 ^ v3251)
   t35 = (v3289 * v3227)
   t36 = (v3296 ^ v3205)
   t37 = (v3307 ^ v3300)
   t38 = (v3342 - v3344)
   t39 = (v3388 ^ v3205)
   t40 = (v3408 + v3390)
   t41 = (v3309 | v3282)
   t42 = concat(0x0, ((v3430 == 1) ? 0x1 : 0x0))
   t43 = (v3436 ^ v3434)
   t44 = (v3438 * v3434)
   t45 = (v3449 >> 0x3c)
   t46 = (v3458 >> 0x20)
   t47 = (v3460 >> (zext<64>(extract<7:0>(v3451)) & 0x3f))
   t48 = (v3467 ^ v3445)
   t49 = (v3474 * v3434)
   t50 = (v3481 ^ v3205)
   t51 = concat(0x0, ((v3500 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3506)
   t53 = (v3410 * v3514)
   t54 = (v3913 - v3716)
   t55 = (v3923 + v3915)
   t56 = (v4224 - v3983)
   t57 = (v4451 - v3983)
   t58 = (v4453 - v4238)
   t59 = (v4469 + v4461)
   t60 = (v5033 - v3983)
   t61 = (v5035 - v5043)
   t62 = (v5061 + v5053)
   t63 = (v5095 + v3983)
   t64 = (v4809 ^ v5124)
   t65 = (v5128 * v5124)
   t66 = (v5139 >> 0x3c)
   t67 = (v5148 >> 0x20)
   t68 = (v5150 >> (zext<64>(extract<7:0>(v5141)) & 0x3f))
   t69 = (v5175 - v5116)
   t70 = (v5157 ^ v5135)
   t71 = (v5185 * v5124)
   t72 = (v5198 ^ v5196)
   t73 = (v5200 * v5196)
   t74 = (v5211 >> 0x3c)
   t75 = (v5220 >> 0x20)
   t76 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
   t77 = (v5229 ^ v5207)
   t78 = (v5236 * v5196)
   t79 = (v5243 ^ v5192)
   t80 = (v5256 ^ v5254)
   t81 = (v5258 * v5254)
   t82 = (v5269 >> 0x3c)
   t83 = (v5278 >> 0x20)
   t84 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t85 = (v5294 ^ v5247)
   t86 = (v5287 ^ v5265)
   t87 = (v5303 * v5254)
   t88 = (v5310 ^ v5192)
   t89 = (v5321 ^ v5314)
   t90 = (v5323 | v5296)
   t91 = (v5339 ^ v5337)
   t92 = (v5352 * v5337)
   t93 = (v5363 >> 0x3c)
   t94 = (v5372 >> 0x20)
   t95 = (v5374 >> (zext<64>(extract<7:0>(v5365)) & 0x3f))
   t96 = (v5381 ^ v5359)
   t97 = (v5388 * v5337)
   t98 = (v5395 ^ v5192)
   t99 = (v5406 ^ v5399)
  t100 = (v5408 | v5330)
  t101 = concat(0x0, ((v5457 == 1) ? 0x1 : 0x0))
  t102 = (v5463 ^ v5461)
  t103 = (v5465 * v5461)
  t104 = (v5476 >> 0x3c)
  t105 = (v5485 >> 0x20)
  t106 = (v5487 >> (zext<64>(extract<7:0>(v5478)) & 0x3f))
  t107 = (v5494 ^ v5472)
  t108 = (v5501 * v5461)
  t109 = (v5508 ^ v5192)
  t110 = (v5530 - v3983)
  t111 = (v5532 - v4234)
  t112 = (v5556 - v5441)
  t113 = (v5572 + v5564)
  t114 = (v3983 + v5582)
  t115 = (v5584 + v5095)
  t116 = (v5600 + v5441)
  t117 = (v5616 + v5608)
  t118 = zext<?>(v5626)
  t119 = zext<?>(v5631)
  t120 = (v5574 * v5632)
  t121 = (v5618 + v5650)
  t122 = zext<?>(v5753)
  t123 = zext<?>(v5761)
  t124 = (v5689 * v5792)
  t125 = (v5792 * v5679)
  t126 = (v5803 + v5675)
  t127 = ((v5799 + v5687) + zext<?>(v5822))
  t128 = (v5860 - v5858)
  t129 = (v5885 * v5887)
  t130 = (v5889 - v5858)
  t131 = (v5893 - v5870)
  t132 = (v5909 + v5901)
  t133 = (v5981 * v6010)
  t134 = (v5991 - v6012)
  t135 = (v6024 + v6016)
  t136 = (v6072 - v6064)
  t137 = (v6099 - v6064)
  t138 = (v6101 - v6084)
  t139 = (v6117 + v6109)
  t140 = (v6144 * v6010)
  t141 = (v6148 + v6152)
  t142 = (v6179 + v6171)
  t143 = (v6171 - v6189)
  t144 = (v6212 + v6204)
  t145 = (v6278 * v6259)
  t146 = (v5887 + v6290)
  t147 = (v6282 + v5675)
  t148 = (v6257 - v6297)
  t149 = (v6326 + v6318)
  t150 = (v6328 * v6280)
  t151 = (v6290 + v6345)
  t152 = (v6338 - v6349)
  t153 = (v6297 + v6345)
  t154 = (v6378 - v6365)
  t155 = (v6402 + v6394)
  t156 = (v5954 - v6297)
  t157 = (v6450 + v5512)
  t158 = (v6458 - v6345)
  t159 = (v6478 - v6474)
  t160 = (v6500 - v6474)
  t161 = (v6524 + v6516)
  t162 = (v6544 + v6536)
  t163 = (v6577 + v6569)
  t164 = (v6569 - v6589)
  t165 = (v6612 + v6604)
  t166 = (v6626 * v6624)
  t167 = (v6632 * v6634)
  t168 = (v6634 - v6640)
  t169 = (v6636 - v6640)
  t170 = (v6654 - v6650)
  t171 = (v6662 * v6624)
  t172 = (v6534 * v6624)
  t173 = (v6622 * v6624)
  t174 = (v6624 | v6587)
  t175 = (v6713 - v6711)
  t176 = (v6715 * v6704)
  t177 = (v6723 + v6711)
  t178 = -(v6748)
  t179 = (v6752 * v6704)
  t180 = (v6760 + v6748)
  t181 = (v6785 + v6783)
  t182 = (v6789 + v6787)
  t183 = (v6650 + v6640)
  t184 = (v6670 + v6810)
  t185 = (v6957 - v6961)
  t186 = (v6971 + v6963)
  t187 = (v6993 - v6985)
  t188 = (v7129 - v6961)
  t189 = (v7133 - v7003)
  t190 = (v7157 + v7149)
  t191 = -(v6961)
  t192 = (v7175 - v7003)
  t193 = (v7199 * v6704)
  t194 = (v7211 + v7003)
  t195 = (v7227 + v7207)
  t196 = (v7254 + v6474)
  t197 = (v7278 + v7270)
  t198 = (v7280 + v6674)
  t199 = (v7309 - v7317)
  t200 = (v6064 + v7327)
  t201 = (v7329 + v7317)
  t202 = (v7363 + v7355)
  t203 = (v7398 - v7396)
  t204 = (v7408 + v7400)
  t205 = (v7396 + v7327)
  t206 = (v7439 + v7431)
  t207 = (v7511 * v3507)
  t208 = (v7513 + v2826)
  t209 = (v7525 + v6189)
  t210 = (v7549 + v6589)
  t211 = (v7557 + v6689)
  t212 = (v7573 + v7565)
  t213 = (v7575 + v5654)
  t214 = zext<?>(v7621)
  t215 = (v7810 * v7808)
  t216 = (v7816 >> 0x20)
  t217 = (v7825 >> 0x3c)
  t218 = (v7818 >> (zext<64>(extract<7:0>(v7827)) & 0x3f))
  t219 = (v7812 ^ v7834)
  t220 = (v7872 * v7808)
  t221 = (v7879 ^ v7646)
  t222 = (v7934 * v7883)
  t223 = (v7940 ^ v7936)
  t224 = zext<?>(v7962)
  t225 = (v7972 * v7883)
  t226 = (v7978 ^ v7974)
  t227 = (((~(v8027) & ~(v8031)) == 1) ? v7980 : v8023)
  t228 = (v8035 * v7883)
  t229 = (v8041 ^ v7646)
  t230 = (v8054 ^ v8037)
  t231 = (v8068 * v7883)
  t232 = (v8074 - v8070)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2247)
  t290 = extract<55:48>(v2247)
  t291 = extract<47:40>(v2247)
  t292 = extract<39:32>(v2247)
  t293 = extract<31:24>(v2247)
  t294 = extract<23:16>(v2247)
  t295 = extract<15:8>(v2247)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2843)
  t318 = extract<55:48>(v2843)
  t319 = extract<47:40>(v2843)
  t320 = extract<39:32>(v2843)
  t321 = extract<31:24>(v2843)
  t322 = extract<23:16>(v2843)
  t323 = extract<15:8>(v2843)
  t324 = extract<63:56>(v2935)
  t325 = extract<55:48>(v2935)
  t326 = extract<47:40>(v2935)
  t327 = extract<39:32>(v2935)
  t328 = extract<31:24>(v2935)
  t329 = extract<23:16>(v2935)
  t330 = extract<15:8>(v2935)
  t331 = extract<63:56>(v3103)
  t332 = extract<55:48>(v3103)
  t333 = extract<47:40>(v3103)
  t334 = extract<39:32>(v3103)
  t335 = extract<31:24>(v3103)
  t336 = extract<23:16>(v3103)
  t337 = extract<15:8>(v3103)
  t338 = extract<63:56>(v3122)
  t339 = extract<55:48>(v3122)
  t340 = extract<47:40>(v3122)
  t341 = extract<39:32>(v3122)
  t342 = extract<31:24>(v3122)
  t343 = extract<23:16>(v3122)
  t344 = extract<15:8>(v3122)
  t345 = extract<63:56>(v3358)
  t346 = extract<55:48>(v3358)
  t347 = extract<47:40>(v3358)
  t348 = extract<39:32>(v3358)
  t349 = extract<31:24>(v3358)
  t350 = extract<23:16>(v3358)
  t351 = extract<15:8>(v3358)
  t352 = extract<63:56>(v3390)
  t353 = extract<55:48>(v3390)
  t354 = extract<47:40>(v3390)
  t355 = extract<39:32>(v3390)
  t356 = extract<31:24>(v3390)
  t357 = extract<23:16>(v3390)
  t358 = extract<15:8>(v3390)
  t359 = (v3485 - v3492)
  t360 = (extract<31:0>(v3504) & extract<31:0>(v3432))
  t361 = extract<63:56>(v3507)
  t362 = extract<55:48>(v3507)
  t363 = extract<47:40>(v3507)
  t364 = extract<39:32>(v3507)
  t365 = extract<31:24>(v3506)
  t366 = extract<23:16>(v3506)
  t367 = extract<15:8>(v3506)
  t368 = extract<63:56>(v4234)
  t369 = extract<55:48>(v4234)
  t370 = extract<47:40>(v4234)
  t371 = extract<39:32>(v4234)
  t372 = extract<31:24>(v4234)
  t373 = extract<23:16>(v4234)
  t374 = extract<15:8>(v4234)
  t375 = extract<63:56>(v4826)
  t376 = extract<55:48>(v4826)
  t377 = extract<47:40>(v4826)
  t378 = extract<39:32>(v4826)
  t379 = extract<31:24>(v4826)
  t380 = extract<23:16>(v4826)
  t381 = extract<15:8>(v4826)
  t382 = extract<63:56>(v4839)
  t383 = extract<55:48>(v4839)
  t384 = extract<47:40>(v4839)
  t385 = extract<39:32>(v4839)
  t386 = extract<31:24>(v4839)
  t387 = extract<23:16>(v4839)
  t388 = extract<15:8>(v4839)
  t389 = extract<63:56>(v4852)
  t390 = extract<55:48>(v4852)
  t391 = extract<47:40>(v4852)
  t392 = extract<39:32>(v4852)
  t393 = extract<31:24>(v4852)
  t394 = extract<23:16>(v4852)
  t395 = extract<15:8>(v4852)
  t396 = extract<63:56>(v4865)
  t397 = extract<55:48>(v4865)
  t398 = extract<47:40>(v4865)
  t399 = extract<39:32>(v4865)
  t400 = extract<31:24>(v4865)
  t401 = extract<23:16>(v4865)
  t402 = extract<15:8>(v4865)
  t403 = extract<63:56>(v5095)
  t404 = extract<55:48>(v5095)
  t405 = extract<47:40>(v5095)
  t406 = extract<39:32>(v5095)
  t407 = extract<31:24>(v5095)
  t408 = extract<23:16>(v5095)
  t409 = extract<15:8>(v5095)
  t410 = extract<63:56>(v5126)
  t411 = extract<55:48>(v5126)
  t412 = extract<47:40>(v5126)
  t413 = extract<39:32>(v5126)
  t414 = extract<31:24>(v5126)
  t415 = extract<23:16>(v5126)
  t416 = extract<15:8>(v5126)
  t417 = extract<63:56>(v5512)
  t418 = extract<55:48>(v5512)
  t419 = extract<47:40>(v5512)
  t420 = extract<39:32>(v5512)
  t421 = extract<31:24>(v5512)
  t422 = extract<23:16>(v5512)
  t423 = extract<15:8>(v5512)
  t424 = extract<31:0>(v5459)
  t425 = (v5626 & 0x1)
  t426 = extract<63:56>(v5632)
  t427 = extract<55:48>(v5632)
  t428 = extract<47:40>(v5632)
  t429 = extract<39:32>(v5632)
  t430 = extract<31:24>(v5631)
  t431 = extract<23:16>(v5631)
  t432 = extract<15:8>(v5631)
  t433 = extract<63:56>(v5654)
  t434 = extract<55:48>(v5654)
  t435 = extract<47:40>(v5654)
  t436 = extract<39:32>(v5654)
  t437 = extract<31:24>(v5654)
  t438 = extract<23:16>(v5654)
  t439 = extract<15:8>(v5654)
  t440 = (extract<31:0>(v5459) | 0x22f79cd5)
  t441 = (v5753 & 0x1)
  t442 = extract<63:56>(v5662)
  t443 = extract<55:48>(v5662)
  t444 = extract<47:40>(v5662)
  t445 = extract<39:32>(v5662)
  t446 = extract<31:24>(v5662)
  t447 = extract<23:16>(v5662)
  t448 = extract<15:8>(v5662)
  t449 = extract<63:56>(v5820)
  t450 = extract<55:48>(v5820)
  t451 = extract<47:40>(v5820)
  t452 = extract<39:32>(v5820)
  t453 = extract<31:24>(v5820)
  t454 = extract<23:16>(v5820)
  t455 = extract<15:8>(v5820)
  t456 = extract<63:56>(v5839)
  t457 = extract<55:48>(v5839)
  t458 = extract<47:40>(v5839)
  t459 = extract<39:32>(v5839)
  t460 = extract<31:24>(v5839)
  t461 = extract<23:16>(v5839)
  t462 = extract<15:8>(v5839)
  t463 = extract<63:56>(v5870)
  t464 = extract<55:48>(v5870)
  t465 = extract<47:40>(v5870)
  t466 = extract<39:32>(v5870)
  t467 = extract<31:24>(v5870)
  t468 = extract<23:16>(v5870)
  t469 = extract<15:8>(v5870)
  t470 = extract<63:56>(v5911)
  t471 = extract<55:48>(v5911)
  t472 = extract<47:40>(v5911)
  t473 = extract<39:32>(v5911)
  t474 = extract<31:24>(v5911)
  t475 = extract<23:16>(v5911)
  t476 = extract<15:8>(v5911)
  t477 = extract<63:56>(v6026)
  t478 = extract<55:48>(v6026)
  t479 = extract<47:40>(v6026)
  t480 = extract<39:32>(v6026)
  t481 = extract<31:24>(v6026)
  t482 = extract<23:16>(v6026)
  t483 = extract<15:8>(v6026)
  t484 = extract<63:56>(v6084)
  t485 = extract<55:48>(v6084)
  t486 = extract<47:40>(v6084)
  t487 = extract<39:32>(v6084)
  t488 = extract<31:24>(v6084)
  t489 = extract<23:16>(v6084)
  t490 = extract<15:8>(v6084)
  t491 = extract<63:56>(v6189)
  t492 = extract<55:48>(v6189)
  t493 = extract<47:40>(v6189)
  t494 = extract<39:32>(v6189)
  t495 = extract<31:24>(v6189)
  t496 = extract<23:16>(v6189)
  t497 = extract<15:8>(v6189)
  t498 = extract<63:56>(v6305)
  t499 = extract<55:48>(v6305)
  t500 = extract<47:40>(v6305)
  t501 = extract<39:32>(v6305)
  t502 = extract<31:24>(v6305)
  t503 = extract<23:16>(v6305)
  t504 = extract<15:8>(v6305)
  t505 = extract<63:56>(v6365)
  t506 = extract<55:48>(v6365)
  t507 = extract<47:40>(v6365)
  t508 = extract<39:32>(v6365)
  t509 = extract<31:24>(v6365)
  t510 = extract<23:16>(v6365)
  t511 = extract<15:8>(v6365)
  t512 = extract<63:56>(v6589)
  t513 = extract<55:48>(v6589)
  t514 = extract<47:40>(v6589)
  t515 = extract<39:32>(v6589)
  t516 = extract<31:24>(v6589)
  t517 = extract<23:16>(v6589)
  t518 = extract<15:8>(v6589)
  t519 = extract<63:56>(v6674)
  t520 = extract<55:48>(v6674)
  t521 = extract<47:40>(v6674)
  t522 = extract<39:32>(v6674)
  t523 = extract<31:24>(v6674)
  t524 = extract<23:16>(v6674)
  t525 = extract<15:8>(v6674)
  t526 = extract<63:56>(v6689)
  t527 = extract<55:48>(v6689)
  t528 = extract<47:40>(v6689)
  t529 = extract<39:32>(v6689)
  t530 = extract<31:24>(v6689)
  t531 = extract<23:16>(v6689)
  t532 = extract<15:8>(v6689)
  t533 = extract<63:56>(v6727)
  t534 = extract<55:48>(v6727)
  t535 = extract<47:40>(v6727)
  t536 = extract<39:32>(v6727)
  t537 = extract<31:24>(v6727)
  t538 = extract<23:16>(v6727)
  t539 = extract<15:8>(v6727)
  t540 = extract<63:56>(v6764)
  t541 = extract<55:48>(v6764)
  t542 = extract<47:40>(v6764)
  t543 = extract<39:32>(v6764)
  t544 = extract<31:24>(v6764)
  t545 = extract<23:16>(v6764)
  t546 = extract<15:8>(v6764)
  t547 = extract<63:56>(v6791)
  t548 = extract<55:48>(v6791)
  t549 = extract<47:40>(v6791)
  t550 = extract<39:32>(v6791)
  t551 = extract<31:24>(v6791)
  t552 = extract<23:16>(v6791)
  t553 = extract<15:8>(v6791)
  t554 = extract<63:56>(v6818)
  t555 = extract<55:48>(v6818)
  t556 = extract<47:40>(v6818)
  t557 = extract<39:32>(v6818)
  t558 = extract<31:24>(v6818)
  t559 = extract<23:16>(v6818)
  t560 = extract<15:8>(v6818)
  t561 = extract<63:56>(v7235)
  t562 = extract<55:48>(v7235)
  t563 = extract<47:40>(v7235)
  t564 = extract<39:32>(v7235)
  t565 = extract<31:24>(v7235)
  t566 = extract<23:16>(v7235)
  t567 = extract<15:8>(v7235)
  t568 = extract<63:56>(v7288)
  t569 = extract<55:48>(v7288)
  t570 = extract<47:40>(v7288)
  t571 = extract<39:32>(v7288)
  t572 = extract<31:24>(v7288)
  t573 = extract<23:16>(v7288)
  t574 = extract<15:8>(v7288)
  t575 = extract<63:56>(v7377)
  t576 = extract<55:48>(v7377)
  t577 = extract<47:40>(v7377)
  t578 = extract<39:32>(v7377)
  t579 = extract<31:24>(v7377)
  t580 = extract<23:16>(v7377)
  t581 = extract<15:8>(v7377)
  t582 = extract<63:56>(v7449)
  t583 = extract<55:48>(v7449)
  t584 = extract<47:40>(v7449)
  t585 = extract<39:32>(v7449)
  t586 = extract<31:24>(v7449)
  t587 = extract<23:16>(v7449)
  t588 = extract<15:8>(v7449)
  t589 = concat(v5848, v5849, v5850, v5851, v5852, v5853, v5854, v5855, v5829, v5830, v5831, v5832, v5833, v5834, v5835, v5836)
  t590 = extract<63:56>(v7640)
  t591 = extract<55:48>(v7640)
  t592 = extract<47:40>(v7640)
  t593 = extract<39:32>(v7640)
  t594 = extract<31:24>(v7640)
  t595 = extract<23:16>(v7640)
  t596 = extract<15:8>(v7640)
  t597 = extract<63:56>(v7644)
  t598 = extract<55:48>(v7644)
  t599 = extract<47:40>(v7644)
  t600 = extract<39:32>(v7644)
  t601 = extract<31:24>(v7644)
  t602 = extract<23:16>(v7644)
  t603 = extract<15:8>(v7644)
  t604 = extract<63:56>(v7664)
  t605 = extract<55:48>(v7664)
  t606 = extract<47:40>(v7664)
  t607 = extract<39:32>(v7664)
  t608 = extract<31:24>(v7664)
  t609 = extract<23:16>(v7664)
  t610 = extract<15:8>(v7664)
  t611 = extract<63:56>(v7660)
  t612 = extract<55:48>(v7660)
  t613 = extract<47:40>(v7660)
  t614 = extract<39:32>(v7660)
  t615 = extract<31:24>(v7660)
  t616 = extract<23:16>(v7660)
  t617 = extract<15:8>(v7660)
  t618 = extract<63:56>(v7617)
  t619 = extract<55:48>(v7617)
  t620 = extract<47:40>(v7617)
  t621 = extract<39:32>(v7617)
  t622 = extract<31:24>(v7617)
  t623 = extract<23:16>(v7617)
  t624 = extract<15:8>(v7617)
  t625 = extract<63:56>(v7674)
  t626 = extract<55:48>(v7674)
  t627 = extract<47:40>(v7674)
  t628 = extract<39:32>(v7674)
  t629 = extract<31:24>(v7674)
  t630 = extract<23:16>(v7674)
  t631 = extract<15:8>(v7674)
  t632 = extract<63:56>(v7652)
  t633 = extract<55:48>(v7652)
  t634 = extract<47:40>(v7652)
  t635 = extract<39:32>(v7652)
  t636 = extract<31:24>(v7652)
  t637 = extract<23:16>(v7652)
  t638 = extract<15:8>(v7652)
  t639 = extract<63:56>(v7800)
  t640 = extract<55:48>(v7800)
  t641 = extract<47:40>(v7800)
  t642 = extract<39:32>(v7800)
  t643 = extract<31:24>(v7800)
  t644 = extract<23:16>(v7800)
  t645 = extract<15:8>(v7800)
  t646 = extract<63:56>(v7802)
  t647 = extract<55:48>(v7802)
  t648 = extract<47:40>(v7802)
  t649 = extract<39:32>(v7802)
  t650 = extract<31:24>(v7802)
  t651 = extract<23:16>(v7802)
  t652 = extract<15:8>(v7802)
  t653 = extract<31:0>(v7942)
  t654 = -(v7989)
  t655 = extract<63:56>(v7646)
  t656 = extract<55:48>(v7646)
  t657 = extract<47:40>(v7646)
  t658 = extract<39:32>(v7646)
  t659 = extract<31:24>(v7646)
  t660 = extract<23:16>(v7646)
  t661 = extract<15:8>(v7646)
  t662 = extract<7:0>(v8070)
  t663 = (0x2 * extract<7:0>(v8070))
  t664 = (0x3 * extract<7:0>(v8070))
  t665 = (0x4 * extract<7:0>(v8070))
  t666 = (0x5 * extract<7:0>(v8070))
  t667 = (0x6 * extract<7:0>(v8070))
  t668 = (0x7 * extract<7:0>(v8070))
  t669 = (0x8 * extract<7:0>(v8070))
  t670 = (0x9 * extract<7:0>(v8070))
  t671 = (0xa * extract<7:0>(v8070))
  t672 = (0xb * extract<7:0>(v8070))
  t673 = (0xc * extract<7:0>(v8070))
  t674 = (0xd * extract<7:0>(v8070))
  t675 = (0xe * extract<7:0>(v8070))
  t676 = (0xf * extract<7:0>(v8070))
  t677 = (0x10 * extract<7:0>(v8070))
  t678 = (0x11 * extract<7:0>(v8070))
  t679 = (0x12 * extract<7:0>(v8070))
  t680 = (0x13 * extract<7:0>(v8070))
  t681 = (0x14 * extract<7:0>(v8070))
  t682 = (0x15 * extract<7:0>(v8070))
  t683 = (0x16 * extract<7:0>(v8070))
  t684 = (0x17 * extract<7:0>(v8070))
  t685 = (0x18 * extract<7:0>(v8070))
  t686 = (0x19 * extract<7:0>(v8070))
  t687 = (0x1a * extract<7:0>(v8070))
  t688 = (0x1b * extract<7:0>(v8070))
  t689 = (0x1c * extract<7:0>(v8070))
  t690 = (0x1d * extract<7:0>(v8070))
  t691 = (0x1e * extract<7:0>(v8070))
  t692 = (0x1f * extract<7:0>(v8070))
  t693 = (0x20 * extract<7:0>(v8070))
  t694 = (0x21 * extract<7:0>(v8070))
  t695 = (0x22 * extract<7:0>(v8070))
  t696 = (0x23 * extract<7:0>(v8070))
  t697 = (0x24 * extract<7:0>(v8070))
  t698 = (0x25 * extract<7:0>(v8070))
  t699 = (0x26 * extract<7:0>(v8070))
  t700 = (0x27 * extract<7:0>(v8070))
  t701 = (0x28 * extract<7:0>(v8070))
  t702 = (0x29 * extract<7:0>(v8070))
  t703 = (0x2a * extract<7:0>(v8070))
  t704 = (0x2b * extract<7:0>(v8070))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814c45e0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f9cf4d: mov rbp, rsp
    rbp = v2804;

    // 0x180f9cf57: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180f9cf63: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x180f9cf6b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180f9cf73: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180f9cf82: mov rbx, qword ptr [r12 + 0x1b0]
    rbx = v2765;

    // 0x180f9cfc5: mov r13, rcx
    r13 = v2906;

    // 0x180f9cfdf: add rdx, rsi
    rdx = t1;

    // 0x180f9cfe2: add rdx, rcx
    rdx = t2;

    // 0x180f9cff6: mov rdx, rsi
    rdx = v2843;

    // 0x180f9cff9: sub rdx, rdi
    rdx = t3;

    // 0x180f9cffc: add rdx, rcx
    rdx = t4;

    // 0x180f9d009: add r11, rdx
    r11 = t5;

    // 0x180f9d043: mov rsi, r8
    rsi = v2839;

    // 0x180f9d046: xor rsi, rdx
    rsi = t6;

    // 0x180f9d049: imul rsi, rdx
    rsi = t7;

    // 0x180f9d04d: mov rcx, rsi
    rcx = v3046;

    // 0x180f9d050: shr rcx, 0x3c
    rcx = t8;

    // 0x180f9d054: mov rdi, rsi
    rdi = v3046;

    // 0x180f9d057: shr rdi, 0x20
    rdi = t9;

    // 0x180f9d05b: shr rdi, cl
    rdi = t10;

    // 0x180f9d06f: xor rdi, rsi
    rdi = t11;

    // 0x180f9d072: imul rdi, rdx
    rdi = t12;

    // 0x180f9d087: mov rsi, r8
    rsi = v2839;

    // 0x180f9d08a: mov r9, r8
    r9 = v2839;

    // 0x180f9d08d: xor rsi, rdx
    rsi = t13;

    // 0x180f9d090: imul rsi, rdx
    rsi = t14;

    // 0x180f9d094: mov rcx, rsi
    rcx = v3131;

    // 0x180f9d097: shr rcx, 0x3c
    rcx = t15;

    // 0x180f9d09b: mov rax, rsi
    rax = v3131;

    // 0x180f9d09e: shr rax, 0x20
    rax = t16;

    // 0x180f9d0a2: shr rax, cl
    rax = t17;

    // 0x180f9d0a5: xor rax, rsi
    rax = t18;

    // 0x180f9d0b2: xor r8, rdi
    r8 = t19;

    // 0x180f9d0b5: imul r8, rdi
    r8 = t20;

    // 0x180f9d0b9: mov rcx, r8
    rcx = v3176;

    // 0x180f9d0bc: shr rcx, 0x3c
    rcx = t21;

    // 0x180f9d0c0: mov rsi, r8
    rsi = v3176;

    // 0x180f9d0c3: shr rsi, 0x20
    rsi = t22;

    // 0x180f9d0c7: shr rsi, cl
    rsi = t23;

    // 0x180f9d0ca: imul rax, rdx
    rax = t24;

    // 0x180f9d0ce: xor rsi, r8
    rsi = t25;

    // 0x180f9d0d1: imul rsi, rdi
    rsi = t26;

    // 0x180f9d0d5: xor rsi, rax
    rsi = t27;

    // 0x180f9d0e2: mov rdi, r9
    rdi = v3122;

    // 0x180f9d0e5: mov r15, r9
    r15 = v3122;

    // 0x180f9d0ef: xor rdi, rdx
    rdi = t28;

    // 0x180f9d0f2: imul rdi, rdx
    rdi = t29;

    // 0x180f9d0f6: mov rcx, rdi
    rcx = v3251;

    // 0x180f9d0f9: shr rcx, 0x3c
    rcx = t30;

    // 0x180f9d0fd: mov r8, rdi
    r8 = v3251;

    // 0x180f9d100: shr r8, 0x20
    r8 = t31;

    // 0x180f9d104: shr r8, cl
    r8 = t32;

    // 0x180f9d111: xor rcx, rsi
    rcx = t33;

    // 0x180f9d114: xor r8, rdi
    r8 = t34;

    // 0x180f9d117: imul r8, rdx
    r8 = t35;

    // 0x180f9d11b: xor r8, rax
    r8 = t36;

    // 0x180f9d128: xor r9, r8
    r9 = t37;

    // 0x180f9d132: imul r13, r14
    r13 = v2914;

    // 0x180f9d13a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2935;

    // 0x180f9d145: sub rdi, rdx
    rdi = t38;

    // 0x180f9d148: imul rdi, r14
    rdi = v3346;

    // 0x180f9d14c: imul r11, r14
    r11 = v2983;

    // 0x180f9d157: imul r10, r14
    r10 = v3018;

    // 0x180f9d15f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3103;

    // 0x180f9d166: xor r10, rax
    r10 = t39;

    // 0x180f9d17a: add rdx, r10
    rdx = t40;

    // 0x180f9d17f: or r9, rcx
    r9 = t41;

    // 0x180f9d182: sete sil
    rsi = t42;

    // 0x180f9d190: mov r9, r15
    r9 = v3231;

    // 0x180f9d193: xor r9, r8
    r9 = t43;

    // 0x180f9d196: imul r9, r8
    r9 = t44;

    // 0x180f9d19a: mov rcx, r9
    rcx = v3445;

    // 0x180f9d19d: shr rcx, 0x3c
    rcx = t45;

    // 0x180f9d1a1: mov r10, r9
    r10 = v3445;

    // 0x180f9d1a4: shr r10, 0x20
    r10 = t46;

    // 0x180f9d1a8: shr r10, cl
    r10 = t47;

    // 0x180f9d1ab: xor r10, r9
    r10 = t48;

    // 0x180f9d1ae: imul r10, r8
    r10 = t49;

    // 0x180f9d1b2: xor r10, rax
    r10 = t50;

    // 0x180f9d1c7: sete al
    rax = t51;

    // 0x180f9d1ca: and eax, esi
    rax = t52;

    // 0x180f9d1cc: mov r14, rax
    r14 = v3507;

    // 0x180f9d1e8: mov r8, rax
    r8 = v3527;

    // 0x180f9d1eb: mov r15, rax
    r15 = v3527;

    // 0x180f9d1f5: mov rcx, r8
    rcx = v3542;

    // 0x180f9d1fc: mov rax, r8
    rax = v3542;

    // 0x180f9d203: shr rax, cl
    rax = v3557;

    // 0x180f9d210: mov r10, r15
    r10 = v3533;

    // 0x180f9d21a: mov rcx, r10
    rcx = v3582;

    // 0x180f9d221: mov r11, r10
    r11 = v3582;

    // 0x180f9d253: mov r9, r15
    r9 = v3533;

    // 0x180f9d25d: mov rcx, r9
    rcx = v3660;

    // 0x180f9d264: mov r10, r9
    r10 = v3660;

    // 0x180f9d285: imul rdx, r14
    rdx = t53;

    // 0x180f9d29c: mov r9, r15
    r9 = v3533;

    // 0x180f9d2aa: mov rcx, r9
    rcx = v3758;

    // 0x180f9d2b1: mov r10, r9
    r10 = v3758;

    // 0x180f9d2b8: shr r10, cl
    r10 = v3773;

    // 0x180f9d2d9: mov r10, r8
    r10 = v3822;

    // 0x180f9d2e6: mov r9, r15
    r9 = v3533;

    // 0x180f9d2f0: mov rcx, r9
    rcx = v3837;

    // 0x180f9d2f7: mov r11, r9
    r11 = v3837;

    // 0x180f9d31c: mov rax, r11
    rax = v3895;

    // 0x180f9d31f: sub rax, rdx
    rax = t54;

    // 0x180f9d32c: add r14, rax
    r14 = t55;

    // 0x180f9d35d: add r14, rdx
    r14 = v3716;

    // 0x180f9d360: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2750;

    // 0x180f9d372: mov r8, rcx
    r8 = v3991;

    // 0x180f9d375: mov rsi, rcx
    rsi = v3991;

    // 0x180f9d37f: mov rcx, r8
    rcx = v4006;

    // 0x180f9d386: mov rdx, r8
    rdx = v4006;

    // 0x180f9d39a: mov r10, rsi
    r10 = v3997;

    // 0x180f9d3a4: mov rcx, r10
    rcx = v4046;

    // 0x180f9d3ab: mov r11, r10
    r11 = v4046;

    // 0x180f9d3d3: mov r10, rax
    r10 = v4106;

    // 0x180f9d3e4: mov r8, rsi
    r8 = v3997;

    // 0x180f9d3ee: mov rcx, r8
    rcx = v4137;

    // 0x180f9d3f5: mov r9, r8
    r9 = v4137;

    // 0x180f9d430: sub r8, r14
    r8 = t56;

    // 0x180f9d433: imul r8, rax
    r8 = v4226;

    // 0x180f9d437: mov rbx, r8
    rbx = v4234;

    // 0x180f9d43e: mov rax, r10
    rax = v4113;

    // 0x180f9d451: mov r10, rsi
    r10 = v3997;

    // 0x180f9d45b: mov rcx, r10
    rcx = v4273;

    // 0x180f9d462: mov r11, r10
    r11 = v4273;

    // 0x180f9d49e: mov r15, rcx
    r15 = v4362;

    // 0x180f9d4b2: mov r9, rsi
    r9 = v3997;

    // 0x180f9d4bc: mov rcx, r9
    rcx = v4393;

    // 0x180f9d4c3: mov r8, r9
    r8 = v4393;

    // 0x180f9d4de: mov rax, r8
    rax = v4433;

    // 0x180f9d4e1: sub rax, r14
    rax = t57;

    // 0x180f9d4e4: sub rax, rbx
    rax = t58;

    // 0x180f9d4f1: add r11, rax
    r11 = t59;

    // 0x180f9d4fe: mov rdx, rsi
    rdx = v3997;

    // 0x180f9d508: mov rcx, rdx
    rcx = v4490;

    // 0x180f9d50f: mov r9, rdx
    r9 = v4490;

    // 0x180f9d526: mov r10, rsi
    r10 = v3997;

    // 0x180f9d530: mov rcx, r10
    rcx = v4537;

    // 0x180f9d537: mov rbx, r10
    rbx = v4537;

    // 0x180f9d572: mov rdx, rsi
    rdx = v3997;

    // 0x180f9d57c: mov rcx, rdx
    rcx = v4619;

    // 0x180f9d583: mov rbx, rdx
    rbx = v4619;

    // 0x180f9d5b8: mov rdx, rsi
    rdx = v3997;

    // 0x180f9d5c9: mov rcx, rdx
    rcx = v4716;

    // 0x180f9d5d0: mov r15, rdx
    r15 = v4716;

    // 0x180f9d5fb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180f9d606: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180f9d619: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180f9d625: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180f9d631: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180f9d640: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180f9d64f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f9d674: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3327;

    // 0x180f9d687: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3358;

    // 0x180f9d6a6: mov rdi, rsi
    rdi = v3997;

    // 0x180f9d6b0: mov rcx, rdi
    rcx = v4960;

    // 0x180f9d6b7: mov rsi, rdi
    rsi = v4960;

    // 0x180f9d6c1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3077;

    // 0x180f9d6c5: mov r8, qword ptr [rbp - 0x20]
    r8 = v3373;

    // 0x180f9d6db: mov rcx, rsi
    rcx = v5015;

    // 0x180f9d6de: sub rcx, r14
    rcx = t60;

    // 0x180f9d6e1: mov rdx, qword ptr [rbp - 8]
    rdx = v4234;

    // 0x180f9d6e5: sub rcx, rdx
    rcx = t61;

    // 0x180f9d6e8: sub rcx, r11
    rcx = v5045;

    // 0x180f9d6f5: add r8, rcx
    r8 = t62;

    // 0x180f9d705: lea rax, [rdx + r11]
    rax = v5043;

    // 0x180f9d70d: add rax, r14
    rax = t63;

    // 0x180f9d710: add rax, r8
    rax = v5108;

    // 0x180f9d71d: mov rdi, r15
    rdi = v4809;

    // 0x180f9d720: xor r15, r9
    r15 = t64;

    // 0x180f9d723: imul r15, r9
    r15 = t65;

    // 0x180f9d727: mov rcx, r15
    rcx = v5135;

    // 0x180f9d72a: shr rcx, 0x3c
    rcx = t66;

    // 0x180f9d72e: mov rsi, r15
    rsi = v5135;

    // 0x180f9d731: shr rsi, 0x20
    rsi = t67;

    // 0x180f9d735: shr rsi, cl
    rsi = t68;

    // 0x180f9d749: sub r12, rax
    r12 = t69;

    // 0x180f9d74c: xor rsi, r15
    rsi = t70;

    // 0x180f9d74f: imul rsi, r9
    rsi = t71;

    // 0x180f9d75d: mov r15, rdi
    r15 = v5126;

    // 0x180f9d760: xor r15, r9
    r15 = t72;

    // 0x180f9d763: imul r15, r9
    r15 = t73;

    // 0x180f9d767: mov rcx, r15
    rcx = v5207;

    // 0x180f9d76a: shr rcx, 0x3c
    rcx = t74;

    // 0x180f9d76e: mov rax, r15
    rax = v5207;

    // 0x180f9d771: shr rax, 0x20
    rax = t75;

    // 0x180f9d775: shr rax, cl
    rax = t76;

    // 0x180f9d778: xor rax, r15
    rax = t77;

    // 0x180f9d77b: imul rax, r9
    rax = t78;

    // 0x180f9d77f: xor rax, rsi
    rax = t79;

    // 0x180f9d78c: mov rdx, rdi
    rdx = v5126;

    // 0x180f9d78f: xor rdx, r9
    rdx = t80;

    // 0x180f9d792: imul rdx, r9
    rdx = t81;

    // 0x180f9d796: mov rcx, rdx
    rcx = v5265;

    // 0x180f9d799: shr rcx, 0x3c
    rcx = t82;

    // 0x180f9d79d: mov r15, rdx
    r15 = v5265;

    // 0x180f9d7a0: shr r15, 0x20
    r15 = t83;

    // 0x180f9d7a4: shr r15, cl
    r15 = t84;

    // 0x180f9d7b1: xor rcx, rax
    rcx = t85;

    // 0x180f9d7b4: xor r15, rdx
    r15 = t86;

    // 0x180f9d7b7: imul r15, r9
    r15 = t87;

    // 0x180f9d7bb: xor r15, rsi
    r15 = t88;

    // 0x180f9d7c8: xor r9, r15
    r9 = t89;

    // 0x180f9d7cb: or r9, rcx
    r9 = t90;

    // 0x180f9d7d8: mov rdx, rdi
    rdx = v5126;

    // 0x180f9d7e2: xor rdx, rax
    rdx = t91;

    // 0x180f9d7e5: imul rdx, rax
    rdx = t92;

    // 0x180f9d7e9: mov rcx, rdx
    rcx = v5359;

    // 0x180f9d7ec: shr rcx, 0x3c
    rcx = t93;

    // 0x180f9d7f0: mov r15, rdx
    r15 = v5359;

    // 0x180f9d7f3: shr r15, 0x20
    r15 = t94;

    // 0x180f9d7f7: shr r15, cl
    r15 = t95;

    // 0x180f9d7fa: xor r15, rdx
    r15 = t96;

    // 0x180f9d7fd: imul r15, rax
    r15 = t97;

    // 0x180f9d801: xor r15, rsi
    r15 = t98;

    // 0x180f9d80e: xor rcx, r15
    rcx = t99;

    // 0x180f9d811: mov r15, qword ptr [rbp - 0x90]
    r15 = v2875;

    // 0x180f9d81b: mov r10, qword ptr [rbp - 0x18]
    r10 = v2856;

    // 0x180f9d829: imul r12, rax
    r12 = v5177;

    // 0x180f9d82f: or rcx, r9
    rcx = t100;

    // 0x180f9d832: sete al
    rax = t101;

    // 0x180f9d83f: mov r9, rdi
    r9 = v5126;

    // 0x180f9d842: xor r9, rdx
    r9 = t102;

    // 0x180f9d845: imul r9, rdx
    r9 = t103;

    // 0x180f9d849: mov rcx, r9
    rcx = v5472;

    // 0x180f9d84c: shr rcx, 0x3c
    rcx = t104;

    // 0x180f9d850: mov rdi, r9
    rdi = v5472;

    // 0x180f9d853: shr rdi, 0x20
    rdi = t105;

    // 0x180f9d857: shr rdi, cl
    rdi = t106;

    // 0x180f9d85a: xor rdi, r9
    rdi = t107;

    // 0x180f9d85d: imul rdi, rdx
    rdi = t108;

    // 0x180f9d861: xor rdi, rsi
    rdi = t109;

    // 0x180f9d86b: mov rcx, rdi
    rcx = v5512;

    // 0x180f9d86e: sub rcx, r14
    rcx = t110;

    // 0x180f9d871: sub rcx, qword ptr [rbp - 8]
    rcx = t111;

    // 0x180f9d875: sub rcx, r11
    rcx = v5540;

    // 0x180f9d878: sub rcx, r8
    rcx = v5548;

    // 0x180f9d87b: sub rcx, r12
    rcx = t112;

    // 0x180f9d888: add rdx, rcx
    rdx = t113;

    // 0x180f9d88b: mov r11, qword ptr [rbp - 0x120]
    r11 = v4796;

    // 0x180f9d892: add r14, r11
    r14 = t114;

    // 0x180f9d895: add r14, qword ptr [rbp - 0x70]
    r14 = t115;

    // 0x180f9d899: add r14, r8
    r14 = v5592;

    // 0x180f9d89c: add r14, r12
    r14 = t116;

    // 0x180f9d8a9: add rcx, r14
    rcx = t117;

    // 0x180f9d8ac: mov edi, eax
    rdi = t118;

    // 0x180f9d8ae: mov rsi, r15
    rsi = v5415;

    // 0x180f9d8b1: and edi, esi
    rdi = t119;

    // 0x180f9d8b7: imul rdx, rdi
    rdx = t120;

    // 0x180f9d8bb: add rcx, rdx
    rcx = t121;

    // 0x180f9d8be: mov rdi, rcx
    rdi = v5654;

    // 0x180f9d8c5: mov r14, qword ptr [rbp - 0x128]
    r14 = v4891;

    // 0x180f9d8cc: mov r12, qword ptr [rbp - 0x38]
    r12 = v4813;

    // 0x180f9d8d3: mov r8, qword ptr [rbp - 0x80]
    r8 = v3533;

    // 0x180f9d8ea: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4338;

    // 0x180f9d903: or eax, r10d
    rax = t122;

    // 0x180f9d906: and eax, esi
    rax = t123;

    // 0x180f9d908: or eax, r9d
    rax = t123;

    // 0x180f9d912: or rax, rcx
    rax = v5769;

    // 0x180f9d915: imul r13, rax
    r13 = t124;

    // 0x180f9d919: imul rax, r12
    rax = t125;

    // 0x180f9d91d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2673;

    // 0x180f9d927: add rax, r14
    rax = t126;

    // 0x180f9d92e: adc r13, r8
    r13 = t127;

    // 0x180f9d935: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3122;

    // 0x180f9d93c: mov r9, qword ptr [rbp - 0x30]
    r9 = v2935;

    // 0x180f9d940: sub r9, rdx
    r9 = t128;

    // 0x180f9d943: imul r9, qword ptr [rbp - 0x10]
    r9 = v5862;

    // 0x180f9d956: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2843;

    // 0x180f9d95d: imul rax, rcx
    rax = t129;

    // 0x180f9d961: sub rax, rdx
    rax = t130;

    // 0x180f9d964: sub rax, r9
    rax = t131;

    // 0x180f9d971: add rdx, rax
    rdx = t132;

    // 0x180f9d983: mov rax, qword ptr [rbp - 0xf8]
    rax = v2826;

    // 0x180f9d98a: mov r13, r11
    r13 = v5582;

    // 0x180f9d995: mov rax, r8
    rax = v5687;

    // 0x180f9d9a8: mov rax, rdi
    rax = v5956;

    // 0x180f9d9b2: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3507;

    // 0x180f9d9b9: imul rbx, r10
    rbx = t133;

    // 0x180f9d9bd: sub rax, rbx
    rax = t134;

    // 0x180f9d9ca: add rsi, rax
    rsi = t135;

    // 0x180f9d9d1: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3866;

    // 0x180f9d9d8: mov rax, r15
    rax = v6045;

    // 0x180f9d9e3: add rbx, rax
    rbx = v6012;

    // 0x180f9d9ed: sub rsi, rbx
    rsi = t136;

    // 0x180f9d9f0: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4206;

    // 0x180f9d9f7: imul rsi, rdi
    rsi = v6074;

    // 0x180f9d9ff: mov rax, qword ptr [rbp - 0x98]
    rax = v4433;

    // 0x180f9da06: sub rax, rbx
    rax = t137;

    // 0x180f9da09: sub rax, rsi
    rax = t138;

    // 0x180f9da16: add rsi, rax
    rsi = t139;

    // 0x180f9da19: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4362;

    // 0x180f9da35: mov rax, r10
    rax = v6010;

    // 0x180f9da38: imul rsi, r10
    rsi = t140;

    // 0x180f9da46: lea r10, [rsi + rdx]
    r10 = t141;

    // 0x180f9da52: sub rsi, r10
    rsi = v6148;

    // 0x180f9da5f: add r10, rsi
    r10 = t142;

    // 0x180f9da62: imul r10, rdi
    r10 = v6181;

    // 0x180f9da6a: sub rsi, r10
    rsi = t143;

    // 0x180f9da77: add r12, rsi
    r12 = t144;

    // 0x180f9da85: or r9, rdi
    r9 = v6082;

    // 0x180f9da8f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4878;

    // 0x180f9da96: mov r8, r14
    r8 = v5675;

    // 0x180f9daa3: mov r10, rax
    r10 = v6146;

    // 0x180f9daa6: mov rdx, rax
    rdx = v6146;

    // 0x180f9daa9: imul r10, rdi
    r10 = t145;

    // 0x180f9dab7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2856;

    // 0x180f9dabe: add rcx, rax
    rcx = t146;

    // 0x180f9dac1: lea r11, [r10 + r14]
    r11 = t147;

    // 0x180f9dacc: sub r8, rcx
    r8 = t148;

    // 0x180f9dad9: add r11, r8
    r11 = t149;

    // 0x180f9dae9: imul r11, rdx
    r11 = t150;

    // 0x180f9daed: add rax, r11
    rax = t151;

    // 0x180f9daf0: sub r14, rax
    r14 = t152;

    // 0x180f9daf3: lea rax, [rcx + r11]
    rax = t153;

    // 0x180f9db08: sub r8, rax
    r8 = t154;

    // 0x180f9db0b: mov rdi, r15
    rdi = v6045;

    // 0x180f9db12: sub r14, rdi
    r14 = v6357;

    // 0x180f9db1f: add r15, r14
    r15 = t155;

    // 0x180f9db22: mov rax, qword ptr [rbp - 0xd0]
    rax = v3895;

    // 0x180f9db37: sub r13, rcx
    r13 = t156;

    // 0x180f9db3a: add r13, qword ptr [rbp - 0x130]
    r13 = t157;

    // 0x180f9db41: sub r13, r11
    r13 = t158;

    // 0x180f9db44: imul r15, r9
    r15 = v6404;

    // 0x180f9db48: sub r8, rdi
    r8 = v6380;

    // 0x180f9db4b: sub r8, r15
    r8 = t159;

    // 0x180f9db4e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5073;

    // 0x180f9db56: sub r13, rdi
    r13 = v6466;

    // 0x180f9db59: sub r13, r15
    r13 = t160;

    // 0x180f9db5c: sub r13, r8
    r13 = v6508;

    // 0x180f9db69: add rdx, r13
    rdx = t161;

    // 0x180f9db6c: mov r13, rdx
    r13 = v6526;

    // 0x180f9db6f: sub rsi, r12
    rsi = v6204;

    // 0x180f9db7c: add rax, rsi
    rax = t162;

    // 0x180f9db87: sub rsi, rax
    rsi = v6536;

    // 0x180f9db94: add rax, rsi
    rax = t163;

    // 0x180f9db97: mov r14, qword ptr [rbp - 0x10]
    r14 = v5428;

    // 0x180f9db9b: imul rax, r14
    rax = v6579;

    // 0x180f9dba6: sub rsi, rax
    rsi = t164;

    // 0x180f9dbb3: add rax, rsi
    rax = t165;

    // 0x180f9dbb6: mov rdx, rax
    rdx = v6614;

    // 0x180f9dbb9: mov r11, qword ptr [rbp - 0x70]
    r11 = v5632;

    // 0x180f9dbbd: mov r9, qword ptr [rbp - 0x38]
    r9 = v5911;

    // 0x180f9dbc1: imul r9, r11
    r9 = t166;

    // 0x180f9dbcf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5126;

    // 0x180f9dbd6: imul rax, rcx
    rax = t167;

    // 0x180f9dbda: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4852;

    // 0x180f9dbe1: sub rcx, rsi
    rcx = t168;

    // 0x180f9dbe4: imul rcx, r14
    rcx = v6642;

    // 0x180f9dbe8: sub rax, rsi
    rax = t169;

    // 0x180f9dbeb: sub rax, rcx
    rax = t170;

    // 0x180f9dbee: imul rax, r11
    rax = t171;

    // 0x180f9dbf2: imul r13, r11
    r13 = t172;

    // 0x180f9dbfd: imul rdx, r11
    rdx = t173;

    // 0x180f9dc08: or r11, r14
    r11 = t174;

    // 0x180f9dc0b: mov r14, qword ptr [rbp - 0x148]
    r14 = v4826;

    // 0x180f9dc12: mov r13, qword ptr [rbp - 0x140]
    r13 = v4865;

    // 0x180f9dc19: sub r13, r14
    r13 = t175;

    // 0x180f9dc1c: imul r13, r11
    r13 = t176;

    // 0x180f9dc20: add r13, r14
    r13 = t177;

    // 0x180f9dc23: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x180f9dc2f: mov r14, qword ptr [rbp - 0x150]
    r14 = v4839;

    // 0x180f9dc36: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4934;

    // 0x180f9dc3d: sub r13, r14
    r13 = t178;

    // 0x180f9dc40: imul r13, r11
    r13 = t179;

    // 0x180f9dc44: add r13, r14
    r13 = t180;

    // 0x180f9dc4c: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3122;

    // 0x180f9dc53: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5870;

    // 0x180f9dc57: lea r13, [rdx + r14]
    r13 = t181;

    // 0x180f9dc5b: mov rdx, r9
    rdx = v6628;

    // 0x180f9dc5e: add rdx, r13
    rdx = t182;

    // 0x180f9dc69: add rcx, rsi
    rcx = t183;

    // 0x180f9dc6c: add rax, rcx
    rax = t184;

    // 0x180f9dc79: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5687;

    // 0x180f9dc87: mov rcx, rsi
    rcx = v6837;

    // 0x180f9dc8e: mov rdx, rsi
    rdx = v6837;

    // 0x180f9dcaa: mov r14, qword ptr [rbp - 0x78]
    r14 = v5687;

    // 0x180f9dcb5: mov rcx, r14
    rcx = v6888;

    // 0x180f9dcbc: mov rax, r14
    rax = v6888;

    // 0x180f9dcf2: mov r14, qword ptr [rbp - 0x110]
    r14 = v6305;

    // 0x180f9dcf9: sub rcx, r14
    rcx = t185;

    // 0x180f9dd06: add rax, rcx
    rax = t186;

    // 0x180f9dd11: add r10, rax
    r10 = v6282;

    // 0x180f9dd14: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6259;

    // 0x180f9dd1b: sub rsi, r10
    rsi = t187;

    // 0x180f9dd1e: imul rsi, qword ptr [rbp - 0x108]
    rsi = v6995;

    // 0x180f9dd30: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3997;

    // 0x180f9dd37: mov r9, rdx
    r9 = v7009;

    // 0x180f9dd41: mov rcx, r9
    rcx = v7020;

    // 0x180f9dd48: mov r10, r9
    r10 = v7020;

    // 0x180f9dd66: mov rcx, rdx
    rcx = v7065;

    // 0x180f9dd6d: mov r13, rdx
    r13 = v7065;

    // 0x180f9ddaa: sub rcx, r14
    rcx = t188;

    // 0x180f9ddad: sub rcx, rsi
    rcx = t189;

    // 0x180f9ddb0: sub rcx, rax
    rcx = v7141;

    // 0x180f9ddbd: add rdx, rcx
    rdx = t190;

    // 0x180f9ddc0: mov r10, qword ptr [rbp - 0x20]
    r10 = v5073;

    // 0x180f9ddc8: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4908;

    // 0x180f9ddcf: sub rcx, r14
    rcx = t191;

    // 0x180f9ddd2: sub rcx, rsi
    rcx = t192;

    // 0x180f9ddd5: sub rcx, rax
    rcx = v7183;

    // 0x180f9ddd8: sub rcx, rdx
    rcx = v7191;

    // 0x180f9dddb: imul rcx, r11
    rcx = t193;

    // 0x180f9dddf: add rax, r14
    rax = v6961;

    // 0x180f9dde2: add rax, rsi
    rax = t194;

    // 0x180f9dde5: add rax, rdx
    rax = v7219;

    // 0x180f9dde8: add rax, rcx
    rax = t195;

    // 0x180f9ddf3: add rdi, qword ptr [rbp - 0xa0]
    rdi = v6365;

    // 0x180f9ddfa: add rdi, r15
    rdi = t196;

    // 0x180f9ddfd: add rdi, r8
    rdi = v7262;

    // 0x180f9de0a: add rax, rdi
    rax = t197;

    // 0x180f9de0d: add rax, qword ptr [rbp - 0x88]
    rax = t198;

    // 0x180f9de1c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6026;

    // 0x180f9de20: sub rcx, qword ptr [rbp - 0x58]
    rcx = v7307;

    // 0x180f9de24: mov rax, qword ptr [rbp - 0x50]
    rax = v6084;

    // 0x180f9de28: sub rcx, rax
    rcx = t199;

    // 0x180f9de2b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5956;

    // 0x180f9de2f: add rbx, rdi
    rbx = t200;

    // 0x180f9de32: add rbx, rax
    rbx = t201;

    // 0x180f9de35: mov rax, qword ptr [rbp - 0x98]
    rax = v6129;

    // 0x180f9de3c: sub rcx, rax
    rcx = v7319;

    // 0x180f9de3f: add rbx, rax
    rbx = v7337;

    // 0x180f9de4c: add rax, rbx
    rax = t202;

    // 0x180f9de53: add rax, rcx
    rax = v7365;

    // 0x180f9de5e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3390;

    // 0x180f9de65: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5991;

    // 0x180f9de69: sub rcx, rdx
    rcx = t203;

    // 0x180f9de76: add rax, rcx
    rax = t204;

    // 0x180f9de79: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3866;

    // 0x180f9de80: or rcx, r10
    rcx = v7167;

    // 0x180f9de87: add rdx, rdi
    rdx = t205;

    // 0x180f9de94: add rax, rdx
    rax = t206;

    // 0x180f9de97: add rax, rcx
    rax = v7441;

    // 0x180f9dec5: add rcx, rax
    rcx = v7484;

    // 0x180f9deda: imul rax, qword ptr [rbp - 0xf0]
    rax = t207;

    // 0x180f9dee2: add rax, qword ptr [rbp - 0xf8]
    rax = t208;

    // 0x180f9dee9: add rax, qword ptr [rbp - 0x48]
    rax = v7517;

    // 0x180f9deed: add rax, qword ptr [rbp - 0x40]
    rax = t209;

    // 0x180f9def1: add rax, qword ptr [rbp - 0x118]
    rax = v7533;

    // 0x180f9def8: add rax, qword ptr [rbp - 0x18]
    rax = v7541;

    // 0x180f9defc: add rax, qword ptr [rbp - 0xb8]
    rax = t210;

    // 0x180f9df03: add rax, qword ptr [rbp - 0xb0]
    rax = t211;

    // 0x180f9df14: add rcx, rax
    rcx = t212;

    // 0x180f9df17: add rcx, qword ptr [rbp - 8]
    rcx = t213;

    // 0x180f9df22: pop rbp
    rbp = v2057;

    // 0x1803dba43: mov rsp, r12
    rsp = v6735;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = t214;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6727;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6764;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6791;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6818;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7235;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7624;

    // 0x180019c53: mov rbp, rdx
    rbp = v7634;

    // 0x180019c56: mov rsi, rcx
    rsi = v7632;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4989;

    // 0x180019c6b: mov rdi, r9
    rdi = v7646;

    // 0x180019c6e: imul rdi, rdx
    rdi = t215;

    // 0x180019c72: mov r8, rdi
    r8 = v7812;

    // 0x180019c75: shr r8, 0x20
    r8 = t216;

    // 0x180019c79: mov rcx, rdi
    rcx = v7812;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t217;

    // 0x180019c80: shr r8, cl
    r8 = t218;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7851;

    // 0x180019c97: sub rcx, r12
    rcx = v7853;

    // 0x180019ca3: xor rdi, r8
    rdi = t219;

    // 0x180019ca6: imul rdi, rdx
    rdi = t220;

    // 0x180019caa: xor rdi, r9
    rdi = t221;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7849;

    // 0x180019cb8: sub rcx, r13
    rcx = v7903;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7806;

    // 0x180019cc4: sub rax, r13
    rax = v7851;

    // 0x180019cd1: imul rcx, rdi
    rcx = t222;

    // 0x180019cdf: xor r15, rcx
    r15 = t223;

    // 0x180019ce7: mov rbp, rax
    rbp = v7926;

    // 0x180019cea: mov ecx, r15d
    rcx = t224;

    // 0x180019cfa: imul rcx, rdi
    rcx = t225;

    // 0x180019d08: xor rdx, rcx
    rdx = t226;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7980;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7987;

    // 0x180019d11: add rbp, rax
    rbp = v7926;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7924;

    // 0x180019d23: cmova rbp, rdx
    rbp = t227;

    // 0x180019d31: imul rax, rdi
    rax = t228;

    // 0x180019d44: xor rcx, r9
    rcx = t229;

    // 0x180019d47: xor rcx, rax
    rcx = t230;

    // 0x180019d54: imul rax, rdi
    rax = t231;

    // 0x180019d5f: sub r8, rax
    r8 = t232;

    // 0x180019d62: mov rdx, rbp
    rdx = v8033;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t240;
    *(uint8_t*)0x7fff001fee7e = t241;
    *(uint8_t*)0x7fff001fee7d = t242;
    *(uint8_t*)0x7fff001fee7c = t243;
    *(uint8_t*)0x7fff001fee7b = t244;
    *(uint8_t*)0x7fff001fee7a = t245;
    *(uint8_t*)0x7fff001fee79 = t246;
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
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001feebf = t254;
    *(uint8_t*)0x7fff001feebe = t255;
    *(uint8_t*)0x7fff001feebd = t256;
    *(uint8_t*)0x7fff001feebc = t257;
    *(uint8_t*)0x7fff001feebb = t258;
    *(uint8_t*)0x7fff001feeba = t259;
    *(uint8_t*)0x7fff001feeb9 = t260;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t261;
    *(uint8_t*)0x7fff001feec6 = t262;
    *(uint8_t*)0x7fff001feec5 = t263;
    *(uint8_t*)0x7fff001feec4 = t264;
    *(uint8_t*)0x7fff001feec3 = t265;
    *(uint8_t*)0x7fff001feec2 = t266;
    *(uint8_t*)0x7fff001feec1 = t267;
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
    *(uint8_t*)0x7fff001feee7 = t268;
    *(uint8_t*)0x7fff001feee6 = t269;
    *(uint8_t*)0x7fff001feee5 = t270;
    *(uint8_t*)0x7fff001feee4 = t271;
    *(uint8_t*)0x7fff001feee3 = t272;
    *(uint8_t*)0x7fff001feee2 = t273;
    *(uint8_t*)0x7fff001feee1 = t274;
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
    *(uint8_t*)0x7fff001feeff = t275;
    *(uint8_t*)0x7fff001feefe = t276;
    *(uint8_t*)0x7fff001feefd = t277;
    *(uint8_t*)0x7fff001feefc = t278;
    *(uint8_t*)0x7fff001feefb = t279;
    *(uint8_t*)0x7fff001feefa = t280;
    *(uint8_t*)0x7fff001feef9 = t281;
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
    *(uint8_t*)0x7fff001fef0f = t282;
    *(uint8_t*)0x7fff001fef0e = t283;
    *(uint8_t*)0x7fff001fef0d = t284;
    *(uint8_t*)0x7fff001fef0c = t285;
    *(uint8_t*)0x7fff001fef0b = t286;
    *(uint8_t*)0x7fff001fef0a = t287;
    *(uint8_t*)0x7fff001fef09 = t288;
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
    *(uint8_t*)0x7fff001fef37 = t289;
    *(uint8_t*)0x7fff001fef36 = t290;
    *(uint8_t*)0x7fff001fef35 = t291;
    *(uint8_t*)0x7fff001fef34 = t292;
    *(uint8_t*)0x7fff001fef33 = t293;
    *(uint8_t*)0x7fff001fef32 = t294;
    *(uint8_t*)0x7fff001fef31 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef7f = t303;
    *(uint8_t*)0x7fff001fef7e = t304;
    *(uint8_t*)0x7fff001fef7d = t305;
    *(uint8_t*)0x7fff001fef7c = t306;
    *(uint8_t*)0x7fff001fef7b = t307;
    *(uint8_t*)0x7fff001fef7a = t308;
    *(uint8_t*)0x7fff001fef79 = t309;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t310;
    *(uint8_t*)0x7fff001fefbe = t311;
    *(uint8_t*)0x7fff001fefbd = t312;
    *(uint8_t*)0x7fff001fefbc = t313;
    *(uint8_t*)0x7fff001fefbb = t314;
    *(uint8_t*)0x7fff001fefba = t315;
    *(uint8_t*)0x7fff001fefb9 = t316;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803eadf5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814c45f1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814c45fc: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xcaee9ed23f05479a5b2c3c77417a41c8;

    // 0x1814c460f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2750;

    // 0x1814c4624: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2765;

    // 0x180f9cf4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f9cf5c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2826;

    // 0x180f9cf7b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t317;
    *(uint8_t*)0x7fff001fed7e = t318;
    *(uint8_t*)0x7fff001fed7d = t319;
    *(uint8_t*)0x7fff001fed7c = t320;
    *(uint8_t*)0x7fff001fed7b = t321;
    *(uint8_t*)0x7fff001fed7a = t322;
    *(uint8_t*)0x7fff001fed79 = t323;
    *(uint64_t*)0x7fff001fed78 = v2843;

    // 0x180f9cf97: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x543d186329c80e86;

    // 0x180f9cfe5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t324;
    *(uint8_t*)0x7fff001fee06 = t325;
    *(uint8_t*)0x7fff001fee05 = t326;
    *(uint8_t*)0x7fff001fee04 = t327;
    *(uint8_t*)0x7fff001fee03 = t328;
    *(uint8_t*)0x7fff001fee02 = t329;
    *(uint8_t*)0x7fff001fee01 = t330;
    *(uint64_t*)0x7fff001fee00 = v2935;

    // 0x180f9d06b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3077;

    // 0x180f9d076: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t331;
    *(uint8_t*)0x7fff001fed5e = t332;
    *(uint8_t*)0x7fff001fed5d = t333;
    *(uint8_t*)0x7fff001fed5c = t334;
    *(uint8_t*)0x7fff001fed5b = t335;
    *(uint8_t*)0x7fff001fed5a = t336;
    *(uint8_t*)0x7fff001fed59 = t337;
    *(uint64_t*)0x7fff001fed58 = v3103;

    // 0x180f9d0e8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t338;
    *(uint8_t*)0x7fff001fed4e = t339;
    *(uint8_t*)0x7fff001fed4d = t340;
    *(uint8_t*)0x7fff001fed4c = t341;
    *(uint8_t*)0x7fff001fed4b = t342;
    *(uint8_t*)0x7fff001fed4a = t343;
    *(uint8_t*)0x7fff001fed49 = t344;
    *(uint64_t*)0x7fff001fed48 = v3122;

    // 0x180f9d12b: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v2875;

    // 0x180f9d136: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3327;

    // 0x180f9d150: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t345;
    *(uint8_t*)0x7fff001fed8e = t346;
    *(uint8_t*)0x7fff001fed8d = t347;
    *(uint8_t*)0x7fff001fed8c = t348;
    *(uint8_t*)0x7fff001fed8b = t349;
    *(uint8_t*)0x7fff001fed8a = t350;
    *(uint8_t*)0x7fff001fed89 = t351;
    *(uint64_t*)0x7fff001fed88 = v3358;

    // 0x180f9d15b: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3373;

    // 0x180f9d169: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t352;
    *(uint8_t*)0x7fff001fed5e = t353;
    *(uint8_t*)0x7fff001fed5d = t354;
    *(uint8_t*)0x7fff001fed5c = t355;
    *(uint8_t*)0x7fff001fed5b = t356;
    *(uint8_t*)0x7fff001fed5a = t357;
    *(uint8_t*)0x7fff001fed59 = t358;
    *(uint64_t*)0x7fff001fed58 = v3390;

    // 0x180f9d1bf: cmp r10, rax
    *(bytes<0>*)<sym> = t359;

    // 0x180f9d1ca: and eax, esi
    *(bytes<0>*)<sym> = t360;

    // 0x180f9d1cf: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t361;
    *(uint8_t*)0x7fff001fed46 = t362;
    *(uint8_t*)0x7fff001fed45 = t363;
    *(uint8_t*)0x7fff001fed44 = t364;
    *(uint8_t*)0x7fff001fed43 = t365;
    *(uint8_t*)0x7fff001fed42 = t366;
    *(uint8_t*)0x7fff001fed41 = t367;
    *(uint64_t*)0x7fff001fed40 = v3507;

    // 0x180f9d29f: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3533;

    // 0x180f9d2d2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d770e8ac9d77384;

    // 0x180f9d304: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3866;

    // 0x180f9d315: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3895;

    // 0x180f9d33d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xccc3635e45e11bd3;

    // 0x180f9d350: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xccc3635e45e11bd4;

    // 0x180f9d353: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2856;

    // 0x180f9d3d6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4106;

    // 0x180f9d416: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4186;

    // 0x180f9d41f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4206;

    // 0x180f9d43a: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t368;
    *(uint8_t*)0x7fff001fee2e = t369;
    *(uint8_t*)0x7fff001fee2d = t370;
    *(uint8_t*)0x7fff001fee2c = t371;
    *(uint8_t*)0x7fff001fee2b = t372;
    *(uint8_t*)0x7fff001fee2a = t373;
    *(uint8_t*)0x7fff001fee29 = t374;
    *(uint64_t*)0x7fff001fee28 = v4234;

    // 0x180f9d479: mov dword ptr [rbp - 0x48], r15d
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x180f9d48d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4338;

    // 0x180f9d4a1: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4362;

    // 0x180f9d4d7: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4433;

    // 0x180f9d55d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9fea068a7c3532b1;

    // 0x180f9d5a3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6fcaf40b31121a85;

    // 0x180f9d5ab: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180f9d5bb: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x7;
    *(uint8_t*)0x7fff001fecde = 0xa3;
    *(uint8_t*)0x7fff001fecdd = 0xa1;
    *(uint8_t*)0x7fff001fecdc = 0xbd;
    *(uint8_t*)0x7fff001fecdb = 0x3a;
    *(uint8_t*)0x7fff001fecda = 0x46;
    *(uint8_t*)0x7fff001fecd9 = 0x87;
    *(uint64_t*)0x7fff001fecd8 = v3997;

    // 0x180f9d5f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x566cd06ed12b4df7;

    // 0x180f9d5ff: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xf;
    *(uint8_t*)0x7fff001fed16 = 0x26;
    *(uint8_t*)0x7fff001fed15 = 0xd5;
    *(uint8_t*)0x7fff001fed14 = 0xdd;
    *(uint8_t*)0x7fff001fed13 = 0x87;
    *(uint8_t*)0x7fff001fed12 = 0x25;
    *(uint8_t*)0x7fff001fed11 = 0x58;
    *(uint64_t*)0x7fff001fed10 = v4796;

    // 0x180f9d615: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4813;

    // 0x180f9d61e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t375;
    *(uint8_t*)0x7fff001fecee = t376;
    *(uint8_t*)0x7fff001feced = t377;
    *(uint8_t*)0x7fff001fecec = t378;
    *(uint8_t*)0x7fff001feceb = t379;
    *(uint8_t*)0x7fff001fecea = t380;
    *(uint8_t*)0x7fff001fece9 = t381;
    *(uint64_t*)0x7fff001fece8 = v4826;

    // 0x180f9d62a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t382;
    *(uint8_t*)0x7fff001fece6 = t383;
    *(uint8_t*)0x7fff001fece5 = t384;
    *(uint8_t*)0x7fff001fece4 = t385;
    *(uint8_t*)0x7fff001fece3 = t386;
    *(uint8_t*)0x7fff001fece2 = t387;
    *(uint8_t*)0x7fff001fece1 = t388;
    *(uint64_t*)0x7fff001fece0 = v4839;

    // 0x180f9d639: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t389;
    *(uint8_t*)0x7fff001fecfe = t390;
    *(uint8_t*)0x7fff001fecfd = t391;
    *(uint8_t*)0x7fff001fecfc = t392;
    *(uint8_t*)0x7fff001fecfb = t393;
    *(uint8_t*)0x7fff001fecfa = t394;
    *(uint8_t*)0x7fff001fecf9 = t395;
    *(uint64_t*)0x7fff001fecf8 = v4852;

    // 0x180f9d648: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t396;
    *(uint8_t*)0x7fff001fecf6 = t397;
    *(uint8_t*)0x7fff001fecf5 = t398;
    *(uint8_t*)0x7fff001fecf4 = t399;
    *(uint8_t*)0x7fff001fecf3 = t400;
    *(uint8_t*)0x7fff001fecf2 = t401;
    *(uint8_t*)0x7fff001fecf1 = t402;
    *(uint64_t*)0x7fff001fecf0 = v4865;

    // 0x180f9d657: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4878;

    // 0x180f9d666: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x5b;
    *(uint8_t*)0x7fff001fed0e = 0x2c;
    *(uint8_t*)0x7fff001fed0d = 0x3c;
    *(uint8_t*)0x7fff001fed0c = 0x77;
    *(uint8_t*)0x7fff001fed0b = 0x41;
    *(uint8_t*)0x7fff001fed0a = 0x7a;
    *(uint8_t*)0x7fff001fed09 = 0x41;
    *(uint64_t*)0x7fff001fed08 = v4891;

    // 0x180f9d67c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4908;

    // 0x180f9d683: mov qword ptr [rdi + r10], rcx
    *(uint8_t*)0x2af = 0x0;
    *(uint8_t*)0x2ae = 0x0;
    *(uint8_t*)0x2ad = 0x0;
    *(uint8_t*)0x2ac = 0x0;
    *(uint8_t*)0x2ab = 0x0;
    *(uint8_t*)0x2aa = 0x0;
    *(uint8_t*)0x2a9 = 0x0;
    *(uint64_t*)0x2a8 = v4908;

    // 0x180f9d692: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4934;

    // 0x180f9d6c9: mov qword ptr [r8 + r10], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4989;

    // 0x180f9d6d7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5015;

    // 0x180f9d6fd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5073;

    // 0x180f9d709: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t403;
    *(uint8_t*)0x7fff001fedc6 = t404;
    *(uint8_t*)0x7fff001fedc5 = t405;
    *(uint8_t*)0x7fff001fedc4 = t406;
    *(uint8_t*)0x7fff001fedc3 = t407;
    *(uint8_t*)0x7fff001fedc2 = t408;
    *(uint8_t*)0x7fff001fedc1 = t409;
    *(uint64_t*)0x7fff001fedc0 = v5095;

    // 0x180f9d738: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x180f9d7db: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t410;
    *(uint8_t*)0x7fff001fedae = t411;
    *(uint8_t*)0x7fff001fedad = t412;
    *(uint8_t*)0x7fff001fedac = t413;
    *(uint8_t*)0x7fff001fedab = t414;
    *(uint8_t*)0x7fff001fedaa = t415;
    *(uint8_t*)0x7fff001feda9 = t416;
    *(uint64_t*)0x7fff001feda8 = v5126;

    // 0x180f9d825: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5428;

    // 0x180f9d864: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t417;
    *(uint8_t*)0x7fff001fed06 = t418;
    *(uint8_t*)0x7fff001fed05 = t419;
    *(uint8_t*)0x7fff001fed04 = t420;
    *(uint8_t*)0x7fff001fed03 = t421;
    *(uint8_t*)0x7fff001fed02 = t422;
    *(uint8_t*)0x7fff001fed01 = t423;
    *(uint64_t*)0x7fff001fed00 = v5512;

    // 0x180f9d8ac: mov edi, eax
    *(bytes<0>*)<sym> = t424;

    // 0x180f9d8b1: and edi, esi
    *(bytes<0>*)<sym> = t425;

    // 0x180f9d8b3: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t426;
    *(uint8_t*)0x7fff001fedc6 = t427;
    *(uint8_t*)0x7fff001fedc5 = t428;
    *(uint8_t*)0x7fff001fedc4 = t429;
    *(uint8_t*)0x7fff001fedc3 = t430;
    *(uint8_t*)0x7fff001fedc2 = t431;
    *(uint8_t*)0x7fff001fedc1 = t432;
    *(uint64_t*)0x7fff001fedc0 = v5632;

    // 0x180f9d8c1: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t433;
    *(uint8_t*)0x7fff001fee2e = t434;
    *(uint8_t*)0x7fff001fee2d = t435;
    *(uint8_t*)0x7fff001fee2c = t436;
    *(uint8_t*)0x7fff001fee2b = t437;
    *(uint8_t*)0x7fff001fee2a = t438;
    *(uint8_t*)0x7fff001fee29 = t439;
    *(uint64_t*)0x7fff001fee28 = v5654;

    // 0x180f9d903: or eax, r10d
    *(bytes<0>*)<sym> = t440;

    // 0x180f9d906: and eax, esi
    *(bytes<0>*)<sym> = t441;

    // 0x180f9d924: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v5662;

    // 0x180f9d92a: mov qword ptr [rcx + 0x28], rax
    *(uint8_t*)0x7fff001fee6f = t449;
    *(uint8_t*)0x7fff001fee6e = t450;
    *(uint8_t*)0x7fff001fee6d = t451;
    *(uint8_t*)0x7fff001fee6c = t452;
    *(uint8_t*)0x7fff001fee6b = t453;
    *(uint8_t*)0x7fff001fee6a = t454;
    *(uint8_t*)0x7fff001fee69 = t455;
    *(uint64_t*)0x7fff001fee68 = v5820;

    // 0x180f9d931: mov qword ptr [rcx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v5839;

    // 0x180f9d948: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t463;
    *(uint8_t*)0x7fff001fee06 = t464;
    *(uint8_t*)0x7fff001fee05 = t465;
    *(uint8_t*)0x7fff001fee04 = t466;
    *(uint8_t*)0x7fff001fee03 = t467;
    *(uint8_t*)0x7fff001fee02 = t468;
    *(uint8_t*)0x7fff001fee01 = t469;
    *(uint64_t*)0x7fff001fee00 = v5870;

    // 0x180f9d974: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t470;
    *(uint8_t*)0x7fff001fedfe = t471;
    *(uint8_t*)0x7fff001fedfd = t472;
    *(uint8_t*)0x7fff001fedfc = t473;
    *(uint8_t*)0x7fff001fedfb = t474;
    *(uint8_t*)0x7fff001fedfa = t475;
    *(uint8_t*)0x7fff001fedf9 = t476;
    *(uint64_t*)0x7fff001fedf8 = v5911;

    // 0x180f9d978: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xca;
    *(uint8_t*)0x7fff001feda6 = 0xee;
    *(uint8_t*)0x7fff001feda5 = 0x9e;
    *(uint8_t*)0x7fff001feda4 = 0xd2;
    *(uint8_t*)0x7fff001feda3 = 0x3f;
    *(uint8_t*)0x7fff001feda2 = 0x5;
    *(uint8_t*)0x7fff001feda1 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v5687;

    // 0x180f9d97f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xca;
    *(uint8_t*)0x7fff001fedbe = 0xee;
    *(uint8_t*)0x7fff001fedbd = 0x9e;
    *(uint8_t*)0x7fff001fedbc = 0xd2;
    *(uint8_t*)0x7fff001fedbb = 0x3f;
    *(uint8_t*)0x7fff001fedba = 0x5;
    *(uint8_t*)0x7fff001fedb9 = 0x47;
    *(uint64_t*)0x7fff001fedb8 = v5687;

    // 0x180f9d991: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xf;
    *(uint8_t*)0x7fff001fedce = 0x26;
    *(uint8_t*)0x7fff001fedcd = 0xd5;
    *(uint8_t*)0x7fff001fedcc = 0xdf;
    *(uint8_t*)0x7fff001fedcb = 0x7;
    *(uint8_t*)0x7fff001fedca = 0x25;
    *(uint8_t*)0x7fff001fedc9 = 0xe;
    *(uint64_t*)0x7fff001fedc8 = v5956;

    // 0x180f9d9ae: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xf0;
    *(uint8_t*)0x7fff001fedb6 = 0xd9;
    *(uint8_t*)0x7fff001fedb5 = 0x2a;
    *(uint8_t*)0x7fff001fedb4 = 0x20;
    *(uint8_t*)0x7fff001fedb3 = 0xf8;
    *(uint8_t*)0x7fff001fedb2 = 0xda;
    *(uint8_t*)0x7fff001fedb1 = 0xf1;
    *(uint64_t*)0x7fff001fedb0 = v5991;

    // 0x180f9d9cd: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t477;
    *(uint8_t*)0x7fff001fedd6 = t478;
    *(uint8_t*)0x7fff001fedd5 = t479;
    *(uint8_t*)0x7fff001fedd4 = t480;
    *(uint8_t*)0x7fff001fedd3 = t481;
    *(uint8_t*)0x7fff001fedd2 = t482;
    *(uint8_t*)0x7fff001fedd1 = t483;
    *(uint64_t*)0x7fff001fedd0 = v6026;

    // 0x180f9d9df: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6049;

    // 0x180f9d9fb: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t484;
    *(uint8_t*)0x7fff001fede6 = t485;
    *(uint8_t*)0x7fff001fede5 = t486;
    *(uint8_t*)0x7fff001fede4 = t487;
    *(uint8_t*)0x7fff001fede3 = t488;
    *(uint8_t*)0x7fff001fede2 = t489;
    *(uint8_t*)0x7fff001fede1 = t490;
    *(uint64_t*)0x7fff001fede0 = v6084;

    // 0x180f9da24: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6129;

    // 0x180f9da4e: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6156;

    // 0x180f9da66: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t491;
    *(uint8_t*)0x7fff001fedf6 = t492;
    *(uint8_t*)0x7fff001fedf5 = t493;
    *(uint8_t*)0x7fff001fedf4 = t494;
    *(uint8_t*)0x7fff001fedf3 = t495;
    *(uint8_t*)0x7fff001fedf2 = t496;
    *(uint8_t*)0x7fff001fedf1 = t497;
    *(uint64_t*)0x7fff001fedf0 = v6189;

    // 0x180f9da7e: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6222;

    // 0x180f9da88: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6237;

    // 0x180f9da9c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xa4;
    *(uint8_t*)0x7fff001fed76 = 0xd3;
    *(uint8_t*)0x7fff001fed75 = 0xc3;
    *(uint8_t*)0x7fff001fed74 = 0x88;
    *(uint8_t*)0x7fff001fed73 = 0xbe;
    *(uint8_t*)0x7fff001fed72 = 0x85;
    *(uint8_t*)0x7fff001fed71 = 0xbe;
    *(uint64_t*)0x7fff001fed70 = v6259;

    // 0x180f9dac5: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t498;
    *(uint8_t*)0x7fff001fed26 = t499;
    *(uint8_t*)0x7fff001fed25 = t500;
    *(uint8_t*)0x7fff001fed24 = t501;
    *(uint8_t*)0x7fff001fed23 = t502;
    *(uint8_t*)0x7fff001fed22 = t503;
    *(uint8_t*)0x7fff001fed21 = t504;
    *(uint64_t*)0x7fff001fed20 = v6305;

    // 0x180f9daf7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t505;
    *(uint8_t*)0x7fff001fed96 = t506;
    *(uint8_t*)0x7fff001fed95 = t507;
    *(uint8_t*)0x7fff001fed94 = t508;
    *(uint8_t*)0x7fff001fed93 = t509;
    *(uint8_t*)0x7fff001fed92 = t510;
    *(uint8_t*)0x7fff001fed91 = t511;
    *(uint64_t*)0x7fff001fed90 = v6365;

    // 0x180f9db29: sub qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0xf1;
    *(uint8_t*)0x7fff001fee0d = 0x5;
    *(uint8_t*)0x7fff001fee0c = 0x86;
    *(uint8_t*)0x7fff001fee0b = 0x27;
    *(uint8_t*)0x7fff001fee0a = 0x7c;
    *(uint8_t*)0x7fff001fee09 = 0x3;
    *(uint64_t*)0x7fff001fee08 = 0xe6f10586277c0302;

    // 0x180f9db30: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xfd;
    *(uint8_t*)0x7fff001fed66 = 0x9c;
    *(uint8_t*)0x7fff001fed65 = 0xdf;
    *(uint8_t*)0x7fff001fed64 = 0x24;
    *(uint8_t*)0x7fff001fed63 = 0xb1;
    *(uint8_t*)0x7fff001fed62 = 0x3d;
    *(uint8_t*)0x7fff001fed61 = 0x16;
    *(uint64_t*)0x7fff001fed60 = v6431;

    // 0x180f9db83: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6554;

    // 0x180f9db9f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t512;
    *(uint8_t*)0x7fff001fed7e = t513;
    *(uint8_t*)0x7fff001fed7d = t514;
    *(uint8_t*)0x7fff001fed7c = t515;
    *(uint8_t*)0x7fff001fed7b = t516;
    *(uint8_t*)0x7fff001fed7a = t517;
    *(uint8_t*)0x7fff001fed79 = t518;
    *(uint64_t*)0x7fff001fed78 = v6589;

    // 0x180f9dbf6: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t519;
    *(uint8_t*)0x7fff001fedae = t520;
    *(uint8_t*)0x7fff001fedad = t521;
    *(uint8_t*)0x7fff001fedac = t522;
    *(uint8_t*)0x7fff001fedab = t523;
    *(uint8_t*)0x7fff001fedaa = t524;
    *(uint8_t*)0x7fff001feda9 = t525;
    *(uint64_t*)0x7fff001feda8 = v6674;

    // 0x180f9dc01: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t526;
    *(uint8_t*)0x7fff001fed86 = t527;
    *(uint8_t*)0x7fff001fed85 = t528;
    *(uint8_t*)0x7fff001fed84 = t529;
    *(uint8_t*)0x7fff001fed83 = t530;
    *(uint8_t*)0x7fff001fed82 = t531;
    *(uint8_t*)0x7fff001fed81 = t532;
    *(uint64_t*)0x7fff001fed80 = v6689;

    // 0x180f9dc2a: mov qword ptr [r12 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t533;
    *(uint8_t*)0x7fff001fee7e = t534;
    *(uint8_t*)0x7fff001fee7d = t535;
    *(uint8_t*)0x7fff001fee7c = t536;
    *(uint8_t*)0x7fff001fee7b = t537;
    *(uint8_t*)0x7fff001fee7a = t538;
    *(uint8_t*)0x7fff001fee79 = t539;
    *(uint64_t*)0x7fff001fee78 = v6727;

    // 0x180f9dc47: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t540;
    *(uint8_t*)0x7fff001feebe = t541;
    *(uint8_t*)0x7fff001feebd = t542;
    *(uint8_t*)0x7fff001feebc = t543;
    *(uint8_t*)0x7fff001feebb = t544;
    *(uint8_t*)0x7fff001feeba = t545;
    *(uint8_t*)0x7fff001feeb9 = t546;
    *(uint64_t*)0x7fff001feeb8 = v6764;

    // 0x180f9dc61: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t547;
    *(uint8_t*)0x7fff001feec6 = t548;
    *(uint8_t*)0x7fff001feec5 = t549;
    *(uint8_t*)0x7fff001feec4 = t550;
    *(uint8_t*)0x7fff001feec3 = t551;
    *(uint8_t*)0x7fff001feec2 = t552;
    *(uint8_t*)0x7fff001feec1 = t553;
    *(uint64_t*)0x7fff001feec0 = v6791;

    // 0x180f9dc98: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t554;
    *(uint8_t*)0x7fff001fef0e = t555;
    *(uint8_t*)0x7fff001fef0d = t556;
    *(uint8_t*)0x7fff001fef0c = t557;
    *(uint8_t*)0x7fff001fef0b = t558;
    *(uint8_t*)0x7fff001fef0a = t559;
    *(uint8_t*)0x7fff001fef09 = t560;
    *(uint64_t*)0x7fff001fef08 = v6818;

    // 0x180f9ddeb: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t561;
    *(uint8_t*)0x7fff001fefb6 = t562;
    *(uint8_t*)0x7fff001fefb5 = t563;
    *(uint8_t*)0x7fff001fefb4 = t564;
    *(uint8_t*)0x7fff001fefb3 = t565;
    *(uint8_t*)0x7fff001fefb2 = t566;
    *(uint8_t*)0x7fff001fefb1 = t567;
    *(uint64_t*)0x7fff001fefb0 = v7235;

    // 0x180f9de14: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t568;
    *(uint8_t*)0x7fff001fefde = t569;
    *(uint8_t*)0x7fff001fefdd = t570;
    *(uint8_t*)0x7fff001fefdc = t571;
    *(uint8_t*)0x7fff001fefdb = t572;
    *(uint8_t*)0x7fff001fefda = t573;
    *(uint8_t*)0x7fff001fefd9 = t574;
    *(uint64_t*)0x7fff001fefd8 = v7288;

    // 0x180f9de56: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t575;
    *(uint8_t*)0x7fff001fefe6 = t576;
    *(uint8_t*)0x7fff001fefe5 = t577;
    *(uint8_t*)0x7fff001fefe4 = t578;
    *(uint8_t*)0x7fff001fefe3 = t579;
    *(uint8_t*)0x7fff001fefe2 = t580;
    *(uint8_t*)0x7fff001fefe1 = t581;
    *(uint64_t*)0x7fff001fefe0 = v7377;

    // 0x180f9de9a: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefec = t585;
    *(uint8_t*)0x7fff001fefeb = t586;
    *(uint8_t*)0x7fff001fefea = t587;
    *(uint8_t*)0x7fff001fefe9 = t588;
    *(uint64_t*)0x7fff001fefe8 = v7449;

    // 0x180f9dec8: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7492;

    // 0x1803dba46: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x1803dba4b;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    *(bytes<0>*)<sym> = t589;

    // 0x1803dba53: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x1803dba58;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t590;
    *(uint8_t*)0x7fff001feff6 = t591;
    *(uint8_t*)0x7fff001feff5 = t592;
    *(uint8_t*)0x7fff001feff4 = t593;
    *(uint8_t*)0x7fff001feff3 = t594;
    *(uint8_t*)0x7fff001feff2 = t595;
    *(uint8_t*)0x7fff001feff1 = t596;
    *(uint64_t*)0x7fff001feff0 = v7640;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t597;
    *(uint8_t*)0x7fff001fefee = t598;
    *(uint8_t*)0x7fff001fefed = t599;
    *(uint8_t*)0x7fff001fefec = t600;
    *(uint8_t*)0x7fff001fefeb = t601;
    *(uint8_t*)0x7fff001fefea = t602;
    *(uint8_t*)0x7fff001fefe9 = t603;
    *(uint64_t*)0x7fff001fefe8 = v7644;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t604;
    *(uint8_t*)0x7fff001fefe6 = t605;
    *(uint8_t*)0x7fff001fefe5 = t606;
    *(uint8_t*)0x7fff001fefe4 = t607;
    *(uint8_t*)0x7fff001fefe3 = t608;
    *(uint8_t*)0x7fff001fefe2 = t609;
    *(uint8_t*)0x7fff001fefe1 = t610;
    *(uint64_t*)0x7fff001fefe0 = v7664;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7654;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t611;
    *(uint8_t*)0x7fff001fefd6 = t612;
    *(uint8_t*)0x7fff001fefd5 = t613;
    *(uint8_t*)0x7fff001fefd4 = t614;
    *(uint8_t*)0x7fff001fefd3 = t615;
    *(uint8_t*)0x7fff001fefd2 = t616;
    *(uint8_t*)0x7fff001fefd1 = t617;
    *(uint64_t*)0x7fff001fefd0 = v7660;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t618;
    *(uint8_t*)0x7fff001fefce = t619;
    *(uint8_t*)0x7fff001fefcd = t620;
    *(uint8_t*)0x7fff001fefcc = t621;
    *(uint8_t*)0x7fff001fefcb = t622;
    *(uint8_t*)0x7fff001fefca = t623;
    *(uint8_t*)0x7fff001fefc9 = t624;
    *(uint64_t*)0x7fff001fefc8 = v7617;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t625;
    *(uint8_t*)0x7fff001fefc6 = t626;
    *(uint8_t*)0x7fff001fefc5 = t627;
    *(uint8_t*)0x7fff001fefc4 = t628;
    *(uint8_t*)0x7fff001fefc3 = t629;
    *(uint8_t*)0x7fff001fefc2 = t630;
    *(uint8_t*)0x7fff001fefc1 = t631;
    *(uint64_t*)0x7fff001fefc0 = v7674;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t632;
    *(uint8_t*)0x7fff001fefbe = t633;
    *(uint8_t*)0x7fff001fefbd = t634;
    *(uint8_t*)0x7fff001fefbc = t635;
    *(uint8_t*)0x7fff001fefbb = t636;
    *(uint8_t*)0x7fff001fefba = t637;
    *(uint8_t*)0x7fff001fefb9 = t638;
    *(uint64_t*)0x7fff001fefb8 = v7652;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7806;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7806;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t639;
    *(uint8_t*)0x7fff001fefb6 = t640;
    *(uint8_t*)0x7fff001fefb5 = t641;
    *(uint8_t*)0x7fff001fefb4 = t642;
    *(uint8_t*)0x7fff001fefb3 = t643;
    *(uint8_t*)0x7fff001fefb2 = t644;
    *(uint8_t*)0x7fff001fefb1 = t645;
    *(uint64_t*)0x7fff001fefb0 = v7800;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7905;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t646;
    *(uint8_t*)0x7fff001fef86 = t647;
    *(uint8_t*)0x7fff001fef85 = t648;
    *(uint8_t*)0x7fff001fef84 = t649;
    *(uint8_t*)0x7fff001fef83 = t650;
    *(uint8_t*)0x7fff001fef82 = t651;
    *(uint8_t*)0x7fff001fef81 = t652;
    *(uint64_t*)0x7fff001fef80 = v7802;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t653;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7924;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t654;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t655;
    *(uint8_t*)0x7fff001fefa6 = t656;
    *(uint8_t*)0x7fff001fefa5 = t657;
    *(uint8_t*)0x7fff001fefa4 = t658;
    *(uint8_t*)0x7fff001fefa3 = t659;
    *(uint8_t*)0x7fff001fefa2 = t660;
    *(uint8_t*)0x7fff001fefa1 = t661;
    *(uint64_t*)0x7fff001fefa0 = v7646;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;
```
