# Devirtualized pseudocode — chain bdll_1803f531b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f531b` |
| seed | `0x140a5f0852e8b236` |
| insns_emulated | `3748` |
| expected_insns | `1006` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b3d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 995 |
| raw mem_writes | 6580 |
| stmts after lifting | 2441 |
| constant-only writes before fold | 1200 |
| constant-only writes after fold  | 1200 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 648 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b3f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2811)
    t2 = zext<?>(v2814)
    t3 = zext<?>(v2829)
    t4 = zext<?>(v2832)
    t5 = (v2840 >> 0x1d)
    t6 = zext<?>(v2860)
    t7 = zext<?>(v2863)
    t8 = concat(0x0, ((v2887 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2895)
   t10 = (v2898 << 0x1d)
   t11 = (v2833 | v2900)
   t12 = (v2805 >> 0x3a)
   t13 = concat(extract<63:8>(v2896), ((v2926 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v2887 == 1) ? 0x1 : 0x0) & ((v2926 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v2887 == 1) ? 0x1 : 0x0) & ((v2926 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2914)))
   t16 = zext<?>(v2946)
   t17 = (v2947 << 0x3a)
   t18 = (v2907 & v2956)
   t19 = (v2958 | v2949)
   t20 = (v3031 ^ v3029)
   t21 = (v3035 * v3029)
   t22 = (v3046 >> 0x3c)
   t23 = (v3055 >> 0x20)
   t24 = (v3057 >> (zext<64>(extract<7:0>(v3048)) & 0x3f))
   t25 = (v3064 ^ v3042)
   t26 = (v3071 * v3029)
   t27 = (v3084 ^ v3082)
   t28 = (v3088 * v3082)
   t29 = (v3099 >> 0x3c)
   t30 = (v3108 >> 0x20)
   t31 = (v3110 >> (zext<64>(extract<7:0>(v3101)) & 0x3f))
   t32 = (v3126 ^ v3124)
   t33 = (v3139 * v3124)
   t34 = (v3150 >> 0x3c)
   t35 = (v3159 >> 0x20)
   t36 = (v3161 >> (zext<64>(extract<7:0>(v3152)) & 0x3f))
   t37 = (v3117 ^ v3095)
   t38 = (v3175 * v3082)
   t39 = (v3168 ^ v3146)
   t40 = (v3186 * v3124)
   t41 = (v3086 ^ v3197)
   t42 = (v3199 * v3197)
   t43 = (v3210 >> 0x3c)
   t44 = (v3219 >> 0x20)
   t45 = (v3221 >> (zext<64>(extract<7:0>(v3212)) & 0x3f))
   t46 = (v3228 ^ v3206)
   t47 = (v3235 * v3197)
   t48 = (v3248 - v2965)
   t49 = (v3182 ^ v3078)
   t50 = (v3193 ^ v3078)
   t51 = (v3242 ^ v3078)
   t52 = concat(0x0, ((v3316 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v3316 == 1) ? 0x1 : 0x0))
   t54 = (v3333 ^ v3280)
   t55 = concat(0x0, ((v3347 == 0) ? 0x1 : 0x0))
   t56 = (v3362 ^ v3273)
   t57 = concat(0x0, ((v3376 == 0) ? 0x1 : 0x0))
   t58 = (v3371 | v3342)
   t59 = concat(0x0, ((v3403 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3407)
   t61 = (v3426 * v3408)
   t62 = (v3428 + v2234)
   t63 = zext<?>(v3453)
   t64 = zext<?>(v3464)
   t65 = zext<?>(v3480)
   t66 = zext<?>(v3491)
   t67 = (v3481 << 0x1d)
   t68 = (v3499 | v3465)
   t69 = concat(extract<63:8>(v2914), (extract<7:0>(v2914) + zext<?>(v3515)))
   t70 = (v3506 & v3702)
   t71 = zext<?>(v3712)
   t72 = (v3713 << 0x3a)
   t73 = (v3704 | v3715)
   t74 = (v3729 - v3722)
   t75 = (v4313 * v4315)
   t76 = (v4321 >> 0x23)
   t77 = (0x8 + v4317)
   t78 = (v4330 & v4332)
   t79 = zext<?>(v4349)
   t80 = zext<?>(v4352)
   t81 = (v4353 << 0x23)
   t82 = (v4361 | v4334)
   t83 = (v3246 - v4368)
   t84 = (v4454 + v4315)
   t85 = (v4461 - v4368)
   t86 = (v4415 + v4368)
   t87 = (v4469 - v4415)
   t88 = (v4487 + v4479)
   t89 = (v4317 + 0x10)
   t90 = (v4514 & v4332)
   t91 = zext<?>(v4546)
   t92 = (v4569 + v4522)
   t93 = (v4547 << 0x23)
   t94 = (v4577 + v4585)
   t95 = (v4617 - v4609)
   t96 = (v4619 + v4602)
   t97 = (v4677 + v4669)
   t98 = (v4800 ^ v4798)
   t99 = (v4802 * v4798)
  t100 = (v4813 >> 0x3c)
  t101 = (v4822 >> 0x20)
  t102 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
  t103 = (v4831 ^ v4809)
  t104 = (v4851 * v4798)
  t105 = (v4858 ^ v3078)
  t106 = (v4884 ^ v4880)
  t107 = (v4886 * v4880)
  t108 = (v4897 >> 0x3c)
  t109 = (v4906 >> 0x20)
  t110 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
  t111 = (v4924 ^ v4922)
  t112 = (v4928 * v4922)
  t113 = (v4939 >> 0x3c)
  t114 = (v4948 >> 0x20)
  t115 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
  t116 = (v4915 ^ v4893)
  t117 = (v4964 * v4880)
  t118 = (v4957 ^ v4935)
  t119 = (v4975 * v4922)
  t120 = (v4982 ^ v4971)
  t121 = (v4993 ^ v4986)
  t122 = (v5017 ^ v5015)
  t123 = (v5019 * v5015)
  t124 = (v5030 >> 0x3c)
  t125 = (v5039 >> 0x20)
  t126 = (v5041 >> (zext<64>(extract<7:0>(v5032)) & 0x3f))
  t127 = (v5048 ^ v5026)
  t128 = (v5055 * v5015)
  t129 = (v5062 ^ v4971)
  t130 = (v5073 ^ v5066)
  t131 = (v5097 ^ v5095)
  t132 = (v5099 * v5095)
  t133 = (v5110 >> 0x3c)
  t134 = (v5119 >> 0x20)
  t135 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
  t136 = (v5128 ^ v5106)
  t137 = (v5135 * v5095)
  t138 = (v5142 ^ v4971)
  t139 = (v5153 ^ v5146)
  t140 = (v5175 + v4862)
  t141 = (v5177 * v3408)
  t142 = (v5211 - v5185)
  t143 = (v5225 | v5002)
  t144 = (v5227 | v5162)
  t145 = concat(0x0, ((v5239 == 1) ? 0x1 : 0x0))
  t146 = (v5267 ^ v5265)
  t147 = (v5269 * v5265)
  t148 = (v5280 >> 0x3c)
  t149 = (v5289 >> 0x20)
  t150 = (v5291 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
  t151 = (v5298 ^ v5276)
  t152 = (v5305 * v5265)
  t153 = (v5312 ^ v4971)
  t154 = (v5342 - v5334)
  t155 = (v5352 + v5344)
  t156 = (v5370 ^ v5366)
  t157 = (v5372 * v5366)
  t158 = (v5383 >> 0x3c)
  t159 = (v5392 >> 0x20)
  t160 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
  t161 = (v5401 ^ v5379)
  t162 = (v5416 * v5366)
  t163 = (v5429 ^ v5427)
  t164 = (v5431 * v5427)
  t165 = (v5442 >> 0x3c)
  t166 = (v5451 >> 0x20)
  t167 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
  t168 = (v5460 ^ v5438)
  t169 = (v5467 * v5427)
  t170 = (v5474 ^ v5423)
  t171 = (v5485 ^ v5478)
  t172 = (v5496 ^ v5494)
  t173 = (v5498 * v5494)
  t174 = (v5509 >> 0x3c)
  t175 = (v5518 >> 0x20)
  t176 = (v5520 >> (zext<64>(extract<7:0>(v5511)) & 0x3f))
  t177 = (v5527 ^ v5505)
  t178 = (v5534 * v5494)
  t179 = (v5541 ^ v5423)
  t180 = (v5554 ^ v5552)
  t181 = (v5556 * v5552)
  t182 = (v5567 >> 0x3c)
  t183 = (v5576 >> 0x20)
  t184 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
  t185 = (v5592 ^ v5545)
  t186 = (v5594 | v5487)
  t187 = (v5585 ^ v5563)
  t188 = (v5608 * v5552)
  t189 = (v5615 ^ v5423)
  t190 = (v5626 ^ v5619)
  t191 = (v5646 - v5408)
  t192 = (v5628 | v5601)
  t193 = concat(0x0, ((v5685 == 1) ? 0x1 : 0x0))
  t194 = (v5691 ^ v5689)
  t195 = (v5693 * v5689)
  t196 = (v5704 >> 0x3c)
  t197 = (v5713 >> 0x20)
  t198 = (v5715 >> (zext<64>(extract<7:0>(v5706)) & 0x3f))
  t199 = (v5722 ^ v5700)
  t200 = (v5747 * v5689)
  t201 = (v5754 ^ v5423)
  t202 = (v5758 - v5408)
  t203 = (v5781 + v5773)
  t204 = (v6001 - v5993)
  t205 = (v6181 - v5408)
  t206 = (v6220 + v6212)
  t207 = (v5993 + v3521)
  t208 = (v6246 + v6238)
  t209 = (v6290 | v5075)
  t210 = (v6292 | v4995)
  t211 = concat(0x935667a544b41b, ((v6368 == 0) ? 0x1 : 0x0))
  t212 = concat(0x935667a544b41b, (((v6368 == 0) ? 0x1 : 0x0) | 0x1))
  t213 = concat(0x935667a544b41b, ((((v6368 == 0) ? 0x1 : 0x0) | 0x1) & 0x23))
  t214 = zext<?>(v6400)
  t215 = (v6412 * v6403)
  t216 = (v6437 | v3318)
  t217 = (v6446 | v6439)
  t218 = (v6457 - v6455)
  t219 = (v6557 * v6559)
  t220 = (v6565 * v6561)
  t221 = (v6571 * v6561)
  t222 = (v6573 - v6559)
  t223 = (v6585 * v6587)
  t224 = (v6587 + v6577)
  t225 = (v6589 + v6577)
  t226 = (v6567 + v6559)
  t227 = (v6721 * v6714)
  t228 = (v6727 + v6723)
  t229 = (v6790 - v6455)
  t230 = (v6881 * v6403)
  t231 = (v6887 + v6883)
  t232 = (v6889 * v6897)
  t233 = (v6914 * v6403)
  t234 = (v6920 + v6916)
  t235 = (v6922 * v3612)
  t236 = (v6945 - v6897)
  t237 = -(v6986)
  t238 = -(v7000)
  t239 = (v7149 * v6403)
  t240 = (v7155 + v7151)
  t241 = (v7157 * v3640)
  t242 = (v7182 * v7184)
  t243 = (v7190 * v7186)
  t244 = (v7192 + v7184)
  t245 = (v7184 * v7204)
  t246 = (v7210 * v7186)
  t247 = (v7206 + v7212)
  t248 = (v7654 + v5316)
  t249 = (v7636 + v4862)
  t250 = (v7780 * v7180)
  t251 = (v7786 + v7782)
  t252 = (v7808 + v7800)
  t253 = (v7830 + v7822)
  t254 = (v7888 + v7880)
  t255 = (v7890 + v6271)
  t256 = (v8124 * v8122)
  t257 = (v8130 >> 0x20)
  t258 = (v8139 >> 0x3c)
  t259 = (v8132 >> (zext<64>(extract<7:0>(v8141)) & 0x3f))
  t260 = (v8126 ^ v8148)
  t261 = (v8186 * v8122)
  t262 = (v8193 ^ v7960)
  t263 = (v8248 * v8197)
  t264 = (v8254 ^ v8250)
  t265 = zext<?>(v8276)
  t266 = (v8286 * v8197)
  t267 = (v8292 ^ v8288)
  t268 = (((~(v8341) & ~(v8345)) == 1) ? v8294 : v8337)
  t269 = (v8349 * v8197)
  t270 = (v8355 ^ v7960)
  t271 = (v8368 ^ v8351)
  t272 = (v8382 * v8197)
  t273 = (v8388 - v8384)
  t274 = extract<63:56>(v2059)
  t275 = extract<55:48>(v2059)
  t276 = extract<47:40>(v2059)
  t277 = extract<39:32>(v2059)
  t278 = extract<31:24>(v2059)
  t279 = extract<23:16>(v2059)
  t280 = extract<15:8>(v2059)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2056)
  t289 = extract<55:48>(v2056)
  t290 = extract<47:40>(v2056)
  t291 = extract<39:32>(v2056)
  t292 = extract<31:24>(v2056)
  t293 = extract<23:16>(v2056)
  t294 = extract<15:8>(v2056)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2049)
  t303 = extract<55:48>(v2049)
  t304 = extract<47:40>(v2049)
  t305 = extract<39:32>(v2049)
  t306 = extract<31:24>(v2049)
  t307 = extract<23:16>(v2049)
  t308 = extract<15:8>(v2049)
  t309 = extract<63:56>(v2055)
  t310 = extract<55:48>(v2055)
  t311 = extract<47:40>(v2055)
  t312 = extract<39:32>(v2055)
  t313 = extract<31:24>(v2055)
  t314 = extract<23:16>(v2055)
  t315 = extract<15:8>(v2055)
  t316 = extract<63:56>(v2054)
  t317 = extract<55:48>(v2054)
  t318 = extract<47:40>(v2054)
  t319 = extract<39:32>(v2054)
  t320 = extract<31:24>(v2054)
  t321 = extract<23:16>(v2054)
  t322 = extract<15:8>(v2054)
  t323 = extract<63:56>(v2051)
  t324 = extract<55:48>(v2051)
  t325 = extract<47:40>(v2051)
  t326 = extract<39:32>(v2051)
  t327 = extract<31:24>(v2051)
  t328 = extract<23:16>(v2051)
  t329 = extract<15:8>(v2051)
  t330 = extract<63:56>(v2247)
  t331 = extract<55:48>(v2247)
  t332 = extract<47:40>(v2247)
  t333 = extract<39:32>(v2247)
  t334 = extract<31:24>(v2247)
  t335 = extract<23:16>(v2247)
  t336 = extract<15:8>(v2247)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2053)
  t345 = extract<55:48>(v2053)
  t346 = extract<47:40>(v2053)
  t347 = extract<39:32>(v2053)
  t348 = extract<31:24>(v2053)
  t349 = extract<23:16>(v2053)
  t350 = extract<15:8>(v2053)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<31:0>(v2805)
  t359 = (v2811 & 0x1fffffff)
  t360 = extract<31:24>(v2814)
  t361 = extract<23:16>(v2814)
  t362 = extract<15:8>(v2814)
  t363 = extract<31:0>((0x10 + v2805))
  t364 = (v2829 & 0x1fffffff)
  t365 = extract<63:56>(v2805)
  t366 = extract<55:48>(v2805)
  t367 = extract<47:40>(v2805)
  t368 = extract<39:32>(v2805)
  t369 = extract<31:24>(v2805)
  t370 = extract<23:16>(v2805)
  t371 = extract<15:8>(v2805)
  t372 = extract<31:0>(v2853)
  t373 = (v2860 & 0x1fffffff)
  t374 = extract<31:24>(v2863)
  t375 = extract<23:16>(v2863)
  t376 = extract<15:8>(v2863)
  t377 = (v2832 - 0x10)
  t378 = extract<31:0>((v2893 + v2853))
  t379 = (v2895 & 0x1fffffff)
  t380 = ((((v2887 == 1) ? 0x1 : 0x0) & ((v2926 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2914))
  t381 = zext<?>(v2945)
  t382 = extract<63:56>(v3086)
  t383 = extract<55:48>(v3086)
  t384 = extract<47:40>(v3086)
  t385 = extract<39:32>(v3086)
  t386 = extract<31:24>(v3086)
  t387 = extract<23:16>(v3086)
  t388 = extract<15:8>(v3086)
  t389 = extract<63:56>(v3078)
  t390 = extract<55:48>(v3078)
  t391 = extract<47:40>(v3078)
  t392 = extract<39:32>(v3078)
  t393 = extract<31:24>(v3078)
  t394 = extract<23:16>(v3078)
  t395 = extract<15:8>(v3078)
  t396 = (v3287 - v3294)
  t397 = (extract<31:0>(v3331) & extract<31:0>(v3405))
  t398 = extract<63:56>(v3408)
  t399 = extract<55:48>(v3408)
  t400 = extract<47:40>(v3408)
  t401 = extract<39:32>(v3408)
  t402 = extract<31:24>(v3407)
  t403 = extract<23:16>(v3407)
  t404 = extract<15:8>(v3407)
  t405 = extract<63:56>(v3432)
  t406 = extract<55:48>(v3432)
  t407 = extract<47:40>(v3432)
  t408 = extract<39:32>(v3432)
  t409 = extract<31:24>(v3432)
  t410 = extract<23:16>(v3432)
  t411 = extract<15:8>(v3432)
  t412 = (extract<31:0>(v3451) + 0x8)
  t413 = (v3453 & 0x1fffffff)
  t414 = (v3464 - v2814)
  t415 = (extract<31:0>(v2853) + zext<?>(v3474))
  t416 = (v3480 & 0x1fffffff)
  t417 = (v3491 - v2863)
  t418 = extract<63:56>(v3534)
  t419 = extract<55:48>(v3534)
  t420 = extract<47:40>(v3534)
  t421 = extract<39:32>(v3534)
  t422 = extract<31:24>(v3534)
  t423 = extract<23:16>(v3534)
  t424 = extract<15:8>(v3534)
  t425 = extract<63:56>(v3547)
  t426 = extract<55:48>(v3547)
  t427 = extract<47:40>(v3547)
  t428 = extract<39:32>(v3547)
  t429 = extract<31:24>(v3547)
  t430 = extract<23:16>(v3547)
  t431 = extract<15:8>(v3547)
  t432 = extract<63:56>(v3560)
  t433 = extract<55:48>(v3560)
  t434 = extract<47:40>(v3560)
  t435 = extract<39:32>(v3560)
  t436 = extract<31:24>(v3560)
  t437 = extract<23:16>(v3560)
  t438 = extract<15:8>(v3560)
  t439 = extract<63:56>(v3573)
  t440 = extract<55:48>(v3573)
  t441 = extract<47:40>(v3573)
  t442 = extract<39:32>(v3573)
  t443 = extract<31:24>(v3573)
  t444 = extract<23:16>(v3573)
  t445 = extract<15:8>(v3573)
  t446 = extract<63:56>(v3599)
  t447 = extract<55:48>(v3599)
  t448 = extract<47:40>(v3599)
  t449 = extract<39:32>(v3599)
  t450 = extract<31:24>(v3599)
  t451 = extract<23:16>(v3599)
  t452 = extract<15:8>(v3599)
  t453 = extract<63:56>(v3614)
  t454 = extract<55:48>(v3614)
  t455 = extract<47:40>(v3614)
  t456 = extract<39:32>(v3614)
  t457 = extract<31:24>(v3614)
  t458 = extract<23:16>(v3614)
  t459 = extract<15:8>(v3614)
  t460 = extract<63:56>(v3627)
  t461 = extract<55:48>(v3627)
  t462 = extract<47:40>(v3627)
  t463 = extract<39:32>(v3627)
  t464 = extract<31:24>(v3627)
  t465 = extract<23:16>(v3627)
  t466 = extract<15:8>(v3627)
  t467 = extract<63:56>(v3653)
  t468 = extract<55:48>(v3653)
  t469 = extract<47:40>(v3653)
  t470 = extract<39:32>(v3653)
  t471 = extract<31:24>(v3653)
  t472 = extract<23:16>(v3653)
  t473 = extract<15:8>(v3653)
  t474 = (extract<7:0>(v2914) + zext<?>(v3515))
  t475 = zext<?>(v3711)
  t476 = (v4334 - 0x8)
  t477 = extract<31:0>(v4323)
  t478 = (v4349 + zext<?>(v4343))
  t479 = (v4522 - 0x10)
  t480 = (extract<31:0>(v4323) + zext<?>(v4540))
  t481 = extract<63:56>(v4862)
  t482 = extract<55:48>(v4862)
  t483 = extract<47:40>(v4862)
  t484 = extract<39:32>(v4862)
  t485 = extract<31:24>(v4862)
  t486 = extract<23:16>(v4862)
  t487 = extract<15:8>(v4862)
  t488 = extract<63:56>(v4995)
  t489 = extract<55:48>(v4995)
  t490 = extract<47:40>(v4995)
  t491 = extract<39:32>(v4995)
  t492 = extract<31:24>(v4995)
  t493 = extract<23:16>(v4995)
  t494 = extract<15:8>(v4995)
  t495 = extract<63:56>(v5075)
  t496 = extract<55:48>(v5075)
  t497 = extract<47:40>(v5075)
  t498 = extract<39:32>(v5075)
  t499 = extract<31:24>(v5075)
  t500 = extract<23:16>(v5075)
  t501 = extract<15:8>(v5075)
  t502 = extract<63:56>(v5155)
  t503 = extract<55:48>(v5155)
  t504 = extract<47:40>(v5155)
  t505 = extract<39:32>(v5155)
  t506 = extract<31:24>(v5155)
  t507 = extract<23:16>(v5155)
  t508 = extract<15:8>(v5155)
  t509 = extract<63:56>(v5316)
  t510 = extract<55:48>(v5316)
  t511 = extract<47:40>(v5316)
  t512 = extract<39:32>(v5316)
  t513 = extract<31:24>(v5316)
  t514 = extract<23:16>(v5316)
  t515 = extract<15:8>(v5316)
  t516 = extract<63:56>(v6271)
  t517 = extract<55:48>(v6271)
  t518 = extract<47:40>(v6271)
  t519 = extract<39:32>(v6271)
  t520 = extract<31:24>(v6271)
  t521 = extract<23:16>(v6271)
  t522 = extract<15:8>(v6271)
  t523 = ((((v6368 == 0) ? 0x1 : 0x0) | 0x1) & 0x23)
  t524 = zext<?>(v6399)
  t525 = extract<63:56>(v6418)
  t526 = extract<55:48>(v6418)
  t527 = extract<47:40>(v6418)
  t528 = extract<39:32>(v6418)
  t529 = extract<31:24>(v6418)
  t530 = extract<23:16>(v6418)
  t531 = extract<15:8>(v6418)
  t532 = extract<63:56>(v6505)
  t533 = extract<55:48>(v6505)
  t534 = extract<47:40>(v6505)
  t535 = extract<39:32>(v6505)
  t536 = extract<31:24>(v6505)
  t537 = extract<23:16>(v6505)
  t538 = extract<15:8>(v6505)
  t539 = extract<63:56>(v6684)
  t540 = extract<55:48>(v6684)
  t541 = extract<47:40>(v6684)
  t542 = extract<39:32>(v6684)
  t543 = extract<31:24>(v6684)
  t544 = extract<23:16>(v6684)
  t545 = extract<15:8>(v6684)
  t546 = extract<63:56>(v6862)
  t547 = extract<55:48>(v6862)
  t548 = extract<47:40>(v6862)
  t549 = extract<39:32>(v6862)
  t550 = extract<31:24>(v6862)
  t551 = extract<23:16>(v6862)
  t552 = extract<15:8>(v6862)
  t553 = extract<63:56>(v6899)
  t554 = extract<55:48>(v6899)
  t555 = extract<47:40>(v6899)
  t556 = extract<39:32>(v6899)
  t557 = extract<31:24>(v6899)
  t558 = extract<23:16>(v6899)
  t559 = extract<15:8>(v6899)
  t560 = extract<63:56>(v6930)
  t561 = extract<55:48>(v6930)
  t562 = extract<47:40>(v6930)
  t563 = extract<39:32>(v6930)
  t564 = extract<31:24>(v6930)
  t565 = extract<23:16>(v6930)
  t566 = extract<15:8>(v6930)
  t567 = extract<63:56>(v6959)
  t568 = extract<55:48>(v6959)
  t569 = extract<47:40>(v6959)
  t570 = extract<39:32>(v6959)
  t571 = extract<31:24>(v6959)
  t572 = extract<23:16>(v6959)
  t573 = extract<15:8>(v6959)
  t574 = extract<63:56>(v7130)
  t575 = extract<55:48>(v7130)
  t576 = extract<47:40>(v7130)
  t577 = extract<39:32>(v7130)
  t578 = extract<31:24>(v7130)
  t579 = extract<23:16>(v7130)
  t580 = extract<15:8>(v7130)
  t581 = extract<63:56>(v7165)
  t582 = extract<55:48>(v7165)
  t583 = extract<47:40>(v7165)
  t584 = extract<39:32>(v7165)
  t585 = extract<31:24>(v7165)
  t586 = extract<23:16>(v7165)
  t587 = extract<15:8>(v7165)
  t588 = extract<63:56>(v7250)
  t589 = extract<55:48>(v7250)
  t590 = extract<47:40>(v7250)
  t591 = extract<39:32>(v7250)
  t592 = extract<31:24>(v7250)
  t593 = extract<23:16>(v7250)
  t594 = extract<15:8>(v7250)
  t595 = extract<63:56>(v7306)
  t596 = extract<55:48>(v7306)
  t597 = extract<47:40>(v7306)
  t598 = extract<39:32>(v7306)
  t599 = extract<31:24>(v7306)
  t600 = extract<23:16>(v7306)
  t601 = extract<15:8>(v7306)
  t602 = extract<63:56>(v7761)
  t603 = extract<55:48>(v7761)
  t604 = extract<47:40>(v7761)
  t605 = extract<39:32>(v7761)
  t606 = extract<31:24>(v7761)
  t607 = extract<23:16>(v7761)
  t608 = extract<15:8>(v7761)
  t609 = extract<63:56>(v7954)
  t610 = extract<55:48>(v7954)
  t611 = extract<47:40>(v7954)
  t612 = extract<39:32>(v7954)
  t613 = extract<31:24>(v7954)
  t614 = extract<23:16>(v7954)
  t615 = extract<15:8>(v7954)
  t616 = extract<63:56>(v7958)
  t617 = extract<55:48>(v7958)
  t618 = extract<47:40>(v7958)
  t619 = extract<39:32>(v7958)
  t620 = extract<31:24>(v7958)
  t621 = extract<23:16>(v7958)
  t622 = extract<15:8>(v7958)
  t623 = extract<63:56>(v7978)
  t624 = extract<55:48>(v7978)
  t625 = extract<47:40>(v7978)
  t626 = extract<39:32>(v7978)
  t627 = extract<31:24>(v7978)
  t628 = extract<23:16>(v7978)
  t629 = extract<15:8>(v7978)
  t630 = extract<63:56>(v7968)
  t631 = extract<55:48>(v7968)
  t632 = extract<47:40>(v7968)
  t633 = extract<39:32>(v7968)
  t634 = extract<31:24>(v7968)
  t635 = extract<23:16>(v7968)
  t636 = extract<15:8>(v7968)
  t637 = extract<63:56>(v7974)
  t638 = extract<55:48>(v7974)
  t639 = extract<47:40>(v7974)
  t640 = extract<39:32>(v7974)
  t641 = extract<31:24>(v7974)
  t642 = extract<23:16>(v7974)
  t643 = extract<15:8>(v7974)
  t644 = extract<63:56>(v7932)
  t645 = extract<55:48>(v7932)
  t646 = extract<47:40>(v7932)
  t647 = extract<39:32>(v7932)
  t648 = extract<31:24>(v7932)
  t649 = extract<23:16>(v7932)
  t650 = extract<15:8>(v7932)
  t651 = extract<63:56>(v7988)
  t652 = extract<55:48>(v7988)
  t653 = extract<47:40>(v7988)
  t654 = extract<39:32>(v7988)
  t655 = extract<31:24>(v7988)
  t656 = extract<23:16>(v7988)
  t657 = extract<15:8>(v7988)
  t658 = extract<63:56>(v7966)
  t659 = extract<55:48>(v7966)
  t660 = extract<47:40>(v7966)
  t661 = extract<39:32>(v7966)
  t662 = extract<31:24>(v7966)
  t663 = extract<23:16>(v7966)
  t664 = extract<15:8>(v7966)
  t665 = extract<63:56>(v8114)
  t666 = extract<55:48>(v8114)
  t667 = extract<47:40>(v8114)
  t668 = extract<39:32>(v8114)
  t669 = extract<31:24>(v8114)
  t670 = extract<23:16>(v8114)
  t671 = extract<15:8>(v8114)
  t672 = extract<63:56>(v8116)
  t673 = extract<55:48>(v8116)
  t674 = extract<47:40>(v8116)
  t675 = extract<39:32>(v8116)
  t676 = extract<31:24>(v8116)
  t677 = extract<23:16>(v8116)
  t678 = extract<15:8>(v8116)
  t679 = extract<31:0>(v8256)
  t680 = -(v8303)
  t681 = extract<63:56>(v7960)
  t682 = extract<55:48>(v7960)
  t683 = extract<47:40>(v7960)
  t684 = extract<39:32>(v7960)
  t685 = extract<31:24>(v7960)
  t686 = extract<23:16>(v7960)
  t687 = extract<15:8>(v7960)
  t688 = extract<7:0>(v8384)
  t689 = (0x2 * extract<7:0>(v8384))
  t690 = (0x3 * extract<7:0>(v8384))
  t691 = (0x4 * extract<7:0>(v8384))
  t692 = (0x5 * extract<7:0>(v8384))
  t693 = (0x6 * extract<7:0>(v8384))
  t694 = (0x7 * extract<7:0>(v8384))
  t695 = (0x8 * extract<7:0>(v8384))
  t696 = (0x9 * extract<7:0>(v8384))
  t697 = (0xa * extract<7:0>(v8384))
  t698 = (0xb * extract<7:0>(v8384))
  t699 = (0xc * extract<7:0>(v8384))
  t700 = (0xd * extract<7:0>(v8384))
  t701 = (0xe * extract<7:0>(v8384))
  t702 = (0xf * extract<7:0>(v8384))
  t703 = (0x10 * extract<7:0>(v8384))
  t704 = (0x11 * extract<7:0>(v8384))
  t705 = (0x12 * extract<7:0>(v8384))
  t706 = (0x13 * extract<7:0>(v8384))
  t707 = (0x14 * extract<7:0>(v8384))
  t708 = (0x15 * extract<7:0>(v8384))
  t709 = (0x16 * extract<7:0>(v8384))
  t710 = (0x17 * extract<7:0>(v8384))
  t711 = (0x18 * extract<7:0>(v8384))
  t712 = (0x19 * extract<7:0>(v8384))
  t713 = (0x1a * extract<7:0>(v8384))
  t714 = (0x1b * extract<7:0>(v8384))
  t715 = (0x1c * extract<7:0>(v8384))
  t716 = (0x1d * extract<7:0>(v8384))
  t717 = (0x1e * extract<7:0>(v8384))
  t718 = (0x1f * extract<7:0>(v8384))
  t719 = (0x20 * extract<7:0>(v8384))
  t720 = (0x21 * extract<7:0>(v8384))
  t721 = (0x22 * extract<7:0>(v8384))
  t722 = (0x23 * extract<7:0>(v8384))
  t723 = (0x24 * extract<7:0>(v8384))
  t724 = (0x25 * extract<7:0>(v8384))
  t725 = (0x26 * extract<7:0>(v8384))
  t726 = (0x27 * extract<7:0>(v8384))
  t727 = (0x28 * extract<7:0>(v8384))
  t728 = (0x29 * extract<7:0>(v8384))
  t729 = (0x2a * extract<7:0>(v8384))
  t730 = (0x2b * extract<7:0>(v8384))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811ebd51: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810b8129: mov rbp, rsp
    rbp = v2783;

    // 0x1810b8133: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1810b813b: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x1810b8148: mov edx, r11d
    rdx = t1;

    // 0x1810b814b: and edx, ecx
    rdx = t2;

    // 0x1810b8150: lea r10d, [r11 + 0x10]
    r10 = t3;

    // 0x1810b8154: and r10d, ecx
    r10 = t4;

    // 0x1810b8157: mov rdx, r11
    rdx = v2805;

    // 0x1810b815e: shr rdx, 0x1d
    rdx = t5;

    // 0x1810b8162: mov eax, edx
    rax = t6;

    // 0x1810b8164: and eax, ecx
    rax = t7;

    // 0x1810b816f: setb al
    rax = t8;

    // 0x1810b8172: lea ecx, [rax + rdx]
    rcx = t9;

    // 0x1810b8175: mov rsi, rcx
    rsi = v2896;

    // 0x1810b8178: shl rsi, 0x1d
    rsi = t10;

    // 0x1810b817c: or r10, rsi
    r10 = t11;

    // 0x1810b817f: shr r11, 0x3a
    r11 = t12;

    // 0x1810b8189: sete cl
    rcx = t13;

    // 0x1810b818c: and al, cl
    rax = t14;

    // 0x1810b818e: add al, r11b
    rax = t15;

    // 0x1810b8191: movzx eax, al
    rax = t16;

    // 0x1810b8194: shl rax, 0x3a
    rax = t17;

    // 0x1810b81a2: and r10, rcx
    r10 = t18;

    // 0x1810b81a5: or r10, rax
    r10 = t19;

    // 0x1810b81cc: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1810b81e5: mov rsi, rcx
    rsi = v3014;

    // 0x1810b81e8: mov rdi, rcx
    rdi = v3014;

    // 0x1810b81eb: xor rsi, rax
    rsi = t20;

    // 0x1810b81ee: imul rsi, rax
    rsi = t21;

    // 0x1810b81f2: mov rcx, rsi
    rcx = v3042;

    // 0x1810b81f5: shr rcx, 0x3c
    rcx = t22;

    // 0x1810b81f9: mov r15, rsi
    r15 = v3042;

    // 0x1810b81fc: shr r15, 0x20
    r15 = t23;

    // 0x1810b8200: shr r15, cl
    r15 = t24;

    // 0x1810b8203: xor r15, rsi
    r15 = t25;

    // 0x1810b8206: imul r15, rax
    r15 = t26;

    // 0x1810b8214: mov rsi, rdi
    rsi = v3033;

    // 0x1810b8217: mov r8, rdi
    r8 = v3033;

    // 0x1810b821a: xor rsi, r9
    rsi = t27;

    // 0x1810b821d: imul rsi, r9
    rsi = t28;

    // 0x1810b8221: mov rcx, rsi
    rcx = v3095;

    // 0x1810b8224: shr rcx, 0x3c
    rcx = t29;

    // 0x1810b8228: mov r14, rsi
    r14 = v3095;

    // 0x1810b822b: shr r14, 0x20
    r14 = t30;

    // 0x1810b822f: shr r14, cl
    r14 = t31;

    // 0x1810b823c: mov r13, r8
    r13 = v3086;

    // 0x1810b8246: xor r13, rdi
    r13 = t32;

    // 0x1810b8249: imul r13, rdi
    r13 = t33;

    // 0x1810b824d: mov rcx, r13
    rcx = v3146;

    // 0x1810b8250: shr rcx, 0x3c
    rcx = t34;

    // 0x1810b8254: mov rax, r13
    rax = v3146;

    // 0x1810b8257: shr rax, 0x20
    rax = t35;

    // 0x1810b825b: shr rax, cl
    rax = t36;

    // 0x1810b825e: xor r14, rsi
    r14 = t37;

    // 0x1810b8261: imul r14, r9
    r14 = t38;

    // 0x1810b8265: xor rax, r13
    rax = t39;

    // 0x1810b8268: imul rax, rdi
    rax = t40;

    // 0x1810b8276: xor r8, rsi
    r8 = t41;

    // 0x1810b8279: imul r8, rsi
    r8 = t42;

    // 0x1810b827d: mov rcx, r8
    rcx = v3206;

    // 0x1810b8280: shr rcx, 0x3c
    rcx = t43;

    // 0x1810b8284: mov r9, r8
    r9 = v3206;

    // 0x1810b8287: shr r9, 0x20
    r9 = t44;

    // 0x1810b828b: shr r9, cl
    r9 = t45;

    // 0x1810b828e: xor r9, r8
    r9 = t46;

    // 0x1810b8291: imul r9, rsi
    r9 = t47;

    // 0x1810b829c: mov rcx, rsi
    rcx = v3246;

    // 0x1810b829f: sub rcx, r10
    rcx = t48;

    // 0x1810b82aa: xor r14, r15
    r14 = t49;

    // 0x1810b82ad: xor rax, r15
    rax = t50;

    // 0x1810b82b0: xor r9, r15
    r9 = t51;

    // 0x1810b82c6: setne r8b
    r8 = t52;

    // 0x1810b82d1: sete r13b
    r13 = t53;

    // 0x1810b82e2: xor rdi, rax
    rdi = t54;

    // 0x1810b82e5: setne r8b
    r8 = t55;

    // 0x1810b82fd: xor rax, r14
    rax = t56;

    // 0x1810b8300: setne r8b
    r8 = t57;

    // 0x1810b830e: or rax, rdi
    rax = t58;

    // 0x1810b8311: sete r9b
    r9 = t59;

    // 0x1810b8315: and r13d, r9d
    r13 = t60;

    // 0x1810b8326: imul rax, r13
    rax = t61;

    // 0x1810b832a: add rax, qword ptr [r12 + 0x50]
    rax = t62;

    // 0x1810b8336: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x1810b833a: add eax, 8
    rax = t63;

    // 0x1810b8342: and eax, ebx
    rax = t64;

    // 0x1810b8347: adc edx, 0
    rdx = t65;

    // 0x1810b834a: mov edi, edx
    rdi = t65;

    // 0x1810b834c: and edi, ebx
    rdi = t66;

    // 0x1810b834e: shl rdx, 0x1d
    rdx = t67;

    // 0x1810b8352: or rdx, rax
    rdx = t68;

    // 0x1810b8358: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810b8360: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810b8369: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1810b8375: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1810b8381: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1810b839f: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1810b83ae: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1810b83b6: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1810b83c5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1810b83e0: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1810b83ef: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1810b83fe: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1810b8411: adc r11b, 0
    r11 = t69;

    // 0x1810b841f: and rdx, rax
    rdx = t70;

    // 0x1810b8422: movzx eax, r11b
    rax = t71;

    // 0x1810b8426: shl rax, 0x3a
    rax = t72;

    // 0x1810b842a: or rdx, rax
    rdx = t73;

    // 0x1810b842d: mov rax, rsi
    rax = v3246;

    // 0x1810b8430: sub rax, rdx
    rax = t74;

    // 0x1810b8433: mov r9, qword ptr [rbp - 0x10]
    r9 = v3016;

    // 0x1810b8453: mov r12, rsi
    r12 = v3246;

    // 0x1810b8456: mov rcx, r8
    rcx = v3612;

    // 0x1810b8463: mov rax, r12
    rax = v3782;

    // 0x1810b847d: add rdx, r8
    rdx = v3814;

    // 0x1810b8565: mov rcx, rdi
    rcx = v4210;

    // 0x1810b85b4: mov r10, qword ptr [rbp - 0x40]
    r10 = v2805;

    // 0x1810b85b8: imul rdx, r10
    rdx = t75;

    // 0x1810b85bc: mov rdi, rdx
    rdi = v4317;

    // 0x1810b85bf: shr rdi, 0x23
    rdi = t76;

    // 0x1810b85c3: lea rax, [rdx + 8]
    rax = t77;

    // 0x1810b85d1: and rax, r8
    rax = t78;

    // 0x1810b85d8: mov r9d, edi
    r9 = t79;

    // 0x1810b85db: adc r9d, 0
    r9 = t80;

    // 0x1810b85df: shl r9, 0x23
    r9 = t81;

    // 0x1810b85e3: or r9, rax
    r9 = t82;

    // 0x1810b85f3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2807;

    // 0x1810b8604: sub rsi, r9
    rsi = t83;

    // 0x1810b860a: imul rsi, rax
    rsi = v4405;

    // 0x1810b8640: add rax, r10
    rax = t84;

    // 0x1810b8643: sub rax, r9
    rax = t85;

    // 0x1810b8646: lea rcx, [rsi + r9]
    rcx = t86;

    // 0x1810b864a: sub rax, rsi
    rax = t87;

    // 0x1810b8657: add rsi, rax
    rsi = t88;

    // 0x1810b8669: add rdx, 0x10
    rdx = t89;

    // 0x1810b866d: and rdx, r8
    rdx = t90;

    // 0x1810b8681: adc edi, 0
    rdi = t91;

    // 0x1810b8691: mov r9, r8
    r9 = v4557;

    // 0x1810b8694: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3612;

    // 0x1810b869e: add r9, rdx
    r9 = t92;

    // 0x1810b86a1: shl rdi, 0x23
    rdi = t93;

    // 0x1810b86a5: add r9, rdi
    r9 = t94;

    // 0x1810b86b8: mov rdx, r10
    rdx = v4315;

    // 0x1810b86bb: sub rdx, rax
    rdx = t95;

    // 0x1810b86be: add rdx, rcx
    rdx = t96;

    // 0x1810b86c1: mov r14, qword ptr [rbp - 0x10]
    r14 = v3016;

    // 0x1810b86cc: sub r8, r9
    r8 = v4641;

    // 0x1810b86d3: sub rdx, r9
    rdx = v4627;

    // 0x1810b86d6: sub rdx, r8
    rdx = v4661;

    // 0x1810b86e3: add rcx, rdx
    rcx = t97;

    // 0x1810b86e6: add rax, r9
    rax = v4609;

    // 0x1810b86e9: add rax, r8
    rax = v4687;

    // 0x1810b86f0: add rax, rcx
    rax = v4695;

    // 0x1810b8729: add rax, rcx
    rax = v4761;

    // 0x1810b8739: mov r12, rbx
    r12 = v4384;

    // 0x1810b8753: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3086;

    // 0x1810b875a: xor rdi, rsi
    rdi = t98;

    // 0x1810b875d: imul rdi, rsi
    rdi = t99;

    // 0x1810b8761: mov rcx, rdi
    rcx = v4809;

    // 0x1810b8764: shr rcx, 0x3c
    rcx = t100;

    // 0x1810b8768: mov r8, rdi
    r8 = v4809;

    // 0x1810b876b: shr r8, 0x20
    r8 = t101;

    // 0x1810b876f: shr r8, cl
    r8 = t102;

    // 0x1810b8780: xor r8, rdi
    r8 = t103;

    // 0x1810b8783: imul r8, rsi
    r8 = t104;

    // 0x1810b8787: xor r8, qword ptr [rbp - 0x18]
    r8 = t105;

    // 0x1810b879c: mov r10, qword ptr [rbp - 0x28]
    r10 = v3534;

    // 0x1810b87a0: mov rsi, r10
    rsi = v4882;

    // 0x1810b87a3: xor rsi, rdx
    rsi = t106;

    // 0x1810b87a6: imul rsi, rdx
    rsi = t107;

    // 0x1810b87aa: mov rcx, rsi
    rcx = v4893;

    // 0x1810b87ad: shr rcx, 0x3c
    rcx = t108;

    // 0x1810b87b1: mov rax, rsi
    rax = v4893;

    // 0x1810b87b4: shr rax, 0x20
    rax = t109;

    // 0x1810b87b8: shr rax, cl
    rax = t110;

    // 0x1810b87c5: mov r9, r10
    r9 = v4882;

    // 0x1810b87c8: mov rbx, r10
    rbx = v4882;

    // 0x1810b87cb: xor r9, rdi
    r9 = t111;

    // 0x1810b87ce: imul r9, rdi
    r9 = t112;

    // 0x1810b87d2: mov rcx, r9
    rcx = v4935;

    // 0x1810b87d5: shr rcx, 0x3c
    rcx = t113;

    // 0x1810b87d9: mov r10, r9
    r10 = v4935;

    // 0x1810b87dc: shr r10, 0x20
    r10 = t114;

    // 0x1810b87e0: shr r10, cl
    r10 = t115;

    // 0x1810b87e3: xor rax, rsi
    rax = t116;

    // 0x1810b87e6: imul rax, rdx
    rax = t117;

    // 0x1810b87ea: xor r10, r9
    r10 = t118;

    // 0x1810b87ed: imul r10, rdi
    r10 = t119;

    // 0x1810b87f1: xor r10, rax
    r10 = t120;

    // 0x1810b87fe: xor rcx, r10
    rcx = t121;

    // 0x1810b8801: mov r9, rcx
    r9 = v4995;

    // 0x1810b8815: mov rsi, rbx
    rsi = v4926;

    // 0x1810b8818: xor rsi, rdx
    rsi = t122;

    // 0x1810b881b: imul rsi, rdx
    rsi = t123;

    // 0x1810b881f: mov rcx, rsi
    rcx = v5026;

    // 0x1810b8822: shr rcx, 0x3c
    rcx = t124;

    // 0x1810b8826: mov rdi, rsi
    rdi = v5026;

    // 0x1810b8829: shr rdi, 0x20
    rdi = t125;

    // 0x1810b882d: shr rdi, cl
    rdi = t126;

    // 0x1810b8830: xor rdi, rsi
    rdi = t127;

    // 0x1810b8833: imul rdi, rdx
    rdi = t128;

    // 0x1810b8837: xor rdi, rax
    rdi = t129;

    // 0x1810b8844: xor rcx, rdi
    rcx = t130;

    // 0x1810b8847: mov r10, rcx
    r10 = v5075;

    // 0x1810b885b: mov rsi, rbx
    rsi = v4926;

    // 0x1810b885e: xor rsi, rdx
    rsi = t131;

    // 0x1810b8861: imul rsi, rdx
    rsi = t132;

    // 0x1810b8865: mov rcx, rsi
    rcx = v5106;

    // 0x1810b8868: shr rcx, 0x3c
    rcx = t133;

    // 0x1810b886c: mov rdi, rsi
    rdi = v5106;

    // 0x1810b886f: shr rdi, 0x20
    rdi = t134;

    // 0x1810b8873: shr rdi, cl
    rdi = t135;

    // 0x1810b8876: xor rdi, rsi
    rdi = t136;

    // 0x1810b8879: imul rdi, rdx
    rdi = t137;

    // 0x1810b887d: xor rdi, rax
    rdi = t138;

    // 0x1810b888a: xor rcx, rdi
    rcx = t139;

    // 0x1810b888d: mov rdi, rcx
    rdi = v5155;

    // 0x1810b88a1: add rsi, r8
    rsi = t140;

    // 0x1810b88a4: imul rsi, qword ptr [rbp - 0x48]
    rsi = t141;

    // 0x1810b88ac: mov r8, r14
    r8 = v4635;

    // 0x1810b88c3: sub rdx, rsi
    rdx = t142;

    // 0x1810b88ca: mov rcx, r10
    rcx = v5082;

    // 0x1810b88cd: or rcx, r9
    rcx = t143;

    // 0x1810b88d0: or rcx, rdi
    rcx = t144;

    // 0x1810b88d8: sete cl
    rcx = t145;

    // 0x1810b88de: mov r9, rcx
    r9 = v5245;

    // 0x1810b88ef: mov r10, rbx
    r10 = v4926;

    // 0x1810b88f2: xor r10, rdi
    r10 = t146;

    // 0x1810b88f5: imul r10, rdi
    r10 = t147;

    // 0x1810b88f9: mov rcx, r10
    rcx = v5276;

    // 0x1810b88fc: shr rcx, 0x3c
    rcx = t148;

    // 0x1810b8900: mov r8, r10
    r8 = v5276;

    // 0x1810b8903: shr r8, 0x20
    r8 = t149;

    // 0x1810b8907: shr r8, cl
    r8 = t150;

    // 0x1810b890a: xor r8, r10
    r8 = t151;

    // 0x1810b890d: imul r8, rdi
    r8 = t152;

    // 0x1810b8911: xor r8, rax
    r8 = t153;

    // 0x1810b891b: add rdx, rsi
    rdx = v5185;

    // 0x1810b891e: mov rax, r8
    rax = v5316;

    // 0x1810b8921: sub rax, rdx
    rax = t154;

    // 0x1810b892e: add rdi, rax
    rdi = t155;

    // 0x1810b893f: mov r8, qword ptr [rbp - 0x90]
    r8 = v3573;

    // 0x1810b8946: mov rsi, r8
    rsi = v5368;

    // 0x1810b8949: xor rsi, rax
    rsi = t156;

    // 0x1810b894c: imul rsi, rax
    rsi = t157;

    // 0x1810b8950: mov rcx, rsi
    rcx = v5379;

    // 0x1810b8953: shr rcx, 0x3c
    rcx = t158;

    // 0x1810b8957: mov r10, rsi
    r10 = v5379;

    // 0x1810b895a: shr r10, 0x20
    r10 = t159;

    // 0x1810b895e: shr r10, cl
    r10 = t160;

    // 0x1810b8961: add rdi, rdx
    rdi = v5334;

    // 0x1810b8964: xor r10, rsi
    r10 = t161;

    // 0x1810b8967: imul r10, rax
    r10 = t162;

    // 0x1810b8975: mov rdx, r8
    rdx = v5368;

    // 0x1810b8978: xor rdx, rax
    rdx = t163;

    // 0x1810b897b: imul rdx, rax
    rdx = t164;

    // 0x1810b897f: mov rcx, rdx
    rcx = v5438;

    // 0x1810b8982: shr rcx, 0x3c
    rcx = t165;

    // 0x1810b8986: mov rsi, rdx
    rsi = v5438;

    // 0x1810b8989: shr rsi, 0x20
    rsi = t166;

    // 0x1810b898d: shr rsi, cl
    rsi = t167;

    // 0x1810b8990: xor rsi, rdx
    rsi = t168;

    // 0x1810b8993: imul rsi, rax
    rsi = t169;

    // 0x1810b8997: xor rsi, r10
    rsi = t170;

    // 0x1810b89a4: xor rax, rsi
    rax = t171;

    // 0x1810b89b1: mov rbx, r8
    rbx = v5368;

    // 0x1810b89b4: xor rbx, rsi
    rbx = t172;

    // 0x1810b89b7: imul rbx, rsi
    rbx = t173;

    // 0x1810b89bb: mov rcx, rbx
    rcx = v5505;

    // 0x1810b89be: shr rcx, 0x3c
    rcx = t174;

    // 0x1810b89c2: mov rdx, rbx
    rdx = v5505;

    // 0x1810b89c5: shr rdx, 0x20
    rdx = t175;

    // 0x1810b89c9: shr rdx, cl
    rdx = t176;

    // 0x1810b89cc: xor rdx, rbx
    rdx = t177;

    // 0x1810b89cf: imul rdx, rsi
    rdx = t178;

    // 0x1810b89d3: xor rdx, r10
    rdx = t179;

    // 0x1810b89e0: mov rbx, r8
    rbx = v5368;

    // 0x1810b89e3: xor rbx, rsi
    rbx = t180;

    // 0x1810b89e6: imul rbx, rsi
    rbx = t181;

    // 0x1810b89ea: mov rcx, rbx
    rcx = v5563;

    // 0x1810b89ed: shr rcx, 0x3c
    rcx = t182;

    // 0x1810b89f1: mov r14, rbx
    r14 = v5563;

    // 0x1810b89f4: shr r14, 0x20
    r14 = t183;

    // 0x1810b89f8: shr r14, cl
    r14 = t184;

    // 0x1810b8a05: xor rcx, rdx
    rcx = t185;

    // 0x1810b8a08: or rcx, rax
    rcx = t186;

    // 0x1810b8a0b: xor r14, rbx
    r14 = t187;

    // 0x1810b8a0e: imul r14, rsi
    r14 = t188;

    // 0x1810b8a12: xor r14, r10
    r14 = t189;

    // 0x1810b8a1f: xor rax, r14
    rax = t190;

    // 0x1810b8a22: mov r14, r12
    r14 = v4786;

    // 0x1810b8a35: sub rsi, rdi
    rsi = t191;

    // 0x1810b8a46: or rax, rcx
    rax = t192;

    // 0x1810b8a49: sete r15b
    r15 = t193;

    // 0x1810b8a57: mov rdx, r8
    rdx = v5368;

    // 0x1810b8a5a: xor rdx, rax
    rdx = t194;

    // 0x1810b8a5d: imul rdx, rax
    rdx = t195;

    // 0x1810b8a61: mov rcx, rdx
    rcx = v5700;

    // 0x1810b8a64: shr rcx, 0x3c
    rcx = t196;

    // 0x1810b8a68: mov rbx, rdx
    rbx = v5700;

    // 0x1810b8a6b: shr rbx, 0x20
    rbx = t197;

    // 0x1810b8a6f: shr rbx, cl
    rbx = t198;

    // 0x1810b8a79: xor rbx, rdx
    rbx = t199;

    // 0x1810b8a7c: imul rbx, rax
    rbx = t200;

    // 0x1810b8a80: xor rbx, r10
    rbx = t201;

    // 0x1810b8a83: sub rbx, rdi
    rbx = t202;

    // 0x1810b8a86: sub rbx, rsi
    rbx = v5765;

    // 0x1810b8a93: add r10, rbx
    r10 = t203;

    // 0x1810b8aa0: mov r9, qword ptr [rbp - 0x78]
    r9 = v4717;

    // 0x1810b8aa4: mov rdx, r9
    rdx = v5793;

    // 0x1810b8aa7: xor rdx, rax
    rdx = v5791;

    // 0x1810b8aae: mov rcx, rdx
    rcx = v5804;

    // 0x1810b8ab5: mov r11, rdx
    r11 = v5804;

    // 0x1810b8ac9: mov r8, r9
    r8 = v5793;

    // 0x1810b8acc: xor r8, rbx
    r8 = v5833;

    // 0x1810b8ad3: mov rcx, r8
    rcx = v5844;

    // 0x1810b8ada: mov r12, r8
    r12 = v5844;

    // 0x1810b8b0c: mov rdx, r9
    rdx = v5793;

    // 0x1810b8b0f: xor rdx, rax
    rdx = v5911;

    // 0x1810b8b16: mov rcx, rdx
    rcx = v5922;

    // 0x1810b8b1d: mov r8, rdx
    r8 = v5922;

    // 0x1810b8b4c: add rax, rdi
    rax = v5408;

    // 0x1810b8b59: sub rdx, rax
    rdx = t204;

    // 0x1810b8b7b: mov r13, r9
    r13 = v5793;

    // 0x1810b8b7e: xor r13, r8
    r13 = v6044;

    // 0x1810b8b85: mov rcx, r13
    rcx = v6055;

    // 0x1810b8b8c: mov r12, r13
    r12 = v6055;

    // 0x1810b8bbe: mov r15, r9
    r15 = v5793;

    // 0x1810b8bc1: xor r15, r8
    r15 = v6121;

    // 0x1810b8bc8: mov rcx, r15
    rcx = v6132;

    // 0x1810b8bcf: mov r12, r15
    r12 = v6132;

    // 0x1810b8be9: sub r12, rdi
    r12 = t205;

    // 0x1810b8bec: sub r12, rsi
    r12 = v6188;

    // 0x1810b8bef: sub r12, r10
    r12 = v6196;

    // 0x1810b8bf2: sub r12, rdx
    r12 = v6204;

    // 0x1810b8bff: add rcx, r12
    rcx = t206;

    // 0x1810b8c02: add rax, qword ptr [rbp - 0x38]
    rax = t207;

    // 0x1810b8c06: add rax, rdx
    rax = v6230;

    // 0x1810b8c13: add rdx, rax
    rdx = t208;

    // 0x1810b8c21: add rdx, rcx
    rdx = v6248;

    // 0x1810b8c2b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5155;

    // 0x1810b8c32: or r8, qword ptr [rbp - 0xb8]
    r8 = t209;

    // 0x1810b8c39: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3534;

    // 0x1810b8c3d: sub rdi, r9
    rdi = v6299;

    // 0x1810b8c40: or r13, qword ptr [rbp - 0x10]
    r13 = v5729;

    // 0x1810b8c44: mov r10, qword ptr [rbp - 0x18]
    r10 = v6011;

    // 0x1810b8c48: or r10, qword ptr [rbp - 0x70]
    r10 = v5656;

    // 0x1810b8c4c: mov rax, r13
    rax = v6309;

    // 0x1810b8c4f: or rax, r10
    rax = v6318;

    // 0x1810b8c52: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x1810b8c64: or r8, qword ptr [rbp - 0xc0]
    r8 = t210;

    // 0x1810b8c6b: setne bl
    rbx = t211;

    // 0x1810b8c6e: or bl, sil
    rbx = t212;

    // 0x1810b8c71: and bl, cl
    rbx = t213;

    // 0x1810b8c73: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1810b8c7e: movzx r15d, bl
    r15 = t214;

    // 0x1810b8c82: or r15, rax
    r15 = v6401;

    // 0x1810b8c85: mov rbx, rax
    rbx = v6327;

    // 0x1810b8c88: mov rcx, rdi
    rcx = v6301;

    // 0x1810b8c8b: imul rcx, r15
    rcx = t215;

    // 0x1810b8c8f: add rcx, r9
    rcx = v6414;

    // 0x1810b8c97: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3378;

    // 0x1810b8c9e: or rcx, qword ptr [rbp - 0x118]
    rcx = t216;

    // 0x1810b8ca5: mov r14, qword ptr [rbp - 0x110]
    r14 = v3349;

    // 0x1810b8cac: or r14, rcx
    r14 = t217;

    // 0x1810b8caf: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3599;

    // 0x1810b8cb6: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3547;

    // 0x1810b8cbd: sub rdi, r11
    rdi = t218;

    // 0x1810b8cc0: mov rax, qword ptr [rbp - 0x88]
    rax = v5193;

    // 0x1810b8cc7: or r10, rax
    r10 = v6467;

    // 0x1810b8cca: or r14, r10
    r14 = v6448;

    // 0x1810b8ccd: mov rsi, r10
    rsi = v6469;

    // 0x1810b8cd0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5245;

    // 0x1810b8cd4: or rsi, rdx
    rsi = v6485;

    // 0x1810b8cd7: or rsi, r13
    rsi = v6309;

    // 0x1810b8cde: add rdi, r11
    rdi = v6455;

    // 0x1810b8ce6: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3560;

    // 0x1810b8ced: sub rdi, r9
    rdi = v6524;

    // 0x1810b8cf4: add rdi, r9
    rdi = v5793;

    // 0x1810b8cfc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3408;

    // 0x1810b8d00: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3640;

    // 0x1810b8d04: imul rdi, rcx
    rdi = t219;

    // 0x1810b8d12: imul r8, rdi
    r8 = t220;

    // 0x1810b8d20: imul r9, rdi
    r9 = t221;

    // 0x1810b8d24: sub r9, rcx
    r9 = t222;

    // 0x1810b8d31: mov r10, qword ptr [rbp - 0x90]
    r10 = v3573;

    // 0x1810b8d38: imul rdi, r10
    rdi = t223;

    // 0x1810b8d3c: add r10, r9
    r10 = t224;

    // 0x1810b8d3f: add rdi, r9
    rdi = t225;

    // 0x1810b8d42: add r8, rcx
    r8 = t226;

    // 0x1810b8d45: mov r9, rax
    r9 = v6467;

    // 0x1810b8d48: mov rcx, rax
    rcx = v6467;

    // 0x1810b8d4f: add r8, r9
    r8 = v6609;

    // 0x1810b8d52: sub rdi, r9
    rdi = v6601;

    // 0x1810b8d55: sub r10, r9
    r10 = v6593;

    // 0x1810b8d5c: add r8, rdi
    r8 = v6625;

    // 0x1810b8d5f: sub r10, rdi
    r10 = v6641;

    // 0x1810b8d6a: add r10, r8
    r10 = v6653;

    // 0x1810b8d75: mov rdi, r14
    rdi = v6476;

    // 0x1810b8d78: or rdi, rdx
    rdi = v6703;

    // 0x1810b8d7b: mov rbx, rdx
    rbx = v6485;

    // 0x1810b8d7e: or rdi, r13
    rdi = v6705;

    // 0x1810b8d8b: imul rax, rdi
    rax = t227;

    // 0x1810b8d99: add rdi, rax
    rdi = t228;

    // 0x1810b8dac: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5729;

    // 0x1810b8db0: or rdx, qword ptr [rbp - 0x70]
    rdx = v5656;

    // 0x1810b8db4: mov r14, rbx
    r14 = v6712;

    // 0x1810b8db7: or r14, rcx
    r14 = v6619;

    // 0x1810b8dba: mov rdi, r14
    rdi = v6763;

    // 0x1810b8dcf: add r8, r11
    r8 = v6455;

    // 0x1810b8dd2: mov rax, qword ptr [rbp - 0x128]
    rax = v3679;

    // 0x1810b8dd9: sub rax, r11
    rax = t229;

    // 0x1810b8dea: add rax, r9
    rax = v6792;

    // 0x1810b8df5: add r8, rax
    r8 = v6782;

    // 0x1810b8df8: sub r9, rax
    r9 = v6802;

    // 0x1810b8dfb: mov r11, qword ptr [rbp - 0xa8]
    r11 = v6163;

    // 0x1810b8e02: mov rdi, r11
    rdi = v6845;

    // 0x1810b8e05: mov r13, qword ptr [rbp - 0x18]
    r13 = v6011;

    // 0x1810b8e09: or rdi, r13
    rdi = v6849;

    // 0x1810b8e10: add r9, r8
    r9 = v6829;

    // 0x1810b8e25: imul rdi, r15
    rdi = t230;

    // 0x1810b8e33: add r8, rdi
    r8 = t231;

    // 0x1810b8e36: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3086;

    // 0x1810b8e3d: imul r8, r9
    r8 = t232;

    // 0x1810b8e53: imul rdi, r15
    rdi = t233;

    // 0x1810b8e61: add r8, rdi
    r8 = t234;

    // 0x1810b8e64: imul r8, qword ptr [rbp - 0x98]
    r8 = t235;

    // 0x1810b8e74: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3614;

    // 0x1810b8e7b: sub rdi, r9
    rdi = t236;

    // 0x1810b8e82: add rdi, r9
    rdi = v6897;

    // 0x1810b8e97: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4501;

    // 0x1810b8ea2: mov r10, qword ptr [rbp - 0x140]
    r10 = v3627;

    // 0x1810b8ea9: sub rsi, r10
    rsi = t237;

    // 0x1810b8eb0: add r10, rsi
    r10 = v6986;

    // 0x1810b8ecf: sub r8, r10
    r8 = t238;

    // 0x1810b8ed6: mov rax, qword ptr [rbp - 0x78]
    rax = v4717;

    // 0x1810b8eda: sub rax, r10
    rax = t238;

    // 0x1810b8edd: add r10, r8
    r10 = v7000;

    // 0x1810b8ee0: add rsi, r8
    rsi = v7028;

    // 0x1810b8ee3: sub rax, r8
    rax = v7034;

    // 0x1810b8ee9: mov r8, rsi
    r8 = v7066;

    // 0x1810b8ef0: add r10, r8
    r10 = v7042;

    // 0x1810b8ef3: sub rax, r8
    rax = v7058;

    // 0x1810b8ef6: sub rsi, r8
    rsi = v7066;

    // 0x1810b8efd: add r10, rax
    r10 = v7080;

    // 0x1810b8f00: sub rsi, rax
    rsi = v7096;

    // 0x1810b8f03: mov r13, r11
    r13 = v6845;

    // 0x1810b8f0a: add rsi, r10
    rsi = v7108;

    // 0x1810b8f1f: imul rsi, r15
    rsi = t239;

    // 0x1810b8f2d: add rcx, rsi
    rcx = t240;

    // 0x1810b8f30: imul rcx, qword ptr [rbp - 0x30]
    rcx = t241;

    // 0x1810b8f3d: mov r15, qword ptr [rbp - 0x48]
    r15 = v3408;

    // 0x1810b8f41: mov rcx, r15
    rcx = v7180;

    // 0x1810b8f44: mov r10, qword ptr [rbp - 0x40]
    r10 = v2805;

    // 0x1810b8f48: imul rcx, r10
    rcx = t242;

    // 0x1810b8f56: imul rsi, rcx
    rsi = t243;

    // 0x1810b8f5a: add rsi, r10
    rsi = t244;

    // 0x1810b8f67: imul r10, rax
    r10 = t245;

    // 0x1810b8f75: imul r8, rcx
    r8 = t246;

    // 0x1810b8f79: add r10, r8
    r10 = t247;

    // 0x1810b8f80: add rsi, r10
    rsi = v7196;

    // 0x1810b8f83: sub r8, r10
    r8 = v7212;

    // 0x1810b8f86: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6410;

    // 0x1810b8f8e: add r8, rsi
    r8 = v7228;

    // 0x1810b8f99: add r9, qword ptr [rbp - 0x150]
    r9 = v3653;

    // 0x1810b8fa0: mov rax, qword ptr [rbp - 0x20]
    rax = v6336;

    // 0x1810b8fad: or rcx, r11
    rcx = v7288;

    // 0x1810b8fb0: imul rcx, r9
    rcx = v7269;

    // 0x1810b8fb4: add rcx, rdi
    rcx = v7302;

    // 0x1810b901e: mov rdi, rcx
    rdi = v7476;

    // 0x1810b9041: add rsi, rcx
    rsi = v7476;

    // 0x1810b9044: sub r8, rcx
    r8 = v7497;

    // 0x1810b9051: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3666;

    // 0x1810b905c: add rdi, r8
    rdi = v7509;

    // 0x1810b905f: add rcx, r8
    rcx = v7509;

    // 0x1810b9062: mov r8, rdi
    r8 = v7525;

    // 0x1810b9065: mov r9, qword ptr [rbp - 0x88]
    r9 = v5193;

    // 0x1810b9070: add rsi, r8
    rsi = v7545;

    // 0x1810b9073: sub rcx, r8
    rcx = v7533;

    // 0x1810b9076: sub rdi, r8
    rdi = v7525;

    // 0x1810b9079: mov rax, qword ptr [rbp - 0x80]
    rax = v5245;

    // 0x1810b9081: add rsi, rcx
    rsi = v7575;

    // 0x1810b9084: sub rdi, rcx
    rdi = v7565;

    // 0x1810b908b: add rdi, rsi
    rdi = v7579;

    // 0x1810b90a0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3521;

    // 0x1810b90b8: sub rsi, rcx
    rsi = v7620;

    // 0x1810b90c8: add rdi, qword ptr [rbp - 0xe0]
    rdi = t248;

    // 0x1810b90d3: sub rsi, rdi
    rsi = v7644;

    // 0x1810b90e3: add rdi, rcx
    rdi = v7630;

    // 0x1810b90f0: add rcx, rdi
    rcx = v7700;

    // 0x1810b90f3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6011;

    // 0x1810b90fb: add rcx, r8
    rcx = v7702;

    // 0x1810b912a: add rdx, qword ptr [rbp - 0xe8]
    rdx = t249;

    // 0x1810b9143: imul rdx, r15
    rdx = t250;

    // 0x1810b9151: add rcx, rdx
    rcx = t251;

    // 0x1810b9158: sub rdx, rcx
    rdx = v7782;

    // 0x1810b9165: add rax, rdx
    rax = t252;

    // 0x1810b916d: sub rdx, rax
    rdx = v7800;

    // 0x1810b917a: add rsi, rdx
    rsi = t253;

    // 0x1810b9181: sub rdx, rsi
    rdx = v7822;

    // 0x1810b9188: add rcx, qword ptr [rbp - 0x160]
    rcx = v3432;

    // 0x1810b918f: add rcx, rax
    rcx = v7856;

    // 0x1810b9192: add rcx, rsi
    rcx = v7864;

    // 0x1810b9195: add rcx, rdx
    rcx = v7872;

    // 0x1810b91a2: add rax, rcx
    rax = t254;

    // 0x1810b91a5: add rax, qword ptr [rbp - 0xc8]
    rax = t255;

    // 0x1810b91b3: pop rbp
    rbp = v2057;

    // 0x1803924cb: mov rsp, r12
    rsp = v6386;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6418;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6505;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6538;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6684;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6737;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6862;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6899;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6959;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7130;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7165;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7250;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7306;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7599;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7938;

    // 0x180019c53: mov rbp, rdx
    rbp = v7948;

    // 0x180019c56: mov rsi, rcx
    rsi = v7946;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4790;

    // 0x180019c6b: mov rdi, r9
    rdi = v7960;

    // 0x180019c6e: imul rdi, rdx
    rdi = t256;

    // 0x180019c72: mov r8, rdi
    r8 = v8126;

    // 0x180019c75: shr r8, 0x20
    r8 = t257;

    // 0x180019c79: mov rcx, rdi
    rcx = v8126;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t258;

    // 0x180019c80: shr r8, cl
    r8 = t259;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8165;

    // 0x180019c97: sub rcx, r12
    rcx = v8167;

    // 0x180019ca3: xor rdi, r8
    rdi = t260;

    // 0x180019ca6: imul rdi, rdx
    rdi = t261;

    // 0x180019caa: xor rdi, r9
    rdi = t262;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8163;

    // 0x180019cb8: sub rcx, r13
    rcx = v8217;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8120;

    // 0x180019cc4: sub rax, r13
    rax = v8165;

    // 0x180019cd1: imul rcx, rdi
    rcx = t263;

    // 0x180019cdf: xor r15, rcx
    r15 = t264;

    // 0x180019ce7: mov rbp, rax
    rbp = v8240;

    // 0x180019cea: mov ecx, r15d
    rcx = t265;

    // 0x180019cfa: imul rcx, rdi
    rcx = t266;

    // 0x180019d08: xor rdx, rcx
    rdx = t267;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8294;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8301;

    // 0x180019d11: add rbp, rax
    rbp = v8240;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8238;

    // 0x180019d23: cmova rbp, rdx
    rbp = t268;

    // 0x180019d31: imul rax, rdi
    rax = t269;

    // 0x180019d44: xor rcx, r9
    rcx = t270;

    // 0x180019d47: xor rcx, rax
    rcx = t271;

    // 0x180019d54: imul rax, rdi
    rax = t272;

    // 0x180019d5f: sub r8, rax
    r8 = t273;

    // 0x180019d62: mov rdx, rbp
    rdx = v8347;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee7f = t281;
    *(uint8_t*)0x7fff001fee7e = t282;
    *(uint8_t*)0x7fff001fee7d = t283;
    *(uint8_t*)0x7fff001fee7c = t284;
    *(uint8_t*)0x7fff001fee7b = t285;
    *(uint8_t*)0x7fff001fee7a = t286;
    *(uint8_t*)0x7fff001fee79 = t287;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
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
    *(uint8_t*)0x7fff001feebf = t295;
    *(uint8_t*)0x7fff001feebe = t296;
    *(uint8_t*)0x7fff001feebd = t297;
    *(uint8_t*)0x7fff001feebc = t298;
    *(uint8_t*)0x7fff001feebb = t299;
    *(uint8_t*)0x7fff001feeba = t300;
    *(uint8_t*)0x7fff001feeb9 = t301;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t302;
    *(uint8_t*)0x7fff001feec6 = t303;
    *(uint8_t*)0x7fff001feec5 = t304;
    *(uint8_t*)0x7fff001feec4 = t305;
    *(uint8_t*)0x7fff001feec3 = t306;
    *(uint8_t*)0x7fff001feec2 = t307;
    *(uint8_t*)0x7fff001feec1 = t308;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t309;
    *(uint8_t*)0x7fff001feee6 = t310;
    *(uint8_t*)0x7fff001feee5 = t311;
    *(uint8_t*)0x7fff001feee4 = t312;
    *(uint8_t*)0x7fff001feee3 = t313;
    *(uint8_t*)0x7fff001feee2 = t314;
    *(uint8_t*)0x7fff001feee1 = t315;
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
    *(uint8_t*)0x7fff001feeff = t316;
    *(uint8_t*)0x7fff001feefe = t317;
    *(uint8_t*)0x7fff001feefd = t318;
    *(uint8_t*)0x7fff001feefc = t319;
    *(uint8_t*)0x7fff001feefb = t320;
    *(uint8_t*)0x7fff001feefa = t321;
    *(uint8_t*)0x7fff001feef9 = t322;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t323;
    *(uint8_t*)0x7fff001fef0e = t324;
    *(uint8_t*)0x7fff001fef0d = t325;
    *(uint8_t*)0x7fff001fef0c = t326;
    *(uint8_t*)0x7fff001fef0b = t327;
    *(uint8_t*)0x7fff001fef0a = t328;
    *(uint8_t*)0x7fff001fef09 = t329;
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
    *(uint8_t*)0x7fff001fef37 = t330;
    *(uint8_t*)0x7fff001fef36 = t331;
    *(uint8_t*)0x7fff001fef35 = t332;
    *(uint8_t*)0x7fff001fef34 = t333;
    *(uint8_t*)0x7fff001fef33 = t334;
    *(uint8_t*)0x7fff001fef32 = t335;
    *(uint8_t*)0x7fff001fef31 = t336;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t337;
    *(uint8_t*)0x7fff001fef66 = t338;
    *(uint8_t*)0x7fff001fef65 = t339;
    *(uint8_t*)0x7fff001fef64 = t340;
    *(uint8_t*)0x7fff001fef63 = t341;
    *(uint8_t*)0x7fff001fef62 = t342;
    *(uint8_t*)0x7fff001fef61 = t343;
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
    *(uint8_t*)0x7fff001fef7f = t344;
    *(uint8_t*)0x7fff001fef7e = t345;
    *(uint8_t*)0x7fff001fef7d = t346;
    *(uint8_t*)0x7fff001fef7c = t347;
    *(uint8_t*)0x7fff001fef7b = t348;
    *(uint8_t*)0x7fff001fef7a = t349;
    *(uint8_t*)0x7fff001fef79 = t350;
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
    *(uint8_t*)0x7fff001fefbf = t351;
    *(uint8_t*)0x7fff001fefbe = t352;
    *(uint8_t*)0x7fff001fefbd = t353;
    *(uint8_t*)0x7fff001fefbc = t354;
    *(uint8_t*)0x7fff001fefbb = t355;
    *(uint8_t*)0x7fff001fefba = t356;
    *(uint8_t*)0x7fff001fefb9 = t357;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f5332: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811ebd62: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811ebd70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1811ebd85: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1810b8128: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810b8148: mov edx, r11d
    *(bytes<0>*)<sym> = t358;

    // 0x1810b814b: and edx, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x1810b814d: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t360;
    *(uint8_t*)0x7fff001fee02 = t361;
    *(uint8_t*)0x7fff001fee01 = t362;
    *(uint32_t*)0x7fff001fee00 = v2814;

    // 0x1810b8150: lea r10d, [r11 + 0x10]
    *(bytes<0>*)<sym> = t363;

    // 0x1810b8154: and r10d, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x1810b815a: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t365;
    *(uint8_t*)0x7fff001fedf6 = t366;
    *(uint8_t*)0x7fff001fedf5 = t367;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1810b8162: mov eax, edx
    *(bytes<0>*)<sym> = t372;

    // 0x1810b8164: and eax, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x1810b8166: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t374;
    *(uint8_t*)0x7fff001fedfa = t375;
    *(uint8_t*)0x7fff001fedf9 = t376;
    *(uint32_t*)0x7fff001fedf8 = v2863;

    // 0x1810b816b: cmp r10d, 0x10
    *(bytes<0>*)<sym> = t377;

    // 0x1810b8172: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t378;

    // 0x1810b8183: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t379;

    // 0x1810b8191: movzx eax, al
    *(bytes<0>*)<sym> = t380;
    *(bytes<0>*)<sym> = t381;

    // 0x1810b81b2: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1810b81b6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeb2bb2be55430711;

    // 0x1810b81b9: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1810b81c9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeb2bb2be55430712;

    // 0x1810b81d7: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3016;

    // 0x1810b823f: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t382;
    *(uint8_t*)0x7fff001fed96 = t383;
    *(uint8_t*)0x7fff001fed95 = t384;
    *(uint8_t*)0x7fff001fed94 = t385;
    *(uint8_t*)0x7fff001fed93 = t386;
    *(uint8_t*)0x7fff001fed92 = t387;
    *(uint8_t*)0x7fff001fed91 = t388;
    *(uint64_t*)0x7fff001fed90 = v3086;

    // 0x1810b82a6: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t389;
    *(uint8_t*)0x7fff001fee1e = t390;
    *(uint8_t*)0x7fff001fee1d = t391;
    *(uint8_t*)0x7fff001fee1c = t392;
    *(uint8_t*)0x7fff001fee1b = t393;
    *(uint8_t*)0x7fff001fee1a = t394;
    *(uint8_t*)0x7fff001fee19 = t395;
    *(uint64_t*)0x7fff001fee18 = v3078;

    // 0x1810b82c3: cmp r9, rdi
    *(bytes<0>*)<sym> = t396;

    // 0x1810b82ca: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3318;

    // 0x1810b82e9: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3349;

    // 0x1810b8304: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3378;

    // 0x1810b8315: and r13d, r9d
    *(bytes<0>*)<sym> = t397;

    // 0x1810b8318: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t398;
    *(uint8_t*)0x7fff001fedee = t399;
    *(uint8_t*)0x7fff001feded = t400;
    *(uint8_t*)0x7fff001fedec = t401;
    *(uint8_t*)0x7fff001fedeb = t402;
    *(uint8_t*)0x7fff001fedea = t403;
    *(uint8_t*)0x7fff001fede9 = t404;
    *(uint64_t*)0x7fff001fede8 = v3408;

    // 0x1810b832f: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t405;
    *(uint8_t*)0x7fff001fecd6 = t406;
    *(uint8_t*)0x7fff001fecd5 = t407;
    *(uint8_t*)0x7fff001fecd4 = t408;
    *(uint8_t*)0x7fff001fecd3 = t409;
    *(uint8_t*)0x7fff001fecd2 = t410;
    *(uint8_t*)0x7fff001fecd1 = t411;
    *(uint64_t*)0x7fff001fecd0 = v3432;

    // 0x1810b833a: add eax, 8
    *(bytes<0>*)<sym> = t412;

    // 0x1810b8342: and eax, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x1810b8344: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t414;

    // 0x1810b8347: adc edx, 0
    *(bytes<0>*)<sym> = t415;

    // 0x1810b834c: and edi, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x1810b8355: cmp edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t417;

    // 0x1810b835c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x3f;
    *(uint8_t*)0x7fff001fedfe = 0x4f;
    *(uint8_t*)0x7fff001fedfd = 0xed;
    *(uint8_t*)0x7fff001fedfc = 0xc4;
    *(uint8_t*)0x7fff001fedfb = 0x1d;
    *(uint8_t*)0x7fff001fedfa = 0x70;
    *(uint8_t*)0x7fff001fedf9 = 0x5d;
    *(uint64_t*)0x7fff001fedf8 = v3521;

    // 0x1810b8365: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t418;
    *(uint8_t*)0x7fff001fee0e = t419;
    *(uint8_t*)0x7fff001fee0d = t420;
    *(uint8_t*)0x7fff001fee0c = t421;
    *(uint8_t*)0x7fff001fee0b = t422;
    *(uint8_t*)0x7fff001fee0a = t423;
    *(uint8_t*)0x7fff001fee09 = t424;
    *(uint64_t*)0x7fff001fee08 = v3534;

    // 0x1810b836e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t425;
    *(uint8_t*)0x7fff001fed3e = t426;
    *(uint8_t*)0x7fff001fed3d = t427;
    *(uint8_t*)0x7fff001fed3c = t428;
    *(uint8_t*)0x7fff001fed3b = t429;
    *(uint8_t*)0x7fff001fed3a = t430;
    *(uint8_t*)0x7fff001fed39 = t431;
    *(uint64_t*)0x7fff001fed38 = v3547;

    // 0x1810b837a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t432;
    *(uint8_t*)0x7fff001fed36 = t433;
    *(uint8_t*)0x7fff001fed35 = t434;
    *(uint8_t*)0x7fff001fed34 = t435;
    *(uint8_t*)0x7fff001fed33 = t436;
    *(uint8_t*)0x7fff001fed32 = t437;
    *(uint8_t*)0x7fff001fed31 = t438;
    *(uint64_t*)0x7fff001fed30 = v3560;

    // 0x1810b8389: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t439;
    *(uint8_t*)0x7fff001feda6 = t440;
    *(uint8_t*)0x7fff001feda5 = t441;
    *(uint8_t*)0x7fff001feda4 = t442;
    *(uint8_t*)0x7fff001feda3 = t443;
    *(uint8_t*)0x7fff001feda2 = t444;
    *(uint8_t*)0x7fff001feda1 = t445;
    *(uint64_t*)0x7fff001feda0 = v3573;

    // 0x1810b8398: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3586;

    // 0x1810b83a7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t446;
    *(uint8_t*)0x7fff001fed46 = t447;
    *(uint8_t*)0x7fff001fed45 = t448;
    *(uint8_t*)0x7fff001fed44 = t449;
    *(uint8_t*)0x7fff001fed43 = t450;
    *(uint8_t*)0x7fff001fed42 = t451;
    *(uint8_t*)0x7fff001fed41 = t452;
    *(uint64_t*)0x7fff001fed40 = v3599;

    // 0x1810b83be: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t453;
    *(uint8_t*)0x7fff001fed06 = t454;
    *(uint8_t*)0x7fff001fed05 = t455;
    *(uint8_t*)0x7fff001fed04 = t456;
    *(uint8_t*)0x7fff001fed03 = t457;
    *(uint8_t*)0x7fff001fed02 = t458;
    *(uint8_t*)0x7fff001fed01 = t459;
    *(uint64_t*)0x7fff001fed00 = v3614;

    // 0x1810b83cd: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t460;
    *(uint8_t*)0x7fff001fecf6 = t461;
    *(uint8_t*)0x7fff001fecf5 = t462;
    *(uint8_t*)0x7fff001fecf4 = t463;
    *(uint8_t*)0x7fff001fecf3 = t464;
    *(uint8_t*)0x7fff001fecf2 = t465;
    *(uint8_t*)0x7fff001fecf1 = t466;
    *(uint64_t*)0x7fff001fecf0 = v3627;

    // 0x1810b83dc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v3640;

    // 0x1810b83e8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t467;
    *(uint8_t*)0x7fff001fece6 = t468;
    *(uint8_t*)0x7fff001fece5 = t469;
    *(uint8_t*)0x7fff001fece4 = t470;
    *(uint8_t*)0x7fff001fece3 = t471;
    *(uint8_t*)0x7fff001fece2 = t472;
    *(uint8_t*)0x7fff001fece1 = t473;
    *(uint64_t*)0x7fff001fece0 = v3653;

    // 0x1810b83f7: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3666;

    // 0x1810b8406: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x2;
    *(uint8_t*)0x7fff001fed0e = 0x48;
    *(uint8_t*)0x7fff001fed0d = 0x21;
    *(uint8_t*)0x7fff001fed0c = 0x7a;
    *(uint8_t*)0x7fff001fed0b = 0xe7;
    *(uint8_t*)0x7fff001fed0a = 0x9d;
    *(uint8_t*)0x7fff001fed09 = 0x3;
    *(uint64_t*)0x7fff001fed08 = v3679;

    // 0x1810b8422: movzx eax, r11b
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x1810b844c: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1810b8459: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3612;

    // 0x1810b84b5: test r13d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b84c3: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b84ec: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b84f6: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b8509: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b8524: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1810b853c: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1810b854f: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1810b8559: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4193;

    // 0x1810b8568: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4210;

    // 0x1810b8572: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1810b857b: mov dword ptr [rbp - 0x54], edi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1810b8591: mov word ptr [rcx + rdx], di
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint16_t*)0x7fff001ff03c = 0x0;

    // 0x1810b859e: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1810b85a3: mov dword ptr [rbp - 0x5c], edi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1810b85d4: cmp rax, 8
    *(bytes<0>*)<sym> = t476;

    // 0x1810b85d8: mov r9d, edi
    *(bytes<0>*)<sym> = t477;

    // 0x1810b85db: adc r9d, 0
    *(bytes<0>*)<sym> = t478;

    // 0x1810b85f7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5e1b32f3599045f6;

    // 0x1810b8618: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4473607a5bf16093;

    // 0x1810b861b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1810b862c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4473607a5bf16094;

    // 0x1810b8662: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4501;

    // 0x1810b867d: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t479;

    // 0x1810b8681: adc edi, 0
    *(bytes<0>*)<sym> = t480;

    // 0x1810b8701: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4717;

    // 0x1810b877c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4790;

    // 0x1810b878b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t481;
    *(uint8_t*)0x7fff001fed4e = t482;
    *(uint8_t*)0x7fff001fed4d = t483;
    *(uint8_t*)0x7fff001fed4c = t484;
    *(uint8_t*)0x7fff001fed4b = t485;
    *(uint8_t*)0x7fff001fed4a = t486;
    *(uint8_t*)0x7fff001fed49 = t487;
    *(uint64_t*)0x7fff001fed48 = v4862;

    // 0x1810b8804: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t488;
    *(uint8_t*)0x7fff001fed76 = t489;
    *(uint8_t*)0x7fff001fed75 = t490;
    *(uint8_t*)0x7fff001fed74 = t491;
    *(uint8_t*)0x7fff001fed73 = t492;
    *(uint8_t*)0x7fff001fed72 = t493;
    *(uint8_t*)0x7fff001fed71 = t494;
    *(uint64_t*)0x7fff001fed70 = v4995;

    // 0x1810b884a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t495;
    *(uint8_t*)0x7fff001fed7e = t496;
    *(uint8_t*)0x7fff001fed7d = t497;
    *(uint8_t*)0x7fff001fed7c = t498;
    *(uint8_t*)0x7fff001fed7b = t499;
    *(uint8_t*)0x7fff001fed7a = t500;
    *(uint8_t*)0x7fff001fed79 = t501;
    *(uint64_t*)0x7fff001fed78 = v5075;

    // 0x1810b8890: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t502;
    *(uint8_t*)0x7fff001fed86 = t503;
    *(uint8_t*)0x7fff001fed85 = t504;
    *(uint8_t*)0x7fff001fed84 = t505;
    *(uint8_t*)0x7fff001fed83 = t506;
    *(uint8_t*)0x7fff001fed82 = t507;
    *(uint8_t*)0x7fff001fed81 = t508;
    *(uint64_t*)0x7fff001fed80 = v5155;

    // 0x1810b88b2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5193;

    // 0x1810b88e1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5245;

    // 0x1810b8914: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t509;
    *(uint8_t*)0x7fff001fed56 = t510;
    *(uint8_t*)0x7fff001fed55 = t511;
    *(uint8_t*)0x7fff001fed54 = t512;
    *(uint8_t*)0x7fff001fed53 = t513;
    *(uint8_t*)0x7fff001fed52 = t514;
    *(uint8_t*)0x7fff001fed51 = t515;
    *(uint64_t*)0x7fff001fed50 = v5316;

    // 0x1810b8a3b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5656;

    // 0x1810b8a75: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5729;

    // 0x1810b8b60: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6011;

    // 0x1810b8bad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xda0e3b66bbae96e8;

    // 0x1810b8c16: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6163;

    // 0x1810b8c24: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t516;
    *(uint8_t*)0x7fff001fed6e = t517;
    *(uint8_t*)0x7fff001fed6d = t518;
    *(uint8_t*)0x7fff001fed6c = t519;
    *(uint8_t*)0x7fff001fed6b = t520;
    *(uint8_t*)0x7fff001fed6a = t521;
    *(uint8_t*)0x7fff001fed69 = t522;
    *(uint64_t*)0x7fff001fed68 = v6271;

    // 0x1810b8c59: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x39;
    *(uint8_t*)0x7fff001fee16 = 0xda;
    *(uint8_t*)0x7fff001fee15 = 0xbc;
    *(uint8_t*)0x7fff001fee14 = 0x13;
    *(uint8_t*)0x7fff001fee13 = 0x3a;
    *(uint8_t*)0x7fff001fee12 = 0xab;
    *(uint8_t*)0x7fff001fee11 = 0x8f;
    *(uint64_t*)0x7fff001fee10 = v6336;

    // 0x1810b8c7a: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t516;
    *(uint8_t*)0x7fff001fee46 = t517;
    *(uint8_t*)0x7fff001fee45 = t518;
    *(uint8_t*)0x7fff001fee44 = t519;
    *(uint8_t*)0x7fff001fee43 = t520;
    *(uint8_t*)0x7fff001fee42 = t521;
    *(uint8_t*)0x7fff001fee41 = t522;
    *(uint64_t*)0x7fff001fee40 = v6271;

    // 0x1810b8c7e: movzx r15d, bl
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x1810b8c92: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v6418;

    // 0x1810b8ce1: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t532;
    *(uint8_t*)0x7fff001fee7e = t533;
    *(uint8_t*)0x7fff001fee7d = t534;
    *(uint8_t*)0x7fff001fee7c = t535;
    *(uint8_t*)0x7fff001fee7b = t536;
    *(uint8_t*)0x7fff001fee7a = t537;
    *(uint8_t*)0x7fff001fee79 = t538;
    *(uint64_t*)0x7fff001fee78 = v6505;

    // 0x1810b8cf7: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6538;

    // 0x1810b8d62: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6410;

    // 0x1810b8d6d: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t539;
    *(uint8_t*)0x7fff001feec6 = t540;
    *(uint8_t*)0x7fff001feec5 = t541;
    *(uint8_t*)0x7fff001feec4 = t542;
    *(uint8_t*)0x7fff001feec3 = t543;
    *(uint8_t*)0x7fff001feec2 = t544;
    *(uint8_t*)0x7fff001feec1 = t545;
    *(uint64_t*)0x7fff001feec0 = v6684;

    // 0x1810b8da4: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6737;

    // 0x1810b8df1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6754;

    // 0x1810b8e13: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t546;
    *(uint8_t*)0x7fff001feee6 = t547;
    *(uint8_t*)0x7fff001feee5 = t548;
    *(uint8_t*)0x7fff001feee4 = t549;
    *(uint8_t*)0x7fff001feee3 = t550;
    *(uint8_t*)0x7fff001feee2 = t551;
    *(uint8_t*)0x7fff001feee1 = t552;
    *(uint64_t*)0x7fff001feee0 = v6862;

    // 0x1810b8e41: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t553;
    *(uint8_t*)0x7fff001feefe = t554;
    *(uint8_t*)0x7fff001feefd = t555;
    *(uint8_t*)0x7fff001feefc = t556;
    *(uint8_t*)0x7fff001feefb = t557;
    *(uint8_t*)0x7fff001feefa = t558;
    *(uint8_t*)0x7fff001feef9 = t559;
    *(uint64_t*)0x7fff001feef8 = v6899;

    // 0x1810b8e6c: mov qword ptr [r12 + 0xc0], r8
    *(uint8_t*)0x7fff001fef07 = t560;
    *(uint8_t*)0x7fff001fef06 = t561;
    *(uint8_t*)0x7fff001fef05 = t562;
    *(uint8_t*)0x7fff001fef04 = t563;
    *(uint8_t*)0x7fff001fef03 = t564;
    *(uint8_t*)0x7fff001fef02 = t565;
    *(uint8_t*)0x7fff001fef01 = t566;
    *(uint64_t*)0x7fff001fef00 = v6930;

    // 0x1810b8e85: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t567;
    *(uint8_t*)0x7fff001fef0e = t568;
    *(uint8_t*)0x7fff001fef0d = t569;
    *(uint8_t*)0x7fff001fef0c = t570;
    *(uint8_t*)0x7fff001fef0b = t571;
    *(uint8_t*)0x7fff001fef0a = t572;
    *(uint8_t*)0x7fff001fef09 = t573;
    *(uint64_t*)0x7fff001fef08 = v6959;

    // 0x1810b8f0d: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t574;
    *(uint8_t*)0x7fff001fef36 = t575;
    *(uint8_t*)0x7fff001fef35 = t576;
    *(uint8_t*)0x7fff001fef34 = t577;
    *(uint8_t*)0x7fff001fef33 = t578;
    *(uint8_t*)0x7fff001fef32 = t579;
    *(uint8_t*)0x7fff001fef31 = t580;
    *(uint64_t*)0x7fff001fef30 = v7130;

    // 0x1810b8f35: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t581;
    *(uint8_t*)0x7fff001fef3e = t582;
    *(uint8_t*)0x7fff001fef3d = t583;
    *(uint8_t*)0x7fff001fef3c = t584;
    *(uint8_t*)0x7fff001fef3b = t585;
    *(uint8_t*)0x7fff001fef3a = t586;
    *(uint8_t*)0x7fff001fef39 = t587;
    *(uint64_t*)0x7fff001fef38 = v7165;

    // 0x1810b8f91: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t588;
    *(uint8_t*)0x7fff001fef66 = t589;
    *(uint8_t*)0x7fff001fef65 = t590;
    *(uint8_t*)0x7fff001fef64 = t591;
    *(uint8_t*)0x7fff001fef63 = t592;
    *(uint8_t*)0x7fff001fef62 = t593;
    *(uint8_t*)0x7fff001fef61 = t594;
    *(uint64_t*)0x7fff001fef60 = v7250;

    // 0x1810b8fb7: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t595;
    *(uint8_t*)0x7fff001fef7e = t596;
    *(uint8_t*)0x7fff001fef7d = t597;
    *(uint8_t*)0x7fff001fef7c = t598;
    *(uint8_t*)0x7fff001fef7b = t599;
    *(uint8_t*)0x7fff001fef7a = t600;
    *(uint8_t*)0x7fff001fef79 = t601;
    *(uint64_t*)0x7fff001fef78 = v7306;

    // 0x1810b8fed: cmp dword ptr [rbp - 0x138], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b8ffd: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b908e: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v7599;

    // 0x1810b90fe: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7716;

    // 0x1810b9110: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7735;

    // 0x1810b9122: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7748;

    // 0x1810b9131: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t602;
    *(uint8_t*)0x7fff001feff6 = t603;
    *(uint8_t*)0x7fff001feff5 = t604;
    *(uint8_t*)0x7fff001feff4 = t605;
    *(uint8_t*)0x7fff001feff3 = t606;
    *(uint8_t*)0x7fff001feff2 = t607;
    *(uint8_t*)0x7fff001feff1 = t608;
    *(uint64_t*)0x7fff001feff0 = v7761;

    // 0x1803924ce: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1803924d3;

    // 0x1803924db: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1803924e0;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t609;
    *(uint8_t*)0x7fff001feff6 = t610;
    *(uint8_t*)0x7fff001feff5 = t611;
    *(uint8_t*)0x7fff001feff4 = t612;
    *(uint8_t*)0x7fff001feff3 = t613;
    *(uint8_t*)0x7fff001feff2 = t614;
    *(uint8_t*)0x7fff001feff1 = t615;
    *(uint64_t*)0x7fff001feff0 = v7954;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t616;
    *(uint8_t*)0x7fff001fefee = t617;
    *(uint8_t*)0x7fff001fefed = t618;
    *(uint8_t*)0x7fff001fefec = t619;
    *(uint8_t*)0x7fff001fefeb = t620;
    *(uint8_t*)0x7fff001fefea = t621;
    *(uint8_t*)0x7fff001fefe9 = t622;
    *(uint64_t*)0x7fff001fefe8 = v7958;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t623;
    *(uint8_t*)0x7fff001fefe6 = t624;
    *(uint8_t*)0x7fff001fefe5 = t625;
    *(uint8_t*)0x7fff001fefe4 = t626;
    *(uint8_t*)0x7fff001fefe3 = t627;
    *(uint8_t*)0x7fff001fefe2 = t628;
    *(uint8_t*)0x7fff001fefe1 = t629;
    *(uint64_t*)0x7fff001fefe0 = v7978;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t630;
    *(uint8_t*)0x7fff001fefde = t631;
    *(uint8_t*)0x7fff001fefdd = t632;
    *(uint8_t*)0x7fff001fefdc = t633;
    *(uint8_t*)0x7fff001fefdb = t634;
    *(uint8_t*)0x7fff001fefda = t635;
    *(uint8_t*)0x7fff001fefd9 = t636;
    *(uint64_t*)0x7fff001fefd8 = v7968;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t637;
    *(uint8_t*)0x7fff001fefd6 = t638;
    *(uint8_t*)0x7fff001fefd5 = t639;
    *(uint8_t*)0x7fff001fefd4 = t640;
    *(uint8_t*)0x7fff001fefd3 = t641;
    *(uint8_t*)0x7fff001fefd2 = t642;
    *(uint8_t*)0x7fff001fefd1 = t643;
    *(uint64_t*)0x7fff001fefd0 = v7974;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t644;
    *(uint8_t*)0x7fff001fefce = t645;
    *(uint8_t*)0x7fff001fefcd = t646;
    *(uint8_t*)0x7fff001fefcc = t647;
    *(uint8_t*)0x7fff001fefcb = t648;
    *(uint8_t*)0x7fff001fefca = t649;
    *(uint8_t*)0x7fff001fefc9 = t650;
    *(uint64_t*)0x7fff001fefc8 = v7932;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t651;
    *(uint8_t*)0x7fff001fefc6 = t652;
    *(uint8_t*)0x7fff001fefc5 = t653;
    *(uint8_t*)0x7fff001fefc4 = t654;
    *(uint8_t*)0x7fff001fefc3 = t655;
    *(uint8_t*)0x7fff001fefc2 = t656;
    *(uint8_t*)0x7fff001fefc1 = t657;
    *(uint64_t*)0x7fff001fefc0 = v7988;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t658;
    *(uint8_t*)0x7fff001fefbe = t659;
    *(uint8_t*)0x7fff001fefbd = t660;
    *(uint8_t*)0x7fff001fefbc = t661;
    *(uint8_t*)0x7fff001fefbb = t662;
    *(uint8_t*)0x7fff001fefba = t663;
    *(uint8_t*)0x7fff001fefb9 = t664;
    *(uint64_t*)0x7fff001fefb8 = v7966;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8120;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8120;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t665;
    *(uint8_t*)0x7fff001fefb6 = t666;
    *(uint8_t*)0x7fff001fefb5 = t667;
    *(uint8_t*)0x7fff001fefb4 = t668;
    *(uint8_t*)0x7fff001fefb3 = t669;
    *(uint8_t*)0x7fff001fefb2 = t670;
    *(uint8_t*)0x7fff001fefb1 = t671;
    *(uint64_t*)0x7fff001fefb0 = v8114;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8219;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t672;
    *(uint8_t*)0x7fff001fef86 = t673;
    *(uint8_t*)0x7fff001fef85 = t674;
    *(uint8_t*)0x7fff001fef84 = t675;
    *(uint8_t*)0x7fff001fef83 = t676;
    *(uint8_t*)0x7fff001fef82 = t677;
    *(uint8_t*)0x7fff001fef81 = t678;
    *(uint64_t*)0x7fff001fef80 = v8116;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t679;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8238;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t680;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t681;
    *(uint8_t*)0x7fff001fefa6 = t682;
    *(uint8_t*)0x7fff001fefa5 = t683;
    *(uint8_t*)0x7fff001fefa4 = t684;
    *(uint8_t*)0x7fff001fefa3 = t685;
    *(uint8_t*)0x7fff001fefa2 = t686;
    *(uint8_t*)0x7fff001fefa1 = t687;
    *(uint64_t*)0x7fff001fefa0 = v7960;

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
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;
```
