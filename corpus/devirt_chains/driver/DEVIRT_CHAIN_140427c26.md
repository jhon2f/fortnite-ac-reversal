# Devirtualized pseudocode — chain driver_140427c26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140427c26` |
| seed | `0x1aa351d83e026d52` |
| insns_emulated | `3641` |
| expected_insns | `954` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a4a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 923 |
| raw mem_writes | 6504 |
| stmts after lifting | 2335 |
| constant-only writes before fold | 1380 |
| constant-only writes after fold  | 1380 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 723 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a4c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2820)
    t2 = (v2848 * v2821)
    t3 = (v2901 - v2850)
    t4 = (v2917 + v2850)
    t5 = (v2925 + v2946)
    t6 = (v3200 * v2821)
    t7 = (v3208 - v3204)
    t8 = (v3224 + v3204)
    t9 = (v3232 + v3242)
   t10 = (v3282 * v3202)
   t11 = (v3288 - v3284)
   t12 = (v3304 + v3284)
   t13 = (v3312 + v3320)
   t14 = (v3351 * v3202)
   t15 = (v3334 + v3353)
   t16 = (v3359 - v3366)
   t17 = (v3382 + v3374)
   t18 = (v3433 - v3353)
   t19 = (v3441 - v3392)
   t20 = (v3366 + v2794)
   t21 = (v3457 + v3392)
   t22 = (v3465 + v3473)
   t23 = (v3606 * v3202)
   t24 = (v3629 + v3614)
   t25 = (v3637 - v3645)
   t26 = (v3659 + v3651)
   t27 = concat(extract<63:8>(v3614), 0x0)
   t28 = concat(extract<63:8>(v3614), 0x1)
   t29 = (v4097 * v3202)
   t30 = (v4115 + v4123)
   t31 = concat(0x0, (0x1 & v3626))
   t32 = concat(0x0, (0x1 | (0x1 & v3626)))
   t33 = zext<?>(v5645)
   t34 = (v5528 * v5646)
   t35 = (v5971 - v5659)
   t36 = (v5987 + v5979)
   t37 = (v6007 + v5659)
   t38 = (v6015 + v6049)
   t39 = -(v6160)
   t40 = (v6206 * v6216)
   t41 = (v6223 + v6198)
   t42 = (v6239 - v6241)
   t43 = concat(extract<63:8>(v6229), 0x1)
   t44 = concat(extract<63:8>(v6067), 0x1)
   t45 = concat(extract<63:8>(v6229), 0x0)
   t46 = (v6243 * v6353)
   t47 = (v6371 + v6241)
   t48 = (v6398 * v6408)
   t49 = (v6415 + v6396)
   t50 = (v6440 * v6408)
   t51 = (v6471 - v6473)
   t52 = (v6475 * v6408)
   t53 = (v6483 + v6473)
   t54 = zext<?>(v6600)
   t55 = (v6601 | v6581)
   t56 = (v6694 - v6685)
   t57 = (v6706 & v6704)
   t58 = (v6715 & v6704)
   t59 = (v6733 >> 0x24)
   t60 = zext<?>(v6744)
   t61 = zext<?>(v6760)
   t62 = (v6704 & v6696)
   t63 = zext<?>(v6784)
   t64 = (v6785 << 0x24)
   t65 = (v6793 | v6769)
   t66 = (v6807 - v6800)
   t67 = (v6692 & v6821)
   t68 = (v6839 >> 0x22)
   t69 = zext<?>(v6857)
   t70 = zext<?>(v6873)
   t71 = (v6696 & v6821)
   t72 = zext<?>(v6897)
   t73 = (v6898 << 0x22)
   t74 = (v6906 | v6882)
   t75 = (v6920 - v6800)
   t76 = (v6922 - v6817)
   t77 = (v6930 * v6938)
   t78 = (v6940 + v6817)
   t79 = (v6944 + v6800)
   t80 = (v6985 | v6983)
   t81 = (v6996 | v7003)
   t82 = (v7042 - v7044)
   t83 = (v7046 * v6408)
   t84 = (v7054 + v7044)
   t85 = (v7077 - v7079)
   t86 = (v7081 * v6408)
   t87 = (v7089 + v7079)
   t88 = (v7112 - v6683)
   t89 = (v7122 + v6683)
   t90 = (v6913 - v7126)
   t91 = (v7134 * v6938)
   t92 = (v7142 + v7126)
   t93 = (v7154 - v7156)
   t94 = (v7158 * v6408)
   t95 = (v7166 + v7156)
   t96 = concat(extract<63:8>(v6983), ~(extract<7:0>(v2820)))
   t97 = zext<?>(v7221)
   t98 = zext<?>(v7224)
   t99 = -(v7310)
  t100 = (v7312 * v6353)
  t101 = (v7320 + v7310)
  t102 = (v7585 * v5646)
  t103 = (v7575 - v7593)
  t104 = (v7605 + v7597)
  t105 = (v7629 + v7593)
  t106 = (v7655 + v7653)
  t107 = (v7657 + v6059)
  t108 = (v7839 * v7837)
  t109 = (v7845 >> 0x20)
  t110 = (v7854 >> 0x3c)
  t111 = (v7847 >> (zext<64>(extract<7:0>(v7856)) & 0x3f))
  t112 = (v7863 ^ v7841)
  t113 = (v7872 * v7837)
  t114 = (v7879 ^ v7833)
  t115 = (v7835 << 0x30)
  t116 = (v7890 | v7729)
  t117 = (v7904 * v7883)
  t118 = -(v7906)
  t119 = (v7922 * v7883)
  t120 = (v7928 ^ v7833)
  t121 = (v7930 ^ v7924)
  t122 = (v7944 * v7883)
  t123 = (v7950 - v7946)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2058)
  t146 = extract<55:48>(v2058)
  t147 = extract<47:40>(v2058)
  t148 = extract<39:32>(v2058)
  t149 = extract<31:24>(v2058)
  t150 = extract<23:16>(v2058)
  t151 = extract<15:8>(v2058)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2051)
  t160 = extract<55:48>(v2051)
  t161 = extract<47:40>(v2051)
  t162 = extract<39:32>(v2051)
  t163 = extract<31:24>(v2051)
  t164 = extract<23:16>(v2051)
  t165 = extract<15:8>(v2051)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v2403)
  t188 = extract<55:48>(v2403)
  t189 = extract<47:40>(v2403)
  t190 = extract<39:32>(v2403)
  t191 = extract<31:24>(v2403)
  t192 = extract<23:16>(v2403)
  t193 = extract<15:8>(v2403)
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v2796)
  t209 = extract<55:48>(v2796)
  t210 = extract<47:40>(v2796)
  t211 = extract<39:32>(v2796)
  t212 = extract<31:24>(v2796)
  t213 = extract<23:16>(v2796)
  t214 = extract<15:8>(v2796)
  t215 = (extract<31:0>(v2796) >> 0x1f)
  t216 = extract<63:56>(v2969)
  t217 = extract<55:48>(v2969)
  t218 = extract<47:40>(v2969)
  t219 = extract<39:32>(v2969)
  t220 = extract<31:24>(v2969)
  t221 = extract<23:16>(v2969)
  t222 = extract<15:8>(v2969)
  t223 = extract<63:56>(v2982)
  t224 = extract<55:48>(v2982)
  t225 = extract<47:40>(v2982)
  t226 = extract<39:32>(v2982)
  t227 = extract<31:24>(v2982)
  t228 = extract<23:16>(v2982)
  t229 = extract<15:8>(v2982)
  t230 = extract<63:56>(v3008)
  t231 = extract<55:48>(v3008)
  t232 = extract<47:40>(v3008)
  t233 = extract<39:32>(v3008)
  t234 = extract<31:24>(v3008)
  t235 = extract<23:16>(v3008)
  t236 = extract<15:8>(v3008)
  t237 = extract<63:56>(v3021)
  t238 = extract<55:48>(v3021)
  t239 = extract<47:40>(v3021)
  t240 = extract<39:32>(v3021)
  t241 = extract<31:24>(v3021)
  t242 = extract<23:16>(v3021)
  t243 = extract<15:8>(v3021)
  t244 = extract<63:56>(v3073)
  t245 = extract<55:48>(v3073)
  t246 = extract<47:40>(v3073)
  t247 = extract<39:32>(v3073)
  t248 = extract<31:24>(v3073)
  t249 = extract<23:16>(v3073)
  t250 = extract<15:8>(v3073)
  t251 = extract<63:56>(v3099)
  t252 = extract<55:48>(v3099)
  t253 = extract<47:40>(v3099)
  t254 = extract<39:32>(v3099)
  t255 = extract<31:24>(v3099)
  t256 = extract<23:16>(v3099)
  t257 = extract<15:8>(v3099)
  t258 = extract<63:56>(v3112)
  t259 = extract<55:48>(v3112)
  t260 = extract<47:40>(v3112)
  t261 = extract<39:32>(v3112)
  t262 = extract<31:24>(v3112)
  t263 = extract<23:16>(v3112)
  t264 = extract<15:8>(v3112)
  t265 = extract<63:56>(v3125)
  t266 = extract<55:48>(v3125)
  t267 = extract<47:40>(v3125)
  t268 = extract<39:32>(v3125)
  t269 = extract<31:24>(v3125)
  t270 = extract<23:16>(v3125)
  t271 = extract<15:8>(v3125)
  t272 = extract<63:56>(v3164)
  t273 = extract<55:48>(v3164)
  t274 = extract<47:40>(v3164)
  t275 = extract<39:32>(v3164)
  t276 = extract<31:24>(v3164)
  t277 = extract<23:16>(v3164)
  t278 = extract<15:8>(v3164)
  t279 = extract<63:56>(v3202)
  t280 = extract<55:48>(v3202)
  t281 = extract<47:40>(v3202)
  t282 = extract<39:32>(v3202)
  t283 = extract<31:24>(v2820)
  t284 = extract<23:16>(v2820)
  t285 = extract<15:8>(v2820)
  t286 = (0x1 & v3626)
  t287 = (0x1 | (0x1 & v3626))
  t288 = zext<?>(v5644)
  t289 = extract<63:56>(v5646)
  t290 = extract<55:48>(v5646)
  t291 = extract<47:40>(v5646)
  t292 = extract<39:32>(v5646)
  t293 = extract<31:24>(v5645)
  t294 = extract<23:16>(v5645)
  t295 = extract<15:8>(v5645)
  t296 = extract<63:56>(v6059)
  t297 = extract<55:48>(v6059)
  t298 = extract<47:40>(v6059)
  t299 = extract<39:32>(v6059)
  t300 = extract<31:24>(v6059)
  t301 = extract<23:16>(v6059)
  t302 = extract<15:8>(v6059)
  t303 = extract<63:56>(v6067)
  t304 = extract<55:48>(v6067)
  t305 = extract<47:40>(v6067)
  t306 = extract<39:32>(v6067)
  t307 = extract<31:24>(v6067)
  t308 = extract<23:16>(v6067)
  t309 = extract<15:8>(v6067)
  t310 = extract<63:56>(v6229)
  t311 = extract<55:48>(v6229)
  t312 = extract<47:40>(v6229)
  t313 = extract<39:32>(v6229)
  t314 = extract<31:24>(v6229)
  t315 = extract<23:16>(v6229)
  t316 = extract<15:8>(v6229)
  t317 = extract<63:56>(v6227)
  t318 = extract<55:48>(v6227)
  t319 = extract<47:40>(v6227)
  t320 = extract<39:32>(v6227)
  t321 = extract<63:56>(v6353)
  t322 = extract<55:48>(v6353)
  t323 = extract<47:40>(v6353)
  t324 = extract<39:32>(v6353)
  t325 = extract<63:56>(v6375)
  t326 = extract<55:48>(v6375)
  t327 = extract<47:40>(v6375)
  t328 = extract<39:32>(v6375)
  t329 = extract<31:24>(v6375)
  t330 = extract<23:16>(v6375)
  t331 = extract<15:8>(v6375)
  t332 = extract<63:56>(v6419)
  t333 = extract<55:48>(v6419)
  t334 = extract<47:40>(v6419)
  t335 = extract<39:32>(v6419)
  t336 = extract<31:24>(v6419)
  t337 = extract<23:16>(v6419)
  t338 = extract<15:8>(v6419)
  t339 = extract<63:56>(v6452)
  t340 = extract<55:48>(v6452)
  t341 = extract<47:40>(v6452)
  t342 = extract<39:32>(v6452)
  t343 = extract<31:24>(v6452)
  t344 = extract<23:16>(v6452)
  t345 = extract<15:8>(v6452)
  t346 = extract<63:56>(v6487)
  t347 = extract<55:48>(v6487)
  t348 = extract<47:40>(v6487)
  t349 = extract<39:32>(v6487)
  t350 = extract<31:24>(v6487)
  t351 = extract<23:16>(v6487)
  t352 = extract<15:8>(v6487)
  t353 = zext<?>(v6599)
  t354 = extract<31:0>(v6735)
  t355 = (v6717 - v6708)
  t356 = (extract<31:0>(v6735) + zext<?>(v6754))
  t357 = (v6717 - v6769)
  t358 = (v6760 - (v6744 + zext<?>(v6778)))
  t359 = extract<31:0>(v6841)
  t360 = (extract<31:0>(v6841) + zext<?>(v6867))
  t361 = (v6832 - v6882)
  t362 = (v6873 - (v6857 + zext<?>(v6891)))
  t363 = extract<63:56>(v6952)
  t364 = extract<55:48>(v6952)
  t365 = extract<47:40>(v6952)
  t366 = extract<39:32>(v6952)
  t367 = extract<31:24>(v6952)
  t368 = extract<23:16>(v6952)
  t369 = extract<15:8>(v6952)
  t370 = extract<63:56>(v7058)
  t371 = extract<55:48>(v7058)
  t372 = extract<47:40>(v7058)
  t373 = extract<39:32>(v7058)
  t374 = extract<31:24>(v7058)
  t375 = extract<23:16>(v7058)
  t376 = extract<15:8>(v7058)
  t377 = extract<63:56>(v7093)
  t378 = extract<55:48>(v7093)
  t379 = extract<47:40>(v7093)
  t380 = extract<39:32>(v7093)
  t381 = extract<31:24>(v7093)
  t382 = extract<23:16>(v7093)
  t383 = extract<15:8>(v7093)
  t384 = extract<63:56>(v7146)
  t385 = extract<55:48>(v7146)
  t386 = extract<47:40>(v7146)
  t387 = extract<39:32>(v7146)
  t388 = extract<31:24>(v7146)
  t389 = extract<23:16>(v7146)
  t390 = extract<15:8>(v7146)
  t391 = ~(extract<7:0>(v2820))
  t392 = zext<?>(v7220)
  t393 = (v7221 & 0x1)
  t394 = extract<63:56>(v7170)
  t395 = extract<55:48>(v7170)
  t396 = extract<47:40>(v7170)
  t397 = extract<39:32>(v7170)
  t398 = extract<31:24>(v7170)
  t399 = extract<23:16>(v7170)
  t400 = extract<15:8>(v7170)
  t401 = extract<63:56>(v7324)
  t402 = extract<55:48>(v7324)
  t403 = extract<47:40>(v7324)
  t404 = extract<39:32>(v7324)
  t405 = extract<31:24>(v7324)
  t406 = extract<23:16>(v7324)
  t407 = extract<15:8>(v7324)
  t408 = extract<63:56>(v7711)
  t409 = extract<55:48>(v7711)
  t410 = extract<47:40>(v7711)
  t411 = extract<39:32>(v7711)
  t412 = extract<31:24>(v7711)
  t413 = extract<23:16>(v7711)
  t414 = extract<15:8>(v7711)
  t415 = extract<63:56>(v7719)
  t416 = extract<55:48>(v7719)
  t417 = extract<47:40>(v7719)
  t418 = extract<39:32>(v7719)
  t419 = extract<31:24>(v7719)
  t420 = extract<23:16>(v7719)
  t421 = extract<15:8>(v7719)
  t422 = extract<63:56>(v7751)
  t423 = extract<55:48>(v7751)
  t424 = extract<47:40>(v7751)
  t425 = extract<39:32>(v7751)
  t426 = extract<31:24>(v7751)
  t427 = extract<23:16>(v7751)
  t428 = extract<15:8>(v7751)
  t429 = extract<63:56>(v7749)
  t430 = extract<55:48>(v7749)
  t431 = extract<47:40>(v7749)
  t432 = extract<39:32>(v7749)
  t433 = extract<31:24>(v7749)
  t434 = extract<23:16>(v7749)
  t435 = extract<15:8>(v7749)
  t436 = extract<7:0>(v7897)
  t437 = (0x2 * extract<7:0>(v7897))
  t438 = (0x3 * extract<7:0>(v7897))
  t439 = (0x4 * extract<7:0>(v7897))
  t440 = (0x5 * extract<7:0>(v7897))
  t441 = (0x6 * extract<7:0>(v7897))
  t442 = (0x7 * extract<7:0>(v7897))
  t443 = (0x8 * extract<7:0>(v7897))
  t444 = (0x9 * extract<7:0>(v7897))
  t445 = (0xa * extract<7:0>(v7897))
  t446 = (0xb * extract<7:0>(v7897))
  t447 = (0xc * extract<7:0>(v7897))
  t448 = (0xd * extract<7:0>(v7897))
  t449 = (0xe * extract<7:0>(v7897))
  t450 = (0xf * extract<7:0>(v7897))
  t451 = (0x10 * extract<7:0>(v7897))
  t452 = (0x11 * extract<7:0>(v7897))
  t453 = (0x12 * extract<7:0>(v7897))
  t454 = (0x13 * extract<7:0>(v7897))
  t455 = (0x14 * extract<7:0>(v7897))
  t456 = (0x15 * extract<7:0>(v7897))
  t457 = (0x16 * extract<7:0>(v7897))
  t458 = (0x17 * extract<7:0>(v7897))
  t459 = (0x18 * extract<7:0>(v7897))
  t460 = (0x19 * extract<7:0>(v7897))
  t461 = (0x1a * extract<7:0>(v7897))
  t462 = (0x1b * extract<7:0>(v7897))
  t463 = (0x1c * extract<7:0>(v7897))
  t464 = (0x1d * extract<7:0>(v7897))
  t465 = (0x1e * extract<7:0>(v7897))
  t466 = (0x1f * extract<7:0>(v7897))
  t467 = (0x20 * extract<7:0>(v7897))
  t468 = (0x21 * extract<7:0>(v7897))
  t469 = (0x22 * extract<7:0>(v7897))
  t470 = (0x23 * extract<7:0>(v7897))
  t471 = (0x24 * extract<7:0>(v7897))
  t472 = (0x25 * extract<7:0>(v7897))
  t473 = (0x26 * extract<7:0>(v7897))
  t474 = (0x27 * extract<7:0>(v7897))
  t475 = (0x28 * extract<7:0>(v7897))
  t476 = (0x29 * extract<7:0>(v7897))
  t477 = (0x2a * extract<7:0>(v7897))
  t478 = (0x2b * extract<7:0>(v7897))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14157887f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14276c14c: mov rbp, rsp
    rbp = v2770;

    // 0x14276c156: mov r10, r12
    r10 = v2673;

    // 0x14276c159: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14276c161: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14276c170: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14276c185: shr eax, 0x1f
    rax = t1;

    // 0x14276c1a3: imul r9, rax
    r9 = t2;

    // 0x14276c1ca: mov r14, rdx
    r14 = v2885;

    // 0x14276c1d4: mov r12, rcx
    r12 = v2889;

    // 0x14276c1dd: sub r8, r9
    r8 = t3;

    // 0x14276c1e3: add rdi, r9
    rdi = t4;

    // 0x14276c1e6: mov r9, qword ptr [r10]
    r9 = v2710;

    // 0x14276c1f0: imul r8, rdx
    r8 = v2909;

    // 0x14276c1f4: add rdi, r8
    rdi = t5;

    // 0x14276c1fe: mov rdx, qword ptr [r10 + 8]
    rdx = v2048;

    // 0x14276c206: mov rdx, qword ptr [r10 + 0x30]
    rdx = v2050;

    // 0x14276c21c: mov rdx, qword ptr [r10 + 0x50]
    rdx = v2054;

    // 0x14276c227: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x14276c232: mov rdx, qword ptr [r10 + 0xc0]
    rdx = v2390;

    // 0x14276c25c: mov r8, qword ptr [r10 + 0xe8]
    r8 = v2051;

    // 0x14276c26a: mov rdx, qword ptr [r10 + 0xf0]
    rdx = v2406;

    // 0x14276c275: mov r8, qword ptr [r10 + 0x120]
    r8 = v2057;

    // 0x14276c283: mov rdx, qword ptr [r10 + 0x150]
    rdx = v2403;

    // 0x14276c291: mov r8, qword ptr [r10 + 0x158]
    r8 = v2059;

    // 0x14276c2bb: mov r8, qword ptr [r10 + 0x170]
    r8 = v2049;

    // 0x14276c2f5: mov rdx, rax
    rdx = v2821;

    // 0x14276c2f8: imul r10, rax
    r10 = t6;

    // 0x14276c2ff: sub r9, r10
    r9 = t7;

    // 0x14276c305: add r8, r10
    r8 = t8;

    // 0x14276c308: mov rax, r14
    rax = v2887;

    // 0x14276c30b: imul r9, r14
    r9 = v3216;

    // 0x14276c30f: add r8, r9
    r8 = t9;

    // 0x14276c33e: imul r9, rdx
    r9 = t10;

    // 0x14276c345: sub rdi, r9
    rdi = t11;

    // 0x14276c34b: add r8, r9
    r8 = t12;

    // 0x14276c34e: imul rdi, r14
    rdi = v3296;

    // 0x14276c352: add r8, rdi
    r8 = t13;

    // 0x14276c373: imul r10, rdx
    r10 = t14;

    // 0x14276c384: add rdi, r10
    rdi = t15;

    // 0x14276c387: sub rbx, rdi
    rbx = t16;

    // 0x14276c394: add r14, rbx
    r14 = t17;

    // 0x14276c397: imul r14, rax
    r14 = v3384;

    // 0x14276c3d1: sub r9, r10
    r9 = t18;

    // 0x14276c3d4: sub r9, r14
    r9 = t19;

    // 0x14276c3d7: add rdi, rsi
    rdi = t20;

    // 0x14276c3da: add rdi, r14
    rdi = t21;

    // 0x14276c3dd: imul r9, r13
    r9 = v3449;

    // 0x14276c3e1: add rdi, r9
    rdi = t22;

    // 0x14276c3f8: sub r8, rbx
    r8 = v3487;

    // 0x14276c408: imul r9, rax
    r9 = v3515;

    // 0x14276c40c: add r9, rbx
    r9 = v3523;

    // 0x14276c41d: mov rdi, rsi
    rdi = v2794;

    // 0x14276c44d: mov r10, r15
    r10 = v2830;

    // 0x14276c460: imul rbx, rdx
    rbx = t23;

    // 0x14276c46e: add r9, rbx
    r9 = t24;

    // 0x14276c471: imul r8, rax
    r8 = v3577;

    // 0x14276c475: mov r14, rax
    r14 = v3240;

    // 0x14276c478: sub r9, r8
    r9 = t25;

    // 0x14276c485: add r10, r9
    r10 = t26;

    // 0x14276c48b: imul r10, r13
    r10 = v3661;

    // 0x14276c4a2: mov r8, r12
    r8 = v2893;

    // 0x14276c4b8: mov bl, byte ptr [rbp - 0x18]
    rbx = t27;

    // 0x14276c4bb: or bl, r13b
    rbx = t28;

    // 0x14276c4c2: imul r10, r8
    r10 = v3704;

    // 0x14276c4d3: mov r9, qword ptr [r10 + r9]
    r9 = v3527;

    // 0x14276c4eb: mov r10, r12
    r10 = v2893;

    // 0x14276c501: imul rbx, r8
    rbx = v3779;

    // 0x14276c512: mov r9, qword ptr [r10 + r9]
    r9 = v3527;

    // 0x14276c52a: mov r10, r12
    r10 = v2893;

    // 0x14276c540: imul rbx, r8
    rbx = v3843;

    // 0x14276c551: mov r9, qword ptr [r10 + r9]
    r9 = v3527;

    // 0x14276c569: mov r10, r12
    r10 = v2893;

    // 0x14276c57f: imul rbx, r8
    rbx = v3907;

    // 0x14276c590: mov rax, qword ptr [r10 + r9]
    rax = v3527;

    // 0x14276c5a5: mov r10, r12
    r10 = v2893;

    // 0x14276c5bb: imul rbx, r8
    rbx = v3971;

    // 0x14276c5cc: mov r9, qword ptr [r10 + r9]
    r9 = v3527;

    // 0x14276c5e4: mov r10, r12
    r10 = v2893;

    // 0x14276c5f7: imul rbx, r8
    rbx = v4035;

    // 0x14276c60b: mov r8, qword ptr [r8 + r9]
    r8 = v3527;

    // 0x14276c643: imul r9, rdx
    r9 = t29;

    // 0x14276c647: add rax, r9
    rax = t30;

    // 0x14276c64a: imul rax, r13
    rax = v4127;

    // 0x14276c663: mov rbx, rax
    rbx = v4160;

    // 0x14276c686: mov r10, qword ptr [rbp - 0x88]
    r10 = v3034;

    // 0x14276c6b0: imul r8, r14
    r8 = v4248;

    // 0x14276c6da: imul r9, r13
    r9 = v4287;

    // 0x14276c71c: imul rsi, r14
    rsi = v4363;

    // 0x14276c746: imul r9, r13
    r9 = v4402;

    // 0x14276c75a: imul rax, r14
    rax = v4440;

    // 0x14276c771: imul rcx, r13
    rcx = v4462;

    // 0x14276c7ba: imul rdx, r13
    rdx = v4540;

    // 0x14276c7cf: mov rsi, r15
    rsi = v4325;

    // 0x14276c7d2: xor rsi, rax
    rsi = v4589;

    // 0x14276c7d9: mov rcx, rsi
    rcx = v4600;

    // 0x14276c7e0: mov rdx, rsi
    rdx = v4600;

    // 0x14276c7f7: mov r9, r15
    r9 = v4325;

    // 0x14276c7fa: xor r9, rsi
    r9 = v4636;

    // 0x14276c801: mov rcx, r9
    rcx = v4647;

    // 0x14276c808: mov rdi, r9
    rdi = v4647;

    // 0x14276c827: mov rsi, r15
    rsi = v4325;

    // 0x14276c82a: xor rsi, rax
    rsi = v4691;

    // 0x14276c831: mov rcx, rsi
    rcx = v4702;

    // 0x14276c838: mov r10, rsi
    r10 = v4702;

    // 0x14276c863: mov rsi, r15
    rsi = v4325;

    // 0x14276c866: xor rsi, rax
    rsi = v4758;

    // 0x14276c86d: mov rcx, rsi
    rcx = v4769;

    // 0x14276c874: mov r10, rsi
    r10 = v4769;

    // 0x14276c8c5: mov r10, r15
    r10 = v4325;

    // 0x14276c8c8: xor r10, r9
    r10 = v4880;

    // 0x14276c8cf: mov rcx, r10
    rcx = v4891;

    // 0x14276c8d6: mov rbx, r10
    rbx = v4891;

    // 0x14276c908: mov r13, rcx
    r13 = v4962;

    // 0x14276c919: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3937;

    // 0x14276c91d: mov rdx, rdi
    rdx = v4984;

    // 0x14276c927: mov rcx, rdx
    rcx = v4995;

    // 0x14276c92e: mov rax, rdx
    rax = v4995;

    // 0x14276c945: mov rbx, rdi
    rbx = v4984;

    // 0x14276c94f: mov rcx, rbx
    rcx = v5042;

    // 0x14276c956: mov rdx, rbx
    rdx = v5042;

    // 0x14276c97f: mov rbx, r14
    rbx = v3649;

    // 0x14276c992: sub r9, rsi
    r9 = v5136;

    // 0x14276c995: imul r9, rcx
    r9 = v5138;

    // 0x14276c999: mov r13, r9
    r13 = v5146;

    // 0x14276c9ba: mov r10, rdi
    r10 = v4984;

    // 0x14276c9c4: mov rcx, r10
    rcx = v5183;

    // 0x14276c9cb: mov r14, r10
    r14 = v5183;

    // 0x14276ca00: mov r10, rdi
    r10 = v4984;

    // 0x14276ca03: mov r11, rdi
    r11 = v4984;

    // 0x14276ca0d: mov rcx, r10
    rcx = v5265;

    // 0x14276ca14: mov r14, r10
    r14 = v5265;

    // 0x14276ca3c: mov rdi, rcx
    rdi = v5336;

    // 0x14276ca4d: mov r9, r11
    r9 = v5256;

    // 0x14276ca57: mov rcx, r9
    rcx = v5355;

    // 0x14276ca5e: mov r10, r9
    r10 = v5355;

    // 0x14276ca82: add r13, rsi
    r13 = v5150;

    // 0x14276ca85: mov rax, r10
    rax = v5415;

    // 0x14276caaa: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3086;

    // 0x14276caae: mov rsi, rdi
    rsi = v5478;

    // 0x14276cab1: xor rsi, rdx
    rsi = v5476;

    // 0x14276cab8: mov rcx, rsi
    rcx = v5489;

    // 0x14276cabf: mov rax, rsi
    rax = v5489;

    // 0x14276cad6: sub r14, r12
    r14 = v5520;

    // 0x14276caea: mov rsi, rdi
    rsi = v5478;

    // 0x14276caed: xor rsi, rdx
    rsi = v5547;

    // 0x14276caf4: mov rcx, rsi
    rcx = v5558;

    // 0x14276cafb: mov r13, rsi
    r13 = v5558;

    // 0x14276cb0c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2809;

    // 0x14276cb10: mov r9, qword ptr [rbp - 0x68]
    r9 = v3427;

    // 0x14276cb1a: mov r11, r9
    r11 = v5600;

    // 0x14276cb1d: and dl, byte ptr [rbp - 0x90]
    rdx = t31;

    // 0x14276cb30: or cl, dl
    rcx = t32;

    // 0x14276cb32: movzx ecx, cl
    rcx = t33;

    // 0x14276cb39: imul r14, rcx
    r14 = t34;

    // 0x14276cb52: mov r9, rdx
    r9 = v5687;

    // 0x14276cb63: mov rdx, rdi
    rdx = v5478;

    // 0x14276cb66: xor rdx, rax
    rdx = v5702;

    // 0x14276cb6d: mov rcx, rdx
    rcx = v5713;

    // 0x14276cb74: mov rsi, rdx
    rsi = v5713;

    // 0x14276cb7b: shr rsi, cl
    rsi = v5728;

    // 0x14276cba5: mov rdx, rdi
    rdx = v5478;

    // 0x14276cba8: mov r10, rdi
    r10 = v5478;

    // 0x14276cbab: xor rdx, rax
    rdx = v5776;

    // 0x14276cbb2: mov rcx, rdx
    rcx = v5789;

    // 0x14276cbb9: mov rsi, rdx
    rsi = v5789;

    // 0x14276cc06: xor r10, r8
    r10 = v5886;

    // 0x14276cc0d: mov rcx, r10
    rcx = v5895;

    // 0x14276cc14: mov r11, r10
    r11 = v5895;

    // 0x14276cc28: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4493;

    // 0x14276cc2c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4570;

    // 0x14276cc3e: mov rcx, r11
    rcx = v5952;

    // 0x14276cc41: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5433;

    // 0x14276cc48: sub rcx, r12
    rcx = v5963;

    // 0x14276cc4b: sub rcx, r14
    rcx = t35;

    // 0x14276cc58: add r8, rcx
    r8 = t36;

    // 0x14276cc5b: mov rcx, rsi
    rcx = v5961;

    // 0x14276cc65: add rcx, r12
    rcx = v5999;

    // 0x14276cc68: add rcx, r14
    rcx = t37;

    // 0x14276cc74: mov rbx, rax
    rbx = v6025;

    // 0x14276cc85: add rcx, rax
    rcx = t38;

    // 0x14276cc88: add rcx, r8
    rcx = v6051;

    // 0x14276cc8b: mov r10, rcx
    r10 = v6059;

    // 0x14276cc92: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2809;

    // 0x14276cc9e: mov rax, r15
    rax = v4325;

    // 0x14276cca4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2969;

    // 0x14276cca8: sub rcx, rax
    rcx = v6108;

    // 0x14276ccab: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5118;

    // 0x14276ccaf: or rsi, qword ptr [rbp - 0x78]
    rsi = v6118;

    // 0x14276ccb7: or rsi, qword ptr [rbp - 0x60]
    rsi = v6120;

    // 0x14276ccbf: imul rcx, rsi
    rcx = v6110;

    // 0x14276ccc3: mov rsi, rcx
    rsi = v6156;

    // 0x14276ccc8: mov r14, rdi
    r14 = v6080;

    // 0x14276ccd1: mov r8, r15
    r8 = v4325;

    // 0x14276ccd7: sub r8, rax
    r8 = v6183;

    // 0x14276ccda: add rax, rsi
    rax = v6160;

    // 0x14276ccdd: sub r8, rsi
    r8 = t39;

    // 0x14276cce0: mov rcx, rbx
    rcx = v6036;

    // 0x14276cce3: or rcx, qword ptr [rbp - 0x70]
    rcx = v5646;

    // 0x14276cce7: imul r8, rcx
    r8 = t40;

    // 0x14276cceb: mov r13, rcx
    r13 = v6216;

    // 0x14276ccee: add r8, rax
    r8 = t41;

    // 0x14276ccf1: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3008;

    // 0x14276ccf8: mov rcx, rsi
    rcx = v6237;

    // 0x14276ccfb: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2982;

    // 0x14276cd02: sub rcx, rdi
    rcx = t42;

    // 0x14276cd05: mov rax, qword ptr [rbp - 0xb8]
    rax = v4940;

    // 0x14276cd13: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2792;

    // 0x14276cd23: setne r8b
    r8 = t43;

    // 0x14276cd27: mov r10b, byte ptr [rbp - 3]
    r10 = t44;

    // 0x14276cd2b: or r10b, byte ptr [rbp - 4]
    r10 = t44;

    // 0x14276cd48: and r8b, al
    r8 = t45;

    // 0x14276cd53: or r8, r13
    r8 = v6227;

    // 0x14276cd5a: imul rcx, r8
    rcx = t46;

    // 0x14276cd5e: add rcx, rdi
    rcx = t47;

    // 0x14276cd66: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2995;

    // 0x14276cd6d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4001;

    // 0x14276cd77: mov rbx, rax
    rbx = v6331;

    // 0x14276cd7a: or rbx, r13
    rbx = v6227;

    // 0x14276cd7d: imul rcx, rbx
    rcx = t48;

    // 0x14276cd81: add rcx, rdi
    rcx = t49;

    // 0x14276cd89: mov rcx, rsi
    rcx = v6237;

    // 0x14276cd8c: sub rcx, r15
    rcx = v6438;

    // 0x14276cd8f: imul rcx, rbx
    rcx = t50;

    // 0x14276cd93: add rcx, r15
    rcx = v6448;

    // 0x14276cd9b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3021;

    // 0x14276cd9f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3937;

    // 0x14276cda3: sub rcx, rsi
    rcx = t51;

    // 0x14276cda6: imul rcx, rbx
    rcx = t52;

    // 0x14276cdaa: add rcx, rsi
    rcx = t53;

    // 0x14276cdb7: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3060;

    // 0x14276cdbe: sub rsi, r8
    rsi = v6499;

    // 0x14276cdca: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3047;

    // 0x14276cdd1: sbb rdi, r13
    rdi = v6522;

    // 0x14276cddf: mov r10, qword ptr [rbp - 0x68]
    r10 = v3427;

    // 0x14276cde9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5687;

    // 0x14276cdfa: movzx ecx, byte ptr [rbp - 2]
    rcx = t54;

    // 0x14276cdfe: or rcx, r10
    rcx = t55;

    // 0x14276ce01: or rdx, rcx
    rdx = v6603;

    // 0x14276ce04: or rax, rdx
    rax = v6610;

    // 0x14276ce07: mov rcx, rdi
    rcx = v6524;

    // 0x14276ce11: add rdx, rcx
    rdx = v6626;

    // 0x14276ce14: add rax, r8
    rax = v6497;

    // 0x14276ce2a: mov rdx, r15
    rdx = v4325;

    // 0x14276ce2d: mov r14, qword ptr [rbp - 0x130]
    r14 = v3112;

    // 0x14276ce34: or rdx, r14
    rdx = v6683;

    // 0x14276ce37: lea r10, [r15 + r14]
    r10 = v6683;

    // 0x14276ce3b: mov r9, r10
    r9 = v6692;

    // 0x14276ce3e: sub r9, rdx
    r9 = t56;

    // 0x14276ce4b: mov r8, r14
    r8 = v6683;

    // 0x14276ce4e: and r8, rcx
    r8 = t57;

    // 0x14276ce51: mov rdi, r10
    rdi = v6692;

    // 0x14276ce54: and rdi, rcx
    rdi = t58;

    // 0x14276ce57: mov rdx, r15
    rdx = v4325;

    // 0x14276ce5e: mov rax, r14
    rax = v6683;

    // 0x14276ce61: shr rax, 0x24
    rax = t59;

    // 0x14276ce67: or esi, eax
    rsi = t60;

    // 0x14276ce6c: adc edx, eax
    rdx = t61;

    // 0x14276ce6e: and rcx, r9
    rcx = t62;

    // 0x14276ce74: sbb edx, esi
    rdx = t63;

    // 0x14276ce76: shl rdx, 0x24
    rdx = t64;

    // 0x14276ce7a: or rdx, rcx
    rdx = t65;

    // 0x14276ce7d: mov r8, qword ptr [rbp - 0x138]
    r8 = v3073;

    // 0x14276ce84: sub r8, rdx
    r8 = t66;

    // 0x14276ce87: imul r8, qword ptr [rbp - 0x30]
    r8 = v6809;

    // 0x14276ce96: mov rcx, r15
    rcx = v4325;

    // 0x14276ce9c: and r10, rax
    r10 = t67;

    // 0x14276ce9f: mov rsi, r14
    rsi = v6683;

    // 0x14276cea2: shr rsi, 0x22
    rsi = t68;

    // 0x14276cead: or edi, esi
    rdi = t69;

    // 0x14276ceb2: adc r15d, esi
    r15 = t70;

    // 0x14276ceb5: and r9, rax
    r9 = t71;

    // 0x14276cebb: sbb r15d, edi
    r15 = t72;

    // 0x14276cebe: shl r15, 0x22
    r15 = t73;

    // 0x14276cec2: or r15, r9
    r15 = t74;

    // 0x14276cec5: mov rax, r15
    rax = v6913;

    // 0x14276cec8: sub rax, rdx
    rax = t75;

    // 0x14276cecb: sub rax, r8
    rax = t76;

    // 0x14276cece: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6227;

    // 0x14276ced2: imul rax, rdi
    rax = t77;

    // 0x14276ced6: add rax, r8
    rax = t78;

    // 0x14276ced9: add rax, rdx
    rax = t79;

    // 0x14276cee4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3431;

    // 0x14276ceeb: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3086;

    // 0x14276ceef: sub rdx, rcx
    rdx = v6973;

    // 0x14276cef2: mov rax, qword ptr [rbp - 0x90]
    rax = v3202;

    // 0x14276cef9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5624;

    // 0x14276cf00: or rsi, rax
    rsi = t80;

    // 0x14276cf03: mov r9, qword ptr [rbp - 0x28]
    r9 = v6025;

    // 0x14276cf07: or rsi, r9
    rsi = v6987;

    // 0x14276cf0a: mov r10, qword ptr [rbp - 0x50]
    r10 = v6120;

    // 0x14276cf0e: or rsi, r10
    rsi = t81;

    // 0x14276cf11: or rsi, qword ptr [rbp - 0x60]
    rsi = v7005;

    // 0x14276cf19: add rsi, rcx
    rsi = v6971;

    // 0x14276cf24: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2796;

    // 0x14276cf2b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4065;

    // 0x14276cf32: sub rcx, rdx
    rcx = t82;

    // 0x14276cf35: imul rcx, rbx
    rcx = t83;

    // 0x14276cf39: add rcx, rdx
    rcx = t84;

    // 0x14276cf44: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3099;

    // 0x14276cf4b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3809;

    // 0x14276cf52: sub rcx, rdx
    rcx = t85;

    // 0x14276cf55: imul rcx, rbx
    rcx = t86;

    // 0x14276cf59: add rcx, rdx
    rcx = t87;

    // 0x14276cf64: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3745;

    // 0x14276cf6b: sub rcx, r14
    rcx = t88;

    // 0x14276cf6e: imul rcx, r10
    rcx = v7114;

    // 0x14276cf72: add rcx, r14
    rcx = t89;

    // 0x14276cf75: sub r15, rcx
    r15 = t90;

    // 0x14276cf78: imul r15, rdi
    r15 = t91;

    // 0x14276cf7c: add r15, rcx
    r15 = t92;

    // 0x14276cf7f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3125;

    // 0x14276cf86: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3873;

    // 0x14276cf8d: sub rsi, rcx
    rsi = t93;

    // 0x14276cf90: imul rsi, rbx
    rsi = t94;

    // 0x14276cf94: add rsi, rcx
    rsi = t95;

    // 0x14276cf97: mov r8, qword ptr [rbp - 0x150]
    r8 = v3151;

    // 0x14276cf9e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6497;

    // 0x14276cfa2: sub rdx, r8
    rdx = v7180;

    // 0x14276cfa5: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3138;

    // 0x14276cfac: sbb r13, rdi
    r13 = v6520;

    // 0x14276cfb7: not al
    rax = t96;

    // 0x14276cfb9: or al, byte ptr [rbp - 7]
    rax = t96;

    // 0x14276cfbc: movzx ecx, al
    rcx = t97;

    // 0x14276cfbf: and ecx, dword ptr [rbp - 0x10]
    rcx = t98;

    // 0x14276cfc2: or ecx, dword ptr [rbp - 0x40]
    rcx = t98;

    // 0x14276cfc9: mov rax, rdx
    rax = v7182;

    // 0x14276cfcf: or rdx, r13
    rdx = v7239;

    // 0x14276cfd2: add rax, r8
    rax = v7178;

    // 0x14276cff0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5871;

    // 0x14276cff7: mov rax, rsi
    rax = v7306;

    // 0x14276cffa: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3164;

    // 0x14276d001: sub rax, rcx
    rax = t99;

    // 0x14276d004: imul rax, qword ptr [rbp - 0x18]
    rax = t100;

    // 0x14276d009: add rax, rcx
    rax = t101;

    // 0x14276d014: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2933;

    // 0x14276d01b: mov rax, rsi
    rax = v7306;

    // 0x14276d021: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4825;

    // 0x14276d02b: mov rcx, rax
    rcx = v7357;

    // 0x14276d03b: imul rax, r10
    rax = v7369;

    // 0x14276d069: add rax, rcx
    rax = v7433;

    // 0x14276d0ad: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3034;

    // 0x14276d0c4: add rcx, rax
    rcx = v7512;

    // 0x14276d0e0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4962;

    // 0x14276d100: add rcx, rax
    rcx = v7561;

    // 0x14276d103: imul rcx, r10
    rcx = v7563;

    // 0x14276d117: imul rdx, qword ptr [rbp - 0x70]
    rdx = t102;

    // 0x14276d11c: sub rax, rdx
    rax = t103;

    // 0x14276d129: add rsi, rax
    rsi = t104;

    // 0x14276d130: mov rax, r8
    rax = v7551;

    // 0x14276d133: add rax, rdi
    rax = v7500;

    // 0x14276d139: add rax, rdx
    rax = t105;

    // 0x14276d13c: add rax, rsi
    rax = v7637;

    // 0x14276d13f: mov rcx, rax
    rcx = v7645;

    // 0x14276d14c: add rax, rcx
    rax = t106;

    // 0x14276d14f: add rax, qword ptr [rbp - 0x58]
    rax = t107;

    // 0x14276d15a: pop rbp
    rbp = v2057;

    // 0x1403a9173: mov rsp, r12
    rsp = v6260;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6229;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6375;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6419;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6452;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6487;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6952;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7023;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7058;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7093;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7146;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7170;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7324;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7705;

    // 0x14014ff7b: mov rax, rcx
    rax = v7699;

    // 0x14014ff88: mov r10, rsi
    r10 = v7833;

    // 0x14014ff8b: imul r10, r8
    r10 = t108;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7841;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t109;

    // 0x14014ff96: mov rcx, r10
    rcx = v7841;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t110;

    // 0x14014ff9d: shr rbx, cl
    rbx = t111;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7755;

    // 0x14014ffa3: xor rbx, r10
    rbx = t112;

    // 0x14014ffa6: imul rbx, r8
    rbx = t113;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t114;

    // 0x14014ffad: shl rax, 0x30
    rax = t115;

    // 0x14014ffb1: or rax, r9
    rax = t116;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t117;

    // 0x14014ffc9: neg rcx
    rcx = t118;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t119;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t120;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t121;

    // 0x14014fff8: imul rdx, rbx
    rdx = t122;

    // 0x140150003: sub r9, rdx
    r9 = t123;

    // 0x140150006: mov rdx, rax
    rdx = v7897;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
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
    *(uint8_t*)0x7fff001fee77 = t131;
    *(uint8_t*)0x7fff001fee76 = t132;
    *(uint8_t*)0x7fff001fee75 = t133;
    *(uint8_t*)0x7fff001fee74 = t134;
    *(uint8_t*)0x7fff001fee73 = t135;
    *(uint8_t*)0x7fff001fee72 = t136;
    *(uint8_t*)0x7fff001fee71 = t137;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t138;
    *(uint8_t*)0x7fff001fee96 = t139;
    *(uint8_t*)0x7fff001fee95 = t140;
    *(uint8_t*)0x7fff001fee94 = t141;
    *(uint8_t*)0x7fff001fee93 = t142;
    *(uint8_t*)0x7fff001fee92 = t143;
    *(uint8_t*)0x7fff001fee91 = t144;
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
    *(uint8_t*)0x7fff001feecf = t145;
    *(uint8_t*)0x7fff001feece = t146;
    *(uint8_t*)0x7fff001feecd = t147;
    *(uint8_t*)0x7fff001feecc = t148;
    *(uint8_t*)0x7fff001feecb = t149;
    *(uint8_t*)0x7fff001feeca = t150;
    *(uint8_t*)0x7fff001feec9 = t151;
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
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t159;
    *(uint8_t*)0x7fff001fef2e = t160;
    *(uint8_t*)0x7fff001fef2d = t161;
    *(uint8_t*)0x7fff001fef2c = t162;
    *(uint8_t*)0x7fff001fef2b = t163;
    *(uint8_t*)0x7fff001fef2a = t164;
    *(uint8_t*)0x7fff001fef29 = t165;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t166;
    *(uint8_t*)0x7fff001fef3e = t167;
    *(uint8_t*)0x7fff001fef3d = t168;
    *(uint8_t*)0x7fff001fef3c = t169;
    *(uint8_t*)0x7fff001fef3b = t170;
    *(uint8_t*)0x7fff001fef3a = t171;
    *(uint8_t*)0x7fff001fef39 = t172;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t173;
    *(uint8_t*)0x7fff001fef46 = t174;
    *(uint8_t*)0x7fff001fef45 = t175;
    *(uint8_t*)0x7fff001fef44 = t176;
    *(uint8_t*)0x7fff001fef43 = t177;
    *(uint8_t*)0x7fff001fef42 = t178;
    *(uint8_t*)0x7fff001fef41 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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
    *(uint8_t*)0x7fff001fef97 = t187;
    *(uint8_t*)0x7fff001fef96 = t188;
    *(uint8_t*)0x7fff001fef95 = t189;
    *(uint8_t*)0x7fff001fef94 = t190;
    *(uint8_t*)0x7fff001fef93 = t191;
    *(uint8_t*)0x7fff001fef92 = t192;
    *(uint8_t*)0x7fff001fef91 = t193;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t194;
    *(uint8_t*)0x7fff001fef9e = t195;
    *(uint8_t*)0x7fff001fef9d = t196;
    *(uint8_t*)0x7fff001fef9c = t197;
    *(uint8_t*)0x7fff001fef9b = t198;
    *(uint8_t*)0x7fff001fef9a = t199;
    *(uint8_t*)0x7fff001fef99 = t200;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t201;
    *(uint8_t*)0x7fff001fefb6 = t202;
    *(uint8_t*)0x7fff001fefb5 = t203;
    *(uint8_t*)0x7fff001fefb4 = t204;
    *(uint8_t*)0x7fff001fefb3 = t205;
    *(uint8_t*)0x7fff001fefb2 = t206;
    *(uint8_t*)0x7fff001fefb1 = t207;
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

    // 0x140427c3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141578890: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415788a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14276c14b: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14276c169: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t208;
    *(uint8_t*)0x7fff001fecd6 = t209;
    *(uint8_t*)0x7fff001fecd5 = t210;
    *(uint8_t*)0x7fff001fecd4 = t211;
    *(uint8_t*)0x7fff001fecd3 = t212;
    *(uint8_t*)0x7fff001fecd2 = t213;
    *(uint8_t*)0x7fff001fecd1 = t214;
    *(uint64_t*)0x7fff001fecd0 = v2796;

    // 0x14276c185: shr eax, 0x1f
    *(bytes<0>*)<sym> = t215;

    // 0x14276c1b1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa3845b4570677f73;

    // 0x14276c1c4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa3845b4570677f74;

    // 0x14276c1e9: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xb0;
    *(uint8_t*)0x7fff001fed9e = 0x15;
    *(uint8_t*)0x7fff001fed9d = 0x26;
    *(uint8_t*)0x7fff001fed9c = 0x62;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0xf1;
    *(uint8_t*)0x7fff001fed99 = 0x3;
    *(uint64_t*)0x7fff001fed98 = v2933;

    // 0x14276c1f7: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14276c202: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t216;
    *(uint8_t*)0x7fff001fee06 = t217;
    *(uint8_t*)0x7fff001fee05 = t218;
    *(uint8_t*)0x7fff001fee04 = t219;
    *(uint8_t*)0x7fff001fee03 = t220;
    *(uint8_t*)0x7fff001fee02 = t221;
    *(uint8_t*)0x7fff001fee01 = t222;
    *(uint64_t*)0x7fff001fee00 = v2969;

    // 0x14276c20a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t223;
    *(uint8_t*)0x7fff001fed3e = t224;
    *(uint8_t*)0x7fff001fed3d = t225;
    *(uint8_t*)0x7fff001fed3c = t226;
    *(uint8_t*)0x7fff001fed3b = t227;
    *(uint8_t*)0x7fff001fed3a = t228;
    *(uint8_t*)0x7fff001fed39 = t229;
    *(uint64_t*)0x7fff001fed38 = v2982;

    // 0x14276c215: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v2995;

    // 0x14276c220: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t230;
    *(uint8_t*)0x7fff001fed4e = t231;
    *(uint8_t*)0x7fff001fed4d = t232;
    *(uint8_t*)0x7fff001fed4c = t233;
    *(uint8_t*)0x7fff001fed4b = t234;
    *(uint8_t*)0x7fff001fed4a = t235;
    *(uint8_t*)0x7fff001fed49 = t236;
    *(uint64_t*)0x7fff001fed48 = v3008;

    // 0x14276c22e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t237;
    *(uint8_t*)0x7fff001fedfe = t238;
    *(uint8_t*)0x7fff001fedfd = t239;
    *(uint8_t*)0x7fff001fedfc = t240;
    *(uint8_t*)0x7fff001fedfb = t241;
    *(uint8_t*)0x7fff001fedfa = t242;
    *(uint8_t*)0x7fff001fedf9 = t243;
    *(uint64_t*)0x7fff001fedf8 = v3021;

    // 0x14276c239: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3034;

    // 0x14276c247: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3047;

    // 0x14276c255: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3060;

    // 0x14276c263: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t244;
    *(uint8_t*)0x7fff001fecfe = t245;
    *(uint8_t*)0x7fff001fecfd = t246;
    *(uint8_t*)0x7fff001fecfc = t247;
    *(uint8_t*)0x7fff001fecfb = t248;
    *(uint8_t*)0x7fff001fecfa = t249;
    *(uint8_t*)0x7fff001fecf9 = t250;
    *(uint64_t*)0x7fff001fecf8 = v3073;

    // 0x14276c271: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3086;

    // 0x14276c27c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t251;
    *(uint8_t*)0x7fff001fecf6 = t252;
    *(uint8_t*)0x7fff001fecf5 = t253;
    *(uint8_t*)0x7fff001fecf4 = t254;
    *(uint8_t*)0x7fff001fecf3 = t255;
    *(uint8_t*)0x7fff001fecf2 = t256;
    *(uint8_t*)0x7fff001fecf1 = t257;
    *(uint64_t*)0x7fff001fecf0 = v3099;

    // 0x14276c28a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t258;
    *(uint8_t*)0x7fff001fed06 = t259;
    *(uint8_t*)0x7fff001fed05 = t260;
    *(uint8_t*)0x7fff001fed04 = t261;
    *(uint8_t*)0x7fff001fed03 = t262;
    *(uint8_t*)0x7fff001fed02 = t263;
    *(uint8_t*)0x7fff001fed01 = t264;
    *(uint64_t*)0x7fff001fed00 = v3112;

    // 0x14276c298: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t265;
    *(uint8_t*)0x7fff001fecee = t266;
    *(uint8_t*)0x7fff001feced = t267;
    *(uint8_t*)0x7fff001fecec = t268;
    *(uint8_t*)0x7fff001feceb = t269;
    *(uint8_t*)0x7fff001fecea = t270;
    *(uint8_t*)0x7fff001fece9 = t271;
    *(uint64_t*)0x7fff001fece8 = v3125;

    // 0x14276c2a6: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3138;

    // 0x14276c2b4: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3151;

    // 0x14276c2c2: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t272;
    *(uint8_t*)0x7fff001fecce = t273;
    *(uint8_t*)0x7fff001feccd = t274;
    *(uint8_t*)0x7fff001feccc = t275;
    *(uint8_t*)0x7fff001feccb = t276;
    *(uint8_t*)0x7fff001fecca = t277;
    *(uint8_t*)0x7fff001fecc9 = t278;
    *(uint64_t*)0x7fff001fecc8 = v3164;

    // 0x14276c31c: mov dword ptr [r9 + r8], edi
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14276c3a5: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x5c5ff32a2818dc1b;

    // 0x14276c3a8: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14276c3b9: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x5c5ff32a2818dc1c;

    // 0x14276c3f1: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3431;

    // 0x14276c419: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001feca7 = 0x8d;
    *(uint8_t*)0x7fff001feca6 = 0xdf;
    *(uint8_t*)0x7fff001feca5 = 0x3;
    *(uint8_t*)0x7fff001feca4 = 0x9c;
    *(uint8_t*)0x7fff001feca3 = 0xa1;
    *(uint8_t*)0x7fff001feca2 = 0xed;
    *(uint8_t*)0x7fff001feca1 = 0x25;
    *(uint64_t*)0x7fff001feca0 = v3527;

    // 0x14276c464: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t279;
    *(uint8_t*)0x7fff001feda6 = t280;
    *(uint8_t*)0x7fff001feda5 = t281;
    *(uint8_t*)0x7fff001feda4 = t282;
    *(uint8_t*)0x7fff001feda3 = t283;
    *(uint8_t*)0x7fff001feda2 = t284;
    *(uint8_t*)0x7fff001feda1 = t285;
    *(uint64_t*)0x7fff001feda0 = v3202;

    // 0x14276c4d7: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x8d;
    *(uint8_t*)0x7fff001fed2e = 0xdf;
    *(uint8_t*)0x7fff001fed2d = 0x3;
    *(uint8_t*)0x7fff001fed2c = 0x9c;
    *(uint8_t*)0x7fff001fed2b = 0xa1;
    *(uint8_t*)0x7fff001fed2a = 0xed;
    *(uint8_t*)0x7fff001fed29 = 0x25;
    *(uint64_t*)0x7fff001fed28 = v3745;

    // 0x14276c516: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x8d;
    *(uint8_t*)0x7fff001fed46 = 0xdf;
    *(uint8_t*)0x7fff001fed45 = 0x3;
    *(uint8_t*)0x7fff001fed44 = 0x9c;
    *(uint8_t*)0x7fff001fed43 = 0xa1;
    *(uint8_t*)0x7fff001fed42 = 0xed;
    *(uint8_t*)0x7fff001fed41 = 0x25;
    *(uint64_t*)0x7fff001fed40 = v3809;

    // 0x14276c555: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x8d;
    *(uint8_t*)0x7fff001fed36 = 0xdf;
    *(uint8_t*)0x7fff001fed35 = 0x3;
    *(uint8_t*)0x7fff001fed34 = 0x9c;
    *(uint8_t*)0x7fff001fed33 = 0xa1;
    *(uint8_t*)0x7fff001fed32 = 0xed;
    *(uint8_t*)0x7fff001fed31 = 0x25;
    *(uint64_t*)0x7fff001fed30 = v3873;

    // 0x14276c594: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3937;

    // 0x14276c5d0: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x8d;
    *(uint8_t*)0x7fff001fed5e = 0xdf;
    *(uint8_t*)0x7fff001fed5d = 0x3;
    *(uint8_t*)0x7fff001fed5c = 0x9c;
    *(uint8_t*)0x7fff001fed5b = 0xa1;
    *(uint8_t*)0x7fff001fed5a = 0xed;
    *(uint8_t*)0x7fff001fed59 = 0x25;
    *(uint64_t*)0x7fff001fed58 = v4001;

    // 0x14276c60f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x8d;
    *(uint8_t*)0x7fff001fed56 = 0xdf;
    *(uint8_t*)0x7fff001fed55 = 0x3;
    *(uint8_t*)0x7fff001fed54 = 0x9c;
    *(uint8_t*)0x7fff001fed53 = 0xa1;
    *(uint8_t*)0x7fff001fed52 = 0xed;
    *(uint8_t*)0x7fff001fed51 = 0x25;
    *(uint64_t*)0x7fff001fed50 = v4065;

    // 0x14276c64e: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint128_t*)0x7fff001ff051 = 0x0;

    // 0x14276c775: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3427;

    // 0x14276c77c: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4493;

    // 0x14276c7c1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4570;

    // 0x14276c898: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x37;
    *(uint8_t*)0x7fff001fed66 = 0xcd;
    *(uint8_t*)0x7fff001fed65 = 0x59;
    *(uint8_t*)0x7fff001fed64 = 0xf5;
    *(uint8_t*)0x7fff001fed63 = 0xd7;
    *(uint8_t*)0x7fff001fed62 = 0xca;
    *(uint8_t*)0x7fff001fed61 = 0x75;
    *(uint64_t*)0x7fff001fed60 = v4825;

    // 0x14276c8b1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x7c;
    *(uint8_t*)0x7fff001fed76 = 0x37;
    *(uint8_t*)0x7fff001fed75 = 0xfb;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xea;
    *(uint8_t*)0x7fff001fed72 = 0x4f;
    *(uint8_t*)0x7fff001fed71 = 0xfb;
    *(uint64_t*)0x7fff001fed70 = v4860;

    // 0x14276c8f7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xc7;
    *(uint8_t*)0x7fff001fed7e = 0x7f;
    *(uint8_t*)0x7fff001fed7d = 0x97;
    *(uint8_t*)0x7fff001fed7c = 0xa2;
    *(uint8_t*)0x7fff001fed7b = 0xf;
    *(uint8_t*)0x7fff001fed7a = 0x5e;
    *(uint8_t*)0x7fff001fed79 = 0x5e;
    *(uint64_t*)0x7fff001fed78 = v4940;

    // 0x14276c90b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4962;

    // 0x14276c96f: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xe1;
    *(uint8_t*)0x7fff001fedee = 0xc6;
    *(uint8_t*)0x7fff001feded = 0x70;
    *(uint8_t*)0x7fff001fedec = 0x72;
    *(uint8_t*)0x7fff001fedeb = 0x9f;
    *(uint8_t*)0x7fff001fedea = 0x31;
    *(uint8_t*)0x7fff001fede9 = 0x94;
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x14276c979: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0xd8;

    // 0x14276c984: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5118;

    // 0x14276c9ac: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14276c9ec: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14276ca36: cmp r14, rax
    *(bytes<0>*)<sym> = 0x93808d969389f3e8;

    // 0x14276ca3f: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14276ca6d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5386;

    // 0x14276ca7b: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xaa;
    *(uint8_t*)0x7fff001fed6e = 0xe1;
    *(uint8_t*)0x7fff001fed6d = 0xa7;
    *(uint8_t*)0x7fff001fed6c = 0x9c;
    *(uint8_t*)0x7fff001fed6b = 0x2f;
    *(uint8_t*)0x7fff001fed6a = 0x23;
    *(uint8_t*)0x7fff001fed69 = 0x57;
    *(uint64_t*)0x7fff001fed68 = v5415;

    // 0x14276ca8b: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v5433;

    // 0x14276cb23: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t286;
    *(uint8_t*)0x7fff001fee2e = t286;

    // 0x14276cb29: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5624;

    // 0x14276cb32: movzx ecx, cl
    *(bytes<0>*)<sym> = t287;
    *(bytes<0>*)<sym> = t288;

    // 0x14276cb35: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t289;
    *(uint8_t*)0x7fff001fedc6 = t290;
    *(uint8_t*)0x7fff001fedc5 = t291;
    *(uint8_t*)0x7fff001fedc4 = t292;
    *(uint8_t*)0x7fff001fedc3 = t293;
    *(uint8_t*)0x7fff001fedc2 = t294;
    *(uint8_t*)0x7fff001fedc1 = t295;
    *(uint64_t*)0x7fff001fedc0 = v5646;

    // 0x14276cb4c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4b86fb475cf13fb6;

    // 0x14276cb55: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5687;

    // 0x14276cb92: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5bc21f114fa677c6;

    // 0x14276cb98: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14276cbe1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb85f168353e4cfc;

    // 0x14276cbf2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5871;

    // 0x14276cc30: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5928;

    // 0x14276cc77: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6025;

    // 0x14276cc8e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t296;
    *(uint8_t*)0x7fff001fedde = t297;
    *(uint8_t*)0x7fff001feddd = t298;
    *(uint8_t*)0x7fff001feddc = t299;
    *(uint8_t*)0x7fff001feddb = t300;
    *(uint8_t*)0x7fff001fedda = t301;
    *(uint8_t*)0x7fff001fedd9 = t302;
    *(uint64_t*)0x7fff001fedd8 = v6059;

    // 0x14276ccb3: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6120;

    // 0x14276ccbb: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6138;

    // 0x14276cd1a: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t303;
    *(uint8_t*)0x7fff001fee46 = t304;
    *(uint8_t*)0x7fff001fee45 = t305;
    *(uint8_t*)0x7fff001fee44 = t306;
    *(uint8_t*)0x7fff001fee43 = t307;
    *(uint8_t*)0x7fff001fee42 = t308;
    *(uint8_t*)0x7fff001fee41 = t309;
    *(uint64_t*)0x7fff001fee40 = v6067;

    // 0x14276cd1e: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t310;
    *(uint8_t*)0x7fff001fee4e = t311;
    *(uint8_t*)0x7fff001fee4d = t312;
    *(uint8_t*)0x7fff001fee4c = t313;
    *(uint8_t*)0x7fff001fee4b = t314;
    *(uint8_t*)0x7fff001fee4a = t315;
    *(uint8_t*)0x7fff001fee49 = t316;
    *(uint64_t*)0x7fff001fee48 = v6229;

    // 0x14276cd4f: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t317;
    *(uint8_t*)0x7fff001fee16 = t318;
    *(uint8_t*)0x7fff001fee15 = t319;
    *(uint8_t*)0x7fff001fee14 = t320;
    *(uint8_t*)0x7fff001fee13 = t293;
    *(uint8_t*)0x7fff001fee12 = t294;
    *(uint8_t*)0x7fff001fee11 = t295;
    *(uint64_t*)0x7fff001fee10 = v6227;

    // 0x14276cd56: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t321;
    *(uint8_t*)0x7fff001fee1e = t322;
    *(uint8_t*)0x7fff001fee1d = t323;
    *(uint8_t*)0x7fff001fee1c = t324;
    *(uint8_t*)0x7fff001fee1b = t293;
    *(uint8_t*)0x7fff001fee1a = t294;
    *(uint8_t*)0x7fff001fee19 = t295;
    *(uint64_t*)0x7fff001fee18 = v6353;

    // 0x14276cd61: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t325;
    *(uint8_t*)0x7fff001fee76 = t326;
    *(uint8_t*)0x7fff001fee75 = t327;
    *(uint8_t*)0x7fff001fee74 = t328;
    *(uint8_t*)0x7fff001fee73 = t329;
    *(uint8_t*)0x7fff001fee72 = t330;
    *(uint8_t*)0x7fff001fee71 = t331;
    *(uint64_t*)0x7fff001fee70 = v6375;

    // 0x14276cd84: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t332;
    *(uint8_t*)0x7fff001fee8e = t333;
    *(uint8_t*)0x7fff001fee8d = t334;
    *(uint8_t*)0x7fff001fee8c = t335;
    *(uint8_t*)0x7fff001fee8b = t336;
    *(uint8_t*)0x7fff001fee8a = t337;
    *(uint8_t*)0x7fff001fee89 = t338;
    *(uint64_t*)0x7fff001fee88 = v6419;

    // 0x14276cd96: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t339;
    *(uint8_t*)0x7fff001fee96 = t340;
    *(uint8_t*)0x7fff001fee95 = t341;
    *(uint8_t*)0x7fff001fee94 = t342;
    *(uint8_t*)0x7fff001fee93 = t343;
    *(uint8_t*)0x7fff001fee92 = t344;
    *(uint8_t*)0x7fff001fee91 = t345;
    *(uint64_t*)0x7fff001fee90 = v6452;

    // 0x14276cdc1: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6497;

    // 0x14276cdd4: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t346;
    *(uint8_t*)0x7fff001feece = t347;
    *(uint8_t*)0x7fff001feecd = t348;
    *(uint8_t*)0x7fff001feecc = t349;
    *(uint8_t*)0x7fff001feecb = t350;
    *(uint8_t*)0x7fff001feeca = t351;
    *(uint8_t*)0x7fff001feec9 = t352;
    *(uint64_t*)0x7fff001feec8 = v6487;

    // 0x14276cdef: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6563;

    // 0x14276cdf6: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6581;

    // 0x14276cdfa: movzx ecx, byte ptr [rbp - 2]
    *(bytes<0>*)<sym> = t286;
    *(bytes<0>*)<sym> = t353;

    // 0x14276ce17: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6643;

    // 0x14276ce22: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6662;

    // 0x14276ce67: or esi, eax
    *(bytes<0>*)<sym> = t354;

    // 0x14276ce69: cmp rdi, r8
    *(bytes<0>*)<sym> = t355;

    // 0x14276ce6c: adc edx, eax
    *(bytes<0>*)<sym> = t356;

    // 0x14276ce71: cmp rdi, rcx
    *(bytes<0>*)<sym> = t357;

    // 0x14276ce74: sbb edx, esi
    *(bytes<0>*)<sym> = t358;

    // 0x14276cead: or edi, esi
    *(bytes<0>*)<sym> = t359;

    // 0x14276ceaf: cmp r10, rcx
    *(bytes<0>*)<sym> = v6832;

    // 0x14276ceb2: adc r15d, esi
    *(bytes<0>*)<sym> = t360;

    // 0x14276ceb8: cmp r10, r9
    *(bytes<0>*)<sym> = t361;

    // 0x14276cebb: sbb r15d, edi
    *(bytes<0>*)<sym> = t362;

    // 0x14276cedc: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v6952;

    // 0x14276cf1c: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7023;

    // 0x14276cf3c: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t370;
    *(uint8_t*)0x7fff001fef3e = t371;
    *(uint8_t*)0x7fff001fef3d = t372;
    *(uint8_t*)0x7fff001fef3c = t373;
    *(uint8_t*)0x7fff001fef3b = t374;
    *(uint8_t*)0x7fff001fef3a = t375;
    *(uint8_t*)0x7fff001fef39 = t376;
    *(uint64_t*)0x7fff001fef38 = v7058;

    // 0x14276cf5c: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t377;
    *(uint8_t*)0x7fff001fef66 = t378;
    *(uint8_t*)0x7fff001fef65 = t379;
    *(uint8_t*)0x7fff001fef64 = t380;
    *(uint8_t*)0x7fff001fef63 = t381;
    *(uint8_t*)0x7fff001fef62 = t382;
    *(uint8_t*)0x7fff001fef61 = t383;
    *(uint64_t*)0x7fff001fef60 = v7093;

    // 0x14276cfaf: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t384;
    *(uint8_t*)0x7fff001fef96 = t385;
    *(uint8_t*)0x7fff001fef95 = t386;
    *(uint8_t*)0x7fff001fef94 = t387;
    *(uint8_t*)0x7fff001fef93 = t388;
    *(uint8_t*)0x7fff001fef92 = t389;
    *(uint8_t*)0x7fff001fef91 = t390;
    *(uint64_t*)0x7fff001fef90 = v7146;

    // 0x14276cfbc: movzx ecx, al
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x14276cfbf: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t393;

    // 0x14276cfd8: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t394;
    *(uint8_t*)0x7fff001fef9e = t395;
    *(uint8_t*)0x7fff001fef9d = t396;
    *(uint8_t*)0x7fff001fef9c = t397;
    *(uint8_t*)0x7fff001fef9b = t398;
    *(uint8_t*)0x7fff001fef9a = t399;
    *(uint8_t*)0x7fff001fef99 = t400;
    *(uint64_t*)0x7fff001fef98 = v7170;

    // 0x14276cfe0: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7265;

    // 0x14276cfe8: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7257;

    // 0x14276d00c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t401;
    *(uint8_t*)0x7fff001fefb6 = t402;
    *(uint8_t*)0x7fff001fefb5 = t403;
    *(uint8_t*)0x7fff001fefb4 = t404;
    *(uint8_t*)0x7fff001fefb3 = t405;
    *(uint8_t*)0x7fff001fefb2 = t406;
    *(uint8_t*)0x7fff001fefb1 = t407;
    *(uint64_t*)0x7fff001fefb0 = v7324;

    // 0x14276d06c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7437;

    // 0x14276d08f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7467;

    // 0x14276d0c7: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7520;

    // 0x1403a9176: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x1403a917b;

    // 0x1403a9183: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x1403a9187;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t408;
    *(uint8_t*)0x7fff001feff6 = t409;
    *(uint8_t*)0x7fff001feff5 = t410;
    *(uint8_t*)0x7fff001feff4 = t411;
    *(uint8_t*)0x7fff001feff3 = t412;
    *(uint8_t*)0x7fff001feff2 = t413;
    *(uint8_t*)0x7fff001feff1 = t414;
    *(uint64_t*)0x7fff001feff0 = v7711;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t415;
    *(uint8_t*)0x7fff001fefee = t416;
    *(uint8_t*)0x7fff001fefed = t417;
    *(uint8_t*)0x7fff001fefec = t418;
    *(uint8_t*)0x7fff001fefeb = t419;
    *(uint8_t*)0x7fff001fefea = t420;
    *(uint8_t*)0x7fff001fefe9 = t421;
    *(uint64_t*)0x7fff001fefe8 = v7719;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t422;
    *(uint8_t*)0x7fff001fefe6 = t423;
    *(uint8_t*)0x7fff001fefe5 = t424;
    *(uint8_t*)0x7fff001fefe4 = t425;
    *(uint8_t*)0x7fff001fefe3 = t426;
    *(uint8_t*)0x7fff001fefe2 = t427;
    *(uint8_t*)0x7fff001fefe1 = t428;
    *(uint64_t*)0x7fff001fefe0 = v7751;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t429;
    *(uint8_t*)0x7fff001fefde = t430;
    *(uint8_t*)0x7fff001fefdd = t431;
    *(uint8_t*)0x7fff001fefdc = t432;
    *(uint8_t*)0x7fff001fefdb = t433;
    *(uint8_t*)0x7fff001fefda = t434;
    *(uint8_t*)0x7fff001fefd9 = t435;
    *(uint64_t*)0x7fff001fefd8 = v7749;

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
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;
```
