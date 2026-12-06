# Devirtualized pseudocode — chain bdll_1803c1688

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c1688` |
| seed | `0x8fd9d74970ae4135` |
| insns_emulated | `4000` |
| expected_insns | `564` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1cdf4ba8d1661c14` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1734 |
| raw mem_writes | 6310 |
| stmts after lifting | 4054 |
| constant-only writes before fold | 2629 |
| constant-only writes after fold  | 2629 |
| byte-stores coalesced | 223 |
| stmts killed by DCE | 1921 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.76 |

## Final register state (meta.final_regs)

```
   rax = 0x36c5a449fbf501f8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x1cdf4ba8d1661c16
```

## CSE common sub-expressions

```
    t1 = (v2886 ^ v2884)
    t2 = (v2888 * v2884)
    t3 = (v2899 >> 0x3c)
    t4 = (v2908 >> 0x20)
    t5 = (v2910 >> (zext<64>(extract<7:0>(v2901)) & 0x3f))
    t6 = (v2917 ^ v2895)
    t7 = (v2932 * v2884)
    t8 = (v2945 ^ v2943)
    t9 = (v2947 * v2943)
   t10 = (v2958 >> 0x3c)
   t11 = (v2967 >> 0x20)
   t12 = (v2969 >> (zext<64>(extract<7:0>(v2960)) & 0x3f))
   t13 = (v2976 ^ v2954)
   t14 = (v2983 * v2943)
   t15 = (v2990 ^ v2939)
   t16 = (v3001 ^ v2994)
   t17 = (v3012 ^ v3010)
   t18 = (v3016 * v3010)
   t19 = (v3027 >> 0x3c)
   t20 = (v3036 >> 0x20)
   t21 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
   t22 = (v3045 ^ v3023)
   t23 = (v3052 * v3010)
   t24 = (v3059 ^ v2939)
   t25 = (v3070 ^ v3063)
   t26 = (v3072 | v3003)
   t27 = concat(0x0, ((v3091 == 1) ? 0x1 : 0x0))
   t28 = (v3097 ^ v3095)
   t29 = (v3110 * v3095)
   t30 = (v3121 >> 0x3c)
   t31 = (v3130 >> 0x20)
   t32 = (v3132 >> (zext<64>(extract<7:0>(v3123)) & 0x3f))
   t33 = (v3139 ^ v3117)
   t34 = (v3146 * v3095)
   t35 = (v3153 ^ v2939)
   t36 = concat(0x0, ((v3172 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3204)
   t38 = (v3212 * v3205)
   t39 = (v3214 + v2234)
   t40 = (v3491 ^ v3489)
   t41 = (v3493 * v3489)
   t42 = (v3504 >> 0x3c)
   t43 = (v3513 >> 0x20)
   t44 = (v3515 >> (zext<64>(extract<7:0>(v3506)) & 0x3f))
   t45 = (v3522 ^ v3500)
   t46 = (v3536 * v3489)
   t47 = (v3543 ^ v2939)
   t48 = (v3565 + v3547)
   t49 = (v3567 * v3205)
   t50 = (v3841 - v3575)
   t51 = (v4033 - v4040)
   t52 = (v4056 + v4048)
   t53 = (v4070 - v4040)
   t54 = (v4460 - v4040)
   t55 = (v4486 + v4478)
   t56 = (v4040 + v3174)
   t57 = (v4520 + v4512)
   t58 = (v4582 * v4584)
   t59 = (v4584 - v4590)
   t60 = (v4586 - v4590)
   t61 = (v4640 * v4642)
   t62 = (v4709 * v4711)
   t63 = (v4711 - v4717)
   t64 = (v4713 - v4717)
   t65 = (v4829 - v4831)
   t66 = (v4891 + v4831)
   t67 = zext<?>(v4905)
   t68 = zext<?>(v4908)
   t69 = zext<?>(v4916)
   t70 = zext<?>(v4919)
   t71 = (v4936 >> 0x1b)
   t72 = zext<?>(v4945)
   t73 = zext<?>(v4948)
   t74 = zext<?>(v4981)
   t75 = zext<?>(v4990)
   t76 = (v4982 << 0x1b)
   t77 = (v4920 | v4998)
   t78 = (v4590 >> 0x36)
   t79 = zext<?>(v5026)
   t80 = (v5164 & v5005)
   t81 = (v5156 << 0x36)
   t82 = (v5166 | v5173)
   t83 = (v5187 * v5189)
   t84 = (v5195 * v5191)
   t85 = (v5197 + v5180)
   t86 = (v5209 - v5180)
   t87 = (v5219 * v5191)
   t88 = (v5221 + v5211)
   t89 = (v5289 - v5291)
   t90 = (v4453 - v5291)
   t91 = (v5323 + v5315)
   t92 = (v5291 + v3174)
   t93 = (v5349 + v5341)
   t94 = (v5391 * v5189)
   t95 = (v5397 + v5393)
   t96 = (v5419 + v5411)
   t97 = (v5441 + v5433)
   t98 = (v5479 + v5471)
   t99 = (v5481 + v5052)
  t100 = -(v6364)
  t101 = (v8135 - v7388)
  t102 = (v8149 - v8133)
  t103 = (v8159 + v8139)
  t104 = (v10872 - v10870)
  t105 = (v10933 - v10870)
  t106 = (v11096 ^ v6732)
  t107 = -(v11104)
  t108 = (v11243 * v11245)
  t109 = (v11245 - v11235)
  t110 = (v11259 + v11267)
  t111 = (v11247 - v11235)
  t112 = (v11299 + v11267)
  t113 = (v11474 - v11476)
  t114 = (v11493 + v11476)
  t115 = (v11591 * v11593)
  t116 = (v11622 * v11624)
  t117 = -(v11772)
  t118 = (v11907 + v11841)
  t119 = (v11913 + v11841)
  t120 = (v11933 * v11772)
  t121 = (v12777 * v12775)
  t122 = (v12783 >> 0x20)
  t123 = (v12792 >> 0x3c)
  t124 = (v12785 >> (zext<64>(extract<7:0>(v12794)) & 0x3f))
  t125 = (v12801 ^ v12779)
  t126 = (v12810 * v12775)
  t127 = (v12817 ^ v12773)
  t128 = (v12828 * v12821)
  t129 = -(v12830)
  t130 = (v12846 * v12821)
  t131 = -(v12848)
  t132 = (v12864 * v12821)
  t133 = -(v12866)
  t134 = (v12882 * v12821)
  t135 = (v12888 ^ v12773)
  t136 = (v12890 ^ v12884)
  t137 = (v12904 * v12821)
  t138 = (v12910 - v12906)
  t139 = extract<63:56>(v2059)
  t140 = extract<55:48>(v2059)
  t141 = extract<47:40>(v2059)
  t142 = extract<39:32>(v2059)
  t143 = extract<31:24>(v2059)
  t144 = extract<23:16>(v2059)
  t145 = extract<15:8>(v2059)
  t146 = extract<63:56>(v2050)
  t147 = extract<55:48>(v2050)
  t148 = extract<47:40>(v2050)
  t149 = extract<39:32>(v2050)
  t150 = extract<31:24>(v2050)
  t151 = extract<23:16>(v2050)
  t152 = extract<15:8>(v2050)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2048)
  t161 = extract<55:48>(v2048)
  t162 = extract<47:40>(v2048)
  t163 = extract<39:32>(v2048)
  t164 = extract<31:24>(v2048)
  t165 = extract<23:16>(v2048)
  t166 = extract<15:8>(v2048)
  t167 = extract<63:56>(v2049)
  t168 = extract<55:48>(v2049)
  t169 = extract<47:40>(v2049)
  t170 = extract<39:32>(v2049)
  t171 = extract<31:24>(v2049)
  t172 = extract<23:16>(v2049)
  t173 = extract<15:8>(v2049)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2054)
  t182 = extract<55:48>(v2054)
  t183 = extract<47:40>(v2054)
  t184 = extract<39:32>(v2054)
  t185 = extract<31:24>(v2054)
  t186 = extract<23:16>(v2054)
  t187 = extract<15:8>(v2054)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2247)
  t196 = extract<55:48>(v2247)
  t197 = extract<47:40>(v2247)
  t198 = extract<39:32>(v2247)
  t199 = extract<31:24>(v2247)
  t200 = extract<23:16>(v2247)
  t201 = extract<15:8>(v2247)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2053)
  t210 = extract<55:48>(v2053)
  t211 = extract<47:40>(v2053)
  t212 = extract<39:32>(v2053)
  t213 = extract<31:24>(v2053)
  t214 = extract<23:16>(v2053)
  t215 = extract<15:8>(v2053)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v3014)
  t224 = extract<55:48>(v3014)
  t225 = extract<47:40>(v3014)
  t226 = extract<39:32>(v3014)
  t227 = extract<31:24>(v3014)
  t228 = extract<23:16>(v3014)
  t229 = extract<15:8>(v3014)
  t230 = (v3157 - v3164)
  t231 = extract<63:56>(v3187)
  t232 = extract<55:48>(v3187)
  t233 = extract<47:40>(v3187)
  t234 = extract<39:32>(v3187)
  t235 = extract<31:24>(v3187)
  t236 = extract<23:16>(v3187)
  t237 = extract<15:8>(v3187)
  t238 = (extract<31:0>(v3202) & extract<31:0>(v3093))
  t239 = extract<63:56>(v3205)
  t240 = extract<55:48>(v3205)
  t241 = extract<47:40>(v3205)
  t242 = extract<39:32>(v3205)
  t243 = extract<31:24>(v3204)
  t244 = extract<23:16>(v3204)
  t245 = extract<15:8>(v3204)
  t246 = extract<63:56>(v3229)
  t247 = extract<55:48>(v3229)
  t248 = extract<47:40>(v3229)
  t249 = extract<39:32>(v3229)
  t250 = extract<31:24>(v3229)
  t251 = extract<23:16>(v3229)
  t252 = extract<15:8>(v3229)
  t253 = extract<63:56>(v3248)
  t254 = extract<55:48>(v3248)
  t255 = extract<47:40>(v3248)
  t256 = extract<39:32>(v3248)
  t257 = extract<31:24>(v3248)
  t258 = extract<23:16>(v3248)
  t259 = extract<15:8>(v3248)
  t260 = extract<63:56>(v3261)
  t261 = extract<55:48>(v3261)
  t262 = extract<47:40>(v3261)
  t263 = extract<39:32>(v3261)
  t264 = extract<31:24>(v3261)
  t265 = extract<23:16>(v3261)
  t266 = extract<15:8>(v3261)
  t267 = extract<63:56>(v3274)
  t268 = extract<55:48>(v3274)
  t269 = extract<47:40>(v3274)
  t270 = extract<39:32>(v3274)
  t271 = extract<31:24>(v3274)
  t272 = extract<23:16>(v3274)
  t273 = extract<15:8>(v3274)
  t274 = extract<63:56>(v3287)
  t275 = extract<55:48>(v3287)
  t276 = extract<47:40>(v3287)
  t277 = extract<39:32>(v3287)
  t278 = extract<31:24>(v3287)
  t279 = extract<23:16>(v3287)
  t280 = extract<15:8>(v3287)
  t281 = extract<63:56>(v3300)
  t282 = extract<55:48>(v3300)
  t283 = extract<47:40>(v3300)
  t284 = extract<39:32>(v3300)
  t285 = extract<31:24>(v3300)
  t286 = extract<23:16>(v3300)
  t287 = extract<15:8>(v3300)
  t288 = extract<63:56>(v3547)
  t289 = extract<55:48>(v3547)
  t290 = extract<47:40>(v3547)
  t291 = extract<39:32>(v3547)
  t292 = extract<31:24>(v3547)
  t293 = extract<23:16>(v3547)
  t294 = extract<15:8>(v3547)
  t295 = extract<63:56>(v4534)
  t296 = extract<55:48>(v4534)
  t297 = extract<47:40>(v4534)
  t298 = extract<39:32>(v4534)
  t299 = extract<31:24>(v4534)
  t300 = extract<23:16>(v4534)
  t301 = extract<15:8>(v4534)
  t302 = extract<31:0>(v4590)
  t303 = (v4905 & 0x7ffffff)
  t304 = (v4916 & 0x7ffffff)
  t305 = extract<31:0>(v4938)
  t306 = (v4945 & 0x7ffffff)
  t307 = (0x7ffffff & v4981)
  t308 = extract<31:0>(v5019)
  t309 = extract<63:56>(v5052)
  t310 = extract<55:48>(v5052)
  t311 = extract<47:40>(v5052)
  t312 = extract<39:32>(v5052)
  t313 = extract<31:24>(v5052)
  t314 = extract<23:16>(v5052)
  t315 = extract<15:8>(v5052)
  t316 = extract<63:56>(v4632)
  t317 = extract<55:48>(v4632)
  t318 = extract<47:40>(v4632)
  t319 = extract<39:32>(v4632)
  t320 = extract<31:24>(v4632)
  t321 = extract<23:16>(v4632)
  t322 = extract<15:8>(v4632)
  t323 = extract<63:56>(v4759)
  t324 = extract<55:48>(v4759)
  t325 = extract<47:40>(v4759)
  t326 = extract<39:32>(v4759)
  t327 = extract<31:24>(v4759)
  t328 = extract<23:16>(v4759)
  t329 = extract<15:8>(v4759)
  t330 = extract<63:56>(v4895)
  t331 = extract<55:48>(v4895)
  t332 = extract<47:40>(v4895)
  t333 = extract<39:32>(v4895)
  t334 = extract<31:24>(v4895)
  t335 = extract<23:16>(v4895)
  t336 = extract<15:8>(v4895)
  t337 = extract<63:56>(v5237)
  t338 = extract<55:48>(v5237)
  t339 = extract<47:40>(v5237)
  t340 = extract<39:32>(v5237)
  t341 = extract<31:24>(v5237)
  t342 = extract<23:16>(v5237)
  t343 = extract<15:8>(v5237)
  t344 = extract<63:56>(v5363)
  t345 = extract<55:48>(v5363)
  t346 = extract<47:40>(v5363)
  t347 = extract<39:32>(v5363)
  t348 = extract<31:24>(v5363)
  t349 = extract<23:16>(v5363)
  t350 = extract<15:8>(v5363)
  t351 = (v5531 - 0xf)
  t352 = extract<63:56>(v5531)
  t353 = extract<55:48>(v5531)
  t354 = extract<47:40>(v5531)
  t355 = extract<39:32>(v5531)
  t356 = extract<31:24>(v5531)
  t357 = extract<23:16>(v5531)
  t358 = extract<15:8>(v5531)
  t359 = extract<63:56>(v5559)
  t360 = extract<55:48>(v5559)
  t361 = extract<47:40>(v5559)
  t362 = extract<39:32>(v5559)
  t363 = extract<31:24>(v5559)
  t364 = extract<23:16>(v5559)
  t365 = extract<15:8>(v5559)
  t366 = extract<63:56>(v5541)
  t367 = extract<55:48>(v5541)
  t368 = extract<47:40>(v5541)
  t369 = extract<39:32>(v5541)
  t370 = extract<31:24>(v5541)
  t371 = extract<23:16>(v5541)
  t372 = extract<15:8>(v5541)
  t373 = extract<63:56>(v5547)
  t374 = extract<55:48>(v5547)
  t375 = extract<47:40>(v5547)
  t376 = extract<39:32>(v5547)
  t377 = extract<31:24>(v5547)
  t378 = extract<23:16>(v5547)
  t379 = extract<15:8>(v5547)
  t380 = extract<63:56>(v5551)
  t381 = extract<55:48>(v5551)
  t382 = extract<47:40>(v5551)
  t383 = extract<39:32>(v5551)
  t384 = extract<31:24>(v5551)
  t385 = extract<23:16>(v5551)
  t386 = extract<15:8>(v5551)
  t387 = extract<63:56>(v5817)
  t388 = extract<55:48>(v5817)
  t389 = extract<47:40>(v5817)
  t390 = extract<39:32>(v5817)
  t391 = extract<31:24>(v5817)
  t392 = extract<23:16>(v5817)
  t393 = extract<15:8>(v5817)
  t394 = extract<63:56>(v5567)
  t395 = extract<55:48>(v5567)
  t396 = extract<47:40>(v5567)
  t397 = extract<39:32>(v5567)
  t398 = extract<31:24>(v5567)
  t399 = extract<23:16>(v5567)
  t400 = extract<15:8>(v5567)
  t401 = extract<63:56>(v5571)
  t402 = extract<55:48>(v5571)
  t403 = extract<47:40>(v5571)
  t404 = extract<39:32>(v5571)
  t405 = extract<31:24>(v5571)
  t406 = extract<23:16>(v5571)
  t407 = extract<15:8>(v5571)
  t408 = extract<63:56>(v5581)
  t409 = extract<55:48>(v5581)
  t410 = extract<47:40>(v5581)
  t411 = extract<39:32>(v5581)
  t412 = extract<31:24>(v5581)
  t413 = extract<23:16>(v5581)
  t414 = extract<15:8>(v5581)
  t415 = extract<63:56>(v6364)
  t416 = extract<55:48>(v6364)
  t417 = extract<47:40>(v6364)
  t418 = extract<39:32>(v6364)
  t419 = extract<31:24>(v6364)
  t420 = extract<23:16>(v6364)
  t421 = extract<15:8>(v6364)
  t422 = extract<63:56>(v6667)
  t423 = extract<55:48>(v6667)
  t424 = extract<47:40>(v6667)
  t425 = extract<39:32>(v6667)
  t426 = extract<31:24>(v6667)
  t427 = extract<23:16>(v6667)
  t428 = extract<15:8>(v6667)
  t429 = extract<63:56>(v6706)
  t430 = extract<55:48>(v6706)
  t431 = extract<47:40>(v6706)
  t432 = extract<39:32>(v6706)
  t433 = extract<31:24>(v6706)
  t434 = extract<23:16>(v6706)
  t435 = extract<15:8>(v6706)
  t436 = extract<63:56>(v6719)
  t437 = extract<55:48>(v6719)
  t438 = extract<47:40>(v6719)
  t439 = extract<39:32>(v6719)
  t440 = extract<31:24>(v6719)
  t441 = extract<23:16>(v6719)
  t442 = extract<15:8>(v6719)
  t443 = extract<63:56>(v6732)
  t444 = extract<55:48>(v6732)
  t445 = extract<47:40>(v6732)
  t446 = extract<39:32>(v6732)
  t447 = extract<31:24>(v6732)
  t448 = extract<23:16>(v6732)
  t449 = extract<15:8>(v6732)
  t450 = extract<63:56>(v6758)
  t451 = extract<55:48>(v6758)
  t452 = extract<47:40>(v6758)
  t453 = extract<39:32>(v6758)
  t454 = extract<31:24>(v6758)
  t455 = extract<23:16>(v6758)
  t456 = extract<15:8>(v6758)
  t457 = extract<63:56>(v6771)
  t458 = extract<55:48>(v6771)
  t459 = extract<47:40>(v6771)
  t460 = extract<39:32>(v6771)
  t461 = extract<31:24>(v6771)
  t462 = extract<23:16>(v6771)
  t463 = extract<15:8>(v6771)
  t464 = extract<63:56>(v6784)
  t465 = extract<55:48>(v6784)
  t466 = extract<47:40>(v6784)
  t467 = extract<39:32>(v6784)
  t468 = extract<31:24>(v6784)
  t469 = extract<23:16>(v6784)
  t470 = extract<15:8>(v6784)
  t471 = extract<63:56>(v6633)
  t472 = extract<55:48>(v6633)
  t473 = extract<47:40>(v6633)
  t474 = extract<39:32>(v6633)
  t475 = extract<31:24>(v6633)
  t476 = extract<23:16>(v6633)
  t477 = extract<15:8>(v6633)
  t478 = extract<63:56>(v10874)
  t479 = extract<55:48>(v10874)
  t480 = extract<47:40>(v10874)
  t481 = extract<39:32>(v10874)
  t482 = extract<31:24>(v10874)
  t483 = extract<23:16>(v10874)
  t484 = extract<15:8>(v10874)
  t485 = extract<63:56>(v11055)
  t486 = extract<55:48>(v11055)
  t487 = extract<47:40>(v11055)
  t488 = extract<39:32>(v11055)
  t489 = extract<31:24>(v11055)
  t490 = extract<23:16>(v11055)
  t491 = extract<15:8>(v11055)
  t492 = extract<63:56>(v11177)
  t493 = extract<55:48>(v11177)
  t494 = extract<47:40>(v11177)
  t495 = extract<39:32>(v11177)
  t496 = extract<31:24>(v11177)
  t497 = extract<23:16>(v11177)
  t498 = extract<15:8>(v11177)
  t499 = extract<63:56>(v11430)
  t500 = extract<55:48>(v11430)
  t501 = extract<47:40>(v11430)
  t502 = extract<39:32>(v11430)
  t503 = extract<31:24>(v11430)
  t504 = extract<23:16>(v11430)
  t505 = extract<15:8>(v11430)
  t506 = extract<63:56>(v11499)
  t507 = extract<55:48>(v11499)
  t508 = extract<47:40>(v11499)
  t509 = extract<39:32>(v11499)
  t510 = extract<31:24>(v11499)
  t511 = extract<23:16>(v11499)
  t512 = extract<15:8>(v11499)
  t513 = extract<63:56>(v11545)
  t514 = extract<55:48>(v11545)
  t515 = extract<47:40>(v11545)
  t516 = extract<39:32>(v11545)
  t517 = extract<31:24>(v11545)
  t518 = extract<23:16>(v11545)
  t519 = extract<15:8>(v11545)
  t520 = extract<63:56>(v11603)
  t521 = extract<55:48>(v11603)
  t522 = extract<47:40>(v11603)
  t523 = extract<39:32>(v11603)
  t524 = extract<31:24>(v11603)
  t525 = extract<23:16>(v11603)
  t526 = extract<15:8>(v11603)
  t527 = extract<63:56>(v11634)
  t528 = extract<55:48>(v11634)
  t529 = extract<47:40>(v11634)
  t530 = extract<39:32>(v11634)
  t531 = extract<31:24>(v11634)
  t532 = extract<23:16>(v11634)
  t533 = extract<15:8>(v11634)
  t534 = extract<63:56>(v12001)
  t535 = extract<55:48>(v12001)
  t536 = extract<47:40>(v12001)
  t537 = extract<39:32>(v12001)
  t538 = extract<31:24>(v12001)
  t539 = extract<23:16>(v12001)
  t540 = extract<15:8>(v12001)
  t541 = extract<63:56>(v12649)
  t542 = extract<55:48>(v12649)
  t543 = extract<47:40>(v12649)
  t544 = extract<39:32>(v12649)
  t545 = extract<31:24>(v12649)
  t546 = extract<23:16>(v12649)
  t547 = extract<15:8>(v12649)
  t548 = extract<63:56>(v12653)
  t549 = extract<55:48>(v12653)
  t550 = extract<47:40>(v12653)
  t551 = extract<39:32>(v12653)
  t552 = extract<31:24>(v12653)
  t553 = extract<23:16>(v12653)
  t554 = extract<15:8>(v12653)
  t555 = extract<63:56>(v12669)
  t556 = extract<55:48>(v12669)
  t557 = extract<47:40>(v12669)
  t558 = extract<39:32>(v12669)
  t559 = extract<31:24>(v12669)
  t560 = extract<23:16>(v12669)
  t561 = extract<15:8>(v12669)
  t562 = extract<63:56>(v12661)
  t563 = extract<55:48>(v12661)
  t564 = extract<47:40>(v12661)
  t565 = extract<39:32>(v12661)
  t566 = extract<31:24>(v12661)
  t567 = extract<23:16>(v12661)
  t568 = extract<15:8>(v12661)
  t569 = extract<7:0>(v12906)
  t570 = (0x2 * extract<7:0>(v12906))
  t571 = (0x3 * extract<7:0>(v12906))
  t572 = (0x4 * extract<7:0>(v12906))
  t573 = (0x5 * extract<7:0>(v12906))
  t574 = (0x6 * extract<7:0>(v12906))
  t575 = (0x7 * extract<7:0>(v12906))
  t576 = (0x8 * extract<7:0>(v12906))
  t577 = (0x9 * extract<7:0>(v12906))
  t578 = (0xa * extract<7:0>(v12906))
  t579 = (0xb * extract<7:0>(v12906))
  t580 = (0xc * extract<7:0>(v12906))
  t581 = (0xd * extract<7:0>(v12906))
  t582 = (0xe * extract<7:0>(v12906))
  t583 = (0xf * extract<7:0>(v12906))
  t584 = (0x10 * extract<7:0>(v12906))
  t585 = (0x11 * extract<7:0>(v12906))
  t586 = (0x12 * extract<7:0>(v12906))
  t587 = (0x13 * extract<7:0>(v12906))
  t588 = (0x14 * extract<7:0>(v12906))
  t589 = (0x15 * extract<7:0>(v12906))
  t590 = (0x16 * extract<7:0>(v12906))
  t591 = (0x17 * extract<7:0>(v12906))
  t592 = (0x18 * extract<7:0>(v12906))
  t593 = (0x19 * extract<7:0>(v12906))
  t594 = (0x1a * extract<7:0>(v12906))
  t595 = (0x1b * extract<7:0>(v12906))
  t596 = (0x1c * extract<7:0>(v12906))
  t597 = (0x1d * extract<7:0>(v12906))
  t598 = (0x1e * extract<7:0>(v12906))
  t599 = (0x1f * extract<7:0>(v12906))
  t600 = (0x20 * extract<7:0>(v12906))
  t601 = (0x21 * extract<7:0>(v12906))
  t602 = (0x22 * extract<7:0>(v12906))
  t603 = (0x23 * extract<7:0>(v12906))
  t604 = (0x24 * extract<7:0>(v12906))
  t605 = (0x25 * extract<7:0>(v12906))
  t606 = (0x26 * extract<7:0>(v12906))
  t607 = (0x27 * extract<7:0>(v12906))
  t608 = (0x28 * extract<7:0>(v12906))
  t609 = (0x29 * extract<7:0>(v12906))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e83966: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806f7066: mov rbp, rsp
    rbp = v2783;

    // 0x1806f7070: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x1806f7075: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1806f708f: mov rax, rcx
    rax = v2826;

    // 0x1806f7092: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1806f70e6: mov r11, rbx
    r11 = v2805;

    // 0x1806f70e9: xor r11, r10
    r11 = t1;

    // 0x1806f70ec: imul r11, r10
    r11 = t2;

    // 0x1806f70f0: mov rcx, r11
    rcx = v2895;

    // 0x1806f70f3: shr rcx, 0x3c
    rcx = t3;

    // 0x1806f70f7: mov rdi, r11
    rdi = v2895;

    // 0x1806f70fa: shr rdi, 0x20
    rdi = t4;

    // 0x1806f70fe: shr rdi, cl
    rdi = t5;

    // 0x1806f7104: xor rdi, r11
    rdi = t6;

    // 0x1806f7107: imul rdi, r10
    rdi = t7;

    // 0x1806f7115: mov r10, rbx
    r10 = v2805;

    // 0x1806f7118: xor r10, rdx
    r10 = t8;

    // 0x1806f711b: imul r10, rdx
    r10 = t9;

    // 0x1806f711f: mov rcx, r10
    rcx = v2954;

    // 0x1806f7122: shr rcx, 0x3c
    rcx = t10;

    // 0x1806f7126: mov r11, r10
    r11 = v2954;

    // 0x1806f7129: shr r11, 0x20
    r11 = t11;

    // 0x1806f712d: shr r11, cl
    r11 = t12;

    // 0x1806f7130: xor r11, r10
    r11 = t13;

    // 0x1806f7133: imul r11, rdx
    r11 = t14;

    // 0x1806f7137: xor r11, rdi
    r11 = t15;

    // 0x1806f7144: xor r10, r11
    r10 = t16;

    // 0x1806f7151: mov r11, rbx
    r11 = v2805;

    // 0x1806f7154: mov r14, rbx
    r14 = v2805;

    // 0x1806f7157: xor r11, rdx
    r11 = t17;

    // 0x1806f715a: imul r11, rdx
    r11 = t18;

    // 0x1806f715e: mov rcx, r11
    rcx = v3023;

    // 0x1806f7161: shr rcx, 0x3c
    rcx = t19;

    // 0x1806f7165: mov rbx, r11
    rbx = v3023;

    // 0x1806f7168: shr rbx, 0x20
    rbx = t20;

    // 0x1806f716c: shr rbx, cl
    rbx = t21;

    // 0x1806f716f: xor rbx, r11
    rbx = t22;

    // 0x1806f7172: imul rbx, rdx
    rbx = t23;

    // 0x1806f7176: xor rbx, rdi
    rbx = t24;

    // 0x1806f7183: xor rcx, rbx
    rcx = t25;

    // 0x1806f7188: or rcx, r10
    rcx = t26;

    // 0x1806f718b: sete dl
    rdx = t27;

    // 0x1806f7198: mov r11, r14
    r11 = v3014;

    // 0x1806f719f: xor r11, r10
    r11 = t28;

    // 0x1806f71a2: imul r11, r10
    r11 = t29;

    // 0x1806f71a6: mov rcx, r11
    rcx = v3117;

    // 0x1806f71a9: shr rcx, 0x3c
    rcx = t30;

    // 0x1806f71ad: mov rbx, r11
    rbx = v3117;

    // 0x1806f71b0: shr rbx, 0x20
    rbx = t31;

    // 0x1806f71b4: shr rbx, cl
    rbx = t32;

    // 0x1806f71b7: xor rbx, r11
    rbx = t33;

    // 0x1806f71ba: imul rbx, r10
    rbx = t34;

    // 0x1806f71be: xor rbx, rdi
    rbx = t35;

    // 0x1806f71ce: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1806f71d6: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1806f71e5: sete r10b
    r10 = t36;

    // 0x1806f71e9: and r10d, edx
    r10 = t37;

    // 0x1806f71f6: imul rcx, r10
    rcx = t38;

    // 0x1806f7201: add rcx, qword ptr [r12 + 0x50]
    rcx = t39;

    // 0x1806f720d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1806f7216: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1806f7222: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1806f722e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1806f723d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1806f724c: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1806f7263: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1806f7305: mov r9, r14
    r9 = v3014;

    // 0x1806f7308: xor r9, r8
    r9 = t40;

    // 0x1806f730b: imul r9, r8
    r9 = t41;

    // 0x1806f730f: mov rcx, r9
    rcx = v3500;

    // 0x1806f7312: shr rcx, 0x3c
    rcx = t42;

    // 0x1806f7316: mov r11, r9
    r11 = v3500;

    // 0x1806f7319: shr r11, 0x20
    r11 = t43;

    // 0x1806f731d: shr r11, cl
    r11 = t44;

    // 0x1806f7323: xor r11, r9
    r11 = t45;

    // 0x1806f7326: imul r11, r8
    r11 = t46;

    // 0x1806f732a: xor r11, rdi
    r11 = t47;

    // 0x1806f733e: add r14, r11
    r14 = t48;

    // 0x1806f7341: imul r14, r10
    r14 = t49;

    // 0x1806f7373: mov rax, r13
    rax = v3313;

    // 0x1806f7376: xor rax, r8
    rax = v3612;

    // 0x1806f737d: mov rcx, rax
    rcx = v3623;

    // 0x1806f7384: mov rdx, rax
    rdx = v3623;

    // 0x1806f739b: mov r10, r13
    r10 = v3313;

    // 0x1806f739e: xor r10, r9
    r10 = v3659;

    // 0x1806f73a5: mov rcx, r10
    rcx = v3670;

    // 0x1806f73ac: mov rax, r10
    rax = v3670;

    // 0x1806f73ce: mov r9, r13
    r9 = v3313;

    // 0x1806f73d1: xor r9, r8
    r9 = v3721;

    // 0x1806f73d8: mov rcx, r9
    rcx = v3732;

    // 0x1806f73df: mov r10, r9
    r10 = v3732;

    // 0x1806f73f6: mov r11, rcx
    r11 = v3763;

    // 0x1806f742b: sub rsi, r14
    rsi = t50;

    // 0x1806f7432: mov rcx, r11
    rcx = v3770;

    // 0x1806f7445: mov r9, r13
    r9 = v3313;

    // 0x1806f7448: xor r9, r8
    r9 = v3866;

    // 0x1806f744f: mov rcx, r9
    rcx = v3877;

    // 0x1806f7456: mov r10, r9
    r10 = v3877;

    // 0x1806f7483: mov r11, rcx
    r11 = v3958;

    // 0x1806f7494: mov r9, r13
    r9 = v3313;

    // 0x1806f7497: xor r9, r8
    r9 = v3964;

    // 0x1806f749e: mov rcx, r9
    rcx = v3975;

    // 0x1806f74a5: mov r10, r9
    r10 = v3975;

    // 0x1806f74c0: add rsi, r14
    rsi = v3575;

    // 0x1806f74c3: sub r10, rsi
    r10 = t51;

    // 0x1806f74d0: add r8, r10
    r8 = t52;

    // 0x1806f74e1: sub r14, rsi
    r14 = t53;

    // 0x1806f74e4: sub r14, r8
    r14 = v4072;

    // 0x1806f74f1: mov r9, r13
    r9 = v3313;

    // 0x1806f74f4: xor r9, rdi
    r9 = v4088;

    // 0x1806f74fb: mov rcx, r9
    rcx = v4099;

    // 0x1806f7502: mov rax, r9
    rax = v4099;

    // 0x1806f7516: mov r11, r13
    r11 = v3313;

    // 0x1806f7519: xor r11, r10
    r11 = v4128;

    // 0x1806f7520: mov rcx, r11
    rcx = v4139;

    // 0x1806f7527: mov rbx, r11
    rbx = v4139;

    // 0x1806f7559: mov r10, r13
    r10 = v3313;

    // 0x1806f755c: xor r10, r9
    r10 = v4206;

    // 0x1806f7563: mov rcx, r10
    rcx = v4217;

    // 0x1806f756a: mov r11, r10
    r11 = v4217;

    // 0x1806f758e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2828;

    // 0x1806f759d: mov r10, r9
    r10 = v4284;

    // 0x1806f75b2: mov r9, r13
    r9 = v3313;

    // 0x1806f75b5: xor r9, rdi
    r9 = v4308;

    // 0x1806f75bc: mov rcx, r9
    rcx = v4319;

    // 0x1806f75c3: mov r15, r9
    r15 = v4319;

    // 0x1806f75f6: mov r9, rdi
    r9 = v4393;

    // 0x1806f7603: mov rbx, r13
    rbx = v3313;

    // 0x1806f7606: xor rbx, rdi
    rbx = v4402;

    // 0x1806f760d: mov rcx, rbx
    rcx = v4413;

    // 0x1806f7614: mov r12, rbx
    r12 = v4413;

    // 0x1806f761b: shr r12, cl
    r12 = v4428;

    // 0x1806f7628: mov rax, r12
    rax = v4453;

    // 0x1806f762b: sub rax, rsi
    rax = t54;

    // 0x1806f762e: sub rax, r8
    rax = v4462;

    // 0x1806f7631: sub rax, r14
    rax = v4470;

    // 0x1806f763e: add rcx, rax
    rcx = t55;

    // 0x1806f7641: add rsi, qword ptr [rbp - 0x38]
    rsi = t56;

    // 0x1806f7645: add rsi, r8
    rsi = v4496;

    // 0x1806f7648: add rsi, r14
    rsi = v4504;

    // 0x1806f7655: add rax, rsi
    rax = t57;

    // 0x1806f765c: add rax, rcx
    rax = v4522;

    // 0x1806f7663: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3823;

    // 0x1806f7667: mov rdi, r10
    rdi = v4290;

    // 0x1806f766e: or rdx, r10
    rdx = v4290;

    // 0x1806f7671: or rdx, qword ptr [rbp - 0x28]
    rdx = v4004;

    // 0x1806f767f: mov rax, qword ptr [rbp - 0x78]
    rax = v3187;

    // 0x1806f7683: imul r10, rax
    r10 = t58;

    // 0x1806f7687: mov r15, qword ptr [rbp - 0x70]
    r15 = v3274;

    // 0x1806f768b: sub rax, r15
    rax = t59;

    // 0x1806f7692: sub r10, r15
    r10 = t60;

    // 0x1806f7695: sub r10, rax
    r10 = v4604;

    // 0x1806f7698: add rax, r15
    rax = v4590;

    // 0x1806f769f: add r10, rax
    r10 = v4620;

    // 0x1806f76ac: mov rax, qword ptr [rbp - 0x80]
    rax = v3248;

    // 0x1806f76b0: imul rsi, rax
    rsi = t61;

    // 0x1806f76b4: mov r14, r13
    r14 = v3313;

    // 0x1806f76b7: sub rax, r13
    rax = v4642;

    // 0x1806f76be: sub rsi, r13
    rsi = v4644;

    // 0x1806f76c1: sub rsi, rax
    rsi = v4662;

    // 0x1806f76c4: add rax, r13
    rax = v3313;

    // 0x1806f76cf: add rsi, rax
    rsi = v4678;

    // 0x1806f76dc: mov rax, qword ptr [rbp - 0x18]
    rax = v3261;

    // 0x1806f76e0: imul r8, rax
    r8 = t62;

    // 0x1806f76e4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3300;

    // 0x1806f76eb: sub rax, rcx
    rax = t63;

    // 0x1806f76f2: sub r8, rcx
    r8 = t64;

    // 0x1806f76f5: add rcx, rax
    rcx = v4717;

    // 0x1806f76f8: sub r8, rax
    r8 = v4731;

    // 0x1806f76ff: add r8, rcx
    r8 = v4739;

    // 0x1806f7702: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3940;

    // 0x1806f770d: mov rax, qword ptr [rbp - 0x20]
    rax = v3014;

    // 0x1806f7711: sub rax, r13
    rax = v4778;

    // 0x1806f7714: or rdx, r9
    rdx = v4400;

    // 0x1806f771f: add rax, r13
    rax = v3313;

    // 0x1806f7726: mov rax, r15
    rax = v4590;

    // 0x1806f7729: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3328;

    // 0x1806f7730: sub rax, rdx
    rax = t65;

    // 0x1806f7733: mov rcx, r9
    rcx = v4400;

    // 0x1806f7736: or rcx, rdi
    rcx = v4555;

    // 0x1806f7751: or r13, rcx
    r13 = v4882;

    // 0x1806f7754: imul r13, rax
    r13 = v4833;

    // 0x1806f7758: add r13, rdx
    r13 = t66;

    // 0x1806f7760: mov ecx, r15d
    rcx = t67;

    // 0x1806f7763: and ecx, edx
    rcx = t68;

    // 0x1806f7765: lea r11d, [r14 + r15]
    r11 = t69;

    // 0x1806f7769: and r11d, edx
    r11 = t70;

    // 0x1806f776c: mov rbx, r14
    rbx = v4648;

    // 0x1806f7773: mov rax, r15
    rax = v4590;

    // 0x1806f7776: shr rax, 0x1b
    rax = t71;

    // 0x1806f777a: mov edi, eax
    rdi = t72;

    // 0x1806f777c: and edi, edx
    rdi = t73;

    // 0x1806f778b: add eax, ebx
    rax = t74;

    // 0x1806f778d: and edx, eax
    rdx = t75;

    // 0x1806f778f: shl rax, 0x1b
    rax = t76;

    // 0x1806f7793: or r11, rax
    r11 = t77;

    // 0x1806f779a: shr r15, 0x36
    r15 = t78;

    // 0x1806f779e: add r15d, r14d
    r15 = t79;

    // 0x1806f77a5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2673;

    // 0x1806f77a9: mov r14, qword ptr [rbp - 0x50]
    r14 = v4534;

    // 0x1806f77b0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4810;

    // 0x1806f77ce: mov r8, rcx
    r8 = v5050;

    // 0x1806f77e4: add ecx, r15d
    rcx = t79;

    // 0x1806f77f1: and rax, r11
    rax = t80;

    // 0x1806f77f4: shl rcx, 0x36
    rcx = t81;

    // 0x1806f77f8: or rax, rcx
    rax = t82;

    // 0x1806f77fb: mov rcx, rax
    rcx = v5180;

    // 0x1806f77fe: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3205;

    // 0x1806f7805: imul rcx, rsi
    rcx = t83;

    // 0x1806f7813: imul rdx, rcx
    rdx = t84;

    // 0x1806f7817: add rdx, rax
    rdx = t85;

    // 0x1806f781a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3287;

    // 0x1806f7821: sub rdi, rax
    rdi = t86;

    // 0x1806f782e: imul rax, rcx
    rax = t87;

    // 0x1806f7832: add rax, rdi
    rax = t88;

    // 0x1806f783a: add rax, rdx
    rax = v5201;

    // 0x1806f784e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3315;

    // 0x1806f7859: mov r9, qword ptr [rbp - 0x40]
    r9 = v4400;

    // 0x1806f7861: add rax, rcx
    rax = v5258;

    // 0x1806f7875: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3547;

    // 0x1806f787c: sub rax, rdx
    rax = t89;

    // 0x1806f787f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4290;

    // 0x1806f7887: sub r12, rdx
    r12 = t90;

    // 0x1806f788a: sub r12, rax
    r12 = v5307;

    // 0x1806f7897: add rcx, r12
    rcx = t91;

    // 0x1806f789a: add rdx, qword ptr [rbp - 0x38]
    rdx = t92;

    // 0x1806f789e: add rdx, rax
    rdx = v5333;

    // 0x1806f78ab: add rax, rdx
    rax = t93;

    // 0x1806f78b2: add rax, rcx
    rax = v5351;

    // 0x1806f78bc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4004;

    // 0x1806f78c0: or rdx, qword ptr [rbp - 0x30]
    rdx = v3823;

    // 0x1806f78ce: imul rax, rsi
    rax = t94;

    // 0x1806f78dc: add rcx, rax
    rcx = t95;

    // 0x1806f78e3: sub rax, rcx
    rax = v5393;

    // 0x1806f78f0: add rdx, rax
    rdx = t96;

    // 0x1806f78f7: sub rax, rdx
    rax = v5411;

    // 0x1806f7904: add rsi, rax
    rsi = t97;

    // 0x1806f790b: add rcx, qword ptr [rbp - 0xb8]
    rcx = v3229;

    // 0x1806f7912: add rcx, rdx
    rcx = v5455;

    // 0x1806f7915: add rcx, rsi
    rcx = v5463;

    // 0x1806f7922: add rax, rcx
    rax = t98;

    // 0x1806f7925: add rax, r14
    rax = t99;

    // 0x1806f7928: mov r12, r8
    r12 = v5122;

    // 0x1806f7932: pop rbp
    rbp = v2057;

    // 0x1803ac696: mov rsp, r12
    rsp = v5497;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5065;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4632;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4701;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4759;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v4895;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5237;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5270;

    // 0x180291f30: mov rax, rcx
    rax = v5539;

    // 0x180390143: pop rax
    rax = v5603;

    // 0x18039025e: pop rbx
    rbx = v5559;

    // 0x18039025f: pop rax
    rax = v5693;

    // 0x1803901b4: pop rax
    rax = v5820;

    // 0x18009d51e: mov rax, qword ptr [r12]
    rax = v6247;

    // 0x1816dbb87: mov rbp, rsp
    rbp = v6340;

    // 0x1816dbb91: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v5968;

    // 0x1816dbb99: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v5817;

    // 0x1816dbba1: mov r8, qword ptr [r12 + 0x198]
    r8 = v6301;

    // 0x1816dbbe1: mov rsi, rdx
    rsi = v6424;

    // 0x1816dbbe4: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v5561;

    // 0x1816dbc0a: mov r10, rsi
    r10 = v6426;

    // 0x1816dbc32: mov rsi, r8
    rsi = v6366;

    // 0x1816dbc4e: sub rcx, rdx
    rcx = v6551;

    // 0x1816dbc54: add rax, rdx
    rax = v6567;

    // 0x1816dbc57: mov rdx, qword ptr [r12 + 0x170]
    rdx = v5981;

    // 0x1816dbc67: add rax, rcx
    rax = v6575;

    // 0x1816dbc6a: mov rcx, rdx
    rcx = v6583;

    // 0x1816dbc74: sub rcx, rdi
    rcx = t100;

    // 0x1816dbc7b: add rcx, rdi
    rcx = v6364;

    // 0x1816dbc7e: mov rdx, qword ptr [r12]
    rdx = v6280;

    // 0x1816dbc89: mov rdx, qword ptr [r12 + 8]
    rdx = v5525;

    // 0x1816dbc92: mov rdx, qword ptr [r12 + 0x38]
    rdx = v5531;

    // 0x1816dbc9e: mov rdx, qword ptr [r12 + 0x50]
    rdx = v5804;

    // 0x1816dbcaa: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5539;

    // 0x1816dbcb6: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5541;

    // 0x1816dbcc5: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v5547;

    // 0x1816dbcd1: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v5551;

    // 0x1816dbce0: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v5619;

    // 0x1816dbcef: mov rdx, qword ptr [r12 + 0x120]
    rdx = v5567;

    // 0x1816dbcfe: mov rdx, qword ptr [r12 + 0x138]
    rdx = v5571;

    // 0x1816dbd0d: mov rdx, qword ptr [r12 + 0x178]
    rdx = v5581;

    // 0x1816dbd1c: mov r8, qword ptr [r12 + 0x190]
    r8 = v5605;

    // 0x1816dbd54: mov rax, rcx
    rax = v6834;

    // 0x1816dbd67: mov rdx, rbx
    rdx = v6362;

    // 0x1816dbd6d: mov rdi, r11
    rdi = v6541;

    // 0x1816dbdd3: mov r13, r9
    r13 = v6990;

    // 0x1816dbddd: mov rcx, r13
    rcx = v7014;

    // 0x1816dbde4: mov r11, r13
    r11 = v7014;

    // 0x1816dbe05: mov r13, r9
    r13 = v6990;

    // 0x1816dbe0f: mov rcx, r13
    rcx = v7079;

    // 0x1816dbe16: mov r15, r13
    r15 = v7079;

    // 0x1816dbe34: mov r12, r9
    r12 = v6990;

    // 0x1816dbe42: mov rcx, r12
    rcx = v7148;

    // 0x1816dbe49: mov r13, r12
    r13 = v7148;

    // 0x1816dbe8b: mov rcx, r9
    rcx = v7229;

    // 0x1816dbe92: mov r13, r9
    r13 = v7229;

    // 0x1816dbedf: imul rsi, rax
    rsi = v6865;

    // 0x1816dbee3: mov r13, rax
    r13 = v7344;

    // 0x1816dbef9: mov r10, rdi
    r10 = v6883;

    // 0x1816dbf7a: mov r11, r14
    r11 = v7550;

    // 0x1816dc09d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6719;

    // 0x1816dc0a1: mov rax, rcx
    rax = v8133;

    // 0x1816dc0a4: mov rdi, r10
    rdi = v7388;

    // 0x1816dc0a7: sub rax, r10
    rax = t101;

    // 0x1816dc0b1: mov rdx, r10
    rdx = v8147;

    // 0x1816dc0b4: sub rdx, rcx
    rdx = t102;

    // 0x1816dc0b7: imul rdx, r13
    rdx = v8151;

    // 0x1816dc0bb: add rdx, rax
    rdx = t103;

    // 0x1816dc0c8: mov r12, qword ptr [rbp - 0x80]
    r12 = v6366;

    // 0x1816dc0d2: mov r13, r10
    r13 = v8147;

    // 0x1816dc0ef: mov r14, qword ptr [rbp - 0x20]
    r14 = v6583;

    // 0x1816dc0f3: mov r11, r14
    r11 = v8212;

    // 0x1816dc0f6: xor r11, r8
    r11 = v8210;

    // 0x1816dc0fd: mov rcx, r11
    rcx = v8223;

    // 0x1816dc104: mov rbx, r11
    rbx = v8223;

    // 0x1816dc118: mov r9, r14
    r9 = v8212;

    // 0x1816dc11b: mov r10, r14
    r10 = v8212;

    // 0x1816dc11e: xor r9, rax
    r9 = v8252;

    // 0x1816dc125: mov rcx, r9
    rcx = v8265;

    // 0x1816dc12c: mov r15, r9
    r15 = v8265;

    // 0x1816dc13d: mov rcx, rbx
    rcx = v8301;

    // 0x1816dc147: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6528;

    // 0x1816dc14f: mov r8, r13
    r8 = v8190;

    // 0x1816dc158: mov rdi, rcx
    rdi = v8305;

    // 0x1816dc17e: mov r9, r10
    r9 = v8256;

    // 0x1816dc181: xor r9, rax
    r9 = v8372;

    // 0x1816dc188: mov rcx, r9
    rcx = v8383;

    // 0x1816dc18f: mov r11, r9
    r11 = v8383;

    // 0x1816dc1c3: or rax, r14
    rax = v8352;

    // 0x1816dc1d4: mov r9, r10
    r9 = v8256;

    // 0x1816dc1d7: xor r9, rax
    r9 = v8486;

    // 0x1816dc1de: mov rcx, r9
    rcx = v8497;

    // 0x1816dc1e5: mov r14, r9
    r14 = v8497;

    // 0x1816dc221: imul rsi, rax
    rsi = v8202;

    // 0x1816dc235: mov rcx, qword ptr [rbp - 8]
    rcx = v6834;

    // 0x1816dc24e: mov r15, qword ptr [rbp - 0x70]
    r15 = v6875;

    // 0x1816dc255: sub rax, rsi
    rax = v8643;

    // 0x1816dc265: mov r11, qword ptr [rbp - 0x28]
    r11 = v7344;

    // 0x1816dc269: imul r8, r11
    r8 = v8629;

    // 0x1816dc277: mov r10, qword ptr [rbp - 0x18]
    r10 = v7371;

    // 0x1816dc27b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8115;

    // 0x1816dc28b: add rsi, r14
    rsi = v8683;

    // 0x1816dc28e: mov r8, rbx
    r8 = v8318;

    // 0x1816dc2a0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6990;

    // 0x1816dc2cc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6898;

    // 0x1816dc2d5: imul r13, r11
    r13 = v8775;

    // 0x1816dc2d9: mov r14, r11
    r14 = v8669;

    // 0x1816dc2df: mov rbx, r13
    rbx = v8813;

    // 0x1816dc2eb: mov r11, rdi
    r11 = v8800;

    // 0x1816dc301: mov r13, r8
    r13 = v8706;

    // 0x1816dc342: mov r8, rcx
    r8 = v8959;

    // 0x1816dc38c: mov rax, qword ptr [rbp - 8]
    rax = v6834;

    // 0x1816dc3b0: imul rdx, r14
    rdx = v9108;

    // 0x1816dc3d1: mov r10, rsi
    r10 = v9185;

    // 0x1816dc3de: mov rax, qword ptr [rbp - 0x38]
    rax = v6654;

    // 0x1816dc3e2: mov rdi, rax
    rdi = v9197;

    // 0x1816dc3e5: xor rdi, rsi
    rdi = v9195;

    // 0x1816dc3ec: mov rcx, rdi
    rcx = v9208;

    // 0x1816dc3f3: mov r8, rdi
    r8 = v9208;

    // 0x1816dc40f: mov r14, r8
    r14 = v9269;

    // 0x1816dc41c: mov r8, rax
    r8 = v9197;

    // 0x1816dc41f: xor r8, rsi
    r8 = v9275;

    // 0x1816dc426: mov rcx, r8
    rcx = v9286;

    // 0x1816dc42d: mov rdx, r8
    rdx = v9286;

    // 0x1816dc441: mov r10, rax
    r10 = v9197;

    // 0x1816dc444: xor r10, rdi
    r10 = v9315;

    // 0x1816dc44b: mov rcx, r10
    rcx = v9326;

    // 0x1816dc452: mov r11, r10
    r11 = v9326;

    // 0x1816dc4a4: mov rdi, rax
    rdi = v9197;

    // 0x1816dc4a7: xor rdi, rsi
    rdi = v9441;

    // 0x1816dc4ae: mov rcx, rdi
    rcx = v9452;

    // 0x1816dc4b5: mov r11, rdi
    r11 = v9452;

    // 0x1816dc4bc: shr r11, cl
    r11 = v9467;

    // 0x1816dc4f3: xor rax, rdi
    rax = v9544;

    // 0x1816dc4fa: mov rcx, rax
    rcx = v9553;

    // 0x1816dc501: mov r8, rax
    r8 = v9553;

    // 0x1816dc530: mov r11, rdx
    r11 = v9637;

    // 0x1816dc53d: mov r10, qword ptr [rbp - 0x20]
    r10 = v6583;

    // 0x1816dc541: mov rdi, r10
    rdi = v9643;

    // 0x1816dc544: xor rdi, rdx
    rdi = v9641;

    // 0x1816dc54b: mov rcx, rdi
    rcx = v9654;

    // 0x1816dc552: mov r8, rdi
    r8 = v9654;

    // 0x1816dc574: mov rdi, r10
    rdi = v9643;

    // 0x1816dc577: mov r14, r10
    r14 = v9643;

    // 0x1816dc57a: xor rdi, rsi
    rdi = v9712;

    // 0x1816dc581: mov rcx, rdi
    rcx = v9725;

    // 0x1816dc588: mov rdx, rdi
    rdx = v9725;

    // 0x1816dc58f: shr rdx, cl
    rdx = v9740;

    // 0x1816dc5a0: mov r10, qword ptr [rbp - 0x40]
    r10 = v6426;

    // 0x1816dc5b5: sub rsi, r13
    rsi = v9791;

    // 0x1816dc5dc: mov rax, r14
    rax = v9716;

    // 0x1816dc5df: mov r11, r14
    r11 = v9716;

    // 0x1816dc5e2: xor r11, r8
    r11 = v9831;

    // 0x1816dc5e9: mov rcx, r11
    rcx = v9844;

    // 0x1816dc5f0: mov r14, r11
    r14 = v9844;

    // 0x1816dc625: mov r14, rax
    r14 = v9833;

    // 0x1816dc628: xor r14, r11
    r14 = v9917;

    // 0x1816dc62f: mov rcx, r14
    rcx = v9928;

    // 0x1816dc636: mov r12, r14
    r12 = v9928;

    // 0x1816dc640: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9244;

    // 0x1816dc677: mov r12, rax
    r12 = v9833;

    // 0x1816dc67a: mov r11, rax
    r11 = v9833;

    // 0x1816dc67d: xor r11, r9
    r11 = v10005;

    // 0x1816dc684: mov rcx, r11
    rcx = v10018;

    // 0x1816dc68b: mov rax, r11
    rax = v10018;

    // 0x1816dc6b0: add rsi, r13
    rsi = v9765;

    // 0x1816dc6b3: mov rcx, rax
    rcx = v10083;

    // 0x1816dc6b6: sub rcx, rsi
    rcx = v10109;

    // 0x1816dc6c6: mov r9, qword ptr [rbp - 0x50]
    r9 = v8578;

    // 0x1816dc6db: mov r8, r12
    r8 = v10007;

    // 0x1816dc6de: xor r8, rdx
    r8 = v10149;

    // 0x1816dc6e5: mov rcx, r8
    rcx = v10160;

    // 0x1816dc6ec: mov rax, r8
    rax = v10160;

    // 0x1816dc709: add rdi, rsi
    rdi = v10101;

    // 0x1816dc70c: mov rcx, rax
    rcx = v10200;

    // 0x1816dc70f: sub rcx, rdi
    rcx = v10230;

    // 0x1816dc729: mov r8, rbx
    r8 = v8965;

    // 0x1816dc733: mov rcx, r8
    rcx = v10261;

    // 0x1816dc73a: mov rdx, r8
    rdx = v10261;

    // 0x1816dc748: add r11, rdi
    r11 = v10222;

    // 0x1816dc752: mov rsi, rbx
    rsi = v8965;

    // 0x1816dc766: mov rcx, rsi
    rcx = v10324;

    // 0x1816dc76d: mov r8, rsi
    r8 = v10324;

    // 0x1816dc798: mov r8, rbx
    r8 = v8965;

    // 0x1816dc7a2: mov rcx, r8
    rcx = v10391;

    // 0x1816dc7a9: mov r9, r8
    r9 = v10391;

    // 0x1816dc7db: mov rcx, rbx
    rcx = v10456;

    // 0x1816dc7e2: mov r9, rbx
    r9 = v10456;

    // 0x1816dc806: mov r14, qword ptr [rbp - 0x80]
    r14 = v6366;

    // 0x1816dc80d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6528;

    // 0x1816dc81e: mov rcx, rax
    rcx = v10532;

    // 0x1816dc821: sub rcx, r11
    rcx = v10534;

    // 0x1816dc82c: mov r13, r8
    r13 = v10544;

    // 0x1816dc831: mov r9, rdi
    r9 = v10523;

    // 0x1816dc845: sub r8, rdi
    r8 = v10565;

    // 0x1816dc85f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7344;

    // 0x1816dc86b: add rdi, r8
    rdi = v10577;

    // 0x1816dc86e: sub rax, rdi
    rax = v10532;

    // 0x1816dc871: add r11, qword ptr [rbp - 0xb8]
    r11 = v6641;

    // 0x1816dc878: add r11, rcx
    r11 = v10642;

    // 0x1816dc87b: add r11, r8
    r11 = v10650;

    // 0x1816dc88f: add r11, rax
    r11 = v10672;

    // 0x1816dc896: mov rax, qword ptr [rbp - 0xd0]
    rax = v9428;

    // 0x1816dc8a5: mov r15, qword ptr [rbp - 0x50]
    r15 = v10131;

    // 0x1816dc8a9: mov rsi, r15
    rsi = v10724;

    // 0x1816dc8c2: add rcx, r12
    rcx = v10007;

    // 0x1816dc8e1: mov rsi, r14
    rsi = v10519;

    // 0x1816dc8e7: sub rcx, r12
    rcx = v10778;

    // 0x1816dc8f6: mov rcx, r10
    rcx = v10575;

    // 0x1816dc8f9: mov r9, r13
    r9 = v10550;

    // 0x1816dc903: or rcx, r13
    rcx = v10550;

    // 0x1816dc906: mov r12, qword ptr [rbp - 0x18]
    r12 = v10054;

    // 0x1816dc90a: mov r8, r12
    r8 = v10837;

    // 0x1816dc90d: mov r10, qword ptr [rbp - 0x30]
    r10 = v9773;

    // 0x1816dc911: or r8, r10
    r8 = v10841;

    // 0x1816dc914: mov r11, rdx
    r11 = v10619;

    // 0x1816dc917: or rdx, rcx
    rdx = v10830;

    // 0x1816dc91e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6364;

    // 0x1816dc925: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6719;

    // 0x1816dc929: sub rdi, rdx
    rdi = t104;

    // 0x1816dc934: or r8, r15
    r8 = v10724;

    // 0x1816dc94f: mov r9, qword ptr [rbp - 0x110]
    r9 = v6745;

    // 0x1816dc95e: add r14, r9
    r14 = v10933;

    // 0x1816dc961: sub r9, rdx
    r9 = t105;

    // 0x1816dc964: sub r9, r8
    r9 = v10951;

    // 0x1816dc972: mov rdi, rcx
    rdi = v10830;

    // 0x1816dc975: or rdi, r10
    rdi = v10841;

    // 0x1816dc978: mov rax, r15
    rax = v10724;

    // 0x1816dc97b: or rax, r12
    rax = v10837;

    // 0x1816dc97e: mov r15, qword ptr [rbp - 8]
    r15 = v9624;

    // 0x1816dc982: or r15, rax
    r15 = v11005;

    // 0x1816dc989: or r15, rdi
    r15 = v11007;

    // 0x1816dc98c: or r15, r11
    r15 = v11025;

    // 0x1816dc999: imul rcx, r15
    rcx = v11039;

    // 0x1816dc9aa: imul r15, qword ptr [rbp - 0x118]
    r15 = v6667;

    // 0x1816dc9b2: mov r12, qword ptr [rbp - 0x108]
    r12 = v6243;

    // 0x1816dc9b9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10680;

    // 0x1816dc9e0: xor r15, qword ptr [rbp - 0xa8]
    r15 = t106;

    // 0x1816dc9e7: mov rdx, r15
    rdx = v11104;

    // 0x1816dc9ea: mov r10, qword ptr [rbp - 0x38]
    r10 = v9683;

    // 0x1816dca00: add rcx, r15
    rcx = v11104;

    // 0x1816dca03: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6693;

    // 0x1816dca0a: sub rsi, r15
    rsi = t107;

    // 0x1816dca1b: add r15, rsi
    r15 = v11135;

    // 0x1816dca1e: or rax, rdi
    rax = v10989;

    // 0x1816dca21: or rax, r11
    rax = v10850;

    // 0x1816dca24: mov rdi, r11
    rdi = v10850;

    // 0x1816dca2b: add rax, rcx
    rax = v11125;

    // 0x1816dca4b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6680;

    // 0x1816dca77: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6706;

    // 0x1816dca7e: imul rcx, rsi
    rcx = t108;

    // 0x1816dca82: sub rsi, rax
    rsi = t109;

    // 0x1816dca85: sub rsi, rdx
    rsi = v11251;

    // 0x1816dca92: add rsi, r15
    rsi = t110;

    // 0x1816dca95: mov r11, qword ptr [rbp - 0x78]
    r11 = v10843;

    // 0x1816dca9d: sub rcx, rax
    rcx = t111;

    // 0x1816dcaa0: sub rcx, rdx
    rcx = v11283;

    // 0x1816dcaa3: sub rcx, r11
    rcx = v11291;

    // 0x1816dcaa6: add rcx, r15
    rcx = t112;

    // 0x1816dcaa9: mov r10, qword ptr [rbp - 0x50]
    r10 = v10131;

    // 0x1816dcab1: sub rsi, r11
    rsi = v11269;

    // 0x1816dcab4: sub rsi, rcx
    rsi = v11321;

    // 0x1816dcabc: add rax, rdx
    rax = v11235;

    // 0x1816dcabf: add rax, r11
    rax = v11341;

    // 0x1816dcac2: add rax, rcx
    rax = v11349;

    // 0x1816dcad2: add rcx, rsi
    rcx = v11367;

    // 0x1816dcadd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10874;

    // 0x1816dcae1: sub rcx, r8
    rcx = v11394;

    // 0x1816dcae4: mov r11, qword ptr [rbp - 0x98]
    r11 = v6364;

    // 0x1816dcaeb: lea rax, [r8 + r11]
    rax = v11404;

    // 0x1816dcaef: add rax, r9
    rax = v11406;

    // 0x1816dcaf2: sub rcx, r9
    rcx = v11396;

    // 0x1816dcaf5: mov r15, rdi
    r15 = v11171;

    // 0x1816dcafc: add rcx, rax
    rcx = v11408;

    // 0x1816dcb07: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8561;

    // 0x1816dcb0e: or rcx, qword ptr [rbp - 0x100]
    rcx = v8359;

    // 0x1816dcb15: mov rax, qword ptr [rbp - 0xb0]
    rax = v6394;

    // 0x1816dcb1c: or rax, qword ptr [rbp - 0xf8]
    rax = v11458;

    // 0x1816dcb23: or rax, rcx
    rax = v11460;

    // 0x1816dcb26: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6732;

    // 0x1816dcb2d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8712;

    // 0x1816dcb34: sub rsi, rdi
    rsi = t113;

    // 0x1816dcb37: or rax, r15
    rax = v11467;

    // 0x1816dcb3a: imul rsi, rax
    rsi = v11478;

    // 0x1816dcb3e: mov rcx, rax
    rcx = v11486;

    // 0x1816dcb41: add rsi, rdi
    rsi = t114;

    // 0x1816dcb5e: imul rax, rcx
    rax = v11529;

    // 0x1816dcb6f: imul rcx, r11
    rcx = v11404;

    // 0x1816dcb85: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6428;

    // 0x1816dcb94: add rax, rcx
    rax = v11562;

    // 0x1816dcba9: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6758;

    // 0x1816dcbb0: imul rax, rcx
    rax = t115;

    // 0x1816dcbb8: add rax, rcx
    rax = v11593;

    // 0x1816dcbcd: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6771;

    // 0x1816dcbd4: imul rax, rcx
    rax = t116;

    // 0x1816dcbdc: add rax, rcx
    rax = v11624;

    // 0x1816dcbf6: add rbx, rax
    rbx = v11655;

    // 0x1816dcbf9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10785;

    // 0x1816dcbfd: add rcx, rax
    rcx = v11667;

    // 0x1816dcc00: mov rax, rbx
    rax = v11659;

    // 0x1816dcc03: mov r11, qword ptr [rbp - 0xc0]
    r11 = v10550;

    // 0x1816dcc0e: sub rcx, rax
    rcx = v11669;

    // 0x1816dcc11: mov rdx, rcx
    rdx = v11685;

    // 0x1816dcc21: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10749;

    // 0x1816dcc25: add rdx, rax
    rdx = v11681;

    // 0x1816dcc28: sub rbx, rax
    rbx = v11659;

    // 0x1816dcc2b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10575;

    // 0x1816dcc36: add rdx, rcx
    rdx = v11725;

    // 0x1816dcc39: sub rbx, rcx
    rbx = v11715;

    // 0x1816dcc40: add rbx, rdx
    rbx = v11729;

    // 0x1816dcc4b: mov rdx, r10
    rdx = v11315;

    // 0x1816dcc4e: mov r13, r10
    r13 = v11315;

    // 0x1816dcc51: mov r9, qword ptr [rbp - 0x140]
    r9 = v6784;

    // 0x1816dcc78: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8800;

    // 0x1816dcc81: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8696;

    // 0x1816dcc8d: mov r10, rsi
    r10 = v11790;

    // 0x1816dcc92: mov rsi, rdi
    rsi = v11803;

    // 0x1816dcc98: add rax, r9
    rax = v11772;

    // 0x1816dcc9b: mov rdx, rcx
    rdx = v11786;

    // 0x1816dcc9e: sub rdx, r9
    rdx = t117;

    // 0x1816dccc3: or rsi, r8
    rsi = v11884;

    // 0x1816dcce2: add rdi, rdx
    rdi = t118;

    // 0x1816dcce5: add r8, rdx
    r8 = t119;

    // 0x1816dccf2: imul rdx, r9
    rdx = t120;

    // 0x1816dccf6: add rdx, rcx
    rdx = v11935;

    // 0x1816dccf9: mov rbx, r11
    rbx = v11679;

    // 0x1816dcd00: add rax, rdi
    rax = v11831;

    // 0x1816dcd03: sub r8, rdi
    r8 = v11925;

    // 0x1816dcd06: sub rdx, rdi
    rdx = v11939;

    // 0x1816dcd0d: add rax, r8
    rax = v11953;

    // 0x1816dcd10: sub rdx, r8
    rdx = v11969;

    // 0x1816dcd17: add rdx, rax
    rdx = v11981;

    // 0x1816dcd30: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6797;

    // 0x1816dcd3b: mov r9, qword ptr [rbp - 0x30]
    r9 = v9773;

    // 0x1816dcd3f: mov r10, qword ptr [rbp - 8]
    r10 = v11007;

    // 0x1816dcd43: or r10, r9
    r10 = v12032;

    // 0x1816dcd46: imul r10, rdi
    r10 = v12024;

    // 0x1816dcd6d: mov r8, qword ptr [rbp - 0x48]
    r8 = v9244;

    // 0x1816dcda2: add rax, rdx
    rax = v12053;

    // 0x1816dcda5: sub rsi, rdx
    rsi = v12099;

    // 0x1816dcda8: sub r10, rdx
    r10 = v12061;

    // 0x1816dcdab: mov rdx, r10
    rdx = v12133;

    // 0x1816dcdb5: add rax, rsi
    rax = v12117;

    // 0x1816dcdb8: sub rdx, rsi
    rdx = v12143;

    // 0x1816dcdbf: add rdx, rax
    rdx = v12155;

    // 0x1816dcdd4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9377;

    // 0x1816dcddf: add rax, rcx
    rax = v12196;

    // 0x1816dcde2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10083;

    // 0x1816dcdf9: mov r8, qword ptr [rbp - 0x18]
    r8 = v10054;

    // 0x1816dce01: add rcx, rax
    rcx = v12210;

    // 0x1816dce04: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10200;

    // 0x1816dce1c: add rax, rcx
    rax = v12244;

    // 0x1816dce29: mov rdx, rcx
    rdx = v12284;

    // 0x1816dce33: lea rsi, [rax + rdx]
    rsi = v12276;

    // 0x1816dce48: add rsi, rdi
    rsi = v12300;

    // 0x1816dce55: add rax, rdx
    rax = v12332;

    // 0x1816dce58: add rax, rdi
    rax = v12340;

    // 0x1816dce6c: add rdx, rcx
    rdx = v12358;

    // 0x1816dce81: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9683;

    // 0x1816dcea1: add rdx, rcx
    rdx = v12403;

    // 0x1816dcea8: sub rcx, rdx
    rcx = v12399;

    // 0x1816dceb5: add rsi, rcx
    rsi = v12425;

    // 0x1816dcebc: sub rcx, rsi
    rcx = v12417;

    // 0x1816dcec9: add rdi, rcx
    rdi = v12447;

    // 0x1816dced0: sub rcx, rdi
    rcx = v12439;

    // 0x1816dcedd: lea r9, [rcx + r8]
    r9 = v12469;

    // 0x1816dcee5: sub rcx, r9
    rcx = v12461;

    // 0x1816dcef2: add r10, rcx
    r10 = v12485;

    // 0x1816dcf00: sub rcx, r10
    rcx = v12477;

    // 0x1816dcf03: add rcx, r8
    rcx = v12469;

    // 0x1816dcf0a: add rax, qword ptr [rbp - 0xa0]
    rax = v6680;

    // 0x1816dcf11: add rax, rdx
    rax = v12527;

    // 0x1816dcf14: add rax, rsi
    rax = v12535;

    // 0x1816dcf17: add rax, rdi
    rax = v12543;

    // 0x1816dcf1a: add rax, r9
    rax = v12551;

    // 0x1816dcf1d: add rax, r10
    rax = v12559;

    // 0x1816dcf20: add rax, rcx
    rax = v12567;

    // 0x1816dcf3b: pop rbp
    rbp = v5581;

    // 0x1803b8783: mov rsp, r12
    rsp = v11059;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5525;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11055;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11177;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11375;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5543;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11430;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11499;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10943;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11545;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11572;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11603;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11634;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11749;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12001;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12175;

    // 0x180198963: mov rdi, rcx
    rdi = v12641;

    // 0x180198970: mov r8, rcx
    r8 = v12641;

    // 0x180198973: imul r8, rax
    r8 = t121;

    // 0x180198977: mov r14, r8
    r14 = v12779;

    // 0x18019897a: shr r14, 0x20
    r14 = t122;

    // 0x18019897e: mov rcx, r8
    rcx = v12779;

    // 0x180198981: shr rcx, 0x3c
    rcx = t123;

    // 0x180198985: shr r14, cl
    r14 = t124;

    // 0x180198988: mov rsi, rdx
    rsi = v12643;

    // 0x18019898b: xor r14, r8
    r14 = t125;

    // 0x18019898e: imul r14, rax
    r14 = t126;

    // 0x180198992: xor r14, rdi
    r14 = t127;

    // 0x18019899f: imul rax, r14
    rax = t128;

    // 0x1801989aa: neg rax
    rax = t129;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t130;

    // 0x1801989c6: neg rax
    rax = t131;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t132;

    // 0x1801989e2: neg rax
    rax = t133;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t134;

    // 0x180198a01: xor r8, rdi
    r8 = t135;

    // 0x180198a04: xor r8, rax
    r8 = t136;

    // 0x180198a11: imul rax, r14
    rax = t137;

    // 0x180198a1c: sub r9, rax
    r9 = t138;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t139;
    *(uint8_t*)0x7fff001fee4e = t140;
    *(uint8_t*)0x7fff001fee4d = t141;
    *(uint8_t*)0x7fff001fee4c = t142;
    *(uint8_t*)0x7fff001fee4b = t143;
    *(uint8_t*)0x7fff001fee4a = t144;
    *(uint8_t*)0x7fff001fee49 = t145;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t146;
    *(uint8_t*)0x7fff001fee7e = t147;
    *(uint8_t*)0x7fff001fee7d = t148;
    *(uint8_t*)0x7fff001fee7c = t149;
    *(uint8_t*)0x7fff001fee7b = t150;
    *(uint8_t*)0x7fff001fee7a = t151;
    *(uint8_t*)0x7fff001fee79 = t152;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t160;
    *(uint8_t*)0x7fff001feebe = t161;
    *(uint8_t*)0x7fff001feebd = t162;
    *(uint8_t*)0x7fff001feebc = t163;
    *(uint8_t*)0x7fff001feebb = t164;
    *(uint8_t*)0x7fff001feeba = t165;
    *(uint8_t*)0x7fff001feeb9 = t166;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t167;
    *(uint8_t*)0x7fff001feec6 = t168;
    *(uint8_t*)0x7fff001feec5 = t169;
    *(uint8_t*)0x7fff001feec4 = t170;
    *(uint8_t*)0x7fff001feec3 = t171;
    *(uint8_t*)0x7fff001feec2 = t172;
    *(uint8_t*)0x7fff001feec1 = t173;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t174;
    *(uint8_t*)0x7fff001feee6 = t175;
    *(uint8_t*)0x7fff001feee5 = t176;
    *(uint8_t*)0x7fff001feee4 = t177;
    *(uint8_t*)0x7fff001feee3 = t178;
    *(uint8_t*)0x7fff001feee2 = t179;
    *(uint8_t*)0x7fff001feee1 = t180;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t181;
    *(uint8_t*)0x7fff001feefe = t182;
    *(uint8_t*)0x7fff001feefd = t183;
    *(uint8_t*)0x7fff001feefc = t184;
    *(uint8_t*)0x7fff001feefb = t185;
    *(uint8_t*)0x7fff001feefa = t186;
    *(uint8_t*)0x7fff001feef9 = t187;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t188;
    *(uint8_t*)0x7fff001fef0e = t189;
    *(uint8_t*)0x7fff001fef0d = t190;
    *(uint8_t*)0x7fff001fef0c = t191;
    *(uint8_t*)0x7fff001fef0b = t192;
    *(uint8_t*)0x7fff001fef0a = t193;
    *(uint8_t*)0x7fff001fef09 = t194;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t195;
    *(uint8_t*)0x7fff001fef36 = t196;
    *(uint8_t*)0x7fff001fef35 = t197;
    *(uint8_t*)0x7fff001fef34 = t198;
    *(uint8_t*)0x7fff001fef33 = t199;
    *(uint8_t*)0x7fff001fef32 = t200;
    *(uint8_t*)0x7fff001fef31 = t201;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t202;
    *(uint8_t*)0x7fff001fef66 = t203;
    *(uint8_t*)0x7fff001fef65 = t204;
    *(uint8_t*)0x7fff001fef64 = t205;
    *(uint8_t*)0x7fff001fef63 = t206;
    *(uint8_t*)0x7fff001fef62 = t207;
    *(uint8_t*)0x7fff001fef61 = t208;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t209;
    *(uint8_t*)0x7fff001fef7e = t210;
    *(uint8_t*)0x7fff001fef7d = t211;
    *(uint8_t*)0x7fff001fef7c = t212;
    *(uint8_t*)0x7fff001fef7b = t213;
    *(uint8_t*)0x7fff001fef7a = t214;
    *(uint8_t*)0x7fff001fef79 = t215;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t216;
    *(uint8_t*)0x7fff001fefbe = t217;
    *(uint8_t*)0x7fff001fefbd = t218;
    *(uint8_t*)0x7fff001fefbc = t219;
    *(uint8_t*)0x7fff001fefbb = t220;
    *(uint8_t*)0x7fff001fefba = t221;
    *(uint8_t*)0x7fff001fefb9 = t222;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c169f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e83977: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e83985: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180e8399a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1806f7065: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806f7089: cmp r15, rax
    *(bytes<0>*)<sym> = 0x403f814f99eeb49e;

    // 0x1806f719b: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t223;
    *(uint8_t*)0x7fff001fee16 = t224;
    *(uint8_t*)0x7fff001fee15 = t225;
    *(uint8_t*)0x7fff001fee14 = t226;
    *(uint8_t*)0x7fff001fee13 = t227;
    *(uint8_t*)0x7fff001fee12 = t228;
    *(uint8_t*)0x7fff001fee11 = t229;
    *(uint64_t*)0x7fff001fee10 = v3014;

    // 0x1806f71cb: cmp rbx, rcx
    *(bytes<0>*)<sym> = t230;

    // 0x1806f71d2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3174;

    // 0x1806f71db: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t231;
    *(uint8_t*)0x7fff001fedbe = t232;
    *(uint8_t*)0x7fff001fedbd = t233;
    *(uint8_t*)0x7fff001fedbc = t234;
    *(uint8_t*)0x7fff001fedbb = t235;
    *(uint8_t*)0x7fff001fedba = t236;
    *(uint8_t*)0x7fff001fedb9 = t237;
    *(uint64_t*)0x7fff001fedb8 = v3187;

    // 0x1806f71e9: and r10d, edx
    *(bytes<0>*)<sym> = t238;

    // 0x1806f71fa: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t239;
    *(uint8_t*)0x7fff001fed9e = t240;
    *(uint8_t*)0x7fff001fed9d = t241;
    *(uint8_t*)0x7fff001fed9c = t242;
    *(uint8_t*)0x7fff001fed9b = t243;
    *(uint8_t*)0x7fff001fed9a = t244;
    *(uint8_t*)0x7fff001fed99 = t245;
    *(uint64_t*)0x7fff001fed98 = v3205;

    // 0x1806f7206: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t246;
    *(uint8_t*)0x7fff001fed7e = t247;
    *(uint8_t*)0x7fff001fed7d = t248;
    *(uint8_t*)0x7fff001fed7c = t249;
    *(uint8_t*)0x7fff001fed7b = t250;
    *(uint8_t*)0x7fff001fed7a = t251;
    *(uint8_t*)0x7fff001fed79 = t252;
    *(uint64_t*)0x7fff001fed78 = v3229;

    // 0x1806f7212: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t253;
    *(uint8_t*)0x7fff001fedb6 = t254;
    *(uint8_t*)0x7fff001fedb5 = t255;
    *(uint8_t*)0x7fff001fedb4 = t256;
    *(uint8_t*)0x7fff001fedb3 = t257;
    *(uint8_t*)0x7fff001fedb2 = t258;
    *(uint8_t*)0x7fff001fedb1 = t259;
    *(uint64_t*)0x7fff001fedb0 = v3248;

    // 0x1806f721e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t260;
    *(uint8_t*)0x7fff001fee1e = t261;
    *(uint8_t*)0x7fff001fee1d = t262;
    *(uint8_t*)0x7fff001fee1c = t263;
    *(uint8_t*)0x7fff001fee1b = t264;
    *(uint8_t*)0x7fff001fee1a = t265;
    *(uint8_t*)0x7fff001fee19 = t266;
    *(uint64_t*)0x7fff001fee18 = v3261;

    // 0x1806f722a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t267;
    *(uint8_t*)0x7fff001fedc6 = t268;
    *(uint8_t*)0x7fff001fedc5 = t269;
    *(uint8_t*)0x7fff001fedc4 = t270;
    *(uint8_t*)0x7fff001fedc3 = t271;
    *(uint8_t*)0x7fff001fedc2 = t272;
    *(uint8_t*)0x7fff001fedc1 = t273;
    *(uint64_t*)0x7fff001fedc0 = v3274;

    // 0x1806f7236: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t274;
    *(uint8_t*)0x7fff001fed8e = t275;
    *(uint8_t*)0x7fff001fed8d = t276;
    *(uint8_t*)0x7fff001fed8c = t277;
    *(uint8_t*)0x7fff001fed8b = t278;
    *(uint8_t*)0x7fff001fed8a = t279;
    *(uint8_t*)0x7fff001fed89 = t280;
    *(uint64_t*)0x7fff001fed88 = v3287;

    // 0x1806f7245: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t281;
    *(uint8_t*)0x7fff001fedae = t282;
    *(uint8_t*)0x7fff001fedad = t283;
    *(uint8_t*)0x7fff001fedac = t284;
    *(uint8_t*)0x7fff001fedab = t285;
    *(uint8_t*)0x7fff001fedaa = t286;
    *(uint8_t*)0x7fff001feda9 = t287;
    *(uint64_t*)0x7fff001feda8 = v3300;

    // 0x1806f725c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3315;

    // 0x1806f726b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x6e;
    *(uint8_t*)0x7fff001feda6 = 0xed;
    *(uint8_t*)0x7fff001feda5 = 0x10;
    *(uint8_t*)0x7fff001feda4 = 0x5b;
    *(uint64_t*)0x7fff001feda0 = v3328;

    // 0x1806f7279: mov qword ptr [r8 + rbx], r9
    *(uint64_t*)0x7fff001fed70 = v2924;

    // 0x1806f729a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2828;

    // 0x1806f7320: mov dword ptr [rsi + rbx], edx
    *(uint32_t*)0x7fff001fed70 = 0xe760d976;

    // 0x1806f732d: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t288;
    *(uint8_t*)0x7fff001fed96 = t289;
    *(uint8_t*)0x7fff001fed95 = t290;
    *(uint8_t*)0x7fff001fed94 = t291;
    *(uint8_t*)0x7fff001fed93 = t292;
    *(uint8_t*)0x7fff001fed92 = t293;
    *(uint8_t*)0x7fff001fed91 = t294;
    *(uint64_t*)0x7fff001fed90 = v3547;

    // 0x1806f734f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb3495c72c12e6119;

    // 0x1806f7362: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb3495c72c12e611a;

    // 0x1806f73f9: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3763;

    // 0x1806f7414: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3803;

    // 0x1806f741d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3823;

    // 0x1806f747c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3940;

    // 0x1806f74b2: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4004;

    // 0x1806f75e1: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2673;

    // 0x1806f75e5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8dfb68baf040f374;

    // 0x1806f765f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t295;
    *(uint8_t*)0x7fff001fede6 = t296;
    *(uint8_t*)0x7fff001fede5 = t297;
    *(uint8_t*)0x7fff001fede4 = t298;
    *(uint8_t*)0x7fff001fede3 = t299;
    *(uint8_t*)0x7fff001fede2 = t300;
    *(uint8_t*)0x7fff001fede1 = t301;
    *(uint64_t*)0x7fff001fede0 = v4534;

    // 0x1806f766a: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4290;

    // 0x1806f76c7: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4400;

    // 0x1806f7717: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4788;

    // 0x1806f7722: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4810;

    // 0x1806f7760: mov ecx, r15d
    *(bytes<0>*)<sym> = t302;

    // 0x1806f7763: and ecx, edx
    *(bytes<0>*)<sym> = t303;

    // 0x1806f7765: lea r11d, [r14 + r15]
    *(bytes<0>*)<sym> = t302;

    // 0x1806f7769: and r11d, edx
    *(bytes<0>*)<sym> = t304;

    // 0x1806f777a: mov edi, eax
    *(bytes<0>*)<sym> = t305;

    // 0x1806f777c: and edi, edx
    *(bytes<0>*)<sym> = t306;

    // 0x1806f7781: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f778b: add eax, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x1806f778d: and edx, eax
    *(bytes<0>*)<sym> = t307;

    // 0x1806f779e: add r15d, r14d
    *(bytes<0>*)<sym> = t308;

    // 0x1806f77a3: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f77ad: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t309;
    *(uint8_t*)0x7fff001fee46 = t310;
    *(uint8_t*)0x7fff001fee45 = t311;
    *(uint8_t*)0x7fff001fee44 = t312;
    *(uint8_t*)0x7fff001fee43 = t313;
    *(uint8_t*)0x7fff001fee42 = t314;
    *(uint8_t*)0x7fff001fee41 = t315;
    *(uint64_t*)0x7fff001fee40 = v5052;

    // 0x1806f77b4: mov qword ptr [rcx + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v5065;

    // 0x1806f77b8: mov qword ptr [rcx + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t316;
    *(uint8_t*)0x7fff001fee7e = t317;
    *(uint8_t*)0x7fff001fee7d = t318;
    *(uint8_t*)0x7fff001fee7c = t319;
    *(uint8_t*)0x7fff001fee7b = t320;
    *(uint8_t*)0x7fff001fee7a = t321;
    *(uint8_t*)0x7fff001fee79 = t322;
    *(uint64_t*)0x7fff001fee78 = v4632;

    // 0x1806f77bc: mov qword ptr [rcx + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v4701;

    // 0x1806f77c0: mov qword ptr [rcx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t323;
    *(uint8_t*)0x7fff001feec6 = t324;
    *(uint8_t*)0x7fff001feec5 = t325;
    *(uint8_t*)0x7fff001feec4 = t326;
    *(uint8_t*)0x7fff001feec3 = t327;
    *(uint8_t*)0x7fff001feec2 = t328;
    *(uint8_t*)0x7fff001feec1 = t329;
    *(uint64_t*)0x7fff001feec0 = v4759;

    // 0x1806f77c7: mov qword ptr [rcx + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t330;
    *(uint8_t*)0x7fff001feee6 = t331;
    *(uint8_t*)0x7fff001feee5 = t332;
    *(uint8_t*)0x7fff001feee4 = t333;
    *(uint8_t*)0x7fff001feee3 = t334;
    *(uint8_t*)0x7fff001feee2 = t335;
    *(uint8_t*)0x7fff001feee1 = t336;
    *(uint64_t*)0x7fff001feee0 = v4895;

    // 0x1806f77d6: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f783d: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t337;
    *(uint8_t*)0x7fff001fef36 = t338;
    *(uint8_t*)0x7fff001fef35 = t339;
    *(uint8_t*)0x7fff001fef34 = t340;
    *(uint8_t*)0x7fff001fef33 = t341;
    *(uint8_t*)0x7fff001fef32 = t342;
    *(uint8_t*)0x7fff001fef31 = t343;
    *(uint64_t*)0x7fff001fef30 = v5237;

    // 0x1806f7864: mov qword ptr [r8 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v5270;

    // 0x1806f78b5: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t344;
    *(uint8_t*)0x7fff001fefde = t345;
    *(uint8_t*)0x7fff001fefdd = t346;
    *(uint8_t*)0x7fff001fefdc = t347;
    *(uint8_t*)0x7fff001fefdb = t348;
    *(uint8_t*)0x7fff001fefda = t349;
    *(uint8_t*)0x7fff001fefd9 = t350;
    *(uint64_t*)0x7fff001fefd8 = v5363;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t351;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5525;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v5603;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v5679;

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
    *(uint8_t*)0x7fff001fee7f = t352;
    *(uint8_t*)0x7fff001fee7e = t353;
    *(uint8_t*)0x7fff001fee7d = t354;
    *(uint8_t*)0x7fff001fee7c = t355;
    *(uint8_t*)0x7fff001fee7b = t356;
    *(uint8_t*)0x7fff001fee7a = t357;
    *(uint8_t*)0x7fff001fee79 = t358;
    *(uint64_t*)0x7fff001fee78 = v5531;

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
    *(uint64_t*)0x7fff001fee28 = v5693;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
    *(uint64_t*)0x7fff001fee20 = v5559;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v5804;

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
    *(uint64_t*)0x7fff001feeb8 = v5539;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t366;
    *(uint8_t*)0x7fff001feec6 = t367;
    *(uint8_t*)0x7fff001feec5 = t368;
    *(uint8_t*)0x7fff001feec4 = t369;
    *(uint8_t*)0x7fff001feec3 = t370;
    *(uint8_t*)0x7fff001feec2 = t371;
    *(uint8_t*)0x7fff001feec1 = t372;
    *(uint64_t*)0x7fff001feec0 = v5541;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5543;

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
    *(uint8_t*)0x7fff001feee7 = t373;
    *(uint8_t*)0x7fff001feee6 = t374;
    *(uint8_t*)0x7fff001feee5 = t375;
    *(uint8_t*)0x7fff001feee4 = t376;
    *(uint8_t*)0x7fff001feee3 = t377;
    *(uint8_t*)0x7fff001feee2 = t378;
    *(uint8_t*)0x7fff001feee1 = t379;
    *(uint64_t*)0x7fff001feee0 = v5547;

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
    *(uint8_t*)0x7fff001feeff = t380;
    *(uint8_t*)0x7fff001feefe = t381;
    *(uint8_t*)0x7fff001feefd = t382;
    *(uint8_t*)0x7fff001feefc = t383;
    *(uint8_t*)0x7fff001feefb = t384;
    *(uint8_t*)0x7fff001feefa = t385;
    *(uint8_t*)0x7fff001feef9 = t386;
    *(uint64_t*)0x7fff001feef8 = v5551;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v5820;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v5968;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v5619;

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
    *(uint8_t*)0x7fff001fef37 = t387;
    *(uint8_t*)0x7fff001fef36 = t388;
    *(uint8_t*)0x7fff001fef35 = t389;
    *(uint8_t*)0x7fff001fef34 = t390;
    *(uint8_t*)0x7fff001fef33 = t391;
    *(uint8_t*)0x7fff001fef32 = t392;
    *(uint8_t*)0x7fff001fef31 = t393;
    *(uint64_t*)0x7fff001fef30 = v5817;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v5561;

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
    *(uint8_t*)0x7fff001fef67 = t394;
    *(uint8_t*)0x7fff001fef66 = t395;
    *(uint8_t*)0x7fff001fef65 = t396;
    *(uint8_t*)0x7fff001fef64 = t397;
    *(uint8_t*)0x7fff001fef63 = t398;
    *(uint8_t*)0x7fff001fef62 = t399;
    *(uint8_t*)0x7fff001fef61 = t400;
    *(uint64_t*)0x7fff001fef60 = v5567;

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
    *(uint8_t*)0x7fff001fef7f = t401;
    *(uint8_t*)0x7fff001fef7e = t402;
    *(uint8_t*)0x7fff001fef7d = t403;
    *(uint8_t*)0x7fff001fef7c = t404;
    *(uint8_t*)0x7fff001fef7b = t405;
    *(uint8_t*)0x7fff001fef7a = t406;
    *(uint8_t*)0x7fff001fef79 = t407;
    *(uint64_t*)0x7fff001fef78 = v5571;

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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v5981;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t408;
    *(uint8_t*)0x7fff001fefbe = t409;
    *(uint8_t*)0x7fff001fefbd = t410;
    *(uint8_t*)0x7fff001fefbc = t411;
    *(uint8_t*)0x7fff001fefbb = t412;
    *(uint8_t*)0x7fff001fefba = t413;
    *(uint8_t*)0x7fff001fefb9 = t414;
    *(uint64_t*)0x7fff001fefb8 = v5581;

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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v5605;

    // 0x1803ac6c2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6247;

    // 0x18009d52f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6280;

    // 0x18009d540: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6301;

    // 0x1816dbb86: push rbp
    *(uint8_t*)0x7fff001fee37 = t408;
    *(uint8_t*)0x7fff001fee36 = t409;
    *(uint8_t*)0x7fff001fee35 = t410;
    *(uint8_t*)0x7fff001fee34 = t411;
    *(uint8_t*)0x7fff001fee33 = t412;
    *(uint8_t*)0x7fff001fee32 = t413;
    *(uint8_t*)0x7fff001fee31 = t414;
    *(uint64_t*)0x7fff001fee30 = v5581;

    // 0x1816dbbc2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xea7cc507fc97e381;

    // 0x1816dbbc8: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v6394;

    // 0x1816dbbdb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xea7cc507fc97e382;

    // 0x1816dbbec: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v6428;

    // 0x1816dbc0d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6426;

    // 0x1816dbc1b: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x5287390378b11627;

    // 0x1816dbc2f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x5287390378b11628;

    // 0x1816dbc35: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x2e;
    *(uint8_t*)0x7fff001fedb6 = 0x3d;
    *(uint8_t*)0x7fff001fedb5 = 0x6e;
    *(uint8_t*)0x7fff001fedb4 = 0x47;
    *(uint8_t*)0x7fff001fedb3 = 0x74;
    *(uint8_t*)0x7fff001fedb2 = 0xa8;
    *(uint8_t*)0x7fff001fedb1 = 0x8;
    *(uint64_t*)0x7fff001fedb0 = v6366;

    // 0x1816dbc3d: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6528;

    // 0x1816dbc5f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6583;

    // 0x1816dbc6d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t415;
    *(uint8_t*)0x7fff001fed9e = t416;
    *(uint8_t*)0x7fff001fed9d = t417;
    *(uint8_t*)0x7fff001fed9c = t418;
    *(uint8_t*)0x7fff001fed9b = t419;
    *(uint8_t*)0x7fff001fed9a = t420;
    *(uint8_t*)0x7fff001fed99 = t421;
    *(uint64_t*)0x7fff001fed98 = v6364;

    // 0x1816dbc82: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x8d;
    *(uint8_t*)0x7fff001fed7e = 0x79;
    *(uint8_t*)0x7fff001fed7d = 0xec;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x7b;
    *(uint8_t*)0x7fff001fed7a = 0x74;
    *(uint8_t*)0x7fff001fed79 = 0xe5;
    *(uint64_t*)0x7fff001fed78 = v6641;

    // 0x1816dbc8e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6654;

    // 0x1816dbc97: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t422;
    *(uint8_t*)0x7fff001fed1e = t423;
    *(uint8_t*)0x7fff001fed1d = t424;
    *(uint8_t*)0x7fff001fed1c = t425;
    *(uint8_t*)0x7fff001fed1b = t426;
    *(uint8_t*)0x7fff001fed1a = t427;
    *(uint8_t*)0x7fff001fed19 = t428;
    *(uint64_t*)0x7fff001fed18 = v6667;

    // 0x1816dbca3: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v6680;

    // 0x1816dbcaf: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6693;

    // 0x1816dbcbe: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t429;
    *(uint8_t*)0x7fff001fed0e = t430;
    *(uint8_t*)0x7fff001fed0d = t431;
    *(uint8_t*)0x7fff001fed0c = t432;
    *(uint8_t*)0x7fff001fed0b = t433;
    *(uint8_t*)0x7fff001fed0a = t434;
    *(uint8_t*)0x7fff001fed09 = t435;
    *(uint64_t*)0x7fff001fed08 = v6706;

    // 0x1816dbccd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t436;
    *(uint8_t*)0x7fff001fedde = t437;
    *(uint8_t*)0x7fff001feddd = t438;
    *(uint8_t*)0x7fff001feddc = t439;
    *(uint8_t*)0x7fff001feddb = t440;
    *(uint8_t*)0x7fff001fedda = t441;
    *(uint8_t*)0x7fff001fedd9 = t442;
    *(uint64_t*)0x7fff001fedd8 = v6719;

    // 0x1816dbcd9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t443;
    *(uint8_t*)0x7fff001fed8e = t444;
    *(uint8_t*)0x7fff001fed8d = t445;
    *(uint8_t*)0x7fff001fed8c = t446;
    *(uint8_t*)0x7fff001fed8b = t447;
    *(uint8_t*)0x7fff001fed8a = t448;
    *(uint8_t*)0x7fff001fed89 = t449;
    *(uint64_t*)0x7fff001fed88 = v6732;

    // 0x1816dbce8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x80;
    *(uint8_t*)0x7fff001fed22 = 0x29;
    *(uint8_t*)0x7fff001fed21 = 0x1f;
    *(uint64_t*)0x7fff001fed20 = v6745;

    // 0x1816dbcf7: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t450;
    *(uint8_t*)0x7fff001fed06 = t451;
    *(uint8_t*)0x7fff001fed05 = t452;
    *(uint8_t*)0x7fff001fed04 = t453;
    *(uint8_t*)0x7fff001fed03 = t454;
    *(uint8_t*)0x7fff001fed02 = t455;
    *(uint8_t*)0x7fff001fed01 = t456;
    *(uint64_t*)0x7fff001fed00 = v6758;

    // 0x1816dbd06: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t457;
    *(uint8_t*)0x7fff001fecfe = t458;
    *(uint8_t*)0x7fff001fecfd = t459;
    *(uint8_t*)0x7fff001fecfc = t460;
    *(uint8_t*)0x7fff001fecfb = t461;
    *(uint8_t*)0x7fff001fecfa = t462;
    *(uint8_t*)0x7fff001fecf9 = t463;
    *(uint64_t*)0x7fff001fecf8 = v6771;

    // 0x1816dbd15: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t464;
    *(uint8_t*)0x7fff001fecf6 = t465;
    *(uint8_t*)0x7fff001fecf5 = t466;
    *(uint8_t*)0x7fff001fecf4 = t467;
    *(uint8_t*)0x7fff001fecf3 = t468;
    *(uint8_t*)0x7fff001fecf2 = t469;
    *(uint8_t*)0x7fff001fecf1 = t470;
    *(uint64_t*)0x7fff001fecf0 = v6784;

    // 0x1816dbd24: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x80;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6797;

    // 0x1816dbd35: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff097 = t471;
    *(uint8_t*)0x7fff001ff096 = t472;
    *(uint8_t*)0x7fff001ff095 = t473;
    *(uint8_t*)0x7fff001ff094 = t474;
    *(uint8_t*)0x7fff001ff093 = t475;
    *(uint8_t*)0x7fff001ff092 = t476;
    *(uint8_t*)0x7fff001ff091 = t477;
    *(uint64_t*)0x7fff001ff090 = v6633;

    // 0x1816dbd50: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6834;

    // 0x1816dbd70: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6875;

    // 0x1816dbd92: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6898;

    // 0x1816dbd9f: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816dbdc2: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v6243;

    // 0x1816dbe37: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6990;

    // 0x1816dbee6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7344;

    // 0x1816dbef2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7371;

    // 0x1816dbf33: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x80198;

    // 0x1816dbf3a: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0xfffcc5de;

    // 0x1816dbf83: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x248c9;

    // 0x1816dbfd1: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x1008;

    // 0x1816dbfd9: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xfffc4925;

    // 0x1816dc011: cmp esi, r15d
    *(bytes<0>*)<sym> = 0xd;

    // 0x1816dc01c: cmp esi, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1816dc06b: cmp edx, eax
    *(bytes<0>*)<sym> = 0x7e6f;

    // 0x1816dc085: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x70000;

    // 0x1816dc08b: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x778c0;

    // 0x1816dc096: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v8115;

    // 0x1816dc16d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8359;

    // 0x1816dc1a0: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v8341;

    // 0x1816dc1b9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8457;

    // 0x1816dc205: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816dc20b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8561;

    // 0x1816dc21d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8578;

    // 0x1816dc299: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x6e;
    *(uint8_t*)0x7fff001fed4e = 0xed;
    *(uint8_t*)0x7fff001fed4d = 0x10;
    *(uint8_t*)0x7fff001fed4c = 0x5b;
    *(uint8_t*)0x7fff001fed4b = 0x5a;
    *(uint8_t*)0x7fff001fed4a = 0x77;
    *(uint8_t*)0x7fff001fed49 = 0x78;
    *(uint64_t*)0x7fff001fed48 = v8712;

    // 0x1816dc2b9: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x5b5a7778cd;

    // 0x1816dc2ee: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x5a;
    *(uint8_t*)0x7fff001fedaa = 0x77;
    *(uint8_t*)0x7fff001feda9 = 0x78;
    *(uint64_t*)0x7fff001feda8 = v8800;

    // 0x1816dc31f: cmp dl, sil
    *(bytes<0>*)<sym> = 0xd;

    // 0x1816dc327: cmp dl, al
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1816dc347: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8696;

    // 0x1816dc367: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x77800;

    // 0x1816dc370: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816dc3cb: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816dc404: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x5a;
    *(uint8_t*)0x7fff001fedea = 0x77;
    *(uint8_t*)0x7fff001fede9 = 0x78;
    *(uint64_t*)0x7fff001fede8 = v9244;

    // 0x1816dc46d: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0xe6;
    *(uint8_t*)0x7fff001fedc6 = 0x48;
    *(uint8_t*)0x7fff001fedc5 = 0x49;
    *(uint8_t*)0x7fff001fedc4 = 0x36;
    *(uint8_t*)0x7fff001fedc3 = 0x4c;
    *(uint8_t*)0x7fff001fedc2 = 0x67;
    *(uint8_t*)0x7fff001fedc1 = 0x67;
    *(uint64_t*)0x7fff001fedc0 = v9377;

    // 0x1816dc493: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9428;

    // 0x1816dc4dc: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9515;

    // 0x1816dc523: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1e2f2aef2f61284c;

    // 0x1816dc529: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9624;

    // 0x1816dc55f: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9683;

    // 0x1816dc5a7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9773;

    // 0x1816dc5cb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x60e10f2a3d23a178;

    // 0x1816dc614: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x802f24a0834bc681;

    // 0x1816dc64b: mov dword ptr [r9 + r15], ecx
    *(uint8_t*)0x7fff001feda3 = 0x5a;
    *(uint8_t*)0x7fff001feda2 = 0x77;
    *(uint8_t*)0x7fff001feda1 = 0x78;
    *(uint32_t*)0x7fff001feda0 = 0x5a7778ce;

    // 0x1816dc666: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5f69165009712c62;

    // 0x1816dc69b: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10054;

    // 0x1816dc6a9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xbf;
    *(uint8_t*)0x7fff001fed5e = 0x99;
    *(uint8_t*)0x7fff001fed5d = 0x56;
    *(uint8_t*)0x7fff001fed5c = 0x9c;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0xe9;
    *(uint8_t*)0x7fff001fed59 = 0xab;
    *(uint64_t*)0x7fff001fed58 = v10083;

    // 0x1816dc6cd: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10131;

    // 0x1816dc701: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xfa;
    *(uint8_t*)0x7fff001fedf6 = 0x8;
    *(uint8_t*)0x7fff001fedf5 = 0xb0;
    *(uint8_t*)0x7fff001fedf4 = 0xc8;
    *(uint8_t*)0x7fff001fedf3 = 0x4d;
    *(uint8_t*)0x7fff001fedf2 = 0xd9;
    *(uint8_t*)0x7fff001fedf1 = 0x6b;
    *(uint64_t*)0x7fff001fedf0 = v10200;

    // 0x1816dc850: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10575;

    // 0x1816dc892: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0xdf;
    *(uint8_t*)0x7fff001fee26 = 0x7e;
    *(uint8_t*)0x7fff001fee25 = 0xd6;
    *(uint8_t*)0x7fff001fee24 = 0xfe;
    *(uint8_t*)0x7fff001fee23 = 0xf0;
    *(uint8_t*)0x7fff001fee22 = 0xe3;
    *(uint8_t*)0x7fff001fee21 = 0xac;
    *(uint64_t*)0x7fff001fee20 = v10680;

    // 0x1816dc8a1: or qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9624;

    // 0x1816dc8b0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10728;

    // 0x1816dc8c5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10749;

    // 0x1816dc8ea: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x55;
    *(uint8_t*)0x7fff001fedd6 = 0x6;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0x2c;
    *(uint8_t*)0x7fff001fedd3 = 0x8;
    *(uint8_t*)0x7fff001fedd2 = 0xd0;
    *(uint8_t*)0x7fff001fedd1 = 0xa9;
    *(uint64_t*)0x7fff001fedd0 = v10785;

    // 0x1816dc8fc: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10550;

    // 0x1816dc91a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10852;

    // 0x1816dc92c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t478;
    *(uint8_t*)0x7fff001fedde = t479;
    *(uint8_t*)0x7fff001feddd = t480;
    *(uint8_t*)0x7fff001feddc = t481;
    *(uint8_t*)0x7fff001feddb = t482;
    *(uint8_t*)0x7fff001fedda = t483;
    *(uint8_t*)0x7fff001fedd9 = t484;
    *(uint64_t*)0x7fff001fedd8 = v10874;

    // 0x1816dc930: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10843;

    // 0x1816dc96b: or qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6394;

    // 0x1816dc985: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11007;

    // 0x1816dc9bd: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0xdf;
    *(uint8_t*)0x7fff001fee46 = 0x7e;
    *(uint8_t*)0x7fff001fee45 = 0xd6;
    *(uint8_t*)0x7fff001fee44 = 0xfe;
    *(uint8_t*)0x7fff001fee43 = 0xf0;
    *(uint8_t*)0x7fff001fee42 = 0xe3;
    *(uint8_t*)0x7fff001fee41 = 0xac;
    *(uint64_t*)0x7fff001fee40 = v11061;

    // 0x1816dc9c1: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t485;
    *(uint8_t*)0x7fff001fee7e = t486;
    *(uint8_t*)0x7fff001fee7d = t487;
    *(uint8_t*)0x7fff001fee7c = t488;
    *(uint8_t*)0x7fff001fee7b = t489;
    *(uint8_t*)0x7fff001fee7a = t490;
    *(uint8_t*)0x7fff001fee79 = t491;
    *(uint64_t*)0x7fff001fee78 = v11055;

    // 0x1816dca2e: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t492;
    *(uint8_t*)0x7fff001feebe = t493;
    *(uint8_t*)0x7fff001feebd = t494;
    *(uint8_t*)0x7fff001feebc = t495;
    *(uint8_t*)0x7fff001feebb = t496;
    *(uint8_t*)0x7fff001feeba = t497;
    *(uint8_t*)0x7fff001feeb9 = t498;
    *(uint64_t*)0x7fff001feeb8 = v11177;

    // 0x1816dcad5: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0xd7;
    *(uint64_t*)0x7fff001feec0 = v11375;

    // 0x1816dcaff: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t499;
    *(uint8_t*)0x7fff001feee6 = t500;
    *(uint8_t*)0x7fff001feee5 = t501;
    *(uint8_t*)0x7fff001feee4 = t502;
    *(uint8_t*)0x7fff001feee3 = t503;
    *(uint8_t*)0x7fff001feee2 = t504;
    *(uint8_t*)0x7fff001feee1 = t505;
    *(uint64_t*)0x7fff001feee0 = v11430;

    // 0x1816dcb44: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t506;
    *(uint8_t*)0x7fff001feefe = t507;
    *(uint8_t*)0x7fff001feefd = t508;
    *(uint8_t*)0x7fff001feefc = t509;
    *(uint8_t*)0x7fff001feefb = t510;
    *(uint8_t*)0x7fff001feefa = t511;
    *(uint8_t*)0x7fff001feef9 = t512;
    *(uint64_t*)0x7fff001feef8 = v11499;

    // 0x1816dcb4c: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v10943;

    // 0x1816dcb73: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
    *(uint64_t*)0x7fff001fef30 = v11545;

    // 0x1816dcb97: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v11572;

    // 0x1816dcbbb: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
    *(uint64_t*)0x7fff001fef60 = v11603;

    // 0x1816dcbdf: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t527;
    *(uint8_t*)0x7fff001fef7e = t528;
    *(uint8_t*)0x7fff001fef7d = t529;
    *(uint8_t*)0x7fff001fef7c = t530;
    *(uint8_t*)0x7fff001fef7b = t531;
    *(uint8_t*)0x7fff001fef7a = t532;
    *(uint8_t*)0x7fff001fef79 = t533;
    *(uint64_t*)0x7fff001fef78 = v11634;

    // 0x1816dcc43: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11749;

    // 0x1816dcca4: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xffffffffffffff33;

    // 0x1816dccab: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x19a;

    // 0x1816dcd1a: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t534;
    *(uint8_t*)0x7fff001fefbe = t535;
    *(uint8_t*)0x7fff001fefbd = t536;
    *(uint8_t*)0x7fff001fefbc = t537;
    *(uint8_t*)0x7fff001fefbb = t538;
    *(uint8_t*)0x7fff001fefba = t539;
    *(uint8_t*)0x7fff001fefb9 = t540;
    *(uint64_t*)0x7fff001fefb8 = v12001;

    // 0x1816dcdc2: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v12175;

    // 0x1816dce6f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12370;

    // 0x1803b8786: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x1803b878b;

    // 0x1803b8793: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x1803b8798;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t541;
    *(uint8_t*)0x7fff001feff6 = t542;
    *(uint8_t*)0x7fff001feff5 = t543;
    *(uint8_t*)0x7fff001feff4 = t544;
    *(uint8_t*)0x7fff001feff3 = t545;
    *(uint8_t*)0x7fff001feff2 = t546;
    *(uint8_t*)0x7fff001feff1 = t547;
    *(uint64_t*)0x7fff001feff0 = v12649;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t548;
    *(uint8_t*)0x7fff001fefee = t549;
    *(uint8_t*)0x7fff001fefed = t550;
    *(uint8_t*)0x7fff001fefec = t551;
    *(uint8_t*)0x7fff001fefeb = t552;
    *(uint8_t*)0x7fff001fefea = t553;
    *(uint8_t*)0x7fff001fefe9 = t554;
    *(uint64_t*)0x7fff001fefe8 = v12653;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t555;
    *(uint8_t*)0x7fff001fefe6 = t556;
    *(uint8_t*)0x7fff001fefe5 = t557;
    *(uint8_t*)0x7fff001fefe4 = t558;
    *(uint8_t*)0x7fff001fefe3 = t559;
    *(uint8_t*)0x7fff001fefe2 = t560;
    *(uint8_t*)0x7fff001fefe1 = t561;
    *(uint64_t*)0x7fff001fefe0 = v12669;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v12627;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t562;
    *(uint8_t*)0x7fff001fefd6 = t563;
    *(uint8_t*)0x7fff001fefd5 = t564;
    *(uint8_t*)0x7fff001fefd4 = t565;
    *(uint8_t*)0x7fff001fefd3 = t566;
    *(uint8_t*)0x7fff001fefd2 = t567;
    *(uint8_t*)0x7fff001fefd1 = t568;
    *(uint64_t*)0x7fff001fefd0 = v12661;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x1cdf4ba8d1660c2e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t569;
    *(uint8_t*)0x36c5a449fbf501f8 = t569;

    // 0x1cdf4ba8d1660c30: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t570;
    *(uint8_t*)0x36c5a449fbf501f8 = t570;

    // 0x1cdf4ba8d1660c32: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t571;
    *(uint8_t*)0x36c5a449fbf501f8 = t571;

    // 0x1cdf4ba8d1660c34: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t572;
    *(uint8_t*)0x36c5a449fbf501f8 = t572;

    // 0x1cdf4ba8d1660c36: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t573;
    *(uint8_t*)0x36c5a449fbf501f8 = t573;

    // 0x1cdf4ba8d1660c38: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t574;
    *(uint8_t*)0x36c5a449fbf501f8 = t574;

    // 0x1cdf4ba8d1660c3a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t575;
    *(uint8_t*)0x36c5a449fbf501f8 = t575;

    // 0x1cdf4ba8d1660c3c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t576;
    *(uint8_t*)0x36c5a449fbf501f8 = t576;

    // 0x1cdf4ba8d1660c3e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t577;
    *(uint8_t*)0x36c5a449fbf501f8 = t577;

    // 0x1cdf4ba8d1660c40: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t578;
    *(uint8_t*)0x36c5a449fbf501f8 = t578;

    // 0x1cdf4ba8d1660c42: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t579;
    *(uint8_t*)0x36c5a449fbf501f8 = t579;

    // 0x1cdf4ba8d1660c44: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t580;
    *(uint8_t*)0x36c5a449fbf501f8 = t580;

    // 0x1cdf4ba8d1660c46: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t581;
    *(uint8_t*)0x36c5a449fbf501f8 = t581;

    // 0x1cdf4ba8d1660c48: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t582;
    *(uint8_t*)0x36c5a449fbf501f8 = t582;

    // 0x1cdf4ba8d1660c4a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t583;
    *(uint8_t*)0x36c5a449fbf501f8 = t583;

    // 0x1cdf4ba8d1660c4c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t584;
    *(uint8_t*)0x36c5a449fbf501f8 = t584;

    // 0x1cdf4ba8d1660c4e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t585;
    *(uint8_t*)0x36c5a449fbf501f8 = t585;

    // 0x1cdf4ba8d1660c50: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t586;
    *(uint8_t*)0x36c5a449fbf501f8 = t586;

    // 0x1cdf4ba8d1660c52: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t587;
    *(uint8_t*)0x36c5a449fbf501f8 = t587;

    // 0x1cdf4ba8d1660c54: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t588;
    *(uint8_t*)0x36c5a449fbf501f8 = t588;

    // 0x1cdf4ba8d1660c56: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t589;
    *(uint8_t*)0x36c5a449fbf501f8 = t589;

    // 0x1cdf4ba8d1660c58: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t590;
    *(uint8_t*)0x36c5a449fbf501f8 = t590;

    // 0x1cdf4ba8d1660c5a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t591;
    *(uint8_t*)0x36c5a449fbf501f8 = t591;

    // 0x1cdf4ba8d1660c5c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t592;
    *(uint8_t*)0x36c5a449fbf501f8 = t592;

    // 0x1cdf4ba8d1660c5e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t593;
    *(uint8_t*)0x36c5a449fbf501f8 = t593;

    // 0x1cdf4ba8d1660c60: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t594;
    *(uint8_t*)0x36c5a449fbf501f8 = t594;

    // 0x1cdf4ba8d1660c62: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t595;
    *(uint8_t*)0x36c5a449fbf501f8 = t595;

    // 0x1cdf4ba8d1660c64: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t596;
    *(uint8_t*)0x36c5a449fbf501f8 = t596;

    // 0x1cdf4ba8d1660c66: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t597;
    *(uint8_t*)0x36c5a449fbf501f8 = t597;

    // 0x1cdf4ba8d1660c68: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t598;
    *(uint8_t*)0x36c5a449fbf501f8 = t598;

    // 0x1cdf4ba8d1660c6a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t599;
    *(uint8_t*)0x36c5a449fbf501f8 = t599;

    // 0x1cdf4ba8d1660c6c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t600;
    *(uint8_t*)0x36c5a449fbf501f8 = t600;

    // 0x1cdf4ba8d1660c6e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t601;
    *(uint8_t*)0x36c5a449fbf501f8 = t601;

    // 0x1cdf4ba8d1660c70: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t602;
    *(uint8_t*)0x36c5a449fbf501f8 = t602;

    // 0x1cdf4ba8d1660c72: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t603;
    *(uint8_t*)0x36c5a449fbf501f8 = t603;

    // 0x1cdf4ba8d1660c74: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t604;
    *(uint8_t*)0x36c5a449fbf501f8 = t604;

    // 0x1cdf4ba8d1660c76: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t605;
    *(uint8_t*)0x36c5a449fbf501f8 = t605;

    // 0x1cdf4ba8d1660c78: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t606;
    *(uint8_t*)0x36c5a449fbf501f8 = t606;

    // 0x1cdf4ba8d1660c7a: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t607;
    *(uint8_t*)0x36c5a449fbf501f8 = t607;

    // 0x1cdf4ba8d1660c7c: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t608;
    *(uint8_t*)0x36c5a449fbf501f8 = t608;

    // 0x1cdf4ba8d1660c7e: add byte ptr [rax], al
    *(uint8_t*)0x36c5a449fbf501f8 = t609;
    *(uint8_t*)0x36c5a449fbf501f8 = t609;
```
