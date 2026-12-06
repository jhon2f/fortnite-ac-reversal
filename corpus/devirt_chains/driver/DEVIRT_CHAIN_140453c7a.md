# Devirtualized pseudocode — chain driver_140453c7a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140453c7a` |
| seed | `0x326bcb6bf8ed644` |
| insns_emulated | `3674` |
| expected_insns | `1940` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a7c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 6346 |
| stmts after lifting | 2156 |
| constant-only writes before fold | 1115 |
| constant-only writes after fold  | 1115 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 603 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a7e
```

## CSE common sub-expressions

```
    t1 = concat(0xe036ccab405689, extract<7:0>(v3076))
    t2 = zext<?>(v3192)
    t3 = zext<?>(v3206)
    t4 = (v3238 * v3214)
    t5 = (v3274 - v3251)
    t6 = (v3294 + v3251)
    t7 = (v3352 * v3214)
    t8 = (v3379 + v3387)
    t9 = (v3781 - v3649)
   t10 = (v3771 + v3789)
   t11 = (v3807 + v3649)
   t12 = (v3963 * v4068)
   t13 = (v4060 + v4070)
   t14 = (v4142 - v4136)
   t15 = (v4126 + v4150)
   t16 = (v4166 + v4136)
   t17 = (v4202 * v4068)
   t18 = (v4216 + v4210)
   t19 = (v4007 - v4273)
   t20 = (v4265 + v4277)
   t21 = (v4015 + v4273)
   t22 = concat(0x0, (0x1 & v3203))
   t23 = (v4893 ^ v4889)
   t24 = (v4895 * v4889)
   t25 = (v4906 >> 0x3c)
   t26 = (v4915 >> 0x20)
   t27 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
   t28 = (v4924 ^ v4902)
   t29 = (v4943 * v4889)
   t30 = (v4956 ^ v4954)
   t31 = (v4958 * v4954)
   t32 = (v4969 >> 0x3c)
   t33 = (v4978 >> 0x20)
   t34 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
   t35 = (v4987 ^ v4965)
   t36 = (v4994 * v4954)
   t37 = (v5001 ^ v4950)
   t38 = (v5014 ^ v5012)
   t39 = (v5016 * v5012)
   t40 = (v5027 >> 0x3c)
   t41 = (v5036 >> 0x20)
   t42 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
   t43 = (v5052 ^ v5005)
   t44 = (v5045 ^ v5023)
   t45 = (v5061 * v5012)
   t46 = (v5068 ^ v4950)
   t47 = (v5079 ^ v5072)
   t48 = (v5081 | v5054)
   t49 = (v5097 ^ v5095)
   t50 = (v5099 * v5095)
   t51 = (v5110 >> 0x3c)
   t52 = (v5119 >> 0x20)
   t53 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
   t54 = (v5128 ^ v5106)
   t55 = (v5135 * v5095)
   t56 = (v5142 ^ v4950)
   t57 = (v5153 ^ v5146)
   t58 = zext<?>(v5181)
   t59 = (v5172 * v5182)
   t60 = (v5155 | v5088)
   t61 = concat(0x0, ((v5211 == 1) ? 0x1 : 0x0))
   t62 = (v5219 ^ v5217)
   t63 = (v5221 * v5217)
   t64 = (v5232 >> 0x3c)
   t65 = (v5241 >> 0x20)
   t66 = (v5243 >> (zext<64>(extract<7:0>(v5234)) & 0x3f))
   t67 = zext<?>(v5257)
   t68 = (v5250 ^ v5228)
   t69 = (v5278 * v5217)
   t70 = (v5285 ^ v4950)
   t71 = (v5289 - v4935)
   t72 = (v5296 - v5195)
   t73 = (v5316 ^ v5312)
   t74 = (v5318 * v5312)
   t75 = (v5329 >> 0x3c)
   t76 = (v5338 >> 0x20)
   t77 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t78 = (v5354 + v5304)
   t79 = (v5347 ^ v5325)
   t80 = (v5364 * v5312)
   t81 = (v5377 ^ v5375)
   t82 = (v5379 * v5375)
   t83 = (v5390 >> 0x3c)
   t84 = (v5399 >> 0x20)
   t85 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t86 = (v5408 ^ v5386)
   t87 = (v5415 * v5375)
   t88 = (v5371 ^ v5422)
   t89 = (v5433 ^ v5426)
   t90 = (v5444 ^ v5442)
   t91 = (v5446 * v5442)
   t92 = (v5457 >> 0x3c)
   t93 = (v5466 >> 0x20)
   t94 = (v5468 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
   t95 = (v5475 ^ v5453)
   t96 = (v5482 * v5442)
   t97 = (v5489 ^ v5422)
   t98 = (v5500 ^ v5493)
   t99 = (v5356 * v5265)
  t100 = (v5195 + v5509)
  t101 = (v5522 + v4935)
  t102 = (v5532 - v5524)
  t103 = (v5502 | v5435)
  t104 = concat(extract<63:8>(v5435), ((v5564 == 1) ? 0x1 : 0x0))
  t105 = (v5570 ^ v5568)
  t106 = (v5572 * v5568)
  t107 = (v5583 >> 0x3c)
  t108 = (v5592 >> 0x20)
  t109 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
  t110 = (v5601 ^ v5579)
  t111 = (v5608 * v5568)
  t112 = concat(extract<63:8>(v5435), 0x0)
  t113 = (v5615 ^ v5422)
  t114 = concat(0x0, ((v5648 == 1) ? 0x1 : 0x0))
  t115 = (v5656 ^ v5654)
  t116 = (v5658 * v5654)
  t117 = (v5669 >> 0x3c)
  t118 = (v5678 >> 0x20)
  t119 = (v5680 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
  t120 = (v5687 ^ v5665)
  t121 = (v5703 * v5654)
  t122 = (v5710 ^ v5422)
  t123 = (v5732 - v4935)
  t124 = (v5734 - v5195)
  t125 = (v5742 - v5509)
  t126 = (v5766 + v5758)
  t127 = (v5843 - v5195)
  t128 = (v5851 - v5509)
  t129 = (v5900 + v5892)
  t130 = (v5524 + v2792)
  t131 = (v5934 + v5926)
  t132 = (v6088 | v5258)
  t133 = (v6078 * v6113)
  t134 = (v6068 - v6120)
  t135 = -(v6176)
  t136 = (v5980 - v6176)
  t137 = (v6176 + v6186)
  t138 = (v6190 - v6186)
  t139 = (v6214 - v6198)
  t140 = (v6216 * v6113)
  t141 = (v6198 + v6224)
  t142 = (v6206 - v6224)
  t143 = (v6285 & v6283)
  t144 = (v6273 & v6283)
  t145 = (v6260 >> 0x22)
  t146 = zext<?>(v6317)
  t147 = zext<?>(v6333)
  t148 = zext<?>(v6357)
  t149 = (v6358 << 0x22)
  t150 = concat(extract<63:8>(v6753), 0x0)
  t151 = -(v6848)
  t152 = (v6868 + v6848)
  t153 = (v6880 - v6872)
  t154 = (v6882 * v6113)
  t155 = -(v6872)
  t156 = (v6896 - v6890)
  t157 = (v6890 + v6872)
  t158 = (v6977 * v6985)
  t159 = (v7030 * v6985)
  t160 = concat(extract<63:8>(v7055), (v5180 | 0xfe))
  t161 = zext<?>(v7091)
  t162 = zext<?>(v7094)
  t163 = (v7095 | v7102)
  t164 = (v7104 * v7082)
  t165 = -(v7111)
  t166 = (v7115 - v6957)
  t167 = (v7123 + v7080)
  t168 = (v7145 - v7111)
  t169 = (v7111 + v6957)
  t170 = (v7177 + v7169)
  t171 = (v6987 + v6975)
  t172 = (v7195 - v7187)
  t173 = (v7211 - v7187)
  t174 = (v7229 + v7221)
  t175 = (v7022 - v7042)
  t176 = (v7247 + v7239)
  t177 = (v7249 * v7102)
  t178 = (v7239 - v7257)
  t179 = (v7269 + v7261)
  t180 = (v7297 + v7289)
  t181 = (v7347 | v7345)
  t182 = (v7363 * v7356)
  t183 = (v7369 + v7365)
  t184 = (v7371 * v3050)
  t185 = (v7394 - v7396)
  t186 = (v7398 * v7356)
  t187 = (v7406 + v7396)
  t188 = (v7455 * v6113)
  t189 = -(v7467)
  t190 = (v7187 + v2792)
  t191 = (v7530 + v7522)
  t192 = (v7569 + v7561)
  t193 = (v7591 + v7038)
  t194 = (v7599 + v7257)
  t195 = (v7639 + v7631)
  t196 = (v7641 + v5948)
  t197 = (v7823 * v7821)
  t198 = (v7829 >> 0x20)
  t199 = (v7838 >> 0x3c)
  t200 = (v7831 >> (zext<64>(extract<7:0>(v7840)) & 0x3f))
  t201 = (v7847 ^ v7825)
  t202 = (v7856 * v7821)
  t203 = (v7863 ^ v7817)
  t204 = (v7819 << 0x30)
  t205 = (v7874 | v7713)
  t206 = (v7888 * v7867)
  t207 = -(v7890)
  t208 = (v7906 * v7867)
  t209 = (v7912 ^ v7817)
  t210 = (v7914 ^ v7908)
  t211 = (v7928 * v7867)
  t212 = (v7934 - v7930)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2805)
  t298 = extract<55:48>(v2805)
  t299 = extract<47:40>(v2805)
  t300 = extract<39:32>(v2805)
  t301 = extract<31:24>(v2805)
  t302 = extract<23:16>(v2805)
  t303 = extract<15:8>(v2805)
  t304 = extract<63:56>(v2996)
  t305 = extract<55:48>(v2996)
  t306 = extract<47:40>(v2996)
  t307 = extract<39:32>(v2996)
  t308 = extract<31:24>(v2996)
  t309 = extract<23:16>(v2996)
  t310 = extract<15:8>(v2996)
  t311 = extract<63:56>(v3009)
  t312 = extract<55:48>(v3009)
  t313 = extract<47:40>(v3009)
  t314 = extract<39:32>(v3009)
  t315 = extract<31:24>(v3009)
  t316 = extract<23:16>(v3009)
  t317 = extract<15:8>(v3009)
  t318 = extract<63:56>(v3024)
  t319 = extract<55:48>(v3024)
  t320 = extract<47:40>(v3024)
  t321 = extract<39:32>(v3024)
  t322 = extract<31:24>(v3024)
  t323 = extract<23:16>(v3024)
  t324 = extract<15:8>(v3024)
  t325 = extract<63:56>(v3050)
  t326 = extract<55:48>(v3050)
  t327 = extract<47:40>(v3050)
  t328 = extract<39:32>(v3050)
  t329 = extract<31:24>(v3050)
  t330 = extract<23:16>(v3050)
  t331 = extract<15:8>(v3050)
  t332 = extract<63:56>(v3063)
  t333 = extract<55:48>(v3063)
  t334 = extract<47:40>(v3063)
  t335 = extract<39:32>(v3063)
  t336 = extract<31:24>(v3063)
  t337 = extract<23:16>(v3063)
  t338 = extract<15:8>(v3063)
  t339 = extract<63:56>(v3078)
  t340 = extract<55:48>(v3078)
  t341 = extract<47:40>(v3078)
  t342 = extract<39:32>(v3078)
  t343 = extract<31:24>(v3078)
  t344 = extract<23:16>(v3078)
  t345 = extract<15:8>(v3078)
  t346 = extract<63:56>(v3091)
  t347 = extract<55:48>(v3091)
  t348 = extract<47:40>(v3091)
  t349 = extract<39:32>(v3091)
  t350 = extract<31:24>(v3091)
  t351 = extract<23:16>(v3091)
  t352 = extract<15:8>(v3091)
  t353 = extract<63:56>(v3076)
  t354 = extract<55:48>(v3076)
  t355 = extract<47:40>(v3076)
  t356 = extract<39:32>(v3076)
  t357 = extract<31:24>(v3076)
  t358 = extract<23:16>(v3076)
  t359 = extract<15:8>(v3076)
  t360 = extract<7:0>(v3076)
  t361 = extract<31:0>(v3076)
  t362 = zext<?>(v3191)
  t363 = extract<63:56>(v3193)
  t364 = extract<55:48>(v3193)
  t365 = extract<47:40>(v3193)
  t366 = extract<39:32>(v3193)
  t367 = extract<31:24>(v3192)
  t368 = extract<23:16>(v3192)
  t369 = extract<15:8>(v3192)
  t370 = (v3192 & 0x1)
  t371 = extract<63:56>(v3214)
  t372 = extract<55:48>(v3214)
  t373 = extract<47:40>(v3214)
  t374 = extract<39:32>(v3214)
  t375 = extract<31:24>(v3206)
  t376 = extract<23:16>(v3206)
  t377 = extract<15:8>(v3206)
  t378 = extract<63:56>(v3921)
  t379 = extract<55:48>(v3921)
  t380 = extract<47:40>(v3921)
  t381 = extract<39:32>(v3921)
  t382 = extract<31:24>(v3921)
  t383 = extract<23:16>(v3921)
  t384 = extract<15:8>(v3921)
  t385 = extract<63:56>(v4307)
  t386 = extract<55:48>(v4307)
  t387 = extract<47:40>(v4307)
  t388 = extract<39:32>(v4307)
  t389 = extract<31:24>(v4307)
  t390 = extract<23:16>(v4307)
  t391 = extract<15:8>(v4307)
  t392 = (0x1 & v3203)
  t393 = zext<?>(v5180)
  t394 = extract<63:56>(v5182)
  t395 = extract<55:48>(v5182)
  t396 = extract<47:40>(v5182)
  t397 = extract<39:32>(v5182)
  t398 = extract<31:24>(v5181)
  t399 = extract<23:16>(v5181)
  t400 = extract<15:8>(v5181)
  t401 = (extract<31:0>(v5215) & 0x1)
  t402 = extract<63:56>(v5258)
  t403 = extract<55:48>(v5258)
  t404 = extract<47:40>(v5258)
  t405 = extract<39:32>(v5258)
  t406 = extract<31:24>(v5257)
  t407 = extract<23:16>(v5257)
  t408 = extract<15:8>(v5257)
  t409 = (v5626 - v5633)
  t410 = extract<63:56>(v5714)
  t411 = extract<55:48>(v5714)
  t412 = extract<47:40>(v5714)
  t413 = extract<39:32>(v5714)
  t414 = extract<31:24>(v5714)
  t415 = extract<23:16>(v5714)
  t416 = extract<15:8>(v5714)
  t417 = extract<63:56>(v5948)
  t418 = extract<55:48>(v5948)
  t419 = extract<47:40>(v5948)
  t420 = extract<39:32>(v5948)
  t421 = extract<31:24>(v5948)
  t422 = extract<23:16>(v5948)
  t423 = extract<15:8>(v5948)
  t424 = extract<63:56>(v6095)
  t425 = extract<55:48>(v6095)
  t426 = extract<47:40>(v6095)
  t427 = extract<39:32>(v6095)
  t428 = extract<31:24>(v6095)
  t429 = extract<23:16>(v6095)
  t430 = extract<15:8>(v6095)
  t431 = extract<63:56>(v6113)
  t432 = extract<55:48>(v6113)
  t433 = extract<47:40>(v6113)
  t434 = extract<39:32>(v6113)
  t435 = extract<31:24>(v6113)
  t436 = extract<23:16>(v6113)
  t437 = extract<15:8>(v6113)
  t438 = extract<31:0>(v6301)
  t439 = (v6294 - v6287)
  t440 = (extract<31:0>(v6301) + zext<?>(v6327))
  t441 = (v6333 - (v6317 + zext<?>(v6351)))
  t442 = extract<63:56>(v6373)
  t443 = extract<55:48>(v6373)
  t444 = extract<47:40>(v6373)
  t445 = extract<39:32>(v6373)
  t446 = extract<31:24>(v6373)
  t447 = extract<23:16>(v6373)
  t448 = extract<15:8>(v6373)
  t449 = extract<63:56>(v6753)
  t450 = extract<55:48>(v6753)
  t451 = extract<47:40>(v6753)
  t452 = extract<39:32>(v6753)
  t453 = extract<31:24>(v6753)
  t454 = extract<23:16>(v6753)
  t455 = extract<15:8>(v6753)
  t456 = extract<63:56>(v6166)
  t457 = extract<55:48>(v6166)
  t458 = extract<47:40>(v6166)
  t459 = extract<39:32>(v6166)
  t460 = extract<31:24>(v6166)
  t461 = extract<23:16>(v6166)
  t462 = extract<15:8>(v6166)
  t463 = extract<63:56>(v6248)
  t464 = extract<55:48>(v6248)
  t465 = extract<47:40>(v6248)
  t466 = extract<39:32>(v6248)
  t467 = extract<31:24>(v6248)
  t468 = extract<23:16>(v6248)
  t469 = extract<15:8>(v6248)
  t470 = extract<63:56>(v6924)
  t471 = extract<55:48>(v6924)
  t472 = extract<47:40>(v6924)
  t473 = extract<39:32>(v6924)
  t474 = extract<31:24>(v6924)
  t475 = extract<23:16>(v6924)
  t476 = extract<15:8>(v6924)
  t477 = extract<63:56>(v7038)
  t478 = extract<55:48>(v7038)
  t479 = extract<47:40>(v7038)
  t480 = extract<39:32>(v7038)
  t481 = extract<31:24>(v7038)
  t482 = extract<23:16>(v7038)
  t483 = extract<15:8>(v7038)
  t484 = (v5180 | 0xfe)
  t485 = zext<?>(v7090)
  t486 = (v7091 & 0x1)
  t487 = extract<63:56>(v7324)
  t488 = extract<55:48>(v7324)
  t489 = extract<47:40>(v7324)
  t490 = extract<39:32>(v7324)
  t491 = extract<31:24>(v7324)
  t492 = extract<23:16>(v7324)
  t493 = extract<15:8>(v7324)
  t494 = extract<63:56>(v7379)
  t495 = extract<55:48>(v7379)
  t496 = extract<47:40>(v7379)
  t497 = extract<39:32>(v7379)
  t498 = extract<31:24>(v7379)
  t499 = extract<23:16>(v7379)
  t500 = extract<15:8>(v7379)
  t501 = extract<63:56>(v7410)
  t502 = extract<55:48>(v7410)
  t503 = extract<47:40>(v7410)
  t504 = extract<39:32>(v7410)
  t505 = extract<31:24>(v7410)
  t506 = extract<23:16>(v7410)
  t507 = extract<15:8>(v7410)
  t508 = extract<63:56>(v7495)
  t509 = extract<55:48>(v7495)
  t510 = extract<47:40>(v7495)
  t511 = extract<39:32>(v7495)
  t512 = extract<31:24>(v7495)
  t513 = extract<23:16>(v7495)
  t514 = extract<15:8>(v7495)
  t515 = extract<63:56>(v7540)
  t516 = extract<55:48>(v7540)
  t517 = extract<47:40>(v7540)
  t518 = extract<39:32>(v7540)
  t519 = extract<31:24>(v7540)
  t520 = extract<23:16>(v7540)
  t521 = extract<15:8>(v7540)
  t522 = extract<63:56>(v7695)
  t523 = extract<55:48>(v7695)
  t524 = extract<47:40>(v7695)
  t525 = extract<39:32>(v7695)
  t526 = extract<31:24>(v7695)
  t527 = extract<23:16>(v7695)
  t528 = extract<15:8>(v7695)
  t529 = extract<63:56>(v7703)
  t530 = extract<55:48>(v7703)
  t531 = extract<47:40>(v7703)
  t532 = extract<39:32>(v7703)
  t533 = extract<31:24>(v7703)
  t534 = extract<23:16>(v7703)
  t535 = extract<15:8>(v7703)
  t536 = extract<63:56>(v7735)
  t537 = extract<55:48>(v7735)
  t538 = extract<47:40>(v7735)
  t539 = extract<39:32>(v7735)
  t540 = extract<31:24>(v7735)
  t541 = extract<23:16>(v7735)
  t542 = extract<15:8>(v7735)
  t543 = extract<63:56>(v7733)
  t544 = extract<55:48>(v7733)
  t545 = extract<47:40>(v7733)
  t546 = extract<39:32>(v7733)
  t547 = extract<31:24>(v7733)
  t548 = extract<23:16>(v7733)
  t549 = extract<15:8>(v7733)
  t550 = extract<7:0>(v7881)
  t551 = (0x2 * extract<7:0>(v7881))
  t552 = (0x3 * extract<7:0>(v7881))
  t553 = (0x4 * extract<7:0>(v7881))
  t554 = (0x5 * extract<7:0>(v7881))
  t555 = (0x6 * extract<7:0>(v7881))
  t556 = (0x7 * extract<7:0>(v7881))
  t557 = (0x8 * extract<7:0>(v7881))
  t558 = (0x9 * extract<7:0>(v7881))
  t559 = (0xa * extract<7:0>(v7881))
  t560 = (0xb * extract<7:0>(v7881))
  t561 = (0xc * extract<7:0>(v7881))
  t562 = (0xd * extract<7:0>(v7881))
  t563 = (0xe * extract<7:0>(v7881))
  t564 = (0xf * extract<7:0>(v7881))
  t565 = (0x10 * extract<7:0>(v7881))
  t566 = (0x11 * extract<7:0>(v7881))
  t567 = (0x12 * extract<7:0>(v7881))
  t568 = (0x13 * extract<7:0>(v7881))
  t569 = (0x14 * extract<7:0>(v7881))
  t570 = (0x15 * extract<7:0>(v7881))
  t571 = (0x16 * extract<7:0>(v7881))
  t572 = (0x17 * extract<7:0>(v7881))
  t573 = (0x18 * extract<7:0>(v7881))
  t574 = (0x19 * extract<7:0>(v7881))
  t575 = (0x1a * extract<7:0>(v7881))
  t576 = (0x1b * extract<7:0>(v7881))
  t577 = (0x1c * extract<7:0>(v7881))
  t578 = (0x1d * extract<7:0>(v7881))
  t579 = (0x1e * extract<7:0>(v7881))
  t580 = (0x1f * extract<7:0>(v7881))
  t581 = (0x20 * extract<7:0>(v7881))
  t582 = (0x21 * extract<7:0>(v7881))
  t583 = (0x22 * extract<7:0>(v7881))
  t584 = (0x23 * extract<7:0>(v7881))
  t585 = (0x24 * extract<7:0>(v7881))
  t586 = (0x25 * extract<7:0>(v7881))
  t587 = (0x26 * extract<7:0>(v7881))
  t588 = (0x27 * extract<7:0>(v7881))
  t589 = (0x28 * extract<7:0>(v7881))
  t590 = (0x29 * extract<7:0>(v7881))
  t591 = (0x2a * extract<7:0>(v7881))
  t592 = (0x2b * extract<7:0>(v7881))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14112cd80: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b31e4e: mov rbp, rsp
    rbp = v2770;

    // 0x142b31e58: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142b31e63: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b31e6c: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142b31e74: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142b31e90: mov rcx, rax
    rcx = v2831;

    // 0x142b31e93: mov r10, rax
    r10 = v2831;

    // 0x142b31e99: mov rax, rcx
    rax = v2837;

    // 0x142b31ec0: mov r9, r8
    r9 = v2882;

    // 0x142b31eff: mov rbx, r11
    rbx = v2818;

    // 0x142b31f06: add rdx, rsi
    rdx = v2956;

    // 0x142b31f10: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142b31f1c: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142b31f25: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142b31f2d: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142b31f3c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142b31f4b: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142b31f5a: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x142b31f66: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142b31f6e: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142b31f7a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x142b31fba: add rsi, rdi
    rsi = v3139;

    // 0x142b31fd2: or dl, r9b
    rdx = t1;

    // 0x142b31fe2: movzx ecx, dl
    rcx = t2;

    // 0x142b31fe9: and ecx, 1
    rcx = t3;

    // 0x142b31fec: mov rsi, rcx
    rsi = v3207;

    // 0x142b31ff6: mov rdi, r13
    rdi = v3216;

    // 0x142b32011: imul rdx, rsi
    rdx = t4;

    // 0x142b3201f: sub rcx, rdx
    rcx = t5;

    // 0x142b32029: mov rbx, r8
    rbx = v3022;

    // 0x142b32030: add r9, rdx
    r9 = t6;

    // 0x142b32033: add r9, rcx
    r9 = v3315;

    // 0x142b32043: mov rcx, rdi
    rcx = v3220;

    // 0x142b32073: imul r8, rsi
    r8 = t7;

    // 0x142b32077: add r10, r8
    r10 = t8;

    // 0x142b32087: mov rcx, rbx
    rcx = v3302;

    // 0x142b320ab: mov rdx, r11
    rdx = v3436;

    // 0x142b320ae: xor rdx, r12
    rdx = v3438;

    // 0x142b320b5: mov rcx, rdx
    rcx = v3449;

    // 0x142b320bc: mov r14, rdx
    r14 = v3449;

    // 0x142b320d0: mov rax, r11
    rax = v3436;

    // 0x142b320d3: xor rax, r8
    rax = v3478;

    // 0x142b320da: mov rcx, rax
    rcx = v3489;

    // 0x142b320e1: mov rsi, rax
    rsi = v3489;

    // 0x142b320fc: mov r12, rsi
    r12 = v3536;

    // 0x142b32116: mov rsi, r11
    rsi = v3436;

    // 0x142b3211d: mov r8, r11
    r8 = v3436;

    // 0x142b32120: xor r8, rdx
    r8 = v3558;

    // 0x142b32127: mov rcx, r8
    rcx = v3582;

    // 0x142b3212e: mov r11, r8
    r11 = v3582;

    // 0x142b32156: imul r10, qword ptr [rbp - 0x18]
    r10 = v3391;

    // 0x142b3215e: or rcx, rax
    rcx = v3551;

    // 0x142b3216f: mov rdx, rsi
    rdx = v3560;

    // 0x142b32172: xor rdx, rax
    rdx = v3669;

    // 0x142b32179: mov rcx, rdx
    rcx = v3680;

    // 0x142b32180: mov r8, rdx
    r8 = v3680;

    // 0x142b321c1: imul rbx, rax
    rbx = v3428;

    // 0x142b321c5: mov rsi, rax
    rsi = v3756;

    // 0x142b321d5: mov rcx, qword ptr [rbp - 8]
    rcx = v3220;

    // 0x142b321dc: sub rcx, r10
    rcx = t9;

    // 0x142b321df: add rax, rcx
    rax = t10;

    // 0x142b321e2: mov r9, qword ptr [rbp - 0x80]
    r9 = v3022;

    // 0x142b321e9: add rdi, r10
    rdi = t11;

    // 0x142b321ec: mov r10, qword ptr [rbp - 0x10]
    r10 = v2882;

    // 0x142b321f4: add rdi, rax
    rdi = v3815;

    // 0x142b32209: mov r8, qword ptr [rbp - 0x40]
    r8 = v2818;

    // 0x142b3220d: mov rdi, r8
    rdi = v3852;

    // 0x142b32230: mov rax, r13
    rax = v3216;

    // 0x142b3223d: imul rdx, rsi
    rdx = v3883;

    // 0x142b32241: mov rbx, rsi
    rbx = v3767;

    // 0x142b3224b: mov rax, qword ptr [rbp - 0x20]
    rax = v3009;

    // 0x142b32263: mov rsi, r13
    rsi = v3943;

    // 0x142b32290: mov r12, r13
    r12 = v3943;

    // 0x142b3229f: mov r10, r9
    r10 = v3805;

    // 0x142b322c5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3214;

    // 0x142b322c9: imul rdx, rcx
    rdx = t12;

    // 0x142b322cd: add r9, rdx
    r9 = t13;

    // 0x142b322f1: imul r8, rbx
    r8 = v4101;

    // 0x142b32302: mov r14, qword ptr [rbp - 0x18]
    r14 = v2914;

    // 0x142b32306: imul r9, r14
    r9 = v4074;

    // 0x142b3230a: mov r8, qword ptr [rbp - 8]
    r8 = v3220;

    // 0x142b32311: sub r8, r9
    r8 = t14;

    // 0x142b32314: add rdx, r8
    rdx = t15;

    // 0x142b3231a: add rax, r9
    rax = t16;

    // 0x142b3231d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2882;

    // 0x142b32325: add rax, rdx
    rax = v4174;

    // 0x142b32343: imul rax, rcx
    rax = t17;

    // 0x142b32354: add rdx, rax
    rdx = t18;

    // 0x142b32374: imul rcx, rbx
    rcx = v4251;

    // 0x142b32385: imul rdx, r14
    rdx = v4224;

    // 0x142b32389: sub r13, rdx
    r13 = t19;

    // 0x142b3238c: add rax, r13
    rax = t20;

    // 0x142b3238f: add r11, rdx
    r11 = t21;

    // 0x142b32396: mov r12, r8
    r12 = v4182;

    // 0x142b32399: add r11, rax
    r11 = v4293;

    // 0x142b323cd: imul rdx, r14
    rdx = v4354;

    // 0x142b32408: add rcx, rsi
    rcx = v4419;

    // 0x142b3241c: mov rsi, r9
    rsi = v4198;

    // 0x142b3241f: xor rsi, rdx
    rsi = v4450;

    // 0x142b32426: mov rcx, rsi
    rcx = v4461;

    // 0x142b3242d: mov rax, rsi
    rax = v4461;

    // 0x142b32441: mov r8, r9
    r8 = v4198;

    // 0x142b32444: xor r8, rdi
    r8 = v4490;

    // 0x142b3244b: mov rcx, r8
    rcx = v4501;

    // 0x142b32452: mov r10, r8
    r10 = v4501;

    // 0x142b32474: mov rdi, r9
    rdi = v4198;

    // 0x142b32477: xor rdi, rsi
    rdi = v4552;

    // 0x142b3247e: mov rcx, rdi
    rcx = v4563;

    // 0x142b32485: mov rdx, rdi
    rdx = v4563;

    // 0x142b324a3: mov rdi, r9
    rdi = v4198;

    // 0x142b324aa: xor rdi, rsi
    rdi = v4610;

    // 0x142b324b1: mov rcx, rdi
    rcx = v4632;

    // 0x142b324b8: mov r8, rdi
    r8 = v4632;

    // 0x142b3250d: mov r8, r9
    r8 = v4198;

    // 0x142b32510: xor r8, rdi
    r8 = v4741;

    // 0x142b32517: mov rcx, r8
    rcx = v4752;

    // 0x142b3251e: mov r9, r8
    r9 = v4752;

    // 0x142b32550: mov rsi, r14
    rsi = v4134;

    // 0x142b32555: and bl, byte ptr [rbp - 0x38]
    rbx = t22;

    // 0x142b32565: mov r9, rax
    r9 = v4859;

    // 0x142b32576: sub r14, rdx
    r14 = v4879;

    // 0x142b32583: mov r11, qword ptr [rbp - 0x20]
    r11 = v3009;

    // 0x142b32587: mov r8, r11
    r8 = v4891;

    // 0x142b3258a: xor r8, rax
    r8 = t23;

    // 0x142b3258d: imul r8, rax
    r8 = t24;

    // 0x142b32591: mov rcx, r8
    rcx = v4902;

    // 0x142b32594: shr rcx, 0x3c
    rcx = t25;

    // 0x142b32598: mov rdi, r8
    rdi = v4902;

    // 0x142b3259b: shr rdi, 0x20
    rdi = t26;

    // 0x142b3259f: shr rdi, cl
    rdi = t27;

    // 0x142b325a2: imul r14, r9
    r14 = v4881;

    // 0x142b325a6: add r14, rdx
    r14 = v4931;

    // 0x142b325a9: xor rdi, r8
    rdi = t28;

    // 0x142b325ac: imul rdi, rax
    rdi = t29;

    // 0x142b325ba: mov r8, r11
    r8 = v4891;

    // 0x142b325bd: xor r8, rdx
    r8 = t30;

    // 0x142b325c0: imul r8, rdx
    r8 = t31;

    // 0x142b325c4: mov rcx, r8
    rcx = v4965;

    // 0x142b325c7: shr rcx, 0x3c
    rcx = t32;

    // 0x142b325cb: mov rax, r8
    rax = v4965;

    // 0x142b325ce: shr rax, 0x20
    rax = t33;

    // 0x142b325d2: shr rax, cl
    rax = t34;

    // 0x142b325d5: xor rax, r8
    rax = t35;

    // 0x142b325d8: imul rax, rdx
    rax = t36;

    // 0x142b325dc: xor rax, rdi
    rax = t37;

    // 0x142b325e9: mov r8, r11
    r8 = v4891;

    // 0x142b325ec: xor r8, rdx
    r8 = t38;

    // 0x142b325ef: imul r8, rdx
    r8 = t39;

    // 0x142b325f3: mov rcx, r8
    rcx = v5023;

    // 0x142b325f6: shr rcx, 0x3c
    rcx = t40;

    // 0x142b325fa: mov r9, r8
    r9 = v5023;

    // 0x142b325fd: shr r9, 0x20
    r9 = t41;

    // 0x142b32601: shr r9, cl
    r9 = t42;

    // 0x142b3260e: xor rcx, rax
    rcx = t43;

    // 0x142b32611: xor r9, r8
    r9 = t44;

    // 0x142b32614: imul r9, rdx
    r9 = t45;

    // 0x142b32618: xor r9, rdi
    r9 = t46;

    // 0x142b32625: xor rax, r9
    rax = t47;

    // 0x142b32628: or rax, rcx
    rax = t48;

    // 0x142b32635: mov r8, r11
    r8 = v4891;

    // 0x142b32638: xor r8, rdx
    r8 = t49;

    // 0x142b3263b: imul r8, rdx
    r8 = t50;

    // 0x142b3263f: mov rcx, r8
    rcx = v5106;

    // 0x142b32642: shr rcx, 0x3c
    rcx = t51;

    // 0x142b32646: mov r9, r8
    r9 = v5106;

    // 0x142b32649: shr r9, 0x20
    r9 = t52;

    // 0x142b3264d: shr r9, cl
    r9 = t53;

    // 0x142b32650: xor r9, r8
    r9 = t54;

    // 0x142b32653: imul r9, rdx
    r9 = t55;

    // 0x142b32657: xor r9, rdi
    r9 = t56;

    // 0x142b32664: xor rcx, r9
    rcx = t57;

    // 0x142b3267b: movzx r8d, bl
    r8 = t58;

    // 0x142b32683: imul rdx, r8
    rdx = t59;

    // 0x142b3268a: or rcx, rax
    rcx = t60;

    // 0x142b3268d: sete r8b
    r8 = t61;

    // 0x142b32691: mov r10, r8
    r10 = v5213;

    // 0x142b3269e: mov r9, r11
    r9 = v4891;

    // 0x142b326a1: xor r9, r8
    r9 = t62;

    // 0x142b326a4: imul r9, r8
    r9 = t63;

    // 0x142b326a8: mov rcx, r9
    rcx = v5228;

    // 0x142b326ab: shr rcx, 0x3c
    rcx = t64;

    // 0x142b326af: mov rax, r9
    rax = v5228;

    // 0x142b326b2: shr rax, 0x20
    rax = t65;

    // 0x142b326b6: shr rax, cl
    rax = t66;

    // 0x142b326b9: and r10d, esi
    r10 = t67;

    // 0x142b326bc: mov rbx, r10
    rbx = v5258;

    // 0x142b326c3: xor rax, r9
    rax = t68;

    // 0x142b326c6: imul rax, r8
    rax = t69;

    // 0x142b326ca: xor rax, rdi
    rax = t70;

    // 0x142b326cd: sub rax, r14
    rax = t71;

    // 0x142b326d0: sub rax, rdx
    rax = t72;

    // 0x142b326dd: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3078;

    // 0x142b326e1: mov r10, rsi
    r10 = v5314;

    // 0x142b326e4: xor r10, r9
    r10 = t73;

    // 0x142b326e7: imul r10, r9
    r10 = t74;

    // 0x142b326eb: mov rcx, r10
    rcx = v5325;

    // 0x142b326ee: shr rcx, 0x3c
    rcx = t75;

    // 0x142b326f2: mov r8, r10
    r8 = v5325;

    // 0x142b326f5: shr r8, 0x20
    r8 = t76;

    // 0x142b326f9: shr r8, cl
    r8 = t77;

    // 0x142b32706: add rdi, rax
    rdi = t78;

    // 0x142b32709: xor r8, r10
    r8 = t79;

    // 0x142b3270c: imul r8, r9
    r8 = t80;

    // 0x142b3271a: mov r10, rsi
    r10 = v5314;

    // 0x142b3271d: xor r10, r9
    r10 = t81;

    // 0x142b32720: imul r10, r9
    r10 = t82;

    // 0x142b32724: mov rcx, r10
    rcx = v5386;

    // 0x142b32727: shr rcx, 0x3c
    rcx = t83;

    // 0x142b3272b: mov rax, r10
    rax = v5386;

    // 0x142b3272e: shr rax, 0x20
    rax = t84;

    // 0x142b32732: shr rax, cl
    rax = t85;

    // 0x142b32735: xor rax, r10
    rax = t86;

    // 0x142b32738: imul rax, r9
    rax = t87;

    // 0x142b3273c: xor r8, rax
    r8 = t88;

    // 0x142b32749: xor r9, r8
    r9 = t89;

    // 0x142b32756: mov r10, rsi
    r10 = v5314;

    // 0x142b32759: xor r10, r8
    r10 = t90;

    // 0x142b3275c: imul r10, r8
    r10 = t91;

    // 0x142b32760: mov rcx, r10
    rcx = v5453;

    // 0x142b32763: shr rcx, 0x3c
    rcx = t92;

    // 0x142b32767: mov r11, r10
    r11 = v5453;

    // 0x142b3276a: shr r11, 0x20
    r11 = t93;

    // 0x142b3276e: shr r11, cl
    r11 = t94;

    // 0x142b32771: xor r11, r10
    r11 = t95;

    // 0x142b32774: imul r11, r8
    r11 = t96;

    // 0x142b32778: xor r11, rax
    r11 = t97;

    // 0x142b32785: xor rcx, r11
    rcx = t98;

    // 0x142b32788: imul rdi, rbx
    rdi = t99;

    // 0x142b32792: lea r8, [rdx + rdi]
    r8 = t100;

    // 0x142b32796: add r8, r14
    r8 = t101;

    // 0x142b327a3: sub r11, r8
    r11 = t102;

    // 0x142b327b5: or rcx, r9
    rcx = t103;

    // 0x142b327b8: sete r9b
    r9 = t104;

    // 0x142b327c6: mov rbx, rsi
    rbx = v5314;

    // 0x142b327c9: xor rbx, r10
    rbx = t105;

    // 0x142b327cc: imul rbx, r10
    rbx = t106;

    // 0x142b327d0: mov rcx, rbx
    rcx = v5579;

    // 0x142b327d3: shr rcx, 0x3c
    rcx = t107;

    // 0x142b327d7: mov r15, rbx
    r15 = v5579;

    // 0x142b327da: shr r15, 0x20
    r15 = t108;

    // 0x142b327de: shr r15, cl
    r15 = t109;

    // 0x142b327e1: xor r15, rbx
    r15 = t110;

    // 0x142b327e4: imul r15, r10
    r15 = t111;

    // 0x142b327e8: and r9b, r12b
    r9 = t112;

    // 0x142b327eb: xor r15, rax
    r15 = t113;

    // 0x142b327fe: sete r10b
    r10 = t114;

    // 0x142b32802: mov r15, r10
    r15 = v5650;

    // 0x142b3280f: mov rbx, rsi
    rbx = v5314;

    // 0x142b32812: xor rbx, r10
    rbx = t115;

    // 0x142b32815: imul rbx, r10
    rbx = t116;

    // 0x142b32819: mov rcx, rbx
    rcx = v5665;

    // 0x142b3281c: shr rcx, 0x3c
    rcx = t117;

    // 0x142b32820: mov rsi, rbx
    rsi = v5665;

    // 0x142b32823: shr rsi, 0x20
    rsi = t118;

    // 0x142b32827: shr rsi, cl
    rsi = t119;

    // 0x142b32831: xor rsi, rbx
    rsi = t120;

    // 0x142b32834: imul rsi, r10
    rsi = t121;

    // 0x142b32838: xor rsi, rax
    rsi = t122;

    // 0x142b3283f: mov rcx, rsi
    rcx = v5714;

    // 0x142b32842: sub rcx, r14
    rcx = t123;

    // 0x142b32845: sub rcx, rdx
    rcx = t124;

    // 0x142b32848: sub rcx, rdi
    rcx = t125;

    // 0x142b3284b: sub rcx, r11
    rcx = v5750;

    // 0x142b32858: add rax, rcx
    rax = t126;

    // 0x142b3285b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3907;

    // 0x142b3286c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3436;

    // 0x142b32870: xor rsi, r9
    rsi = v5785;

    // 0x142b32877: mov rcx, rsi
    rcx = v5796;

    // 0x142b3287e: mov r10, rsi
    r10 = v5796;

    // 0x142b32899: sub r10, rdx
    r10 = t127;

    // 0x142b3289c: sub r10, rdi
    r10 = t128;

    // 0x142b328a3: mov r14, r15
    r14 = v5696;

    // 0x142b328ad: sub r10, r11
    r10 = v5859;

    // 0x142b328b0: sub r10, rax
    r10 = v5884;

    // 0x142b328bd: add rcx, r10
    rcx = t129;

    // 0x142b328c0: add r8, qword ptr [rbp - 0x90]
    r8 = t130;

    // 0x142b328c7: add r8, r11
    r8 = v5910;

    // 0x142b328ca: add r8, rax
    r8 = v5918;

    // 0x142b328d7: add rax, r8
    rax = t131;

    // 0x142b328de: add rax, rcx
    rax = v5936;

    // 0x142b328ef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2820;

    // 0x142b32908: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3839;

    // 0x142b3290c: mov rax, rdi
    rax = v5997;

    // 0x142b3291a: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3739;

    // 0x142b32921: mov rdx, r10
    rdx = v6025;

    // 0x142b32927: sub rdx, rax
    rdx = v6029;

    // 0x142b3292a: mov rsi, qword ptr [rbp - 8]
    rsi = v4859;

    // 0x142b32932: mov r15, r9
    r15 = v5980;

    // 0x142b32935: sub r15, rax
    r15 = v6050;

    // 0x142b32938: add rax, rdx
    rax = v6046;

    // 0x142b3293b: sub r15, rdx
    r15 = v6052;

    // 0x142b3293e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x142b32942: sub rcx, rax
    rcx = v6076;

    // 0x142b32945: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5182;

    // 0x142b32949: or rdx, r13
    rdx = v6086;

    // 0x142b3294c: or rdx, qword ptr [rbp - 0x20]
    rdx = t132;

    // 0x142b32954: or rdx, r14
    rdx = v6095;

    // 0x142b32957: imul rcx, rdx
    rcx = t133;

    // 0x142b3295f: add rax, rcx
    rax = v6120;

    // 0x142b32962: sub r15, rcx
    r15 = t134;

    // 0x142b3296d: add r15, rax
    r15 = v6135;

    // 0x142b32970: mov rax, qword ptr [rbp - 0x40]
    rax = v4198;

    // 0x142b32974: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3076;

    // 0x142b3297b: sub rax, rcx
    rax = t135;

    // 0x142b3297e: imul rax, rsi
    rax = v6178;

    // 0x142b32982: sub r9, rcx
    r9 = t136;

    // 0x142b32985: add rcx, rax
    rcx = t137;

    // 0x142b32988: sub r9, rax
    r9 = t138;

    // 0x142b3298b: mov rax, qword ptr [rbp - 0xd8]
    rax = v2996;

    // 0x142b32992: sub rax, rcx
    rax = t139;

    // 0x142b32995: imul rax, rdx
    rax = t140;

    // 0x142b32999: add rcx, rax
    rcx = t141;

    // 0x142b3299c: sub r9, rax
    r9 = t142;

    // 0x142b329a3: add r9, rcx
    r9 = v6228;

    // 0x142b329a6: mov rdx, rdi
    rdx = v5997;

    // 0x142b329a9: mov rax, rdi
    rax = v5997;

    // 0x142b329ac: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3063;

    // 0x142b329b0: or rax, rdi
    rax = v6260;

    // 0x142b329b3: lea rcx, [rdx + rdi]
    rcx = v6260;

    // 0x142b329b7: mov r11, rdx
    r11 = v6256;

    // 0x142b329ba: mov rdx, rcx
    rdx = v6269;

    // 0x142b329ca: mov rsi, rdi
    rsi = v6260;

    // 0x142b329cd: and rsi, rax
    rsi = t143;

    // 0x142b329d0: and rdx, rax
    rdx = t144;

    // 0x142b329d3: shr rdi, 0x22
    rdi = t145;

    // 0x142b329de: or ebx, edi
    rbx = t146;

    // 0x142b329e3: adc r11d, edi
    r11 = t147;

    // 0x142b329ec: sbb r11d, ebx
    r11 = t148;

    // 0x142b329ef: shl r11, 0x22
    r11 = t149;

    // 0x142b329f3: or r11, rcx
    r11 = v6366;

    // 0x142b32a00: mov rsi, r10
    rsi = v6025;

    // 0x142b32a08: mov rax, r10
    rax = v6025;

    // 0x142b32a33: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4307;

    // 0x142b32a3a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4431;

    // 0x142b32a5d: or rdi, rcx
    rdi = v6487;

    // 0x142b32ac8: or rax, rbx
    rax = v6682;

    // 0x142b32ae7: mov r14, qword ptr [rbp - 0x88]
    r14 = v2673;

    // 0x142b32aee: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5948;

    // 0x142b32afd: seta dl
    rdx = t150;

    // 0x142b32b21: btr rax, 0x3f
    rax = v6689;

    // 0x142b32b26: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6373;

    // 0x142b32b2a: sub rax, rdx
    rax = t151;

    // 0x142b32b2d: add rax, rcx
    rax = v6850;

    // 0x142b32b30: mov r9, qword ptr [rbp - 8]
    r9 = v4859;

    // 0x142b32b34: imul rax, r9
    rax = v6858;

    // 0x142b32b38: add rax, rdx
    rax = t152;

    // 0x142b32b3b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3024;

    // 0x142b32b42: sub rdx, rax
    rdx = t153;

    // 0x142b32b45: imul rdx, qword ptr [rbp - 0x10]
    rdx = t154;

    // 0x142b32b4a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3839;

    // 0x142b32b4e: sub rcx, rax
    rcx = t155;

    // 0x142b32b51: sub rcx, rdx
    rcx = t156;

    // 0x142b32b54: add rdx, rax
    rdx = t157;

    // 0x142b32b5c: add rdx, rcx
    rdx = v6912;

    // 0x142b32b66: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4813;

    // 0x142b32b6d: mov rdx, r14
    rdx = v6943;

    // 0x142b32b88: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x142b32b9e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4697;

    // 0x142b32ba5: mov r8, qword ptr [rbp - 0x38]
    r8 = v5182;

    // 0x142b32ba9: imul rsi, r8
    rsi = t158;

    // 0x142b32bc5: add r11, r14
    r11 = v6997;

    // 0x142b32bc8: imul r11, r9
    r11 = v6999;

    // 0x142b32bd6: imul r10, r8
    r10 = t159;

    // 0x142b32bda: mov r9, r10
    r9 = v7038;

    // 0x142b32be1: mov ebx, r8d
    rbx = t58;

    // 0x142b32be4: or bl, cl
    rbx = t160;

    // 0x142b32bf0: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3037;

    // 0x142b32c0b: movzx r11d, bl
    r11 = t161;

    // 0x142b32c0f: and r11d, 1
    r11 = t162;

    // 0x142b32c13: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5258;

    // 0x142b32c17: or r11, rbx
    r11 = t163;

    // 0x142b32c1a: imul r11, r10
    r11 = t164;

    // 0x142b32c1e: sub rcx, r11
    rcx = t165;

    // 0x142b32c21: sub rcx, rax
    rcx = t166;

    // 0x142b32c24: add rcx, r8
    rcx = t167;

    // 0x142b32c27: mov r12, qword ptr [rbp - 0x98]
    r12 = v5542;

    // 0x142b32c32: sub r10, rcx
    r10 = v7082;

    // 0x142b32c35: sub r10, r11
    r10 = t168;

    // 0x142b32c38: add r11, rax
    r11 = t169;

    // 0x142b32c3b: add r11, rcx
    r11 = v7161;

    // 0x142b32c48: add r13, r11
    r13 = t170;

    // 0x142b32c4b: add rsi, rdi
    rsi = t171;

    // 0x142b32c58: sub r8, rsi
    r8 = t172;

    // 0x142b32c5f: mov r11, r12
    r11 = v7139;

    // 0x142b32c62: mov rax, qword ptr [rbp - 0x58]
    rax = v5714;

    // 0x142b32c66: sub rax, rsi
    rax = t173;

    // 0x142b32c69: sub rax, r8
    rax = v7213;

    // 0x142b32c76: add r12, rax
    r12 = t174;

    // 0x142b32c79: sub r14, r9
    r14 = t175;

    // 0x142b32c86: add r9, r14
    r9 = t176;

    // 0x142b32c89: imul r9, rbx
    r9 = t177;

    // 0x142b32c8d: sub r14, r9
    r14 = t178;

    // 0x142b32c9a: add rcx, r14
    rcx = t179;

    // 0x142b32ca1: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5696;

    // 0x142b32cac: sub r14, rcx
    r14 = v7261;

    // 0x142b32cb9: add r11, r14
    r11 = t180;

    // 0x142b32cc0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5778;

    // 0x142b32cc4: or rbx, rdi
    rbx = v7311;

    // 0x142b32ccb: add r13, r10
    r13 = v7179;

    // 0x142b32cce: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x142b32cdc: mov r13, qword ptr [rbp - 8]
    r13 = v4859;

    // 0x142b32ce0: mov r15, qword ptr [rbp - 0x50]
    r15 = v6095;

    // 0x142b32ce4: or r15, r13
    r15 = t181;

    // 0x142b32ce7: or r15, rbx
    r15 = v7349;

    // 0x142b32cf4: imul r10, r15
    r10 = t182;

    // 0x142b32d02: add rbx, r10
    rbx = t183;

    // 0x142b32d05: imul rbx, qword ptr [rbp - 0xf0]
    rbx = t184;

    // 0x142b32d14: mov r10, qword ptr [rbp - 0x78]
    r10 = v3063;

    // 0x142b32d18: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6373;

    // 0x142b32d1c: sub r10, rbx
    r10 = t185;

    // 0x142b32d1f: imul r10, r15
    r10 = t186;

    // 0x142b32d23: add r10, rbx
    r10 = t187;

    // 0x142b32d2d: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3839;

    // 0x142b32d31: mov r15, qword ptr [rbp - 0x40]
    r15 = v4198;

    // 0x142b32d35: sub rbx, r15
    rbx = v7429;

    // 0x142b32d3c: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3091;

    // 0x142b32d43: sub r10, r15
    r10 = v7445;

    // 0x142b32d46: sub r10, rbx
    r10 = v7447;

    // 0x142b32d49: imul r10, qword ptr [rbp - 0x10]
    r10 = t188;

    // 0x142b32d4e: add r10, rbx
    r10 = v7463;

    // 0x142b32d51: add r15, r10
    r15 = v7467;

    // 0x142b32d54: neg r10
    r10 = t189;

    // 0x142b32d5b: add r10, r15
    r10 = v7475;

    // 0x142b32d65: add rsi, qword ptr [rbp - 0x90]
    rsi = t190;

    // 0x142b32d6c: add rsi, r8
    rsi = v7514;

    // 0x142b32d79: add r8, rsi
    r8 = t191;

    // 0x142b32d7c: add r8, r12
    r8 = v7532;

    // 0x142b32d86: mov r12, rax
    r12 = v7332;

    // 0x142b32d89: sub r14, r11
    r14 = v7289;

    // 0x142b32d96: add rsi, r14
    rsi = t192;

    // 0x142b32d9d: add rdx, qword ptr [rbp - 0x80]
    rdx = v3022;

    // 0x142b32da5: add rdx, qword ptr [rbp - 0x68]
    rdx = t193;

    // 0x142b32da9: add rdx, r9
    rdx = t194;

    // 0x142b32dac: add rdx, rcx
    rdx = v7607;

    // 0x142b32daf: add rdx, r11
    rdx = v7615;

    // 0x142b32db2: add rdx, rsi
    rdx = v7623;

    // 0x142b32dbf: add rax, rdx
    rax = t195;

    // 0x142b32dc2: add rax, qword ptr [rbp - 0x18]
    rax = t196;

    // 0x142b32dcd: pop rbp
    rbp = v2057;

    // 0x1403d6f94: mov rsp, r12
    rsp = v7559;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6166;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6248;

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
    r9 = v6924;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7324;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7379;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7410;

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
    rdx = v7495;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7689;

    // 0x14014ff7b: mov rax, rcx
    rax = v7683;

    // 0x14014ff88: mov r10, rsi
    r10 = v7817;

    // 0x14014ff8b: imul r10, r8
    r10 = t197;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7825;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t198;

    // 0x14014ff96: mov rcx, r10
    rcx = v7825;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t199;

    // 0x14014ff9d: shr rbx, cl
    rbx = t200;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7739;

    // 0x14014ffa3: xor rbx, r10
    rbx = t201;

    // 0x14014ffa6: imul rbx, r8
    rbx = t202;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t203;

    // 0x14014ffad: shl rax, 0x30
    rax = t204;

    // 0x14014ffb1: or rax, r9
    rax = t205;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t206;

    // 0x14014ffc9: neg rcx
    rcx = t207;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t208;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t209;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t210;

    // 0x14014fff8: imul rdx, rbx
    rdx = t211;

    // 0x140150003: sub r9, rdx
    r9 = t212;

    // 0x140150006: mov rdx, rax
    rdx = v7881;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x140453c91: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14112cd91: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14112cda2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b31e4d: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b31e5c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x67;
    *(uint8_t*)0x7fff001feda6 = 0xfc;
    *(uint8_t*)0x7fff001feda5 = 0xd3;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0xcf;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0xe2;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x142b31e68: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t297;
    *(uint8_t*)0x7fff001fee0e = t298;
    *(uint8_t*)0x7fff001fee0d = t299;
    *(uint8_t*)0x7fff001fee0c = t300;
    *(uint8_t*)0x7fff001fee0b = t301;
    *(uint8_t*)0x7fff001fee0a = t302;
    *(uint8_t*)0x7fff001fee09 = t303;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x142b31eb9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf617db8170625d56;

    // 0x142b31ec3: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x142b31ed4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x31b5f6958b493fec;

    // 0x142b31edb: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2914;

    // 0x142b31ee9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x31b5f6958b493feb;

    // 0x142b31f02: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x142b31f09: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142b31f15: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t304;
    *(uint8_t*)0x7fff001fed5e = t305;
    *(uint8_t*)0x7fff001fed5d = t306;
    *(uint8_t*)0x7fff001fed5c = t307;
    *(uint8_t*)0x7fff001fed5b = t308;
    *(uint8_t*)0x7fff001fed5a = t309;
    *(uint8_t*)0x7fff001fed59 = t310;
    *(uint64_t*)0x7fff001fed58 = v2996;

    // 0x142b31f21: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t311;
    *(uint8_t*)0x7fff001fee16 = t312;
    *(uint8_t*)0x7fff001fee15 = t313;
    *(uint8_t*)0x7fff001fee14 = t314;
    *(uint8_t*)0x7fff001fee13 = t315;
    *(uint8_t*)0x7fff001fee12 = t316;
    *(uint8_t*)0x7fff001fee11 = t317;
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x142b31f35: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t318;
    *(uint8_t*)0x7fff001fed56 = t319;
    *(uint8_t*)0x7fff001fed55 = t320;
    *(uint8_t*)0x7fff001fed54 = t321;
    *(uint8_t*)0x7fff001fed53 = t322;
    *(uint8_t*)0x7fff001fed52 = t323;
    *(uint8_t*)0x7fff001fed51 = t324;
    *(uint64_t*)0x7fff001fed50 = v3024;

    // 0x142b31f44: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3037;

    // 0x142b31f53: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t325;
    *(uint8_t*)0x7fff001fed46 = t326;
    *(uint8_t*)0x7fff001fed45 = t327;
    *(uint8_t*)0x7fff001fed44 = t328;
    *(uint8_t*)0x7fff001fed43 = t329;
    *(uint8_t*)0x7fff001fed42 = t330;
    *(uint8_t*)0x7fff001fed41 = t331;
    *(uint64_t*)0x7fff001fed40 = v3050;

    // 0x142b31f62: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t332;
    *(uint8_t*)0x7fff001fedbe = t333;
    *(uint8_t*)0x7fff001fedbd = t334;
    *(uint8_t*)0x7fff001fedbc = t335;
    *(uint8_t*)0x7fff001fedbb = t336;
    *(uint8_t*)0x7fff001fedba = t337;
    *(uint8_t*)0x7fff001fedb9 = t338;
    *(uint64_t*)0x7fff001fedb8 = v3063;

    // 0x142b31f76: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t339;
    *(uint8_t*)0x7fff001fedde = t340;
    *(uint8_t*)0x7fff001feddd = t341;
    *(uint8_t*)0x7fff001feddc = t342;
    *(uint8_t*)0x7fff001feddb = t343;
    *(uint8_t*)0x7fff001fedda = t344;
    *(uint8_t*)0x7fff001fedd9 = t345;
    *(uint64_t*)0x7fff001fedd8 = v3078;

    // 0x142b31f82: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t346;
    *(uint8_t*)0x7fff001fed3e = t347;
    *(uint8_t*)0x7fff001fed3d = t348;
    *(uint8_t*)0x7fff001fed3c = t349;
    *(uint8_t*)0x7fff001fed3b = t350;
    *(uint8_t*)0x7fff001fed3a = t351;
    *(uint8_t*)0x7fff001fed39 = t352;
    *(uint64_t*)0x7fff001fed38 = v3091;

    // 0x142b31fc7: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t353;
    *(uint8_t*)0x7fff001fed66 = t354;
    *(uint8_t*)0x7fff001fed65 = t355;
    *(uint8_t*)0x7fff001fed64 = t356;
    *(uint8_t*)0x7fff001fed63 = t357;
    *(uint8_t*)0x7fff001fed62 = t358;
    *(uint8_t*)0x7fff001fed61 = t359;
    *(uint64_t*)0x7fff001fed60 = v3076;

    // 0x142b31fce: mov dword ptr [rcx + rsi], r9d
    *(uint8_t*)0x7fff001ff047 = t357;
    *(uint8_t*)0x7fff001ff046 = t358;
    *(uint8_t*)0x7fff001ff045 = t359;
    *(uint8_t*)0x7fff001ff044 = t360;
    *(uint32_t*)0x7fff001ff044 = t361;

    // 0x142b31fe2: movzx ecx, dl
    *(bytes<0>*)<sym> = t360;
    *(bytes<0>*)<sym> = t362;

    // 0x142b31fe5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t363;
    *(uint8_t*)0x7fff001fedfe = t364;
    *(uint8_t*)0x7fff001fedfd = t365;
    *(uint8_t*)0x7fff001fedfc = t366;
    *(uint8_t*)0x7fff001fedfb = t367;
    *(uint8_t*)0x7fff001fedfa = t368;
    *(uint8_t*)0x7fff001fedf9 = t369;
    *(uint64_t*)0x7fff001fedf8 = v3193;

    // 0x142b31fe9: and ecx, 1
    *(bytes<0>*)<sym> = t370;

    // 0x142b3200d: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3220;

    // 0x142b32015: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t371;
    *(uint8_t*)0x7fff001fedd6 = t372;
    *(uint8_t*)0x7fff001fedd5 = t373;
    *(uint8_t*)0x7fff001fedd4 = t374;
    *(uint8_t*)0x7fff001fedd3 = t375;
    *(uint8_t*)0x7fff001fedd2 = t376;
    *(uint8_t*)0x7fff001fedd1 = t377;
    *(uint64_t*)0x7fff001fedd0 = v3214;

    // 0x142b3202c: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3022;

    // 0x142b32119: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3436;

    // 0x142b32142: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x8d;
    *(uint8_t*)0x7fff001fed7e = 0x9a;
    *(uint8_t*)0x7fff001fed7d = 0xe7;
    *(uint8_t*)0x7fff001fed7c = 0x7d;
    *(uint8_t*)0x7fff001fed7b = 0xec;
    *(uint8_t*)0x7fff001fed7a = 0x94;
    *(uint8_t*)0x7fff001fed79 = 0x2b;
    *(uint64_t*)0x7fff001fed78 = v3547;

    // 0x142b3219e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b321af: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3739;

    // 0x142b32205: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3839;

    // 0x142b3224f: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed37 = t378;
    *(uint8_t*)0x7fff001fed36 = t379;
    *(uint8_t*)0x7fff001fed35 = t380;
    *(uint8_t*)0x7fff001fed34 = t381;
    *(uint8_t*)0x7fff001fed33 = t382;
    *(uint8_t*)0x7fff001fed32 = t383;
    *(uint8_t*)0x7fff001fed31 = t384;
    *(uint64_t*)0x7fff001fed30 = v3921;

    // 0x142b322ed: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3907;

    // 0x142b3239c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v4307;

    // 0x142b3240b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x14;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v4431;

    // 0x142b324a6: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4198;

    // 0x142b324e9: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x56;
    *(uint8_t*)0x7fff001fedd6 = 0xe2;
    *(uint8_t*)0x7fff001fedd5 = 0x35;
    *(uint8_t*)0x7fff001fedd4 = 0x3;
    *(uint8_t*)0x7fff001fedd3 = 0xc3;
    *(uint8_t*)0x7fff001fedd2 = 0x9c;
    *(uint8_t*)0x7fff001fedd1 = 0xb3;
    *(uint64_t*)0x7fff001fedd0 = v4697;

    // 0x142b3253c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x46c6f298efd84607;

    // 0x142b32549: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4813;

    // 0x142b3255f: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x142b32568: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4859;

    // 0x142b3267b: movzx r8d, bl
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x142b3267f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t394;
    *(uint8_t*)0x7fff001fedfe = t395;
    *(uint8_t*)0x7fff001fedfd = t396;
    *(uint8_t*)0x7fff001fedfc = t397;
    *(uint8_t*)0x7fff001fedfb = t398;
    *(uint8_t*)0x7fff001fedfa = t399;
    *(uint8_t*)0x7fff001fedf9 = t400;
    *(uint64_t*)0x7fff001fedf8 = v5182;

    // 0x142b326b9: and r10d, esi
    *(bytes<0>*)<sym> = t401;

    // 0x142b326bf: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t402;
    *(uint8_t*)0x7fff001fee16 = t403;
    *(uint8_t*)0x7fff001fee15 = t404;
    *(uint8_t*)0x7fff001fee14 = t405;
    *(uint8_t*)0x7fff001fee13 = t406;
    *(uint8_t*)0x7fff001fee12 = t407;
    *(uint8_t*)0x7fff001fee11 = t408;
    *(uint64_t*)0x7fff001fee10 = v5258;

    // 0x142b327ae: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5542;

    // 0x142b327fb: cmp r15, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x142b3283b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t410;
    *(uint8_t*)0x7fff001fedde = t411;
    *(uint8_t*)0x7fff001feddd = t412;
    *(uint8_t*)0x7fff001feddc = t413;
    *(uint8_t*)0x7fff001feddb = t414;
    *(uint8_t*)0x7fff001fedda = t415;
    *(uint8_t*)0x7fff001fedd9 = t416;
    *(uint64_t*)0x7fff001fedd8 = v5714;

    // 0x142b328a6: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5696;

    // 0x142b328e1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t417;
    *(uint8_t*)0x7fff001fee1e = t418;
    *(uint8_t*)0x7fff001fee1d = t419;
    *(uint8_t*)0x7fff001fee1c = t420;
    *(uint8_t*)0x7fff001fee1b = t421;
    *(uint8_t*)0x7fff001fee1a = t422;
    *(uint8_t*)0x7fff001fee19 = t423;
    *(uint64_t*)0x7fff001fee18 = v5948;

    // 0x142b32950: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t424;
    *(uint8_t*)0x7fff001fede6 = t425;
    *(uint8_t*)0x7fff001fede5 = t426;
    *(uint8_t*)0x7fff001fede4 = t427;
    *(uint8_t*)0x7fff001fede3 = t428;
    *(uint8_t*)0x7fff001fede2 = t429;
    *(uint8_t*)0x7fff001fede1 = t430;
    *(uint64_t*)0x7fff001fede0 = v6095;

    // 0x142b3295b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
    *(uint64_t*)0x7fff001fee20 = v6113;

    // 0x142b32965: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5778;

    // 0x142b329de: or ebx, edi
    *(bytes<0>*)<sym> = t438;

    // 0x142b329e0: cmp rdx, rsi
    *(bytes<0>*)<sym> = t439;

    // 0x142b329e3: adc r11d, edi
    *(bytes<0>*)<sym> = t440;

    // 0x142b329e9: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6294;

    // 0x142b329ec: sbb r11d, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x142b329f6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t442;
    *(uint8_t*)0x7fff001fee0e = t443;
    *(uint8_t*)0x7fff001fee0d = t444;
    *(uint8_t*)0x7fff001fee0c = t445;
    *(uint8_t*)0x7fff001fee0b = t446;
    *(uint8_t*)0x7fff001fee0a = t447;
    *(uint8_t*)0x7fff001fee09 = t448;
    *(uint64_t*)0x7fff001fee08 = v6373;

    // 0x142b32a19: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b32a23: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x142b32a41: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6460;

    // 0x142b32a78: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b32a80: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b32a93: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x142b32acb: cmp edi, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b32ad6: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b32ae4: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x142b32af2: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t449;
    *(uint8_t*)0x7fff001fee46 = t450;
    *(uint8_t*)0x7fff001fee45 = t451;
    *(uint8_t*)0x7fff001fee44 = t452;
    *(uint8_t*)0x7fff001fee43 = t453;
    *(uint8_t*)0x7fff001fee42 = t454;
    *(uint8_t*)0x7fff001fee41 = t455;
    *(uint64_t*)0x7fff001fee40 = v6753;

    // 0x142b32af5: mov qword ptr [r14 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t456;
    *(uint8_t*)0x7fff001fee4e = t457;
    *(uint8_t*)0x7fff001fee4d = t458;
    *(uint8_t*)0x7fff001fee4c = t459;
    *(uint8_t*)0x7fff001fee4b = t460;
    *(uint8_t*)0x7fff001fee4a = t461;
    *(uint8_t*)0x7fff001fee49 = t462;
    *(uint64_t*)0x7fff001fee48 = v6166;

    // 0x142b32af9: mov qword ptr [r14 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t463;
    *(uint8_t*)0x7fff001fee76 = t464;
    *(uint8_t*)0x7fff001fee75 = t465;
    *(uint8_t*)0x7fff001fee74 = t466;
    *(uint8_t*)0x7fff001fee73 = t467;
    *(uint8_t*)0x7fff001fee72 = t468;
    *(uint8_t*)0x7fff001fee71 = t469;
    *(uint64_t*)0x7fff001fee70 = v6248;

    // 0x142b32b06: test r13d, 0x1fffc1
    *(bytes<0>*)<sym> = 0x1fffc1;

    // 0x142b32b5f: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v6924;

    // 0x142b32bcc: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x2e;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0x1c;
    *(uint8_t*)0x7fff001fee04 = 0x84;
    *(uint8_t*)0x7fff001fee03 = 0xab;
    *(uint8_t*)0x7fff001fee02 = 0x17;
    *(uint8_t*)0x7fff001fee01 = 0x94;
    *(uint64_t*)0x7fff001fee00 = v7007;

    // 0x142b32bdd: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t477;
    *(uint8_t*)0x7fff001fedce = t478;
    *(uint8_t*)0x7fff001fedcd = t479;
    *(uint8_t*)0x7fff001fedcc = t480;
    *(uint8_t*)0x7fff001fedcb = t481;
    *(uint8_t*)0x7fff001fedca = t482;
    *(uint8_t*)0x7fff001fedc9 = t483;
    *(uint64_t*)0x7fff001fedc8 = v7038;

    // 0x142b32c0b: movzx r11d, bl
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x142b32c0f: and r11d, 1
    *(bytes<0>*)<sym> = t486;

    // 0x142b32cd5: mov qword ptr [rax + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v7324;

    // 0x142b32d0d: mov qword ptr [rax + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t494;
    *(uint8_t*)0x7fff001fef46 = t495;
    *(uint8_t*)0x7fff001fef45 = t496;
    *(uint8_t*)0x7fff001fef44 = t497;
    *(uint8_t*)0x7fff001fef43 = t498;
    *(uint8_t*)0x7fff001fef42 = t499;
    *(uint8_t*)0x7fff001fef41 = t500;
    *(uint64_t*)0x7fff001fef40 = v7379;

    // 0x142b32d26: mov qword ptr [rax + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t501;
    *(uint8_t*)0x7fff001fef66 = t502;
    *(uint8_t*)0x7fff001fef65 = t503;
    *(uint8_t*)0x7fff001fef64 = t504;
    *(uint8_t*)0x7fff001fef63 = t505;
    *(uint8_t*)0x7fff001fef62 = t506;
    *(uint8_t*)0x7fff001fef61 = t507;
    *(uint64_t*)0x7fff001fef60 = v7410;

    // 0x142b32d5e: mov qword ptr [rax + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
    *(uint64_t*)0x7fff001fefb0 = v7495;

    // 0x142b32d7f: mov qword ptr [rax + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t515;
    *(uint8_t*)0x7fff001fefde = t516;
    *(uint8_t*)0x7fff001fefdd = t517;
    *(uint8_t*)0x7fff001fefdc = t518;
    *(uint8_t*)0x7fff001fefdb = t519;
    *(uint8_t*)0x7fff001fefda = t520;
    *(uint8_t*)0x7fff001fefd9 = t521;
    *(uint64_t*)0x7fff001fefd8 = v7540;

    // 0x1403d6f97: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d6f9c;

    // 0x1403d6fa4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x1403d6fa8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t522;
    *(uint8_t*)0x7fff001feff6 = t523;
    *(uint8_t*)0x7fff001feff5 = t524;
    *(uint8_t*)0x7fff001feff4 = t525;
    *(uint8_t*)0x7fff001feff3 = t526;
    *(uint8_t*)0x7fff001feff2 = t527;
    *(uint8_t*)0x7fff001feff1 = t528;
    *(uint64_t*)0x7fff001feff0 = v7695;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t529;
    *(uint8_t*)0x7fff001fefee = t530;
    *(uint8_t*)0x7fff001fefed = t531;
    *(uint8_t*)0x7fff001fefec = t532;
    *(uint8_t*)0x7fff001fefeb = t533;
    *(uint8_t*)0x7fff001fefea = t534;
    *(uint8_t*)0x7fff001fefe9 = t535;
    *(uint64_t*)0x7fff001fefe8 = v7703;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t536;
    *(uint8_t*)0x7fff001fefe6 = t537;
    *(uint8_t*)0x7fff001fefe5 = t538;
    *(uint8_t*)0x7fff001fefe4 = t539;
    *(uint8_t*)0x7fff001fefe3 = t540;
    *(uint8_t*)0x7fff001fefe2 = t541;
    *(uint8_t*)0x7fff001fefe1 = t542;
    *(uint64_t*)0x7fff001fefe0 = v7735;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t543;
    *(uint8_t*)0x7fff001fefde = t544;
    *(uint8_t*)0x7fff001fefdd = t545;
    *(uint8_t*)0x7fff001fefdc = t546;
    *(uint8_t*)0x7fff001fefdb = t547;
    *(uint8_t*)0x7fff001fefda = t548;
    *(uint8_t*)0x7fff001fefd9 = t549;
    *(uint64_t*)0x7fff001fefd8 = v7733;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;
```
