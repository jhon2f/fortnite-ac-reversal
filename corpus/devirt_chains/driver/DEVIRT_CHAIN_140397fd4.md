# Devirtualized pseudocode — chain driver_140397fd4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140397fd4` |
| seed | `0x985cbe172d68312` |
| insns_emulated | `3277` |
| expected_insns | `862` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7e4e814fe662e70e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 855 |
| raw mem_writes | 5721 |
| stmts after lifting | 2016 |
| constant-only writes before fold | 1130 |
| constant-only writes after fold  | 1130 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 552 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x7e4e814fe662d4ea
   rcx = 0x14e4431ae660e045
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x7e4e814fe662e710
```

## CSE common sub-expressions

```
    t1 = (v2988 ^ v2986)
    t2 = (v2990 * v2986)
    t3 = (v3001 >> 0x3c)
    t4 = (v3010 >> 0x20)
    t5 = (v3012 >> (zext<64>(extract<7:0>(v3003)) & 0x3f))
    t6 = (v3019 ^ v2997)
    t7 = (v3047 * v2986)
    t8 = (v3062 ^ v3058)
    t9 = (v3064 * v3058)
   t10 = (v3075 >> 0x3c)
   t11 = (v3084 >> 0x20)
   t12 = (v3086 >> (zext<64>(extract<7:0>(v3077)) & 0x3f))
   t13 = (v3093 ^ v3071)
   t14 = (v3111 ^ v3109)
   t15 = (v3115 * v3109)
   t16 = (v3126 >> 0x3c)
   t17 = (v3135 >> 0x20)
   t18 = (v3137 >> (zext<64>(extract<7:0>(v3128)) & 0x3f))
   t19 = (v3107 * v3058)
   t20 = (v3144 ^ v3122)
   t21 = (v3155 * v3109)
   t22 = (v3187 + v3168)
   t23 = (v3151 ^ v3054)
   t24 = (v3226 + v3208)
   t25 = (v3164 ^ v3054)
   t26 = (v3243 ^ v3236)
   t27 = concat(0x0, ((v3257 == 0) ? 0x1 : 0x0))
   t28 = (v3274 ^ v3272)
   t29 = (v3287 * v3272)
   t30 = (v3298 >> 0x3c)
   t31 = (v3307 >> 0x20)
   t32 = (v3309 >> (zext<64>(extract<7:0>(v3300)) & 0x3f))
   t33 = (v3316 ^ v3294)
   t34 = (v3323 * v3272)
   t35 = (v3330 ^ v3054)
   t36 = (v3341 ^ v3334)
   t37 = concat(0x0, ((v3355 == 0) ? 0x1 : 0x0))
   t38 = (v3350 | v3252)
   t39 = concat(0x0, ((v3382 == 1) ? 0x1 : 0x0))
   t40 = (v3388 ^ v3386)
   t41 = (v3390 * v3386)
   t42 = (v3401 >> 0x3c)
   t43 = (v3410 >> 0x20)
   t44 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
   t45 = (v3419 ^ v3397)
   t46 = (v3426 * v3386)
   t47 = (v3433 ^ v3054)
   t48 = concat(0x0, ((v3459 == 0) ? 0x1 : 0x0))
   t49 = concat(0x0, ((v3459 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3478)
   t51 = (v3503 ^ v3501)
   t52 = (v3505 * v3501)
   t53 = (v3516 >> 0x3c)
   t54 = (v3525 >> 0x20)
   t55 = (v3527 >> (zext<64>(extract<7:0>(v3518)) & 0x3f))
   t56 = (v3543 ^ v3541)
   t57 = (v3545 * v3541)
   t58 = (v3556 >> 0x3c)
   t59 = (v3565 >> 0x20)
   t60 = (v3567 >> (zext<64>(extract<7:0>(v3558)) & 0x3f))
   t61 = (v3534 ^ v3512)
   t62 = (v3581 * v3501)
   t63 = (v3574 ^ v3552)
   t64 = (v3592 * v3541)
   t65 = (v3599 ^ v3588)
   t66 = (v3610 ^ v3603)
   t67 = (v3621 ^ v3619)
   t68 = (v3623 * v3619)
   t69 = (v3634 >> 0x3c)
   t70 = (v3643 >> 0x20)
   t71 = (v3645 >> (zext<64>(extract<7:0>(v3636)) & 0x3f))
   t72 = (v3652 ^ v3630)
   t73 = (v3659 * v3619)
   t74 = (v3666 ^ v3588)
   t75 = (v3677 ^ v3670)
   t76 = (v3688 ^ v3686)
   t77 = (v3701 * v3686)
   t78 = (v3712 >> 0x3c)
   t79 = (v3721 >> 0x20)
   t80 = (v3723 >> (zext<64>(extract<7:0>(v3714)) & 0x3f))
   t81 = (v3679 | v3612)
   t82 = (v3730 ^ v3708)
   t83 = (v3744 * v3686)
   t84 = (v3751 ^ v3588)
   t85 = (v3762 ^ v3755)
   t86 = (v3228 * v3486)
   t87 = (v3784 - v3771)
   t88 = (v3764 | v3737)
   t89 = concat(0x0, ((v3823 == 1) ? 0x1 : 0x0))
   t90 = (v3831 ^ v3829)
   t91 = (v3833 * v3829)
   t92 = (v3844 >> 0x3c)
   t93 = (v3853 >> 0x20)
   t94 = (v3855 >> (zext<64>(extract<7:0>(v3846)) & 0x3f))
   t95 = (v3862 ^ v3840)
   t96 = (v3887 * v3829)
   t97 = (v3894 ^ v3588)
   t98 = (v3898 - v3905)
   t99 = (v3921 + v3913)
  t100 = (v4173 - v3954)
  t101 = (v4361 - v3954)
  t102 = (v4384 + v4376)
  t103 = (v4647 - v4639)
  t104 = (v4853 - v3954)
  t105 = (v4887 + v4879)
  t106 = (v4639 + v4897)
  t107 = (v4926 + v4918)
  t108 = zext<?>(v4976)
  t109 = zext<?>(v4979)
  t110 = zext<?>(v4989)
  t111 = zext<?>(v4992)
  t112 = zext<?>(v5000)
  t113 = zext<?>(v5009)
  t114 = zext<?>(v5018)
  t115 = zext<?>(v5026)
  t116 = zext<?>(v5035)
  t117 = zext<?>(v5038)
  t118 = zext<?>(v5047)
  t119 = (v5055 >> 0x1a)
  t120 = zext<?>(v5064)
  t121 = zext<?>(v5067)
  t122 = (v5075 >> 0x19)
  t123 = zext<?>(v5084)
  t124 = concat(0x0, (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5117)
  t126 = zext<?>(v5128)
  t127 = zext<?>(v5137)
  t128 = (v5138 << 0x1a)
  t129 = (v5048 | v5148)
  t130 = zext<?>(v5162)
  t131 = (v5170 >> 0x34)
  t132 = (v4974 >> 0x33)
  t133 = zext<?>(v5186)
  t134 = zext<?>(v5194)
  t135 = concat(0x0, (((~(v5211) & ~(v5215)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5219)
  t137 = zext<?>(v5227)
  t138 = concat(0x0, ((v5248 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5252)
  t140 = zext<?>(v5260)
  t141 = zext<?>(v5268)
  t142 = concat(extract<63:16>(v5172), (extract<15:0>(v5172) + zext<?>(v5278)))
  t143 = zext<?>(v5376)
  t144 = zext<?>(v5385)
  t145 = (v5386 << 0x34)
  t146 = (v5155 & v5401)
  t147 = (v5403 | v5394)
  t148 = (v5303 - v5410)
  t149 = (v5474 * v5467)
  t150 = (v5482 + v5410)
  t151 = (v5305 - v5972)
  t152 = (v5979 * v5467)
  t153 = (v5987 + v5972)
  t154 = (v6010 + v3113)
  t155 = (v6012 + v6024)
  t156 = (v6044 + v6090)
  t157 = (v6113 | v3259)
  t158 = (v6122 | v6115)
  t159 = (v5467 * v3189)
  t160 = (v6373 + v6381)
  t161 = (v6410 - v6379)
  t162 = (v6420 * v6408)
  t163 = (v6422 + v6426)
  t164 = (v6428 * v6436)
  t165 = (v6412 - v6438)
  t166 = (v6442 + v6450)
  t167 = (v6408 - v6460)
  t168 = (v6426 - v6438)
  t169 = (v6488 + v6484)
  t170 = (v6438 + v6381)
  t171 = (v6638 + v6598)
  t172 = (v6749 - v6640)
  t173 = (v6460 - v6751)
  t174 = (v6783 + v6775)
  t175 = (v6801 + v6793)
  t176 = (v6892 * v6436)
  t177 = (v6898 * v6436)
  t178 = (v6904 + v6900)
  t179 = (v6926 + v6918)
  t180 = (v6948 + v6940)
  t181 = (v6970 + v6962)
  t182 = (v6992 + v6984)
  t183 = (v7014 + v7006)
  t184 = (v6894 + v2865)
  t185 = (v7084 + v7076)
  t186 = (v7086 + v4953)
  t187 = (v7272 * v7270)
  t188 = (v7278 >> 0x20)
  t189 = (v7287 >> 0x3c)
  t190 = (v7280 >> (zext<64>(extract<7:0>(v7289)) & 0x3f))
  t191 = (v7296 ^ v7274)
  t192 = (v7303 * v7270)
  t193 = (v7310 ^ v7266)
  t194 = (v7334 * v7314)
  t195 = (v7340 ^ v7266)
  t196 = (v7342 ^ v7336)
  t197 = (v7314 * v7268)
  t198 = (v7360 - v7356)
  t199 = extract<63:56>(v2048)
  t200 = extract<55:48>(v2048)
  t201 = extract<47:40>(v2048)
  t202 = extract<39:32>(v2048)
  t203 = extract<31:24>(v2048)
  t204 = extract<23:16>(v2048)
  t205 = extract<15:8>(v2048)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2057)
  t256 = extract<55:48>(v2057)
  t257 = extract<47:40>(v2057)
  t258 = extract<39:32>(v2057)
  t259 = extract<31:24>(v2057)
  t260 = extract<23:16>(v2057)
  t261 = extract<15:8>(v2057)
  t262 = extract<63:56>(v2403)
  t263 = extract<55:48>(v2403)
  t264 = extract<47:40>(v2403)
  t265 = extract<39:32>(v2403)
  t266 = extract<31:24>(v2403)
  t267 = extract<23:16>(v2403)
  t268 = extract<15:8>(v2403)
  t269 = extract<63:56>(v2059)
  t270 = extract<55:48>(v2059)
  t271 = extract<47:40>(v2059)
  t272 = extract<39:32>(v2059)
  t273 = extract<31:24>(v2059)
  t274 = extract<23:16>(v2059)
  t275 = extract<15:8>(v2059)
  t276 = extract<63:56>(v2049)
  t277 = extract<55:48>(v2049)
  t278 = extract<47:40>(v2049)
  t279 = extract<39:32>(v2049)
  t280 = extract<31:24>(v2049)
  t281 = extract<23:16>(v2049)
  t282 = extract<15:8>(v2049)
  t283 = extract<63:56>(v3189)
  t284 = extract<55:48>(v3189)
  t285 = extract<47:40>(v3189)
  t286 = extract<39:32>(v3189)
  t287 = extract<31:24>(v3189)
  t288 = extract<23:16>(v3189)
  t289 = extract<15:8>(v3189)
  t290 = extract<63:56>(v3208)
  t291 = extract<55:48>(v3208)
  t292 = extract<47:40>(v3208)
  t293 = extract<39:32>(v3208)
  t294 = extract<31:24>(v3208)
  t295 = extract<23:16>(v3208)
  t296 = extract<15:8>(v3208)
  t297 = extract<63:56>(v3113)
  t298 = extract<55:48>(v3113)
  t299 = extract<47:40>(v3113)
  t300 = extract<39:32>(v3113)
  t301 = extract<31:24>(v3113)
  t302 = extract<23:16>(v3113)
  t303 = extract<15:8>(v3113)
  t304 = (v3437 - v3444)
  t305 = (extract<31:0>(v3476) & extract<31:0>(v3384))
  t306 = extract<63:56>(v3479)
  t307 = extract<55:48>(v3479)
  t308 = extract<47:40>(v3479)
  t309 = extract<39:32>(v3479)
  t310 = extract<31:24>(v3478)
  t311 = extract<23:16>(v3478)
  t312 = extract<15:8>(v3478)
  t313 = extract<63:56>(v3499)
  t314 = extract<55:48>(v3499)
  t315 = extract<47:40>(v3499)
  t316 = extract<39:32>(v3499)
  t317 = extract<31:24>(v3499)
  t318 = extract<23:16>(v3499)
  t319 = extract<15:8>(v3499)
  t320 = extract<63:56>(v4953)
  t321 = extract<55:48>(v4953)
  t322 = extract<47:40>(v4953)
  t323 = extract<39:32>(v4953)
  t324 = extract<31:24>(v4953)
  t325 = extract<23:16>(v4953)
  t326 = extract<15:8>(v4953)
  t327 = extract<31:0>(v4974)
  t328 = (v4976 & 0x3ffffff)
  t329 = (v4989 & 0xd2b6e5)
  t330 = (v4992 + v4992)
  t331 = (0xd2b6e5 + extract<31:0>(v4974))
  t332 = (v5009 & 0x3ffffff)
  t333 = -(v5000)
  t334 = extract<31:0>((v4974 + v5027))
  t335 = (v5035 + 0xd2b6e5)
  t336 = (v5038 & 0x3ffffff)
  t337 = extract<31:0>(v5057)
  t338 = (v5064 & 0x3ffffff)
  t339 = (extract<31:0>(v5077) & 0x2a8019e)
  t340 = (v5047 - v5018)
  t341 = (v5018 - v4979)
  t342 = ((extract<31:0>(v5057) + 0x15400cf) + zext<?>(v5111))
  t343 = (v5117 - v5084)
  t344 = (v5128 - extract<31:0>(v5107))
  t345 = (v5137 & 0x3ffffff)
  t346 = (extract<31:0>(v5179) & 0x188)
  t347 = (v5117 & 0x3ffffff)
  t348 = (v5162 - v5194)
  t349 = (v5084 | extract<31:0>(v5107))
  t350 = -(v5219)
  t351 = (v5227 & 0x3ffffff)
  t352 = (extract<31:0>(v5250) & extract<31:0>(v5107))
  t353 = (v5252 | extract<31:0>(v5217))
  t354 = (v5260 | v5186)
  t355 = (v5194 - v5067)
  t356 = extract<63:56>(v5320)
  t357 = extract<55:48>(v5320)
  t358 = extract<47:40>(v5320)
  t359 = extract<39:32>(v5320)
  t360 = extract<31:24>(v5320)
  t361 = extract<23:16>(v5320)
  t362 = extract<15:8>(v5320)
  t363 = (extract<31:0>(v5284) - v5268)
  t364 = (v5376 + 0xc4)
  t365 = extract<63:56>(v5892)
  t366 = extract<55:48>(v5892)
  t367 = extract<47:40>(v5892)
  t368 = extract<39:32>(v5892)
  t369 = extract<31:24>(v5892)
  t370 = extract<23:16>(v5892)
  t371 = extract<15:8>(v5892)
  t372 = extract<63:56>(v5486)
  t373 = extract<55:48>(v5486)
  t374 = extract<47:40>(v5486)
  t375 = extract<39:32>(v5486)
  t376 = extract<31:24>(v5486)
  t377 = extract<23:16>(v5486)
  t378 = extract<15:8>(v5486)
  t379 = extract<63:56>(v5991)
  t380 = extract<55:48>(v5991)
  t381 = extract<47:40>(v5991)
  t382 = extract<39:32>(v5991)
  t383 = extract<31:24>(v5991)
  t384 = extract<23:16>(v5991)
  t385 = extract<15:8>(v5991)
  t386 = extract<63:56>(v6094)
  t387 = extract<55:48>(v6094)
  t388 = extract<47:40>(v6094)
  t389 = extract<39:32>(v6094)
  t390 = extract<31:24>(v6094)
  t391 = extract<23:16>(v6094)
  t392 = extract<15:8>(v6094)
  t393 = extract<63:56>(v6389)
  t394 = extract<55:48>(v6389)
  t395 = extract<47:40>(v6389)
  t396 = extract<39:32>(v6389)
  t397 = extract<31:24>(v6389)
  t398 = extract<23:16>(v6389)
  t399 = extract<15:8>(v6389)
  t400 = extract<63:56>(v6577)
  t401 = extract<55:48>(v6577)
  t402 = extract<47:40>(v6577)
  t403 = extract<39:32>(v6577)
  t404 = extract<31:24>(v6577)
  t405 = extract<23:16>(v6577)
  t406 = extract<15:8>(v6577)
  t407 = extract<63:56>(v6815)
  t408 = extract<55:48>(v6815)
  t409 = extract<47:40>(v6815)
  t410 = extract<39:32>(v6815)
  t411 = extract<31:24>(v6815)
  t412 = extract<23:16>(v6815)
  t413 = extract<15:8>(v6815)
  t414 = extract<63:56>(v7142)
  t415 = extract<55:48>(v7142)
  t416 = extract<47:40>(v7142)
  t417 = extract<39:32>(v7142)
  t418 = extract<31:24>(v7142)
  t419 = extract<23:16>(v7142)
  t420 = extract<15:8>(v7142)
  t421 = extract<63:56>(v7150)
  t422 = extract<55:48>(v7150)
  t423 = extract<47:40>(v7150)
  t424 = extract<39:32>(v7150)
  t425 = extract<31:24>(v7150)
  t426 = extract<23:16>(v7150)
  t427 = extract<15:8>(v7150)
  t428 = extract<63:56>(v7182)
  t429 = extract<55:48>(v7182)
  t430 = extract<47:40>(v7182)
  t431 = extract<39:32>(v7182)
  t432 = extract<31:24>(v7182)
  t433 = extract<23:16>(v7182)
  t434 = extract<15:8>(v7182)
  t435 = extract<63:56>(v7180)
  t436 = extract<55:48>(v7180)
  t437 = extract<47:40>(v7180)
  t438 = extract<39:32>(v7180)
  t439 = extract<31:24>(v7180)
  t440 = extract<23:16>(v7180)
  t441 = extract<15:8>(v7180)
  t442 = extract<63:56>(v7136)
  t443 = extract<55:48>(v7136)
  t444 = extract<47:40>(v7136)
  t445 = extract<39:32>(v7136)
  t446 = extract<31:24>(v7136)
  t447 = extract<23:16>(v7136)
  t448 = extract<15:8>(v7136)
  t449 = extract<7:0>(v7362)
  t450 = (0x2 * extract<7:0>(v7362))
  t451 = (0x3 * extract<7:0>(v7362))
  t452 = (0x4 * extract<7:0>(v7362))
  t453 = (0x5 * extract<7:0>(v7362))
  t454 = (0x6 * extract<7:0>(v7362))
  t455 = (0x7 * extract<7:0>(v7362))
  t456 = (0x8 * extract<7:0>(v7362))
  t457 = (0x9 * extract<7:0>(v7362))
  t458 = (0xa * extract<7:0>(v7362))
  t459 = (0xb * extract<7:0>(v7362))
  t460 = (0xc * extract<7:0>(v7362))
  t461 = (0xd * extract<7:0>(v7362))
  t462 = (0xe * extract<7:0>(v7362))
  t463 = (0xf * extract<7:0>(v7362))
  t464 = (0x10 * extract<7:0>(v7362))
  t465 = (0x11 * extract<7:0>(v7362))
  t466 = (0x12 * extract<7:0>(v7362))
  t467 = (0x13 * extract<7:0>(v7362))
  t468 = (0x14 * extract<7:0>(v7362))
  t469 = (0x15 * extract<7:0>(v7362))
  t470 = (0x16 * extract<7:0>(v7362))
  t471 = (0x17 * extract<7:0>(v7362))
  t472 = (0x18 * extract<7:0>(v7362))
  t473 = (0x19 * extract<7:0>(v7362))
  t474 = (0x1a * extract<7:0>(v7362))
  t475 = (0x1b * extract<7:0>(v7362))
  t476 = (0x1c * extract<7:0>(v7362))
  t477 = (0x1d * extract<7:0>(v7362))
  t478 = (0x1e * extract<7:0>(v7362))
  t479 = (0x1f * extract<7:0>(v7362))
  t480 = (0x20 * extract<7:0>(v7362))
  t481 = (0x21 * extract<7:0>(v7362))
  t482 = (0x22 * extract<7:0>(v7362))
  t483 = (0x23 * extract<7:0>(v7362))
  t484 = (0x24 * extract<7:0>(v7362))
  t485 = (0x25 * extract<7:0>(v7362))
  t486 = (0x26 * extract<7:0>(v7362))
  t487 = (0x27 * extract<7:0>(v7362))
  t488 = (0x28 * extract<7:0>(v7362))
  t489 = (0x29 * extract<7:0>(v7362))
  t490 = (0x2a * extract<7:0>(v7362))
  t491 = (0x2b * extract<7:0>(v7362))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412a151f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408c1876: mov rbp, rsp
    rbp = v2809;

    // 0x1408c1880: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1408c1888: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1408c1890: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x1408c18b8: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1408c18e5: add rdx, rsi
    rdx = v2910;

    // 0x1408c191d: mov r10, rcx
    r10 = v2977;

    // 0x1408c192a: mov r9, r11
    r9 = v2831;

    // 0x1408c192d: xor r9, r8
    r9 = t1;

    // 0x1408c1930: imul r9, r8
    r9 = t2;

    // 0x1408c1934: mov rcx, r9
    rcx = v2997;

    // 0x1408c1937: shr rcx, 0x3c
    rcx = t3;

    // 0x1408c193b: mov rsi, r9
    rsi = v2997;

    // 0x1408c193e: shr rsi, 0x20
    rsi = t4;

    // 0x1408c1942: shr rsi, cl
    rsi = t5;

    // 0x1408c1948: mov rbx, r10
    rbx = v3026;

    // 0x1408c1952: xor rsi, r9
    rsi = t6;

    // 0x1408c1955: imul rsi, r8
    rsi = t7;

    // 0x1408c1963: mov r10, r11
    r10 = v2831;

    // 0x1408c1966: mov r8, r11
    r8 = v2831;

    // 0x1408c1969: xor r8, rax
    r8 = t8;

    // 0x1408c196c: imul r8, rax
    r8 = t9;

    // 0x1408c1970: mov rcx, r8
    rcx = v3071;

    // 0x1408c1973: shr rcx, 0x3c
    rcx = t10;

    // 0x1408c1977: mov r9, r8
    r9 = v3071;

    // 0x1408c197a: shr r9, 0x20
    r9 = t11;

    // 0x1408c197e: shr r9, cl
    r9 = t12;

    // 0x1408c1981: xor r9, r8
    r9 = t13;

    // 0x1408c1984: mov r11, r9
    r11 = v3100;

    // 0x1408c1991: mov r9, r10
    r9 = v3060;

    // 0x1408c1994: mov r14, r10
    r14 = v3060;

    // 0x1408c1997: xor r9, r8
    r9 = t14;

    // 0x1408c199a: imul r9, r8
    r9 = t15;

    // 0x1408c199e: mov rcx, r9
    rcx = v3122;

    // 0x1408c19a1: shr rcx, 0x3c
    rcx = t16;

    // 0x1408c19a5: mov r10, r9
    r10 = v3122;

    // 0x1408c19a8: shr r10, 0x20
    r10 = t17;

    // 0x1408c19ac: shr r10, cl
    r10 = t18;

    // 0x1408c19af: imul r11, rax
    r11 = t19;

    // 0x1408c19b3: xor r10, r9
    r10 = t20;

    // 0x1408c19c0: imul r10, r8
    r10 = t21;

    // 0x1408c19ce: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1408c19d6: add rcx, rax
    rcx = t22;

    // 0x1408c19e0: xor r11, rsi
    r11 = t23;

    // 0x1408c19f4: add r8, r11
    r8 = t24;

    // 0x1408c19f7: xor r10, rsi
    r10 = t25;

    // 0x1408c1a06: xor r9, r10
    r9 = t26;

    // 0x1408c1a09: setne al
    rax = t27;

    // 0x1408c1a1d: mov r10, r14
    r10 = v3113;

    // 0x1408c1a27: xor r10, rax
    r10 = t28;

    // 0x1408c1a2a: imul r10, rax
    r10 = t29;

    // 0x1408c1a2e: mov rcx, r10
    rcx = v3294;

    // 0x1408c1a31: shr rcx, 0x3c
    rcx = t30;

    // 0x1408c1a35: mov r11, r10
    r11 = v3294;

    // 0x1408c1a38: shr r11, 0x20
    r11 = t31;

    // 0x1408c1a3c: shr r11, cl
    r11 = t32;

    // 0x1408c1a3f: xor r11, r10
    r11 = t33;

    // 0x1408c1a42: imul r11, rax
    r11 = t34;

    // 0x1408c1a46: xor r11, rsi
    r11 = t35;

    // 0x1408c1a55: xor rcx, r11
    rcx = t36;

    // 0x1408c1a58: setne al
    rax = t37;

    // 0x1408c1a64: or rcx, r9
    rcx = t38;

    // 0x1408c1a67: sete al
    rax = t39;

    // 0x1408c1a74: mov r10, r14
    r10 = v3113;

    // 0x1408c1a77: xor r10, r9
    r10 = t40;

    // 0x1408c1a7a: imul r10, r9
    r10 = t41;

    // 0x1408c1a7e: mov rcx, r10
    rcx = v3397;

    // 0x1408c1a81: shr rcx, 0x3c
    rcx = t42;

    // 0x1408c1a85: mov r11, r10
    r11 = v3397;

    // 0x1408c1a88: shr r11, 0x20
    r11 = t43;

    // 0x1408c1a8c: shr r11, cl
    r11 = t44;

    // 0x1408c1a8f: xor r11, r10
    r11 = t45;

    // 0x1408c1a92: imul r11, r9
    r11 = t46;

    // 0x1408c1a96: xor r11, rsi
    r11 = t47;

    // 0x1408c1aa8: setne sil
    rsi = t48;

    // 0x1408c1ab8: sete cl
    rcx = t49;

    // 0x1408c1abb: and ecx, eax
    rcx = t50;

    // 0x1408c1abd: mov r15, rcx
    r15 = v3479;

    // 0x1408c1ac4: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1408c1ad3: mov r10, rdx
    r10 = v3499;

    // 0x1408c1ad6: xor r10, rax
    r10 = t51;

    // 0x1408c1ad9: imul r10, rax
    r10 = t52;

    // 0x1408c1add: mov rcx, r10
    rcx = v3512;

    // 0x1408c1ae0: shr rcx, 0x3c
    rcx = t53;

    // 0x1408c1ae4: mov r9, r10
    r9 = v3512;

    // 0x1408c1ae7: shr r9, 0x20
    r9 = t54;

    // 0x1408c1aeb: shr r9, cl
    r9 = t55;

    // 0x1408c1af8: mov rbx, rdx
    rbx = v3499;

    // 0x1408c1afb: xor rbx, r11
    rbx = t56;

    // 0x1408c1afe: imul rbx, r11
    rbx = t57;

    // 0x1408c1b02: mov rcx, rbx
    rcx = v3552;

    // 0x1408c1b05: shr rcx, 0x3c
    rcx = t58;

    // 0x1408c1b09: mov r14, rbx
    r14 = v3552;

    // 0x1408c1b0c: shr r14, 0x20
    r14 = t59;

    // 0x1408c1b10: shr r14, cl
    r14 = t60;

    // 0x1408c1b13: xor r9, r10
    r9 = t61;

    // 0x1408c1b16: imul r9, rax
    r9 = t62;

    // 0x1408c1b1a: xor r14, rbx
    r14 = t63;

    // 0x1408c1b1d: imul r14, r11
    r14 = t64;

    // 0x1408c1b21: xor r14, r9
    r14 = t65;

    // 0x1408c1b2e: xor rax, r14
    rax = t66;

    // 0x1408c1b3b: mov r11, rdx
    r11 = v3499;

    // 0x1408c1b3e: xor r11, r10
    r11 = t67;

    // 0x1408c1b41: imul r11, r10
    r11 = t68;

    // 0x1408c1b45: mov rcx, r11
    rcx = v3630;

    // 0x1408c1b48: shr rcx, 0x3c
    rcx = t69;

    // 0x1408c1b4c: mov rbx, r11
    rbx = v3630;

    // 0x1408c1b4f: shr rbx, 0x20
    rbx = t70;

    // 0x1408c1b53: shr rbx, cl
    rbx = t71;

    // 0x1408c1b56: xor rbx, r11
    rbx = t72;

    // 0x1408c1b59: imul rbx, r10
    rbx = t73;

    // 0x1408c1b5d: xor rbx, r9
    rbx = t74;

    // 0x1408c1b6a: xor r10, rbx
    r10 = t75;

    // 0x1408c1b77: mov rbx, rdx
    rbx = v3499;

    // 0x1408c1b7e: xor rbx, r11
    rbx = t76;

    // 0x1408c1b81: imul rbx, r11
    rbx = t77;

    // 0x1408c1b85: mov rcx, rbx
    rcx = v3708;

    // 0x1408c1b88: shr rcx, 0x3c
    rcx = t78;

    // 0x1408c1b8c: mov r14, rbx
    r14 = v3708;

    // 0x1408c1b8f: shr r14, 0x20
    r14 = t79;

    // 0x1408c1b93: shr r14, cl
    r14 = t80;

    // 0x1408c1b96: or r10, rax
    r10 = t81;

    // 0x1408c1b99: xor r14, rbx
    r14 = t82;

    // 0x1408c1b9c: imul r14, r11
    r14 = t83;

    // 0x1408c1ba0: xor r14, r9
    r14 = t84;

    // 0x1408c1bad: xor rcx, r14
    rcx = t85;

    // 0x1408c1bb0: imul r8, r15
    r8 = t86;

    // 0x1408c1bc3: sub rax, r8
    rax = t87;

    // 0x1408c1bd5: or rcx, r10
    rcx = t88;

    // 0x1408c1bd8: sete r11b
    r11 = t89;

    // 0x1408c1bdc: mov r14, r11
    r14 = v3825;

    // 0x1408c1be9: mov r11, rdx
    r11 = v3499;

    // 0x1408c1bec: xor r11, r10
    r11 = t90;

    // 0x1408c1bef: imul r11, r10
    r11 = t91;

    // 0x1408c1bf3: mov rcx, r11
    rcx = v3840;

    // 0x1408c1bf6: shr rcx, 0x3c
    rcx = t92;

    // 0x1408c1bfa: mov rbx, r11
    rbx = v3840;

    // 0x1408c1bfd: shr rbx, 0x20
    rbx = t93;

    // 0x1408c1c01: shr rbx, cl
    rbx = t94;

    // 0x1408c1c0b: xor rbx, r11
    rbx = t95;

    // 0x1408c1c0e: imul rbx, r10
    rbx = t96;

    // 0x1408c1c12: xor rbx, r9
    rbx = t97;

    // 0x1408c1c15: add rax, r8
    rax = v3771;

    // 0x1408c1c18: sub rbx, rax
    rbx = t98;

    // 0x1408c1c25: add rdi, rbx
    rdi = t99;

    // 0x1408c1c3e: add rdi, rax
    rdi = v3905;

    // 0x1408c1c41: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1408c1c53: mov r8, rcx
    r8 = v3962;

    // 0x1408c1c56: mov rdx, rcx
    rdx = v3962;

    // 0x1408c1c59: xor r8, rax
    r8 = v3964;

    // 0x1408c1c60: mov rcx, r8
    rcx = v3977;

    // 0x1408c1c67: mov r9, r8
    r9 = v3977;

    // 0x1408c1c7b: mov r11, rdx
    r11 = v3968;

    // 0x1408c1c7e: xor r11, r10
    r11 = v4006;

    // 0x1408c1c85: mov rcx, r11
    rcx = v4017;

    // 0x1408c1c8c: mov r14, r11
    r14 = v4017;

    // 0x1408c1cbe: mov r10, rdx
    r10 = v3968;

    // 0x1408c1cc1: xor r10, r8
    r10 = v4084;

    // 0x1408c1cc8: mov rcx, r10
    rcx = v4095;

    // 0x1408c1ccf: mov r11, r10
    r11 = v4095;

    // 0x1408c1d08: sub r8, rdi
    r8 = t100;

    // 0x1408c1d1f: mov r11, rdx
    r11 = v3968;

    // 0x1408c1d22: mov rsi, rdx
    rsi = v3968;

    // 0x1408c1d29: xor r11, r10
    r11 = v4196;

    // 0x1408c1d30: mov rcx, r11
    rcx = v4220;

    // 0x1408c1d37: mov r14, r11
    r14 = v4220;

    // 0x1408c1d67: mov rdx, rcx
    rdx = v4290;

    // 0x1408c1d78: mov r10, rsi
    r10 = v4200;

    // 0x1408c1d7b: xor r10, rax
    r10 = v4310;

    // 0x1408c1d82: mov rcx, r10
    rcx = v4321;

    // 0x1408c1d89: mov r11, r10
    r11 = v4321;

    // 0x1408c1d9d: sub r11, rdi
    r11 = t101;

    // 0x1408c1da0: sub r11, r8
    r11 = v4368;

    // 0x1408c1dad: add r9, r11
    r9 = t102;

    // 0x1408c1dd2: mov rsi, r13
    rsi = v2835;

    // 0x1408c1ddc: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x1408c1dee: mov r11, rax
    r11 = v4437;

    // 0x1408c1df1: mov rdx, rax
    rdx = v4437;

    // 0x1408c1dfb: mov rcx, r11
    rcx = v4452;

    // 0x1408c1e02: mov rax, r11
    rax = v4452;

    // 0x1408c1e1d: mov r14, rdx
    r14 = v4443;

    // 0x1408c1e27: mov rcx, r14
    rcx = v4503;

    // 0x1408c1e2e: mov r10, r14
    r10 = v4503;

    // 0x1408c1e4c: mov r14, rdx
    r14 = v4443;

    // 0x1408c1e4f: mov r13, rdx
    r13 = v4443;

    // 0x1408c1e59: mov rcx, r14
    rcx = v4563;

    // 0x1408c1e60: mov r15, r14
    r15 = v4563;

    // 0x1408c1e98: add r14, rdi
    r14 = v3954;

    // 0x1408c1ea5: sub rsi, r14
    rsi = t103;

    // 0x1408c1ec5: mov rdx, r12
    rdx = v2673;

    // 0x1408c1ec8: mov rax, r13
    rax = v4554;

    // 0x1408c1ed2: mov r12, r13
    r12 = v4554;

    // 0x1408c1edc: mov rcx, r12
    rcx = v4709;

    // 0x1408c1ee3: mov r13, r12
    r13 = v4709;

    // 0x1408c1f26: mov rcx, rax
    rcx = v4795;

    // 0x1408c1f2d: mov r15, rax
    r15 = v4795;

    // 0x1408c1f48: mov rcx, r15
    rcx = v4835;

    // 0x1408c1f4b: sub rcx, rdi
    rcx = t104;

    // 0x1408c1f4e: sub rcx, r8
    rcx = v4855;

    // 0x1408c1f51: sub rcx, r9
    rcx = v4863;

    // 0x1408c1f54: sub rcx, rsi
    rcx = v4871;

    // 0x1408c1f61: add rdi, rcx
    rdi = t105;

    // 0x1408c1f64: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1408c1f6e: add r14, rax
    r14 = t106;

    // 0x1408c1f71: add r14, rsi
    r14 = v4910;

    // 0x1408c1f7e: add rax, r14
    rax = t107;

    // 0x1408c1f85: mov rsi, rbx
    rsi = v4779;

    // 0x1408c1f8c: add rax, rdi
    rax = v4928;

    // 0x1408c1f99: mov r14, qword ptr [rbp - 0x10]
    r14 = v3499;

    // 0x1408c1f9d: mov r9d, r14d
    r9 = t108;

    // 0x1408c1fa0: and r9d, r12d
    r9 = t109;

    // 0x1408c1fa9: mov eax, r14d
    rax = t110;

    // 0x1408c1fac: and eax, r10d
    rax = t111;

    // 0x1408c1faf: add eax, eax
    rax = t112;

    // 0x1408c1fb1: add r10d, r14d
    r10 = t113;

    // 0x1408c1fb4: and r10d, r12d
    r10 = t114;

    // 0x1408c1fb7: neg eax
    rax = t115;

    // 0x1408c1fb9: lea edi, [r14 + rax]
    rdi = t116;

    // 0x1408c1fbd: add edi, 0xd2b6e5
    rdi = t117;

    // 0x1408c1fc3: and edi, r12d
    rdi = t118;

    // 0x1408c1fc6: mov rax, r14
    rax = v4974;

    // 0x1408c1fc9: shr rax, 0x1a
    rax = t119;

    // 0x1408c1fcd: mov ecx, eax
    rcx = t120;

    // 0x1408c1fcf: and ecx, r12d
    rcx = t121;

    // 0x1408c1fd2: mov r8, r14
    r8 = v4974;

    // 0x1408c1fd5: shr r8, 0x19
    r8 = t122;

    // 0x1408c1fd9: and r8d, 0x2a8019e
    r8 = t123;

    // 0x1408c1fe5: seta bl
    rbx = t124;

    // 0x1408c1feb: adc eax, 0x15400cf
    rax = t125;

    // 0x1408c1ff0: mov r9d, eax
    r9 = t125;

    // 0x1408c1ff3: sub r9d, r8d
    r9 = t126;

    // 0x1408c1ff6: sub r9d, ebx
    r9 = t127;

    // 0x1408c1ff9: mov r11d, r9d
    r11 = t127;

    // 0x1408c1ffc: shl r9, 0x1a
    r9 = t128;

    // 0x1408c2000: or rdi, r9
    rdi = t129;

    // 0x1408c2003: and r11d, r12d
    r11 = t130;

    // 0x1408c2006: mov r10, r14
    r10 = v4974;

    // 0x1408c2009: shr r10, 0x34
    r10 = t131;

    // 0x1408c200d: shr r14, 0x33
    r14 = t132;

    // 0x1408c2011: and r14d, 0x188
    r14 = t133;

    // 0x1408c2018: and eax, r12d
    rax = t134;

    // 0x1408c2021: seta r9b
    r9 = t135;

    // 0x1408c2025: or r8d, ebx
    r8 = t136;

    // 0x1408c2028: neg r8d
    r8 = t137;

    // 0x1408c2035: sete r15b
    r15 = t138;

    // 0x1408c2039: and r15d, ebx
    r15 = t139;

    // 0x1408c203c: or r15d, r9d
    r15 = t140;

    // 0x1408c203f: or r15d, r14d
    r15 = t141;

    // 0x1408c2044: adc r10w, 0
    r10 = t142;

    // 0x1408c204d: mov r11, qword ptr [rdx + 8]
    r11 = v2048;

    // 0x1408c2051: mov r14, qword ptr [rdx + 0x30]
    r14 = v2050;

    // 0x1408c2060: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x1408c206e: mov rax, qword ptr [rdx + 0x198]
    rax = v2729;

    // 0x1408c2079: mov rax, qword ptr [rdx + 0x1a0]
    rax = v2742;

    // 0x1408c2091: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2918;

    // 0x1408c2095: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2956;

    // 0x1408c20a0: sub r10d, r15d
    r10 = t143;

    // 0x1408c20a3: add r10d, 0xc4
    r10 = t144;

    // 0x1408c20aa: shl r10, 0x34
    r10 = t145;

    // 0x1408c20b8: and rdi, rax
    rdi = t146;

    // 0x1408c20bb: or rdi, r10
    rdi = t147;

    // 0x1408c20be: mov rax, qword ptr [rbp - 0x40]
    rax = v4160;

    // 0x1408c20c2: or rax, qword ptr [rbp - 0x58]
    rax = v3794;

    // 0x1408c20c6: or rax, qword ptr [rbp - 0x60]
    rax = v3869;

    // 0x1408c20ce: mov r15, qword ptr [rbp - 0x50]
    r15 = v3479;

    // 0x1408c20d2: or r15, qword ptr [rbp - 0x28]
    r15 = v5444;

    // 0x1408c20d6: or r15, qword ptr [rbp - 0x20]
    r15 = v5446;

    // 0x1408c20da: or r15, rax
    r15 = v5453;

    // 0x1408c20dd: or r15, rsi
    r15 = v5460;

    // 0x1408c20e0: sub r11, rdi
    r11 = t148;

    // 0x1408c20e3: imul r11, r15
    r11 = t149;

    // 0x1408c20e7: add r11, rdi
    r11 = t150;

    // 0x1408c20ea: mov r8, qword ptr [rbp - 0x30]
    r8 = v3968;

    // 0x1408c20ee: mov rsi, r8
    rsi = v5494;

    // 0x1408c20ff: mov rax, rsi
    rax = v5498;

    // 0x1408c2105: mov rdi, rax
    rdi = v5509;

    // 0x1408c211a: mov rdx, r8
    rdx = v5494;

    // 0x1408c2137: add rax, rdi
    rax = v5514;

    // 0x1408c2162: mov rcx, rax
    rcx = v5571;

    // 0x1408c2169: mov rdi, rax
    rdi = v5571;

    // 0x1408c21ac: mov r12, rax
    r12 = v5571;

    // 0x1408c21eb: mov r13, qword ptr [rbp - 0x68]
    r13 = v4685;

    // 0x1408c21ef: mov r8, qword ptr [rbp - 0x38]
    r8 = v4953;

    // 0x1408c2222: sub r14, rsi
    r14 = t151;

    // 0x1408c2225: imul r14, r15
    r14 = t152;

    // 0x1408c2229: add r14, rsi
    r14 = t153;

    // 0x1408c223a: add rdx, qword ptr [rbp - 0xb8]
    rdx = t154;

    // 0x1408c224b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2865;

    // 0x1408c2253: add rdx, rax
    rdx = t155;

    // 0x1408c227b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2835;

    // 0x1408c228d: mov r11, qword ptr [rbp - 0x70]
    r11 = v4779;

    // 0x1408c2291: or rcx, r11
    rcx = v6074;

    // 0x1408c2294: imul rdx, rcx
    rdx = v6028;

    // 0x1408c2298: add rsi, rdx
    rsi = t156;

    // 0x1408c22a2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3461;

    // 0x1408c22a9: or rdx, qword ptr [rbp - 0xd0]
    rdx = t157;

    // 0x1408c22b0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3357;

    // 0x1408c22b7: or r9, rdx
    r9 = t158;

    // 0x1408c22c8: mov r12, qword ptr [rbp - 0x30]
    r12 = v3968;

    // 0x1408c22d0: or r9, qword ptr [rbp - 0x20]
    r9 = v6124;

    // 0x1408c22d4: or r9, qword ptr [rbp - 0x18]
    r9 = v6141;

    // 0x1408c22e6: mov rdx, r9
    rdx = v6155;

    // 0x1408c22ed: add rdx, r8
    rdx = v6137;

    // 0x1408c22f4: mov rbx, r9
    rbx = v6175;

    // 0x1408c2301: mov r8, qword ptr [rbp - 0x98]
    r8 = v4554;

    // 0x1408c2313: mov r9, r12
    r9 = v6135;

    // 0x1408c2316: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5333;

    // 0x1408c2321: add r9, rdi
    r9 = v6209;

    // 0x1408c233a: add r10, r9
    r10 = v6233;

    // 0x1408c233d: mov r9, r12
    r9 = v6135;

    // 0x1408c2344: add r10, rbx
    r10 = v6243;

    // 0x1408c2347: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4657;

    // 0x1408c234f: sub r9, r10
    r9 = v6253;

    // 0x1408c2352: add r9, rbx
    r9 = v6179;

    // 0x1408c2355: add r10, rdx
    r10 = v6167;

    // 0x1408c2358: mov rbx, r11
    rbx = v6081;

    // 0x1408c235f: add r10, r9
    r10 = v6297;

    // 0x1408c2369: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5307;

    // 0x1408c237d: imul rdx, rcx
    rdx = v6332;

    // 0x1408c2398: imul r15, qword ptr [rbp - 0xd8]
    r15 = t159;

    // 0x1408c23aa: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3026;

    // 0x1408c23b4: add r15, rax
    r15 = t160;

    // 0x1408c23be: mov r15, qword ptr [rbp - 0x88]
    r15 = v5320;

    // 0x1408c23c5: mov rcx, r15
    rcx = v6408;

    // 0x1408c23c8: sub rcx, rdx
    rcx = t161;

    // 0x1408c23d5: imul rdx, r15
    rdx = t162;

    // 0x1408c23d9: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3168;

    // 0x1408c23e0: add rdx, r9
    rdx = t163;

    // 0x1408c23e3: mov r10, qword ptr [rbp - 0x50]
    r10 = v3479;

    // 0x1408c23e7: imul rdx, r10
    rdx = t164;

    // 0x1408c23eb: sub rcx, rdx
    rcx = t165;

    // 0x1408c23f8: add rcx, rsi
    rcx = t166;

    // 0x1408c23fb: mov r11, qword ptr [rbp - 0x90]
    r11 = v5346;

    // 0x1408c2402: sub r15, r11
    r15 = t167;

    // 0x1408c2409: add r15, r11
    r15 = v6460;

    // 0x1408c241a: sub r9, rdx
    r9 = t168;

    // 0x1408c241d: add r9, rsi
    r9 = t169;

    // 0x1408c2420: add rdx, rax
    rdx = t170;

    // 0x1408c2423: mov r15, qword ptr [rbp - 0x20]
    r15 = v4290;

    // 0x1408c2427: mov rax, qword ptr [rbp - 0x18]
    rax = v5426;

    // 0x1408c242b: or rax, r15
    rax = v6512;

    // 0x1408c2432: sub r9, rax
    r9 = v6496;

    // 0x1408c2435: sub rcx, rax
    rcx = v6452;

    // 0x1408c2438: add rdx, rax
    rdx = v6504;

    // 0x1408c243f: sub rcx, r9
    rcx = v6535;

    // 0x1408c2442: add rdx, r9
    rdx = v6543;

    // 0x1408c2445: mov r12, rbx
    r12 = v6295;

    // 0x1408c244c: add rdx, rcx
    rdx = v6563;

    // 0x1408c2460: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4897;

    // 0x1408c246a: mov r9, qword ptr [rbp - 0x58]
    r9 = v3794;

    // 0x1408c247c: sub rcx, rax
    rcx = v6614;

    // 0x1408c247f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4160;

    // 0x1408c2487: add rcx, rax
    rcx = v6610;

    // 0x1408c248a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3208;

    // 0x1408c2491: add r8, rdx
    r8 = t171;

    // 0x1408c24a1: sub rdx, rcx
    rdx = v6598;

    // 0x1408c24b5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5333;

    // 0x1408c24b9: sub rdi, rcx
    rdi = v6680;

    // 0x1408c24bc: sub rdi, rsi
    rdi = v6682;

    // 0x1408c24cc: add rsi, rcx
    rsi = v6630;

    // 0x1408c24d9: add rcx, rsi
    rcx = v6716;

    // 0x1408c24e0: add rcx, rdx
    rcx = v6718;

    // 0x1408c24f4: mov rdx, r8
    rdx = v6640;

    // 0x1408c24f7: sub rcx, r8
    rcx = t172;

    // 0x1408c24fe: sub r11, rdx
    r11 = t173;

    // 0x1408c2501: mov rsi, rdx
    rsi = v6751;

    // 0x1408c2504: sub r11, rcx
    r11 = v6765;

    // 0x1408c2511: add rdx, r11
    rdx = t174;

    // 0x1408c2514: add rcx, rsi
    rcx = v6773;

    // 0x1408c2521: add rsi, rcx
    rsi = t175;

    // 0x1408c2528: add rsi, rdx
    rsi = v6803;

    // 0x1408c2540: add rcx, r14
    rcx = v6838;

    // 0x1408c255f: add rax, rcx
    rax = v6650;

    // 0x1408c2573: imul rax, r10
    rax = t176;

    // 0x1408c2581: imul rdx, r10
    rdx = t177;

    // 0x1408c258f: add rcx, rdx
    rcx = t178;

    // 0x1408c2596: sub rdx, rcx
    rdx = v6900;

    // 0x1408c25a3: add rsi, rdx
    rsi = t179;

    // 0x1408c25ab: sub rdx, rsi
    rdx = v6918;

    // 0x1408c25b8: add rdi, rdx
    rdi = t180;

    // 0x1408c25bf: sub rdx, rdi
    rdx = v6940;

    // 0x1408c25cc: add r8, rdx
    r8 = t181;

    // 0x1408c25d3: sub rdx, r8
    rdx = v6962;

    // 0x1408c25e0: add r9, rdx
    r9 = t182;

    // 0x1408c25e8: sub rdx, r9
    rdx = v6984;

    // 0x1408c25f5: add r10, rdx
    r10 = t183;

    // 0x1408c25fc: add rax, qword ptr [rbp - 0x48]
    rax = t184;

    // 0x1408c2600: add rax, rcx
    rax = v7028;

    // 0x1408c2603: add rax, rsi
    rax = v7036;

    // 0x1408c2606: add rax, rdi
    rax = v7044;

    // 0x1408c2609: add rax, r8
    rax = v7052;

    // 0x1408c260c: add rax, r9
    rax = v7060;

    // 0x1408c260f: add rax, r10
    rax = v7068;

    // 0x1408c261c: add rcx, rax
    rcx = t185;

    // 0x1408c261f: add rcx, qword ptr [rbp - 0x38]
    rcx = t186;

    // 0x1408c2623: mov r12, r13
    r12 = v5890;

    // 0x1408c262d: pop rbp
    rbp = v2057;

    // 0x1403ca6b2: mov rsp, r12
    rsp = v7102;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5486;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5991;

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
    rsi = v6094;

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
    rax = v6301;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6354;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6389;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6577;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7186;

    // 0x14001603c: mov rax, rcx
    rax = v7130;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7130;

    // 0x140016056: imul r10, r9
    r10 = t187;

    // 0x14001605a: mov rbx, r10
    rbx = v7274;

    // 0x14001605d: shr rbx, 0x20
    rbx = t188;

    // 0x140016061: mov rcx, r10
    rcx = v7274;

    // 0x140016064: shr rcx, 0x3c
    rcx = t189;

    // 0x140016068: shr rbx, cl
    rbx = t190;

    // 0x14001606b: xor rbx, r10
    rbx = t191;

    // 0x14001606e: imul rbx, r9
    rbx = t192;

    // 0x140016072: xor rbx, rax
    rbx = t193;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t194;

    // 0x140016099: xor rdi, rax
    rdi = t195;

    // 0x14001609c: xor rdi, rcx
    rdi = t196;

    // 0x14001609f: imul rbx, rdx
    rbx = t197;

    // 0x1400160aa: sub rax, rbx
    rax = t198;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7349;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee77 = t206;
    *(uint8_t*)0x7fff001fee76 = t207;
    *(uint8_t*)0x7fff001fee75 = t208;
    *(uint8_t*)0x7fff001fee74 = t209;
    *(uint8_t*)0x7fff001fee73 = t210;
    *(uint8_t*)0x7fff001fee72 = t211;
    *(uint8_t*)0x7fff001fee71 = t212;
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
    *(uint8_t*)0x7fff001fee97 = t213;
    *(uint8_t*)0x7fff001fee96 = t214;
    *(uint8_t*)0x7fff001fee95 = t215;
    *(uint8_t*)0x7fff001fee94 = t216;
    *(uint8_t*)0x7fff001fee93 = t217;
    *(uint8_t*)0x7fff001fee92 = t218;
    *(uint8_t*)0x7fff001fee91 = t219;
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
    *(uint8_t*)0x7fff001feecf = t220;
    *(uint8_t*)0x7fff001feece = t221;
    *(uint8_t*)0x7fff001feecd = t222;
    *(uint8_t*)0x7fff001feecc = t223;
    *(uint8_t*)0x7fff001feecb = t224;
    *(uint8_t*)0x7fff001feeca = t225;
    *(uint8_t*)0x7fff001feec9 = t226;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001fef2f = t234;
    *(uint8_t*)0x7fff001fef2e = t235;
    *(uint8_t*)0x7fff001fef2d = t236;
    *(uint8_t*)0x7fff001fef2c = t237;
    *(uint8_t*)0x7fff001fef2b = t238;
    *(uint8_t*)0x7fff001fef2a = t239;
    *(uint8_t*)0x7fff001fef29 = t240;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t241;
    *(uint8_t*)0x7fff001fef3e = t242;
    *(uint8_t*)0x7fff001fef3d = t243;
    *(uint8_t*)0x7fff001fef3c = t244;
    *(uint8_t*)0x7fff001fef3b = t245;
    *(uint8_t*)0x7fff001fef3a = t246;
    *(uint8_t*)0x7fff001fef39 = t247;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t248;
    *(uint8_t*)0x7fff001fef46 = t249;
    *(uint8_t*)0x7fff001fef45 = t250;
    *(uint8_t*)0x7fff001fef44 = t251;
    *(uint8_t*)0x7fff001fef43 = t252;
    *(uint8_t*)0x7fff001fef42 = t253;
    *(uint8_t*)0x7fff001fef41 = t254;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t255;
    *(uint8_t*)0x7fff001fef66 = t256;
    *(uint8_t*)0x7fff001fef65 = t257;
    *(uint8_t*)0x7fff001fef64 = t258;
    *(uint8_t*)0x7fff001fef63 = t259;
    *(uint8_t*)0x7fff001fef62 = t260;
    *(uint8_t*)0x7fff001fef61 = t261;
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
    *(uint8_t*)0x7fff001fef97 = t262;
    *(uint8_t*)0x7fff001fef96 = t263;
    *(uint8_t*)0x7fff001fef95 = t264;
    *(uint8_t*)0x7fff001fef94 = t265;
    *(uint8_t*)0x7fff001fef93 = t266;
    *(uint8_t*)0x7fff001fef92 = t267;
    *(uint8_t*)0x7fff001fef91 = t268;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t269;
    *(uint8_t*)0x7fff001fef9e = t270;
    *(uint8_t*)0x7fff001fef9d = t271;
    *(uint8_t*)0x7fff001fef9c = t272;
    *(uint8_t*)0x7fff001fef9b = t273;
    *(uint8_t*)0x7fff001fef9a = t274;
    *(uint8_t*)0x7fff001fef99 = t275;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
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

    // 0x140397feb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412a1530: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412a153e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1412a1550: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1412a1562: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1412a1577: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1408c1875: push rbp
    *(uint8_t*)0x7fff001fee37 = t255;
    *(uint8_t*)0x7fff001fee36 = t256;
    *(uint8_t*)0x7fff001fee35 = t257;
    *(uint8_t*)0x7fff001fee34 = t258;
    *(uint8_t*)0x7fff001fee33 = t259;
    *(uint8_t*)0x7fff001fee32 = t260;
    *(uint8_t*)0x7fff001fee31 = t261;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408c18b1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf5e4d388ce099cba;

    // 0x1408c18c0: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x1408c18e8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2918;

    // 0x1408c1909: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x1;
    *(uint8_t*)0x7fff001fed81 = 0x60;
    *(uint64_t*)0x7fff001fed80 = v2956;

    // 0x1408c194b: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xd1;
    *(uint8_t*)0x7fff001fed56 = 0x32;
    *(uint8_t*)0x7fff001fed55 = 0x6c;
    *(uint8_t*)0x7fff001fed54 = 0xfd;
    *(uint8_t*)0x7fff001fed53 = 0xe3;
    *(uint8_t*)0x7fff001fed52 = 0xb;
    *(uint8_t*)0x7fff001fed51 = 0xc9;
    *(uint64_t*)0x7fff001fed50 = v3026;

    // 0x1408c19c7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0x80;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xe0;
    *(uint8_t*)0x7fff001fed49 = 0xf;
    *(uint64_t*)0x7fff001fed48 = v3168;

    // 0x1408c19d9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t283;
    *(uint8_t*)0x7fff001fed5e = t284;
    *(uint8_t*)0x7fff001fed5d = t285;
    *(uint8_t*)0x7fff001fed5c = t286;
    *(uint8_t*)0x7fff001fed5b = t287;
    *(uint8_t*)0x7fff001fed5a = t288;
    *(uint8_t*)0x7fff001fed59 = t289;
    *(uint64_t*)0x7fff001fed58 = v3189;

    // 0x1408c19e3: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t290;
    *(uint8_t*)0x7fff001fed46 = t291;
    *(uint8_t*)0x7fff001fed45 = t292;
    *(uint8_t*)0x7fff001fed44 = t293;
    *(uint8_t*)0x7fff001fed43 = t294;
    *(uint8_t*)0x7fff001fed42 = t295;
    *(uint8_t*)0x7fff001fed41 = t296;
    *(uint64_t*)0x7fff001fed40 = v3208;

    // 0x1408c1a0c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3259;

    // 0x1408c1a20: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t297;
    *(uint8_t*)0x7fff001fed7e = t298;
    *(uint8_t*)0x7fff001fed7d = t299;
    *(uint8_t*)0x7fff001fed7c = t300;
    *(uint8_t*)0x7fff001fed7b = t301;
    *(uint8_t*)0x7fff001fed7a = t302;
    *(uint8_t*)0x7fff001fed79 = t303;
    *(uint64_t*)0x7fff001fed78 = v3113;

    // 0x1408c1a5b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3357;

    // 0x1408c1aa5: cmp r11, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x1408c1aac: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3461;

    // 0x1408c1abb: and ecx, eax
    *(bytes<0>*)<sym> = t305;

    // 0x1408c1ac0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t306;
    *(uint8_t*)0x7fff001fede6 = t307;
    *(uint8_t*)0x7fff001fede5 = t308;
    *(uint8_t*)0x7fff001fede4 = t309;
    *(uint8_t*)0x7fff001fede3 = t310;
    *(uint8_t*)0x7fff001fede2 = t311;
    *(uint8_t*)0x7fff001fede1 = t312;
    *(uint64_t*)0x7fff001fede0 = v3479;

    // 0x1408c1b7a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
    *(uint64_t*)0x7fff001fee20 = v3499;

    // 0x1408c1bca: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3794;

    // 0x1408c1c07: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3869;

    // 0x1408c1c38: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbb5da4095bbad880;

    // 0x1408c1cfa: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4160;

    // 0x1408c1d25: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3968;

    // 0x1408c1d57: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc63ff6289f389736;

    // 0x1408c1d6a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4290;

    // 0x1408c1dbe: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6f83789d1a216c67;

    // 0x1408c1dc1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1408c1dcf: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6f83789d1a216c68;

    // 0x1408c1dd5: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x16;
    *(uint8_t*)0x7fff001fedbe = 0x4b;
    *(uint8_t*)0x7fff001fedbd = 0xae;
    *(uint8_t*)0x7fff001fedbc = 0x80;
    *(uint8_t*)0x7fff001fedbb = 0x10;
    *(uint8_t*)0x7fff001fedba = 0x74;
    *(uint8_t*)0x7fff001fedb9 = 0x83;
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x1408c1eac: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4657;

    // 0x1408c1ecb: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0xb9;
    *(uint8_t*)0x7fff001fed9e = 0x6;
    *(uint8_t*)0x7fff001fed9d = 0x46;
    *(uint8_t*)0x7fff001fed9c = 0x2f;
    *(uint8_t*)0x7fff001fed9b = 0x9d;
    *(uint8_t*)0x7fff001fed9a = 0x38;
    *(uint8_t*)0x7fff001fed99 = 0x78;
    *(uint64_t*)0x7fff001fed98 = v4554;

    // 0x1408c1f04: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb784011fe96383dc;

    // 0x1408c1f41: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x50;
    *(uint8_t*)0x7fff001fed8e = 0xd9;
    *(uint8_t*)0x7fff001fed8d = 0x9b;
    *(uint8_t*)0x7fff001fed8c = 0x80;
    *(uint8_t*)0x7fff001fed8b = 0xd2;
    *(uint8_t*)0x7fff001fed8a = 0xbf;
    *(uint8_t*)0x7fff001fed89 = 0x7f;
    *(uint64_t*)0x7fff001fed88 = v4835;

    // 0x1408c1f67: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x6a;
    *(uint8_t*)0x7fff001fed96 = 0x81;
    *(uint8_t*)0x7fff001fed95 = 0x1e;
    *(uint8_t*)0x7fff001fed94 = 0x16;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0x33;
    *(uint8_t*)0x7fff001fed91 = 0x7a;
    *(uint64_t*)0x7fff001fed90 = v4897;

    // 0x1408c1f88: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4779;

    // 0x1408c1f8f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t320;
    *(uint8_t*)0x7fff001fedfe = t321;
    *(uint8_t*)0x7fff001fedfd = t322;
    *(uint8_t*)0x7fff001fedfc = t323;
    *(uint8_t*)0x7fff001fedfb = t324;
    *(uint8_t*)0x7fff001fedfa = t325;
    *(uint8_t*)0x7fff001fedf9 = t326;
    *(uint64_t*)0x7fff001fedf8 = v4953;

    // 0x1408c1f9d: mov r9d, r14d
    *(bytes<0>*)<sym> = t327;

    // 0x1408c1fa0: and r9d, r12d
    *(bytes<0>*)<sym> = t328;

    // 0x1408c1fa9: mov eax, r14d
    *(bytes<0>*)<sym> = t327;

    // 0x1408c1fac: and eax, r10d
    *(bytes<0>*)<sym> = t329;

    // 0x1408c1faf: add eax, eax
    *(bytes<0>*)<sym> = t330;

    // 0x1408c1fb1: add r10d, r14d
    *(bytes<0>*)<sym> = t331;

    // 0x1408c1fb4: and r10d, r12d
    *(bytes<0>*)<sym> = t332;

    // 0x1408c1fb7: neg eax
    *(bytes<0>*)<sym> = t333;

    // 0x1408c1fb9: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t334;

    // 0x1408c1fbd: add edi, 0xd2b6e5
    *(bytes<0>*)<sym> = t335;

    // 0x1408c1fc3: and edi, r12d
    *(bytes<0>*)<sym> = t336;

    // 0x1408c1fcd: mov ecx, eax
    *(bytes<0>*)<sym> = t337;

    // 0x1408c1fcf: and ecx, r12d
    *(bytes<0>*)<sym> = t338;

    // 0x1408c1fd9: and r8d, 0x2a8019e
    *(bytes<0>*)<sym> = t339;

    // 0x1408c1fe2: cmp edi, r10d
    *(bytes<0>*)<sym> = t340;

    // 0x1408c1fe8: cmp r10d, r9d
    *(bytes<0>*)<sym> = t341;

    // 0x1408c1feb: adc eax, 0x15400cf
    *(bytes<0>*)<sym> = t342;

    // 0x1408c1ff3: sub r9d, r8d
    *(bytes<0>*)<sym> = t343;

    // 0x1408c1ff6: sub r9d, ebx
    *(bytes<0>*)<sym> = t344;

    // 0x1408c2003: and r11d, r12d
    *(bytes<0>*)<sym> = t345;

    // 0x1408c2011: and r14d, 0x188
    *(bytes<0>*)<sym> = t346;

    // 0x1408c2018: and eax, r12d
    *(bytes<0>*)<sym> = t347;

    // 0x1408c201e: cmp r11d, eax
    *(bytes<0>*)<sym> = t348;

    // 0x1408c2025: or r8d, ebx
    *(bytes<0>*)<sym> = t349;

    // 0x1408c2028: neg r8d
    *(bytes<0>*)<sym> = t350;

    // 0x1408c202e: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t351;

    // 0x1408c2039: and r15d, ebx
    *(bytes<0>*)<sym> = t352;

    // 0x1408c203c: or r15d, r9d
    *(bytes<0>*)<sym> = t353;

    // 0x1408c203f: or r15d, r14d
    *(bytes<0>*)<sym> = t354;

    // 0x1408c2042: cmp eax, ecx
    *(bytes<0>*)<sym> = t355;

    // 0x1408c2049: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v4685;

    // 0x1408c205c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5307;

    // 0x1408c2067: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t356;
    *(uint8_t*)0x7fff001fedae = t357;
    *(uint8_t*)0x7fff001fedad = t358;
    *(uint8_t*)0x7fff001fedac = t359;
    *(uint8_t*)0x7fff001fedab = t360;
    *(uint8_t*)0x7fff001fedaa = t361;
    *(uint8_t*)0x7fff001feda9 = t362;
    *(uint64_t*)0x7fff001feda8 = v5320;

    // 0x1408c2075: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x77;
    *(uint8_t*)0x7fff001fee26 = 0xa9;
    *(uint8_t*)0x7fff001fee25 = 0x5e;
    *(uint8_t*)0x7fff001fee24 = 0xc3;
    *(uint8_t*)0x7fff001fee23 = 0xd9;
    *(uint8_t*)0x7fff001fee22 = 0xbb;
    *(uint8_t*)0x7fff001fee21 = 0xc;
    *(uint64_t*)0x7fff001fee20 = v5333;

    // 0x1408c2080: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x6b;
    *(uint8_t*)0x7fff001feda6 = 0x91;
    *(uint8_t*)0x7fff001feda5 = 0x6a;
    *(uint8_t*)0x7fff001feda4 = 0xc5;
    *(uint8_t*)0x7fff001feda3 = 0x66;
    *(uint8_t*)0x7fff001feda2 = 0x51;
    *(uint8_t*)0x7fff001feda1 = 0x46;
    *(uint64_t*)0x7fff001feda0 = v5346;

    // 0x1408c209c: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5363;

    // 0x1408c20a0: sub r10d, r15d
    *(bytes<0>*)<sym> = t363;

    // 0x1408c20a3: add r10d, 0xc4
    *(bytes<0>*)<sym> = t364;

    // 0x1408c20ca: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5426;

    // 0x1408c2179: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c2182: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c21c1: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c21d5: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c21e8: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408c21f3: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = t365;
    *(uint8_t*)0x7fff001fee46 = t366;
    *(uint8_t*)0x7fff001fee45 = t367;
    *(uint8_t*)0x7fff001fee44 = t368;
    *(uint8_t*)0x7fff001fee43 = t369;
    *(uint8_t*)0x7fff001fee42 = t370;
    *(uint8_t*)0x7fff001fee41 = t371;
    *(uint64_t*)0x7fff001fee40 = v5892;

    // 0x1408c21f7: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
    *(uint64_t*)0x7fff001fee48 = v5486;

    // 0x1408c222c: mov qword ptr [r13 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
    *(uint64_t*)0x7fff001fee70 = v5991;

    // 0x1408c229b: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
    *(uint64_t*)0x7fff001feec8 = v6094;

    // 0x1408c2362: mov qword ptr [r13 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6301;

    // 0x1408c2391: mov qword ptr [r13 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6354;

    // 0x1408c23b7: mov qword ptr [r13 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
    *(uint64_t*)0x7fff001fef98 = v6389;

    // 0x1408c244f: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
    *(uint64_t*)0x7fff001fefb0 = v6577;

    // 0x1408c24e3: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6730;

    // 0x1408c252b: mov qword ptr [r13 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t407;
    *(uint8_t*)0x7fff001fefe6 = t408;
    *(uint8_t*)0x7fff001fefe5 = t409;
    *(uint8_t*)0x7fff001fefe4 = t410;
    *(uint8_t*)0x7fff001fefe3 = t411;
    *(uint8_t*)0x7fff001fefe2 = t412;
    *(uint8_t*)0x7fff001fefe1 = t413;
    *(uint64_t*)0x7fff001fefe0 = v6815;

    // 0x1408c2543: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6840;

    // 0x1408c2562: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6873;

    // 0x1403ca6b5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ca6ba;

    // 0x1403ca6c2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1403ca6c6;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t414;
    *(uint8_t*)0x7fff001feff6 = t415;
    *(uint8_t*)0x7fff001feff5 = t416;
    *(uint8_t*)0x7fff001feff4 = t417;
    *(uint8_t*)0x7fff001feff3 = t418;
    *(uint8_t*)0x7fff001feff2 = t419;
    *(uint8_t*)0x7fff001feff1 = t420;
    *(uint64_t*)0x7fff001feff0 = v7142;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t421;
    *(uint8_t*)0x7fff001fefee = t422;
    *(uint8_t*)0x7fff001fefed = t423;
    *(uint8_t*)0x7fff001fefec = t424;
    *(uint8_t*)0x7fff001fefeb = t425;
    *(uint8_t*)0x7fff001fefea = t426;
    *(uint8_t*)0x7fff001fefe9 = t427;
    *(uint64_t*)0x7fff001fefe8 = v7150;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t428;
    *(uint8_t*)0x7fff001fefe6 = t429;
    *(uint8_t*)0x7fff001fefe5 = t430;
    *(uint8_t*)0x7fff001fefe4 = t431;
    *(uint8_t*)0x7fff001fefe3 = t432;
    *(uint8_t*)0x7fff001fefe2 = t433;
    *(uint8_t*)0x7fff001fefe1 = t434;
    *(uint64_t*)0x7fff001fefe0 = v7182;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t435;
    *(uint8_t*)0x7fff001fefde = t436;
    *(uint8_t*)0x7fff001fefdd = t437;
    *(uint8_t*)0x7fff001fefdc = t438;
    *(uint8_t*)0x7fff001fefdb = t439;
    *(uint8_t*)0x7fff001fefda = t440;
    *(uint8_t*)0x7fff001fefd9 = t441;
    *(uint64_t*)0x7fff001fefd8 = v7180;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff047 = t442;
    *(uint8_t*)0x7fff001ff046 = t443;
    *(uint8_t*)0x7fff001ff045 = t444;
    *(uint8_t*)0x7fff001ff044 = t445;
    *(uint8_t*)0x7fff001ff043 = t446;
    *(uint8_t*)0x7fff001ff042 = t447;
    *(uint8_t*)0x7fff001ff041 = t448;
    *(uint64_t*)0x7fff001ff040 = v7136;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x7e4e814fe662d4ea: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t449;
    *(uint8_t*)0x7e4e814fe662d4ea = t449;

    // 0x7e4e814fe662d4ec: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t450;
    *(uint8_t*)0x7e4e814fe662d4ea = t450;

    // 0x7e4e814fe662d4ee: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t451;
    *(uint8_t*)0x7e4e814fe662d4ea = t451;

    // 0x7e4e814fe662d4f0: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t452;
    *(uint8_t*)0x7e4e814fe662d4ea = t452;

    // 0x7e4e814fe662d4f2: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t453;
    *(uint8_t*)0x7e4e814fe662d4ea = t453;

    // 0x7e4e814fe662d4f4: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t454;
    *(uint8_t*)0x7e4e814fe662d4ea = t454;

    // 0x7e4e814fe662d4f6: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t455;
    *(uint8_t*)0x7e4e814fe662d4ea = t455;

    // 0x7e4e814fe662d4f8: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t456;
    *(uint8_t*)0x7e4e814fe662d4ea = t456;

    // 0x7e4e814fe662d4fa: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t457;
    *(uint8_t*)0x7e4e814fe662d4ea = t457;

    // 0x7e4e814fe662d4fc: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t458;
    *(uint8_t*)0x7e4e814fe662d4ea = t458;

    // 0x7e4e814fe662d4fe: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t459;
    *(uint8_t*)0x7e4e814fe662d4ea = t459;

    // 0x7e4e814fe662d500: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t460;
    *(uint8_t*)0x7e4e814fe662d4ea = t460;

    // 0x7e4e814fe662d502: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t461;
    *(uint8_t*)0x7e4e814fe662d4ea = t461;

    // 0x7e4e814fe662d504: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t462;
    *(uint8_t*)0x7e4e814fe662d4ea = t462;

    // 0x7e4e814fe662d506: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t463;
    *(uint8_t*)0x7e4e814fe662d4ea = t463;

    // 0x7e4e814fe662d508: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t464;
    *(uint8_t*)0x7e4e814fe662d4ea = t464;

    // 0x7e4e814fe662d50a: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t465;
    *(uint8_t*)0x7e4e814fe662d4ea = t465;

    // 0x7e4e814fe662d50c: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t466;
    *(uint8_t*)0x7e4e814fe662d4ea = t466;

    // 0x7e4e814fe662d50e: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t467;
    *(uint8_t*)0x7e4e814fe662d4ea = t467;

    // 0x7e4e814fe662d510: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t468;
    *(uint8_t*)0x7e4e814fe662d4ea = t468;

    // 0x7e4e814fe662d512: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t469;
    *(uint8_t*)0x7e4e814fe662d4ea = t469;

    // 0x7e4e814fe662d514: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t470;
    *(uint8_t*)0x7e4e814fe662d4ea = t470;

    // 0x7e4e814fe662d516: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t471;
    *(uint8_t*)0x7e4e814fe662d4ea = t471;

    // 0x7e4e814fe662d518: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t472;
    *(uint8_t*)0x7e4e814fe662d4ea = t472;

    // 0x7e4e814fe662d51a: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t473;
    *(uint8_t*)0x7e4e814fe662d4ea = t473;

    // 0x7e4e814fe662d51c: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t474;
    *(uint8_t*)0x7e4e814fe662d4ea = t474;

    // 0x7e4e814fe662d51e: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t475;
    *(uint8_t*)0x7e4e814fe662d4ea = t475;

    // 0x7e4e814fe662d520: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t476;
    *(uint8_t*)0x7e4e814fe662d4ea = t476;

    // 0x7e4e814fe662d522: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t477;
    *(uint8_t*)0x7e4e814fe662d4ea = t477;

    // 0x7e4e814fe662d524: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t478;
    *(uint8_t*)0x7e4e814fe662d4ea = t478;

    // 0x7e4e814fe662d526: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t479;
    *(uint8_t*)0x7e4e814fe662d4ea = t479;

    // 0x7e4e814fe662d528: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t480;
    *(uint8_t*)0x7e4e814fe662d4ea = t480;

    // 0x7e4e814fe662d52a: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t481;
    *(uint8_t*)0x7e4e814fe662d4ea = t481;

    // 0x7e4e814fe662d52c: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t482;
    *(uint8_t*)0x7e4e814fe662d4ea = t482;

    // 0x7e4e814fe662d52e: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t483;
    *(uint8_t*)0x7e4e814fe662d4ea = t483;

    // 0x7e4e814fe662d530: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t484;
    *(uint8_t*)0x7e4e814fe662d4ea = t484;

    // 0x7e4e814fe662d532: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t485;
    *(uint8_t*)0x7e4e814fe662d4ea = t485;

    // 0x7e4e814fe662d534: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t486;
    *(uint8_t*)0x7e4e814fe662d4ea = t486;

    // 0x7e4e814fe662d536: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t487;
    *(uint8_t*)0x7e4e814fe662d4ea = t487;

    // 0x7e4e814fe662d538: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t488;
    *(uint8_t*)0x7e4e814fe662d4ea = t488;

    // 0x7e4e814fe662d53a: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t489;
    *(uint8_t*)0x7e4e814fe662d4ea = t489;

    // 0x7e4e814fe662d53c: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t490;
    *(uint8_t*)0x7e4e814fe662d4ea = t490;

    // 0x7e4e814fe662d53e: add byte ptr [rax], al
    *(uint8_t*)0x7e4e814fe662d4ea = t491;
    *(uint8_t*)0x7e4e814fe662d4ea = t491;
```
