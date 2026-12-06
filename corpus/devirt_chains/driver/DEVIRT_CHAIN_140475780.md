# Devirtualized pseudocode — chain driver_140475780

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140475780` |
| seed | `0x3a3bfb476ce0e982` |
| insns_emulated | `4000` |
| expected_insns | `1380` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf45f130c41e13090` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1289 |
| raw mem_writes | 6643 |
| stmts after lifting | 2950 |
| constant-only writes before fold | 1911 |
| constant-only writes after fold  | 1911 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 1129 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xd1a63508266f9653
   rdx = 0xf45f130c41e11cca
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xf45f130c41e13092
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2792)
    t2 = (v2837 - v2798)
    t3 = (v2847 + v2839)
    t4 = (v2798 + v2792)
    t5 = (v2984 + v2967)
    t6 = (v3002 ^ v3000)
    t7 = (v3004 * v3000)
    t8 = (v3015 >> 0x3c)
    t9 = (v3041 >> 0x8)
   t10 = zext<?>(v3052)
   t11 = (v3045 >> (zext<64>(extract<7:0>(v3017)) & 0x3f))
   t12 = (v3055 ^ v3011)
   t13 = (v3071 ^ v3069)
   t14 = (v3073 * v3069)
   t15 = (v3084 >> 0x3c)
   t16 = (v3093 >> 0x8)
   t17 = zext<?>(v3104)
   t18 = (v3097 >> (zext<64>(extract<7:0>(v3086)) & 0x3f))
   t19 = (v3062 * v3000)
   t20 = (v3107 ^ v3080)
   t21 = (v3118 * v3069)
   t22 = (v3125 ^ v3114)
   t23 = (v3138 ^ v3136)
   t24 = (v3140 * v3136)
   t25 = (v3151 >> 0x3c)
   t26 = (v3160 >> 0x8)
   t27 = zext<?>(v3171)
   t28 = (v3164 >> (zext<64>(extract<7:0>(v3153)) & 0x3f))
   t29 = (v3181 + v3129)
   t30 = (v3174 ^ v3147)
   t31 = (v3191 * v3136)
   t32 = (v3198 ^ v3114)
   t33 = (v3211 ^ v3209)
   t34 = (v3224 * v3209)
   t35 = (v3235 >> 0x3c)
   t36 = (v3244 >> 0x8)
   t37 = zext<?>(v3255)
   t38 = (v3248 >> (zext<64>(extract<7:0>(v3237)) & 0x3f))
   t39 = (v3265 ^ v3202)
   t40 = (v3258 ^ v3231)
   t41 = (v3274 * v3209)
   t42 = (v3281 ^ v3114)
   t43 = (v3292 ^ v3285)
   t44 = (v3294 | v3267)
   t45 = concat(0x0, ((v3313 == 1) ? 0x1 : 0x0))
   t46 = (v2903 ^ v3317)
   t47 = (v3319 * v3317)
   t48 = (v3330 >> 0x3c)
   t49 = (v3339 >> 0x8)
   t50 = zext<?>(v3350)
   t51 = (v3343 >> (zext<64>(extract<7:0>(v3332)) & 0x3f))
   t52 = (v3353 ^ v3326)
   t53 = (v3360 * v3317)
   t54 = (v3367 ^ v3114)
   t55 = concat(0x0, ((v3386 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3392)
   t57 = (v3393 * v3183)
   t58 = (v3592 - v3583)
   t59 = (v3602 + v3594)
   t60 = (v3583 + v2792)
   t61 = (v3616 + v3612)
   t62 = (v3564 + v3404)
   t63 = (v3936 - v3929)
   t64 = (v3929 + v3946)
   t65 = (v3590 - v3958)
   t66 = (v3958 + v3946)
   t67 = (v3946 - v3715)
   t68 = (v3981 + v3920)
   t69 = (v3989 - v3999)
   t70 = (v4011 + v4003)
   t71 = (v4079 + v3938)
   t72 = (v3948 + v4089)
   t73 = (v4112 + v3965)
   t74 = (v3973 + v4122)
   t75 = (v4387 - v4389)
   t76 = (v4391 - v4380)
   t77 = (v4407 + v4399)
   t78 = (v4844 - v4846)
   t79 = (v4848 + 0x2ce85)
   t80 = (v5066 - v4846)
   t81 = (v5073 - v4864)
   t82 = (v5089 + v5081)
   t83 = (v5166 + v4846)
   t84 = -(v5342)
   t85 = (v5554 - v4846)
   t86 = (v5580 - v5166)
   t87 = (v5609 + v5601)
   t88 = (v5709 - v5636)
   t89 = (v6116 - v3400)
   t90 = (v6142 - v5166)
   t91 = (v6176 + v6168)
   t92 = (v5166 + v3643)
   t93 = (v6210 + v6202)
   t94 = (v6374 * v6376)
   t95 = (v6376 * v6382)
   t96 = (v6378 + v6429)
   t97 = (v6384 - v6429)
   t98 = (v8170 + v6463)
   t99 = (v8184 * v8191)
  t100 = (v8197 * v8191)
  t101 = (v8193 - v8209)
  t102 = (v8225 - v8209)
  t103 = (v8199 - v8209)
  t104 = (v8227 + v3473)
  t105 = (v8323 * v8325)
  t106 = (v8803 * v8805)
  t107 = concat(extract<63:8>(v8890), 0x1)
  t108 = concat(extract<63:8>(v8890), 0x0)
  t109 = (v9125 - v9127)
  t110 = (v9127 + v9137)
  t111 = (v9143 - v9150)
  t112 = (v9160 + v9152)
  t113 = zext<?>(v9172)
  t114 = zext<?>(v9175)
  t115 = (v9176 + v9176)
  t116 = (v9191 + v9170)
  t117 = (v9193 - v9183)
  t118 = -(v9223)
  t119 = (v9237 & v9239)
  t120 = (v9201 & v9239)
  t121 = (v9255 >> 0x23)
  t122 = (v9170 >> 0x22)
  t123 = zext<?>(v9271)
  t124 = zext<?>(v9287)
  t125 = (v9203 & v9239)
  t126 = zext<?>(v9311)
  t127 = zext<?>(v9320)
  t128 = (v9321 << 0x23)
  t129 = (v9296 - v9215)
  t130 = (v9336 - v9127)
  t131 = (v9344 + v9329)
  t132 = (v9360 * v9127)
  t133 = (v9362 - v9215)
  t134 = (v9540 - v3400)
  t135 = (v9566 + v9558)
  t136 = (v9600 + v9598)
  t137 = (v9626 + v9618)
  t138 = (v9819 + v6244)
  t139 = (v9975 * v9973)
  t140 = (v9981 >> 0x20)
  t141 = (v9990 >> 0x3c)
  t142 = (v9983 >> (zext<64>(extract<7:0>(v9992)) & 0x3f))
  t143 = (v9999 ^ v9977)
  t144 = (v10006 * v9973)
  t145 = (v10013 ^ v9971)
  t146 = concat(extract<63:8>(v9911), 0x0)
  t147 = (v10028 * v10017)
  t148 = (v10034 ^ v9971)
  t149 = (v10036 ^ v10030)
  t150 = (v10050 * v10017)
  t151 = (v10056 - v10052)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v2807)
  t237 = extract<55:48>(v2807)
  t238 = extract<47:40>(v2807)
  t239 = extract<39:32>(v2807)
  t240 = extract<31:24>(v2807)
  t241 = extract<23:16>(v2807)
  t242 = extract<15:8>(v2807)
  t243 = extract<63:56>(v2792)
  t244 = extract<55:48>(v2792)
  t245 = extract<47:40>(v2792)
  t246 = extract<39:32>(v2792)
  t247 = extract<31:24>(v2792)
  t248 = extract<23:16>(v2792)
  t249 = extract<15:8>(v2792)
  t250 = extract<31:0>(v3017)
  t251 = extract<31:0>(v3086)
  t252 = extract<31:0>(v3153)
  t253 = extract<63:56>(v2903)
  t254 = extract<55:48>(v2903)
  t255 = extract<47:40>(v2903)
  t256 = extract<39:32>(v2903)
  t257 = extract<31:24>(v2903)
  t258 = extract<23:16>(v2903)
  t259 = extract<15:8>(v2903)
  t260 = extract<31:0>(v3237)
  t261 = extract<31:0>(v3332)
  t262 = (v3371 - v3378)
  t263 = (extract<31:0>(v3390) & extract<31:0>(v3315))
  t264 = extract<63:56>(v3400)
  t265 = extract<55:48>(v3400)
  t266 = extract<47:40>(v3400)
  t267 = extract<39:32>(v3400)
  t268 = extract<31:24>(v3400)
  t269 = extract<23:16>(v3400)
  t270 = extract<15:8>(v3400)
  t271 = extract<63:56>(v3419)
  t272 = extract<55:48>(v3419)
  t273 = extract<47:40>(v3419)
  t274 = extract<39:32>(v3419)
  t275 = extract<31:24>(v3419)
  t276 = extract<23:16>(v3419)
  t277 = extract<15:8>(v3419)
  t278 = extract<63:56>(v3432)
  t279 = extract<55:48>(v3432)
  t280 = extract<47:40>(v3432)
  t281 = extract<39:32>(v3432)
  t282 = extract<31:24>(v3432)
  t283 = extract<23:16>(v3432)
  t284 = extract<15:8>(v3432)
  t285 = extract<63:56>(v3473)
  t286 = extract<55:48>(v3473)
  t287 = extract<47:40>(v3473)
  t288 = extract<39:32>(v3473)
  t289 = extract<31:24>(v3473)
  t290 = extract<23:16>(v3473)
  t291 = extract<15:8>(v3473)
  t292 = extract<63:56>(v3486)
  t293 = extract<55:48>(v3486)
  t294 = extract<47:40>(v3486)
  t295 = extract<39:32>(v3486)
  t296 = extract<31:24>(v3486)
  t297 = extract<23:16>(v3486)
  t298 = extract<15:8>(v3486)
  t299 = extract<63:56>(v3525)
  t300 = extract<55:48>(v3525)
  t301 = extract<47:40>(v3525)
  t302 = extract<39:32>(v3525)
  t303 = extract<31:24>(v3525)
  t304 = extract<23:16>(v3525)
  t305 = extract<15:8>(v3525)
  t306 = extract<63:56>(v3624)
  t307 = extract<55:48>(v3624)
  t308 = extract<47:40>(v3624)
  t309 = extract<39:32>(v3624)
  t310 = extract<31:24>(v3624)
  t311 = extract<23:16>(v3624)
  t312 = extract<15:8>(v3624)
  t313 = extract<63:56>(v3643)
  t314 = extract<55:48>(v3643)
  t315 = extract<47:40>(v3643)
  t316 = extract<39:32>(v3643)
  t317 = extract<31:24>(v3643)
  t318 = extract<23:16>(v3643)
  t319 = extract<15:8>(v3643)
  t320 = extract<63:56>(v4093)
  t321 = extract<55:48>(v4093)
  t322 = extract<47:40>(v4093)
  t323 = extract<39:32>(v4093)
  t324 = extract<31:24>(v4093)
  t325 = extract<23:16>(v4093)
  t326 = extract<15:8>(v4093)
  t327 = extract<63:56>(v4126)
  t328 = extract<55:48>(v4126)
  t329 = extract<47:40>(v4126)
  t330 = extract<39:32>(v4126)
  t331 = extract<31:24>(v4126)
  t332 = extract<23:16>(v4126)
  t333 = extract<15:8>(v4126)
  t334 = extract<63:56>(v5561)
  t335 = extract<55:48>(v5561)
  t336 = extract<47:40>(v5561)
  t337 = extract<39:32>(v5561)
  t338 = extract<31:24>(v5561)
  t339 = extract<23:16>(v5561)
  t340 = extract<15:8>(v5561)
  t341 = extract<63:56>(v6123)
  t342 = extract<55:48>(v6123)
  t343 = extract<47:40>(v6123)
  t344 = extract<39:32>(v6123)
  t345 = extract<31:24>(v6123)
  t346 = extract<23:16>(v6123)
  t347 = extract<15:8>(v6123)
  t348 = extract<63:56>(v6244)
  t349 = extract<55:48>(v6244)
  t350 = extract<47:40>(v6244)
  t351 = extract<39:32>(v6244)
  t352 = extract<31:24>(v6244)
  t353 = extract<23:16>(v6244)
  t354 = extract<15:8>(v6244)
  t355 = extract<63:56>(v6384)
  t356 = extract<55:48>(v6384)
  t357 = extract<47:40>(v6384)
  t358 = extract<39:32>(v6384)
  t359 = extract<31:24>(v6384)
  t360 = extract<23:16>(v6384)
  t361 = extract<15:8>(v6384)
  t362 = extract<63:56>(v6429)
  t363 = extract<55:48>(v6429)
  t364 = extract<47:40>(v6429)
  t365 = extract<39:32>(v6429)
  t366 = extract<31:24>(v6429)
  t367 = extract<23:16>(v6429)
  t368 = extract<15:8>(v6429)
  t369 = extract<63:56>(v6444)
  t370 = extract<55:48>(v6444)
  t371 = extract<47:40>(v6444)
  t372 = extract<39:32>(v6444)
  t373 = extract<31:24>(v6444)
  t374 = extract<23:16>(v6444)
  t375 = extract<15:8>(v6444)
  t376 = extract<63:56>(v6463)
  t377 = extract<55:48>(v6463)
  t378 = extract<47:40>(v6463)
  t379 = extract<39:32>(v6463)
  t380 = extract<31:24>(v6463)
  t381 = extract<23:16>(v6463)
  t382 = extract<15:8>(v6463)
  t383 = extract<63:56>(v7814)
  t384 = extract<55:48>(v7814)
  t385 = extract<47:40>(v7814)
  t386 = extract<39:32>(v7814)
  t387 = extract<31:24>(v7814)
  t388 = extract<23:16>(v7814)
  t389 = extract<15:8>(v7814)
  t390 = extract<63:56>(v8335)
  t391 = extract<55:48>(v8335)
  t392 = extract<47:40>(v8335)
  t393 = extract<39:32>(v8335)
  t394 = extract<31:24>(v8335)
  t395 = extract<23:16>(v8335)
  t396 = extract<15:8>(v8335)
  t397 = extract<63:56>(v8866)
  t398 = extract<55:48>(v8866)
  t399 = extract<47:40>(v8866)
  t400 = extract<39:32>(v8866)
  t401 = extract<31:24>(v8866)
  t402 = extract<23:16>(v8866)
  t403 = extract<15:8>(v8866)
  t404 = extract<63:56>(v8315)
  t405 = extract<55:48>(v8315)
  t406 = extract<47:40>(v8315)
  t407 = extract<39:32>(v8315)
  t408 = extract<31:24>(v8315)
  t409 = extract<23:16>(v8315)
  t410 = extract<15:8>(v8315)
  t411 = extract<63:56>(v8890)
  t412 = extract<55:48>(v8890)
  t413 = extract<47:40>(v8890)
  t414 = extract<39:32>(v8890)
  t415 = extract<31:24>(v8890)
  t416 = extract<23:16>(v8890)
  t417 = extract<15:8>(v8890)
  t418 = extract<63:56>(v8817)
  t419 = extract<55:48>(v8817)
  t420 = extract<47:40>(v8817)
  t421 = extract<39:32>(v8817)
  t422 = extract<31:24>(v8817)
  t423 = extract<23:16>(v8817)
  t424 = extract<15:8>(v8817)
  t425 = extract<31:0>(v9170)
  t426 = (v9172 & 0xacde6b1a)
  t427 = (extract<31:0>(v9264) & 0x39935d3)
  t428 = (v9248 - v9241)
  t429 = (extract<31:0>(v9257) + zext<?>(v9281))
  t430 = (v9248 - v9296)
  t431 = (v9287 - (v9271 + zext<?>(v9305)))
  t432 = (v9311 + 0x11cc9ae9)
  t433 = extract<63:56>(v9434)
  t434 = extract<55:48>(v9434)
  t435 = extract<47:40>(v9434)
  t436 = extract<39:32>(v9434)
  t437 = extract<31:24>(v9434)
  t438 = extract<23:16>(v9434)
  t439 = extract<15:8>(v9434)
  t440 = extract<63:56>(v9640)
  t441 = extract<55:48>(v9640)
  t442 = extract<47:40>(v9640)
  t443 = extract<39:32>(v9640)
  t444 = extract<31:24>(v9640)
  t445 = extract<23:16>(v9640)
  t446 = extract<15:8>(v9640)
  t447 = extract<63:56>(v9881)
  t448 = extract<55:48>(v9881)
  t449 = extract<47:40>(v9881)
  t450 = extract<39:32>(v9881)
  t451 = extract<31:24>(v9881)
  t452 = extract<23:16>(v9881)
  t453 = extract<15:8>(v9881)
  t454 = extract<63:56>(v9911)
  t455 = extract<55:48>(v9911)
  t456 = extract<47:40>(v9911)
  t457 = extract<39:32>(v9911)
  t458 = extract<31:24>(v9911)
  t459 = extract<23:16>(v9911)
  t460 = extract<15:8>(v9911)
  t461 = extract<7:0>(v10052)
  t462 = (0x2 * extract<7:0>(v10052))
  t463 = (0x3 * extract<7:0>(v10052))
  t464 = (0x4 * extract<7:0>(v10052))
  t465 = (0x5 * extract<7:0>(v10052))
  t466 = (0x6 * extract<7:0>(v10052))
  t467 = (0x7 * extract<7:0>(v10052))
  t468 = (0x8 * extract<7:0>(v10052))
  t469 = (0x9 * extract<7:0>(v10052))
  t470 = (0xa * extract<7:0>(v10052))
  t471 = (0xb * extract<7:0>(v10052))
  t472 = (0xc * extract<7:0>(v10052))
  t473 = (0xd * extract<7:0>(v10052))
  t474 = (0xe * extract<7:0>(v10052))
  t475 = (0xf * extract<7:0>(v10052))
  t476 = (0x10 * extract<7:0>(v10052))
  t477 = (0x11 * extract<7:0>(v10052))
  t478 = (0x12 * extract<7:0>(v10052))
  t479 = (0x13 * extract<7:0>(v10052))
  t480 = (0x14 * extract<7:0>(v10052))
  t481 = (0x15 * extract<7:0>(v10052))
  t482 = (0x16 * extract<7:0>(v10052))
  t483 = (0x17 * extract<7:0>(v10052))
  t484 = (0x18 * extract<7:0>(v10052))
  t485 = (0x19 * extract<7:0>(v10052))
  t486 = (0x1a * extract<7:0>(v10052))
  t487 = (0x1b * extract<7:0>(v10052))
  t488 = (0x1c * extract<7:0>(v10052))
  t489 = (0x1d * extract<7:0>(v10052))
  t490 = (0x1e * extract<7:0>(v10052))
  t491 = (0x1f * extract<7:0>(v10052))
  t492 = (0x20 * extract<7:0>(v10052))
  t493 = (0x21 * extract<7:0>(v10052))
  t494 = (0x22 * extract<7:0>(v10052))
  t495 = (0x23 * extract<7:0>(v10052))
  t496 = (0x24 * extract<7:0>(v10052))
  t497 = (0x25 * extract<7:0>(v10052))
  t498 = (0x26 * extract<7:0>(v10052))
  t499 = (0x27 * extract<7:0>(v10052))
  t500 = (0x28 * extract<7:0>(v10052))
  t501 = (0x29 * extract<7:0>(v10052))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414f1687: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14277f18c: mov rbp, rsp
    rbp = v2770;

    // 0x14277f196: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14277f19e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14277f1ba: sub rax, r9
    rax = t1;

    // 0x14277f1c8: mov rcx, rax
    rcx = v2807;

    // 0x14277f1cb: sub rcx, rsi
    rcx = t2;

    // 0x14277f1d8: add rax, rcx
    rax = t3;

    // 0x14277f1fe: mov r8, rdx
    r8 = v2888;

    // 0x14277f208: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14277f244: imul rax, rcx
    rax = v2849;

    // 0x14277f248: mov r12, rcx
    r12 = v2965;

    // 0x14277f24f: add rsi, r9
    rsi = t4;

    // 0x14277f252: add rsi, rax
    rsi = t5;

    // 0x14277f25f: mov rbx, r10
    rbx = v2903;

    // 0x14277f262: xor rbx, r13
    rbx = t6;

    // 0x14277f265: imul rbx, r13
    rbx = t7;

    // 0x14277f269: mov rdx, rbx
    rdx = v3011;

    // 0x14277f26c: shr rdx, 0x3c
    rdx = t8;

    // 0x14277f277: mov r8, rbx
    r8 = v3011;

    // 0x14277f27c: shr r8, cl
    r8 = t9;

    // 0x14277f27f: mov ecx, edx
    rcx = t10;

    // 0x14277f281: shr r8, cl
    r8 = t11;

    // 0x14277f284: xor r8, rbx
    r8 = t12;

    // 0x14277f291: mov r15, r10
    r15 = v2903;

    // 0x14277f294: xor r15, rbx
    r15 = t13;

    // 0x14277f297: imul r15, rbx
    r15 = t14;

    // 0x14277f29b: mov rdx, r15
    rdx = v3080;

    // 0x14277f29e: shr rdx, 0x3c
    rdx = t15;

    // 0x14277f2a2: mov r14, r15
    r14 = v3080;

    // 0x14277f2a7: shr r14, cl
    r14 = t16;

    // 0x14277f2aa: mov ecx, edx
    rcx = t17;

    // 0x14277f2ac: shr r14, cl
    r14 = t18;

    // 0x14277f2af: imul r8, r13
    r8 = t19;

    // 0x14277f2b3: xor r14, r15
    r14 = t20;

    // 0x14277f2b6: imul r14, rbx
    r14 = t21;

    // 0x14277f2ba: xor r14, r8
    r14 = t22;

    // 0x14277f2c7: mov r13, r10
    r13 = v2903;

    // 0x14277f2ca: xor r13, r15
    r13 = t23;

    // 0x14277f2cd: imul r13, r15
    r13 = t24;

    // 0x14277f2d1: mov rdx, r13
    rdx = v3147;

    // 0x14277f2d4: shr rdx, 0x3c
    rdx = t25;

    // 0x14277f2d8: mov rbx, r13
    rbx = v3147;

    // 0x14277f2dd: shr rbx, cl
    rbx = t26;

    // 0x14277f2e0: mov ecx, edx
    rcx = t27;

    // 0x14277f2e2: shr rbx, cl
    rbx = t28;

    // 0x14277f2ef: add rdi, r14
    rdi = t29;

    // 0x14277f2f2: xor rbx, r13
    rbx = t30;

    // 0x14277f2f5: imul rbx, r15
    rbx = t31;

    // 0x14277f2f9: xor rbx, r8
    rbx = t32;

    // 0x14277f306: mov r15, r10
    r15 = v2903;

    // 0x14277f310: xor r15, r14
    r15 = t33;

    // 0x14277f313: imul r15, r14
    r15 = t34;

    // 0x14277f317: mov rdx, r15
    rdx = v3231;

    // 0x14277f31a: shr rdx, 0x3c
    rdx = t35;

    // 0x14277f31e: mov r13, r15
    r13 = v3231;

    // 0x14277f323: shr r13, cl
    r13 = t36;

    // 0x14277f326: mov ecx, edx
    rcx = t37;

    // 0x14277f328: shr r13, cl
    r13 = t38;

    // 0x14277f335: xor rcx, rbx
    rcx = t39;

    // 0x14277f338: xor r13, r15
    r13 = t40;

    // 0x14277f33b: imul r13, r14
    r13 = t41;

    // 0x14277f33f: xor r13, r8
    r13 = t42;

    // 0x14277f34c: xor rdx, r13
    rdx = t43;

    // 0x14277f351: or rdx, rcx
    rdx = t44;

    // 0x14277f354: sete bl
    rbx = t45;

    // 0x14277f361: xor r10, r14
    r10 = t46;

    // 0x14277f364: imul r10, r14
    r10 = t47;

    // 0x14277f368: mov rdx, r10
    rdx = v3326;

    // 0x14277f36b: shr rdx, 0x3c
    rdx = t48;

    // 0x14277f36f: mov r13, r10
    r13 = v3326;

    // 0x14277f374: shr r13, cl
    r13 = t49;

    // 0x14277f377: mov ecx, edx
    rcx = t50;

    // 0x14277f379: shr r13, cl
    r13 = t51;

    // 0x14277f37c: xor r13, r10
    r13 = t52;

    // 0x14277f37f: imul r13, r14
    r13 = t53;

    // 0x14277f383: xor r13, r8
    r13 = t54;

    // 0x14277f398: sete al
    rax = t55;

    // 0x14277f39b: and eax, ebx
    rax = t56;

    // 0x14277f39d: imul rax, rdi
    rax = t57;

    // 0x14277f3a1: mov rdi, rax
    rdi = v3400;

    // 0x14277f3ab: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2673;

    // 0x14277f3b2: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x14277f3bd: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x14277f3c8: mov rax, qword ptr [rdx + 0xa8]
    rax = v2315;

    // 0x14277f3cf: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x14277f3dd: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2406;

    // 0x14277f3eb: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x14277f3f6: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x14277f420: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x14277f44a: mov r8, qword ptr [rdx]
    r8 = v2710;

    // 0x14277f46b: mov r13, qword ptr [rbp - 0x90]
    r13 = v2807;

    // 0x14277f472: mov rcx, r13
    rcx = v3590;

    // 0x14277f475: sub rcx, rsi
    rcx = t58;

    // 0x14277f482: add rdx, rcx
    rdx = t59;

    // 0x14277f485: imul rdx, r12
    rdx = v3604;

    // 0x14277f489: add rsi, qword ptr [rbp - 0x10]
    rsi = t60;

    // 0x14277f48d: add rsi, rdx
    rsi = t61;

    // 0x14277f497: add r8, rdi
    r8 = t62;

    // 0x14277f4dc: mov r12, rbx
    r12 = v3715;

    // 0x14277f4e2: mov rdx, r12
    rdx = v3719;

    // 0x14277f500: mov rdx, r12
    rdx = v3719;

    // 0x14277f51e: mov rdx, r12
    rdx = v3719;

    // 0x14277f53e: mov rdi, rax
    rdi = v3445;

    // 0x14277f54e: mov r8, r11
    r8 = v2794;

    // 0x14277f57e: mov r10, r13
    r10 = v3590;

    // 0x14277f581: sub r10, rdx
    r10 = t63;

    // 0x14277f584: mov r11, qword ptr [rbp - 0x10]
    r11 = v2792;

    // 0x14277f588: add rdx, r11
    rdx = t64;

    // 0x14277f598: sub r13, r14
    r13 = t65;

    // 0x14277f59b: add r14, r11
    r14 = t66;

    // 0x14277f59e: sub r11, rbx
    r11 = t67;

    // 0x14277f5a1: add r11, rsi
    r11 = t68;

    // 0x14277f5a4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3693;

    // 0x14277f5a8: imul rax, rsi
    rax = v3910;

    // 0x14277f5ac: sub r11, rax
    r11 = t69;

    // 0x14277f5b9: add rcx, r11
    rcx = t70;

    // 0x14277f5bc: mov r11, qword ptr [rbp - 0x48]
    r11 = v2922;

    // 0x14277f5c4: add rcx, rax
    rcx = v3999;

    // 0x14277f5d9: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2965;

    // 0x14277f5dd: imul rax, rbx
    rax = v4048;

    // 0x14277f5ef: add rax, r10
    rax = t71;

    // 0x14277f5f2: imul rax, rbx
    rax = v4081;

    // 0x14277f5f6: add rdx, rax
    rdx = t72;

    // 0x14277f607: add rax, r13
    rax = t73;

    // 0x14277f60a: imul rax, rbx
    rax = v4114;

    // 0x14277f60e: add r14, rax
    r14 = t74;

    // 0x14277f626: imul rax, rbx
    rax = v4147;

    // 0x14277f63c: imul rax, rbx
    rax = v4178;

    // 0x14277f657: imul rax, rbx
    rax = v4211;

    // 0x14277f682: imul rdx, rsi
    rdx = v4261;

    // 0x14277f6c4: add rsi, rdx
    rsi = v4275;

    // 0x14277f6ce: sub rax, rdx
    rax = v4327;

    // 0x14277f6de: mov r15, rcx
    r15 = v4368;

    // 0x14277f6ee: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3473;

    // 0x14277f6f2: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3447;

    // 0x14277f6f9: sub rcx, r13
    rcx = t75;

    // 0x14277f6fc: sub rcx, rax
    rcx = t76;

    // 0x14277f709: add rdx, rcx
    rdx = t77;

    // 0x14277f71d: mov r9, r8
    r9 = v3891;

    // 0x14277f723: sub rcx, rdx
    rcx = v4432;

    // 0x14277f736: add rax, rdx
    rax = v4458;

    // 0x14277f746: mov r12, rcx
    r12 = v4476;

    // 0x14277f753: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3460;

    // 0x14277f75a: mov r11, r14
    r11 = v4488;

    // 0x14277f75d: xor r11, r8
    r11 = v4486;

    // 0x14277f764: mov rdx, r11
    rdx = v4499;

    // 0x14277f772: mov rsi, r11
    rsi = v4499;

    // 0x14277f77f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2888;

    // 0x14277f78a: add r12, r10
    r12 = v4484;

    // 0x14277f7a5: mov r11, r14
    r11 = v4488;

    // 0x14277f7a8: xor r11, r8
    r11 = v4585;

    // 0x14277f7af: mov rdx, r11
    rdx = v4596;

    // 0x14277f7b6: mov r10, r11
    r10 = v4596;

    // 0x14277f7da: mov r12, rcx
    r12 = v4649;

    // 0x14277f7ee: mov r8, r14
    r8 = v4488;

    // 0x14277f7f1: xor r8, rsi
    r8 = v4669;

    // 0x14277f7f8: mov rdx, r8
    rdx = v4680;

    // 0x14277f7ff: mov r11, r8
    r11 = v4680;

    // 0x14277f823: mov rdx, rcx
    rdx = v4733;

    // 0x14277f82d: mov r8, qword ptr [rbp - 0x10]
    r8 = v4027;

    // 0x14277f83f: mov rcx, rdi
    rcx = v4549;

    // 0x14277f846: mov rdi, r8
    rdi = v4775;

    // 0x14277f854: mov rsi, r9
    rsi = v4430;

    // 0x14277f868: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3693;

    // 0x14277f87f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3400;

    // 0x14277f886: sub rbx, r9
    rbx = t78;

    // 0x14277f889: add rbx, 0x2ce85
    rbx = t79;

    // 0x14277f890: imul rbx, rcx
    rbx = v4856;

    // 0x14277f894: mov rcx, r12
    rcx = v4656;

    // 0x14277f8a8: mov r15, r14
    r15 = v4488;

    // 0x14277f8ab: xor r15, r11
    r15 = v4879;

    // 0x14277f8b2: mov rdx, r15
    rdx = v4890;

    // 0x14277f8b9: mov r12, r15
    r12 = v4890;

    // 0x14277f8d0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3624;

    // 0x14277f912: mov r11, rdx
    r11 = v4993;

    // 0x14277f926: xor r14, rsi
    r14 = v5013;

    // 0x14277f92d: mov rdx, r14
    rdx = v5022;

    // 0x14277f934: mov r8, r14
    r8 = v5022;

    // 0x14277f94b: sub r8, r9
    r8 = t80;

    // 0x14277f94e: sub r8, rbx
    r8 = t81;

    // 0x14277f95b: add r12, r8
    r12 = t82;

    // 0x14277f968: mov r8, r13
    r8 = v4940;

    // 0x14277f96b: xor r8, rdi
    r8 = v5099;

    // 0x14277f972: mov rdx, r8
    rdx = v5110;

    // 0x14277f979: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4430;

    // 0x14277f987: mov rsi, r8
    rsi = v5110;

    // 0x14277f998: add r12, rbx
    r12 = v4864;

    // 0x14277f9ac: mov r8, r13
    r8 = v4940;

    // 0x14277f9af: xor r8, rdi
    r8 = v5185;

    // 0x14277f9b6: mov rdx, r8
    rdx = v5196;

    // 0x14277f9bd: mov r10, r8
    r10 = v5196;

    // 0x14277f9eb: mov rdi, r13
    rdi = v4940;

    // 0x14277f9ee: mov r15, r13
    r15 = v4940;

    // 0x14277f9f1: xor rdi, rsi
    rdi = v5256;

    // 0x14277f9f8: mov rdx, rdi
    rdx = v5269;

    // 0x14277f9ff: mov r8, rdi
    r8 = v5269;

    // 0x14277fa26: mov r14, qword ptr [rbp - 0x48]
    r14 = v2922;

    // 0x14277fa2d: lea rbx, [r12 + r9]
    rbx = t83;

    // 0x14277fa31: mov r13, rbx
    r13 = v5340;

    // 0x14277fa34: neg r13
    r13 = t84;

    // 0x14277fa57: mov rdi, r15
    rdi = v5260;

    // 0x14277fa5a: xor rdi, rsi
    rdi = v5378;

    // 0x14277fa61: mov rdx, rdi
    rdx = v5400;

    // 0x14277fa68: mov r8, rdi
    r8 = v5400;

    // 0x14277fa94: mov r8, rdx
    r8 = v5475;

    // 0x14277faa1: mov rdi, r15
    rdi = v5260;

    // 0x14277faa4: xor rdi, rsi
    rdi = v5479;

    // 0x14277faab: mov rdx, rdi
    rdx = v5490;

    // 0x14277fab2: mov r15, rdi
    r15 = v5490;

    // 0x14277fad4: sub r15, r9
    r15 = t85;

    // 0x14277fade: mov rax, r15
    rax = v5561;

    // 0x14277fae1: sub rax, r12
    rax = t86;

    // 0x14277faeb: sub rax, r13
    rax = v5582;

    // 0x14277faf8: add r10, rax
    r10 = t87;

    // 0x14277fb07: add rbx, rax
    rbx = v5340;

    // 0x14277fb14: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3460;

    // 0x14277fb1b: mov rdi, r9
    rdi = v5646;

    // 0x14277fb1e: xor rdi, r15
    rdi = v5644;

    // 0x14277fb25: mov rdx, rdi
    rdx = v5657;

    // 0x14277fb2c: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4430;

    // 0x14277fb3a: mov r14, rdi
    r14 = v5657;

    // 0x14277fb51: sub r11, rbx
    r11 = t88;

    // 0x14277fb5e: mov rdx, r9
    rdx = v5646;

    // 0x14277fb61: xor rdx, r8
    rdx = v5719;

    // 0x14277fb68: mov rsi, rdx
    rsi = v5730;

    // 0x14277fb6f: mov rbx, rdx
    rbx = v5730;

    // 0x14277fb79: shr rbx, cl
    rbx = v5747;

    // 0x14277fb8d: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2888;

    // 0x14277fbb7: mov r13, rdx
    r13 = v5837;

    // 0x14277fbc8: mov r14, r9
    r14 = v5646;

    // 0x14277fbcb: mov rdi, r9
    rdi = v5646;

    // 0x14277fbce: xor rdi, rsi
    rdi = v5852;

    // 0x14277fbd5: mov rdx, rdi
    rdx = v5865;

    // 0x14277fbdc: mov r8, rdi
    r8 = v5865;

    // 0x14277fbf7: mov r9, qword ptr [rbp - 0x10]
    r9 = v5260;

    // 0x14277fc28: mov rdi, r14
    rdi = v5854;

    // 0x14277fc2b: mov r9, r14
    r9 = v5854;

    // 0x14277fc2e: xor rdi, r8
    rdi = v5949;

    // 0x14277fc35: mov rdx, rdi
    rdx = v5962;

    // 0x14277fc3c: mov r14, rdi
    r14 = v5962;

    // 0x14277fc81: xor r9, rsi
    r9 = v6057;

    // 0x14277fc88: mov rdx, r9
    rdx = v6066;

    // 0x14277fc8f: mov r14, r9
    r14 = v6066;

    // 0x14277fca6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4093;

    // 0x14277fcb8: sub r14, qword ptr [rbp - 0xd8]
    r14 = t89;

    // 0x14277fcc6: mov rax, r14
    rax = v6123;

    // 0x14277fcc9: sub rax, r12
    rax = t90;

    // 0x14277fccc: sub rax, qword ptr [rbp - 0xb0]
    rax = v6144;

    // 0x14277fcd3: sub rax, r10
    rax = v6152;

    // 0x14277fcd6: sub rax, r11
    rax = v6160;

    // 0x14277fce3: add rcx, rax
    rcx = t91;

    // 0x14277fce6: add r12, qword ptr [rbp - 0x108]
    r12 = t92;

    // 0x14277fced: add r12, qword ptr [rbp - 0x70]
    r12 = v6186;

    // 0x14277fcf1: add r12, r11
    r12 = v6194;

    // 0x14277fcfe: add rax, r12
    rax = t93;

    // 0x14277fd10: add rax, rcx
    rax = v6212;

    // 0x14277fd21: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3568;

    // 0x14277fd25: mov rax, rsi
    rax = v6265;

    // 0x14277fd2b: mov r9, rax
    r9 = v6269;

    // 0x14277fd37: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4927;

    // 0x14277fd3b: mov r8, rdi
    r8 = v6295;

    // 0x14277fd4c: mov rax, r8
    rax = v6299;

    // 0x14277fd52: mov rsi, rax
    rsi = v6310;

    // 0x14277fd5e: mov rax, rdi
    rax = v6295;

    // 0x14277fd80: mov r11, rax
    r11 = v6357;

    // 0x14277fd85: mov rdi, rdx
    rdi = v6364;

    // 0x14277fd92: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3419;

    // 0x14277fd99: imul r10, rbx
    r10 = t94;

    // 0x14277fda7: imul rbx, rdx
    rbx = t95;

    // 0x14277fdb2: mov rax, qword ptr [rbp - 0x10]
    rax = v5260;

    // 0x14277fdb6: add rax, rbx
    rax = v6384;

    // 0x14277fdb9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4993;

    // 0x14277fdc0: or rdx, qword ptr [rbp - 0x90]
    rdx = v4826;

    // 0x14277fdce: imul rax, rdx
    rax = v6401;

    // 0x14277fdd6: add r10, rax
    r10 = t96;

    // 0x14277fde0: sub rbx, rax
    rbx = t97;

    // 0x14277fdea: add r11, rsi
    r11 = v6315;

    // 0x14277fe00: lea rdx, [r11 + rax]
    rdx = v6509;

    // 0x14277fe60: mov rcx, rdx
    rcx = v6511;

    // 0x14277fede: mov rcx, r9
    rcx = v6274;

    // 0x14277fee5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6665;

    // 0x14277feed: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6511;

    // 0x14277ff17: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4126;

    // 0x14277ff51: mov r13, qword ptr [rbp - 0x60]
    r13 = v6605;

    // 0x14277ffd1: mov rax, qword ptr [rbp - 0xa0]
    rax = v6844;

    // 0x14277fffd: mov rax, qword ptr [rbp - 0x58]
    rax = v6515;

    // 0x142780001: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6634;

    // 0x142780113: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4190;

    // 0x142780151: mov r14, qword ptr [rbp - 0x178]
    r14 = v4223;

    // 0x142780158: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3473;

    // 0x1427801d8: mov rax, qword ptr [rbp - 0x60]
    rax = v7039;

    // 0x1427801f9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7577;

    // 0x142780244: add rax, qword ptr [rbp - 0x140]
    rax = t98;

    // 0x142780258: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3419;

    // 0x14278025f: imul rsi, rdx
    rsi = t99;

    // 0x14278026d: imul rcx, rdx
    rcx = t100;

    // 0x142780276: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6429;

    // 0x14278027a: add rdi, rax
    rdi = v8207;

    // 0x14278027d: sub rsi, rdi
    rsi = t101;

    // 0x142780280: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6384;

    // 0x142780287: sub rdx, rdi
    rdx = t102;

    // 0x14278028a: sub rcx, rdi
    rcx = t103;

    // 0x14278028d: add rax, qword ptr [rbp - 0x150]
    rax = v6444;

    // 0x142780299: add rdx, qword ptr [rbp - 0x68]
    rdx = t104;

    // 0x14278029d: sub rdx, rsi
    rdx = v8255;

    // 0x1427802a0: sub rcx, rsi
    rcx = v8235;

    // 0x1427802a3: add rax, rsi
    rax = v8243;

    // 0x1427802a6: mov r13, qword ptr [rbp - 0x78]
    r13 = v5796;

    // 0x1427802ae: sub rcx, rdx
    rcx = v8271;

    // 0x1427802b1: add rax, rdx
    rax = v8279;

    // 0x1427802b4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6222;

    // 0x1427802bc: add rax, rcx
    rax = v8301;

    // 0x1427802c9: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3432;

    // 0x1427802d0: imul rdx, rcx
    rdx = t105;

    // 0x1427802d8: add rdx, rcx
    rdx = v8325;

    // 0x1427802df: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6893;

    // 0x1427802e6: add rdx, rdx
    rdx = v8354;

    // 0x1427802e9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6511;

    // 0x1427802ed: mov r10, qword ptr [rbp - 0x138]
    r10 = v6274;

    // 0x1427802f4: add rcx, r10
    rcx = v8364;

    // 0x1427802f7: mov rsi, rcx
    rsi = v8368;

    // 0x1427802fa: sub rsi, rdx
    rsi = v8376;

    // 0x14278030a: mov rdx, rsi
    rdx = v8378;

    // 0x142780315: mov r8, rsi
    r8 = v8407;

    // 0x14278031b: mov r9, qword ptr [rbp - 0x158]
    r9 = v6490;

    // 0x14278032d: mov r9, qword ptr [rbp - 0x160]
    r9 = v6276;

    // 0x14278033f: mov r14, r9
    r14 = v8459;

    // 0x142780342: mov r9, r10
    r9 = v8366;

    // 0x14278034c: mov r15, r10
    r15 = v8477;

    // 0x142780365: mov r12, qword ptr [rbp - 0x28]
    r12 = v6665;

    // 0x142780369: mov r10, r12
    r10 = v8516;

    // 0x1427803a4: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v4339;

    // 0x1427803ab: mov r12, qword ptr [rbp - 0x198]
    r12 = v4555;

    // 0x1427803b2: mov r14, qword ptr [rbp - 0x180]
    r14 = v4781;

    // 0x1427803fe: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3460;

    // 0x142780405: sub rcx, rdi
    rcx = v8711;

    // 0x142780408: mov r10, qword ptr [rbp - 0x50]
    r10 = v5352;

    // 0x142780410: sub r11, rdi
    r11 = v8702;

    // 0x142780413: sub r11, rcx
    r11 = v8731;

    // 0x142780416: mov r15, qword ptr [rbp - 0x80]
    r15 = v5525;

    // 0x14278041e: add r11, rcx
    r11 = v8727;

    // 0x142780421: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6222;

    // 0x142780425: mov rcx, rdx
    rcx = v8761;

    // 0x142780428: or rcx, r13
    rcx = v8287;

    // 0x142780436: add r11, rsi
    r11 = v8772;

    // 0x142780439: mov r12, qword ptr [rbp - 0x188]
    r12 = v4969;

    // 0x142780451: mov r8, qword ptr [rbp - 0x68]
    r8 = v3473;

    // 0x142780455: imul rsi, r8
    rsi = t106;

    // 0x14278045d: mov rcx, rdx
    rcx = v8761;

    // 0x142780460: add rsi, r8
    rsi = v8805;

    // 0x142780466: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3486;

    // 0x14278046d: sub rdi, r8
    rdi = v8827;

    // 0x142780488: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x14278048f: mov r13, qword ptr [rbp - 0x38]
    r13 = v6244;

    // 0x14278049c: mov rax, qword ptr [rbp - 0x10]
    rax = v8335;

    // 0x1427804b5: setne al
    rax = t107;

    // 0x1427804b8: or al, r9b
    rax = t107;

    // 0x1427804bb: and al, r14b
    rax = t108;

    // 0x1427804c4: mov r13, r10
    r13 = v8725;

    // 0x1427804d8: add rax, r8
    rax = v8825;

    // 0x1427804f5: mov r14, qword ptr [rbp - 0x48]
    r14 = v5837;

    // 0x1427804fc: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3499;

    // 0x142780503: mov rcx, r9
    rcx = v9027;

    // 0x142780518: mov rax, rcx
    rax = v9031;

    // 0x14278052c: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3512;

    // 0x14278053b: add rsi, rdx
    rsi = v9051;

    // 0x14278053e: add rsi, rdi
    rsi = v9057;

    // 0x142780541: add rax, r9
    rax = v9027;

    // 0x142780557: mov r11, qword ptr [rbp - 0x68]
    r11 = v3473;

    // 0x14278055b: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v3525;

    // 0x142780562: sub r11, rbx
    r11 = t109;

    // 0x142780565: imul r11, qword ptr [rbp - 0xb0]
    r11 = v9129;

    // 0x14278057e: lea rax, [rbx + r11]
    rax = t110;

    // 0x142780582: sub rdx, rax
    rdx = t111;

    // 0x14278058f: add rcx, rdx
    rcx = t112;

    // 0x142780592: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v2903;

    // 0x142780599: mov esi, r10d
    rsi = t113;

    // 0x14278059c: and esi, 0xacde6b1a
    rsi = t114;

    // 0x1427805a2: add rsi, rsi
    rsi = t115;

    // 0x1427805af: add rdx, r10
    rdx = t116;

    // 0x1427805b2: mov rdi, rdx
    rdi = v9193;

    // 0x1427805b5: sub rdx, rsi
    rdx = t117;

    // 0x1427805bc: add r11, rcx
    r11 = v9137;

    // 0x1427805bf: mov rsi, r11
    rsi = v9215;

    // 0x1427805c2: neg rsi
    rsi = t118;

    // 0x1427805c9: mov r8, r10
    r8 = v9170;

    // 0x1427805d6: and r8, r14
    r8 = t119;

    // 0x1427805d9: and rdi, r14
    rdi = t120;

    // 0x1427805dc: mov r9, r10
    r9 = v9170;

    // 0x1427805df: shr r9, 0x23
    r9 = t121;

    // 0x1427805e3: shr r10, 0x22
    r10 = t122;

    // 0x1427805e7: and r10d, 0x39935d3
    r10 = t123;

    // 0x1427805f1: adc r9d, 0
    r9 = t124;

    // 0x1427805f5: and rdx, r14
    rdx = t125;

    // 0x1427805fb: sbb r9d, r10d
    r9 = t126;

    // 0x1427805fe: add r9d, 0x11cc9ae9
    r9 = t127;

    // 0x142780605: shl r9, 0x23
    r9 = t128;

    // 0x142780609: sub rdx, r11
    rdx = t129;

    // 0x14278060c: sub rdx, rbx
    rdx = t130;

    // 0x14278060f: add rdx, r9
    rdx = t131;

    // 0x14278061c: imul rdi, rbx
    rdi = t132;

    // 0x142780620: sub rdi, r11
    rdi = t133;

    // 0x142780623: add rcx, rax
    rcx = v9150;

    // 0x142780626: sub rdx, rsi
    rdx = v9352;

    // 0x142780629: sub rdi, rsi
    rdi = v9366;

    // 0x14278062c: add rcx, rsi
    rcx = v9374;

    // 0x14278062f: mov r10, qword ptr [rbp - 0x78]
    r10 = v5796;

    // 0x142780637: sub rdi, rdx
    rdi = v9390;

    // 0x14278063a: add rcx, rdx
    rcx = v9398;

    // 0x14278063d: mov r11, qword ptr [rbp - 0x40]
    r11 = v6222;

    // 0x142780645: add rcx, rdi
    rcx = v9420;

    // 0x142780648: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v3538;

    // 0x14278064f: mov rax, r9
    rax = v9442;

    // 0x142780652: mov rbx, qword ptr [rbp - 0x48]
    rbx = v9020;

    // 0x142780675: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v3551;

    // 0x142780684: add rdi, rdx
    rdi = v9461;

    // 0x142780687: add rdi, rsi
    rdi = v9454;

    // 0x14278068a: add rax, r9
    rax = v9442;

    // 0x1427806b2: sub rax, qword ptr [rbp - 0xd8]
    rax = t134;

    // 0x1427806b9: mov r9, qword ptr [rbp - 0x50]
    r9 = v5352;

    // 0x1427806c1: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5561;

    // 0x1427806c8: sub rdx, rax
    rdx = v9556;

    // 0x1427806d5: add rcx, rdx
    rcx = t135;

    // 0x1427806dc: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6123;

    // 0x1427806e3: sub rdx, rax
    rdx = v9580;

    // 0x1427806e6: sub rdx, rcx
    rdx = v9582;

    // 0x1427806e9: mov rsi, rdx
    rsi = v9590;

    // 0x1427806f6: add rdx, rsi
    rdx = t136;

    // 0x1427806f9: add rax, qword ptr [rbp - 0x108]
    rax = v3643;

    // 0x142780700: add rax, rcx
    rax = v9610;

    // 0x14278070d: add rcx, rax
    rcx = t137;

    // 0x142780714: add rcx, rdx
    rcx = v9628;

    // 0x142780729: mov r8, qword ptr [rbp - 0x90]
    r8 = v4826;

    // 0x142780730: imul rax, r8
    rax = v9659;

    // 0x14278073e: imul r8, rcx
    r8 = v9667;

    // 0x142780757: sub r8, rcx
    r8 = v9669;

    // 0x14278075a: mov rdx, r8
    rdx = v9687;

    // 0x142780761: sub r8, rdx
    r8 = v9687;

    // 0x142780775: sub r8, rsi
    r8 = v9701;

    // 0x142780789: sub r8, rdi
    r8 = v9723;

    // 0x14278078c: mov r9, r8
    r9 = v9745;

    // 0x1427807a7: add rax, rcx
    rax = v9769;

    // 0x1427807aa: add rax, rdx
    rax = v9777;

    // 0x1427807ad: add rax, rsi
    rax = v9785;

    // 0x1427807b0: add rax, rdi
    rax = v9793;

    // 0x1427807b3: add rax, r8
    rax = v9801;

    // 0x1427807c3: add rcx, qword ptr [rbp - 0x38]
    rcx = t138;

    // 0x1427807ce: pop rbp
    rbp = v2057;

    // 0x140409653: mov rsp, r12
    rsp = v8864;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8315;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8890;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8786;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8817;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8981;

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
    rdx = v9434;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023dfc: mov rax, rcx
    rax = v9861;

    // 0x140023dff: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023e09: mov r9, rcx
    r9 = v9861;

    // 0x140023e0c: imul r9, r8
    r9 = t139;

    // 0x140023e10: mov r10, r9
    r10 = v9977;

    // 0x140023e13: shr r10, 0x20
    r10 = t140;

    // 0x140023e17: mov rcx, r9
    rcx = v9977;

    // 0x140023e1a: shr rcx, 0x3c
    rcx = t141;

    // 0x140023e1e: shr r10, cl
    r10 = t142;

    // 0x140023e21: xor r10, r9
    r10 = t143;

    // 0x140023e24: imul r10, r8
    r10 = t144;

    // 0x140023e28: xor r10, rax
    r10 = t145;

    // 0x140023e2b: mov bl, byte ptr [rdx + 8]
    rbx = t146;

    // 0x140023e2e: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140023e41: imul rdx, r10
    rdx = t147;

    // 0x140023e4f: xor rcx, rax
    rcx = t148;

    // 0x140023e52: xor rcx, rdx
    rcx = t149;

    // 0x140023e5f: imul rax, r10
    rax = t150;

    // 0x140023e6a: sub rdx, rax
    rdx = t151;

    // 0x140023e6d: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140475797: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414f1698: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414f16a9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14277f18b: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14277f1bd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t236;
    *(uint8_t*)0x7fff001feda6 = t237;
    *(uint8_t*)0x7fff001feda5 = t238;
    *(uint8_t*)0x7fff001feda4 = t239;
    *(uint8_t*)0x7fff001feda3 = t240;
    *(uint8_t*)0x7fff001feda2 = t241;
    *(uint8_t*)0x7fff001feda1 = t242;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x14277f1c4: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14277f1e5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x319d4e94a4ef0bbf;

    // 0x14277f1e8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14277f1f8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x319d4e94a4ef0bc0;

    // 0x14277f201: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2888;

    // 0x14277f21c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5da996780af7a854;

    // 0x14277f223: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2922;

    // 0x14277f231: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5da996780af7a853;

    // 0x14277f23a: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x14277f24b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2965;

    // 0x14277f27f: mov ecx, edx
    *(bytes<0>*)<sym> = t250;

    // 0x14277f2aa: mov ecx, edx
    *(bytes<0>*)<sym> = t251;

    // 0x14277f2e0: mov ecx, edx
    *(bytes<0>*)<sym> = t252;

    // 0x14277f309: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = t253;
    *(uint8_t*)0x7fff001fec56 = t254;
    *(uint8_t*)0x7fff001fec55 = t255;
    *(uint8_t*)0x7fff001fec54 = t256;
    *(uint8_t*)0x7fff001fec53 = t257;
    *(uint8_t*)0x7fff001fec52 = t258;
    *(uint8_t*)0x7fff001fec51 = t259;
    *(uint64_t*)0x7fff001fec50 = v2903;

    // 0x14277f326: mov ecx, edx
    *(bytes<0>*)<sym> = t260;

    // 0x14277f377: mov ecx, edx
    *(bytes<0>*)<sym> = t261;

    // 0x14277f390: cmp r13, rax
    *(bytes<0>*)<sym> = t262;

    // 0x14277f39b: and eax, ebx
    *(bytes<0>*)<sym> = t263;

    // 0x14277f3a4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t264;
    *(uint8_t*)0x7fff001fed5e = t265;
    *(uint8_t*)0x7fff001fed5d = t266;
    *(uint8_t*)0x7fff001fed5c = t267;
    *(uint8_t*)0x7fff001fed5b = t268;
    *(uint8_t*)0x7fff001fed5a = t269;
    *(uint8_t*)0x7fff001fed59 = t270;
    *(uint64_t*)0x7fff001fed58 = v3400;

    // 0x14277f3b6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t271;
    *(uint8_t*)0x7fff001fed46 = t272;
    *(uint8_t*)0x7fff001fed45 = t273;
    *(uint8_t*)0x7fff001fed44 = t274;
    *(uint8_t*)0x7fff001fed43 = t275;
    *(uint8_t*)0x7fff001fed42 = t276;
    *(uint8_t*)0x7fff001fed41 = t277;
    *(uint64_t*)0x7fff001fed40 = v3419;

    // 0x14277f3c1: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t278;
    *(uint8_t*)0x7fff001fec7e = t279;
    *(uint8_t*)0x7fff001fec7d = t280;
    *(uint8_t*)0x7fff001fec7c = t281;
    *(uint8_t*)0x7fff001fec7b = t282;
    *(uint8_t*)0x7fff001fec7a = t283;
    *(uint8_t*)0x7fff001fec79 = t284;
    *(uint64_t*)0x7fff001fec78 = v3432;

    // 0x14277f3d6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3447;

    // 0x14277f3e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3460;

    // 0x14277f3f2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t285;
    *(uint8_t*)0x7fff001fedce = t286;
    *(uint8_t*)0x7fff001fedcd = t287;
    *(uint8_t*)0x7fff001fedcc = t288;
    *(uint8_t*)0x7fff001fedcb = t289;
    *(uint8_t*)0x7fff001fedca = t290;
    *(uint8_t*)0x7fff001fedc9 = t291;
    *(uint64_t*)0x7fff001fedc8 = v3473;

    // 0x14277f3fd: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t292;
    *(uint8_t*)0x7fff001fec76 = t293;
    *(uint8_t*)0x7fff001fec75 = t294;
    *(uint8_t*)0x7fff001fec74 = t295;
    *(uint8_t*)0x7fff001fec73 = t296;
    *(uint8_t*)0x7fff001fec72 = t297;
    *(uint8_t*)0x7fff001fec71 = t298;
    *(uint64_t*)0x7fff001fec70 = v3486;

    // 0x14277f40b: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3499;

    // 0x14277f419: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3512;

    // 0x14277f427: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t299;
    *(uint8_t*)0x7fff001fec5e = t300;
    *(uint8_t*)0x7fff001fec5d = t301;
    *(uint8_t*)0x7fff001fec5c = t302;
    *(uint8_t*)0x7fff001fec5b = t303;
    *(uint8_t*)0x7fff001fec5a = t304;
    *(uint8_t*)0x7fff001fec59 = t305;
    *(uint64_t*)0x7fff001fec58 = v3525;

    // 0x14277f435: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3538;

    // 0x14277f443: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3551;

    // 0x14277f45a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3568;

    // 0x14277f490: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t306;
    *(uint8_t*)0x7fff001fedae = t307;
    *(uint8_t*)0x7fff001fedad = t308;
    *(uint8_t*)0x7fff001fedac = t309;
    *(uint8_t*)0x7fff001fedab = t310;
    *(uint8_t*)0x7fff001fedaa = t311;
    *(uint8_t*)0x7fff001feda9 = t312;
    *(uint64_t*)0x7fff001feda8 = v3624;

    // 0x14277f49a: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t313;
    *(uint8_t*)0x7fff001fed2e = t314;
    *(uint8_t*)0x7fff001fed2d = t315;
    *(uint8_t*)0x7fff001fed2c = t316;
    *(uint8_t*)0x7fff001fed2b = t317;
    *(uint8_t*)0x7fff001fed2a = t318;
    *(uint8_t*)0x7fff001fed29 = t319;
    *(uint64_t*)0x7fff001fed28 = v3643;

    // 0x14277f4ab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb5cdf8a753eb29;

    // 0x14277f4ae: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14277f4be: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb5cdf8a753eb2a;

    // 0x14277f4c4: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3693;

    // 0x14277f4e8: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3729;

    // 0x14277f4ef: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3748;

    // 0x14277f506: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3778;

    // 0x14277f50d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3797;

    // 0x14277f524: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3827;

    // 0x14277f5c7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4027;

    // 0x14277f5f9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t320;
    *(uint8_t*)0x7fff001fedfe = t321;
    *(uint8_t*)0x7fff001fedfd = t322;
    *(uint8_t*)0x7fff001fedfc = t323;
    *(uint8_t*)0x7fff001fedfb = t324;
    *(uint8_t*)0x7fff001fedfa = t325;
    *(uint8_t*)0x7fff001fedf9 = t326;
    *(uint64_t*)0x7fff001fedf8 = v4093;

    // 0x14277f611: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t327;
    *(uint8_t*)0x7fff001fed7e = t328;
    *(uint8_t*)0x7fff001fed7d = t329;
    *(uint8_t*)0x7fff001fed7c = t330;
    *(uint8_t*)0x7fff001fed7b = t331;
    *(uint8_t*)0x7fff001fed7a = t332;
    *(uint8_t*)0x7fff001fed79 = t333;
    *(uint64_t*)0x7fff001fed78 = v4126;

    // 0x14277f643: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x37;
    *(uint8_t*)0x7fff001fecc6 = 0x90;
    *(uint8_t*)0x7fff001fecc5 = 0x4c;
    *(uint8_t*)0x7fff001fecc4 = 0x71;
    *(uint8_t*)0x7fff001fecc3 = 0x51;
    *(uint8_t*)0x7fff001fecc2 = 0x97;
    *(uint8_t*)0x7fff001fecc1 = 0xcd;
    *(uint64_t*)0x7fff001fecc0 = v4190;

    // 0x14277f65e: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x11;
    *(uint8_t*)0x7fff001fecbe = 0x51;
    *(uint8_t*)0x7fff001fecbd = 0x22;
    *(uint8_t*)0x7fff001fecbc = 0x97;
    *(uint8_t*)0x7fff001fecbb = 0x31;
    *(uint8_t*)0x7fff001fecba = 0xf5;
    *(uint8_t*)0x7fff001fecb9 = 0xda;
    *(uint64_t*)0x7fff001fecb8 = v4223;

    // 0x14277f6c7: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xf0;
    *(uint64_t*)0x7fff001fec80 = v4339;

    // 0x14277f78d: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x2;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v4555;

    // 0x14277f7dd: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0xb7;
    *(uint8_t*)0x7fff001fec8e = 0xfd;
    *(uint8_t*)0x7fff001fec8d = 0xb2;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x4e;
    *(uint8_t*)0x7fff001fec8a = 0x37;
    *(uint8_t*)0x7fff001fec89 = 0x59;
    *(uint64_t*)0x7fff001fec88 = v4649;

    // 0x14277f826: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x43;
    *(uint8_t*)0x7fff001fec96 = 0x17;
    *(uint8_t*)0x7fff001fec95 = 0x6d;
    *(uint8_t*)0x7fff001fec94 = 0x25;
    *(uint8_t*)0x7fff001fec93 = 0x10;
    *(uint8_t*)0x7fff001fec92 = 0x93;
    *(uint8_t*)0x7fff001fec91 = 0xf4;
    *(uint64_t*)0x7fff001fec90 = v4733;

    // 0x14277f84d: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4781;

    // 0x14277f857: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x2e;
    *(uint8_t*)0x7fff001fed66 = 0xb1;
    *(uint8_t*)0x7fff001fed65 = 0xb;
    *(uint8_t*)0x7fff001fed64 = 0x65;
    *(uint8_t*)0x7fff001fed63 = 0x2a;
    *(uint8_t*)0x7fff001fed62 = 0xda;
    *(uint8_t*)0x7fff001fed61 = 0xaa;
    *(uint64_t*)0x7fff001fed60 = v4430;

    // 0x14277f863: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xe0;

    // 0x14277f86e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4826;

    // 0x14277f8db: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4927;

    // 0x14277f8fd: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x10;
    *(uint8_t*)0x7fff001fecae = 0xe1;
    *(uint8_t*)0x7fff001fecad = 0x8f;
    *(uint8_t*)0x7fff001fecac = 0x7e;
    *(uint8_t*)0x7fff001fecab = 0x29;
    *(uint8_t*)0x7fff001fecaa = 0xe8;
    *(uint8_t*)0x7fff001feca9 = 0x1a;
    *(uint64_t*)0x7fff001feca8 = v4969;

    // 0x14277f915: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4993;

    // 0x14277fa3a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5352;

    // 0x14277fa53: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5260;

    // 0x14277fa8e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x657ae688a637af1c;

    // 0x14277fac6: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5525;

    // 0x14277fad7: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = t334;
    *(uint8_t*)0x7fff001feca6 = t335;
    *(uint8_t*)0x7fff001feca5 = t336;
    *(uint8_t*)0x7fff001feca4 = t337;
    *(uint8_t*)0x7fff001feca3 = t338;
    *(uint8_t*)0x7fff001feca2 = t339;
    *(uint8_t*)0x7fff001feca1 = t340;
    *(uint64_t*)0x7fff001feca0 = v5561;

    // 0x14277fae4: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5365;

    // 0x14277fb03: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5623;

    // 0x14277fb9a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5796;

    // 0x14277fbb1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x83130b62ffb2f3a7;

    // 0x14277fbba: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5837;

    // 0x14277fbfb: mov qword ptr [rcx + rdx], r9
    *(uint64_t*)0x7fff001fed10 = v5902;

    // 0x14277fc13: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc6b4aa9e70b428f5;

    // 0x14277fc1a: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14277fc68: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa651120032dde22b;

    // 0x14277fc71: mov dword ptr [rbp - 0xe4], edx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x14277fcbf: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t341;
    *(uint8_t*)0x7fff001fecce = t342;
    *(uint8_t*)0x7fff001feccd = t343;
    *(uint8_t*)0x7fff001feccc = t344;
    *(uint8_t*)0x7fff001feccb = t345;
    *(uint8_t*)0x7fff001fecca = t346;
    *(uint8_t*)0x7fff001fecc9 = t347;
    *(uint64_t*)0x7fff001fecc8 = v6123;

    // 0x14277fd08: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6222;

    // 0x14277fd13: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t348;
    *(uint8_t*)0x7fff001fedfe = t349;
    *(uint8_t*)0x7fff001fedfd = t350;
    *(uint8_t*)0x7fff001fedfc = t351;
    *(uint8_t*)0x7fff001fedfb = t352;
    *(uint8_t*)0x7fff001fedfa = t353;
    *(uint8_t*)0x7fff001fedf9 = t354;
    *(uint64_t*)0x7fff001fedf8 = v6244;

    // 0x14277fd30: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6276;

    // 0x14277fdab: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t355;
    *(uint8_t*)0x7fff001fecee = t356;
    *(uint8_t*)0x7fff001feced = t357;
    *(uint8_t*)0x7fff001fecec = t358;
    *(uint8_t*)0x7fff001feceb = t359;
    *(uint8_t*)0x7fff001fecea = t360;
    *(uint8_t*)0x7fff001fece9 = t361;
    *(uint64_t*)0x7fff001fece8 = v6384;

    // 0x14277fdc7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6411;

    // 0x14277fdd2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v6429;

    // 0x14277fdd9: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t369;
    *(uint8_t*)0x7fff001fece6 = t370;
    *(uint8_t*)0x7fff001fece5 = t371;
    *(uint8_t*)0x7fff001fece4 = t372;
    *(uint8_t*)0x7fff001fece3 = t373;
    *(uint8_t*)0x7fff001fece2 = t374;
    *(uint8_t*)0x7fff001fece1 = t375;
    *(uint64_t*)0x7fff001fece0 = v6444;

    // 0x14277fde3: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t376;
    *(uint8_t*)0x7fff001fecf6 = t377;
    *(uint8_t*)0x7fff001fecf5 = t378;
    *(uint8_t*)0x7fff001fecf4 = t379;
    *(uint8_t*)0x7fff001fecf3 = t380;
    *(uint8_t*)0x7fff001fecf2 = t381;
    *(uint8_t*)0x7fff001fecf1 = t382;
    *(uint64_t*)0x7fff001fecf0 = v6463;

    // 0x14277fdef: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6490;

    // 0x14277fe09: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6515;

    // 0x14277fe44: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6605;

    // 0x14277fe55: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6634;

    // 0x14277fe5c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0xd0;
    *(uint8_t*)0x7fff001fedc2 = 0x78;
    *(uint8_t*)0x7fff001fedc1 = 0x42;
    *(uint64_t*)0x7fff001fedc0 = v6511;

    // 0x14277fe66: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0xd0;
    *(uint8_t*)0x7fff001fee0a = 0x78;
    *(uint8_t*)0x7fff001fee09 = 0x42;
    *(uint64_t*)0x7fff001fee08 = v6665;

    // 0x14277fe9d: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0xa82bf;

    // 0x14277fed0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6844;

    // 0x14277fed7: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6274;

    // 0x14277fef4: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6893;

    // 0x14277feff: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277ff06: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6926;

    // 0x14277ff23: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277ff29: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x1d;
    *(uint64_t*)0x7fff001fed78 = v6959;

    // 0x14277ff38: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0xfff7bd41;

    // 0x14277ff40: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x14277ff67: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0xc;
    *(uint64_t*)0x7fff001fedd0 = v7039;

    // 0x14277ff77: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0xffff8000;

    // 0x14277ff7f: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14277ffbe: cmp eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = 0x40552;

    // 0x14277ffc5: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xfffe03a9;

    // 0x14277fff3: mov dword ptr [rbp - 0x30], r12d
    *(uint32_t*)0x7fff001fee00 = 0x985aa809;

    // 0x142780044: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x4;
    *(uint8_t*)0x7fff001fee1d = 0x8b;
    *(uint8_t*)0x7fff001fee1c = 0x80;
    *(uint32_t*)0x7fff001fee1c = 0x48b80;

    // 0x142780047: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0xb;
    *(uint64_t*)0x7fff001fed98 = v7365;

    // 0x142780090: mov dword ptr [rbp - 0x18], r15d
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x8;
    *(uint8_t*)0x7fff001fee19 = 0xab;
    *(uint8_t*)0x7fff001fee18 = 0x9e;
    *(uint32_t*)0x7fff001fee18 = 0x8ab9e;

    // 0x1427800b3: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0xc;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0xc0042;

    // 0x1427800c2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0xf;
    *(uint8_t*)0x7fff001fee01 = 0xd0;
    *(uint64_t*)0x7fff001fee00 = v7577;

    // 0x1427800c8: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xfff57d41;

    // 0x1427800d1: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1427800d6: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x1427800de: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1427800e7: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfff5580b;

    // 0x1427800ef: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xfffef900;

    // 0x1427800f5: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142780100: cmp edi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x48000;

    // 0x14278011a: movups xmmword ptr [rax + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x142780138: cmp edi, edx
    *(bytes<0>*)<sym> = 0x40742;

    // 0x14278013e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffe03a9;

    // 0x14278015c: mov qword ptr [rdx + r14], rcx
    *(uint8_t*)0x7fff001fed17 = t383;
    *(uint8_t*)0x7fff001fed16 = t384;
    *(uint8_t*)0x7fff001fed15 = t385;
    *(uint8_t*)0x7fff001fed14 = t386;
    *(uint8_t*)0x7fff001fed13 = t387;
    *(uint8_t*)0x7fff001fed12 = t388;
    *(uint8_t*)0x7fff001fed11 = t389;
    *(uint64_t*)0x7fff001fed10 = v7814;

    // 0x1427801ad: cmp eax, esi
    *(bytes<0>*)<sym> = 0x2fdd;

    // 0x1427801eb: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0xfffe03a9;

    // 0x1427801fd: cmp edi, 1
    *(bytes<0>*)<sym> = 0xfd022;

    // 0x14278021b: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xc0042;

    // 0x1427802db: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
    *(uint64_t*)0x7fff001fee20 = v8335;

    // 0x14278037a: cmp r12, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142780391: cmp rcx, r9
    *(bytes<0>*)<sym> = v8509;

    // 0x14278039d: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xffffffff5f6ffaae;

    // 0x1427803b9: mov qword ptr [r14 + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x3d;
    *(uint64_t*)0x7fff001ff008 = v8606;

    // 0x1427803bd: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427803d8: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x1d07842bf;

    // 0x142780493: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v8866;

    // 0x142780497: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v8315;

    // 0x1427804a0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t411;
    *(uint8_t*)0x7fff001fee76 = t412;
    *(uint8_t*)0x7fff001fee75 = t413;
    *(uint8_t*)0x7fff001fee74 = t414;
    *(uint8_t*)0x7fff001fee73 = t415;
    *(uint8_t*)0x7fff001fee72 = t416;
    *(uint8_t*)0x7fff001fee71 = t417;
    *(uint64_t*)0x7fff001fee70 = v8890;

    // 0x1427804a5: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8786;

    // 0x1427804ad: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v8817;

    // 0x1427804db: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v8981;

    // 0x14278050a: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9020;

    // 0x142780547: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9095;

    // 0x14278054f: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9087;

    // 0x142780599: mov esi, r10d
    *(bytes<0>*)<sym> = t425;

    // 0x14278059c: and esi, 0xacde6b1a
    *(bytes<0>*)<sym> = t426;

    // 0x1427805e7: and r10d, 0x39935d3
    *(bytes<0>*)<sym> = t427;

    // 0x1427805ee: cmp rdi, r8
    *(bytes<0>*)<sym> = t428;

    // 0x1427805f1: adc r9d, 0
    *(bytes<0>*)<sym> = t429;

    // 0x1427805f8: cmp rdi, rdx
    *(bytes<0>*)<sym> = t430;

    // 0x1427805fb: sbb r9d, r10d
    *(bytes<0>*)<sym> = t431;

    // 0x1427805fe: add r9d, 0x11cc9ae9
    *(bytes<0>*)<sym> = t432;

    // 0x142780690: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t433;
    *(uint8_t*)0x7fff001fefb6 = t434;
    *(uint8_t*)0x7fff001fefb5 = t435;
    *(uint8_t*)0x7fff001fefb4 = t436;
    *(uint8_t*)0x7fff001fefb3 = t437;
    *(uint8_t*)0x7fff001fefb2 = t438;
    *(uint8_t*)0x7fff001fefb1 = t439;
    *(uint64_t*)0x7fff001fefb0 = v9434;

    // 0x142780698: mov qword ptr [r12 + 0x180], rdi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9499;

    // 0x1427806a0: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v9491;

    // 0x142780717: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t440;
    *(uint8_t*)0x7fff001fefde = t441;
    *(uint8_t*)0x7fff001fefdd = t442;
    *(uint8_t*)0x7fff001fefdc = t443;
    *(uint8_t*)0x7fff001fefdb = t444;
    *(uint8_t*)0x7fff001fefda = t445;
    *(uint8_t*)0x7fff001fefd9 = t446;
    *(uint64_t*)0x7fff001fefd8 = v9640;

    // 0x140409656: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x14040965b;

    // 0x140409663: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x140409667;

    // 0x140023df6: push rsi
    *(uint8_t*)0x7fff001feff7 = t447;
    *(uint8_t*)0x7fff001feff6 = t448;
    *(uint8_t*)0x7fff001feff5 = t449;
    *(uint8_t*)0x7fff001feff4 = t450;
    *(uint8_t*)0x7fff001feff3 = t451;
    *(uint8_t*)0x7fff001feff2 = t452;
    *(uint8_t*)0x7fff001feff1 = t453;
    *(uint64_t*)0x7fff001feff0 = v9881;

    // 0x140023df7: push rbx
    *(uint8_t*)0x7fff001fefef = t454;
    *(uint8_t*)0x7fff001fefee = t455;
    *(uint8_t*)0x7fff001fefed = t456;
    *(uint8_t*)0x7fff001fefec = t457;
    *(uint8_t*)0x7fff001fefeb = t458;
    *(uint8_t*)0x7fff001fefea = t459;
    *(uint8_t*)0x7fff001fefe9 = t460;
    *(uint64_t*)0x7fff001fefe8 = v9911;

    // 0x140023e6d: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x3e;
    *(uint64_t*)0x7fff001fefb8 = 0x140023e6f;

    // 0xf45f130c41e11cca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xf45f130c41e11ccc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xf45f130c41e11cce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xf45f130c41e11cd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xf45f130c41e11cd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xf45f130c41e11cd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xf45f130c41e11cd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xf45f130c41e11cd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xf45f130c41e11cda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xf45f130c41e11cdc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xf45f130c41e11cde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xf45f130c41e11ce0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xf45f130c41e11ce2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xf45f130c41e11ce4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xf45f130c41e11ce6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xf45f130c41e11ce8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xf45f130c41e11cea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xf45f130c41e11cec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xf45f130c41e11cee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xf45f130c41e11cf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xf45f130c41e11cf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xf45f130c41e11cf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xf45f130c41e11cf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xf45f130c41e11cf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xf45f130c41e11cfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xf45f130c41e11cfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xf45f130c41e11cfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xf45f130c41e11d00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xf45f130c41e11d02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xf45f130c41e11d04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xf45f130c41e11d06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xf45f130c41e11d08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xf45f130c41e11d0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xf45f130c41e11d0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xf45f130c41e11d0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xf45f130c41e11d10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xf45f130c41e11d12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xf45f130c41e11d14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xf45f130c41e11d16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xf45f130c41e11d18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xf45f130c41e11d1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;
```
