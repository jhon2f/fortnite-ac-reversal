# Devirtualized pseudocode — chain bdll_1803e5b15

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e5b15` |
| seed | `0x4e95f56a9819686c` |
| insns_emulated | `3517` |
| expected_insns | `816` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b226c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 796 |
| raw mem_writes | 6534 |
| stmts after lifting | 2224 |
| constant-only writes before fold | 1225 |
| constant-only writes after fold  | 1225 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 680 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b226e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2812)
    t3 = zext<?>(v2820)
    t4 = zext<?>(v2823)
    t5 = (v2831 >> 0x19)
    t6 = zext<?>(v2842)
    t7 = zext<?>(v2845)
    t8 = zext<?>(v2861)
    t9 = zext<?>(v2870)
   t10 = (v2862 << 0x19)
   t11 = (v2824 | v2878)
   t12 = (v2892 >> 0x32)
   t13 = concat(extract<63:16>(v2894), (extract<15:0>(v2894) + zext<?>(v2903)))
   t14 = zext<?>(v2920)
   t15 = (v2921 << 0x32)
   t16 = (v2930 & v2885)
   t17 = (v2932 | v2923)
   t18 = (v3027 - v2939)
   t19 = (v2833 ^ v3388)
   t20 = (v3392 * v3388)
   t21 = (v3403 >> 0x3c)
   t22 = (v3412 >> 0x20)
   t23 = (v3414 >> (zext<64>(extract<7:0>(v3405)) & 0x3f))
   t24 = (v3421 ^ v3399)
   t25 = (v3437 ^ v3435)
   t26 = (v3439 * v3435)
   t27 = (v3450 >> 0x3c)
   t28 = (v3459 >> 0x20)
   t29 = (v3461 >> (zext<64>(extract<7:0>(v3452)) & 0x3f))
   t30 = (v3428 * v3388)
   t31 = (v3468 ^ v3446)
   t32 = (v3479 * v3435)
   t33 = (v3475 ^ v3486)
   t34 = (v3499 ^ v3497)
   t35 = (v3503 * v3497)
   t36 = (v3514 >> 0x3c)
   t37 = (v3523 >> 0x20)
   t38 = (v3525 >> (zext<64>(extract<7:0>(v3516)) & 0x3f))
   t39 = (v3539 + v3490)
   t40 = (v3532 ^ v3510)
   t41 = (v3549 * v3497)
   t42 = (v3556 ^ v3486)
   t43 = (v3567 ^ v3560)
   t44 = (v3578 ^ v3576)
   t45 = (v3591 * v3576)
   t46 = (v3602 >> 0x3c)
   t47 = (v3611 >> 0x20)
   t48 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t49 = (v3620 ^ v3598)
   t50 = (v3627 * v3576)
   t51 = (v3634 ^ v3486)
   t52 = (v3645 ^ v3638)
   t53 = (v3647 | v3569)
   t54 = concat(0x0, ((v3811 == 1) ? 0x1 : 0x0))
   t55 = (v3817 ^ v3815)
   t56 = (v3819 * v3815)
   t57 = (v3830 >> 0x3c)
   t58 = (v3839 >> 0x20)
   t59 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t60 = (v3848 ^ v3826)
   t61 = (v3855 * v3815)
   t62 = (v3862 ^ v3486)
   t63 = concat(0x0, ((v3881 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4036)
   t65 = (v3541 * v4037)
   t66 = (v4079 - v4055)
   t67 = (v4081 + 0x3bc3d)
   t68 = (v4394 - v4141)
   t69 = (v4814 - v4806)
   t70 = (v5015 - v4793)
   t71 = (v5052 + v5044)
   t72 = (v5066 ^ v5062)
   t73 = (v5068 * v5062)
   t74 = (v5079 >> 0x3c)
   t75 = (v5088 >> 0x20)
   t76 = (v5090 >> (zext<64>(extract<7:0>(v5081)) & 0x3f))
   t77 = (v5129 - v5121)
   t78 = (v5097 ^ v5075)
   t79 = (v5139 * v5062)
   t80 = (v5152 ^ v5150)
   t81 = (v5154 * v5150)
   t82 = (v5165 >> 0x3c)
   t83 = (v5174 >> 0x20)
   t84 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
   t85 = (v5183 ^ v5161)
   t86 = (v5190 * v5150)
   t87 = (v5197 ^ v5146)
   t88 = (v5208 ^ v5201)
   t89 = (v5219 ^ v5217)
   t90 = (v5221 * v5217)
   t91 = (v5232 >> 0x3c)
   t92 = (v5241 >> 0x20)
   t93 = (v5243 >> (zext<64>(extract<7:0>(v5234)) & 0x3f))
   t94 = (v5250 ^ v5228)
   t95 = (v5257 * v5217)
   t96 = (v5264 ^ v5146)
   t97 = (v5275 ^ v5268)
   t98 = (v5277 | v5210)
   t99 = concat(extract<63:8>(v5210), ((v5308 == 1) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v5210), 0x0)
  t101 = (v5321 ^ v5319)
  t102 = (v5323 * v5319)
  t103 = (v5334 >> 0x3c)
  t104 = (v5343 >> 0x20)
  t105 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
  t106 = (v5352 ^ v5330)
  t107 = (v5359 * v5319)
  t108 = (v5366 ^ v5146)
  t109 = concat(0x0, ((v5385 == 1) ? 0x1 : 0x0))
  t110 = (v5419 - v5064)
  t111 = (v5064 ^ v5481)
  t112 = (v5483 * v5481)
  t113 = (v5494 >> 0x3c)
  t114 = (v5503 >> 0x20)
  t115 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
  t116 = (v5512 ^ v5490)
  t117 = (v5519 * v5481)
  t118 = (v5526 ^ v5146)
  t119 = (v5537 + v5530)
  t120 = (v5530 - v4141)
  t121 = (v5598 + v5590)
  t122 = (v4806 + v5608)
  t123 = (v5634 + v5626)
  t124 = (v5673 - v5741)
  t125 = (v5741 ^ v5793)
  t126 = (v5813 - v5795)
  t127 = (v5825 * v5815)
  t128 = (v5785 ^ v5793)
  t129 = (v5831 - v5795)
  t130 = (v5838 - v5827)
  t131 = (v5815 - v5827)
  t132 = (v5827 + v5795)
  t133 = (v5793 - v5795)
  t134 = (v5967 * v5908)
  t135 = (v6150 * v6152)
  t136 = (v6152 * v6158)
  t137 = (v6164 + v6160)
  t138 = (v6197 + v6189)
  t139 = (v6230 + v6222)
  t140 = (v6263 + v6255)
  t141 = (v5724 - v3501)
  t142 = (v6300 - v6298)
  t143 = (v6339 - v5795)
  t144 = (v6341 - v5974)
  t145 = (v6363 - v6361)
  t146 = (v6496 - v6361)
  t147 = (v6506 * v6498)
  t148 = (v6298 - v6361)
  t149 = (v6531 - v6508)
  t150 = (v6498 - v6508)
  t151 = (v6361 + v6508)
  t152 = (v6663 + v5974)
  t153 = (v6154 + v6842)
  t154 = (v6921 + v6913)
  t155 = (v6923 + v5648)
  t156 = (v7117 * v7115)
  t157 = (v7123 >> 0x20)
  t158 = (v7132 >> 0x3c)
  t159 = (v7125 >> (zext<64>(extract<7:0>(v7134)) & 0x3f))
  t160 = (v7141 ^ v7119)
  t161 = (v7150 * v7115)
  t162 = (v7157 ^ v7113)
  t163 = (v7168 * v7161)
  t164 = -(v7170)
  t165 = (v7186 * v7161)
  t166 = -(v7188)
  t167 = (v7204 * v7161)
  t168 = -(v7206)
  t169 = (v7222 * v7161)
  t170 = (v7228 ^ v7113)
  t171 = (v7230 ^ v7224)
  t172 = (v7244 * v7161)
  t173 = (v7250 - v7246)
  t174 = extract<63:56>(v2059)
  t175 = extract<55:48>(v2059)
  t176 = extract<47:40>(v2059)
  t177 = extract<39:32>(v2059)
  t178 = extract<31:24>(v2059)
  t179 = extract<23:16>(v2059)
  t180 = extract<15:8>(v2059)
  t181 = extract<63:56>(v2050)
  t182 = extract<55:48>(v2050)
  t183 = extract<47:40>(v2050)
  t184 = extract<39:32>(v2050)
  t185 = extract<31:24>(v2050)
  t186 = extract<23:16>(v2050)
  t187 = extract<15:8>(v2050)
  t188 = extract<63:56>(v2056)
  t189 = extract<55:48>(v2056)
  t190 = extract<47:40>(v2056)
  t191 = extract<39:32>(v2056)
  t192 = extract<31:24>(v2056)
  t193 = extract<23:16>(v2056)
  t194 = extract<15:8>(v2056)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2049)
  t203 = extract<55:48>(v2049)
  t204 = extract<47:40>(v2049)
  t205 = extract<39:32>(v2049)
  t206 = extract<31:24>(v2049)
  t207 = extract<23:16>(v2049)
  t208 = extract<15:8>(v2049)
  t209 = extract<63:56>(v2055)
  t210 = extract<55:48>(v2055)
  t211 = extract<47:40>(v2055)
  t212 = extract<39:32>(v2055)
  t213 = extract<31:24>(v2055)
  t214 = extract<23:16>(v2055)
  t215 = extract<15:8>(v2055)
  t216 = extract<63:56>(v2054)
  t217 = extract<55:48>(v2054)
  t218 = extract<47:40>(v2054)
  t219 = extract<39:32>(v2054)
  t220 = extract<31:24>(v2054)
  t221 = extract<23:16>(v2054)
  t222 = extract<15:8>(v2054)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2247)
  t231 = extract<55:48>(v2247)
  t232 = extract<47:40>(v2247)
  t233 = extract<39:32>(v2247)
  t234 = extract<31:24>(v2247)
  t235 = extract<23:16>(v2247)
  t236 = extract<15:8>(v2247)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2053)
  t245 = extract<55:48>(v2053)
  t246 = extract<47:40>(v2053)
  t247 = extract<39:32>(v2053)
  t248 = extract<31:24>(v2053)
  t249 = extract<23:16>(v2053)
  t250 = extract<15:8>(v2053)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<31:0>(v2792)
  t259 = (v2809 & 0x1ffffff)
  t260 = extract<31:0>((0x4 + v2792))
  t261 = (v2820 & 0x1ffffff)
  t262 = extract<31:0>(v2835)
  t263 = (v2842 & 0x1ffffff)
  t264 = (v2823 - v2812)
  t265 = (extract<31:0>(v2835) + zext<?>(v2855))
  t266 = (0x1ffffff & v2861)
  t267 = (v2870 - v2845)
  t268 = (extract<15:0>(v2894) + zext<?>(v2903))
  t269 = zext<?>(v2919)
  t270 = extract<63:56>(v3037)
  t271 = extract<55:48>(v3037)
  t272 = extract<47:40>(v3037)
  t273 = extract<39:32>(v3037)
  t274 = extract<31:24>(v3037)
  t275 = extract<23:16>(v3037)
  t276 = extract<15:8>(v3037)
  t277 = extract<63:56>(v3501)
  t278 = extract<55:48>(v3501)
  t279 = extract<47:40>(v3501)
  t280 = extract<39:32>(v3501)
  t281 = extract<31:24>(v3501)
  t282 = extract<23:16>(v3501)
  t283 = extract<15:8>(v3501)
  t284 = (v3866 - v3873)
  t285 = extract<63:56>(v3898)
  t286 = extract<55:48>(v3898)
  t287 = extract<47:40>(v3898)
  t288 = extract<39:32>(v3898)
  t289 = extract<31:24>(v3898)
  t290 = extract<23:16>(v3898)
  t291 = extract<15:8>(v3898)
  t292 = extract<63:56>(v3924)
  t293 = extract<55:48>(v3924)
  t294 = extract<47:40>(v3924)
  t295 = extract<39:32>(v3924)
  t296 = extract<31:24>(v3924)
  t297 = extract<23:16>(v3924)
  t298 = extract<15:8>(v3924)
  t299 = extract<63:56>(v3937)
  t300 = extract<55:48>(v3937)
  t301 = extract<47:40>(v3937)
  t302 = extract<39:32>(v3937)
  t303 = extract<31:24>(v3937)
  t304 = extract<23:16>(v3937)
  t305 = extract<15:8>(v3937)
  t306 = extract<63:56>(v3950)
  t307 = extract<55:48>(v3950)
  t308 = extract<47:40>(v3950)
  t309 = extract<39:32>(v3950)
  t310 = extract<31:24>(v3950)
  t311 = extract<23:16>(v3950)
  t312 = extract<15:8>(v3950)
  t313 = extract<63:56>(v3976)
  t314 = extract<55:48>(v3976)
  t315 = extract<47:40>(v3976)
  t316 = extract<39:32>(v3976)
  t317 = extract<31:24>(v3976)
  t318 = extract<23:16>(v3976)
  t319 = extract<15:8>(v3976)
  t320 = extract<63:56>(v3989)
  t321 = extract<55:48>(v3989)
  t322 = extract<47:40>(v3989)
  t323 = extract<39:32>(v3989)
  t324 = extract<31:24>(v3989)
  t325 = extract<23:16>(v3989)
  t326 = extract<15:8>(v3989)
  t327 = extract<63:56>(v4015)
  t328 = extract<55:48>(v4015)
  t329 = extract<47:40>(v4015)
  t330 = extract<39:32>(v4015)
  t331 = extract<31:24>(v4015)
  t332 = extract<23:16>(v4015)
  t333 = extract<15:8>(v4015)
  t334 = (extract<31:0>(v4034) & extract<31:0>(v3813))
  t335 = extract<63:56>(v4037)
  t336 = extract<55:48>(v4037)
  t337 = extract<47:40>(v4037)
  t338 = extract<39:32>(v4037)
  t339 = extract<31:24>(v4036)
  t340 = extract<23:16>(v4036)
  t341 = extract<15:8>(v4036)
  t342 = extract<63:56>(v4141)
  t343 = extract<55:48>(v4141)
  t344 = extract<47:40>(v4141)
  t345 = extract<39:32>(v4141)
  t346 = extract<31:24>(v4141)
  t347 = extract<23:16>(v4141)
  t348 = extract<15:8>(v4141)
  t349 = (v5370 - v5377)
  t350 = extract<63:56>(v5462)
  t351 = extract<55:48>(v5462)
  t352 = extract<47:40>(v5462)
  t353 = extract<39:32>(v5462)
  t354 = extract<31:24>(v5462)
  t355 = extract<23:16>(v5462)
  t356 = extract<15:8>(v5462)
  t357 = extract<63:56>(v5539)
  t358 = extract<55:48>(v5539)
  t359 = extract<47:40>(v5539)
  t360 = extract<39:32>(v5539)
  t361 = extract<31:24>(v5539)
  t362 = extract<23:16>(v5539)
  t363 = extract<15:8>(v5539)
  t364 = extract<63:56>(v5648)
  t365 = extract<55:48>(v5648)
  t366 = extract<47:40>(v5648)
  t367 = extract<39:32>(v5648)
  t368 = extract<31:24>(v5648)
  t369 = extract<23:16>(v5648)
  t370 = extract<15:8>(v5648)
  t371 = extract<63:56>(v5656)
  t372 = extract<55:48>(v5656)
  t373 = extract<47:40>(v5656)
  t374 = extract<39:32>(v5656)
  t375 = extract<31:24>(v5656)
  t376 = extract<23:16>(v5656)
  t377 = extract<15:8>(v5656)
  t378 = extract<63:56>(v5755)
  t379 = extract<55:48>(v5755)
  t380 = extract<47:40>(v5755)
  t381 = extract<39:32>(v5755)
  t382 = extract<31:24>(v5755)
  t383 = extract<23:16>(v5755)
  t384 = extract<15:8>(v5755)
  t385 = extract<63:56>(v5795)
  t386 = extract<55:48>(v5795)
  t387 = extract<47:40>(v5795)
  t388 = extract<39:32>(v5795)
  t389 = extract<31:24>(v5795)
  t390 = extract<23:16>(v5795)
  t391 = extract<15:8>(v5795)
  t392 = extract<63:56>(v5870)
  t393 = extract<55:48>(v5870)
  t394 = extract<47:40>(v5870)
  t395 = extract<39:32>(v5870)
  t396 = extract<31:24>(v5870)
  t397 = extract<23:16>(v5870)
  t398 = extract<15:8>(v5870)
  t399 = extract<63:56>(v5889)
  t400 = extract<55:48>(v5889)
  t401 = extract<47:40>(v5889)
  t402 = extract<39:32>(v5889)
  t403 = extract<31:24>(v5889)
  t404 = extract<23:16>(v5889)
  t405 = extract<15:8>(v5889)
  t406 = extract<63:56>(v5823)
  t407 = extract<55:48>(v5823)
  t408 = extract<47:40>(v5823)
  t409 = extract<39:32>(v5823)
  t410 = extract<63:56>(v5929)
  t411 = extract<55:48>(v5929)
  t412 = extract<47:40>(v5929)
  t413 = extract<39:32>(v5929)
  t414 = extract<63:56>(v6475)
  t415 = extract<55:48>(v6475)
  t416 = extract<47:40>(v6475)
  t417 = extract<39:32>(v6475)
  t418 = extract<31:24>(v6475)
  t419 = extract<23:16>(v6475)
  t420 = extract<15:8>(v6475)
  t421 = extract<63:56>(v6512)
  t422 = extract<55:48>(v6512)
  t423 = extract<47:40>(v6512)
  t424 = extract<39:32>(v6512)
  t425 = extract<31:24>(v6512)
  t426 = extract<23:16>(v6512)
  t427 = extract<15:8>(v6512)
  t428 = extract<63:56>(v6589)
  t429 = extract<55:48>(v6589)
  t430 = extract<47:40>(v6589)
  t431 = extract<39:32>(v6589)
  t432 = extract<31:24>(v6589)
  t433 = extract<23:16>(v6589)
  t434 = extract<15:8>(v6589)
  t435 = extract<63:56>(v6610)
  t436 = extract<55:48>(v6610)
  t437 = extract<47:40>(v6610)
  t438 = extract<39:32>(v6610)
  t439 = extract<31:24>(v6610)
  t440 = extract<23:16>(v6610)
  t441 = extract<15:8>(v6610)
  t442 = extract<63:56>(v6629)
  t443 = extract<55:48>(v6629)
  t444 = extract<47:40>(v6629)
  t445 = extract<39:32>(v6629)
  t446 = extract<31:24>(v6629)
  t447 = extract<23:16>(v6629)
  t448 = extract<15:8>(v6629)
  t449 = extract<63:56>(v6673)
  t450 = extract<55:48>(v6673)
  t451 = extract<47:40>(v6673)
  t452 = extract<39:32>(v6673)
  t453 = extract<31:24>(v6673)
  t454 = extract<23:16>(v6673)
  t455 = extract<15:8>(v6673)
  t456 = extract<63:56>(v6692)
  t457 = extract<55:48>(v6692)
  t458 = extract<47:40>(v6692)
  t459 = extract<39:32>(v6692)
  t460 = extract<31:24>(v6692)
  t461 = extract<23:16>(v6692)
  t462 = extract<15:8>(v6692)
  t463 = extract<63:56>(v6740)
  t464 = extract<55:48>(v6740)
  t465 = extract<47:40>(v6740)
  t466 = extract<39:32>(v6740)
  t467 = extract<31:24>(v6740)
  t468 = extract<23:16>(v6740)
  t469 = extract<15:8>(v6740)
  t470 = extract<63:56>(v6989)
  t471 = extract<55:48>(v6989)
  t472 = extract<47:40>(v6989)
  t473 = extract<39:32>(v6989)
  t474 = extract<31:24>(v6989)
  t475 = extract<23:16>(v6989)
  t476 = extract<15:8>(v6989)
  t477 = extract<63:56>(v6993)
  t478 = extract<55:48>(v6993)
  t479 = extract<47:40>(v6993)
  t480 = extract<39:32>(v6993)
  t481 = extract<31:24>(v6993)
  t482 = extract<23:16>(v6993)
  t483 = extract<15:8>(v6993)
  t484 = extract<63:56>(v7009)
  t485 = extract<55:48>(v7009)
  t486 = extract<47:40>(v7009)
  t487 = extract<39:32>(v7009)
  t488 = extract<31:24>(v7009)
  t489 = extract<23:16>(v7009)
  t490 = extract<15:8>(v7009)
  t491 = extract<63:56>(v6967)
  t492 = extract<55:48>(v6967)
  t493 = extract<47:40>(v6967)
  t494 = extract<39:32>(v6967)
  t495 = extract<31:24>(v6967)
  t496 = extract<23:16>(v6967)
  t497 = extract<15:8>(v6967)
  t498 = extract<63:56>(v7001)
  t499 = extract<55:48>(v7001)
  t500 = extract<47:40>(v7001)
  t501 = extract<39:32>(v7001)
  t502 = extract<31:24>(v7001)
  t503 = extract<23:16>(v7001)
  t504 = extract<15:8>(v7001)
  t505 = extract<7:0>(v7246)
  t506 = (0x2 * extract<7:0>(v7246))
  t507 = (0x3 * extract<7:0>(v7246))
  t508 = (0x4 * extract<7:0>(v7246))
  t509 = (0x5 * extract<7:0>(v7246))
  t510 = (0x6 * extract<7:0>(v7246))
  t511 = (0x7 * extract<7:0>(v7246))
  t512 = (0x8 * extract<7:0>(v7246))
  t513 = (0x9 * extract<7:0>(v7246))
  t514 = (0xa * extract<7:0>(v7246))
  t515 = (0xb * extract<7:0>(v7246))
  t516 = (0xc * extract<7:0>(v7246))
  t517 = (0xd * extract<7:0>(v7246))
  t518 = (0xe * extract<7:0>(v7246))
  t519 = (0xf * extract<7:0>(v7246))
  t520 = (0x10 * extract<7:0>(v7246))
  t521 = (0x11 * extract<7:0>(v7246))
  t522 = (0x12 * extract<7:0>(v7246))
  t523 = (0x13 * extract<7:0>(v7246))
  t524 = (0x14 * extract<7:0>(v7246))
  t525 = (0x15 * extract<7:0>(v7246))
  t526 = (0x16 * extract<7:0>(v7246))
  t527 = (0x17 * extract<7:0>(v7246))
  t528 = (0x18 * extract<7:0>(v7246))
  t529 = (0x19 * extract<7:0>(v7246))
  t530 = (0x1a * extract<7:0>(v7246))
  t531 = (0x1b * extract<7:0>(v7246))
  t532 = (0x1c * extract<7:0>(v7246))
  t533 = (0x1d * extract<7:0>(v7246))
  t534 = (0x1e * extract<7:0>(v7246))
  t535 = (0x1f * extract<7:0>(v7246))
  t536 = (0x20 * extract<7:0>(v7246))
  t537 = (0x21 * extract<7:0>(v7246))
  t538 = (0x22 * extract<7:0>(v7246))
  t539 = (0x23 * extract<7:0>(v7246))
  t540 = (0x24 * extract<7:0>(v7246))
  t541 = (0x25 * extract<7:0>(v7246))
  t542 = (0x26 * extract<7:0>(v7246))
  t543 = (0x27 * extract<7:0>(v7246))
  t544 = (0x28 * extract<7:0>(v7246))
  t545 = (0x29 * extract<7:0>(v7246))
  t546 = (0x2a * extract<7:0>(v7246))
  t547 = (0x2b * extract<7:0>(v7246))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ce2e5f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181133393: mov rbp, rsp
    rbp = v2770;

    // 0x18113339d: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1811333a5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1811333b9: mov esi, r8d
    rsi = t1;

    // 0x1811333bc: and esi, edx
    rsi = t2;

    // 0x1811333be: lea eax, [r8 + 4]
    rax = t3;

    // 0x1811333c2: and eax, edx
    rax = t4;

    // 0x1811333c4: mov rdi, r8
    rdi = v2792;

    // 0x1811333c7: mov r9, r8
    r9 = v2792;

    // 0x1811333ca: shr rdi, 0x19
    rdi = t5;

    // 0x1811333ce: mov ebx, edi
    rbx = t6;

    // 0x1811333d0: and ebx, edx
    rbx = t7;

    // 0x1811333d4: adc edi, 0
    rdi = t8;

    // 0x1811333d7: and edx, edi
    rdx = t9;

    // 0x1811333d9: shl rdi, 0x19
    rdi = t10;

    // 0x1811333dd: or rax, rdi
    rax = t11;

    // 0x1811333e0: mov rsi, r8
    rsi = v2792;

    // 0x1811333e3: shr rsi, 0x32
    rsi = t12;

    // 0x1811333e9: adc si, 0
    rsi = t13;

    // 0x1811333ed: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1811333f5: movzx esi, si
    rsi = t14;

    // 0x1811333f8: shl rsi, 0x32
    rsi = t15;

    // 0x181133406: and r12, rax
    r12 = t16;

    // 0x181133409: or r12, rsi
    r12 = t17;

    // 0x18113341e: mov rsi, rdx
    rsi = v2963;

    // 0x181133457: mov rsi, rdx
    rsi = v3025;

    // 0x18113345a: sub rsi, r12
    rsi = t18;

    // 0x18113345d: imul rsi, rax
    rsi = v3029;

    // 0x1811335a9: mov r15, r9
    r15 = v2833;

    // 0x1811335ac: xor r9, r8
    r9 = t19;

    // 0x1811335af: imul r9, r8
    r9 = t20;

    // 0x1811335b3: mov rcx, r9
    rcx = v3399;

    // 0x1811335b6: shr rcx, 0x3c
    rcx = t21;

    // 0x1811335ba: mov r10, r9
    r10 = v3399;

    // 0x1811335bd: shr r10, 0x20
    r10 = t22;

    // 0x1811335c1: shr r10, cl
    r10 = t23;

    // 0x1811335c4: xor r10, r9
    r10 = t24;

    // 0x1811335d1: mov rbx, r15
    rbx = v3390;

    // 0x1811335d4: xor rbx, r11
    rbx = t25;

    // 0x1811335d7: imul rbx, r11
    rbx = t26;

    // 0x1811335db: mov rcx, rbx
    rcx = v3446;

    // 0x1811335de: shr rcx, 0x3c
    rcx = t27;

    // 0x1811335e2: mov r9, rbx
    r9 = v3446;

    // 0x1811335e5: shr r9, 0x20
    r9 = t28;

    // 0x1811335e9: shr r9, cl
    r9 = t29;

    // 0x1811335ec: imul r10, r8
    r10 = t30;

    // 0x1811335f0: xor r9, rbx
    r9 = t31;

    // 0x1811335f3: imul r9, r11
    r9 = t32;

    // 0x1811335f7: xor r10, r9
    r10 = t33;

    // 0x181133604: mov rbx, r15
    rbx = v3390;

    // 0x181133607: mov r13, r15
    r13 = v3390;

    // 0x18113360a: xor rbx, r11
    rbx = t34;

    // 0x18113360d: imul rbx, r11
    rbx = t35;

    // 0x181133611: mov rcx, rbx
    rcx = v3510;

    // 0x181133614: shr rcx, 0x3c
    rcx = t36;

    // 0x181133618: mov r15, rbx
    r15 = v3510;

    // 0x18113361b: shr r15, 0x20
    r15 = t37;

    // 0x18113361f: shr r15, cl
    r15 = t38;

    // 0x18113362c: add r8, r10
    r8 = t39;

    // 0x18113362f: xor r15, rbx
    r15 = t40;

    // 0x181133632: imul r15, r11
    r15 = t41;

    // 0x181133636: xor r15, r9
    r15 = t42;

    // 0x181133643: xor r10, r15
    r10 = t43;

    // 0x181133650: mov rbx, r13
    rbx = v3501;

    // 0x18113365a: xor rbx, r11
    rbx = t44;

    // 0x18113365d: imul rbx, r11
    rbx = t45;

    // 0x181133661: mov rcx, rbx
    rcx = v3598;

    // 0x181133664: shr rcx, 0x3c
    rcx = t46;

    // 0x181133668: mov r15, rbx
    r15 = v3598;

    // 0x18113366b: shr r15, 0x20
    r15 = t47;

    // 0x18113366f: shr r15, cl
    r15 = t48;

    // 0x181133672: xor r15, rbx
    r15 = t49;

    // 0x181133675: imul r15, r11
    r15 = t50;

    // 0x181133679: xor r15, r9
    r15 = t51;

    // 0x181133686: xor rcx, r15
    rcx = t52;

    // 0x181133689: mov r11, qword ptr [rbp - 0x48]
    r11 = v2963;

    // 0x18113368d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3079;

    // 0x181133699: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3158;

    // 0x1811336a5: mov rbx, qword ptr [rbp - 8]
    rbx = v3196;

    // 0x1811336d4: mov rax, qword ptr [rbp - 0x20]
    rax = v3342;

    // 0x1811336ea: or rcx, r10
    rcx = t53;

    // 0x1811336ed: sete bl
    rbx = t54;

    // 0x1811336fa: mov r11, r13
    r11 = v3501;

    // 0x1811336fd: xor r11, r10
    r11 = t55;

    // 0x181133700: imul r11, r10
    r11 = t56;

    // 0x181133704: mov rcx, r11
    rcx = v3826;

    // 0x181133707: shr rcx, 0x3c
    rcx = t57;

    // 0x18113370b: mov r15, r11
    r15 = v3826;

    // 0x18113370e: shr r15, 0x20
    r15 = t58;

    // 0x181133712: shr r15, cl
    r15 = t59;

    // 0x181133715: xor r15, r11
    r15 = t60;

    // 0x181133718: imul r15, r10
    r15 = t61;

    // 0x18113371c: xor r15, r9
    r15 = t62;

    // 0x18113372c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2673;

    // 0x181133733: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x18113373d: mov rax, qword ptr [rdx + 8]
    rax = v2059;

    // 0x181133745: mov rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x181133750: mov rax, qword ptr [rdx + 0x78]
    rax = v2048;

    // 0x18113375b: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x181133769: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x181133785: mov rax, qword ptr [rdx + 0x120]
    rax = v2058;

    // 0x181133790: mov rax, qword ptr [rdx + 0x138]
    rax = v2053;

    // 0x18113379e: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2411;

    // 0x1811337ac: mov rax, qword ptr [rdx + 0x178]
    rax = v2057;

    // 0x1811337ba: mov rax, qword ptr [rbp - 0x18]
    rax = v3037;

    // 0x1811337c7: sete al
    rax = t63;

    // 0x1811337ca: and eax, ebx
    rax = t64;

    // 0x1811337d0: imul r8, rax
    r8 = t65;

    // 0x1811337d7: mov rax, rcx
    rax = v4059;

    // 0x1811337eb: sub r10, r8
    r10 = t66;

    // 0x1811337ee: add r10, 0x3bc3d
    r10 = t67;

    // 0x1811337ff: mov r9, r13
    r9 = v4030;

    // 0x181133802: xor r9, rdx
    r9 = v4097;

    // 0x181133809: mov rcx, r9
    rcx = v4108;

    // 0x181133810: mov rsi, r9
    rsi = v4108;

    // 0x18113381e: add r10, r8
    r10 = v4055;

    // 0x181133832: mov r9, r13
    r9 = v4030;

    // 0x181133835: xor r9, r8
    r9 = v4160;

    // 0x18113383c: mov rcx, r9
    rcx = v4171;

    // 0x181133843: mov rdx, r9
    rdx = v4171;

    // 0x181133861: mov r9, r13
    r9 = v4030;

    // 0x181133864: xor r9, r8
    r9 = v4218;

    // 0x18113386b: mov rcx, r9
    rcx = v4229;

    // 0x181133872: mov r11, r9
    r11 = v4229;

    // 0x1811338ad: mov r9, r13
    r9 = v4030;

    // 0x1811338b0: xor r9, r8
    r9 = v4301;

    // 0x1811338b7: mov rcx, r9
    rcx = v4312;

    // 0x1811338be: mov r11, r9
    r11 = v4312;

    // 0x1811338df: mov rax, qword ptr [rbp - 0x50]
    rax = v2917;

    // 0x181133900: sub rdx, r10
    rdx = t68;

    // 0x181133907: mov r14, rdx
    r14 = v4404;

    // 0x181133972: mov rsi, r13
    rsi = v4030;

    // 0x181133975: xor rsi, r8
    rsi = v4568;

    // 0x18113397c: mov rcx, rsi
    rcx = v4579;

    // 0x181133983: mov r11, rsi
    r11 = v4579;

    // 0x18113399a: mov r15, r13
    r15 = v4030;

    // 0x18113399d: xor r15, r9
    r15 = v4615;

    // 0x1811339a4: mov rcx, r15
    rcx = v4626;

    // 0x1811339ab: mov rsi, r15
    rsi = v4626;

    // 0x1811339ca: mov r9, r13
    r9 = v4030;

    // 0x1811339cd: xor r9, r8
    r9 = v4670;

    // 0x1811339d4: mov rcx, r9
    rcx = v4681;

    // 0x1811339db: mov r15, r9
    r15 = v4681;

    // 0x181133a1b: mov r15, r14
    r15 = v4408;

    // 0x181133a22: mov r8, r10
    r8 = v4141;

    // 0x181133a2c: add r10, r14
    r10 = v4141;

    // 0x181133a39: sub rdi, r10
    rdi = t69;

    // 0x181133a50: mov r9, r13
    r9 = v4030;

    // 0x181133a53: xor r9, rsi
    r9 = v4837;

    // 0x181133a5a: mov rcx, r9
    rcx = v4848;

    // 0x181133a61: mov rbx, r9
    rbx = v4848;

    // 0x181133a72: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3658;

    // 0x181133a76: mov r14, qword ptr [rbp - 0x28]
    r14 = v3109;

    // 0x181133aa9: mov r9, rcx
    r9 = v4937;

    // 0x181133aba: mov rdx, r13
    rdx = v4030;

    // 0x181133abd: xor rdx, rax
    rdx = v4957;

    // 0x181133ac4: mov rcx, rdx
    rcx = v4968;

    // 0x181133acb: mov r14, rdx
    r14 = v4968;

    // 0x181133adf: mov rax, r14
    rax = v5008;

    // 0x181133ae2: sub rax, r8
    rax = t70;

    // 0x181133ae5: sub rax, r15
    rax = v5017;

    // 0x181133aef: sub rax, rdi
    rax = v5025;

    // 0x181133afc: add r12, rax
    r12 = t71;

    // 0x181133b09: mov r15, qword ptr [rbp - 0x100]
    r15 = v4015;

    // 0x181133b10: mov rsi, r15
    rsi = v5064;

    // 0x181133b13: xor rsi, rdx
    rsi = t72;

    // 0x181133b16: imul rsi, rdx
    rsi = t73;

    // 0x181133b1a: mov rcx, rsi
    rcx = v5075;

    // 0x181133b1d: shr rcx, 0x3c
    rcx = t74;

    // 0x181133b21: mov rax, rsi
    rax = v5075;

    // 0x181133b24: shr rax, 0x20
    rax = t75;

    // 0x181133b28: shr rax, cl
    rax = t76;

    // 0x181133b37: add rcx, r10
    rcx = v4806;

    // 0x181133b44: sub r11, rcx
    r11 = t77;

    // 0x181133b47: xor rax, rsi
    rax = t78;

    // 0x181133b4a: imul rax, rdx
    rax = t79;

    // 0x181133b58: mov rsi, r15
    rsi = v5064;

    // 0x181133b5b: xor rsi, rdx
    rsi = t80;

    // 0x181133b5e: imul rsi, rdx
    rsi = t81;

    // 0x181133b62: mov rcx, rsi
    rcx = v5161;

    // 0x181133b65: shr rcx, 0x3c
    rcx = t82;

    // 0x181133b69: mov r9, rsi
    r9 = v5161;

    // 0x181133b6c: shr r9, 0x20
    r9 = t83;

    // 0x181133b70: shr r9, cl
    r9 = t84;

    // 0x181133b73: xor r9, rsi
    r9 = t85;

    // 0x181133b76: imul r9, rdx
    r9 = t86;

    // 0x181133b7a: xor r9, rax
    r9 = t87;

    // 0x181133b87: xor rdx, r9
    rdx = t88;

    // 0x181133b94: mov r9, r15
    r9 = v5064;

    // 0x181133b97: xor r9, rsi
    r9 = t89;

    // 0x181133b9a: imul r9, rsi
    r9 = t90;

    // 0x181133b9e: mov rcx, r9
    rcx = v5228;

    // 0x181133ba1: shr rcx, 0x3c
    rcx = t91;

    // 0x181133ba5: mov rbx, r9
    rbx = v5228;

    // 0x181133ba8: shr rbx, 0x20
    rbx = t92;

    // 0x181133bac: shr rbx, cl
    rbx = t93;

    // 0x181133baf: xor rbx, r9
    rbx = t94;

    // 0x181133bb2: imul rbx, rsi
    rbx = t95;

    // 0x181133bb6: xor rbx, rax
    rbx = t96;

    // 0x181133bc3: xor rcx, rbx
    rcx = t97;

    // 0x181133bc6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2917;

    // 0x181133bcc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2963;

    // 0x181133bdb: or rcx, rdx
    rcx = t98;

    // 0x181133bde: sete dl
    rdx = t99;

    // 0x181133be1: and dl, sil
    rdx = t100;

    // 0x181133bee: mov rdi, r15
    rdi = v5064;

    // 0x181133bf1: xor rdi, rsi
    rdi = t101;

    // 0x181133bf4: imul rdi, rsi
    rdi = t102;

    // 0x181133bf8: mov rcx, rdi
    rcx = v5330;

    // 0x181133bfb: shr rcx, 0x3c
    rcx = t103;

    // 0x181133bff: mov r9, rdi
    r9 = v5330;

    // 0x181133c02: shr r9, 0x20
    r9 = t104;

    // 0x181133c06: shr r9, cl
    r9 = t105;

    // 0x181133c09: xor r9, rdi
    r9 = t106;

    // 0x181133c0c: imul r9, rsi
    r9 = t107;

    // 0x181133c10: xor r9, rax
    r9 = t108;

    // 0x181133c25: sete sil
    rsi = t109;

    // 0x181133c35: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3675;

    // 0x181133c39: mov rcx, qword ptr [rcx + rdx]
    rcx = v4881;

    // 0x181133c41: mov rcx, qword ptr [rbp - 8]
    rcx = v3692;

    // 0x181133c45: mov rcx, qword ptr [rcx + rdx]
    rcx = v4881;

    // 0x181133c49: or r8, rsi
    r8 = v5393;

    // 0x181133c53: sub rcx, r15
    rcx = t110;

    // 0x181133c61: add rcx, r15
    rcx = v5064;

    // 0x181133c72: xor r15, rdi
    r15 = t111;

    // 0x181133c75: imul r15, rdi
    r15 = t112;

    // 0x181133c79: mov rcx, r15
    rcx = v5490;

    // 0x181133c7c: shr rcx, 0x3c
    rcx = t113;

    // 0x181133c80: mov rdx, r15
    rdx = v5490;

    // 0x181133c83: shr rdx, 0x20
    rdx = t114;

    // 0x181133c87: shr rdx, cl
    rdx = t115;

    // 0x181133c8a: xor rdx, r15
    rdx = t116;

    // 0x181133c8d: imul rdx, rdi
    rdx = t117;

    // 0x181133c91: xor rdx, rax
    rdx = t118;

    // 0x181133c9e: add rax, rdx
    rax = t119;

    // 0x181133ca5: sub rdx, qword ptr [rbp - 0xf8]
    rdx = t120;

    // 0x181133cac: sub rdx, qword ptr [rbp - 0x68]
    rdx = v5558;

    // 0x181133cb0: sub rdx, qword ptr [rbp - 0x108]
    rdx = v5566;

    // 0x181133cb7: sub rdx, r12
    rdx = v5574;

    // 0x181133cba: sub rdx, r11
    rdx = v5582;

    // 0x181133cc7: add rax, rdx
    rax = t121;

    // 0x181133cca: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3885;

    // 0x181133cd1: add r10, rbx
    r10 = t122;

    // 0x181133cd4: add r10, qword ptr [rbp - 0x28]
    r10 = v5610;

    // 0x181133cd8: add r10, r11
    r10 = v5618;

    // 0x181133ce5: add rcx, r10
    rcx = t123;

    // 0x181133cec: add rcx, rax
    rcx = v5636;

    // 0x181133cef: mov rsi, rcx
    rsi = v5648;

    // 0x181133cfd: mov rax, qword ptr [rbp - 0x38]
    rax = v3707;

    // 0x181133d01: mov rax, qword ptr [rax + rcx]
    rax = v4881;

    // 0x181133d05: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3722;

    // 0x181133d09: mov rdx, qword ptr [rdx + rcx]
    rdx = v4881;

    // 0x181133d11: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x181133d18: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3737;

    // 0x181133d1f: mov rdx, qword ptr [rdx + rcx]
    rdx = v4881;

    // 0x181133d27: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3752;

    // 0x181133d2b: mov rdx, qword ptr [rdx + rcx]
    rdx = v4881;

    // 0x181133d33: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3769;

    // 0x181133d37: mov r15, qword ptr [rdx + rcx]
    r15 = v4881;

    // 0x181133d3b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3784;

    // 0x181133d3f: mov r9, qword ptr [rdx + rcx]
    r9 = v4881;

    // 0x181133d46: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3898;

    // 0x181133d4a: sub rax, rdx
    rax = t124;

    // 0x181133d51: add rax, rdx
    rax = v5741;

    // 0x181133d73: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3976;

    // 0x181133d77: xor rdx, rdi
    rdx = t125;

    // 0x181133d7e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3924;

    // 0x181133d85: sub rsi, rdx
    rsi = t126;

    // 0x181133d88: mov r8, qword ptr [rbp - 0x18]
    r8 = v4037;

    // 0x181133d8c: mov rax, r8
    rax = v5823;

    // 0x181133d8f: imul rax, rsi
    rax = t127;

    // 0x181133d93: xor rcx, rdi
    rcx = t128;

    // 0x181133d96: sub rcx, rdx
    rcx = t129;

    // 0x181133d99: sub rcx, rax
    rcx = t130;

    // 0x181133d9c: sub rsi, rax
    rsi = t131;

    // 0x181133d9f: lea r10, [rax + rdx]
    r10 = t132;

    // 0x181133da3: mov rax, qword ptr [rbp - 0xc0]
    rax = v4059;

    // 0x181133dae: add r10, rcx
    r10 = v5862;

    // 0x181133db5: sub rsi, rcx
    rsi = v5854;

    // 0x181133dbf: sub rdi, rdx
    rdi = t133;

    // 0x181133dc2: mov r10, r8
    r10 = v5823;

    // 0x181133dcc: or r10, rax
    r10 = v5916;

    // 0x181133dd3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4381;

    // 0x181133dda: or r10, r12
    r10 = v5929;

    // 0x181133ddd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4937;

    // 0x181133de1: or r10, rdx
    r10 = v5949;

    // 0x181133de4: mov r11, qword ptr [rbp - 0x90]
    r11 = v4762;

    // 0x181133deb: or r10, r11
    r10 = v5958;

    // 0x181133dee: imul r10, rdi
    r10 = t134;

    // 0x181133e00: mov rax, qword ptr [rbp - 0xa8]
    rax = v4002;

    // 0x181133e07: sub rcx, rax
    rcx = v5980;

    // 0x181133e0e: add rax, rcx
    rax = v5994;

    // 0x181133e1f: sub r8, rax
    r8 = v6008;

    // 0x181133e26: sub r13, rax
    r13 = v4030;

    // 0x181133e29: add rax, r8
    rax = v6020;

    // 0x181133e33: sub r13, r8
    r13 = v6024;

    // 0x181133e36: mov rsi, r13
    rsi = v6051;

    // 0x181133e39: add r8, rcx
    r8 = v5994;

    // 0x181133e5e: add r9, rdi
    r9 = v5728;

    // 0x181133e61: add r13, rdi
    r13 = v6079;

    // 0x181133e68: sub r9, r13
    r9 = v6093;

    // 0x181133e89: mov rax, qword ptr [rbp - 0x18]
    rax = v5929;

    // 0x181133e8d: imul r14, rax
    r14 = t135;

    // 0x181133e9b: imul rax, rcx
    rax = t136;

    // 0x181133ea9: add rcx, rax
    rcx = t137;

    // 0x181133eb4: sub rax, rcx
    rax = v6160;

    // 0x181133ec1: add rcx, rax
    rcx = t138;

    // 0x181133ecc: sub rax, rcx
    rax = v6189;

    // 0x181133ed9: add rcx, rax
    rcx = t139;

    // 0x181133ee4: sub rax, rcx
    rax = v6222;

    // 0x181133ef1: add rcx, rax
    rcx = t140;

    // 0x181133ef4: sub r15, qword ptr [rbp - 0xd8]
    r15 = t141;

    // 0x181133efb: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5421;

    // 0x181133f0a: mov r12, qword ptr [rbp - 0x110]
    r12 = v3950;

    // 0x181133f11: mov r11, qword ptr [rbp - 0x10]
    r11 = v5404;

    // 0x181133f15: sub r11, r12
    r11 = t142;

    // 0x181133f1c: mov rax, qword ptr [rbp - 8]
    rax = v5694;

    // 0x181133f2f: mov r15, qword ptr [rbp - 0x30]
    r15 = v5677;

    // 0x181133f33: sub r15, qword ptr [rbp - 0x58]
    r15 = t143;

    // 0x181133f37: sub r15, r10
    r15 = t144;

    // 0x181133f3e: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3989;

    // 0x181133f45: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5709;

    // 0x181133f49: sub rbx, rdi
    rbx = t145;

    // 0x181133f58: mov rax, rdx
    rax = v5956;

    // 0x181133f5b: add r8, rsi
    r8 = v6377;

    // 0x181133f65: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6131;

    // 0x181133f79: mov rdx, r9
    rdx = v6281;

    // 0x181133f7c: or rdx, qword ptr [rbp - 0xb8]
    rdx = v4381;

    // 0x181133f83: or rdx, rax
    rdx = v6392;

    // 0x181133f86: or rdx, qword ptr [rbp - 0x90]
    rdx = v4762;

    // 0x181133f8d: mov rax, qword ptr [rbp - 0xa0]
    rax = v5889;

    // 0x181133f98: add rax, qword ptr [rbp - 0x80]
    rax = v5870;

    // 0x181133f9c: mov r9, qword ptr [rbp - 0x98]
    r9 = v2673;

    // 0x181133fa7: mov rax, qword ptr [rbp - 0x120]
    rax = v3937;

    // 0x181133fae: sub rax, rdi
    rax = t146;

    // 0x181133fb1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5823;

    // 0x181133fb8: imul rsi, rax
    rsi = t147;

    // 0x181133fbc: add r11, r12
    r11 = v6298;

    // 0x181133fc3: sub r12, rdi
    r12 = t148;

    // 0x181133fc6: mov r11, rdi
    r11 = v6361;

    // 0x181133fc9: sub r12, rsi
    r12 = t149;

    // 0x181133fd4: sub rax, rsi
    rax = t150;

    // 0x181133fd7: add rdi, rsi
    rdi = t151;

    // 0x181133fda: add rdi, r12
    rdi = v6561;

    // 0x181133fdd: sub rax, r12
    rax = v6553;

    // 0x181133fe4: add rax, rdi
    rax = v6569;

    // 0x181133fee: mov rax, qword ptr [rbp - 0x68]
    rax = v6283;

    // 0x181133ff2: add rax, qword ptr [rbp - 0xd8]
    rax = v3501;

    // 0x181134000: mov rax, qword ptr [rbp - 0x10]
    rax = v6512;

    // 0x18113400b: mov rax, qword ptr [rbp - 8]
    rax = v6324;

    // 0x18113400f: add rax, qword ptr [rbp - 0xd0]
    rax = v3963;

    // 0x18113401d: mov rax, qword ptr [rbp - 0x58]
    rax = v5795;

    // 0x181134021: add rax, r10
    rax = t152;

    // 0x181134024: add r15, rax
    r15 = v6665;

    // 0x18113402e: add rbx, r11
    rbx = v6539;

    // 0x181134038: mov rax, qword ptr [rbp - 0xa8]
    rax = v6032;

    // 0x18113403f: add rax, qword ptr [rbp - 0x30]
    rax = v6377;

    // 0x181134043: add r8, rax
    r8 = v6713;

    // 0x18113404d: mov rax, qword ptr [rbp - 0x48]
    rax = v5462;

    // 0x18113406a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3885;

    // 0x181134071: add rax, rdx
    rax = v6759;

    // 0x181134074: add rax, r13
    rax = v6761;

    // 0x181134084: add rcx, qword ptr [rbp - 0x20]
    rcx = v6779;

    // 0x1811340b1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5539;

    // 0x1811340bd: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3911;

    // 0x1811340d4: add rax, rsi
    rax = v6854;

    // 0x1811340de: add r14, rcx
    r14 = t153;

    // 0x1811340e1: add r14, qword ptr [rbp - 0x18]
    r14 = v6881;

    // 0x1811340e5: add r14, qword ptr [rbp - 0x78]
    r14 = v6889;

    // 0x1811340e9: add r14, qword ptr [rbp - 0x70]
    r14 = v6897;

    // 0x1811340ed: add r14, qword ptr [rbp - 0x38]
    r14 = v6905;

    // 0x1811340fb: add rax, r14
    rax = t154;

    // 0x1811340fe: add rax, qword ptr [rbp - 0x28]
    rax = t155;

    // 0x181134102: mov r12, r9
    r12 = v6483;

    // 0x18113410c: pop rbp
    rbp = v2057;

    // 0x1803a3616: mov rsp, r12
    rsp = v6939;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5755;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6475;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6589;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6610;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6629;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6644;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6673;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6692;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6721;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6740;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v6981;

    // 0x180198970: mov r8, rcx
    r8 = v6981;

    // 0x180198973: imul r8, rax
    r8 = t156;

    // 0x180198977: mov r14, r8
    r14 = v7119;

    // 0x18019897a: shr r14, 0x20
    r14 = t157;

    // 0x18019897e: mov rcx, r8
    rcx = v7119;

    // 0x180198981: shr rcx, 0x3c
    rcx = t158;

    // 0x180198985: shr r14, cl
    r14 = t159;

    // 0x180198988: mov rsi, rdx
    rsi = v6983;

    // 0x18019898b: xor r14, r8
    r14 = t160;

    // 0x18019898e: imul r14, rax
    r14 = t161;

    // 0x180198992: xor r14, rdi
    r14 = t162;

    // 0x18019899f: imul rax, r14
    rax = t163;

    // 0x1801989aa: neg rax
    rax = t164;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t165;

    // 0x1801989c6: neg rax
    rax = t166;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t167;

    // 0x1801989e2: neg rax
    rax = t168;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t169;

    // 0x180198a01: xor r8, rdi
    r8 = t170;

    // 0x180198a04: xor r8, rax
    r8 = t171;

    // 0x180198a11: imul rax, r14
    rax = t172;

    // 0x180198a1c: sub r9, rax
    r9 = t173;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t174;
    *(uint8_t*)0x7fff001fee4e = t175;
    *(uint8_t*)0x7fff001fee4d = t176;
    *(uint8_t*)0x7fff001fee4c = t177;
    *(uint8_t*)0x7fff001fee4b = t178;
    *(uint8_t*)0x7fff001fee4a = t179;
    *(uint8_t*)0x7fff001fee49 = t180;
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
    *(uint8_t*)0x7fff001fee7f = t181;
    *(uint8_t*)0x7fff001fee7e = t182;
    *(uint8_t*)0x7fff001fee7d = t183;
    *(uint8_t*)0x7fff001fee7c = t184;
    *(uint8_t*)0x7fff001fee7b = t185;
    *(uint8_t*)0x7fff001fee7a = t186;
    *(uint8_t*)0x7fff001fee79 = t187;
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
    *(uint8_t*)0x7fff001fee27 = t188;
    *(uint8_t*)0x7fff001fee26 = t189;
    *(uint8_t*)0x7fff001fee25 = t190;
    *(uint8_t*)0x7fff001fee24 = t191;
    *(uint8_t*)0x7fff001fee23 = t192;
    *(uint8_t*)0x7fff001fee22 = t193;
    *(uint8_t*)0x7fff001fee21 = t194;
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
    *(uint8_t*)0x7fff001feebf = t195;
    *(uint8_t*)0x7fff001feebe = t196;
    *(uint8_t*)0x7fff001feebd = t197;
    *(uint8_t*)0x7fff001feebc = t198;
    *(uint8_t*)0x7fff001feebb = t199;
    *(uint8_t*)0x7fff001feeba = t200;
    *(uint8_t*)0x7fff001feeb9 = t201;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t202;
    *(uint8_t*)0x7fff001feec6 = t203;
    *(uint8_t*)0x7fff001feec5 = t204;
    *(uint8_t*)0x7fff001feec4 = t205;
    *(uint8_t*)0x7fff001feec3 = t206;
    *(uint8_t*)0x7fff001feec2 = t207;
    *(uint8_t*)0x7fff001feec1 = t208;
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
    *(uint8_t*)0x7fff001feee7 = t209;
    *(uint8_t*)0x7fff001feee6 = t210;
    *(uint8_t*)0x7fff001feee5 = t211;
    *(uint8_t*)0x7fff001feee4 = t212;
    *(uint8_t*)0x7fff001feee3 = t213;
    *(uint8_t*)0x7fff001feee2 = t214;
    *(uint8_t*)0x7fff001feee1 = t215;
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
    *(uint8_t*)0x7fff001feeff = t216;
    *(uint8_t*)0x7fff001feefe = t217;
    *(uint8_t*)0x7fff001feefd = t218;
    *(uint8_t*)0x7fff001feefc = t219;
    *(uint8_t*)0x7fff001feefb = t220;
    *(uint8_t*)0x7fff001feefa = t221;
    *(uint8_t*)0x7fff001feef9 = t222;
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
    *(uint8_t*)0x7fff001fef0f = t223;
    *(uint8_t*)0x7fff001fef0e = t224;
    *(uint8_t*)0x7fff001fef0d = t225;
    *(uint8_t*)0x7fff001fef0c = t226;
    *(uint8_t*)0x7fff001fef0b = t227;
    *(uint8_t*)0x7fff001fef0a = t228;
    *(uint8_t*)0x7fff001fef09 = t229;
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
    *(uint8_t*)0x7fff001fef37 = t230;
    *(uint8_t*)0x7fff001fef36 = t231;
    *(uint8_t*)0x7fff001fef35 = t232;
    *(uint8_t*)0x7fff001fef34 = t233;
    *(uint8_t*)0x7fff001fef33 = t234;
    *(uint8_t*)0x7fff001fef32 = t235;
    *(uint8_t*)0x7fff001fef31 = t236;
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
    *(uint8_t*)0x7fff001fef67 = t237;
    *(uint8_t*)0x7fff001fef66 = t238;
    *(uint8_t*)0x7fff001fef65 = t239;
    *(uint8_t*)0x7fff001fef64 = t240;
    *(uint8_t*)0x7fff001fef63 = t241;
    *(uint8_t*)0x7fff001fef62 = t242;
    *(uint8_t*)0x7fff001fef61 = t243;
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
    *(uint8_t*)0x7fff001fef7f = t244;
    *(uint8_t*)0x7fff001fef7e = t245;
    *(uint8_t*)0x7fff001fef7d = t246;
    *(uint8_t*)0x7fff001fef7c = t247;
    *(uint8_t*)0x7fff001fef7b = t248;
    *(uint8_t*)0x7fff001fef7a = t249;
    *(uint8_t*)0x7fff001fef79 = t250;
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
    *(uint8_t*)0x7fff001fefbf = t251;
    *(uint8_t*)0x7fff001fefbe = t252;
    *(uint8_t*)0x7fff001fefbd = t253;
    *(uint8_t*)0x7fff001fefbc = t254;
    *(uint8_t*)0x7fff001fefbb = t255;
    *(uint8_t*)0x7fff001fefba = t256;
    *(uint8_t*)0x7fff001fefb9 = t257;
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

    // 0x1803e5b2c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ce2e70: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ce2e81: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181133392: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811333ad: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1811333b9: mov esi, r8d
    *(bytes<0>*)<sym> = t258;

    // 0x1811333bc: and esi, edx
    *(bytes<0>*)<sym> = t259;

    // 0x1811333be: lea eax, [r8 + 4]
    *(bytes<0>*)<sym> = t260;

    // 0x1811333c2: and eax, edx
    *(bytes<0>*)<sym> = t261;

    // 0x1811333ce: mov ebx, edi
    *(bytes<0>*)<sym> = t262;

    // 0x1811333d0: and ebx, edx
    *(bytes<0>*)<sym> = t263;

    // 0x1811333d2: cmp eax, esi
    *(bytes<0>*)<sym> = t264;

    // 0x1811333d4: adc edi, 0
    *(bytes<0>*)<sym> = t265;

    // 0x1811333d7: and edx, edi
    *(bytes<0>*)<sym> = t266;

    // 0x1811333e7: cmp edx, ebx
    *(bytes<0>*)<sym> = t267;

    // 0x1811333f5: movzx esi, si
    *(bytes<0>*)<sym> = t268;
    *(bytes<0>*)<sym> = t269;

    // 0x181133418: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7f9932de8f1d81c2;

    // 0x181133421: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2963;

    // 0x181133431: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdef40c18d2ef677e;

    // 0x181133437: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181133444: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdef40c18d2ef677d;

    // 0x181133461: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t270;
    *(uint8_t*)0x7fff001fee1e = t271;
    *(uint8_t*)0x7fff001fee1d = t272;
    *(uint8_t*)0x7fff001fee1c = t273;
    *(uint8_t*)0x7fff001fee1b = t274;
    *(uint8_t*)0x7fff001fee1a = t275;
    *(uint8_t*)0x7fff001fee19 = t276;
    *(uint64_t*)0x7fff001fee18 = v3037;

    // 0x181133485: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3079;

    // 0x1811334a3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3109;

    // 0x1811334b4: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x33;
    *(uint8_t*)0x7fff001fede6 = 0x66;
    *(uint8_t*)0x7fff001fede5 = 0x6;
    *(uint8_t*)0x7fff001fede4 = 0x36;
    *(uint8_t*)0x7fff001fede3 = 0xf4;
    *(uint8_t*)0x7fff001fede2 = 0x2b;
    *(uint8_t*)0x7fff001fede1 = 0x31;
    *(uint64_t*)0x7fff001fede0 = v2917;

    // 0x1811334c8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3158;

    // 0x1811334e9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3196;

    // 0x18113357e: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3342;

    // 0x181133653: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t277;
    *(uint8_t*)0x7fff001fed5e = t278;
    *(uint8_t*)0x7fff001fed5d = t279;
    *(uint8_t*)0x7fff001fed5c = t280;
    *(uint8_t*)0x7fff001fed5b = t281;
    *(uint8_t*)0x7fff001fed5a = t282;
    *(uint8_t*)0x7fff001fed59 = t283;
    *(uint64_t*)0x7fff001fed58 = v3501;

    // 0x181133695: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3658;

    // 0x1811336a1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3675;

    // 0x1811336ad: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3692;

    // 0x1811336b5: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3707;

    // 0x1811336bd: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3722;

    // 0x1811336c5: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3737;

    // 0x1811336d0: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3752;

    // 0x1811336dc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3769;

    // 0x1811336e4: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3784;

    // 0x181133729: cmp r15, rcx
    *(bytes<0>*)<sym> = t284;

    // 0x181133736: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x32;
    *(uint8_t*)0x7fff001fed6e = 0x38;
    *(uint8_t*)0x7fff001fed6d = 0x2b;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc3;
    *(uint8_t*)0x7fff001fed6a = 0xcc;
    *(uint8_t*)0x7fff001fed69 = 0x11;
    *(uint64_t*)0x7fff001fed68 = v3885;

    // 0x181133741: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t285;
    *(uint8_t*)0x7fff001fedde = t286;
    *(uint8_t*)0x7fff001feddd = t287;
    *(uint8_t*)0x7fff001feddc = t288;
    *(uint8_t*)0x7fff001feddb = t289;
    *(uint8_t*)0x7fff001fedda = t290;
    *(uint8_t*)0x7fff001fedd9 = t291;
    *(uint64_t*)0x7fff001fedd8 = v3898;

    // 0x181133749: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v3911;

    // 0x181133754: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t292;
    *(uint8_t*)0x7fff001fed96 = t293;
    *(uint8_t*)0x7fff001fed95 = t294;
    *(uint8_t*)0x7fff001fed94 = t295;
    *(uint8_t*)0x7fff001fed93 = t296;
    *(uint8_t*)0x7fff001fed92 = t297;
    *(uint8_t*)0x7fff001fed91 = t298;
    *(uint64_t*)0x7fff001fed90 = v3924;

    // 0x181133762: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t299;
    *(uint8_t*)0x7fff001fed16 = t300;
    *(uint8_t*)0x7fff001fed15 = t301;
    *(uint8_t*)0x7fff001fed14 = t302;
    *(uint8_t*)0x7fff001fed13 = t303;
    *(uint8_t*)0x7fff001fed12 = t304;
    *(uint8_t*)0x7fff001fed11 = t305;
    *(uint64_t*)0x7fff001fed10 = v3937;

    // 0x181133770: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t306;
    *(uint8_t*)0x7fff001fed26 = t307;
    *(uint8_t*)0x7fff001fed25 = t308;
    *(uint8_t*)0x7fff001fed24 = t309;
    *(uint8_t*)0x7fff001fed23 = t310;
    *(uint8_t*)0x7fff001fed22 = t311;
    *(uint8_t*)0x7fff001fed21 = t312;
    *(uint64_t*)0x7fff001fed20 = v3950;

    // 0x18113377e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3963;

    // 0x18113378c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t313;
    *(uint8_t*)0x7fff001fedc6 = t314;
    *(uint8_t*)0x7fff001fedc5 = t315;
    *(uint8_t*)0x7fff001fedc4 = t316;
    *(uint8_t*)0x7fff001fedc3 = t317;
    *(uint8_t*)0x7fff001fedc2 = t318;
    *(uint8_t*)0x7fff001fedc1 = t319;
    *(uint64_t*)0x7fff001fedc0 = v3976;

    // 0x181133797: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t320;
    *(uint8_t*)0x7fff001fed1e = t321;
    *(uint8_t*)0x7fff001fed1d = t322;
    *(uint8_t*)0x7fff001fed1c = t323;
    *(uint8_t*)0x7fff001fed1b = t324;
    *(uint8_t*)0x7fff001fed1a = t325;
    *(uint8_t*)0x7fff001fed19 = t326;
    *(uint64_t*)0x7fff001fed18 = v3989;

    // 0x1811337a5: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4002;

    // 0x1811337b3: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t327;
    *(uint8_t*)0x7fff001fed36 = t328;
    *(uint8_t*)0x7fff001fed35 = t329;
    *(uint8_t*)0x7fff001fed34 = t330;
    *(uint8_t*)0x7fff001fed33 = t331;
    *(uint8_t*)0x7fff001fed32 = t332;
    *(uint8_t*)0x7fff001fed31 = t333;
    *(uint64_t*)0x7fff001fed30 = v4015;

    // 0x1811337ca: and eax, ebx
    *(bytes<0>*)<sym> = t334;

    // 0x1811337cc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t335;
    *(uint8_t*)0x7fff001fee1e = t336;
    *(uint8_t*)0x7fff001fee1d = t337;
    *(uint8_t*)0x7fff001fee1c = t338;
    *(uint8_t*)0x7fff001fee1b = t339;
    *(uint8_t*)0x7fff001fee1a = t340;
    *(uint8_t*)0x7fff001fee19 = t341;
    *(uint64_t*)0x7fff001fee18 = v4037;

    // 0x1811337da: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4059;

    // 0x1811338ef: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4381;

    // 0x18113392d: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0xf00b;

    // 0x181133948: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0xf001;

    // 0x181133a14: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4762;

    // 0x181133a1e: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4408;

    // 0x181133a25: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t342;
    *(uint8_t*)0x7fff001fed3e = t343;
    *(uint8_t*)0x7fff001fed3d = t344;
    *(uint8_t*)0x7fff001fed3c = t345;
    *(uint8_t*)0x7fff001fed3b = t346;
    *(uint8_t*)0x7fff001fed3a = t347;
    *(uint8_t*)0x7fff001fed39 = t348;
    *(uint64_t*)0x7fff001fed38 = v4141;

    // 0x181133a7a: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fed87 = 0xbe;
    *(uint8_t*)0x7fff001fed86 = 0xcd;
    *(uint8_t*)0x7fff001fed85 = 0x29;
    *(uint8_t*)0x7fff001fed84 = 0x18;
    *(uint8_t*)0x7fff001fed83 = 0xb7;
    *(uint8_t*)0x7fff001fed82 = 0x37;
    *(uint8_t*)0x7fff001fed81 = 0xf2;
    *(uint64_t*)0x7fff001fed80 = v4881;

    // 0x181133a98: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8e4fd0fe4b89095a;

    // 0x181133aac: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4937;

    // 0x181133ae8: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4824;

    // 0x181133b33: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5108;

    // 0x181133c1d: cmp r9, rcx
    *(bytes<0>*)<sym> = t349;

    // 0x181133c3d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5404;

    // 0x181133c4c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5393;

    // 0x181133c56: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5421;

    // 0x181133c64: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t350;
    *(uint8_t*)0x7fff001fedee = t351;
    *(uint8_t*)0x7fff001feded = t352;
    *(uint8_t*)0x7fff001fedec = t353;
    *(uint8_t*)0x7fff001fedeb = t354;
    *(uint8_t*)0x7fff001fedea = t355;
    *(uint8_t*)0x7fff001fede9 = t356;
    *(uint64_t*)0x7fff001fede8 = v5462;

    // 0x181133ca1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t357;
    *(uint8_t*)0x7fff001fedd6 = t358;
    *(uint8_t*)0x7fff001fedd5 = t359;
    *(uint8_t*)0x7fff001fedd4 = t360;
    *(uint8_t*)0x7fff001fedd3 = t361;
    *(uint8_t*)0x7fff001fedd2 = t362;
    *(uint8_t*)0x7fff001fedd1 = t363;
    *(uint64_t*)0x7fff001fedd0 = v5539;

    // 0x181133cf2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t364;
    *(uint8_t*)0x7fff001fee0e = t365;
    *(uint8_t*)0x7fff001fee0d = t366;
    *(uint8_t*)0x7fff001fee0c = t367;
    *(uint8_t*)0x7fff001fee0b = t368;
    *(uint8_t*)0x7fff001fee0a = t369;
    *(uint8_t*)0x7fff001fee09 = t370;
    *(uint64_t*)0x7fff001fee08 = v5648;

    // 0x181133d0d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5677;

    // 0x181133d23: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5694;

    // 0x181133d2f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5709;

    // 0x181133d43: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = t371;
    *(uint8_t*)0x7fff001fee46 = t372;
    *(uint8_t*)0x7fff001fee45 = t373;
    *(uint8_t*)0x7fff001fee44 = t374;
    *(uint8_t*)0x7fff001fee43 = t375;
    *(uint8_t*)0x7fff001fee42 = t376;
    *(uint8_t*)0x7fff001fee41 = t377;
    *(uint64_t*)0x7fff001fee40 = v5656;

    // 0x181133d54: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
    *(uint64_t*)0x7fff001fee48 = v5755;

    // 0x181133d7a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t385;
    *(uint8_t*)0x7fff001fedde = t386;
    *(uint8_t*)0x7fff001feddd = t387;
    *(uint8_t*)0x7fff001feddc = t388;
    *(uint8_t*)0x7fff001feddb = t389;
    *(uint8_t*)0x7fff001fedda = t390;
    *(uint8_t*)0x7fff001fedd9 = t391;
    *(uint64_t*)0x7fff001fedd8 = v5795;

    // 0x181133db1: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t392;
    *(uint8_t*)0x7fff001fedb6 = t393;
    *(uint8_t*)0x7fff001fedb5 = t394;
    *(uint8_t*)0x7fff001fedb4 = t395;
    *(uint8_t*)0x7fff001fedb3 = t396;
    *(uint8_t*)0x7fff001fedb2 = t397;
    *(uint8_t*)0x7fff001fedb1 = t398;
    *(uint64_t*)0x7fff001fedb0 = v5870;

    // 0x181133db8: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t399;
    *(uint8_t*)0x7fff001fed96 = t400;
    *(uint8_t*)0x7fff001fed95 = t401;
    *(uint8_t*)0x7fff001fed94 = t402;
    *(uint8_t*)0x7fff001fed93 = t403;
    *(uint8_t*)0x7fff001fed92 = t404;
    *(uint8_t*)0x7fff001fed91 = t405;
    *(uint64_t*)0x7fff001fed90 = v5889;

    // 0x181133dc5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t406;
    *(uint8_t*)0x7fff001fedae = t407;
    *(uint8_t*)0x7fff001fedad = t408;
    *(uint8_t*)0x7fff001fedac = t409;
    *(uint8_t*)0x7fff001fedab = t339;
    *(uint8_t*)0x7fff001fedaa = t340;
    *(uint8_t*)0x7fff001feda9 = t341;
    *(uint64_t*)0x7fff001feda8 = v5823;

    // 0x181133dcf: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t410;
    *(uint8_t*)0x7fff001fee1e = t411;
    *(uint8_t*)0x7fff001fee1d = t412;
    *(uint8_t*)0x7fff001fee1c = t413;
    *(uint8_t*)0x7fff001fee1b = t339;
    *(uint8_t*)0x7fff001fee1a = t340;
    *(uint8_t*)0x7fff001fee19 = t341;
    *(uint64_t*)0x7fff001fee18 = v5929;

    // 0x181133e2c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6032;

    // 0x181133e7b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6131;

    // 0x181133eb0: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6174;

    // 0x181133ec8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6207;

    // 0x181133ee0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6240;

    // 0x181133f06: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6283;

    // 0x181133f2b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6324;

    // 0x181133f54: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6377;

    // 0x181133f6d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6416;

    // 0x181133f75: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6431;

    // 0x181133fa3: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t414;
    *(uint8_t*)0x7fff001feebe = t415;
    *(uint8_t*)0x7fff001feebd = t416;
    *(uint8_t*)0x7fff001feebc = t417;
    *(uint8_t*)0x7fff001feebb = t418;
    *(uint8_t*)0x7fff001feeba = t419;
    *(uint8_t*)0x7fff001feeb9 = t420;
    *(uint64_t*)0x7fff001feeb8 = v6475;

    // 0x181133fbf: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v6512;

    // 0x181133fe7: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t428;
    *(uint8_t*)0x7fff001feec6 = t429;
    *(uint8_t*)0x7fff001feec5 = t430;
    *(uint8_t*)0x7fff001feec4 = t431;
    *(uint8_t*)0x7fff001feec3 = t432;
    *(uint8_t*)0x7fff001feec2 = t433;
    *(uint8_t*)0x7fff001feec1 = t434;
    *(uint64_t*)0x7fff001feec0 = v6589;

    // 0x181133ff9: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t435;
    *(uint8_t*)0x7fff001feefe = t436;
    *(uint8_t*)0x7fff001feefd = t437;
    *(uint8_t*)0x7fff001feefc = t438;
    *(uint8_t*)0x7fff001feefb = t439;
    *(uint8_t*)0x7fff001feefa = t440;
    *(uint8_t*)0x7fff001feef9 = t441;
    *(uint64_t*)0x7fff001feef8 = v6610;

    // 0x181134004: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t442;
    *(uint8_t*)0x7fff001fef36 = t443;
    *(uint8_t*)0x7fff001fef35 = t444;
    *(uint8_t*)0x7fff001fef34 = t445;
    *(uint8_t*)0x7fff001fef33 = t446;
    *(uint8_t*)0x7fff001fef32 = t447;
    *(uint8_t*)0x7fff001fef31 = t448;
    *(uint64_t*)0x7fff001fef30 = v6629;

    // 0x181134016: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6644;

    // 0x181134027: mov qword ptr [r9 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v6673;

    // 0x181134031: mov qword ptr [r9 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t456;
    *(uint8_t*)0x7fff001fef7e = t457;
    *(uint8_t*)0x7fff001fef7d = t458;
    *(uint8_t*)0x7fff001fef7c = t459;
    *(uint8_t*)0x7fff001fef7b = t460;
    *(uint8_t*)0x7fff001fef7a = t461;
    *(uint8_t*)0x7fff001fef79 = t462;
    *(uint64_t*)0x7fff001fef78 = v6692;

    // 0x181134046: mov qword ptr [r9 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6721;

    // 0x181134051: mov qword ptr [r9 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t463;
    *(uint8_t*)0x7fff001fefbe = t464;
    *(uint8_t*)0x7fff001fefbd = t465;
    *(uint8_t*)0x7fff001fefbc = t466;
    *(uint8_t*)0x7fff001fefbb = t467;
    *(uint8_t*)0x7fff001fefba = t468;
    *(uint8_t*)0x7fff001fefb9 = t469;
    *(uint64_t*)0x7fff001fefb8 = v6740;

    // 0x181134088: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6787;

    // 0x1811340aa: mov qword ptr [r9 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6817;

    // 0x1811340d7: mov qword ptr [r9 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6862;

    // 0x1803a3619: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1803a361e;

    // 0x1803a3626: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1803a362b;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t470;
    *(uint8_t*)0x7fff001feff6 = t471;
    *(uint8_t*)0x7fff001feff5 = t472;
    *(uint8_t*)0x7fff001feff4 = t473;
    *(uint8_t*)0x7fff001feff3 = t474;
    *(uint8_t*)0x7fff001feff2 = t475;
    *(uint8_t*)0x7fff001feff1 = t476;
    *(uint64_t*)0x7fff001feff0 = v6989;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t477;
    *(uint8_t*)0x7fff001fefee = t478;
    *(uint8_t*)0x7fff001fefed = t479;
    *(uint8_t*)0x7fff001fefec = t480;
    *(uint8_t*)0x7fff001fefeb = t481;
    *(uint8_t*)0x7fff001fefea = t482;
    *(uint8_t*)0x7fff001fefe9 = t483;
    *(uint64_t*)0x7fff001fefe8 = v6993;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t484;
    *(uint8_t*)0x7fff001fefe6 = t485;
    *(uint8_t*)0x7fff001fefe5 = t486;
    *(uint8_t*)0x7fff001fefe4 = t487;
    *(uint8_t*)0x7fff001fefe3 = t488;
    *(uint8_t*)0x7fff001fefe2 = t489;
    *(uint8_t*)0x7fff001fefe1 = t490;
    *(uint64_t*)0x7fff001fefe0 = v7009;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t491;
    *(uint8_t*)0x7fff001fefde = t492;
    *(uint8_t*)0x7fff001fefdd = t493;
    *(uint8_t*)0x7fff001fefdc = t494;
    *(uint8_t*)0x7fff001fefdb = t495;
    *(uint8_t*)0x7fff001fefda = t496;
    *(uint8_t*)0x7fff001fefd9 = t497;
    *(uint64_t*)0x7fff001fefd8 = v6967;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t498;
    *(uint8_t*)0x7fff001fefd6 = t499;
    *(uint8_t*)0x7fff001fefd5 = t500;
    *(uint8_t*)0x7fff001fefd4 = t501;
    *(uint8_t*)0x7fff001fefd3 = t502;
    *(uint8_t*)0x7fff001fefd2 = t503;
    *(uint8_t*)0x7fff001fefd1 = t504;
    *(uint64_t*)0x7fff001fefd0 = v7001;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;
```
