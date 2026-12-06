# Devirtualized pseudocode — chain bdll_180394d13

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180394d13` |
| seed | `0x699d4de4057b67f1` |
| insns_emulated | `10000` |
| expected_insns | `1059` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x455e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1001 |
| raw mem_writes | 18961 |
| stmts after lifting | 19962 |
| constant-only writes before fold | 18856 |
| constant-only writes after fold  | 18856 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 18313 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4560
```

## CSE common sub-expressions

```
    t1 = (v2835 - v2831)
    t2 = (v2860 ^ v2858)
    t3 = (v2862 * v2858)
    t4 = (v2873 >> 0x3c)
    t5 = (v2882 >> 0x20)
    t6 = (v2884 >> (zext<64>(extract<7:0>(v2875)) & 0x3f))
    t7 = (v2891 ^ v2869)
    t8 = (v2915 * v2858)
    t9 = (v2928 ^ v2926)
   t10 = (v2932 * v2926)
   t11 = (v2943 >> 0x3c)
   t12 = (v2952 >> 0x20)
   t13 = (v2954 >> (zext<64>(extract<7:0>(v2945)) & 0x3f))
   t14 = (v2961 ^ v2939)
   t15 = (v2968 * v2926)
   t16 = (v2975 ^ v2922)
   t17 = (v2986 ^ v2979)
   t18 = (v2997 ^ v2995)
   t19 = (v3010 * v2995)
   t20 = (v3021 >> 0x3c)
   t21 = (v3030 >> 0x20)
   t22 = (v3032 >> (zext<64>(extract<7:0>(v3023)) & 0x3f))
   t23 = (v3039 ^ v3017)
   t24 = (v3046 * v2995)
   t25 = (v3053 ^ v2922)
   t26 = (v3064 ^ v3057)
   t27 = (v3066 | v2988)
   t28 = concat(0x0, ((v3085 == 1) ? 0x1 : 0x0))
   t29 = (v3091 ^ v3089)
   t30 = (v3093 * v3089)
   t31 = (v3104 >> 0x3c)
   t32 = (v3113 >> 0x20)
   t33 = (v3115 >> (zext<64>(extract<7:0>(v3106)) & 0x3f))
   t34 = (v3122 ^ v3100)
   t35 = (v3129 * v3089)
   t36 = (v3136 ^ v2922)
   t37 = concat(0x0, ((v3155 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3174)
   t39 = (v3195 + v2057)
   t40 = (v3221 * v3175)
   t41 = (v3223 + v2234)
   t42 = (v3978 >> 0x39)
   t43 = (v4006 ^ v4004)
   t44 = (v4010 * v4004)
   t45 = (v4021 >> 0x3c)
   t46 = (v4030 >> 0x20)
   t47 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t48 = (v4039 ^ v4017)
   t49 = (v4054 * v4004)
   t50 = (v4061 ^ v2922)
   t51 = (v4085 ^ v4083)
   t52 = (v4087 * v4083)
   t53 = (v4098 >> 0x3c)
   t54 = (v4107 >> 0x20)
   t55 = (v4109 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t56 = (v4125 ^ v4123)
   t57 = (v4127 * v4123)
   t58 = (v4138 >> 0x3c)
   t59 = (v4147 >> 0x20)
   t60 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t61 = (v4116 ^ v4094)
   t62 = (v4163 * v4083)
   t63 = (v4156 ^ v4134)
   t64 = (v4174 * v4123)
   t65 = (v4170 ^ v4181)
   t66 = (v4192 ^ v4185)
   t67 = (v4203 ^ v4201)
   t68 = (v4205 * v4201)
   t69 = (v4216 >> 0x3c)
   t70 = (v4225 >> 0x20)
   t71 = (v4227 >> (zext<64>(extract<7:0>(v4218)) & 0x3f))
   t72 = (v4234 ^ v4212)
   t73 = (v4241 * v4201)
   t74 = (v4248 ^ v4181)
   t75 = (v4259 ^ v4252)
   t76 = (v4270 ^ v4268)
   t77 = (v4272 * v4268)
   t78 = (v4283 >> 0x3c)
   t79 = (v4292 >> 0x20)
   t80 = (v4294 >> (zext<64>(extract<7:0>(v4285)) & 0x3f))
   t81 = (v4261 | v4194)
   t82 = (v4301 ^ v4279)
   t83 = (v4315 * v4268)
   t84 = (v4322 ^ v4181)
   t85 = (v4333 ^ v4326)
   t86 = (v4383 + v4065)
   t87 = (v4385 * v3175)
   t88 = (v4423 - v4393)
   t89 = (v4335 | v4308)
   t90 = concat(0x0, ((v4449 == 1) ? 0x1 : 0x0))
   t91 = (v4457 ^ v4455)
   t92 = (v4459 * v4455)
   t93 = (v4470 >> 0x3c)
   t94 = (v4479 >> 0x20)
   t95 = (v4481 >> (zext<64>(extract<7:0>(v4472)) & 0x3f))
   t96 = (v4488 ^ v4466)
   t97 = (v4513 * v4455)
   t98 = (v4520 ^ v4181)
   t99 = (v4550 - v4542)
  t100 = (v4560 + v4552)
  t101 = (v4421 - v4593)
  t102 = (v5005 - v4593)
  t103 = (v5065 + v5015)
  t104 = (v5439 - v4593)
  t105 = (v5478 + v5470)
  t106 = (v4593 + v3157)
  t107 = (v5520 + v5512)
  t108 = (v5564 - v5557)
  t109 = (v5574 + v5566)
  t110 = (v5657 * v5576)
  t111 = (v5668 - v5557)
  t112 = (v5670 - v5664)
  t113 = (v5688 + v5686)
  t114 = (v5664 + v5557)
  t115 = (v5706 + v5698)
  t116 = (v5769 >> 0x3d)
  t117 = (v5778 - v5771)
  t118 = (v5780 * v5593)
  t119 = (v5788 + v5771)
  t120 = (v5900 - v5898)
  t121 = (v5933 ^ v5935)
  t122 = (v5937 - v5800)
  t123 = (v5996 ^ v5935)
  t124 = (v5998 - v5800)
  t125 = (v5879 ^ v5935)
  t126 = (v6046 - v5800)
  t127 = zext<?>(v6115)
  t128 = zext<?>(v6126)
  t129 = zext<?>(v6129)
  t130 = zext<?>(v6144)
  t131 = zext<?>(v6147)
  t132 = zext<?>(v6156)
  t133 = zext<?>(v6164)
  t134 = (v6181 >> 0x16)
  t135 = concat(0x0, ((v6202 == 0) ? 0x1 : 0x0))
  t136 = concat(0x0, (((~(v6215) & ~(v6219)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6223)
  t138 = zext<?>(v6228)
  t139 = zext<?>(v6237)
  t140 = (v6238 << 0x16)
  t141 = (v6165 | v6248)
  t142 = zext<?>(v6262)
  t143 = zext<?>(v6273)
  t144 = zext<?>(v6281)
  t145 = (v5898 >> 0x2c)
  t146 = zext<?>(v6303)
  t147 = concat(0x0, ((v6324 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6328)
  t149 = concat(0x0, (((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v6353)
  t151 = concat(0x0, ((v6380 == 0) ? 0x1 : 0x0))
  t152 = concat(0x0, ((v6380 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6386)
  t154 = zext<?>(v6394)
  t155 = zext<?>(v6402)
  t156 = zext<?>(v6411)
  t157 = zext<?>(v6420)
  t158 = (v6421 << 0x2c)
  t159 = (v6255 & v6436)
  t160 = (v6438 | v6429)
  t161 = (v6452 - v5800)
  t162 = (v6511 & v2831)
  t163 = (v6526 - v6519)
  t164 = (v6536 * v3175)
  t165 = (v6519 + v6540)
  t166 = (v6552 - v6544)
  t167 = (v6538 - v6566)
  t168 = zext<?>(v6582)
  t169 = zext<?>(v6592)
  t170 = zext<?>(v6600)
  t171 = zext<?>(v6609)
  t172 = zext<?>(v6612)
  t173 = (v6620 << 0x16)
  t174 = zext<?>(v6631)
  t175 = zext<?>(v6634)
  t176 = (v6635 | v6622)
  t177 = zext<?>(v6649)
  t178 = zext<?>(v6654)
  t179 = -(v6544)
  t180 = zext<?>(v6724)
  t181 = concat(0x0, (((~(v6742) & ~(v6746)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6758)
  t183 = (v6642 & v6784)
  t184 = (v6786 - v6544)
  t185 = (v6759 << 0x2c)
  t186 = (v6793 + v6801)
  t187 = (v6867 ^ v6875)
  t188 = (v6877 - v6884)
  t189 = (v6454 - v6906)
  t190 = (v6939 - v6941)
  t191 = (v6941 + v6967)
  t192 = (v6979 - v6971)
  t193 = (v6943 - v6993)
  t194 = (v7009 - v6971)
  t195 = (v7310 * v3175)
  t196 = -(v7385)
  t197 = (v7532 & 0xffffffffffffff00)
  t198 = (v7534 - v7316)
  t199 = (v7541 + v7530)
  t200 = (v7559 - v7316)
  t201 = (v7590 + v7580)
  t202 = (v7302 - v7600)
  t203 = (v7616 - v7316)
  t204 = (v7892 - v7890)
  t205 = (v7902 + v7894)
  t206 = (v7918 - v7890)
  t207 = (v7938 + v7936)
  t208 = (v7890 + v3157)
  t209 = (v7970 + v7962)
  t210 = (v7999 * v7727)
  t211 = (v8001 + v8005)
  t212 = (v8013 + v8021)
  t213 = (v8029 + v8005)
  t214 = (v8021 + v8043)
  t215 = (v8005 + v8063)
  t216 = (v8091 + v8083)
  t217 = (v8145 + v5536)
  t218 = (v8161 + v8153)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2247)
  t276 = extract<55:48>(v2247)
  t277 = extract<47:40>(v2247)
  t278 = extract<39:32>(v2247)
  t279 = extract<31:24>(v2247)
  t280 = extract<23:16>(v2247)
  t281 = extract<15:8>(v2247)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2831)
  t304 = extract<55:48>(v2831)
  t305 = extract<47:40>(v2831)
  t306 = extract<39:32>(v2831)
  t307 = extract<31:24>(v2831)
  t308 = extract<23:16>(v2831)
  t309 = extract<15:8>(v2831)
  t310 = extract<63:56>(v2930)
  t311 = extract<55:48>(v2930)
  t312 = extract<47:40>(v2930)
  t313 = extract<39:32>(v2930)
  t314 = extract<31:24>(v2930)
  t315 = extract<23:16>(v2930)
  t316 = extract<15:8>(v2930)
  t317 = (v3140 - v3147)
  t318 = (extract<31:0>(v3172) & extract<31:0>(v3087))
  t319 = extract<63:56>(v3175)
  t320 = extract<55:48>(v3175)
  t321 = extract<47:40>(v3175)
  t322 = extract<39:32>(v3175)
  t323 = extract<31:24>(v3174)
  t324 = extract<23:16>(v3174)
  t325 = extract<15:8>(v3174)
  t326 = extract<63:56>(v3202)
  t327 = extract<55:48>(v3202)
  t328 = extract<47:40>(v3202)
  t329 = extract<39:32>(v3202)
  t330 = extract<31:24>(v3202)
  t331 = extract<23:16>(v3202)
  t332 = extract<15:8>(v3202)
  t333 = extract<63:56>(v3227)
  t334 = extract<55:48>(v3227)
  t335 = extract<47:40>(v3227)
  t336 = extract<39:32>(v3227)
  t337 = extract<31:24>(v3227)
  t338 = extract<23:16>(v3227)
  t339 = extract<15:8>(v3227)
  t340 = extract<63:56>(v3246)
  t341 = extract<55:48>(v3246)
  t342 = extract<47:40>(v3246)
  t343 = extract<39:32>(v3246)
  t344 = extract<31:24>(v3246)
  t345 = extract<23:16>(v3246)
  t346 = extract<15:8>(v3246)
  t347 = extract<63:56>(v3259)
  t348 = extract<55:48>(v3259)
  t349 = extract<47:40>(v3259)
  t350 = extract<39:32>(v3259)
  t351 = extract<31:24>(v3259)
  t352 = extract<23:16>(v3259)
  t353 = extract<15:8>(v3259)
  t354 = extract<63:56>(v3272)
  t355 = extract<55:48>(v3272)
  t356 = extract<47:40>(v3272)
  t357 = extract<39:32>(v3272)
  t358 = extract<31:24>(v3272)
  t359 = extract<23:16>(v3272)
  t360 = extract<15:8>(v3272)
  t361 = extract<63:56>(v3285)
  t362 = extract<55:48>(v3285)
  t363 = extract<47:40>(v3285)
  t364 = extract<39:32>(v3285)
  t365 = extract<31:24>(v3285)
  t366 = extract<23:16>(v3285)
  t367 = extract<15:8>(v3285)
  t368 = extract<63:56>(v3298)
  t369 = extract<55:48>(v3298)
  t370 = extract<47:40>(v3298)
  t371 = extract<39:32>(v3298)
  t372 = extract<31:24>(v3298)
  t373 = extract<23:16>(v3298)
  t374 = extract<15:8>(v3298)
  t375 = extract<63:56>(v3313)
  t376 = extract<55:48>(v3313)
  t377 = extract<47:40>(v3313)
  t378 = extract<39:32>(v3313)
  t379 = extract<31:24>(v3313)
  t380 = extract<23:16>(v3313)
  t381 = extract<15:8>(v3313)
  t382 = extract<63:56>(v3339)
  t383 = extract<55:48>(v3339)
  t384 = extract<47:40>(v3339)
  t385 = extract<39:32>(v3339)
  t386 = extract<31:24>(v3339)
  t387 = extract<23:16>(v3339)
  t388 = extract<15:8>(v3339)
  t389 = extract<63:56>(v3352)
  t390 = extract<55:48>(v3352)
  t391 = extract<47:40>(v3352)
  t392 = extract<39:32>(v3352)
  t393 = extract<31:24>(v3352)
  t394 = extract<23:16>(v3352)
  t395 = extract<15:8>(v3352)
  t396 = extract<63:56>(v3980)
  t397 = extract<55:48>(v3980)
  t398 = extract<47:40>(v3980)
  t399 = extract<39:32>(v3980)
  t400 = extract<31:24>(v3980)
  t401 = extract<23:16>(v3980)
  t402 = extract<15:8>(v3980)
  t403 = extract<63:56>(v4065)
  t404 = extract<55:48>(v4065)
  t405 = extract<47:40>(v4065)
  t406 = extract<39:32>(v4065)
  t407 = extract<31:24>(v4065)
  t408 = extract<23:16>(v4065)
  t409 = extract<15:8>(v4065)
  t410 = extract<63:56>(v4524)
  t411 = extract<55:48>(v4524)
  t412 = extract<47:40>(v4524)
  t413 = extract<39:32>(v4524)
  t414 = extract<31:24>(v4524)
  t415 = extract<23:16>(v4524)
  t416 = extract<15:8>(v4524)
  t417 = extract<63:56>(v5353)
  t418 = extract<55:48>(v5353)
  t419 = extract<47:40>(v5353)
  t420 = extract<39:32>(v5353)
  t421 = extract<31:24>(v5353)
  t422 = extract<23:16>(v5353)
  t423 = extract<15:8>(v5353)
  t424 = extract<63:56>(v5536)
  t425 = extract<55:48>(v5536)
  t426 = extract<47:40>(v5536)
  t427 = extract<39:32>(v5536)
  t428 = extract<31:24>(v5536)
  t429 = extract<23:16>(v5536)
  t430 = extract<15:8>(v5536)
  t431 = extract<63:56>(v5731)
  t432 = extract<55:48>(v5731)
  t433 = extract<47:40>(v5731)
  t434 = extract<39:32>(v5731)
  t435 = extract<31:24>(v5731)
  t436 = extract<23:16>(v5731)
  t437 = extract<15:8>(v5731)
  t438 = extract<63:56>(v5914)
  t439 = extract<55:48>(v5914)
  t440 = extract<47:40>(v5914)
  t441 = extract<39:32>(v5914)
  t442 = extract<31:24>(v5914)
  t443 = extract<23:16>(v5914)
  t444 = extract<15:8>(v5914)
  t445 = extract<63:56>(v5937)
  t446 = extract<55:48>(v5937)
  t447 = extract<47:40>(v5937)
  t448 = extract<39:32>(v5937)
  t449 = extract<31:24>(v5937)
  t450 = extract<23:16>(v5937)
  t451 = extract<15:8>(v5937)
  t452 = extract<63:56>(v5800)
  t453 = extract<55:48>(v5800)
  t454 = extract<47:40>(v5800)
  t455 = extract<39:32>(v5800)
  t456 = extract<31:24>(v5800)
  t457 = extract<23:16>(v5800)
  t458 = extract<15:8>(v5800)
  t459 = extract<63:56>(v5998)
  t460 = extract<55:48>(v5998)
  t461 = extract<47:40>(v5998)
  t462 = extract<39:32>(v5998)
  t463 = extract<31:24>(v5998)
  t464 = extract<23:16>(v5998)
  t465 = extract<15:8>(v5998)
  t466 = extract<63:56>(v6046)
  t467 = extract<55:48>(v6046)
  t468 = extract<47:40>(v6046)
  t469 = extract<39:32>(v6046)
  t470 = extract<31:24>(v6046)
  t471 = extract<23:16>(v6046)
  t472 = extract<15:8>(v6046)
  t473 = extract<63:56>(v6092)
  t474 = extract<55:48>(v6092)
  t475 = extract<47:40>(v6092)
  t476 = extract<39:32>(v6092)
  t477 = extract<31:24>(v6092)
  t478 = extract<23:16>(v6092)
  t479 = extract<15:8>(v6092)
  t480 = (0x400 - extract<31:0>(v5898))
  t481 = extract<31:0>(v5898)
  t482 = (v6126 & 0x3fffff)
  t483 = extract<31:24>(v6129)
  t484 = extract<23:16>(v6129)
  t485 = extract<15:8>(v6129)
  t486 = extract<7:0>(v6129)
  t487 = -(v6144)
  t488 = (v6147 & 0x3fffff)
  t489 = (v6115 & 0x3fffff)
  t490 = (v6156 - v6164)
  t491 = extract<31:0>((v6183 + v6204))
  t492 = (0x1800000 - v6223)
  t493 = (v6228 + extract<31:0>(v6221))
  t494 = -(v6223)
  t495 = (v6262 & 0x3fffff)
  t496 = (v6237 & 0x3fffff)
  t497 = (0x1800000 + extract<31:0>(v6221))
  t498 = (v6303 & 0x3fffff)
  t499 = (extract<31:0>(v6326) & extract<31:0>(v6221))
  t500 = (v6273 - v6281)
  t501 = (extract<31:0>(v6351) | v6328)
  t502 = (extract<31:0>(v6384) & extract<31:0>(v6204))
  t503 = (v6386 | extract<31:0>(v6382))
  t504 = (v6394 + extract<31:0>(v6296))
  t505 = (0x6 - v6402)
  t506 = (v6411 + v6353)
  t507 = (extract<31:0>(v6183) & 0x3ff)
  t508 = (v6582 | 0x1)
  t509 = -(v6592)
  t510 = extract<31:0>((v6583 + v6601))
  t511 = (v6609 + 0x1)
  t512 = extract<31:0>(v6629)
  t513 = (v6631 & 0x3fffff)
  t514 = extract<31:0>((0xffffffffffffffff + v6629))
  t515 = (v6649 & 0x3fffff)
  t516 = (v6654 - v6129)
  t517 = ((v6582 + 0x1) + zext<?>(v6716))
  t518 = (v6582 - v6724)
  t519 = (v6724 - v6612)
  t520 = (extract<31:0>(v6748) - zext<?>(v6752))
  t521 = extract<63:56>(v6767)
  t522 = extract<55:48>(v6767)
  t523 = extract<47:40>(v6767)
  t524 = extract<39:32>(v6767)
  t525 = extract<31:24>(v6767)
  t526 = extract<23:16>(v6767)
  t527 = extract<15:8>(v6767)
  t528 = extract<63:56>(v7085)
  t529 = extract<55:48>(v7085)
  t530 = extract<47:40>(v7085)
  t531 = extract<39:32>(v7085)
  t532 = extract<31:24>(v7085)
  t533 = extract<23:16>(v7085)
  t534 = extract<15:8>(v7085)
  t535 = extract<63:56>(v7423)
  t536 = extract<55:48>(v7423)
  t537 = extract<47:40>(v7423)
  t538 = extract<39:32>(v7423)
  t539 = extract<31:24>(v7423)
  t540 = extract<23:16>(v7423)
  t541 = extract<15:8>(v7423)
  t542 = extract<63:56>(v7436)
  t543 = extract<55:48>(v7436)
  t544 = extract<47:40>(v7436)
  t545 = extract<39:32>(v7436)
  t546 = extract<31:24>(v7436)
  t547 = extract<23:16>(v7436)
  t548 = extract<15:8>(v7436)
  t549 = extract<63:56>(v7449)
  t550 = extract<55:48>(v7449)
  t551 = extract<47:40>(v7449)
  t552 = extract<39:32>(v7449)
  t553 = extract<31:24>(v7449)
  t554 = extract<23:16>(v7449)
  t555 = extract<15:8>(v7449)
  t556 = extract<63:56>(v6492)
  t557 = extract<55:48>(v6492)
  t558 = extract<47:40>(v6492)
  t559 = extract<39:32>(v6492)
  t560 = extract<31:24>(v6492)
  t561 = extract<23:16>(v6492)
  t562 = extract<15:8>(v6492)
  t563 = extract<63:56>(v6846)
  t564 = extract<55:48>(v6846)
  t565 = extract<47:40>(v6846)
  t566 = extract<39:32>(v6846)
  t567 = extract<31:24>(v6846)
  t568 = extract<23:16>(v6846)
  t569 = extract<15:8>(v6846)
  t570 = extract<63:56>(v7399)
  t571 = extract<55:48>(v7399)
  t572 = extract<47:40>(v7399)
  t573 = extract<39:32>(v7399)
  t574 = extract<31:24>(v7399)
  t575 = extract<23:16>(v7399)
  t576 = extract<15:8>(v7399)
  t577 = extract<63:56>(v6898)
  t578 = extract<55:48>(v6898)
  t579 = extract<47:40>(v6898)
  t580 = extract<39:32>(v6898)
  t581 = extract<31:24>(v6898)
  t582 = extract<23:16>(v6898)
  t583 = extract<15:8>(v6898)
  t584 = extract<63:56>(v7517)
  t585 = extract<55:48>(v7517)
  t586 = extract<47:40>(v7517)
  t587 = extract<39:32>(v7517)
  t588 = extract<31:24>(v7517)
  t589 = extract<23:16>(v7517)
  t590 = extract<15:8>(v7517)
  t591 = extract<63:56>(v7694)
  t592 = extract<55:48>(v7694)
  t593 = extract<47:40>(v7694)
  t594 = extract<39:32>(v7694)
  t595 = extract<31:24>(v7694)
  t596 = extract<23:16>(v7694)
  t597 = extract<15:8>(v7694)
  t598 = extract<63:56>(v7980)
  t599 = extract<55:48>(v7980)
  t600 = extract<47:40>(v7980)
  t601 = extract<39:32>(v7980)
  t602 = extract<31:24>(v7980)
  t603 = extract<23:16>(v7980)
  t604 = extract<15:8>(v7980)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18152244c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e7f068: mov rbp, rsp
    rbp = v2770;

    // 0x180e7f072: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x180e7f077: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180e7f0a2: mov rsi, rdx
    rsi = v2827;

    // 0x180e7f0a5: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x180e7f0b4: mov rdx, rax
    rdx = v2833;

    // 0x180e7f0b7: mov r14, rax
    r14 = v2833;

    // 0x180e7f0ba: sub rdx, r11
    rdx = t1;

    // 0x180e7f0ce: mov rdi, r9
    rdi = v2792;

    // 0x180e7f0d1: xor rdi, rax
    rdi = t2;

    // 0x180e7f0d4: imul rdi, rax
    rdi = t3;

    // 0x180e7f0d8: mov rcx, rdi
    rcx = v2869;

    // 0x180e7f0db: shr rcx, 0x3c
    rcx = t4;

    // 0x180e7f0df: mov r8, rdi
    r8 = v2869;

    // 0x180e7f0e2: shr r8, 0x20
    r8 = t5;

    // 0x180e7f0e6: shr r8, cl
    r8 = t6;

    // 0x180e7f0ed: mov r15, rsi
    r15 = v2829;

    // 0x180e7f0f4: xor r8, rdi
    r8 = t7;

    // 0x180e7f0f7: imul r8, rax
    r8 = t8;

    // 0x180e7f105: mov rdi, r9
    rdi = v2792;

    // 0x180e7f108: mov rsi, r9
    rsi = v2792;

    // 0x180e7f10b: xor rdi, rax
    rdi = t9;

    // 0x180e7f10e: imul rdi, rax
    rdi = t10;

    // 0x180e7f112: mov rcx, rdi
    rcx = v2939;

    // 0x180e7f115: shr rcx, 0x3c
    rcx = t11;

    // 0x180e7f119: mov r9, rdi
    r9 = v2939;

    // 0x180e7f11c: shr r9, 0x20
    r9 = t12;

    // 0x180e7f120: shr r9, cl
    r9 = t13;

    // 0x180e7f123: xor r9, rdi
    r9 = t14;

    // 0x180e7f126: imul r9, rax
    r9 = t15;

    // 0x180e7f12a: xor r9, r8
    r9 = t16;

    // 0x180e7f137: xor rdi, r9
    rdi = t17;

    // 0x180e7f144: mov r9, rsi
    r9 = v2930;

    // 0x180e7f14b: xor r9, rax
    r9 = t18;

    // 0x180e7f14e: imul r9, rax
    r9 = t19;

    // 0x180e7f152: mov rcx, r9
    rcx = v3017;

    // 0x180e7f155: shr rcx, 0x3c
    rcx = t20;

    // 0x180e7f159: mov r10, r9
    r10 = v3017;

    // 0x180e7f15c: shr r10, 0x20
    r10 = t21;

    // 0x180e7f160: shr r10, cl
    r10 = t22;

    // 0x180e7f163: xor r10, r9
    r10 = t23;

    // 0x180e7f166: imul r10, rax
    r10 = t24;

    // 0x180e7f16a: xor r10, r8
    r10 = t25;

    // 0x180e7f177: xor rcx, r10
    rcx = t26;

    // 0x180e7f17c: or rcx, rdi
    rcx = t27;

    // 0x180e7f17f: sete al
    rax = t28;

    // 0x180e7f18c: mov r9, rsi
    r9 = v2930;

    // 0x180e7f18f: xor r9, rdi
    r9 = t29;

    // 0x180e7f192: imul r9, rdi
    r9 = t30;

    // 0x180e7f196: mov rcx, r9
    rcx = v3100;

    // 0x180e7f199: shr rcx, 0x3c
    rcx = t31;

    // 0x180e7f19d: mov r10, r9
    r10 = v3100;

    // 0x180e7f1a0: shr r10, 0x20
    r10 = t32;

    // 0x180e7f1a4: shr r10, cl
    r10 = t33;

    // 0x180e7f1a7: xor r10, r9
    r10 = t34;

    // 0x180e7f1aa: imul r10, rdi
    r10 = t35;

    // 0x180e7f1ae: xor r10, r8
    r10 = t36;

    // 0x180e7f1be: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180e7f1ce: sete cl
    rcx = t37;

    // 0x180e7f1d1: and ecx, eax
    rcx = t38;

    // 0x180e7f1e4: add rax, qword ptr [r12 + 0x178]
    rax = t39;

    // 0x180e7f1fa: imul rax, rcx
    rax = t40;

    // 0x180e7f1fe: add rax, qword ptr [r12 + 0x50]
    rax = t41;

    // 0x180e7f20a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e7f213: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180e7f21f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180e7f22e: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180e7f23d: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180e7f24c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180e7f254: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180e7f272: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180e7f27e: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180e7f28d: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180e7f2c1: or r9, rdi
    r9 = v3384;

    // 0x180e7f2c4: mov rax, r14
    rax = v2837;

    // 0x180e7f2f3: mov rdi, rbx
    rdi = v2794;

    // 0x180e7f300: sub rcx, rax
    rcx = v3502;

    // 0x180e7f344: mov r15, rax
    r15 = v3565;

    // 0x180e7f347: xor r15, r14
    r15 = v3567;

    // 0x180e7f34e: mov rcx, r15
    rcx = v3578;

    // 0x180e7f355: mov r10, r15
    r10 = v3578;

    // 0x180e7f373: mov r13, rax
    r13 = v3565;

    // 0x180e7f376: xor r13, r12
    r13 = v3625;

    // 0x180e7f37d: mov rcx, r13
    rcx = v3636;

    // 0x180e7f384: mov r15, r13
    r15 = v3636;

    // 0x180e7f38b: shr r15, cl
    r15 = v3651;

    // 0x180e7f3a6: mov r12, rax
    r12 = v3565;

    // 0x180e7f3b0: xor r12, r14
    r12 = v3687;

    // 0x180e7f3b7: mov rcx, r12
    rcx = v3709;

    // 0x180e7f3be: mov r13, r12
    r13 = v3709;

    // 0x180e7f405: or r15, rcx
    r15 = v3740;

    // 0x180e7f416: xor rax, r15
    rax = v3826;

    // 0x180e7f41d: mov rcx, rax
    rcx = v3835;

    // 0x180e7f424: mov r13, rax
    r13 = v3835;

    // 0x180e7f450: mov r14, rax
    r14 = v3896;

    // 0x180e7f461: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x180e7f478: mov r10, rdi
    r10 = v3557;

    // 0x180e7f47b: imul r10, r14
    r10 = v3945;

    // 0x180e7f48a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2930;

    // 0x180e7f48e: mov rsi, rdx
    rsi = v3976;

    // 0x180e7f491: shr rsi, cl
    rsi = t42;

    // 0x180e7f498: imul rax, r14
    rax = v3937;

    // 0x180e7f49c: mov rsi, rax
    rsi = v3998;

    // 0x180e7f4a9: mov r14, rdx
    r14 = v3976;

    // 0x180e7f4ac: mov r13, rdx
    r13 = v3976;

    // 0x180e7f4af: xor r14, rax
    r14 = t43;

    // 0x180e7f4b2: imul r14, rax
    r14 = t44;

    // 0x180e7f4b6: mov rcx, r14
    rcx = v4017;

    // 0x180e7f4b9: shr rcx, 0x3c
    rcx = t45;

    // 0x180e7f4bd: mov rdx, r14
    rdx = v4017;

    // 0x180e7f4c0: shr rdx, 0x20
    rdx = t46;

    // 0x180e7f4c4: shr rdx, cl
    rdx = t47;

    // 0x180e7f4ca: xor rdx, r14
    rdx = t48;

    // 0x180e7f4cd: imul rdx, rax
    rdx = t49;

    // 0x180e7f4d1: xor rdx, r8
    rdx = t50;

    // 0x180e7f4e5: mov r14, r13
    r14 = v4008;

    // 0x180e7f4e8: xor r14, r8
    r14 = t51;

    // 0x180e7f4eb: imul r14, r8
    r14 = t52;

    // 0x180e7f4ef: mov rcx, r14
    rcx = v4094;

    // 0x180e7f4f2: shr rcx, 0x3c
    rcx = t53;

    // 0x180e7f4f6: mov rbx, r14
    rbx = v4094;

    // 0x180e7f4f9: shr rbx, 0x20
    rbx = t54;

    // 0x180e7f4fd: shr rbx, cl
    rbx = t55;

    // 0x180e7f50a: mov r12, r13
    r12 = v4008;

    // 0x180e7f50d: xor r12, r15
    r12 = t56;

    // 0x180e7f510: imul r12, r15
    r12 = t57;

    // 0x180e7f514: mov rcx, r12
    rcx = v4134;

    // 0x180e7f517: shr rcx, 0x3c
    rcx = t58;

    // 0x180e7f51b: mov rax, r12
    rax = v4134;

    // 0x180e7f51e: shr rax, 0x20
    rax = t59;

    // 0x180e7f522: shr rax, cl
    rax = t60;

    // 0x180e7f525: xor rbx, r14
    rbx = t61;

    // 0x180e7f528: imul rbx, r8
    rbx = t62;

    // 0x180e7f52c: xor rax, r12
    rax = t63;

    // 0x180e7f52f: imul rax, r15
    rax = t64;

    // 0x180e7f533: xor rbx, rax
    rbx = t65;

    // 0x180e7f540: xor r8, rbx
    r8 = t66;

    // 0x180e7f54d: mov r14, r13
    r14 = v4008;

    // 0x180e7f550: xor r14, rbx
    r14 = t67;

    // 0x180e7f553: imul r14, rbx
    r14 = t68;

    // 0x180e7f557: mov rcx, r14
    rcx = v4212;

    // 0x180e7f55a: shr rcx, 0x3c
    rcx = t69;

    // 0x180e7f55e: mov r15, r14
    r15 = v4212;

    // 0x180e7f561: shr r15, 0x20
    r15 = t70;

    // 0x180e7f565: shr r15, cl
    r15 = t71;

    // 0x180e7f568: xor r15, r14
    r15 = t72;

    // 0x180e7f56b: imul r15, rbx
    r15 = t73;

    // 0x180e7f56f: xor r15, rax
    r15 = t74;

    // 0x180e7f57c: xor rbx, r15
    rbx = t75;

    // 0x180e7f589: mov r15, r13
    r15 = v4008;

    // 0x180e7f58c: xor r15, r14
    r15 = t76;

    // 0x180e7f58f: imul r15, r14
    r15 = t77;

    // 0x180e7f593: mov rcx, r15
    rcx = v4279;

    // 0x180e7f596: shr rcx, 0x3c
    rcx = t78;

    // 0x180e7f59a: mov r12, r15
    r12 = v4279;

    // 0x180e7f59d: shr r12, 0x20
    r12 = t79;

    // 0x180e7f5a1: shr r12, cl
    r12 = t80;

    // 0x180e7f5a4: or rbx, r8
    rbx = t81;

    // 0x180e7f5a7: xor r12, r15
    r12 = t82;

    // 0x180e7f5aa: imul r12, r14
    r12 = t83;

    // 0x180e7f5ae: xor r12, rax
    r12 = t84;

    // 0x180e7f5bb: xor rcx, r12
    rcx = t85;

    // 0x180e7f5df: add r15, rdx
    r15 = t86;

    // 0x180e7f5e2: imul r15, qword ptr [rbp - 0x30]
    r15 = t87;

    // 0x180e7f5e7: mov r10, qword ptr [rbp - 0x28]
    r10 = v2794;

    // 0x180e7f5ee: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2829;

    // 0x180e7f605: mov r14, r8
    r14 = v4421;

    // 0x180e7f608: sub r14, r15
    r14 = t88;

    // 0x180e7f611: or rcx, rbx
    rcx = t89;

    // 0x180e7f614: sete dl
    rdx = t90;

    // 0x180e7f617: mov rsi, rdx
    rsi = v4451;

    // 0x180e7f624: mov r12, r13
    r12 = v4008;

    // 0x180e7f627: xor r12, rbx
    r12 = t91;

    // 0x180e7f62a: imul r12, rbx
    r12 = t92;

    // 0x180e7f62e: mov rcx, r12
    rcx = v4466;

    // 0x180e7f631: shr rcx, 0x3c
    rcx = t93;

    // 0x180e7f635: mov rdx, r12
    rdx = v4466;

    // 0x180e7f638: shr rdx, 0x20
    rdx = t94;

    // 0x180e7f63c: shr rdx, cl
    rdx = t95;

    // 0x180e7f645: xor rdx, r12
    rdx = t96;

    // 0x180e7f648: imul rdx, rbx
    rdx = t97;

    // 0x180e7f64c: xor rdx, rax
    rdx = t98;

    // 0x180e7f656: add r14, r15
    r14 = v4393;

    // 0x180e7f659: mov rcx, rdx
    rcx = v4524;

    // 0x180e7f65c: sub rcx, r14
    rcx = t99;

    // 0x180e7f669: add rdi, rcx
    rdi = t100;

    // 0x180e7f682: add rdi, r14
    rdi = v4542;

    // 0x180e7f68f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3365;

    // 0x180e7f696: mov r12, rdx
    r12 = v4603;

    // 0x180e7f699: xor r12, r15
    r12 = v4601;

    // 0x180e7f6a0: mov rcx, r12
    rcx = v4614;

    // 0x180e7f6a7: mov rsi, r12
    rsi = v4614;

    // 0x180e7f6bb: mov r14, rdx
    r14 = v4603;

    // 0x180e7f6be: xor r14, r13
    r14 = v4643;

    // 0x180e7f6c5: mov rcx, r14
    rcx = v4654;

    // 0x180e7f6cc: mov rax, r14
    rax = v4654;

    // 0x180e7f6fe: mov r14, rdx
    r14 = v4603;

    // 0x180e7f701: xor r14, rsi
    r14 = v4721;

    // 0x180e7f708: mov rcx, r14
    rcx = v4732;

    // 0x180e7f70f: mov r12, r14
    r12 = v4732;

    // 0x180e7f740: sub r8, rdi
    r8 = t101;

    // 0x180e7f743: mov rsi, r8
    rsi = v4810;

    // 0x180e7f75b: mov r12, rdx
    r12 = v4603;

    // 0x180e7f75e: xor r12, r15
    r12 = v4833;

    // 0x180e7f765: mov rcx, r12
    rcx = v4844;

    // 0x180e7f76c: mov r13, r12
    r13 = v4844;

    // 0x180e7f793: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3438;

    // 0x180e7f797: lea rcx, [rcx + r9]
    rcx = v3421;

    // 0x180e7f79b: mov r9, qword ptr [rbp - 0x18]
    r9 = v3785;

    // 0x180e7f7b4: mov r11, rdx
    r11 = v4603;

    // 0x180e7f7b7: xor r11, r9
    r11 = v4927;

    // 0x180e7f7be: mov rcx, r11
    rcx = v4938;

    // 0x180e7f7c5: mov rdx, r11
    rdx = v4938;

    // 0x180e7f7d2: mov r13, r14
    r13 = v4967;

    // 0x180e7f7e6: mov r9, rdx
    r9 = v4987;

    // 0x180e7f7e9: sub r9, rdi
    r9 = t102;

    // 0x180e7f7ec: sub r9, rsi
    r9 = v5007;

    // 0x180e7f7f9: mov rdx, r15
    rdx = v4921;

    // 0x180e7f7fc: mov r14, r15
    r14 = v4921;

    // 0x180e7f7ff: xor r14, r11
    r14 = v5023;

    // 0x180e7f806: mov rcx, r14
    rcx = v5036;

    // 0x180e7f80d: mov rbx, r14
    rbx = v5036;

    // 0x180e7f821: add rax, r9
    rax = t103;

    // 0x180e7f835: mov r14, r15
    r14 = v4921;

    // 0x180e7f838: xor r14, r11
    r14 = v5086;

    // 0x180e7f83f: mov rcx, r14
    rcx = v5097;

    // 0x180e7f846: mov r9, r14
    r9 = v5097;

    // 0x180e7f875: xor r15, r14
    r15 = v5153;

    // 0x180e7f87c: mov rcx, r15
    rcx = v5173;

    // 0x180e7f883: mov rbx, r15
    rbx = v5173;

    // 0x180e7f8a1: mov r15, rdx
    r15 = v5025;

    // 0x180e7f8a4: xor r15, r14
    r15 = v5220;

    // 0x180e7f8ab: mov rcx, r15
    rcx = v5231;

    // 0x180e7f8b2: mov r12, r15
    r12 = v5231;

    // 0x180e7f8e7: mov r11, qword ptr [rbp - 0x58]
    r11 = v3470;

    // 0x180e7f8ee: mov r15, r10
    r15 = v4397;

    // 0x180e7f8f4: sub r8, rsi
    r8 = v4810;

    // 0x180e7f8f7: sub r8, rax
    r8 = v5320;

    // 0x180e7f901: mov rbx, rdx
    rbx = v5336;

    // 0x180e7f90e: mov r14, qword ptr [rbp - 0x78]
    r14 = v3980;

    // 0x180e7f912: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4353;

    // 0x180e7f928: mov r10, rcx
    r10 = v5379;

    // 0x180e7f935: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3565;

    // 0x180e7f93c: xor r9, rdx
    r9 = v5388;

    // 0x180e7f943: mov rcx, r9
    rcx = v5399;

    // 0x180e7f94a: mov r11, r9
    r11 = v5399;

    // 0x180e7f95f: sub r11, rdi
    r11 = t104;

    // 0x180e7f962: sub r11, rsi
    r11 = v5446;

    // 0x180e7f965: sub r11, rax
    r11 = v5454;

    // 0x180e7f968: sub r11, r8
    r11 = v5462;

    // 0x180e7f975: add rcx, r11
    rcx = t105;

    // 0x180e7f978: add rdi, qword ptr [rbp - 0xe0]
    rdi = t106;

    // 0x180e7f97f: add rdi, rsi
    rdi = v5488;

    // 0x180e7f982: add rdi, rax
    rdi = v5496;

    // 0x180e7f985: add rdi, r8
    rdi = v5504;

    // 0x180e7f992: add rax, rdi
    rax = t107;

    // 0x180e7f995: mov r11, r10
    r11 = v5386;

    // 0x180e7f99c: add rax, rcx
    rax = v5522;

    // 0x180e7f9b0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3246;

    // 0x180e7f9b4: sub rdx, rax
    rdx = t108;

    // 0x180e7f9c1: add rcx, rdx
    rcx = t109;

    // 0x180e7f9c4: mov r8, qword ptr [rbp - 0x20]
    r8 = v4495;

    // 0x180e7f9c8: or r8, qword ptr [rbp - 0xd0]
    r8 = v4403;

    // 0x180e7f9cf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3175;

    // 0x180e7f9d3: mov rdx, rsi
    rdx = v5593;

    // 0x180e7f9d6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4797;

    // 0x180e7f9dd: or rdx, rdi
    rdx = v5595;

    // 0x180e7f9e4: or rdx, rbx
    rdx = v5599;

    // 0x180e7f9e7: or rdx, r8
    rdx = v5617;

    // 0x180e7f9ea: mov r10, r8
    r10 = v5586;

    // 0x180e7f9f1: mov r8, r13
    r8 = v4974;

    // 0x180e7f9fb: or rdx, r13
    rdx = v5624;

    // 0x180e7f9fe: imul rdx, rcx
    rdx = t110;

    // 0x180e7fa02: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3202;

    // 0x180e7fa06: sub rcx, rax
    rcx = t111;

    // 0x180e7fa09: sub rcx, rdx
    rcx = t112;

    // 0x180e7fa0c: mov r9, rcx
    r9 = v5678;

    // 0x180e7fa19: add rcx, r9
    rcx = t113;

    // 0x180e7fa1c: add rdx, rax
    rdx = t114;

    // 0x180e7fa29: add rax, rdx
    rax = t115;

    // 0x180e7fa34: add rax, rcx
    rax = v5708;

    // 0x180e7fa3e: mov rdx, r15
    rdx = v5311;

    // 0x180e7fa49: mov rax, qword ptr [rbp - 0xc0]
    rax = v2831;

    // 0x180e7fa50: shr rax, cl
    rax = t116;

    // 0x180e7fa53: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3259;

    // 0x180e7fa5a: sub rcx, rax
    rcx = t117;

    // 0x180e7fa5d: imul rcx, rsi
    rcx = t118;

    // 0x180e7fa61: add rcx, rax
    rcx = t119;

    // 0x180e7fa64: mov r15, rcx
    r15 = v5792;

    // 0x180e7fa71: mov rcx, rdx
    rcx = v5750;

    // 0x180e7fa95: mov r9, rcx
    r9 = v5804;

    // 0x180e7faa5: mov rsi, rcx
    rsi = v5847;

    // 0x180e7faca: mov r9, qword ptr [rbp - 0x70]
    r9 = v2930;

    // 0x180e7face: mov rcx, r14
    rcx = v5353;

    // 0x180e7fad1: sub rcx, r9
    rcx = t120;

    // 0x180e7fad8: add rcx, r9
    rcx = v5898;

    // 0x180e7fadf: mov r13, rdx
    r13 = v5815;

    // 0x180e7fae2: mov rax, qword ptr [rbp - 0x50]
    rax = v3339;

    // 0x180e7fae6: xor r13, rax
    r13 = t121;

    // 0x180e7faf7: sub r13, r15
    r13 = t122;

    // 0x180e7fafe: or r8, rdi
    r8 = v5597;

    // 0x180e7fb05: mov r10, rsi
    r10 = v5855;

    // 0x180e7fb08: xor r10, rax
    r10 = t123;

    // 0x180e7fb12: sub r10, r15
    r10 = t124;

    // 0x180e7fb15: sub r10, r13
    r10 = v6016;

    // 0x180e7fb1c: lea rcx, [r15 + r13]
    rcx = v5800;

    // 0x180e7fb20: add rcx, r10
    rcx = v6036;

    // 0x180e7fb23: xor r12, rax
    r12 = t125;

    // 0x180e7fb2d: sub r12, r15
    r12 = t126;

    // 0x180e7fb30: sub r12, r13
    r12 = v6064;

    // 0x180e7fb33: sub r12, r10
    r12 = v6072;

    // 0x180e7fb3a: add rcx, r12
    rcx = v6038;

    // 0x180e7fb44: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3326;

    // 0x180e7fb4e: sub r8d, r9d
    r8 = t127;

    // 0x180e7fb56: mov eax, r9d
    rax = t128;

    // 0x180e7fb59: and eax, edx
    rax = t129;

    // 0x180e7fb61: mov eax, r9d
    rax = t130;

    // 0x180e7fb64: neg eax
    rax = t131;

    // 0x180e7fb66: and eax, edx
    rax = t132;

    // 0x180e7fb68: and r8d, edx
    r8 = t133;

    // 0x180e7fb6b: mov rsi, rcx
    rsi = v6111;

    // 0x180e7fb72: mov r14, r9
    r14 = v5898;

    // 0x180e7fb75: shr r14, 0x16
    r14 = t134;

    // 0x180e7fb7e: setne r11b
    r11 = t135;

    // 0x180e7fb87: seta dil
    rdi = t136;

    // 0x180e7fb8b: lea edx, [r14 + r11]
    rdx = t137;

    // 0x180e7fb91: sub eax, edx
    rax = t138;

    // 0x180e7fb93: add eax, edi
    rax = t139;

    // 0x180e7fb95: mov ebx, eax
    rbx = t139;

    // 0x180e7fb97: shl rax, 0x16
    rax = t140;

    // 0x180e7fb9b: or r8, rax
    r8 = t141;

    // 0x180e7fb9e: neg edx
    rdx = t142;

    // 0x180e7fba5: and edx, eax
    rdx = t143;

    // 0x180e7fba7: and ebx, eax
    rbx = t144;

    // 0x180e7fbad: shr r9, 0x2c
    r9 = t145;

    // 0x180e7fbb1: add esi, edi
    rsi = t146;

    // 0x180e7fbbb: sete al
    rax = t147;

    // 0x180e7fbbe: and eax, edi
    rax = t148;

    // 0x180e7fbc4: seta sil
    rsi = t149;

    // 0x180e7fbc8: or esi, eax
    rsi = t150;

    // 0x180e7fbd0: setne al
    rax = t151;

    // 0x180e7fbd3: sete dil
    rdi = t152;

    // 0x180e7fbd7: and edi, r11d
    rdi = t153;

    // 0x180e7fbda: or edi, eax
    rdi = t154;

    // 0x180e7fbdc: add edi, r9d
    rdi = t155;

    // 0x180e7fbdf: sub ecx, edi
    rcx = t156;

    // 0x180e7fbe1: add ecx, esi
    rcx = t157;

    // 0x180e7fbe3: shl rcx, 0x2c
    rcx = t158;

    // 0x180e7fbf1: and r8, rax
    r8 = t159;

    // 0x180e7fbf4: or r8, rcx
    r8 = t160;

    // 0x180e7fbf7: mov rdx, r8
    rdx = v6445;

    // 0x180e7fbfa: mov r15, r8
    r15 = v6445;

    // 0x180e7fbfd: sub rdx, qword ptr [rbp - 0x90]
    rdx = t161;

    // 0x180e7fc04: sub rdx, r13
    rdx = v6456;

    // 0x180e7fc07: sub rdx, r10
    rdx = v6464;

    // 0x180e7fc0a: sub rdx, r12
    rdx = v6472;

    // 0x180e7fc12: add rdx, qword ptr [rbp - 0xe8]
    rdx = v6092;

    // 0x180e7fc34: and rcx, qword ptr [rbp - 0xc0]
    rcx = t162;

    // 0x180e7fc3b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3272;

    // 0x180e7fc42: sub rsi, rcx
    rsi = t163;

    // 0x180e7fc45: mov rax, rsi
    rax = v6528;

    // 0x180e7fc48: mov r10, rsi
    r10 = v6528;

    // 0x180e7fc4b: imul rax, qword ptr [rbp - 0x30]
    rax = t164;

    // 0x180e7fc50: add rcx, rax
    rcx = t165;

    // 0x180e7fc53: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3298;

    // 0x180e7fc5a: sub rsi, rcx
    rsi = t166;

    // 0x180e7fc62: add rax, rsi
    rax = v6540;

    // 0x180e7fc65: sub r10, rax
    r10 = t167;

    // 0x180e7fc68: and r14d, 0x3ff
    r14 = t168;

    // 0x180e7fc6f: mov eax, r14d
    rax = t168;

    // 0x180e7fc72: or eax, 1
    rax = t169;

    // 0x180e7fc75: neg eax
    rax = t170;

    // 0x180e7fc77: lea r8d, [r14 + rax]
    r8 = t171;

    // 0x180e7fc7b: inc r8d
    r8 = t172;

    // 0x180e7fc7e: mov rax, r8
    rax = v6613;

    // 0x180e7fc81: shl rax, 0x16
    rax = t173;

    // 0x180e7fc85: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2930;

    // 0x180e7fc89: mov r13d, edi
    r13 = t174;

    // 0x180e7fc8c: and r13d, 0x3fffff
    r13 = t175;

    // 0x180e7fc93: or r13, rax
    r13 = t176;

    // 0x180e7fc96: lea ebx, [rdi - 1]
    rbx = t177;

    // 0x180e7fc9e: and ebx, eax
    rbx = t178;

    // 0x180e7fca5: lea rax, [rcx + rsi]
    rax = v6544;

    // 0x180e7fca9: add rax, r10
    rax = v6666;

    // 0x180e7fcac: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4921;

    // 0x180e7fcb0: sub rdi, rcx
    rdi = t179;

    // 0x180e7fcb3: sub rdi, rsi
    rdi = v6678;

    // 0x180e7fcb6: sub rdi, r10
    rdi = v6686;

    // 0x180e7fcbe: add rax, rdi
    rax = v6668;

    // 0x180e7fcc7: mov ebx, r14d
    rbx = t168;

    // 0x180e7fcca: adc ebx, 1
    rbx = t180;

    // 0x180e7fcd3: seta r9b
    r9 = t181;

    // 0x180e7fcda: sbb r9d, 0
    r9 = t182;

    // 0x180e7fcde: mov r8, qword ptr [rbp - 0x138]
    r8 = v3285;

    // 0x180e7fcec: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4368;

    // 0x180e7fd01: and r13, r8
    r13 = t183;

    // 0x180e7fd04: sub r13, rcx
    r13 = t184;

    // 0x180e7fd07: shl r9, 0x2c
    r9 = t185;

    // 0x180e7fd0b: add r13, r9
    r13 = t186;

    // 0x180e7fd0e: sub r13, rsi
    r13 = v6808;

    // 0x180e7fd11: sub r13, r10
    r13 = v6816;

    // 0x180e7fd14: sub r13, rdi
    r13 = v6824;

    // 0x180e7fd17: mov r8, qword ptr [rbp - 0x10]
    r8 = v5530;

    // 0x180e7fd1f: add r13, rax
    r13 = v6706;

    // 0x180e7fd2c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x180e7fd40: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3339;

    // 0x180e7fd44: xor r14, rdi
    r14 = t187;

    // 0x180e7fd47: mov rax, qword ptr [rbp - 0x140]
    rax = v3313;

    // 0x180e7fd4e: sub r14, rax
    r14 = t188;

    // 0x180e7fd55: add r14, rax
    r14 = v6884;

    // 0x180e7fd58: mov rax, qword ptr [rbp - 0xb8]
    rax = v3326;

    // 0x180e7fd5f: sub r15, rax
    r15 = t189;

    // 0x180e7fd66: add r15, rax
    r15 = v6906;

    // 0x180e7fd70: mov rsi, rdi
    rsi = v6875;

    // 0x180e7fd73: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5937;

    // 0x180e7fd7a: sub rsi, rcx
    rsi = t190;

    // 0x180e7fd83: or rax, qword ptr [rbp - 0x20]
    rax = v6953;

    // 0x180e7fd87: imul rax, rsi
    rax = v6943;

    // 0x180e7fd8b: add rcx, rax
    rcx = t191;

    // 0x180e7fd8e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5998;

    // 0x180e7fd95: sub rdi, rcx
    rdi = t192;

    // 0x180e7fda0: add rax, rdi
    rax = v6967;

    // 0x180e7fda3: sub rsi, rax
    rsi = t193;

    // 0x180e7fda6: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6046;

    // 0x180e7fdad: sub r9, rcx
    r9 = t194;

    // 0x180e7fdb0: lea rax, [rcx + rdi]
    rax = v6971;

    // 0x180e7fdb4: sub r9, rdi
    r9 = v7011;

    // 0x180e7fdb7: mov rcx, rsi
    rcx = v7001;

    // 0x180e7fdc2: add rax, rcx
    rax = v7019;

    // 0x180e7fdc5: sub r9, rcx
    r9 = v7021;

    // 0x180e7fdc8: sub rsi, rcx
    rsi = v7001;

    // 0x180e7fdd0: add rax, r9
    rax = v7035;

    // 0x180e7fdd3: mov rcx, rsi
    rcx = v7051;

    // 0x180e7fdd6: sub rcx, r9
    rcx = v7071;

    // 0x180e7fddd: add rcx, rax
    rcx = v7063;

    // 0x180e7fdee: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3565;

    // 0x180e7fdf5: mov rsi, r12
    rsi = v7106;

    // 0x180e7fdf8: xor rsi, rax
    rsi = v7104;

    // 0x180e7fdff: mov rcx, rsi
    rcx = v7117;

    // 0x180e7fe06: mov rdi, rsi
    rdi = v7117;

    // 0x180e7fe1d: mov r9, r12
    r9 = v7106;

    // 0x180e7fe20: xor r9, r8
    r9 = v7153;

    // 0x180e7fe27: mov rcx, r9
    rcx = v7164;

    // 0x180e7fe2e: mov rsi, r9
    rsi = v7164;

    // 0x180e7fe50: mov r8, r12
    r8 = v7106;

    // 0x180e7fe53: xor r8, rax
    r8 = v7215;

    // 0x180e7fe5a: mov rcx, r8
    rcx = v7226;

    // 0x180e7fe61: mov r9, r8
    r9 = v7226;

    // 0x180e7fe8f: or rax, rcx
    rax = v7257;

    // 0x180e7fe92: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3352;

    // 0x180e7fe99: mov rsi, rbx
    rsi = v7298;

    // 0x180e7fe9c: sub rsi, r12
    rsi = v7300;

    // 0x180e7fe9f: mov r10, rsi
    r10 = v7302;

    // 0x180e7fea2: imul r10, qword ptr [rbp - 0x30]
    r10 = t195;

    // 0x180e7fea7: lea r8, [r10 + r12]
    r8 = v7312;

    // 0x180e7feb5: xor r12, r9
    r12 = v7318;

    // 0x180e7febc: mov rcx, r12
    rcx = v7327;

    // 0x180e7fec3: mov r11, r12
    r11 = v7327;

    // 0x180e7fee4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4921;

    // 0x180e7fee8: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3298;

    // 0x180e7feef: sub rdi, r11
    rdi = t196;

    // 0x180e7fef7: add rdi, r11
    rdi = v7385;

    // 0x180e7fefd: or rcx, rax
    rcx = v7291;

    // 0x180e7ff00: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x180e7ff07: mov rax, qword ptr [rbp - 0x48]
    rax = v5536;

    // 0x180e7ff0f: mov rax, qword ptr [rbp - 0x78]
    rax = v5914;

    // 0x180e7ff18: mov rax, qword ptr [rbp - 0x108]
    rax = v5731;

    // 0x180e7ff49: mov rax, qword ptr [rbp - 0x50]
    rax = v7085;

    // 0x180e7ff59: mov rcx, rbx
    rcx = v7298;

    // 0x180e7ff5c: and rcx, 0xffffffffffffff00
    rcx = t197;

    // 0x180e7ff63: sub rcx, r8
    rcx = t198;

    // 0x180e7ff66: add rcx, r9
    rcx = t199;

    // 0x180e7ff77: mov r9, qword ptr [rbp - 0x38]
    r9 = v5586;

    // 0x180e7ff7f: sub rax, r8
    rax = t200;

    // 0x180e7ff82: sub rax, rcx
    rax = v7572;

    // 0x180e7ff85: mov rdi, rcx
    rdi = v7568;

    // 0x180e7ff92: add rcx, rax
    rcx = t201;

    // 0x180e7ff95: add r10, rdi
    r10 = v7312;

    // 0x180e7ff98: sub rsi, r10
    rsi = t202;

    // 0x180e7ff9b: mov rdx, r11
    rdx = v7385;

    // 0x180e7ff9e: sub rdx, r8
    rdx = t203;

    // 0x180e7ffa1: lea rax, [r8 + rdi]
    rax = v7316;

    // 0x180e7ffa5: sub rdx, rdi
    rdx = v7618;

    // 0x180e7ffa8: mov r11, qword ptr [rbp - 0x40]
    r11 = v5978;

    // 0x180e7ffb0: add rax, rcx
    rax = v7626;

    // 0x180e7ffb3: sub rsi, rcx
    rsi = v7608;

    // 0x180e7ffb6: sub rdx, rcx
    rdx = v7628;

    // 0x180e7ffb9: mov r10, qword ptr [rbp - 0x80]
    r10 = v5342;

    // 0x180e7ffc1: add rax, rsi
    rax = v7642;

    // 0x180e7ffc4: sub rdx, rsi
    rdx = v7658;

    // 0x180e7ffc7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5530;

    // 0x180e7ffcf: add rdx, rax
    rdx = v7672;

    // 0x180e7ffda: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3365;

    // 0x180e7ffe1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4921;

    // 0x180e7ffe5: sub rdx, rcx
    rdx = v7713;

    // 0x180e7ffe8: mov rax, rdx
    rax = v7717;

    // 0x180e7ffeb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3175;

    // 0x180e7fff3: add rcx, rax
    rcx = v7729;

    // 0x180e7fff6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5815;

    // 0x180e7fffa: sub rsi, rcx
    rsi = v7741;

    // 0x180e80001: mov r8, qword ptr [rbp - 0x60]
    r8 = v5847;

    // 0x180e80005: sub r8, rcx
    r8 = v7755;

    // 0x180e80008: sub r8, rsi
    r8 = v7757;

    // 0x180e8000f: mov r9, qword ptr [rbp - 0x58]
    r9 = v5879;

    // 0x180e80013: sub r9, rcx
    r9 = v7777;

    // 0x180e80016: add rcx, rsi
    rcx = v7751;

    // 0x180e80019: sub r9, rsi
    r9 = v7779;

    // 0x180e8001c: add rsi, rax
    rsi = v7729;

    // 0x180e8001f: mov rax, rdx
    rax = v7717;

    // 0x180e80022: sub rax, rsi
    rax = v7811;

    // 0x180e80025: add rcx, r8
    rcx = v7773;

    // 0x180e80028: mov rdx, r9
    rdx = v7795;

    // 0x180e8002b: sub rdx, r8
    rdx = v7829;

    // 0x180e8002e: sub rax, r8
    rax = v7813;

    // 0x180e80035: add rcx, rdx
    rcx = v7847;

    // 0x180e80038: sub rax, rdx
    rax = v7839;

    // 0x180e8003f: add rax, rcx
    rax = v7851;

    // 0x180e8004a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4065;

    // 0x180e80051: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4524;

    // 0x180e80058: sub rcx, rdx
    rcx = t204;

    // 0x180e80065: add rax, rcx
    rax = t205;

    // 0x180e80068: mov r8, qword ptr [rbp - 0x20]
    r8 = v4495;

    // 0x180e80070: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4987;

    // 0x180e80077: sub rcx, rdx
    rcx = t206;

    // 0x180e8007a: sub rcx, rax
    rcx = v7920;

    // 0x180e8007d: mov rsi, rcx
    rsi = v7928;

    // 0x180e8008a: add rcx, rsi
    rcx = t207;

    // 0x180e8008d: add rdx, qword ptr [rbp - 0xe0]
    rdx = t208;

    // 0x180e80094: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4974;

    // 0x180e8009f: add rdx, rax
    rdx = v7948;

    // 0x180e800ac: add rax, rdx
    rax = t209;

    // 0x180e800af: add rax, rcx
    rax = v7972;

    // 0x180e800c4: imul rsi, rdi
    rsi = t210;

    // 0x180e800d2: lea rax, [rsi + rcx]
    rax = t211;

    // 0x180e800de: sub rsi, rax
    rsi = v8001;

    // 0x180e800eb: lea rdi, [rsi + rdx]
    rdi = t212;

    // 0x180e800f3: sub rsi, rdi
    rsi = v8013;

    // 0x180e800f6: lea r8, [rsi + rcx]
    r8 = t213;

    // 0x180e80102: sub rsi, r8
    rsi = v8029;

    // 0x180e80105: add rdx, rsi
    rdx = t214;

    // 0x180e8010c: sub rsi, rdx
    rsi = v8043;

    // 0x180e8010f: add rcx, rsi
    rcx = t215;

    // 0x180e80116: sub rsi, rcx
    rsi = v8063;

    // 0x180e80123: add r9, rsi
    r9 = t216;

    // 0x180e8012a: add rax, qword ptr [rbp - 0x158]
    rax = v3227;

    // 0x180e80131: add rax, rdi
    rax = v8105;

    // 0x180e80134: add rax, r8
    rax = v8113;

    // 0x180e80137: add rax, rdx
    rax = v8121;

    // 0x180e8013a: add rax, rcx
    rax = v8129;

    // 0x180e8013d: add rax, r9
    rax = v8137;

    // 0x180e80140: add rax, qword ptr [rbp - 0x48]
    rax = t217;

    // 0x180e8014e: add rcx, rax
    rcx = t218;

    // 0x180e80158: pop rbp
    rbp = v2057;

    // 0x18039a72f: mov rsp, r12
    rsp = v7421;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7436;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7449;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6492;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6846;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7399;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6898;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6920;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7517;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7694;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7871;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18039a73f: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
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
    *(uint8_t*)0x7fff001fee7f = t226;
    *(uint8_t*)0x7fff001fee7e = t227;
    *(uint8_t*)0x7fff001fee7d = t228;
    *(uint8_t*)0x7fff001fee7c = t229;
    *(uint8_t*)0x7fff001fee7b = t230;
    *(uint8_t*)0x7fff001fee7a = t231;
    *(uint8_t*)0x7fff001fee79 = t232;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001feebf = t240;
    *(uint8_t*)0x7fff001feebe = t241;
    *(uint8_t*)0x7fff001feebd = t242;
    *(uint8_t*)0x7fff001feebc = t243;
    *(uint8_t*)0x7fff001feebb = t244;
    *(uint8_t*)0x7fff001feeba = t245;
    *(uint8_t*)0x7fff001feeb9 = t246;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t247;
    *(uint8_t*)0x7fff001feec6 = t248;
    *(uint8_t*)0x7fff001feec5 = t249;
    *(uint8_t*)0x7fff001feec4 = t250;
    *(uint8_t*)0x7fff001feec3 = t251;
    *(uint8_t*)0x7fff001feec2 = t252;
    *(uint8_t*)0x7fff001feec1 = t253;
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
    *(uint8_t*)0x7fff001feee7 = t254;
    *(uint8_t*)0x7fff001feee6 = t255;
    *(uint8_t*)0x7fff001feee5 = t256;
    *(uint8_t*)0x7fff001feee4 = t257;
    *(uint8_t*)0x7fff001feee3 = t258;
    *(uint8_t*)0x7fff001feee2 = t259;
    *(uint8_t*)0x7fff001feee1 = t260;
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
    *(uint8_t*)0x7fff001feeff = t261;
    *(uint8_t*)0x7fff001feefe = t262;
    *(uint8_t*)0x7fff001feefd = t263;
    *(uint8_t*)0x7fff001feefc = t264;
    *(uint8_t*)0x7fff001feefb = t265;
    *(uint8_t*)0x7fff001feefa = t266;
    *(uint8_t*)0x7fff001feef9 = t267;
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
    *(uint8_t*)0x7fff001fef0f = t268;
    *(uint8_t*)0x7fff001fef0e = t269;
    *(uint8_t*)0x7fff001fef0d = t270;
    *(uint8_t*)0x7fff001fef0c = t271;
    *(uint8_t*)0x7fff001fef0b = t272;
    *(uint8_t*)0x7fff001fef0a = t273;
    *(uint8_t*)0x7fff001fef09 = t274;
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
    *(uint8_t*)0x7fff001fef37 = t275;
    *(uint8_t*)0x7fff001fef36 = t276;
    *(uint8_t*)0x7fff001fef35 = t277;
    *(uint8_t*)0x7fff001fef34 = t278;
    *(uint8_t*)0x7fff001fef33 = t279;
    *(uint8_t*)0x7fff001fef32 = t280;
    *(uint8_t*)0x7fff001fef31 = t281;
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
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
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
    *(uint8_t*)0x7fff001fef7f = t289;
    *(uint8_t*)0x7fff001fef7e = t290;
    *(uint8_t*)0x7fff001fef7d = t291;
    *(uint8_t*)0x7fff001fef7c = t292;
    *(uint8_t*)0x7fff001fef7b = t293;
    *(uint8_t*)0x7fff001fef7a = t294;
    *(uint8_t*)0x7fff001fef79 = t295;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t296;
    *(uint8_t*)0x7fff001fefbe = t297;
    *(uint8_t*)0x7fff001fefbd = t298;
    *(uint8_t*)0x7fff001fefbc = t299;
    *(uint8_t*)0x7fff001fefbb = t300;
    *(uint8_t*)0x7fff001fefba = t301;
    *(uint8_t*)0x7fff001fefb9 = t302;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180394d2a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18152245d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18152246e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e7f067: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e7f089: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd262df3472b4df4b;

    // 0x180e7f08c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180e7f09c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd262df3472b4df4c;

    // 0x180e7f0bd: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t303;
    *(uint8_t*)0x7fff001fed76 = t304;
    *(uint8_t*)0x7fff001fed75 = t305;
    *(uint8_t*)0x7fff001fed74 = t306;
    *(uint8_t*)0x7fff001fed73 = t307;
    *(uint8_t*)0x7fff001fed72 = t308;
    *(uint8_t*)0x7fff001fed71 = t309;
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x180e7f0f0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2829;

    // 0x180e7f147: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t310;
    *(uint8_t*)0x7fff001fedc6 = t311;
    *(uint8_t*)0x7fff001fedc5 = t312;
    *(uint8_t*)0x7fff001fedc4 = t313;
    *(uint8_t*)0x7fff001fedc3 = t314;
    *(uint8_t*)0x7fff001fedc2 = t315;
    *(uint8_t*)0x7fff001fedc1 = t316;
    *(uint64_t*)0x7fff001fedc0 = v2930;

    // 0x180e7f1bb: cmp r10, rcx
    *(bytes<0>*)<sym> = t317;

    // 0x180e7f1c2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x50;
    *(uint8_t*)0x7fff001fed56 = 0x48;
    *(uint8_t*)0x7fff001fed55 = 0xbf;
    *(uint8_t*)0x7fff001fed54 = 0x84;
    *(uint8_t*)0x7fff001fed53 = 0xef;
    *(uint8_t*)0x7fff001fed52 = 0x2e;
    *(uint8_t*)0x7fff001fed51 = 0x6a;
    *(uint64_t*)0x7fff001fed50 = v3157;

    // 0x180e7f1d1: and ecx, eax
    *(bytes<0>*)<sym> = t318;

    // 0x180e7f1d3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t319;
    *(uint8_t*)0x7fff001fee06 = t320;
    *(uint8_t*)0x7fff001fee05 = t321;
    *(uint8_t*)0x7fff001fee04 = t322;
    *(uint8_t*)0x7fff001fee03 = t323;
    *(uint8_t*)0x7fff001fee02 = t324;
    *(uint8_t*)0x7fff001fee01 = t325;
    *(uint64_t*)0x7fff001fee00 = v3175;

    // 0x180e7f1ec: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t330;
    *(uint8_t*)0x7fff001fedf2 = t331;
    *(uint8_t*)0x7fff001fedf1 = t332;
    *(uint64_t*)0x7fff001fedf0 = v3202;

    // 0x180e7f203: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t333;
    *(uint8_t*)0x7fff001fecde = t334;
    *(uint8_t*)0x7fff001fecdd = t335;
    *(uint8_t*)0x7fff001fecdc = t336;
    *(uint8_t*)0x7fff001fecdb = t337;
    *(uint8_t*)0x7fff001fecda = t338;
    *(uint8_t*)0x7fff001fecd9 = t339;
    *(uint64_t*)0x7fff001fecd8 = v3227;

    // 0x180e7f20f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t340;
    *(uint8_t*)0x7fff001fedfe = t341;
    *(uint8_t*)0x7fff001fedfd = t342;
    *(uint8_t*)0x7fff001fedfc = t343;
    *(uint8_t*)0x7fff001fedfb = t344;
    *(uint8_t*)0x7fff001fedfa = t345;
    *(uint8_t*)0x7fff001fedf9 = t346;
    *(uint64_t*)0x7fff001fedf8 = v3246;

    // 0x180e7f218: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t347;
    *(uint8_t*)0x7fff001feda6 = t348;
    *(uint8_t*)0x7fff001feda5 = t349;
    *(uint8_t*)0x7fff001feda4 = t350;
    *(uint8_t*)0x7fff001feda3 = t351;
    *(uint8_t*)0x7fff001feda2 = t352;
    *(uint8_t*)0x7fff001feda1 = t353;
    *(uint64_t*)0x7fff001feda0 = v3259;

    // 0x180e7f227: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t354;
    *(uint8_t*)0x7fff001fed16 = t355;
    *(uint8_t*)0x7fff001fed15 = t356;
    *(uint8_t*)0x7fff001fed14 = t357;
    *(uint8_t*)0x7fff001fed13 = t358;
    *(uint8_t*)0x7fff001fed12 = t359;
    *(uint8_t*)0x7fff001fed11 = t360;
    *(uint64_t*)0x7fff001fed10 = v3272;

    // 0x180e7f236: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t361;
    *(uint8_t*)0x7fff001fecfe = t362;
    *(uint8_t*)0x7fff001fecfd = t363;
    *(uint8_t*)0x7fff001fecfc = t364;
    *(uint8_t*)0x7fff001fecfb = t365;
    *(uint8_t*)0x7fff001fecfa = t366;
    *(uint8_t*)0x7fff001fecf9 = t367;
    *(uint64_t*)0x7fff001fecf8 = v3285;

    // 0x180e7f245: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t368;
    *(uint8_t*)0x7fff001fed5e = t369;
    *(uint8_t*)0x7fff001fed5d = t370;
    *(uint8_t*)0x7fff001fed5c = t371;
    *(uint8_t*)0x7fff001fed5b = t372;
    *(uint8_t*)0x7fff001fed5a = t373;
    *(uint8_t*)0x7fff001fed59 = t374;
    *(uint64_t*)0x7fff001fed58 = v3298;

    // 0x180e7f25c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t375;
    *(uint8_t*)0x7fff001fecf6 = t376;
    *(uint8_t*)0x7fff001fecf5 = t377;
    *(uint8_t*)0x7fff001fecf4 = t378;
    *(uint8_t*)0x7fff001fecf3 = t379;
    *(uint8_t*)0x7fff001fecf2 = t380;
    *(uint8_t*)0x7fff001fecf1 = t381;
    *(uint64_t*)0x7fff001fecf0 = v3313;

    // 0x180e7f26b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3326;

    // 0x180e7f27a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v3339;

    // 0x180e7f286: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t389;
    *(uint8_t*)0x7fff001fece6 = t390;
    *(uint8_t*)0x7fff001fece5 = t391;
    *(uint8_t*)0x7fff001fece4 = t392;
    *(uint8_t*)0x7fff001fece3 = t393;
    *(uint8_t*)0x7fff001fece2 = t394;
    *(uint8_t*)0x7fff001fece1 = t395;
    *(uint64_t*)0x7fff001fece0 = v3352;

    // 0x180e7f295: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3365;

    // 0x180e7f2b5: cmp rdi, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e7f2ce: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3438;

    // 0x180e7f2df: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6ab8e5b5dd16d4c0;

    // 0x180e7f2f6: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x44;
    *(uint8_t*)0x7fff001fee0e = 0xdf;
    *(uint8_t*)0x7fff001fee0d = 0xae;
    *(uint8_t*)0x7fff001fee0c = 0xf;
    *(uint8_t*)0x7fff001fee0b = 0x3f;
    *(uint8_t*)0x7fff001fee0a = 0xf3;
    *(uint8_t*)0x7fff001fee09 = 0xc7;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x180e7f362: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x180e7f3a9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3565;

    // 0x180e7f3df: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3665;

    // 0x180e7f3f4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3785;

    // 0x180e7f442: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e7f453: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3896;

    // 0x180e7f494: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t396;
    *(uint8_t*)0x7fff001fedbe = t397;
    *(uint8_t*)0x7fff001fedbd = t398;
    *(uint8_t*)0x7fff001fedbc = t399;
    *(uint8_t*)0x7fff001fedbb = t400;
    *(uint8_t*)0x7fff001fedba = t401;
    *(uint8_t*)0x7fff001fedb9 = t402;
    *(uint64_t*)0x7fff001fedb8 = v3980;

    // 0x180e7f4d4: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t403;
    *(uint8_t*)0x7fff001fed06 = t404;
    *(uint8_t*)0x7fff001fed05 = t405;
    *(uint8_t*)0x7fff001fed04 = t406;
    *(uint8_t*)0x7fff001fed03 = t407;
    *(uint8_t*)0x7fff001fed02 = t408;
    *(uint8_t*)0x7fff001fed01 = t409;
    *(uint64_t*)0x7fff001fed00 = v4065;

    // 0x180e7f5be: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3470;

    // 0x180e7f5c6: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4353;

    // 0x180e7f5ce: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4368;

    // 0x180e7f5f4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4403;

    // 0x180e7f641: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4495;

    // 0x180e7f64f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t410;
    *(uint8_t*)0x7fff001fed0e = t411;
    *(uint8_t*)0x7fff001fed0d = t412;
    *(uint8_t*)0x7fff001fed0c = t413;
    *(uint8_t*)0x7fff001fed0b = t414;
    *(uint8_t*)0x7fff001fed0a = t415;
    *(uint8_t*)0x7fff001fed09 = t416;
    *(uint64_t*)0x7fff001fed08 = v4524;

    // 0x180e7f67c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa2f1ca0861deb914;

    // 0x180e7f739: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4797;

    // 0x180e7f790: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6924ac1c93ed7d1f;

    // 0x180e7f7df: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xf4;
    *(uint8_t*)0x7fff001fed1e = 0xb;
    *(uint8_t*)0x7fff001fed1d = 0x8c;
    *(uint8_t*)0x7fff001fed1c = 0x4b;
    *(uint8_t*)0x7fff001fed1b = 0xd2;
    *(uint8_t*)0x7fff001fed1a = 0x5d;
    *(uint8_t*)0x7fff001fed19 = 0x35;
    *(uint64_t*)0x7fff001fed18 = v4987;

    // 0x180e7f871: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4921;

    // 0x180e7f916: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fed9f = t417;
    *(uint8_t*)0x7fff001fed9e = t418;
    *(uint8_t*)0x7fff001fed9d = t419;
    *(uint8_t*)0x7fff001fed9c = t420;
    *(uint8_t*)0x7fff001fed9b = t421;
    *(uint8_t*)0x7fff001fed9a = t422;
    *(uint8_t*)0x7fff001fed99 = t423;
    *(uint64_t*)0x7fff001fed98 = v5353;

    // 0x180e7f99f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t424;
    *(uint8_t*)0x7fff001fedee = t425;
    *(uint8_t*)0x7fff001feded = t426;
    *(uint8_t*)0x7fff001fedec = t427;
    *(uint8_t*)0x7fff001fedeb = t428;
    *(uint8_t*)0x7fff001fedea = t429;
    *(uint8_t*)0x7fff001fede9 = t430;
    *(uint64_t*)0x7fff001fede8 = v5536;

    // 0x180e7f9e0: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5342;

    // 0x180e7f9ed: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5586;

    // 0x180e7f9f4: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4974;

    // 0x180e7fa30: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5530;

    // 0x180e7fa37: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t431;
    *(uint8_t*)0x7fff001fed2e = t432;
    *(uint8_t*)0x7fff001fed2d = t433;
    *(uint8_t*)0x7fff001fed2c = t434;
    *(uint8_t*)0x7fff001fed2b = t435;
    *(uint8_t*)0x7fff001fed2a = t436;
    *(uint8_t*)0x7fff001fed29 = t437;
    *(uint64_t*)0x7fff001fed28 = v5731;

    // 0x180e7fa84: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x2f;
    *(uint8_t*)0x7fff001fedce = 0x39;
    *(uint8_t*)0x7fff001fedcd = 0x37;
    *(uint8_t*)0x7fff001fedcc = 0xbe;
    *(uint8_t*)0x7fff001fedcb = 0x5f;
    *(uint8_t*)0x7fff001fedca = 0xa4;
    *(uint8_t*)0x7fff001fedc9 = 0x10;
    *(uint64_t*)0x7fff001fedc8 = v5815;

    // 0x180e7faa8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x6e;
    *(uint8_t*)0x7fff001fedd6 = 0x37;
    *(uint8_t*)0x7fff001fedd5 = 0x10;
    *(uint8_t*)0x7fff001fedd4 = 0x35;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0x77;
    *(uint8_t*)0x7fff001fedd1 = 0x76;
    *(uint64_t*)0x7fff001fedd0 = v5847;

    // 0x180e7fac6: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x87;
    *(uint8_t*)0x7fff001fedde = 0xd8;
    *(uint8_t*)0x7fff001feddd = 0xd5;
    *(uint8_t*)0x7fff001feddc = 0x1a;
    *(uint8_t*)0x7fff001feddb = 0xcd;
    *(uint8_t*)0x7fff001fedda = 0x6a;
    *(uint8_t*)0x7fff001fedd9 = 0xf4;
    *(uint64_t*)0x7fff001fedd8 = v5879;

    // 0x180e7fadb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t438;
    *(uint8_t*)0x7fff001fedbe = t439;
    *(uint8_t*)0x7fff001fedbd = t440;
    *(uint8_t*)0x7fff001fedbc = t441;
    *(uint8_t*)0x7fff001fedbb = t442;
    *(uint8_t*)0x7fff001fedba = t443;
    *(uint8_t*)0x7fff001fedb9 = t444;
    *(uint64_t*)0x7fff001fedb8 = v5914;

    // 0x180e7fae9: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t445;
    *(uint8_t*)0x7fff001fed3e = t446;
    *(uint8_t*)0x7fff001fed3d = t447;
    *(uint8_t*)0x7fff001fed3c = t448;
    *(uint8_t*)0x7fff001fed3b = t449;
    *(uint8_t*)0x7fff001fed3a = t450;
    *(uint8_t*)0x7fff001fed39 = t451;
    *(uint64_t*)0x7fff001fed38 = v5937;

    // 0x180e7faf0: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t452;
    *(uint8_t*)0x7fff001feda6 = t453;
    *(uint8_t*)0x7fff001feda5 = t454;
    *(uint8_t*)0x7fff001feda4 = t455;
    *(uint8_t*)0x7fff001feda3 = t456;
    *(uint8_t*)0x7fff001feda2 = t457;
    *(uint8_t*)0x7fff001feda1 = t458;
    *(uint64_t*)0x7fff001feda0 = v5800;

    // 0x180e7fb01: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5978;

    // 0x180e7fb0b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t459;
    *(uint8_t*)0x7fff001fed36 = t460;
    *(uint8_t*)0x7fff001fed35 = t461;
    *(uint8_t*)0x7fff001fed34 = t462;
    *(uint8_t*)0x7fff001fed33 = t463;
    *(uint8_t*)0x7fff001fed32 = t464;
    *(uint8_t*)0x7fff001fed31 = t465;
    *(uint64_t*)0x7fff001fed30 = v5998;

    // 0x180e7fb26: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t466;
    *(uint8_t*)0x7fff001fed46 = t467;
    *(uint8_t*)0x7fff001fed45 = t468;
    *(uint8_t*)0x7fff001fed44 = t469;
    *(uint8_t*)0x7fff001fed43 = t470;
    *(uint8_t*)0x7fff001fed42 = t471;
    *(uint8_t*)0x7fff001fed41 = t472;
    *(uint64_t*)0x7fff001fed40 = v6046;

    // 0x180e7fb3d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t473;
    *(uint8_t*)0x7fff001fed4e = t474;
    *(uint8_t*)0x7fff001fed4d = t475;
    *(uint8_t*)0x7fff001fed4c = t476;
    *(uint8_t*)0x7fff001fed4b = t477;
    *(uint8_t*)0x7fff001fed4a = t478;
    *(uint8_t*)0x7fff001fed49 = t479;
    *(uint64_t*)0x7fff001fed48 = v6092;

    // 0x180e7fb4e: sub r8d, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x180e7fb56: mov eax, r9d
    *(bytes<0>*)<sym> = t481;

    // 0x180e7fb59: and eax, edx
    *(bytes<0>*)<sym> = t482;

    // 0x180e7fb5b: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = t483;
    *(uint8_t*)0x7fff001fed96 = t484;
    *(uint8_t*)0x7fff001fed95 = t485;
    *(uint8_t*)0x7fff001fed94 = t486;
    *(uint32_t*)0x7fff001fed94 = v6129;

    // 0x180e7fb61: mov eax, r9d
    *(bytes<0>*)<sym> = t481;

    // 0x180e7fb64: neg eax
    *(bytes<0>*)<sym> = t487;

    // 0x180e7fb66: and eax, edx
    *(bytes<0>*)<sym> = t488;

    // 0x180e7fb68: and r8d, edx
    *(bytes<0>*)<sym> = t489;

    // 0x180e7fb7c: test eax, eax
    *(bytes<0>*)<sym> = v6156;

    // 0x180e7fb84: cmp eax, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x180e7fb8b: lea edx, [r14 + r11]
    *(bytes<0>*)<sym> = t491;

    // 0x180e7fb91: sub eax, edx
    *(bytes<0>*)<sym> = t492;

    // 0x180e7fb93: add eax, edi
    *(bytes<0>*)<sym> = t493;

    // 0x180e7fb9e: neg edx
    *(bytes<0>*)<sym> = t494;

    // 0x180e7fba5: and edx, eax
    *(bytes<0>*)<sym> = t495;

    // 0x180e7fba7: and ebx, eax
    *(bytes<0>*)<sym> = t496;

    // 0x180e7fbb1: add esi, edi
    *(bytes<0>*)<sym> = t497;

    // 0x180e7fbb5: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t498;

    // 0x180e7fbbe: and eax, edi
    *(bytes<0>*)<sym> = t499;

    // 0x180e7fbc2: cmp edx, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x180e7fbc8: or esi, eax
    *(bytes<0>*)<sym> = t501;

    // 0x180e7fbce: test edx, edx
    *(bytes<0>*)<sym> = v6273;

    // 0x180e7fbd7: and edi, r11d
    *(bytes<0>*)<sym> = t502;

    // 0x180e7fbda: or edi, eax
    *(bytes<0>*)<sym> = t503;

    // 0x180e7fbdc: add edi, r9d
    *(bytes<0>*)<sym> = t504;

    // 0x180e7fbdf: sub ecx, edi
    *(bytes<0>*)<sym> = t505;

    // 0x180e7fbe1: add ecx, esi
    *(bytes<0>*)<sym> = t506;

    // 0x180e7fc68: and r14d, 0x3ff
    *(bytes<0>*)<sym> = t507;

    // 0x180e7fc72: or eax, 1
    *(bytes<0>*)<sym> = t508;

    // 0x180e7fc75: neg eax
    *(bytes<0>*)<sym> = t509;

    // 0x180e7fc77: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t510;

    // 0x180e7fc7b: inc r8d
    *(bytes<0>*)<sym> = t511;

    // 0x180e7fc89: mov r13d, edi
    *(bytes<0>*)<sym> = t512;

    // 0x180e7fc8c: and r13d, 0x3fffff
    *(bytes<0>*)<sym> = t513;

    // 0x180e7fc96: lea ebx, [rdi - 1]
    *(bytes<0>*)<sym> = t514;

    // 0x180e7fc9e: and ebx, eax
    *(bytes<0>*)<sym> = t515;

    // 0x180e7fcc1: cmp ebx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t516;

    // 0x180e7fcca: adc ebx, 1
    *(bytes<0>*)<sym> = t517;

    // 0x180e7fcd0: cmp r14d, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x180e7fcd7: cmp ebx, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x180e7fcda: sbb r9d, 0
    *(bytes<0>*)<sym> = t520;

    // 0x180e7fcf3: mov qword ptr [rbx + r11], r8
    *(uint8_t*)0x7fff001fed9f = t521;
    *(uint8_t*)0x7fff001fed9e = t522;
    *(uint8_t*)0x7fff001fed9d = t523;
    *(uint8_t*)0x7fff001fed9c = t524;
    *(uint8_t*)0x7fff001fed9b = t525;
    *(uint8_t*)0x7fff001fed9a = t526;
    *(uint8_t*)0x7fff001fed99 = t527;
    *(uint64_t*)0x7fff001fed98 = v6767;

    // 0x180e7fde0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t528;
    *(uint8_t*)0x7fff001fede6 = t529;
    *(uint8_t*)0x7fff001fede5 = t530;
    *(uint8_t*)0x7fff001fede4 = t531;
    *(uint8_t*)0x7fff001fede3 = t532;
    *(uint8_t*)0x7fff001fede2 = t533;
    *(uint8_t*)0x7fff001fede1 = t534;
    *(uint64_t*)0x7fff001fede0 = v7085;

    // 0x180e7ff0b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t535;
    *(uint8_t*)0x7fff001fee46 = t536;
    *(uint8_t*)0x7fff001fee45 = t537;
    *(uint8_t*)0x7fff001fee44 = t538;
    *(uint8_t*)0x7fff001fee43 = t539;
    *(uint8_t*)0x7fff001fee42 = t540;
    *(uint8_t*)0x7fff001fee41 = t541;
    *(uint64_t*)0x7fff001fee40 = v7423;

    // 0x180e7ff13: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t542;
    *(uint8_t*)0x7fff001fee4e = t543;
    *(uint8_t*)0x7fff001fee4d = t544;
    *(uint8_t*)0x7fff001fee4c = t545;
    *(uint8_t*)0x7fff001fee4b = t546;
    *(uint8_t*)0x7fff001fee4a = t547;
    *(uint8_t*)0x7fff001fee49 = t548;
    *(uint64_t*)0x7fff001fee48 = v7436;

    // 0x180e7ff1f: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t549;
    *(uint8_t*)0x7fff001fee7e = t550;
    *(uint8_t*)0x7fff001fee7d = t551;
    *(uint8_t*)0x7fff001fee7c = t552;
    *(uint8_t*)0x7fff001fee7b = t553;
    *(uint8_t*)0x7fff001fee7a = t554;
    *(uint8_t*)0x7fff001fee79 = t555;
    *(uint64_t*)0x7fff001fee78 = v7449;

    // 0x180e7ff24: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t556;
    *(uint8_t*)0x7fff001feebe = t557;
    *(uint8_t*)0x7fff001feebd = t558;
    *(uint8_t*)0x7fff001feebc = t559;
    *(uint8_t*)0x7fff001feebb = t560;
    *(uint8_t*)0x7fff001feeba = t561;
    *(uint8_t*)0x7fff001feeb9 = t562;
    *(uint64_t*)0x7fff001feeb8 = v6492;

    // 0x180e7ff29: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t563;
    *(uint8_t*)0x7fff001feec6 = t564;
    *(uint8_t*)0x7fff001feec5 = t565;
    *(uint8_t*)0x7fff001feec4 = t566;
    *(uint8_t*)0x7fff001feec3 = t567;
    *(uint8_t*)0x7fff001feec2 = t568;
    *(uint8_t*)0x7fff001feec1 = t569;
    *(uint64_t*)0x7fff001feec0 = v6846;

    // 0x180e7ff31: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t570;
    *(uint8_t*)0x7fff001feefe = t571;
    *(uint8_t*)0x7fff001feefd = t572;
    *(uint8_t*)0x7fff001feefc = t573;
    *(uint8_t*)0x7fff001feefb = t574;
    *(uint8_t*)0x7fff001feefa = t575;
    *(uint8_t*)0x7fff001feef9 = t576;
    *(uint64_t*)0x7fff001feef8 = v7399;

    // 0x180e7ff39: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t577;
    *(uint8_t*)0x7fff001fef0e = t578;
    *(uint8_t*)0x7fff001fef0d = t579;
    *(uint8_t*)0x7fff001fef0c = t580;
    *(uint8_t*)0x7fff001fef0b = t581;
    *(uint8_t*)0x7fff001fef0a = t582;
    *(uint8_t*)0x7fff001fef09 = t583;
    *(uint64_t*)0x7fff001fef08 = v6898;

    // 0x180e7ff41: mov qword ptr [r12 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6920;

    // 0x180e7ff4d: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t584;
    *(uint8_t*)0x7fff001fef66 = t585;
    *(uint8_t*)0x7fff001fef65 = t586;
    *(uint8_t*)0x7fff001fef64 = t587;
    *(uint8_t*)0x7fff001fef63 = t588;
    *(uint8_t*)0x7fff001fef62 = t589;
    *(uint8_t*)0x7fff001fef61 = t590;
    *(uint64_t*)0x7fff001fef60 = v7517;

    // 0x180e7ffd2: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t591;
    *(uint8_t*)0x7fff001fef7e = t592;
    *(uint8_t*)0x7fff001fef7d = t593;
    *(uint8_t*)0x7fff001fef7c = t594;
    *(uint8_t*)0x7fff001fef7b = t595;
    *(uint8_t*)0x7fff001fef7a = t596;
    *(uint8_t*)0x7fff001fef79 = t597;
    *(uint64_t*)0x7fff001fef78 = v7694;

    // 0x180e80042: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7871;

    // 0x180e800b2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefde = t599;
    *(uint8_t*)0x7fff001fefdd = t600;
    *(uint8_t*)0x7fff001fefdc = t601;
    *(uint8_t*)0x7fff001fefdb = t602;
    *(uint8_t*)0x7fff001fefda = t603;
    *(uint8_t*)0x7fff001fefd9 = t604;
    *(uint64_t*)0x7fff001fefd8 = v7980;

    // 0x18039a732: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x18039a737;

    // 0x18039a73f: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x18039a741;

    // 0x455e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
