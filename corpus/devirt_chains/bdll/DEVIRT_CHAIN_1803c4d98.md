# Devirtualized pseudocode — chain bdll_1803c4d98

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4d98` |
| seed | `0x424062c3942973e5` |
| insns_emulated | `1177` |
| expected_insns | `6243` |
| halt_reason | `cpu_fault=3 (disasm='cvtss2sd xmm0, xmm0' va=0x1803da932)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803da932` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1012 |
| raw mem_writes | 1554 |
| stmts after lifting | 2566 |
| constant-only writes before fold | 1500 |
| constant-only writes after fold  | 1500 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 769 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xfd7251bb70977600
   rcx = 0x1803da921
   rdx = 0x28dae460f684069
   r12 = 0x7fff001fee40
   r13 = 0x1abd077cba78a928
   rsp = 0x7fff001fee38
   rip = 0x1803da932
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = zext<?>(v2984)
    t3 = concat(extract<63:8>(v2985), 0x1)
    t4 = (v3063 ^ v3061)
    t5 = (v3065 * v3061)
    t6 = (v3076 >> 0x1c)
    t7 = zext<?>(v3115)
    t8 = (v3108 >> (zext<64>(extract<7:0>(v3080)) & 0x3f))
    t9 = (v3127 ^ v3125)
   t10 = (v3129 * v3125)
   t11 = (v3140 >> 0x1c)
   t12 = (v3118 ^ v3072)
   t13 = (v3151 * v3061)
   t14 = zext<?>(v3173)
   t15 = (v3166 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
   t16 = (v3176 ^ v3136)
   t17 = (v3183 * v3125)
   t18 = (v3190 ^ v3158)
   t19 = concat(0x0, ((v3216 == 1) ? 0x1 : 0x0))
   t20 = (v3229 ^ v3227)
   t21 = (v3231 * v3227)
   t22 = (v3242 >> 0x1c)
   t23 = zext<?>(v3272)
   t24 = (v3265 >> (zext<64>(extract<7:0>(v3250)) & 0x3f))
   t25 = (v3275 ^ v3238)
   t26 = (v3282 * v3227)
   t27 = (v3289 ^ v3158)
   t28 = (v3316 ^ v3314)
   t29 = (v3318 * v3314)
   t30 = (v3329 >> 0x1c)
   t31 = zext<?>(v3351)
   t32 = (v3344 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t33 = (v3354 ^ v3325)
   t34 = (v3361 * v3314)
   t35 = (v3368 ^ v3158)
   t36 = concat(0x0, ((v3394 == 1) ? 0x1 : 0x0))
   t37 = (v3404 ^ v3400)
   t38 = (v3406 * v3400)
   t39 = (v3434 >> 0x20)
   t40 = (v3458 >> 0x3c)
   t41 = zext<?>(v3469)
   t42 = (v3462 >> (zext<64>(extract<7:0>(v3438)) & 0x3f))
   t43 = (v3472 ^ v3413)
   t44 = (v3479 * v3400)
   t45 = (v3503 ^ v3490)
   t46 = (v3505 * v3490)
   t47 = (v3516 >> 0x20)
   t48 = (v3527 >> 0x3c)
   t49 = zext<?>(v3540)
   t50 = (v3533 >> (zext<64>(extract<7:0>(v3520)) & 0x3f))
   t51 = (v3543 ^ v3512)
   t52 = (v3550 * v3490)
   t53 = (v3486 ^ v3557)
   t54 = (v3570 ^ v3568)
   t55 = (v3583 * v3568)
   t56 = (v3594 >> 0x20)
   t57 = (v3609 ^ v3561)
   t58 = (v3618 >> 0x3c)
   t59 = zext<?>(v3636)
   t60 = (v3629 >> (zext<64>(extract<7:0>(v3602)) & 0x3f))
   t61 = (v3639 ^ v3590)
   t62 = (v3646 * v3568)
   t63 = (v3653 ^ v3557)
   t64 = (v3675 ^ v3657)
   t65 = (v3677 | v3611)
   t66 = concat(extract<63:8>(v3657), ((v3689 == 1) ? 0x1 : 0x0))
   t67 = (v3695 ^ v3693)
   t68 = (v3697 * v3693)
   t69 = (v3708 >> 0x20)
   t70 = (v3719 >> 0x3c)
   t71 = zext<?>(v3730)
   t72 = (v3723 >> (zext<64>(extract<7:0>(v3712)) & 0x3f))
   t73 = (v3733 ^ v3704)
   t74 = (v3740 * v3693)
   t75 = concat(extract<63:8>(v3657), (((v3689 == 1) ? 0x1 : 0x0) & v2902))
   t76 = (v3747 ^ v3557)
   t77 = concat(0x0, ((v3773 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4052)
   t79 = zext<?>(v4055)
   t80 = zext<?>(v4184)
   t81 = concat(extract<63:8>(v4185), (((v3394 == 1) ? 0x1 : 0x0) & ((v3308 == 1) ? 0x1 : 0x0)))
   t82 = zext<?>(v4197)
   t83 = zext<?>(v4200)
   t84 = zext<?>(v4203)
   t85 = (v4041 * v4307)
   t86 = (v4516 ^ v4514)
   t87 = (v4518 * v4514)
   t88 = (v4529 >> 0x1c)
   t89 = zext<?>(v4551)
   t90 = (v4544 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t91 = (v4554 ^ v4525)
   t92 = (v4561 * v4514)
   t93 = (v4568 ^ v3158)
   t94 = concat(extract<63:8>(v4201), (((v3216 == 1) ? 0x1 : 0x0) & ((v3308 == 1) ? 0x1 : 0x0)))
   t95 = zext<?>(v4598)
   t96 = zext<?>(v4685)
   t97 = (v4772 + v4572)
   t98 = (v4774 * v4686)
   t99 = (v4786 - v4782)
  t100 = (v5067 + v4782)
  t101 = (v5081 ^ v5079)
  t102 = (v5083 * v5079)
  t103 = (v5094 >> 0x20)
  t104 = (v5105 >> 0x3c)
  t105 = zext<?>(v5116)
  t106 = (v5109 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
  t107 = (v5119 ^ v5090)
  t108 = (v5126 * v5079)
  t109 = (v5133 ^ v3557)
  t110 = (v5168 - v5071)
  t111 = (v5144 - v5071)
  t112 = (v5217 - v5202)
  t113 = (v5315 + v5225)
  t114 = (v5317 * v4056)
  t115 = (v5408 + v5393)
  t116 = (v5410 + v5071)
  t117 = (v5420 - v5412)
  t118 = (v5720 - v5071)
  t119 = (v5727 - v5202)
  t120 = (v5735 - v5393)
  t121 = (v5743 - v5443)
  t122 = (v5759 + v5751)
  t123 = (v5412 + v3777)
  t124 = (v5769 + v5443)
  t125 = (v5785 + v5777)
  t126 = (v5851 - v5853)
  t127 = (v5872 | v4056)
  t128 = concat(extract<63:8>(v5879), 0x0)
  t129 = (v5951 * v5933)
  t130 = (v5953 + v5853)
  t131 = (v7054 | v7036)
  t132 = (v7090 | v7072)
  t133 = (v7194 - v7196)
  t134 = (v7198 * v7206)
  t135 = (v7208 + v7196)
  t136 = (v7220 - v7222)
  t137 = (v7224 * v7206)
  t138 = (v7232 + v7222)
  t139 = (v7255 - v7257)
  t140 = (v7259 * v7206)
  t141 = (v7267 + v7257)
  t142 = (v7539 * v7063)
  t143 = (v7531 * v7063)
  t144 = extract<127:64>((0xffffffff68cd4cff * zext<?>(v7063)))
  t145 = (v7558 | v7547)
  t146 = (v7556 + v7515)
  t147 = (v7560 + zext<?>(v7569))
  t148 = (v8078 * v4307)
  t149 = (v8085 + v8091)
  t150 = (v8093 - v8085)
  t151 = (v8103 - (v8119 + zext<?>(v8113)))
  t152 = (v8135 + v8101)
  t153 = ((v8131 + v8119) + zext<?>(v8141))
  t154 = (v8179 - v8177)
  t155 = (v8189 + v8181)
  t156 = (v8191 * v8199)
  t157 = (v8205 - v8201)
  t158 = (v8217 + v8201)
  t159 = (v8231 + v8221)
  t160 = -(v8221)
  t161 = (v8257 + v5137)
  t162 = (v8267 - v8177)
  t163 = (v8259 + v8269)
  t164 = (v8277 * v8285)
  t165 = (v8249 - v8287)
  t166 = (v8247 + v8287)
  t167 = (v8307 + v8299)
  t168 = (v8291 + 0x3f171)
  t169 = (v8309 + v8327)
  t170 = (v8350 * v8199)
  t171 = (v8356 * v8199)
  t172 = (v8362 + v8358)
  t173 = (v8358 - v8372)
  t174 = (v8384 + v8376)
  t175 = (v8376 - v8394)
  t176 = (v8406 + v8398)
  t177 = (v8408 * v8285)
  t178 = (v8398 - v8416)
  t179 = (v8428 + v8420)
  t180 = (v8420 - v8438)
  t181 = (v8450 + v8442)
  t182 = (v8352 + v8177)
  t183 = (v8464 + v8372)
  t184 = (v8472 + v8394)
  t185 = (v8480 + v8416)
  t186 = (v8488 + v8438)
  t187 = (v8512 + v8504)
  t188 = (v8514 + v5819)
  t189 = zext<?>(v8544)
  t190 = extract<63:56>(v2059)
  t191 = extract<55:48>(v2059)
  t192 = extract<47:40>(v2059)
  t193 = extract<39:32>(v2059)
  t194 = extract<31:24>(v2059)
  t195 = extract<23:16>(v2059)
  t196 = extract<15:8>(v2059)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2051)
  t240 = extract<55:48>(v2051)
  t241 = extract<47:40>(v2051)
  t242 = extract<39:32>(v2051)
  t243 = extract<31:24>(v2051)
  t244 = extract<23:16>(v2051)
  t245 = extract<15:8>(v2051)
  t246 = extract<63:56>(v2247)
  t247 = extract<55:48>(v2247)
  t248 = extract<47:40>(v2247)
  t249 = extract<39:32>(v2247)
  t250 = extract<31:24>(v2247)
  t251 = extract<23:16>(v2247)
  t252 = extract<15:8>(v2247)
  t253 = extract<63:56>(v2058)
  t254 = extract<55:48>(v2058)
  t255 = extract<47:40>(v2058)
  t256 = extract<39:32>(v2058)
  t257 = extract<31:24>(v2058)
  t258 = extract<23:16>(v2058)
  t259 = extract<15:8>(v2058)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<31:0>(v2915)
  t275 = extract<31:0>(v3080)
  t276 = extract<31:0>(v3144)
  t277 = (v3194 - v3201)
  t278 = extract<31:0>(v3218)
  t279 = extract<31:0>(v3250)
  t280 = (v3293 - v3300)
  t281 = extract<31:0>(v3333)
  t282 = (v3372 - v3379)
  t283 = extract<31:0>(v3438)
  t284 = extract<31:0>(v3520)
  t285 = extract<63:56>(v3402)
  t286 = extract<55:48>(v3402)
  t287 = extract<47:40>(v3402)
  t288 = extract<39:32>(v3402)
  t289 = extract<31:24>(v3402)
  t290 = extract<23:16>(v3402)
  t291 = extract<15:8>(v3402)
  t292 = extract<31:0>(v3602)
  t293 = extract<63:56>(v3557)
  t294 = extract<55:48>(v3557)
  t295 = extract<47:40>(v3557)
  t296 = extract<39:32>(v3557)
  t297 = extract<31:24>(v3557)
  t298 = extract<23:16>(v3557)
  t299 = extract<15:8>(v3557)
  t300 = extract<31:0>(v3712)
  t301 = (v3758 - v3765)
  t302 = extract<63:56>(v3790)
  t303 = extract<55:48>(v3790)
  t304 = extract<47:40>(v3790)
  t305 = extract<39:32>(v3790)
  t306 = extract<31:24>(v3790)
  t307 = extract<23:16>(v3790)
  t308 = extract<15:8>(v3790)
  t309 = extract<63:56>(v3855)
  t310 = extract<55:48>(v3855)
  t311 = extract<47:40>(v3855)
  t312 = extract<39:32>(v3855)
  t313 = extract<31:24>(v3855)
  t314 = extract<23:16>(v3855)
  t315 = extract<15:8>(v3855)
  t316 = extract<63:56>(v3868)
  t317 = extract<55:48>(v3868)
  t318 = extract<47:40>(v3868)
  t319 = extract<39:32>(v3868)
  t320 = extract<31:24>(v3868)
  t321 = extract<23:16>(v3868)
  t322 = extract<15:8>(v3868)
  t323 = extract<63:56>(v3881)
  t324 = extract<55:48>(v3881)
  t325 = extract<47:40>(v3881)
  t326 = extract<39:32>(v3881)
  t327 = extract<31:24>(v3881)
  t328 = extract<23:16>(v3881)
  t329 = extract<15:8>(v3881)
  t330 = extract<63:56>(v3894)
  t331 = extract<55:48>(v3894)
  t332 = extract<47:40>(v3894)
  t333 = extract<39:32>(v3894)
  t334 = extract<31:24>(v3894)
  t335 = extract<23:16>(v3894)
  t336 = extract<15:8>(v3894)
  t337 = extract<63:56>(v3907)
  t338 = extract<55:48>(v3907)
  t339 = extract<47:40>(v3907)
  t340 = extract<39:32>(v3907)
  t341 = extract<31:24>(v3907)
  t342 = extract<23:16>(v3907)
  t343 = extract<15:8>(v3907)
  t344 = extract<63:56>(v3946)
  t345 = extract<55:48>(v3946)
  t346 = extract<47:40>(v3946)
  t347 = extract<39:32>(v3946)
  t348 = extract<31:24>(v3946)
  t349 = extract<23:16>(v3946)
  t350 = extract<15:8>(v3946)
  t351 = (((v3689 == 1) ? 0x1 : 0x0) & v2902)
  t352 = zext<?>(v4051)
  t353 = (extract<31:0>(v4049) & v4052)
  t354 = extract<63:56>(v4056)
  t355 = extract<55:48>(v4056)
  t356 = extract<47:40>(v4056)
  t357 = extract<39:32>(v4056)
  t358 = extract<31:24>(v4055)
  t359 = extract<23:16>(v4055)
  t360 = extract<15:8>(v4055)
  t361 = extract<31:0>(v3398)
  t362 = (((v3394 == 1) ? 0x1 : 0x0) & ((v3308 == 1) ? 0x1 : 0x0))
  t363 = zext<?>(v4196)
  t364 = (v4197 & v4200)
  t365 = extract<63:56>(v4307)
  t366 = extract<55:48>(v4307)
  t367 = extract<47:40>(v4307)
  t368 = extract<39:32>(v4307)
  t369 = extract<63:56>(v4325)
  t370 = extract<55:48>(v4325)
  t371 = extract<47:40>(v4325)
  t372 = extract<39:32>(v4325)
  t373 = extract<31:24>(v4325)
  t374 = extract<23:16>(v4325)
  t375 = extract<15:8>(v4325)
  t376 = extract<31:0>(v4533)
  t377 = extract<63:56>(v4572)
  t378 = extract<55:48>(v4572)
  t379 = extract<47:40>(v4572)
  t380 = extract<39:32>(v4572)
  t381 = extract<31:24>(v4572)
  t382 = extract<23:16>(v4572)
  t383 = extract<15:8>(v4572)
  t384 = (((v3216 == 1) ? 0x1 : 0x0) & ((v3308 == 1) ? 0x1 : 0x0))
  t385 = zext<?>(v4597)
  t386 = (extract<31:0>(v4683) & v4598)
  t387 = extract<63:56>(v4686)
  t388 = extract<55:48>(v4686)
  t389 = extract<47:40>(v4686)
  t390 = extract<39:32>(v4686)
  t391 = extract<31:24>(v4685)
  t392 = extract<23:16>(v4685)
  t393 = extract<15:8>(v4685)
  t394 = extract<31:0>(v5098)
  t395 = extract<63:56>(v5137)
  t396 = extract<55:48>(v5137)
  t397 = extract<47:40>(v5137)
  t398 = extract<39:32>(v5137)
  t399 = extract<31:24>(v5137)
  t400 = extract<23:16>(v5137)
  t401 = extract<15:8>(v5137)
  t402 = extract<63:56>(v5071)
  t403 = extract<55:48>(v5071)
  t404 = extract<47:40>(v5071)
  t405 = extract<39:32>(v5071)
  t406 = extract<31:24>(v5071)
  t407 = extract<23:16>(v5071)
  t408 = extract<15:8>(v5071)
  t409 = extract<63:56>(v5202)
  t410 = extract<55:48>(v5202)
  t411 = extract<47:40>(v5202)
  t412 = extract<39:32>(v5202)
  t413 = extract<31:24>(v5202)
  t414 = extract<23:16>(v5202)
  t415 = extract<15:8>(v5202)
  t416 = extract<63:56>(v5819)
  t417 = extract<55:48>(v5819)
  t418 = extract<47:40>(v5819)
  t419 = extract<39:32>(v5819)
  t420 = extract<31:24>(v5819)
  t421 = extract<23:16>(v5819)
  t422 = extract<15:8>(v5819)
  t423 = extract<63:56>(v5933)
  t424 = extract<55:48>(v5933)
  t425 = extract<47:40>(v5933)
  t426 = extract<39:32>(v5933)
  t427 = extract<31:24>(v5933)
  t428 = extract<23:16>(v5933)
  t429 = extract<15:8>(v5933)
  t430 = extract<63:56>(v5957)
  t431 = extract<55:48>(v5957)
  t432 = extract<47:40>(v5957)
  t433 = extract<39:32>(v5957)
  t434 = extract<31:24>(v5957)
  t435 = extract<23:16>(v5957)
  t436 = extract<15:8>(v5957)
  t437 = extract<63:56>(v6921)
  t438 = extract<55:48>(v6921)
  t439 = extract<47:40>(v6921)
  t440 = extract<39:32>(v6921)
  t441 = extract<31:24>(v6921)
  t442 = extract<23:16>(v6921)
  t443 = extract<15:8>(v6921)
  t444 = extract<63:56>(v6934)
  t445 = extract<55:48>(v6934)
  t446 = extract<47:40>(v6934)
  t447 = extract<39:32>(v6934)
  t448 = extract<31:24>(v6934)
  t449 = extract<23:16>(v6934)
  t450 = extract<15:8>(v6934)
  t451 = extract<63:56>(v7092)
  t452 = extract<55:48>(v7092)
  t453 = extract<47:40>(v7092)
  t454 = extract<39:32>(v7092)
  t455 = extract<31:24>(v7092)
  t456 = extract<23:16>(v7092)
  t457 = extract<15:8>(v7092)
  t458 = extract<63:56>(v7236)
  t459 = extract<55:48>(v7236)
  t460 = extract<47:40>(v7236)
  t461 = extract<39:32>(v7236)
  t462 = extract<31:24>(v7236)
  t463 = extract<23:16>(v7236)
  t464 = extract<15:8>(v7236)
  t465 = extract<63:56>(v7271)
  t466 = extract<55:48>(v7271)
  t467 = extract<47:40>(v7271)
  t468 = extract<39:32>(v7271)
  t469 = extract<31:24>(v7271)
  t470 = extract<23:16>(v7271)
  t471 = extract<15:8>(v7271)
  t472 = extract<63:56>(v7212)
  t473 = extract<55:48>(v7212)
  t474 = extract<47:40>(v7212)
  t475 = extract<39:32>(v7212)
  t476 = extract<31:24>(v7212)
  t477 = extract<23:16>(v7212)
  t478 = extract<15:8>(v7212)
  t479 = extract<63:56>(v7583)
  t480 = extract<55:48>(v7583)
  t481 = extract<47:40>(v7583)
  t482 = extract<39:32>(v7583)
  t483 = extract<31:24>(v7583)
  t484 = extract<23:16>(v7583)
  t485 = extract<15:8>(v7583)
  t486 = extract<63:56>(v7692)
  t487 = extract<55:48>(v7692)
  t488 = extract<47:40>(v7692)
  t489 = extract<39:32>(v7692)
  t490 = extract<31:24>(v7692)
  t491 = extract<23:16>(v7692)
  t492 = extract<15:8>(v7692)
  t493 = extract<63:56>(v7567)
  t494 = extract<55:48>(v7567)
  t495 = extract<47:40>(v7567)
  t496 = extract<39:32>(v7567)
  t497 = extract<31:24>(v7567)
  t498 = extract<23:16>(v7567)
  t499 = extract<15:8>(v7567)
  t500 = extract<63:56>(v7575)
  t501 = extract<55:48>(v7575)
  t502 = extract<47:40>(v7575)
  t503 = extract<39:32>(v7575)
  t504 = extract<31:24>(v7575)
  t505 = extract<23:16>(v7575)
  t506 = extract<15:8>(v7575)
  t507 = extract<63:56>(v8139)
  t508 = extract<55:48>(v8139)
  t509 = extract<47:40>(v8139)
  t510 = extract<39:32>(v8139)
  t511 = extract<31:24>(v8139)
  t512 = extract<23:16>(v8139)
  t513 = extract<15:8>(v8139)
  t514 = extract<63:56>(v8147)
  t515 = extract<55:48>(v8147)
  t516 = extract<47:40>(v8147)
  t517 = extract<39:32>(v8147)
  t518 = extract<31:24>(v8147)
  t519 = extract<23:16>(v8147)
  t520 = extract<15:8>(v8147)
  t521 = extract<63:56>(v8331)
  t522 = extract<55:48>(v8331)
  t523 = extract<47:40>(v8331)
  t524 = extract<39:32>(v8331)
  t525 = extract<31:24>(v8331)
  t526 = extract<23:16>(v8331)
  t527 = extract<15:8>(v8331)
  t528 = concat(v8167, v8168, v8169, v8170, v8171, v8172, v8173, v8174, v8156, v8157, v8158, v8159, v8160, v8161, v8162, v8163)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801dd48b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18004a48a: mov rbp, rsp
    rbp = v2791;

    // 0x18004a494: mov rcx, qword ptr [r12 + 0x10]
    rcx = v2109;

    // 0x18004a49d: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18004a4a9: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18004a4b1: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2752;

    // 0x18004a4e6: mov r9, rsi
    r9 = v2890;

    // 0x18004a4fa: setb bl
    rbx = t1;

    // 0x18004a53c: mov ecx, ebx
    rcx = t2;

    // 0x18004a53e: or cl, r9b
    rcx = t3;

    // 0x18004a54e: sub rsi, rdx
    rsi = v2998;

    // 0x18004a55e: imul rdi, rcx
    rdi = v3016;

    // 0x18004a562: add rdx, rax
    rdx = v2946;

    // 0x18004a57d: mov rdi, r8
    rdi = v2839;

    // 0x18004a580: xor rdi, rsi
    rdi = t4;

    // 0x18004a583: imul rdi, rsi
    rdi = t5;

    // 0x18004a587: mov rax, rdi
    rax = v3072;

    // 0x18004a58d: shr rax, cl
    rax = t6;

    // 0x18004a599: mov r14, rdi
    r14 = v3072;

    // 0x18004a59e: shr r14, cl
    r14 = v3104;

    // 0x18004a5a1: mov ecx, eax
    rcx = t7;

    // 0x18004a5a3: shr r14, cl
    r14 = t8;

    // 0x18004a5b0: mov r11, r8
    r11 = v2839;

    // 0x18004a5b3: xor r11, r9
    r11 = t9;

    // 0x18004a5b6: imul r11, r9
    r11 = t10;

    // 0x18004a5ba: mov rax, r11
    rax = v3136;

    // 0x18004a5c0: shr rax, cl
    rax = t11;

    // 0x18004a5c3: xor r14, rdi
    r14 = t12;

    // 0x18004a5c6: imul r14, rsi
    r14 = t13;

    // 0x18004a5ca: mov rsi, r11
    rsi = v3136;

    // 0x18004a5cf: shr rsi, cl
    rsi = v3162;

    // 0x18004a5d2: mov ecx, eax
    rcx = t14;

    // 0x18004a5d4: shr rsi, cl
    rsi = t15;

    // 0x18004a5d7: xor rsi, r11
    rsi = t16;

    // 0x18004a5da: imul rsi, r9
    rsi = t17;

    // 0x18004a5de: xor rsi, r14
    rsi = t18;

    // 0x18004a5f0: sete cl
    rcx = t19;

    // 0x18004a603: mov r9, r8
    r9 = v2839;

    // 0x18004a606: xor r9, rsi
    r9 = t20;

    // 0x18004a609: imul r9, rsi
    r9 = t21;

    // 0x18004a60d: mov rax, r9
    rax = v3238;

    // 0x18004a61a: shr rax, cl
    rax = t22;

    // 0x18004a61d: mov r11, r9
    r11 = v3238;

    // 0x18004a625: shr r11, cl
    r11 = v3257;

    // 0x18004a628: mov ecx, eax
    rcx = t23;

    // 0x18004a62a: shr r11, cl
    r11 = t24;

    // 0x18004a62d: xor r11, r9
    r11 = t25;

    // 0x18004a630: imul r11, rsi
    r11 = t26;

    // 0x18004a634: xor r11, r14
    r11 = t27;

    // 0x18004a652: mov r9, r8
    r9 = v2839;

    // 0x18004a655: xor r9, rsi
    r9 = t28;

    // 0x18004a658: imul r9, rsi
    r9 = t29;

    // 0x18004a65c: mov rax, r9
    rax = v3325;

    // 0x18004a662: shr rax, cl
    rax = t30;

    // 0x18004a665: mov r11, r9
    r11 = v3325;

    // 0x18004a66a: shr r11, cl
    r11 = v3340;

    // 0x18004a66d: mov ecx, eax
    rcx = t31;

    // 0x18004a66f: shr r11, cl
    r11 = t32;

    // 0x18004a672: xor r11, r9
    r11 = t33;

    // 0x18004a675: imul r11, rsi
    r11 = t34;

    // 0x18004a679: xor r11, r14
    r11 = t35;

    // 0x18004a68b: sete cl
    rcx = t36;

    // 0x18004a68e: mov r15, rcx
    r15 = v3396;

    // 0x18004a69b: mov rdi, r8
    rdi = v2839;

    // 0x18004a69e: mov rbx, r8
    rbx = v2839;

    // 0x18004a6a1: xor rbx, rsi
    rbx = t37;

    // 0x18004a6a4: imul rbx, rsi
    rbx = t38;

    // 0x18004a6b1: mov rax, rbx
    rax = v3413;

    // 0x18004a6b7: shr rax, cl
    rax = t39;

    // 0x18004a6c2: mov r9, rbx
    r9 = v3413;

    // 0x18004a6c8: shr r9, cl
    r9 = t40;

    // 0x18004a6cb: mov ecx, eax
    rcx = t41;

    // 0x18004a6cd: shr r9, cl
    r9 = t42;

    // 0x18004a6d0: xor r9, rbx
    r9 = t43;

    // 0x18004a6d3: imul r9, rsi
    r9 = t44;

    // 0x18004a6e8: mov r12, rdi
    r12 = v3402;

    // 0x18004a6eb: xor r12, rbx
    r12 = t45;

    // 0x18004a6ee: imul r12, rbx
    r12 = t46;

    // 0x18004a6f2: mov rax, r12
    rax = v3512;

    // 0x18004a6f8: shr rax, cl
    rax = t47;

    // 0x18004a6fb: mov r11, r12
    r11 = v3512;

    // 0x18004a703: shr r11, cl
    r11 = t48;

    // 0x18004a706: mov ecx, eax
    rcx = t49;

    // 0x18004a708: shr r11, cl
    r11 = t50;

    // 0x18004a70b: xor r11, r12
    r11 = t51;

    // 0x18004a70e: imul r11, rbx
    r11 = t52;

    // 0x18004a712: xor r9, r11
    r9 = t53;

    // 0x18004a71f: mov r12, rdi
    r12 = v3402;

    // 0x18004a726: xor r12, rbx
    r12 = t54;

    // 0x18004a729: imul r12, rbx
    r12 = t55;

    // 0x18004a72d: mov rax, r12
    rax = v3590;

    // 0x18004a737: shr rax, cl
    rax = t56;

    // 0x18004a744: xor r13, r9
    r13 = t57;

    // 0x18004a747: mov r9, r12
    r9 = v3590;

    // 0x18004a74f: shr r9, cl
    r9 = t58;

    // 0x18004a752: mov ecx, eax
    rcx = t59;

    // 0x18004a754: shr r9, cl
    r9 = t60;

    // 0x18004a757: xor r9, r12
    r9 = t61;

    // 0x18004a75a: imul r9, rbx
    r9 = t62;

    // 0x18004a75e: xor r9, r11
    r9 = t63;

    // 0x18004a772: xor rax, r9
    rax = t64;

    // 0x18004a775: or rax, r13
    rax = t65;

    // 0x18004a778: sete r9b
    r9 = t66;

    // 0x18004a786: mov r12, rdi
    r12 = v3402;

    // 0x18004a789: xor r12, rbx
    r12 = t67;

    // 0x18004a78c: imul r12, rbx
    r12 = t68;

    // 0x18004a790: mov rax, r12
    rax = v3704;

    // 0x18004a796: shr rax, cl
    rax = t69;

    // 0x18004a799: mov r13, r12
    r13 = v3704;

    // 0x18004a79e: shr r13, cl
    r13 = t70;

    // 0x18004a7a1: mov ecx, eax
    rcx = t71;

    // 0x18004a7a3: shr r13, cl
    r13 = t72;

    // 0x18004a7a6: xor r13, r12
    r13 = t73;

    // 0x18004a7a9: imul r13, rbx
    r13 = t74;

    // 0x18004a7ad: and r9b, byte ptr [rbp - 0x50]
    r9 = t75;

    // 0x18004a7b1: xor r13, r11
    r13 = t76;

    // 0x18004a7c1: mov rax, qword ptr [rbp - 0x128]
    rax = v2673;

    // 0x18004a7c8: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x18004a7d2: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x18004a809: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x18004a814: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x18004a822: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x18004a830: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x18004a83e: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x18004a867: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x18004a89f: mov rcx, qword ptr [rax + 0x170]
    rcx = v2411;

    // 0x18004a8ef: sete cl
    rcx = t77;

    // 0x18004a8f2: movzx eax, r9b
    rax = t78;

    // 0x18004a8f6: and ecx, eax
    rcx = t79;

    // 0x18004a8f8: mov r9, rcx
    r9 = v4056;

    // 0x18004a90d: mov r8, qword ptr [rbp - 0x110]
    r8 = v2860;

    // 0x18004a921: mov rcx, r13
    rcx = v3985;

    // 0x18004a924: mov rax, r13
    rax = v3985;

    // 0x18004a92a: mov r13, rax
    r13 = v4116;

    // 0x18004a937: mov rax, rcx
    rax = v4112;

    // 0x18004a94c: add rdx, rax
    rdx = v4138;

    // 0x18004a95a: add r10, rdx
    r10 = v4153;

    // 0x18004a95d: mov eax, r15d
    rax = t80;

    // 0x18004a960: mov r11, r15
    r11 = v3398;

    // 0x18004a963: and al, byte ptr [rbp - 0x38]
    rax = t81;

    // 0x18004a966: movzx eax, al
    rax = t82;

    // 0x18004a969: mov r15d, dword ptr [rbp - 0xc0]
    r15 = t83;

    // 0x18004a970: and eax, r15d
    rax = t84;

    // 0x18004a976: mov rdi, rax
    rdi = v4204;

    // 0x18004a98e: mov rcx, rax
    rcx = v4220;

    // 0x18004a9a9: add rdx, rcx
    rdx = v4239;

    // 0x18004a9bb: add rsi, rdx
    rsi = v4261;

    // 0x18004a9c5: or r8d, r9d
    r8 = t79;

    // 0x18004a9cf: imul rbx, r8
    rbx = t85;

    // 0x18004a9da: add r13, rax
    r13 = v4245;

    // 0x18004a9e5: mov rcx, r13
    rcx = v4340;

    // 0x18004a9e8: add rcx, rax
    rcx = v4356;

    // 0x18004aa08: add r13, rax
    r13 = v4356;

    // 0x18004aa26: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2841;

    // 0x18004aa69: mov r9, qword ptr [rbp - 0x10]
    r9 = v3402;

    // 0x18004aa6d: xor r9, rdx
    r9 = t86;

    // 0x18004aa70: imul r9, rdx
    r9 = t87;

    // 0x18004aa74: mov rax, r9
    rax = v4525;

    // 0x18004aa7d: shr rax, cl
    rax = t88;

    // 0x18004aa80: mov rbx, r9
    rbx = v4525;

    // 0x18004aa86: shr rbx, cl
    rbx = v4540;

    // 0x18004aa89: mov ecx, eax
    rcx = t89;

    // 0x18004aa8b: shr rbx, cl
    rbx = t90;

    // 0x18004aa8e: xor rbx, r9
    rbx = t91;

    // 0x18004aa91: imul rbx, rdx
    rbx = t92;

    // 0x18004aa95: xor rbx, r14
    rbx = t93;

    // 0x18004aa9f: and r15b, byte ptr [rbp - 0x38]
    r15 = t94;

    // 0x18004aaa3: movzx r9d, r15b
    r9 = t95;

    // 0x18004aab1: mov r13, qword ptr [rbp - 0x28]
    r13 = v3989;

    // 0x18004aab5: mov r10, r13
    r10 = v4603;

    // 0x18004aab8: xor r10, rdi
    r10 = v4601;

    // 0x18004aac5: mov r14, r10
    r14 = v4614;

    // 0x18004aad5: mov r12, r10
    r12 = v4614;

    // 0x18004aae3: mov rsi, r11
    rsi = v4187;

    // 0x18004aae6: and esi, r9d
    rsi = t96;

    // 0x18004aafd: mov r15, r13
    r15 = v4603;

    // 0x18004ab00: xor r15, r9
    r15 = v4711;

    // 0x18004ab07: mov r14, r15
    r14 = v4722;

    // 0x18004ab0f: mov r10, r15
    r10 = v4722;

    // 0x18004ab32: add r9, rbx
    r9 = t97;

    // 0x18004ab35: imul r9, rsi
    r9 = t98;

    // 0x18004ab43: sub r8, r9
    r8 = t99;

    // 0x18004ab46: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2813;

    // 0x18004ab7c: mov r14, r13
    r14 = v4603;

    // 0x18004ab7f: mov rsi, r13
    rsi = v4603;

    // 0x18004ab82: xor r14, r12
    r14 = v4842;

    // 0x18004ab89: mov rdi, r14
    rdi = v4855;

    // 0x18004ab91: mov r13, r14
    r13 = v4855;

    // 0x18004ab9e: xor r13, r14
    r13 = v4855;

    // 0x18004abce: xor rsi, rdi
    rsi = v4934;

    // 0x18004abd5: mov r14, rsi
    r14 = v4943;

    // 0x18004abdd: mov rax, rsi
    rax = v4943;

    // 0x18004ac29: imul r8, rcx
    r8 = v4788;

    // 0x18004ac2d: add r8, r9
    r8 = t100;

    // 0x18004ac3a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3402;

    // 0x18004ac3e: xor rdi, rdx
    rdi = t101;

    // 0x18004ac41: imul rdi, rdx
    rdi = t102;

    // 0x18004ac45: mov rax, rdi
    rax = v5090;

    // 0x18004ac4b: shr rax, cl
    rax = t103;

    // 0x18004ac4e: mov rsi, rdi
    rsi = v5090;

    // 0x18004ac54: shr rsi, cl
    rsi = t104;

    // 0x18004ac57: mov ecx, eax
    rcx = t105;

    // 0x18004ac59: shr rsi, cl
    rsi = t106;

    // 0x18004ac5c: xor rsi, rdi
    rsi = t107;

    // 0x18004ac5f: imul rsi, rdx
    rsi = t108;

    // 0x18004ac63: xor rsi, qword ptr [rbp - 0xb8]
    rsi = t109;

    // 0x18004ac6a: mov r15, rsi
    r15 = v5137;

    // 0x18004ac74: mov rax, qword ptr [rbp - 0x50]
    rax = v2890;

    // 0x18004ac78: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2841;

    // 0x18004ac8d: sub rcx, r8
    rcx = t110;

    // 0x18004ac97: imul rcx, rax
    rcx = v5181;

    // 0x18004ac9f: sub r15, r8
    r15 = t111;

    // 0x18004aca2: sub r15, rcx
    r15 = t112;

    // 0x18004acaf: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3989;

    // 0x18004acb3: mov r12, rbx
    r12 = v5235;

    // 0x18004acb6: xor r12, r9
    r12 = v5233;

    // 0x18004acc3: mov r11, r12
    r11 = v5246;

    // 0x18004acd3: mov r8, r12
    r8 = v5246;

    // 0x18004aceb: add r10, r15
    r10 = t113;

    // 0x18004acf8: mov r13, rbx
    r13 = v5235;

    // 0x18004acfb: xor r13, rdi
    r13 = v5325;

    // 0x18004ad02: mov r11, r13
    r11 = v5336;

    // 0x18004ad0a: mov r15, r13
    r15 = v5336;

    // 0x18004ad26: imul r10, qword ptr [rbp - 0x78]
    r10 = t114;

    // 0x18004ad2d: mov r9, qword ptr [rbp - 0x48]
    r9 = v4475;

    // 0x18004ad34: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5202;

    // 0x18004ad38: lea r13, [rsi + r10]
    r13 = t115;

    // 0x18004ad3c: add r13, qword ptr [rbp - 0x20]
    r13 = t116;

    // 0x18004ad4a: sub r14, r13
    r14 = t117;

    // 0x18004ad54: imul r14, rcx
    r14 = v5422;

    // 0x18004ad7c: mov r15, rbx
    r15 = v5235;

    // 0x18004ad7f: xor r15, rdi
    r15 = v5484;

    // 0x18004ad86: mov r11, r15
    r11 = v5495;

    // 0x18004ad8e: mov r12, r15
    r12 = v5495;

    // 0x18004adc1: xor rbx, rdi
    rbx = v5560;

    // 0x18004adc8: mov r11, rbx
    r11 = v5569;

    // 0x18004add0: mov r15, rbx
    r15 = v5569;

    // 0x18004ade5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5471;

    // 0x18004ae14: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3989;

    // 0x18004ae18: xor rcx, r15
    rcx = v5661;

    // 0x18004ae1f: mov r11, rcx
    r11 = v5672;

    // 0x18004ae22: mov rsi, rcx
    rsi = v5672;

    // 0x18004ae2a: mov rax, rsi
    rax = v5678;

    // 0x18004ae42: sub rax, qword ptr [rbp - 0x20]
    rax = t118;

    // 0x18004ae46: sub rax, qword ptr [rbp - 0x18]
    rax = t119;

    // 0x18004ae4a: sub rax, r10
    rax = t120;

    // 0x18004ae4d: sub rax, r14
    rax = t121;

    // 0x18004ae5a: add rcx, rax
    rcx = t122;

    // 0x18004ae5d: add r13, qword ptr [rbp - 0x148]
    r13 = t123;

    // 0x18004ae64: add r13, r14
    r13 = t124;

    // 0x18004ae71: add rax, r13
    rax = t125;

    // 0x18004ae85: add rax, rcx
    rax = v5787;

    // 0x18004ae8c: mov r10, qword ptr [rbp - 0x90]
    r10 = v5007;

    // 0x18004ae9a: mov rax, qword ptr [rbp - 0x40]
    rax = v2813;

    // 0x18004aea0: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3790;

    // 0x18004aea7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3881;

    // 0x18004aeae: sub rsi, r8
    rsi = t126;

    // 0x18004aeb1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5430;

    // 0x18004aeb9: or rcx, rdx
    rcx = v5865;

    // 0x18004aebc: or rcx, qword ptr [rbp - 0x78]
    rcx = t127;

    // 0x18004aec0: mov r9, rcx
    r9 = v5879;

    // 0x18004aecf: sete cl
    rcx = t128;

    // 0x18004aed2: or cl, dl
    rcx = t128;

    // 0x18004aed4: and cl, al
    rcx = t128;

    // 0x18004aee0: or r9, rax
    r9 = v5886;

    // 0x18004aeea: mov rax, rsi
    rax = v5855;

    // 0x18004aeed: imul rax, r9
    rax = t129;

    // 0x18004aef1: add rax, r8
    rax = t130;

    // 0x18004aefb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4015;

    // 0x18004af02: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3816;

    // 0x18004af09: sub rdx, rcx
    rdx = v5978;

    // 0x18004af0c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3803;

    // 0x18004af13: mov r8, qword ptr [rbp - 0x118]
    r8 = v4002;

    // 0x18004af1a: sbb rsi, r8
    rsi = v5988;

    // 0x18004af28: mov r9, qword ptr [rbp - 0x10]
    r9 = v5471;

    // 0x18004af42: or rdi, r9
    rdi = v6018;

    // 0x18004af4c: mov rax, rsi
    rax = v5992;

    // 0x18004af57: add rdx, rcx
    rdx = v5976;

    // 0x18004af61: mov rsi, r8
    rsi = v5990;

    // 0x18004af6e: mov rax, rcx
    rax = v5976;

    // 0x18004af71: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3972;

    // 0x18004af78: add rax, rdi
    rax = v6124;

    // 0x18004af7b: mov rdx, rax
    rdx = v6126;

    // 0x18004af7e: mov r13, r8
    r13 = v5990;

    // 0x18004af81: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3959;

    // 0x18004af95: mov r10, qword ptr [rbp - 0x130]
    r10 = v3829;

    // 0x18004af9f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3842;

    // 0x18004afb5: or r10, r9
    r10 = v6168;

    // 0x18004afb8: mov r9, r8
    r9 = v6161;

    // 0x18004afbb: or r9, rcx
    r9 = v6138;

    // 0x18004afbe: mov rbx, r10
    rbx = v6181;

    // 0x18004afc1: or rbx, rdi
    rbx = v6197;

    // 0x18004afc4: mov rax, rdi
    rax = v6124;

    // 0x18004afce: mov rdx, r10
    rdx = v6181;

    // 0x18004afd7: mov r11, r8
    r11 = v6161;

    // 0x18004afde: mov r15, r11
    r15 = v6241;

    // 0x18004afe1: or r15, rsi
    r15 = v6248;

    // 0x18004afe4: mov r14, rsi
    r14 = v6101;

    // 0x18004afe7: mov r12, rdx
    r12 = v6229;

    // 0x18004aff1: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4015;

    // 0x18004aff8: or r12, rdi
    r12 = v6259;

    // 0x18004affb: mov rsi, r10
    rsi = v6181;

    // 0x18004affe: add rsi, rax
    rsi = v6281;

    // 0x18004b008: mov rax, r8
    rax = v6161;

    // 0x18004b01e: sbb rax, r9
    rax = v6304;

    // 0x18004b025: add rdx, rdi
    rdx = v6229;

    // 0x18004b028: mov rcx, rdx
    rcx = v6370;

    // 0x18004b032: mov r9, r11
    r9 = v6241;

    // 0x18004b035: adc r9, r14
    r9 = v6391;

    // 0x18004b038: mov rdi, r14
    rdi = v6257;

    // 0x18004b044: mov r14, rcx
    r14 = v6412;

    // 0x18004b086: sub r12, r14
    r12 = v6484;

    // 0x18004b08d: sbb r15, r9
    r15 = v6503;

    // 0x18004b090: mov rax, qword ptr [rbp - 0xf0]
    rax = v3959;

    // 0x18004b09b: mov rsi, rdi
    rsi = v6401;

    // 0x18004b0a2: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3842;

    // 0x18004b0ad: mov r14, rax
    r14 = v6560;

    // 0x18004b0b0: or r14, r9
    r14 = v6578;

    // 0x18004b0b3: mov rbx, qword ptr [rbp - 0x150]
    rbx = v6283;

    // 0x18004b0bd: mov r12, qword ptr [rbp - 0x80]
    r12 = v6314;

    // 0x18004b0c1: mov r10, r12
    r10 = v6604;

    // 0x18004b0c4: sbb r10, r8
    r10 = v6606;

    // 0x18004b0d1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6229;

    // 0x18004b0d8: mov rdi, rcx
    rdi = v6634;

    // 0x18004b0e6: mov r8, qword ptr [rbp - 0x158]
    r8 = v6370;

    // 0x18004b0f0: mov rdi, rdx
    rdi = v6405;

    // 0x18004b0fd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6351;

    // 0x18004b10c: sbb r12, rcx
    r12 = v6604;

    // 0x18004b117: add rdi, r13
    rdi = v6647;

    // 0x18004b11a: mov rcx, rsi
    rcx = v6569;

    // 0x18004b123: or rdi, rsi
    rdi = v6733;

    // 0x18004b126: mov r11, qword ptr [rbp - 0x160]
    r11 = v6412;

    // 0x18004b130: mov r12, qword ptr [rbp - 0x168]
    r12 = v6443;

    // 0x18004b137: sbb rdx, r12
    rdx = v6405;

    // 0x18004b13d: add r9, rax
    r9 = v6560;

    // 0x18004b140: sub r9, r14
    r9 = v6770;

    // 0x18004b143: sub rax, r14
    rax = v6560;

    // 0x18004b146: add rax, rsi
    rax = v6569;

    // 0x18004b14d: add r9, rdx
    r9 = v6802;

    // 0x18004b150: add rax, rdx
    rax = v6802;

    // 0x18004b153: sub rax, r10
    rax = v6812;

    // 0x18004b160: add rcx, rdx
    rcx = v6725;

    // 0x18004b163: add rax, rdx
    rax = v6828;

    // 0x18004b16a: sub r9, rdx
    r9 = v6804;

    // 0x18004b16d: sub rax, rdx
    rax = v6846;

    // 0x18004b176: sub rcx, rdx
    rcx = v6872;

    // 0x18004b17c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6484;

    // 0x18004b186: mov r10, qword ptr [rbp - 0x90]
    r10 = v6513;

    // 0x18004b18d: mov r8, r10
    r8 = v6907;

    // 0x18004b190: sbb r8, r12
    r8 = v6909;

    // 0x18004b193: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x18004b19a: mov r8, qword ptr [rbp - 0x20]
    r8 = v5819;

    // 0x18004b1a2: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5957;

    // 0x18004b1ae: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6082;

    // 0x18004b1ba: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6103;

    // 0x18004b1c6: adc rax, 0
    rax = v6864;

    // 0x18004b1cd: sub rax, rdx
    rax = v6981;

    // 0x18004b1d4: mov r8, qword ptr [rbp - 0x30]
    r8 = v6531;

    // 0x18004b1db: sbb r10, r15
    r10 = v6907;

    // 0x18004b1de: sbb rax, rcx
    rax = v6989;

    // 0x18004b1e5: mov rax, qword ptr [rbp - 0x48]
    rax = v4475;

    // 0x18004b1e9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2841;

    // 0x18004b1f3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4056;

    // 0x18004b1f7: or rdi, rax
    rdi = t131;

    // 0x18004b1fa: or rdi, qword ptr [rbp - 0x10]
    rdi = v7056;

    // 0x18004b1fe: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2890;

    // 0x18004b208: mov rax, rdi
    rax = v7063;

    // 0x18004b20b: or rax, rsi
    rax = t132;

    // 0x18004b212: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5920;

    // 0x18004b219: or rdx, rax
    rdx = v7092;

    // 0x18004b21c: mov rax, qword ptr [rbp - 0x130]
    rax = v3829;

    // 0x18004b223: sub rax, r8
    rax = v7119;

    // 0x18004b226: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3842;

    // 0x18004b22d: sbb rsi, rcx
    rsi = v7129;

    // 0x18004b237: add rdx, rsi
    rdx = v7139;

    // 0x18004b23a: add rax, r8
    rax = v7004;

    // 0x18004b24a: mov r13, qword ptr [rbp - 0x180]
    r13 = v3855;

    // 0x18004b251: mov rax, qword ptr [rbp - 0x178]
    rax = v3894;

    // 0x18004b258: sub r13, rax
    r13 = t133;

    // 0x18004b25b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5933;

    // 0x18004b262: imul r13, rdx
    r13 = t134;

    // 0x18004b266: add r13, rax
    r13 = t135;

    // 0x18004b269: mov rax, qword ptr [rbp - 0x100]
    rax = v3868;

    // 0x18004b270: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3946;

    // 0x18004b277: sub rax, rcx
    rax = t136;

    // 0x18004b27a: imul rax, rdx
    rax = t137;

    // 0x18004b27e: add rax, rcx
    rax = t138;

    // 0x18004b288: mov rax, qword ptr [rbp - 0x108]
    rax = v3907;

    // 0x18004b28f: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3920;

    // 0x18004b296: sub rax, rcx
    rax = t139;

    // 0x18004b299: imul rax, rdx
    rax = t140;

    // 0x18004b29d: add rax, rcx
    rax = t141;

    // 0x18004b2a7: mov r10, qword ptr [rbp - 0x120]
    r10 = v3972;

    // 0x18004b2ae: mov r11, qword ptr [rbp - 0x60]
    r11 = v6332;

    // 0x18004b2b2: sub r11, r10
    r11 = v7292;

    // 0x18004b2b5: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3959;

    // 0x18004b2bc: mov rax, qword ptr [rbp - 0x28]
    rax = v6675;

    // 0x18004b2c0: sbb rax, rsi
    rax = v7304;

    // 0x18004b2d2: mov rax, qword ptr [rbp - 0x40]
    rax = v2813;

    // 0x18004b2e9: mov r15, r8
    r15 = v7347;

    // 0x18004b2ec: or r15, rax
    r15 = v7367;

    // 0x18004b2f7: mov r9, r15
    r9 = v7380;

    // 0x18004b2fa: add r9, r10
    r9 = v7290;

    // 0x18004b2fd: mov r11, rdx
    r11 = v7376;

    // 0x18004b303: mov rcx, rsi
    rcx = v7302;

    // 0x18004b306: mov rsi, r10
    rsi = v7290;

    // 0x18004b318: mov rax, r15
    rax = v7380;

    // 0x18004b324: sbb r14, rdx
    r14 = v7434;

    // 0x18004b32c: sub r10, rsi
    r10 = v7410;

    // 0x18004b32f: sbb rcx, rcx
    rcx = v7404;

    // 0x18004b332: add r10, qword ptr [rbp - 0x18]
    r10 = v6168;

    // 0x18004b33a: sub r10, r15
    r10 = v7471;

    // 0x18004b33d: mov r15, rcx
    r15 = v7479;

    // 0x18004b340: sbb r15, rdx
    r15 = v7495;

    // 0x18004b343: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7072;

    // 0x18004b34b: imul r10, rcx
    r10 = v7487;

    // 0x18004b34f: add r9, r10
    r9 = v7511;

    // 0x18004b35b: imul r14, rdi
    r14 = t142;

    // 0x18004b35f: mul rdi
    rax = t143;
    rdx = t144;

    // 0x18004b362: mov r10, rax
    r10 = v7551;

    // 0x18004b365: mov rcx, rdx
    rcx = v7552;

    // 0x18004b368: or rcx, r14
    rcx = t145;

    // 0x18004b36b: add r10, r9
    r10 = t146;

    // 0x18004b36e: adc rcx, r11
    rcx = t147;

    // 0x18004b371: mov rax, qword ptr [rbp - 0x100]
    rax = v7236;

    // 0x18004b380: mov rax, qword ptr [rbp - 0x138]
    rax = v4112;

    // 0x18004b3a2: mov r11, rax
    r11 = v7606;

    // 0x18004b3a5: add rdx, rsi
    rdx = v7600;

    // 0x18004b3a8: mov r14, qword ptr [rbp - 0x190]
    r14 = v3987;

    // 0x18004b3b3: add r15, rdx
    r15 = v7613;

    // 0x18004b3c0: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4220;

    // 0x18004b3cb: movabs r13, 0x1abd077cba78a928
    r13 = 0x1abd077cba78a928;

    // 0x18004b3d8: mov r9, rax
    r9 = v7645;

    // 0x18004b3db: add rdx, rsi
    rdx = v7639;

    // 0x18004b3de: mov rax, qword ptr [rbp - 0x1c8]
    rax = v4269;

    // 0x18004b3e9: add rax, rdx
    rax = v7652;

    // 0x18004b3ec: add r9, r11
    r9 = v7611;

    // 0x18004b3f2: mov r15, rax
    r15 = v7682;

    // 0x18004b3f5: mov rax, qword ptr [rbp - 0x108]
    rax = v7271;

    // 0x18004b404: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v4370;

    // 0x18004b40f: add r11, qword ptr [rbp - 0x1a8]
    r11 = v4385;

    // 0x18004b41a: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v4404;

    // 0x18004b425: add r9, r8
    r9 = v7728;

    // 0x18004b42b: sub rdx, r8
    rdx = v7726;

    // 0x18004b42e: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4423;

    // 0x18004b435: sbb rax, r11
    rax = v7756;

    // 0x18004b438: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7354;

    // 0x18004b444: add r9, rdx
    r9 = v7772;

    // 0x18004b447: mov rdi, rdx
    rdi = v7772;

    // 0x18004b44a: adc r15, rax
    r15 = 0x0;

    // 0x18004b44d: mov rsi, rax
    rsi = v7768;

    // 0x18004b458: mov rax, qword ptr [rbp - 0x138]
    rax = v4112;

    // 0x18004b462: add rdx, qword ptr [rbp - 0x1e8]
    rdx = v4138;

    // 0x18004b46d: add r14, rdx
    r14 = v7814;

    // 0x18004b470: mov r10, r14
    r10 = v7826;

    // 0x18004b473: mov r14, qword ptr [rbp - 0x1d8]
    r14 = v4245;

    // 0x18004b47a: sub r14, r8
    r14 = v7836;

    // 0x18004b47d: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v4288;

    // 0x18004b484: sbb rdx, r11
    rdx = v7846;

    // 0x18004b487: add rax, r14
    rax = v7838;

    // 0x18004b48d: sub rax, rdi
    rax = v7856;

    // 0x18004b490: sbb rdx, rsi
    rdx = v7864;

    // 0x18004b493: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7092;

    // 0x18004b49b: mov r8, rdx
    r8 = v7890;

    // 0x18004b4a1: or rdx, r8
    rdx = v7894;

    // 0x18004b4a4: add rax, r9
    rax = v7776;

    // 0x18004b4c8: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4015;

    // 0x18004b4dc: mov r8, qword ptr [rbp - 0x118]
    r8 = v4002;

    // 0x18004b4fe: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6054;

    // 0x18004b50d: add rsi, rax
    rsi = v7948;

    // 0x18004b510: adc r8, rcx
    r8 = v7965;

    // 0x18004b53d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4028;

    // 0x18004b551: imul rdx, qword ptr [rbp - 0x110]
    rdx = t148;

    // 0x18004b559: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3933;

    // 0x18004b560: mov rax, qword ptr [rbp - 0x18]
    rax = v6168;

    // 0x18004b567: lea rax, [rdx + rax]
    rax = t149;

    // 0x18004b56e: sub rcx, rdx
    rcx = t150;

    // 0x18004b571: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v4325;

    // 0x18004b578: sbb rbx, rdx
    rbx = t151;

    // 0x18004b57b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7036;

    // 0x18004b57f: imul rbx, rsi
    rbx = v8121;

    // 0x18004b583: imul rcx, rsi
    rcx = v8111;

    // 0x18004b587: add rcx, rax
    rcx = t152;

    // 0x18004b58a: adc rbx, rdx
    rbx = t153;

    // 0x18004b59d: mov r10, qword ptr [rbp - 0x200]
    r10 = v2826;

    // 0x18004b5a4: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4572;

    // 0x18004b5ab: sub rcx, r10
    rcx = t154;

    // 0x18004b5b8: add rax, rcx
    rax = t155;

    // 0x18004b5bb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4686;

    // 0x18004b5c2: imul rax, rdi
    rax = t156;

    // 0x18004b5cb: sub rcx, rax
    rcx = t157;

    // 0x18004b5ce: mov r9, qword ptr [rbp - 0x38]
    r9 = v5189;

    // 0x18004b5d2: imul rcx, r9
    rcx = v8207;

    // 0x18004b5d6: add rcx, rax
    rcx = t158;

    // 0x18004b5d9: mov rax, qword ptr [rbp - 0x148]
    rax = v3777;

    // 0x18004b5e3: add rax, rcx
    rax = t159;

    // 0x18004b5e6: mov rsi, rax
    rsi = v8239;

    // 0x18004b5e9: neg rcx
    rcx = t160;

    // 0x18004b5f6: add rax, qword ptr [rbp - 0xb8]
    rax = t161;

    // 0x18004b5fd: mov rdx, rcx
    rdx = v8249;

    // 0x18004b600: sub rdx, r10
    rdx = t162;

    // 0x18004b603: add rax, rdx
    rax = t163;

    // 0x18004b606: mov r8, qword ptr [rbp - 0x78]
    r8 = v4056;

    // 0x18004b60a: imul rax, r8
    rax = t164;

    // 0x18004b60e: sub rcx, rax
    rcx = t165;

    // 0x18004b611: add rsi, rax
    rsi = t166;

    // 0x18004b61e: add rax, rsi
    rax = t167;

    // 0x18004b621: add rcx, 0x3f171
    rcx = t168;

    // 0x18004b628: mov r11, qword ptr [rbp - 0x68]
    r11 = v5430;

    // 0x18004b62c: imul rcx, r11
    rcx = v8317;

    // 0x18004b630: add rax, rcx
    rax = t169;

    // 0x18004b645: imul rax, rdi
    rax = t170;

    // 0x18004b653: imul rdx, rdi
    rdx = t171;

    // 0x18004b661: add rcx, rdx
    rcx = t172;

    // 0x18004b664: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v8364;

    // 0x18004b66c: sub rdx, rcx
    rdx = t173;

    // 0x18004b679: add rsi, rdx
    rsi = t174;

    // 0x18004b67c: imul rsi, r9
    rsi = v8386;

    // 0x18004b680: sub rdx, rsi
    rdx = t175;

    // 0x18004b68d: add rdi, rdx
    rdi = t176;

    // 0x18004b690: imul rdi, r8
    rdi = t177;

    // 0x18004b694: sub rdx, rdi
    rdx = t178;

    // 0x18004b6a1: add r8, rdx
    r8 = t179;

    // 0x18004b6a4: imul r8, r11
    r8 = v8430;

    // 0x18004b6a8: sub rdx, r8
    rdx = t180;

    // 0x18004b6b5: add r9, rdx
    r9 = t181;

    // 0x18004b6b8: imul r9, qword ptr [rbp - 0x170]
    r9 = 0x0;

    // 0x18004b6c0: add rax, r10
    rax = t182;

    // 0x18004b6c3: add rax, rcx
    rax = t183;

    // 0x18004b6c6: add rax, rsi
    rax = t184;

    // 0x18004b6c9: add rax, rdi
    rax = t185;

    // 0x18004b6cc: add rax, r8
    rax = t186;

    // 0x18004b6cf: add rax, r9
    rax = v8496;

    // 0x18004b6dc: add rcx, rax
    rcx = t187;

    // 0x18004b6df: add rcx, qword ptr [rbp - 0x20]
    rcx = t188;

    // 0x18004b6ea: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803da921: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v8331;

    // 0x1803da929: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t189;

    // 0x1803c4da0: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4da5;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee7f = t197;
    *(uint8_t*)0x7fff001fee7e = t198;
    *(uint8_t*)0x7fff001fee7d = t199;
    *(uint8_t*)0x7fff001fee7c = t200;
    *(uint8_t*)0x7fff001fee7b = t201;
    *(uint8_t*)0x7fff001fee7a = t202;
    *(uint8_t*)0x7fff001fee79 = t203;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t211;
    *(uint8_t*)0x7fff001feebe = t212;
    *(uint8_t*)0x7fff001feebd = t213;
    *(uint8_t*)0x7fff001feebc = t214;
    *(uint8_t*)0x7fff001feebb = t215;
    *(uint8_t*)0x7fff001feeba = t216;
    *(uint8_t*)0x7fff001feeb9 = t217;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t218;
    *(uint8_t*)0x7fff001feec6 = t219;
    *(uint8_t*)0x7fff001feec5 = t220;
    *(uint8_t*)0x7fff001feec4 = t221;
    *(uint8_t*)0x7fff001feec3 = t222;
    *(uint8_t*)0x7fff001feec2 = t223;
    *(uint8_t*)0x7fff001feec1 = t224;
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
    *(uint8_t*)0x7fff001feee7 = t225;
    *(uint8_t*)0x7fff001feee6 = t226;
    *(uint8_t*)0x7fff001feee5 = t227;
    *(uint8_t*)0x7fff001feee4 = t228;
    *(uint8_t*)0x7fff001feee3 = t229;
    *(uint8_t*)0x7fff001feee2 = t230;
    *(uint8_t*)0x7fff001feee1 = t231;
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
    *(uint8_t*)0x7fff001feeff = t232;
    *(uint8_t*)0x7fff001feefe = t233;
    *(uint8_t*)0x7fff001feefd = t234;
    *(uint8_t*)0x7fff001feefc = t235;
    *(uint8_t*)0x7fff001feefb = t236;
    *(uint8_t*)0x7fff001feefa = t237;
    *(uint8_t*)0x7fff001feef9 = t238;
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
    *(uint8_t*)0x7fff001fef0f = t239;
    *(uint8_t*)0x7fff001fef0e = t240;
    *(uint8_t*)0x7fff001fef0d = t241;
    *(uint8_t*)0x7fff001fef0c = t242;
    *(uint8_t*)0x7fff001fef0b = t243;
    *(uint8_t*)0x7fff001fef0a = t244;
    *(uint8_t*)0x7fff001fef09 = t245;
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
    *(uint8_t*)0x7fff001fef37 = t246;
    *(uint8_t*)0x7fff001fef36 = t247;
    *(uint8_t*)0x7fff001fef35 = t248;
    *(uint8_t*)0x7fff001fef34 = t249;
    *(uint8_t*)0x7fff001fef33 = t250;
    *(uint8_t*)0x7fff001fef32 = t251;
    *(uint8_t*)0x7fff001fef31 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef7f = t260;
    *(uint8_t*)0x7fff001fef7e = t261;
    *(uint8_t*)0x7fff001fef7d = t262;
    *(uint8_t*)0x7fff001fef7c = t263;
    *(uint8_t*)0x7fff001fef7b = t264;
    *(uint8_t*)0x7fff001fef7a = t265;
    *(uint8_t*)0x7fff001fef79 = t266;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t267;
    *(uint8_t*)0x7fff001fefbe = t268;
    *(uint8_t*)0x7fff001fefbd = t269;
    *(uint8_t*)0x7fff001fefbc = t270;
    *(uint8_t*)0x7fff001fefbb = t271;
    *(uint8_t*)0x7fff001fefba = t272;
    *(uint8_t*)0x7fff001fefb9 = t273;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803c4daf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801dd49c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801dd4a7: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xa3e8d5bb3137349bf219f0af9732b301;

    // 0x1801dd4bd: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x18004a489: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18004a499: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2813;

    // 0x18004a4a2: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x7f;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xb6;
    *(uint64_t*)0x7fff001fec30 = v2826;

    // 0x18004a4c5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2ef7f1d109e032e5;

    // 0x18004a4cc: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v2860;

    // 0x18004a4df: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2ef7f1d109e032e6;

    // 0x18004a4e9: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2890;

    // 0x18004a4f7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7304093a6c98fa7d;

    // 0x18004a53c: mov ecx, ebx
    *(bytes<0>*)<sym> = t274;

    // 0x18004a5a1: mov ecx, eax
    *(bytes<0>*)<sym> = t275;

    // 0x18004a5d2: mov ecx, eax
    *(bytes<0>*)<sym> = t276;

    // 0x18004a5ed: cmp rsi, rax
    *(bytes<0>*)<sym> = t277;

    // 0x18004a5f3: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = t278;

    // 0x18004a628: mov ecx, eax
    *(bytes<0>*)<sym> = t279;

    // 0x18004a641: cmp r11, rax
    *(bytes<0>*)<sym> = t280;

    // 0x18004a66d: mov ecx, eax
    *(bytes<0>*)<sym> = t281;

    // 0x18004a688: cmp r11, rax
    *(bytes<0>*)<sym> = t282;

    // 0x18004a6be: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xf3;
    *(uint8_t*)0x7fff001fedc6 = 0x8c;
    *(uint8_t*)0x7fff001fedc5 = 0x48;
    *(uint8_t*)0x7fff001fedc4 = 0x37;
    *(uint8_t*)0x7fff001fedc3 = 0x21;
    *(uint8_t*)0x7fff001fedc2 = 0x9c;
    *(uint8_t*)0x7fff001fedc1 = 0x85;
    *(uint64_t*)0x7fff001fedc0 = v2841;

    // 0x18004a6cb: mov ecx, eax
    *(bytes<0>*)<sym> = t283;

    // 0x18004a6e1: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x18004a706: mov ecx, eax
    *(bytes<0>*)<sym> = t284;

    // 0x18004a722: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
    *(uint64_t*)0x7fff001fee20 = v3402;

    // 0x18004a74c: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x219c853c;

    // 0x18004a752: mov ecx, eax
    *(bytes<0>*)<sym> = t292;

    // 0x18004a761: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t293;
    *(uint8_t*)0x7fff001fed7e = t294;
    *(uint8_t*)0x7fff001fed7d = t295;
    *(uint8_t*)0x7fff001fed7c = t296;
    *(uint8_t*)0x7fff001fed7b = t297;
    *(uint8_t*)0x7fff001fed7a = t298;
    *(uint8_t*)0x7fff001fed79 = t299;
    *(uint64_t*)0x7fff001fed78 = v3557;

    // 0x18004a7a1: mov ecx, eax
    *(bytes<0>*)<sym> = t300;

    // 0x18004a7be: cmp r13, rax
    *(bytes<0>*)<sym> = t301;

    // 0x18004a7cb: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x51;
    *(uint8_t*)0x7fff001fecee = 0x14;
    *(uint8_t*)0x7fff001feced = 0x40;
    *(uint8_t*)0x7fff001fecec = 0xeb;
    *(uint8_t*)0x7fff001feceb = 0xac;
    *(uint8_t*)0x7fff001fecea = 0xd2;
    *(uint8_t*)0x7fff001fece9 = 0xfa;
    *(uint64_t*)0x7fff001fece8 = v3777;

    // 0x18004a7d6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t302;
    *(uint8_t*)0x7fff001fed66 = t303;
    *(uint8_t*)0x7fff001fed65 = t304;
    *(uint8_t*)0x7fff001fed64 = t305;
    *(uint8_t*)0x7fff001fed63 = t306;
    *(uint8_t*)0x7fff001fed62 = t307;
    *(uint8_t*)0x7fff001fed61 = t308;
    *(uint64_t*)0x7fff001fed60 = v3790;

    // 0x18004a7e1: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3803;

    // 0x18004a7ec: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3816;

    // 0x18004a7f7: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3829;

    // 0x18004a802: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3842;

    // 0x18004a80d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t309;
    *(uint8_t*)0x7fff001fecb6 = t310;
    *(uint8_t*)0x7fff001fecb5 = t311;
    *(uint8_t*)0x7fff001fecb4 = t312;
    *(uint8_t*)0x7fff001fecb3 = t313;
    *(uint8_t*)0x7fff001fecb2 = t314;
    *(uint8_t*)0x7fff001fecb1 = t315;
    *(uint64_t*)0x7fff001fecb0 = v3855;

    // 0x18004a81b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t316;
    *(uint8_t*)0x7fff001fed36 = t317;
    *(uint8_t*)0x7fff001fed35 = t318;
    *(uint8_t*)0x7fff001fed34 = t319;
    *(uint8_t*)0x7fff001fed33 = t320;
    *(uint8_t*)0x7fff001fed32 = t321;
    *(uint8_t*)0x7fff001fed31 = t322;
    *(uint64_t*)0x7fff001fed30 = v3868;

    // 0x18004a829: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t323;
    *(uint8_t*)0x7fff001fed86 = t324;
    *(uint8_t*)0x7fff001fed85 = t325;
    *(uint8_t*)0x7fff001fed84 = t326;
    *(uint8_t*)0x7fff001fed83 = t327;
    *(uint8_t*)0x7fff001fed82 = t328;
    *(uint8_t*)0x7fff001fed81 = t329;
    *(uint64_t*)0x7fff001fed80 = v3881;

    // 0x18004a837: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t330;
    *(uint8_t*)0x7fff001fecbe = t331;
    *(uint8_t*)0x7fff001fecbd = t332;
    *(uint8_t*)0x7fff001fecbc = t333;
    *(uint8_t*)0x7fff001fecbb = t334;
    *(uint8_t*)0x7fff001fecba = t335;
    *(uint8_t*)0x7fff001fecb9 = t336;
    *(uint64_t*)0x7fff001fecb8 = v3894;

    // 0x18004a845: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t337;
    *(uint8_t*)0x7fff001fed2e = t338;
    *(uint8_t*)0x7fff001fed2d = t339;
    *(uint8_t*)0x7fff001fed2c = t340;
    *(uint8_t*)0x7fff001fed2b = t341;
    *(uint8_t*)0x7fff001fed2a = t342;
    *(uint8_t*)0x7fff001fed29 = t343;
    *(uint64_t*)0x7fff001fed28 = v3907;

    // 0x18004a853: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x60;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x4;
    *(uint64_t*)0x7fff001fec98 = v3920;

    // 0x18004a860: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3933;

    // 0x18004a86e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t344;
    *(uint8_t*)0x7fff001fecae = t345;
    *(uint8_t*)0x7fff001fecad = t346;
    *(uint8_t*)0x7fff001fecac = t347;
    *(uint8_t*)0x7fff001fecab = t348;
    *(uint8_t*)0x7fff001fecaa = t349;
    *(uint8_t*)0x7fff001feca9 = t350;
    *(uint64_t*)0x7fff001feca8 = v3946;

    // 0x18004a87c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3959;

    // 0x18004a88a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3972;

    // 0x18004a8a6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3989;

    // 0x18004a8b1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4002;

    // 0x18004a8bf: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4015;

    // 0x18004a8cd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xf2;
    *(uint8_t*)0x7fff001fecf6 = 0x19;
    *(uint8_t*)0x7fff001fecf5 = 0xf0;
    *(uint8_t*)0x7fff001fecf4 = 0xaf;
    *(uint8_t*)0x7fff001fecf3 = 0x97;
    *(uint8_t*)0x7fff001fecf2 = 0x32;
    *(uint8_t*)0x7fff001fecf1 = 0xb3;
    *(uint64_t*)0x7fff001fecf0 = v4028;

    // 0x18004a8f2: movzx eax, r9b
    *(bytes<0>*)<sym> = t351;
    *(bytes<0>*)<sym> = t352;

    // 0x18004a8f6: and ecx, eax
    *(bytes<0>*)<sym> = t353;

    // 0x18004a8fb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t354;
    *(uint8_t*)0x7fff001fedbe = t355;
    *(uint8_t*)0x7fff001fedbd = t356;
    *(uint8_t*)0x7fff001fedbc = t357;
    *(uint8_t*)0x7fff001fedbb = t358;
    *(uint8_t*)0x7fff001fedba = t359;
    *(uint8_t*)0x7fff001fedb9 = t360;
    *(uint64_t*)0x7fff001fedb8 = v4056;

    // 0x18004a907: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x28;

    // 0x18004a93a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4112;

    // 0x18004a945: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4138;

    // 0x18004a94f: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3987;

    // 0x18004a95d: mov eax, r15d
    *(bytes<0>*)<sym> = t361;

    // 0x18004a966: movzx eax, al
    *(bytes<0>*)<sym> = t362;
    *(bytes<0>*)<sym> = t363;

    // 0x18004a969: mov r15d, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t278;

    // 0x18004a970: and eax, r15d
    *(bytes<0>*)<sym> = t364;

    // 0x18004a97d: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4220;

    // 0x18004a9a2: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4245;

    // 0x18004a9b0: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4269;

    // 0x18004a9be: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4288;

    // 0x18004a9c8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t365;
    *(uint8_t*)0x7fff001fed26 = t366;
    *(uint8_t*)0x7fff001fed25 = t367;
    *(uint8_t*)0x7fff001fed24 = t368;
    *(uint8_t*)0x7fff001fed23 = t358;
    *(uint8_t*)0x7fff001fed22 = t359;
    *(uint8_t*)0x7fff001fed21 = t360;
    *(uint64_t*)0x7fff001fed20 = v4307;

    // 0x18004a9d3: mov qword ptr [rbp - 0x1f0], rbx
    *(uint8_t*)0x7fff001fec47 = t369;
    *(uint8_t*)0x7fff001fec46 = t370;
    *(uint8_t*)0x7fff001fec45 = t371;
    *(uint8_t*)0x7fff001fec44 = t372;
    *(uint8_t*)0x7fff001fec43 = t373;
    *(uint8_t*)0x7fff001fec42 = t374;
    *(uint8_t*)0x7fff001fec41 = t375;
    *(uint64_t*)0x7fff001fec40 = v4325;

    // 0x18004a9f5: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4370;

    // 0x18004aa01: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4385;

    // 0x18004aa0b: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4404;

    // 0x18004aa15: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4423;

    // 0x18004aa2a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xad415ac40aedd9f;

    // 0x18004aa40: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xad415ac40aedda0;

    // 0x18004aa46: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4475;

    // 0x18004aa56: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7304093a6c98fa7e;

    // 0x18004aa5c: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x18004aa89: mov ecx, eax
    *(bytes<0>*)<sym> = t376;

    // 0x18004aa98: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = t377;
    *(uint8_t*)0x7fff001fec76 = t378;
    *(uint8_t*)0x7fff001fec75 = t379;
    *(uint8_t*)0x7fff001fec74 = t380;
    *(uint8_t*)0x7fff001fec73 = t381;
    *(uint8_t*)0x7fff001fec72 = t382;
    *(uint8_t*)0x7fff001fec71 = t383;
    *(uint64_t*)0x7fff001fec70 = v4572;

    // 0x18004aaa3: movzx r9d, r15b
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x18004aae6: and esi, r9d
    *(bytes<0>*)<sym> = t386;

    // 0x18004aae9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t387;
    *(uint8_t*)0x7fff001fed6e = t388;
    *(uint8_t*)0x7fff001fed6d = t389;
    *(uint8_t*)0x7fff001fed6c = t390;
    *(uint8_t*)0x7fff001fed6b = t391;
    *(uint8_t*)0x7fff001fed6a = t392;
    *(uint8_t*)0x7fff001fed69 = t393;
    *(uint64_t*)0x7fff001fed68 = v4686;

    // 0x18004ab63: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4818;

    // 0x18004ab6e: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18004abb5: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4910;

    // 0x18004abc0: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18004ac08: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5007;

    // 0x18004ac16: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18004ac22: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5049;

    // 0x18004ac57: mov ecx, eax
    *(bytes<0>*)<sym> = t394;

    // 0x18004ac6d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t395;
    *(uint8_t*)0x7fff001fed7e = t396;
    *(uint8_t*)0x7fff001fed7d = t397;
    *(uint8_t*)0x7fff001fed7c = t398;
    *(uint8_t*)0x7fff001fed7b = t399;
    *(uint8_t*)0x7fff001fed7a = t400;
    *(uint8_t*)0x7fff001fed79 = t401;
    *(uint64_t*)0x7fff001fed78 = v5137;

    // 0x18004ac89: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t402;
    *(uint8_t*)0x7fff001fee16 = t403;
    *(uint8_t*)0x7fff001fee15 = t404;
    *(uint8_t*)0x7fff001fee14 = t405;
    *(uint8_t*)0x7fff001fee13 = t406;
    *(uint8_t*)0x7fff001fee12 = t407;
    *(uint8_t*)0x7fff001fee11 = t408;
    *(uint64_t*)0x7fff001fee10 = v5071;

    // 0x18004ac93: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5189;

    // 0x18004ac9b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t409;
    *(uint8_t*)0x7fff001fee1e = t410;
    *(uint8_t*)0x7fff001fee1d = t411;
    *(uint8_t*)0x7fff001fee1c = t412;
    *(uint8_t*)0x7fff001fee1b = t413;
    *(uint8_t*)0x7fff001fee1a = t414;
    *(uint8_t*)0x7fff001fee19 = t415;
    *(uint64_t*)0x7fff001fee18 = v5202;

    // 0x18004ad50: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5430;

    // 0x18004ad67: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1a60ae9419a9359f;

    // 0x18004ad6e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5471;

    // 0x18004adb0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x81b4330d2c27c9f3;

    // 0x18004ae03: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x16025f1fb9b8fe84;

    // 0x18004ae7e: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5797;

    // 0x18004ae88: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t416;
    *(uint8_t*)0x7fff001fee16 = t417;
    *(uint8_t*)0x7fff001fee15 = t418;
    *(uint8_t*)0x7fff001fee14 = t419;
    *(uint8_t*)0x7fff001fee13 = t420;
    *(uint8_t*)0x7fff001fee12 = t421;
    *(uint8_t*)0x7fff001fee11 = t422;
    *(uint64_t*)0x7fff001fee10 = v5819;

    // 0x18004aed9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5920;

    // 0x18004aee3: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t423;
    *(uint8_t*)0x7fff001fed96 = t424;
    *(uint8_t*)0x7fff001fed95 = t425;
    *(uint8_t*)0x7fff001fed94 = t426;
    *(uint8_t*)0x7fff001fed93 = t427;
    *(uint8_t*)0x7fff001fed92 = t428;
    *(uint8_t*)0x7fff001fed91 = t429;
    *(uint64_t*)0x7fff001fed90 = v5933;

    // 0x18004aef4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t430;
    *(uint8_t*)0x7fff001fed66 = t431;
    *(uint8_t*)0x7fff001fed65 = t432;
    *(uint8_t*)0x7fff001fed64 = t433;
    *(uint8_t*)0x7fff001fed63 = t434;
    *(uint8_t*)0x7fff001fed62 = t435;
    *(uint8_t*)0x7fff001fed61 = t436;
    *(uint64_t*)0x7fff001fed60 = v5957;

    // 0x18004af2f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6018;

    // 0x18004af45: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6054;

    // 0x18004af5a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6082;

    // 0x18004af67: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6103;

    // 0x18004afb1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x97;
    *(uint8_t*)0x7fff001fee1a = 0x32;
    *(uint8_t*)0x7fff001fee19 = 0xb3;
    *(uint64_t*)0x7fff001fee18 = v6168;

    // 0x18004afca: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6208;

    // 0x18004afea: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x68;
    *(uint8_t*)0x7fff001fedaa = 0xcd;
    *(uint8_t*)0x7fff001feda9 = 0x4c;
    *(uint64_t*)0x7fff001feda8 = v6229;

    // 0x18004b001: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x97;
    *(uint8_t*)0x7fff001fece2 = 0x32;
    *(uint8_t*)0x7fff001fece1 = 0xb3;
    *(uint64_t*)0x7fff001fece0 = v6283;

    // 0x18004b013: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6314;

    // 0x18004b01a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6332;

    // 0x18004b021: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6351;

    // 0x18004b02b: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x68;
    *(uint8_t*)0x7fff001fecda = 0xcd;
    *(uint8_t*)0x7fff001fecd9 = 0x4c;
    *(uint64_t*)0x7fff001fecd8 = v6370;

    // 0x18004b047: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6412;

    // 0x18004b057: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6443;

    // 0x18004b06f: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6484;

    // 0x18004b07f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6513;

    // 0x18004b089: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6531;

    // 0x18004b0ba: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18004b0c7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18004b0ed: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18004b104: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6675;

    // 0x18004b108: cmp rbx, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v6594;

    // 0x18004b12d: cmp r8, r11
    *(bytes<0>*)<sym> = v6649;

    // 0x18004b183: cmp rsi, r11
    *(bytes<0>*)<sym> = v6897;

    // 0x18004b19e: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t437;
    *(uint8_t*)0x7fff001fee46 = t438;
    *(uint8_t*)0x7fff001fee45 = t439;
    *(uint8_t*)0x7fff001fee44 = t440;
    *(uint8_t*)0x7fff001fee43 = t441;
    *(uint8_t*)0x7fff001fee42 = t442;
    *(uint8_t*)0x7fff001fee41 = t443;
    *(uint64_t*)0x7fff001fee40 = v6921;

    // 0x18004b1a9: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t444;
    *(uint8_t*)0x7fff001fee7e = t445;
    *(uint8_t*)0x7fff001fee7d = t446;
    *(uint8_t*)0x7fff001fee7c = t447;
    *(uint8_t*)0x7fff001fee7b = t448;
    *(uint8_t*)0x7fff001fee7a = t449;
    *(uint8_t*)0x7fff001fee79 = t450;
    *(uint64_t*)0x7fff001fee78 = v6934;

    // 0x18004b1b5: mov qword ptr [r12 + 0x40], r8
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v6947;

    // 0x18004b1c1: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6960;

    // 0x18004b1d8: cmp rsi, r8
    *(bytes<0>*)<sym> = v6897;

    // 0x18004b1ef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7036;

    // 0x18004b204: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7072;

    // 0x18004b20e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
    *(uint64_t*)0x7fff001fee20 = v7092;

    // 0x18004b240: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7156;

    // 0x18004b245: mov qword ptr [r12 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v7164;

    // 0x18004b281: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t458;
    *(uint8_t*)0x7fff001fed36 = t459;
    *(uint8_t*)0x7fff001fed35 = t460;
    *(uint8_t*)0x7fff001fed34 = t461;
    *(uint8_t*)0x7fff001fed33 = t462;
    *(uint8_t*)0x7fff001fed32 = t463;
    *(uint8_t*)0x7fff001fed31 = t464;
    *(uint64_t*)0x7fff001fed30 = v7236;

    // 0x18004b2a0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t465;
    *(uint8_t*)0x7fff001fed2e = t466;
    *(uint8_t*)0x7fff001fed2d = t467;
    *(uint8_t*)0x7fff001fed2c = t468;
    *(uint8_t*)0x7fff001fed2b = t469;
    *(uint8_t*)0x7fff001fed2a = t470;
    *(uint8_t*)0x7fff001fed29 = t471;
    *(uint64_t*)0x7fff001fed28 = v7271;

    // 0x18004b2e5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7354;

    // 0x18004b327: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t472;
    *(uint8_t*)0x7fff001feebe = t473;
    *(uint8_t*)0x7fff001feebd = t474;
    *(uint8_t*)0x7fff001feebc = t475;
    *(uint8_t*)0x7fff001feebb = t476;
    *(uint8_t*)0x7fff001feeba = t477;
    *(uint8_t*)0x7fff001feeb9 = t478;
    *(uint64_t*)0x7fff001feeb8 = v7212;

    // 0x18004b378: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t479;
    *(uint8_t*)0x7fff001feec6 = t480;
    *(uint8_t*)0x7fff001feec5 = t481;
    *(uint8_t*)0x7fff001feec4 = t482;
    *(uint8_t*)0x7fff001feec3 = t483;
    *(uint8_t*)0x7fff001feec2 = t484;
    *(uint8_t*)0x7fff001feec1 = t485;
    *(uint64_t*)0x7fff001feec0 = v7583;

    // 0x18004b3fc: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t486;
    *(uint8_t*)0x7fff001fef0e = t487;
    *(uint8_t*)0x7fff001fef0d = t488;
    *(uint8_t*)0x7fff001fef0c = t489;
    *(uint8_t*)0x7fff001fef0b = t490;
    *(uint8_t*)0x7fff001fef0a = t491;
    *(uint8_t*)0x7fff001fef09 = t492;
    *(uint64_t*)0x7fff001fef08 = v7692;

    // 0x18004b450: mov qword ptr [r12 + 0x140], r10
    *(uint8_t*)0x7fff001fef87 = t493;
    *(uint8_t*)0x7fff001fef86 = t494;
    *(uint8_t*)0x7fff001fef85 = t495;
    *(uint8_t*)0x7fff001fef84 = t496;
    *(uint8_t*)0x7fff001fef83 = t497;
    *(uint8_t*)0x7fff001fef82 = t498;
    *(uint8_t*)0x7fff001fef81 = t499;
    *(uint64_t*)0x7fff001fef80 = v7567;

    // 0x18004b4aa: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = t500;
    *(uint8_t*)0x7fff001fef8e = t501;
    *(uint8_t*)0x7fff001fef8d = t502;
    *(uint8_t*)0x7fff001fef8c = t503;
    *(uint8_t*)0x7fff001fef8b = t504;
    *(uint8_t*)0x7fff001fef8a = t505;
    *(uint8_t*)0x7fff001fef89 = t506;
    *(uint64_t*)0x7fff001fef88 = v7575;

    // 0x18004b4b2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7908;

    // 0x18004b4f6: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7916;

    // 0x18004b52d: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8034;

    // 0x18004b535: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8044;

    // 0x18004b58d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t507;
    *(uint8_t*)0x7fff001fefde = t508;
    *(uint8_t*)0x7fff001fefdd = t509;
    *(uint8_t*)0x7fff001fefdc = t510;
    *(uint8_t*)0x7fff001fefdb = t511;
    *(uint8_t*)0x7fff001fefda = t512;
    *(uint8_t*)0x7fff001fefd9 = t513;
    *(uint64_t*)0x7fff001fefd8 = v8139;

    // 0x18004b595: mov qword ptr [r12 + 0x1a0], rbx
    *(uint8_t*)0x7fff001fefe7 = t514;
    *(uint8_t*)0x7fff001fefe6 = t515;
    *(uint8_t*)0x7fff001fefe5 = t516;
    *(uint8_t*)0x7fff001fefe4 = t517;
    *(uint8_t*)0x7fff001fefe3 = t518;
    *(uint8_t*)0x7fff001fefe2 = t519;
    *(uint8_t*)0x7fff001fefe1 = t520;
    *(uint64_t*)0x7fff001fefe0 = v8147;

    // 0x18004b633: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t521;
    *(uint8_t*)0x7fff001fefee = t522;
    *(uint8_t*)0x7fff001fefed = t523;
    *(uint8_t*)0x7fff001fefec = t524;
    *(uint8_t*)0x7fff001fefeb = t525;
    *(uint8_t*)0x7fff001fefea = t526;
    *(uint8_t*)0x7fff001fefe9 = t527;
    *(uint64_t*)0x7fff001fefe8 = v8331;

    // 0x1803da929: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t528;
```
