# Devirtualized pseudocode — chain bdll_1803d8041

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d8041` |
| seed | `0xfb9dd8f97d427bb2` |
| insns_emulated | `3386` |
| expected_insns | `652` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b2c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 692 |
| raw mem_writes | 6174 |
| stmts after lifting | 1728 |
| constant-only writes before fold | 923 |
| constant-only writes after fold  | 923 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 454 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b2e
```

## CSE common sub-expressions

```
    t1 = (v2807 ^ v2805)
    t2 = (v2809 * v2805)
    t3 = (v2820 >> 0x3c)
    t4 = (v2829 >> 0x20)
    t5 = (v2831 >> (zext<64>(extract<7:0>(v2822)) & 0x3f))
    t6 = (v2847 ^ v2845)
    t7 = (v2849 * v2845)
    t8 = (v2860 >> 0x3c)
    t9 = (v2869 >> 0x20)
   t10 = (v2871 >> (zext<64>(extract<7:0>(v2862)) & 0x3f))
   t11 = (v2838 ^ v2816)
   t12 = (v2885 * v2805)
   t13 = (v2878 ^ v2856)
   t14 = (v2896 * v2845)
   t15 = (v2903 ^ v2892)
   t16 = (v2914 + v2907)
   t17 = (v2926 ^ v2924)
   t18 = (v2928 * v2924)
   t19 = (v2939 >> 0x3c)
   t20 = (v2948 >> 0x20)
   t21 = (v2950 >> (zext<64>(extract<7:0>(v2941)) & 0x3f))
   t22 = (v2957 ^ v2935)
   t23 = (v2964 * v2924)
   t24 = (v2971 ^ v2892)
   t25 = (v2982 ^ v2975)
   t26 = (v2993 ^ v2991)
   t27 = (v2995 * v2991)
   t28 = (v3006 >> 0x3c)
   t29 = (v3015 >> 0x20)
   t30 = (v3017 >> (zext<64>(extract<7:0>(v3008)) & 0x3f))
   t31 = (v3024 ^ v3002)
   t32 = (v3031 * v2991)
   t33 = (v3038 ^ v2892)
   t34 = (v3049 ^ v3042)
   t35 = (v3051 | v2984)
   t36 = concat(0x0, ((v3070 == 1) ? 0x1 : 0x0))
   t37 = (v3076 ^ v3074)
   t38 = (v3078 * v3074)
   t39 = (v3089 >> 0x3c)
   t40 = (v3098 >> 0x20)
   t41 = (v3100 >> (zext<64>(extract<7:0>(v3091)) & 0x3f))
   t42 = (v3107 ^ v3085)
   t43 = (v3118 * v3074)
   t44 = (v3125 ^ v2892)
   t45 = concat(0x0, ((v3151 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3155)
   t47 = (v3156 * v2916)
   t48 = (v3422 - v3163)
   t49 = (v3432 + v3163)
   t50 = (v3643 - v3635)
   t51 = (v3653 + v3645)
   t52 = (v3695 ^ v3693)
   t53 = (v3697 * v3693)
   t54 = (v3708 >> 0x3c)
   t55 = (v3717 >> 0x20)
   t56 = (v3719 >> (zext<64>(extract<7:0>(v3710)) & 0x3f))
   t57 = (v3726 ^ v3704)
   t58 = (v3741 * v3693)
   t59 = (v3754 ^ v3752)
   t60 = (v3756 * v3752)
   t61 = (v3767 >> 0x3c)
   t62 = (v3776 >> 0x20)
   t63 = (v3778 >> (zext<64>(extract<7:0>(v3769)) & 0x3f))
   t64 = (v3785 ^ v3763)
   t65 = (v3792 * v3752)
   t66 = (v3799 ^ v3748)
   t67 = (v3812 ^ v3810)
   t68 = (v3814 * v3810)
   t69 = (v3825 >> 0x3c)
   t70 = (v3834 >> 0x20)
   t71 = (v3836 >> (zext<64>(extract<7:0>(v3827)) & 0x3f))
   t72 = (v3850 ^ v3803)
   t73 = (v3843 ^ v3821)
   t74 = (v3872 * v3810)
   t75 = (v3879 ^ v3748)
   t76 = (v3890 ^ v3883)
   t77 = (v3919 - v3733)
   t78 = (v3946 | v3892)
   t79 = concat(extract<63:8>(v3892), ((v3953 == 1) ? 0x1 : 0x0))
   t80 = (v3959 ^ v3957)
   t81 = (v3961 * v3957)
   t82 = (v3972 >> 0x3c)
   t83 = (v3981 >> 0x20)
   t84 = (v3983 >> (zext<64>(extract<7:0>(v3974)) & 0x3f))
   t85 = (v3990 ^ v3968)
   t86 = (v3997 * v3957)
   t87 = concat(extract<63:8>(v3892), 0x0)
   t88 = (v4004 ^ v3748)
   t89 = (v4022 ^ v4015)
   t90 = concat(0x0, ((v4029 == 1) ? 0x1 : 0x0))
   t91 = (v2803 ^ v4066)
   t92 = (v4068 * v4066)
   t93 = (v4079 >> 0x3c)
   t94 = (v4088 >> 0x20)
   t95 = (v4090 >> (zext<64>(extract<7:0>(v4081)) & 0x3f))
   t96 = (v4097 ^ v4075)
   t97 = (v4104 * v4066)
   t98 = (v4111 ^ v3748)
   t99 = (v4133 - v3733)
  t100 = (v4151 + v4143)
  t101 = (v4395 - v4387)
  t102 = (v4592 - v3733)
  t103 = (v4626 + v4618)
  t104 = (v4387 + v4636)
  t105 = (v4665 + v4657)
  t106 = zext<?>(v4813)
  t107 = (v4821 - v4814)
  t108 = (v4923 ^ v4854)
  t109 = (v4854 - v4925)
  t110 = (v4952 * v4856)
  t111 = (v4856 - v4925)
  t112 = (v4987 - v4979)
  t113 = (v4954 - v4979)
  t114 = (v5076 * v5078)
  t115 = (v5078 - v5069)
  t116 = (v5084 + v5092)
  t117 = (v5080 - v5106)
  t118 = (v5166 + v5092)
  t119 = (v5222 - v5224)
  t120 = (v5264 + v5224)
  t121 = (v5293 >> 0x9)
  t122 = (v4884 - v5295)
  t123 = (v4811 - v5295)
  t124 = (v5398 | v3852)
  t125 = (v5400 | v3892)
  t126 = concat(extract<63:8>(v5434), ((v5421 == 0) ? 0x1 : 0x0))
  t127 = concat(extract<63:8>(v5434), (((v5421 == 0) ? 0x1 : 0x0) | 0x1))
  t128 = concat(extract<63:8>(v5434), ((((v5421 == 0) ? 0x1 : 0x0) | 0x1) & 0x1f))
  t129 = (v5553 - v5545)
  t130 = (v5563 + v5555)
  t131 = concat(0x0, ((((v5421 == 0) ? 0x1 : 0x0) | 0x1) & 0x1f))
  t132 = zext<?>(v5677)
  t133 = (v5678 * v5684)
  t134 = -(v5686)
  t135 = (v5696 + v5680)
  t136 = (v5712 + v5686)
  t137 = (v5906 + v4690)
  t138 = (v6124 * v6122)
  t139 = (v6130 >> 0x20)
  t140 = (v6139 >> 0x3c)
  t141 = zext<?>(v6150)
  t142 = (v6148 >> (zext<64>(extract<7:0>(v6141)) & 0x3f))
  t143 = (v6153 ^ v6126)
  t144 = (v6160 * v6122)
  t145 = (v6167 ^ v6120)
  t146 = (v6118 << 0x9)
  t147 = (v6178 | v5954)
  t148 = zext<?>(v6193)
  t149 = (v6132 >> (zext<64>(extract<7:0>(v6141)) & 0x3f))
  t150 = (v6126 ^ v6196)
  t151 = (v6203 * v6122)
  t152 = (v6210 ^ v6120)
  t153 = (v6221 * v6171)
  t154 = -(v6223)
  t155 = (v6239 * v6171)
  t156 = -(v6241)
  t157 = (v6257 * v6171)
  t158 = -(v6259)
  t159 = (v6275 * v6171)
  t160 = -(v6277)
  t161 = (v6293 * v6214)
  t162 = (v6299 ^ v6120)
  t163 = (v6301 ^ v6295)
  t164 = (v6315 * v6171)
  t165 = (v6321 - v6317)
  t166 = extract<63:56>(v2059)
  t167 = extract<55:48>(v2059)
  t168 = extract<47:40>(v2059)
  t169 = extract<39:32>(v2059)
  t170 = extract<31:24>(v2059)
  t171 = extract<23:16>(v2059)
  t172 = extract<15:8>(v2059)
  t173 = extract<63:56>(v2050)
  t174 = extract<55:48>(v2050)
  t175 = extract<47:40>(v2050)
  t176 = extract<39:32>(v2050)
  t177 = extract<31:24>(v2050)
  t178 = extract<23:16>(v2050)
  t179 = extract<15:8>(v2050)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2049)
  t195 = extract<55:48>(v2049)
  t196 = extract<47:40>(v2049)
  t197 = extract<39:32>(v2049)
  t198 = extract<31:24>(v2049)
  t199 = extract<23:16>(v2049)
  t200 = extract<15:8>(v2049)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2054)
  t209 = extract<55:48>(v2054)
  t210 = extract<47:40>(v2054)
  t211 = extract<39:32>(v2054)
  t212 = extract<31:24>(v2054)
  t213 = extract<23:16>(v2054)
  t214 = extract<15:8>(v2054)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2247)
  t223 = extract<55:48>(v2247)
  t224 = extract<47:40>(v2247)
  t225 = extract<39:32>(v2247)
  t226 = extract<31:24>(v2247)
  t227 = extract<23:16>(v2247)
  t228 = extract<15:8>(v2247)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2053)
  t237 = extract<55:48>(v2053)
  t238 = extract<47:40>(v2053)
  t239 = extract<39:32>(v2053)
  t240 = extract<31:24>(v2053)
  t241 = extract<23:16>(v2053)
  t242 = extract<15:8>(v2053)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = (v3129 - v3136)
  t251 = (extract<31:0>(v3153) & extract<31:0>(v3072))
  t252 = extract<63:56>(v3852)
  t253 = extract<55:48>(v3852)
  t254 = extract<47:40>(v3852)
  t255 = extract<39:32>(v3852)
  t256 = extract<31:24>(v3852)
  t257 = extract<23:16>(v3852)
  t258 = extract<15:8>(v3852)
  t259 = extract<63:56>(v3892)
  t260 = extract<55:48>(v3892)
  t261 = extract<47:40>(v3892)
  t262 = extract<39:32>(v3892)
  t263 = extract<31:24>(v3892)
  t264 = extract<23:16>(v3892)
  t265 = extract<15:8>(v3892)
  t266 = extract<63:56>(v4024)
  t267 = extract<55:48>(v4024)
  t268 = extract<47:40>(v4024)
  t269 = extract<39:32>(v4024)
  t270 = extract<31:24>(v4024)
  t271 = extract<23:16>(v4024)
  t272 = extract<15:8>(v4024)
  t273 = extract<63:56>(v4115)
  t274 = extract<55:48>(v4115)
  t275 = extract<47:40>(v4115)
  t276 = extract<39:32>(v4115)
  t277 = extract<31:24>(v4115)
  t278 = extract<23:16>(v4115)
  t279 = extract<15:8>(v4115)
  t280 = extract<63:56>(v4690)
  t281 = extract<55:48>(v4690)
  t282 = extract<47:40>(v4690)
  t283 = extract<39:32>(v4690)
  t284 = extract<31:24>(v4690)
  t285 = extract<23:16>(v4690)
  t286 = extract<15:8>(v4690)
  t287 = (0x1ff & extract<31:0>(v4811))
  t288 = extract<63:56>(v4835)
  t289 = extract<55:48>(v4835)
  t290 = extract<47:40>(v4835)
  t291 = extract<39:32>(v4835)
  t292 = extract<31:24>(v4813)
  t293 = extract<23:16>(v4813)
  t294 = extract<15:8>(v4813)
  t295 = extract<63:56>(v4858)
  t296 = extract<55:48>(v4858)
  t297 = extract<47:40>(v4858)
  t298 = extract<39:32>(v4858)
  t299 = extract<31:24>(v4858)
  t300 = extract<23:16>(v4858)
  t301 = extract<15:8>(v4858)
  t302 = extract<63:56>(v4871)
  t303 = extract<55:48>(v4871)
  t304 = extract<47:40>(v4871)
  t305 = extract<39:32>(v4871)
  t306 = extract<31:24>(v4871)
  t307 = extract<23:16>(v4871)
  t308 = extract<15:8>(v4871)
  t309 = extract<63:56>(v4698)
  t310 = extract<55:48>(v4698)
  t311 = extract<47:40>(v4698)
  t312 = extract<39:32>(v4698)
  t313 = extract<31:24>(v4698)
  t314 = extract<23:16>(v4698)
  t315 = extract<15:8>(v4698)
  t316 = extract<63:56>(v4944)
  t317 = extract<55:48>(v4944)
  t318 = extract<47:40>(v4944)
  t319 = extract<39:32>(v4944)
  t320 = extract<31:24>(v4944)
  t321 = extract<23:16>(v4944)
  t322 = extract<15:8>(v4944)
  t323 = extract<63:56>(v5434)
  t324 = extract<55:48>(v5434)
  t325 = extract<47:40>(v5434)
  t326 = extract<39:32>(v5434)
  t327 = extract<63:56>(v5059)
  t328 = extract<55:48>(v5059)
  t329 = extract<47:40>(v5059)
  t330 = extract<39:32>(v5059)
  t331 = extract<31:24>(v5059)
  t332 = extract<23:16>(v5059)
  t333 = extract<15:8>(v5059)
  t334 = extract<63:56>(v5268)
  t335 = extract<55:48>(v5268)
  t336 = extract<47:40>(v5268)
  t337 = extract<39:32>(v5268)
  t338 = extract<31:24>(v5268)
  t339 = extract<23:16>(v5268)
  t340 = extract<15:8>(v5268)
  t341 = extract<63:56>(v5326)
  t342 = extract<55:48>(v5326)
  t343 = extract<47:40>(v5326)
  t344 = extract<39:32>(v5326)
  t345 = extract<31:24>(v5326)
  t346 = extract<23:16>(v5326)
  t347 = extract<15:8>(v5326)
  t348 = extract<63:56>(v5334)
  t349 = extract<55:48>(v5334)
  t350 = extract<47:40>(v5334)
  t351 = extract<39:32>(v5334)
  t352 = extract<31:24>(v5334)
  t353 = extract<23:16>(v5334)
  t354 = extract<15:8>(v5334)
  t355 = ((((v5421 == 0) ? 0x1 : 0x0) | 0x1) & 0x1f)
  t356 = zext<?>(v5676)
  t357 = extract<63:56>(v5726)
  t358 = extract<55:48>(v5726)
  t359 = extract<47:40>(v5726)
  t360 = extract<39:32>(v5726)
  t361 = extract<31:24>(v5726)
  t362 = extract<23:16>(v5726)
  t363 = extract<15:8>(v5726)
  t364 = extract<63:56>(v5970)
  t365 = extract<55:48>(v5970)
  t366 = extract<47:40>(v5970)
  t367 = extract<39:32>(v5970)
  t368 = extract<31:24>(v5970)
  t369 = extract<23:16>(v5970)
  t370 = extract<15:8>(v5970)
  t371 = extract<63:56>(v5974)
  t372 = extract<55:48>(v5974)
  t373 = extract<47:40>(v5974)
  t374 = extract<39:32>(v5974)
  t375 = extract<31:24>(v5974)
  t376 = extract<23:16>(v5974)
  t377 = extract<15:8>(v5974)
  t378 = extract<63:56>(v5994)
  t379 = extract<55:48>(v5994)
  t380 = extract<47:40>(v5994)
  t381 = extract<39:32>(v5994)
  t382 = extract<31:24>(v5994)
  t383 = extract<23:16>(v5994)
  t384 = extract<15:8>(v5994)
  t385 = extract<63:56>(v5990)
  t386 = extract<55:48>(v5990)
  t387 = extract<47:40>(v5990)
  t388 = extract<39:32>(v5990)
  t389 = extract<31:24>(v5990)
  t390 = extract<23:16>(v5990)
  t391 = extract<15:8>(v5990)
  t392 = extract<63:56>(v5948)
  t393 = extract<55:48>(v5948)
  t394 = extract<47:40>(v5948)
  t395 = extract<39:32>(v5948)
  t396 = extract<31:24>(v5948)
  t397 = extract<23:16>(v5948)
  t398 = extract<15:8>(v5948)
  t399 = extract<63:56>(v5982)
  t400 = extract<55:48>(v5982)
  t401 = extract<47:40>(v5982)
  t402 = extract<39:32>(v5982)
  t403 = extract<31:24>(v5982)
  t404 = extract<23:16>(v5982)
  t405 = extract<15:8>(v5982)
  t406 = extract<31:0>(v6141)
  t407 = extract<7:0>(v6317)
  t408 = (0x2 * extract<7:0>(v6317))
  t409 = (0x3 * extract<7:0>(v6317))
  t410 = (0x4 * extract<7:0>(v6317))
  t411 = (0x5 * extract<7:0>(v6317))
  t412 = (0x6 * extract<7:0>(v6317))
  t413 = (0x7 * extract<7:0>(v6317))
  t414 = (0x8 * extract<7:0>(v6317))
  t415 = (0x9 * extract<7:0>(v6317))
  t416 = (0xa * extract<7:0>(v6317))
  t417 = (0xb * extract<7:0>(v6317))
  t418 = (0xc * extract<7:0>(v6317))
  t419 = (0xd * extract<7:0>(v6317))
  t420 = (0xe * extract<7:0>(v6317))
  t421 = (0xf * extract<7:0>(v6317))
  t422 = (0x10 * extract<7:0>(v6317))
  t423 = (0x11 * extract<7:0>(v6317))
  t424 = (0x12 * extract<7:0>(v6317))
  t425 = (0x13 * extract<7:0>(v6317))
  t426 = (0x14 * extract<7:0>(v6317))
  t427 = (0x15 * extract<7:0>(v6317))
  t428 = (0x16 * extract<7:0>(v6317))
  t429 = (0x17 * extract<7:0>(v6317))
  t430 = (0x18 * extract<7:0>(v6317))
  t431 = (0x19 * extract<7:0>(v6317))
  t432 = (0x1a * extract<7:0>(v6317))
  t433 = (0x1b * extract<7:0>(v6317))
  t434 = (0x1c * extract<7:0>(v6317))
  t435 = (0x1d * extract<7:0>(v6317))
  t436 = (0x1e * extract<7:0>(v6317))
  t437 = (0x1f * extract<7:0>(v6317))
  t438 = (0x20 * extract<7:0>(v6317))
  t439 = (0x21 * extract<7:0>(v6317))
  t440 = (0x22 * extract<7:0>(v6317))
  t441 = (0x23 * extract<7:0>(v6317))
  t442 = (0x24 * extract<7:0>(v6317))
  t443 = (0x25 * extract<7:0>(v6317))
  t444 = (0x26 * extract<7:0>(v6317))
  t445 = (0x27 * extract<7:0>(v6317))
  t446 = (0x28 * extract<7:0>(v6317))
  t447 = (0x29 * extract<7:0>(v6317))
  t448 = (0x2a * extract<7:0>(v6317))
  t449 = (0x2b * extract<7:0>(v6317))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bdcca0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18056da13: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18056da25: mov rdi, rax
    rdi = v2803;

    // 0x18056da28: xor rdi, rsi
    rdi = t1;

    // 0x18056da2b: imul rdi, rsi
    rdi = t2;

    // 0x18056da2f: mov rcx, rdi
    rcx = v2816;

    // 0x18056da32: shr rcx, 0x3c
    rcx = t3;

    // 0x18056da36: mov rdx, rdi
    rdx = v2816;

    // 0x18056da39: shr rdx, 0x20
    rdx = t4;

    // 0x18056da3d: shr rdx, cl
    rdx = t5;

    // 0x18056da4a: mov r9, rax
    r9 = v2803;

    // 0x18056da4d: xor r9, r8
    r9 = t6;

    // 0x18056da50: imul r9, r8
    r9 = t7;

    // 0x18056da54: mov rcx, r9
    rcx = v2856;

    // 0x18056da57: shr rcx, 0x3c
    rcx = t8;

    // 0x18056da5b: mov r10, r9
    r10 = v2856;

    // 0x18056da5e: shr r10, 0x20
    r10 = t9;

    // 0x18056da62: shr r10, cl
    r10 = t10;

    // 0x18056da65: xor rdx, rdi
    rdx = t11;

    // 0x18056da68: imul rdx, rsi
    rdx = t12;

    // 0x18056da6c: xor r10, r9
    r10 = t13;

    // 0x18056da6f: imul r10, r8
    r10 = t14;

    // 0x18056da73: xor r10, rdx
    r10 = t15;

    // 0x18056da80: add rsi, r10
    rsi = t16;

    // 0x18056da8d: mov r8, rax
    r8 = v2803;

    // 0x18056da90: xor r8, rdi
    r8 = t17;

    // 0x18056da93: imul r8, rdi
    r8 = t18;

    // 0x18056da97: mov rcx, r8
    rcx = v2935;

    // 0x18056da9a: shr rcx, 0x3c
    rcx = t19;

    // 0x18056da9e: mov r9, r8
    r9 = v2935;

    // 0x18056daa1: shr r9, 0x20
    r9 = t20;

    // 0x18056daa5: shr r9, cl
    r9 = t21;

    // 0x18056daa8: xor r9, r8
    r9 = t22;

    // 0x18056daab: imul r9, rdi
    r9 = t23;

    // 0x18056daaf: xor r9, rdx
    r9 = t24;

    // 0x18056dabc: xor r8, r9
    r8 = t25;

    // 0x18056dac9: mov r9, rax
    r9 = v2803;

    // 0x18056dacc: xor r9, rdi
    r9 = t26;

    // 0x18056dacf: imul r9, rdi
    r9 = t27;

    // 0x18056dad3: mov rcx, r9
    rcx = v3002;

    // 0x18056dad6: shr rcx, 0x3c
    rcx = t28;

    // 0x18056dada: mov r10, r9
    r10 = v3002;

    // 0x18056dadd: shr r10, 0x20
    r10 = t29;

    // 0x18056dae1: shr r10, cl
    r10 = t30;

    // 0x18056dae4: xor r10, r9
    r10 = t31;

    // 0x18056dae7: imul r10, rdi
    r10 = t32;

    // 0x18056daeb: xor r10, rdx
    r10 = t33;

    // 0x18056daf8: xor rcx, r10
    rcx = t34;

    // 0x18056dafd: or rcx, r8
    rcx = t35;

    // 0x18056db00: sete dil
    rdi = t36;

    // 0x18056db0e: mov r9, rax
    r9 = v2803;

    // 0x18056db11: xor r9, r8
    r9 = t37;

    // 0x18056db14: imul r9, r8
    r9 = t38;

    // 0x18056db18: mov rcx, r9
    rcx = v3085;

    // 0x18056db1b: shr rcx, 0x3c
    rcx = t39;

    // 0x18056db1f: mov r10, r9
    r10 = v3085;

    // 0x18056db22: shr r10, 0x20
    r10 = t40;

    // 0x18056db26: shr r10, cl
    r10 = t41;

    // 0x18056db29: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18056db31: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v2744;

    // 0x18056db39: xor r10, r9
    r10 = t42;

    // 0x18056db3c: imul r10, r8
    r10 = t43;

    // 0x18056db40: xor r10, rdx
    r10 = t44;

    // 0x18056db52: sete dl
    rdx = t45;

    // 0x18056db55: and edx, edi
    rdx = t46;

    // 0x18056db57: imul rdx, rsi
    rdx = t47;

    // 0x18056db93: mov r14, rcx
    r14 = v3231;

    // 0x18056dba5: mov r8, r11
    r8 = v3114;

    // 0x18056dba8: mov r10, r11
    r10 = v3114;

    // 0x18056dbab: xor r10, r9
    r10 = v3251;

    // 0x18056dbb2: mov rcx, r10
    rcx = v3264;

    // 0x18056dbb9: mov rdi, r10
    rdi = v3264;

    // 0x18056dbcd: mov rbx, r8
    rbx = v3253;

    // 0x18056dbd0: mov r15, r8
    r15 = v3253;

    // 0x18056dbd3: xor rbx, r11
    rbx = v3293;

    // 0x18056dbda: mov rcx, rbx
    rcx = v3306;

    // 0x18056dbe1: mov r8, rbx
    r8 = v3306;

    // 0x18056dc13: mov rdi, r15
    rdi = v3297;

    // 0x18056dc16: xor rdi, r10
    rdi = v3373;

    // 0x18056dc1d: mov rcx, rdi
    rcx = v3384;

    // 0x18056dc24: mov r11, rdi
    r11 = v3384;

    // 0x18056dc3b: mov rdi, rbx
    rdi = v3406;

    // 0x18056dc3e: sub rdi, rdx
    rdi = t48;

    // 0x18056dc41: imul rdi, r14
    rdi = v3424;

    // 0x18056dc6c: mov r10, r15
    r10 = v3297;

    // 0x18056dc6f: xor r10, r9
    r10 = v3472;

    // 0x18056dc76: mov rcx, r10
    rcx = v3483;

    // 0x18056dc7d: mov r11, r10
    r11 = v3483;

    // 0x18056dcaf: mov r10, r9
    r10 = v3546;

    // 0x18056dcc1: mov r9, r15
    r9 = v3297;

    // 0x18056dcc4: xor r9, rsi
    r9 = v3566;

    // 0x18056dccb: mov rcx, r9
    rcx = v3577;

    // 0x18056dcd2: mov r11, r9
    r11 = v3577;

    // 0x18056dcee: add rdi, rdx
    rdi = t49;

    // 0x18056dcf1: mov rcx, r11
    rcx = v3617;

    // 0x18056dcf4: sub rcx, rdi
    rcx = t50;

    // 0x18056dd01: add r8, rcx
    r8 = t51;

    // 0x18056dd34: mov r9, rax
    r9 = v2803;

    // 0x18056dd37: xor r9, rsi
    r9 = t52;

    // 0x18056dd3a: imul r9, rsi
    r9 = t53;

    // 0x18056dd3e: mov rcx, r9
    rcx = v3704;

    // 0x18056dd41: shr rcx, 0x3c
    rcx = t54;

    // 0x18056dd45: mov rdx, r9
    rdx = v3704;

    // 0x18056dd48: shr rdx, 0x20
    rdx = t55;

    // 0x18056dd4c: shr rdx, cl
    rdx = t56;

    // 0x18056dd4f: add r8, rdi
    r8 = v3635;

    // 0x18056dd52: xor rdx, r9
    rdx = t57;

    // 0x18056dd55: imul rdx, rsi
    rdx = t58;

    // 0x18056dd63: mov rdi, rax
    rdi = v2803;

    // 0x18056dd66: xor rdi, rsi
    rdi = t59;

    // 0x18056dd69: imul rdi, rsi
    rdi = t60;

    // 0x18056dd6d: mov rcx, rdi
    rcx = v3763;

    // 0x18056dd70: shr rcx, 0x3c
    rcx = t61;

    // 0x18056dd74: mov r9, rdi
    r9 = v3763;

    // 0x18056dd77: shr r9, 0x20
    r9 = t62;

    // 0x18056dd7b: shr r9, cl
    r9 = t63;

    // 0x18056dd7e: xor r9, rdi
    r9 = t64;

    // 0x18056dd81: imul r9, rsi
    r9 = t65;

    // 0x18056dd85: xor r9, rdx
    r9 = t66;

    // 0x18056dd92: mov rdi, rax
    rdi = v2803;

    // 0x18056dd95: xor rdi, rsi
    rdi = t67;

    // 0x18056dd98: imul rdi, rsi
    rdi = t68;

    // 0x18056dd9c: mov rcx, rdi
    rcx = v3821;

    // 0x18056dd9f: shr rcx, 0x3c
    rcx = t69;

    // 0x18056dda3: mov r10, rdi
    r10 = v3821;

    // 0x18056dda6: shr r10, 0x20
    r10 = t70;

    // 0x18056ddaa: shr r10, cl
    r10 = t71;

    // 0x18056ddb7: xor rcx, r9
    rcx = t72;

    // 0x18056ddba: mov r9, rcx
    r9 = v3852;

    // 0x18056ddc5: xor r10, rdi
    r10 = t73;

    // 0x18056ddc8: imul r10, rsi
    r10 = t74;

    // 0x18056ddcc: xor r10, rdx
    r10 = t75;

    // 0x18056ddd9: xor rsi, r10
    rsi = t76;

    // 0x18056ddf2: sub r11, r8
    r11 = t77;

    // 0x18056de01: mov rcx, r9
    rcx = v3859;

    // 0x18056de04: or rcx, rsi
    rcx = t78;

    // 0x18056de07: sete sil
    rsi = t79;

    // 0x18056de15: mov r9, rax
    r9 = v2803;

    // 0x18056de18: xor r9, rdi
    r9 = t80;

    // 0x18056de1b: imul r9, rdi
    r9 = t81;

    // 0x18056de1f: mov rcx, r9
    rcx = v3968;

    // 0x18056de22: shr rcx, 0x3c
    rcx = t82;

    // 0x18056de26: mov r10, r9
    r10 = v3968;

    // 0x18056de29: shr r10, 0x20
    r10 = t83;

    // 0x18056de2d: shr r10, cl
    r10 = t84;

    // 0x18056de30: xor r10, r9
    r10 = t85;

    // 0x18056de33: imul r10, rdi
    r10 = t86;

    // 0x18056de37: and sil, bl
    rsi = t87;

    // 0x18056de3a: xor r10, rdx
    r10 = t88;

    // 0x18056de47: xor rcx, r10
    rcx = t89;

    // 0x18056de57: sete dil
    rdi = t90;

    // 0x18056de70: xor rax, rsi
    rax = t91;

    // 0x18056de73: imul rax, rsi
    rax = t92;

    // 0x18056de77: mov rcx, rax
    rcx = v4075;

    // 0x18056de7a: shr rcx, 0x3c
    rcx = t93;

    // 0x18056de7e: mov r9, rax
    r9 = v4075;

    // 0x18056de81: shr r9, 0x20
    r9 = t94;

    // 0x18056de85: shr r9, cl
    r9 = t95;

    // 0x18056de88: xor r9, rax
    r9 = t96;

    // 0x18056de8b: imul r9, rsi
    r9 = t97;

    // 0x18056de8f: xor r9, rdx
    r9 = t98;

    // 0x18056de9a: mov rax, r9
    rax = v4115;

    // 0x18056de9d: sub rax, r8
    rax = t99;

    // 0x18056dea0: sub rax, r11
    rax = v4135;

    // 0x18056dead: add rdx, rax
    rdx = t100;

    // 0x18056dee0: mov r9, r15
    r9 = v3297;

    // 0x18056dee3: xor r9, rdi
    r9 = v4191;

    // 0x18056deea: mov rcx, r9
    rcx = v4202;

    // 0x18056def1: mov rsi, r9
    rsi = v4202;

    // 0x18056df0c: mov r10, r15
    r10 = v3297;

    // 0x18056df0f: xor r10, r9
    r10 = v4242;

    // 0x18056df16: mov rcx, r10
    rcx = v4253;

    // 0x18056df1d: mov rdi, r10
    rdi = v4253;

    // 0x18056df3b: mov r10, r15
    r10 = v3297;

    // 0x18056df3e: xor r10, r9
    r10 = v4300;

    // 0x18056df45: mov rcx, r10
    rcx = v4311;

    // 0x18056df4c: mov rbx, r10
    rbx = v4311;

    // 0x18056df84: add r9, r8
    r9 = v3733;

    // 0x18056df91: sub rbx, r9
    rbx = t101;

    // 0x18056dfb2: mov r14, r15
    r14 = v3297;

    // 0x18056dfb5: mov r13, r15
    r13 = v3297;

    // 0x18056dfc0: xor r14, r10
    r14 = v4431;

    // 0x18056dfc7: mov rcx, r14
    rcx = v4455;

    // 0x18056dfce: mov r15, r14
    r15 = v4455;

    // 0x18056e000: mov r10, rcx
    r10 = v4525;

    // 0x18056e00d: mov rsi, r13
    rsi = v4435;

    // 0x18056e010: xor rsi, rax
    rsi = v4534;

    // 0x18056e017: mov rcx, rsi
    rcx = v4545;

    // 0x18056e01e: mov r13, rsi
    r13 = v4545;

    // 0x18056e032: mov rax, r13
    rax = v4585;

    // 0x18056e035: sub rax, r8
    rax = t102;

    // 0x18056e038: sub rax, r11
    rax = v4594;

    // 0x18056e03b: sub rax, rdx
    rax = v4602;

    // 0x18056e03e: sub rax, rbx
    rax = v4610;

    // 0x18056e04b: add rcx, rax
    rcx = t103;

    // 0x18056e04e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18056e057: add r9, rax
    r9 = t104;

    // 0x18056e05a: add r9, rbx
    r9 = v4649;

    // 0x18056e067: add rax, r9
    rax = t105;

    // 0x18056e073: add rax, rcx
    rax = v4667;

    // 0x18056e076: mov rdx, rax
    rdx = v4690;

    // 0x18056e08d: or r8, qword ptr [rsp + 0x10]
    r8 = v3184;

    // 0x18056e092: mov rax, qword ptr [rsp + 0x30]
    rax = v4048;

    // 0x18056e097: or rax, qword ptr [rsp + 0x38]
    rax = v3929;

    // 0x18056e09c: mov r9, r8
    r9 = v4731;

    // 0x18056e09f: mov r11, qword ptr [rsp + 0x18]
    r11 = v4405;

    // 0x18056e0a4: or r9, r11
    r9 = v4749;

    // 0x18056e0a7: or r9, r10
    r9 = v4532;

    // 0x18056e0aa: or r9, rax
    r9 = v4740;

    // 0x18056e0ad: mov r10, rax
    r10 = v4740;

    // 0x18056e0b0: mov rcx, qword ptr [rsp + 0x20]
    rcx = v3546;

    // 0x18056e0b5: or r9, rcx
    r9 = v4774;

    // 0x18056e0c9: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x18056e0d1: and eax, ebx
    rax = t106;

    // 0x18056e0d3: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x18056e0d8: sub rsi, rax
    rsi = t107;

    // 0x18056e0df: add rsi, rax
    rsi = v4814;

    // 0x18056e0e7: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x18056e0ec: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x18056e0f1: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18056e0fe: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18056e10b: mov r15, qword ptr [r12 + 0xc8]
    r15 = v2051;

    // 0x18056e120: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x18056e131: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18056e139: xor rdx, r14
    rdx = t108;

    // 0x18056e13c: sub r14, rdx
    r14 = t109;

    // 0x18056e143: add r14, rdx
    r14 = v4925;

    // 0x18056e150: imul rdi, rsi
    rdi = t110;

    // 0x18056e154: sub rsi, rdx
    rsi = t111;

    // 0x18056e157: or r8, rcx
    r8 = v4774;

    // 0x18056e15a: mov rcx, r8
    rcx = v4966;

    // 0x18056e161: add rdx, rcx
    rdx = v4925;

    // 0x18056e16e: sub rax, rdx
    rax = t112;

    // 0x18056e175: add rcx, rax
    rcx = v4997;

    // 0x18056e178: sub rsi, rcx
    rsi = v4958;

    // 0x18056e17b: sub rdi, rdx
    rdi = t113;

    // 0x18056e17e: lea rcx, [rdx + rax]
    rcx = v4979;

    // 0x18056e182: sub rdi, rax
    rdi = v5017;

    // 0x18056e189: add rcx, rsi
    rcx = v5025;

    // 0x18056e18c: sub rdi, rsi
    rdi = v5027;

    // 0x18056e195: add rdi, rcx
    rdi = v5039;

    // 0x18056e1af: mov r11, qword ptr [rsp + 0x50]
    r11 = v4858;

    // 0x18056e1b4: imul rsi, r11
    rsi = t114;

    // 0x18056e1b8: sub r11, rax
    r11 = t115;

    // 0x18056e1c5: add r11, rbp
    r11 = t116;

    // 0x18056e1cc: add rax, r8
    rax = v5069;

    // 0x18056e1cf: sub r11, r8
    r11 = v5094;

    // 0x18056e1e3: sub r11, rdx
    r11 = v5114;

    // 0x18056e1e6: mov rcx, qword ptr [rsp + 0x18]
    rcx = v4405;

    // 0x18056e1ef: sub rsi, rax
    rsi = t117;

    // 0x18056e1f2: sub rsi, rdx
    rsi = v5150;

    // 0x18056e1f5: sub rsi, r11
    rsi = v5158;

    // 0x18056e1f8: add rsi, rbp
    rsi = t118;

    // 0x18056e1fb: add rdx, rax
    rdx = v5106;

    // 0x18056e1fe: add rdx, r11
    rdx = v5182;

    // 0x18056e20e: mov rbp, qword ptr [rsp + 0x28]
    rbp = v4532;

    // 0x18056e217: add r8, rsi
    r8 = v5200;

    // 0x18056e21a: mov rdx, qword ptr [rsp + 0x60]
    rdx = v4871;

    // 0x18056e21f: mov rsi, qword ptr [rsp + 0x58]
    rsi = v4899;

    // 0x18056e224: sub rdx, rsi
    rdx = t119;

    // 0x18056e227: mov rax, qword ptr [rsp + 0x40]
    rax = v3231;

    // 0x18056e22c: or rax, rcx
    rax = v5234;

    // 0x18056e22f: or rax, rbp
    rax = v5236;

    // 0x18056e232: or rax, r10
    rax = v5243;

    // 0x18056e235: or rax, qword ptr [rsp + 0x20]
    rax = v5250;

    // 0x18056e23a: imul rax, rdx
    rax = v5226;

    // 0x18056e23e: add rax, rsi
    rax = t120;

    // 0x18056e241: mov rcx, qword ptr [rsp + 0x48]
    rcx = v3116;

    // 0x18056e24c: mov rdx, rbx
    rdx = v4811;

    // 0x18056e24f: shr rdx, cl
    rdx = t121;

    // 0x18056e252: sub r15, rdx
    r15 = t122;

    // 0x18056e259: sub rbx, rdx
    rbx = t123;

    // 0x18056e260: add r15, rdx
    r15 = v5295;

    // 0x18056e263: add rbx, rdx
    rbx = v5295;

    // 0x18056e26a: mov rsi, qword ptr [rsp + 8]
    rsi = v4711;

    // 0x18056e278: mov r11, r10
    r11 = v4772;

    // 0x18056e28a: mov r9, qword ptr [rsp + 0x10]
    r9 = v4886;

    // 0x18056e297: add rdx, r9
    rdx = v5380;

    // 0x18056e29a: mov rcx, qword ptr [rsp + 0x88]
    rcx = v4024;

    // 0x18056e2a2: or rcx, qword ptr [rsp + 0x98]
    rcx = t124;

    // 0x18056e2b2: or rcx, qword ptr [rsp + 0xa0]
    rcx = t125;

    // 0x18056e2bf: mov rcx, qword ptr [rsp + 0x68]
    rcx = v4835;

    // 0x18056e2f6: setne cl
    rcx = t126;

    // 0x18056e2f9: or cl, r9b
    rcx = t127;

    // 0x18056e2fc: and cl, sil
    rcx = t128;

    // 0x18056e309: mov rax, qword ptr [rsp + 0xa8]
    rax = v3617;

    // 0x18056e31a: add rdx, rax
    rdx = v5531;

    // 0x18056e31d: mov rax, qword ptr [rsp + 0x90]
    rax = v4115;

    // 0x18056e325: sub rax, rdx
    rax = t129;

    // 0x18056e332: add r8, rax
    r8 = t130;

    // 0x18056e348: sub r9, r8
    r9 = v5579;

    // 0x18056e35b: mov rbx, qword ptr [rsp + 0x40]
    rbx = v3231;

    // 0x18056e360: imul rax, rbx
    rax = v5597;

    // 0x18056e377: sub rax, rdi
    rax = v5607;

    // 0x18056e38c: mov rsi, qword ptr [rsp + 0x18]
    rsi = v4405;

    // 0x18056e395: sub rax, r10
    rax = v5625;

    // 0x18056e3a9: or sil, cl
    rsi = t131;

    // 0x18056e3ac: movzx ecx, sil
    rcx = t132;

    // 0x18056e3ba: mov r15, qword ptr [rsp + 0x80]
    r15 = v3297;

    // 0x18056e3c2: lea r14, [r15 + rsi]
    r14 = v5680;

    // 0x18056e3c6: imul rcx, r14
    rcx = t133;

    // 0x18056e3d8: sub r14, rcx
    r14 = t134;

    // 0x18056e3db: add r14, rsi
    r14 = t135;

    // 0x18056e3e8: add rsi, rcx
    rsi = t136;

    // 0x18056e3ef: add rsi, r14
    rsi = v5714;

    // 0x18056e3fd: sub r13, r8
    r13 = v5745;

    // 0x18056e400: sub r13, r9
    r13 = v5753;

    // 0x18056e415: add rdx, r8
    rdx = v5779;

    // 0x18056e418: add rdx, r9
    rdx = v5787;

    // 0x18056e42c: add rsi, rcx
    rsi = v5805;

    // 0x18056e441: imul rcx, rbx
    rcx = v5836;

    // 0x18056e445: sub rax, r11
    rax = v5647;

    // 0x18056e45e: add rcx, rdi
    rcx = v5864;

    // 0x18056e461: add rcx, r10
    rcx = v5872;

    // 0x18056e464: add rcx, r11
    rcx = v5880;

    // 0x18056e467: add rcx, rax
    rcx = v5888;

    // 0x18056e477: add rax, qword ptr [rsp + 0x70]
    rax = t137;

    // 0x18056e483: pop rbp
    rbp = v2057;

    // 0x1803baf30: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v4944;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5434;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5059;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5214;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5268;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5326;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5334;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5390;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5726;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v5976;

    // 0x180185f4a: mov rdi, rcx
    rdi = v5962;

    // 0x180185f57: mov r15, rcx
    r15 = v5962;

    // 0x180185f5a: imul r15, r14
    r15 = t138;

    // 0x180185f5e: mov r13, r15
    r13 = v6126;

    // 0x180185f61: shr r13, 0x20
    r13 = t139;

    // 0x180185f65: mov rbx, r15
    rbx = v6126;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t140;

    // 0x180185f6c: mov r12, r13
    r12 = v6132;

    // 0x180185f6f: mov ecx, ebx
    rcx = t141;

    // 0x180185f71: shr r12, cl
    r12 = t142;

    // 0x180185f74: xor r12, r15
    r12 = t143;

    // 0x180185f77: imul r12, r14
    r12 = t144;

    // 0x180185f7b: xor r12, rdi
    r12 = t145;

    // 0x180185f7e: shl rsi, 9
    rsi = t146;

    // 0x180185f82: or rsi, r8
    rsi = t147;

    // 0x180185f97: mov ecx, ebx
    rcx = t148;

    // 0x180185f99: shr r13, cl
    r13 = t149;

    // 0x180185f9c: xor r15, r13
    r15 = t150;

    // 0x180185f9f: imul r15, r14
    r15 = t151;

    // 0x180185fa3: xor r15, rdi
    r15 = t152;

    // 0x180185fb0: imul rax, r12
    rax = t153;

    // 0x180185fbb: neg rax
    rax = t154;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t155;

    // 0x180185fd7: neg rax
    rax = t156;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t157;

    // 0x180185ff3: neg rax
    rax = t158;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t159;

    // 0x18018600f: neg rax
    rax = t160;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t161;

    // 0x18018602e: xor r8, rdi
    r8 = t162;

    // 0x180186031: xor r8, rax
    r8 = t163;

    // 0x18018603e: imul rax, r12
    rax = t164;

    // 0x180186049: sub r9, rax
    r9 = t165;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t166;
    *(uint8_t*)0x7fff001fee4e = t167;
    *(uint8_t*)0x7fff001fee4d = t168;
    *(uint8_t*)0x7fff001fee4c = t169;
    *(uint8_t*)0x7fff001fee4b = t170;
    *(uint8_t*)0x7fff001fee4a = t171;
    *(uint8_t*)0x7fff001fee49 = t172;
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
    *(uint8_t*)0x7fff001fee7f = t173;
    *(uint8_t*)0x7fff001fee7e = t174;
    *(uint8_t*)0x7fff001fee7d = t175;
    *(uint8_t*)0x7fff001fee7c = t176;
    *(uint8_t*)0x7fff001fee7b = t177;
    *(uint8_t*)0x7fff001fee7a = t178;
    *(uint8_t*)0x7fff001fee79 = t179;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001feebf = t187;
    *(uint8_t*)0x7fff001feebe = t188;
    *(uint8_t*)0x7fff001feebd = t189;
    *(uint8_t*)0x7fff001feebc = t190;
    *(uint8_t*)0x7fff001feebb = t191;
    *(uint8_t*)0x7fff001feeba = t192;
    *(uint8_t*)0x7fff001feeb9 = t193;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t194;
    *(uint8_t*)0x7fff001feec6 = t195;
    *(uint8_t*)0x7fff001feec5 = t196;
    *(uint8_t*)0x7fff001feec4 = t197;
    *(uint8_t*)0x7fff001feec3 = t198;
    *(uint8_t*)0x7fff001feec2 = t199;
    *(uint8_t*)0x7fff001feec1 = t200;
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
    *(uint8_t*)0x7fff001feee7 = t201;
    *(uint8_t*)0x7fff001feee6 = t202;
    *(uint8_t*)0x7fff001feee5 = t203;
    *(uint8_t*)0x7fff001feee4 = t204;
    *(uint8_t*)0x7fff001feee3 = t205;
    *(uint8_t*)0x7fff001feee2 = t206;
    *(uint8_t*)0x7fff001feee1 = t207;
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
    *(uint8_t*)0x7fff001feeff = t208;
    *(uint8_t*)0x7fff001feefe = t209;
    *(uint8_t*)0x7fff001feefd = t210;
    *(uint8_t*)0x7fff001feefc = t211;
    *(uint8_t*)0x7fff001feefb = t212;
    *(uint8_t*)0x7fff001feefa = t213;
    *(uint8_t*)0x7fff001feef9 = t214;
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
    *(uint8_t*)0x7fff001fef0f = t215;
    *(uint8_t*)0x7fff001fef0e = t216;
    *(uint8_t*)0x7fff001fef0d = t217;
    *(uint8_t*)0x7fff001fef0c = t218;
    *(uint8_t*)0x7fff001fef0b = t219;
    *(uint8_t*)0x7fff001fef0a = t220;
    *(uint8_t*)0x7fff001fef09 = t221;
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
    *(uint8_t*)0x7fff001fef37 = t222;
    *(uint8_t*)0x7fff001fef36 = t223;
    *(uint8_t*)0x7fff001fef35 = t224;
    *(uint8_t*)0x7fff001fef34 = t225;
    *(uint8_t*)0x7fff001fef33 = t226;
    *(uint8_t*)0x7fff001fef32 = t227;
    *(uint8_t*)0x7fff001fef31 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef7f = t236;
    *(uint8_t*)0x7fff001fef7e = t237;
    *(uint8_t*)0x7fff001fef7d = t238;
    *(uint8_t*)0x7fff001fef7c = t239;
    *(uint8_t*)0x7fff001fef7b = t240;
    *(uint8_t*)0x7fff001fef7a = t241;
    *(uint8_t*)0x7fff001fef79 = t242;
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
    *(uint8_t*)0x7fff001fefbf = t243;
    *(uint8_t*)0x7fff001fefbe = t244;
    *(uint8_t*)0x7fff001fefbd = t245;
    *(uint8_t*)0x7fff001fefbc = t246;
    *(uint8_t*)0x7fff001fefbb = t247;
    *(uint8_t*)0x7fff001fefba = t248;
    *(uint8_t*)0x7fff001fefb9 = t249;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d8058: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bdccb1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bdccbf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180bdccd4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18056da0b: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18056db4f: cmp r10, rcx
    *(bytes<0>*)<sym> = t250;

    // 0x18056db55: and edx, edi
    *(bytes<0>*)<sym> = t251;

    // 0x18056db67: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x26de9cd001076f09;

    // 0x18056db6e: mov qword ptr [rsp + 0x10], rsi
    *(uint64_t*)0x7fff001fed90 = v3184;

    // 0x18056db7f: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x26de9cd001076f0a;

    // 0x18056db96: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3231;

    // 0x18056dc9b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd9907228248963c;

    // 0x18056dcb2: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3546;

    // 0x18056dce6: mov qword ptr [rsp + 0xa8], r11
    *(uint8_t*)0x7fff001fee2f = 0xc2;
    *(uint8_t*)0x7fff001fee2e = 0xd5;
    *(uint8_t*)0x7fff001fee2d = 0xe6;
    *(uint8_t*)0x7fff001fee2c = 0x5d;
    *(uint8_t*)0x7fff001fee2b = 0x9a;
    *(uint8_t*)0x7fff001fee2a = 0x9b;
    *(uint8_t*)0x7fff001fee29 = 0x90;
    *(uint64_t*)0x7fff001fee28 = v3617;

    // 0x18056dd12: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xee67b166bc0acfa7;

    // 0x18056dd15: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed87 = 0x1;

    // 0x18056dd24: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xee67b166bc0acfa8;

    // 0x18056ddbd: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fee1f = t252;
    *(uint8_t*)0x7fff001fee1e = t253;
    *(uint8_t*)0x7fff001fee1d = t254;
    *(uint8_t*)0x7fff001fee1c = t255;
    *(uint8_t*)0x7fff001fee1b = t256;
    *(uint8_t*)0x7fff001fee1a = t257;
    *(uint8_t*)0x7fff001fee19 = t258;
    *(uint64_t*)0x7fff001fee18 = v3852;

    // 0x18056dddc: mov qword ptr [rsp + 0xa0], rsi
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
    *(uint64_t*)0x7fff001fee20 = v3892;

    // 0x18056ddf8: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3929;

    // 0x18056de4a: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fee0f = t266;
    *(uint8_t*)0x7fff001fee0e = t267;
    *(uint8_t*)0x7fff001fee0d = t268;
    *(uint8_t*)0x7fff001fee0c = t269;
    *(uint8_t*)0x7fff001fee0b = t270;
    *(uint8_t*)0x7fff001fee0a = t271;
    *(uint8_t*)0x7fff001fee09 = t272;
    *(uint64_t*)0x7fff001fee08 = v4024;

    // 0x18056de61: mov qword ptr [rsp + 0x30], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4048;

    // 0x18056de92: mov qword ptr [rsp + 0x90], r9
    *(uint8_t*)0x7fff001fee17 = t273;
    *(uint8_t*)0x7fff001fee16 = t274;
    *(uint8_t*)0x7fff001fee15 = t275;
    *(uint8_t*)0x7fff001fee14 = t276;
    *(uint8_t*)0x7fff001fee13 = t277;
    *(uint8_t*)0x7fff001fee12 = t278;
    *(uint8_t*)0x7fff001fee11 = t279;
    *(uint64_t*)0x7fff001fee10 = v4115;

    // 0x18056debe: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xa85b81ca0a3e66fb;

    // 0x18056dec1: setb byte ptr [rsp + 6]
    *(uint8_t*)0x7fff001fed86 = 0x1;

    // 0x18056ded0: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xa85b81ca0a3e66fc;

    // 0x18056df98: mov qword ptr [rsp + 0x18], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4405;

    // 0x18056dfb8: mov qword ptr [rsp + 0x80], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3297;

    // 0x18056dfef: cmp r15, rax
    *(bytes<0>*)<sym> = 0x752fe819fd63c17c;

    // 0x18056e052: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fedff = 0x64;
    *(uint8_t*)0x7fff001fedfe = 0xf2;
    *(uint8_t*)0x7fff001fedfd = 0xb9;
    *(uint8_t*)0x7fff001fedfc = 0xe8;
    *(uint8_t*)0x7fff001fedfb = 0x73;
    *(uint8_t*)0x7fff001fedfa = 0xf;
    *(uint8_t*)0x7fff001fedf9 = 0x6e;
    *(uint64_t*)0x7fff001fedf8 = v4636;

    // 0x18056e06a: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4532;

    // 0x18056e079: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001fedf7 = t280;
    *(uint8_t*)0x7fff001fedf6 = t281;
    *(uint8_t*)0x7fff001fedf5 = t282;
    *(uint8_t*)0x7fff001fedf4 = t283;
    *(uint8_t*)0x7fff001fedf3 = t284;
    *(uint8_t*)0x7fff001fedf2 = t285;
    *(uint8_t*)0x7fff001fedf1 = t286;
    *(uint64_t*)0x7fff001fedf0 = v4690;

    // 0x18056e084: mov qword ptr [rsp + 8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4711;

    // 0x18056e0ba: mov qword ptr [rsp + 0x48], rbp
    *(uint8_t*)0x7fff001fedcf = 0x58;
    *(uint8_t*)0x7fff001fedce = 0x37;
    *(uint8_t*)0x7fff001fedcd = 0xc0;
    *(uint8_t*)0x7fff001fedcc = 0xa2;
    *(uint8_t*)0x7fff001fedcb = 0x8b;
    *(uint8_t*)0x7fff001fedca = 0x6;
    *(uint8_t*)0x7fff001fedc9 = 0xe1;
    *(uint64_t*)0x7fff001fedc8 = v3116;

    // 0x18056e0d1: and eax, ebx
    *(bytes<0>*)<sym> = t287;

    // 0x18056e0e2: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001fedef = t288;
    *(uint8_t*)0x7fff001fedee = t289;
    *(uint8_t*)0x7fff001feded = t290;
    *(uint8_t*)0x7fff001fedec = t291;
    *(uint8_t*)0x7fff001fedeb = t292;
    *(uint8_t*)0x7fff001fedea = t293;
    *(uint8_t*)0x7fff001fede9 = t294;
    *(uint64_t*)0x7fff001fede8 = v4835;

    // 0x18056e0f9: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fedd7 = t295;
    *(uint8_t*)0x7fff001fedd6 = t296;
    *(uint8_t*)0x7fff001fedd5 = t297;
    *(uint8_t*)0x7fff001fedd4 = t298;
    *(uint8_t*)0x7fff001fedd3 = t299;
    *(uint8_t*)0x7fff001fedd2 = t300;
    *(uint8_t*)0x7fff001fedd1 = t301;
    *(uint64_t*)0x7fff001fedd0 = v4858;

    // 0x18056e106: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fede7 = t302;
    *(uint8_t*)0x7fff001fede6 = t303;
    *(uint8_t*)0x7fff001fede5 = t304;
    *(uint8_t*)0x7fff001fede4 = t305;
    *(uint8_t*)0x7fff001fede3 = t306;
    *(uint8_t*)0x7fff001fede2 = t307;
    *(uint8_t*)0x7fff001fede1 = t308;
    *(uint64_t*)0x7fff001fede0 = v4871;

    // 0x18056e11b: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4886;

    // 0x18056e128: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xe0;
    *(uint8_t*)0x7fff001fedde = 0x87;
    *(uint8_t*)0x7fff001feddd = 0x48;
    *(uint8_t*)0x7fff001feddc = 0xe;
    *(uint8_t*)0x7fff001feddb = 0xe9;
    *(uint8_t*)0x7fff001fedda = 0xa;
    *(uint8_t*)0x7fff001fedd9 = 0x2f;
    *(uint64_t*)0x7fff001fedd8 = v4899;

    // 0x18056e12d: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t309;
    *(uint8_t*)0x7fff001fee46 = t310;
    *(uint8_t*)0x7fff001fee45 = t311;
    *(uint8_t*)0x7fff001fee44 = t312;
    *(uint8_t*)0x7fff001fee43 = t313;
    *(uint8_t*)0x7fff001fee42 = t314;
    *(uint8_t*)0x7fff001fee41 = t315;
    *(uint64_t*)0x7fff001fee40 = v4698;

    // 0x18056e2ba: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
    *(uint64_t*)0x7fff001fee48 = v4944;

    // 0x18056e2c4: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t323;
    *(uint8_t*)0x7fff001fee7e = t324;
    *(uint8_t*)0x7fff001fee7d = t325;
    *(uint8_t*)0x7fff001fee7c = t326;
    *(uint8_t*)0x7fff001fee7b = t292;
    *(uint8_t*)0x7fff001fee7a = t293;
    *(uint8_t*)0x7fff001fee79 = t294;
    *(uint64_t*)0x7fff001fee78 = v5434;

    // 0x18056e2c9: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t327;
    *(uint8_t*)0x7fff001feebe = t328;
    *(uint8_t*)0x7fff001feebd = t329;
    *(uint8_t*)0x7fff001feebc = t330;
    *(uint8_t*)0x7fff001feebb = t331;
    *(uint8_t*)0x7fff001feeba = t332;
    *(uint8_t*)0x7fff001feeb9 = t333;
    *(uint64_t*)0x7fff001feeb8 = v5059;

    // 0x18056e2ce: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5214;

    // 0x18056e2d6: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t334;
    *(uint8_t*)0x7fff001feee6 = t335;
    *(uint8_t*)0x7fff001feee5 = t336;
    *(uint8_t*)0x7fff001feee4 = t337;
    *(uint8_t*)0x7fff001feee3 = t338;
    *(uint8_t*)0x7fff001feee2 = t339;
    *(uint8_t*)0x7fff001feee1 = t340;
    *(uint64_t*)0x7fff001feee0 = v5268;

    // 0x18056e2de: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t341;
    *(uint8_t*)0x7fff001fef0e = t342;
    *(uint8_t*)0x7fff001fef0d = t343;
    *(uint8_t*)0x7fff001fef0c = t344;
    *(uint8_t*)0x7fff001fef0b = t345;
    *(uint8_t*)0x7fff001fef0a = t346;
    *(uint8_t*)0x7fff001fef09 = t347;
    *(uint64_t*)0x7fff001fef08 = v5326;

    // 0x18056e2e6: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t348;
    *(uint8_t*)0x7fff001fef36 = t349;
    *(uint8_t*)0x7fff001fef35 = t350;
    *(uint8_t*)0x7fff001fef34 = t351;
    *(uint8_t*)0x7fff001fef33 = t352;
    *(uint8_t*)0x7fff001fef32 = t353;
    *(uint8_t*)0x7fff001fef31 = t354;
    *(uint64_t*)0x7fff001fef30 = v5334;

    // 0x18056e2ee: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5390;

    // 0x18056e3ac: movzx ecx, sil
    *(bytes<0>*)<sym> = t355;
    *(bytes<0>*)<sym> = t356;

    // 0x18056e3f2: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
    *(uint64_t*)0x7fff001fefb0 = v5726;

    // 0x18056e42f: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5817;

    // 0x1803baf33: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x1803baf38;

    // 0x1803baf40: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x1803baf45;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t364;
    *(uint8_t*)0x7fff001feff6 = t365;
    *(uint8_t*)0x7fff001feff5 = t366;
    *(uint8_t*)0x7fff001feff4 = t367;
    *(uint8_t*)0x7fff001feff3 = t368;
    *(uint8_t*)0x7fff001feff2 = t369;
    *(uint8_t*)0x7fff001feff1 = t370;
    *(uint64_t*)0x7fff001feff0 = v5970;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t371;
    *(uint8_t*)0x7fff001fefee = t372;
    *(uint8_t*)0x7fff001fefed = t373;
    *(uint8_t*)0x7fff001fefec = t374;
    *(uint8_t*)0x7fff001fefeb = t375;
    *(uint8_t*)0x7fff001fefea = t376;
    *(uint8_t*)0x7fff001fefe9 = t377;
    *(uint64_t*)0x7fff001fefe8 = v5974;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t378;
    *(uint8_t*)0x7fff001fefe6 = t379;
    *(uint8_t*)0x7fff001fefe5 = t380;
    *(uint8_t*)0x7fff001fefe4 = t381;
    *(uint8_t*)0x7fff001fefe3 = t382;
    *(uint8_t*)0x7fff001fefe2 = t383;
    *(uint8_t*)0x7fff001fefe1 = t384;
    *(uint64_t*)0x7fff001fefe0 = v5994;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5984;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t385;
    *(uint8_t*)0x7fff001fefd6 = t386;
    *(uint8_t*)0x7fff001fefd5 = t387;
    *(uint8_t*)0x7fff001fefd4 = t388;
    *(uint8_t*)0x7fff001fefd3 = t389;
    *(uint8_t*)0x7fff001fefd2 = t390;
    *(uint8_t*)0x7fff001fefd1 = t391;
    *(uint64_t*)0x7fff001fefd0 = v5990;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t392;
    *(uint8_t*)0x7fff001fefce = t393;
    *(uint8_t*)0x7fff001fefcd = t394;
    *(uint8_t*)0x7fff001fefcc = t395;
    *(uint8_t*)0x7fff001fefcb = t396;
    *(uint8_t*)0x7fff001fefca = t397;
    *(uint8_t*)0x7fff001fefc9 = t398;
    *(uint64_t*)0x7fff001fefc8 = v5948;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t399;
    *(uint8_t*)0x7fff001fefc6 = t400;
    *(uint8_t*)0x7fff001fefc5 = t401;
    *(uint8_t*)0x7fff001fefc4 = t402;
    *(uint8_t*)0x7fff001fefc3 = t403;
    *(uint8_t*)0x7fff001fefc2 = t404;
    *(uint8_t*)0x7fff001fefc1 = t405;
    *(uint64_t*)0x7fff001fefc0 = v5982;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;
```
