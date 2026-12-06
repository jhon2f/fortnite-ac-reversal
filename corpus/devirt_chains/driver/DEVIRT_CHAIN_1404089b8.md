# Devirtualized pseudocode — chain driver_1404089b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404089b8` |
| seed | `0x6bdb314576ced61b` |
| insns_emulated | `3542` |
| expected_insns | `897` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 848 |
| raw mem_writes | 6296 |
| stmts after lifting | 2062 |
| constant-only writes before fold | 903 |
| constant-only writes after fold  | 903 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 419 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff04c
   rcx = 0xe
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1430
```

## CSE common sub-expressions

```
    t1 = (v2987 ^ v2983)
    t2 = (v2989 * v2983)
    t3 = (v3000 >> 0x3c)
    t4 = (v3009 >> 0x20)
    t5 = (v3011 >> (zext<64>(extract<7:0>(v3002)) & 0x3f))
    t6 = (v3027 ^ v3025)
    t7 = (v3031 * v3025)
    t8 = (v3042 >> 0x3c)
    t9 = (v3051 >> 0x20)
   t10 = (v3053 >> (zext<64>(extract<7:0>(v3044)) & 0x3f))
   t11 = (v3018 ^ v2996)
   t12 = (v3067 * v2983)
   t13 = (v3060 ^ v3038)
   t14 = (v3078 * v3025)
   t15 = (v3085 ^ v3074)
   t16 = (v3096 + v3089)
   t17 = (v3108 ^ v3106)
   t18 = (v3110 * v3106)
   t19 = (v3121 >> 0x3c)
   t20 = (v3130 >> 0x20)
   t21 = (v3132 >> (zext<64>(extract<7:0>(v3123)) & 0x3f))
   t22 = (v3139 ^ v3117)
   t23 = (v3146 * v3106)
   t24 = (v3153 ^ v3074)
   t25 = (v3164 ^ v3157)
   t26 = (v3175 ^ v3173)
   t27 = (v3188 * v3173)
   t28 = (v3199 >> 0x3c)
   t29 = (v3208 >> 0x20)
   t30 = (v3210 >> (zext<64>(extract<7:0>(v3201)) & 0x3f))
   t31 = (v3217 ^ v3195)
   t32 = (v3224 * v3173)
   t33 = (v3231 ^ v3074)
   t34 = (v3242 ^ v3235)
   t35 = (v3244 | v3166)
   t36 = concat(0x0, ((v3263 == 1) ? 0x1 : 0x0))
   t37 = (v3269 ^ v3267)
   t38 = (v3271 * v3267)
   t39 = (v3282 >> 0x3c)
   t40 = (v3291 >> 0x20)
   t41 = (v3293 >> (zext<64>(extract<7:0>(v3284)) & 0x3f))
   t42 = (v3300 ^ v3278)
   t43 = (v3307 * v3267)
   t44 = (v3314 ^ v3074)
   t45 = concat(0x0, ((v3333 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3339)
   t47 = (v3364 ^ v3362)
   t48 = (v3366 * v3362)
   t49 = (v3377 >> 0x3c)
   t50 = (v3386 >> 0x20)
   t51 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
   t52 = (v3395 ^ v3373)
   t53 = (v3411 ^ v3409)
   t54 = (v3413 * v3409)
   t55 = (v3424 >> 0x3c)
   t56 = (v3433 >> 0x20)
   t57 = (v3435 >> (zext<64>(extract<7:0>(v3426)) & 0x3f))
   t58 = (v3402 * v3362)
   t59 = (v3442 ^ v3420)
   t60 = (v3453 * v3409)
   t61 = (v3449 ^ v3460)
   t62 = (v3473 ^ v3471)
   t63 = (v3475 * v3471)
   t64 = (v3486 >> 0x3c)
   t65 = (v3495 >> 0x20)
   t66 = (v3497 >> (zext<64>(extract<7:0>(v3488)) & 0x3f))
   t67 = (v3511 ^ v3464)
   t68 = (v3504 ^ v3482)
   t69 = (v3531 * v3471)
   t70 = (v3538 ^ v3460)
   t71 = (v3560 ^ v3542)
   t72 = (v3582 ^ v3580)
   t73 = (v3584 * v3580)
   t74 = (v3595 >> 0x3c)
   t75 = (v3604 >> 0x20)
   t76 = (v3606 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t77 = (v3613 ^ v3591)
   t78 = (v3620 * v3580)
   t79 = (v3627 ^ v3460)
   t80 = (v3638 ^ v3631)
   t81 = (v3660 ^ v3658)
   t82 = (v3662 * v3658)
   t83 = (v3673 >> 0x3c)
   t84 = (v3682 >> 0x20)
   t85 = (v3684 >> (zext<64>(extract<7:0>(v3675)) & 0x3f))
   t86 = (v3700 ^ v3698)
   t87 = (v3702 * v3698)
   t88 = (v3713 >> 0x3c)
   t89 = (v3722 >> 0x20)
   t90 = (v3724 >> (zext<64>(extract<7:0>(v3715)) & 0x3f))
   t91 = (v3691 ^ v3669)
   t92 = (v3738 * v3658)
   t93 = (v3731 ^ v3709)
   t94 = (v3749 * v3698)
   t95 = (v3745 ^ v3756)
   t96 = (v3767 ^ v3760)
   t97 = (v3778 ^ v3776)
   t98 = (v3780 * v3776)
   t99 = (v3791 >> 0x3c)
  t100 = (v3800 >> 0x20)
  t101 = (v3802 >> (zext<64>(extract<7:0>(v3793)) & 0x3f))
  t102 = (v3809 ^ v3787)
  t103 = (v3816 * v3776)
  t104 = (v3823 ^ v3756)
  t105 = (v3845 ^ v3827)
  t106 = (v3856 ^ v3854)
  t107 = (v3858 * v3854)
  t108 = (v3869 >> 0x3c)
  t109 = (v3878 >> 0x20)
  t110 = (v3880 >> (zext<64>(extract<7:0>(v3871)) & 0x3f))
  t111 = (v3847 | v3769)
  t112 = (v3887 ^ v3865)
  t113 = (v3901 * v3854)
  t114 = (v3908 ^ v3756)
  t115 = (v3919 ^ v3912)
  t116 = (v3098 * v3347)
  t117 = (v3954 + v3928)
  t118 = (v3921 | v3894)
  t119 = concat(0x0, ((v4007 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v4119)
  t121 = (v4441 | v4127)
  t122 = (v4479 | v3640)
  t123 = (v4481 | v3513)
  t124 = concat(extract<63:8>(v4488), ((v4493 == 0) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v4488), (((v4493 == 0) ? 0x1 : 0x0) & 0x9e))
  t126 = zext<?>(v4512)
  t127 = (v4513 | v4455)
  t128 = (v4522 * v4515)
  t129 = (v4528 + v4524)
  t130 = (v4540 * v4515)
  t131 = (v4546 + v4542)
  t132 = (v4579 & v4577)
  t133 = (0x100 + v3360)
  t134 = (v4588 & v4577)
  t135 = (v4538 * v2054)
  t136 = (v4556 * v2403)
  t137 = (v4569 ^ v2059)
  t138 = (v4647 >> 0x24)
  t139 = zext<?>(v4664)
  t140 = (v4665 << 0x24)
  t141 = (v4673 | v4590)
  t142 = (v4810 - v4680)
  t143 = (v4812 + v4803)
  t144 = (v4828 - v4680)
  t145 = (v4680 + v4838)
  t146 = (v4820 - v4838)
  t147 = (v4858 + v4850)
  t148 = zext<?>(v4951)
  t149 = zext<?>(v4954)
  t150 = zext<?>(v4962)
  t151 = zext<?>(v4965)
  t152 = (v4973 >> 0x1e)
  t153 = zext<?>(v4982)
  t154 = zext<?>(v4985)
  t155 = zext<?>(v5001)
  t156 = zext<?>(v5010)
  t157 = (v5002 << 0x1e)
  t158 = (v4966 | v5018)
  t159 = (v5032 >> 0x3c)
  t160 = concat(extract<63:8>(v5034), (extract<7:0>(v5034) + zext<?>(v5043)))
  t161 = (v5057 & v5025)
  t162 = zext<?>(v5067)
  t163 = (v5068 << 0x3c)
  t164 = (v5059 - v4786)
  t165 = (v5079 + v5070)
  t166 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t167 = (v5077 + v5097)
  t168 = (v5160 - v5097)
  t169 = (v5150 + v5162)
  t170 = (v5208 - v5097)
  t171 = (v5101 + v5226)
  t172 = (v5216 - v5226)
  t173 = (v5095 - v5248)
  t174 = (v5305 - v5301)
  t175 = (v5321 + v5313)
  t176 = (v5349 + v5335)
  t177 = (v5365 | v3513)
  t178 = (v5383 - v5385)
  t179 = (v5367 | v3640)
  t180 = concat(0x0, ((v5424 == 1) ? 0x1 : 0x0))
  t181 = (v5432 ^ v5430)
  t182 = (v5434 * v5430)
  t183 = (v5445 >> 0x3c)
  t184 = (v5454 >> 0x20)
  t185 = (v5456 >> (zext<64>(extract<7:0>(v5447)) & 0x3f))
  t186 = zext<?>(v5483)
  t187 = (v5463 ^ v5441)
  t188 = (v5491 * v5430)
  t189 = (v5498 ^ v3460)
  t190 = (v5502 - v5385)
  t191 = (v5528 - v5395)
  t192 = (v5538 + v5530)
  t193 = (v5540 * v5484)
  t194 = (v5548 + v5395)
  t195 = (v5571 * v3360)
  t196 = (v5484 | v5399)
  t197 = (v5595 * v3360)
  t198 = (v5625 * v3360)
  t199 = (v3360 ^ v5642)
  t200 = (v5644 * v5642)
  t201 = (v5655 >> 0x3c)
  t202 = (v5664 >> 0x20)
  t203 = (v5666 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
  t204 = (v5673 ^ v5651)
  t205 = (v5680 * v5642)
  t206 = (v5687 ^ v3756)
  t207 = (v5385 + v5563)
  t208 = (v5702 - v5700)
  t209 = (v5691 - v5700)
  t210 = (v5718 - v5714)
  t211 = (v5734 + v5726)
  t212 = (v5736 * v5744)
  t213 = (v5714 + v5746)
  t214 = (v5700 + v5750)
  t215 = (v5760 - v5752)
  t216 = (v5821 - v5698)
  t217 = (v5836 - v5563)
  t218 = (v5838 - v5714)
  t219 = (v5846 - v5746)
  t220 = (v5854 - v5862)
  t221 = (v5874 + v5866)
  t222 = (v5563 + v3956)
  t223 = (v5884 + v5750)
  t224 = (v5892 + v5862)
  t225 = (v5908 + v5900)
  t226 = (v5943 * v5945)
  t227 = (v5951 * v5945)
  t228 = (v5959 * v5957)
  t229 = (v5961 + v5947)
  t230 = (v5953 * v5941)
  t231 = (v5977 * v5945)
  t232 = (v5945 * v5957)
  t233 = (v5979 + v5973)
  t234 = (v5987 + v5995)
  t235 = (v5973 - v6001)
  t236 = (v6005 + v5983)
  t237 = (v6025 + v5987)
  t238 = (v6013 * v5744)
  t239 = (v6032 - v6001)
  t240 = (v6044 - v6040)
  t241 = (v6060 + v6052)
  t242 = (v6001 + v5965)
  t243 = (v6070 + v6040)
  t244 = (v6078 + v6088)
  t245 = (v6124 | v5744)
  t246 = (v6126 | v6135)
  t247 = (v6146 * v6148)
  t248 = (v6154 * v6148)
  t249 = (v6162 * v6156)
  t250 = (v6164 + v6150)
  t251 = (v6148 * v6160)
  t252 = (v6156 * v6144)
  t253 = (v6176 + v5189)
  t254 = (v6184 + v6180)
  t255 = (v6200 + v6168)
  t256 = (v6280 | v6133)
  t257 = (v6244 * v6287)
  t258 = (v6272 + v6305)
  t259 = (v6341 * v6343)
  t260 = (v6345 + v5573)
  t261 = (v6357 * v6343)
  t262 = (v6359 + v5627)
  t263 = (v6363 * v6371)
  t264 = (v6373 + v6349)
  t265 = (v6404 * v6398)
  t266 = (v6412 * v6406)
  t267 = (v6414 + v6400)
  t268 = (v6432 * v6406)
  t269 = (v6434 + v6428)
  t270 = (v6438 * v6371)
  t271 = (v6446 + v6418)
  t272 = (v6531 * v3340)
  t273 = (v6527 - v6539)
  t274 = (v6561 * v6137)
  t275 = (v6575 * v6577)
  t276 = (v6137 * v6577)
  t277 = (v6589 * v6583)
  t278 = (v6591 + v6579)
  t279 = (v6577 * v6587)
  t280 = (v6481 + v6603)
  t281 = (v6583 * v6573)
  t282 = (v6619 + v6607)
  t283 = (v6621 + v6615)
  t284 = (v6639 + v6595)
  t285 = (v6668 - v6569)
  t286 = (v6670 - v6539)
  t287 = (v6539 + v6664)
  t288 = (v6686 + v6569)
  t289 = (v6694 + v6702)
  t290 = (v6727 * v6729)
  t291 = (v6737 * v6729)
  t292 = (v6729 * v6749)
  t293 = (v6757 * v6749)
  t294 = (v6751 * v6763)
  t295 = (v6759 + v6767)
  t296 = (v6779 + v6771)
  t297 = (v6771 + v6789)
  t298 = (v6799 * v6287)
  t299 = (v6843 * v6749)
  t300 = (v6765 * v6755)
  t301 = (v6849 + v6845)
  t302 = (v6749 * v6755)
  t303 = (v6767 - v6869)
  t304 = (v6873 + v6861)
  t305 = (v6881 * v6889)
  t306 = (v6791 - v6869)
  t307 = (v6895 - v6891)
  t308 = (v6869 + v6853)
  t309 = (v6915 + v6891)
  t310 = (v6923 + v6911)
  t311 = (v6950 - v3928)
  t312 = (v6964 - v6960)
  t313 = (v6974 + v6966)
  t314 = (v6976 * v5484)
  t315 = (v5828 - v6960)
  t316 = (v6988 - v6984)
  t317 = (v7004 + v6996)
  t318 = (v6960 + v3956)
  t319 = (v7014 + v6984)
  t320 = (v7030 + v7022)
  t321 = (v7065 + v6745)
  t322 = (v7067 - v7077)
  t323 = (v7089 + v7081)
  t324 = (v7091 * v6889)
  t325 = (v7081 - v7099)
  t326 = (v7111 + v7103)
  t327 = (v7103 - v7121)
  t328 = (v7133 + v7125)
  t329 = (v6731 + v4745)
  t330 = (v7147 + v7077)
  t331 = (v7155 + v7099)
  t332 = (v7163 + v7121)
  t333 = (v7187 + v7179)
  t334 = (v7189 + v5922)
  t335 = extract<63:56>(v2048)
  t336 = extract<55:48>(v2048)
  t337 = extract<47:40>(v2048)
  t338 = extract<39:32>(v2048)
  t339 = extract<31:24>(v2048)
  t340 = extract<23:16>(v2048)
  t341 = extract<15:8>(v2048)
  t342 = extract<63:56>(v2050)
  t343 = extract<55:48>(v2050)
  t344 = extract<47:40>(v2050)
  t345 = extract<39:32>(v2050)
  t346 = extract<31:24>(v2050)
  t347 = extract<23:16>(v2050)
  t348 = extract<15:8>(v2050)
  t349 = extract<63:56>(v2054)
  t350 = extract<55:48>(v2054)
  t351 = extract<47:40>(v2054)
  t352 = extract<39:32>(v2054)
  t353 = extract<31:24>(v2054)
  t354 = extract<23:16>(v2054)
  t355 = extract<15:8>(v2054)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2053)
  t378 = extract<55:48>(v2053)
  t379 = extract<47:40>(v2053)
  t380 = extract<39:32>(v2053)
  t381 = extract<31:24>(v2053)
  t382 = extract<23:16>(v2053)
  t383 = extract<15:8>(v2053)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2057)
  t392 = extract<55:48>(v2057)
  t393 = extract<47:40>(v2057)
  t394 = extract<39:32>(v2057)
  t395 = extract<31:24>(v2057)
  t396 = extract<23:16>(v2057)
  t397 = extract<15:8>(v2057)
  t398 = extract<63:56>(v2403)
  t399 = extract<55:48>(v2403)
  t400 = extract<47:40>(v2403)
  t401 = extract<39:32>(v2403)
  t402 = extract<31:24>(v2403)
  t403 = extract<23:16>(v2403)
  t404 = extract<15:8>(v2403)
  t405 = extract<63:56>(v2059)
  t406 = extract<55:48>(v2059)
  t407 = extract<47:40>(v2059)
  t408 = extract<39:32>(v2059)
  t409 = extract<31:24>(v2059)
  t410 = extract<23:16>(v2059)
  t411 = extract<15:8>(v2059)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = extract<63:56>(v3029)
  t420 = extract<55:48>(v3029)
  t421 = extract<47:40>(v3029)
  t422 = extract<39:32>(v3029)
  t423 = extract<31:24>(v3029)
  t424 = extract<23:16>(v3029)
  t425 = extract<15:8>(v3029)
  t426 = (v3318 - v3325)
  t427 = (extract<31:0>(v3337) & extract<31:0>(v3265))
  t428 = extract<63:56>(v3340)
  t429 = extract<55:48>(v3340)
  t430 = extract<47:40>(v3340)
  t431 = extract<39:32>(v3340)
  t432 = extract<31:24>(v3339)
  t433 = extract<23:16>(v3339)
  t434 = extract<15:8>(v3339)
  t435 = extract<63:56>(v3513)
  t436 = extract<55:48>(v3513)
  t437 = extract<47:40>(v3513)
  t438 = extract<39:32>(v3513)
  t439 = extract<31:24>(v3513)
  t440 = extract<23:16>(v3513)
  t441 = extract<15:8>(v3513)
  t442 = extract<63:56>(v3460)
  t443 = extract<55:48>(v3460)
  t444 = extract<47:40>(v3460)
  t445 = extract<39:32>(v3460)
  t446 = extract<31:24>(v3460)
  t447 = extract<23:16>(v3460)
  t448 = extract<15:8>(v3460)
  t449 = extract<63:56>(v3562)
  t450 = extract<55:48>(v3562)
  t451 = extract<47:40>(v3562)
  t452 = extract<39:32>(v3562)
  t453 = extract<31:24>(v3562)
  t454 = extract<23:16>(v3562)
  t455 = extract<15:8>(v3562)
  t456 = extract<63:56>(v3640)
  t457 = extract<55:48>(v3640)
  t458 = extract<47:40>(v3640)
  t459 = extract<39:32>(v3640)
  t460 = extract<31:24>(v3640)
  t461 = extract<23:16>(v3640)
  t462 = extract<15:8>(v3640)
  t463 = extract<63:56>(v3756)
  t464 = extract<55:48>(v3756)
  t465 = extract<47:40>(v3756)
  t466 = extract<39:32>(v3756)
  t467 = extract<31:24>(v3756)
  t468 = extract<23:16>(v3756)
  t469 = extract<15:8>(v3756)
  t470 = extract<63:56>(v3928)
  t471 = extract<55:48>(v3928)
  t472 = extract<47:40>(v3928)
  t473 = extract<39:32>(v3928)
  t474 = extract<31:24>(v3928)
  t475 = extract<23:16>(v3928)
  t476 = extract<15:8>(v3928)
  t477 = extract<63:56>(v3956)
  t478 = extract<55:48>(v3956)
  t479 = extract<47:40>(v3956)
  t480 = extract<39:32>(v3956)
  t481 = extract<31:24>(v3956)
  t482 = extract<23:16>(v3956)
  t483 = extract<15:8>(v3956)
  t484 = (extract<31:0>(v4011) & 0x1)
  t485 = extract<63:56>(v4120)
  t486 = extract<55:48>(v4120)
  t487 = extract<47:40>(v4120)
  t488 = extract<39:32>(v4120)
  t489 = extract<31:24>(v4119)
  t490 = extract<23:16>(v4119)
  t491 = extract<15:8>(v4119)
  t492 = extract<63:56>(v4448)
  t493 = extract<55:48>(v4448)
  t494 = extract<47:40>(v4448)
  t495 = extract<39:32>(v4448)
  t496 = extract<31:24>(v4448)
  t497 = extract<23:16>(v4448)
  t498 = extract<15:8>(v4448)
  t499 = (((v4493 == 0) ? 0x1 : 0x0) & 0x9e)
  t500 = zext<?>(v4511)
  t501 = extract<63:56>(v4599)
  t502 = extract<55:48>(v4599)
  t503 = extract<47:40>(v4599)
  t504 = extract<39:32>(v4599)
  t505 = extract<31:24>(v4599)
  t506 = extract<23:16>(v4599)
  t507 = extract<15:8>(v4599)
  t508 = extract<63:56>(v4614)
  t509 = extract<55:48>(v4614)
  t510 = extract<47:40>(v4614)
  t511 = extract<39:32>(v4614)
  t512 = extract<31:24>(v4614)
  t513 = extract<23:16>(v4614)
  t514 = extract<15:8>(v4614)
  t515 = extract<63:56>(v4629)
  t516 = extract<55:48>(v4629)
  t517 = extract<47:40>(v4629)
  t518 = extract<39:32>(v4629)
  t519 = extract<31:24>(v4629)
  t520 = extract<23:16>(v4629)
  t521 = extract<15:8>(v4629)
  t522 = (v4590 - v4581)
  t523 = (extract<31:0>(v4649) + zext<?>(v4658))
  t524 = extract<63:56>(v4706)
  t525 = extract<55:48>(v4706)
  t526 = extract<47:40>(v4706)
  t527 = extract<39:32>(v4706)
  t528 = extract<31:24>(v4706)
  t529 = extract<23:16>(v4706)
  t530 = extract<15:8>(v4706)
  t531 = extract<63:56>(v4719)
  t532 = extract<55:48>(v4719)
  t533 = extract<47:40>(v4719)
  t534 = extract<39:32>(v4719)
  t535 = extract<31:24>(v4719)
  t536 = extract<23:16>(v4719)
  t537 = extract<15:8>(v4719)
  t538 = extract<63:56>(v4758)
  t539 = extract<55:48>(v4758)
  t540 = extract<47:40>(v4758)
  t541 = extract<39:32>(v4758)
  t542 = extract<31:24>(v4758)
  t543 = extract<23:16>(v4758)
  t544 = extract<15:8>(v4758)
  t545 = extract<63:56>(v4771)
  t546 = extract<55:48>(v4771)
  t547 = extract<47:40>(v4771)
  t548 = extract<39:32>(v4771)
  t549 = extract<31:24>(v4771)
  t550 = extract<23:16>(v4771)
  t551 = extract<15:8>(v4771)
  t552 = extract<31:0>(v3360)
  t553 = (v4951 & 0x3fffffff)
  t554 = extract<31:0>((0x88 + v3360))
  t555 = (v4962 & 0x3fffffff)
  t556 = extract<31:0>(v4975)
  t557 = (v4982 & 0x3fffffff)
  t558 = (v4965 - v4954)
  t559 = (extract<31:0>(v4975) + zext<?>(v4995))
  t560 = (0x3fffffff & v5001)
  t561 = (v5010 - v4985)
  t562 = (extract<7:0>(v5034) + zext<?>(v5043))
  t563 = zext<?>(v5066)
  t564 = extract<63:56>(v5357)
  t565 = extract<55:48>(v5357)
  t566 = extract<47:40>(v5357)
  t567 = extract<39:32>(v5357)
  t568 = extract<31:24>(v5357)
  t569 = extract<23:16>(v5357)
  t570 = extract<15:8>(v5357)
  t571 = (extract<31:0>(v5481) & 0x1)
  t572 = extract<63:56>(v5509)
  t573 = extract<55:48>(v5509)
  t574 = extract<47:40>(v5509)
  t575 = extract<39:32>(v5509)
  t576 = extract<31:24>(v5509)
  t577 = extract<23:16>(v5509)
  t578 = extract<15:8>(v5509)
  t579 = extract<63:56>(v5484)
  t580 = extract<55:48>(v5484)
  t581 = extract<47:40>(v5484)
  t582 = extract<39:32>(v5484)
  t583 = extract<31:24>(v5483)
  t584 = extract<23:16>(v5483)
  t585 = extract<15:8>(v5483)
  t586 = extract<63:56>(v5573)
  t587 = extract<55:48>(v5573)
  t588 = extract<47:40>(v5573)
  t589 = extract<39:32>(v5573)
  t590 = extract<31:24>(v5573)
  t591 = extract<23:16>(v5573)
  t592 = extract<15:8>(v5573)
  t593 = extract<63:56>(v5588)
  t594 = extract<55:48>(v5588)
  t595 = extract<47:40>(v5588)
  t596 = extract<39:32>(v5588)
  t597 = extract<31:24>(v5588)
  t598 = extract<23:16>(v5588)
  t599 = extract<15:8>(v5588)
  t600 = extract<63:56>(v5610)
  t601 = extract<55:48>(v5610)
  t602 = extract<47:40>(v5610)
  t603 = extract<39:32>(v5610)
  t604 = extract<31:24>(v5610)
  t605 = extract<23:16>(v5610)
  t606 = extract<15:8>(v5610)
  t607 = extract<63:56>(v5627)
  t608 = extract<55:48>(v5627)
  t609 = extract<47:40>(v5627)
  t610 = extract<39:32>(v5627)
  t611 = extract<31:24>(v5627)
  t612 = extract<23:16>(v5627)
  t613 = extract<15:8>(v5627)
  t614 = extract<63:56>(v5922)
  t615 = extract<55:48>(v5922)
  t616 = extract<47:40>(v5922)
  t617 = extract<39:32>(v5922)
  t618 = extract<31:24>(v5922)
  t619 = extract<23:16>(v5922)
  t620 = extract<15:8>(v5922)
  t621 = extract<63:56>(v6092)
  t622 = extract<55:48>(v6092)
  t623 = extract<47:40>(v6092)
  t624 = extract<39:32>(v6092)
  t625 = extract<31:24>(v6092)
  t626 = extract<23:16>(v6092)
  t627 = extract<15:8>(v6092)
  t628 = extract<63:56>(v6204)
  t629 = extract<55:48>(v6204)
  t630 = extract<47:40>(v6204)
  t631 = extract<39:32>(v6204)
  t632 = extract<31:24>(v6204)
  t633 = extract<23:16>(v6204)
  t634 = extract<15:8>(v6204)
  t635 = extract<63:56>(v6287)
  t636 = extract<55:48>(v6287)
  t637 = extract<47:40>(v6287)
  t638 = extract<39:32>(v6287)
  t639 = extract<31:24>(v6287)
  t640 = extract<23:16>(v6287)
  t641 = extract<15:8>(v6287)
  t642 = extract<63:56>(v6309)
  t643 = extract<55:48>(v6309)
  t644 = extract<47:40>(v6309)
  t645 = extract<39:32>(v6309)
  t646 = extract<31:24>(v6309)
  t647 = extract<23:16>(v6309)
  t648 = extract<15:8>(v6309)
  t649 = extract<63:56>(v6328)
  t650 = extract<55:48>(v6328)
  t651 = extract<47:40>(v6328)
  t652 = extract<39:32>(v6328)
  t653 = extract<31:24>(v6328)
  t654 = extract<23:16>(v6328)
  t655 = extract<15:8>(v6328)
  t656 = extract<63:56>(v6377)
  t657 = extract<55:48>(v6377)
  t658 = extract<47:40>(v6377)
  t659 = extract<39:32>(v6377)
  t660 = extract<31:24>(v6377)
  t661 = extract<23:16>(v6377)
  t662 = extract<15:8>(v6377)
  t663 = extract<63:56>(v6450)
  t664 = extract<55:48>(v6450)
  t665 = extract<47:40>(v6450)
  t666 = extract<39:32>(v6450)
  t667 = extract<31:24>(v6450)
  t668 = extract<23:16>(v6450)
  t669 = extract<15:8>(v6450)
  t670 = extract<63:56>(v6643)
  t671 = extract<55:48>(v6643)
  t672 = extract<47:40>(v6643)
  t673 = extract<39:32>(v6643)
  t674 = extract<31:24>(v6643)
  t675 = extract<23:16>(v6643)
  t676 = extract<15:8>(v6643)
  t677 = extract<63:56>(v6706)
  t678 = extract<55:48>(v6706)
  t679 = extract<47:40>(v6706)
  t680 = extract<39:32>(v6706)
  t681 = extract<31:24>(v6706)
  t682 = extract<23:16>(v6706)
  t683 = extract<15:8>(v6706)
  t684 = extract<63:56>(v6811)
  t685 = extract<55:48>(v6811)
  t686 = extract<47:40>(v6811)
  t687 = extract<39:32>(v6811)
  t688 = extract<31:24>(v6811)
  t689 = extract<23:16>(v6811)
  t690 = extract<15:8>(v6811)
  t691 = extract<63:56>(v6830)
  t692 = extract<55:48>(v6830)
  t693 = extract<47:40>(v6830)
  t694 = extract<39:32>(v6830)
  t695 = extract<31:24>(v6830)
  t696 = extract<23:16>(v6830)
  t697 = extract<15:8>(v6830)
  t698 = extract<63:56>(v6931)
  t699 = extract<55:48>(v6931)
  t700 = extract<47:40>(v6931)
  t701 = extract<39:32>(v6931)
  t702 = extract<31:24>(v6931)
  t703 = extract<23:16>(v6931)
  t704 = extract<15:8>(v6931)
  t705 = extract<63:56>(v7046)
  t706 = extract<55:48>(v7046)
  t707 = extract<47:40>(v7046)
  t708 = extract<39:32>(v7046)
  t709 = extract<31:24>(v7046)
  t710 = extract<23:16>(v7046)
  t711 = extract<15:8>(v7046)
  t712 = extract<7:0>(v7263)
  t713 = (0x2 * extract<7:0>(v7263))
  t714 = (0x3 * extract<7:0>(v7263))
  t715 = (0x4 * extract<7:0>(v7263))
  t716 = (0x5 * extract<7:0>(v7263))
  t717 = (0x6 * extract<7:0>(v7263))
  t718 = (0x7 * extract<7:0>(v7263))
  t719 = (0x8 * extract<7:0>(v7263))
  t720 = (0x9 * extract<7:0>(v7263))
  t721 = (0xa * extract<7:0>(v7263))
  t722 = (0xb * extract<7:0>(v7263))
  t723 = (0xc * extract<7:0>(v7263))
  t724 = (0xd * extract<7:0>(v7263))
  t725 = (0xe * extract<7:0>(v7263))
  t726 = (0xf * extract<7:0>(v7263))
  t727 = (0x10 * extract<7:0>(v7263))
  t728 = (0x11 * extract<7:0>(v7263))
  t729 = (0x12 * extract<7:0>(v7263))
  t730 = (0x13 * extract<7:0>(v7263))
  t731 = (0x14 * extract<7:0>(v7263))
  t732 = (0x15 * extract<7:0>(v7263))
  t733 = (0x16 * extract<7:0>(v7263))
  t734 = (0x17 * extract<7:0>(v7263))
  t735 = (0x18 * extract<7:0>(v7263))
  t736 = (0x19 * extract<7:0>(v7263))
  t737 = (0x1a * extract<7:0>(v7263))
  t738 = (0x1b * extract<7:0>(v7263))
  t739 = (0x1c * extract<7:0>(v7263))
  t740 = (0x1d * extract<7:0>(v7263))
  t741 = (0x1e * extract<7:0>(v7263))
  t742 = (0x1f * extract<7:0>(v7263))
  t743 = (0x20 * extract<7:0>(v7263))
  t744 = (0x21 * extract<7:0>(v7263))
  t745 = (0x22 * extract<7:0>(v7263))
  t746 = (0x23 * extract<7:0>(v7263))
  t747 = (0x24 * extract<7:0>(v7263))
  t748 = (0x25 * extract<7:0>(v7263))
  t749 = (0x26 * extract<7:0>(v7263))
  t750 = (0x27 * extract<7:0>(v7263))
  t751 = (0x28 * extract<7:0>(v7263))
  t752 = (0x29 * extract<7:0>(v7263))
  t753 = (0x2a * extract<7:0>(v7263))
  t754 = (0x2b * extract<7:0>(v7263))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141737507: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14127c457: mov rbp, rsp
    rbp = v2770;

    // 0x14127c461: mov rax, r12
    rax = v2673;

    // 0x14127c464: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14127c46c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14127c474: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14127c47c: mov rdi, rax
    rdi = v2792;

    // 0x14127c492: mov r9, rsi
    r9 = v2819;

    // 0x14127c4a0: mov r8, rcx
    r8 = v2794;

    // 0x14127c4a3: mov rsi, rcx
    rsi = v2794;

    // 0x14127c4d1: imul rcx, r9
    rcx = v2889;

    // 0x14127c52c: mov rax, rdx
    rax = v2796;

    // 0x14127c52f: mov r9, rdx
    r9 = v2796;

    // 0x14127c532: xor r9, r8
    r9 = t1;

    // 0x14127c535: imul r9, r8
    r9 = t2;

    // 0x14127c539: mov rcx, r9
    rcx = v2996;

    // 0x14127c53c: shr rcx, 0x3c
    rcx = t3;

    // 0x14127c540: mov rdx, r9
    rdx = v2996;

    // 0x14127c543: shr rdx, 0x20
    rdx = t4;

    // 0x14127c547: shr rdx, cl
    rdx = t5;

    // 0x14127c554: mov r14, rax
    r14 = v2985;

    // 0x14127c557: mov rsi, rax
    rsi = v2985;

    // 0x14127c55a: xor r14, r10
    r14 = t6;

    // 0x14127c55d: imul r14, r10
    r14 = t7;

    // 0x14127c561: mov rcx, r14
    rcx = v3038;

    // 0x14127c564: shr rcx, 0x3c
    rcx = t8;

    // 0x14127c568: mov r15, r14
    r15 = v3038;

    // 0x14127c56b: shr r15, 0x20
    r15 = t9;

    // 0x14127c56f: shr r15, cl
    r15 = t10;

    // 0x14127c572: xor rdx, r9
    rdx = t11;

    // 0x14127c575: imul rdx, r8
    rdx = t12;

    // 0x14127c579: xor r15, r14
    r15 = t13;

    // 0x14127c57c: imul r15, r10
    r15 = t14;

    // 0x14127c580: xor r15, rdx
    r15 = t15;

    // 0x14127c58d: add rax, r15
    rax = t16;

    // 0x14127c59a: mov r9, rsi
    r9 = v3029;

    // 0x14127c59d: xor r9, r8
    r9 = t17;

    // 0x14127c5a0: imul r9, r8
    r9 = t18;

    // 0x14127c5a4: mov rcx, r9
    rcx = v3117;

    // 0x14127c5a7: shr rcx, 0x3c
    rcx = t19;

    // 0x14127c5ab: mov r10, r9
    r10 = v3117;

    // 0x14127c5ae: shr r10, 0x20
    r10 = t20;

    // 0x14127c5b2: shr r10, cl
    r10 = t21;

    // 0x14127c5b5: xor r10, r9
    r10 = t22;

    // 0x14127c5b8: imul r10, r8
    r10 = t23;

    // 0x14127c5bc: xor r10, rdx
    r10 = t24;

    // 0x14127c5c9: xor r9, r10
    r9 = t25;

    // 0x14127c5d6: mov r10, rsi
    r10 = v3029;

    // 0x14127c5e0: xor r10, r8
    r10 = t26;

    // 0x14127c5e3: imul r10, r8
    r10 = t27;

    // 0x14127c5e7: mov rcx, r10
    rcx = v3195;

    // 0x14127c5ea: shr rcx, 0x3c
    rcx = t28;

    // 0x14127c5ee: mov r14, r10
    r14 = v3195;

    // 0x14127c5f1: shr r14, 0x20
    r14 = t29;

    // 0x14127c5f5: shr r14, cl
    r14 = t30;

    // 0x14127c5f8: xor r14, r10
    r14 = t31;

    // 0x14127c5fb: imul r14, r8
    r14 = t32;

    // 0x14127c5ff: xor r14, rdx
    r14 = t33;

    // 0x14127c60c: xor rcx, r14
    rcx = t34;

    // 0x14127c612: or rcx, r9
    rcx = t35;

    // 0x14127c615: sete r8b
    r8 = t36;

    // 0x14127c623: mov r10, rsi
    r10 = v3029;

    // 0x14127c626: xor r10, r9
    r10 = t37;

    // 0x14127c629: imul r10, r9
    r10 = t38;

    // 0x14127c62d: mov rcx, r10
    rcx = v3278;

    // 0x14127c630: shr rcx, 0x3c
    rcx = t39;

    // 0x14127c634: mov r14, r10
    r14 = v3278;

    // 0x14127c637: shr r14, 0x20
    r14 = t40;

    // 0x14127c63b: shr r14, cl
    r14 = t41;

    // 0x14127c63e: xor r14, r10
    r14 = t42;

    // 0x14127c641: imul r14, r9
    r14 = t43;

    // 0x14127c645: xor r14, rdx
    r14 = t44;

    // 0x14127c65a: sete cl
    rcx = t45;

    // 0x14127c65d: and ecx, r8d
    rcx = t46;

    // 0x14127c660: mov rsi, rcx
    rsi = v3340;

    // 0x14127c66a: mov r11, qword ptr [rdi + 0x88]
    r11 = v2058;

    // 0x14127c67b: mov r8, r11
    r8 = v3360;

    // 0x14127c67e: xor r8, r10
    r8 = t47;

    // 0x14127c681: imul r8, r10
    r8 = t48;

    // 0x14127c685: mov rcx, r8
    rcx = v3373;

    // 0x14127c688: shr rcx, 0x3c
    rcx = t49;

    // 0x14127c68c: mov r9, r8
    r9 = v3373;

    // 0x14127c68f: shr r9, 0x20
    r9 = t50;

    // 0x14127c693: shr r9, cl
    r9 = t51;

    // 0x14127c696: xor r9, r8
    r9 = t52;

    // 0x14127c6a3: mov r15, r11
    r15 = v3360;

    // 0x14127c6a6: xor r15, r14
    r15 = t53;

    // 0x14127c6a9: imul r15, r14
    r15 = t54;

    // 0x14127c6ad: mov rcx, r15
    rcx = v3420;

    // 0x14127c6b0: shr rcx, 0x3c
    rcx = t55;

    // 0x14127c6b4: mov rdx, r15
    rdx = v3420;

    // 0x14127c6b7: shr rdx, 0x20
    rdx = t56;

    // 0x14127c6bb: shr rdx, cl
    rdx = t57;

    // 0x14127c6be: imul r9, r10
    r9 = t58;

    // 0x14127c6c2: xor rdx, r15
    rdx = t59;

    // 0x14127c6c5: imul rdx, r14
    rdx = t60;

    // 0x14127c6c9: xor r9, rdx
    r9 = t61;

    // 0x14127c6d6: mov r14, r11
    r14 = v3360;

    // 0x14127c6d9: xor r14, r10
    r14 = t62;

    // 0x14127c6dc: imul r14, r10
    r14 = t63;

    // 0x14127c6e0: mov rcx, r14
    rcx = v3482;

    // 0x14127c6e3: shr rcx, 0x3c
    rcx = t64;

    // 0x14127c6e7: mov r15, r14
    r15 = v3482;

    // 0x14127c6ea: shr r15, 0x20
    r15 = t65;

    // 0x14127c6ee: shr r15, cl
    r15 = t66;

    // 0x14127c6fb: xor rcx, r9
    rcx = t67;

    // 0x14127c702: xor r15, r14
    r15 = t68;

    // 0x14127c705: imul r15, r10
    r15 = t69;

    // 0x14127c709: xor r15, rdx
    r15 = t70;

    // 0x14127c71a: xor rcx, r15
    rcx = t71;

    // 0x14127c72b: mov r10, r11
    r10 = v3360;

    // 0x14127c72e: xor r10, r9
    r10 = t72;

    // 0x14127c731: imul r10, r9
    r10 = t73;

    // 0x14127c735: mov rcx, r10
    rcx = v3591;

    // 0x14127c738: shr rcx, 0x3c
    rcx = t74;

    // 0x14127c73c: mov r14, r10
    r14 = v3591;

    // 0x14127c73f: shr r14, 0x20
    r14 = t75;

    // 0x14127c743: shr r14, cl
    r14 = t76;

    // 0x14127c746: xor r14, r10
    r14 = t77;

    // 0x14127c749: imul r14, r9
    r14 = t78;

    // 0x14127c74d: xor r14, rdx
    r14 = t79;

    // 0x14127c75a: xor rcx, r14
    rcx = t80;

    // 0x14127c76b: mov r14, r11
    r14 = v3360;

    // 0x14127c76e: xor r14, r9
    r14 = t81;

    // 0x14127c771: imul r14, r9
    r14 = t82;

    // 0x14127c775: mov rcx, r14
    rcx = v3669;

    // 0x14127c778: shr rcx, 0x3c
    rcx = t83;

    // 0x14127c77c: mov r10, r14
    r10 = v3669;

    // 0x14127c77f: shr r10, 0x20
    r10 = t84;

    // 0x14127c783: shr r10, cl
    r10 = t85;

    // 0x14127c790: mov rdx, r11
    rdx = v3360;

    // 0x14127c793: xor rdx, r15
    rdx = t86;

    // 0x14127c796: imul rdx, r15
    rdx = t87;

    // 0x14127c79a: mov rcx, rdx
    rcx = v3709;

    // 0x14127c79d: shr rcx, 0x3c
    rcx = t88;

    // 0x14127c7a1: mov r8, rdx
    r8 = v3709;

    // 0x14127c7a4: shr r8, 0x20
    r8 = t89;

    // 0x14127c7a8: shr r8, cl
    r8 = t90;

    // 0x14127c7ab: xor r10, r14
    r10 = t91;

    // 0x14127c7ae: imul r10, r9
    r10 = t92;

    // 0x14127c7b2: xor r8, rdx
    r8 = t93;

    // 0x14127c7b5: imul r8, r15
    r8 = t94;

    // 0x14127c7b9: xor r10, r8
    r10 = t95;

    // 0x14127c7c6: xor r9, r10
    r9 = t96;

    // 0x14127c7d3: mov r10, r11
    r10 = v3360;

    // 0x14127c7d6: xor r10, rdx
    r10 = t97;

    // 0x14127c7d9: imul r10, rdx
    r10 = t98;

    // 0x14127c7dd: mov rcx, r10
    rcx = v3787;

    // 0x14127c7e0: shr rcx, 0x3c
    rcx = t99;

    // 0x14127c7e4: mov r14, r10
    r14 = v3787;

    // 0x14127c7e7: shr r14, 0x20
    r14 = t100;

    // 0x14127c7eb: shr r14, cl
    r14 = t101;

    // 0x14127c7ee: xor r14, r10
    r14 = t102;

    // 0x14127c7f1: imul r14, rdx
    r14 = t103;

    // 0x14127c7f5: xor r14, r8
    r14 = t104;

    // 0x14127c806: xor r10, r14
    r10 = t105;

    // 0x14127c813: mov r14, r11
    r14 = v3360;

    // 0x14127c816: xor r14, rdx
    r14 = t106;

    // 0x14127c819: imul r14, rdx
    r14 = t107;

    // 0x14127c81d: mov rcx, r14
    rcx = v3865;

    // 0x14127c820: shr rcx, 0x3c
    rcx = t108;

    // 0x14127c824: mov r15, r14
    r15 = v3865;

    // 0x14127c827: shr r15, 0x20
    r15 = t109;

    // 0x14127c82b: shr r15, cl
    r15 = t110;

    // 0x14127c82e: or r10, r9
    r10 = t111;

    // 0x14127c831: xor r15, r14
    r15 = t112;

    // 0x14127c834: imul r15, rdx
    r15 = t113;

    // 0x14127c838: xor r15, r8
    r15 = t114;

    // 0x14127c845: xor rcx, r15
    rcx = t115;

    // 0x14127c848: imul rax, rsi
    rax = t116;

    // 0x14127c854: mov rdx, qword ptr [rdi]
    rdx = v2710;

    // 0x14127c857: add rdx, rax
    rdx = t117;

    // 0x14127c86d: or rcx, r10
    rcx = t118;

    // 0x14127c870: sete al
    rax = t119;

    // 0x14127c873: mov r8, rax
    r8 = v4009;

    // 0x14127c876: mov rax, qword ptr [rdi + 0xf0]
    rax = v2406;

    // 0x14127c887: mov rdx, rax
    rdx = v4013;

    // 0x14127c88a: xor rdx, r10
    rdx = v4015;

    // 0x14127c891: mov rcx, rdx
    rcx = v4026;

    // 0x14127c898: mov rsi, rdx
    rsi = v4026;

    // 0x14127c8a5: mov rbx, rsi
    rbx = v4055;

    // 0x14127c8b2: mov r14, rax
    r14 = v4013;

    // 0x14127c8b5: xor r14, rdx
    r14 = v4064;

    // 0x14127c8bc: mov rcx, r14
    rcx = v4075;

    // 0x14127c8c3: mov r15, r14
    r15 = v4075;

    // 0x14127c8d8: and r8d, r13d
    r8 = t120;

    // 0x14127c8db: mov rdi, r8
    rdi = v4120;

    // 0x14127c8e2: mov r13, qword ptr [rbp - 0x38]
    r13 = v2819;

    // 0x14127c90d: mov r8, rax
    r8 = v4013;

    // 0x14127c917: xor rax, rdx
    rax = v4177;

    // 0x14127c91e: mov rcx, rax
    rcx = v4199;

    // 0x14127c925: mov r15, rax
    r15 = v4199;

    // 0x14127c95f: mov rax, r8
    rax = v4179;

    // 0x14127c962: xor rax, rsi
    rax = v4283;

    // 0x14127c969: mov rcx, rax
    rcx = v4294;

    // 0x14127c970: mov r15, rax
    r15 = v4294;

    // 0x14127c9b0: mov rdx, rax
    rdx = v4362;

    // 0x14127c9b3: or rdx, rcx
    rdx = v4380;

    // 0x14127c9cb: mov rcx, rdx
    rcx = v4395;

    // 0x14127c9d1: or rcx, rdi
    rcx = t121;

    // 0x14127c9d4: mov rdx, rcx
    rdx = v4448;

    // 0x14127c9e5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3562;

    // 0x14127c9e9: or rcx, qword ptr [rbp - 0x20]
    rcx = t122;

    // 0x14127c9ed: or rcx, qword ptr [rbp - 0x10]
    rcx = t123;

    // 0x14127c9f1: setne cl
    rcx = t124;

    // 0x14127c9f4: or cl, bl
    rcx = t124;

    // 0x14127c9f6: and cl, al
    rcx = t125;

    // 0x14127c9f8: movzx eax, cl
    rax = t126;

    // 0x14127c9fb: or rax, rdx
    rax = t127;

    // 0x14127ca08: imul rcx, rax
    rcx = t128;

    // 0x14127ca16: add rdx, rcx
    rdx = t129;

    // 0x14127ca19: mov rdi, rdx
    rdi = v4530;

    // 0x14127ca26: imul rcx, rax
    rcx = t130;

    // 0x14127ca34: add rax, rcx
    rax = t131;

    // 0x14127ca37: mov r8, rax
    r8 = v4548;

    // 0x14127ca5e: mov rdx, r11
    rdx = v3360;

    // 0x14127ca61: and rdx, rax
    rdx = t132;

    // 0x14127ca64: lea rsi, [r11 + 0x100]
    rsi = t133;

    // 0x14127ca6b: and rsi, rax
    rsi = t134;

    // 0x14127ca6e: mov r9, qword ptr [rbp - 0x68]
    r9 = v2800;

    // 0x14127ca72: imul rdi, qword ptr [r9 + 0x50]
    rdi = t135;

    // 0x14127ca7e: imul r8, qword ptr [r9 + 0x150]
    r8 = t136;

    // 0x14127ca8a: xor rcx, qword ptr [r9 + 0x158]
    rcx = t137;

    // 0x14127ca98: mov rcx, r11
    rcx = v3360;

    // 0x14127ca9b: shr rcx, 0x24
    rcx = t138;

    // 0x14127caa2: adc ecx, 0
    rcx = t139;

    // 0x14127caa5: shl rcx, 0x24
    rcx = t140;

    // 0x14127caa9: or rcx, rsi
    rcx = t141;

    // 0x14127cac0: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x14127cacb: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x14127cae1: mov r15, qword ptr [r9 + 0xc0]
    r15 = v2390;

    // 0x14127caef: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x14127cafd: mov rax, qword ptr [r9 + 0x100]
    rax = v2055;

    // 0x14127cb0b: mov rax, qword ptr [rbp - 0xb0]
    rax = v2931;

    // 0x14127cb19: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2897;

    // 0x14127cb2e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2794;

    // 0x14127cb35: sub rsi, rcx
    rsi = t142;

    // 0x14127cb38: add rsi, rdx
    rsi = t143;

    // 0x14127cb3b: mov rdx, r8
    rdx = v4786;

    // 0x14127cb3e: sub rdx, rcx
    rdx = t144;

    // 0x14127cb41: imul rdx, r10
    rdx = v4830;

    // 0x14127cb45: add rcx, rdx
    rcx = t145;

    // 0x14127cb48: sub rsi, rdx
    rsi = t146;

    // 0x14127cb55: add rdx, rsi
    rdx = t147;

    // 0x14127cb75: mov rbx, r13
    rbx = v4140;

    // 0x14127cb85: imul rdx, r13
    rdx = v4860;

    // 0x14127cb8c: mov rcx, rdi
    rcx = v4732;

    // 0x14127cb92: imul rcx, r13
    rcx = v4937;

    // 0x14127cb9b: mov esi, r11d
    rsi = t148;

    // 0x14127cb9e: and esi, edx
    rsi = t149;

    // 0x14127cba0: lea r9d, [r11 + 0x88]
    r9 = t150;

    // 0x14127cba7: and r9d, edx
    r9 = t151;

    // 0x14127cbaa: mov r14, r11
    r14 = v3360;

    // 0x14127cbad: shr r14, 0x1e
    r14 = t152;

    // 0x14127cbb1: mov eax, r14d
    rax = t153;

    // 0x14127cbb4: and eax, edx
    rax = t154;

    // 0x14127cbb9: adc r14d, 0
    r14 = t155;

    // 0x14127cbbd: and edx, r14d
    rdx = t156;

    // 0x14127cbc0: shl r14, 0x1e
    r14 = t157;

    // 0x14127cbc4: or r9, r14
    r9 = t158;

    // 0x14127cbc7: mov r14, r11
    r14 = v3360;

    // 0x14127cbca: shr r14, 0x3c
    r14 = t159;

    // 0x14127cbd0: adc r14b, 0
    r14 = t160;

    // 0x14127cbde: and rsi, r9
    rsi = t161;

    // 0x14127cbe1: movzx eax, r14b
    rax = t162;

    // 0x14127cbe5: shl rax, 0x3c
    rax = t163;

    // 0x14127cbe9: mov r14, r8
    r14 = v4786;

    // 0x14127cbec: sub rsi, r8
    rsi = t164;

    // 0x14127cbef: add rsi, rax
    rsi = t165;

    // 0x14127cbf2: mov rcx, qword ptr [rcx + r8]
    rcx = t166;

    // 0x14127cbf6: imul rsi, r10
    rsi = v5087;

    // 0x14127cbfa: add r14, rsi
    r14 = t167;

    // 0x14127cc2d: mov r8, qword ptr [rbp - 0x48]
    r8 = v2851;

    // 0x14127cc31: mov rax, r8
    rax = v5158;

    // 0x14127cc34: sub rax, rsi
    rax = t168;

    // 0x14127cc37: add rdx, rax
    rdx = t169;

    // 0x14127cc5e: sub r8, rsi
    r8 = t170;

    // 0x14127cc61: mov r9, qword ptr [rbp - 0x30]
    r9 = v2981;

    // 0x14127cc65: imul rdx, r9
    rdx = v5170;

    // 0x14127cc69: add r14, rdx
    r14 = t171;

    // 0x14127cc6c: sub r8, rdx
    r8 = t172;

    // 0x14127cca3: imul rsi, r9
    rsi = v5293;

    // 0x14127cca7: sub rcx, rax
    rcx = t173;

    // 0x14127ccaa: sub rcx, rsi
    rcx = t174;

    // 0x14127ccb7: add rdx, rcx
    rdx = t175;

    // 0x14127ccba: imul r8, r13
    r8 = v5238;

    // 0x14127ccbe: imul rdx, r13
    rdx = v5323;

    // 0x14127ccd2: add rdi, rdx
    rdi = t176;

    // 0x14127ccd5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3562;

    // 0x14127ccd9: or rcx, qword ptr [rbp - 0x10]
    rcx = t177;

    // 0x14127cced: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3928;

    // 0x14127ccf1: sub r9, rsi
    r9 = t178;

    // 0x14127ccf4: imul r9, rax
    r9 = v5387;

    // 0x14127ccf8: mov r15, rax
    r15 = v5376;

    // 0x14127cd01: or rcx, qword ptr [rbp - 0x20]
    rcx = t179;

    // 0x14127cd05: sete al
    rax = t180;

    // 0x14127cd08: mov rbx, rax
    rbx = v5426;

    // 0x14127cd15: mov rdx, r11
    rdx = v3360;

    // 0x14127cd18: xor rdx, rax
    rdx = t181;

    // 0x14127cd1b: imul rdx, rax
    rdx = t182;

    // 0x14127cd1f: mov rcx, rdx
    rcx = v5441;

    // 0x14127cd22: shr rcx, 0x3c
    rcx = t183;

    // 0x14127cd26: mov r12, rdx
    r12 = v5441;

    // 0x14127cd29: shr r12, 0x20
    r12 = t184;

    // 0x14127cd2d: shr r12, cl
    r12 = t185;

    // 0x14127cd34: mov rcx, rbx
    rcx = v5428;

    // 0x14127cd37: and ecx, r10d
    rcx = t186;

    // 0x14127cd3a: xor r12, rdx
    r12 = t187;

    // 0x14127cd3d: imul r12, rax
    r12 = t188;

    // 0x14127cd41: xor r12, qword ptr [rbp - 0x40]
    r12 = t189;

    // 0x14127cd45: sub r12, rsi
    r12 = t190;

    // 0x14127cd4c: mov rax, r12
    rax = v5509;

    // 0x14127cd4f: sub rax, r9
    rax = t191;

    // 0x14127cd5c: add rbx, rax
    rbx = t192;

    // 0x14127cd5f: imul rbx, rcx
    rbx = t193;

    // 0x14127cd67: add rbx, r9
    rbx = t194;

    // 0x14127cd74: imul rax, r11
    rax = t195;

    // 0x14127cd7c: or rcx, r15
    rcx = t196;

    // 0x14127cd7f: mov rax, rcx
    rax = v5588;

    // 0x14127cd82: mov r9, rcx
    r9 = v5588;

    // 0x14127cd89: imul rax, r11
    rax = t197;

    // 0x14127cd9b: imul rax, r11
    rax = t198;

    // 0x14127cdad: xor r11, rax
    r11 = t199;

    // 0x14127cdb0: imul r11, rax
    r11 = t200;

    // 0x14127cdb4: mov rcx, r11
    rcx = v5651;

    // 0x14127cdb7: shr rcx, 0x3c
    rcx = t201;

    // 0x14127cdbb: mov rdx, r11
    rdx = v5651;

    // 0x14127cdbe: shr rdx, 0x20
    rdx = t202;

    // 0x14127cdc2: shr rdx, cl
    rdx = t203;

    // 0x14127cdc5: xor rdx, r11
    rdx = t204;

    // 0x14127cdc8: imul rdx, rax
    rdx = t205;

    // 0x14127cdcc: xor rdx, qword ptr [rbp - 0x50]
    rdx = t206;

    // 0x14127cdd0: mov r8, rsi
    r8 = v5385;

    // 0x14127cdd3: lea rax, [rsi + rbx]
    rax = t207;

    // 0x14127cde1: sub r11, rax
    r11 = t208;

    // 0x14127cde4: mov r13, qword ptr [rbp - 0x78]
    r13 = v4426;

    // 0x14127cde8: imul r11, r13
    r11 = v5704;

    // 0x14127cdec: sub rdx, rax
    rdx = t209;

    // 0x14127cdef: sub rdx, r11
    rdx = t210;

    // 0x14127cdfc: add rsi, rdx
    rsi = t211;

    // 0x14127cdff: mov r10, qword ptr [rbp - 0x80]
    r10 = v4120;

    // 0x14127ce03: imul rsi, r10
    rsi = t212;

    // 0x14127ce07: lea rdi, [r11 + rsi]
    rdi = t213;

    // 0x14127ce0b: add rax, rdi
    rax = t214;

    // 0x14127ce18: sub rdx, rax
    rdx = t215;

    // 0x14127ce25: mov r14, qword ptr [rbp - 0x88]
    r14 = v4013;

    // 0x14127ce2c: xor r14, rax
    r14 = v5770;

    // 0x14127ce33: mov rcx, r14
    rcx = v5781;

    // 0x14127ce3a: mov r15, r14
    r15 = v5781;

    // 0x14127ce52: sub r15, r8
    r15 = t216;

    // 0x14127ce55: mov rax, r15
    rax = v5828;

    // 0x14127ce58: sub rax, rbx
    rax = t217;

    // 0x14127ce5b: sub rax, r11
    rax = t218;

    // 0x14127ce5e: sub rax, rsi
    rax = t219;

    // 0x14127ce61: imul rdx, qword ptr [rbp - 0x98]
    rdx = v5762;

    // 0x14127ce69: sub rax, rdx
    rax = t220;

    // 0x14127ce76: add rsi, rax
    rsi = t221;

    // 0x14127ce79: add rbx, qword ptr [rbp - 0xa0]
    rbx = t222;

    // 0x14127ce80: add rbx, rdi
    rbx = t223;

    // 0x14127ce83: add rbx, rdx
    rbx = t224;

    // 0x14127ce90: add r8, rbx
    r8 = t225;

    // 0x14127ce9b: add r8, rsi
    r8 = v5910;

    // 0x14127ceb0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4706;

    // 0x14127ceb7: imul rdx, rcx
    rdx = t226;

    // 0x14127cebb: mov rsi, r9
    rsi = v5597;

    // 0x14127cebe: imul rsi, rcx
    rsi = t227;

    // 0x14127cecc: mov r11, rsi
    r11 = v5953;

    // 0x14127cecf: imul r11, rdi
    r11 = t228;

    // 0x14127ced3: add r11, rdx
    r11 = t229;

    // 0x14127ced6: imul rsi, rax
    rsi = t230;

    // 0x14127cede: imul rax, rcx
    rax = t231;

    // 0x14127cee2: imul rcx, rdi
    rcx = t232;

    // 0x14127cee6: add rax, rsi
    rax = t233;

    // 0x14127cee9: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4732;

    // 0x14127cef0: lea rdx, [rax + r9]
    rdx = t234;

    // 0x14127cef4: mov r14, r13
    r14 = v5712;

    // 0x14127cef7: imul rdx, r13
    rdx = v5997;

    // 0x14127cefb: sub rsi, rdx
    rsi = t235;

    // 0x14127cefe: add rsi, rcx
    rsi = t236;

    // 0x14127cf0b: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2798;

    // 0x14127cf15: add rdi, rax
    rdi = t237;

    // 0x14127cf18: imul rsi, r10
    rsi = t238;

    // 0x14127cf1c: sub rdi, rdx
    rdi = t239;

    // 0x14127cf1f: sub rdi, rsi
    rdi = t240;

    // 0x14127cf2c: add rax, rdi
    rax = t241;

    // 0x14127cf2f: add rdx, r11
    rdx = t242;

    // 0x14127cf32: add rdx, rsi
    rdx = t243;

    // 0x14127cf35: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4395;

    // 0x14127cf39: imul rax, rcx
    rax = v6062;

    // 0x14127cf3d: add rdx, rax
    rdx = t244;

    // 0x14127cf40: mov r12, qword ptr [rbp - 0x68]
    r12 = v2800;

    // 0x14127cf4d: mov rdx, r14
    rdx = v5999;

    // 0x14127cf50: or rdx, r10
    rdx = t245;

    // 0x14127cf53: mov r14, r10
    r14 = v5744;

    // 0x14127cf56: mov r8, qword ptr [rbp - 0x10]
    r8 = v5588;

    // 0x14127cf5a: or rdx, r8
    rdx = t246;

    // 0x14127cf6b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4719;

    // 0x14127cf72: imul rsi, r10
    rsi = t247;

    // 0x14127cf76: mov rdi, rdx
    rdi = v6137;

    // 0x14127cf79: imul rdi, r10
    rdi = t248;

    // 0x14127cf8b: imul rbx, rdi
    rbx = t249;

    // 0x14127cf8f: add rbx, rsi
    rbx = t250;

    // 0x14127cf92: imul r10, r11
    r10 = t251;

    // 0x14127cf96: imul rdi, rax
    rdi = t252;

    // 0x14127cf9a: add r10, qword ptr [rbp - 0xc0]
    r10 = t253;

    // 0x14127cfa1: add r10, rdi
    r10 = t254;

    // 0x14127cfa4: imul r10, rcx
    r10 = v6192;

    // 0x14127cfa8: add r10, rbx
    r10 = t255;

    // 0x14127cfbd: mov r11, r13
    r11 = v6023;

    // 0x14127cfd7: mov r9, qword ptr [rbp - 0x18]
    r9 = v5126;

    // 0x14127cfdb: or r9, rdi
    r9 = v6254;

    // 0x14127cfeb: or r9, rcx
    r9 = v6086;

    // 0x14127cfee: or r9, r14
    r9 = t256;

    // 0x14127cff5: imul rsi, r9
    rsi = t257;

    // 0x14127cff9: add rdi, rsi
    rdi = t258;

    // 0x14127d001: mov rax, qword ptr [rbp - 0xe8]
    rax = v4599;

    // 0x14127d017: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5610;

    // 0x14127d01b: imul rax, rcx
    rax = t259;

    // 0x14127d01f: add rax, qword ptr [rbp - 0x40]
    rax = t260;

    // 0x14127d02d: imul rsi, rcx
    rsi = t261;

    // 0x14127d031: add rsi, qword ptr [rbp - 0x30]
    rsi = t262;

    // 0x14127d035: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4448;

    // 0x14127d03c: imul rsi, rcx
    rsi = t263;

    // 0x14127d040: add rsi, rax
    rsi = t264;

    // 0x14127d055: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2794;

    // 0x14127d060: mov rsi, r8
    rsi = v6135;

    // 0x14127d063: imul rsi, rdi
    rsi = t265;

    // 0x14127d067: mov r8, rdi
    r8 = v6398;

    // 0x14127d074: imul rdi, rsi
    rdi = t266;

    // 0x14127d078: add rdi, rax
    rdi = t267;

    // 0x14127d093: imul r8, rsi
    r8 = t268;

    // 0x14127d097: add r8, rax
    r8 = t269;

    // 0x14127d09a: imul r8, rcx
    r8 = t270;

    // 0x14127d09e: add r8, rdi
    r8 = t271;

    // 0x14127d0b3: mov r13, qword ptr [rbp - 0x88]
    r13 = v4013;

    // 0x14127d0c8: mov rsi, r11
    rsi = v6232;

    // 0x14127d0e0: or r10, rax
    r10 = v6510;

    // 0x14127d0ff: add r8, r11
    r8 = v6527;

    // 0x14127d102: imul r8, qword ptr [rbp - 0x118]
    r8 = t272;

    // 0x14127d10a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2931;

    // 0x14127d114: sub r11, r8
    r11 = t273;

    // 0x14127d117: add r11, r13
    r11 = v6553;

    // 0x14127d11a: imul r11, rdx
    r11 = t274;

    // 0x14127d12c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4758;

    // 0x14127d133: imul rsi, rdi
    rsi = t275;

    // 0x14127d137: imul rdx, rdi
    rdx = t276;

    // 0x14127d149: imul rbx, rdx
    rbx = t277;

    // 0x14127d14d: add rbx, rsi
    rbx = t278;

    // 0x14127d150: imul rdi, rax
    rdi = t279;

    // 0x14127d154: add r9, rdi
    r9 = t280;

    // 0x14127d157: imul rdx, rcx
    rdx = t281;

    // 0x14127d165: add rax, r9
    rax = t282;

    // 0x14127d168: add rax, rdx
    rax = t283;

    // 0x14127d16b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4395;

    // 0x14127d16f: imul rax, rcx
    rax = v6629;

    // 0x14127d173: add rax, rbx
    rax = t284;

    // 0x14127d18c: mov rdx, r14
    rdx = v6545;

    // 0x14127d18f: sub rdx, r11
    rdx = t285;

    // 0x14127d192: sub rdx, r8
    rdx = t286;

    // 0x14127d195: add r8, rax
    r8 = t287;

    // 0x14127d198: add r8, r11
    r8 = t288;

    // 0x14127d19b: imul rdx, rcx
    rdx = v6678;

    // 0x14127d19f: add r8, rdx
    r8 = t289;

    // 0x14127d1b7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5588;

    // 0x14127d1bb: imul r8, rdi
    r8 = t290;

    // 0x14127d1d0: imul r14, rdi
    r14 = t291;

    // 0x14127d1d4: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3029;

    // 0x14127d1db: imul rdi, rbx
    rdi = t292;

    // 0x14127d1ed: imul rsi, rbx
    rsi = t293;

    // 0x14127d1fb: mov r10, rdi
    r10 = v6751;

    // 0x14127d1fe: imul rdi, r9
    rdi = t294;

    // 0x14127d202: add rsi, rdi
    rsi = t295;

    // 0x14127d205: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4629;

    // 0x14127d20c: add rcx, rsi
    rcx = t296;

    // 0x14127d20f: mov r11, qword ptr [rbp - 0x108]
    r11 = v4771;

    // 0x14127d216: add rsi, r11
    rsi = t297;

    // 0x14127d219: sub r11, rdx
    r11 = v6789;

    // 0x14127d21c: imul r11, qword ptr [rbp - 0x18]
    r11 = t298;

    // 0x14127d221: add r11, rdx
    r11 = v6807;

    // 0x14127d22c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4614;

    // 0x14127d23c: imul rdx, rbx
    rdx = t299;

    // 0x14127d240: imul r10, rax
    r10 = t300;

    // 0x14127d244: add r10, rdx
    r10 = t301;

    // 0x14127d247: imul rbx, rax
    rbx = t302;

    // 0x14127d24b: mov rax, rcx
    rax = v6781;

    // 0x14127d24e: mov r11, qword ptr [rbp - 0x78]
    r11 = v4426;

    // 0x14127d252: imul rax, r11
    rax = v6865;

    // 0x14127d256: sub rdi, rax
    rdi = t303;

    // 0x14127d259: add rdi, rbx
    rdi = t304;

    // 0x14127d25c: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4120;

    // 0x14127d260: imul rdi, rbx
    rdi = t305;

    // 0x14127d264: sub rsi, rax
    rsi = t306;

    // 0x14127d267: sub rsi, rdi
    rsi = t307;

    // 0x14127d26a: imul rsi, qword ptr [rbp - 0x60]
    rsi = v6903;

    // 0x14127d26f: add rax, r10
    rax = t308;

    // 0x14127d272: add rax, rdi
    rax = t309;

    // 0x14127d275: add rax, rsi
    rax = t310;

    // 0x14127d28a: sub rax, qword ptr [rbp - 0x70]
    rax = t311;

    // 0x14127d28e: imul rax, qword ptr [rbp - 0x48]
    rax = v6952;

    // 0x14127d293: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5509;

    // 0x14127d297: sub rcx, rax
    rcx = t312;

    // 0x14127d2a4: add rdx, rcx
    rdx = t313;

    // 0x14127d2a7: imul rdx, qword ptr [rbp - 0x20]
    rdx = t314;

    // 0x14127d2ac: sub r15, rax
    r15 = t315;

    // 0x14127d2af: sub r15, rdx
    r15 = t316;

    // 0x14127d2bc: add rsi, r15
    rsi = t317;

    // 0x14127d2bf: add rax, qword ptr [rbp - 0xa0]
    rax = t318;

    // 0x14127d2c6: add rax, rdx
    rax = t319;

    // 0x14127d2d3: add rdx, rax
    rdx = t320;

    // 0x14127d2d6: mov r9, qword ptr [rbp - 0x90]
    r9 = v4362;

    // 0x14127d2e1: add rdx, rsi
    rdx = v7032;

    // 0x14127d2f6: mov rcx, r14
    rcx = v6745;

    // 0x14127d2f9: add rax, r14
    rax = t321;

    // 0x14127d2fc: imul rax, r11
    rax = v7069;

    // 0x14127d300: sub rcx, rax
    rcx = t322;

    // 0x14127d30d: add rdx, rcx
    rdx = t323;

    // 0x14127d310: imul rdx, rbx
    rdx = t324;

    // 0x14127d314: sub rcx, rdx
    rcx = t325;

    // 0x14127d321: add rsi, rcx
    rsi = t326;

    // 0x14127d324: imul rsi, qword ptr [rbp - 0x98]
    rsi = v7113;

    // 0x14127d32c: sub rcx, rsi
    rcx = t327;

    // 0x14127d339: add rdi, rcx
    rdi = t328;

    // 0x14127d340: add r8, qword ptr [rbp - 0x100]
    r8 = t329;

    // 0x14127d347: add r8, rax
    r8 = t330;

    // 0x14127d34a: add r8, rdx
    r8 = t331;

    // 0x14127d34d: add r8, rsi
    r8 = t332;

    // 0x14127d350: add r8, rdi
    r8 = v7171;

    // 0x14127d35d: add rax, r8
    rax = t333;

    // 0x14127d360: add rax, qword ptr [rbp - 0x50]
    rax = t334;

    // 0x14127d36b: pop rbp
    rbp = v2057;

    // 0x14039440b: mov rsp, r12
    rsp = v6100;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6092;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6204;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6309;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6328;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6377;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6643;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6706;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6811;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6830;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6931;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039441b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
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
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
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
    *(uint8_t*)0x7fff001fee97 = t349;
    *(uint8_t*)0x7fff001fee96 = t350;
    *(uint8_t*)0x7fff001fee95 = t351;
    *(uint8_t*)0x7fff001fee94 = t352;
    *(uint8_t*)0x7fff001fee93 = t353;
    *(uint8_t*)0x7fff001fee92 = t354;
    *(uint8_t*)0x7fff001fee91 = t355;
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
    *(uint8_t*)0x7fff001feecf = t356;
    *(uint8_t*)0x7fff001feece = t357;
    *(uint8_t*)0x7fff001feecd = t358;
    *(uint8_t*)0x7fff001feecc = t359;
    *(uint8_t*)0x7fff001feecb = t360;
    *(uint8_t*)0x7fff001feeca = t361;
    *(uint8_t*)0x7fff001feec9 = t362;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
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
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t377;
    *(uint8_t*)0x7fff001fef3e = t378;
    *(uint8_t*)0x7fff001fef3d = t379;
    *(uint8_t*)0x7fff001fef3c = t380;
    *(uint8_t*)0x7fff001fef3b = t381;
    *(uint8_t*)0x7fff001fef3a = t382;
    *(uint8_t*)0x7fff001fef39 = t383;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t384;
    *(uint8_t*)0x7fff001fef46 = t385;
    *(uint8_t*)0x7fff001fef45 = t386;
    *(uint8_t*)0x7fff001fef44 = t387;
    *(uint8_t*)0x7fff001fef43 = t388;
    *(uint8_t*)0x7fff001fef42 = t389;
    *(uint8_t*)0x7fff001fef41 = t390;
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
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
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
    *(uint8_t*)0x7fff001fef97 = t398;
    *(uint8_t*)0x7fff001fef96 = t399;
    *(uint8_t*)0x7fff001fef95 = t400;
    *(uint8_t*)0x7fff001fef94 = t401;
    *(uint8_t*)0x7fff001fef93 = t402;
    *(uint8_t*)0x7fff001fef92 = t403;
    *(uint8_t*)0x7fff001fef91 = t404;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t405;
    *(uint8_t*)0x7fff001fef9e = t406;
    *(uint8_t*)0x7fff001fef9d = t407;
    *(uint8_t*)0x7fff001fef9c = t408;
    *(uint8_t*)0x7fff001fef9b = t409;
    *(uint8_t*)0x7fff001fef9a = t410;
    *(uint8_t*)0x7fff001fef99 = t411;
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
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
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

    // 0x1404089cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141737518: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141737529: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14127c456: push rbp
    *(uint8_t*)0x7fff001fee37 = t391;
    *(uint8_t*)0x7fff001fee36 = t392;
    *(uint8_t*)0x7fff001fee35 = t393;
    *(uint8_t*)0x7fff001fee34 = t394;
    *(uint8_t*)0x7fff001fee33 = t395;
    *(uint8_t*)0x7fff001fee32 = t396;
    *(uint8_t*)0x7fff001fee31 = t397;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14127c48b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x180ea9839d4aaa64;

    // 0x14127c495: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2819;

    // 0x14127c4a6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x14127c4b0: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2851;

    // 0x14127c4d5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x14127c4f6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2931;

    // 0x14127c507: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd7936430885e67ab;

    // 0x14127c51b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4d851b66d02f2bc0;

    // 0x14127c5d9: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t419;
    *(uint8_t*)0x7fff001fed16 = t420;
    *(uint8_t*)0x7fff001fed15 = t421;
    *(uint8_t*)0x7fff001fed14 = t422;
    *(uint8_t*)0x7fff001fed13 = t423;
    *(uint8_t*)0x7fff001fed12 = t424;
    *(uint8_t*)0x7fff001fed11 = t425;
    *(uint64_t*)0x7fff001fed10 = v3029;

    // 0x14127c652: cmp r14, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x14127c65d: and ecx, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x14127c663: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t428;
    *(uint8_t*)0x7fff001fed1e = t429;
    *(uint8_t*)0x7fff001fed1d = t430;
    *(uint8_t*)0x7fff001fed1c = t431;
    *(uint8_t*)0x7fff001fed1b = t432;
    *(uint8_t*)0x7fff001fed1a = t433;
    *(uint8_t*)0x7fff001fed19 = t434;
    *(uint64_t*)0x7fff001fed18 = v3340;

    // 0x14127c6fe: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
    *(uint64_t*)0x7fff001fee20 = v3513;

    // 0x14127c70c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t442;
    *(uint8_t*)0x7fff001fedf6 = t443;
    *(uint8_t*)0x7fff001fedf5 = t444;
    *(uint8_t*)0x7fff001fedf4 = t445;
    *(uint8_t*)0x7fff001fedf3 = t446;
    *(uint8_t*)0x7fff001fedf2 = t447;
    *(uint8_t*)0x7fff001fedf1 = t448;
    *(uint64_t*)0x7fff001fedf0 = v3460;

    // 0x14127c71d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t449;
    *(uint8_t*)0x7fff001fee0e = t450;
    *(uint8_t*)0x7fff001fee0d = t451;
    *(uint8_t*)0x7fff001fee0c = t452;
    *(uint8_t*)0x7fff001fee0b = t453;
    *(uint8_t*)0x7fff001fee0a = t454;
    *(uint8_t*)0x7fff001fee09 = t455;
    *(uint64_t*)0x7fff001fee08 = v3562;

    // 0x14127c75d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t456;
    *(uint8_t*)0x7fff001fee16 = t457;
    *(uint8_t*)0x7fff001fee15 = t458;
    *(uint8_t*)0x7fff001fee14 = t459;
    *(uint8_t*)0x7fff001fee13 = t460;
    *(uint8_t*)0x7fff001fee12 = t461;
    *(uint8_t*)0x7fff001fee11 = t462;
    *(uint64_t*)0x7fff001fee10 = v3640;

    // 0x14127c7f8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t463;
    *(uint8_t*)0x7fff001fede6 = t464;
    *(uint8_t*)0x7fff001fede5 = t465;
    *(uint8_t*)0x7fff001fede4 = t466;
    *(uint8_t*)0x7fff001fede3 = t467;
    *(uint8_t*)0x7fff001fede2 = t468;
    *(uint8_t*)0x7fff001fede1 = t469;
    *(uint64_t*)0x7fff001fede0 = v3756;

    // 0x14127c84c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t470;
    *(uint8_t*)0x7fff001fedc6 = t471;
    *(uint8_t*)0x7fff001fedc5 = t472;
    *(uint8_t*)0x7fff001fedc4 = t473;
    *(uint8_t*)0x7fff001fedc3 = t474;
    *(uint8_t*)0x7fff001fedc2 = t475;
    *(uint8_t*)0x7fff001fedc1 = t476;
    *(uint64_t*)0x7fff001fedc0 = v3928;

    // 0x14127c850: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2800;

    // 0x14127c85a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t477;
    *(uint8_t*)0x7fff001fed96 = t478;
    *(uint8_t*)0x7fff001fed95 = t479;
    *(uint8_t*)0x7fff001fed94 = t480;
    *(uint8_t*)0x7fff001fed93 = t481;
    *(uint8_t*)0x7fff001fed92 = t482;
    *(uint8_t*)0x7fff001fed91 = t483;
    *(uint64_t*)0x7fff001fed90 = v3956;

    // 0x14127c861: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2981;

    // 0x14127c8d8: and r8d, r13d
    *(bytes<0>*)<sym> = t484;

    // 0x14127c8de: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t485;
    *(uint8_t*)0x7fff001fedb6 = t486;
    *(uint8_t*)0x7fff001fedb5 = t487;
    *(uint8_t*)0x7fff001fedb4 = t488;
    *(uint8_t*)0x7fff001fedb3 = t489;
    *(uint8_t*)0x7fff001fedb2 = t490;
    *(uint8_t*)0x7fff001fedb1 = t491;
    *(uint64_t*)0x7fff001fedb0 = v4120;

    // 0x14127c8fc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3f57ca47356972e6;

    // 0x14127c910: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4013;

    // 0x14127c93c: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x30;
    *(uint8_t*)0x7fff001fed56 = 0x9;
    *(uint8_t*)0x7fff001fed55 = 0xea;
    *(uint8_t*)0x7fff001fed54 = 0x70;
    *(uint8_t*)0x7fff001fed53 = 0x3a;
    *(uint8_t*)0x7fff001fed52 = 0x50;
    *(uint8_t*)0x7fff001fed51 = 0xd3;
    *(uint64_t*)0x7fff001fed50 = v4104;

    // 0x14127c94f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x86f3b05038f1f8cb;

    // 0x14127c98e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2309435245dea517;

    // 0x14127c99e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4362;

    // 0x14127c9a9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4380;

    // 0x14127c9b6: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4395;

    // 0x14127c9c0: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x9e;

    // 0x14127c9c7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4426;

    // 0x14127c9d7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t492;
    *(uint8_t*)0x7fff001fed46 = t493;
    *(uint8_t*)0x7fff001fed45 = t494;
    *(uint8_t*)0x7fff001fed44 = t495;
    *(uint8_t*)0x7fff001fed43 = t496;
    *(uint8_t*)0x7fff001fed42 = t497;
    *(uint8_t*)0x7fff001fed41 = t498;
    *(uint64_t*)0x7fff001fed40 = v4448;

    // 0x14127c9f8: movzx eax, cl
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x14127ca77: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t501;
    *(uint8_t*)0x7fff001fed4e = t502;
    *(uint8_t*)0x7fff001fed4d = t503;
    *(uint8_t*)0x7fff001fed4c = t504;
    *(uint8_t*)0x7fff001fed4b = t505;
    *(uint8_t*)0x7fff001fed4a = t506;
    *(uint8_t*)0x7fff001fed49 = t507;
    *(uint64_t*)0x7fff001fed48 = v4599;

    // 0x14127ca86: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t508;
    *(uint8_t*)0x7fff001fedde = t509;
    *(uint8_t*)0x7fff001feddd = t510;
    *(uint8_t*)0x7fff001feddc = t511;
    *(uint8_t*)0x7fff001feddb = t512;
    *(uint8_t*)0x7fff001fedda = t513;
    *(uint8_t*)0x7fff001fedd9 = t514;
    *(uint64_t*)0x7fff001fedd8 = v4614;

    // 0x14127ca91: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t515;
    *(uint8_t*)0x7fff001fed26 = t516;
    *(uint8_t*)0x7fff001fed25 = t517;
    *(uint8_t*)0x7fff001fed24 = t518;
    *(uint8_t*)0x7fff001fed23 = t519;
    *(uint8_t*)0x7fff001fed22 = t520;
    *(uint8_t*)0x7fff001fed21 = t521;
    *(uint64_t*)0x7fff001fed20 = v4629;

    // 0x14127ca9f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t522;

    // 0x14127caa2: adc ecx, 0
    *(bytes<0>*)<sym> = t523;

    // 0x14127cab9: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xd7936430885e67ac;

    // 0x14127cac4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t524;
    *(uint8_t*)0x7fff001fed66 = t525;
    *(uint8_t*)0x7fff001fed65 = t526;
    *(uint8_t*)0x7fff001fed64 = t527;
    *(uint8_t*)0x7fff001fed63 = t528;
    *(uint8_t*)0x7fff001fed62 = t529;
    *(uint8_t*)0x7fff001fed61 = t530;
    *(uint64_t*)0x7fff001fed60 = v4706;

    // 0x14127cacf: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t531;
    *(uint8_t*)0x7fff001fed5e = t532;
    *(uint8_t*)0x7fff001fed5d = t533;
    *(uint8_t*)0x7fff001fed5c = t534;
    *(uint8_t*)0x7fff001fed5b = t535;
    *(uint8_t*)0x7fff001fed5a = t536;
    *(uint8_t*)0x7fff001fed59 = t537;
    *(uint64_t*)0x7fff001fed58 = v4719;

    // 0x14127cada: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v4732;

    // 0x14127cae8: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v4745;

    // 0x14127caf6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t538;
    *(uint8_t*)0x7fff001fed3e = t539;
    *(uint8_t*)0x7fff001fed3d = t540;
    *(uint8_t*)0x7fff001fed3c = t541;
    *(uint8_t*)0x7fff001fed3b = t542;
    *(uint8_t*)0x7fff001fed3a = t543;
    *(uint8_t*)0x7fff001fed39 = t544;
    *(uint64_t*)0x7fff001fed38 = v4758;

    // 0x14127cb04: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t545;
    *(uint8_t*)0x7fff001fed2e = t546;
    *(uint8_t*)0x7fff001fed2d = t547;
    *(uint8_t*)0x7fff001fed2c = t548;
    *(uint8_t*)0x7fff001fed2b = t549;
    *(uint8_t*)0x7fff001fed2a = t550;
    *(uint8_t*)0x7fff001fed29 = t551;
    *(uint64_t*)0x7fff001fed28 = v4771;

    // 0x14127cb1d: mov qword ptr [rdx + r8], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v4784;

    // 0x14127cb89: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x14127cb9b: mov esi, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x14127cb9e: and esi, edx
    *(bytes<0>*)<sym> = t553;

    // 0x14127cba0: lea r9d, [r11 + 0x88]
    *(bytes<0>*)<sym> = t554;

    // 0x14127cba7: and r9d, edx
    *(bytes<0>*)<sym> = t555;

    // 0x14127cbb1: mov eax, r14d
    *(bytes<0>*)<sym> = t556;

    // 0x14127cbb4: and eax, edx
    *(bytes<0>*)<sym> = t557;

    // 0x14127cbb6: cmp r9d, esi
    *(bytes<0>*)<sym> = t558;

    // 0x14127cbb9: adc r14d, 0
    *(bytes<0>*)<sym> = t559;

    // 0x14127cbbd: and edx, r14d
    *(bytes<0>*)<sym> = t560;

    // 0x14127cbce: cmp edx, eax
    *(bytes<0>*)<sym> = t561;

    // 0x14127cbe1: movzx eax, r14b
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x14127cc09: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4d851b66d02f2bbf;

    // 0x14127cc0f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5126;

    // 0x14127cc54: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5189;

    // 0x14127cc89: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0xf3;
    *(uint8_t*)0x7fff001fed7e = 0x52;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x1c;
    *(uint8_t*)0x7fff001fed7b = 0xbd;
    *(uint8_t*)0x7fff001fed7a = 0xf0;
    *(uint8_t*)0x7fff001fed79 = 0x34;
    *(uint64_t*)0x7fff001fed78 = v2798;

    // 0x14127ccfb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5376;

    // 0x14127cd30: mov qword ptr [r8 + r14], rdi
    *(uint8_t*)0x7fff001ff00f = t564;
    *(uint8_t*)0x7fff001ff00e = t565;
    *(uint8_t*)0x7fff001ff00d = t566;
    *(uint8_t*)0x7fff001ff00c = t567;
    *(uint8_t*)0x7fff001ff00b = t568;
    *(uint8_t*)0x7fff001ff00a = t569;
    *(uint8_t*)0x7fff001ff009 = t570;
    *(uint64_t*)0x7fff001ff008 = v5357;

    // 0x14127cd37: and ecx, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x14127cd48: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t572;
    *(uint8_t*)0x7fff001fee0e = t573;
    *(uint8_t*)0x7fff001fee0d = t574;
    *(uint8_t*)0x7fff001fee0c = t575;
    *(uint8_t*)0x7fff001fee0b = t576;
    *(uint8_t*)0x7fff001fee0a = t577;
    *(uint8_t*)0x7fff001fee09 = t578;
    *(uint64_t*)0x7fff001fee08 = v5509;

    // 0x14127cd63: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t579;
    *(uint8_t*)0x7fff001fee16 = t580;
    *(uint8_t*)0x7fff001fee15 = t581;
    *(uint8_t*)0x7fff001fee14 = t582;
    *(uint8_t*)0x7fff001fee13 = t583;
    *(uint8_t*)0x7fff001fee12 = t584;
    *(uint8_t*)0x7fff001fee11 = t585;
    *(uint64_t*)0x7fff001fee10 = v5484;

    // 0x14127cd78: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t586;
    *(uint8_t*)0x7fff001fedf6 = t587;
    *(uint8_t*)0x7fff001fedf5 = t588;
    *(uint8_t*)0x7fff001fedf4 = t589;
    *(uint8_t*)0x7fff001fedf3 = t590;
    *(uint8_t*)0x7fff001fedf2 = t591;
    *(uint8_t*)0x7fff001fedf1 = t592;
    *(uint64_t*)0x7fff001fedf0 = v5573;

    // 0x14127cd85: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t593;
    *(uint8_t*)0x7fff001fee26 = t594;
    *(uint8_t*)0x7fff001fee25 = t595;
    *(uint8_t*)0x7fff001fee24 = t596;
    *(uint8_t*)0x7fff001fee23 = t597;
    *(uint8_t*)0x7fff001fee22 = t598;
    *(uint8_t*)0x7fff001fee21 = t599;
    *(uint64_t*)0x7fff001fee20 = v5588;

    // 0x14127cd8d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t600;
    *(uint8_t*)0x7fff001fedfe = t601;
    *(uint8_t*)0x7fff001fedfd = t602;
    *(uint8_t*)0x7fff001fedfc = t603;
    *(uint8_t*)0x7fff001fedfb = t604;
    *(uint8_t*)0x7fff001fedfa = t605;
    *(uint8_t*)0x7fff001fedf9 = t606;
    *(uint64_t*)0x7fff001fedf8 = v5610;

    // 0x14127cd9f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t607;
    *(uint8_t*)0x7fff001fee06 = t608;
    *(uint8_t*)0x7fff001fee05 = t609;
    *(uint8_t*)0x7fff001fee04 = t610;
    *(uint8_t*)0x7fff001fee03 = t611;
    *(uint8_t*)0x7fff001fee02 = t612;
    *(uint8_t*)0x7fff001fee01 = t613;
    *(uint64_t*)0x7fff001fee00 = v5627;

    // 0x14127ce9e: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t614;
    *(uint8_t*)0x7fff001fede6 = t615;
    *(uint8_t*)0x7fff001fede5 = t616;
    *(uint8_t*)0x7fff001fede4 = t617;
    *(uint8_t*)0x7fff001fede3 = t618;
    *(uint8_t*)0x7fff001fede2 = t619;
    *(uint8_t*)0x7fff001fede1 = t620;
    *(uint64_t*)0x7fff001fede0 = v5922;

    // 0x14127cf44: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t614;
    *(uint8_t*)0x7fff001fee46 = t615;
    *(uint8_t*)0x7fff001fee45 = t616;
    *(uint8_t*)0x7fff001fee44 = t617;
    *(uint8_t*)0x7fff001fee43 = t618;
    *(uint8_t*)0x7fff001fee42 = t619;
    *(uint8_t*)0x7fff001fee41 = t620;
    *(uint64_t*)0x7fff001fee40 = v5922;

    // 0x14127cf48: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v6092;

    // 0x14127cfab: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t628;
    *(uint8_t*)0x7fff001fee76 = t629;
    *(uint8_t*)0x7fff001fee75 = t630;
    *(uint8_t*)0x7fff001fee74 = t631;
    *(uint8_t*)0x7fff001fee73 = t632;
    *(uint8_t*)0x7fff001fee72 = t633;
    *(uint8_t*)0x7fff001fee71 = t634;
    *(uint64_t*)0x7fff001fee70 = v6204;

    // 0x14127cff1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t635;
    *(uint8_t*)0x7fff001fee1e = t636;
    *(uint8_t*)0x7fff001fee1d = t637;
    *(uint8_t*)0x7fff001fee1c = t638;
    *(uint8_t*)0x7fff001fee1b = t639;
    *(uint8_t*)0x7fff001fee1a = t640;
    *(uint8_t*)0x7fff001fee19 = t641;
    *(uint64_t*)0x7fff001fee18 = v6287;

    // 0x14127cffc: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t642;
    *(uint8_t*)0x7fff001fee8e = t643;
    *(uint8_t*)0x7fff001fee8d = t644;
    *(uint8_t*)0x7fff001fee8c = t645;
    *(uint8_t*)0x7fff001fee8b = t646;
    *(uint8_t*)0x7fff001fee8a = t647;
    *(uint8_t*)0x7fff001fee89 = t648;
    *(uint64_t*)0x7fff001fee88 = v6309;

    // 0x14127d008: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t649;
    *(uint8_t*)0x7fff001fee96 = t650;
    *(uint8_t*)0x7fff001fee95 = t651;
    *(uint8_t*)0x7fff001fee94 = t652;
    *(uint8_t*)0x7fff001fee93 = t653;
    *(uint8_t*)0x7fff001fee92 = t654;
    *(uint8_t*)0x7fff001fee91 = t655;
    *(uint64_t*)0x7fff001fee90 = v6328;

    // 0x14127d043: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t656;
    *(uint8_t*)0x7fff001feece = t657;
    *(uint8_t*)0x7fff001feecd = t658;
    *(uint8_t*)0x7fff001feecc = t659;
    *(uint8_t*)0x7fff001feecb = t660;
    *(uint8_t*)0x7fff001feeca = t661;
    *(uint8_t*)0x7fff001feec9 = t662;
    *(uint64_t*)0x7fff001feec8 = v6377;

    // 0x14127d0a1: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t663;
    *(uint8_t*)0x7fff001feeee = t664;
    *(uint8_t*)0x7fff001feeed = t665;
    *(uint8_t*)0x7fff001feeec = t666;
    *(uint8_t*)0x7fff001feeeb = t667;
    *(uint8_t*)0x7fff001feeea = t668;
    *(uint8_t*)0x7fff001feee9 = t669;
    *(uint64_t*)0x7fff001feee8 = v6450;

    // 0x14127d176: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t670;
    *(uint8_t*)0x7fff001fef2e = t671;
    *(uint8_t*)0x7fff001fef2d = t672;
    *(uint8_t*)0x7fff001fef2c = t673;
    *(uint8_t*)0x7fff001fef2b = t674;
    *(uint8_t*)0x7fff001fef2a = t675;
    *(uint8_t*)0x7fff001fef29 = t676;
    *(uint64_t*)0x7fff001fef28 = v6643;

    // 0x14127d1a2: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t677;
    *(uint8_t*)0x7fff001fef36 = t678;
    *(uint8_t*)0x7fff001fef35 = t679;
    *(uint8_t*)0x7fff001fef34 = t680;
    *(uint8_t*)0x7fff001fef33 = t681;
    *(uint8_t*)0x7fff001fef32 = t682;
    *(uint8_t*)0x7fff001fef31 = t683;
    *(uint64_t*)0x7fff001fef30 = v6706;

    // 0x14127d224: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t684;
    *(uint8_t*)0x7fff001fef46 = t685;
    *(uint8_t*)0x7fff001fef45 = t686;
    *(uint8_t*)0x7fff001fef44 = t687;
    *(uint8_t*)0x7fff001fef43 = t688;
    *(uint8_t*)0x7fff001fef42 = t689;
    *(uint8_t*)0x7fff001fef41 = t690;
    *(uint64_t*)0x7fff001fef40 = v6811;

    // 0x14127d230: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t691;
    *(uint8_t*)0x7fff001fef96 = t692;
    *(uint8_t*)0x7fff001fef95 = t693;
    *(uint8_t*)0x7fff001fef94 = t694;
    *(uint8_t*)0x7fff001fef93 = t695;
    *(uint8_t*)0x7fff001fef92 = t696;
    *(uint8_t*)0x7fff001fef91 = t697;
    *(uint64_t*)0x7fff001fef90 = v6830;

    // 0x14127d278: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t698;
    *(uint8_t*)0x7fff001fefb6 = t699;
    *(uint8_t*)0x7fff001fefb5 = t700;
    *(uint8_t*)0x7fff001fefb4 = t701;
    *(uint8_t*)0x7fff001fefb3 = t702;
    *(uint8_t*)0x7fff001fefb2 = t703;
    *(uint8_t*)0x7fff001fefb1 = t704;
    *(uint64_t*)0x7fff001fefb0 = v6931;

    // 0x14127d2e4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t705;
    *(uint8_t*)0x7fff001fefde = t706;
    *(uint8_t*)0x7fff001fefdd = t707;
    *(uint8_t*)0x7fff001fefdc = t708;
    *(uint8_t*)0x7fff001fefdb = t709;
    *(uint8_t*)0x7fff001fefda = t710;
    *(uint8_t*)0x7fff001fefd9 = t711;
    *(uint64_t*)0x7fff001fefd8 = v7046;

    // 0x14039440e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x140394413;

    // 0x14039441b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x14039441f;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t712;
    *(uint8_t*)0x7fff001ff04c = t712;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t713;
    *(uint8_t*)0x7fff001ff04c = t713;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t714;
    *(uint8_t*)0x7fff001ff04c = t714;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t715;
    *(uint8_t*)0x7fff001ff04c = t715;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t716;
    *(uint8_t*)0x7fff001ff04c = t716;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t717;
    *(uint8_t*)0x7fff001ff04c = t717;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t718;
    *(uint8_t*)0x7fff001ff04c = t718;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t719;
    *(uint8_t*)0x7fff001ff04c = t719;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t720;
    *(uint8_t*)0x7fff001ff04c = t720;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t721;
    *(uint8_t*)0x7fff001ff04c = t721;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t722;
    *(uint8_t*)0x7fff001ff04c = t722;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t723;
    *(uint8_t*)0x7fff001ff04c = t723;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t724;
    *(uint8_t*)0x7fff001ff04c = t724;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t725;
    *(uint8_t*)0x7fff001ff04c = t725;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t726;
    *(uint8_t*)0x7fff001ff04c = t726;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t727;
    *(uint8_t*)0x7fff001ff04c = t727;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t728;
    *(uint8_t*)0x7fff001ff04c = t728;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t729;
    *(uint8_t*)0x7fff001ff04c = t729;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t730;
    *(uint8_t*)0x7fff001ff04c = t730;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t731;
    *(uint8_t*)0x7fff001ff04c = t731;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t732;
    *(uint8_t*)0x7fff001ff04c = t732;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t733;
    *(uint8_t*)0x7fff001ff04c = t733;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t734;
    *(uint8_t*)0x7fff001ff04c = t734;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t735;
    *(uint8_t*)0x7fff001ff04c = t735;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t736;
    *(uint8_t*)0x7fff001ff04c = t736;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t737;
    *(uint8_t*)0x7fff001ff04c = t737;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t738;
    *(uint8_t*)0x7fff001ff04c = t738;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t739;
    *(uint8_t*)0x7fff001ff04c = t739;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t740;
    *(uint8_t*)0x7fff001ff04c = t740;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t741;
    *(uint8_t*)0x7fff001ff04c = t741;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t742;
    *(uint8_t*)0x7fff001ff04c = t742;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t743;
    *(uint8_t*)0x7fff001ff04c = t743;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t744;
    *(uint8_t*)0x7fff001ff04c = t744;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t745;
    *(uint8_t*)0x7fff001ff04c = t745;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t746;
    *(uint8_t*)0x7fff001ff04c = t746;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t747;
    *(uint8_t*)0x7fff001ff04c = t747;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t748;
    *(uint8_t*)0x7fff001ff04c = t748;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t749;
    *(uint8_t*)0x7fff001ff04c = t749;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t750;
    *(uint8_t*)0x7fff001ff04c = t750;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t751;
    *(uint8_t*)0x7fff001ff04c = t751;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t752;
    *(uint8_t*)0x7fff001ff04c = t752;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t753;
    *(uint8_t*)0x7fff001ff04c = t753;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = t754;
    *(uint8_t*)0x7fff001ff04c = t754;
```
