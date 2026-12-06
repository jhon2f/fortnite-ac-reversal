# Devirtualized pseudocode — chain driver_14039441f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039441f` |
| seed | `0x3e6015c1e54bd9e4` |
| insns_emulated | `3389` |
| expected_insns | `897` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfc239de215bd5f5e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 875 |
| raw mem_writes | 5963 |
| stmts after lifting | 2116 |
| constant-only writes before fold | 945 |
| constant-only writes after fold  | 945 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 455 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xc6323281438ca9d0
   rcx = 0xb59c6c9c16d65069
   rdx = 0xfc239de215bd4c98
   r12 = 0xc66f4bd9dddcff68
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xfc239de215bd5f60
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
  t125 = concat(extract<63:8>(v4488), (((v4493 == 0) ? 0x1 : 0x0) & 0x92))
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
  t166 = (v5077 + v5097)
  t167 = (v5160 - v5097)
  t168 = (v5150 + v5162)
  t169 = (v5208 - v5097)
  t170 = (v5101 + v5226)
  t171 = (v5216 - v5226)
  t172 = (v5365 | v3513)
  t173 = (v5383 - v5385)
  t174 = (v5367 | v3640)
  t175 = concat(0x0, ((v5424 == 1) ? 0x1 : 0x0))
  t176 = (v5432 ^ v5430)
  t177 = (v5434 * v5430)
  t178 = (v5445 >> 0x3c)
  t179 = (v5454 >> 0x20)
  t180 = (v5456 >> (zext<64>(extract<7:0>(v5447)) & 0x3f))
  t181 = zext<?>(v5483)
  t182 = (v5463 ^ v5441)
  t183 = (v5491 * v5430)
  t184 = (v5498 ^ v3460)
  t185 = (v5502 - v5385)
  t186 = (v5528 - v5395)
  t187 = (v5538 + v5530)
  t188 = (v5540 * v5484)
  t189 = (v5548 + v5395)
  t190 = (v5571 * v3360)
  t191 = (v5484 | v5399)
  t192 = (v5595 * v3360)
  t193 = (v5625 * v3360)
  t194 = (v3360 ^ v5642)
  t195 = (v5644 * v5642)
  t196 = (v5655 >> 0x3c)
  t197 = (v5664 >> 0x20)
  t198 = (v5666 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
  t199 = (v5673 ^ v5651)
  t200 = (v5680 * v5642)
  t201 = (v5687 ^ v3756)
  t202 = (v5385 + v5563)
  t203 = (v5702 - v5700)
  t204 = (v5691 - v5700)
  t205 = (v5718 - v5714)
  t206 = (v5734 + v5726)
  t207 = (v5736 * v5744)
  t208 = (v5714 + v5746)
  t209 = (v5700 + v5750)
  t210 = (v5760 - v5752)
  t211 = (v5821 - v5698)
  t212 = (v5836 - v5563)
  t213 = (v5838 - v5714)
  t214 = (v5846 - v5746)
  t215 = (v5874 + v5866)
  t216 = (v5563 + v3956)
  t217 = (v5884 + v5750)
  t218 = (v5908 + v5900)
  t219 = (v5943 * v5945)
  t220 = (v5951 * v5945)
  t221 = (v5959 * v5957)
  t222 = (v5961 + v5947)
  t223 = (v5953 * v5941)
  t224 = (v5977 * v5945)
  t225 = (v5945 * v5957)
  t226 = (v5979 + v5973)
  t227 = (v5987 + v5995)
  t228 = (v5973 - v6001)
  t229 = (v6005 + v5983)
  t230 = (v6025 + v5987)
  t231 = (v6013 * v5744)
  t232 = (v6032 - v6001)
  t233 = (v6044 - v6040)
  t234 = (v6060 + v6052)
  t235 = (v6001 + v5965)
  t236 = (v6070 + v6040)
  t237 = (v6124 | v5744)
  t238 = (v6126 | v6135)
  t239 = (v6146 * v6148)
  t240 = (v6154 * v6148)
  t241 = (v6162 * v6156)
  t242 = (v6164 + v6150)
  t243 = (v6148 * v6160)
  t244 = (v6156 * v6144)
  t245 = (v6176 + v5189)
  t246 = (v6184 + v6180)
  t247 = (v6244 * v6287)
  t248 = (v6272 + v6305)
  t249 = (v6341 * v6343)
  t250 = (v6345 + v5573)
  t251 = (v6357 * v6343)
  t252 = (v6359 + v5627)
  t253 = (v6363 * v6371)
  t254 = (v6373 + v6349)
  t255 = (v6404 * v6398)
  t256 = (v6412 * v6406)
  t257 = (v6414 + v6400)
  t258 = (v6432 * v6406)
  t259 = (v6434 + v6428)
  t260 = (v6438 * v6371)
  t261 = (v6446 + v6418)
  t262 = (v6531 * v3340)
  t263 = (v6527 - v6539)
  t264 = (v6561 * v6137)
  t265 = (v6575 * v6577)
  t266 = (v6137 * v6577)
  t267 = (v6589 * v6583)
  t268 = (v6591 + v6579)
  t269 = (v6577 * v6587)
  t270 = (v6481 + v6603)
  t271 = (v6583 * v6573)
  t272 = (v6619 + v6607)
  t273 = (v6621 + v6615)
  t274 = (v6668 - v6569)
  t275 = (v6670 - v6539)
  t276 = (v6539 + v6664)
  t277 = (v6686 + v6569)
  t278 = (v6727 * v6729)
  t279 = (v6737 * v6729)
  t280 = (v6729 * v6749)
  t281 = (v6757 * v6749)
  t282 = (v6751 * v6763)
  t283 = (v6759 + v6767)
  t284 = (v6779 + v6771)
  t285 = (v6771 + v6789)
  t286 = (v6799 * v6287)
  t287 = (v6843 * v6749)
  t288 = (v6765 * v6755)
  t289 = (v6849 + v6845)
  t290 = (v6749 * v6755)
  t291 = (v6767 - v6869)
  t292 = (v6873 + v6861)
  t293 = (v6881 * v6889)
  t294 = (v6791 - v6869)
  t295 = (v6895 - v6891)
  t296 = (v6869 + v6853)
  t297 = (v6915 + v6891)
  t298 = (v6950 - v3928)
  t299 = (v6964 - v6960)
  t300 = (v6974 + v6966)
  t301 = (v6976 * v5484)
  t302 = (v5828 - v6960)
  t303 = (v6988 - v6984)
  t304 = (v7004 + v6996)
  t305 = (v6960 + v3956)
  t306 = (v7014 + v6984)
  t307 = (v7030 + v7022)
  t308 = (v7065 + v6745)
  t309 = (v7067 - v7077)
  t310 = (v7089 + v7081)
  t311 = (v7091 * v6889)
  t312 = (v7081 - v7099)
  t313 = (v7111 + v7103)
  t314 = (v7133 + v7125)
  t315 = (v6731 + v4745)
  t316 = (v7147 + v7077)
  t317 = (v7155 + v7099)
  t318 = (v7187 + v7179)
  t319 = (v7189 + v5922)
  t320 = (v7345 * v7343)
  t321 = (v7351 >> 0x20)
  t322 = (v7360 >> 0x3c)
  t323 = (v7353 >> (zext<64>(extract<7:0>(v7362)) & 0x3f))
  t324 = (v7369 ^ v7347)
  t325 = (v7376 * v7343)
  t326 = (v7383 ^ v7287)
  t327 = concat(extract<63:8>(v7281), vip_ctx_208)
  t328 = (v7398 * v7387)
  t329 = (v7404 ^ v7287)
  t330 = (v7406 ^ v7400)
  t331 = (v7420 * v7387)
  t332 = (v7426 - v7422)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<63:56>(v3029)
  t418 = extract<55:48>(v3029)
  t419 = extract<47:40>(v3029)
  t420 = extract<39:32>(v3029)
  t421 = extract<31:24>(v3029)
  t422 = extract<23:16>(v3029)
  t423 = extract<15:8>(v3029)
  t424 = (v3318 - v3325)
  t425 = (extract<31:0>(v3337) & extract<31:0>(v3265))
  t426 = extract<63:56>(v3340)
  t427 = extract<55:48>(v3340)
  t428 = extract<47:40>(v3340)
  t429 = extract<39:32>(v3340)
  t430 = extract<31:24>(v3339)
  t431 = extract<23:16>(v3339)
  t432 = extract<15:8>(v3339)
  t433 = extract<63:56>(v3513)
  t434 = extract<55:48>(v3513)
  t435 = extract<47:40>(v3513)
  t436 = extract<39:32>(v3513)
  t437 = extract<31:24>(v3513)
  t438 = extract<23:16>(v3513)
  t439 = extract<15:8>(v3513)
  t440 = extract<63:56>(v3460)
  t441 = extract<55:48>(v3460)
  t442 = extract<47:40>(v3460)
  t443 = extract<39:32>(v3460)
  t444 = extract<31:24>(v3460)
  t445 = extract<23:16>(v3460)
  t446 = extract<15:8>(v3460)
  t447 = extract<63:56>(v3562)
  t448 = extract<55:48>(v3562)
  t449 = extract<47:40>(v3562)
  t450 = extract<39:32>(v3562)
  t451 = extract<31:24>(v3562)
  t452 = extract<23:16>(v3562)
  t453 = extract<15:8>(v3562)
  t454 = extract<63:56>(v3640)
  t455 = extract<55:48>(v3640)
  t456 = extract<47:40>(v3640)
  t457 = extract<39:32>(v3640)
  t458 = extract<31:24>(v3640)
  t459 = extract<23:16>(v3640)
  t460 = extract<15:8>(v3640)
  t461 = extract<63:56>(v3756)
  t462 = extract<55:48>(v3756)
  t463 = extract<47:40>(v3756)
  t464 = extract<39:32>(v3756)
  t465 = extract<31:24>(v3756)
  t466 = extract<23:16>(v3756)
  t467 = extract<15:8>(v3756)
  t468 = extract<63:56>(v3928)
  t469 = extract<55:48>(v3928)
  t470 = extract<47:40>(v3928)
  t471 = extract<39:32>(v3928)
  t472 = extract<31:24>(v3928)
  t473 = extract<23:16>(v3928)
  t474 = extract<15:8>(v3928)
  t475 = extract<63:56>(v3956)
  t476 = extract<55:48>(v3956)
  t477 = extract<47:40>(v3956)
  t478 = extract<39:32>(v3956)
  t479 = extract<31:24>(v3956)
  t480 = extract<23:16>(v3956)
  t481 = extract<15:8>(v3956)
  t482 = (extract<31:0>(v4011) & 0x1)
  t483 = extract<63:56>(v4120)
  t484 = extract<55:48>(v4120)
  t485 = extract<47:40>(v4120)
  t486 = extract<39:32>(v4120)
  t487 = extract<31:24>(v4119)
  t488 = extract<23:16>(v4119)
  t489 = extract<15:8>(v4119)
  t490 = extract<63:56>(v4448)
  t491 = extract<55:48>(v4448)
  t492 = extract<47:40>(v4448)
  t493 = extract<39:32>(v4448)
  t494 = extract<31:24>(v4448)
  t495 = extract<23:16>(v4448)
  t496 = extract<15:8>(v4448)
  t497 = (((v4493 == 0) ? 0x1 : 0x0) & 0x92)
  t498 = zext<?>(v4511)
  t499 = extract<63:56>(v4599)
  t500 = extract<55:48>(v4599)
  t501 = extract<47:40>(v4599)
  t502 = extract<39:32>(v4599)
  t503 = extract<31:24>(v4599)
  t504 = extract<23:16>(v4599)
  t505 = extract<15:8>(v4599)
  t506 = extract<63:56>(v4614)
  t507 = extract<55:48>(v4614)
  t508 = extract<47:40>(v4614)
  t509 = extract<39:32>(v4614)
  t510 = extract<31:24>(v4614)
  t511 = extract<23:16>(v4614)
  t512 = extract<15:8>(v4614)
  t513 = extract<63:56>(v4629)
  t514 = extract<55:48>(v4629)
  t515 = extract<47:40>(v4629)
  t516 = extract<39:32>(v4629)
  t517 = extract<31:24>(v4629)
  t518 = extract<23:16>(v4629)
  t519 = extract<15:8>(v4629)
  t520 = (v4590 - v4581)
  t521 = (extract<31:0>(v4649) + zext<?>(v4658))
  t522 = extract<63:56>(v4706)
  t523 = extract<55:48>(v4706)
  t524 = extract<47:40>(v4706)
  t525 = extract<39:32>(v4706)
  t526 = extract<31:24>(v4706)
  t527 = extract<23:16>(v4706)
  t528 = extract<15:8>(v4706)
  t529 = extract<63:56>(v4719)
  t530 = extract<55:48>(v4719)
  t531 = extract<47:40>(v4719)
  t532 = extract<39:32>(v4719)
  t533 = extract<31:24>(v4719)
  t534 = extract<23:16>(v4719)
  t535 = extract<15:8>(v4719)
  t536 = extract<63:56>(v4758)
  t537 = extract<55:48>(v4758)
  t538 = extract<47:40>(v4758)
  t539 = extract<39:32>(v4758)
  t540 = extract<31:24>(v4758)
  t541 = extract<23:16>(v4758)
  t542 = extract<15:8>(v4758)
  t543 = extract<63:56>(v4771)
  t544 = extract<55:48>(v4771)
  t545 = extract<47:40>(v4771)
  t546 = extract<39:32>(v4771)
  t547 = extract<31:24>(v4771)
  t548 = extract<23:16>(v4771)
  t549 = extract<15:8>(v4771)
  t550 = extract<31:0>(v3360)
  t551 = (v4951 & 0x3fffffff)
  t552 = extract<31:0>((0x88 + v3360))
  t553 = (v4962 & 0x3fffffff)
  t554 = extract<31:0>(v4975)
  t555 = (v4982 & 0x3fffffff)
  t556 = (v4965 - v4954)
  t557 = (extract<31:0>(v4975) + zext<?>(v4995))
  t558 = (0x3fffffff & v5001)
  t559 = (v5010 - v4985)
  t560 = (extract<7:0>(v5034) + zext<?>(v5043))
  t561 = zext<?>(v5066)
  t562 = (extract<31:0>(v5481) & 0x1)
  t563 = extract<63:56>(v5509)
  t564 = extract<55:48>(v5509)
  t565 = extract<47:40>(v5509)
  t566 = extract<39:32>(v5509)
  t567 = extract<31:24>(v5509)
  t568 = extract<23:16>(v5509)
  t569 = extract<15:8>(v5509)
  t570 = extract<63:56>(v5484)
  t571 = extract<55:48>(v5484)
  t572 = extract<47:40>(v5484)
  t573 = extract<39:32>(v5484)
  t574 = extract<31:24>(v5483)
  t575 = extract<23:16>(v5483)
  t576 = extract<15:8>(v5483)
  t577 = extract<63:56>(v5573)
  t578 = extract<55:48>(v5573)
  t579 = extract<47:40>(v5573)
  t580 = extract<39:32>(v5573)
  t581 = extract<31:24>(v5573)
  t582 = extract<23:16>(v5573)
  t583 = extract<15:8>(v5573)
  t584 = extract<63:56>(v5588)
  t585 = extract<55:48>(v5588)
  t586 = extract<47:40>(v5588)
  t587 = extract<39:32>(v5588)
  t588 = extract<31:24>(v5588)
  t589 = extract<23:16>(v5588)
  t590 = extract<15:8>(v5588)
  t591 = extract<63:56>(v5610)
  t592 = extract<55:48>(v5610)
  t593 = extract<47:40>(v5610)
  t594 = extract<39:32>(v5610)
  t595 = extract<31:24>(v5610)
  t596 = extract<23:16>(v5610)
  t597 = extract<15:8>(v5610)
  t598 = extract<63:56>(v5627)
  t599 = extract<55:48>(v5627)
  t600 = extract<47:40>(v5627)
  t601 = extract<39:32>(v5627)
  t602 = extract<31:24>(v5627)
  t603 = extract<23:16>(v5627)
  t604 = extract<15:8>(v5627)
  t605 = extract<63:56>(v5922)
  t606 = extract<55:48>(v5922)
  t607 = extract<47:40>(v5922)
  t608 = extract<39:32>(v5922)
  t609 = extract<31:24>(v5922)
  t610 = extract<23:16>(v5922)
  t611 = extract<15:8>(v5922)
  t612 = extract<63:56>(v6092)
  t613 = extract<55:48>(v6092)
  t614 = extract<47:40>(v6092)
  t615 = extract<39:32>(v6092)
  t616 = extract<31:24>(v6092)
  t617 = extract<23:16>(v6092)
  t618 = extract<15:8>(v6092)
  t619 = extract<63:56>(v6204)
  t620 = extract<55:48>(v6204)
  t621 = extract<47:40>(v6204)
  t622 = extract<39:32>(v6204)
  t623 = extract<31:24>(v6204)
  t624 = extract<23:16>(v6204)
  t625 = extract<15:8>(v6204)
  t626 = extract<63:56>(v6287)
  t627 = extract<55:48>(v6287)
  t628 = extract<47:40>(v6287)
  t629 = extract<39:32>(v6287)
  t630 = extract<63:56>(v6309)
  t631 = extract<55:48>(v6309)
  t632 = extract<47:40>(v6309)
  t633 = extract<39:32>(v6309)
  t634 = extract<31:24>(v6309)
  t635 = extract<23:16>(v6309)
  t636 = extract<15:8>(v6309)
  t637 = extract<63:56>(v6328)
  t638 = extract<55:48>(v6328)
  t639 = extract<47:40>(v6328)
  t640 = extract<39:32>(v6328)
  t641 = extract<31:24>(v6328)
  t642 = extract<23:16>(v6328)
  t643 = extract<15:8>(v6328)
  t644 = extract<63:56>(v6377)
  t645 = extract<55:48>(v6377)
  t646 = extract<47:40>(v6377)
  t647 = extract<39:32>(v6377)
  t648 = extract<31:24>(v6377)
  t649 = extract<23:16>(v6377)
  t650 = extract<15:8>(v6377)
  t651 = extract<63:56>(v6450)
  t652 = extract<55:48>(v6450)
  t653 = extract<47:40>(v6450)
  t654 = extract<39:32>(v6450)
  t655 = extract<31:24>(v6450)
  t656 = extract<23:16>(v6450)
  t657 = extract<15:8>(v6450)
  t658 = extract<63:56>(v6643)
  t659 = extract<55:48>(v6643)
  t660 = extract<47:40>(v6643)
  t661 = extract<39:32>(v6643)
  t662 = extract<31:24>(v6643)
  t663 = extract<23:16>(v6643)
  t664 = extract<15:8>(v6643)
  t665 = extract<63:56>(v6706)
  t666 = extract<55:48>(v6706)
  t667 = extract<47:40>(v6706)
  t668 = extract<39:32>(v6706)
  t669 = extract<31:24>(v6706)
  t670 = extract<23:16>(v6706)
  t671 = extract<15:8>(v6706)
  t672 = extract<63:56>(v6811)
  t673 = extract<55:48>(v6811)
  t674 = extract<47:40>(v6811)
  t675 = extract<39:32>(v6811)
  t676 = extract<31:24>(v6811)
  t677 = extract<23:16>(v6811)
  t678 = extract<15:8>(v6811)
  t679 = extract<63:56>(v6830)
  t680 = extract<55:48>(v6830)
  t681 = extract<47:40>(v6830)
  t682 = extract<39:32>(v6830)
  t683 = extract<31:24>(v6830)
  t684 = extract<23:16>(v6830)
  t685 = extract<15:8>(v6830)
  t686 = extract<63:56>(v6931)
  t687 = extract<55:48>(v6931)
  t688 = extract<47:40>(v6931)
  t689 = extract<39:32>(v6931)
  t690 = extract<31:24>(v6931)
  t691 = extract<23:16>(v6931)
  t692 = extract<15:8>(v6931)
  t693 = extract<63:56>(v7046)
  t694 = extract<55:48>(v7046)
  t695 = extract<47:40>(v7046)
  t696 = extract<39:32>(v7046)
  t697 = extract<31:24>(v7046)
  t698 = extract<23:16>(v7046)
  t699 = extract<15:8>(v7046)
  t700 = extract<63:56>(v7251)
  t701 = extract<55:48>(v7251)
  t702 = extract<47:40>(v7251)
  t703 = extract<39:32>(v7251)
  t704 = extract<31:24>(v7251)
  t705 = extract<23:16>(v7251)
  t706 = extract<15:8>(v7251)
  t707 = extract<63:56>(v7281)
  t708 = extract<55:48>(v7281)
  t709 = extract<47:40>(v7281)
  t710 = extract<39:32>(v7281)
  t711 = extract<31:24>(v7281)
  t712 = extract<23:16>(v7281)
  t713 = extract<15:8>(v7281)
  t714 = extract<7:0>(v7422)
  t715 = (0x2 * extract<7:0>(v7422))
  t716 = (0x3 * extract<7:0>(v7422))
  t717 = (0x4 * extract<7:0>(v7422))
  t718 = (0x5 * extract<7:0>(v7422))
  t719 = (0x6 * extract<7:0>(v7422))
  t720 = (0x7 * extract<7:0>(v7422))
  t721 = (0x8 * extract<7:0>(v7422))
  t722 = (0x9 * extract<7:0>(v7422))
  t723 = (0xa * extract<7:0>(v7422))
  t724 = (0xb * extract<7:0>(v7422))
  t725 = (0xc * extract<7:0>(v7422))
  t726 = (0xd * extract<7:0>(v7422))
  t727 = (0xe * extract<7:0>(v7422))
  t728 = (0xf * extract<7:0>(v7422))
  t729 = (0x10 * extract<7:0>(v7422))
  t730 = (0x11 * extract<7:0>(v7422))
  t731 = (0x12 * extract<7:0>(v7422))
  t732 = (0x13 * extract<7:0>(v7422))
  t733 = (0x14 * extract<7:0>(v7422))
  t734 = (0x15 * extract<7:0>(v7422))
  t735 = (0x16 * extract<7:0>(v7422))
  t736 = (0x17 * extract<7:0>(v7422))
  t737 = (0x18 * extract<7:0>(v7422))
  t738 = (0x19 * extract<7:0>(v7422))
  t739 = (0x1a * extract<7:0>(v7422))
  t740 = (0x1b * extract<7:0>(v7422))
  t741 = (0x1c * extract<7:0>(v7422))
  t742 = (0x1d * extract<7:0>(v7422))
  t743 = (0x1e * extract<7:0>(v7422))
  t744 = (0x1f * extract<7:0>(v7422))
  t745 = (0x20 * extract<7:0>(v7422))
  t746 = (0x21 * extract<7:0>(v7422))
  t747 = (0x22 * extract<7:0>(v7422))
  t748 = (0x23 * extract<7:0>(v7422))
  t749 = (0x24 * extract<7:0>(v7422))
  t750 = (0x25 * extract<7:0>(v7422))
  t751 = (0x26 * extract<7:0>(v7422))
  t752 = (0x27 * extract<7:0>(v7422))
  t753 = (0x28 * extract<7:0>(v7422))
  t754 = (0x29 * extract<7:0>(v7422))
  t755 = (0x2a * extract<7:0>(v7422))
  t756 = (0x2b * extract<7:0>(v7422))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401850fe: mov rax, qword ptr [r12]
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

    // 0x14127c9ce: or rcx, rax
    rcx = v4426;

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

    // 0x14127cb8c: mov rcx, rdi
    rcx = v4732;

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

    // 0x14127cbf6: imul rsi, r10
    rsi = v5087;

    // 0x14127cbfa: add r14, rsi
    r14 = t166;

    // 0x14127cc2d: mov r8, qword ptr [rbp - 0x48]
    r8 = v2851;

    // 0x14127cc31: mov rax, r8
    rax = v5158;

    // 0x14127cc34: sub rax, rsi
    rax = t167;

    // 0x14127cc37: add rdx, rax
    rdx = t168;

    // 0x14127cc5e: sub r8, rsi
    r8 = t169;

    // 0x14127cc61: mov r9, qword ptr [rbp - 0x30]
    r9 = v2981;

    // 0x14127cc65: imul rdx, r9
    rdx = v5170;

    // 0x14127cc69: add r14, rdx
    r14 = t170;

    // 0x14127cc6c: sub r8, rdx
    r8 = t171;

    // 0x14127cca3: imul rsi, r9
    rsi = v5293;

    // 0x14127ccd2: add rdi, rdx
    rdi = v5349;

    // 0x14127ccd5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3562;

    // 0x14127ccd9: or rcx, qword ptr [rbp - 0x10]
    rcx = t172;

    // 0x14127cced: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3928;

    // 0x14127ccf1: sub r9, rsi
    r9 = t173;

    // 0x14127ccf4: imul r9, rax
    r9 = v5387;

    // 0x14127ccf8: mov r15, rax
    r15 = v5376;

    // 0x14127cd01: or rcx, qword ptr [rbp - 0x20]
    rcx = t174;

    // 0x14127cd05: sete al
    rax = t175;

    // 0x14127cd08: mov rbx, rax
    rbx = v5426;

    // 0x14127cd15: mov rdx, r11
    rdx = v3360;

    // 0x14127cd18: xor rdx, rax
    rdx = t176;

    // 0x14127cd1b: imul rdx, rax
    rdx = t177;

    // 0x14127cd1f: mov rcx, rdx
    rcx = v5441;

    // 0x14127cd22: shr rcx, 0x3c
    rcx = t178;

    // 0x14127cd26: mov r12, rdx
    r12 = v5441;

    // 0x14127cd29: shr r12, 0x20
    r12 = t179;

    // 0x14127cd2d: shr r12, cl
    r12 = t180;

    // 0x14127cd34: mov rcx, rbx
    rcx = v5428;

    // 0x14127cd37: and ecx, r10d
    rcx = t181;

    // 0x14127cd3a: xor r12, rdx
    r12 = t182;

    // 0x14127cd3d: imul r12, rax
    r12 = t183;

    // 0x14127cd41: xor r12, qword ptr [rbp - 0x40]
    r12 = t184;

    // 0x14127cd45: sub r12, rsi
    r12 = t185;

    // 0x14127cd4c: mov rax, r12
    rax = v5509;

    // 0x14127cd4f: sub rax, r9
    rax = t186;

    // 0x14127cd5c: add rbx, rax
    rbx = t187;

    // 0x14127cd5f: imul rbx, rcx
    rbx = t188;

    // 0x14127cd67: add rbx, r9
    rbx = t189;

    // 0x14127cd74: imul rax, r11
    rax = t190;

    // 0x14127cd7c: or rcx, r15
    rcx = t191;

    // 0x14127cd7f: mov rax, rcx
    rax = v5588;

    // 0x14127cd82: mov r9, rcx
    r9 = v5588;

    // 0x14127cd89: imul rax, r11
    rax = t192;

    // 0x14127cd9b: imul rax, r11
    rax = t193;

    // 0x14127cdad: xor r11, rax
    r11 = t194;

    // 0x14127cdb0: imul r11, rax
    r11 = t195;

    // 0x14127cdb4: mov rcx, r11
    rcx = v5651;

    // 0x14127cdb7: shr rcx, 0x3c
    rcx = t196;

    // 0x14127cdbb: mov rdx, r11
    rdx = v5651;

    // 0x14127cdbe: shr rdx, 0x20
    rdx = t197;

    // 0x14127cdc2: shr rdx, cl
    rdx = t198;

    // 0x14127cdc5: xor rdx, r11
    rdx = t199;

    // 0x14127cdc8: imul rdx, rax
    rdx = t200;

    // 0x14127cdcc: xor rdx, qword ptr [rbp - 0x50]
    rdx = t201;

    // 0x14127cdd0: mov r8, rsi
    r8 = v5385;

    // 0x14127cdd3: lea rax, [rsi + rbx]
    rax = t202;

    // 0x14127cde1: sub r11, rax
    r11 = t203;

    // 0x14127cde4: mov r13, qword ptr [rbp - 0x78]
    r13 = v4426;

    // 0x14127cde8: imul r11, r13
    r11 = v5704;

    // 0x14127cdec: sub rdx, rax
    rdx = t204;

    // 0x14127cdef: sub rdx, r11
    rdx = t205;

    // 0x14127cdfc: add rsi, rdx
    rsi = t206;

    // 0x14127cdff: mov r10, qword ptr [rbp - 0x80]
    r10 = v4120;

    // 0x14127ce03: imul rsi, r10
    rsi = t207;

    // 0x14127ce07: lea rdi, [r11 + rsi]
    rdi = t208;

    // 0x14127ce0b: add rax, rdi
    rax = t209;

    // 0x14127ce18: sub rdx, rax
    rdx = t210;

    // 0x14127ce25: mov r14, qword ptr [rbp - 0x88]
    r14 = v4013;

    // 0x14127ce2c: xor r14, rax
    r14 = v5770;

    // 0x14127ce33: mov rcx, r14
    rcx = v5781;

    // 0x14127ce3a: mov r15, r14
    r15 = v5781;

    // 0x14127ce52: sub r15, r8
    r15 = t211;

    // 0x14127ce55: mov rax, r15
    rax = v5828;

    // 0x14127ce58: sub rax, rbx
    rax = t212;

    // 0x14127ce5b: sub rax, r11
    rax = t213;

    // 0x14127ce5e: sub rax, rsi
    rax = t214;

    // 0x14127ce69: sub rax, rdx
    rax = v5854;

    // 0x14127ce76: add rsi, rax
    rsi = t215;

    // 0x14127ce79: add rbx, qword ptr [rbp - 0xa0]
    rbx = t216;

    // 0x14127ce80: add rbx, rdi
    rbx = t217;

    // 0x14127ce83: add rbx, rdx
    rbx = v5892;

    // 0x14127ce90: add r8, rbx
    r8 = t218;

    // 0x14127ce9b: add r8, rsi
    r8 = v5910;

    // 0x14127ceb0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4706;

    // 0x14127ceb7: imul rdx, rcx
    rdx = t219;

    // 0x14127cebb: mov rsi, r9
    rsi = v5597;

    // 0x14127cebe: imul rsi, rcx
    rsi = t220;

    // 0x14127cecc: mov r11, rsi
    r11 = v5953;

    // 0x14127cecf: imul r11, rdi
    r11 = t221;

    // 0x14127ced3: add r11, rdx
    r11 = t222;

    // 0x14127ced6: imul rsi, rax
    rsi = t223;

    // 0x14127cede: imul rax, rcx
    rax = t224;

    // 0x14127cee2: imul rcx, rdi
    rcx = t225;

    // 0x14127cee6: add rax, rsi
    rax = t226;

    // 0x14127cee9: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4732;

    // 0x14127cef0: lea rdx, [rax + r9]
    rdx = t227;

    // 0x14127cef4: mov r14, r13
    r14 = v5712;

    // 0x14127cef7: imul rdx, r13
    rdx = v5997;

    // 0x14127cefb: sub rsi, rdx
    rsi = t228;

    // 0x14127cefe: add rsi, rcx
    rsi = t229;

    // 0x14127cf0b: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2798;

    // 0x14127cf15: add rdi, rax
    rdi = t230;

    // 0x14127cf18: imul rsi, r10
    rsi = t231;

    // 0x14127cf1c: sub rdi, rdx
    rdi = t232;

    // 0x14127cf1f: sub rdi, rsi
    rdi = t233;

    // 0x14127cf2c: add rax, rdi
    rax = t234;

    // 0x14127cf2f: add rdx, r11
    rdx = t235;

    // 0x14127cf32: add rdx, rsi
    rdx = t236;

    // 0x14127cf35: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4395;

    // 0x14127cf3d: add rdx, rax
    rdx = v6078;

    // 0x14127cf40: mov r12, qword ptr [rbp - 0x68]
    r12 = v2800;

    // 0x14127cf4d: mov rdx, r14
    rdx = v5999;

    // 0x14127cf50: or rdx, r10
    rdx = t237;

    // 0x14127cf53: mov r14, r10
    r14 = v5744;

    // 0x14127cf56: mov r8, qword ptr [rbp - 0x10]
    r8 = v5588;

    // 0x14127cf5a: or rdx, r8
    rdx = t238;

    // 0x14127cf6b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4719;

    // 0x14127cf72: imul rsi, r10
    rsi = t239;

    // 0x14127cf76: mov rdi, rdx
    rdi = v6137;

    // 0x14127cf79: imul rdi, r10
    rdi = t240;

    // 0x14127cf8b: imul rbx, rdi
    rbx = t241;

    // 0x14127cf8f: add rbx, rsi
    rbx = t242;

    // 0x14127cf92: imul r10, r11
    r10 = t243;

    // 0x14127cf96: imul rdi, rax
    rdi = t244;

    // 0x14127cf9a: add r10, qword ptr [rbp - 0xc0]
    r10 = t245;

    // 0x14127cfa1: add r10, rdi
    r10 = t246;

    // 0x14127cfa8: add r10, rbx
    r10 = v6168;

    // 0x14127cfbd: mov r11, r13
    r11 = v6023;

    // 0x14127cfd7: mov r9, qword ptr [rbp - 0x18]
    r9 = v5126;

    // 0x14127cfdb: or r9, rdi
    r9 = v6254;

    // 0x14127cfeb: or r9, rcx
    r9 = v6086;

    // 0x14127cfee: or r9, r14
    r9 = v6133;

    // 0x14127cff5: imul rsi, r9
    rsi = t247;

    // 0x14127cff9: add rdi, rsi
    rdi = t248;

    // 0x14127d001: mov rax, qword ptr [rbp - 0xe8]
    rax = v4599;

    // 0x14127d017: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5610;

    // 0x14127d01b: imul rax, rcx
    rax = t249;

    // 0x14127d01f: add rax, qword ptr [rbp - 0x40]
    rax = t250;

    // 0x14127d02d: imul rsi, rcx
    rsi = t251;

    // 0x14127d031: add rsi, qword ptr [rbp - 0x30]
    rsi = t252;

    // 0x14127d035: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4448;

    // 0x14127d03c: imul rsi, rcx
    rsi = t253;

    // 0x14127d040: add rsi, rax
    rsi = t254;

    // 0x14127d055: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2794;

    // 0x14127d060: mov rsi, r8
    rsi = v6135;

    // 0x14127d063: imul rsi, rdi
    rsi = t255;

    // 0x14127d067: mov r8, rdi
    r8 = v6398;

    // 0x14127d074: imul rdi, rsi
    rdi = t256;

    // 0x14127d078: add rdi, rax
    rdi = t257;

    // 0x14127d093: imul r8, rsi
    r8 = t258;

    // 0x14127d097: add r8, rax
    r8 = t259;

    // 0x14127d09a: imul r8, rcx
    r8 = t260;

    // 0x14127d09e: add r8, rdi
    r8 = t261;

    // 0x14127d0b3: mov r13, qword ptr [rbp - 0x88]
    r13 = v4013;

    // 0x14127d0c8: mov rsi, r11
    rsi = v6232;

    // 0x14127d0e0: or r10, rax
    r10 = v6510;

    // 0x14127d0ff: add r8, r11
    r8 = v6527;

    // 0x14127d102: imul r8, qword ptr [rbp - 0x118]
    r8 = t262;

    // 0x14127d10a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2931;

    // 0x14127d114: sub r11, r8
    r11 = t263;

    // 0x14127d117: add r11, r13
    r11 = v6553;

    // 0x14127d11a: imul r11, rdx
    r11 = t264;

    // 0x14127d12c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4758;

    // 0x14127d133: imul rsi, rdi
    rsi = t265;

    // 0x14127d137: imul rdx, rdi
    rdx = t266;

    // 0x14127d149: imul rbx, rdx
    rbx = t267;

    // 0x14127d14d: add rbx, rsi
    rbx = t268;

    // 0x14127d150: imul rdi, rax
    rdi = t269;

    // 0x14127d154: add r9, rdi
    r9 = t270;

    // 0x14127d157: imul rdx, rcx
    rdx = t271;

    // 0x14127d165: add rax, r9
    rax = t272;

    // 0x14127d168: add rax, rdx
    rax = t273;

    // 0x14127d16b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4395;

    // 0x14127d173: add rax, rbx
    rax = v6595;

    // 0x14127d18c: mov rdx, r14
    rdx = v6545;

    // 0x14127d18f: sub rdx, r11
    rdx = t274;

    // 0x14127d192: sub rdx, r8
    rdx = t275;

    // 0x14127d195: add r8, rax
    r8 = t276;

    // 0x14127d198: add r8, r11
    r8 = t277;

    // 0x14127d19f: add r8, rdx
    r8 = v6694;

    // 0x14127d1b7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5588;

    // 0x14127d1bb: imul r8, rdi
    r8 = t278;

    // 0x14127d1d0: imul r14, rdi
    r14 = t279;

    // 0x14127d1d4: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3029;

    // 0x14127d1db: imul rdi, rbx
    rdi = t280;

    // 0x14127d1ed: imul rsi, rbx
    rsi = t281;

    // 0x14127d1fb: mov r10, rdi
    r10 = v6751;

    // 0x14127d1fe: imul rdi, r9
    rdi = t282;

    // 0x14127d202: add rsi, rdi
    rsi = t283;

    // 0x14127d205: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4629;

    // 0x14127d20c: add rcx, rsi
    rcx = t284;

    // 0x14127d20f: mov r11, qword ptr [rbp - 0x108]
    r11 = v4771;

    // 0x14127d216: add rsi, r11
    rsi = t285;

    // 0x14127d219: sub r11, rdx
    r11 = v6789;

    // 0x14127d21c: imul r11, qword ptr [rbp - 0x18]
    r11 = t286;

    // 0x14127d221: add r11, rdx
    r11 = v6807;

    // 0x14127d22c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4614;

    // 0x14127d23c: imul rdx, rbx
    rdx = t287;

    // 0x14127d240: imul r10, rax
    r10 = t288;

    // 0x14127d244: add r10, rdx
    r10 = t289;

    // 0x14127d247: imul rbx, rax
    rbx = t290;

    // 0x14127d24b: mov rax, rcx
    rax = v6781;

    // 0x14127d24e: mov r11, qword ptr [rbp - 0x78]
    r11 = v4426;

    // 0x14127d252: imul rax, r11
    rax = v6865;

    // 0x14127d256: sub rdi, rax
    rdi = t291;

    // 0x14127d259: add rdi, rbx
    rdi = t292;

    // 0x14127d25c: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4120;

    // 0x14127d260: imul rdi, rbx
    rdi = t293;

    // 0x14127d264: sub rsi, rax
    rsi = t294;

    // 0x14127d267: sub rsi, rdi
    rsi = t295;

    // 0x14127d26f: add rax, r10
    rax = t296;

    // 0x14127d272: add rax, rdi
    rax = t297;

    // 0x14127d275: add rax, rsi
    rax = v6923;

    // 0x14127d28a: sub rax, qword ptr [rbp - 0x70]
    rax = t298;

    // 0x14127d28e: imul rax, qword ptr [rbp - 0x48]
    rax = v6952;

    // 0x14127d293: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5509;

    // 0x14127d297: sub rcx, rax
    rcx = t299;

    // 0x14127d2a4: add rdx, rcx
    rdx = t300;

    // 0x14127d2a7: imul rdx, qword ptr [rbp - 0x20]
    rdx = t301;

    // 0x14127d2ac: sub r15, rax
    r15 = t302;

    // 0x14127d2af: sub r15, rdx
    r15 = t303;

    // 0x14127d2bc: add rsi, r15
    rsi = t304;

    // 0x14127d2bf: add rax, qword ptr [rbp - 0xa0]
    rax = t305;

    // 0x14127d2c6: add rax, rdx
    rax = t306;

    // 0x14127d2d3: add rdx, rax
    rdx = t307;

    // 0x14127d2d6: mov r9, qword ptr [rbp - 0x90]
    r9 = v4362;

    // 0x14127d2e1: add rdx, rsi
    rdx = v7032;

    // 0x14127d2f6: mov rcx, r14
    rcx = v6745;

    // 0x14127d2f9: add rax, r14
    rax = t308;

    // 0x14127d2fc: imul rax, r11
    rax = v7069;

    // 0x14127d300: sub rcx, rax
    rcx = t309;

    // 0x14127d30d: add rdx, rcx
    rdx = t310;

    // 0x14127d310: imul rdx, rbx
    rdx = t311;

    // 0x14127d314: sub rcx, rdx
    rcx = t312;

    // 0x14127d321: add rsi, rcx
    rsi = t313;

    // 0x14127d32c: sub rcx, rsi
    rcx = v7103;

    // 0x14127d339: add rdi, rcx
    rdi = t314;

    // 0x14127d340: add r8, qword ptr [rbp - 0x100]
    r8 = t315;

    // 0x14127d347: add r8, rax
    r8 = t316;

    // 0x14127d34a: add r8, rdx
    r8 = t317;

    // 0x14127d34d: add r8, rsi
    r8 = v7163;

    // 0x14127d350: add r8, rdi
    r8 = v7171;

    // 0x14127d35d: add rax, r8
    rax = t318;

    // 0x14127d360: add rax, qword ptr [rbp - 0x50]
    rax = t319;

    // 0x14127d36b: pop rbp
    rbp = v2057;

    // 0x1403b2210: mov rsp, r12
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

    // 0x14000b682: mov rax, rcx
    rax = v7231;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v7287;

    // 0x14000b692: imul r9, r8
    r9 = t320;

    // 0x14000b696: mov r10, r9
    r10 = v7347;

    // 0x14000b699: shr r10, 0x20
    r10 = t321;

    // 0x14000b69d: mov rcx, r9
    rcx = v7347;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t322;

    // 0x14000b6a4: shr r10, cl
    r10 = t323;

    // 0x14000b6a7: xor r10, r9
    r10 = t324;

    // 0x14000b6aa: imul r10, r8
    r10 = t325;

    // 0x14000b6ae: xor r10, rdx
    r10 = t326;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t327;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t328;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t329;

    // 0x14000b6d8: xor rcx, rax
    rcx = t330;

    // 0x14000b6e5: imul rax, r10
    rax = t331;

    // 0x14000b6f0: sub rdx, rax
    rdx = t332;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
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
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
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
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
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
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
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
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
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
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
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

    // 0x140394436: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018510f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140185120: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14127c456: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14127c48b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcdc623135e147b58;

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
    *(uint8_t*)0x7fff001fed87 = 0x56;
    *(uint8_t*)0x7fff001fed86 = 0x5b;
    *(uint8_t*)0x7fff001fed85 = 0x26;
    *(uint8_t*)0x7fff001fed84 = 0x4f;
    *(uint8_t*)0x7fff001fed83 = 0xc0;
    *(uint8_t*)0x7fff001fed82 = 0xe6;
    *(uint8_t*)0x7fff001fed81 = 0x21;
    *(uint64_t*)0x7fff001fed80 = v2931;

    // 0x14127c507: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8d4addc04928389f;

    // 0x14127c51b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x33c94f690f8fcb4;

    // 0x14127c5d9: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t417;
    *(uint8_t*)0x7fff001fed16 = t418;
    *(uint8_t*)0x7fff001fed15 = t419;
    *(uint8_t*)0x7fff001fed14 = t420;
    *(uint8_t*)0x7fff001fed13 = t421;
    *(uint8_t*)0x7fff001fed12 = t422;
    *(uint8_t*)0x7fff001fed11 = t423;
    *(uint64_t*)0x7fff001fed10 = v3029;

    // 0x14127c652: cmp r14, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x14127c65d: and ecx, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x14127c663: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t426;
    *(uint8_t*)0x7fff001fed1e = t427;
    *(uint8_t*)0x7fff001fed1d = t428;
    *(uint8_t*)0x7fff001fed1c = t429;
    *(uint8_t*)0x7fff001fed1b = t430;
    *(uint8_t*)0x7fff001fed1a = t431;
    *(uint8_t*)0x7fff001fed19 = t432;
    *(uint64_t*)0x7fff001fed18 = v3340;

    // 0x14127c6fe: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
    *(uint64_t*)0x7fff001fee20 = v3513;

    // 0x14127c70c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t440;
    *(uint8_t*)0x7fff001fedf6 = t441;
    *(uint8_t*)0x7fff001fedf5 = t442;
    *(uint8_t*)0x7fff001fedf4 = t443;
    *(uint8_t*)0x7fff001fedf3 = t444;
    *(uint8_t*)0x7fff001fedf2 = t445;
    *(uint8_t*)0x7fff001fedf1 = t446;
    *(uint64_t*)0x7fff001fedf0 = v3460;

    // 0x14127c71d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t447;
    *(uint8_t*)0x7fff001fee0e = t448;
    *(uint8_t*)0x7fff001fee0d = t449;
    *(uint8_t*)0x7fff001fee0c = t450;
    *(uint8_t*)0x7fff001fee0b = t451;
    *(uint8_t*)0x7fff001fee0a = t452;
    *(uint8_t*)0x7fff001fee09 = t453;
    *(uint64_t*)0x7fff001fee08 = v3562;

    // 0x14127c75d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t454;
    *(uint8_t*)0x7fff001fee16 = t455;
    *(uint8_t*)0x7fff001fee15 = t456;
    *(uint8_t*)0x7fff001fee14 = t457;
    *(uint8_t*)0x7fff001fee13 = t458;
    *(uint8_t*)0x7fff001fee12 = t459;
    *(uint8_t*)0x7fff001fee11 = t460;
    *(uint64_t*)0x7fff001fee10 = v3640;

    // 0x14127c7f8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t461;
    *(uint8_t*)0x7fff001fede6 = t462;
    *(uint8_t*)0x7fff001fede5 = t463;
    *(uint8_t*)0x7fff001fede4 = t464;
    *(uint8_t*)0x7fff001fede3 = t465;
    *(uint8_t*)0x7fff001fede2 = t466;
    *(uint8_t*)0x7fff001fede1 = t467;
    *(uint64_t*)0x7fff001fede0 = v3756;

    // 0x14127c84c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t468;
    *(uint8_t*)0x7fff001fedc6 = t469;
    *(uint8_t*)0x7fff001fedc5 = t470;
    *(uint8_t*)0x7fff001fedc4 = t471;
    *(uint8_t*)0x7fff001fedc3 = t472;
    *(uint8_t*)0x7fff001fedc2 = t473;
    *(uint8_t*)0x7fff001fedc1 = t474;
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
    *(uint8_t*)0x7fff001fed97 = t475;
    *(uint8_t*)0x7fff001fed96 = t476;
    *(uint8_t*)0x7fff001fed95 = t477;
    *(uint8_t*)0x7fff001fed94 = t478;
    *(uint8_t*)0x7fff001fed93 = t479;
    *(uint8_t*)0x7fff001fed92 = t480;
    *(uint8_t*)0x7fff001fed91 = t481;
    *(uint64_t*)0x7fff001fed90 = v3956;

    // 0x14127c861: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2981;

    // 0x14127c8d8: and r8d, r13d
    *(bytes<0>*)<sym> = t482;

    // 0x14127c8de: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t483;
    *(uint8_t*)0x7fff001fedb6 = t484;
    *(uint8_t*)0x7fff001fedb5 = t485;
    *(uint8_t*)0x7fff001fedb4 = t486;
    *(uint8_t*)0x7fff001fedb3 = t487;
    *(uint8_t*)0x7fff001fedb2 = t488;
    *(uint8_t*)0x7fff001fedb1 = t489;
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
    *(uint8_t*)0x7fff001fee2f = 0x92;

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
    *(uint8_t*)0x7fff001fed47 = t490;
    *(uint8_t*)0x7fff001fed46 = t491;
    *(uint8_t*)0x7fff001fed45 = t492;
    *(uint8_t*)0x7fff001fed44 = t493;
    *(uint8_t*)0x7fff001fed43 = t494;
    *(uint8_t*)0x7fff001fed42 = t495;
    *(uint8_t*)0x7fff001fed41 = t496;
    *(uint64_t*)0x7fff001fed40 = v4448;

    // 0x14127c9f8: movzx eax, cl
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x14127ca77: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t499;
    *(uint8_t*)0x7fff001fed4e = t500;
    *(uint8_t*)0x7fff001fed4d = t501;
    *(uint8_t*)0x7fff001fed4c = t502;
    *(uint8_t*)0x7fff001fed4b = t503;
    *(uint8_t*)0x7fff001fed4a = t504;
    *(uint8_t*)0x7fff001fed49 = t505;
    *(uint64_t*)0x7fff001fed48 = v4599;

    // 0x14127ca86: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t506;
    *(uint8_t*)0x7fff001fedde = t507;
    *(uint8_t*)0x7fff001feddd = t508;
    *(uint8_t*)0x7fff001feddc = t509;
    *(uint8_t*)0x7fff001feddb = t510;
    *(uint8_t*)0x7fff001fedda = t511;
    *(uint8_t*)0x7fff001fedd9 = t512;
    *(uint64_t*)0x7fff001fedd8 = v4614;

    // 0x14127ca91: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t513;
    *(uint8_t*)0x7fff001fed26 = t514;
    *(uint8_t*)0x7fff001fed25 = t515;
    *(uint8_t*)0x7fff001fed24 = t516;
    *(uint8_t*)0x7fff001fed23 = t517;
    *(uint8_t*)0x7fff001fed22 = t518;
    *(uint8_t*)0x7fff001fed21 = t519;
    *(uint64_t*)0x7fff001fed20 = v4629;

    // 0x14127ca9f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t520;

    // 0x14127caa2: adc ecx, 0
    *(bytes<0>*)<sym> = t521;

    // 0x14127cab9: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x8d4addc0492838a0;

    // 0x14127cac4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t522;
    *(uint8_t*)0x7fff001fed66 = t523;
    *(uint8_t*)0x7fff001fed65 = t524;
    *(uint8_t*)0x7fff001fed64 = t525;
    *(uint8_t*)0x7fff001fed63 = t526;
    *(uint8_t*)0x7fff001fed62 = t527;
    *(uint8_t*)0x7fff001fed61 = t528;
    *(uint64_t*)0x7fff001fed60 = v4706;

    // 0x14127cacf: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t529;
    *(uint8_t*)0x7fff001fed5e = t530;
    *(uint8_t*)0x7fff001fed5d = t531;
    *(uint8_t*)0x7fff001fed5c = t532;
    *(uint8_t*)0x7fff001fed5b = t533;
    *(uint8_t*)0x7fff001fed5a = t534;
    *(uint8_t*)0x7fff001fed59 = t535;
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
    *(uint8_t*)0x7fff001fed3f = t536;
    *(uint8_t*)0x7fff001fed3e = t537;
    *(uint8_t*)0x7fff001fed3d = t538;
    *(uint8_t*)0x7fff001fed3c = t539;
    *(uint8_t*)0x7fff001fed3b = t540;
    *(uint8_t*)0x7fff001fed3a = t541;
    *(uint8_t*)0x7fff001fed39 = t542;
    *(uint64_t*)0x7fff001fed38 = v4758;

    // 0x14127cb04: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t543;
    *(uint8_t*)0x7fff001fed2e = t544;
    *(uint8_t*)0x7fff001fed2d = t545;
    *(uint8_t*)0x7fff001fed2c = t546;
    *(uint8_t*)0x7fff001fed2b = t547;
    *(uint8_t*)0x7fff001fed2a = t548;
    *(uint8_t*)0x7fff001fed29 = t549;
    *(uint64_t*)0x7fff001fed28 = v4771;

    // 0x14127cb1d: mov qword ptr [rdx + r8], rax
    *(uint8_t*)0x7fff001fed0f = 0x56;
    *(uint8_t*)0x7fff001fed0e = 0x5b;
    *(uint8_t*)0x7fff001fed0d = 0x26;
    *(uint8_t*)0x7fff001fed0c = 0x4f;
    *(uint64_t*)0x7fff001fed08 = v4784;

    // 0x14127cb89: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001fed0b = 0xd8;
    *(uint8_t*)0x7fff001fed0a = 0xb4;
    *(uint8_t*)0x7fff001fed09 = 0x80;
    *(uint32_t*)0x7fff001fed08 = 0xd8b48077;

    // 0x14127cb9b: mov esi, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x14127cb9e: and esi, edx
    *(bytes<0>*)<sym> = t551;

    // 0x14127cba0: lea r9d, [r11 + 0x88]
    *(bytes<0>*)<sym> = t552;

    // 0x14127cba7: and r9d, edx
    *(bytes<0>*)<sym> = t553;

    // 0x14127cbb1: mov eax, r14d
    *(bytes<0>*)<sym> = t554;

    // 0x14127cbb4: and eax, edx
    *(bytes<0>*)<sym> = t555;

    // 0x14127cbb6: cmp r9d, esi
    *(bytes<0>*)<sym> = t556;

    // 0x14127cbb9: adc r14d, 0
    *(bytes<0>*)<sym> = t557;

    // 0x14127cbbd: and edx, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x14127cbce: cmp edx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x14127cbe1: movzx eax, r14b
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x14127cc09: cmp r12, rax
    *(bytes<0>*)<sym> = 0x33c94f690f8fcb3;

    // 0x14127cc0f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5126;

    // 0x14127cc54: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x25;
    *(uint8_t*)0x7fff001fed76 = 0xb7;
    *(uint8_t*)0x7fff001fed75 = 0xb6;
    *(uint8_t*)0x7fff001fed74 = 0x8f;
    *(uint8_t*)0x7fff001fed73 = 0xc3;
    *(uint8_t*)0x7fff001fed72 = 0x46;
    *(uint8_t*)0x7fff001fed71 = 0x31;
    *(uint64_t*)0x7fff001fed70 = v5189;

    // 0x14127cc89: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0xa9;
    *(uint8_t*)0x7fff001fed7e = 0x9;
    *(uint8_t*)0x7fff001fed7d = 0xd9;
    *(uint8_t*)0x7fff001fed7c = 0xac;
    *(uint8_t*)0x7fff001fed7b = 0x7e;
    *(uint8_t*)0x7fff001fed7a = 0xba;
    *(uint8_t*)0x7fff001fed79 = 0x5;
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
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v5357;

    // 0x14127cd37: and ecx, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x14127cd48: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t563;
    *(uint8_t*)0x7fff001fee0e = t564;
    *(uint8_t*)0x7fff001fee0d = t565;
    *(uint8_t*)0x7fff001fee0c = t566;
    *(uint8_t*)0x7fff001fee0b = t567;
    *(uint8_t*)0x7fff001fee0a = t568;
    *(uint8_t*)0x7fff001fee09 = t569;
    *(uint64_t*)0x7fff001fee08 = v5509;

    // 0x14127cd63: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t570;
    *(uint8_t*)0x7fff001fee16 = t571;
    *(uint8_t*)0x7fff001fee15 = t572;
    *(uint8_t*)0x7fff001fee14 = t573;
    *(uint8_t*)0x7fff001fee13 = t574;
    *(uint8_t*)0x7fff001fee12 = t575;
    *(uint8_t*)0x7fff001fee11 = t576;
    *(uint64_t*)0x7fff001fee10 = v5484;

    // 0x14127cd78: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t577;
    *(uint8_t*)0x7fff001fedf6 = t578;
    *(uint8_t*)0x7fff001fedf5 = t579;
    *(uint8_t*)0x7fff001fedf4 = t580;
    *(uint8_t*)0x7fff001fedf3 = t581;
    *(uint8_t*)0x7fff001fedf2 = t582;
    *(uint8_t*)0x7fff001fedf1 = t583;
    *(uint64_t*)0x7fff001fedf0 = v5573;

    // 0x14127cd85: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t584;
    *(uint8_t*)0x7fff001fee26 = t585;
    *(uint8_t*)0x7fff001fee25 = t586;
    *(uint8_t*)0x7fff001fee24 = t587;
    *(uint8_t*)0x7fff001fee23 = t588;
    *(uint8_t*)0x7fff001fee22 = t589;
    *(uint8_t*)0x7fff001fee21 = t590;
    *(uint64_t*)0x7fff001fee20 = v5588;

    // 0x14127cd8d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t591;
    *(uint8_t*)0x7fff001fedfe = t592;
    *(uint8_t*)0x7fff001fedfd = t593;
    *(uint8_t*)0x7fff001fedfc = t594;
    *(uint8_t*)0x7fff001fedfb = t595;
    *(uint8_t*)0x7fff001fedfa = t596;
    *(uint8_t*)0x7fff001fedf9 = t597;
    *(uint64_t*)0x7fff001fedf8 = v5610;

    // 0x14127cd9f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t598;
    *(uint8_t*)0x7fff001fee06 = t599;
    *(uint8_t*)0x7fff001fee05 = t600;
    *(uint8_t*)0x7fff001fee04 = t601;
    *(uint8_t*)0x7fff001fee03 = t602;
    *(uint8_t*)0x7fff001fee02 = t603;
    *(uint8_t*)0x7fff001fee01 = t604;
    *(uint64_t*)0x7fff001fee00 = v5627;

    // 0x14127ce9e: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t605;
    *(uint8_t*)0x7fff001fede6 = t606;
    *(uint8_t*)0x7fff001fede5 = t607;
    *(uint8_t*)0x7fff001fede4 = t608;
    *(uint8_t*)0x7fff001fede3 = t609;
    *(uint8_t*)0x7fff001fede2 = t610;
    *(uint8_t*)0x7fff001fede1 = t611;
    *(uint64_t*)0x7fff001fede0 = v5922;

    // 0x14127cf44: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t605;
    *(uint8_t*)0x7fff001fee46 = t606;
    *(uint8_t*)0x7fff001fee45 = t607;
    *(uint8_t*)0x7fff001fee44 = t608;
    *(uint8_t*)0x7fff001fee43 = t609;
    *(uint8_t*)0x7fff001fee42 = t610;
    *(uint8_t*)0x7fff001fee41 = t611;
    *(uint64_t*)0x7fff001fee40 = v5922;

    // 0x14127cf48: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v6092;

    // 0x14127cfab: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t619;
    *(uint8_t*)0x7fff001fee76 = t620;
    *(uint8_t*)0x7fff001fee75 = t621;
    *(uint8_t*)0x7fff001fee74 = t622;
    *(uint8_t*)0x7fff001fee73 = t623;
    *(uint8_t*)0x7fff001fee72 = t624;
    *(uint8_t*)0x7fff001fee71 = t625;
    *(uint64_t*)0x7fff001fee70 = v6204;

    // 0x14127cff1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t626;
    *(uint8_t*)0x7fff001fee1e = t627;
    *(uint8_t*)0x7fff001fee1d = t628;
    *(uint8_t*)0x7fff001fee1c = t629;
    *(uint8_t*)0x7fff001fee1b = t487;
    *(uint8_t*)0x7fff001fee1a = t488;
    *(uint8_t*)0x7fff001fee19 = t489;
    *(uint64_t*)0x7fff001fee18 = v6287;

    // 0x14127cffc: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t630;
    *(uint8_t*)0x7fff001fee8e = t631;
    *(uint8_t*)0x7fff001fee8d = t632;
    *(uint8_t*)0x7fff001fee8c = t633;
    *(uint8_t*)0x7fff001fee8b = t634;
    *(uint8_t*)0x7fff001fee8a = t635;
    *(uint8_t*)0x7fff001fee89 = t636;
    *(uint64_t*)0x7fff001fee88 = v6309;

    // 0x14127d008: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t637;
    *(uint8_t*)0x7fff001fee96 = t638;
    *(uint8_t*)0x7fff001fee95 = t639;
    *(uint8_t*)0x7fff001fee94 = t640;
    *(uint8_t*)0x7fff001fee93 = t641;
    *(uint8_t*)0x7fff001fee92 = t642;
    *(uint8_t*)0x7fff001fee91 = t643;
    *(uint64_t*)0x7fff001fee90 = v6328;

    // 0x14127d043: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t644;
    *(uint8_t*)0x7fff001feece = t645;
    *(uint8_t*)0x7fff001feecd = t646;
    *(uint8_t*)0x7fff001feecc = t647;
    *(uint8_t*)0x7fff001feecb = t648;
    *(uint8_t*)0x7fff001feeca = t649;
    *(uint8_t*)0x7fff001feec9 = t650;
    *(uint64_t*)0x7fff001feec8 = v6377;

    // 0x14127d0a1: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t651;
    *(uint8_t*)0x7fff001feeee = t652;
    *(uint8_t*)0x7fff001feeed = t653;
    *(uint8_t*)0x7fff001feeec = t654;
    *(uint8_t*)0x7fff001feeeb = t655;
    *(uint8_t*)0x7fff001feeea = t656;
    *(uint8_t*)0x7fff001feee9 = t657;
    *(uint64_t*)0x7fff001feee8 = v6450;

    // 0x14127d176: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t658;
    *(uint8_t*)0x7fff001fef2e = t659;
    *(uint8_t*)0x7fff001fef2d = t660;
    *(uint8_t*)0x7fff001fef2c = t661;
    *(uint8_t*)0x7fff001fef2b = t662;
    *(uint8_t*)0x7fff001fef2a = t663;
    *(uint8_t*)0x7fff001fef29 = t664;
    *(uint64_t*)0x7fff001fef28 = v6643;

    // 0x14127d1a2: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t665;
    *(uint8_t*)0x7fff001fef36 = t666;
    *(uint8_t*)0x7fff001fef35 = t667;
    *(uint8_t*)0x7fff001fef34 = t668;
    *(uint8_t*)0x7fff001fef33 = t669;
    *(uint8_t*)0x7fff001fef32 = t670;
    *(uint8_t*)0x7fff001fef31 = t671;
    *(uint64_t*)0x7fff001fef30 = v6706;

    // 0x14127d224: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t672;
    *(uint8_t*)0x7fff001fef46 = t673;
    *(uint8_t*)0x7fff001fef45 = t674;
    *(uint8_t*)0x7fff001fef44 = t675;
    *(uint8_t*)0x7fff001fef43 = t676;
    *(uint8_t*)0x7fff001fef42 = t677;
    *(uint8_t*)0x7fff001fef41 = t678;
    *(uint64_t*)0x7fff001fef40 = v6811;

    // 0x14127d230: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t679;
    *(uint8_t*)0x7fff001fef96 = t680;
    *(uint8_t*)0x7fff001fef95 = t681;
    *(uint8_t*)0x7fff001fef94 = t682;
    *(uint8_t*)0x7fff001fef93 = t683;
    *(uint8_t*)0x7fff001fef92 = t684;
    *(uint8_t*)0x7fff001fef91 = t685;
    *(uint64_t*)0x7fff001fef90 = v6830;

    // 0x14127d278: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v6931;

    // 0x14127d2e4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t693;
    *(uint8_t*)0x7fff001fefde = t694;
    *(uint8_t*)0x7fff001fefdd = t695;
    *(uint8_t*)0x7fff001fefdc = t696;
    *(uint8_t*)0x7fff001fefdb = t697;
    *(uint8_t*)0x7fff001fefda = t698;
    *(uint8_t*)0x7fff001fefd9 = t699;
    *(uint64_t*)0x7fff001fefd8 = v7046;

    // 0x1403b2213: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x1403b2218;

    // 0x1403b2220: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x1403b2224;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t700;
    *(uint8_t*)0x7fff001feff6 = t701;
    *(uint8_t*)0x7fff001feff5 = t702;
    *(uint8_t*)0x7fff001feff4 = t703;
    *(uint8_t*)0x7fff001feff3 = t704;
    *(uint8_t*)0x7fff001feff2 = t705;
    *(uint8_t*)0x7fff001feff1 = t706;
    *(uint64_t*)0x7fff001feff0 = v7251;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t707;
    *(uint8_t*)0x7fff001fefee = t708;
    *(uint8_t*)0x7fff001fefed = t709;
    *(uint8_t*)0x7fff001fefec = t710;
    *(uint8_t*)0x7fff001fefeb = t711;
    *(uint8_t*)0x7fff001fefea = t712;
    *(uint8_t*)0x7fff001fefe9 = t713;
    *(uint64_t*)0x7fff001fefe8 = v7281;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xfc239de215bd4c98: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t714;
    *(uint8_t*)0xc6323281438ca9d0 = t714;

    // 0xfc239de215bd4c9a: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t715;
    *(uint8_t*)0xc6323281438ca9d0 = t715;

    // 0xfc239de215bd4c9c: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t716;
    *(uint8_t*)0xc6323281438ca9d0 = t716;

    // 0xfc239de215bd4c9e: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t717;
    *(uint8_t*)0xc6323281438ca9d0 = t717;

    // 0xfc239de215bd4ca0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t718;
    *(uint8_t*)0xc6323281438ca9d0 = t718;

    // 0xfc239de215bd4ca2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t719;
    *(uint8_t*)0xc6323281438ca9d0 = t719;

    // 0xfc239de215bd4ca4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t720;
    *(uint8_t*)0xc6323281438ca9d0 = t720;

    // 0xfc239de215bd4ca6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t721;
    *(uint8_t*)0xc6323281438ca9d0 = t721;

    // 0xfc239de215bd4ca8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t722;
    *(uint8_t*)0xc6323281438ca9d0 = t722;

    // 0xfc239de215bd4caa: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t723;
    *(uint8_t*)0xc6323281438ca9d0 = t723;

    // 0xfc239de215bd4cac: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t724;
    *(uint8_t*)0xc6323281438ca9d0 = t724;

    // 0xfc239de215bd4cae: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t725;
    *(uint8_t*)0xc6323281438ca9d0 = t725;

    // 0xfc239de215bd4cb0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t726;
    *(uint8_t*)0xc6323281438ca9d0 = t726;

    // 0xfc239de215bd4cb2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t727;
    *(uint8_t*)0xc6323281438ca9d0 = t727;

    // 0xfc239de215bd4cb4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t728;
    *(uint8_t*)0xc6323281438ca9d0 = t728;

    // 0xfc239de215bd4cb6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t729;
    *(uint8_t*)0xc6323281438ca9d0 = t729;

    // 0xfc239de215bd4cb8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t730;
    *(uint8_t*)0xc6323281438ca9d0 = t730;

    // 0xfc239de215bd4cba: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t731;
    *(uint8_t*)0xc6323281438ca9d0 = t731;

    // 0xfc239de215bd4cbc: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t732;
    *(uint8_t*)0xc6323281438ca9d0 = t732;

    // 0xfc239de215bd4cbe: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t733;
    *(uint8_t*)0xc6323281438ca9d0 = t733;

    // 0xfc239de215bd4cc0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t734;
    *(uint8_t*)0xc6323281438ca9d0 = t734;

    // 0xfc239de215bd4cc2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t735;
    *(uint8_t*)0xc6323281438ca9d0 = t735;

    // 0xfc239de215bd4cc4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t736;
    *(uint8_t*)0xc6323281438ca9d0 = t736;

    // 0xfc239de215bd4cc6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t737;
    *(uint8_t*)0xc6323281438ca9d0 = t737;

    // 0xfc239de215bd4cc8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t738;
    *(uint8_t*)0xc6323281438ca9d0 = t738;

    // 0xfc239de215bd4cca: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t739;
    *(uint8_t*)0xc6323281438ca9d0 = t739;

    // 0xfc239de215bd4ccc: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t740;
    *(uint8_t*)0xc6323281438ca9d0 = t740;

    // 0xfc239de215bd4cce: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t741;
    *(uint8_t*)0xc6323281438ca9d0 = t741;

    // 0xfc239de215bd4cd0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t742;
    *(uint8_t*)0xc6323281438ca9d0 = t742;

    // 0xfc239de215bd4cd2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t743;
    *(uint8_t*)0xc6323281438ca9d0 = t743;

    // 0xfc239de215bd4cd4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t744;
    *(uint8_t*)0xc6323281438ca9d0 = t744;

    // 0xfc239de215bd4cd6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t745;
    *(uint8_t*)0xc6323281438ca9d0 = t745;

    // 0xfc239de215bd4cd8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t746;
    *(uint8_t*)0xc6323281438ca9d0 = t746;

    // 0xfc239de215bd4cda: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t747;
    *(uint8_t*)0xc6323281438ca9d0 = t747;

    // 0xfc239de215bd4cdc: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t748;
    *(uint8_t*)0xc6323281438ca9d0 = t748;

    // 0xfc239de215bd4cde: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t749;
    *(uint8_t*)0xc6323281438ca9d0 = t749;

    // 0xfc239de215bd4ce0: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t750;
    *(uint8_t*)0xc6323281438ca9d0 = t750;

    // 0xfc239de215bd4ce2: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t751;
    *(uint8_t*)0xc6323281438ca9d0 = t751;

    // 0xfc239de215bd4ce4: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t752;
    *(uint8_t*)0xc6323281438ca9d0 = t752;

    // 0xfc239de215bd4ce6: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t753;
    *(uint8_t*)0xc6323281438ca9d0 = t753;

    // 0xfc239de215bd4ce8: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t754;
    *(uint8_t*)0xc6323281438ca9d0 = t754;

    // 0xfc239de215bd4cea: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t755;
    *(uint8_t*)0xc6323281438ca9d0 = t755;

    // 0xfc239de215bd4cec: add byte ptr [rax], al
    *(uint8_t*)0xc6323281438ca9d0 = t756;
    *(uint8_t*)0xc6323281438ca9d0 = t756;
```
