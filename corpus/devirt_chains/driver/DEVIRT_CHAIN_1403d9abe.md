# Devirtualized pseudocode — chain driver_1403d9abe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9abe` |
| seed | `0xb0c941434624dd95` |
| insns_emulated | `1024` |
| expected_insns | `4008` |
| halt_reason | `cpu_fault=3 (disasm='wrmsr' va=0x1403bcbf8)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403bcbf8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 901 |
| raw mem_writes | 1140 |
| stmts after lifting | 2041 |
| constant-only writes before fold | 1109 |
| constant-only writes after fold  | 1109 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 574 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1d9
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1403bcbf8
```

## CSE common sub-expressions

```
    t1 = (v3154 ^ v3152)
    t2 = (v3156 * v3152)
    t3 = (v3167 >> 0x3c)
    t4 = (v3176 >> 0x20)
    t5 = (v3178 >> (zext<64>(extract<7:0>(v3169)) & 0x3f))
    t6 = (v3185 ^ v3163)
    t7 = (v3211 * v3152)
    t8 = (v3226 ^ v3224)
    t9 = (v3228 * v3224)
   t10 = (v3239 >> 0x3c)
   t11 = (v3248 >> 0x20)
   t12 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t13 = (v3257 ^ v3235)
   t14 = (v3273 ^ v3271)
   t15 = (v3275 * v3271)
   t16 = (v3286 >> 0x3c)
   t17 = (v3295 >> 0x20)
   t18 = (v3297 >> (zext<64>(extract<7:0>(v3288)) & 0x3f))
   t19 = (v3264 * v3224)
   t20 = (v3304 ^ v3282)
   t21 = (v3315 * v3271)
   t22 = (v3328 + v2057)
   t23 = (v3367 - v3348)
   t24 = (v3388 + v3369)
   t25 = (v3222 ^ v3311)
   t26 = (v3427 + v3409)
   t27 = (v3322 ^ v3311)
   t28 = (v3444 ^ v3437)
   t29 = concat(0x0, ((v3458 == 0) ? 0x1 : 0x0))
   t30 = (v3475 ^ v3473)
   t31 = (v3477 * v3473)
   t32 = (v3488 >> 0x3c)
   t33 = (v3497 >> 0x20)
   t34 = (v3499 >> (zext<64>(extract<7:0>(v3490)) & 0x3f))
   t35 = (v3506 ^ v3484)
   t36 = (v3513 * v3473)
   t37 = (v3520 ^ v3311)
   t38 = (v3531 ^ v3524)
   t39 = concat(0x0, ((v3545 == 0) ? 0x1 : 0x0))
   t40 = (v3540 | v3453)
   t41 = concat(0x0, ((v3572 == 1) ? 0x1 : 0x0))
   t42 = (v2930 ^ v3576)
   t43 = (v3578 * v3576)
   t44 = (v3589 >> 0x3c)
   t45 = (v3598 >> 0x20)
   t46 = (v3600 >> (zext<64>(extract<7:0>(v3591)) & 0x3f))
   t47 = (v3607 ^ v3585)
   t48 = (v3614 * v3576)
   t49 = (v3621 ^ v3311)
   t50 = concat(0x0, ((v3647 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v3647 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3666)
   t53 = (v3429 * v3674)
   t54 = (v3815 - v3791)
   t55 = concat(extract<63:8>(v3390), 0x1)
   t56 = (v3838 + v3791)
   t57 = (v4404 - v4396)
   t58 = (v4414 + v4406)
   t59 = (v4582 - v4501)
   t60 = concat(extract<63:8>(v4605), 0x0)
   t61 = (v4895 - v4501)
   t62 = (v4897 - v4609)
   t63 = (v4941 ^ v4939)
   t64 = (v4945 * v4939)
   t65 = (v4956 >> 0x3c)
   t66 = (v4965 >> 0x20)
   t67 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t68 = (v4981 + v4929)
   t69 = (v4974 ^ v4952)
   t70 = (v4991 * v4939)
   t71 = (v5004 ^ v5002)
   t72 = (v5006 * v5002)
   t73 = (v5017 >> 0x3c)
   t74 = (v5026 >> 0x20)
   t75 = (v5028 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
   t76 = (v5035 ^ v5013)
   t77 = (v5042 * v5002)
   t78 = (v5049 ^ v4998)
   t79 = (v5060 ^ v5053)
   t80 = (v5071 ^ v5069)
   t81 = (v5073 * v5069)
   t82 = (v5084 >> 0x3c)
   t83 = (v5093 >> 0x20)
   t84 = (v5095 >> (zext<64>(extract<7:0>(v5086)) & 0x3f))
   t85 = (v5102 ^ v5080)
   t86 = (v5109 * v5069)
   t87 = (v5116 ^ v4998)
   t88 = (v5129 ^ v5127)
   t89 = (v5144 * v5127)
   t90 = (v5155 >> 0x3c)
   t91 = (v5164 >> 0x20)
   t92 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t93 = (v5180 ^ v5120)
   t94 = (v5182 | v5062)
   t95 = (v5173 ^ v5151)
   t96 = (v5196 * v5127)
   t97 = (v5203 ^ v4998)
   t98 = (v5214 ^ v5207)
   t99 = (v5238 + v4501)
  t100 = (v5248 - v5240)
  t101 = (v5216 | v5189)
  t102 = concat(0x0, ((v5287 == 1) ? 0x1 : 0x0))
  t103 = (v5131 ^ v5291)
  t104 = (v5293 * v5291)
  t105 = (v5304 >> 0x3c)
  t106 = (v5313 >> 0x20)
  t107 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
  t108 = (v5322 ^ v5300)
  t109 = (v5411 * v5291)
  t110 = (v5418 ^ v4998)
  t111 = (v5422 - v4501)
  t112 = (v5429 - v4609)
  t113 = (v5445 - v5271)
  t114 = (v5461 + v5453)
  t115 = (v5240 + v5340)
  t116 = (v5471 + v5271)
  t117 = (v5487 + v5479)
  t118 = zext<?>(v5497)
  t119 = (v5463 * v5498)
  t120 = (v5489 + v5505)
  t121 = (v5353 - v5545)
  t122 = (v5560 + v5552)
  t123 = (v5570 | v3667)
  t124 = (v5592 * v5562)
  t125 = (v5612 - v5599)
  t126 = (v5628 + v5620)
  t127 = (v5644 | v5258)
  t128 = (v5562 - v5599)
  t129 = (v5671 - v5640)
  t130 = (v5679 * v5664)
  t131 = (v5599 + v5545)
  t132 = (v5691 + v5640)
  t133 = (v5707 + v5699)
  t134 = (v5709 + v5687)
  t135 = (v6146 | v6128)
  t136 = (v6175 - v6117)
  t137 = (v6185 * v6157)
  t138 = (v6187 + v6117)
  t139 = (v6193 - v6187)
  t140 = (v6177 - v6187)
  t141 = (v6201 + v6219)
  t142 = (v6211 - v6219)
  t143 = (v6231 * v5498)
  t144 = (v6239 + v6223)
  t145 = (v6262 | v3547)
  t146 = (v6271 | v6264)
  t147 = (v6348 + v3409)
  t148 = concat(extract<63:8>(v6187), 0x1)
  t149 = zext<?>(v6444)
  t150 = zext<?>(v6457)
  t151 = (v6356 >> 0x20)
  t152 = zext<?>(v6491)
  t153 = zext<?>(v6504)
  t154 = zext<?>(v6515)
  t155 = zext<?>(v6541)
  t156 = (v6565 * v6301)
  t157 = (v6571 | v6126)
  t158 = (v6591 + v6567)
  t159 = (v6567 - v6603)
  t160 = (v6626 + v6618)
  t161 = (v6661 + v6653)
  t162 = zext<?>(v6736)
  t163 = zext<?>(v6764)
  t164 = (v6653 - v6671)
  t165 = (v6804 + v6796)
  t166 = (v6575 | v6601)
  t167 = (v6829 | v6836)
  t168 = (v6859 * v6852)
  t169 = (v6865 + v6861)
  t170 = (v6867 * v2818)
  t171 = zext<?>(v6914)
  t172 = (v6915 + v6690)
  t173 = (v6925 - v6700)
  t174 = -(v6973)
  t175 = (v6985 * v5498)
  t176 = (v6993 + v6977)
  t177 = (v7016 * v7018)
  t178 = (v7024 + v7026)
  t179 = (v7018 * v7028)
  t180 = (v7034 * v7026)
  t181 = (v7036 + v7024)
  t182 = (v7040 - v7030)
  t183 = (v7060 * v7026)
  t184 = (v7062 + v7024)
  t185 = (v7066 - v7030)
  t186 = (v7030 + v7056)
  t187 = (v7074 - v7056)
  t188 = (v7098 + v3348)
  t189 = (v7028 - v7082)
  t190 = (v7082 + v7100)
  t191 = (v7155 - v7181)
  t192 = (v7171 + v7181)
  t193 = (v7185 * v6836)
  t194 = (v7193 + v7203)
  t195 = (v7230 * v7232)
  t196 = (v7262 * v7232)
  t197 = (v7232 * v7242)
  t198 = (v7250 + v7276)
  t199 = (v7284 - v7276)
  t200 = (v7300 * v7201)
  t201 = (v7308 + v7292)
  t202 = zext<?>(v7333)
  t203 = (v7334 + v3369)
  t204 = (v7346 * v7344)
  t205 = (v7336 - v7348)
  t206 = (v7344 - v7348)
  t207 = (v7348 + v7100)
  t208 = (v7360 - v7378)
  t209 = (v7368 + v7378)
  t210 = (v7382 * v7398)
  t211 = (v7390 + v7400)
  t212 = zext<?>(v7436)
  t213 = zext<?>(v7483)
  t214 = zext<?>(v7508)
  t215 = zext<?>(v7547)
  t216 = zext<?>(v7560)
  t217 = zext<?>(v7578)
  t218 = zext<?>(v7591)
  t219 = (v7726 + v7718)
  t220 = (v7718 - v7736)
  t221 = (v7748 + v7740)
  t222 = (v7750 * v7398)
  t223 = (v7020 + v7607)
  t224 = (v7762 + v6603)
  t225 = (v7778 + v6671)
  t226 = (v7794 + v7736)
  t227 = (v7802 + v7758)
  t228 = (v7818 + v7810)
  t229 = (v7820 + v5522)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v3348)
  t315 = extract<55:48>(v3348)
  t316 = extract<47:40>(v3348)
  t317 = extract<39:32>(v3348)
  t318 = extract<31:24>(v3348)
  t319 = extract<23:16>(v3348)
  t320 = extract<15:8>(v3348)
  t321 = extract<63:56>(v3369)
  t322 = extract<55:48>(v3369)
  t323 = extract<47:40>(v3369)
  t324 = extract<39:32>(v3369)
  t325 = extract<31:24>(v3369)
  t326 = extract<23:16>(v3369)
  t327 = extract<15:8>(v3369)
  t328 = extract<63:56>(v3390)
  t329 = extract<55:48>(v3390)
  t330 = extract<47:40>(v3390)
  t331 = extract<39:32>(v3390)
  t332 = extract<31:24>(v3390)
  t333 = extract<23:16>(v3390)
  t334 = extract<15:8>(v3390)
  t335 = extract<63:56>(v3409)
  t336 = extract<55:48>(v3409)
  t337 = extract<47:40>(v3409)
  t338 = extract<39:32>(v3409)
  t339 = extract<31:24>(v3409)
  t340 = extract<23:16>(v3409)
  t341 = extract<15:8>(v3409)
  t342 = (v3625 - v3632)
  t343 = (extract<31:0>(v3664) & extract<31:0>(v3574))
  t344 = extract<63:56>(v3667)
  t345 = extract<55:48>(v3667)
  t346 = extract<47:40>(v3667)
  t347 = extract<39:32>(v3667)
  t348 = extract<31:24>(v3666)
  t349 = extract<23:16>(v3666)
  t350 = extract<15:8>(v3666)
  t351 = extract<63:56>(v4501)
  t352 = extract<55:48>(v4501)
  t353 = extract<47:40>(v4501)
  t354 = extract<39:32>(v4501)
  t355 = extract<31:24>(v4501)
  t356 = extract<23:16>(v4501)
  t357 = extract<15:8>(v4501)
  t358 = extract<63:56>(v4609)
  t359 = extract<55:48>(v4609)
  t360 = extract<47:40>(v4609)
  t361 = extract<39:32>(v4609)
  t362 = extract<31:24>(v4609)
  t363 = extract<23:16>(v4609)
  t364 = extract<15:8>(v4609)
  t365 = extract<63:56>(v4943)
  t366 = extract<55:48>(v4943)
  t367 = extract<47:40>(v4943)
  t368 = extract<39:32>(v4943)
  t369 = extract<31:24>(v4943)
  t370 = extract<23:16>(v4943)
  t371 = extract<15:8>(v4943)
  t372 = extract<63:56>(v5355)
  t373 = extract<55:48>(v5355)
  t374 = extract<47:40>(v5355)
  t375 = extract<39:32>(v5355)
  t376 = extract<31:24>(v5355)
  t377 = extract<23:16>(v5355)
  t378 = extract<15:8>(v5355)
  t379 = extract<63:56>(v5368)
  t380 = extract<55:48>(v5368)
  t381 = extract<47:40>(v5368)
  t382 = extract<39:32>(v5368)
  t383 = extract<31:24>(v5368)
  t384 = extract<23:16>(v5368)
  t385 = extract<15:8>(v5368)
  t386 = extract<63:56>(v5381)
  t387 = extract<55:48>(v5381)
  t388 = extract<47:40>(v5381)
  t389 = extract<39:32>(v5381)
  t390 = extract<31:24>(v5381)
  t391 = extract<23:16>(v5381)
  t392 = extract<15:8>(v5381)
  t393 = (extract<31:0>(v5289) & 0x1)
  t394 = extract<63:56>(v5498)
  t395 = extract<55:48>(v5498)
  t396 = extract<47:40>(v5498)
  t397 = extract<39:32>(v5498)
  t398 = extract<31:24>(v5497)
  t399 = extract<23:16>(v5497)
  t400 = extract<15:8>(v5497)
  t401 = extract<63:56>(v5522)
  t402 = extract<55:48>(v5522)
  t403 = extract<47:40>(v5522)
  t404 = extract<39:32>(v5522)
  t405 = extract<31:24>(v5522)
  t406 = extract<23:16>(v5522)
  t407 = extract<15:8>(v5522)
  t408 = extract<63:56>(v5572)
  t409 = extract<55:48>(v5572)
  t410 = extract<47:40>(v5572)
  t411 = extract<39:32>(v5572)
  t412 = extract<31:24>(v5572)
  t413 = extract<23:16>(v5572)
  t414 = extract<15:8>(v5572)
  t415 = extract<63:56>(v5646)
  t416 = extract<55:48>(v5646)
  t417 = extract<47:40>(v5646)
  t418 = extract<39:32>(v5646)
  t419 = extract<31:24>(v5646)
  t420 = extract<23:16>(v5646)
  t421 = extract<15:8>(v5646)
  t422 = extract<63:56>(v6062)
  t423 = extract<55:48>(v6062)
  t424 = extract<47:40>(v6062)
  t425 = extract<39:32>(v6062)
  t426 = extract<31:24>(v6062)
  t427 = extract<23:16>(v6062)
  t428 = extract<15:8>(v6062)
  t429 = extract<63:56>(v5717)
  t430 = extract<55:48>(v5717)
  t431 = extract<47:40>(v5717)
  t432 = extract<39:32>(v5717)
  t433 = extract<31:24>(v5717)
  t434 = extract<23:16>(v5717)
  t435 = extract<15:8>(v5717)
  t436 = extract<63:56>(v6157)
  t437 = extract<55:48>(v6157)
  t438 = extract<47:40>(v6157)
  t439 = extract<39:32>(v6157)
  t440 = extract<31:24>(v6157)
  t441 = extract<23:16>(v6157)
  t442 = extract<15:8>(v6157)
  t443 = extract<63:56>(v6243)
  t444 = extract<55:48>(v6243)
  t445 = extract<47:40>(v6243)
  t446 = extract<39:32>(v6243)
  t447 = extract<31:24>(v6243)
  t448 = extract<23:16>(v6243)
  t449 = extract<15:8>(v6243)
  t450 = (0x487d4033 - extract<31:0>(v6356))
  t451 = (v6444 + extract<31:0>(v6356))
  t452 = extract<63:56>(v6458)
  t453 = extract<55:48>(v6458)
  t454 = extract<47:40>(v6458)
  t455 = extract<39:32>(v6458)
  t456 = extract<31:24>(v6457)
  t457 = extract<23:16>(v6457)
  t458 = extract<15:8>(v6457)
  t459 = (0x6f3ec343 - extract<31:0>(v6477))
  t460 = (v6491 + extract<31:0>(v6477))
  t461 = (0x69689c70 - v6457)
  t462 = (0x819b8cc1 - v6504)
  t463 = extract<63:56>(v6603)
  t464 = extract<55:48>(v6603)
  t465 = extract<47:40>(v6603)
  t466 = extract<39:32>(v6603)
  t467 = extract<31:24>(v6603)
  t468 = extract<23:16>(v6603)
  t469 = extract<15:8>(v6603)
  t470 = extract<63:56>(v6671)
  t471 = extract<55:48>(v6671)
  t472 = extract<47:40>(v6671)
  t473 = extract<39:32>(v6671)
  t474 = extract<31:24>(v6671)
  t475 = extract<23:16>(v6671)
  t476 = extract<15:8>(v6671)
  t477 = (0x7de358d6 - v6457)
  t478 = (0x289415df - v6504)
  t479 = extract<63:56>(v6875)
  t480 = extract<55:48>(v6875)
  t481 = extract<47:40>(v6875)
  t482 = extract<39:32>(v6875)
  t483 = extract<31:24>(v6875)
  t484 = extract<23:16>(v6875)
  t485 = extract<15:8>(v6875)
  t486 = extract<31:0>(v4943)
  t487 = extract<63:56>(v6997)
  t488 = extract<55:48>(v6997)
  t489 = extract<47:40>(v6997)
  t490 = extract<39:32>(v6997)
  t491 = extract<31:24>(v6997)
  t492 = extract<23:16>(v6997)
  t493 = extract<15:8>(v6997)
  t494 = extract<63:56>(v7207)
  t495 = extract<55:48>(v7207)
  t496 = extract<47:40>(v7207)
  t497 = extract<39:32>(v7207)
  t498 = extract<31:24>(v7207)
  t499 = extract<23:16>(v7207)
  t500 = extract<15:8>(v7207)
  t501 = extract<63:56>(v7312)
  t502 = extract<55:48>(v7312)
  t503 = extract<47:40>(v7312)
  t504 = extract<39:32>(v7312)
  t505 = extract<31:24>(v7312)
  t506 = extract<23:16>(v7312)
  t507 = extract<15:8>(v7312)
  t508 = extract<31:0>(v7331)
  t509 = extract<63:56>(v7404)
  t510 = extract<55:48>(v7404)
  t511 = extract<47:40>(v7404)
  t512 = extract<39:32>(v7404)
  t513 = extract<31:24>(v7404)
  t514 = extract<23:16>(v7404)
  t515 = extract<15:8>(v7404)
  t516 = (extract<31:0>(v7432) - v6457)
  t517 = (v7436 + v6457)
  t518 = extract<31:24>(v7483)
  t519 = extract<23:16>(v7483)
  t520 = extract<15:8>(v7483)
  t521 = (0x8971e414 - v6504)
  t522 = (v7508 + 0x768e1dc5)
  t523 = (v7547 + v6504)
  t524 = extract<31:24>(v7560)
  t525 = extract<23:16>(v7560)
  t526 = extract<15:8>(v7560)
  t527 = extract<7:0>(v7560)
  t528 = (extract<31:0>(v7576) + 0x55fb24fa)
  t529 = (v7578 + 0xaa04db06)
  t530 = extract<31:24>(v7591)
  t531 = extract<23:16>(v7591)
  t532 = extract<15:8>(v7591)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b072e1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fcb892: mov rbp, rsp
    rbp = v2796;

    // 0x140fcb89c: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140fcb8a4: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x140fcb8fe: mov rdi, rcx
    rdi = v2895;

    // 0x140fcb901: imul rdi, rsi
    rdi = v2903;

    // 0x140fcb905: mov r15, rsi
    r15 = v2862;

    // 0x140fcb91a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140fcb942: imul r9, rax
    r9 = v2959;

    // 0x140fcb946: mov rbx, rax
    rbx = v2928;

    // 0x140fcb95c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140fcb97b: imul rcx, rax
    rcx = v3035;

    // 0x140fcb9a9: mov rax, r11
    rax = v2820;

    // 0x140fcb9bc: imul rdi, rbx
    rdi = v3120;

    // 0x140fcb9d0: mov r10, rsi
    r10 = v3142;

    // 0x140fcb9dd: mov r9, rdx
    r9 = v2930;

    // 0x140fcb9e0: xor r9, r8
    r9 = t1;

    // 0x140fcb9e3: imul r9, r8
    r9 = t2;

    // 0x140fcb9e7: mov rcx, r9
    rcx = v3163;

    // 0x140fcb9ea: shr rcx, 0x3c
    rcx = t3;

    // 0x140fcb9ee: mov rsi, r9
    rsi = v3163;

    // 0x140fcb9f1: shr rsi, 0x20
    rsi = t4;

    // 0x140fcb9f5: shr rsi, cl
    rsi = t5;

    // 0x140fcb9ff: xor rsi, r9
    rsi = t6;

    // 0x140fcba02: imul rsi, r8
    rsi = t7;

    // 0x140fcba06: mov rbx, rsi
    rbx = v3218;

    // 0x140fcba13: mov r9, rdx
    r9 = v2930;

    // 0x140fcba16: xor r9, rdi
    r9 = t8;

    // 0x140fcba19: imul r9, rdi
    r9 = t9;

    // 0x140fcba1d: mov rcx, r9
    rcx = v3235;

    // 0x140fcba20: shr rcx, 0x3c
    rcx = t10;

    // 0x140fcba24: mov r8, r9
    r8 = v3235;

    // 0x140fcba27: shr r8, 0x20
    r8 = t11;

    // 0x140fcba2b: shr r8, cl
    r8 = t12;

    // 0x140fcba2e: xor r8, r9
    r8 = t13;

    // 0x140fcba3b: mov r10, rdx
    r10 = v2930;

    // 0x140fcba3e: xor r10, r9
    r10 = t14;

    // 0x140fcba41: imul r10, r9
    r10 = t15;

    // 0x140fcba45: mov rcx, r10
    rcx = v3282;

    // 0x140fcba48: shr rcx, 0x3c
    rcx = t16;

    // 0x140fcba4c: mov r11, r10
    r11 = v3282;

    // 0x140fcba4f: shr r11, 0x20
    r11 = t17;

    // 0x140fcba53: shr r11, cl
    r11 = t18;

    // 0x140fcba56: imul r8, rdi
    r8 = t19;

    // 0x140fcba5a: xor r11, r10
    r11 = t20;

    // 0x140fcba5d: imul r11, r9
    r11 = t21;

    // 0x140fcba6e: mov r13, rax
    r13 = v3108;

    // 0x140fcba75: add rsi, qword ptr [r12 + 0x120]
    rsi = t22;

    // 0x140fcba8e: sub rcx, rsi
    rcx = t23;

    // 0x140fcba98: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140fcbaa0: add rsi, rcx
    rsi = t24;

    // 0x140fcbaaa: xor rbx, r8
    rbx = t25;

    // 0x140fcbabb: add rdi, rbx
    rdi = t26;

    // 0x140fcbabe: xor r11, r8
    r11 = t27;

    // 0x140fcbacd: xor r9, r11
    r9 = t28;

    // 0x140fcbad0: setne al
    rax = t29;

    // 0x140fcbae1: mov r11, rdx
    r11 = v2930;

    // 0x140fcbae4: xor r11, r10
    r11 = t30;

    // 0x140fcbae7: imul r11, r10
    r11 = t31;

    // 0x140fcbaeb: mov rcx, r11
    rcx = v3484;

    // 0x140fcbaee: shr rcx, 0x3c
    rcx = t32;

    // 0x140fcbaf2: mov rbx, r11
    rbx = v3484;

    // 0x140fcbaf5: shr rbx, 0x20
    rbx = t33;

    // 0x140fcbaf9: shr rbx, cl
    rbx = t34;

    // 0x140fcbafc: xor rbx, r11
    rbx = t35;

    // 0x140fcbaff: imul rbx, r10
    rbx = t36;

    // 0x140fcbb03: xor rbx, r8
    rbx = t37;

    // 0x140fcbb12: xor rcx, rbx
    rcx = t38;

    // 0x140fcbb15: setne al
    rax = t39;

    // 0x140fcbb1e: or rcx, r9
    rcx = t40;

    // 0x140fcbb21: sete bl
    rbx = t41;

    // 0x140fcbb2e: xor rdx, r9
    rdx = t42;

    // 0x140fcbb31: imul rdx, r9
    rdx = t43;

    // 0x140fcbb35: mov rcx, rdx
    rcx = v3585;

    // 0x140fcbb38: shr rcx, 0x3c
    rcx = t44;

    // 0x140fcbb3c: mov r10, rdx
    r10 = v3585;

    // 0x140fcbb3f: shr r10, 0x20
    r10 = t45;

    // 0x140fcbb43: shr r10, cl
    r10 = t46;

    // 0x140fcbb46: xor r10, rdx
    r10 = t47;

    // 0x140fcbb49: imul r10, r9
    r10 = t48;

    // 0x140fcbb4d: xor r10, r8
    r10 = t49;

    // 0x140fcbb5f: setne al
    rax = t50;

    // 0x140fcbb6b: sete cl
    rcx = t51;

    // 0x140fcbb6e: and ecx, ebx
    rcx = t52;

    // 0x140fcbb70: mov rax, rcx
    rax = v3667;

    // 0x140fcbb7a: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x140fcbb8c: mov r10, rdx
    r10 = v3687;

    // 0x140fcbb96: mov rcx, r10
    rcx = v3700;

    // 0x140fcbb9d: mov r9, r10
    r9 = v3700;

    // 0x140fcbba4: shr r9, cl
    r9 = v3715;

    // 0x140fcbbb4: mov r11, rdx
    r11 = v3687;

    // 0x140fcbbbe: mov rcx, r11
    rcx = v3747;

    // 0x140fcbbc5: mov r14, r11
    r14 = v3747;

    // 0x140fcbbda: imul rdi, rax
    rdi = t53;

    // 0x140fcbbf2: sub r8, rdi
    r8 = t54;

    // 0x140fcbbff: imul r8, rcx
    r8 = v3817;

    // 0x140fcbc22: mov r11, rdx
    r11 = v3687;

    // 0x140fcbc2c: mov rcx, r11
    rcx = v3879;

    // 0x140fcbc33: mov r14, r11
    r14 = v3879;

    // 0x140fcbc68: mov r14, rdx
    r14 = v3687;

    // 0x140fcbc72: mov rcx, r14
    rcx = v3963;

    // 0x140fcbc79: mov r15, r14
    r15 = v3963;

    // 0x140fcbc80: shr r15, cl
    r15 = v3978;

    // 0x140fcbcb4: mov rbx, rdx
    rbx = v3687;

    // 0x140fcbcbe: mov rcx, rbx
    rcx = v4056;

    // 0x140fcbcc5: mov r10, rbx
    r10 = v4056;

    // 0x140fcbcd9: mov r15, rdx
    r15 = v3687;

    // 0x140fcbce3: mov rcx, r15
    rcx = v4096;

    // 0x140fcbcea: mov r13, r12
    r13 = v2673;

    // 0x140fcbced: mov r12, r15
    r12 = v4096;

    // 0x140fcbcf4: shr r12, cl
    r12 = v4113;

    // 0x140fcbd15: setne sil
    rsi = t55;

    // 0x140fcbd27: mov rbx, rdx
    rbx = v3687;

    // 0x140fcbd31: mov rcx, rbx
    rcx = v4183;

    // 0x140fcbd38: mov r14, rbx
    r14 = v4183;

    // 0x140fcbd6b: mov rbx, rdx
    rbx = v3687;

    // 0x140fcbd75: mov rcx, rbx
    rcx = v4257;

    // 0x140fcbd7c: mov r14, rbx
    r14 = v4257;

    // 0x140fcbdbc: mov rcx, rdx
    rcx = v4338;

    // 0x140fcbdc3: mov rsi, rdx
    rsi = v4338;

    // 0x140fcbdde: add r8, rdi
    r8 = t56;

    // 0x140fcbde1: mov rcx, rsi
    rcx = v4378;

    // 0x140fcbde4: sub rcx, r8
    rcx = t57;

    // 0x140fcbdf1: add rbx, rcx
    rbx = t58;

    // 0x140fcbdfd: mov rax, rcx
    rax = v4433;

    // 0x140fcbe07: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x140fcbe18: mov rdi, rcx
    rdi = v4453;

    // 0x140fcbe1b: mov rsi, rcx
    rsi = v4453;

    // 0x140fcbe1e: xor rdi, rdx
    rdi = v4455;

    // 0x140fcbe25: mov rcx, rdi
    rcx = v4468;

    // 0x140fcbe2c: mov r9, rdi
    r9 = v4468;

    // 0x140fcbe3a: add rbx, r8
    rbx = v4396;

    // 0x140fcbe4e: mov r8, rsi
    r8 = v4459;

    // 0x140fcbe51: xor r8, rdx
    r8 = v4520;

    // 0x140fcbe58: mov rcx, r8
    rcx = v4531;

    // 0x140fcbe5f: mov rdi, r8
    rdi = v4531;

    // 0x140fcbe70: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2928;

    // 0x140fcbe83: sub r8, rbx
    r8 = t59;

    // 0x140fcbe90: imul r8, rax
    r8 = v4584;

    // 0x140fcbe94: mov r14, r8
    r14 = v4605;

    // 0x140fcbea7: sete r8b
    r8 = t60;

    // 0x140fcbeb5: mov r10, rsi
    r10 = v4459;

    // 0x140fcbeb8: xor r10, r9
    r10 = v4630;

    // 0x140fcbebf: mov rcx, r10
    rcx = v4641;

    // 0x140fcbec6: mov r11, r10
    r11 = v4641;

    // 0x140fcbed0: and r8b, dl
    r8 = t60;

    // 0x140fcbf00: mov r10, rsi
    r10 = v4459;

    // 0x140fcbf03: xor r10, r9
    r10 = v4714;

    // 0x140fcbf0a: mov rcx, r10
    rcx = v4736;

    // 0x140fcbf11: mov r11, r10
    r11 = v4736;

    // 0x140fcbf42: mov r8, rcx
    r8 = v4806;

    // 0x140fcbf56: mov r9, rsi
    r9 = v4459;

    // 0x140fcbf59: xor r9, rax
    r9 = v4826;

    // 0x140fcbf60: mov rcx, r9
    rcx = v4837;

    // 0x140fcbf67: mov rdx, r9
    rdx = v4837;

    // 0x140fcbf7f: mov rax, rdx
    rax = v4877;

    // 0x140fcbf82: sub rax, rbx
    rax = t61;

    // 0x140fcbf89: mov rdx, r14
    rdx = v4609;

    // 0x140fcbf90: sub rax, r14
    rax = t62;

    // 0x140fcbf93: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x140fcbfa1: mov r11, rcx
    r11 = v4937;

    // 0x140fcbfa4: mov rsi, rcx
    rsi = v4937;

    // 0x140fcbfa7: xor r11, r10
    r11 = t63;

    // 0x140fcbfaa: imul r11, r10
    r11 = t64;

    // 0x140fcbfae: mov rcx, r11
    rcx = v4952;

    // 0x140fcbfb1: shr rcx, 0x3c
    rcx = t65;

    // 0x140fcbfb5: mov r9, r11
    r9 = v4952;

    // 0x140fcbfb8: shr r9, 0x20
    r9 = t66;

    // 0x140fcbfbc: shr r9, cl
    r9 = t67;

    // 0x140fcbfc9: add rdi, rax
    rdi = t68;

    // 0x140fcbfcc: xor r9, r11
    r9 = t69;

    // 0x140fcbfcf: imul r9, r10
    r9 = t70;

    // 0x140fcbfdd: mov r10, rsi
    r10 = v4943;

    // 0x140fcbfe0: xor r10, rax
    r10 = t71;

    // 0x140fcbfe3: imul r10, rax
    r10 = t72;

    // 0x140fcbfe7: mov rcx, r10
    rcx = v5013;

    // 0x140fcbfea: shr rcx, 0x3c
    rcx = t73;

    // 0x140fcbfee: mov r11, r10
    r11 = v5013;

    // 0x140fcbff1: shr r11, 0x20
    r11 = t74;

    // 0x140fcbff5: shr r11, cl
    r11 = t75;

    // 0x140fcbff8: xor r11, r10
    r11 = t76;

    // 0x140fcbffb: imul r11, rax
    r11 = t77;

    // 0x140fcbfff: xor r11, r9
    r11 = t78;

    // 0x140fcc00c: xor rax, r11
    rax = t79;

    // 0x140fcc019: mov r14, rsi
    r14 = v4943;

    // 0x140fcc01c: xor r14, r11
    r14 = t80;

    // 0x140fcc01f: imul r14, r11
    r14 = t81;

    // 0x140fcc023: mov rcx, r14
    rcx = v5080;

    // 0x140fcc026: shr rcx, 0x3c
    rcx = t82;

    // 0x140fcc02a: mov r10, r14
    r10 = v5080;

    // 0x140fcc02d: shr r10, 0x20
    r10 = t83;

    // 0x140fcc031: shr r10, cl
    r10 = t84;

    // 0x140fcc034: xor r10, r14
    r10 = t85;

    // 0x140fcc037: imul r10, r11
    r10 = t86;

    // 0x140fcc03b: xor r10, r9
    r10 = t87;

    // 0x140fcc048: mov r14, rsi
    r14 = v4943;

    // 0x140fcc04b: mov r12, rsi
    r12 = v4943;

    // 0x140fcc055: xor r14, r11
    r14 = t88;

    // 0x140fcc058: imul r14, r11
    r14 = t89;

    // 0x140fcc05c: mov rcx, r14
    rcx = v5151;

    // 0x140fcc05f: shr rcx, 0x3c
    rcx = t90;

    // 0x140fcc063: mov r15, r14
    r15 = v5151;

    // 0x140fcc066: shr r15, 0x20
    r15 = t91;

    // 0x140fcc06a: shr r15, cl
    r15 = t92;

    // 0x140fcc077: xor rcx, r10
    rcx = t93;

    // 0x140fcc07a: or rcx, rax
    rcx = t94;

    // 0x140fcc07d: xor r15, r14
    r15 = t95;

    // 0x140fcc080: imul r15, r11
    r15 = t96;

    // 0x140fcc084: xor r15, r9
    r15 = t97;

    // 0x140fcc091: xor rax, r15
    rax = t98;

    // 0x140fcc098: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3014;

    // 0x140fcc0a6: lea r10, [rdx + rdi]
    r10 = v4916;

    // 0x140fcc0aa: add r10, rbx
    r10 = t99;

    // 0x140fcc0b7: sub r11, r10
    r11 = t100;

    // 0x140fcc0c2: imul r11, rsi
    r11 = v5250;

    // 0x140fcc0c8: or rax, rcx
    rax = t101;

    // 0x140fcc0cb: sete sil
    rsi = t102;

    // 0x140fcc0d9: xor r12, r15
    r12 = t103;

    // 0x140fcc0dc: imul r12, r15
    r12 = t104;

    // 0x140fcc0e0: mov rcx, r12
    rcx = v5300;

    // 0x140fcc0e3: shr rcx, 0x3c
    rcx = t105;

    // 0x140fcc0e7: mov r14, r12
    r14 = v5300;

    // 0x140fcc0ea: shr r14, 0x20
    r14 = t106;

    // 0x140fcc0ee: shr r14, cl
    r14 = t107;

    // 0x140fcc0f8: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x140fcc103: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x140fcc107: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x140fcc112: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x140fcc120: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x140fcc138: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3071;

    // 0x140fcc13c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3192;

    // 0x140fcc145: xor r14, r12
    r14 = t108;

    // 0x140fcc148: imul r14, r15
    r14 = t109;

    // 0x140fcc14c: xor r14, r9
    r14 = t110;

    // 0x140fcc14f: sub r14, qword ptr [rbp - 0x50]
    r14 = t111;

    // 0x140fcc153: sub r14, qword ptr [rbp - 0x48]
    r14 = t112;

    // 0x140fcc157: sub r14, rdi
    r14 = v5437;

    // 0x140fcc15a: sub r14, r11
    r14 = t113;

    // 0x140fcc167: add rdx, r14
    rdx = t114;

    // 0x140fcc16a: add r10, rax
    r10 = t115;

    // 0x140fcc16d: add r10, r11
    r10 = t116;

    // 0x140fcc17a: add rdi, r10
    rdi = t117;

    // 0x140fcc17d: and esi, r8d
    rsi = t118;

    // 0x140fcc180: imul rdx, rsi
    rdx = t119;

    // 0x140fcc184: mov r8, rsi
    r8 = v5498;

    // 0x140fcc18b: add rdi, rdx
    rdi = t120;

    // 0x140fcc19c: mov rax, qword ptr [rbp - 0x18]
    rax = v3108;

    // 0x140fcc1a3: sub rcx, rsi
    rcx = t121;

    // 0x140fcc1b0: add rdx, rcx
    rdx = t122;

    // 0x140fcc1b3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3825;

    // 0x140fcc1ba: or rcx, qword ptr [rbp - 0x98]
    rcx = t123;

    // 0x140fcc1c5: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4433;

    // 0x140fcc1cc: or rdi, rcx
    rdi = v5572;

    // 0x140fcc1cf: imul rdi, rdx
    rdi = t124;

    // 0x140fcc1e3: sub rcx, rdi
    rcx = t125;

    // 0x140fcc1f0: add r9, rcx
    r9 = t126;

    // 0x140fcc1f3: mov rax, qword ptr [rbp - 0xe8]
    rax = v4592;

    // 0x140fcc1fa: imul r9, rax
    r9 = v5630;

    // 0x140fcc1fe: mov rcx, r8
    rcx = v5509;

    // 0x140fcc201: or rcx, qword ptr [rbp - 0x10]
    rcx = t127;

    // 0x140fcc209: or rcx, qword ptr [rbp - 0x88]
    rcx = v5646;

    // 0x140fcc210: sub rdx, rdi
    rdx = t128;

    // 0x140fcc213: sub rdx, r9
    rdx = t129;

    // 0x140fcc216: imul rdx, rcx
    rdx = t130;

    // 0x140fcc21a: add rdi, rsi
    rdi = t131;

    // 0x140fcc21d: add rdi, r9
    rdi = t132;

    // 0x140fcc22a: add rcx, rdi
    rcx = t133;

    // 0x140fcc22d: add rcx, rdx
    rcx = t134;

    // 0x140fcc235: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4459;

    // 0x140fcc23c: mov r15, rsi
    r15 = v5727;

    // 0x140fcc242: mov r12, rsi
    r12 = v5727;

    // 0x140fcc245: mov r8, rsi
    r8 = v5727;

    // 0x140fcc256: mov rbx, r10
    rbx = v5756;

    // 0x140fcc264: add rbx, rdi
    rbx = v5769;

    // 0x140fcc26e: mov rdx, r14
    rdx = v5781;

    // 0x140fcc275: add rdx, rbx
    rdx = v5773;

    // 0x140fcc292: mov r13, rdx
    r13 = v5794;

    // 0x140fcc298: mov r9, rdx
    r9 = v5794;

    // 0x140fcc29b: add rdx, r11
    rdx = v5818;

    // 0x140fcc29e: add r13, r13
    r13 = v5822;

    // 0x140fcc2a1: mov r11, rdx
    r11 = v5831;

    // 0x140fcc2a4: sub rdx, r13
    rdx = v5831;

    // 0x140fcc2e0: mov r12, r8
    r12 = v5740;

    // 0x140fcc2e3: mov r15, r8
    r15 = v5740;

    // 0x140fcc2f7: mov r10, rsi
    r10 = v5811;

    // 0x140fcc32b: mov r8, qword ptr [rbp - 0x90]
    r8 = v4109;

    // 0x140fcc332: mov r9, qword ptr [rbp - 0x48]
    r9 = v5522;

    // 0x140fcc351: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4806;

    // 0x140fcc358: mov r13, rax
    r13 = v5638;

    // 0x140fcc35b: or rcx, rax
    rcx = v5638;

    // 0x140fcc365: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5572;

    // 0x140fcc369: or rdx, rcx
    rdx = t135;

    // 0x140fcc36c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4433;

    // 0x140fcc373: or rdx, r11
    rdx = v6148;

    // 0x140fcc37a: mov rax, qword ptr [rbp - 0xe0]
    rax = v5355;

    // 0x140fcc381: sub rax, r10
    rax = t136;

    // 0x140fcc384: mov rcx, rax
    rcx = v6177;

    // 0x140fcc387: imul rcx, rdx
    rcx = t137;

    // 0x140fcc391: lea rsi, [rcx + r10]
    rsi = t138;

    // 0x140fcc395: sub rdx, rcx
    rdx = t139;

    // 0x140fcc398: sub rax, rcx
    rax = t140;

    // 0x140fcc39b: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6203;

    // 0x140fcc3a0: add rsi, rdx
    rsi = t141;

    // 0x140fcc3a3: sub rax, rdx
    rax = t142;

    // 0x140fcc3a6: imul rax, qword ptr [rbp - 0x28]
    rax = t143;

    // 0x140fcc3ab: add rax, rsi
    rax = t144;

    // 0x140fcc3b2: mov rax, qword ptr [rbp - 0x70]
    rax = v3649;

    // 0x140fcc3b6: or rax, qword ptr [rbp - 0x80]
    rax = t145;

    // 0x140fcc3ba: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3460;

    // 0x140fcc3be: or rsi, rax
    rsi = t146;

    // 0x140fcc3cb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3108;

    // 0x140fcc3df: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3667;

    // 0x140fcc3e6: mov rax, rdi
    rax = v6301;

    // 0x140fcc3ff: mov rax, r10
    rax = v6322;

    // 0x140fcc402: sub rax, r12
    rax = v6326;

    // 0x140fcc405: add rbx, rax
    rbx = v6293;

    // 0x140fcc412: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5340;

    // 0x140fcc41c: add rax, qword ptr [rbp - 0x40]
    rax = t147;

    // 0x140fcc420: mov cl, byte ptr [rbp - 0x60]
    rcx = t148;

    // 0x140fcc423: or cl, byte ptr [rbp - 0x78]
    rcx = t148;

    // 0x140fcc426: or cl, byte ptr [rbp - 8]
    rcx = t148;

    // 0x140fcc44b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2909;

    // 0x140fcc462: sub r8d, eax
    r8 = t149;

    // 0x140fcc465: imul r8d, edx
    r8 = t149;

    // 0x140fcc469: add r8d, eax
    r8 = t150;

    // 0x140fcc470: shr rax, 0x20
    rax = t151;

    // 0x140fcc478: sub r14d, eax
    r14 = t152;

    // 0x140fcc47b: imul r14d, edx
    r14 = t152;

    // 0x140fcc47f: add r14d, eax
    r14 = t153;

    // 0x140fcc487: sub eax, r8d
    rax = t154;

    // 0x140fcc496: sub eax, r14d
    rax = t155;

    // 0x140fcc4aa: imul r9, rdi
    r9 = t156;

    // 0x140fcc4ae: mov r8, rsi
    r8 = v6273;

    // 0x140fcc4b1: mov rax, r13
    rax = v6126;

    // 0x140fcc4b4: or r8, r13
    r8 = t157;

    // 0x140fcc4b7: mov rdx, r11
    rdx = v6155;

    // 0x140fcc4ba: or rdx, r13
    rdx = v6126;

    // 0x140fcc4c7: add rdi, r9
    rdi = t158;

    // 0x140fcc4ca: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3825;

    // 0x140fcc4d1: imul rdi, rsi
    rdi = v6593;

    // 0x140fcc4d9: sub r9, rdi
    r9 = t159;

    // 0x140fcc4e6: add rdi, r9
    rdi = t160;

    // 0x140fcc4f1: mov r13, r11
    r13 = v6155;

    // 0x140fcc4f4: sub r9, rdi
    r9 = v6618;

    // 0x140fcc501: add rcx, r9
    rcx = t161;

    // 0x140fcc504: imul rcx, rax
    rcx = v6663;

    // 0x140fcc50c: imul rbx, rsi
    rbx = v6336;

    // 0x140fcc513: mov r12, rbx
    r12 = v6686;

    // 0x140fcc516: imul rdx, r10
    rdx = v6690;

    // 0x140fcc524: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4459;

    // 0x140fcc52f: add rax, r10
    rax = v6690;

    // 0x140fcc535: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4806;

    // 0x140fcc543: sub ebx, dword ptr [rbp - 0x40]
    rbx = t162;

    // 0x140fcc546: sub ebx, dword ptr [rbp - 0x38]
    rbx = t162;

    // 0x140fcc549: imul ebx, edi
    rbx = 0x0;

    // 0x140fcc550: sub r15d, r14d
    r15 = t163;

    // 0x140fcc553: sub r15d, dword ptr [rbp - 0x30]
    r15 = t163;

    // 0x140fcc55f: sub r9, rcx
    r9 = t164;

    // 0x140fcc56c: add rcx, r9
    rcx = t165;

    // 0x140fcc577: or r8, rsi
    r8 = t166;

    // 0x140fcc57a: mov r15, qword ptr [rbp - 0x50]
    r15 = v5646;

    // 0x140fcc57e: or r8, r15
    r8 = t167;

    // 0x140fcc581: or rdi, r13
    rdi = v6651;

    // 0x140fcc584: or rdi, r8
    rdi = v6838;

    // 0x140fcc591: imul rcx, rdi
    rcx = t168;

    // 0x140fcc59f: add rdi, rcx
    rdi = t169;

    // 0x140fcc5a2: imul rdi, qword ptr [rbp - 0x118]
    rdi = t170;

    // 0x140fcc5aa: mov r8, qword ptr [rbp - 0x90]
    r8 = v4109;

    // 0x140fcc5c7: add rcx, r11
    rcx = v6706;

    // 0x140fcc5ca: add rcx, r12
    rcx = v6698;

    // 0x140fcc5cd: mov edi, dword ptr [rbp - 0xc8]
    rdi = t171;

    // 0x140fcc5d3: add rdi, r10
    rdi = t172;

    // 0x140fcc5d6: sub rdi, r11
    rdi = v6917;

    // 0x140fcc5d9: sub rdi, rdx
    rdi = t173;

    // 0x140fcc5dc: add rdx, rax
    rdx = v6700;

    // 0x140fcc5df: sub rdi, rax
    rdi = v6933;

    // 0x140fcc5e8: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6949;

    // 0x140fcc5ed: add rcx, rdi
    rcx = v6973;

    // 0x140fcc5f0: sub r10, rdi
    r10 = t174;

    // 0x140fcc5f3: imul r10, qword ptr [rbp - 0x28]
    r10 = t175;

    // 0x140fcc5f8: add r10, rcx
    r10 = t176;

    // 0x140fcc60c: mov rax, qword ptr [rbp - 0x98]
    rax = v3667;

    // 0x140fcc613: imul r8, rax
    r8 = t177;

    // 0x140fcc617: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3369;

    // 0x140fcc61e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5368;

    // 0x140fcc625: lea rdx, [rcx + r12]
    rdx = t178;

    // 0x140fcc629: imul rax, rdx
    rax = t179;

    // 0x140fcc637: imul rdi, r12
    rdi = t180;

    // 0x140fcc63b: add rdi, rcx
    rdi = t181;

    // 0x140fcc63e: sub rdi, rax
    rdi = t182;

    // 0x140fcc641: imul rdi, rsi
    rdi = v7048;

    // 0x140fcc64f: imul r10, r12
    r10 = t183;

    // 0x140fcc653: add r10, rcx
    r10 = t184;

    // 0x140fcc656: sub r10, rax
    r10 = t185;

    // 0x140fcc659: add rax, rdi
    rax = t186;

    // 0x140fcc65c: sub r10, rdi
    r10 = t187;

    // 0x140fcc669: add rdi, qword ptr [rbp - 0x108]
    rdi = t188;

    // 0x140fcc670: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3108;

    // 0x140fcc679: sub rdx, rax
    rdx = t189;

    // 0x140fcc682: or rcx, r13
    rcx = v6651;

    // 0x140fcc689: sub r10, r13
    r10 = v7090;

    // 0x140fcc68c: sub rdx, r13
    rdx = v7119;

    // 0x140fcc68f: add rax, rdi
    rax = t190;

    // 0x140fcc692: add rax, r13
    rax = v7163;

    // 0x140fcc695: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6128;

    // 0x140fcc69c: imul r10, rsi
    r10 = v7147;

    // 0x140fcc6a0: sub rdx, r10
    rdx = t191;

    // 0x140fcc6a3: add rax, r10
    rax = t192;

    // 0x140fcc6a6: mov r11, r15
    r11 = v6836;

    // 0x140fcc6a9: imul rdx, r15
    rdx = t193;

    // 0x140fcc6ad: add rax, rdx
    rax = t194;

    // 0x140fcc6b0: mov r15, qword ptr [rbp - 0x90]
    r15 = v4109;

    // 0x140fcc6cc: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5381;

    // 0x140fcc6d3: imul rdx, r13
    rdx = t195;

    // 0x140fcc6e5: mov r10, rcx
    r10 = v7238;

    // 0x140fcc6ec: add r10, rdx
    r10 = v7234;

    // 0x140fcc6fd: imul rax, r13
    rax = t196;

    // 0x140fcc701: add rax, rcx
    rax = v7264;

    // 0x140fcc704: imul rax, rsi
    rax = v7268;

    // 0x140fcc708: imul r13, r12
    r13 = t197;

    // 0x140fcc70c: add r13, rcx
    r13 = v7280;

    // 0x140fcc70f: add r10, rax
    r10 = t198;

    // 0x140fcc712: sub r13, rax
    r13 = t199;

    // 0x140fcc715: imul r13, r11
    r13 = t200;

    // 0x140fcc719: add r13, r10
    r13 = t201;

    // 0x140fcc723: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5368;

    // 0x140fcc72a: mov eax, r12d
    rax = t202;

    // 0x140fcc72d: add rax, qword ptr [rbp - 0xd8]
    rax = t203;

    // 0x140fcc734: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3390;

    // 0x140fcc73b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6157;

    // 0x140fcc73f: imul rdx, rcx
    rdx = t204;

    // 0x140fcc743: sub rax, rdx
    rax = t205;

    // 0x140fcc746: sub rcx, rdx
    rcx = t206;

    // 0x140fcc749: add rdx, rdi
    rdx = t207;

    // 0x140fcc74c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5258;

    // 0x140fcc750: imul rax, rsi
    rax = v7352;

    // 0x140fcc754: sub rcx, rax
    rcx = t208;

    // 0x140fcc757: add rdx, rax
    rdx = t209;

    // 0x140fcc75a: mov r10, qword ptr [rbp - 0x28]
    r10 = v5498;

    // 0x140fcc75e: imul rcx, r10
    rcx = t210;

    // 0x140fcc762: add rdx, rcx
    rdx = t211;

    // 0x140fcc770: and r11d, dword ptr [rbp - 0xc0]
    r11 = 0x1;

    // 0x140fcc777: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4943;

    // 0x140fcc77e: mov rax, qword ptr [rbp - 0x40]
    rax = v6458;

    // 0x140fcc782: sub ecx, eax
    rcx = t212;

    // 0x140fcc784: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6524;

    // 0x140fcc788: add eax, edx
    rax = t150;

    // 0x140fcc78a: sub ecx, edx
    rcx = t212;

    // 0x140fcc78c: add eax, ebx
    rax = t150;

    // 0x140fcc78e: sub ecx, ebx
    rcx = t212;

    // 0x140fcc790: imul ecx, r11d
    rcx = t212;

    // 0x140fcc794: add ecx, eax
    rcx = t213;

    // 0x140fcc79d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3108;

    // 0x140fcc7a7: sub ecx, r14d
    rcx = t214;

    // 0x140fcc7aa: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6550;

    // 0x140fcc7ae: lea eax, [r14 + rdx]
    rax = t153;

    // 0x140fcc7b2: sub ecx, edx
    rcx = t214;

    // 0x140fcc7b4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6781;

    // 0x140fcc7b8: add eax, edx
    rax = t153;

    // 0x140fcc7ba: sub ecx, edx
    rcx = t214;

    // 0x140fcc7bc: add ecx, 0x768e1dc5
    rcx = t215;

    // 0x140fcc7c2: imul ecx, r11d
    rcx = t215;

    // 0x140fcc7c6: add ecx, eax
    rcx = t216;

    // 0x140fcc7cf: mov rax, r12
    rax = v7331;

    // 0x140fcc7d2: add eax, 0x55fb24fa
    rax = t217;

    // 0x140fcc7d7: imul eax, r11d
    rax = t217;

    // 0x140fcc7db: add eax, 0xaa04db06
    rax = t218;

    // 0x140fcc7e7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3001;

    // 0x140fcc7ee: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5340;

    // 0x140fcc84d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6814;

    // 0x140fcc851: sub r9, rdi
    r9 = v6796;

    // 0x140fcc85e: add rax, r9
    rax = t219;

    // 0x140fcc861: imul rax, rsi
    rax = v7728;

    // 0x140fcc865: sub r9, rax
    r9 = t220;

    // 0x140fcc872: add rcx, r9
    rcx = t221;

    // 0x140fcc875: imul rcx, r10
    rcx = t222;

    // 0x140fcc879: add r8, rdx
    r8 = t223;

    // 0x140fcc87c: add r8, qword ptr [rbp - 0x78]
    r8 = t224;

    // 0x140fcc880: add r8, qword ptr [rbp - 0x70]
    r8 = v7770;

    // 0x140fcc884: add r8, qword ptr [rbp - 0x68]
    r8 = t225;

    // 0x140fcc888: add r8, rdi
    r8 = v7786;

    // 0x140fcc88b: add r8, rax
    r8 = t226;

    // 0x140fcc88e: add r8, rcx
    r8 = t227;

    // 0x140fcc89b: add rax, r8
    rax = t228;

    // 0x140fcc89e: add rax, qword ptr [rbp - 0x48]
    rax = t229;

    // 0x140fcc8a2: mov r12, r15
    r12 = v7215;

    // 0x140fcc8ac: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1403bcbd8: mov rbp, qword ptr [r12 + 0x1a4]
    rbp = 0x14048af95;

    // 0x1403bcbe0: mov eax, dword ptr [r12 + 0x198]
    rax = t213;

    // 0x1403bcbe8: mov ecx, dword ptr [r12 + 0x19c]
    rcx = t216;

    // 0x1403bcbf0: mov edx, dword ptr [r12 + 0x1a0]
    rdx = t218;

    // 0x1403d9ac6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1403d9acb;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x1403d9ad5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b072f2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b07300: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141b07312: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141b07327: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140fcb891: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fcb8c3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7b558293fb48b605;

    // 0x140fcb8c6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140fcb8d6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7b558293fb48b606;

    // 0x140fcb8e7: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x140fcb914: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x2995f3db4b39e294;

    // 0x140fcb949: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2928;

    // 0x140fcb959: cmp r11, r8
    *(bytes<0>*)<sym> = 0x4431e65dad92388;

    // 0x140fcb964: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3001;

    // 0x140fcb96e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x140fcb98b: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3071;

    // 0x140fcb9fb: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3192;

    // 0x140fcba71: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xf2;
    *(uint8_t*)0x7fff001fee1e = 0xf7;
    *(uint8_t*)0x7fff001fee1d = 0x8e;
    *(uint8_t*)0x7fff001fee1c = 0xf5;
    *(uint8_t*)0x7fff001fee1b = 0x9e;
    *(uint8_t*)0x7fff001fee1a = 0xe4;
    *(uint8_t*)0x7fff001fee19 = 0xf2;
    *(uint64_t*)0x7fff001fee18 = v3108;

    // 0x140fcba7d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t314;
    *(uint8_t*)0x7fff001fed2e = t315;
    *(uint8_t*)0x7fff001fed2d = t316;
    *(uint8_t*)0x7fff001fed2c = t317;
    *(uint8_t*)0x7fff001fed2b = t318;
    *(uint8_t*)0x7fff001fed2a = t319;
    *(uint8_t*)0x7fff001fed29 = t320;
    *(uint64_t*)0x7fff001fed28 = v3348;

    // 0x140fcba91: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t321;
    *(uint8_t*)0x7fff001fed5e = t322;
    *(uint8_t*)0x7fff001fed5d = t323;
    *(uint8_t*)0x7fff001fed5c = t324;
    *(uint8_t*)0x7fff001fed5b = t325;
    *(uint8_t*)0x7fff001fed5a = t326;
    *(uint8_t*)0x7fff001fed59 = t327;
    *(uint64_t*)0x7fff001fed58 = v3369;

    // 0x140fcbaa3: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t328;
    *(uint8_t*)0x7fff001fed26 = t329;
    *(uint8_t*)0x7fff001fed25 = t330;
    *(uint8_t*)0x7fff001fed24 = t331;
    *(uint8_t*)0x7fff001fed23 = t332;
    *(uint8_t*)0x7fff001fed22 = t333;
    *(uint8_t*)0x7fff001fed21 = t334;
    *(uint64_t*)0x7fff001fed20 = v3390;

    // 0x140fcbaad: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t335;
    *(uint8_t*)0x7fff001fedf6 = t336;
    *(uint8_t*)0x7fff001fedf5 = t337;
    *(uint8_t*)0x7fff001fedf4 = t338;
    *(uint8_t*)0x7fff001fedf3 = t339;
    *(uint8_t*)0x7fff001fedf2 = t340;
    *(uint8_t*)0x7fff001fedf1 = t341;
    *(uint64_t*)0x7fff001fedf0 = v3409;

    // 0x140fcbad3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3460;

    // 0x140fcbb18: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3547;

    // 0x140fcbb5c: cmp r10, rcx
    *(bytes<0>*)<sym> = t342;

    // 0x140fcbb62: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3649;

    // 0x140fcbb6e: and ecx, ebx
    *(bytes<0>*)<sym> = t343;

    // 0x140fcbb73: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t344;
    *(uint8_t*)0x7fff001fed9e = t345;
    *(uint8_t*)0x7fff001fed9d = t346;
    *(uint8_t*)0x7fff001fed9c = t347;
    *(uint8_t*)0x7fff001fed9b = t348;
    *(uint8_t*)0x7fff001fed9a = t349;
    *(uint8_t*)0x7fff001fed99 = t350;
    *(uint64_t*)0x7fff001fed98 = v3667;

    // 0x140fcbbde: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2909;

    // 0x140fcbbf8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3825;

    // 0x140fcbc12: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4b4f872d5506b2f;

    // 0x140fcbc57: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x22892ed986946ea5;

    // 0x140fcbc97: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbc274b6ac95af936;

    // 0x140fcbca7: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140fcbd12: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc7149deb63085813;

    // 0x140fcbd56: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc5818b087e2cd436;

    // 0x140fcbda0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9a85d9a4b596aa38;

    // 0x140fcbdd7: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x60;
    *(uint8_t*)0x7fff001fed36 = 0x86;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0xf2;
    *(uint8_t*)0x7fff001fed33 = 0xd2;
    *(uint8_t*)0x7fff001fed32 = 0x98;
    *(uint8_t*)0x7fff001fed31 = 0x11;
    *(uint64_t*)0x7fff001fed30 = v4378;

    // 0x140fcbe00: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4433;

    // 0x140fcbe89: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4592;

    // 0x140fcbea4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x145197ee46098dd3;

    // 0x140fcbee9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x24b7f96a0bfc8edf;

    // 0x140fcbef9: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4459;

    // 0x140fcbf2f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x876287813d38341c;

    // 0x140fcbf45: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4806;

    // 0x140fcbf7b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4877;

    // 0x140fcbf85: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t351;
    *(uint8_t*)0x7fff001fede6 = t352;
    *(uint8_t*)0x7fff001fede5 = t353;
    *(uint8_t*)0x7fff001fede4 = t354;
    *(uint8_t*)0x7fff001fede3 = t355;
    *(uint8_t*)0x7fff001fede2 = t356;
    *(uint8_t*)0x7fff001fede1 = t357;
    *(uint64_t*)0x7fff001fede0 = v4501;

    // 0x140fcbf8c: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t358;
    *(uint8_t*)0x7fff001fedee = t359;
    *(uint8_t*)0x7fff001feded = t360;
    *(uint8_t*)0x7fff001fedec = t361;
    *(uint8_t*)0x7fff001fedeb = t362;
    *(uint8_t*)0x7fff001fedea = t363;
    *(uint8_t*)0x7fff001fede9 = t364;
    *(uint64_t*)0x7fff001fede8 = v4609;

    // 0x140fcc04e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t365;
    *(uint8_t*)0x7fff001fed6e = t366;
    *(uint8_t*)0x7fff001fed6d = t367;
    *(uint8_t*)0x7fff001fed6c = t368;
    *(uint8_t*)0x7fff001fed6b = t369;
    *(uint8_t*)0x7fff001fed6a = t370;
    *(uint8_t*)0x7fff001fed69 = t371;
    *(uint64_t*)0x7fff001fed68 = v4943;

    // 0x140fcc0be: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5258;

    // 0x140fcc0f1: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v4109;

    // 0x140fcc0fc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x57;
    *(uint8_t*)0x7fff001fed8e = 0xc3;
    *(uint8_t*)0x7fff001fed8d = 0xbc;
    *(uint8_t*)0x7fff001fed8c = 0xa6;
    *(uint8_t*)0x7fff001fed8b = 0xa2;
    *(uint8_t*)0x7fff001fed8a = 0xc3;
    *(uint8_t*)0x7fff001fed89 = 0xa4;
    *(uint64_t*)0x7fff001fed88 = v5340;

    // 0x140fcc10b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t372;
    *(uint8_t*)0x7fff001fed56 = t373;
    *(uint8_t*)0x7fff001fed55 = t374;
    *(uint8_t*)0x7fff001fed54 = t375;
    *(uint8_t*)0x7fff001fed53 = t376;
    *(uint8_t*)0x7fff001fed52 = t377;
    *(uint8_t*)0x7fff001fed51 = t378;
    *(uint64_t*)0x7fff001fed50 = v5355;

    // 0x140fcc119: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t379;
    *(uint8_t*)0x7fff001fed7e = t380;
    *(uint8_t*)0x7fff001fed7d = t381;
    *(uint8_t*)0x7fff001fed7c = t382;
    *(uint8_t*)0x7fff001fed7b = t383;
    *(uint8_t*)0x7fff001fed7a = t384;
    *(uint8_t*)0x7fff001fed79 = t385;
    *(uint64_t*)0x7fff001fed78 = v5368;

    // 0x140fcc127: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t386;
    *(uint8_t*)0x7fff001fed3e = t387;
    *(uint8_t*)0x7fff001fed3d = t388;
    *(uint8_t*)0x7fff001fed3c = t389;
    *(uint8_t*)0x7fff001fed3b = t390;
    *(uint8_t*)0x7fff001fed3a = t391;
    *(uint8_t*)0x7fff001fed39 = t392;
    *(uint64_t*)0x7fff001fed38 = v5381;

    // 0x140fcc140: mov qword ptr [r13 + rdx], rbx
    *(uint8_t*)0x7fff001fed0f = 0x19;
    *(uint8_t*)0x7fff001fed0e = 0xbe;
    *(uint8_t*)0x7fff001fed0d = 0x53;
    *(uint8_t*)0x7fff001fed0c = 0x69;
    *(uint8_t*)0x7fff001fed0b = 0x6c;
    *(uint8_t*)0x7fff001fed0a = 0x5c;
    *(uint8_t*)0x7fff001fed09 = 0xa6;
    *(uint64_t*)0x7fff001fed08 = v5398;

    // 0x140fcc17d: and esi, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x140fcc187: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t394;
    *(uint8_t*)0x7fff001fee0e = t395;
    *(uint8_t*)0x7fff001fee0d = t396;
    *(uint8_t*)0x7fff001fee0c = t397;
    *(uint8_t*)0x7fff001fee0b = t398;
    *(uint8_t*)0x7fff001fee0a = t399;
    *(uint8_t*)0x7fff001fee09 = t400;
    *(uint64_t*)0x7fff001fee08 = v5498;

    // 0x140fcc18e: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t401;
    *(uint8_t*)0x7fff001fedee = t402;
    *(uint8_t*)0x7fff001feded = t403;
    *(uint8_t*)0x7fff001fedec = t404;
    *(uint8_t*)0x7fff001fedeb = t405;
    *(uint8_t*)0x7fff001fedea = t406;
    *(uint8_t*)0x7fff001fede9 = t407;
    *(uint64_t*)0x7fff001fede8 = v5522;

    // 0x140fcc1c1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t408;
    *(uint8_t*)0x7fff001fee16 = t409;
    *(uint8_t*)0x7fff001fee15 = t410;
    *(uint8_t*)0x7fff001fee14 = t411;
    *(uint8_t*)0x7fff001fee13 = t412;
    *(uint8_t*)0x7fff001fee12 = t413;
    *(uint8_t*)0x7fff001fee11 = t414;
    *(uint64_t*)0x7fff001fee10 = v5572;

    // 0x140fcc205: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t415;
    *(uint8_t*)0x7fff001fede6 = t416;
    *(uint8_t*)0x7fff001fede5 = t417;
    *(uint8_t*)0x7fff001fede4 = t418;
    *(uint8_t*)0x7fff001fede3 = t419;
    *(uint8_t*)0x7fff001fede2 = t420;
    *(uint8_t*)0x7fff001fede1 = t421;
    *(uint64_t*)0x7fff001fede0 = v5646;

    // 0x140fcc2bd: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fcc301: cmp rdi, rbx
    *(bytes<0>*)<sym> = v5769;

    // 0x140fcc308: cmp rsi, rbx
    *(bytes<0>*)<sym> = v5811;

    // 0x140fcc328: cmp r11, r9
    *(bytes<0>*)<sym> = v5866;

    // 0x140fcc336: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v6062;

    // 0x140fcc339: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v5717;

    // 0x140fcc35e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6128;

    // 0x140fcc376: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t436;
    *(uint8_t*)0x7fff001fee16 = t437;
    *(uint8_t*)0x7fff001fee15 = t438;
    *(uint8_t*)0x7fff001fee14 = t439;
    *(uint8_t*)0x7fff001fee13 = t440;
    *(uint8_t*)0x7fff001fee12 = t441;
    *(uint8_t*)0x7fff001fee11 = t442;
    *(uint64_t*)0x7fff001fee10 = v6157;

    // 0x140fcc3ae: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t443;
    *(uint8_t*)0x7fff001fee76 = t444;
    *(uint8_t*)0x7fff001fee75 = t445;
    *(uint8_t*)0x7fff001fee74 = t446;
    *(uint8_t*)0x7fff001fee73 = t447;
    *(uint8_t*)0x7fff001fee72 = t448;
    *(uint8_t*)0x7fff001fee71 = t449;
    *(uint64_t*)0x7fff001fee70 = v6243;

    // 0x140fcc3ed: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6305;

    // 0x140fcc447: mov dword ptr [rbp - 8], r9d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x140fcc462: sub r8d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x140fcc469: add r8d, eax
    *(bytes<0>*)<sym> = t451;

    // 0x140fcc46c: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t452;
    *(uint8_t*)0x7fff001fedf6 = t453;
    *(uint8_t*)0x7fff001fedf5 = t454;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint8_t*)0x7fff001fedf3 = t456;
    *(uint8_t*)0x7fff001fedf2 = t457;
    *(uint8_t*)0x7fff001fedf1 = t458;
    *(uint64_t*)0x7fff001fedf0 = v6458;

    // 0x140fcc478: sub r14d, eax
    *(bytes<0>*)<sym> = t459;

    // 0x140fcc47f: add r14d, eax
    *(bytes<0>*)<sym> = t460;

    // 0x140fcc487: sub eax, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x140fcc48d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6524;

    // 0x140fcc496: sub eax, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x140fcc49c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6550;

    // 0x140fcc4d5: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t463;
    *(uint8_t*)0x7fff001fedbe = t464;
    *(uint8_t*)0x7fff001fedbd = t465;
    *(uint8_t*)0x7fff001fedbc = t466;
    *(uint8_t*)0x7fff001fedbb = t467;
    *(uint8_t*)0x7fff001fedba = t468;
    *(uint8_t*)0x7fff001fedb9 = t469;
    *(uint64_t*)0x7fff001fedb8 = v6603;

    // 0x140fcc4ed: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6636;

    // 0x140fcc508: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v6671;

    // 0x140fcc543: sub ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t477;

    // 0x140fcc550: sub r15d, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x140fcc55b: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6781;

    // 0x140fcc573: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6814;

    // 0x140fcc5b1: mov qword ptr [r8 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t479;
    *(uint8_t*)0x7fff001feeee = t480;
    *(uint8_t*)0x7fff001feeed = t481;
    *(uint8_t*)0x7fff001feeec = t482;
    *(uint8_t*)0x7fff001feeeb = t483;
    *(uint8_t*)0x7fff001feeea = t484;
    *(uint8_t*)0x7fff001feee9 = t485;
    *(uint64_t*)0x7fff001feee8 = v6875;

    // 0x140fcc5cd: mov edi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t486;

    // 0x140fcc5fb: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v6997;

    // 0x140fcc6b7: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t494;
    *(uint8_t*)0x7fff001fef96 = t495;
    *(uint8_t*)0x7fff001fef95 = t496;
    *(uint8_t*)0x7fff001fef94 = t497;
    *(uint8_t*)0x7fff001fef93 = t498;
    *(uint8_t*)0x7fff001fef92 = t499;
    *(uint8_t*)0x7fff001fef91 = t500;
    *(uint64_t*)0x7fff001fef90 = v7207;

    // 0x140fcc71c: mov qword ptr [r15 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
    *(uint64_t*)0x7fff001fef98 = v7312;

    // 0x140fcc72a: mov eax, r12d
    *(bytes<0>*)<sym> = t508;

    // 0x140fcc765: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t509;
    *(uint8_t*)0x7fff001fefb6 = t510;
    *(uint8_t*)0x7fff001fefb5 = t511;
    *(uint8_t*)0x7fff001fefb4 = t512;
    *(uint8_t*)0x7fff001fefb3 = t513;
    *(uint8_t*)0x7fff001fefb2 = t514;
    *(uint8_t*)0x7fff001fefb1 = t515;
    *(uint64_t*)0x7fff001fefb0 = v7404;

    // 0x140fcc782: sub ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x140fcc794: add ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x140fcc796: mov dword ptr [r15 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = t518;
    *(uint8_t*)0x7fff001fefda = t519;
    *(uint8_t*)0x7fff001fefd9 = t520;
    *(uint32_t*)0x7fff001fefd8 = v7483;

    // 0x140fcc7a7: sub ecx, r14d
    *(bytes<0>*)<sym> = t521;

    // 0x140fcc7bc: add ecx, 0x768e1dc5
    *(bytes<0>*)<sym> = t522;

    // 0x140fcc7c6: add ecx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x140fcc7c8: mov dword ptr [r15 + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = t524;
    *(uint8_t*)0x7fff001fefde = t525;
    *(uint8_t*)0x7fff001fefdd = t526;
    *(uint8_t*)0x7fff001fefdc = t527;
    *(uint32_t*)0x7fff001fefdc = v7560;

    // 0x140fcc7d2: add eax, 0x55fb24fa
    *(bytes<0>*)<sym> = t528;

    // 0x140fcc7db: add eax, 0xaa04db06
    *(bytes<0>*)<sym> = t529;

    // 0x140fcc7e0: mov dword ptr [r15 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = t530;
    *(uint8_t*)0x7fff001fefe2 = t531;
    *(uint8_t*)0x7fff001fefe1 = t532;
    *(uint32_t*)0x7fff001fefe0 = v7591;

    // 0x140fcc814: mov dword ptr [r15 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x48;
    *(uint8_t*)0x7fff001fefe5 = 0xaf;
    *(uint8_t*)0x7fff001fefe4 = 0x95;
    *(uint32_t*)0x7fff001fefe4 = 0x4048af95;

    // 0x140fcc83b: mov dword ptr [r15 + 0x1a8], ecx
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x140fcc846: mov dword ptr [r15 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = 0xc3;
    *(uint8_t*)0x7fff001fefee = 0x56;
    *(uint8_t*)0x7fff001fefed = 0x66;
    *(uint8_t*)0x7fff001fefec = 0x7b;
    *(uint32_t*)0x7fff001fefec = 0xc356667b;
```
