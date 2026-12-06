# Devirtualized pseudocode — chain bdll_1803d2eb8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d2eb8` |
| seed | `0x72d3b4f78bbd897f` |
| insns_emulated | `3681` |
| expected_insns | `1059` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbda5239482e1ccf6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1045 |
| raw mem_writes | 6290 |
| stmts after lifting | 2387 |
| constant-only writes before fold | 1092 |
| constant-only writes after fold  | 1092 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 579 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x95ffcc5e4a7954d8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x1
   rsp = 0x7fff001fefa8
   rip = 0xbda5239482e1ccf8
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
   t42 = (v3978 >> 0x2b)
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
   t96 = zext<?>(v4495)
   t97 = (v4488 ^ v4466)
   t98 = (v4514 * v4455)
   t99 = (v4521 ^ v4181)
  t100 = (v4433 + v4393)
  t101 = (v4551 - v4543)
  t102 = (v4561 + v4553)
  t103 = (v4563 * v4496)
  t104 = (v4571 + v4543)
  t105 = (v4421 - v4594)
  t106 = (v5006 - v4594)
  t107 = (v5066 + v5016)
  t108 = (v5440 - v4594)
  t109 = (v5479 + v5471)
  t110 = (v4594 + v3157)
  t111 = (v5521 + v5513)
  t112 = (v5565 - v5558)
  t113 = (v5575 + v5567)
  t114 = (v5585 | v4403)
  t115 = (v5618 | v5587)
  t116 = (v5658 * v5577)
  t117 = (v5669 - v5558)
  t118 = (v5671 - v5665)
  t119 = (v5689 + v5687)
  t120 = (v5665 + v5558)
  t121 = (v5707 + v5699)
  t122 = (v5770 >> 0x27)
  t123 = (v5779 - v5772)
  t124 = (v5781 * v5594)
  t125 = (v5789 + v5772)
  t126 = (v5901 - v5899)
  t127 = (v5934 ^ v5936)
  t128 = (v5938 - v5801)
  t129 = (v5967 * v5632)
  t130 = (v5997 ^ v5936)
  t131 = (v5999 - v5801)
  t132 = (v6017 - v5975)
  t133 = (v5801 + v5975)
  t134 = (v5880 ^ v5936)
  t135 = (v6047 - v5801)
  t136 = (v6065 - v5975)
  t137 = zext<?>(v6116)
  t138 = zext<?>(v6127)
  t139 = zext<?>(v6130)
  t140 = zext<?>(v6145)
  t141 = zext<?>(v6148)
  t142 = zext<?>(v6157)
  t143 = zext<?>(v6165)
  t144 = (v6182 >> 0x16)
  t145 = concat(0x0, ((v6203 == 0) ? 0x1 : 0x0))
  t146 = concat(0x0, (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6224)
  t148 = zext<?>(v6229)
  t149 = zext<?>(v6238)
  t150 = (v6239 << 0x16)
  t151 = (v6166 | v6249)
  t152 = zext<?>(v6263)
  t153 = zext<?>(v6274)
  t154 = zext<?>(v6282)
  t155 = (v5899 >> 0x2c)
  t156 = zext<?>(v6304)
  t157 = concat(0x0, ((v6325 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6329)
  t159 = concat(0x0, (((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6354)
  t161 = concat(0x0, ((v6381 == 0) ? 0x1 : 0x0))
  t162 = concat(0x0, ((v6381 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6387)
  t164 = zext<?>(v6395)
  t165 = zext<?>(v6403)
  t166 = zext<?>(v6412)
  t167 = zext<?>(v6421)
  t168 = (v6422 << 0x2c)
  t169 = (v6256 & v6437)
  t170 = (v6439 | v6430)
  t171 = (v6453 - v5801)
  t172 = (v6457 - v5975)
  t173 = (v6512 & v2831)
  t174 = (v6527 - v6520)
  t175 = (v6537 * v3175)
  t176 = (v6520 + v6541)
  t177 = (v6553 - v6545)
  t178 = (v6555 * v5587)
  t179 = (v6541 + v6563)
  t180 = (v6539 - v6567)
  t181 = zext<?>(v6583)
  t182 = zext<?>(v6593)
  t183 = zext<?>(v6601)
  t184 = zext<?>(v6610)
  t185 = zext<?>(v6613)
  t186 = (v6621 << 0x16)
  t187 = zext<?>(v6632)
  t188 = zext<?>(v6635)
  t189 = (v6636 | v6623)
  t190 = zext<?>(v6650)
  t191 = zext<?>(v6655)
  t192 = (v6545 + v6563)
  t193 = -(v6545)
  t194 = (v6679 - v6563)
  t195 = zext<?>(v6725)
  t196 = concat(0x0, (((~(v6743) & ~(v6747)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v6759)
  t198 = (v6643 & v6785)
  t199 = (v6787 - v6545)
  t200 = (v6760 << 0x2c)
  t201 = (v6794 + v6802)
  t202 = (v6809 - v6563)
  t203 = (v6868 ^ v6876)
  t204 = (v6878 - v6885)
  t205 = (v6455 - v6907)
  t206 = (v6940 - v6942)
  t207 = (v6961 * v6944)
  t208 = (v6942 + v6968)
  t209 = (v6980 - v6972)
  t210 = (v6944 - v6994)
  t211 = (v7010 - v6972)
  t212 = (v7311 * v3175)
  t213 = -(v7386)
  t214 = (v7533 & 0xffffffffffffff00)
  t215 = (v7535 - v7317)
  t216 = (v7542 + v7531)
  t217 = (v7550 * v7567)
  t218 = (v7560 - v7317)
  t219 = (v7573 - v7569)
  t220 = (v7591 + v7581)
  t221 = (v7313 + v7589)
  t222 = (v7303 - v7601)
  t223 = (v7617 - v7317)
  t224 = (v7317 + v7589)
  t225 = (v7619 - v7589)
  t226 = (v7744 * v7567)
  t227 = (v7758 - v7752)
  t228 = (v7780 - v7752)
  t229 = -(v7804)
  t230 = (v7893 - v7891)
  t231 = (v7903 + v7895)
  t232 = (v7905 * v7913)
  t233 = (v7919 - v7891)
  t234 = (v7921 - v7915)
  t235 = (v7939 + v7937)
  t236 = (v7891 + v3157)
  t237 = (v7949 + v7915)
  t238 = (v7971 + v7963)
  t239 = (v8000 * v7728)
  t240 = (v8002 + v8006)
  t241 = (v8002 - v8010)
  t242 = (v8014 + v8022)
  t243 = (v8024 * v7913)
  t244 = (v8014 - v8026)
  t245 = (v8030 + v8006)
  t246 = (v8022 + v8044)
  t247 = (v8006 + v8064)
  t248 = (v8092 + v8084)
  t249 = (v8010 + v3227)
  t250 = (v8106 + v8026)
  t251 = (v8146 + v5537)
  t252 = (v8162 + v8154)
  t253 = (v8348 * v8346)
  t254 = (v8354 >> 0x20)
  t255 = (v8363 >> 0x3c)
  t256 = (v8356 >> (zext<64>(extract<7:0>(v8365)) & 0x3f))
  t257 = (v8372 ^ v8350)
  t258 = (v8381 * v8346)
  t259 = (v8388 ^ v8344)
  t260 = (v8399 * v8392)
  t261 = -(v8401)
  t262 = (v8417 * v8392)
  t263 = -(v8419)
  t264 = (v8435 * v8392)
  t265 = -(v8437)
  t266 = (v8453 * v8392)
  t267 = (v8459 ^ v8344)
  t268 = (v8461 ^ v8455)
  t269 = (v8475 * v8392)
  t270 = (v8481 - v8477)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2247)
  t328 = extract<55:48>(v2247)
  t329 = extract<47:40>(v2247)
  t330 = extract<39:32>(v2247)
  t331 = extract<31:24>(v2247)
  t332 = extract<23:16>(v2247)
  t333 = extract<15:8>(v2247)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2831)
  t356 = extract<55:48>(v2831)
  t357 = extract<47:40>(v2831)
  t358 = extract<39:32>(v2831)
  t359 = extract<31:24>(v2831)
  t360 = extract<23:16>(v2831)
  t361 = extract<15:8>(v2831)
  t362 = extract<63:56>(v2930)
  t363 = extract<55:48>(v2930)
  t364 = extract<47:40>(v2930)
  t365 = extract<39:32>(v2930)
  t366 = extract<31:24>(v2930)
  t367 = extract<23:16>(v2930)
  t368 = extract<15:8>(v2930)
  t369 = (v3140 - v3147)
  t370 = (extract<31:0>(v3172) & extract<31:0>(v3087))
  t371 = extract<63:56>(v3175)
  t372 = extract<55:48>(v3175)
  t373 = extract<47:40>(v3175)
  t374 = extract<39:32>(v3175)
  t375 = extract<31:24>(v3174)
  t376 = extract<23:16>(v3174)
  t377 = extract<15:8>(v3174)
  t378 = extract<63:56>(v3202)
  t379 = extract<55:48>(v3202)
  t380 = extract<47:40>(v3202)
  t381 = extract<39:32>(v3202)
  t382 = extract<31:24>(v3202)
  t383 = extract<23:16>(v3202)
  t384 = extract<15:8>(v3202)
  t385 = extract<63:56>(v3227)
  t386 = extract<55:48>(v3227)
  t387 = extract<47:40>(v3227)
  t388 = extract<39:32>(v3227)
  t389 = extract<31:24>(v3227)
  t390 = extract<23:16>(v3227)
  t391 = extract<15:8>(v3227)
  t392 = extract<63:56>(v3246)
  t393 = extract<55:48>(v3246)
  t394 = extract<47:40>(v3246)
  t395 = extract<39:32>(v3246)
  t396 = extract<31:24>(v3246)
  t397 = extract<23:16>(v3246)
  t398 = extract<15:8>(v3246)
  t399 = extract<63:56>(v3259)
  t400 = extract<55:48>(v3259)
  t401 = extract<47:40>(v3259)
  t402 = extract<39:32>(v3259)
  t403 = extract<31:24>(v3259)
  t404 = extract<23:16>(v3259)
  t405 = extract<15:8>(v3259)
  t406 = extract<63:56>(v3272)
  t407 = extract<55:48>(v3272)
  t408 = extract<47:40>(v3272)
  t409 = extract<39:32>(v3272)
  t410 = extract<31:24>(v3272)
  t411 = extract<23:16>(v3272)
  t412 = extract<15:8>(v3272)
  t413 = extract<63:56>(v3285)
  t414 = extract<55:48>(v3285)
  t415 = extract<47:40>(v3285)
  t416 = extract<39:32>(v3285)
  t417 = extract<31:24>(v3285)
  t418 = extract<23:16>(v3285)
  t419 = extract<15:8>(v3285)
  t420 = extract<63:56>(v3298)
  t421 = extract<55:48>(v3298)
  t422 = extract<47:40>(v3298)
  t423 = extract<39:32>(v3298)
  t424 = extract<31:24>(v3298)
  t425 = extract<23:16>(v3298)
  t426 = extract<15:8>(v3298)
  t427 = extract<63:56>(v3313)
  t428 = extract<55:48>(v3313)
  t429 = extract<47:40>(v3313)
  t430 = extract<39:32>(v3313)
  t431 = extract<31:24>(v3313)
  t432 = extract<23:16>(v3313)
  t433 = extract<15:8>(v3313)
  t434 = extract<63:56>(v3339)
  t435 = extract<55:48>(v3339)
  t436 = extract<47:40>(v3339)
  t437 = extract<39:32>(v3339)
  t438 = extract<31:24>(v3339)
  t439 = extract<23:16>(v3339)
  t440 = extract<15:8>(v3339)
  t441 = extract<63:56>(v3352)
  t442 = extract<55:48>(v3352)
  t443 = extract<47:40>(v3352)
  t444 = extract<39:32>(v3352)
  t445 = extract<31:24>(v3352)
  t446 = extract<23:16>(v3352)
  t447 = extract<15:8>(v3352)
  t448 = extract<63:56>(v3980)
  t449 = extract<55:48>(v3980)
  t450 = extract<47:40>(v3980)
  t451 = extract<39:32>(v3980)
  t452 = extract<31:24>(v3980)
  t453 = extract<23:16>(v3980)
  t454 = extract<15:8>(v3980)
  t455 = extract<63:56>(v4065)
  t456 = extract<55:48>(v4065)
  t457 = extract<47:40>(v4065)
  t458 = extract<39:32>(v4065)
  t459 = extract<31:24>(v4065)
  t460 = extract<23:16>(v4065)
  t461 = extract<15:8>(v4065)
  t462 = (extract<31:0>(v4453) & 0x1)
  t463 = extract<63:56>(v4496)
  t464 = extract<55:48>(v4496)
  t465 = extract<47:40>(v4496)
  t466 = extract<39:32>(v4496)
  t467 = extract<31:24>(v4495)
  t468 = extract<23:16>(v4495)
  t469 = extract<15:8>(v4495)
  t470 = extract<63:56>(v4525)
  t471 = extract<55:48>(v4525)
  t472 = extract<47:40>(v4525)
  t473 = extract<39:32>(v4525)
  t474 = extract<31:24>(v4525)
  t475 = extract<23:16>(v4525)
  t476 = extract<15:8>(v4525)
  t477 = extract<63:56>(v5354)
  t478 = extract<55:48>(v5354)
  t479 = extract<47:40>(v5354)
  t480 = extract<39:32>(v5354)
  t481 = extract<31:24>(v5354)
  t482 = extract<23:16>(v5354)
  t483 = extract<15:8>(v5354)
  t484 = extract<63:56>(v5537)
  t485 = extract<55:48>(v5537)
  t486 = extract<47:40>(v5537)
  t487 = extract<39:32>(v5537)
  t488 = extract<31:24>(v5537)
  t489 = extract<23:16>(v5537)
  t490 = extract<15:8>(v5537)
  t491 = extract<63:56>(v5587)
  t492 = extract<55:48>(v5587)
  t493 = extract<47:40>(v5587)
  t494 = extract<39:32>(v5587)
  t495 = extract<31:24>(v5587)
  t496 = extract<23:16>(v5587)
  t497 = extract<15:8>(v5587)
  t498 = extract<63:56>(v5732)
  t499 = extract<55:48>(v5732)
  t500 = extract<47:40>(v5732)
  t501 = extract<39:32>(v5732)
  t502 = extract<31:24>(v5732)
  t503 = extract<23:16>(v5732)
  t504 = extract<15:8>(v5732)
  t505 = extract<63:56>(v5915)
  t506 = extract<55:48>(v5915)
  t507 = extract<47:40>(v5915)
  t508 = extract<39:32>(v5915)
  t509 = extract<31:24>(v5915)
  t510 = extract<23:16>(v5915)
  t511 = extract<15:8>(v5915)
  t512 = extract<63:56>(v5938)
  t513 = extract<55:48>(v5938)
  t514 = extract<47:40>(v5938)
  t515 = extract<39:32>(v5938)
  t516 = extract<31:24>(v5938)
  t517 = extract<23:16>(v5938)
  t518 = extract<15:8>(v5938)
  t519 = extract<63:56>(v5801)
  t520 = extract<55:48>(v5801)
  t521 = extract<47:40>(v5801)
  t522 = extract<39:32>(v5801)
  t523 = extract<31:24>(v5801)
  t524 = extract<23:16>(v5801)
  t525 = extract<15:8>(v5801)
  t526 = extract<63:56>(v5999)
  t527 = extract<55:48>(v5999)
  t528 = extract<47:40>(v5999)
  t529 = extract<39:32>(v5999)
  t530 = extract<31:24>(v5999)
  t531 = extract<23:16>(v5999)
  t532 = extract<15:8>(v5999)
  t533 = extract<63:56>(v6047)
  t534 = extract<55:48>(v6047)
  t535 = extract<47:40>(v6047)
  t536 = extract<39:32>(v6047)
  t537 = extract<31:24>(v6047)
  t538 = extract<23:16>(v6047)
  t539 = extract<15:8>(v6047)
  t540 = extract<63:56>(v6093)
  t541 = extract<55:48>(v6093)
  t542 = extract<47:40>(v6093)
  t543 = extract<39:32>(v6093)
  t544 = extract<31:24>(v6093)
  t545 = extract<23:16>(v6093)
  t546 = extract<15:8>(v6093)
  t547 = (0x400 - extract<31:0>(v5899))
  t548 = extract<31:0>(v5899)
  t549 = (v6127 & 0x3fffff)
  t550 = extract<31:24>(v6130)
  t551 = extract<23:16>(v6130)
  t552 = extract<15:8>(v6130)
  t553 = extract<7:0>(v6130)
  t554 = -(v6145)
  t555 = (v6148 & 0x3fffff)
  t556 = (v6116 & 0x3fffff)
  t557 = (v6157 - v6165)
  t558 = extract<31:0>((v6184 + v6205))
  t559 = (0x1800000 - v6224)
  t560 = (v6229 + extract<31:0>(v6222))
  t561 = -(v6224)
  t562 = (v6263 & 0x3fffff)
  t563 = (v6238 & 0x3fffff)
  t564 = (0x1800000 + extract<31:0>(v6222))
  t565 = (v6304 & 0x3fffff)
  t566 = (extract<31:0>(v6327) & extract<31:0>(v6222))
  t567 = (v6274 - v6282)
  t568 = (extract<31:0>(v6352) | v6329)
  t569 = (extract<31:0>(v6385) & extract<31:0>(v6205))
  t570 = (v6387 | extract<31:0>(v6383))
  t571 = (v6395 + extract<31:0>(v6297))
  t572 = (0x6 - v6403)
  t573 = (v6412 + v6354)
  t574 = (extract<31:0>(v6184) & 0x3ff)
  t575 = (v6583 | 0x1)
  t576 = -(v6593)
  t577 = extract<31:0>((v6584 + v6602))
  t578 = (v6610 + 0x1)
  t579 = extract<31:0>(v6630)
  t580 = (v6632 & 0x3fffff)
  t581 = extract<31:0>((0xffffffffffffffff + v6630))
  t582 = (v6650 & 0x3fffff)
  t583 = (v6655 - v6130)
  t584 = ((v6583 + 0x1) + zext<?>(v6717))
  t585 = (v6583 - v6725)
  t586 = (v6725 - v6613)
  t587 = (extract<31:0>(v6749) - zext<?>(v6753))
  t588 = extract<63:56>(v6768)
  t589 = extract<55:48>(v6768)
  t590 = extract<47:40>(v6768)
  t591 = extract<39:32>(v6768)
  t592 = extract<31:24>(v6768)
  t593 = extract<23:16>(v6768)
  t594 = extract<15:8>(v6768)
  t595 = extract<63:56>(v7086)
  t596 = extract<55:48>(v7086)
  t597 = extract<47:40>(v7086)
  t598 = extract<39:32>(v7086)
  t599 = extract<31:24>(v7086)
  t600 = extract<23:16>(v7086)
  t601 = extract<15:8>(v7086)
  t602 = extract<63:56>(v7424)
  t603 = extract<55:48>(v7424)
  t604 = extract<47:40>(v7424)
  t605 = extract<39:32>(v7424)
  t606 = extract<31:24>(v7424)
  t607 = extract<23:16>(v7424)
  t608 = extract<15:8>(v7424)
  t609 = extract<63:56>(v7437)
  t610 = extract<55:48>(v7437)
  t611 = extract<47:40>(v7437)
  t612 = extract<39:32>(v7437)
  t613 = extract<31:24>(v7437)
  t614 = extract<23:16>(v7437)
  t615 = extract<15:8>(v7437)
  t616 = extract<63:56>(v7450)
  t617 = extract<55:48>(v7450)
  t618 = extract<47:40>(v7450)
  t619 = extract<39:32>(v7450)
  t620 = extract<31:24>(v7450)
  t621 = extract<23:16>(v7450)
  t622 = extract<15:8>(v7450)
  t623 = extract<63:56>(v6493)
  t624 = extract<55:48>(v6493)
  t625 = extract<47:40>(v6493)
  t626 = extract<39:32>(v6493)
  t627 = extract<31:24>(v6493)
  t628 = extract<23:16>(v6493)
  t629 = extract<15:8>(v6493)
  t630 = extract<63:56>(v6847)
  t631 = extract<55:48>(v6847)
  t632 = extract<47:40>(v6847)
  t633 = extract<39:32>(v6847)
  t634 = extract<31:24>(v6847)
  t635 = extract<23:16>(v6847)
  t636 = extract<15:8>(v6847)
  t637 = extract<63:56>(v7400)
  t638 = extract<55:48>(v7400)
  t639 = extract<47:40>(v7400)
  t640 = extract<39:32>(v7400)
  t641 = extract<31:24>(v7400)
  t642 = extract<23:16>(v7400)
  t643 = extract<15:8>(v7400)
  t644 = extract<63:56>(v6899)
  t645 = extract<55:48>(v6899)
  t646 = extract<47:40>(v6899)
  t647 = extract<39:32>(v6899)
  t648 = extract<31:24>(v6899)
  t649 = extract<23:16>(v6899)
  t650 = extract<15:8>(v6899)
  t651 = extract<63:56>(v7518)
  t652 = extract<55:48>(v7518)
  t653 = extract<47:40>(v7518)
  t654 = extract<39:32>(v7518)
  t655 = extract<31:24>(v7518)
  t656 = extract<23:16>(v7518)
  t657 = extract<15:8>(v7518)
  t658 = extract<63:56>(v7695)
  t659 = extract<55:48>(v7695)
  t660 = extract<47:40>(v7695)
  t661 = extract<39:32>(v7695)
  t662 = extract<31:24>(v7695)
  t663 = extract<23:16>(v7695)
  t664 = extract<15:8>(v7695)
  t665 = extract<63:56>(v7872)
  t666 = extract<55:48>(v7872)
  t667 = extract<47:40>(v7872)
  t668 = extract<39:32>(v7872)
  t669 = extract<31:24>(v7872)
  t670 = extract<23:16>(v7872)
  t671 = extract<15:8>(v7872)
  t672 = extract<63:56>(v7981)
  t673 = extract<55:48>(v7981)
  t674 = extract<47:40>(v7981)
  t675 = extract<39:32>(v7981)
  t676 = extract<31:24>(v7981)
  t677 = extract<23:16>(v7981)
  t678 = extract<15:8>(v7981)
  t679 = extract<63:56>(v8220)
  t680 = extract<55:48>(v8220)
  t681 = extract<47:40>(v8220)
  t682 = extract<39:32>(v8220)
  t683 = extract<31:24>(v8220)
  t684 = extract<23:16>(v8220)
  t685 = extract<15:8>(v8220)
  t686 = extract<63:56>(v8224)
  t687 = extract<55:48>(v8224)
  t688 = extract<47:40>(v8224)
  t689 = extract<39:32>(v8224)
  t690 = extract<31:24>(v8224)
  t691 = extract<23:16>(v8224)
  t692 = extract<15:8>(v8224)
  t693 = extract<63:56>(v8240)
  t694 = extract<55:48>(v8240)
  t695 = extract<47:40>(v8240)
  t696 = extract<39:32>(v8240)
  t697 = extract<31:24>(v8240)
  t698 = extract<23:16>(v8240)
  t699 = extract<15:8>(v8240)
  t700 = extract<63:56>(v8198)
  t701 = extract<55:48>(v8198)
  t702 = extract<47:40>(v8198)
  t703 = extract<39:32>(v8198)
  t704 = extract<31:24>(v8198)
  t705 = extract<23:16>(v8198)
  t706 = extract<15:8>(v8198)
  t707 = extract<63:56>(v8232)
  t708 = extract<55:48>(v8232)
  t709 = extract<47:40>(v8232)
  t710 = extract<39:32>(v8232)
  t711 = extract<31:24>(v8232)
  t712 = extract<23:16>(v8232)
  t713 = extract<15:8>(v8232)
  t714 = extract<7:0>(v8477)
  t715 = (0x2 * extract<7:0>(v8477))
  t716 = (0x3 * extract<7:0>(v8477))
  t717 = (0x4 * extract<7:0>(v8477))
  t718 = (0x5 * extract<7:0>(v8477))
  t719 = (0x6 * extract<7:0>(v8477))
  t720 = (0x7 * extract<7:0>(v8477))
  t721 = (0x8 * extract<7:0>(v8477))
  t722 = (0x9 * extract<7:0>(v8477))
  t723 = (0xa * extract<7:0>(v8477))
  t724 = (0xb * extract<7:0>(v8477))
  t725 = (0xc * extract<7:0>(v8477))
  t726 = (0xd * extract<7:0>(v8477))
  t727 = (0xe * extract<7:0>(v8477))
  t728 = (0xf * extract<7:0>(v8477))
  t729 = (0x10 * extract<7:0>(v8477))
  t730 = (0x11 * extract<7:0>(v8477))
  t731 = (0x12 * extract<7:0>(v8477))
  t732 = (0x13 * extract<7:0>(v8477))
  t733 = (0x14 * extract<7:0>(v8477))
  t734 = (0x15 * extract<7:0>(v8477))
  t735 = (0x16 * extract<7:0>(v8477))
  t736 = (0x17 * extract<7:0>(v8477))
  t737 = (0x18 * extract<7:0>(v8477))
  t738 = (0x19 * extract<7:0>(v8477))
  t739 = (0x1a * extract<7:0>(v8477))
  t740 = (0x1b * extract<7:0>(v8477))
  t741 = (0x1c * extract<7:0>(v8477))
  t742 = (0x1d * extract<7:0>(v8477))
  t743 = (0x1e * extract<7:0>(v8477))
  t744 = (0x1f * extract<7:0>(v8477))
  t745 = (0x20 * extract<7:0>(v8477))
  t746 = (0x21 * extract<7:0>(v8477))
  t747 = (0x22 * extract<7:0>(v8477))
  t748 = (0x23 * extract<7:0>(v8477))
  t749 = (0x24 * extract<7:0>(v8477))
  t750 = (0x25 * extract<7:0>(v8477))
  t751 = (0x26 * extract<7:0>(v8477))
  t752 = (0x27 * extract<7:0>(v8477))
  t753 = (0x28 * extract<7:0>(v8477))
  t754 = (0x29 * extract<7:0>(v8477))
  t755 = (0x2a * extract<7:0>(v8477))
  t756 = (0x2b * extract<7:0>(v8477))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a78301: mov rax, qword ptr [r12]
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

    // 0x180e7f0e9: imul rdx, rsi
    rdx = v2839;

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

    // 0x180e7f2ca: imul rax, r15
    rax = v3430;

    // 0x180e7f2f3: mov rdi, rbx
    rdi = v2794;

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

    // 0x180e7f60b: imul r14, rdx
    r14 = v4425;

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

    // 0x180e7f63f: and esi, edi
    rsi = t96;

    // 0x180e7f645: xor rdx, r12
    rdx = t97;

    // 0x180e7f648: imul rdx, rbx
    rdx = t98;

    // 0x180e7f64c: xor rdx, rax
    rdx = t99;

    // 0x180e7f656: add r14, r15
    r14 = t100;

    // 0x180e7f659: mov rcx, rdx
    rcx = v4525;

    // 0x180e7f65c: sub rcx, r14
    rcx = t101;

    // 0x180e7f669: add rdi, rcx
    rdi = t102;

    // 0x180e7f66c: imul rdi, rsi
    rdi = t103;

    // 0x180e7f682: add rdi, r14
    rdi = t104;

    // 0x180e7f68f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3365;

    // 0x180e7f696: mov r12, rdx
    r12 = v4604;

    // 0x180e7f699: xor r12, r15
    r12 = v4602;

    // 0x180e7f6a0: mov rcx, r12
    rcx = v4615;

    // 0x180e7f6a7: mov rsi, r12
    rsi = v4615;

    // 0x180e7f6bb: mov r14, rdx
    r14 = v4604;

    // 0x180e7f6be: xor r14, r13
    r14 = v4644;

    // 0x180e7f6c5: mov rcx, r14
    rcx = v4655;

    // 0x180e7f6cc: mov rax, r14
    rax = v4655;

    // 0x180e7f6fe: mov r14, rdx
    r14 = v4604;

    // 0x180e7f701: xor r14, rsi
    r14 = v4722;

    // 0x180e7f708: mov rcx, r14
    rcx = v4733;

    // 0x180e7f70f: mov r12, r14
    r12 = v4733;

    // 0x180e7f740: sub r8, rdi
    r8 = t105;

    // 0x180e7f743: mov rsi, r8
    rsi = v4811;

    // 0x180e7f75b: mov r12, rdx
    r12 = v4604;

    // 0x180e7f75e: xor r12, r15
    r12 = v4834;

    // 0x180e7f765: mov rcx, r12
    rcx = v4845;

    // 0x180e7f76c: mov r13, r12
    r13 = v4845;

    // 0x180e7f793: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3438;

    // 0x180e7f79b: mov r9, qword ptr [rbp - 0x18]
    r9 = v3785;

    // 0x180e7f7b4: mov r11, rdx
    r11 = v4604;

    // 0x180e7f7b7: xor r11, r9
    r11 = v4928;

    // 0x180e7f7be: mov rcx, r11
    rcx = v4939;

    // 0x180e7f7c5: mov rdx, r11
    rdx = v4939;

    // 0x180e7f7d2: mov r13, r14
    r13 = v4968;

    // 0x180e7f7e6: mov r9, rdx
    r9 = v4988;

    // 0x180e7f7e9: sub r9, rdi
    r9 = t106;

    // 0x180e7f7ec: sub r9, rsi
    r9 = v5008;

    // 0x180e7f7f9: mov rdx, r15
    rdx = v4922;

    // 0x180e7f7fc: mov r14, r15
    r14 = v4922;

    // 0x180e7f7ff: xor r14, r11
    r14 = v5024;

    // 0x180e7f806: mov rcx, r14
    rcx = v5037;

    // 0x180e7f80d: mov rbx, r14
    rbx = v5037;

    // 0x180e7f821: add rax, r9
    rax = t107;

    // 0x180e7f835: mov r14, r15
    r14 = v4922;

    // 0x180e7f838: xor r14, r11
    r14 = v5087;

    // 0x180e7f83f: mov rcx, r14
    rcx = v5098;

    // 0x180e7f846: mov r9, r14
    r9 = v5098;

    // 0x180e7f875: xor r15, r14
    r15 = v5154;

    // 0x180e7f87c: mov rcx, r15
    rcx = v5174;

    // 0x180e7f883: mov rbx, r15
    rbx = v5174;

    // 0x180e7f8a1: mov r15, rdx
    r15 = v5026;

    // 0x180e7f8a4: xor r15, r14
    r15 = v5221;

    // 0x180e7f8ab: mov rcx, r15
    rcx = v5232;

    // 0x180e7f8b2: mov r12, r15
    r12 = v5232;

    // 0x180e7f8e7: mov r11, qword ptr [rbp - 0x58]
    r11 = v3470;

    // 0x180e7f8ee: mov r15, r10
    r15 = v4397;

    // 0x180e7f8f4: sub r8, rsi
    r8 = v4811;

    // 0x180e7f8f7: sub r8, rax
    r8 = v5321;

    // 0x180e7f901: mov rbx, rdx
    rbx = v5337;

    // 0x180e7f90e: mov r14, qword ptr [rbp - 0x78]
    r14 = v3980;

    // 0x180e7f912: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4353;

    // 0x180e7f928: mov r10, rcx
    r10 = v5380;

    // 0x180e7f935: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3565;

    // 0x180e7f93c: xor r9, rdx
    r9 = v5389;

    // 0x180e7f943: mov rcx, r9
    rcx = v5400;

    // 0x180e7f94a: mov r11, r9
    r11 = v5400;

    // 0x180e7f95f: sub r11, rdi
    r11 = t108;

    // 0x180e7f962: sub r11, rsi
    r11 = v5447;

    // 0x180e7f965: sub r11, rax
    r11 = v5455;

    // 0x180e7f968: sub r11, r8
    r11 = v5463;

    // 0x180e7f975: add rcx, r11
    rcx = t109;

    // 0x180e7f978: add rdi, qword ptr [rbp - 0xe0]
    rdi = t110;

    // 0x180e7f97f: add rdi, rsi
    rdi = v5489;

    // 0x180e7f982: add rdi, rax
    rdi = v5497;

    // 0x180e7f985: add rdi, r8
    rdi = v5505;

    // 0x180e7f992: add rax, rdi
    rax = t111;

    // 0x180e7f995: mov r11, r10
    r11 = v5387;

    // 0x180e7f99c: add rax, rcx
    rax = v5523;

    // 0x180e7f9b0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3246;

    // 0x180e7f9b4: sub rdx, rax
    rdx = t112;

    // 0x180e7f9c1: add rcx, rdx
    rcx = t113;

    // 0x180e7f9c4: mov r8, qword ptr [rbp - 0x20]
    r8 = v4496;

    // 0x180e7f9c8: or r8, qword ptr [rbp - 0xd0]
    r8 = t114;

    // 0x180e7f9cf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3175;

    // 0x180e7f9d3: mov rdx, rsi
    rdx = v5594;

    // 0x180e7f9d6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4798;

    // 0x180e7f9dd: or rdx, rdi
    rdx = v5596;

    // 0x180e7f9e4: or rdx, rbx
    rdx = v5600;

    // 0x180e7f9e7: or rdx, r8
    rdx = t115;

    // 0x180e7f9ea: mov r10, r8
    r10 = v5587;

    // 0x180e7f9f1: mov r8, r13
    r8 = v4975;

    // 0x180e7f9fb: or rdx, r13
    rdx = v5625;

    // 0x180e7f9fe: imul rdx, rcx
    rdx = t116;

    // 0x180e7fa02: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3202;

    // 0x180e7fa06: sub rcx, rax
    rcx = t117;

    // 0x180e7fa09: sub rcx, rdx
    rcx = t118;

    // 0x180e7fa0c: mov r9, rcx
    r9 = v5679;

    // 0x180e7fa19: add rcx, r9
    rcx = t119;

    // 0x180e7fa1c: add rdx, rax
    rdx = t120;

    // 0x180e7fa29: add rax, rdx
    rax = t121;

    // 0x180e7fa34: add rax, rcx
    rax = v5709;

    // 0x180e7fa3e: mov rdx, r15
    rdx = v5312;

    // 0x180e7fa49: mov rax, qword ptr [rbp - 0xc0]
    rax = v2831;

    // 0x180e7fa50: shr rax, cl
    rax = t122;

    // 0x180e7fa53: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3259;

    // 0x180e7fa5a: sub rcx, rax
    rcx = t123;

    // 0x180e7fa5d: imul rcx, rsi
    rcx = t124;

    // 0x180e7fa61: add rcx, rax
    rcx = t125;

    // 0x180e7fa64: mov r15, rcx
    r15 = v5793;

    // 0x180e7fa71: mov rcx, rdx
    rcx = v5751;

    // 0x180e7fa95: mov r9, rcx
    r9 = v5805;

    // 0x180e7faa5: mov rsi, rcx
    rsi = v5848;

    // 0x180e7faca: mov r9, qword ptr [rbp - 0x70]
    r9 = v2930;

    // 0x180e7face: mov rcx, r14
    rcx = v5354;

    // 0x180e7fad1: sub rcx, r9
    rcx = t126;

    // 0x180e7fad8: add rcx, r9
    rcx = v5899;

    // 0x180e7fadf: mov r13, rdx
    r13 = v5816;

    // 0x180e7fae2: mov rax, qword ptr [rbp - 0x50]
    rax = v3339;

    // 0x180e7fae6: xor r13, rax
    r13 = t127;

    // 0x180e7faf7: sub r13, r15
    r13 = t128;

    // 0x180e7fafa: imul r13, r10
    r13 = t129;

    // 0x180e7fafe: or r8, rdi
    r8 = v5598;

    // 0x180e7fb05: mov r10, rsi
    r10 = v5856;

    // 0x180e7fb08: xor r10, rax
    r10 = t130;

    // 0x180e7fb12: sub r10, r15
    r10 = t131;

    // 0x180e7fb15: sub r10, r13
    r10 = t132;

    // 0x180e7fb1c: lea rcx, [r15 + r13]
    rcx = t133;

    // 0x180e7fb20: add rcx, r10
    rcx = v6037;

    // 0x180e7fb23: xor r12, rax
    r12 = t134;

    // 0x180e7fb2d: sub r12, r15
    r12 = t135;

    // 0x180e7fb30: sub r12, r13
    r12 = t136;

    // 0x180e7fb33: sub r12, r10
    r12 = v6073;

    // 0x180e7fb3a: add rcx, r12
    rcx = v6039;

    // 0x180e7fb44: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3326;

    // 0x180e7fb4e: sub r8d, r9d
    r8 = t137;

    // 0x180e7fb56: mov eax, r9d
    rax = t138;

    // 0x180e7fb59: and eax, edx
    rax = t139;

    // 0x180e7fb61: mov eax, r9d
    rax = t140;

    // 0x180e7fb64: neg eax
    rax = t141;

    // 0x180e7fb66: and eax, edx
    rax = t142;

    // 0x180e7fb68: and r8d, edx
    r8 = t143;

    // 0x180e7fb6b: mov rsi, rcx
    rsi = v6112;

    // 0x180e7fb72: mov r14, r9
    r14 = v5899;

    // 0x180e7fb75: shr r14, 0x16
    r14 = t144;

    // 0x180e7fb7e: setne r11b
    r11 = t145;

    // 0x180e7fb87: seta dil
    rdi = t146;

    // 0x180e7fb8b: lea edx, [r14 + r11]
    rdx = t147;

    // 0x180e7fb91: sub eax, edx
    rax = t148;

    // 0x180e7fb93: add eax, edi
    rax = t149;

    // 0x180e7fb95: mov ebx, eax
    rbx = t149;

    // 0x180e7fb97: shl rax, 0x16
    rax = t150;

    // 0x180e7fb9b: or r8, rax
    r8 = t151;

    // 0x180e7fb9e: neg edx
    rdx = t152;

    // 0x180e7fba5: and edx, eax
    rdx = t153;

    // 0x180e7fba7: and ebx, eax
    rbx = t154;

    // 0x180e7fbad: shr r9, 0x2c
    r9 = t155;

    // 0x180e7fbb1: add esi, edi
    rsi = t156;

    // 0x180e7fbbb: sete al
    rax = t157;

    // 0x180e7fbbe: and eax, edi
    rax = t158;

    // 0x180e7fbc4: seta sil
    rsi = t159;

    // 0x180e7fbc8: or esi, eax
    rsi = t160;

    // 0x180e7fbd0: setne al
    rax = t161;

    // 0x180e7fbd3: sete dil
    rdi = t162;

    // 0x180e7fbd7: and edi, r11d
    rdi = t163;

    // 0x180e7fbda: or edi, eax
    rdi = t164;

    // 0x180e7fbdc: add edi, r9d
    rdi = t165;

    // 0x180e7fbdf: sub ecx, edi
    rcx = t166;

    // 0x180e7fbe1: add ecx, esi
    rcx = t167;

    // 0x180e7fbe3: shl rcx, 0x2c
    rcx = t168;

    // 0x180e7fbf1: and r8, rax
    r8 = t169;

    // 0x180e7fbf4: or r8, rcx
    r8 = t170;

    // 0x180e7fbf7: mov rdx, r8
    rdx = v6446;

    // 0x180e7fbfa: mov r15, r8
    r15 = v6446;

    // 0x180e7fbfd: sub rdx, qword ptr [rbp - 0x90]
    rdx = t171;

    // 0x180e7fc04: sub rdx, r13
    rdx = t172;

    // 0x180e7fc07: sub rdx, r10
    rdx = v6465;

    // 0x180e7fc0a: sub rdx, r12
    rdx = v6473;

    // 0x180e7fc12: add rdx, qword ptr [rbp - 0xe8]
    rdx = v6093;

    // 0x180e7fc34: and rcx, qword ptr [rbp - 0xc0]
    rcx = t173;

    // 0x180e7fc3b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3272;

    // 0x180e7fc42: sub rsi, rcx
    rsi = t174;

    // 0x180e7fc45: mov rax, rsi
    rax = v6529;

    // 0x180e7fc48: mov r10, rsi
    r10 = v6529;

    // 0x180e7fc4b: imul rax, qword ptr [rbp - 0x30]
    rax = t175;

    // 0x180e7fc50: add rcx, rax
    rcx = t176;

    // 0x180e7fc53: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3298;

    // 0x180e7fc5a: sub rsi, rcx
    rsi = t177;

    // 0x180e7fc5d: imul rsi, qword ptr [rbp - 0x38]
    rsi = t178;

    // 0x180e7fc62: add rax, rsi
    rax = t179;

    // 0x180e7fc65: sub r10, rax
    r10 = t180;

    // 0x180e7fc68: and r14d, 0x3ff
    r14 = t181;

    // 0x180e7fc6f: mov eax, r14d
    rax = t181;

    // 0x180e7fc72: or eax, 1
    rax = t182;

    // 0x180e7fc75: neg eax
    rax = t183;

    // 0x180e7fc77: lea r8d, [r14 + rax]
    r8 = t184;

    // 0x180e7fc7b: inc r8d
    r8 = t185;

    // 0x180e7fc7e: mov rax, r8
    rax = v6614;

    // 0x180e7fc81: shl rax, 0x16
    rax = t186;

    // 0x180e7fc85: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2930;

    // 0x180e7fc89: mov r13d, edi
    r13 = t187;

    // 0x180e7fc8c: and r13d, 0x3fffff
    r13 = t188;

    // 0x180e7fc93: or r13, rax
    r13 = t189;

    // 0x180e7fc96: lea ebx, [rdi - 1]
    rbx = t190;

    // 0x180e7fc9e: and ebx, eax
    rbx = t191;

    // 0x180e7fca5: lea rax, [rcx + rsi]
    rax = t192;

    // 0x180e7fca9: add rax, r10
    rax = v6667;

    // 0x180e7fcac: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4922;

    // 0x180e7fcb0: sub rdi, rcx
    rdi = t193;

    // 0x180e7fcb3: sub rdi, rsi
    rdi = t194;

    // 0x180e7fcb6: sub rdi, r10
    rdi = v6687;

    // 0x180e7fcbe: add rax, rdi
    rax = v6669;

    // 0x180e7fcc7: mov ebx, r14d
    rbx = t181;

    // 0x180e7fcca: adc ebx, 1
    rbx = t195;

    // 0x180e7fcd3: seta r9b
    r9 = t196;

    // 0x180e7fcda: sbb r9d, 0
    r9 = t197;

    // 0x180e7fcde: mov r8, qword ptr [rbp - 0x138]
    r8 = v3285;

    // 0x180e7fcec: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4368;

    // 0x180e7fd01: and r13, r8
    r13 = t198;

    // 0x180e7fd04: sub r13, rcx
    r13 = t199;

    // 0x180e7fd07: shl r9, 0x2c
    r9 = t200;

    // 0x180e7fd0b: add r13, r9
    r13 = t201;

    // 0x180e7fd0e: sub r13, rsi
    r13 = t202;

    // 0x180e7fd11: sub r13, r10
    r13 = v6817;

    // 0x180e7fd14: sub r13, rdi
    r13 = v6825;

    // 0x180e7fd17: mov r8, qword ptr [rbp - 0x10]
    r8 = v5531;

    // 0x180e7fd1f: add r13, rax
    r13 = v6707;

    // 0x180e7fd2c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x180e7fd40: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3339;

    // 0x180e7fd44: xor r14, rdi
    r14 = t203;

    // 0x180e7fd47: mov rax, qword ptr [rbp - 0x140]
    rax = v3313;

    // 0x180e7fd4e: sub r14, rax
    r14 = t204;

    // 0x180e7fd55: add r14, rax
    r14 = v6885;

    // 0x180e7fd58: mov rax, qword ptr [rbp - 0xb8]
    rax = v3326;

    // 0x180e7fd5f: sub r15, rax
    r15 = t205;

    // 0x180e7fd66: add r15, rax
    r15 = v6907;

    // 0x180e7fd70: mov rsi, rdi
    rsi = v6876;

    // 0x180e7fd73: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5938;

    // 0x180e7fd7a: sub rsi, rcx
    rsi = t206;

    // 0x180e7fd83: or rax, qword ptr [rbp - 0x20]
    rax = v4496;

    // 0x180e7fd87: imul rax, rsi
    rax = t207;

    // 0x180e7fd8b: add rcx, rax
    rcx = t208;

    // 0x180e7fd8e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5999;

    // 0x180e7fd95: sub rdi, rcx
    rdi = t209;

    // 0x180e7fda0: add rax, rdi
    rax = v6968;

    // 0x180e7fda3: sub rsi, rax
    rsi = t210;

    // 0x180e7fda6: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6047;

    // 0x180e7fdad: sub r9, rcx
    r9 = t211;

    // 0x180e7fdb0: lea rax, [rcx + rdi]
    rax = v6972;

    // 0x180e7fdb4: sub r9, rdi
    r9 = v7012;

    // 0x180e7fdb7: mov rcx, rsi
    rcx = v7002;

    // 0x180e7fdc2: add rax, rcx
    rax = v7020;

    // 0x180e7fdc5: sub r9, rcx
    r9 = v7022;

    // 0x180e7fdc8: sub rsi, rcx
    rsi = v7002;

    // 0x180e7fdd0: add rax, r9
    rax = v7036;

    // 0x180e7fdd3: mov rcx, rsi
    rcx = v7052;

    // 0x180e7fdd6: sub rcx, r9
    rcx = v7072;

    // 0x180e7fddd: add rcx, rax
    rcx = v7064;

    // 0x180e7fdee: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3565;

    // 0x180e7fdf5: mov rsi, r12
    rsi = v7107;

    // 0x180e7fdf8: xor rsi, rax
    rsi = v7105;

    // 0x180e7fdff: mov rcx, rsi
    rcx = v7118;

    // 0x180e7fe06: mov rdi, rsi
    rdi = v7118;

    // 0x180e7fe1d: mov r9, r12
    r9 = v7107;

    // 0x180e7fe20: xor r9, r8
    r9 = v7154;

    // 0x180e7fe27: mov rcx, r9
    rcx = v7165;

    // 0x180e7fe2e: mov rsi, r9
    rsi = v7165;

    // 0x180e7fe50: mov r8, r12
    r8 = v7107;

    // 0x180e7fe53: xor r8, rax
    r8 = v7216;

    // 0x180e7fe5a: mov rcx, r8
    rcx = v7227;

    // 0x180e7fe61: mov r9, r8
    r9 = v7227;

    // 0x180e7fe8f: or rax, rcx
    rax = v7258;

    // 0x180e7fe92: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3352;

    // 0x180e7fe99: mov rsi, rbx
    rsi = v7299;

    // 0x180e7fe9c: sub rsi, r12
    rsi = v7301;

    // 0x180e7fe9f: mov r10, rsi
    r10 = v7303;

    // 0x180e7fea2: imul r10, qword ptr [rbp - 0x30]
    r10 = t212;

    // 0x180e7fea7: lea r8, [r10 + r12]
    r8 = v7313;

    // 0x180e7feb5: xor r12, r9
    r12 = v7319;

    // 0x180e7febc: mov rcx, r12
    rcx = v7328;

    // 0x180e7fec3: mov r11, r12
    r11 = v7328;

    // 0x180e7fee4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4922;

    // 0x180e7fee8: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3298;

    // 0x180e7feef: sub rdi, r11
    rdi = t213;

    // 0x180e7fef7: add rdi, r11
    rdi = v7386;

    // 0x180e7fefd: or rcx, rax
    rcx = v7292;

    // 0x180e7ff00: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x180e7ff07: mov rax, qword ptr [rbp - 0x48]
    rax = v5537;

    // 0x180e7ff0f: mov rax, qword ptr [rbp - 0x78]
    rax = v5915;

    // 0x180e7ff18: mov rax, qword ptr [rbp - 0x108]
    rax = v5732;

    // 0x180e7ff49: mov rax, qword ptr [rbp - 0x50]
    rax = v7086;

    // 0x180e7ff59: mov rcx, rbx
    rcx = v7299;

    // 0x180e7ff5c: and rcx, 0xffffffffffffff00
    rcx = t214;

    // 0x180e7ff63: sub rcx, r8
    rcx = t215;

    // 0x180e7ff66: add rcx, r9
    rcx = t216;

    // 0x180e7ff77: mov r9, qword ptr [rbp - 0x38]
    r9 = v5587;

    // 0x180e7ff7b: imul rcx, r9
    rcx = t217;

    // 0x180e7ff7f: sub rax, r8
    rax = t218;

    // 0x180e7ff82: sub rax, rcx
    rax = t219;

    // 0x180e7ff85: mov rdi, rcx
    rdi = v7569;

    // 0x180e7ff92: add rcx, rax
    rcx = t220;

    // 0x180e7ff95: add r10, rdi
    r10 = t221;

    // 0x180e7ff98: sub rsi, r10
    rsi = t222;

    // 0x180e7ff9b: mov rdx, r11
    rdx = v7386;

    // 0x180e7ff9e: sub rdx, r8
    rdx = t223;

    // 0x180e7ffa1: lea rax, [r8 + rdi]
    rax = t224;

    // 0x180e7ffa5: sub rdx, rdi
    rdx = t225;

    // 0x180e7ffa8: mov r11, qword ptr [rbp - 0x40]
    r11 = v5979;

    // 0x180e7ffb0: add rax, rcx
    rax = v7627;

    // 0x180e7ffb3: sub rsi, rcx
    rsi = v7609;

    // 0x180e7ffb6: sub rdx, rcx
    rdx = v7629;

    // 0x180e7ffb9: mov r10, qword ptr [rbp - 0x80]
    r10 = v5343;

    // 0x180e7ffc1: add rax, rsi
    rax = v7643;

    // 0x180e7ffc4: sub rdx, rsi
    rdx = v7659;

    // 0x180e7ffc7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5531;

    // 0x180e7ffcf: add rdx, rax
    rdx = v7673;

    // 0x180e7ffda: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3365;

    // 0x180e7ffe1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4922;

    // 0x180e7ffe5: sub rdx, rcx
    rdx = v7714;

    // 0x180e7ffe8: mov rax, rdx
    rax = v7718;

    // 0x180e7ffeb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3175;

    // 0x180e7fff3: add rcx, rax
    rcx = v7730;

    // 0x180e7fff6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5816;

    // 0x180e7fffa: sub rsi, rcx
    rsi = v7742;

    // 0x180e7fffd: imul rsi, r9
    rsi = t226;

    // 0x180e80001: mov r8, qword ptr [rbp - 0x60]
    r8 = v5848;

    // 0x180e80005: sub r8, rcx
    r8 = v7756;

    // 0x180e80008: sub r8, rsi
    r8 = t227;

    // 0x180e8000f: mov r9, qword ptr [rbp - 0x58]
    r9 = v5880;

    // 0x180e80013: sub r9, rcx
    r9 = v7778;

    // 0x180e80016: add rcx, rsi
    rcx = v7752;

    // 0x180e80019: sub r9, rsi
    r9 = t228;

    // 0x180e8001c: add rsi, rax
    rsi = v7752;

    // 0x180e8001f: mov rax, rdx
    rax = v7718;

    // 0x180e80022: sub rax, rsi
    rax = t229;

    // 0x180e80025: add rcx, r8
    rcx = v7788;

    // 0x180e80028: mov rdx, r9
    rdx = v7796;

    // 0x180e8002b: sub rdx, r8
    rdx = v7830;

    // 0x180e8002e: sub rax, r8
    rax = v7814;

    // 0x180e80035: add rcx, rdx
    rcx = v7822;

    // 0x180e80038: sub rax, rdx
    rax = v7840;

    // 0x180e8003f: add rax, rcx
    rax = v7852;

    // 0x180e8004a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4065;

    // 0x180e80051: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4525;

    // 0x180e80058: sub rcx, rdx
    rcx = t230;

    // 0x180e80065: add rax, rcx
    rax = t231;

    // 0x180e80068: mov r8, qword ptr [rbp - 0x20]
    r8 = v4496;

    // 0x180e8006c: imul rax, r8
    rax = t232;

    // 0x180e80070: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4988;

    // 0x180e80077: sub rcx, rdx
    rcx = t233;

    // 0x180e8007a: sub rcx, rax
    rcx = t234;

    // 0x180e8007d: mov rsi, rcx
    rsi = v7929;

    // 0x180e8008a: add rcx, rsi
    rcx = t235;

    // 0x180e8008d: add rdx, qword ptr [rbp - 0xe0]
    rdx = t236;

    // 0x180e80094: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4975;

    // 0x180e8009f: add rdx, rax
    rdx = t237;

    // 0x180e800ac: add rax, rdx
    rax = t238;

    // 0x180e800af: add rax, rcx
    rax = v7973;

    // 0x180e800c4: imul rsi, rdi
    rsi = t239;

    // 0x180e800d2: lea rax, [rsi + rcx]
    rax = t240;

    // 0x180e800d6: imul rax, qword ptr [rbp - 0xd0]
    rax = v8008;

    // 0x180e800de: sub rsi, rax
    rsi = t241;

    // 0x180e800eb: lea rdi, [rsi + rdx]
    rdi = t242;

    // 0x180e800ef: imul rdi, r8
    rdi = t243;

    // 0x180e800f3: sub rsi, rdi
    rsi = t244;

    // 0x180e800f6: lea r8, [rsi + rcx]
    r8 = t245;

    // 0x180e80102: sub rsi, r8
    rsi = v8030;

    // 0x180e80105: add rdx, rsi
    rdx = t246;

    // 0x180e8010c: sub rsi, rdx
    rsi = v8044;

    // 0x180e8010f: add rcx, rsi
    rcx = t247;

    // 0x180e80116: sub rsi, rcx
    rsi = v8064;

    // 0x180e80123: add r9, rsi
    r9 = t248;

    // 0x180e8012a: add rax, qword ptr [rbp - 0x158]
    rax = t249;

    // 0x180e80131: add rax, rdi
    rax = t250;

    // 0x180e80134: add rax, r8
    rax = v8114;

    // 0x180e80137: add rax, rdx
    rax = v8122;

    // 0x180e8013a: add rax, rcx
    rax = v8130;

    // 0x180e8013d: add rax, r9
    rax = v8138;

    // 0x180e80140: add rax, qword ptr [rbp - 0x48]
    rax = t251;

    // 0x180e8014e: add rcx, rax
    rcx = t252;

    // 0x180e80158: pop rbp
    rbp = v2057;

    // 0x1803bbd3d: mov rsp, r12
    rsp = v7422;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7437;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7450;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6493;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6847;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7400;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6899;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6921;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7518;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7695;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7872;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v8212;

    // 0x180198970: mov r8, rcx
    r8 = v8212;

    // 0x180198973: imul r8, rax
    r8 = t253;

    // 0x180198977: mov r14, r8
    r14 = v8350;

    // 0x18019897a: shr r14, 0x20
    r14 = t254;

    // 0x18019897e: mov rcx, r8
    rcx = v8350;

    // 0x180198981: shr rcx, 0x3c
    rcx = t255;

    // 0x180198985: shr r14, cl
    r14 = t256;

    // 0x180198988: mov rsi, rdx
    rsi = v8214;

    // 0x18019898b: xor r14, r8
    r14 = t257;

    // 0x18019898e: imul r14, rax
    r14 = t258;

    // 0x180198992: xor r14, rdi
    r14 = t259;

    // 0x18019899f: imul rax, r14
    rax = t260;

    // 0x1801989aa: neg rax
    rax = t261;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t262;

    // 0x1801989c6: neg rax
    rax = t263;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t264;

    // 0x1801989e2: neg rax
    rax = t265;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t266;

    // 0x180198a01: xor r8, rdi
    r8 = t267;

    // 0x180198a04: xor r8, rax
    r8 = t268;

    // 0x180198a11: imul rax, r14
    rax = t269;

    // 0x180198a1c: sub r9, rax
    r9 = t270;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee7f = t278;
    *(uint8_t*)0x7fff001fee7e = t279;
    *(uint8_t*)0x7fff001fee7d = t280;
    *(uint8_t*)0x7fff001fee7c = t281;
    *(uint8_t*)0x7fff001fee7b = t282;
    *(uint8_t*)0x7fff001fee7a = t283;
    *(uint8_t*)0x7fff001fee79 = t284;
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
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001feebf = t292;
    *(uint8_t*)0x7fff001feebe = t293;
    *(uint8_t*)0x7fff001feebd = t294;
    *(uint8_t*)0x7fff001feebc = t295;
    *(uint8_t*)0x7fff001feebb = t296;
    *(uint8_t*)0x7fff001feeba = t297;
    *(uint8_t*)0x7fff001feeb9 = t298;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t299;
    *(uint8_t*)0x7fff001feec6 = t300;
    *(uint8_t*)0x7fff001feec5 = t301;
    *(uint8_t*)0x7fff001feec4 = t302;
    *(uint8_t*)0x7fff001feec3 = t303;
    *(uint8_t*)0x7fff001feec2 = t304;
    *(uint8_t*)0x7fff001feec1 = t305;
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
    *(uint8_t*)0x7fff001feee7 = t306;
    *(uint8_t*)0x7fff001feee6 = t307;
    *(uint8_t*)0x7fff001feee5 = t308;
    *(uint8_t*)0x7fff001feee4 = t309;
    *(uint8_t*)0x7fff001feee3 = t310;
    *(uint8_t*)0x7fff001feee2 = t311;
    *(uint8_t*)0x7fff001feee1 = t312;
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
    *(uint8_t*)0x7fff001feeff = t313;
    *(uint8_t*)0x7fff001feefe = t314;
    *(uint8_t*)0x7fff001feefd = t315;
    *(uint8_t*)0x7fff001feefc = t316;
    *(uint8_t*)0x7fff001feefb = t317;
    *(uint8_t*)0x7fff001feefa = t318;
    *(uint8_t*)0x7fff001feef9 = t319;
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
    *(uint8_t*)0x7fff001fef0f = t320;
    *(uint8_t*)0x7fff001fef0e = t321;
    *(uint8_t*)0x7fff001fef0d = t322;
    *(uint8_t*)0x7fff001fef0c = t323;
    *(uint8_t*)0x7fff001fef0b = t324;
    *(uint8_t*)0x7fff001fef0a = t325;
    *(uint8_t*)0x7fff001fef09 = t326;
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
    *(uint8_t*)0x7fff001fef37 = t327;
    *(uint8_t*)0x7fff001fef36 = t328;
    *(uint8_t*)0x7fff001fef35 = t329;
    *(uint8_t*)0x7fff001fef34 = t330;
    *(uint8_t*)0x7fff001fef33 = t331;
    *(uint8_t*)0x7fff001fef32 = t332;
    *(uint8_t*)0x7fff001fef31 = t333;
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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint8_t*)0x7fff001fef7f = t341;
    *(uint8_t*)0x7fff001fef7e = t342;
    *(uint8_t*)0x7fff001fef7d = t343;
    *(uint8_t*)0x7fff001fef7c = t344;
    *(uint8_t*)0x7fff001fef7b = t345;
    *(uint8_t*)0x7fff001fef7a = t346;
    *(uint8_t*)0x7fff001fef79 = t347;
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
    *(uint8_t*)0x7fff001fefbf = t348;
    *(uint8_t*)0x7fff001fefbe = t349;
    *(uint8_t*)0x7fff001fefbd = t350;
    *(uint8_t*)0x7fff001fefbc = t351;
    *(uint8_t*)0x7fff001fefbb = t352;
    *(uint8_t*)0x7fff001fefba = t353;
    *(uint8_t*)0x7fff001fefb9 = t354;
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

    // 0x1803d2ecf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a78312: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a78323: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e7f067: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e7f089: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1320dc3ebeb0a3b9;

    // 0x180e7f08c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180e7f09c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1320dc3ebeb0a3ba;

    // 0x180e7f0bd: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t355;
    *(uint8_t*)0x7fff001fed76 = t356;
    *(uint8_t*)0x7fff001fed75 = t357;
    *(uint8_t*)0x7fff001fed74 = t358;
    *(uint8_t*)0x7fff001fed73 = t359;
    *(uint8_t*)0x7fff001fed72 = t360;
    *(uint8_t*)0x7fff001fed71 = t361;
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x180e7f0f0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2829;

    // 0x180e7f147: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t362;
    *(uint8_t*)0x7fff001fedc6 = t363;
    *(uint8_t*)0x7fff001fedc5 = t364;
    *(uint8_t*)0x7fff001fedc4 = t365;
    *(uint8_t*)0x7fff001fedc3 = t366;
    *(uint8_t*)0x7fff001fedc2 = t367;
    *(uint8_t*)0x7fff001fedc1 = t368;
    *(uint64_t*)0x7fff001fedc0 = v2930;

    // 0x180e7f1bb: cmp r10, rcx
    *(bytes<0>*)<sym> = t369;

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
    *(bytes<0>*)<sym> = t370;

    // 0x180e7f1d3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t371;
    *(uint8_t*)0x7fff001fee06 = t372;
    *(uint8_t*)0x7fff001fee05 = t373;
    *(uint8_t*)0x7fff001fee04 = t374;
    *(uint8_t*)0x7fff001fee03 = t375;
    *(uint8_t*)0x7fff001fee02 = t376;
    *(uint8_t*)0x7fff001fee01 = t377;
    *(uint64_t*)0x7fff001fee00 = v3175;

    // 0x180e7f1ec: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t378;
    *(uint8_t*)0x7fff001fedf6 = t379;
    *(uint8_t*)0x7fff001fedf5 = t380;
    *(uint8_t*)0x7fff001fedf4 = t381;
    *(uint8_t*)0x7fff001fedf3 = t382;
    *(uint8_t*)0x7fff001fedf2 = t383;
    *(uint8_t*)0x7fff001fedf1 = t384;
    *(uint64_t*)0x7fff001fedf0 = v3202;

    // 0x180e7f203: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t385;
    *(uint8_t*)0x7fff001fecde = t386;
    *(uint8_t*)0x7fff001fecdd = t387;
    *(uint8_t*)0x7fff001fecdc = t388;
    *(uint8_t*)0x7fff001fecdb = t389;
    *(uint8_t*)0x7fff001fecda = t390;
    *(uint8_t*)0x7fff001fecd9 = t391;
    *(uint64_t*)0x7fff001fecd8 = v3227;

    // 0x180e7f20f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t392;
    *(uint8_t*)0x7fff001fedfe = t393;
    *(uint8_t*)0x7fff001fedfd = t394;
    *(uint8_t*)0x7fff001fedfc = t395;
    *(uint8_t*)0x7fff001fedfb = t396;
    *(uint8_t*)0x7fff001fedfa = t397;
    *(uint8_t*)0x7fff001fedf9 = t398;
    *(uint64_t*)0x7fff001fedf8 = v3246;

    // 0x180e7f218: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t399;
    *(uint8_t*)0x7fff001feda6 = t400;
    *(uint8_t*)0x7fff001feda5 = t401;
    *(uint8_t*)0x7fff001feda4 = t402;
    *(uint8_t*)0x7fff001feda3 = t403;
    *(uint8_t*)0x7fff001feda2 = t404;
    *(uint8_t*)0x7fff001feda1 = t405;
    *(uint64_t*)0x7fff001feda0 = v3259;

    // 0x180e7f227: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t406;
    *(uint8_t*)0x7fff001fed16 = t407;
    *(uint8_t*)0x7fff001fed15 = t408;
    *(uint8_t*)0x7fff001fed14 = t409;
    *(uint8_t*)0x7fff001fed13 = t410;
    *(uint8_t*)0x7fff001fed12 = t411;
    *(uint8_t*)0x7fff001fed11 = t412;
    *(uint64_t*)0x7fff001fed10 = v3272;

    // 0x180e7f236: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t413;
    *(uint8_t*)0x7fff001fecfe = t414;
    *(uint8_t*)0x7fff001fecfd = t415;
    *(uint8_t*)0x7fff001fecfc = t416;
    *(uint8_t*)0x7fff001fecfb = t417;
    *(uint8_t*)0x7fff001fecfa = t418;
    *(uint8_t*)0x7fff001fecf9 = t419;
    *(uint64_t*)0x7fff001fecf8 = v3285;

    // 0x180e7f245: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t420;
    *(uint8_t*)0x7fff001fed5e = t421;
    *(uint8_t*)0x7fff001fed5d = t422;
    *(uint8_t*)0x7fff001fed5c = t423;
    *(uint8_t*)0x7fff001fed5b = t424;
    *(uint8_t*)0x7fff001fed5a = t425;
    *(uint8_t*)0x7fff001fed59 = t426;
    *(uint64_t*)0x7fff001fed58 = v3298;

    // 0x180e7f25c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t427;
    *(uint8_t*)0x7fff001fecf6 = t428;
    *(uint8_t*)0x7fff001fecf5 = t429;
    *(uint8_t*)0x7fff001fecf4 = t430;
    *(uint8_t*)0x7fff001fecf3 = t431;
    *(uint8_t*)0x7fff001fecf2 = t432;
    *(uint8_t*)0x7fff001fecf1 = t433;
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
    *(uint8_t*)0x7fff001fede7 = t434;
    *(uint8_t*)0x7fff001fede6 = t435;
    *(uint8_t*)0x7fff001fede5 = t436;
    *(uint8_t*)0x7fff001fede4 = t437;
    *(uint8_t*)0x7fff001fede3 = t438;
    *(uint8_t*)0x7fff001fede2 = t439;
    *(uint8_t*)0x7fff001fede1 = t440;
    *(uint64_t*)0x7fff001fede0 = v3339;

    // 0x180e7f286: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t441;
    *(uint8_t*)0x7fff001fece6 = t442;
    *(uint8_t*)0x7fff001fece5 = t443;
    *(uint8_t*)0x7fff001fece4 = t444;
    *(uint8_t*)0x7fff001fece3 = t445;
    *(uint8_t*)0x7fff001fece2 = t446;
    *(uint8_t*)0x7fff001fece1 = t447;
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
    *(bytes<0>*)<sym> = 0xab76e2c02912992e;

    // 0x180e7f2f6: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x85;
    *(uint8_t*)0x7fff001fee0e = 0x9d;
    *(uint8_t*)0x7fff001fee0d = 0xab;
    *(uint8_t*)0x7fff001fee0c = 0x19;
    *(uint8_t*)0x7fff001fee0b = 0x8b;
    *(uint8_t*)0x7fff001fee0a = 0xef;
    *(uint8_t*)0x7fff001fee09 = 0x8b;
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
    *(uint8_t*)0x7fff001fedbf = t448;
    *(uint8_t*)0x7fff001fedbe = t449;
    *(uint8_t*)0x7fff001fedbd = t450;
    *(uint8_t*)0x7fff001fedbc = t451;
    *(uint8_t*)0x7fff001fedbb = t452;
    *(uint8_t*)0x7fff001fedba = t453;
    *(uint8_t*)0x7fff001fedb9 = t454;
    *(uint64_t*)0x7fff001fedb8 = v3980;

    // 0x180e7f4d4: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t455;
    *(uint8_t*)0x7fff001fed06 = t456;
    *(uint8_t*)0x7fff001fed05 = t457;
    *(uint8_t*)0x7fff001fed04 = t458;
    *(uint8_t*)0x7fff001fed03 = t459;
    *(uint8_t*)0x7fff001fed02 = t460;
    *(uint8_t*)0x7fff001fed01 = t461;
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

    // 0x180e7f63f: and esi, edi
    *(bytes<0>*)<sym> = t462;

    // 0x180e7f641: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t463;
    *(uint8_t*)0x7fff001fee16 = t464;
    *(uint8_t*)0x7fff001fee15 = t465;
    *(uint8_t*)0x7fff001fee14 = t466;
    *(uint8_t*)0x7fff001fee13 = t467;
    *(uint8_t*)0x7fff001fee12 = t468;
    *(uint8_t*)0x7fff001fee11 = t469;
    *(uint64_t*)0x7fff001fee10 = v4496;

    // 0x180e7f64f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t470;
    *(uint8_t*)0x7fff001fed0e = t471;
    *(uint8_t*)0x7fff001fed0d = t472;
    *(uint8_t*)0x7fff001fed0c = t473;
    *(uint8_t*)0x7fff001fed0b = t474;
    *(uint8_t*)0x7fff001fed0a = t475;
    *(uint8_t*)0x7fff001fed09 = t476;
    *(uint64_t*)0x7fff001fed08 = v4525;

    // 0x180e7f67c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe3afc712adda7d82;

    // 0x180e7f739: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4798;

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
    *(uint64_t*)0x7fff001fed18 = v4988;

    // 0x180e7f871: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4922;

    // 0x180e7f916: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fed9f = t477;
    *(uint8_t*)0x7fff001fed9e = t478;
    *(uint8_t*)0x7fff001fed9d = t479;
    *(uint8_t*)0x7fff001fed9c = t480;
    *(uint8_t*)0x7fff001fed9b = t481;
    *(uint8_t*)0x7fff001fed9a = t482;
    *(uint8_t*)0x7fff001fed99 = t483;
    *(uint64_t*)0x7fff001fed98 = v5354;

    // 0x180e7f99f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t484;
    *(uint8_t*)0x7fff001fedee = t485;
    *(uint8_t*)0x7fff001feded = t486;
    *(uint8_t*)0x7fff001fedec = t487;
    *(uint8_t*)0x7fff001fedeb = t488;
    *(uint8_t*)0x7fff001fedea = t489;
    *(uint8_t*)0x7fff001fede9 = t490;
    *(uint64_t*)0x7fff001fede8 = v5537;

    // 0x180e7f9e0: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5343;

    // 0x180e7f9ed: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t491;
    *(uint8_t*)0x7fff001fedfe = t492;
    *(uint8_t*)0x7fff001fedfd = t493;
    *(uint8_t*)0x7fff001fedfc = t494;
    *(uint8_t*)0x7fff001fedfb = t495;
    *(uint8_t*)0x7fff001fedfa = t496;
    *(uint8_t*)0x7fff001fedf9 = t497;
    *(uint64_t*)0x7fff001fedf8 = v5587;

    // 0x180e7f9f4: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4975;

    // 0x180e7fa30: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5531;

    // 0x180e7fa37: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t498;
    *(uint8_t*)0x7fff001fed2e = t499;
    *(uint8_t*)0x7fff001fed2d = t500;
    *(uint8_t*)0x7fff001fed2c = t501;
    *(uint8_t*)0x7fff001fed2b = t502;
    *(uint8_t*)0x7fff001fed2a = t503;
    *(uint8_t*)0x7fff001fed29 = t504;
    *(uint64_t*)0x7fff001fed28 = v5732;

    // 0x180e7fa84: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xee;
    *(uint8_t*)0x7fff001fedce = 0x7b;
    *(uint8_t*)0x7fff001fedcd = 0x32;
    *(uint8_t*)0x7fff001fedcc = 0xa7;
    *(uint8_t*)0x7fff001fedcb = 0xd3;
    *(uint8_t*)0x7fff001fedca = 0xb0;
    *(uint8_t*)0x7fff001fedc9 = 0x54;
    *(uint64_t*)0x7fff001fedc8 = v5816;

    // 0x180e7faa8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xae;
    *(uint8_t*)0x7fff001fedd6 = 0xf5;
    *(uint8_t*)0x7fff001fedd5 = 0x15;
    *(uint8_t*)0x7fff001fedd4 = 0x1f;
    *(uint8_t*)0x7fff001fedd3 = 0x93;
    *(uint8_t*)0x7fff001fedd2 = 0x83;
    *(uint8_t*)0x7fff001fedd1 = 0x33;
    *(uint64_t*)0x7fff001fedd0 = v5848;

    // 0x180e7fac6: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0xc7;
    *(uint8_t*)0x7fff001fedde = 0x1a;
    *(uint8_t*)0x7fff001feddd = 0xd8;
    *(uint8_t*)0x7fff001feddc = 0x25;
    *(uint8_t*)0x7fff001feddb = 0x59;
    *(uint8_t*)0x7fff001fedda = 0x6f;
    *(uint8_t*)0x7fff001fedd9 = 0x38;
    *(uint64_t*)0x7fff001fedd8 = v5880;

    // 0x180e7fadb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t505;
    *(uint8_t*)0x7fff001fedbe = t506;
    *(uint8_t*)0x7fff001fedbd = t507;
    *(uint8_t*)0x7fff001fedbc = t508;
    *(uint8_t*)0x7fff001fedbb = t509;
    *(uint8_t*)0x7fff001fedba = t510;
    *(uint8_t*)0x7fff001fedb9 = t511;
    *(uint64_t*)0x7fff001fedb8 = v5915;

    // 0x180e7fae9: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t512;
    *(uint8_t*)0x7fff001fed3e = t513;
    *(uint8_t*)0x7fff001fed3d = t514;
    *(uint8_t*)0x7fff001fed3c = t515;
    *(uint8_t*)0x7fff001fed3b = t516;
    *(uint8_t*)0x7fff001fed3a = t517;
    *(uint8_t*)0x7fff001fed39 = t518;
    *(uint64_t*)0x7fff001fed38 = v5938;

    // 0x180e7faf0: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t519;
    *(uint8_t*)0x7fff001feda6 = t520;
    *(uint8_t*)0x7fff001feda5 = t521;
    *(uint8_t*)0x7fff001feda4 = t522;
    *(uint8_t*)0x7fff001feda3 = t523;
    *(uint8_t*)0x7fff001feda2 = t524;
    *(uint8_t*)0x7fff001feda1 = t525;
    *(uint64_t*)0x7fff001feda0 = v5801;

    // 0x180e7fb01: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5979;

    // 0x180e7fb0b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t526;
    *(uint8_t*)0x7fff001fed36 = t527;
    *(uint8_t*)0x7fff001fed35 = t528;
    *(uint8_t*)0x7fff001fed34 = t529;
    *(uint8_t*)0x7fff001fed33 = t530;
    *(uint8_t*)0x7fff001fed32 = t531;
    *(uint8_t*)0x7fff001fed31 = t532;
    *(uint64_t*)0x7fff001fed30 = v5999;

    // 0x180e7fb26: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t533;
    *(uint8_t*)0x7fff001fed46 = t534;
    *(uint8_t*)0x7fff001fed45 = t535;
    *(uint8_t*)0x7fff001fed44 = t536;
    *(uint8_t*)0x7fff001fed43 = t537;
    *(uint8_t*)0x7fff001fed42 = t538;
    *(uint8_t*)0x7fff001fed41 = t539;
    *(uint64_t*)0x7fff001fed40 = v6047;

    // 0x180e7fb3d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t540;
    *(uint8_t*)0x7fff001fed4e = t541;
    *(uint8_t*)0x7fff001fed4d = t542;
    *(uint8_t*)0x7fff001fed4c = t543;
    *(uint8_t*)0x7fff001fed4b = t544;
    *(uint8_t*)0x7fff001fed4a = t545;
    *(uint8_t*)0x7fff001fed49 = t546;
    *(uint64_t*)0x7fff001fed48 = v6093;

    // 0x180e7fb4e: sub r8d, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x180e7fb56: mov eax, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x180e7fb59: and eax, edx
    *(bytes<0>*)<sym> = t549;

    // 0x180e7fb5b: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = t550;
    *(uint8_t*)0x7fff001fed96 = t551;
    *(uint8_t*)0x7fff001fed95 = t552;
    *(uint8_t*)0x7fff001fed94 = t553;
    *(uint32_t*)0x7fff001fed94 = v6130;

    // 0x180e7fb61: mov eax, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x180e7fb64: neg eax
    *(bytes<0>*)<sym> = t554;

    // 0x180e7fb66: and eax, edx
    *(bytes<0>*)<sym> = t555;

    // 0x180e7fb68: and r8d, edx
    *(bytes<0>*)<sym> = t556;

    // 0x180e7fb7c: test eax, eax
    *(bytes<0>*)<sym> = v6157;

    // 0x180e7fb84: cmp eax, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x180e7fb8b: lea edx, [r14 + r11]
    *(bytes<0>*)<sym> = t558;

    // 0x180e7fb91: sub eax, edx
    *(bytes<0>*)<sym> = t559;

    // 0x180e7fb93: add eax, edi
    *(bytes<0>*)<sym> = t560;

    // 0x180e7fb9e: neg edx
    *(bytes<0>*)<sym> = t561;

    // 0x180e7fba5: and edx, eax
    *(bytes<0>*)<sym> = t562;

    // 0x180e7fba7: and ebx, eax
    *(bytes<0>*)<sym> = t563;

    // 0x180e7fbb1: add esi, edi
    *(bytes<0>*)<sym> = t564;

    // 0x180e7fbb5: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t565;

    // 0x180e7fbbe: and eax, edi
    *(bytes<0>*)<sym> = t566;

    // 0x180e7fbc2: cmp edx, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x180e7fbc8: or esi, eax
    *(bytes<0>*)<sym> = t568;

    // 0x180e7fbce: test edx, edx
    *(bytes<0>*)<sym> = v6274;

    // 0x180e7fbd7: and edi, r11d
    *(bytes<0>*)<sym> = t569;

    // 0x180e7fbda: or edi, eax
    *(bytes<0>*)<sym> = t570;

    // 0x180e7fbdc: add edi, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x180e7fbdf: sub ecx, edi
    *(bytes<0>*)<sym> = t572;

    // 0x180e7fbe1: add ecx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x180e7fc68: and r14d, 0x3ff
    *(bytes<0>*)<sym> = t574;

    // 0x180e7fc72: or eax, 1
    *(bytes<0>*)<sym> = t575;

    // 0x180e7fc75: neg eax
    *(bytes<0>*)<sym> = t576;

    // 0x180e7fc77: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t577;

    // 0x180e7fc7b: inc r8d
    *(bytes<0>*)<sym> = t578;

    // 0x180e7fc89: mov r13d, edi
    *(bytes<0>*)<sym> = t579;

    // 0x180e7fc8c: and r13d, 0x3fffff
    *(bytes<0>*)<sym> = t580;

    // 0x180e7fc96: lea ebx, [rdi - 1]
    *(bytes<0>*)<sym> = t581;

    // 0x180e7fc9e: and ebx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x180e7fcc1: cmp ebx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t583;

    // 0x180e7fcca: adc ebx, 1
    *(bytes<0>*)<sym> = t584;

    // 0x180e7fcd0: cmp r14d, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x180e7fcd7: cmp ebx, r8d
    *(bytes<0>*)<sym> = t586;

    // 0x180e7fcda: sbb r9d, 0
    *(bytes<0>*)<sym> = t587;

    // 0x180e7fcf3: mov qword ptr [rbx + r11], r8
    *(uint8_t*)0x7fff001fed9f = t588;
    *(uint8_t*)0x7fff001fed9e = t589;
    *(uint8_t*)0x7fff001fed9d = t590;
    *(uint8_t*)0x7fff001fed9c = t591;
    *(uint8_t*)0x7fff001fed9b = t592;
    *(uint8_t*)0x7fff001fed9a = t593;
    *(uint8_t*)0x7fff001fed99 = t594;
    *(uint64_t*)0x7fff001fed98 = v6768;

    // 0x180e7fde0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t595;
    *(uint8_t*)0x7fff001fede6 = t596;
    *(uint8_t*)0x7fff001fede5 = t597;
    *(uint8_t*)0x7fff001fede4 = t598;
    *(uint8_t*)0x7fff001fede3 = t599;
    *(uint8_t*)0x7fff001fede2 = t600;
    *(uint8_t*)0x7fff001fede1 = t601;
    *(uint64_t*)0x7fff001fede0 = v7086;

    // 0x180e7ff0b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t602;
    *(uint8_t*)0x7fff001fee46 = t603;
    *(uint8_t*)0x7fff001fee45 = t604;
    *(uint8_t*)0x7fff001fee44 = t605;
    *(uint8_t*)0x7fff001fee43 = t606;
    *(uint8_t*)0x7fff001fee42 = t607;
    *(uint8_t*)0x7fff001fee41 = t608;
    *(uint64_t*)0x7fff001fee40 = v7424;

    // 0x180e7ff13: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t609;
    *(uint8_t*)0x7fff001fee4e = t610;
    *(uint8_t*)0x7fff001fee4d = t611;
    *(uint8_t*)0x7fff001fee4c = t612;
    *(uint8_t*)0x7fff001fee4b = t613;
    *(uint8_t*)0x7fff001fee4a = t614;
    *(uint8_t*)0x7fff001fee49 = t615;
    *(uint64_t*)0x7fff001fee48 = v7437;

    // 0x180e7ff1f: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t616;
    *(uint8_t*)0x7fff001fee7e = t617;
    *(uint8_t*)0x7fff001fee7d = t618;
    *(uint8_t*)0x7fff001fee7c = t619;
    *(uint8_t*)0x7fff001fee7b = t620;
    *(uint8_t*)0x7fff001fee7a = t621;
    *(uint8_t*)0x7fff001fee79 = t622;
    *(uint64_t*)0x7fff001fee78 = v7450;

    // 0x180e7ff24: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t623;
    *(uint8_t*)0x7fff001feebe = t624;
    *(uint8_t*)0x7fff001feebd = t625;
    *(uint8_t*)0x7fff001feebc = t626;
    *(uint8_t*)0x7fff001feebb = t627;
    *(uint8_t*)0x7fff001feeba = t628;
    *(uint8_t*)0x7fff001feeb9 = t629;
    *(uint64_t*)0x7fff001feeb8 = v6493;

    // 0x180e7ff29: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t630;
    *(uint8_t*)0x7fff001feec6 = t631;
    *(uint8_t*)0x7fff001feec5 = t632;
    *(uint8_t*)0x7fff001feec4 = t633;
    *(uint8_t*)0x7fff001feec3 = t634;
    *(uint8_t*)0x7fff001feec2 = t635;
    *(uint8_t*)0x7fff001feec1 = t636;
    *(uint64_t*)0x7fff001feec0 = v6847;

    // 0x180e7ff31: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t637;
    *(uint8_t*)0x7fff001feefe = t638;
    *(uint8_t*)0x7fff001feefd = t639;
    *(uint8_t*)0x7fff001feefc = t640;
    *(uint8_t*)0x7fff001feefb = t641;
    *(uint8_t*)0x7fff001feefa = t642;
    *(uint8_t*)0x7fff001feef9 = t643;
    *(uint64_t*)0x7fff001feef8 = v7400;

    // 0x180e7ff39: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t644;
    *(uint8_t*)0x7fff001fef0e = t645;
    *(uint8_t*)0x7fff001fef0d = t646;
    *(uint8_t*)0x7fff001fef0c = t647;
    *(uint8_t*)0x7fff001fef0b = t648;
    *(uint8_t*)0x7fff001fef0a = t649;
    *(uint8_t*)0x7fff001fef09 = t650;
    *(uint64_t*)0x7fff001fef08 = v6899;

    // 0x180e7ff41: mov qword ptr [r12 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6921;

    // 0x180e7ff4d: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t651;
    *(uint8_t*)0x7fff001fef66 = t652;
    *(uint8_t*)0x7fff001fef65 = t653;
    *(uint8_t*)0x7fff001fef64 = t654;
    *(uint8_t*)0x7fff001fef63 = t655;
    *(uint8_t*)0x7fff001fef62 = t656;
    *(uint8_t*)0x7fff001fef61 = t657;
    *(uint64_t*)0x7fff001fef60 = v7518;

    // 0x180e7ffd2: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t658;
    *(uint8_t*)0x7fff001fef7e = t659;
    *(uint8_t*)0x7fff001fef7d = t660;
    *(uint8_t*)0x7fff001fef7c = t661;
    *(uint8_t*)0x7fff001fef7b = t662;
    *(uint8_t*)0x7fff001fef7a = t663;
    *(uint8_t*)0x7fff001fef79 = t664;
    *(uint64_t*)0x7fff001fef78 = v7695;

    // 0x180e80042: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t665;
    *(uint8_t*)0x7fff001fefb6 = t666;
    *(uint8_t*)0x7fff001fefb5 = t667;
    *(uint8_t*)0x7fff001fefb4 = t668;
    *(uint8_t*)0x7fff001fefb3 = t669;
    *(uint8_t*)0x7fff001fefb2 = t670;
    *(uint8_t*)0x7fff001fefb1 = t671;
    *(uint64_t*)0x7fff001fefb0 = v7872;

    // 0x180e800b2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t672;
    *(uint8_t*)0x7fff001fefde = t673;
    *(uint8_t*)0x7fff001fefdd = t674;
    *(uint8_t*)0x7fff001fefdc = t675;
    *(uint8_t*)0x7fff001fefdb = t676;
    *(uint8_t*)0x7fff001fefda = t677;
    *(uint8_t*)0x7fff001fefd9 = t678;
    *(uint64_t*)0x7fff001fefd8 = v7981;

    // 0x1803bbd40: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x1803bbd45;

    // 0x1803bbd4d: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x1803bbd52;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t679;
    *(uint8_t*)0x7fff001feff6 = t680;
    *(uint8_t*)0x7fff001feff5 = t681;
    *(uint8_t*)0x7fff001feff4 = t682;
    *(uint8_t*)0x7fff001feff3 = t683;
    *(uint8_t*)0x7fff001feff2 = t684;
    *(uint8_t*)0x7fff001feff1 = t685;
    *(uint64_t*)0x7fff001feff0 = v8220;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t686;
    *(uint8_t*)0x7fff001fefee = t687;
    *(uint8_t*)0x7fff001fefed = t688;
    *(uint8_t*)0x7fff001fefec = t689;
    *(uint8_t*)0x7fff001fefeb = t690;
    *(uint8_t*)0x7fff001fefea = t691;
    *(uint8_t*)0x7fff001fefe9 = t692;
    *(uint64_t*)0x7fff001fefe8 = v8224;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t693;
    *(uint8_t*)0x7fff001fefe6 = t694;
    *(uint8_t*)0x7fff001fefe5 = t695;
    *(uint8_t*)0x7fff001fefe4 = t696;
    *(uint8_t*)0x7fff001fefe3 = t697;
    *(uint8_t*)0x7fff001fefe2 = t698;
    *(uint8_t*)0x7fff001fefe1 = t699;
    *(uint64_t*)0x7fff001fefe0 = v8240;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t700;
    *(uint8_t*)0x7fff001fefde = t701;
    *(uint8_t*)0x7fff001fefdd = t702;
    *(uint8_t*)0x7fff001fefdc = t703;
    *(uint8_t*)0x7fff001fefdb = t704;
    *(uint8_t*)0x7fff001fefda = t705;
    *(uint8_t*)0x7fff001fefd9 = t706;
    *(uint64_t*)0x7fff001fefd8 = v8198;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t707;
    *(uint8_t*)0x7fff001fefd6 = t708;
    *(uint8_t*)0x7fff001fefd5 = t709;
    *(uint8_t*)0x7fff001fefd4 = t710;
    *(uint8_t*)0x7fff001fefd3 = t711;
    *(uint8_t*)0x7fff001fefd2 = t712;
    *(uint8_t*)0x7fff001fefd1 = t713;
    *(uint64_t*)0x7fff001fefd0 = v8232;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xbda5239482e1b94e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t714;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t714;

    // 0xbda5239482e1b950: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t715;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t715;

    // 0xbda5239482e1b952: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t716;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t716;

    // 0xbda5239482e1b954: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t717;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t717;

    // 0xbda5239482e1b956: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t718;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t718;

    // 0xbda5239482e1b958: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t719;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t719;

    // 0xbda5239482e1b95a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t720;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t720;

    // 0xbda5239482e1b95c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t721;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t721;

    // 0xbda5239482e1b95e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t722;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t722;

    // 0xbda5239482e1b960: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t723;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t723;

    // 0xbda5239482e1b962: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t724;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t724;

    // 0xbda5239482e1b964: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t725;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t725;

    // 0xbda5239482e1b966: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t726;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t726;

    // 0xbda5239482e1b968: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t727;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t727;

    // 0xbda5239482e1b96a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t728;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t728;

    // 0xbda5239482e1b96c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t729;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t729;

    // 0xbda5239482e1b96e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t730;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t730;

    // 0xbda5239482e1b970: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t731;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t731;

    // 0xbda5239482e1b972: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t732;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t732;

    // 0xbda5239482e1b974: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t733;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t733;

    // 0xbda5239482e1b976: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t734;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t734;

    // 0xbda5239482e1b978: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t735;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t735;

    // 0xbda5239482e1b97a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t736;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t736;

    // 0xbda5239482e1b97c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t737;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t737;

    // 0xbda5239482e1b97e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t738;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t738;

    // 0xbda5239482e1b980: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t739;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t739;

    // 0xbda5239482e1b982: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t740;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t740;

    // 0xbda5239482e1b984: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t741;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t741;

    // 0xbda5239482e1b986: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t742;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t742;

    // 0xbda5239482e1b988: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t743;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t743;

    // 0xbda5239482e1b98a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t744;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t744;

    // 0xbda5239482e1b98c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t745;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t745;

    // 0xbda5239482e1b98e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t746;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t746;

    // 0xbda5239482e1b990: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t747;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t747;

    // 0xbda5239482e1b992: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t748;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t748;

    // 0xbda5239482e1b994: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t749;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t749;

    // 0xbda5239482e1b996: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t750;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t750;

    // 0xbda5239482e1b998: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t751;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t751;

    // 0xbda5239482e1b99a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t752;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t752;

    // 0xbda5239482e1b99c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t753;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t753;

    // 0xbda5239482e1b99e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t754;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t754;

    // 0xbda5239482e1b9a0: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t755;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t755;

    // 0xbda5239482e1b9a2: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t756;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t756;
```
