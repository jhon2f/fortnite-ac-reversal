# Devirtualized pseudocode — chain bdll_1803f6740

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f6740` |
| seed | `0x379df9729f070f49` |
| insns_emulated | `3369` |
| expected_insns | `619` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b4d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 655 |
| raw mem_writes | 6305 |
| stmts after lifting | 1810 |
| constant-only writes before fold | 933 |
| constant-only writes after fold  | 933 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 468 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b4f
```

## CSE common sub-expressions

```
    t1 = (v2884 - v2807)
    t2 = (v2886 - v2831)
    t3 = (v2902 + v2894)
    t4 = (v2831 + v2807)
    t5 = (v2945 ^ v2943)
    t6 = (v2947 * v2943)
    t7 = (v2958 >> 0x3c)
    t8 = (v2967 >> 0x20)
    t9 = (v2969 >> (zext<64>(extract<7:0>(v2960)) & 0x3f))
   t10 = (v2976 ^ v2954)
   t11 = (v3002 * v2943)
   t12 = (v3015 ^ v3013)
   t13 = (v3017 * v3013)
   t14 = (v3028 >> 0x3c)
   t15 = (v3037 >> 0x20)
   t16 = (v3039 >> (zext<64>(extract<7:0>(v3030)) & 0x3f))
   t17 = (v3046 ^ v3024)
   t18 = (v3053 * v3013)
   t19 = (v3060 ^ v3009)
   t20 = (v3071 ^ v3064)
   t21 = (v3082 ^ v3080)
   t22 = (v3086 * v3080)
   t23 = (v3097 >> 0x3c)
   t24 = (v3106 >> 0x20)
   t25 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t26 = (v3115 ^ v3093)
   t27 = (v3122 * v3080)
   t28 = (v3129 ^ v3009)
   t29 = (v3140 ^ v3133)
   t30 = (v3142 | v3073)
   t31 = concat(0x0, ((v3161 == 1) ? 0x1 : 0x0))
   t32 = (v3167 ^ v3165)
   t33 = (v3180 * v3165)
   t34 = (v3191 >> 0x3c)
   t35 = (v3200 >> 0x20)
   t36 = (v3202 >> (zext<64>(extract<7:0>(v3193)) & 0x3f))
   t37 = (v3209 ^ v3187)
   t38 = (v3216 * v3165)
   t39 = (v3223 ^ v3009)
   t40 = concat(0x0, ((v3249 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3253)
   t42 = (v3313 ^ v3311)
   t43 = (v3315 * v3311)
   t44 = (v3326 >> 0x3c)
   t45 = (v3335 >> 0x20)
   t46 = (v3337 >> (zext<64>(extract<7:0>(v3328)) & 0x3f))
   t47 = (v3344 ^ v3322)
   t48 = (v3372 * v3311)
   t49 = (v3379 ^ v3009)
   t50 = (v3392 + v3385)
   t51 = (v3587 * v3254)
   t52 = (v3600 + v2234)
   t53 = (v3394 * v3254)
   t54 = (v3647 - v3623)
   t55 = (v3837 - v3829)
   t56 = (v3847 + v3839)
   t57 = (v4099 - v3890)
   t58 = (v4413 - v3890)
   t59 = (v4455 + v4447)
   t60 = (v4496 ^ v4494)
   t61 = (v4498 * v4494)
   t62 = (v4509 >> 0x3c)
   t63 = (v4529 >> 0x20)
   t64 = (v4531 >> (zext<64>(extract<7:0>(v4511)) & 0x3f))
   t65 = (v4538 ^ v4505)
   t66 = (v4562 * v4494)
   t67 = (v4575 ^ v4573)
   t68 = (v4577 * v4573)
   t69 = (v4588 >> 0x3c)
   t70 = (v4597 >> 0x20)
   t71 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t72 = (v4606 ^ v4584)
   t73 = (v4613 * v4573)
   t74 = (v4620 ^ v4569)
   t75 = (v4633 ^ v4631)
   t76 = (v4635 * v4631)
   t77 = (v4646 >> 0x3c)
   t78 = (v4655 >> 0x20)
   t79 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t80 = (v4671 ^ v4624)
   t81 = (v4664 ^ v4642)
   t82 = (v4680 * v4631)
   t83 = (v4687 ^ v4569)
   t84 = (v4698 ^ v4691)
   t85 = (v4728 - v4720)
   t86 = (v4700 | v4673)
   t87 = concat(extract<63:8>(v4755), ((v4760 == 1) ? 0x1 : 0x0))
   t88 = (v4766 ^ v4764)
   t89 = (v4768 * v4764)
   t90 = (v4779 >> 0x3c)
   t91 = (v4788 >> 0x20)
   t92 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
   t93 = (v4797 ^ v4775)
   t94 = (v4804 * v4764)
   t95 = concat(extract<63:8>(v4755), 0x0)
   t96 = (v4811 ^ v4569)
   t97 = concat(0x0, ((v4844 == 1) ? 0x1 : 0x0))
   t98 = (v4288 ^ v4981)
   t99 = (v4983 * v4981)
  t100 = (v4994 >> 0x3c)
  t101 = (v5003 >> 0x20)
  t102 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
  t103 = (v5019 * v5021)
  t104 = (v5027 + v5023)
  t105 = (v5051 + v5043)
  t106 = (v5012 ^ v4990)
  t107 = (v5076 * v4981)
  t108 = (v5083 ^ v4569)
  t109 = (v5087 - v3890)
  t110 = (v5126 + v5118)
  t111 = (v4720 + v4197)
  t112 = (v5152 + v5144)
  t113 = (v5178 - v5176)
  t114 = (v5217 * v5219)
  t115 = (v5235 * v5021)
  t116 = (v5180 * v5264)
  t117 = (v5271 + v5176)
  t118 = (v5307 - v5237)
  t119 = (v5227 - v5237)
  t120 = (v5392 - v5394)
  t121 = (v5396 * v5264)
  t122 = (v5404 + v5394)
  t123 = (v5429 - v5427)
  t124 = (v5466 - v5464)
  t125 = (v5468 * v5264)
  t126 = (v5476 + v5464)
  t127 = (v5621 + v5613)
  t128 = (v5643 + v5635)
  t129 = (v5665 + v5657)
  t130 = (v5719 + v5711)
  t131 = (v5721 + v5168)
  t132 = (v5957 * v5955)
  t133 = (v5963 >> 0x20)
  t134 = (v5972 >> 0x3c)
  t135 = (v5965 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
  t136 = (v5959 ^ v5981)
  t137 = (v6019 * v5955)
  t138 = (v6026 ^ v5793)
  t139 = (v6081 * v6030)
  t140 = (v6087 ^ v6083)
  t141 = zext<?>(v6109)
  t142 = (v6119 * v6030)
  t143 = (v6125 ^ v6121)
  t144 = (((~(v6174) & ~(v6178)) == 1) ? v6127 : v6170)
  t145 = (v6182 * v6030)
  t146 = (v6188 ^ v5793)
  t147 = (v6201 ^ v6184)
  t148 = (v6215 * v6030)
  t149 = (v6221 - v6217)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2049)
  t179 = extract<55:48>(v2049)
  t180 = extract<47:40>(v2049)
  t181 = extract<39:32>(v2049)
  t182 = extract<31:24>(v2049)
  t183 = extract<23:16>(v2049)
  t184 = extract<15:8>(v2049)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2247)
  t207 = extract<55:48>(v2247)
  t208 = extract<47:40>(v2247)
  t209 = extract<39:32>(v2247)
  t210 = extract<31:24>(v2247)
  t211 = extract<23:16>(v2247)
  t212 = extract<15:8>(v2247)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2057)
  t228 = extract<55:48>(v2057)
  t229 = extract<47:40>(v2057)
  t230 = extract<39:32>(v2057)
  t231 = extract<31:24>(v2057)
  t232 = extract<23:16>(v2057)
  t233 = extract<15:8>(v2057)
  t234 = extract<63:56>(v2807)
  t235 = extract<55:48>(v2807)
  t236 = extract<47:40>(v2807)
  t237 = extract<39:32>(v2807)
  t238 = extract<31:24>(v2807)
  t239 = extract<23:16>(v2807)
  t240 = extract<15:8>(v2807)
  t241 = extract<63:56>(v2983)
  t242 = extract<55:48>(v2983)
  t243 = extract<47:40>(v2983)
  t244 = extract<39:32>(v2983)
  t245 = extract<31:24>(v2983)
  t246 = extract<23:16>(v2983)
  t247 = extract<15:8>(v2983)
  t248 = extract<63:56>(v3084)
  t249 = extract<55:48>(v3084)
  t250 = extract<47:40>(v3084)
  t251 = extract<39:32>(v3084)
  t252 = extract<31:24>(v3084)
  t253 = extract<23:16>(v3084)
  t254 = extract<15:8>(v3084)
  t255 = (v3227 - v3234)
  t256 = (extract<31:0>(v3251) & extract<31:0>(v3163))
  t257 = extract<63:56>(v3254)
  t258 = extract<55:48>(v3254)
  t259 = extract<47:40>(v3254)
  t260 = extract<39:32>(v3254)
  t261 = extract<31:24>(v3253)
  t262 = extract<23:16>(v3253)
  t263 = extract<15:8>(v3253)
  t264 = extract<63:56>(v3604)
  t265 = extract<55:48>(v3604)
  t266 = extract<47:40>(v3604)
  t267 = extract<39:32>(v3604)
  t268 = extract<31:24>(v3604)
  t269 = extract<23:16>(v3604)
  t270 = extract<15:8>(v3604)
  t271 = extract<63:56>(v4210)
  t272 = extract<55:48>(v4210)
  t273 = extract<47:40>(v4210)
  t274 = extract<39:32>(v4210)
  t275 = extract<31:24>(v4210)
  t276 = extract<23:16>(v4210)
  t277 = extract<15:8>(v4210)
  t278 = extract<63:56>(v4223)
  t279 = extract<55:48>(v4223)
  t280 = extract<47:40>(v4223)
  t281 = extract<39:32>(v4223)
  t282 = extract<31:24>(v4223)
  t283 = extract<23:16>(v4223)
  t284 = extract<15:8>(v4223)
  t285 = extract<63:56>(v4236)
  t286 = extract<55:48>(v4236)
  t287 = extract<47:40>(v4236)
  t288 = extract<39:32>(v4236)
  t289 = extract<31:24>(v4236)
  t290 = extract<23:16>(v4236)
  t291 = extract<15:8>(v4236)
  t292 = extract<63:56>(v4249)
  t293 = extract<55:48>(v4249)
  t294 = extract<47:40>(v4249)
  t295 = extract<39:32>(v4249)
  t296 = extract<31:24>(v4249)
  t297 = extract<23:16>(v4249)
  t298 = extract<15:8>(v4249)
  t299 = extract<63:56>(v4262)
  t300 = extract<55:48>(v4262)
  t301 = extract<47:40>(v4262)
  t302 = extract<39:32>(v4262)
  t303 = extract<31:24>(v4262)
  t304 = extract<23:16>(v4262)
  t305 = extract<15:8>(v4262)
  t306 = extract<63:56>(v4275)
  t307 = extract<55:48>(v4275)
  t308 = extract<47:40>(v4275)
  t309 = extract<39:32>(v4275)
  t310 = extract<31:24>(v4275)
  t311 = extract<23:16>(v4275)
  t312 = extract<15:8>(v4275)
  t313 = extract<63:56>(v3890)
  t314 = extract<55:48>(v3890)
  t315 = extract<47:40>(v3890)
  t316 = extract<39:32>(v3890)
  t317 = extract<31:24>(v3890)
  t318 = extract<23:16>(v3890)
  t319 = extract<15:8>(v3890)
  t320 = (v4822 - v4829)
  t321 = extract<63:56>(v4966)
  t322 = extract<55:48>(v4966)
  t323 = extract<47:40>(v4966)
  t324 = extract<39:32>(v4966)
  t325 = extract<31:24>(v4966)
  t326 = extract<23:16>(v4966)
  t327 = extract<15:8>(v4966)
  t328 = extract<63:56>(v5168)
  t329 = extract<55:48>(v5168)
  t330 = extract<47:40>(v5168)
  t331 = extract<39:32>(v5168)
  t332 = extract<31:24>(v5168)
  t333 = extract<23:16>(v5168)
  t334 = extract<15:8>(v5168)
  t335 = extract<63:56>(v5275)
  t336 = extract<55:48>(v5275)
  t337 = extract<47:40>(v5275)
  t338 = extract<39:32>(v5275)
  t339 = extract<31:24>(v5275)
  t340 = extract<23:16>(v5275)
  t341 = extract<15:8>(v5275)
  t342 = extract<63:56>(v5371)
  t343 = extract<55:48>(v5371)
  t344 = extract<47:40>(v5371)
  t345 = extract<39:32>(v5371)
  t346 = extract<31:24>(v5371)
  t347 = extract<23:16>(v5371)
  t348 = extract<15:8>(v5371)
  t349 = extract<63:56>(v5408)
  t350 = extract<55:48>(v5408)
  t351 = extract<47:40>(v5408)
  t352 = extract<39:32>(v5408)
  t353 = extract<31:24>(v5408)
  t354 = extract<23:16>(v5408)
  t355 = extract<15:8>(v5408)
  t356 = extract<63:56>(v5445)
  t357 = extract<55:48>(v5445)
  t358 = extract<47:40>(v5445)
  t359 = extract<39:32>(v5445)
  t360 = extract<31:24>(v5445)
  t361 = extract<23:16>(v5445)
  t362 = extract<15:8>(v5445)
  t363 = extract<63:56>(v5480)
  t364 = extract<55:48>(v5480)
  t365 = extract<47:40>(v5480)
  t366 = extract<39:32>(v5480)
  t367 = extract<31:24>(v5480)
  t368 = extract<23:16>(v5480)
  t369 = extract<15:8>(v5480)
  t370 = extract<63:56>(v5499)
  t371 = extract<55:48>(v5499)
  t372 = extract<47:40>(v5499)
  t373 = extract<39:32>(v5499)
  t374 = extract<31:24>(v5499)
  t375 = extract<23:16>(v5499)
  t376 = extract<15:8>(v5499)
  t377 = extract<63:56>(v5787)
  t378 = extract<55:48>(v5787)
  t379 = extract<47:40>(v5787)
  t380 = extract<39:32>(v5787)
  t381 = extract<31:24>(v5787)
  t382 = extract<23:16>(v5787)
  t383 = extract<15:8>(v5787)
  t384 = extract<63:56>(v5791)
  t385 = extract<55:48>(v5791)
  t386 = extract<47:40>(v5791)
  t387 = extract<39:32>(v5791)
  t388 = extract<31:24>(v5791)
  t389 = extract<23:16>(v5791)
  t390 = extract<15:8>(v5791)
  t391 = extract<63:56>(v5811)
  t392 = extract<55:48>(v5811)
  t393 = extract<47:40>(v5811)
  t394 = extract<39:32>(v5811)
  t395 = extract<31:24>(v5811)
  t396 = extract<23:16>(v5811)
  t397 = extract<15:8>(v5811)
  t398 = extract<63:56>(v5807)
  t399 = extract<55:48>(v5807)
  t400 = extract<47:40>(v5807)
  t401 = extract<39:32>(v5807)
  t402 = extract<31:24>(v5807)
  t403 = extract<23:16>(v5807)
  t404 = extract<15:8>(v5807)
  t405 = extract<63:56>(v5765)
  t406 = extract<55:48>(v5765)
  t407 = extract<47:40>(v5765)
  t408 = extract<39:32>(v5765)
  t409 = extract<31:24>(v5765)
  t410 = extract<23:16>(v5765)
  t411 = extract<15:8>(v5765)
  t412 = extract<63:56>(v5821)
  t413 = extract<55:48>(v5821)
  t414 = extract<47:40>(v5821)
  t415 = extract<39:32>(v5821)
  t416 = extract<31:24>(v5821)
  t417 = extract<23:16>(v5821)
  t418 = extract<15:8>(v5821)
  t419 = extract<63:56>(v5799)
  t420 = extract<55:48>(v5799)
  t421 = extract<47:40>(v5799)
  t422 = extract<39:32>(v5799)
  t423 = extract<31:24>(v5799)
  t424 = extract<23:16>(v5799)
  t425 = extract<15:8>(v5799)
  t426 = extract<63:56>(v5947)
  t427 = extract<55:48>(v5947)
  t428 = extract<47:40>(v5947)
  t429 = extract<39:32>(v5947)
  t430 = extract<31:24>(v5947)
  t431 = extract<23:16>(v5947)
  t432 = extract<15:8>(v5947)
  t433 = extract<63:56>(v5949)
  t434 = extract<55:48>(v5949)
  t435 = extract<47:40>(v5949)
  t436 = extract<39:32>(v5949)
  t437 = extract<31:24>(v5949)
  t438 = extract<23:16>(v5949)
  t439 = extract<15:8>(v5949)
  t440 = extract<31:0>(v6089)
  t441 = -(v6136)
  t442 = extract<63:56>(v5793)
  t443 = extract<55:48>(v5793)
  t444 = extract<47:40>(v5793)
  t445 = extract<39:32>(v5793)
  t446 = extract<31:24>(v5793)
  t447 = extract<23:16>(v5793)
  t448 = extract<15:8>(v5793)
  t449 = extract<7:0>(v6217)
  t450 = (0x2 * extract<7:0>(v6217))
  t451 = (0x3 * extract<7:0>(v6217))
  t452 = (0x4 * extract<7:0>(v6217))
  t453 = (0x5 * extract<7:0>(v6217))
  t454 = (0x6 * extract<7:0>(v6217))
  t455 = (0x7 * extract<7:0>(v6217))
  t456 = (0x8 * extract<7:0>(v6217))
  t457 = (0x9 * extract<7:0>(v6217))
  t458 = (0xa * extract<7:0>(v6217))
  t459 = (0xb * extract<7:0>(v6217))
  t460 = (0xc * extract<7:0>(v6217))
  t461 = (0xd * extract<7:0>(v6217))
  t462 = (0xe * extract<7:0>(v6217))
  t463 = (0xf * extract<7:0>(v6217))
  t464 = (0x10 * extract<7:0>(v6217))
  t465 = (0x11 * extract<7:0>(v6217))
  t466 = (0x12 * extract<7:0>(v6217))
  t467 = (0x13 * extract<7:0>(v6217))
  t468 = (0x14 * extract<7:0>(v6217))
  t469 = (0x15 * extract<7:0>(v6217))
  t470 = (0x16 * extract<7:0>(v6217))
  t471 = (0x17 * extract<7:0>(v6217))
  t472 = (0x18 * extract<7:0>(v6217))
  t473 = (0x19 * extract<7:0>(v6217))
  t474 = (0x1a * extract<7:0>(v6217))
  t475 = (0x1b * extract<7:0>(v6217))
  t476 = (0x1c * extract<7:0>(v6217))
  t477 = (0x1d * extract<7:0>(v6217))
  t478 = (0x1e * extract<7:0>(v6217))
  t479 = (0x1f * extract<7:0>(v6217))
  t480 = (0x20 * extract<7:0>(v6217))
  t481 = (0x21 * extract<7:0>(v6217))
  t482 = (0x22 * extract<7:0>(v6217))
  t483 = (0x23 * extract<7:0>(v6217))
  t484 = (0x24 * extract<7:0>(v6217))
  t485 = (0x25 * extract<7:0>(v6217))
  t486 = (0x26 * extract<7:0>(v6217))
  t487 = (0x27 * extract<7:0>(v6217))
  t488 = (0x28 * extract<7:0>(v6217))
  t489 = (0x29 * extract<7:0>(v6217))
  t490 = (0x2a * extract<7:0>(v6217))
  t491 = (0x2b * extract<7:0>(v6217))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18109d1be: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e230f6: mov rbp, rsp
    rbp = v2783;

    // 0x180e23100: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x180e23105: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180e23114: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x180e23129: mov rsi, rax
    rsi = v2824;

    // 0x180e2315d: mov rcx, rdi
    rcx = v2882;

    // 0x180e23160: sub rcx, rdx
    rcx = t1;

    // 0x180e23163: sub rcx, rsi
    rcx = t2;

    // 0x180e23170: add r8, rcx
    r8 = t3;

    // 0x180e23177: add rsi, rdx
    rsi = t4;

    // 0x180e2317a: mov rax, rsi
    rax = v2916;

    // 0x180e2319c: mov r11, rbx
    r11 = v2805;

    // 0x180e2319f: xor r11, r9
    r11 = t5;

    // 0x180e231a2: imul r11, r9
    r11 = t6;

    // 0x180e231a6: mov rcx, r11
    rcx = v2954;

    // 0x180e231a9: shr rcx, 0x3c
    rcx = t7;

    // 0x180e231ad: mov rsi, r11
    rsi = v2954;

    // 0x180e231b0: shr rsi, 0x20
    rsi = t8;

    // 0x180e231b4: shr rsi, cl
    rsi = t9;

    // 0x180e231b7: add rax, r8
    rax = v2924;

    // 0x180e231be: xor rsi, r11
    rsi = t10;

    // 0x180e231c1: imul rsi, r9
    rsi = t11;

    // 0x180e231cf: mov r9, rbx
    r9 = v2805;

    // 0x180e231d2: xor r9, r8
    r9 = t12;

    // 0x180e231d5: imul r9, r8
    r9 = t13;

    // 0x180e231d9: mov rcx, r9
    rcx = v3024;

    // 0x180e231dc: shr rcx, 0x3c
    rcx = t14;

    // 0x180e231e0: mov r11, r9
    r11 = v3024;

    // 0x180e231e3: shr r11, 0x20
    r11 = t15;

    // 0x180e231e7: shr r11, cl
    r11 = t16;

    // 0x180e231ea: xor r11, r9
    r11 = t17;

    // 0x180e231ed: imul r11, r8
    r11 = t18;

    // 0x180e231f1: xor r11, rsi
    r11 = t19;

    // 0x180e231fe: xor r8, r11
    r8 = t20;

    // 0x180e2320b: mov r11, rbx
    r11 = v2805;

    // 0x180e2320e: mov r14, rbx
    r14 = v2805;

    // 0x180e23211: xor r11, r9
    r11 = t21;

    // 0x180e23214: imul r11, r9
    r11 = t22;

    // 0x180e23218: mov rcx, r11
    rcx = v3093;

    // 0x180e2321b: shr rcx, 0x3c
    rcx = t23;

    // 0x180e2321f: mov rbx, r11
    rbx = v3093;

    // 0x180e23222: shr rbx, 0x20
    rbx = t24;

    // 0x180e23226: shr rbx, cl
    rbx = t25;

    // 0x180e23229: xor rbx, r11
    rbx = t26;

    // 0x180e2322c: imul rbx, r9
    rbx = t27;

    // 0x180e23230: xor rbx, rsi
    rbx = t28;

    // 0x180e2323d: xor rcx, rbx
    rcx = t29;

    // 0x180e23242: or rcx, r8
    rcx = t30;

    // 0x180e23245: sete bl
    rbx = t31;

    // 0x180e23252: mov r9, r14
    r9 = v3084;

    // 0x180e2325c: xor r9, r8
    r9 = t32;

    // 0x180e2325f: imul r9, r8
    r9 = t33;

    // 0x180e23263: mov rcx, r9
    rcx = v3187;

    // 0x180e23266: shr rcx, 0x3c
    rcx = t34;

    // 0x180e2326a: mov r11, r9
    r11 = v3187;

    // 0x180e2326d: shr r11, 0x20
    r11 = t35;

    // 0x180e23271: shr r11, cl
    r11 = t36;

    // 0x180e23274: xor r11, r9
    r11 = t37;

    // 0x180e23277: imul r11, r8
    r11 = t38;

    // 0x180e2327b: xor r11, rsi
    r11 = t39;

    // 0x180e2328d: sete al
    rax = t40;

    // 0x180e23290: and eax, ebx
    rax = t41;

    // 0x180e232a6: add rcx, rdx
    rcx = v2935;

    // 0x180e232c4: mov r8, r14
    r8 = v3084;

    // 0x180e232c7: xor r8, rdi
    r8 = t42;

    // 0x180e232ca: imul r8, rdi
    r8 = t43;

    // 0x180e232ce: mov rcx, r8
    rcx = v3322;

    // 0x180e232d1: shr rcx, 0x3c
    rcx = t44;

    // 0x180e232d5: mov r9, r8
    r9 = v3322;

    // 0x180e232d8: shr r9, 0x20
    r9 = t45;

    // 0x180e232dc: shr r9, cl
    r9 = t46;

    // 0x180e232f0: xor r9, r8
    r9 = t47;

    // 0x180e232f3: imul r9, rdi
    r9 = t48;

    // 0x180e232f7: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180e232ff: xor r9, rsi
    r9 = t49;

    // 0x180e2330c: add r8, r9
    r8 = t50;

    // 0x180e23319: mov r9, rdi
    r9 = v3383;

    // 0x180e2331c: xor r9, rsi
    r9 = v3402;

    // 0x180e23323: mov rcx, r9
    rcx = v3413;

    // 0x180e2332a: mov rdx, r9
    rdx = v3413;

    // 0x180e2333e: mov r14, rdi
    r14 = v3383;

    // 0x180e23341: xor r14, r11
    r14 = v3442;

    // 0x180e23348: mov rcx, r14
    rcx = v3453;

    // 0x180e2334f: mov r15, r14
    r15 = v3453;

    // 0x180e23381: mov r11, rdi
    r11 = v3383;

    // 0x180e23384: xor r11, rsi
    r11 = v3520;

    // 0x180e2338b: mov rcx, r11
    rcx = v3531;

    // 0x180e23392: mov r14, r11
    r14 = v3531;

    // 0x180e233c4: imul rsi, rax
    rsi = t51;

    // 0x180e233c8: add rsi, qword ptr [r12 + 0x50]
    rsi = t52;

    // 0x180e233d4: imul r8, rax
    r8 = t53;

    // 0x180e233ef: sub rsi, r8
    rsi = t54;

    // 0x180e23407: mov r14, rdi
    r14 = v3383;

    // 0x180e2340a: xor r14, r11
    r14 = v3670;

    // 0x180e23411: mov rcx, r14
    rcx = v3681;

    // 0x180e23418: mov r15, r14
    r15 = v3681;

    // 0x180e2344a: mov r10, rcx
    r10 = v3751;

    // 0x180e2345b: mov r11, rdi
    r11 = v3383;

    // 0x180e2345e: xor r11, rax
    r11 = v3771;

    // 0x180e23465: mov rcx, r11
    rcx = v3782;

    // 0x180e2346c: mov r9, r11
    r9 = v3782;

    // 0x180e23480: add rsi, r8
    rsi = v3623;

    // 0x180e23483: mov rax, r9
    rax = v3822;

    // 0x180e23486: sub rax, rsi
    rax = t55;

    // 0x180e23493: add rcx, rax
    rcx = t56;

    // 0x180e2349a: mov rdx, rcx
    rdx = v3857;

    // 0x180e234af: add rdx, rsi
    rdx = v3829;

    // 0x180e234b2: mov r10, rdx
    r10 = v3882;

    // 0x180e234bf: mov rsi, rdi
    rsi = v3383;

    // 0x180e234c2: xor rsi, rdx
    rsi = v3892;

    // 0x180e234c9: mov rcx, rsi
    rcx = v3903;

    // 0x180e234d0: mov r11, rsi
    r11 = v3903;

    // 0x180e234e7: mov r14, rdi
    r14 = v3383;

    // 0x180e234ea: xor r14, r8
    r14 = v3939;

    // 0x180e234f1: mov rcx, r14
    rcx = v3950;

    // 0x180e234f8: mov rsi, r14
    rsi = v3950;

    // 0x180e2351a: mov r8, rdi
    r8 = v3383;

    // 0x180e2351d: xor r8, rdx
    r8 = v4001;

    // 0x180e23524: mov rcx, r8
    rcx = v4012;

    // 0x180e2352b: mov r14, r8
    r14 = v4012;

    // 0x180e23570: sub rbx, r10
    rbx = t57;

    // 0x180e23587: mov r8, rdi
    r8 = v3383;

    // 0x180e2358a: xor r8, rsi
    r8 = v4122;

    // 0x180e23591: mov rcx, r8
    rcx = v4133;

    // 0x180e23598: mov r14, r8
    r14 = v4133;

    // 0x180e235bb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180e235c3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180e235cc: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e235d5: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180e235e4: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180e235f3: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180e23602: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180e23611: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x180e23619: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180e23632: mov rdx, qword ptr [rbp - 8]
    rdx = v2983;

    // 0x180e2364b: mov rdx, rcx
    rdx = v4326;

    // 0x180e2365c: xor rdi, rax
    rdi = v4346;

    // 0x180e23663: mov rcx, rdi
    rcx = v4355;

    // 0x180e2366a: mov rsi, rdi
    rsi = v4355;

    // 0x180e23682: mov rax, rsi
    rax = v4395;

    // 0x180e23689: sub rax, r10
    rax = t58;

    // 0x180e2368c: mov rsi, rbx
    rsi = v4109;

    // 0x180e23693: sub rax, rbx
    rax = v4426;

    // 0x180e236a0: add rcx, rax
    rcx = t59;

    // 0x180e236a7: mov r14, rcx
    r14 = v4465;

    // 0x180e236c8: mov rdi, r15
    rdi = v4288;

    // 0x180e236cb: xor rdi, rdx
    rdi = t60;

    // 0x180e236ce: imul rdi, rdx
    rdi = t61;

    // 0x180e236d2: mov rcx, rdi
    rcx = v4505;

    // 0x180e236d5: shr rcx, 0x3c
    rcx = t62;

    // 0x180e236dd: mov rbx, rdi
    rbx = v4505;

    // 0x180e236e0: shr rbx, 0x20
    rbx = t63;

    // 0x180e236e4: shr rbx, cl
    rbx = t64;

    // 0x180e236f1: mov r8, qword ptr [rbp - 0x18]
    r8 = v3283;

    // 0x180e236f5: mov r11, qword ptr [rbp - 0x10]
    r11 = v3353;

    // 0x180e236fd: xor rbx, rdi
    rbx = t65;

    // 0x180e23700: imul rbx, rdx
    rbx = t66;

    // 0x180e2370e: mov r8, r15
    r8 = v4288;

    // 0x180e23711: xor r8, rdi
    r8 = t67;

    // 0x180e23714: imul r8, rdi
    r8 = t68;

    // 0x180e23718: mov rcx, r8
    rcx = v4584;

    // 0x180e2371b: shr rcx, 0x3c
    rcx = t69;

    // 0x180e2371f: mov rdx, r8
    rdx = v4584;

    // 0x180e23722: shr rdx, 0x20
    rdx = t70;

    // 0x180e23726: shr rdx, cl
    rdx = t71;

    // 0x180e23729: xor rdx, r8
    rdx = t72;

    // 0x180e2372c: imul rdx, rdi
    rdx = t73;

    // 0x180e23730: xor rdx, rbx
    rdx = t74;

    // 0x180e2373d: mov r8, r15
    r8 = v4288;

    // 0x180e23740: xor r8, rdi
    r8 = t75;

    // 0x180e23743: imul r8, rdi
    r8 = t76;

    // 0x180e23747: mov rcx, r8
    rcx = v4642;

    // 0x180e2374a: shr rcx, 0x3c
    rcx = t77;

    // 0x180e2374e: mov r11, r8
    r11 = v4642;

    // 0x180e23751: shr r11, 0x20
    r11 = t78;

    // 0x180e23755: shr r11, cl
    r11 = t79;

    // 0x180e23762: xor rcx, rdx
    rcx = t80;

    // 0x180e23765: xor r11, r8
    r11 = t81;

    // 0x180e23768: imul r11, rdi
    r11 = t82;

    // 0x180e2376c: xor r11, rbx
    r11 = t83;

    // 0x180e23779: xor rdx, r11
    rdx = t84;

    // 0x180e2378a: add r8, r10
    r8 = v3890;

    // 0x180e23797: sub r11, r8
    r11 = t85;

    // 0x180e2379e: mov r13, rdi
    r13 = v4716;

    // 0x180e237a5: or rdx, rcx
    rdx = t86;

    // 0x180e237a8: sete dl
    rdx = t87;

    // 0x180e237b5: mov r10, r15
    r10 = v4288;

    // 0x180e237b8: xor r10, rdi
    r10 = t88;

    // 0x180e237bb: imul r10, rdi
    r10 = t89;

    // 0x180e237bf: mov rcx, r10
    rcx = v4775;

    // 0x180e237c2: shr rcx, 0x3c
    rcx = t90;

    // 0x180e237c6: mov r14, r10
    r14 = v4775;

    // 0x180e237c9: shr r14, 0x20
    r14 = t91;

    // 0x180e237cd: shr r14, cl
    r14 = t92;

    // 0x180e237d0: xor r14, r10
    r14 = t93;

    // 0x180e237d3: imul r14, rdi
    r14 = t94;

    // 0x180e237d7: and dl, al
    rdx = t95;

    // 0x180e237d9: xor r14, rbx
    r14 = t96;

    // 0x180e237eb: sete sil
    rsi = t97;

    // 0x180e237fe: or rax, qword ptr [rbp - 0x30]
    rax = v2850;

    // 0x180e23802: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3751;

    // 0x180e23806: mov rcx, rdx
    rcx = v4875;

    // 0x180e23809: or rcx, qword ptr [rbp - 8]
    rcx = v4326;

    // 0x180e23811: or rax, qword ptr [rbp - 0x38]
    rax = v4868;

    // 0x180e23815: or rax, r13
    rax = v4897;

    // 0x180e23818: or rax, rsi
    rax = v4904;

    // 0x180e2381b: or rax, rcx
    rax = v4911;

    // 0x180e23828: imul rcx, rax
    rcx = v4925;

    // 0x180e2384e: imul rax, r15
    rax = v4288;

    // 0x180e23860: xor r15, r14
    r15 = t98;

    // 0x180e23863: imul r15, r14
    r15 = t99;

    // 0x180e23867: mov rcx, r15
    rcx = v4990;

    // 0x180e2386a: shr rcx, 0x3c
    rcx = t100;

    // 0x180e2386e: mov rax, r15
    rax = v4990;

    // 0x180e23871: shr rax, 0x20
    rax = t101;

    // 0x180e23875: shr rax, cl
    rax = t102;

    // 0x180e23882: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3254;

    // 0x180e23889: imul r9, rcx
    r9 = t103;

    // 0x180e23897: add rdi, r9
    rdi = t104;

    // 0x180e2389a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3629;

    // 0x180e238a5: sub r9, rdi
    r9 = v5023;

    // 0x180e238b2: add r13, r9
    r13 = t105;

    // 0x180e238bd: xor rax, r15
    rax = t106;

    // 0x180e238c0: imul rax, r14
    rax = t107;

    // 0x180e238c4: xor rax, rbx
    rax = t108;

    // 0x180e238c7: sub rax, qword ptr [rbp - 0x50]
    rax = t109;

    // 0x180e238cb: sub rax, qword ptr [rbp - 0x58]
    rax = v5094;

    // 0x180e238cf: sub rax, qword ptr [rbp - 0x60]
    rax = v5102;

    // 0x180e238d3: sub rax, r11
    rax = v5110;

    // 0x180e238e0: add r14, rax
    r14 = t110;

    // 0x180e238e3: add r8, qword ptr [rbp - 0x40]
    r8 = t111;

    // 0x180e238e7: add r8, r11
    r8 = v5136;

    // 0x180e238f4: add r13, r8
    r13 = t112;

    // 0x180e238f7: mov r8, rsi
    r8 = v4850;

    // 0x180e238fe: add r13, r14
    r13 = v5154;

    // 0x180e23901: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2807;

    // 0x180e23908: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4210;

    // 0x180e2390c: sub rdx, r11
    rdx = t113;

    // 0x180e2390f: mov rax, rsi
    rax = v4850;

    // 0x180e23912: mov r14, qword ptr [rbp - 0x10]
    r14 = v4716;

    // 0x180e23916: or rax, r14
    rax = v5190;

    // 0x180e2391d: or r14, qword ptr [rbp - 0x38]
    r14 = v4086;

    // 0x180e2392b: mov rax, qword ptr [rbp - 0x78]
    rax = v4223;

    // 0x180e2392f: imul r15, rax
    r15 = t114;

    // 0x180e23933: mov r12, qword ptr [rbp - 0x70]
    r12 = v4307;

    // 0x180e23937: sub rax, r12
    rax = v5219;

    // 0x180e2393a: mov rsi, rax
    rsi = v5227;

    // 0x180e2393d: imul rsi, rcx
    rsi = t115;

    // 0x180e23941: or rcx, r10
    rcx = v5021;

    // 0x180e23944: or rcx, r14
    rcx = v5241;

    // 0x180e23947: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4879;

    // 0x180e2394b: or rcx, rbx
    rcx = v5248;

    // 0x180e2394e: or rcx, r8
    rcx = v5257;

    // 0x180e23951: imul rdx, rcx
    rdx = t116;

    // 0x180e23955: add rdx, r11
    rdx = t117;

    // 0x180e23958: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x180e23963: sub r15, r12
    r15 = v5221;

    // 0x180e23966: sub r15, rsi
    r15 = t118;

    // 0x180e2396d: or r14, r8
    r14 = v5162;

    // 0x180e23970: or r14, rbx
    r14 = v5255;

    // 0x180e23973: lea r10, [rsi + r12]
    r10 = v5237;

    // 0x180e23977: sub rax, rsi
    rax = t119;

    // 0x180e2397a: add r10, r15
    r10 = v5341;

    // 0x180e2397d: sub rax, r15
    rax = v5343;

    // 0x180e23984: add rax, r10
    rax = v5351;

    // 0x180e23987: mov r8, r11
    r8 = v5283;

    // 0x180e2398e: mov rax, qword ptr [rbp - 0x98]
    rax = v4236;

    // 0x180e23995: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4275;

    // 0x180e2399c: sub rax, rdx
    rax = t120;

    // 0x180e2399f: imul rax, rcx
    rax = t121;

    // 0x180e239a3: add rax, rdx
    rax = t122;

    // 0x180e239ad: mov rax, qword ptr [rbp - 0xa0]
    rax = v4249;

    // 0x180e239b4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4290;

    // 0x180e239bb: sub rdx, rax
    rdx = t123;

    // 0x180e239be: mov r11, qword ptr [rbp - 0x20]
    r11 = v5192;

    // 0x180e239c6: add rdx, rax
    rdx = v5427;

    // 0x180e239d0: mov rax, qword ptr [rbp - 0xc8]
    rax = v3084;

    // 0x180e239d7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4262;

    // 0x180e239de: sub rdx, rax
    rdx = t124;

    // 0x180e239e1: imul rdx, rcx
    rdx = t125;

    // 0x180e239e5: add rdx, rax
    rdx = t126;

    // 0x180e239ef: mov rax, qword ptr [rbp - 0x30]
    rax = v4966;

    // 0x180e23a04: mov r10, qword ptr [rbp - 0x48]
    r10 = v4951;

    // 0x180e23a08: sub rax, r10
    rax = v5512;

    // 0x180e23a0b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4086;

    // 0x180e23a13: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4395;

    // 0x180e23a17: sub rcx, r10
    rcx = v5530;

    // 0x180e23a1a: sub rcx, rax
    rcx = v5532;

    // 0x180e23a1d: mov rsi, rcx
    rsi = v5540;

    // 0x180e23a2d: add r10, qword ptr [rbp - 0x40]
    r10 = v4197;

    // 0x180e23a31: add r10, rax
    r10 = v5560;

    // 0x180e23a41: mov rsi, qword ptr [rbp - 8]
    rsi = v4326;

    // 0x180e23a49: add rax, rcx
    rax = v5578;

    // 0x180e23a53: mov r10, qword ptr [rbp - 0x28]
    r10 = v5061;

    // 0x180e23a57: sub r9, r10
    r9 = v5043;

    // 0x180e23a64: add rax, r9
    rax = t127;

    // 0x180e23a6b: sub r9, rax
    r9 = v5613;

    // 0x180e23a78: add rcx, r9
    rcx = t128;

    // 0x180e23a7f: sub r9, rcx
    r9 = v5635;

    // 0x180e23a8c: add rdx, r9
    rdx = t129;

    // 0x180e23a93: add rdi, qword ptr [rbp - 0xc0]
    rdi = v3604;

    // 0x180e23a9a: add rdi, r10
    rdi = v5679;

    // 0x180e23a9d: add rdi, rax
    rdi = v5687;

    // 0x180e23aa0: add rdi, rcx
    rdi = v5695;

    // 0x180e23aa3: add rdi, rdx
    rdi = v5703;

    // 0x180e23ab0: add rax, rdi
    rax = t130;

    // 0x180e23ab3: add rax, r13
    rax = t131;

    // 0x180e23ab6: mov r12, r8
    r12 = v5379;

    // 0x180e23ac0: pop rbp
    rbp = v2057;

    // 0x1803b487c: mov rsp, r12
    rsp = v5737;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5275;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5371;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5408;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5445;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5480;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5499;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v5771;

    // 0x180019c53: mov rbp, rdx
    rbp = v5781;

    // 0x180019c56: mov rsi, rcx
    rsi = v5779;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4549;

    // 0x180019c6b: mov rdi, r9
    rdi = v5793;

    // 0x180019c6e: imul rdi, rdx
    rdi = t132;

    // 0x180019c72: mov r8, rdi
    r8 = v5959;

    // 0x180019c75: shr r8, 0x20
    r8 = t133;

    // 0x180019c79: mov rcx, rdi
    rcx = v5959;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t134;

    // 0x180019c80: shr r8, cl
    r8 = t135;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v5998;

    // 0x180019c97: sub rcx, r12
    rcx = v6000;

    // 0x180019ca3: xor rdi, r8
    rdi = t136;

    // 0x180019ca6: imul rdi, rdx
    rdi = t137;

    // 0x180019caa: xor rdi, r9
    rdi = t138;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v5996;

    // 0x180019cb8: sub rcx, r13
    rcx = v6050;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v5953;

    // 0x180019cc4: sub rax, r13
    rax = v5998;

    // 0x180019cd1: imul rcx, rdi
    rcx = t139;

    // 0x180019cdf: xor r15, rcx
    r15 = t140;

    // 0x180019ce7: mov rbp, rax
    rbp = v6073;

    // 0x180019cea: mov ecx, r15d
    rcx = t141;

    // 0x180019cfa: imul rcx, rdi
    rcx = t142;

    // 0x180019d08: xor rdx, rcx
    rdx = t143;

    // 0x180019d0b: mov rcx, rdx
    rcx = v6127;

    // 0x180019d0e: xor rcx, rbp
    rcx = v6134;

    // 0x180019d11: add rbp, rax
    rbp = v6073;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v6071;

    // 0x180019d23: cmova rbp, rdx
    rbp = t144;

    // 0x180019d31: imul rax, rdi
    rax = t145;

    // 0x180019d44: xor rcx, r9
    rcx = t146;

    // 0x180019d47: xor rcx, rax
    rcx = t147;

    // 0x180019d54: imul rax, rdi
    rax = t148;

    // 0x180019d5f: sub r8, rax
    r8 = t149;

    // 0x180019d62: mov rdx, rbp
    rdx = v6180;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee7f = t157;
    *(uint8_t*)0x7fff001fee7e = t158;
    *(uint8_t*)0x7fff001fee7d = t159;
    *(uint8_t*)0x7fff001fee7c = t160;
    *(uint8_t*)0x7fff001fee7b = t161;
    *(uint8_t*)0x7fff001fee7a = t162;
    *(uint8_t*)0x7fff001fee79 = t163;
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
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001feebf = t171;
    *(uint8_t*)0x7fff001feebe = t172;
    *(uint8_t*)0x7fff001feebd = t173;
    *(uint8_t*)0x7fff001feebc = t174;
    *(uint8_t*)0x7fff001feebb = t175;
    *(uint8_t*)0x7fff001feeba = t176;
    *(uint8_t*)0x7fff001feeb9 = t177;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t178;
    *(uint8_t*)0x7fff001feec6 = t179;
    *(uint8_t*)0x7fff001feec5 = t180;
    *(uint8_t*)0x7fff001feec4 = t181;
    *(uint8_t*)0x7fff001feec3 = t182;
    *(uint8_t*)0x7fff001feec2 = t183;
    *(uint8_t*)0x7fff001feec1 = t184;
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
    *(uint8_t*)0x7fff001feee7 = t185;
    *(uint8_t*)0x7fff001feee6 = t186;
    *(uint8_t*)0x7fff001feee5 = t187;
    *(uint8_t*)0x7fff001feee4 = t188;
    *(uint8_t*)0x7fff001feee3 = t189;
    *(uint8_t*)0x7fff001feee2 = t190;
    *(uint8_t*)0x7fff001feee1 = t191;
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
    *(uint8_t*)0x7fff001feeff = t192;
    *(uint8_t*)0x7fff001feefe = t193;
    *(uint8_t*)0x7fff001feefd = t194;
    *(uint8_t*)0x7fff001feefc = t195;
    *(uint8_t*)0x7fff001feefb = t196;
    *(uint8_t*)0x7fff001feefa = t197;
    *(uint8_t*)0x7fff001feef9 = t198;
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
    *(uint8_t*)0x7fff001fef0f = t199;
    *(uint8_t*)0x7fff001fef0e = t200;
    *(uint8_t*)0x7fff001fef0d = t201;
    *(uint8_t*)0x7fff001fef0c = t202;
    *(uint8_t*)0x7fff001fef0b = t203;
    *(uint8_t*)0x7fff001fef0a = t204;
    *(uint8_t*)0x7fff001fef09 = t205;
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
    *(uint8_t*)0x7fff001fef37 = t206;
    *(uint8_t*)0x7fff001fef36 = t207;
    *(uint8_t*)0x7fff001fef35 = t208;
    *(uint8_t*)0x7fff001fef34 = t209;
    *(uint8_t*)0x7fff001fef33 = t210;
    *(uint8_t*)0x7fff001fef32 = t211;
    *(uint8_t*)0x7fff001fef31 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef7f = t220;
    *(uint8_t*)0x7fff001fef7e = t221;
    *(uint8_t*)0x7fff001fef7d = t222;
    *(uint8_t*)0x7fff001fef7c = t223;
    *(uint8_t*)0x7fff001fef7b = t224;
    *(uint8_t*)0x7fff001fef7a = t225;
    *(uint8_t*)0x7fff001fef79 = t226;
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
    *(uint8_t*)0x7fff001fefbf = t227;
    *(uint8_t*)0x7fff001fefbe = t228;
    *(uint8_t*)0x7fff001fefbd = t229;
    *(uint8_t*)0x7fff001fefbc = t230;
    *(uint8_t*)0x7fff001fefbb = t231;
    *(uint8_t*)0x7fff001fefba = t232;
    *(uint8_t*)0x7fff001fefb9 = t233;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f6757: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18109d1cf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18109d1dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18109d1f2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180e230f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t227;
    *(uint8_t*)0x7fff001fee36 = t228;
    *(uint8_t*)0x7fff001fee35 = t229;
    *(uint8_t*)0x7fff001fee34 = t230;
    *(uint8_t*)0x7fff001fee33 = t231;
    *(uint8_t*)0x7fff001fee32 = t232;
    *(uint8_t*)0x7fff001fee31 = t233;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e2310d: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t234;
    *(uint8_t*)0x7fff001fed66 = t235;
    *(uint8_t*)0x7fff001fed65 = t236;
    *(uint8_t*)0x7fff001fed64 = t237;
    *(uint8_t*)0x7fff001fed63 = t238;
    *(uint8_t*)0x7fff001fed62 = t239;
    *(uint8_t*)0x7fff001fed61 = t240;
    *(uint64_t*)0x7fff001fed60 = v2807;

    // 0x180e23138: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf12044a06e6bc6c5;

    // 0x180e2313e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2850;

    // 0x180e2314f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf12044a06e6bc6c6;

    // 0x180e231ba: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t241;
    *(uint8_t*)0x7fff001fee2e = t242;
    *(uint8_t*)0x7fff001fee2d = t243;
    *(uint8_t*)0x7fff001fee2c = t244;
    *(uint8_t*)0x7fff001fee2b = t245;
    *(uint8_t*)0x7fff001fee2a = t246;
    *(uint8_t*)0x7fff001fee29 = t247;
    *(uint64_t*)0x7fff001fee28 = v2983;

    // 0x180e23255: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t248;
    *(uint8_t*)0x7fff001fed6e = t249;
    *(uint8_t*)0x7fff001fed6d = t250;
    *(uint8_t*)0x7fff001fed6c = t251;
    *(uint8_t*)0x7fff001fed6b = t252;
    *(uint8_t*)0x7fff001fed6a = t253;
    *(uint8_t*)0x7fff001fed69 = t254;
    *(uint64_t*)0x7fff001fed68 = v3084;

    // 0x180e2328a: cmp r11, rcx
    *(bytes<0>*)<sym> = t255;

    // 0x180e23290: and eax, ebx
    *(bytes<0>*)<sym> = t256;

    // 0x180e232a9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3283;

    // 0x180e232ec: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3353;

    // 0x180e233bd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t257;
    *(uint8_t*)0x7fff001fed7e = t258;
    *(uint8_t*)0x7fff001fed7d = t259;
    *(uint8_t*)0x7fff001fed7c = t260;
    *(uint8_t*)0x7fff001fed7b = t261;
    *(uint8_t*)0x7fff001fed7a = t262;
    *(uint8_t*)0x7fff001fed79 = t263;
    *(uint64_t*)0x7fff001fed78 = v3254;

    // 0x180e233cd: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t264;
    *(uint8_t*)0x7fff001fed76 = t265;
    *(uint8_t*)0x7fff001fed75 = t266;
    *(uint8_t*)0x7fff001fed74 = t267;
    *(uint8_t*)0x7fff001fed73 = t268;
    *(uint8_t*)0x7fff001fed72 = t269;
    *(uint8_t*)0x7fff001fed71 = t270;
    *(uint64_t*)0x7fff001fed70 = v3604;

    // 0x180e233de: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3629;

    // 0x180e23439: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9cd1dc7684bb7f5e;

    // 0x180e2344d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3751;

    // 0x180e234a9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd4611178e54463b4;

    // 0x180e23562: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4086;

    // 0x180e235b8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x64f86a12c0a6bfeb;

    // 0x180e235bf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x95;
    *(uint8_t*)0x7fff001fedf6 = 0xa0;
    *(uint8_t*)0x7fff001fedf5 = 0xf1;
    *(uint8_t*)0x7fff001fedf4 = 0xe9;
    *(uint8_t*)0x7fff001fedf3 = 0x3c;
    *(uint8_t*)0x7fff001fedf2 = 0xa;
    *(uint8_t*)0x7fff001fedf1 = 0xf2;
    *(uint64_t*)0x7fff001fedf0 = v4197;

    // 0x180e235c8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t271;
    *(uint8_t*)0x7fff001fee16 = t272;
    *(uint8_t*)0x7fff001fee15 = t273;
    *(uint8_t*)0x7fff001fee14 = t274;
    *(uint8_t*)0x7fff001fee13 = t275;
    *(uint8_t*)0x7fff001fee12 = t276;
    *(uint8_t*)0x7fff001fee11 = t277;
    *(uint64_t*)0x7fff001fee10 = v4210;

    // 0x180e235d1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t278;
    *(uint8_t*)0x7fff001fedbe = t279;
    *(uint8_t*)0x7fff001fedbd = t280;
    *(uint8_t*)0x7fff001fedbc = t281;
    *(uint8_t*)0x7fff001fedbb = t282;
    *(uint8_t*)0x7fff001fedba = t283;
    *(uint8_t*)0x7fff001fedb9 = t284;
    *(uint64_t*)0x7fff001fedb8 = v4223;

    // 0x180e235dd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t285;
    *(uint8_t*)0x7fff001fed9e = t286;
    *(uint8_t*)0x7fff001fed9d = t287;
    *(uint8_t*)0x7fff001fed9c = t288;
    *(uint8_t*)0x7fff001fed9b = t289;
    *(uint8_t*)0x7fff001fed9a = t290;
    *(uint8_t*)0x7fff001fed99 = t291;
    *(uint64_t*)0x7fff001fed98 = v4236;

    // 0x180e235ec: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t292;
    *(uint8_t*)0x7fff001fed96 = t293;
    *(uint8_t*)0x7fff001fed95 = t294;
    *(uint8_t*)0x7fff001fed94 = t295;
    *(uint8_t*)0x7fff001fed93 = t296;
    *(uint8_t*)0x7fff001fed92 = t297;
    *(uint8_t*)0x7fff001fed91 = t298;
    *(uint64_t*)0x7fff001fed90 = v4249;

    // 0x180e235fb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t299;
    *(uint8_t*)0x7fff001fed8e = t300;
    *(uint8_t*)0x7fff001fed8d = t301;
    *(uint8_t*)0x7fff001fed8c = t302;
    *(uint8_t*)0x7fff001fed8b = t303;
    *(uint8_t*)0x7fff001fed8a = t304;
    *(uint8_t*)0x7fff001fed89 = t305;
    *(uint64_t*)0x7fff001fed88 = v4262;

    // 0x180e2360a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t306;
    *(uint8_t*)0x7fff001fedae = t307;
    *(uint8_t*)0x7fff001fedad = t308;
    *(uint8_t*)0x7fff001fedac = t309;
    *(uint8_t*)0x7fff001fedab = t310;
    *(uint8_t*)0x7fff001fedaa = t311;
    *(uint8_t*)0x7fff001feda9 = t312;
    *(uint64_t*)0x7fff001feda8 = v4275;

    // 0x180e23621: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xaf;
    *(uint8_t*)0x7fff001feda6 = 0x8e;
    *(uint8_t*)0x7fff001feda5 = 0x2d;
    *(uint8_t*)0x7fff001feda4 = 0xfc;
    *(uint8_t*)0x7fff001feda3 = 0x45;
    *(uint8_t*)0x7fff001feda2 = 0x88;
    *(uint8_t*)0x7fff001feda1 = 0x30;
    *(uint64_t*)0x7fff001feda0 = v4290;

    // 0x180e2363a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4307;

    // 0x180e2364e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4326;

    // 0x180e2367e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x53;
    *(uint8_t*)0x7fff001fedb6 = 0x7d;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x82;
    *(uint8_t*)0x7fff001fedb3 = 0xd9;
    *(uint8_t*)0x7fff001fedb2 = 0xf4;
    *(uint8_t*)0x7fff001fedb1 = 0xe4;
    *(uint64_t*)0x7fff001fedb0 = v4395;

    // 0x180e23685: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t313;
    *(uint8_t*)0x7fff001fede6 = t314;
    *(uint8_t*)0x7fff001fede5 = t315;
    *(uint8_t*)0x7fff001fede4 = t316;
    *(uint8_t*)0x7fff001fede3 = t317;
    *(uint8_t*)0x7fff001fede2 = t318;
    *(uint8_t*)0x7fff001fede1 = t319;
    *(uint64_t*)0x7fff001fede0 = v3890;

    // 0x180e2368f: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4109;

    // 0x180e236aa: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4465;

    // 0x180e236b8: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb907bdb7fba9564e;

    // 0x180e236d9: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180e236f9: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4549;

    // 0x180e237a1: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4716;

    // 0x180e237e8: cmp r14, rax
    *(bytes<0>*)<sym> = t320;

    // 0x180e2380d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4879;

    // 0x180e2384a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4951;

    // 0x180e23852: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t321;
    *(uint8_t*)0x7fff001fee06 = t322;
    *(uint8_t*)0x7fff001fee05 = t323;
    *(uint8_t*)0x7fff001fee04 = t324;
    *(uint8_t*)0x7fff001fee03 = t325;
    *(uint8_t*)0x7fff001fee02 = t326;
    *(uint8_t*)0x7fff001fee01 = t327;
    *(uint64_t*)0x7fff001fee00 = v4966;

    // 0x180e238b9: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5061;

    // 0x180e23919: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5192;

    // 0x180e2395c: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t328;
    *(uint8_t*)0x7fff001fee46 = t329;
    *(uint8_t*)0x7fff001fee45 = t330;
    *(uint8_t*)0x7fff001fee44 = t331;
    *(uint8_t*)0x7fff001fee43 = t332;
    *(uint8_t*)0x7fff001fee42 = t333;
    *(uint8_t*)0x7fff001fee41 = t334;
    *(uint64_t*)0x7fff001fee40 = v5168;

    // 0x180e2395f: mov qword ptr [r11 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t335;
    *(uint8_t*)0x7fff001fee7e = t336;
    *(uint8_t*)0x7fff001fee7d = t337;
    *(uint8_t*)0x7fff001fee7c = t338;
    *(uint8_t*)0x7fff001fee7b = t339;
    *(uint8_t*)0x7fff001fee7a = t340;
    *(uint8_t*)0x7fff001fee79 = t341;
    *(uint64_t*)0x7fff001fee78 = v5275;

    // 0x180e2398a: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t342;
    *(uint8_t*)0x7fff001feebe = t343;
    *(uint8_t*)0x7fff001feebd = t344;
    *(uint8_t*)0x7fff001feebc = t345;
    *(uint8_t*)0x7fff001feebb = t346;
    *(uint8_t*)0x7fff001feeba = t347;
    *(uint8_t*)0x7fff001feeb9 = t348;
    *(uint64_t*)0x7fff001feeb8 = v5371;

    // 0x180e239a6: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t349;
    *(uint8_t*)0x7fff001feec6 = t350;
    *(uint8_t*)0x7fff001feec5 = t351;
    *(uint8_t*)0x7fff001feec4 = t352;
    *(uint8_t*)0x7fff001feec3 = t353;
    *(uint8_t*)0x7fff001feec2 = t354;
    *(uint8_t*)0x7fff001feec1 = t355;
    *(uint64_t*)0x7fff001feec0 = v5408;

    // 0x180e239c9: mov qword ptr [r8 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t356;
    *(uint8_t*)0x7fff001feee6 = t357;
    *(uint8_t*)0x7fff001feee5 = t358;
    *(uint8_t*)0x7fff001feee4 = t359;
    *(uint8_t*)0x7fff001feee3 = t360;
    *(uint8_t*)0x7fff001feee2 = t361;
    *(uint8_t*)0x7fff001feee1 = t362;
    *(uint64_t*)0x7fff001feee0 = v5445;

    // 0x180e239e8: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t363;
    *(uint8_t*)0x7fff001fef0e = t364;
    *(uint8_t*)0x7fff001fef0d = t365;
    *(uint8_t*)0x7fff001fef0c = t366;
    *(uint8_t*)0x7fff001fef0b = t367;
    *(uint8_t*)0x7fff001fef0a = t368;
    *(uint8_t*)0x7fff001fef09 = t369;
    *(uint64_t*)0x7fff001fef08 = v5480;

    // 0x180e239f3: mov qword ptr [r8 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t370;
    *(uint8_t*)0x7fff001fefbe = t371;
    *(uint8_t*)0x7fff001fefbd = t372;
    *(uint8_t*)0x7fff001fefbc = t373;
    *(uint8_t*)0x7fff001fefbb = t374;
    *(uint8_t*)0x7fff001fefba = t375;
    *(uint8_t*)0x7fff001fefb9 = t376;
    *(uint64_t*)0x7fff001fefb8 = v5499;

    // 0x180e23a4c: mov qword ptr [r8 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5592;

    // 0x1803b487f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x1803b4884;

    // 0x1803b488c: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x48;
    *(uint64_t*)0x7fff001feff8 = 0x1803b4891;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t377;
    *(uint8_t*)0x7fff001feff6 = t378;
    *(uint8_t*)0x7fff001feff5 = t379;
    *(uint8_t*)0x7fff001feff4 = t380;
    *(uint8_t*)0x7fff001feff3 = t381;
    *(uint8_t*)0x7fff001feff2 = t382;
    *(uint8_t*)0x7fff001feff1 = t383;
    *(uint64_t*)0x7fff001feff0 = v5787;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t384;
    *(uint8_t*)0x7fff001fefee = t385;
    *(uint8_t*)0x7fff001fefed = t386;
    *(uint8_t*)0x7fff001fefec = t387;
    *(uint8_t*)0x7fff001fefeb = t388;
    *(uint8_t*)0x7fff001fefea = t389;
    *(uint8_t*)0x7fff001fefe9 = t390;
    *(uint64_t*)0x7fff001fefe8 = v5791;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t391;
    *(uint8_t*)0x7fff001fefe6 = t392;
    *(uint8_t*)0x7fff001fefe5 = t393;
    *(uint8_t*)0x7fff001fefe4 = t394;
    *(uint8_t*)0x7fff001fefe3 = t395;
    *(uint8_t*)0x7fff001fefe2 = t396;
    *(uint8_t*)0x7fff001fefe1 = t397;
    *(uint64_t*)0x7fff001fefe0 = v5811;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5801;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t398;
    *(uint8_t*)0x7fff001fefd6 = t399;
    *(uint8_t*)0x7fff001fefd5 = t400;
    *(uint8_t*)0x7fff001fefd4 = t401;
    *(uint8_t*)0x7fff001fefd3 = t402;
    *(uint8_t*)0x7fff001fefd2 = t403;
    *(uint8_t*)0x7fff001fefd1 = t404;
    *(uint64_t*)0x7fff001fefd0 = v5807;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t405;
    *(uint8_t*)0x7fff001fefce = t406;
    *(uint8_t*)0x7fff001fefcd = t407;
    *(uint8_t*)0x7fff001fefcc = t408;
    *(uint8_t*)0x7fff001fefcb = t409;
    *(uint8_t*)0x7fff001fefca = t410;
    *(uint8_t*)0x7fff001fefc9 = t411;
    *(uint64_t*)0x7fff001fefc8 = v5765;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t412;
    *(uint8_t*)0x7fff001fefc6 = t413;
    *(uint8_t*)0x7fff001fefc5 = t414;
    *(uint8_t*)0x7fff001fefc4 = t415;
    *(uint8_t*)0x7fff001fefc3 = t416;
    *(uint8_t*)0x7fff001fefc2 = t417;
    *(uint8_t*)0x7fff001fefc1 = t418;
    *(uint64_t*)0x7fff001fefc0 = v5821;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t419;
    *(uint8_t*)0x7fff001fefbe = t420;
    *(uint8_t*)0x7fff001fefbd = t421;
    *(uint8_t*)0x7fff001fefbc = t422;
    *(uint8_t*)0x7fff001fefbb = t423;
    *(uint8_t*)0x7fff001fefba = t424;
    *(uint8_t*)0x7fff001fefb9 = t425;
    *(uint64_t*)0x7fff001fefb8 = v5799;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v5953;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v5953;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
    *(uint64_t*)0x7fff001fefb0 = v5947;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6052;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t433;
    *(uint8_t*)0x7fff001fef86 = t434;
    *(uint8_t*)0x7fff001fef85 = t435;
    *(uint8_t*)0x7fff001fef84 = t436;
    *(uint8_t*)0x7fff001fef83 = t437;
    *(uint8_t*)0x7fff001fef82 = t438;
    *(uint8_t*)0x7fff001fef81 = t439;
    *(uint64_t*)0x7fff001fef80 = v5949;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t440;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6071;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t442;
    *(uint8_t*)0x7fff001fefa6 = t443;
    *(uint8_t*)0x7fff001fefa5 = t444;
    *(uint8_t*)0x7fff001fefa4 = t445;
    *(uint8_t*)0x7fff001fefa3 = t446;
    *(uint8_t*)0x7fff001fefa2 = t447;
    *(uint8_t*)0x7fff001fefa1 = t448;
    *(uint64_t*)0x7fff001fefa0 = v5793;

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
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;
```
